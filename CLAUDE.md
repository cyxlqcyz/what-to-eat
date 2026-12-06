# 吃什么 · What to Eat — project notes for Claude

Personal app (native SwiftUI for macOS, iOS, iPadOS; a Windows desktop app; plus the original one-page web version) by the repo owner, built for someone who moves between China and the US.
It picks a **dish** (not a restaurant), then opens the right map or delivery app for wherever the user is.

- Repo: https://github.com/cyxlqcyz/what-to-eat

## Files

| File | Role |
|---|---|
| `index.html` | The whole app: one self-contained page (HTML + CSS + JS + dish data). **Generated, don't hand-edit the data in it.** |
| `tools/app.template.html` | Source of the page; `__DATA__` is replaced with the dish JSON |
| `tools/dishes.py` | Dish list (`RAW` block) + validation + Simplified→Traditional conversion |
| `tools/dishes.json` | Build output (gitignored) |
| `apps/WhatToEat.xcodeproj` | Native app, one multiplatform SwiftUI target (iOS 17+, iPadOS, macOS 14+). Folder-synced group: new files in `apps/WhatToEat/` are picked up automatically |
| `apps/windows/` | Windows app: Tauri 2 shell around `index.html` (`npm run build` copies it to `dist/`). Built only by `.github/workflows/windows.yml` on a `windows-latest` runner |
| `apps/WhatToEat/dishes.json` | Same dish data, written by `dishes.py`, bundled into the app (tracked in git) |
| `apps/WhatToEat/*.swift` | `Model` (dish + saved state), `Regions` (region table, link apps, tz/bbox fallback), `Strings` (EN/简/繁 UI text), `AppModel` (logic, CoreLocation + CLGeocoder), `ContentView`/`Sheets`/`Theme` (UI) |

## Rebuild after any change

```
pip install opencc-python-reimplemented
cd tools && python3 dishes.py
python3 -c "s=open('app.template.html').read().replace('__DATA__',open('dishes.json').read());open('../index.html','w').write(s)"
```

`dishes.py` writes both `tools/dishes.json` (web) and `apps/WhatToEat/dishes.json` (app), so one edit feeds both. Commit the app copy.

## Native app

- Open `apps/WhatToEat.xcodeproj` in Xcode, pick a destination (My Mac / iPhone / iPad), Run.
- Signing: Automatic. The owner chose the paid Apple Developer Program (TestFlight, long-lived installs). Set the team in Signing & Capabilities (`DEVELOPMENT_TEAM` is empty in git). Bundle id `com.cyxlqcyz.whattoeat`.
- No third-party network services: region uses CoreLocation → Apple `CLGeocoder` (works in mainland China) → offline bounding boxes → time zone → manual picker. Saved state is UserDefaults key `wte-v1` (same shape as the web localStorage).
- Fonts are system (SF / PingFang), so it works offline; the web's Archivo/Noto from Google Fonts are not bundled.
- CLI build check: `xcodebuild -project apps/WhatToEat.xcodeproj -scheme WhatToEat -destination 'platform=macOS' build` (and `'generic/platform=iOS Simulator'`).

## Windows app

- Tauri 2 (WebView2) wrapping the generated `index.html`, so it gets dish edits automatically: rebuild `index.html`, then release.
- Release: push a tag `win-vX.Y.Z` (bump `version` in `apps/windows/src-tauri/tauri.conf.json` and `package.json` first). The workflow builds the NSIS `setup.exe` (per-user, no admin) + `.msi` and attaches them to a GitHub Release. Manual run from the Actions tab gives the files as a build artifact only.
- Not code-signed: SmartScreen shows "Windows protected your PC" → More info → Run anyway.
- Location: `navigator.geolocation` via WebView2 → Windows location service (needs Settings → Privacy → Location on, incl. desktop apps), then the page's own bbox / time-zone / manual fallbacks. Origin is `https://tauri.localhost` (`useHttpsScheme`), so localStorage is separate from any browser copy.
- External links: the template has a small hook that sends `http(s)` links to the default browser via `window.__TAURI__.opener` (only active inside the app).
- The owner has only a Mac, so it can't be run locally; the Linux cloud container can't compile it either (no WebKitGTK). CI is the build check.

## Dish data format (`tools/dishes.py`)

`English | 简体 | cuisine | tags | price`

| Field | Values |
|---|---|
| cuisine | `cn` Chinese · `us` American · `mx` Tex-Mex · `jp` Japanese · `kr` Korean · `sea` SE Asian · `west` Western & other |
| tags | `s` spicy · `l` light 清淡 · `h` healthy · `v` vegetarian · `g` vegan (must also have `v`) · `p` high protein · `m` halal-style · `b` good for breakfast · `B` breakfast only · `n` late-night 宵夜 |
| price | `1` cheap · `2` normal · `3` treat |

- English and Chinese names must both be unique (script asserts this).
- Traditional names come from OpenCC `s2tw` plus manual fixes in the script (面→麵, 幹炒→乾炒, 總彙→總匯, 卷→捲). **Check new Traditional names by eye.**
- Diet tags are conservative: when a common version contains meat or lard (e.g. 麻婆豆腐, 鱼香茄子), it is not tagged vegetarian.
- Current count: 247 dishes (cn 144, us 36, sea 15, mx 14, jp 14, west 14, kr 10).

## Agreed functions

1. Location from GPS → reverse geocode (BigDataCloud client API) → region; offline bounding-box fallback; then time-zone fallback; manual city picker. Any city works.
2. Language follows location: CN → 简体, HK/TW → 繁體, elsewhere → English. Both names always shown; manual Auto / 中 / EN toggle.
3. Filters: meal, spice, cuisine (multi), diet (multi, AND), price (multi). Saved in localStorage, so they act as "always on" defaults.
4. Pick with short shuffle animation; "Not this" re-roll; no repeats of last 6 picks.
5. Dine-in / Delivery buttons per region (`REG` and `A` objects in the template):

| Region | Dine-in | Delivery | Search language |
|---|---|---|---|
| US | Google Maps · Apple Maps · Yelp | DoorDash · Uber Eats | English |
| CN | 大众点评 (search if city is SH/BJ/GZ/SZ, else copy) · 高德 · Apple Maps | 美团外卖 · 饿了么 (copy name, paste) | 简体 |
| HK | OpenRice · Google Maps | foodpanda · Keeta (copy) | 繁體 |
| TW | Google Maps · Apple Maps | foodpanda (copy) · Uber Eats | 繁體 |
| JP | Tabelog · Google Maps | Uber Eats · 出前館 (copy) | English |
| KR | Naver Map · Google Maps | 배달의민족 · Coupang Eats (copy) | English |
| GB | Google Maps · Apple Maps | Deliveroo · Uber Eats · Just Eat | English |
| CA / AU | Google Maps + Yelp / Apple Maps | DoorDash · Uber Eats | English |
| Other | Google Maps · Apple Maps | Uber Eats | English |

6. Copy name, Edit tags (overrides stored per dish), Never show (hidden list with undo), My dishes (add/edit/delete), History (last 10).

## Design

Order-ticket idea (点菜小票): chili-red field, white scalloped paper ticket with the dish printed large, mustard "Pick" button. Fonts Archivo + Noto Sans SC. Light and dark themes. Phone-first; two columns from 900px.

## Open items

- 2026-12: the owner dropped web hosting. The native app is the main target; `index.html` stays as a local/preview build.
- Distribution: enroll in the Apple Developer Program, set the team, then Archive → TestFlight for iPhone/iPad; Mac can run locally or via TestFlight for macOS.
- Meituan / Ele.me links can't carry a search keyword, so they copy the dish name instead.
