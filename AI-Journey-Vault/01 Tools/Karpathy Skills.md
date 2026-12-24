---
type: tool
name: "Karpathy Skills"
category: "Skills & Agent Frameworks"
category_id: "skills-prompts"
tool_type: "skill"
url: "https://github.com/multica-ai/andrej-karpathy-skills"
repo: "multica-ai/andrej-karpathy-skills"
status: "reviewed"
description: "A single CLAUDE.md of four coding principles, based on Andrej Karpathy's notes on LLM coding pitfalls, to make Claude Code more careful and minimal."
tags:
  - "tool"
  - "category/skills-prompts"
  - "claude-md"
  - "claude-code"
  - "guidelines"
  - "cursor-rules"
  - "karpathy"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# Karpathy Skills

> [!summary] Karpathy Skills is a single `CLAUDE.md` file (also packaged as a Claude Code plugin and a Cursor rule) with four principles, drawn from Andrej Karpathy's observations, that reduce wrong assumptions, over-engineering, and drive-by edits by coding agents.

## What it does

- Think Before Coding: state assumptions, present multiple interpretations, push back, and stop to ask when confused.
- Simplicity First: write the minimum code that solves the problem, with no speculative features, abstractions, or configurability.
- Surgical Changes: touch only what the request needs, match existing style, and only clean up orphans your own change created.
- Goal-Driven Execution: turn tasks into verifiable goals (for example write a failing test, then make it pass) and state a short plan with a check per step.
- Ships as a Claude Code plugin, a plain `CLAUDE.md` to drop into a project, and a committed Cursor rule (`.cursor/rules/karpathy-guidelines.mdc`).

## Best for

- Reducing unnecessary diffs and over-complicated code from Claude Code.
- Getting clarifying questions before implementation rather than after mistakes.
- A quick baseline to merge into an existing project `CLAUDE.md` or Cursor rules.

## Quick start

Claude Code plugin:

```
/plugin marketplace add forrestchang/andrej-karpathy-skills
/plugin install andrej-karpathy-skills@karpathy-skills
```

Or drop the file into a new project:

```bash
curl -o CLAUDE.md https://raw.githubusercontent.com/forrestchang/andrej-karpathy-skills/main/CLAUDE.md
```

For Cursor, see `CURSOR.md` in the repo for using the bundled project rule.

## Things to know

- MIT licensed.
- The install commands in the README still point to `forrestchang/andrej-karpathy-skills`, while the repo now lives under `multica-ai`; GitHub normally redirects, but use the current path if a command fails.
- The guidelines deliberately favour caution over speed; the README says to use judgment on trivial changes.
- It is a set of instructions, not a tool, so results depend on how well the model follows them.
- The author promotes a related project, Multica, a platform for running coding agents with reusable skills.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) · Language not listed · No license listed
- Stars: 242,770 · Forks: 24,168 · Open issues: 142
- Last push: 2026-04-20
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/multica-ai/andrej-karpathy-skills
- Source post: https://x.com/karpathy/status/2015883857489522876

## Related

- Category: [[Skills & Agent Frameworks]]
- See also: [[Matt Pocock Skills]] (fuller skill set built on similar engineering principles)
- See also: [[Caveman]] (another way to tune coding-agent output)
