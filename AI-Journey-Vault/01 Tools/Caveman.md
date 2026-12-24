---
type: tool
name: "Caveman"
category: "Developer Tools & CLIs"
category_id: "dev-tools"
tool_type: "repo"
url: "https://github.com/JuliusBrussee/caveman"
repo: "JuliusBrussee/caveman"
status: "reviewed"
description: "Skill plus local proxy for coding agents that shortens answers and shrinks tool output to cut token costs, keeping every original recoverable."
tags:
  - "tool"
  - "category/dev-tools"
  - "tokens"
  - "cost-reduction"
  - "claude-code"
  - "proxy"
  - "cli"
  - "skill"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# Caveman

> [!summary] Caveman is a skill and local proxy for coding agents that makes them answer in short, structured sentences and compresses what they read (logs, diffs, test output, web pages) to cut token costs, while keeping every original on disk.

## What it does

- The "Say less" voice (`/caveman`, `/ultracave`, `/megacave`) makes the agent answer first, one idea per sentence, while leaving code, commands, paths, and error messages untouched.
- The "Read less" proxy shrinks logs, code, diffs, JSON, CSV, docs, and test output before the model reads them; its `trim-2` local model keeps only the lines relevant to your question and folds old tool output when prompt-cache math says it pays.
- "Auto" (needs a free account) picks the model and effort for each request; "Blocks" lets agents reuse saved scripts instead of rewriting them; "Browse" returns compressed web pages.
- CLI commands include `caveman claude` (start an agent through caveman), `caveman status`, `caveman on/off <rock>`, `caveman learn` (where your tokens go), `caveman shrink -- <cmd>`, `caveman stats`, and `caveman doctor`.
- In-agent extras: `/caveman-commit`, `/caveman-review`, `/caveman-compress <file>` for shrinking CLAUDE.md-style memory files, and `cavecrew` subagents.
- Works with Claude Code, Codex, Gemini CLI, OpenCode, and the README says 30+ other agents.

## Best for

- Cutting the cost of long Claude Code or Codex sessions that read a lot of logs and test output.
- Getting shorter, less chatty agent replies without changing your own prompts.
- Compressing large memory files such as `CLAUDE.md` to save context.
- Measuring where an agent's tokens go with `caveman learn` and `caveman stats`.

## Quick start

Full install (finds your agents and logins, then shows what it will change; needs Node.js 22.13+):

```bash
npx @caveman-ai/cli@latest
```

If you only want the short-answer skill without the proxy:

```bash
npx skills add JuliusBrussee/caveman -g
```

Then type `/caveman` (or `$caveman` in Codex); say `stop caveman` to turn it off. On Windows the all-agents installer is `irm https://raw.githubusercontent.com/JuliusBrussee/caveman/v5.1.0/install.ps1 | iex`.

## Things to know

- Licensed Apache-2.0; "Caveman" and the rock logo are trademarks of the author.
- The CLI sends usage telemetry by default (commands, token counts, install ID, OS, IP, but not prompts or code); turn it off with `caveman telemetry off` or `DO_NOT_TRACK=1`.
- The Auto router sends your latest prompts and attached context to Caveman Cloud when you sign in and select it; `caveman off routing` stops this.
- Benchmark numbers in the README are the author's own controlled runs, and the README itself notes results vary and some measurements are interim.
- The repo also promotes a separate desktop app (Caveman Code) and a paid Caveman Cloud for observability and evals of agents you build.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) · Go · Apache-2.0
- Stars: 128,346 · Forks: 7,525 · Open issues: 198
- Homepage: https://docs.caveman.so/caveman
- Topics: ai, anthropic, caveman, claude, claude-code, llm, meme, prompt-engineering, skill, tokens
- Last push: 2026-12-23
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/JuliusBrussee/caveman
- Site: https://caveman.so
- Docs: https://docs.caveman.so

## Related

- Category: [[Developer Tools & CLIs]]
- See also: [[Karpathy Skills]] (another lightweight way to tune coding-agent behaviour)
