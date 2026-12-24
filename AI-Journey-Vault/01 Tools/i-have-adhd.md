---
type: tool
name: "i-have-adhd"
category: "Skills & Agent Frameworks"
category_id: "skills-prompts"
tool_type: "skill"
url: "https://github.com/ayghri/i-have-adhd"
repo: "ayghri/i-have-adhd"
status: "reviewed"
description: "Coding-assistant skill that makes replies ADHD-friendly: next action first, numbered steps, no preamble or filler."
tags:
  - "tool"
  - "category/skills-prompts"
  - "agent-skill"
  - "claude-code"
  - "prompting"
  - "output-style"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# i-have-adhd

> [!summary] i-have-adhd is a skill for coding assistants that makes their answers ADHD-friendly, leading with the next action, numbering steps and cutting filler.

## What it does

- Rewrites how your coding assistant formats replies: action first, numbered steps, and one concrete next step at the end.
- Applies 10 rules: lead with the next action, number multi-step tasks, end with one next step, suppress tangents, restate state every turn, give specific time estimates, make wins visible, report errors matter-of-factly, cap lists at 5 items, and skip preamble, recap and closers.
- Ships as a Claude Code plugin and skill, with the full rule text in `skills/i-have-adhd/SKILL.md`.
- Can be invoked with `/i-have-adhd` after install.

## Best for

- Anyone who finds long, chatty agent replies hard to scan, with or without an ADHD diagnosis.
- Debugging sessions where you want the fix and the command to run, not a discussion.
- Forking and tuning a personal response-style skill.

## Quick start

Paste this into your coding assistant's prompt and let it install itself:

```text
Install the i-have-adhd skill/plugin from https://github.com/ayghri/i-have-adhd, refer to the repo's AGENTS.md for instructions.
```

Manual steps are in the repo's `INSTALL.md`. To use your own edited fork in Claude Code:

```bash
claude plugin uninstall i-have-adhd
claude plugin marketplace remove i-have-adhd
claude plugin marketplace add <your-username>/i-have-adhd
claude plugin install i-have-adhd@i-have-adhd
```

Restart the assistant, then run `/i-have-adhd`.

## Things to know

- It is a prompt-style skill only; it changes output formatting, not what the agent can do.
- Loosely based on the book "The Adult ADHD Tool Kit" by J. Russell Ramsay and Anthony L. Rostain, adapted for LLM responses.
- MIT licensed. The README is translated into many languages.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [ayghri/i-have-adhd](https://github.com/ayghri/i-have-adhd) · Python · MIT
- Stars: 67,514 · Forks: 3,984 · Open issues: 51
- Topics: adhd, claude-, claude-code-plugin, claude-skills, developer-tools, productivity
- Last push: 2026-12-10
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/ayghri/i-have-adhd
- Skill text: https://github.com/ayghri/i-have-adhd/blob/HEAD/skills/i-have-adhd/SKILL.md

## Related

- Category: [[Skills & Agent Frameworks]]
- See also: [[UI UX Pro Max]] (another skill installed into coding assistants)
