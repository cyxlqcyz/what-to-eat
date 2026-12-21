# 吃什么 · What to Eat — project notes for Claude

Personal app (native SwiftUI for macOS, iOS, iPadOS; a Windows desktop app; plus the original one-page web version) by the repo owner, built for someone who moves between China and the US.
It picks a **dish** (not a restaurant), then opens the right map or delivery app for wherever the user is.

- Repo: https://github.com/cyxlqcyz/what-to-eat (public)
- Live web version: https://cyxlqcyz.github.io/what-to-eat/ (GitHub Pages, main / root, serves `index.html`)

## Files

| File | Role |
|---|---|
| `index.html` | The whole app: one self-contained page (HTML + CSS + JS + dish data). **Generated, don't hand-edit the data in it.** |
| `tools/app.template.html` | Source of the page; `__DATA__` is replaced with the dish JSON |
| `manifest.webmanifest`, `sw.js`, `icons/` | Installable PWA for the web version (relative paths, scope `/what-to-eat/`). `sw.js`: network-first for the page, cache-first for Google Fonts, nothing else cached; registered only on http(s), not in the Windows app or from file://. Icons are made from the app's `icon-ios-1024.png` (maskable one shrunk into the safe zone). Bump `CACHE` in `sw.js` only if the cached file list changes |
| `tools/dishes.py` | Dish list (`RAW` block) + validation + Simplified→Traditional conversion + writes all generated files |
| `tools/dishes.json` | Build output (gitignored) |
| `apps/WhatToEat.xcodeproj` | Native app, one multiplatform SwiftUI target (iOS 17+, iPadOS, macOS 14+). Folder-synced group: new files in `apps/WhatToEat/` are picked up automatically |
| `apps/windows/` | Windows app: Tauri 2 shell around `index.html` (`npm run build` copies it to `dist/`). Built only by `.github/workflows/windows.yml` on a `windows-latest` runner |
| `apps/WhatToEat/dishes.json` | Same dish data, written by `dishes.py`, bundled into the app (tracked in git) |
| `apps/WhatToEatTests/` | Swift unit tests (Regions, AppModel) |
| `tools/tests/` | Dish-data tests (Python) + web smoke test (Playwright) |
| `README.md` | User-facing overview, install, release steps |
| `apps/WhatToEat/*.swift` | `Model` (dish + saved state), `Regions` (region table, link apps, tz/bbox fallback), `Strings` (EN/简/繁 UI text), `AppModel` (logic, CoreLocation + CLGeocoder), `ContentView`/`Sheets`/`Theme` (UI) |

## Rebuild after any change

```
pip install opencc-python-reimplemented
python3 tools/dishes.py                          # writes index.html, tools/dishes.json, apps/WhatToEat/dishes.json
python3 -m unittest discover -s tools/tests -v   # data tests; must pass before pushing
```

`dishes.py` feeds the web page, the Windows app (it wraps `index.html`) and the native app from one edit. Commit `index.html` and the app copy of `dishes.json`.

## Tests and CI

- `tools/tests/test_dishes.py` (stdlib unittest): unique EN/简/繁 names, valid fields, 繁體 fully converted (s2tw idempotent, 麵 not 面), diet tags conservative (meat words vs `v`, egg/dairy vs `g`, seafood `f` never `v`, known lard/meat dishes like 麻婆豆腐 not `v`), generated files in sync, the "Current count" line below matches, and the web template's REG/A/CC/PRESETS tables equal `Regions.swift`. When adding a dish trips a word-list false positive (e.g. 希腊 contains 腊, 牛奶 contains 牛), add the phrase to the `*_OK` list.
- `tools/tests/web.test.mjs`: Playwright smoke test of `index.html` (offline, US/CN/TW), plus a PWA check: serves the repo under `/what-to-eat/`, asserts Chrome reports no installability errors, the service-worker scope, icons, apple-touch-icon, and that the page loads offline. `npm install --prefix tools/tests && npm test --prefix tools/tests`.
- `apps/WhatToEatTests/` (XCTest, hosted in the app, folder-synced): Regions + AppModel logic. `AppModel(defaults:)` takes a throwaway UserDefaults suite in tests.
- `.github/workflows/ci.yml`: all three suites + iOS Simulator build + universal Mac Release build, on every push/PR (macos-latest, ad-hoc signing via `CODE_SIGN_STYLE=Manual CODE_SIGN_IDENTITY=- DEVELOPMENT_TEAM=`; tests also need `ENABLE_HARDENED_RUNTIME=NO`).
- `.github/workflows/macos.yml`: Mac zip. Run from the Actions tab with a version (e.g. 1.6.1) to publish Release `mac-v1.6.1` (the workflow creates the tag), or empty for an artifact only. Tag pushes `mac-v*` also work. The cloud container can't push tags (proxy 403), so use workflow_dispatch (`gh api -X POST repos/cyxlqcyz/what-to-eat/actions/workflows/macos.yml/dispatches -f ref=main -f inputs[version]=1.6.1`).
- `.github/workflows/release.yml`: the normal release. Dispatch with version X.Y.Z → checks Mac MARKETING_VERSION and the Windows version (package.json/lock, tauri.conf.json, Cargo.toml/lock) all equal X.Y.Z, calls macos.yml + windows.yml (workflow_call) and publishes one Release `vX.Y.Z` (tag made server-side) with the Mac zip and WhatToEat-portable.exe (no Windows installer, by the owner's choice). Releases before v1.3 were deleted on 2026-12-06 when history was rewritten for going public; v1.3 is the oldest.
- **Versioning (owner rule, 2026-12-06): X.Y.Z.** Fixes and non-functional changes (CI, docs, dependencies) bump Z only; new or changed features bump Y and reset Z; X for big breaking changes. Releases up to v1.6 used X.Y; v1.6.1 is the first X.Y.Z. The version bump goes in a PR like every change.
- CI skips docs-only pushes (macOS runners are slow; minutes are free once the repo is public).

## Native app

- Open `apps/WhatToEat.xcodeproj` in Xcode, pick a destination (My Mac / iPhone / iPad), Run.
- Signing: Automatic. The owner chose the paid Apple Developer Program (TestFlight, long-lived installs). Set the team in Signing & Capabilities (`DEVELOPMENT_TEAM` is empty in git). Bundle id `com.cyxlqcyz.whattoeat`.
- No third-party network services: region uses CoreLocation → Apple `CLGeocoder` (works in mainland China) → offline bounding boxes → time zone → manual picker. Saved state is UserDefaults key `wte-v1` (same shape as the web localStorage).
- Fonts are system (SF / PingFang), so it works offline; the web's Archivo/Noto from Google Fonts are not bundled.
- CLI build check: `xcodebuild -project apps/WhatToEat.xcodeproj -scheme WhatToEat -destination 'platform=macOS' build` (and `'generic/platform=iOS Simulator'`).

## Windows app

- Tauri 2 (WebView2) wrapping the generated `index.html`, so it gets dish edits automatically: rebuild `index.html`, then release.
- Release: normally via release.yml (above). Windows-only: push a tag `win-vX.Y.Z` (bump `version` in `apps/windows/src-tauri/tauri.conf.json` and `package.json` first). The workflow builds only `WhatToEat-portable.exe` (`tauri build --no-bundle`, `bundle.active: false`; page embedded; needs WebView2 Runtime). No setup.exe / .msi: the owner dropped installers on 2026-12-06. It attaches the exe to a GitHub Release. Manual run from the Actions tab gives the files as a build artifact only.
- Not code-signed: SmartScreen shows "Windows protected your PC" → More info → Run anyway.
- Location: `navigator.geolocation` via WebView2 → Windows location service (needs Settings → Privacy → Location on, incl. desktop apps), then the page's own bbox / time-zone / manual fallbacks. Origin is `https://tauri.localhost` (`useHttpsScheme`), so localStorage is separate from any browser copy.
- External links: the template has a small hook that sends `http(s)` links to the default browser via `window.__TAURI__.opener` (only active inside the app).
- The owner has only a Mac, so it can't be run locally; the Linux cloud container can't compile it either (no WebKitGTK). CI is the build check.

## Dish data format (`tools/dishes.py`)

`English | 简体 | cuisine | tags`  (no price: removed 2026-12-06 at the owner's request, since price levels don't match across cities)

| Field | Values |
|---|---|
| cuisine | `cn` Chinese · `us` American · `mx` Tex-Mex · `jp` Japanese · `kr` Korean · `sea` SE Asian · `west` Western & other |
| tags | `s` spicy · `l` light 清淡 · `h` healthy · `v` vegetarian · `g` vegan (must also have `v`) · `p` high protein · `f` seafood 海鲜 (fish & shellfish, freshwater too) · `k` snack 小吃 · `b` good for breakfast · `B` breakfast only · `n` late-night 宵夜 · `d` drink 饮品 (no `d` = food; drinks never get `s p f k B`) · `i` served iced · `w` served hot (drinks only; every drink has `i`, `w` or both) |

- English and Chinese names must both be unique (script asserts this).
- Traditional names come from OpenCC `s2tw` plus manual fixes in the script (面→麵, 幹炒→乾炒, 總彙→總匯, 卷→捲). **Check new Traditional names by eye.**
- Diet tags are conservative: when a common version contains meat or lard (e.g. 麻婆豆腐, 鱼香茄子), it is not tagged vegetarian.
- Current count: 508 dishes (cn 342, us 64, west 30, jp 22, sea 21, mx 16, kr 13), of which 112 are drinks (tag `d`).

## Agreed functions

1. Location from GPS → reverse geocode (BigDataCloud client API) → region; offline bounding-box fallback; then time-zone fallback; manual city picker. Any city works.
2. Language follows location: CN → 简体, HK/TW → 繁體, elsewhere → English. Both names always shown; manual Auto / 中 / EN toggle.
3. Filters: type (Both / Food only / Drinks only, from tag `d`; default Both; added 2026-12-21), iced/hot for drinks (Any / Iced / Hot from tags `i`/`w`; hidden on Food only; choosing one shows only drinks), meal, spice, cuisine (multi), food tags (multi, OR: any selected tag matches; label Food/食物; 清真 halal-style tag removed 2026-12-07). No price filter (removed). Saved in localStorage, so they act as "always on" defaults.
4. Pick with short shuffle animation; "Not this" re-roll; no repeats of last 6 picks.
5. Dine-in / Delivery buttons per region (`REG` and `A` objects in the template):

| Region | Dine-in | Delivery | Search language |
|---|---|---|---|
| US | Yelp · Google Maps | DoorDash · Uber Eats | English |
| CA | Google Maps · Yelp | DoorDash · Uber Eats | English |
| AU | Google Maps · Apple Maps | Uber Eats · DoorDash | English |
| CN | 大众点评 (search if city is SH/BJ/GZ/SZ, else copy) · 高德 | 美团外卖 · 淘宝闪购 (copy name, paste) | 简体 |
| HK | OpenRice · Google Maps | foodpanda · Keeta (copy) · DoorDash · Uber Eats | 繁體 |
| TW | Google Maps · Apple Maps | foodpanda (copy) · Uber Eats · DoorDash | 繁體 |
| JP | Tabelog · Google Maps | Uber Eats · 出前館 (copy) · DoorDash | English |
| KR | Naver Map · Google Maps | 배달의민족 · Coupang Eats (copy) · DoorDash · Uber Eats | English |
| GB | Google Maps · Apple Maps | Deliveroo · Uber Eats · Just Eat · DoorDash | English |
| Other | Google Maps · Apple Maps | Uber Eats · DoorDash | English |

2026-12-06 (owner decision, later the same day): China shows exactly 大众点评 · 高德 | 美团外卖 · 淘宝闪购 (饿了么 renamed itself 淘宝闪购; key stays `ele`, copy-only link h5.ele.me). US shows exactly Yelp · Google Maps | DoorDash · Uber Eats. Every other region keeps Google Maps + DoorDash + Uber Eats after its local apps. Tests enforce all of this.

6. Copy name (button, or tap either name on the ticket to copy that name), Edit tags (overrides stored per dish), Never show (hidden list with undo), My dishes (add/edit/delete), History (last 10).

## Design

Order-ticket idea (点菜小票): chili-red field, white scalloped paper ticket with the dish printed large, mustard "Pick" button. Fonts Archivo + Noto Sans SC. Light and dark themes. Phone-first; two columns from 900px.

## Open items

- 2026-12-06: repo went public and GitHub Pages is on (main / root), so `index.html` is live at the URL above; every push to main that rebuilds it updates the site. The native apps are still the main target.
- Distribution: enroll in the Apple Developer Program, set the team, then Archive → TestFlight for iPhone/iPad; Mac can run locally or via TestFlight for macOS.
- Meituan / Ele.me links can't carry a search keyword, so they copy the dish name instead.

