import Foundation

enum Lang: String { case en, zhs, zht }

struct Region {
    let cur: String
    let lang: Lang
    let dine: [String]
    let deliv: [String]
}

/// One map or delivery app. `copyOnly` apps can't take a search keyword,
/// so tapping copies the dish name first and the user pastes it.
struct LinkApp {
    let name: String
    let url: (_ query: String, _ city: String) -> URL?
    let copyOnly: (_ city: String) -> Bool
}

enum Regions {
    static func enc(_ s: String) -> String {
        var allowed = CharacterSet.alphanumerics
        allowed.insert(charactersIn: "-._~")
        return s.addingPercentEncoding(withAllowedCharacters: allowed) ?? s
    }

    /// 大众点评 city ids for cities where keyword search URLs work.
    static func dianpingId(_ city: String) -> Int? {
        var c = city.lowercased()
        if let r = c.range(of: #"\s?(city|shi|市)$"#, options: .regularExpression) { c.removeSubrange(r) }
        return ["shanghai": 1, "上海": 1, "beijing": 2, "北京": 2, "guangzhou": 4, "广州": 4, "shenzhen": 7, "深圳": 7][c]
    }

    private static func u(_ s: String) -> URL? { URL(string: s) }
    private static let never: (String) -> Bool = { _ in false }
    private static let always: (String) -> Bool = { _ in true }

    static let apps: [String: LinkApp] = [
        "gmaps": LinkApp(name: "Google Maps", url: { q, _ in u("https://www.google.com/maps/search/?api=1&query=" + enc(q)) }, copyOnly: never),
        "amaps": LinkApp(name: "Apple Maps", url: { q, _ in u("https://maps.apple.com/?q=" + enc(q)) }, copyOnly: never),
        "yelp": LinkApp(name: "Yelp", url: { q, c in u("https://www.yelp.com/search?find_desc=" + enc(q) + (c.isEmpty ? "" : "&find_loc=" + enc(c))) }, copyOnly: never),
        "dd": LinkApp(name: "DoorDash", url: { q, _ in u("https://www.doordash.com/search/store/" + enc(q) + "/") }, copyOnly: never),
        "ue": LinkApp(name: "Uber Eats", url: { q, _ in u("https://www.ubereats.com/search?q=" + enc(q)) }, copyOnly: never),
        "dp": LinkApp(name: "大众点评", url: { q, c in
            if let id = dianpingId(c) { return u("https://www.dianping.com/search/keyword/\(id)/0_" + enc(q)) }
            return u("https://m.dianping.com/")
        }, copyOnly: { c in dianpingId(c) == nil }),
        "amap": LinkApp(name: "高德地图", url: { q, _ in u("https://uri.amap.com/search?keyword=" + enc(q) + "&callnative=1") }, copyOnly: never),
        "mt": LinkApp(name: "美团外卖", url: { _, _ in u("https://h5.waimai.meituan.com/") }, copyOnly: always),
        "ele": LinkApp(name: "饿了么", url: { _, _ in u("https://h5.ele.me/") }, copyOnly: always),
        "or": LinkApp(name: "OpenRice", url: { q, _ in u("https://www.openrice.com/zh/hongkong/restaurants?what=" + enc(q)) }, copyOnly: never),
        "fphk": LinkApp(name: "foodpanda", url: { _, _ in u("https://www.foodpanda.hk/") }, copyOnly: always),
        "keeta": LinkApp(name: "Keeta", url: { _, _ in u("https://apps.apple.com/hk/app/id1662451643") }, copyOnly: always),
        "fptw": LinkApp(name: "foodpanda", url: { _, _ in u("https://www.foodpanda.com.tw/") }, copyOnly: always),
        "tabe": LinkApp(name: "Tabelog", url: { q, _ in u("https://tabelog.com/rstLst/?sw=" + enc(q)) }, copyOnly: never),
        "demae": LinkApp(name: "出前館", url: { _, _ in u("https://demae-can.com/") }, copyOnly: always),
        "naver": LinkApp(name: "Naver Map", url: { q, _ in u("https://map.naver.com/p/search/" + enc(q)) }, copyOnly: never),
        "baemin": LinkApp(name: "배달의민족", url: { _, _ in u("https://www.baemin.com/") }, copyOnly: always),
        "coup": LinkApp(name: "Coupang Eats", url: { _, _ in u("https://www.coupangeats.com/") }, copyOnly: always),
        "droo": LinkApp(name: "Deliveroo", url: { _, _ in u("https://deliveroo.co.uk/") }, copyOnly: always),
        "je": LinkApp(name: "Just Eat", url: { _, _ in u("https://www.just-eat.co.uk/") }, copyOnly: always),
    ]

    static let regions: [String: Region] = [
        "US": Region(cur: "$", lang: .en, dine: ["gmaps", "amaps", "yelp"], deliv: ["dd", "ue"]),
        "CA": Region(cur: "$", lang: .en, dine: ["gmaps", "yelp"], deliv: ["dd", "ue"]),
        "AU": Region(cur: "$", lang: .en, dine: ["gmaps", "amaps"], deliv: ["ue", "dd"]),
        "CN": Region(cur: "¥", lang: .zhs, dine: ["dp", "amap", "amaps"], deliv: ["mt", "ele"]),
        "HK": Region(cur: "$", lang: .zht, dine: ["or", "gmaps"], deliv: ["fphk", "keeta"]),
        "TW": Region(cur: "$", lang: .zht, dine: ["gmaps", "amaps"], deliv: ["fptw", "ue"]),
        "JP": Region(cur: "¥", lang: .en, dine: ["tabe", "gmaps"], deliv: ["ue", "demae"]),
        "KR": Region(cur: "₩", lang: .en, dine: ["naver", "gmaps"], deliv: ["baemin", "coup"]),
        "GB": Region(cur: "£", lang: .en, dine: ["gmaps", "amaps"], deliv: ["droo", "ue", "je"]),
        "XX": Region(cur: "$", lang: .en, dine: ["gmaps", "amaps"], deliv: ["ue"]),
    ]

    /// ISO country code → app region.
    static let countryMap = ["US": "US", "CA": "CA", "AU": "AU", "CN": "CN", "HK": "HK", "MO": "HK", "TW": "TW",
                             "JP": "JP", "KR": "KR", "GB": "GB", "IE": "GB"]

    static let presets: [(city: String, cc: String)] = [
        ("Houston", "US"), ("Shanghai", "CN"), ("Beijing", "CN"), ("Hong Kong", "HK"), ("Taipei", "TW"),
        ("Tokyo", "JP"), ("Seoul", "KR"), ("London", "GB"), ("Toronto", "CA"), ("Sydney", "AU"), ("Other", "XX"),
    ]
    static let cityZh = ["Houston": "休斯顿", "Shanghai": "上海", "Beijing": "北京", "Hong Kong": "香港", "Taipei": "台北",
                         "Tokyo": "东京", "Seoul": "首尔", "London": "伦敦", "Toronto": "多伦多", "Sydney": "悉尼", "Other": "其他地区"]
    static let countryEn = ["US": "United States", "CA": "Canada", "AU": "Australia", "CN": "China", "HK": "Hong Kong",
                            "TW": "Taiwan", "JP": "Japan", "KR": "Korea", "GB": "United Kingdom", "XX": "Elsewhere"]
    static let countryZh = ["US": "美国", "CA": "加拿大", "AU": "澳大利亚", "CN": "中国", "HK": "香港", "TW": "台湾",
                            "JP": "日本", "KR": "韩国", "GB": "英国", "XX": "其他地区"]

    /// Region from the device time zone (offline fallback), then preferred language.
    static func fromTimeZone() -> String {
        let tz = TimeZone.current.identifier
        let m = ["Asia/Shanghai": "CN", "Asia/Chongqing": "CN", "Asia/Urumqi": "CN", "Asia/Harbin": "CN",
                 "Asia/Hong_Kong": "HK", "Asia/Macau": "HK", "Asia/Taipei": "TW", "Asia/Tokyo": "JP",
                 "Asia/Seoul": "KR", "Europe/London": "GB", "Europe/Dublin": "GB"]
        if let r = m[tz] { return r }
        if tz.hasPrefix("Australia/") { return "AU" }
        let ca = ["Toronto", "Vancouver", "Edmonton", "Winnipeg", "Halifax", "Montreal", "Regina", "St_Johns"]
        if ca.contains(where: { tz.hasPrefix("America/" + $0) }) { return "CA" }
        let us = ["New_York", "Chicago", "Denver", "Los_Angeles", "Phoenix", "Anchorage", "Detroit", "Boise", "Indiana",
                  "Kentucky", "North_Dakota", "Juneau", "Menominee", "Nome", "Sitka"]
        if us.contains(where: { tz.hasPrefix("America/" + $0) }) || tz == "Pacific/Honolulu" { return "US" }
        let lg = (Locale.preferredLanguages.first ?? "").lowercased()
        if lg == "zh-cn" || lg == "zh-hans-cn" { return "CN" }
        if lg.hasSuffix("-tw") { return "TW" }
        if lg.hasSuffix("-hk") { return "HK" }
        return "XX"
    }

    /// Offline bounding boxes, used when reverse geocoding fails (e.g. no network).
    static func fromBox(lat la: Double, lon lo: Double) -> String {
        let boxes: [(String, Double, Double, Double, Double)] = [
            ("HK", 22.15, 22.6, 113.8, 114.45), ("TW", 21.8, 25.4, 119.9, 122.1), ("KR", 33, 38.7, 124.5, 131),
            ("JP", 24, 46, 128.5, 146), ("CN", 18, 54, 73, 135), ("US", 24, 49.5, -125, -66), ("US", 51, 72, -170, -129),
            ("US", 18.8, 22.4, -160.5, -154.6), ("GB", 49.8, 59, -8.7, 1.9),
        ]
        for b in boxes where la >= b.1 && la <= b.2 && lo >= b.3 && lo <= b.4 { return b.0 }
        return "XX"
    }
}
