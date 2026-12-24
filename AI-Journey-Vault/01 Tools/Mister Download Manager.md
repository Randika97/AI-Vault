---
type: tool
name: "Mister Download Manager"
category: "Rust Apps & GUI"
category_id: "rust-apps-gui"
tool_type: "app"
url: "https://github.com/anefzaoui/misterdownloadmanager"
repo: "anefzaoui/misterdownloadmanager"
status: "reviewed"
description: "Free, open-source Rust download manager with IDM-style UI, browser extensions, torrents, and bundled yt-dlp/ffmpeg."
tags:
  - "tool"
  - "category/rust-apps-gui"
  - "rust"
  - "download-manager"
  - "torrents"
  - "cross-platform"
  - "desktop-app"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# Mister Download Manager

> [!summary] Free, open-source download manager written in Rust — a faster, ad-free IDM replacement with browser extensions, torrent support and cross-platform builds.

## What it does

- Familiar IDM-style interface with categories, download queues, a scheduler, progress windows and browser integration, without trials, ads or sign-ups.
- Supports HTTP/HTTPS accelerated downloads, full BitTorrent (magnet links, `.torrent` files and seeding), and video downloads with bundled `yt-dlp` and `ffmpeg`.
- Browser extensions for Firefox and Chromium-based browsers (Chrome, Edge, Brave, Opera, Vivaldi).
- Runs on Windows 10/11 (x64, ARM64, 32-bit), Windows 7 SP1, macOS (Apple Silicon and Intel), Linux (x86-64 and ARM64) and Android (APK).
- Translated into 87 languages; the author's loopback benchmark shows a 1 GB file finishing in 1 second versus 5.5 seconds on IDM.

## Best for

- Replacing Internet Download Manager (IDM) with a free, open-source, cross-platform alternative.
- Managing large downloads, video grabs and torrents from one native app.
- Portable use from a USB drive without installing.

## Quick start

Download the installer (`...-setup.exe` for Windows x64, or `-arm64.exe` / `-x86.exe`, macOS, Linux or portable ZIP) from [GitHub Releases](https://github.com/anefzaoui/misterdownloadmanager/releases/latest) and run it.

Then add the browser extension from the [Chrome Web Store](https://chromewebstore.google.com/detail/mister-download-manager/ejoleppdfgjdndddcjoehopknmlglojp) or [Firefox Add-ons](https://addons.mozilla.org/firefox/addon/mister-download-manager/).

## Things to know

- Early Windows builds are unsigned, so Windows SmartScreen may show a warning on first run.
- Licensed under GPL-3.0.
- The speed comparisons in the README are from the author's local loopback test server, not live internet connections.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [anefzaoui/misterdownloadmanager](https://github.com/anefzaoui/misterdownloadmanager) · Rust · GPL-3.0
- Stars: 26,940 · Forks: 2,211 · Open issues: 201
- Homepage: https://misterdownloadmanager.com
- Topics: bittorrent-client, debrid, download-accelerator, download-manager, downloadmanager, egui, file-downloader, gallery-dl, idm, idm-alternative, internet-download-manager, m3u8-downloader, magnet, playlist-downloader, real-debrid, rust, torrent-client, video-downloader, youtube-downloader, yt-dlp
- Last push: 2026-12-24
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/anefzaoui/misterdownloadmanager
- Site: https://misterdownloadmanager.com
- Releases: https://github.com/anefzaoui/misterdownloadmanager/releases

## Related

- Category: [[Rust Apps & GUI]]
- See also: [[yt-dlp]] (bundled for video downloads), [[net-merge]] (combines network connections for faster downloads), [[RustyRAR]] (another Rust desktop utility)
