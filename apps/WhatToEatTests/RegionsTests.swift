import XCTest
@testable import WhatToEat

final class RegionsTests: XCTestCase {
    func testBoundingBoxes() {
        let cases: [(String, Double, Double, String)] = [
            ("Shanghai", 31.23, 121.47, "CN"), ("Beijing", 39.90, 116.40, "CN"), ("Houston", 29.76, -95.37, "US"),
            ("Hong Kong", 22.30, 114.17, "HK"), ("Taipei", 25.03, 121.56, "TW"), ("Tokyo", 35.68, 139.69, "JP"),
            ("Seoul", 37.57, 126.98, "KR"), ("London", 51.51, -0.13, "GB"), ("Honolulu", 21.31, -157.86, "US"),
            ("Anchorage", 61.22, -149.90, "US"), ("Paris", 48.86, 2.35, "XX"), ("Sydney", -33.87, 151.21, "XX"),
        ]
        for (city, lat, lon, cc) in cases {
            XCTAssertEqual(Regions.fromBox(lat: lat, lon: lon), cc, city)
        }
    }

    func testEveryRegionUsesKnownApps() {
        XCTAssertEqual(Set(Regions.regions.keys), ["US", "CA", "AU", "CN", "HK", "TW", "JP", "KR", "GB", "XX"])
        for (cc, r) in Regions.regions {
            XCTAssertFalse(r.dine.isEmpty, cc)
            XCTAssertFalse(r.deliv.isEmpty, cc)
            for k in r.dine + r.deliv { XCTAssertNotNil(Regions.apps[k], "\(cc) uses unknown app \(k)") }
        }
    }

    func testRegionTableMatchesSpec() {
        // The table in CLAUDE.md.
        let spec: [String: (Lang, [String], [String])] = [
            "US": (.en, ["Yelp", "Google Maps"], ["DoorDash", "Uber Eats"]),
            "CA": (.en, ["Google Maps", "Yelp"], ["DoorDash", "Uber Eats"]),
            "AU": (.en, ["Google Maps", "Apple Maps"], ["Uber Eats", "DoorDash"]),
            "CN": (.zhs, ["大众点评", "高德地图"], ["美团外卖", "淘宝闪购"]),
            "HK": (.zht, ["OpenRice", "Google Maps"], ["foodpanda", "Keeta", "DoorDash", "Uber Eats"]),
            "TW": (.zht, ["Google Maps", "Apple Maps"], ["foodpanda", "Uber Eats", "DoorDash"]),
            "JP": (.en, ["Tabelog", "Google Maps"], ["Uber Eats", "出前館", "DoorDash"]),
            "KR": (.en, ["Naver Map", "Google Maps"], ["배달의민족", "Coupang Eats", "DoorDash", "Uber Eats"]),
            "GB": (.en, ["Google Maps", "Apple Maps"], ["Deliveroo", "Uber Eats", "Just Eat", "DoorDash"]),
            "XX": (.en, ["Google Maps", "Apple Maps"], ["Uber Eats", "DoorDash"]),
        ]
        for (cc, (lang, dine, deliv)) in spec {
            let r = Regions.regions[cc]!
            XCTAssertEqual(r.lang, lang, cc)
            XCTAssertEqual(r.dine.map { Regions.apps[$0]!.name }, dine, cc)
            XCTAssertEqual(r.deliv.map { Regions.apps[$0]!.name }, deliv, cc)
        }
    }

    func testChinaAndUSShowExactlyEthansApps() {
        XCTAssertEqual(Regions.regions["CN"]!.dine, ["dp", "amap"])
        XCTAssertEqual(Regions.regions["CN"]!.deliv, ["mt", "ele"])
        XCTAssertEqual(Regions.apps["ele"]!.name, "淘宝闪购", "饿了么 was renamed")
        XCTAssertEqual(Regions.regions["US"]!.dine, ["yelp", "gmaps"])
        XCTAssertEqual(Regions.regions["US"]!.deliv, ["dd", "ue"])
    }

    func testOtherRegionsOfferGoogleMapsDoorDashAndUberEats() {
        for (cc, r) in Regions.regions where cc != "CN" {
            XCTAssertTrue(r.dine.contains("gmaps"), cc)
            XCTAssertTrue(r.deliv.contains("dd"), cc)
            XCTAssertTrue(r.deliv.contains("ue"), cc)
        }
    }

    func testCountryMap() {
        XCTAssertEqual(Regions.countryMap["MO"], "HK")
        XCTAssertEqual(Regions.countryMap["IE"], "GB")
        XCTAssertEqual(Regions.countryMap["CN"], "CN")
        XCTAssertNil(Regions.countryMap["FR"])
        for (_, region) in Regions.countryMap { XCTAssertNotNil(Regions.regions[region]) }
    }

    func testPresetsHaveRegionsAndChineseNames() {
        XCTAssertEqual(Regions.presets.first?.city, "Houston")
        XCTAssertEqual(Regions.presets.last?.city, "Other")
        for p in Regions.presets {
            XCTAssertNotNil(Regions.regions[p.cc], p.city)
            XCTAssertNotNil(Regions.cityZh[p.city], p.city)
            XCTAssertNotNil(Regions.countryEn[p.cc], p.cc)
            XCTAssertNotNil(Regions.countryZh[p.cc], p.cc)
        }
    }

    func testDianpingCityIds() {
        XCTAssertEqual(Regions.dianpingId("Shanghai"), 1)
        XCTAssertEqual(Regions.dianpingId("上海市"), 1)
        XCTAssertEqual(Regions.dianpingId("Beijing Shi"), 2)
        XCTAssertEqual(Regions.dianpingId("Guangzhou City"), 4)
        XCTAssertEqual(Regions.dianpingId("深圳"), 7)
        XCTAssertNil(Regions.dianpingId("Hangzhou"))
        XCTAssertNil(Regions.dianpingId(""))
    }

    func testSearchURLsAreEncoded() {
        let g = Regions.apps["gmaps"]!.url("Mapo Tofu", "")!.absoluteString
        XCTAssertEqual(g, "https://www.google.com/maps/search/?api=1&query=Mapo%20Tofu")
        let y = Regions.apps["yelp"]!.url("Pho", "Houston")!.absoluteString
        XCTAssertEqual(y, "https://www.yelp.com/search?find_desc=Pho&find_loc=Houston")
        let amp = Regions.apps["ue"]!.url("Mac & Cheese", "")!.absoluteString
        XCTAssertEqual(amp, "https://www.ubereats.com/search?q=Mac%20%26%20Cheese")
        let dp = Regions.apps["dp"]!.url("麻婆豆腐", "Shanghai")!.absoluteString
        XCTAssertEqual(dp, "https://www.dianping.com/search/keyword/1/0_%E9%BA%BB%E5%A9%86%E8%B1%86%E8%85%90")
    }

    func testCopyOnlyApps() {
        XCTAssertFalse(Regions.apps["dp"]!.copyOnly("Shanghai"))
        XCTAssertTrue(Regions.apps["dp"]!.copyOnly("Hangzhou"))
        for k in ["mt", "ele", "fphk", "keeta", "fptw", "demae", "baemin", "coup", "droo", "je"] {
            XCTAssertTrue(Regions.apps[k]!.copyOnly(""), k)
        }
        for k in ["gmaps", "amaps", "yelp", "dd", "ue", "amap", "or", "tabe", "naver"] {
            XCTAssertFalse(Regions.apps[k]!.copyOnly(""), k)
        }
    }

    func testStringsHaveTheSameKeysInEveryLanguage() {
        let en = Strings.en, zhs = Strings.zhs, zht = Strings.zht
        XCTAssertEqual(Set(en.d.keys), Set(zhs.d.keys))
        XCTAssertEqual(Set(en.d.keys), Set(zht.d.keys))
        for s in [en, zhs, zht] {
            XCTAssertEqual(Set(s.cu.keys), Set(DishData.cuisines))
            XCTAssertEqual(Set(s.tg.keys), Set("slhvgpfkdiwbn".map(String.init)))
        }
    }
}
