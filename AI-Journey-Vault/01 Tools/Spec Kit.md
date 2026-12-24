---
type: tool
name: "Spec Kit"
category: "Skills & Agent Frameworks"
category_id: "skills-prompts"
tool_type: "repo"
url: "https://github.com/github/spec-kit"
repo: "github/spec-kit"
status: "reviewed"
description: "GitHub toolkit and specify CLI that gives coding agents structured Spec-Driven Development, bug-fix, and idea-assessment processes."
tags:
  - "tool"
  - "category/skills-prompts"
  - "spec-driven-development"
  - "coding-agents"
  - "cli"
  - "github"
  - "workflow"
  - "python"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# Spec Kit

> [!summary] Spec Kit is GitHub's open-source toolkit and `specify` CLI that gives AI coding agents structured processes, starting with Spec-Driven Development, where a written specification is carried through planning, tasks, and implementation.

## What it does
- The `specify` CLI bootstraps a project for your chosen coding agent (`specify init my-project --integration copilot`) and installs the process as agent skills or slash commands.
- The core Spec-Driven Development flow runs in the agent chat: `/speckit-constitution` (project principles, once), then per feature `/speckit-specify`, `/speckit-plan`, `/speckit-tasks`, `/speckit-implement`, and `/speckit-converge`, repeating implement and converge until it reports `Converged`.
- Bundled extensions add other processes: bug fixing (`specify extension add bug`, then `/speckit-bug-assess`, `/speckit-bug-fix`, `/speckit-bug-test`, with a verdict of verified, partial, or failed) and idea assessment (`specify extension add assess`, ending in a go, needs-clarification, or kill decision).
- Customization is built from composable pieces: integrations (switch agents), extensions (new commands, quality gates, hooks), presets (adapt templates or enforce standards), workflows and overlays (automate prompts, gates, and shell tasks), and bundles (curated setups for a role or team).
- Community and private catalogs are searchable with `specify extension search`, `specify preset search`, `specify workflow search`, and `specify bundle search`, and it can work offline from local or self-hosted catalogs.
- All artifacts are plain Markdown inside the project (for example `.specify/bugs/<slug>/`), so the specification, plan, and decisions stay reviewable.

## Best for
- Building a new feature or app with an agent while keeping a written spec and plan instead of ad-hoc prompting.
- Structured bug fixing with a recorded root cause and verification.
- Deciding whether an idea is worth building before writing any code.
- Teams that want to enforce organizational standards across agents through presets and private catalogs.

## Quick start
Requires Python 3.11+, `uv`, and a supported AI coding agent:

```bash
uv tool install specify-cli
specify init my-project --integration copilot
cd my-project
```

Then launch your agent in the project directory and run, one step at a time:

```text
/speckit-constitution Create principles focused on code quality, testing, and maintainability.
/speckit-specify Build a photo organizer with albums grouped by date and a tile preview of each album.
/speckit-plan Use Vite with vanilla JavaScript. Keep images local and store metadata in SQLite.
/speckit-tasks
/speckit-implement
/speckit-converge
```

## Things to know
- Works on Linux, macOS, and Windows; the default PowerShell scripts on Windows need PowerShell 7 or newer.
- The slash command syntax shown is GitHub Copilot's default; other agents use their own invocation syntax, documented per integration.
- Catalog listings are not audits, so review community extensions before installing them.
- Written in Python, MIT licensed, and maintained by GitHub with frequent releases.
- Added from a direct link; no reel source was recorded.

## Repo facts
<!-- repo-facts:start -->
- Repo: [github/spec-kit](https://github.com/github/spec-kit) · Python · MIT
- Stars: 156,765 · Forks: 14,051 · Open issues: 227
- Homepage: https://github.github.com/spec-kit/
- Topics: ai, copilot, development, engineering, prd, spec, spec-driven
- Last push: 2026-12-22
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links
- GitHub: https://github.com/github/spec-kit
- Docs: https://github.github.io/spec-kit/
- Methodology: https://github.com/github/spec-kit/blob/main/spec-driven.md

## Related
- Category: [[Skills & Agent Frameworks]]
- See also: [[BMAD-METHOD]] (another structured, spec-first methodology for agentic development)
- See also: [[Superpowers]] (skills that enforce plan-then-implement workflows for coding agents)
