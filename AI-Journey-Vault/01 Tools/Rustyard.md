---
type: tool
name: "Rustyard"
category: "Rust Apps & GUI"
category_id: "rust-apps-gui"
tool_type: "app"
url: "https://rustyard.store/"
repo: "rustyardorg/rustyard"
status: "reviewed"
description: "Free open-source app store and package manager, written in Rust, that finds and installs Rust alternatives to the programs you already use."
tags:
  - "tool"
  - "category/rust-apps-gui"
  - "rust"
  - "app-store"
  - "package-manager"
  - "cli"
  - "mcp"
  - "desktop"
  - "cross-platform"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# Rustyard

> [!summary] Rustyard is a free, open-source app store and package manager, written in Rust, that finds Rust alternatives to programs you already use and installs them on Windows, macOS and Linux.

## What it does
- You search by the program you already use (for example `vscode`, `grep` or `postman`), and Rustyard lists Rust alternatives such as Zed, ripgrep or RustDesk. Each match says whether it is a drop-in or only similar, and what it cannot do yet.
- The catalog holds over 600 Rust apps across categories like Development, Productivity, Terminal, System and Server, filterable by features such as GPU rendering, MCP support, offline use or Vim keybindings.
- Installs are verified: every download is checked against the publisher's checksum, installed into your user account (no admin rights on Windows) and removed cleanly. Each release is test-installed on all three systems.
- "Oxidize" scans your computer for programs a Rust app can replace, and `rustyard replace` can make a command like `ls` open eza; `rustyard restore` undoes it.
- It is one native program with a GPU-drawn GUI (no Electron or browser engine), and the CLI does everything the app does. There is also a CLI-only edition for servers and containers.
- It is open to agents: a read-only remote MCP server, a local `rustyard mcp` server that installs apps with your approval, a keyless REST API (OpenAPI 3.1) and the whole registry as JSON.

## Best for
- Discovering faster, native Rust replacements for everyday tools (editors, terminals, shell utilities, remote desktop).
- Installing and keeping Rust CLI and desktop apps updated from one place instead of juggling Cargo, Homebrew and release pages.
- Letting an AI agent suggest and install Rust tools through MCP.
- Building your own comparison pages or launchers on top of the open catalog data.

## Quick start
Windows (PowerShell, no administrator rights):

```powershell
irm https://rustyard.store/install.ps1 | iex
```

macOS:

```bash
brew install --cask rustyardorg/tap/rustyard
```

Command line only (macOS and Linux), or from source:

```bash
curl -fsSL https://rustyard.store/install.sh | sh
cargo install --git https://github.com/rustyardorg/rustyard --locked rustyard
```

First commands:

```bash
rustyard                    # open the app
rustyard search vscode      # Rust alternatives to a program
rustyard compare zed helix  # compare feature by feature
rustyard install zed
rustyard oxidize            # programs on this computer a Rust app can replace
rustyard update --all
```

## Things to know
- MIT licensed. Built by Einar Holt, Mikkel Skretteberg and Oscar Westbye (Wybe Robotics); the project started in December 2026 and is moving fast (v0.52.3 at the time of writing, about 1.4k stars).
- No account, no telemetry and no background service; it works offline.
- Rustyard checks where software comes from, not what it does. Being open source or written in Rust does not make an app safe.
- WinGet and AUR packages are pending; Scoop, Homebrew, .deb, .rpm and Nix are available. Building from source needs Rust 1.89 or later.
- Anyone can add an app with a four-line manifest in `registry/apps` and a pull request.
- Added from a direct link; no reel source was recorded.

## Repo facts
<!-- repo-facts:start -->
- Repo: [rustyardorg/rustyard](https://github.com/rustyardorg/rustyard) · Rust · MIT
- Stars: 1,453 · Forks: 134 · Open issues: 24
- Homepage: https://rustyard.store/
- Topics: ai-agents, app-store, cli, cross-platform, desktop-app, developer-tools, iced, linux, macos, mcp, mcp-server, model-context-protocol, openapi, package-manager, registry, rest-api, rust, rust-alternatives, rust-apps, windows
- Last push: 2026-12-24
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links
- Site: https://rustyard.store/
- GitHub: https://github.com/rustyardorg/rustyard
- Docs: https://github.com/rustyardorg/rustyard/blob/main/docs/INSTALL.md / MCP: https://github.com/rustyardorg/rustyard/blob/main/docs/MCP.md

## Related
- Category: [[Rust Apps & GUI]]
- See also: [[RustyRAR]] (another Rust desktop app of the kind Rustyard catalogs)
- See also: [[Win-Lite]] (also about tuning what runs on your Windows machine)
