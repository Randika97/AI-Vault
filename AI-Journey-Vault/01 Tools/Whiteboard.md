---
type: tool
name: "Whiteboard"
category: "Developer Tools & CLIs"
category_id: "dev-tools"
tool_type: "repo"
url: "https://github.com/devdotfast/whiteboard"
repo: "devdotfast/whiteboard"
status: "reviewed"
description: "Open-source desktop canvas where coding agents draw diagrams, semantic diffs and decision logs linked to your code for review and design."
tags:
  - "tool"
  - "category/dev-tools"
  - "whiteboard"
  - "canvas"
  - "software-design"
  - "diagramming"
  - "open-source"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# Whiteboard

> [!summary] Open-source desktop app (built on Code OSS) where you and your coding agent review and design software together: the agent draws sequence diagrams, call trees and decision logs on a canvas that links straight to the code.

## What it does

- Connects to Claude Code, Codex and other agents and gives them an SDK to draw on an in-app canvas while explaining their work.
- Clicking a diagram element (sequence diagram, ER diagram, a quote from the agent's trace) jumps to the underlying code, with VS Code keybindings and LSP.
- **Semantic diff viewer** written in Rust: AST-aware, summarizes large new functions as pseudocode, and collapses tests and docs; customizable with WASM plugins.
- **Decision log:** agents link their own traces so you can see which requirements you set and which decisions the agent made on its own.
- Runs locally against your checkouts; reviews can be shared between machines.

## Best for

- Reviewing a large agent-written branch without reading every raw diff line.
- Getting an agent to explain an API change or a feature (e.g. telemetry) visually before diving into code.
- Architecture discussions grounded in the actual codebase.

## Quick start

1. Download from https://dev.fast/install (macOS: `brew install --cask devdotfast/tap/whiteboard`).
2. Connect Claude Code, Codex or another agent from the welcome screen.
3. Ask: "Review my current branch against up-to-date main and open the result in Whiteboard."

## Things to know

- You can't edit files inside Whiteboard yet, and multi-repo reviews aren't well supported.
- Shared reviews don't update for others after sharing; re-share to update.
- Anonymous telemetry excludes code, diffs, prompts and model output, and can be turned off.
- Vendors (not patches) Code OSS, so it tracks upstream VS Code security fixes manually.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [devdotfast/whiteboard](https://github.com/devdotfast/whiteboard) · TypeScript · MIT
- Stars: 3,712 · Forks: 195 · Open issues: 52
- Homepage: https://whiteboard.dev.fast/
- Last push: 2026-12-09
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/devdotfast/whiteboard
- Site: https://dev.fast
- Demo video: https://www.youtube.com/watch?v=ChPn3ftULWE

## Related

- Category: [[Developer Tools & CLIs]]
