---
type: tool
name: "Win-Lite"
category: "Rust Apps & GUI"
category_id: "rust-apps-gui"
tool_type: "app"
url: "https://github.com/Watchdogitsme/Win-lite"
repo: "Watchdogitsme/Win-lite"
status: "reviewed"
description: "Lightweight native Rust replacements for the Windows 10/11 Start Menu, Search, File Explorer and Taskbar."
tags:
  - "tool"
  - "category/rust-apps-gui"
  - "rust"
  - "windows"
  - "desktop-shell"
  - "file-explorer"
  - "taskbar"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# Win-Lite

> [!summary] Native Rust replacements for the heaviest parts of the Windows 10/11 shell — Start Menu, Search, File Explorer and Taskbar — that use far less memory and can be uninstalled cleanly.

## What it does

- **QuickSearch & Start Menu:** a Spotlight-style launcher (`Alt+Space`) and Start Menu (`Win`) with a calculator, unit conversions, a settings palette and folder-scoped search.
- **Rust Explorer:** a tabbed File Explorer (`Win+E`) with dual-pane mode, eight view modes, undo/redo, a built-in Recycle Bin, native context menus, archive extract/compress, WSL browsing and drag-and-drop.
- **Rust Taskbar:** a minimal taskbar with Quick Settings, Notification Center, calendar and focus bar, tray overflow and multi-monitor support.
- **Win-Lite Settings:** one theme studio (Windows Light/Dark, OLED Obsidian, Catppuccin, Tokyo Night, custom and more) shared by all the apps.
- Built on Win32, Direct2D/DirectWrite and DWM backdrops. The README measures about 51 MB of RAM in the background (QuickSearch plus Taskbar), and Explorer drops to about 2 MB when idle.

## Best for

- Making an older or low-RAM Windows PC feel faster without reinstalling Windows.
- People who want a Spotlight-style launcher and a tabbed, dual-pane File Explorer.
- Trying a themed Windows desktop that can be fully reverted.

## Quick start

Download the installer for your architecture from [Releases](https://github.com/Watchdogitsme/Win-lite/releases) (`WinLite-Setup-vX.Y.Z-x64.exe`, `-x86.exe` or `-arm64.exe`, or the portable ZIP), run it, and pick the components you want. It installs per user under `%LOCALAPPDATA%\WinLite`, with no admin rights needed.

Silent install and uninstall:

```powershell
.\WinLite-Setup-v0.4.5-x64.exe --silent --no-autostart
.\WinLite-Setup-v0.4.5-x64.exe --uninstall --silent
```

Shortcuts: `Win` opens the Start Menu, `Alt+Space` or `Win+S` opens search, and `Win+E` opens Explorer. To get the stock taskbar back, run `rust-taskbar.exe --restore-native`.

## Things to know

- Supports Windows 10 (1809+) and Windows 11 on x64, x86 and ARM64. On Windows 10 it falls back to legacy acrylic blur and Segoe MDL2 icons.
- Changes are per-user (HKCU) only. It never modifies Windows system files or `Winlogon\Shell`, and uninstalling restores the native taskbar, search and folder associations.
- Release binaries are **unsigned**, so SmartScreen shows "Unknown publisher". Check the release's `SHA256SUMS.txt` before running it.
- Built as a Cargo workspace (`win-lite-core`, `quicksearch`, `rust-explorer`, `rust-taskbar`, `win-lite-settings`, `win-lite-installer`).
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [Watchdogitsme/Win-lite](https://github.com/Watchdogitsme/Win-lite) · Rust · MIT
- Stars: 296 · Forks: 9 · Open issues: 10
- Topics: desktop-customization, direct2d, file-explorer, launcher, rust, start-menu, taskbar, win32, windows, windows-11
- Last push: 2026-12-23
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/Watchdogitsme/Win-lite
- Releases: https://github.com/Watchdogitsme/Win-lite/releases

## Related

- Category: [[Rust Apps & GUI]]
- See also: [[Madify]] (another lightweight Rust app for Windows), [[RustyRAR]] (Rust archive manager)
