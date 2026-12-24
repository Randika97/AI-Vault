---
type: tool
name: "OpenLogi"
category: "Open Source & Self-Hosted"
category_id: "opensource-selfhost"
tool_type: "app"
url: "https://github.com/AprilNEA/OpenLogi"
repo: "AprilNEA/OpenLogi"
status: "reviewed"
description: "Native, local-first Rust alternative to Logitech Options+ for remapping buttons, DPI, SmartShift, lights and webcams, with no account."
tags:
  - "tool"
  - "category/opensource-selfhost"
  - "logitech"
  - "rust"
  - "desktop-app"
  - "hardware"
  - "open-source-alternative"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# OpenLogi

> [!summary] OpenLogi is a native, local-first replacement for Logitech Options+, written in Rust, that configures Logitech mice, keyboards, lights and webcams without an account or telemetry.

## What it does

- Talks to devices over Logitech's HID++ protocol and UVC, through Bolt and Unifying receivers, Bluetooth or a cable, and shows battery level and charge state.
- Remaps mouse buttons and keyboard keys to built-in actions, custom shortcuts, typed text or multi-step workflows, with separate tap and hold actions and gestures on supported buttons.
- Provides an Actions Ring of eight actions around the cursor, plus per-application profiles that switch with the focused app.
- Tunes pointer DPI presets, report rate, SmartShift wheel mode and scrolling, keyboard backlight and Fn Lock, Litra light brightness and color temperature, and every UVC webcam control.
- Stores all settings in one plain-text TOML file and includes a CLI with a JSON automation API for DPI, SmartShift, Fn-lock, report rate and hardware diagnostics.

## Best for

- Replacing the heavy Logi Options+ app with a lighter native tool on macOS or Windows.
- Configuring Logitech gear on Linux, where Options+ is not available.
- Syncing one device config between machines by copying a TOML file.
- Scripting mouse settings such as DPI from the command line.

## Quick start

Quit Logi Options+ first (and Solaar on Linux), because only one app can own a receiver at a time.

```sh
# macOS
brew install --cask openlogi
```

```sh
# Linux: picks the right package, verifies its minisign signature and starts the agent (install minisign first)
curl -fsSL https://github.com/AprilNEA/OpenLogi/releases/latest/download/install.sh | sh

# Arch Linux (AUR)
yay -S openlogi
```

On Windows, download the `.msi` installer or portable `.zip` from https://openlogi.org/download/windows. On macOS, grant Accessibility and Input Monitoring when asked.

## Things to know

- The README warns it is under active development and not yet stable, so features and config may change.
- Supports macOS 13 or later (Apple silicon and Intel), Linux with GLIBC 2.35 or newer (x86_64, arm64) and Windows 11 (x86_64, arm64); some features differ by platform, such as F-key remapping not working on Linux.
- On macOS, Karabiner-Elements can lock a Bluetooth keyboard it modifies; turn off "Modify events" for that keyboard.
- Code is dual-licensed MIT or Apache 2.0, but the OpenLogi name, logo and icon are not covered by those licenses. It is not affiliated with Logitech.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [AprilNEA/OpenLogi](https://github.com/AprilNEA/OpenLogi) · Rust · Apache-2.0
- Stars: 27,467 · Forks: 1,120 · Open issues: 894
- Homepage: https://openlogi.org
- Topics: dpi, gpui, hid, hidpp, local-first, logitech, logitech-mouse, logitech-options, mouse-remapping, mx-master, privacy, rust, smartshift
- Last push: 2026-12-23
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/AprilNEA/OpenLogi
- Site: https://openlogi.org
- Usage docs: https://github.com/AprilNEA/OpenLogi/blob/HEAD/docs/USAGE.md

## Related

- Category: [[Open Source & Self-Hosted]]
