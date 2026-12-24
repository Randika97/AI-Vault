---
type: tool
name: "Understand-Anything"
category: "Developer Tools & CLIs"
category_id: "dev-tools"
tool_type: "plugin"
url: "https://github.com/KnowifyLab/Understand-Anything"
repo: "KnowifyLab/Understand-Anything"
status: "reviewed"
description: "Coding-agent plugin that turns a codebase, wiki, or docs into an interactive knowledge graph you can explore, search, and ask questions about."
tags:
  - "tool"
  - "category/dev-tools"
  - "codebase"
  - "knowledge-graph"
  - "claude-code"
  - "plugin"
  - "onboarding"
  - "visualization"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# Understand-Anything

> [!summary] Understand-Anything is a coding-agent plugin that analyzes a codebase (or a Karpathy-style LLM wiki) with a multi-agent pipeline and turns it into an interactive knowledge graph dashboard you can explore, search, and question.

## What it does

- `/understand` runs a multi-agent pipeline (project scanner, file analyzer, architecture analyzer, tour builder, graph reviewer) and saves the graph to `.ua/knowledge-graph.json`.
- It combines Tree-sitter static parsing (imports, exports, definitions, call sites) with LLM summaries, tags, architectural layers, and guided tours; later runs are incremental and only re-analyze changed files.
- `/understand-dashboard` opens a web dashboard colour-coded by layer (API, Service, Data, UI, Utility) with fuzzy search, plain-English node explanations, and a persona-adaptive detail level.
- Extra commands: `/understand-chat` (ask questions), `/understand-diff` (impact of current changes), `/understand-explain <file>`, `/understand-onboard` (onboarding guide), `/understand-domain` (business domains and flows), and `/understand-knowledge <wiki>`.
- The graph is plain JSON, so it can be committed and viewed by teammates with a standalone `npx` viewer that needs only Node.js 18+ and no LLM.
- Works in Claude Code natively and in Cursor, Copilot, Codex, Gemini CLI, OpenCode, Kiro, Devin, Antigravity, and others via an installer script.

## Best for

- Getting oriented quickly in a large, unfamiliar codebase after joining a team.
- Checking which parts of a system a change affects before committing.
- Producing onboarding guides and architecture tours for new teammates.
- Turning a personal Markdown/LLM wiki into a navigable graph of linked ideas.

## Quick start

Install in Claude Code, then analyze the project and open the dashboard:

```bash
/plugin marketplace add KnowifyLab/Understand-Anything
/plugin install understand-anything
/understand
/understand-dashboard
```

Other agents (Codex, Gemini CLI, OpenCode, Kiro, and more) on Windows use the installer, which clones to `~/.understand-anything/repo` and asks which platform to set up:

```powershell
iwr -useb https://raw.githubusercontent.com/KnowifyLab/Understand-Anything/main/install.ps1 | iex
```

In Cursor, the plugin is auto-discovered from `.cursor-plugin/plugin.json` when the repo is cloned, or can be added from Cursor Settings > Plugins.

## Things to know

- The first `/understand` run analyzes the whole codebase and can use a lot of tokens on big projects; the README suggests a subscription plan or a local model (for example via Ollama) for the first run.
- In Codex the skills are invoked with `$understand` instead of `/understand`.
- Supports localized output with `--language` (en, zh, zh-TW, ja, ko, ru, vi), `--auto-update` via a post-commit hook, and scoping to a subdirectory for monorepos.
- There is a paid Understand Anything Cloud (`/understand-publish`, plans from $5/month) for sharing graphs by link; the local plugin itself is MIT licensed.
- It checks GitHub for new releases at most once a day without sending project data; set `UA_NO_UPDATE_CHECK=1` to disable.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [KnowifyLab/Understand-Anything](https://github.com/KnowifyLab/Understand-Anything) · TypeScript · MIT
- Stars: 97,436 · Forks: 8,265 · Open issues: 333
- Homepage: https://understand-anything.com/
- Topics: antigravity-skills, business-knowledge, claude-code, claude-skills, codebase-analysis, codex, codex-skills, developer-tools-ai-agent, gemini-cli-skills, karpathy-llm-wiki, knowledge-base, knowledge-graph, memory, opencode-skills, pi-agent, understandcode, vibe-coding
- Last push: 2026-12-22
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/KnowifyLab/Understand-Anything
- Site: https://understand-anything.com
- Live demo: https://understand-anything.com/demo/

## Related

- Category: [[Developer Tools & CLIs]]
- See also: [[Allium]] (another way to give agents durable understanding of a codebase)
