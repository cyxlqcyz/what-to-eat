吃什么 · What to Eat for Windows 10 / 11.

**Install:** download `What.to.Eat_x.y.z_x64-setup.exe` and run it. It installs for your user only (no admin needed) and adds a Start menu entry. The `.msi` is the same app for managed installs.

**No install:** `WhatToEat-portable.exe` runs on its own, no setup. It needs the Microsoft Edge WebView2 Runtime (built into Windows 11 and current Windows 10; otherwise get it from Microsoft). Settings are stored in `%LOCALAPPDATA%\com.cyxlqcyz.whattoeat`.

**"Windows protected your PC":** the installer isn't code-signed, so SmartScreen warns the first time. Click **More info → Run anyway**. 安装包没有代码签名，首次运行时点“更多信息 → 仍要运行”。

**Location:** the app asks Windows for your location to pick the region and language. If Location is off (Settings → Privacy & security → Location, including "Let desktop apps access your location"), it falls back to your time zone; you can always pick a city by hand.

Works offline except for map/delivery links and the city-name lookup. Same 247 dishes as the Mac/iPhone app.
