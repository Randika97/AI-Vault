---
type: tool
name: "Apache Maka"
category: "AI Coding Agents"
category_id: "ai-coding-agents"
tool_type: "app"
url: "https://github.com/apache/maka"
repo: "apache/maka"
status: "reviewed"
description: "Local-first native AI agent workspace with a Rust runtime host, running agents across desktop, terminal, iOS and web with a full audit log."
tags:
  - "tool"
  - "category/ai-coding-agents"
  - "agent-workspace"
  - "rust"
  - "local-first"
  - "sandboxing"
  - "apache"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# Apache Maka

> [!summary] Apache Maka (Incubating) is a local-first, native (no Electron) AI agent workspace built on a Rust runtime host that runs agents across desktop, terminal, iOS and web while recording every run, approval and tool call in an append-only SQLite log.

## What it does

- A single background Rust Runtime Host owns model execution, permissions, OS sandboxes and crash-recoverable SQLite state, so you can switch between Desktop, Terminal, iOS and Web without interrupting running work; closing a window only detaches the frontend.
- Native UIs on every platform: AppKit on macOS, Direct2D on Windows, GTK4 on Linux, a full graphical workbench inside the terminal, a UIKit iOS companion, and a self-hosted Web workspace with a "Fleet" console for multiple computers.
- "Baka" is an always-on personal agent with a single "Waiting on you" queue for approvals, plus goals, proactive discovery and scheduled automations; IM bridges connect it to WeChat, Feishu, DingTalk, Slack, Discord and Telegram.
- Parallel Git worktree workers, reusable Markdown "Agent Roles", and shared Rooms where people and multiple agents collaborate with @mentions and threads.
- Supports 70+ model providers (Anthropic, OpenAI, Gemini, DeepSeek, Qwen, OpenRouter, Ollama, LM Studio and compatible endpoints) and can drive installed Claude Code, Codex and Antigravity; includes an MCP client, ACP, browser and macOS desktop automation, and V8/Python code mode.
- Per-command, fail-closed OS sandboxing (Seatbelt on macOS, bubblewrap on Linux, Microsoft MXC on Windows), plus built-in notes, a system-wide launcher, and generative UI.

## Best for

- Running long agent jobs locally that survive closing the window and keep a full audit trail of what the agent did.
- Coordinating several coding agents (including Claude Code and Codex) in parallel worktrees with one approval queue.
- Reaching your local agent workspace from phone, terminal or chat apps like Slack, Discord or Telegram.

## Quick start

Download the macOS `.dmg`, Windows `-setup.exe` or Linux `.tar.gz` from GitHub Releases, or install the CLI and terminal workbench:

```sh
npm install --global @maka-agent/cli
maka
```

Run `maka desktop` to open the desktop app instead of the terminal workbench.

## Things to know

- It is an Apache Software Foundation incubating project; the latest official ASF release is 0.3.0 (incubating), distributed as signed source archives on the downloads page.
- The desktop builds and the npm launcher are convenience builds, not official ASF releases.
- Licensed under Apache-2.0. A Chinese README is also available.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [apache/maka](https://github.com/apache/maka) · Rust · Apache-2.0
- Stars: 6,125 · Forks: 610 · Open issues: 310
- Homepage: https://maka.apache.org
- Topics: agent-runtime, ai, ai-agent, apache, cli, desktop, event-sourcing, incubator, llm, local-first, maka, rust, tool-use, tui
- Last push: 2026-12-23
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/apache/maka
- Site: https://maka.apache.org/en/
- Downloads: https://maka.apache.org/en/downloads/

## Related

- Category: [[AI Coding Agents]]
- See also: [[Codex]] (Maka can drive an installed Codex in your workspace)
