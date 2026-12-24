---
type: tool
name: "Matt Pocock Skills"
category: "Skills & Agent Frameworks"
category_id: "skills-prompts"
tool_type: "skill"
url: "https://github.com/mattpocock/skills"
repo: "mattpocock/skills"
status: "reviewed"
description: "Matt Pocock's set of small, composable agent skills for disciplined engineering: grilling sessions, TDD, specs, tickets, code review, and architecture."
tags:
  - "tool"
  - "category/skills-prompts"
  - "agent-skills"
  - "claude-code"
  - "tdd"
  - "engineering"
  - "codex"
  - "workflow"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# Matt Pocock Skills

> [!summary] Matt Pocock Skills is a collection of small, composable agent skills from his own `.agents` directory that push coding agents toward real engineering practice: aligning on intent, shared domain language, TDD, and good module design.

## What it does

- Skills are split into user-invoked ones you type (orchestrators such as `/grill-me`, `/to-spec`, `/implement`) and model-invoked ones the agent can pick up itself (such as `tdd`, `diagnosing-bugs`, `code-review`).
- `/grill-me` and `/grill-with-docs` make the agent interview you until the design is clear; the docs version also maintains a `GLOSSARY.md` shared language and ADRs.
- Engineering flow: `/to-spec` turns a conversation into a spec on your issue tracker, `/to-tickets` breaks it into blocking-linked tickets, and `/implement` or `/implement-spec` builds them with TDD and closes with a two-axis code review.
- `/improve-codebase-architecture` surveys a codebase for "deepening" opportunities and produces an HTML report; `/wayfinder` plans work too big for one session; `/retro` suggests environment improvements after a session.
- Productivity skills include `/handoff` (compact a conversation for another agent), `/teach`, `/to-questionnaire`, and `/wait-what`.
- `/setup-matt-pocock-skills` configures each repo once: issue tracker (GitHub, GitLab, local files), triage labels, and where docs are saved.

## Best for

- Making Claude Code or Codex ask clarifying questions before writing code.
- Running a spec, tickets, TDD, and review loop on real projects without a heavy framework.
- Keeping an agent-built codebase from turning into a ball of mud.
- Handing work off cleanly between agent sessions.

## Quick start

Pick one install method per agent (plugin or skills.sh, not both, or every skill appears twice). Claude Code:

```bash
claude plugin install mattpocock-skills@claude-plugins-official
```

Cursor and other agents (editable copies, updated by hand with `npx skills@latest update`):

```bash
npx skills@latest add mattpocock/skills -a cursor
```

Include `setup-matt-pocock-skills` when asked, then run `/setup-matt-pocock-skills` once per repo before using the engineering skills.

## Things to know

- The README positions it as a lighter, more controllable alternative to process frameworks such as GSD, BMAD, and Spec-Kit.
- Skills are meant to be adapted; the skills.sh install copies editable files into your project, while plugin installs update themselves.
- The GitHub repo page lists an MIT license.
- Several skills assume an issue tracker; local Markdown files are an option if you do not use GitHub or GitLab.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [mattpocock/skills](https://github.com/mattpocock/skills) · Shell · MIT
- Stars: 355,806 · Forks: 30,132 · Open issues: 233
- Homepage: https://aihero.dev/skills
- Last push: 2026-12-21
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/mattpocock/skills
- skills.sh: https://skills.sh/mattpocock/skills
- Newsletter: https://www.aihero.dev/s/skills-newsletter

## Related

- Category: [[Skills & Agent Frameworks]]
- See also: [[BMAD-METHOD]] (the heavier process framework these skills are positioned against)
- See also: [[Allium]] (spec-driven alternative for capturing intent)
