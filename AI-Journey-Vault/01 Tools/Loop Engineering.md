---
type: tool
name: "Loop Engineering"
category: "Skills & Agent Frameworks"
category_id: "skills-prompts"
tool_type: "repo"
url: "https://github.com/cobusgreyling/loop-engineering"
repo: "cobusgreyling/loop-engineering"
status: "reviewed"
description: "Pattern library and CLI for designing loops that discover work, hand it to AI coding agents, verify results and persist state."
tags:
  - "tool"
  - "category/skills-prompts"
  - "coding-agents"
  - "automation"
  - "patterns"
  - "cli"
  - "claude-code"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# Loop Engineering

> [!summary] Loop Engineering is a pattern library plus the `@cobusgreyling/loop` CLI for building systems that discover work, hand it to AI coding agents, verify results and persist state, instead of prompting agents by hand.

## What it does

- It provides ready patterns such as Daily Triage, Thin loop, PR Babysitter, CI Sweeper, Dependency Sweeper, Changelog Drafter, Post-Merge Cleanup and Issue Triage, each with a cadence, starting level and cost rating.
- The `npx @cobusgreyling/loop` CLI offers `init`, `doctor`, `status`, `audit` and `cost` commands; `init` scaffolds a loop for a chosen pattern and tool.
- It supports Claude Code (default), Grok, Codex and OpenCode, with examples for OpenClaw and GitHub Actions.
- Loops roll out in levels: L1 report-only, then L2 assisted, then L3 unattended once the verifier has been right for a week.
- A "Loop Ready" score rates a repo and weights recent runs more than files on disk, so a stale `STATE.md` does not count as L3.

## Best for

- Keeping a repo healthy with scheduled agent triage of issues, CI and dependencies.
- Having an agent babysit pull requests or sweep failing CI.
- Running a minimal agent loop in GitHub Actions with the thin-loop starter.
- Turning a feature or refactor into small agent-made PRs via the refactor path.

## Quick start

Scaffold a daily-triage loop, check it, and estimate its cost:

```bash
npx @cobusgreyling/loop init . --pattern daily-triage --tool claude
npx @cobusgreyling/loop doctor .
npx @cobusgreyling/loop cost --pattern daily-triage --level L1
```

`--tool` defaults to `claude`; swap in `grok`, `codex` or `opencode`. Week one is report-only. See `docs/QUICKSTART.md` for the full walkthrough.

## Things to know

- The license is MIT.
- The README warns that token costs can explode and that unattended loops make unattended mistakes; read the failure-modes, anti-patterns and safety docs first.
- It is explicitly not a "rewrite the module" button; it is about operating agents around a codebase.
- It is inspired by Addy Osmani and Boris Cherny; companion repos (memory-engineering, harness-foundry, outerloop, fleet-engineering, goal-engineering) are optional extras.
- Older standalone packages such as `loop-init` and `loop-audit` remain supported.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [cobusgreyling/loop-engineering](https://github.com/cobusgreyling/loop-engineering) · TypeScript · MIT
- Stars: 11,957 · Forks: 1,592 · Open issues: 60
- Homepage: https://cobusgreyling.github.io/loop-engineering/
- Topics: agentic-ai, ai-agents, ai-coding, anthropic, automation, claude, claude-code, codex, coding-agents, devops-automation, devtools, github-actions, grok, llm, loop-engineering, mcp, prompt-engineering
- Last push: 2026-12-23
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/cobusgreyling/loop-engineering
- Site: https://cobusgreyling.github.io/loop-engineering/
- Article: https://cobusgreyling.substack.com/p/loop-engineering

## Related

- Category: [[Skills & Agent Frameworks]]
- See also: [[Addy Osmani Agent Skills]] (same author inspired the loop engineering idea)
- See also: [[ECC]] (agent harness that loops can drive)
