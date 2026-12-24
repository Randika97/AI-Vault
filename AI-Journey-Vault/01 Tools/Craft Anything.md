---
type: tool
name: "Craft Anything"
category: "Rust AI & Agents"
category_id: "rust-ai-agents"
tool_type: "app"
url: "https://github.com/storytold/craft-anything"
repo: "storytold/craft-anything"
status: "reviewed"
description: "Pure-Rust reverse-engineering engine that studies a website, app or game, has a coding agent rebuild it, and checks the result against the original."
tags:
  - "tool"
  - "category/rust-ai-agents"
  - "rust"
  - "reverse-engineering"
  - "mcp"
  - "coding-agent"
  - "clean-room"
  - "desktop-app"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# Craft Anything

> [!summary] Craft Anything is an open-source, pure-Rust reverse-engineering and rebuild engine from the ArtCraft team that studies a website, app or game with real inspection tools, then has a coding agent build your own version and checks it against the original.

## What it does
- Works in four steps: Study (inspect the original's pages at every width, its code, files and runtime), Build (a coding agent creates a new project in the stack you ask for), Check (compare the build with the original and list what still differs), and Ready (open, play or preview it, or ask for changes).
- Has two privacy modes: Clean room (the default) works only from what a visitor can see, such as screenshots, visible text, measured layout, colours and fonts, while Deep mode also reads code and files with built-in decoders, a disassembler, a decompiler, and Ghidra when installed.
- Contains a reverse-engineering engine with 320 tools covering native programs, .NET, Java, Android, Apple, Electron and JavaScript, websites, firmware, packet captures, databases and game files.
- Exposes every tool both as a CLI subcommand and as an MCP tool, so any agent can drive the same engine: `craft-anything-cli commands`, `craft-anything-cli mcp`, and `craft-anything-cli rebuild <url> "<request>"`.
- Ships a desktop app (egui) with a Simple mode (describe what you want and press Start) and an Advanced workbench (functions, strings, pseudo-C, disassembly, hex, call graphs, evidence ledger, agent console).
- Uses your own coding agent for building: Claude Code is supported first; Copilot CLI, Grok Build, Kimi Code and other ACP agents can be connected, and Anthropic, OpenAI, OpenRouter, xAI or local OpenAI-compatible APIs can be used for questions and analysis.

## Best for
- Recreating the layout and behaviour of a website, small app or game as your own project, with automatic comparison against the original.
- Studying how a program or file format works, with evidence behind every answer, without needing AI for inspection.
- Giving an AI coding agent a large set of reverse-engineering tools over MCP.

## Quick start
Download an installer or portable build from the Releases page (Windows, macOS, Linux, FreeBSD), or build from source (Rust 1.97 or newer):

```bash
git clone https://github.com/storytold/craft-anything && cd craft-anything
cargo run --release -p craft-anything                # the desktop app
cargo install --path apps/craft-anything-cli         # the CLI, as `craft-anything-cli`
craft-anything-cli doctor                            # checks the install, coding agents and engines
```

Then rebuild something from the command line:

```bash
craft-anything-cli rebuild https://example.com "Recreate this website"
craft-anything-cli rebuild - "A snake game in Rust" --rounds 1
```

## Things to know
- Early alpha. The desktop app, CLI, MCP server and the website, app and game workflow with Claude Code as builder work today; building with API keys and other agents is built but not yet run live.
- Building needs a coding agent installed and signed in on your computer; `doctor` reports what is missing.
- Clean room is a rule about which tools Craft Anything offers, not an OS sandbox. The coding agent still acts as you, and installing a generated project's dependencies (npm, cargo) runs code on your machine.
- Use it only on software you own or may examine; it does not bypass DRM, logins or anti-cheat, and the agent is told not to copy logos, photos or text without permission.
- On Debian or Ubuntu the desktop app needs extra system packages (listed in the README). The Flatpak build cannot study websites or build projects because of its sandbox.
- Written 100% in Rust (Cargo workspace, edition 2024). Dual-licensed MIT or Apache-2.0; the ArtCraft brand assets are trademarks and are not covered.
- Added from a direct link; no reel source was recorded.

## Repo facts
<!-- repo-facts:start -->
- Repo: [storytold/craft-anything](https://github.com/storytold/craft-anything) · Rust · Apache-2.0
- Stars: 55,560 · Forks: 10,864 · Open issues: 671
- Last push: 2026-12-24
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links
- GitHub: https://github.com/storytold/craft-anything
- Site: https://getartcraft.com/apps/craft-anything
- Releases: https://github.com/storytold/craft-anything/releases/latest
- Tool list: https://github.com/storytold/craft-anything/blob/main/docs/tools.md

## Related
- Category: [[Rust AI & Agents]]
- See also: [[Impeccable]] (design-quality skill that pairs well with website rebuilds)
- See also: [[Taste Skill]] (helps an agent produce less generic front-end output)
