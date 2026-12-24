---
type: tool
name: "Claudexor"
category: "AI Coding Agents"
category_id: "ai-coding-agents"
tool_type: "repo"
url: "https://github.com/razzant/claudexor"
repo: "razzant/claudexor"
status: "reviewed"
description: "Local-first control plane for Claude Code, Codex, Cursor, and OpenCode with multi-account quota rotation, best-of-N races, and cross-model review."
tags:
  - "tool"
  - "category/ai-coding-agents"
  - "coding-agents"
  - "claude-code"
  - "codex"
  - "orchestration"
  - "cli"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# Claudexor

> [!summary] Claudexor is a local-first control plane that runs Claude Code, Codex CLI, Cursor CLI, OpenCode, Antigravity, Grok Build, and raw API adapters behind one interface, with multi-account quota rotation, best-of-N races, and cross-model review.

## What it does

- It wraps the coding agents you already pay for behind one typed interface: read-only `ask` turns resume the vendor's native session, while `agent` write turns produce inspectable patches or file manifests that you `apply` later.
- Modes are `ask` (with `--deep-scan` multi-scout research), `plan` (with `--council` to merge plans from several harnesses), and `agent` with strategy flags such as `--n N` best-of-N races, `--attempts N` repair loops, `--until-clean`, and `--delegate` sub-runs.
- Credential profiles let you keep several Claude, Codex, Cursor, Antigravity, and Grok Build subscriptions side by side, with live quota tracking and automatic rotation off spent accounts (quota sources exist for Antigravity, Claude, and Codex).
- Reviews can use a cross-family panel (`--review`, `--reviewer-panel`), and protected paths in `.claudexor/config.yaml` force a human decision before matching changes are applied.
- Budget and cost are tracked as auditable facts (unknown cost is never reported as $0), and there is no telemetry.
- A macOS app adds threads, account/quota dashboards, and running threads on remote Linux/macOS hosts over SSH; it also integrates as a plugin into hosts such as Hermes, Pi, and OpenClaw.

## Best for

- Developers with several AI coding subscriptions who want to rotate between them when quotas run out.
- Racing two agents on the same task and having a different model family review the result.
- Keeping agent changes as reviewable patches instead of letting an agent edit the working tree directly.

## Quick start

Install the CLI and daemon (Node.js 24.15+):

```bash
npm install -g claudexor
claudexor doctor
```

Sign in through Claudexor (not the bare vendor CLI), then ask from a project:

```bash
claudexor auth login codex    # or: claude, cursor
cd /path/to/your/project
claudexor ask "Explain how this project is organized and where its tests live."
```

Other common commands: `claudexor agent "fix the failing auth refresh test" --harness codex`, `claudexor best-of "..." --harness codex,claude --n 2`, `claudexor inspect <run_id>`, and `claudexor apply <run_id> --dry-run`.

## Things to know

- The macOS app requires macOS 26 or newer; the npm CLI runs on macOS and Linux, and Windows support is partial (login and runs are not qualified yet).
- You need at least one logged-in vendor CLI (`codex`, `claude`, `cursor-agent`, `opencode`, `agy`, or `grok`) or a provider API key; API keys are a paid fallback.
- `claudexor doctor` on a cold cache can contact configured providers and incur charges.
- The project moves fast (README states v6.9.0) and retired commands hard-error rather than aliasing, so expect breaking changes between majors.
- License is MIT, written by Anton Razzhigaev; it is also the execution layer inside the author's Ouroboros agent.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [razzant/claudexor](https://github.com/razzant/claudexor) · TypeScript · MIT
- Stars: 547 · Forks: 62 · Open issues: 35
- Homepage: https://claudexor.ai/
- Topics: agent-orchestration, ai-agents, ai-coding, ai-coding-assistant, claude-code, cli, code-review, codex, codex-cli, coding-agent, cursor-agent, cursor-ai, developer-tools, local-first, macos, mcp, mcp-server, multi-account, multi-agent, opencode
- Last push: 2026-12-23
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/razzant/claudexor
- Site: https://claudexor.ai/
- npm: https://www.npmjs.com/package/claudexor

## Related

- Category: [[AI Coding Agents]]
- See also: [[Hermes Agent]] (Claudexor installs into Hermes as a coding-agent plugin)
