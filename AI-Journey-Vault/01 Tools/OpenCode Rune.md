---
type: tool
name: "OpenCode Rune"
category: "Rust Apps & GUI"
category_id: "rust-apps-gui"
tool_type: "app"
url: "https://github.com/anomalyco/opencode-rune"
repo: "anomalyco/opencode-rune"
status: "reviewed"
description: "Native Rust rewrite of the OpenCode Desktop coding-agent app on the Rune GPU engine, for desktop and WebGPU browsers."
tags:
  - "tool"
  - "category/rust-apps-gui"
  - "rust"
  - "opencode"
  - "coding-agent"
  - "desktop-app"
  - "gpu-ui"
  - "webgpu"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# OpenCode Rune

> [!summary] OpenCode Rune is a from-scratch Rust rewrite of the OpenCode Desktop coding-agent app on the Rune GPU UI engine, running natively on macOS, Windows and Linux and in the browser over WebGPU.

## What it does
- Replaces the Electron-based OpenCode Desktop with a native app that renders on Metal, DX12, Vulkan or WebGPU, claiming to be 10 to 100 times faster and lighter, with no Chromium loaded at startup.
- Provides the OpenCode session experience: side tabs, a session timeline, split diff review, syntax-highlighted code views, and native GPU-rendered generative UI and vector diagrams from the model's output.
- Bundles real native engines: Ghostty-VT terminal tabs, an on-demand embedded browser pane (an isolated CEF sidecar fetched only when you open it with `Ctrl+Alt+B`), lazy Word/Excel/PowerPoint previews, local Hex voice dictation, crash-safe SQLite storage and 63 locales with right-to-left support.
- Uses a four-tier architecture: hot-reloadable Psychoscript JS plugins (`plugins/*`), decoupled Rust feature crates (`features/*`), core crates (`crates/*`) and host shells (`apps/*`), including an embeddable `session-view` crate for other Rune apps.
- Can render any scene offscreen to PNG (`--snap`), dump its live element tree (`--tree`) and replay scripted input (`--script`) for headless checks.

## Best for
- OpenCode users who want a lighter, faster native desktop client instead of an Electron app.
- Rust developers interested in GPU-rendered native UI or in embedding an agent session view in their own Rune-based app.
- Trying an agent desktop app in the browser via the WebGPU build.

## Quick start
Download a `dev` build for your platform (macOS `.dmg`, Windows setup, Linux AppImage/DEB/RPM) from the links in the README, for example:

- macOS Apple Silicon: https://anoma.ly/release/opencode/desktop-rune/dev/macos-arm64-dmg
- Windows x64: https://anoma.ly/release/opencode/desktop-rune/dev/windows-x64-setup
- Linux x64 AppImage: https://anoma.ly/release/opencode/desktop-rune/dev/linux-x64-appimage (run `chmod +x` on it first)

Run from source:

```sh
cargo run -p opencode-desktop -- --live
```

Fast local iteration with plugin hot reload:

```sh
scripts/dev-fast.sh          # macOS / Linux
pwsh scripts/dev-fast.ps1    # Windows
```

## Things to know
- Only `dev` builds are offered in the README; macOS and Windows `dev` builds auto-update in the background.
- By policy the repo has no automated tests or mocks; changes are verified by running the app plus `scripts/guardrails.sh` / `guardrails.ps1` and `scripts/clippy.sh`.
- A plain `cargo build --release` can take 25 to 60 minutes and about 10 GB of RAM; use `--profile release-quick` or `--profile release-thin` for faster optimized builds.
- It is the desktop client for OpenCode (opencode.ai) and is built on the separate `anomalyco/rune` engine. Written mainly in Rust. The README does not state a license; check the repository before reuse.
- Added from a direct link; no reel source was recorded.

## Repo facts
<!-- repo-facts:start -->
- Repo: [anomalyco/opencode-rune](https://github.com/anomalyco/opencode-rune) · Rust · MIT
- Stars: 2,936 · Forks: 195 · Open issues: 23
- Last push: 2026-12-16 · **Archived (read-only)**
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links
- GitHub: https://github.com/anomalyco/opencode-rune
- Site: https://opencode.ai
- Engine: https://github.com/anomalyco/rune

## Related
- Category: [[Rust Apps & GUI]]
- See also: [[Codex]] (another coding-agent app to compare against)
- See also: [[Claude Code Setup]] (terminal-first coding-agent setup, versus this native desktop client)
