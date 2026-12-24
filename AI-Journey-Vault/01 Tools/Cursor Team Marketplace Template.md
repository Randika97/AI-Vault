---
type: tool
name: "Cursor Team Marketplace Template"
category: "Developer Tools & CLIs"
category_id: "dev-tools"
tool_type: "repo"
url: "https://github.com/fieldsphere/cursor-team-marketplace-template"
repo: "fieldsphere/cursor-team-marketplace-template"
status: "reviewed"
description: "Ready-made Cursor team marketplace with five plugins (engineering baseline, product, design, docs, testing) to import or fork."
tags:
  - "tool"
  - "category/dev-tools"
  - "cursor"
  - "plugins"
  - "template"
  - "team"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# Cursor Team Marketplace Template

> [!summary] Ready-made Cursor team marketplace ("Cursor Fundamentals") with five focused plugins — engineering baseline, product, design, technical writing and testing — that you import as-is or fork and customize.

## What it does

- A GitHub repo that Cursor reads as a **team marketplace** via `.cursor-plugin/marketplace.json`; each plugin bundles rules, skills, subagents and MCP config.
- **Cursor Starter Pack** — the baseline every contributor gets: code-quality and system-design rules, repo onboarding, git hygiene, planning, naming conventions, plus `code-skeptic` and `code-oracle` review agents.
- **Product Management** — ticket drafting, backlog/sprint summaries and a `devils-advocate` agent; ships Atlassian MCP by default.
- **Design** — `wireframes` and `mockup` skills, `designer` and `ui-engineer` agents, Figma MCP.
- **Technical Writing** — README hygiene, weekly review summaries, a `docs-writer` agent, optional Notion MCP.
- **Testing** — unit/E2E test-writing skills, browser automation tests, `test-engineer` and `test-runner` agents.

## Best for

- Teams rolling out Cursor who want shared rules and agents instead of per-person setups.
- A reference for how to structure your own multi-plugin marketplace.

## Quick start

Option A — use as-is (tracks upstream automatically):

1. Cursor **Dashboard → Settings → Plugins → Import**.
2. Paste `https://github.com/fieldsphere/cursor-team-marketplace-template`.
3. Pick access groups; mark each plugin **Required** or **Optional**.

Option B — fork and customize (recommended):

```bash
# after forking to your org and editing plugins/<name>/{rules,skills,agents,mcp.json}
node scripts/validate-template.mjs
```

Then import your fork's URL the same way.

## Things to know

- Pointing at the public repo means inheriting every upstream change, and on the Teams plan it uses your only team-marketplace slot.
- Replace the bundled MCP servers (Atlassian, Figma, Notion) to match your own stack.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [fieldsphere/cursor-team-marketplace-template](https://github.com/fieldsphere/cursor-team-marketplace-template) · JavaScript · No license listed
- Stars: 43 · Forks: 27 · Open issues: 1
- Last push: 2026-04-24
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/fieldsphere/cursor-team-marketplace-template
- Cursor plugin docs: https://cursor.com/docs/plugins
- Minimal starter: https://github.com/cursor/plugin-template

## Related

- Category: [[Developer Tools & CLIs]]
- See also: [[BMAD-METHOD]] (also installable as Cursor plugins)
