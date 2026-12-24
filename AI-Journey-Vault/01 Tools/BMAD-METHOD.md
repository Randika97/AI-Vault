---
type: tool
name: "BMAD-METHOD"
category: "Skills & Agent Frameworks"
category_id: "skills-prompts"
tool_type: "repo"
url: "https://github.com/bmad-code-org/BMAD-METHOD"
repo: "bmad-code-org/BMAD-METHOD"
status: "reviewed"
description: "Free agile method for AI-driven development: a Chief-of-Staff agent plus specialist agents that turn ideas into specs, architecture, tickets and code."
tags:
  - "tool"
  - "category/skills-prompts"
  - "agile"
  - "context-engineering"
  - "spec-driven"
  - "sdlc"
  - "framework"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# BMAD-METHOD

> [!summary] Free, MIT-licensed agile method for AI-driven development: a "Chief of Staff" agent plus specialist agents that turn an idea into specs, architecture, tickets and working code while keeping decisions explicit.

## What it does

- Installs a set of Agent Skills into your coding tool. The `bmad` agent is the single front door: it runs setup, answers "what next?", and coordinates the specialist agents.
- Sizes the process to the work. Small changes go straight to the dev agent (`bmad-agent-dev`, "Amelia") to build and verify; bigger work goes through analysis (Mary), product/UX/architecture (John, Sally, Winston), slicing into tickets (Sofia), then build.
- Keeps decisions and context as files (briefs, specs, architecture, a ticket tree) so later sessions and teammates inherit them instead of re-guessing.
- Optional modules: Toolsmith (build/evaluate your own skills), Founder (startup business coaching), Creative (writing and decks), Test Architect (risk-based testing), BMad Loop (unattended epic builds), Game Dev Studio.

## Best for

- Spec-driven development where you want the AI to ask and record the important decisions before writing code.
- Solo builders and teams on greenfield projects or existing codebases who want one repeatable workflow.
- Anyone already using Claude Code, Codex, Cursor, Copilot CLI or Qwen Code who wants structure without a paid tool.

## Quick start

Needs a skills-capable coding tool, [uv](https://docs.astral.sh/uv/), Node.js 22+ and Git.

```bash
# Interactive installer: pick modules and coding tools
npx bmad-method

# Headless (CI / scripts)
npx bmad-method install -m method -t claude-code -y
```

Then open your coding tool in the project and ask the `bmad` agent to run `bmad setup`. Use `bmad status` (or `npx bmad-method status`) to check versions, and `npx bmad-method update` to upgrade.

Cursor: register `.cursor-plugin/marketplace.json` from `bmad-code-org/bmad-plugins` under Settings → Plugins, install `bmad-core-tools` first, then `bmad-method`.

## Things to know

- v7 is current. Back up `_bmad/` and `_bmad-output/` before upgrading from v6; `npx bmad-method@6 install` keeps the legacy version.
- `core-tools` is required by every install; `method` is the software-delivery module.
- Customize agents and rules per project in `_bmad/custom/` without forking.
- Docs: https://docs.bmad-method.org · Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD) · Python · Other
- Stars: 57,234 · Forks: 6,296 · Open issues: 35
- Topics: agile, ai, context-engineering, sdlc, spec-driven-development
- Last push: 2026-12-23
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/bmad-code-org/BMAD-METHOD
- Docs: https://docs.bmad-method.org
- Plugins: https://github.com/bmad-code-org/bmad-plugins

## Related

- Category: [[Skills & Agent Frameworks]]
- See also: [[OpenAgentsControl]] (plan-first agents with approval gates)
