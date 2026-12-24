---
type: tool
name: "net-merge"
category: "Open Source & Self-Hosted"
category_id: "opensource-selfhost"
tool_type: "app"
url: "https://github.com/net-merge/net-merge"
repo: "net-merge/net-merge"
status: "reviewed"
description: "Free app that combines Wi-Fi, Ethernet and phone hotspots at once so multi-connection downloads get the speed of every link added up."
tags:
  - "tool"
  - "category/opensource-selfhost"
  - "networking"
  - "bandwidth"
  - "connection-bonding"
  - "tray-app"
  - "go"
  - "cross-platform"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# net-merge

> [!summary] net-merge is a free desktop and Android app that combines all your internet connections (Wi-Fi, Ethernet, phone hotspots) at once, spreading new connections across them so multi-connection downloads get the combined speed.

## What it does
- It creates a virtual network adapter and assigns each new TCP or UDP connection (IPv4 and IPv6) to one of your links, so apps that open many connections, like Steam, browsers, download managers and torrents, use all links together. No proxy setup, account, server or VPN is needed.
- Faster links get more connections, and a link with no internet gets none until it recovers; it auto-pauses when fewer than two connections work and resumes by itself.
- A tray or menu-bar icon shows per-adapter and total speed, lets you cap a link (also `net-merge limit "Ethernet 2" 25`), and offers Game Mode, which keeps new connections off a link carrying a game or voice call.
- It recognises iPhone hotspots and reduces their load at no speed cost, with an optional "Cool Down Phone" mode to stop the phone overheating.
- Key commands: `net-merge tray`, `net-merge on|off`, `net-merge status`, `net-merge list`, `net-merge internet-check`, `net-merge autostart on`, `net-merge socks` (a per-app SOCKS5 proxy on 127.0.0.1:1080) and `net-merge cleanup`.
- If it crashes your internet keeps working, and it removes its routes and adapter when it quits.

## Best for
- Speeding up large game downloads, system updates and cloud uploads by adding a phone hotspot to home Wi-Fi.
- Getting more total bandwidth from a weak home line plus mobile data.
- Using Wi-Fi and mobile data together on Android (beta app, no root).

## Quick start
macOS and Linux:

```bash
curl -fsSL https://raw.githubusercontent.com/net-merge/net-merge/main/install.sh | sh
```

Windows (PowerShell):

```powershell
irm https://raw.githubusercontent.com/net-merge/net-merge/main/install.ps1 | iex
```

Or with Homebrew on macOS:

```bash
brew install net-merge/tap/net-merge && sudo "$(brew --prefix)/bin/net-merge" install && net-merge tray
```

Then plug in or connect a second connection (for example USB tethering from a phone) and check it with `net-merge list` and `net-merge status`.

## Things to know
- It only helps when each connection reaches the internet by its own path; Wi-Fi and Ethernet from the same router share one line and gain nothing.
- A single connection always stays on one link, so one big single-stream download does not get faster; enable parallel downloading in Chromium browsers or use a download manager like `aria2c -x 8 -s 8`.
- It does nothing while a desktop VPN app is running; run the VPN on your routers instead. Some sites may ask you to log in again because your IP can change per connection.
- Needs admin rights on Windows, `CAP_NET_ADMIN` on Linux, or `sudo net-merge install` once on macOS. Android with a Mac needs the TetherKit app.
- No accounts or telemetry; it only contacts public DNS for connectivity checks, GitHub for update checks, and its own no-log ISP-name lookup (which you can turn off).
- MIT licensed, written in Go, with weekly releases; older releases (up to v0.4.7) are not code-signed. A commercial per-app routing version called RoutEngine exists from the same developer.
- Added from a direct link; no reel source was recorded.

## Repo facts
<!-- repo-facts:start -->
- Repo: [net-merge/net-merge](https://github.com/net-merge/net-merge) · Go · MIT
- Stars: 5,235 · Forks: 289 · Open issues: 12
- Homepage: https://net-merge.org
- Topics: android, bandwidth-aggregation, downloader, golang, linux, load-balancing, macos, net-merge, networking, tethering, tun, wifi, windows, wintun
- Last push: 2026-12-21
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links
- GitHub: https://github.com/net-merge/net-merge
- Site: https://net-merge.org
- Android app: https://github.com/net-merge/android
- How it works: https://github.com/net-merge/net-merge/blob/main/docs/DEVELOPING.md

## Related
- Category: [[Open Source & Self-Hosted]]
