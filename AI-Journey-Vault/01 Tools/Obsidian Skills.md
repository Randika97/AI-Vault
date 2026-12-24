---
type: tool
name: "Obsidian Skills"
category: "Productivity & Knowledge"
category_id: "productivity"
tool_type: "plugin"
url: "https://github.com/obsidianmd/obsidian-skills"
repo: "obsidianmd/obsidian-skills"
status: "reviewed"
description: "Official Obsidian Agent Skills for writing Obsidian Markdown, Bases and JSON Canvas files and driving vaults via the Obsidian CLI."
tags:
  - "tool"
  - "category/productivity"
  - "obsidian"
  - "agent-skills"
  - "markdown"
  - "json-canvas"
  - "knowledge-management"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# Obsidian Skills

> [!summary] Obsidian Skills is the official Obsidian plugin of Agent Skills that teaches AI agents to write Obsidian Flavored Markdown, Bases, JSON Canvas files, and to drive vaults through the Obsidian CLI and Obsidian Headless.

## What it does
- `obsidian-markdown` creates and edits Obsidian Flavored Markdown with wikilinks, embeds, callouts, properties and other Obsidian-specific syntax.
- `obsidian-bases` creates and edits Obsidian Bases (`.base`) files with views, filters, formulas and summaries; `json-canvas` creates `.canvas` files with nodes, edges and groups.
- `obsidian-cli` lets an agent interact with vaults through the Obsidian CLI, including plugin and theme development; `obsidian-headless` syncs and publishes vaults from the command line without the desktop app.
- `defuddle` extracts clean markdown from web pages to save tokens, and `knap` renders Markdown templates from JSON or CSV data, including batch file generation.
- Follows the Agent Skills specification, so the same skills work in Claude Code, Claude, ChatGPT and Codex, Cursor, GitHub Copilot, Antigravity, Grok Bot, Hermes Agent, Kiro, OpenClaw, OpenCode and other compatible agents.

## Best for
- Letting an agent write notes, callouts and properties that render correctly in an Obsidian vault.
- Generating Bases views and Canvas diagrams for a vault from the agent.
- Clipping web pages into clean markdown notes, or batch-generating notes from CSV or JSON data.

## Quick start
Claude Code CLI:

```sh
claude plugin marketplace add obsidianmd/obsidian-skills
claude plugin install obsidian@obsidian-skills
```

Inside a Claude Code session:

```text
/plugin marketplace add obsidianmd/obsidian-skills
/plugin install obsidian@obsidian-skills
```

Codex, then install Obsidian from the plugin directory:

```sh
codex plugin marketplace add obsidianmd/obsidian-skills
```

GitHub Copilot, OpenCode and other agents:

```sh
npx skills add https://github.com/obsidianmd/obsidian-skills
```

Cursor users can install Obsidian from the Cursor Marketplace. Update later with `claude plugin update obsidian@obsidian-skills`.

## Things to know
- Official repo from the Obsidian team (obsidianmd), MIT licensed, copyright Steph Ango (kepano); listed as an official plugin in the Claude, ChatGPT, Cursor, Antigravity, Grok Bot, Hermes, Kiro and OpenClaw directories.
- Manual install: copy the folders in `plugins/obsidian/skills/` into your agent's skills folder (for example `~/.copilot/skills/`).
- The `obsidian-cli` skill needs a local Obsidian install, so it does not work in cloud-only agents such as Meta's Muse.
- Directly useful for this vault, which is itself an Obsidian vault.
- Added from a direct link; no reel source was recorded.

## Repo facts
<!-- repo-facts:start -->
- Repo: [obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills) · Shell · MIT
- Stars: 59,805 · Forks: 4,148 · Open issues: 4
- Topics: agents, agentskills, bases, chatgpt, claude, claude-code, claude-skills, cli, codex, defuddle, grok-bot, hermes, jsoncanvas, knap, markdown, md, obsidian, openclaw, opencode, skills
- Last push: 2026-12-14
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links
- GitHub: https://github.com/obsidianmd/obsidian-skills
- Docs: https://help.obsidian.md/obsidian-flavored-markdown
- Docs: https://help.obsidian.md/cli
- Spec: https://agentskills.io/specification

## Related
- Category: [[Productivity & Knowledge]]
- See also: [[Anthropic Skills]] (official skills from the creators of the skills format)
- See also: [[MarkItDown]] (converts documents to markdown, complementing the defuddle web clipper)
- See also: [[Understand-Anything]] (builds knowledge graphs from markdown wikis)
