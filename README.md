# 吃什么 · What to Eat

Can't decide what to eat? Tap **Pick** and it prints one dish on an order ticket (点菜小票). Then it opens the right map or delivery app for wherever you are, searching in the right language.

It picks a **dish**, not a restaurant: 269 Chinese, American, Tex-Mex, Japanese, Korean, SE Asian and Western dishes, each with English, 简体 and 繁體 names.

| | |
|---|---|
| **Try it** | **[cyxlqcyz.github.io/what-to-eat](https://cyxlqcyz.github.io/what-to-eat/)**: the web version, nothing to install |
| **Apps** | Mac · iPhone / iPad (SwiftUI) · Windows (Tauri) · web page |
| **Download** | [Releases](https://github.com/cyxlqcyz/what-to-eat/releases) (Mac zip, Windows exe) |
| **Status** | [![CI](https://github.com/cyxlqcyz/what-to-eat/actions/workflows/ci.yml/badge.svg)](https://github.com/cyxlqcyz/what-to-eat/actions/workflows/ci.yml) |

## What it does

- **Knows where you are.** GPS → city and country → region; offline bounding boxes and then your time zone as fallbacks; or pick a city by hand.
- **Speaks your language.** China → 简体, Hong Kong / Taiwan → 繁體, elsewhere → English. Both names are always shown, with an Auto / 中 / EN switch.
- **Filters that stick:** meal (breakfast, lunch & dinner, late-night 宵夜), spice, cuisine, and food tags (vegetarian, vegan, light, healthy, high protein, seafood, snack; picking several matches any of them). They're saved, so they act as your defaults.
- **No repeats** of your last 6 picks; "Not this" re-rolls.
- **Tap the dish name to copy it** (in the language shown), ready to paste into any app.
- **Make it yours:** edit any dish's tags, hide dishes you never want, add your own dishes, see your last 10 picks.
- **Where to get it,** by region:

| Region | Dine-in | Delivery | Searches in |
|---|---|---|---|
| US | Yelp · Google Maps | DoorDash · Uber Eats | English |
| Canada | Google Maps · Yelp | DoorDash · Uber Eats | English |
| Australia | Google Maps · Apple Maps | Uber Eats · DoorDash | English |
| China | 大众点评 · 高德 | 美团外卖 · 淘宝闪购 (formerly 饿了么) | 简体 |
| Hong Kong | OpenRice · Google Maps | foodpanda · Keeta · DoorDash · Uber Eats | 繁體 |
| Taiwan | Google Maps · Apple Maps | foodpanda · Uber Eats · DoorDash | 繁體 |
| Japan | Tabelog · Google Maps | Uber Eats · 出前館 · DoorDash | English |
| Korea | Naver Map · Google Maps | 배달의민족 · Coupang Eats · DoorDash · Uber Eats | English |
| UK | Google Maps · Apple Maps | Deliveroo · Uber Eats · Just Eat · DoorDash | English |
| Elsewhere | Google Maps · Apple Maps | Uber Eats · DoorDash | English |

China and the US show just the four apps above. Every other region also offers Google Maps, DoorDash and Uber Eats after its local apps.

Apps that can't take a search keyword (美团, 淘宝闪购, foodpanda and others) copy the dish name so you can paste it.

## Install

**Mac** (macOS 14+, Apple silicon or Intel): download `WhatToEat-macOS-*.zip` from [Releases](https://github.com/cyxlqcyz/what-to-eat/releases), unzip, move to Applications. It isn't notarized yet, so the first time go to System Settings → Privacy & Security → **Open Anyway**.

**Windows** (10 / 11): download `WhatToEat-portable.exe` from [Releases](https://github.com/cyxlqcyz/what-to-eat/releases) and double-click it. There's no installer; keep it anywhere (Desktop, a USB stick). It isn't code-signed, so SmartScreen says "Windows protected your PC": click **More info → Run anyway**. For location, turn on Settings → Privacy & security → Location, including desktop apps. It needs the Microsoft Edge WebView2 Runtime, which Windows 11 and up-to-date Windows 10 already have; if it doesn't open, install the runtime from [Microsoft](https://developer.microsoft.com/microsoft-edge/webview2/). Your filters and history are kept in `%LOCALAPPDATA%\com.cyxlqcyz.whattoeat`, not next to the exe.

**iPhone / iPad**: no App Store or TestFlight build yet; build it from Xcode (below).
Or install the web version: open the link above in Safari → Share → **Add to Home Screen**. It runs full-screen and works offline (Chrome / Edge: the install icon in the address bar).

## Repository

| Path | What |
|---|---|
| `tools/dishes.py` | The dish list (`RAW` block) and the build script |
| `tools/app.template.html` | Source of the web page; `__DATA__` becomes the dish JSON |
| `index.html` | **Generated** one-page app (HTML + CSS + JS + data). Don't edit by hand |
| `apps/WhatToEat/` | SwiftUI app for macOS, iOS, iPadOS (`apps/WhatToEat.xcodeproj`) |
| `apps/WhatToEat/dishes.json` | **Generated** dish data bundled into the app |
| `apps/WhatToEatTests/` | Swift unit tests |
| `apps/windows/` | Windows app: Tauri 2 shell around `index.html` |
| `tools/tests/` | Dish-data tests (Python) and web smoke test (Playwright) |
| `.github/workflows/` | CI and release builds (GitHub Actions) |

### Add or change a dish

Each line in `RAW` is `English | 简体 | cuisine | tags`:

| Field | Values |
|---|---|
| cuisine | `cn` Chinese · `us` American · `mx` Tex-Mex · `jp` Japanese · `kr` Korean · `sea` SE Asian · `west` Western & other |
| tags | `s` spicy · `l` light 清淡 · `h` healthy · `v` vegetarian · `g` vegan (also needs `v`) · `p` high protein · `f` seafood · `k` snack · `b` good for breakfast · `B` breakfast only · `n` late-night 宵夜 |

Traditional names are made with OpenCC (`s2tw`) plus a few fixes (面→麵 and others): check them by eye. Diet tags are conservative: if the common version has meat or lard (麻婆豆腐, 鱼香茄子), it isn't vegetarian.

Then rebuild everything (web page, app data) and run the tests:

```sh
pip install opencc-python-reimplemented
python3 tools/dishes.py                            # writes index.html and apps/WhatToEat/dishes.json
python3 -m unittest discover -s tools/tests -v     # data checks
```

Commit `index.html` and `apps/WhatToEat/dishes.json` with the change, and update the dish count in `CLAUDE.md` (a test checks it).

### Mac / iPhone / iPad app

Open `apps/WhatToEat.xcodeproj` in Xcode 16 or later, pick My Mac, an iPhone or an iPad, and Run. **⌘U** runs the unit tests. Set your team under Signing & Capabilities to run on a device (`DEVELOPMENT_TEAM` is empty in git).

From the command line:

```sh
xcodebuild test  -project apps/WhatToEat.xcodeproj -scheme WhatToEat -destination 'platform=macOS'
xcodebuild build -project apps/WhatToEat.xcodeproj -scheme WhatToEat -destination 'generic/platform=iOS Simulator'
```

The app uses no third-party services: Core Location → Apple's geocoder (works in mainland China) → offline bounding boxes → time zone → manual picker. Settings are saved in UserDefaults.

### Windows app

`apps/windows/` wraps the generated `index.html` in Tauri 2 (WebView2), so it gets dish changes automatically. To build it on Windows: `cd apps/windows && npm ci && npm run build`.

## Tests

| Suite | Checks | Run |
|---|---|---|
| Dish data (`tools/tests/test_dishes.py`) | Unique English / 简体 / 繁體 names, valid cuisine and tags; 繁體 fully converted (麵, not 面); no meat in vegetarian dishes, no egg or dairy in vegan, no pork in halal-style; `index.html` and the app's `dishes.json` match the source; web and app region tables agree; China and US app lists are exact; other regions have Google Maps, DoorDash and Uber Eats | `python3 -m unittest discover -s tools/tests -v` |
| Web page (`tools/tests/web.test.mjs`) | `index.html` loads offline, picks a real dish, shows the right language and apps for the US, China and Taiwan, filters count and persist | `npm install --prefix tools/tests && npx --prefix tools/tests playwright install chromium && npm test --prefix tools/tests` |
| Swift (`apps/WhatToEatTests/`) | Region from location and time zone, language rules, search keywords and links per region, every filter, no-repeat picking, history, hiding, editing and saved settings | ⌘U in Xcode, or `xcodebuild test` above |

## CI and releases

Every push and pull request runs the dish-data tests, the web smoke test, the Swift tests, an iOS Simulator build and a universal Mac build ([`ci.yml`](.github/workflows/ci.yml)). Releases are built by GitHub Actions too; each one has the Mac zip and `WhatToEat-portable.exe`.

Versions are **X.Y.Z**: fixes and non-functional changes (CI, docs, dependencies) bump Z, new or changed features bump Y, and X is kept for big breaking changes.

The Mac build isn't notarized and the Windows build isn't code-signed, so both show a first-launch warning (see Install).

## Privacy

No accounts, no analytics, no server of its own. Filters, history and your dishes stay on your device. Location is used only to pick the region and language:

- **Mac / iPhone / iPad:** Core Location and Apple's geocoder.
- **Web page and Windows app:** the browser's location, sent as coordinates to [BigDataCloud](https://www.bigdatacloud.com/)'s free reverse-geocoding API to get the city; it falls back to offline bounding boxes and the time zone. The web page also loads the Archivo and Noto Sans SC fonts from Google Fonts (SIL Open Font License); the native apps use system fonts.

Opening a map or delivery link takes you to that service, with its own privacy terms.

## Trademarks

Google Maps, Apple Maps, Yelp, DoorDash, Uber Eats, 大众点评, 高德, 美团, 淘宝闪购 (饿了么), OpenRice, foodpanda, Keeta, Tabelog, 出前館, Naver, 배달의민족, Coupang Eats, Deliveroo and Just Eat are trademarks of their owners. This project isn't affiliated with or endorsed by any of them; it only links to their public search pages, and uses no logos.

## License

[MIT](LICENSE). Third-party fonts (Archivo, Noto Sans SC) are under the SIL Open Font License and are loaded from Google Fonts, not included here.
