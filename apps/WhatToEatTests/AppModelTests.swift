import XCTest
@testable import WhatToEat

final class AppModelTests: XCTestCase {
    private var suite: String!
    private var defaults: UserDefaults!
    private var m: AppModel!

    override func setUp() {
        super.setUp()
        suite = "wte-tests-\(UUID().uuidString)"
        defaults = UserDefaults(suiteName: suite)!
        m = AppModel(defaults: defaults)
    }

    override func tearDown() {
        defaults.removePersistentDomain(forName: suite)
        super.tearDown()
    }

    private func dish(_ en: String) -> Dish { DishData.builtIn.first { $0.en == en }! }

    // MARK: Data

    func testBuiltInDishesLoad() {
        XCTAssertGreaterThan(DishData.builtIn.count, 200)
        XCTAssertEqual(Set(DishData.builtIn.map(\.id)).count, DishData.builtIn.count)
        let mapo = dish("Mapo Tofu")
        XCTAssertEqual(mapo.zs, "麻婆豆腐")
        XCTAssertEqual(mapo.c, "cn")
        XCTAssertTrue(mapo.has("s"))
        XCTAssertFalse(mapo.has("v"))
    }

    // MARK: Region and language

    func testShanghaiUsesSimplifiedChinese() {
        m.setLocation("Shanghai")
        XCTAssertEqual(m.geo.cc, "CN")
        XCTAssertEqual(m.geo.via, .manual)
        XCTAssertEqual(m.lang, .zhs)
        XCTAssertEqual(m.queryOf(dish("Mapo Tofu")), "麻婆豆腐")
        XCTAssertEqual(m.nameParts(dish("Mapo Tofu")).0, "麻婆豆腐")
        XCTAssertEqual(m.nameParts(dish("Mapo Tofu")).1, "Mapo Tofu")
        XCTAssertEqual(m.cityLabel, "上海")
    }

    func testHoustonUsesEnglish() {
        m.setLocation("Houston")
        XCTAssertEqual(m.geo.cc, "US")
        XCTAssertEqual(m.lang, .en)
        XCTAssertEqual(m.queryOf(dish("Mapo Tofu")), "Mapo Tofu")
        XCTAssertEqual(m.nameParts(dish("Mapo Tofu")).1, "麻婆豆腐")
        XCTAssertEqual(m.cityLabel, "Houston")
    }

    func testTaipeiAndHongKongUseTraditional() {
        let noodles = dish("Dan Dan Noodles")
        for city in ["Taipei", "Hong Kong"] {
            m.setLocation(city)
            XCTAssertEqual(m.lang, .zht, city)
            XCTAssertEqual(m.queryOf(noodles), "擔擔麵", city)
            XCTAssertEqual(m.zhOf(noodles), "擔擔麵", city)
        }
    }

    func testOtherPlacesUseEnglish() {
        for city in ["Tokyo", "Seoul", "London", "Toronto", "Sydney", "Other"] {
            m.setLocation(city)
            XCTAssertEqual(m.lang, .en, city)
        }
        m.setLocation("Other")
        XCTAssertEqual(m.geo.cc, "XX")
        XCTAssertEqual(m.geo.city, "")
        XCTAssertEqual(m.cityLabel, "Elsewhere")
    }

    func testManualLanguageToggle() {
        m.setLocation("Houston")
        m.s.lang = "zh"
        XCTAssertEqual(m.lang, .zhs)
        XCTAssertEqual(m.cityLabel, "休斯顿")
        // Search keyword still follows the place, not the UI language.
        XCTAssertEqual(m.queryOf(dish("Mapo Tofu")), "Mapo Tofu")

        m.setLocation("Taipei")
        XCTAssertEqual(m.lang, .zht)

        m.setLocation("Shanghai")
        m.s.lang = "en"
        XCTAssertEqual(m.lang, .en)
        XCTAssertEqual(m.queryOf(dish("Mapo Tofu")), "麻婆豆腐")
    }

    func testRecentGPSFixIsUsed() {
        m.s.loc = "auto"
        m.s.geo = SavedGeo(cc: "CN", city: "Shanghai", t: Date())
        m.applyLoc()
        XCTAssertEqual(m.geo, GeoState(cc: "CN", city: "Shanghai", via: .gps))

        m.s.geo = SavedGeo(cc: "CN", city: "Shanghai", t: Date().addingTimeInterval(-7 * 3600))
        m.applyLoc()
        XCTAssertEqual(m.geo.via, .tz, "a fix older than 6 hours falls back to the time zone")
    }

    // MARK: Links

    func testLinksFollowRegionAndMode() {
        m.setLocation("Shanghai")
        m.s.mode = "dine"
        XCTAssertEqual(m.links().map(\.id), ["dp", "amap"])
        XCTAssertTrue(m.links().allSatisfy { $0.url == nil }, "no URLs before a dish is picked")
        m.s.mode = "deliv"
        XCTAssertEqual(m.links().map(\.id), ["mt", "ele"])

        m.setLocation("Houston")
        m.s.mode = "deliv"
        XCTAssertEqual(m.links().map(\.id), ["dd", "ue"])
        m.s.mode = "dine"
        XCTAssertEqual(m.links().map(\.id), ["yelp", "gmaps"])
    }

    func testLinksAfterPick() {
        m.setLocation("Shanghai")
        m.s.cui = ["cn"]
        m.pick(reduceMotion: true)
        let d = m.current!
        let dp = m.links().first { $0.id == "dp" }!
        XCTAssertFalse(dp.copyOnly, "Shanghai has a 大众点评 city id")
        XCTAssertTrue(dp.url!.absoluteString.hasPrefix("https://www.dianping.com/search/keyword/1/0_"))
        XCTAssertTrue(dp.subtitle.contains(d.zs))
    }

    // MARK: Filters

    func testNoFiltersMeansEveryDish() {
        XCTAssertEqual(m.pool.count, DishData.builtIn.count)
    }

    func testMealFilter() {
        m.s.meal = "bfast"
        XCTAssertFalse(m.pool.isEmpty)
        XCTAssertTrue(m.pool.allSatisfy { $0.has("b") || $0.has("B") })
        m.s.meal = "main"
        XCTAssertTrue(m.pool.allSatisfy { !$0.has("B") })
        XCTAssertTrue(m.pool.contains { $0.has("b") }, "dishes good for breakfast also count as meals")
        m.s.meal = "late"
        XCTAssertTrue(m.pool.allSatisfy { $0.has("n") })
    }

    func testSpiceFilter() {
        m.s.spice = "hot"
        XCTAssertTrue(m.pool.allSatisfy { $0.has("s") })
        let hot = m.pool.count
        m.s.spice = "mild"
        XCTAssertTrue(m.pool.allSatisfy { !$0.has("s") })
        XCTAssertEqual(hot + m.pool.count, DishData.builtIn.count)
    }

    func testFoodOrDrinkFilter() {
        let drinks = DishData.builtIn.filter { $0.has("d") }.count
        XCTAssertGreaterThan(drinks, 0)
        m.s.kind = "drink"
        XCTAssertEqual(m.pool.count, drinks)
        XCTAssertTrue(m.pool.allSatisfy { $0.has("d") })
        m.s.kind = "food"
        XCTAssertEqual(m.pool.count, DishData.builtIn.count - drinks)
        XCTAssertTrue(m.pool.allSatisfy { !$0.has("d") })
        m.resetFilters()
        XCTAssertEqual(m.s.kind, "any")
        XCTAssertEqual(m.pool.count, DishData.builtIn.count)
    }

    func testIcedOrHotFilter() {
        let drinks = DishData.builtIn.filter { $0.has("d") }
        XCTAssertTrue(drinks.allSatisfy { $0.has("i") || $0.has("w") }, "every drink is iced, hot or both")
        m.s.temp = "iced"
        XCTAssertEqual(m.pool.count, drinks.filter { $0.has("i") }.count)
        XCTAssertTrue(m.pool.allSatisfy { $0.has("d") && $0.has("i") })
        m.s.temp = "hot"
        XCTAssertEqual(m.pool.count, drinks.filter { $0.has("w") }.count)
        m.s.kind = "food"
        XCTAssertEqual(m.pool.count, DishData.builtIn.count - drinks.count, "ignored for Food only")
        m.resetFilters()
        XCTAssertEqual(m.s.temp, "any")
    }

    func testCuisineFilterIsOr() {
        m.s.cui = ["jp", "kr"]
        XCTAssertTrue(m.pool.allSatisfy { ["jp", "kr"].contains($0.c) })
        XCTAssertEqual(m.pool.count, DishData.builtIn.filter { $0.c == "jp" || $0.c == "kr" }.count)
    }

    func testFoodTagFilterIsOr() {
        m.s.diet = ["f", "k"]
        XCTAssertFalse(m.pool.isEmpty)
        XCTAssertTrue(m.pool.allSatisfy { $0.has("f") || $0.has("k") })
        XCTAssertEqual(m.pool.count, DishData.builtIn.filter { $0.has("f") || $0.has("k") }.count)
        XCTAssertTrue(m.pool.contains { $0.has("f") && !$0.has("k") })
    }

    func testFiltersCombineAndReset() {
        m.s.meal = "late"; m.s.spice = "hot"; m.s.cui = ["cn"]
        XCTAssertTrue(m.pool.allSatisfy { $0.has("n") && $0.has("s") && $0.c == "cn" })
        m.resetFilters()
        XCTAssertEqual(m.pool.count, DishData.builtIn.count)
    }

    func testImpossibleFiltersGiveEmptyPoolAndNoPick() {
        m.s.diet = ["g"]
        m.s.spice = "hot"
        m.s.cui = ["kr"]
        XCTAssertTrue(m.pool.isEmpty)
        m.pick(reduceMotion: true)
        XCTAssertNil(m.current)
    }

    // MARK: Picking, hiding, history

    func testPickComesFromPoolAndIsLogged() {
        m.s.cui = ["mx"]
        m.pick(reduceMotion: true)
        let d = m.current!
        XCTAssertEqual(d.c, "mx")
        XCTAssertEqual(m.s.hist.first?.id, d.id)
        XCTAssertEqual(m.s.no, 1)
    }

    func testNoRepeatOfLastSixPicks() {
        m.s.cui = ["kr"] // small pool, more than 6 dishes
        let size = m.pool.count
        XCTAssertGreaterThan(size, 6)
        for _ in 0..<60 {
            let recent = Set(m.s.hist.prefix(6).map(\.id))
            m.pick(reduceMotion: true)
            XCTAssertFalse(recent.contains(m.current!.id))
        }
        XCTAssertEqual(m.s.hist.count, 10, "history keeps the last 10")
    }

    func testTinyPoolStillPicks() {
        m.s.hidden = DishData.builtIn.map(\.id).filter { $0 != "Mapo Tofu" }
        m.pick(reduceMotion: true)
        XCTAssertEqual(m.current?.id, "Mapo Tofu")
        m.pick(reduceMotion: true)
        XCTAssertEqual(m.current?.id, "Mapo Tofu")
    }

    func testHideAndUnhide() {
        m.s.cui = ["kr"]
        m.pick(reduceMotion: true)
        let id = m.current!.id
        m.hideCurrent()
        XCTAssertNil(m.current)
        XCTAssertTrue(m.s.hidden.contains(id))
        XCTAssertFalse(m.pool.contains { $0.id == id })
        m.unhide(id)
        XCTAssertTrue(m.pool.contains { $0.id == id })
    }

    func testCopyingANameShowsCopied() {
        m.setLocation("Shanghai")
        m.copy("麻婆豆腐")
        XCTAssertEqual(m.toast, "已复制 · 麻婆豆腐")
    }

    // MARK: Editing

    func testEditBuiltInStoresOverride() {
        XCTAssertTrue(m.saveDish(id: "Mapo Tofu", en: "", zs: "", c: "cn", tags: "sg"))
        let o = m.s.over["Mapo Tofu"]!
        XCTAssertEqual(o.t, "sgv", "vegan adds vegetarian")
        let d = m.byId("Mapo Tofu")!
        XCTAssertTrue(d.has("v"))
        XCTAssertEqual(d.zs, "麻婆豆腐", "names of built-in dishes don't change")
        m.s.diet = ["v"]
        XCTAssertTrue(m.pool.contains { $0.id == "Mapo Tofu" })
    }

    func testBreakfastOnlyStaysBreakfastOnly() {
        XCTAssertTrue(m.saveDish(id: "Jianbing", en: "", zs: "", c: "cn", tags: "b"))
        XCTAssertEqual(m.s.over["Jianbing"]?.t, "B")
    }

    func testMyDishesAddEditDelete() {
        XCTAssertFalse(m.saveDish(id: nil, en: "  ", zs: "", c: "cn", tags: ""), "needs a name")
        XCTAssertTrue(m.s.mine.isEmpty)

        XCTAssertTrue(m.saveDish(id: nil, en: "Mom's Noodles", zs: "妈妈面", c: "cn", tags: "l"))
        XCTAssertEqual(m.s.mine.count, 1)
        let id = "m:" + m.s.mine[0].k
        XCTAssertEqual(m.byId(id)?.en, "Mom's Noodles")
        XCTAssertTrue(m.byId(id)!.mine)
        XCTAssertEqual(m.pool.count, DishData.builtIn.count + 1)

        XCTAssertTrue(m.saveDish(id: id, en: "Mom's Noodles", zs: "妈妈的面", c: "cn", tags: "h"))
        XCTAssertEqual(m.s.mine.count, 1)
        XCTAssertEqual(m.byId(id)?.zs, "妈妈的面")
        XCTAssertEqual(m.byId(id)?.t, "h")

        m.deleteMine(id)
        XCTAssertNil(m.byId(id))
    }

    // MARK: Saved state

    func testSettingsPersistAcrossLaunches() {
        m.s.cui = ["jp"]
        m.s.lang = "en"
        m.setLocation("Tokyo")
        let again = AppModel(defaults: defaults)
        XCTAssertEqual(again.s.cui, ["jp"])
        XCTAssertEqual(again.s.lang, "en")
        XCTAssertEqual(again.geo.cc, "JP")
    }

    func testSettingsDecodeTolerantly() throws {
        // "price" is from older versions: it must be ignored, not break loading.
        let json = #"{"lang":"zh","cui":["cn"],"price":[1,2],"somethingNew":true,"meal":42,"mine":[{"k":"a","en":"X","zs":"","c":"cn","t":"","p":2}],"over":{"Mapo Tofu":{"c":"cn","t":"s","p":1}}}"#
        let s = try JSONDecoder().decode(Settings.self, from: Data(json.utf8))
        XCTAssertEqual(s.lang, "zh")
        XCTAssertEqual(s.cui, ["cn"])
        XCTAssertEqual(s.mine.first?.en, "X", "old saved dishes with a price still load")
        XCTAssertEqual(s.over["Mapo Tofu"]?.t, "s")
        XCTAssertEqual(s.meal, "any", "a bad value falls back to the default")
        XCTAssertEqual(s.loc, "auto")
        XCTAssertTrue(s.hidden.isEmpty)
    }
}
