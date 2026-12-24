---
type: tool
name: "UI UX Pro Max"
category: "Design & Frontend"
category_id: "design-frontend"
tool_type: "skill"
url: "https://github.com/nextlevelbuilder/ui-ux-pro-max-skill"
repo: "nextlevelbuilder/ui-ux-pro-max-skill"
status: "reviewed"
description: "Agent skill that generates tailored design systems (style, palette, fonts, patterns) so coding assistants build better UI across 22 stacks."
tags:
  - "tool"
  - "category/design-frontend"
  - "ui-ux"
  - "design-system"
  - "agent-skill"
  - "claude-code"
  - "frontend"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# UI UX Pro Max

> [!summary] UI UX Pro Max is an AI agent skill that gives coding assistants design intelligence, generating a tailored design system (pattern, style, colors, fonts, anti-patterns) before they build UI.

## What it does

- Installs as a skill into AI coding assistants and activates automatically when you ask for UI/UX work, or through `/ui-ux-pro-max` in Kiro, Roo Code and KiloCode.
- Runs a design system generator: five parallel searches across product types, styles, palettes, landing patterns and font pairings, then a reasoning engine with BM25 ranking and industry rules.
- Ships searchable data: 80 UI styles (51 active), 194 color palettes, 74 font pairings, 25 chart types, 141 UX guidelines and 194 industry reasoning rules.
- Gives stack-specific guidance for 22 stacks, including React, Next.js, Vue, Svelte, SwiftUI, Flutter, Jetpack Compose and HTML with Tailwind (the default).
- Includes a Python `search.py` script that can print a design system, export design tokens (DTCG or CSS) and persist a `MASTER.md` design system with per-page overrides.
- Ends with a pre-delivery checklist covering contrast, focus states, reduced motion and responsive breakpoints.

## Best for

- Getting an agent to produce landing pages and dashboards that look designed instead of generic.
- Choosing a style, palette and typography that fit a specific industry, such as a spa, fintech app or healthcare dashboard.
- Retheming an existing app by mapping hard-coded styles to semantic tokens.
- Generating reusable design tokens for a project.

## Quick start

```bash
# Install the CLI, then install the skill for your assistant
npm install -g ui-ux-pro-max-cli
cd /path/to/your/project
uipro init --ai claude      # or cursor, windsurf, codex, copilot, gemini, all, ...
```

In Claude Code you can also install it as a plugin:

```
/plugin marketplace add nextlevelbuilder/ui-ux-pro-max-skill
/plugin install ui-ux-pro-max@ui-ux-pro-max-skill
```

Then just ask, for example: "Build a landing page for my SaaS product". Use `uipro init --ai cursor --global` to install once for all projects.

## Things to know

- Requires Python 3.x for the search script; it uses only the standard library and makes no network calls.
- The npm package is `ui-ux-pro-max-cli` and installs the `uipro` command; older `uipro-cli` releases are stale.
- This repo is the free basic version under the MIT license; a paid premium tier at uupm.cc adds brand identity, logo, slides and image generation.
- Supports a long list of assistants, including Claude Code, Cursor, Windsurf, Codex CLI, Gemini CLI, GitHub Copilot, OpenCode and Kiro.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) · Python · MIT
- Stars: 167,856 · Forks: 17,548 · Open issues: 101
- Homepage: https://www.uupm.cc/
- Topics: ai-skills, antigravity, claude, claude-code, codex, command-line, copilot, cursor-ai, html5, kiro, landing-page, mobile-ui, qoder, react, tailwindcss, trae, ui-design, uikit, windsurf-ai
- Last push: 2026-12-23
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- Site: https://uupm.cc
- npm: https://www.npmjs.com/package/ui-ux-pro-max-cli

## Related

- Category: [[Design & Frontend]]
- See also: [[i-have-adhd]] (another installable skill that changes how a coding agent behaves)
