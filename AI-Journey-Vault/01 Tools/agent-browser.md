---
type: tool
name: "agent-browser"
category: "Automation & Workflows"
category_id: "automation"
tool_type: "repo"
url: "https://github.com/vercel-labs/agent-browser"
repo: "vercel-labs/agent-browser"
status: "reviewed"
description: "Rust CLI that gives AI agents a real browser: snapshot pages as ref-annotated text and click, type, or navigate from the shell."
tags:
  - "tool"
  - "category/automation"
  - "browser-automation"
  - "cli"
  - "ai-agents"
  - "rust"
  - "vercel"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# agent-browser

> [!summary] Rust CLI that gives AI agents a real browser: snapshot pages as ref-annotated text and click, type, or navigate from the shell.

## What it does

- Native Rust CLI that drives a real browser from short shell commands. `snapshot` returns a compact text view where every element has a ref such as `@e1`; the agent acts on that ref (`click @e1`), snapshots again, and repeats.
- The browser stays open between commands: each `--session` gets a background daemon talking to Chrome over the Chrome DevTools Protocol (headless by default, closes after one idle hour).
- Commands cover navigation and reading (`open`, `snapshot`, `get`, `is`), interaction (`click`, `fill`, `type`, `press`, `scroll`, `drag`, `upload`, `find`), capture (`screenshot`, `pdf`, `record`, `download`, `diff`), plus cookies, network, tabs, frames and debugging.
- Ships version-matched agent skills (`agent-browser skills get core`) and can run as an MCP server over stdio (`agent-browser mcp`).

## Best for

- Agents that need to check a page, fill a form, or click through a flow from the terminal.
- Debugging web apps: console errors, network state, screenshots, traces and React inspection.
- Teams wanting one CLI with skills packaged for Claude Code, Codex, Cursor and similar agents.

## Quick start

```bash
npm install -g agent-browser
agent-browser install
```

`agent-browser install` downloads Chrome for Testing (first time only); on Linux also run `agent-browser install --with-deps`. Homebrew users can `brew install agent-browser` then `agent-browser install`. No install: `npx agent-browser open example.com`.

```bash
agent-browser open example.com
agent-browser snapshot -i
agent-browser click @e1
agent-browser get url
agent-browser close
```

Take a new snapshot after navigation or DOM changes, since refs reflect the page at snapshot time. For agent harnesses: `npx skills add vercel-labs/agent-browser` or point `AGENTS.md` at `agent-browser skills get core`.

## Things to know

- Needs a browser install before first use. Default is Chrome for Testing; attaching to running Chrome (`--cdp`, `--auto-connect`), alternative engines, iOS Simulator and cloud providers are also supported.
- A click fails instead of reporting success when the target is hidden, disabled, off-screen or covered.
- Added from a direct GitHub link; no reel source was recorded for this entry.

## Repo facts

<!-- repo-facts:start -->
- Repo: [vercel-labs/agent-browser](https://github.com/vercel-labs/agent-browser) · Rust · Apache-2.0
- Stars: 56,730 · Forks: 3,912 · Open issues: 515
- Homepage: https://agent-browser.dev
- Last push: 2026-12-23
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/vercel-labs/agent-browser
- Site: https://agent-browser.dev

## Related

- Category: [[Automation & Workflows]]
- See also: [[ARTEMIS]] (same idea for Android phones), [[Agent-Reach]] (read-only web access for agents)
