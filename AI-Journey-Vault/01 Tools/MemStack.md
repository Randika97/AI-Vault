---
type: tool
name: "MemStack"
category: "Skills & Agent Frameworks"
category_id: "skills-prompts"
tool_type: "plugin"
url: "https://github.com/cwinvestments/memstack"
repo: "cwinvestments/memstack"
status: "reviewed"
description: "Claude Code plugin and MCP skill loader with persistent session memory, safety hooks, and 87 free on-demand skills (more with Pro)."
tags:
  - "tool"
  - "category/skills-prompts"
  - "claude-code"
  - "memory"
  - "agent-skills"
  - "mcp"
  - "hooks"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# MemStack

> [!summary] MemStack is a Claude Code plugin and MCP skill loader that adds persistent session memory, safety hooks, and a large catalog of on-demand skills (87 free, 44 more behind a Pro license).

## What it does

- Skills load on demand through an MCP catalog, so only the skill matching the current task enters context; categories include Core, Security, Deployment, Development, Business, Content, SEO, Marketing, Product, and Automation.
- The free base includes SQLite-backed persistent memory with semantic vector search, session diaries (`diary`), past-session recall (`echo`), task tracking (`work`), and project state handoffs.
- Hooks inject recent diary and observation summaries at session start, log file writes and bash commands to `.claude/observations/`, block whole-file reads of secret-bearing paths, refuse junk shell redirections, and gate session end on a verification check.
- TokenStack context compression shrinks tool output before it reaches the API, and TTS voice notifications alert you when tasks finish or need attention.
- A localhost dashboard (port 3333) shows skill stats, token burn, a memory browser, and a Manager/Builder/Reviewer agent monitor.

## Best for

- Keeping context and decisions across many Claude Code sessions on the same projects.
- Freelancers and solo founders who want ready-made skills for deployment checks, security audits, proposals, and marketing copy.
- Adding guardrail hooks (secret-read guard, verify gate) to Claude Code without writing them yourself.

## Quick start

Step 1, in Claude Code (installs the free skills):

```
/plugin marketplace add cwinvestments/memstack
/plugin install memstack@cwinvestments-memstack
```

Step 2, in a terminal (installs the engine; on Windows):

```bash
pip install --upgrade memstack-skill-loader
python -m memstack_skill_loader doctor
```

Step 3, register the MCP server against the same Python:

```bash
claude mcp add --scope user memstack-skills -- python -m memstack_skill_loader
```

On macOS/Linux, install into `~/.memstack-venv` and use `~/.memstack-venv/bin/python` in both steps. Fully restart Claude Code, then type `list skills` to confirm the free skills loaded.

## Things to know

- It is open-core: 87 skills are free, while 44 Pro-exclusive skills require a paid license from memstack.pro and are downloaded from the vendor's server; newly added skills start as Pro and drop to free after 90 days unless marked permanent-Pro.
- The most common setup failure is registering the MCP server against a different Python than the one that has the package installed; the README's troubleshooting section covers it.
- Each refusing hook has a kill switch environment variable (for example `MEMSTACK_NO_SECRET_GUARD=1`), and the README documents what the guards do not cover.
- It is Claude Code specific; license is MIT (CW Affiliate Investments LLC).
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [cwinvestments/memstack](https://github.com/cwinvestments/memstack) · Python · MIT
- Stars: 434 · Forks: 44 · Open issues: 2
- Homepage: https://memstack.pro
- Topics: ai-coding, anthropic, claude, claude-code, developer-tools, mcp, skills, vibe-coding
- Last push: 2026-11-12
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/cwinvestments/memstack
- Site: https://memstack.pro

## Related

- Category: [[Skills & Agent Frameworks]]
- See also: [[Awesome Claude Skills]] (broader directory of Claude skills)
