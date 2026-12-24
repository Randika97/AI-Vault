---
type: tool
name: "Addy Osmani Agent Skills"
category: "Skills & Agent Frameworks"
category_id: "skills-prompts"
tool_type: "skill"
url: "https://github.com/addyosmani/agent-skills"
repo: "addyosmani/agent-skills"
status: "reviewed"
description: "Addy Osmani's pack of 26 production-grade engineering skills and lifecycle slash commands for AI coding agents."
tags:
  - "tool"
  - "category/skills-prompts"
  - "agent-skills"
  - "claude-code"
  - "coding-agents"
  - "workflows"
  - "best-practices"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# Addy Osmani Agent Skills

> [!summary] A pack of 26 Markdown agent skills, 5 reviewer personas and 10 lifecycle slash commands that make AI coding agents follow senior-engineer workflows from spec to ship.

## What it does

- It maps the development lifecycle (Define, Plan, Build, Verify, Review, Ship) to slash commands such as `/spec`, `/plan`, `/build`, `/test`, `/review`, `/webperf`, `/a11y`, `/code-simplify` and `/ship`.
- Each skill is a `SKILL.md` workflow with steps, verification gates, red flags and an "anti-rationalization" table that rebuts common excuses for skipping steps such as "I'll add tests later".
- Skills cover spec-driven development, task breakdown, incremental implementation, TDD, context engineering, debugging, code review, security hardening, performance, accessibility, CI/CD, ADRs and observability.
- `/build auto` generates the plan and implements every task in one approved pass, still test-driven and committed per task, pausing on failures or risky steps.
- It ships specialist personas (code-reviewer, test-engineer, security-auditor, web-performance-auditor, accessibility-auditor) plus reference checklists for security, performance, accessibility and observability.
- Skills also activate automatically by context, for example API design work triggers `api-and-interface-design`.

## Best for

- Giving Claude Code, Cursor, Codex or Gemini CLI a consistent spec, plan, build, test and review discipline.
- Adding quality gates (tests, reviews, security, accessibility) to agent-written code before merge.
- Rolling out an engineering standard across a team that uses several different coding agents.
- Borrowing well-structured skill examples when writing your own skills.

## Quick start

Install all skills into any supported agent with the open skills CLI:

```bash
npx skills add addyosmani/agent-skills            # install all 26 skills
npx skills add addyosmani/agent-skills --list     # browse before installing
npx skills add addyosmani/agent-skills --skill test-driven-development
```

Or install as a Claude Code plugin from inside Claude Code:

```
/plugin marketplace add addyosmani/agent-skills
/plugin install agent-skills@addy-agent-skills
```

For Cursor, the README says to sync skills into `.cursor/skills/` and keep only short policies in `.cursor/rules/*.mdc` (see `docs/cursor-setup.md`).

## Things to know

- The license is MIT.
- The lifecycle slash commands are Claude Code (and Gemini/Antigravity) wrappers; in Copilot you invoke the skills by name instead.
- In Claude Code, `/review` collides with a built-in command, so use `/agent-skills:review`.
- If the Claude marketplace install fails with SSH errors, use the HTTPS repo URL or set `git config --global url."https://github.com/".insteadOf git@github.com:`.
- The skills draw on Google engineering practices (Hyrum's Law, Beyonce Rule, Chesterton's Fence, trunk-based development); `docs/comparison.md` compares the pack with Superpowers and Matt Pocock's skills.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) · JavaScript · MIT
- Stars: 126,365 · Forks: 13,143 · Open issues: 109
- Homepage: https://skills.addy.ie
- Topics: agent-skills, antigravity, claude-code, codex, cursor, skills
- Last push: 2026-12-22
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/addyosmani/agent-skills
- Docs: https://github.com/addyosmani/agent-skills/tree/main/docs

## Related

- Category: [[Skills & Agent Frameworks]]
- See also: [[ECC]] (larger agent harness with skills, hooks and memory)
- See also: [[Loop Engineering]] (loop patterns inspired by Addy Osmani)
- See also: [[BMAD-METHOD]] (another structured agent development method)
