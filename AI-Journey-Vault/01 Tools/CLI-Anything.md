---
type: tool
name: "CLI-Anything"
category: "Skills & Agent Frameworks"
category_id: "skills-prompts"
tool_type: "repo"
url: "https://github.com/HKUDS/CLI-Anything"
repo: "HKUDS/CLI-Anything"
status: "reviewed"
description: "HKUDS framework and CLI-Hub registry that turns desktop and web software into agent-native CLIs with JSON output and Agent Skills."
tags:
  - "tool"
  - "category/skills-prompts"
  - "cli"
  - "agent-skills"
  - "python"
  - "automation"
  - "harness"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# CLI-Anything

> [!summary] HKUDS framework and package hub that turns everyday desktop and web software into agent-native CLIs with structured JSON output and installable Agent Skills.

## What it does

- Generates and packages Click-based Python CLI harnesses (plus unit and end-to-end tests) for software like Blender, FreeCAD, GIMP, Krita, LibreOffice, Obsidian, Zotero, n8n, Godot, Zoom and dozens more.
- Ships **CLI-Hub** (`cli-anything-hub`), a package manager and public registry for browsing, installing, updating and uninstalling community-built CLIs from one command.
- Unifies `SKILL.md` files under a top-level `skills/` directory so coding agents (Claude Code, Cursor, Pi, OpenClaw, nanobot and others) can discover and run each CLI directly.
- Outputs both human-readable text and structured JSON, designed for agent preview and trajectory loops.

## Best for

- Letting coding agents control desktop apps (CAD, 3D, video editors, office suites, note apps) reliably from the terminal instead of fragile GUI clicking.
- Installing ready-made agent CLIs and skills from a single registry.
- Building and publishing a tested CLI harness for your own software.

## Quick start

Install CLI-Hub (requires Python 3.10+) and install a CLI harness:

```bash
pip install cli-anything-hub
cli-hub install <name>
```

Install an individual agent skill directly:

```bash
npx skills add HKUDS/CLI-Anything --skill <skill-name> -g -y
```

## Things to know

- Apache 2.0 license; accompanied by a technical report (arXiv:2606.03854).
- Many harnesses wrap a real underlying app (such as Blender, LibreOffice or Obsidian's Local REST API), so that app must be installed locally.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [HKUDS/CLI-Anything](https://github.com/HKUDS/CLI-Anything) · Python · Apache-2.0
- Stars: 75,717 · Forks: 6,836 · Open issues: 445
- Homepage: https://clianything.cc/
- Last push: 2026-11-20
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/HKUDS/CLI-Anything
- CLI-Hub: https://hkuds.github.io/CLI-Anything/
- Paper: https://arxiv.org/abs/2606.03854

## Related

- Category: [[Skills & Agent Frameworks]]
- See also: [[Bridge Anything]] (turns legacy software without APIs into REST/MCP/CLI bridges), [[Craft Anything]] (rebuilds apps and sites with coding agents), [[AgenticSkills.io]] (directory of agent skills and MCPs)
