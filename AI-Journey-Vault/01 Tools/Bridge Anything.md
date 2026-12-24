---
type: tool
name: "Bridge Anything"
category: "Skills & Agent Frameworks"
category_id: "skills-prompts"
tool_type: "skill"
url: "https://github.com/duozokker/bridge-anything"
repo: "duozokker/bridge-anything"
status: "reviewed"
description: "Agent skill that uses REA to reverse engineer legacy software without an API and builds a bridge exposing its data as REST, MCP and CLI."
tags:
  - "tool"
  - "category/skills-prompts"
  - "agent-skill"
  - "reverse-engineering"
  - "mcp"
  - "integration"
  - "legacy-software"
  - "rest-api"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# Bridge Anything

> [!summary] An agent skill that uses REA (Reverse Engineer Anything) to map how legacy software without an API stores its data, then builds a small bridge that exposes that data as REST, MCP and a CLI.

## What it does
- Gives coding agents such as Claude Code, Codex and Cursor a seven-step method for connecting apps to back-office software that has no API, such as practice software, dealer systems, accounting desktop apps and old ERPs.
- Uses REA to inspect an installation and find its runtime, database engine, connection config and export folders. It knows what SQL Server, Firebird, SQL Anywhere, Btrieve, Access, dBase, SQLite and others leave on disk.
- Maps each data area (tables, keys, deletion, change markers, code tables and write paths) from the software's data-access code, then confirms it by diffing the database around one action and checking against what the app shows on screen.
- Chooses the safest access path in order: vendor API, interface files, a read-only database user, then UI automation. Writes only go through a path the software itself uses.
- Builds the bridge contract-first with thin REST, MCP and CLI adapters, write safeguards and tests against an anonymised snapshot, then wires your app to it with a typed client or the bridge's MCP server.
- Keeps three working files as it goes: `BRIDGE.md` (the map and evidence), `UNKNOWNS.md` (open questions) and `DATA-PROTECTION.md` (what personal data is touched).

## Best for
- Getting patients, appointments, customers or invoices out of a legacy desktop or server app into a modern web app or automation.
- Giving an AI agent MCP access to data held in software that only offers a partner-programme API.
- Building one integration that can be reused across every installation of the same legacy product.

## Quick start
```bash
npx rea-agents setup                          # connect REA to your agent
npx skills add artesiana/bridge-anything      # add this skill
```

Restart your agent, then ask it, for example:

```text
Use bridge-anything on the test installation in C:\Praxis\TestInstall.
My booking app needs patients and appointments from it, and later has to
create appointments. I hold the licence for this installation.
```

## Things to know
- Only use it on installations you are licensed for or have written permission to analyse. It deliberately stops at licence checks, DRM, encrypted credentials and other access controls.
- Analyse a copy of the system, never the live one, and replace personal data in fixtures, logs and screenshots before it leaves the test machine.
- The install command and badges refer to `artesiana/bridge-anything`, which redirects to `duozokker/bridge-anything`. It is made by Artesiana and is independent of REA.
- An optional final step can list your bridge on OpenCoupler, a marketplace for integrations into software without an open API.
- Licensed MIT, and built on REA by morluto (also MIT).
- Added from a direct link; no reel source was recorded.

## Repo facts
<!-- repo-facts:start -->
- Repo: [duozokker/bridge-anything](https://github.com/duozokker/bridge-anything) · Language not listed · MIT
- Stars: 514 · Forks: 34 · Open issues: 2
- Topics: agent-skills, claude-code, codex, integration, legacy-software, mcp, reverse-engineering
- Last push: 2026-11-20
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links
- GitHub: https://github.com/duozokker/bridge-anything
- Skill listing: https://skills.sh/artesiana/bridge-anything
- REA: https://github.com/morluto/rea
- Site: https://artesiana.de

## Related
- Category: [[Skills & Agent Frameworks]]
- See also: [[n8n-mcp]] (another way to give agents MCP access to external systems)
- See also: [[Superpowers]] (a skill set that gives agents a disciplined, step-checked working method)
