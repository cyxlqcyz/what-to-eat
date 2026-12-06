# 吃什么 · What to Eat

Can't decide what to eat? Tap **Pick** and it prints one dish on an order ticket (点菜小票). Then it opens the right map or delivery app for wherever you are, searching in the right language.

It picks a **dish**, not a restaurant: 247 Chinese, American, Tex-Mex, Japanese, Korean, SE Asian and Western dishes, each with English, 简体 and 繁體 names.

| | |
|---|---|
| **Apps** | Mac · iPhone / iPad (SwiftUI) · Windows (Tauri) · one-page web build |
| **Download** | [Releases](https://github.com/cyxlqcyz/what-to-eat/releases) (Mac zip, Windows installer or portable exe) |
| **Status** | [![CI](https://github.com/cyxlqcyz/what-to-eat/actions/workflows/ci.yml/badge.svg)](https://github.com/cyxlqcyz/what-to-eat/actions/workflows/ci.yml) |

## What it does

- **Knows where you are.** GPS → city and country → region; offline bounding boxes and then your time zone as fallbacks; or pick a city by hand.
- **Speaks your language.** China → 简体, Hong Kong / Taiwan → 繁體, elsewhere → English. Both names are always shown, with an Auto / 中 / EN switch.
- **Filters that stick:** meal (breakfast, lunch & dinner, late-night 宵夜), spice, cuisine, and diet (vegetarian, vegan, light, healthy, high protein, halal-style). They're saved, so they act as your defaults.
- **No repeats** of your last 6 picks; "Not this" re-rolls.
- **Make it yours:** edit any dish's tags, hide dishes you never want, add your own dishes, see your last 10 picks.
- **Where to get it,** by region:

| Region | Dine-in | Delivery | Searches in |
|---|---|---|---|
| US | Google Maps · Apple Maps · Yelp | DoorDash · Uber Eats | English |
| Canada | Google Maps · Yelp | DoorDash · Uber Eats | English |
| Australia | Google Maps · Apple Maps | Uber Eats · DoorDash | English |
| China | 大众点评 · 高德 · Apple Maps · Google Maps | 美团外卖 · 饿了么 · DoorDash · Uber Eats | 简体 |
| Hong Kong | OpenRice · Google Maps | foodpanda · Keeta · DoorDash · Uber Eats | 繁體 |
| Taiwan | Google Maps · Apple Maps | foodpanda · Uber Eats · DoorDash | 繁體 |
| Japan | Tabelog · Google Maps | Uber Eats · 出前館 · DoorDash | English |
| Korea | Naver Map · Google Maps | 배달의민족 · Coupang Eats · DoorDash · Uber Eats | English |
| UK | Google Maps · Apple Maps | Deliveroo · Uber Eats · Just Eat · DoorDash | English |
| Elsewhere | Google Maps · Apple Maps | Uber Eats · DoorDash | English |

Every region offers Google Maps, DoorDash and Uber Eats; local apps come first (Google is blocked in mainland China, and DoorDash / Uber Eats don't deliver there, but they're kept for planning ahead).

Apps that can't take a search keyword (美团, 饿了么, foodpanda and others) copy the dish name so you can paste it.

## Install

**Mac** (macOS 14+, Apple silicon or Intel): download `WhatToEat-macOS-*.zip` from [Releases](https://github.com/cyxlqcyz/what-to-eat/releases), unzip, move to Applications. It isn't notarized yet, so the first time go to System Settings → Privacy & Security → **Open Anyway**.

**Windows** (10 / 11): download the `…_x64-setup.exe` from [Releases](https://github.com/cyxlqcyz/what-to-eat/releases) and run it (per-user, no admin). It isn't code-signed, so SmartScreen says "Windows protected your PC": click **More info → Run anyway**. For location, turn on Settings → Privacy & security → Location, including desktop apps.

**Windows, no install:** download `WhatToEat-portable.exe` instead and run it from anywhere (Desktop, a USB stick). Same app, nothing installed and no Start menu entry. It needs the Microsoft Edge WebView2 Runtime, which Windows 11 and up-to-date Windows 10 already have; if it doesn't open, install the runtime from [Microsoft](https://developer.microsoft.com/microsoft-edge/webview2/). Your filters and history are kept in `%LOCALAPPDATA%\com.cyxlqcyz.whattoeat`, not next to the exe.

**iPhone / iPad**: build from Xcode for now (below). TestFlight comes once the Apple Developer Program membership is active.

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
| `.github/workflows/` | CI and release builds |

### Add or change a dish

Each line in `RAW` is `English | 简体 | cuisine | tags`:

| Field | Values |
|---|---|
| cuisine | `cn` Chinese · `us` American · `mx` Tex-Mex · `jp` Japanese · `kr` Korean · `sea` SE Asian · `west` Western & other |
| tags | `s` spicy · `l` light 清淡 · `h` healthy · `v` vegetarian · `g` vegan (also needs `v`) · `p` high protein · `m` halal-style · `b` good for breakfast · `B` breakfast only · `n` late-night 宵夜 |

Traditional names are made with OpenCC (`s2tw`) plus a few fixes (面→麵 and others): check them by eye. Diet tags are conservative: if the common version has meat or lard (麻婆豆腐, 鱼香茄子), it isn't vegetarian.

Then rebuild everything (web page, app data) and run the tests:

```sh
pip install opencc-python-reimplemented
python3 tools/dishes.py                            # writes index.html and apps/WhatToEat/dishes.json
python3 -m unittest discover -s tools/tests -v     # data checks
```

Commit `index.html` and `apps/WhatToEat/dishes.json` with the change. Update the dish count in `CLAUDE.md` too (a test checks it).

### Mac / iPhone / iPad app

Open `apps/WhatToEat.xcodeproj` in Xcode 16 or later, pick My Mac, an iPhone or an iPad, and Run. **⌘U** runs the unit tests. Set your team under Signing & Capabilities to run on a device (`DEVELOPMENT_TEAM` is empty in git).

From the command line:

```sh
xcodebuild test  -project apps/WhatToEat.xcodeproj -scheme WhatToEat -destination 'platform=macOS'
xcodebuild build -project apps/WhatToEat.xcodeproj -scheme WhatToEat -destination 'generic/platform=iOS Simulator'
```

The app uses no third-party services: Core Location → Apple's geocoder (works in mainland China) → offline bounding boxes → time zone → manual picker. Settings are saved in UserDefaults.

### Windows app

`apps/windows/` wraps the generated `index.html` in Tauri 2 (WebView2), so it gets dish changes automatically. It's built on GitHub's Windows runners only (see below). Locally on Windows: `cd apps/windows && npm ci && npm run build`.

## Tests

| Suite | Checks | Run |
|---|---|---|
| Dish data (`tools/tests/test_dishes.py`) | Unique English / 简体 / 繁體 names, valid cuisine and tags; 繁體 fully converted (麵, not 面); no meat in vegetarian dishes, no egg or dairy in vegan, no pork in halal-style; `index.html` and the app's `dishes.json` match the source; web and app region tables agree; every region has Google Maps, DoorDash and Uber Eats | `python3 -m unittest discover -s tools/tests -v` |
| Web page (`tools/tests/web.test.mjs`) | `index.html` loads offline, picks a real dish, shows the right language and apps for the US, China and Taiwan, filters count and persist | `npm install --prefix tools/tests && npx --prefix tools/tests playwright install chromium && npm test --prefix tools/tests` |
| Swift (`apps/WhatToEatTests/`) | Region from location and time zone, language rules, search keywords and links per region, every filter, no-repeat picking, history, hiding, editing and saved settings | ⌘U in Xcode, or `xcodebuild test` above |

## GitHub Actions

| Workflow | When | Does |
|---|---|---|
| **CI** (`ci.yml`) | Every push and pull request (not docs-only) | Dish-data tests · web smoke test · Swift tests on macOS · iOS Simulator build · universal Mac Release build |
| **Mac app** (`macos.yml`) | Run it from the Actions tab, or push a tag `mac-vX.Y` | Universal Mac app, ad-hoc signed, zipped. With a version (or tag) it publishes a GitHub Release `mac-vX.Y`; without, the zip is a downloadable build artifact |
| **Release** (`release.yml`) | Run it from the Actions tab with a version (e.g. `1.2`) | Builds both apps and publishes one GitHub Release `v1.2` with the Mac zip, Windows installer, `.msi` and portable `.exe` |
| **Windows app** (`windows.yml`) | Run it from the Actions tab, or push a tag `win-vX.Y.Z` | Windows `setup.exe` + `.msi` + `WhatToEat-portable.exe`. With a tag it publishes a GitHub Release; from the Actions tab the files are a build artifact |

### Releasing

1. Bump the version everywhere: `MARKETING_VERSION` in the Xcode project, and `version` (as `X.Y.0`) in `apps/windows/package.json`, `apps/windows/src-tauri/tauri.conf.json` and `apps/windows/src-tauri/Cargo.toml`. Push.
2. Actions → **Release** → Run workflow → type the version (e.g. `1.2`). It checks the versions match, builds Mac and Windows, and publishes Release `v1.2` with all the files.

Single-platform builds still work: **Mac app** with a version publishes `mac-vX.Y`; a `win-vX.Y.Z` tag publishes a Windows-only release.

The Mac build isn't notarized and the Windows build isn't code-signed, so both show a first-launch warning (see Install). Notarized Mac and TestFlight builds come with the Apple Developer Program.

## Privacy

No accounts, no analytics, no server of its own. Filters, history and your dishes stay on your device. Location is used only to pick the region and language:

- **Mac / iPhone / iPad:** Core Location and Apple's geocoder.
- **Web page and Windows app:** the browser's location, sent as coordinates to [BigDataCloud](https://www.bigdatacloud.com/)'s free reverse-geocoding API to get the city; it falls back to offline bounding boxes and the time zone. The web page also loads the Archivo and Noto Sans SC fonts from Google Fonts (SIL Open Font License); the native apps use system fonts.

Opening a map or delivery link takes you to that service, with its own privacy terms.

## Trademarks

Google Maps, Apple Maps, Yelp, DoorDash, Uber Eats, 大众点评, 高德, 美团, 饿了么, OpenRice, foodpanda, Keeta, Tabelog, 出前館, Naver, 배달의민족, Coupang Eats, Deliveroo and Just Eat are trademarks of their owners. This project isn't affiliated with or endorsed by any of them; it only links to their public search pages, and uses no logos.

## License

[MIT](LICENSE). Third-party fonts (Archivo, Noto Sans SC) are under the SIL Open Font License and are loaded from Google Fonts, not included here.
