---
type: tool
name: "ECC"
category: "Skills & Agent Frameworks"
category_id: "skills-prompts"
tool_type: "plugin"
url: "https://github.com/affaan-m/ECC"
repo: "affaan-m/ECC"
status: "reviewed"
description: "Agent harness system adding agents, skills, hooks, memory and security scanning to Claude Code, Codex, Cursor, OpenCode and more."
tags:
  - "tool"
  - "category/skills-prompts"
  - "claude-code"
  - "agent-skills"
  - "hooks"
  - "memory"
  - "security"
  - "codex"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# ECC

> [!summary] ECC is an MIT-licensed agent harness system that installs agents, skills, hooks, rules, memory and AgentShield security scanning into Claude Code and other coding agents so they plan, test, review and learn consistently.

## What it does

- It enforces a plan, test, implement, review, verify, remember, improve workflow across sessions.
- The README lists 72 agents, 329 skills and 99 legacy command shims covering planning, TDD, review, build repair, security, architecture, docs, frontend, data and ML.
- Hooks and memory provide session summaries, continuous learning of "instincts", context-budget controls and cross-harness handoffs through a shared vault.
- Common entry points include `/ecc:plan`, `/code-review`, `/ecc:review-pr`, `/build-fix`, `/refactor-clean`, `/context-budget`, `/save-session` and `/resume-session`.
- AgentShield scans prompts, hooks, MCP config, permissions, secrets and agent files.
- It works best with Claude Code, has native Codex and Qoder plugin paths, and capability-limited adapters for Cursor, OpenCode, Gemini, Zed, GitHub Copilot, Antigravity and Qwen.

## Best for

- Turning Claude Code into a full engineering system with planning, TDD and review built in.
- Sharing memory and handoffs between several coding agents on one project.
- Auditing agent configuration, hooks and MCP setups for security problems.
- Picking selected skills, rules or agents from a very large catalog.

## Quick start

Run the guided setup (needs Node.js 18+, Git and Claude Code 2.1+ on PATH):

```bash
npx ecc-universal@2.2.3 setup
```

On Windows PowerShell use `npx.cmd ecc-universal@2.2.3 setup`, choose Global user and Standard hooks, then run `/plugin list` in a new Claude Code session to confirm `ecc@ecc` is enabled.

To configure Claude Code, Codex and Kimi Code together:

```bash
npx ecc-universal@2.2.3 install --guided
```

## Things to know

- The license is MIT.
- Feature parity varies a lot by harness; check the README's platform support matrix before relying on hooks or memory outside Claude Code.
- The catalog is very large; the README recommends starting from the workflow you need rather than installing everything, and offers a low-context, no-hooks path.
- The README itself notes that a version pin is not a security audit; review the release source before running package code.
- The author says he has used Claude Code since its experimental rollout and won an Anthropic x Forum Ventures hackathon in Sep 2025.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [affaan-m/ECC](https://github.com/affaan-m/ECC) · JavaScript · MIT
- Stars: 327,130 · Forks: 47,729 · Open issues: 224
- Homepage: https://ecc.tools
- Topics: ai-agents, anthropic, claude, claude-code, developer-tools, llm, mcp, productivity
- Last push: 2026-12-23
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/affaan-m/ECC

## Related

- Category: [[Skills & Agent Frameworks]]
- See also: [[Addy Osmani Agent Skills]] (smaller, focused engineering skill pack)
- See also: [[OpenAgentsControl]] (another agent control framework)
- See also: [[Loop Engineering]] (patterns for running agents in loops)
