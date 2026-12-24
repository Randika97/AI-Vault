---
type: tool
name: "BatteryHub"
category: "Open Source & Self-Hosted"
category_id: "opensource-selfhost"
tool_type: "app"
url: "https://github.com/krisgfx9/Wireless-Device-Battery-Monitor"
repo: "krisgfx9/Wireless-Device-Battery-Monitor"
status: "reviewed"
description: "Tiny open-source C++ Windows app that shows battery levels of wireless mice, headsets, keyboards, controllers and phones on the taskbar."
tags:
  - "tool"
  - "category/opensource-selfhost"
  - "windows"
  - "taskbar"
  - "battery"
  - "peripherals"
  - "desktop-utility"
  - "open-source"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# BatteryHub

> [!summary] BatteryHub (formerly Wireless Battery, repo Wireless-Device-Battery-Monitor) is a tiny open-source C++/Win32 app that shows the battery levels of your wireless mouse, headset, keyboard, controller and phone right on the Windows taskbar.

## What it does
- Draws a small widget next to the notification area, such as `30%` for a headset and `93%` for a mouse, with red numbers at 20% or less, a blue bolt while charging, and dimmed text for a last-known reading from a sleeping device. A tray-icon mode is also available.
- Reads devices directly through built-in vendor drivers for Logitech, Razer, SteelSeries, Corsair, HyperX, Glorious, Jabra, JBL, PlayStation and Xbox controllers, Samsung Galaxy Buds and more, plus any Bluetooth device Windows knows a level for, Android phones linked through Phone Link, and headsets supported by the bundled HeadsetControl helper.
- Sends only read-only battery queries; the one exception is opt-in headset settings sent through HeadsetControl when you click them.
- Adds optional extras: smart battery alerts, battery history and insights, a Now Playing strip with media buttons, a per-app volume mixer, a microphone mute tray icon, and disconnecting idle Bluetooth controllers to save their battery.
- Offers a command line: `--list`, `--json` and `--text` for scripts and status bars such as YASB, `--dump` to list device IDs for support requests, `--demo` and `--quit`. It also keeps a `status.json` file up to date for status bars.
- Checks GitHub for signed updates and only installs one after you click, verifying a checksum list signed with the maintainer's key.

## Best for
- Checking the battery of wireless peripherals without installing several heavy vendor apps (Logitech G Hub, Razer Synapse, iCUE and similar).
- Gamers with wireless headsets and controllers who want low-battery warnings on the taskbar.
- Feeding device battery levels into custom status bars or scripts through the JSON output.

## Quick start
Download `BatteryHub-Setup-<version>.exe` from the latest release and run it (the default per-user install needs no admin rights), or use the portable zip.

With Scoop:

```powershell
scoop bucket add batteryhub https://git.krisgfx.com/krisgfx/Wireless-Device-Battery-Monitor
scoop install batteryhub
```

First run from the command line:

```powershell
BatteryHub.exe --list   # print every device and its battery level, then exit
BatteryHub.exe --dump   # show device IDs if something is missing
```

## Things to know
- Windows 10 and 11. A Linux build (GTK4 tray icon, `wireless-battery` binary) also exists but lacks some readers, such as AirPods and Phone Link.
- Very light: about 350 KB and roughly 2 MB of RAM, with no runtime and no background service.
- The exe is not code-signed, so SmartScreen may warn on first run ("More info", then "Run anyway").
- Support depends on the exact model and receiver ID, not the brand; the README has a long supported-devices table and a Limitations section listing receivers that cannot report battery. Reading unknown devices is experimental and off by default.
- Licensed GPL-3.0-or-later. Actively maintained, with frequent releases and many hardware-tested devices.
- Not an AI tool; it is a Windows desktop utility.
- Added from a direct link; no reel source was recorded.

## Repo facts
<!-- repo-facts:start -->
- Repo: [krisgfx9/Wireless-Device-Battery-Monitor](https://github.com/krisgfx9/Wireless-Device-Battery-Monitor) · C++ · GPL-3.0
- Stars: 8,383 · Forks: 677 · Open issues: 1,094
- Topics: krispy-tools
- Last push: 2026-12-24
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links
- GitHub: https://github.com/krisgfx9/Wireless-Device-Battery-Monitor
- Releases: https://github.com/krisgfx9/Wireless-Device-Battery-Monitor/releases/latest
- Requested devices list: https://krisgfx.com/tools/#requested

## Related
- Category: [[Open Source & Self-Hosted]]
- See also: [[Win-Lite]] (another Windows utility in the vault)
- See also: [[Reclaim]] (another Windows utility in the vault)
