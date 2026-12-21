import SwiftUI

struct EditTarget: Identifiable {
    let dishId: String?
    var id: String { dishId ?? "new" }
}

struct ContentView: View {
    @EnvironmentObject private var m: AppModel
    @Environment(\.colorScheme) private var scheme
    @Environment(\.scenePhase) private var scenePhase
    @State private var showLocation = false
    @State private var editing: EditTarget?

    var body: some View {
        let th = Theme(scheme)
        GeometryReader { g in
            let wide = g.size.width >= 820
            ScrollView {
                VStack(alignment: .leading, spacing: 14) {
                    TopBar(wide: wide, showLocation: $showLocation)
                    if wide {
                        HStack(alignment: .top, spacing: 22) {
                            MainColumn(editing: $editing).frame(maxWidth: .infinity)
                            FiltersCard(editing: $editing).frame(maxWidth: .infinity)
                        }
                    } else {
                        VStack(spacing: 22) {
                            MainColumn(editing: $editing)
                            FiltersCard(editing: $editing)
                        }
                    }
                }
                .padding(.horizontal, max(14, g.size.width * 0.04))
                .padding(.top, 12)
                .padding(.bottom, 40)
                .frame(maxWidth: 1180)
                .frame(maxWidth: .infinity)
            }
        }
        .foregroundStyle(Theme.on)
        .background(th.bg.ignoresSafeArea())
        .tint(Theme.mus)
        .overlay(alignment: .bottom) { ToastView(text: m.toast) }
        .sheet(isPresented: $showLocation) { LocationSheet().environmentObject(m) }
        .sheet(item: $editing) { t in DishEditor(dishId: t.dishId).environmentObject(m) }
        .onChange(of: scenePhase) { phase in
            if phase == .active { m.refreshLocation() }
        }
        .onAppear { m.refreshLocation() }
    }
}

// MARK: - Top bar

struct TopBar: View {
    @EnvironmentObject private var m: AppModel
    @Environment(\.colorScheme) private var scheme
    let wide: Bool
    @Binding var showLocation: Bool

    var body: some View {
        let L = m.L
        let brand = HStack(alignment: .firstTextBaseline, spacing: 6) {
            Text("吃什么").font(.system(size: 26, weight: .black))
            Text("What to eat").font(.system(size: 13, weight: .bold)).opacity(0.85)
        }
        .accessibilityAddTraits(.isHeader)
        let lang = Seg(options: [Opt(id: "auto", label: L["auto"]), Opt(id: "zh", label: "中"), Opt(id: "en", label: "EN")],
                       selected: m.s.lang) { m.s.lang = $0 }
        let pill = Button { showLocation = true } label: {
            HStack(spacing: 6) {
                Image(systemName: "mappin.and.ellipse").font(.system(size: 13, weight: .bold))
                Text(m.cityLabel).fontWeight(.bold).lineLimit(1)
                Text("· " + m.viaLabel).fontWeight(.medium).opacity(0.8).lineLimit(1)
            }
            .font(.system(size: 14))
            .padding(.horizontal, 12)
            .frame(minHeight: 40)
            .overlay(Capsule().stroke(Theme(scheme).line, lineWidth: 1.5))
            .contentShape(Capsule())
        }
        .buttonStyle(.plain)
        .accessibilityLabel(L["loc"] + ": " + m.cityLabel)

        if wide {
            HStack(spacing: 10) { brand; Spacer(); pill; lang }
        } else {
            VStack(alignment: .leading, spacing: 10) {
                HStack { brand; Spacer(); lang }
                pill
            }
        }
    }
}

// MARK: - Ticket, buttons, where to get it

struct MainColumn: View {
    @EnvironmentObject private var m: AppModel
    @Environment(\.colorScheme) private var scheme
    @Environment(\.accessibilityReduceMotion) private var reduceMotion
    @Environment(\.openURL) private var openURL
    @Binding var editing: EditTarget?

    var body: some View {
        let L = m.L
        let has = m.current != nil
        VStack(alignment: .leading, spacing: 0) {
            TicketView()

            HStack(spacing: 10) {
                Button(L["pick"]) { m.pick(reduceMotion: reduceMotion) }
                    .buttonStyle(MustardButtonStyle())
                    .keyboardShortcut(.space, modifiers: [])
                    .frame(maxWidth: .infinity)
                LineButton(label: L["again"], size: 19, minHeight: 58, radius: 14) { m.pick(reduceMotion: reduceMotion) }
                    .disabled(!has)
                    .frame(maxWidth: 170)
            }
            .padding(.top, 16)

            HStack(spacing: 8) {
                LineButton(label: L["copy"]) { m.copyCurrent() }
                LineButton(label: L["edit"]) { if let d = m.current { editing = EditTarget(dishId: d.id) } }
                LineButton(label: L["hide"]) { m.hideCurrent() }
            }
            .disabled(!has)
            .padding(.top, 10)

            FindCard().padding(.top, 20)
        }
    }
}

struct TicketView: View {
    @EnvironmentObject private var m: AppModel
    @Environment(\.colorScheme) private var scheme

    var body: some View {
        let L = m.L
        let th = Theme(scheme)
        let cur = m.current
        let empty = cur == nil && m.pool.isEmpty
        VStack(alignment: .leading, spacing: 0) {
            HStack {
                Text("No. " + String(format: "%04d", m.s.no))
                Spacer()
                Text((m.s.mode == "dine" ? L["dine"] : L["deliv"]) + " · " + m.cityLabel).lineLimit(1)
                Spacer()
                Text(Date().formatted(date: .omitted, time: .shortened))
            }
            .font(.system(size: 12, weight: .bold, design: .monospaced))
            .foregroundStyle(Theme.mute)
            .padding(.bottom, 10)
            DashedRule()

            VStack(alignment: .leading, spacing: 8) {
                if m.rolling {
                    Text(m.rollName).font(.system(size: 52, weight: .black)).foregroundStyle(Color(hex: 0xc3b8ad))
                        .lineLimit(2).minimumScaleFactor(0.5)
                } else if let d = cur {
                    let parts = m.nameParts(d)
                    // Tap a name to copy it (in the language it's shown in).
                    Text(parts.0).font(.system(size: 56, weight: .black)).foregroundStyle(Theme.ink)
                        .lineLimit(3).minimumScaleFactor(0.45)
                        .contentShape(Rectangle())
                        .onTapGesture { m.copy(parts.0) }
                        .accessibilityAddTraits(.isButton)
                    if !parts.1.isEmpty {
                        Text(parts.1).font(.system(size: 19, weight: .medium)).foregroundStyle(Theme.mute)
                            .contentShape(Rectangle())
                            .onTapGesture { m.copy(parts.1) }
                            .accessibilityAddTraits(.isButton)
                    }
                } else {
                    Text(empty ? L["none"] : L["ready"]).font(.system(size: 32, weight: .black))
                        .foregroundStyle(Color(hex: 0xb9aea3))
                    Text(empty ? L["noneSub"] : L["readySub"]).font(.system(size: 17, weight: .medium))
                        .foregroundStyle(Theme.mute)
                }
            }
            .frame(maxWidth: .infinity, minHeight: 170, alignment: .leading)
            .padding(.vertical, 18)
            .accessibilityElement(children: .combine)

            DashedRule()
            FlowLayout(spacing: 6) {
                if let d = cur, !m.rolling { ForEach(tags(d)) { t in tag(t.label, t.id) } }
            }
            .frame(minHeight: 32, alignment: .topLeading)
            .padding(.top, 12)
        }
        .padding(.horizontal, 22)
        .padding(.top, 30)
        .padding(.bottom, 26)
        .background(TicketShape().fill(th.paper).shadow(color: .black.opacity(0.28), radius: 20, y: 18))
    }

    /// Opt.id is the style: "cu" cuisine, "hot", or a plain tag key.
    private func tags(_ d: Dish) -> [Opt] {
        let L = m.L
        var out = [Opt(id: "cu", label: L.cu[d.c] ?? d.c)]
        if d.has("s") { out.append(Opt(id: "hot", label: L.tg["s"] ?? "")) }
        if d.has("d") { out.append(Opt(id: "d", label: L.tg["d"] ?? "")) }
        for k in ["i", "w"] where d.t.contains(k) { out.append(Opt(id: k, label: L.tg[k] ?? k)) }
        for k in ["l", "h", "v", "g", "p", "f", "k"] where d.t.contains(k) && !(k == "v" && d.has("g")) {
            out.append(Opt(id: k, label: L.tg[k] ?? k))
        }
        if d.has("b") || d.has("B") { out.append(Opt(id: "b", label: L.tg["b"] ?? "")) }
        if d.has("n") { out.append(Opt(id: "n", label: L.tg["n"] ?? "")) }
        return out
    }

    private func tag(_ s: String, _ style: String) -> some View {
        Text(s)
            .font(.system(size: 13, weight: .bold))
            .padding(.horizontal, 9).padding(.vertical, 3)
            .foregroundStyle(style == "cu" ? Color.white : style == "hot" ? Theme.hotInk : Theme.ink)
            .background(RoundedRectangle(cornerRadius: 4)
                .fill(style == "cu" ? Theme.ink : style == "hot" ? Theme.hotBg : Theme.tagBg))
    }
}

struct FindCard: View {
    @EnvironmentObject private var m: AppModel
    @Environment(\.colorScheme) private var scheme
    @Environment(\.openURL) private var openURL

    var body: some View {
        let L = m.L
        let th = Theme(scheme)
        VStack(alignment: .leading, spacing: 12) {
            HStack {
                Text(L["find"]).font(.system(size: 18, weight: .black))
                Spacer()
                Seg(options: [Opt(id: "dine", label: L["dine"]), Opt(id: "deliv", label: L["deliv"])],
                    selected: m.s.mode) { m.s.mode = $0 }
            }
            LazyVGrid(columns: [GridItem(.adaptive(minimum: 150), spacing: 10)], spacing: 10) {
                ForEach(m.links()) { l in
                    Button {
                        guard let url = l.url, let d = m.current else { return }
                        if l.copyOnly { m.copy(m.queryOf(d)) }
                        openURL(url)
                    } label: {
                        VStack(alignment: .leading, spacing: 2) {
                            Text(l.name).font(.system(size: 17, weight: .black))
                            if !l.subtitle.isEmpty {
                                Text(l.subtitle).font(.system(size: 13, weight: .medium)).foregroundStyle(Theme.mute)
                                    .lineLimit(2).multilineTextAlignment(.leading)
                            }
                        }
                        .foregroundStyle(Theme.ink)
                        .padding(.horizontal, 14).padding(.vertical, 10)
                        .frame(maxWidth: .infinity, minHeight: 62, alignment: .leading)
                        .background(RoundedRectangle(cornerRadius: 12).fill(th.paper))
                        .contentShape(RoundedRectangle(cornerRadius: 12))
                    }
                    .buttonStyle(.plain)
                    .disabled(l.url == nil)
                    .opacity(l.url == nil ? 0.5 : 1)
                }
            }
            if m.current == nil {
                Text(L["pickFirst"]).font(.system(size: 14)).foregroundStyle(th.dim)
            }
        }
        .padding(18)
        .background(RoundedRectangle(cornerRadius: 16).fill(th.bg2))
    }
}

// MARK: - Filters and lists

struct FiltersCard: View {
    @EnvironmentObject private var m: AppModel
    @Environment(\.colorScheme) private var scheme
    @Binding var editing: EditTarget?

    var body: some View {
        let L = m.L
        let th = Theme(scheme)
        VStack(alignment: .leading, spacing: 14) {
            HStack {
                Text(L["filters"]).font(.system(size: 18, weight: .black))
                Spacer()
                Text(L["match"].replacingOccurrences(of: "%n", with: String(m.pool.count)))
                    .font(.system(size: 14, weight: .bold)).foregroundStyle(th.dim)
            }
            group(L["kind"]) {
                ForEach([Opt(id: "any", label: L["both"]), Opt(id: "food", label: L["food"]), Opt(id: "drink", label: L["drink"])]) { o in
                    Chip(label: o.label, on: m.s.kind == o.id) { m.s.kind = o.id }
                }
            }
            if m.s.kind != "food" {
                group(L["temp"]) {
                    ForEach([Opt(id: "any", label: L["any"]), Opt(id: "iced", label: L["iced"]), Opt(id: "hot", label: L["hotD"])]) { o in
                        Chip(label: o.label, on: m.s.temp == o.id) { m.s.temp = o.id }
                    }
                }
            }
            group(L["meal"]) {
                ForEach([Opt(id: "any", label: L["any"]), Opt(id: "bfast", label: L["bfast"]),
                         Opt(id: "main", label: L["main"]), Opt(id: "late", label: L["late"])]) { o in
                    Chip(label: o.label, on: m.s.meal == o.id) { m.s.meal = o.id }
                }
            }
            group(L["spice"]) {
                ForEach([Opt(id: "any", label: L["any"]), Opt(id: "hot", label: L["hot"]), Opt(id: "mild", label: L["mild"])]) { o in
                    Chip(label: o.label, on: m.s.spice == o.id) { m.s.spice = o.id }
                }
            }
            group(L["cui"]) {
                ForEach(DishData.cuisines, id: \.self) { k in
                    Chip(label: L.cu[k] ?? k, on: m.s.cui.contains(k)) { m.s.cui = AppModel.toggled(m.s.cui, k) }
                }
            }
            group(L["diet"]) {
                ForEach(["l", "h", "v", "g", "p", "f", "k"], id: \.self) { k in
                    Chip(label: L.tg[k] ?? k, on: m.s.diet.contains(k)) { m.s.diet = AppModel.toggled(m.s.diet, k) }
                }
            }
            Button(L["reset"]) { m.resetFilters() }
                .buttonStyle(.plain)
                .font(.system(size: 14, weight: .bold))
                .underline()
                .frame(minHeight: 40)

            ListsSection(editing: $editing)

            Text(L["note"]).font(.system(size: 13)).foregroundStyle(th.dim)
        }
        .padding(18)
        .background(RoundedRectangle(cornerRadius: 16).fill(th.bg2))
    }

    private func group<C: View>(_ title: String, @ViewBuilder _ content: () -> C) -> some View {
        VStack(alignment: .leading, spacing: 6) {
            Text(title).font(.system(size: 13, weight: .bold)).foregroundStyle(Theme(scheme).dim)
            FlowLayout(spacing: 7) { content() }
        }
    }
}

struct ListsSection: View {
    @EnvironmentObject private var m: AppModel
    @Environment(\.colorScheme) private var scheme
    @Binding var editing: EditTarget?
    @State private var openMine = false
    @State private var openHidden = false
    @State private var openHist = false

    var body: some View {
        let L = m.L
        let hidden = m.s.hidden.compactMap { m.byId($0) }
        let hist = m.s.hist.compactMap { h in m.byId(h.id).map { (h, $0) } }
        VStack(alignment: .leading, spacing: 0) {
            section(L["mine"] + " (\(m.s.mine.count))", open: $openMine) {
                if m.s.mine.isEmpty { emptyRow }
                ForEach(m.s.mine, id: \.k) { md in
                    let id = "m:" + md.k
                    if let d = m.byId(id) {
                        row(d) { small(L["edit"]) { editing = EditTarget(dishId: id) } }
                    }
                }
                Button(L["add"]) { editing = EditTarget(dishId: nil) }
                    .buttonStyle(MustardButtonStyle())
                    .frame(maxWidth: 200)
                    .padding(.top, 8)
            }
            section(L["hidden"] + " (\(hidden.count))", open: $openHidden) {
                if hidden.isEmpty { emptyRow }
                ForEach(hidden) { d in
                    row(d) { small(L["unhide"]) { m.unhide(d.id) } }
                }
            }
            section(L["hist"], open: $openHist) {
                if hist.isEmpty { emptyRow }
                ForEach(Array(hist.enumerated()), id: \.offset) { _, x in
                    row(x.1) {
                        Text(x.0.at.formatted(.dateTime.month(.defaultDigits).day().hour().minute()))
                            .font(.system(size: 13)).foregroundStyle(Theme(scheme).dim)
                    }
                }
            }
        }
    }

    private var emptyRow: some View {
        Text(m.L["empty"]).font(.system(size: 15)).padding(.vertical, 8)
    }

    private func section<C: View>(_ title: String, open: Binding<Bool>, @ViewBuilder _ content: () -> C) -> some View {
        VStack(alignment: .leading, spacing: 0) {
            Rectangle().fill(Theme(scheme).line).frame(height: 1.5)
            Button { withAnimation(.easeOut(duration: 0.15)) { open.wrappedValue.toggle() } } label: {
                HStack {
                    Image(systemName: open.wrappedValue ? "chevron.down" : "chevron.right").font(.system(size: 12, weight: .black))
                    Text(title).font(.system(size: 16, weight: .black))
                    Spacer()
                }
                .frame(minHeight: 44)
                .contentShape(Rectangle())
            }
            .buttonStyle(.plain)
            if open.wrappedValue {
                VStack(alignment: .leading, spacing: 0) { content() }.padding(.bottom, 8)
            }
        }
        .padding(.top, 4)
    }

    private func row<T: View>(_ d: Dish, @ViewBuilder trailing: () -> T) -> some View {
        let (a, b) = m.nameParts(d)
        return VStack(spacing: 0) {
            HStack(spacing: 10) {
                (Text(a) + Text(b.isEmpty ? "" : "  " + b).font(.system(size: 13)).foregroundColor(Theme(scheme).dim))
                    .font(.system(size: 15))
                    .frame(maxWidth: .infinity, alignment: .leading)
                trailing()
            }
            .padding(.vertical, 8)
            Rectangle().fill(Theme(scheme).line).frame(height: 1)
        }
    }

    private func small(_ label: String, _ action: @escaping () -> Void) -> some View {
        LineButton(label: label, size: 13, minHeight: 36, radius: 8, action: action)
    }
}

struct ToastView: View {
    let text: String?
    var body: some View {
        Group {
            if let t = text {
                Text(t)
                    .font(.system(size: 15, weight: .bold))
                    .foregroundStyle(.white)
                    .multilineTextAlignment(.center)
                    .padding(.horizontal, 16).padding(.vertical, 10)
                    .background(Capsule().fill(Theme.ink))
                    .padding(.bottom, 24)
                    .padding(.horizontal, 20)
                    .transition(.opacity)
                    .accessibilityAddTraits(.updatesFrequently)
            }
        }
        .animation(.easeInOut(duration: 0.2), value: text)
        .allowsHitTesting(false)
    }
}
