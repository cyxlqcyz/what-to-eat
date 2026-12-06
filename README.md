# 吃什么 · What to Eat

An app for Mac, iPhone and iPad (SwiftUI, in `apps/`), Windows (Tauri, in `apps/windows/`) and a one-page web version (`index.html`) that picks a dish for you, then opens the right map or delivery app for where you are.

- **247 dishes** at dish level (烤鱼, Buffalo Wings, 小笼包, Brisket…) in English, 简体 and 繁體
- **Location-aware**: GPS picks your region and language (US, China, Hong Kong, Taiwan, Japan, Korea, UK, Canada, Australia, plus a default for anywhere else); falls back to time zone
- **Dine-in / Delivery** buttons: Google Maps, Apple Maps, Yelp, DoorDash, Uber Eats in the US; 大众点评, 高德, 美团, 饿了么 in China; and local apps elsewhere
- **Filters**: meal, spice, cuisine, diet (light, healthy, vegetarian, vegan, high protein, halal-style), price
- Re-roll, no repeats of your last 6 picks, hide dishes, add your own, edit tags, history. Everything is saved on your phone.

## Run the app
1. Open `apps/WhatToEat.xcodeproj` in Xcode.
2. Signing & Capabilities → pick your team.
3. Choose My Mac, an iPhone or an iPad, then Run. Allow location when asked.

## Windows
Download the `setup.exe` from [Releases](https://github.com/cyxlqcyz/what-to-eat/releases) and run it. It isn't code-signed, so Windows SmartScreen warns the first time: **More info → Run anyway**. To publish a new build, push a tag such as `win-v1.0.1`; GitHub Actions builds the installer on Windows and attaches it to the release.

## Edit the dish list
Dishes live in `tools/dishes.py`. After editing, rebuild (this also refreshes `apps/WhatToEat/dishes.json` for the app):

```
pip install opencc-python-reimplemented
cd tools && python3 dishes.py
python3 -c "s=open('app.template.html').read().replace('__DATA__',open('dishes.json').read());open('../index.html','w').write(s)"
```

Diet tags are a best guess; recipes vary by restaurant.
