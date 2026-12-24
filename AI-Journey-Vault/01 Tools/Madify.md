---
type: tool
name: "Madify"
category: "Rust Apps & GUI"
category_id: "rust-apps-gui"
tool_type: "app"
url: "https://github.com/madriztra/Madify"
repo: "madriztra/Madify"
status: "reviewed"
description: "Lightweight Rust web browser for Windows 10/11 with memory limits, self-destructing private tabs, encrypted DNS and ad blocking."
tags:
  - "tool"
  - "category/rust-apps-gui"
  - "rust"
  - "windows"
  - "browser"
  - "privacy"
  - "webview2"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# Madify

> [!summary] Free, lightweight web browser for Windows 10 and 11. The whole interface is about 1.4 MB of native Rust, and pages are rendered by Microsoft's WebView2 (Chromium).

## What it does

- The window, tabs, menus, settings and home page are native Rust (Win32 + GDI+). Web pages render through WebView2, which only starts when you open a site.
- **Memory controls:** a "fire meter" shows live memory use, one click puts other tabs to sleep, and you can set a memory limit past which background tabs sleep automatically.
- **Ember tab:** a private tab that deletes itself, its history and its cookies after 5–60 minutes.
- Encrypted DNS (Cloudflare, Google, Quad9, AdGuard or custom), ad and tracker blocking (including YouTube ads), in-page translation in ten languages, and Chrome Web Store extensions.
- 12 themes, profiles, tab groups, vertical tabs, a download manager with pause/resume, bookmark import/export and session restore.

## Best for

- A light browser for older or low-RAM Windows PCs.
- Keeping memory in check when you leave many tabs open.
- Quick private browsing sessions that clean themselves up.

## Quick start

Download **Madify-Setup.exe** from the [latest release](https://github.com/madriztra/Madify/releases/latest) and choose **Install now** (no admin rights needed). There's also a portable ZIP.

Silent install from PowerShell (version 1.0.1+):

```powershell
$f = "$env:TEMP\Madify-Setup.exe"
Invoke-WebRequest https://github.com/madriztra/Madify/releases/latest/download/Madify-Setup.exe -OutFile $f
Get-FileHash $f
Start-Process $f --silent -Wait
```

Compare the `Get-FileHash` output with the SHA-256 on the release page.

## Things to know

- Windows 10/11 64-bit only, and it needs the WebView2 Runtime (built into Windows 11). Linux is planned; macOS is under consideration.
- Not code-signed yet, so SmartScreen will warn on install.
- This repo holds releases, docs and issues. The MIT-licensed source code is in [madriztra/Madify-Source](https://github.com/madriztra/Madify-Source), which is why GitHub lists no language or license here.
- No sync between computers, and only one normal window for now. The team is exploring its own "Madify Engine" to replace WebView2.
- Collects no usage data. It checks GitHub for updates (this can be turned off), and translation sends text to Google Translate.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [madriztra/Madify](https://github.com/madriztra/Madify) · Language not listed · No license listed
- Stars: 541 · Forks: 29 · Open issues: 20
- Homepage: https://getmadify.github.io
- Topics: adblock, browser, browser-app, chromium, desktop-app, dns-over-https, lightweight, privacy, private-browser, rust, rust-lang, themes, web-browser, webview2, win32, windows, windows-10, windows-11, windows-app, windows-desktop
- Last push: 2026-12-23
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub (releases): https://github.com/madriztra/Madify
- Source code: https://github.com/madriztra/Madify-Source
- Site: https://getmadify.github.io

## Related

- Category: [[Rust Apps & GUI]]
- See also: [[Win-Lite]] (Rust replacements for the Windows shell)
