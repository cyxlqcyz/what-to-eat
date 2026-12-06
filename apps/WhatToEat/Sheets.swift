import SwiftUI

struct LocationSheet: View {
    @EnvironmentObject private var m: AppModel
    @Environment(\.dismiss) private var dismiss

    var body: some View {
        let L = m.L
        NavigationStack {
            List {
                Section {
                    Button {
                        m.useCurrentLocation()
                        dismiss()
                    } label: {
                        Label(L["gps"], systemImage: "location.fill").fontWeight(.bold)
                    }
                }
                Section(L["locSel"]) {
                    choice("auto", L["auto"] + " (GPS / " + L["vTz"] + ")")
                    ForEach(Regions.presets, id: \.city) { p in
                        choice(p.city, m.lang == .en ? p.city : (Regions.cityZh[p.city] ?? p.city))
                    }
                }
            }
            .navigationTitle(L["loc"])
            #if os(iOS)
            .navigationBarTitleDisplayMode(.inline)
            #endif
            .toolbar {
                ToolbarItem(placement: .confirmationAction) {
                    Button(L["done"]) { dismiss() }
                }
            }
        }
        .tint(Color(hex: 0xc62a1f))
        #if os(macOS)
        .frame(minWidth: 380, minHeight: 520)
        #endif
    }

    private func choice(_ value: String, _ label: String) -> some View {
        Button {
            m.setLocation(value)
        } label: {
            HStack {
                Text(label).foregroundStyle(.primary)
                Spacer()
                if m.s.loc == value { Image(systemName: "checkmark").fontWeight(.bold) }
            }
            .contentShape(Rectangle())
        }
        .buttonStyle(.plain)
    }
}

struct DishEditor: View {
    @EnvironmentObject private var m: AppModel
    @Environment(\.dismiss) private var dismiss
    let dishId: String?

    @State private var en = ""
    @State private var zh = ""
    @State private var cu = "cn"
    @State private var tags: Set<String> = []
    @State private var price = 1
    @State private var builtin = false
    @State private var isMine = false
    @State private var loaded = false

    private let tagKeys = ["s", "l", "h", "v", "g", "p", "m", "b", "n"]

    var body: some View {
        let L = m.L
        NavigationStack {
            Form {
                Section {
                    TextField(L["en"], text: $en)
                        .disabled(builtin)
                        #if os(iOS)
                        .textInputAutocapitalization(.words)
                        #endif
                    TextField(L["zh"], text: $zh)
                        .disabled(builtin)
                }
                Section {
                    Picker(L["cuS"], selection: $cu) {
                        ForEach(DishData.cuisines, id: \.self) { k in Text(L.cu[k] ?? k).tag(k) }
                    }
                    Picker(L["prL"], selection: $price) {
                        ForEach([1, 2, 3], id: \.self) { n in Text(String(repeating: m.region.cur, count: n)).tag(n) }
                    }
                    .pickerStyle(.segmented)
                }
                Section(L["tagsL"]) {
                    ForEach(tagKeys, id: \.self) { k in
                        Toggle(L.tg[k] ?? k, isOn: Binding(
                            get: { tags.contains(k) },
                            set: { on in
                                if on { tags.insert(k) } else { tags.remove(k) }
                                if k == "g" && on { tags.insert("v") }        // vegan implies vegetarian
                                if k == "v" && !on { tags.remove("g") }
                            }))
                    }
                }
                if isMine {
                    Section {
                        Button(L["del"], role: .destructive) {
                            if let id = dishId { m.deleteMine(id) }
                            dismiss()
                        }
                    }
                }
            }
            .formStyle(.grouped)
            .navigationTitle(dishId == nil ? L["edAdd"] : L["edEdit"])
            #if os(iOS)
            .navigationBarTitleDisplayMode(.inline)
            #endif
            .toolbar {
                ToolbarItem(placement: .cancellationAction) { Button(L["cancel"]) { dismiss() } }
                ToolbarItem(placement: .confirmationAction) {
                    Button(L["save"]) {
                        let t = tagKeys.filter { tags.contains($0) }.joined()
                        if m.saveDish(id: dishId, en: en, zs: zh, c: cu, tags: t, p: price) { dismiss() }
                    }
                    .fontWeight(.bold)
                }
            }
        }
        .tint(Color(hex: 0xc62a1f))
        #if os(macOS)
        .frame(minWidth: 440, minHeight: 600)
        #endif
        .onAppear(perform: load)
    }

    private func load() {
        guard !loaded else { return }
        loaded = true
        guard let id = dishId, let d = m.byId(id) else { return }
        builtin = !d.mine
        isMine = d.mine
        en = d.en
        zh = d.mine ? d.zs : m.zhOf(d)
        cu = d.c
        price = d.p
        var t = Set(d.t.map { String($0) })
        if t.contains("B") { t.remove("B"); t.insert("b") }
        tags = t
    }
}
