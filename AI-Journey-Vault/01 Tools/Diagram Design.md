---
type: tool
name: "Diagram Design"
category: "Design & Frontend"
category_id: "design-frontend"
tool_type: "skill"
url: "https://github.com/cathrynlavery/diagram-design"
repo: "cathrynlavery/diagram-design"
status: "reviewed"
description: "Agent skill that draws on-brand editorial diagrams as self-contained HTML + SVG, with 54 diagram types and Mermaid/draw.io import."
tags:
  - "tool"
  - "category/design-frontend"
  - "agent-skill"
  - "diagrams"
  - "svg"
  - "claude-code"
  - "cursor"
  - "branding"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# Diagram Design

> [!summary] Agent skill that turns a plain-English request into a polished, on-brand diagram as one self-contained HTML + SVG file — 54 diagram types, no Mermaid look.

## What it does

- Ask your agent for something like "an architecture diagram of my app: frontend, backend, database, Redis cache". The skill picks a diagram type, states its plan and writes one `.html` file you can open by double-clicking.
- Covers 54 diagram types (architecture, sequence, quadrant, flow, data-flow and more), with optional motion (reveal, step, loop) that still has a complete static first frame.
- **Brand onboarding:** "Onboard diagram-design to https://yoursite.com" pulls your palette and fonts, checks contrast, and applies them to every later diagram. Profiles let different client projects use different brands.
- Imports draw.io, Mermaid, Excalidraw and PlantUML files and redraws them in its style; exports to SVG or PNG.
- Accessible SVG by default (`role="img"`, title and description), plus a read-only `doctor` command that diagnoses install and PNG-export problems.

## Best for

- Architecture and flow diagrams for docs, READMEs, slides and blog posts that look designed rather than auto-generated.
- Restyling existing Mermaid or draw.io diagrams to match your brand.
- Teams that want consistent diagrams across projects.

## Quick start

Works in any Agent Skills host (Cursor, Claude Code, Codex, Copilot, Gemini CLI, Cline, Windsurf and others):

```bash
npx skills add cathrynlavery/diagram-design
```

Claude Code (gets updates and slash commands):

```text
/plugin marketplace add cathrynlavery/diagram-design
/plugin install diagram-design@diagram-design
```

Then ask for a diagram in plain words. Update a standalone install with `npx skills update diagram-design`.

## Things to know

- PNG export needs Python with Playwright + Chromium. Run the `doctor` command if export silently fails.
- The `npx skills` install gives you the skill only. The `/export-diagram`, `/import-*`, `/profile` and `/doctor` commands come with the marketplace plugin packages.
- Claude Desktop rejects ZIPs with more than 200 files, so build a bounded ZIP with `python3 scripts/build-claude-skill-zip.py`.
- Default style is jet-black + tangerine until you run onboarding. MIT license; official builds come only from this repo.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) · HTML · MIT
- Stars: 83,879 · Forks: 5,671 · Open issues: 38
- Homepage: https://diagramdesign.dev
- Topics: agent-skills, claude-code, codex, data-visualization, diagrams, drawio, mermaid, svg
- Last push: 2026-12-22
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/cathrynlavery/diagram-design
- Site: https://diagramdesign.dev
- Gallery: https://cathrynlavery.github.io/diagram-design/

## Related

- Category: [[Design & Frontend]]
- See also: [[Whiteboard]] (agents drawing diagrams of code), [[Taste Skill]] (design-focused agent skill)
