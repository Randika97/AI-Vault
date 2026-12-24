---
type: tool
name: "Taste Skill"
category: "Design & Frontend"
category_id: "design-frontend"
tool_type: "skill"
url: "https://github.com/Leonxlnx/taste-skill"
repo: "Leonxlnx/taste-skill"
status: "reviewed"
description: "Agent skill that gives coding agents design taste: layout direction, copy, asset tools and browser checks for websites and dashboards."
tags:
  - "tool"
  - "category/design-frontend"
  - "agent-skills"
  - "frontend"
  - "web-design"
  - "copywriting"
  - "claude-code"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# Taste Skill

> [!summary] Taste Skill is an agent skill that helps coding agents design and build websites, portfolios and dashboards with real art direction, copywriting and a browser check instead of generic AI-looking pages.

## What it does

- Given a brief and your assets, the skill picks a layout, writes the copy and checks the result in a browser.
- A style selector (`style.mjs`) samples from 56 site and 20 dashboard directions and can scaffold an opening section with `--start` and fonts with `--type`.
- Node scripts inspect images, fonts and video (`look.mjs`), test text placement on photos (`layout.mjs`), and build palettes, gradients, buttons, wordmarks and ink illustrations (`paint.mjs`, `gradient.mjs`, `button.mjs`, `sign.mjs`, `ink.mjs`).
- A separate Taste Copywriting skill handles web copy, navigation and product states on its own.
- It installs as an agent skill or as a Claude Code, Codex or Pi plugin; there is also a TasteCode desktop app at tastecode.dev.

## Best for

- Getting a coding agent to build a landing page or portfolio that does not look templated.
- Designing dashboards with proper task surfaces and controls.
- Writing website copy and navigation labels with an agent.
- Checking crops, type and contrast of a page in a real browser.

## Quick start

Install the design skill into your project with the skills CLI:

```bash
npx skills add https://github.com/Leonxlnx/taste-skill --skill "design-taste-frontend"
```

Or in Claude Code:

```
/plugin marketplace add Leonxlnx/taste-skill
/plugin install taste-skill@taste-skill
```

Then prompt your agent, for example: "Use Taste Skill to build a site for our Friday table tennis night...". Use `--skill taste-copywriting` for the writing skill alone.

## Things to know

- The license is MIT.
- The scripts need Node 22+ and Chrome, Edge or Chromium (set `CHROME_PATH` for a nonstandard location).
- The browser check runs the page's own scripts, so only check trusted local projects and keep screenshots of private pages private.
- The compact 2.6 package leaves out the full kit's templates, asset library and Claude Stop hook; older skills have moved (see the README's Moved skills section).
- The README is long and very detailed; it is available in English, Korean, Chinese, French and German.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) · JavaScript · MIT
- Stars: 132,651 · Forks: 9,026 · Open issues: 52
- Homepage: https://tasteskill.dev
- Topics: agent-skills, ai-agents, anti-slop, claude-code, codex, cursor, design-system, frontend, landing-page, ui-design, web-design
- Last push: 2026-12-23
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/Leonxlnx/taste-skill
- Site: https://tasteskill.dev
- Desktop app: https://tastecode.dev

## Related

- Category: [[Design & Frontend]]
- See also: [[Addy Osmani Agent Skills]] (engineering skills, including frontend-ui-engineering)
- See also: [[agent-browser]] (browser automation for agents)
