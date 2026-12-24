---
type: tool
name: "Ponytail"
category: "Skills & Agent Frameworks"
category_id: "skills-prompts"
tool_type: "skill"
url: "https://github.com/DietrichGebert/ponytail"
repo: "DietrichGebert/ponytail"
status: "reviewed"
description: "Skill and plugin for coding agents that writes only the code a task needs, reuses existing code, and keeps tests and security checks."
tags:
  - "tool"
  - "category/skills-prompts"
  - "skill"
  - "plugin"
  - "claude-code"
  - "codex"
  - "code-review"
  - "token-saving"
  - "agents"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# Ponytail

> [!summary] Ponytail is a skill and plugin for AI coding agents that makes them write only the code a task needs, reusing what already exists, while never cutting validation, security or tests.

## What it does
- It is one prompt (`skills/ponytail/SKILL.md`, with a compact `AGENTS.md` version) that puts a "lazy senior dev" inside your agent. Before writing code it climbs a ladder: does this need to exist, is it already in the codebase, does the standard library or platform do it, can an installed dependency do it, can it be one line, and only then the minimum that works.
- Logic with branches, loops, parsing, money or security leaves one small test behind, and every reply ends with what was skipped or not checked.
- `/ponytail-review` reviews the current diff and the code it touches for bugs, security, load, missing tests, speed and what to cut; `/ponytail-audit` does the same for the whole repo, ranked by priority.
- `/ponytail-task-to-pr` turns a ticket or issue into a GitHub PR in its own worktree, then runs up to 10 rounds of fresh-reviewer inline comments and fixes. It never merges.
- `/ponytail-debt` collects deferred `shortcut:` comments into a ledger; `/ponytail [lite|full|ultra|off]` sets the intensity.
- In Claude Code, a "band" above the prompt shows task cost, tokens, agent time, code reuse and test status, with a local board dashboard of past sessions.

## Best for
- Stopping agents from over-engineering (for example building a 335-line date picker instead of reusing an `Input type="date"`).
- Cutting token cost and time on agent coding sessions without losing safety checks.
- Senior-style code reviews and whole-repo audits from inside the agent.
- Running several task-to-PR jobs in parallel worktrees.

## Quick start
Claude Code (two separate prompts):

```text
/plugin marketplace add DietrichGebert/ponytail
/plugin install ponytail@ponytail
```

Codex:

```bash
codex plugin marketplace add DietrichGebert/ponytail
codex plugin add ponytail@ponytail
```

Then open `/hooks` in Codex, trust its two lifecycle hooks and start a new thread. For any other agent, copy `AGENTS.md` into your project or install `skills/ponytail/SKILL.md` as a skill (see `INSTALL.md` for Cursor, Copilot, OpenCode, Gemini and others).

## Things to know
- The project's own benchmark (Claude Code, 39 tasks, Opus 5.5, 5 runs each) reports 53% less code, 41% less time, 26% lower cost and 45% fewer tokens, with 98% of risky logic shipping with a test versus 68% without it. These are the author's numbers.
- Commands need a skill-capable host (Claude Code, Codex, OpenCode, Gemini, Antigravity CLI, Hermes Agent, Grok Build and others). Cursor gets level switching only via hooks; rule-file adapters get the always-on ruleset without commands.
- The band needs Claude Code 2.1.290 or later and does not show in the VS Code chat panel, cloud sessions or `claude -p`.
- Only install from `DietrichGebert/ponytail` on GitHub or `@dietrichgebert/ponytail` on npm; it never ships `.exe` or `.dll` files.
- MIT licensed; main repo language is JavaScript.
- Added from a direct link; no reel source was recorded.

## Repo facts
<!-- repo-facts:start -->
- Repo: [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) · JavaScript · MIT
- Stars: 219,139 · Forks: 12,970 · Open issues: 467
- Homepage: https://ponytail.dev
- Topics: agent-skills, ai-agents, claude, claude-code, claude-code-plugin, cursor-rules, developer-tools, llm, prompt-engineering, yagni
- Last push: 2026-12-14
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links
- GitHub: https://github.com/DietrichGebert/ponytail
- Site: https://ponytail.dev
- npm: https://www.npmjs.com/package/@dietrichgebert/ponytail
- Install guide: https://github.com/DietrichGebert/ponytail/blob/main/INSTALL.md

## Related
- Category: [[Skills & Agent Frameworks]]
- See also: [[Karpathy Skills]] (similar idea of a behavior-shaping skill for coding agents)
- See also: [[TokenEconomizer]] (also aims to cut agent token use)
- See also: [[Superpowers]] (another workflow skill pack for Claude Code)
