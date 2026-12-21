import Foundation
import CoreLocation
import SwiftUI
#if os(iOS)
import UIKit
#else
import AppKit
#endif

enum GeoVia { case gps, tz, manual }

struct GeoState: Equatable {
    var cc: String
    var city: String
    var via: GeoVia
}

struct LinkItem: Identifiable {
    let id: String
    let name: String
    let url: URL?
    let copyOnly: Bool
    let subtitle: String
}

final class AppModel: NSObject, ObservableObject {
    @Published var s: Settings { didSet { save() } }
    @Published private(set) var geo = GeoState(cc: "XX", city: "", via: .tz)
    @Published private(set) var current: Dish?
    @Published private(set) var rolling = false
    @Published private(set) var rollName = ""
    @Published private(set) var locating = false
    @Published private(set) var toast: String?

    private let locator = Locator()
    private var toastWork: DispatchWorkItem?
    private static let key = "wte-v1"
    private static let gpsMaxAge: TimeInterval = 6 * 3600

    private let defaults: UserDefaults

    override convenience init() { self.init(defaults: .standard) }

    /// `defaults` is injectable so tests can use a throwaway suite.
    init(defaults: UserDefaults) {
        self.defaults = defaults
        if let data = defaults.data(forKey: Self.key),
           let saved = try? JSONDecoder().decode(Settings.self, from: data) {
            s = saved
        } else {
            s = Settings()
        }
        super.init()
        applyLoc()
    }

    private func save() {
        if let data = try? JSONEncoder().encode(s) { defaults.set(data, forKey: Self.key) }
    }

    // MARK: Location

    /// Called on launch and whenever the app comes to the foreground.
    func refreshLocation() {
        applyLoc()
        if s.loc == "auto" && geo.via != .gps { locate(manual: false) }
    }

    func applyLoc() {
        if s.loc != "auto" {
            let p = Regions.presets.first { $0.city == s.loc } ?? Regions.presets.last!
            geo = GeoState(cc: p.cc, city: p.city == "Other" ? "" : p.city, via: .manual)
            return
        }
        if let g = s.geo, Date().timeIntervalSince(g.t) < Self.gpsMaxAge {
            geo = GeoState(cc: g.cc, city: g.city, via: .gps)
            return
        }
        geo = GeoState(cc: Regions.fromTimeZone(), city: "", via: .tz)
    }

    func setLocation(_ loc: String) {
        s.loc = loc
        applyLoc()
        if loc == "auto" { locate(manual: false) }
    }

    func useCurrentLocation() {
        s.loc = "auto"
        s.geo = nil
        applyLoc()
        locate(manual: true)
    }

    func locate(manual: Bool) {
        guard !locating else { return }
        locating = true
        locator.locate { [weak self] loc in
            guard let self = self else { return }
            guard let loc = loc else {
                self.locating = false
                if self.s.loc == "auto" && self.geo.via != .gps {
                    self.geo = GeoState(cc: Regions.fromTimeZone(), city: "", via: .tz)
                }
                if manual { self.showToast(self.L["locFail"]) }
                return
            }
            let boxCC = Regions.fromBox(lat: loc.coordinate.latitude, lon: loc.coordinate.longitude)
            // Apple's geocoder works offline-tolerant and inside mainland China (no third-party service).
            CLGeocoder().reverseGeocodeLocation(loc, preferredLocale: Locale(identifier: "en_US")) { marks, _ in
                DispatchQueue.main.async {
                    var cc = boxCC
                    var city = ""
                    if let p = marks?.first {
                        if let iso = p.isoCountryCode { cc = Regions.countryMap[iso.uppercased()] ?? "XX" }
                        city = p.locality ?? p.administrativeArea ?? ""
                    }
                    self.s.geo = SavedGeo(cc: cc, city: city, t: Date())
                    self.s.loc = "auto"
                    self.locating = false
                    self.applyLoc()
                }
            }
        }
    }

    // MARK: Language

    var region: Region { Regions.regions[geo.cc] ?? Regions.regions["XX"]! }
    private var isTrad: Bool { geo.cc == "HK" || geo.cc == "TW" }

    var lang: Lang {
        switch s.lang {
        case "zh": return isTrad ? .zht : .zhs
        case "en": return .en
        default: return region.lang
        }
    }

    var L: Strings { Strings.of(lang) }

    private func first(_ xs: String...) -> String { xs.first { !$0.isEmpty } ?? "" }

    func zhOf(_ d: Dish) -> String {
        (lang == .zht || isTrad) ? first(d.zt, d.zs) : first(d.zs, d.zt)
    }

    /// Search keyword: 简体 in mainland China, 繁體 in HK/TW, English elsewhere.
    func queryOf(_ d: Dish) -> String {
        if geo.cc == "CN" { return first(d.zs, d.en) }
        if isTrad { return first(d.zt, d.zs, d.en) }
        return first(d.en, d.zs)
    }

    /// (main name, secondary name) in the current language.
    func nameParts(_ d: Dish) -> (String, String) {
        let z = zhOf(d), e = d.en
        if lang == .en { return (first(e, z), (!z.isEmpty && !e.isEmpty) ? z : "") }
        return (first(z, e), (!z.isEmpty && !e.isEmpty) ? e : "")
    }

    var cityLabel: String {
        let c = geo.city
        if lang != .en, let z = Regions.cityZh[c] { return z }
        if !c.isEmpty { return c }
        return (lang == .en ? Regions.countryEn[geo.cc] : Regions.countryZh[geo.cc]) ?? ""
    }

    var viaLabel: String {
        if locating { return L["locating"] }
        switch geo.via {
        case .gps: return L["vGps"]
        case .manual: return L["vMan"]
        case .tz: return L["vTz"]
        }
    }

    // MARK: Dishes

    var allDishes: [Dish] {
        let base = DishData.builtIn.map { d -> Dish in
            guard let o = s.over[d.id] else { return d }
            var x = d; x.c = o.c; x.t = o.t
            return x
        }
        let mine = s.mine.map { m in Dish(id: "m:" + m.k, en: m.en, zs: m.zs, zt: m.zs, c: m.c, t: m.t, mine: true) }
        return base + mine
    }

    func byId(_ id: String) -> Dish? { allDishes.first { $0.id == id } }

    var pool: [Dish] {
        let hidden = Set(s.hidden)
        return allDishes.filter { d in
            if hidden.contains(d.id) { return false }
            if s.kind == "food" && d.has("d") { return false }
            if s.kind == "drink" && !d.has("d") { return false }
            // Iced / hot only applies to drinks: picking one means you want a drink served that way.
            if s.kind != "food" && s.temp == "iced" && !d.has("i") { return false }
            if s.kind != "food" && s.temp == "hot" && !d.has("w") { return false }
            switch s.meal {
            case "bfast": if !(d.has("b") || d.has("B")) { return false }
            case "main": if d.has("B") { return false }
            case "late": if !d.has("n") { return false }
            default: break
            }
            if s.spice == "hot" && !d.has("s") { return false }
            if s.spice == "mild" && d.has("s") { return false }
            if !s.cui.isEmpty && !s.cui.contains(d.c) { return false }
            if !s.diet.isEmpty && !s.diet.contains(where: { d.t.contains($0) }) { return false }
            return true
        }
    }

    // MARK: Actions

    func pick(reduceMotion: Bool) {
        guard !rolling else { return }
        let P = pool
        guard !P.isEmpty else { current = nil; return }
        let recent = Set(s.hist.prefix(6).map { $0.id })
        var C = P.filter { !recent.contains($0.id) }
        if C.isEmpty { C = P.filter { $0.id != current?.id } }
        if C.isEmpty { C = P }
        pendingWin = C.randomElement()!
        rollPool = P
        if reduceMotion { finishRoll(); return }
        rolling = true
        rollCount = 0
        rollTimer?.invalidate()
        rollTimer = Timer.scheduledTimer(timeInterval: 0.07, target: self, selector: #selector(rollTick), userInfo: nil, repeats: true)
    }

    private var pendingWin: Dish?
    private var rollPool: [Dish] = []
    private var rollCount = 0
    private var rollTimer: Timer?

    @objc private func rollTick() {
        if let d = rollPool.randomElement() { rollName = nameParts(d).0 }
        rollCount += 1
        if rollCount > 11 {
            rollTimer?.invalidate()
            rollTimer = nil
            finishRoll()
        }
    }

    private func finishRoll() {
        guard let win = pendingWin else { rolling = false; return }
        pendingWin = nil
        rolling = false
        current = win
        s.no += 1
        s.hist.insert(HistoryEntry(id: win.id, at: Date()), at: 0)
        s.hist = Array(s.hist.prefix(10))
        #if os(iOS)
        UIImpactFeedbackGenerator(style: .medium).impactOccurred()
        #endif
    }

    func copyCurrent() {
        guard let d = current else { return }
        copy(queryOf(d))
    }

    func copy(_ text: String) {
        #if os(iOS)
        UIPasteboard.general.string = text
        #else
        NSPasteboard.general.clearContents()
        NSPasteboard.general.setString(text, forType: .string)
        #endif
        showToast(L["copied"] + " · " + text)
    }

    func hideCurrent() {
        guard let d = current else { return }
        s.hidden.append(d.id)
        current = nil
        showToast(L["hiddenT"])
    }

    func unhide(_ id: String) { s.hidden.removeAll { $0 == id } }

    func resetFilters() {
        s.kind = "any"; s.temp = "any"; s.meal = "any"; s.spice = "any"; s.cui = []; s.diet = []
    }

    static func toggled(_ arr: [String], _ v: String) -> [String] {
        arr.contains(v) ? arr.filter { $0 != v } : arr + [v]
    }

    /// Save from the editor. Built-in dishes only keep cuisine/tags overrides.
    func saveDish(id: String?, en: String, zs: String, c: String, tags: String) -> Bool {
        var t = tags
        if t.contains("g") && !t.contains("v") { t += "v" }
        let existing = id.flatMap { byId($0) }
        if let d = existing, d.has("B"), t.contains("b") { t = t.replacingOccurrences(of: "b", with: "B") }
        if let d = existing, !d.mine {
            s.over[d.id] = TagOverride(c: c, t: t)
        } else {
            let en = en.trimmingCharacters(in: .whitespaces), zs = zs.trimmingCharacters(in: .whitespaces)
            if en.isEmpty && zs.isEmpty { showToast(L["nameReq"]); return false }
            if let d = existing, let i = s.mine.firstIndex(where: { "m:" + $0.k == d.id }) {
                s.mine[i] = MyDish(k: s.mine[i].k, en: en, zs: zs, c: c, t: t)
            } else {
                s.mine.append(MyDish(k: String(Int(Date().timeIntervalSince1970 * 1000), radix: 36), en: en, zs: zs, c: c, t: t))
            }
        }
        if let cur = current { current = byId(cur.id) }
        return true
    }

    func deleteMine(_ id: String) {
        s.mine.removeAll { "m:" + $0.k == id }
        if current?.id == id { current = nil }
    }

    func links() -> [LinkItem] {
        let keys = s.mode == "dine" ? region.dine : region.deliv
        let q = current.map(queryOf) ?? ""
        return keys.compactMap { k in
            guard let a = Regions.apps[k] else { return nil }
            let only = a.copyOnly(geo.city)
            let sub = current == nil ? "" : L[only ? "copies" : "searches"].replacingOccurrences(of: "%s", with: q)
            return LinkItem(id: k, name: a.name, url: current == nil ? nil : a.url(q, geo.city), copyOnly: only, subtitle: sub)
        }
    }

    func showToast(_ m: String) {
        toastWork?.cancel()
        toast = m
        let w = DispatchWorkItem { [weak self] in self?.toast = nil }
        toastWork = w
        DispatchQueue.main.asyncAfter(deadline: .now() + 1.8, execute: w)
    }
}

// MARK: - CoreLocation wrapper

final class Locator: NSObject, CLLocationManagerDelegate {
    private let manager = CLLocationManager()
    private var handler: ((CLLocation?) -> Void)?
    private var timeout: DispatchWorkItem?

    override init() {
        super.init()
        manager.delegate = self
        manager.desiredAccuracy = kCLLocationAccuracyKilometer
    }

    func locate(_ done: @escaping (CLLocation?) -> Void) {
        handler = done
        let w = DispatchWorkItem { [weak self] in self?.finish(nil) }
        timeout = w
        DispatchQueue.main.asyncAfter(deadline: .now() + 12, execute: w)
        switch manager.authorizationStatus {
        case .notDetermined: manager.requestWhenInUseAuthorization()
        case .denied, .restricted: finish(nil)
        default: manager.requestLocation()
        }
    }

    func locationManagerDidChangeAuthorization(_ m: CLLocationManager) {
        guard handler != nil else { return }
        switch m.authorizationStatus {
        case .notDetermined: break
        case .denied, .restricted: finish(nil)
        default: m.requestLocation()
        }
    }

    func locationManager(_ m: CLLocationManager, didUpdateLocations locations: [CLLocation]) {
        finish(locations.last)
    }

    func locationManager(_ m: CLLocationManager, didFailWithError error: Error) {
        finish(nil)
    }

    private func finish(_ loc: CLLocation?) {
        DispatchQueue.main.async {
            self.timeout?.cancel()
            self.timeout = nil
            let h = self.handler
            self.handler = nil
            h?(loc)
        }
    }
}
