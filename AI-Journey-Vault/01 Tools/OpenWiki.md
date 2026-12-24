---
type: tool
name: "OpenWiki"
category: "Developer Tools & CLIs"
category_id: "dev-tools"
tool_type: "repo"
url: "https://github.com/langchain-ai/openwiki"
repo: "langchain-ai/openwiki"
status: "reviewed"
description: "LangChain CLI that writes and maintains a source-grounded Markdown wiki of your codebase for coding agents and humans, with search and a graph view."
tags:
  - "tool"
  - "category/dev-tools"
  - "documentation"
  - "cli"
  - "codebase-wiki"
  - "mcp"
  - "langchain"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# OpenWiki

> [!summary] A CLI from LangChain that writes and maintains a linked Markdown wiki for your codebase, grounded in source evidence, so coding agents and people can understand and search a repository.

## What it does

- It researches a repository and writes a linked wiki into `openwiki/` (or another directory you choose), tracking each fact as a "Claim" back to source evidence so updates only touch what changed.
- It plugs into existing coding agents (Codex, Claude Code, OpenCode, Cursor, GitHub Copilot CLI, Kiro, IBM Bob, Oh My Pi, Antigravity, Pi), reusing the agent's own model session; you then just ask "Initialize this repository's OpenWiki from the current source and tests."
- Agents get local, read-only, model-free MCP retrieval tools such as `openwiki_search` and `openwiki_read`, and OpenWiki maintains an `AGENTS.md` block (and refreshes `CLAUDE.md` if present) pointing agents at the wiki.
- `openwiki link` groups wikis from several repositories into a named workspace so agents can search across a whole service.
- `openwiki visualize` serves the wiki as an interactive node graph beside a live Markdown reader, and can export a static visualizer.
- A standalone CLI mode uses LangChain's Deep Agents with your own model provider (fifteen supported, including local OpenAI-compatible endpoints), plus a "personal" mode that builds a personal wiki in `~/.openwiki/wiki` from connected sources.

## Best for

- Giving coding agents an up-to-date, grounded map of a large or unfamiliar codebase.
- Onboarding yourself or teammates to a repository through readable, linked docs and a graph view.
- Keeping docs current automatically with a scheduled CI job that opens a docs PR.
- Searching context across several related repositories (for example control plane, data plane and infrastructure).

## Quick start

Install the CLI (Node.js 22.22.0 or newer) and connect your coding agent:

```sh
npm install -g openwiki
openwiki integrations install codex   # or claude, opencode, cursor, copilot, kiro, bob, omp, antigravity
```

Restart the agent, open a repository and ask: `Initialize this repository's OpenWiki from the current source and tests.` Later, ask it to "Update this repository's OpenWiki for changes since its last successful run."

Or run the standalone CLI, which walks you through choosing a provider and model on first run:

```sh
openwiki --init
openwiki --update
openwiki visualize
```

## Things to know

- Requires Node.js 22.22.0 or newer. On Windows, install with npm or pnpm; installing with bun may need Visual Studio Build Tools to compile `better-sqlite3`.
- Coding-agent integrations currently support repository code wikis only, not personal wikis or connector sources such as LangSmith.
- The visualizer loads its graph, Markdown and diagram libraries from a public CDN, so it needs an internet connection.
- Use a `.openwikiignore` file to keep private or generated paths out of the wiki; provider keys are stored locally in `~/.openwiki/.env`.
- CI examples are provided for GitHub Actions (including auto-merge), GitLab CI and Bitbucket Pipelines.
- MIT licensed; built with LangChain's Deep Agents.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [langchain-ai/openwiki](https://github.com/langchain-ai/openwiki) · TypeScript · MIT
- Stars: 18,449 · Forks: 1,359 · Open issues: 271
- Last push: 2026-12-23
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/langchain-ai/openwiki
- npm: https://www.npmjs.com/package/openwiki

## Related

- Category: [[Developer Tools & CLIs]]
- See also: [[Codex]] (one of the supported coding-agent integrations)
