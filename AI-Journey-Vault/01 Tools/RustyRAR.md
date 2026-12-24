---
type: tool
name: "RustyRAR"
category: "Rust Apps & GUI"
category_id: "rust-apps-gui"
tool_type: "app"
url: "https://github.com/Sujalx77/Rustyrar"
repo: "Sujalx77/Rustyrar"
status: "reviewed"
description: "Fast, memory-safe archive manager (ZIP/7Z/RAR/TAR/ZST) in Rust and Tauri v2 with Explorer integration and a CLI."
tags:
  - "tool"
  - "category/rust-apps-gui"
  - "rust"
  - "tauri"
  - "archive"
  - "compression"
  - "windows"
  - "linux"
  - "cli"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# RustyRAR

> [!summary] Fast, memory-safe archive manager for Windows and Linux written in Rust — a free, ad-free WinRAR/7-Zip alternative with a desktop app, Explorer right-click integration and a CLI.

## What it does

- Opens, previews and extracts ZIP, 7Z, RAR, TAR, TAR.GZ, TAR.ZST, GZ and ZST. It creates every format except RAR, which is proprietary, and supports AES-256 encrypted ZIP and 7Z.
- Right-click **Extract Here / Extract to Folder / Compress with RustyRAR** in Windows Explorer opens a compact WinRAR-style progress box with ETA, speed, and pause/resume/cancel.
- Desktop app (Tauri v2 + React) with Quick Look preview of text, code, images and hex inside archives, drag and drop in both directions, themes and one-click updates.
- `rustyrar.exe` CLI shares the same Rust engine (`rustyrar-core`) for scripts and automation.
- Zip-Slip protection sanitizes every extracted path against `..`, drive letters, UNC paths, reserved device names and escaping symlinks.

## Best for

- Replacing WinRAR or 7-Zip with a modern, open-source, telemetry-free tool.
- Scripting archive creation, extraction and integrity tests from the terminal.
- Safely extracting untrusted archives.

## Quick start

Download the installer (`RustyRAR-v0.3.1-windows-x64-setup.exe`), the portable ZIP, or the standalone GUI/CLI binaries from [Releases](https://github.com/Sujalx77/Rustyrar/releases/latest). It installs per user with no admin rights and adds "Open with RustyRAR" to Explorer.

```powershell
rustyrar.exe list bundle.zip
rustyrar.exe create backup.zip .\folder --level maximum --password "secret"
rustyrar.exe extract bundle.7z --to-folder
rustyrar.exe test bundle.zip
```

On Linux, build the native app with `cargo build --release --locked --manifest-path crates/rustyrar-native/Cargo.toml`.

## Things to know

- Windows 10/11 x64 builds are published. On Linux you build it from source (eframe on Wayland/X11), and there's no Explorer integration or auto-updater there.
- Runs fully offline with no accounts or telemetry. It only contacts GitHub to check for updates.
- Published only on GitHub Releases; MIT license.
- Added from its project page (https://sujalx77.github.io/Rustyrar/); no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [Sujalx77/Rustyrar](https://github.com/Sujalx77/Rustyrar) · Rust · MIT
- Stars: 719 · Forks: 51 · Open issues: 7
- Homepage: https://sujalx77.github.io/Rustyrar/
- Topics: 7zip, desktop-app, desktop-tools, gpui, rar-files, rust, windows
- Last push: 2026-12-24
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/Sujalx77/Rustyrar
- Site: https://sujalx77.github.io/Rustyrar/
- Releases: https://github.com/Sujalx77/Rustyrar/releases

## Related

- Category: [[Rust Apps & GUI]]
- See also: [[Win-Lite]] (its Rust Explorer also extracts archives)
