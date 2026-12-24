---
type: tool
name: "Graphify"
category: "Developer Tools & CLIs"
category_id: "dev-tools"
tool_type: "repo"
url: "https://github.com/Graphify-Labs/graphify"
repo: "Graphify-Labs/graphify"
status: "reviewed"
description: "CLI and agent skill that turns a codebase and its docs into a queryable knowledge graph so agents can trace dependencies instead of grepping."
tags:
  - "tool"
  - "category/dev-tools"
  - "knowledge-graph"
  - "codebase"
  - "tree-sitter"
  - "cli"
  - "mcp"
  - "agent-skills"
  - "python"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# Graphify

> [!summary] A CLI and agent skill that turns a codebase, plus its docs, PDFs, images, and videos, into a queryable knowledge graph so agents and humans can trace dependencies instead of grepping files.

## What it does
- You type `/graphify .` in your AI coding assistant and it builds three outputs in `graphify-out/`: an interactive `graph.html`, a `GRAPH_REPORT.md` with key concepts and surprising connections, and a full `graph.json`.
- Code is parsed locally with tree-sitter ASTs across about 40 languages, with no LLM and nothing leaving your machine. It resolves `calls`, `imports`, `inherits`, and `mixes_in` links across files. Docs, PDFs, images, and audio or video go through an optional semantic pass using your assistant's model or a configured API key.
- Every edge is tagged `EXTRACTED` (explicit in the source) or `INFERRED` (resolved by Graphify), so you can tell facts from guesses. It is a real graph, not a vector index.
- Query commands: `graphify query "<question>"` returns a scoped subgraph, `graphify path A B` traces how two things connect, and `graphify explain X` describes one node and its connections.
- Finds the most-connected hubs ("god nodes") and splits the graph into subsystems with Leiden clustering. `# NOTE:` and `# WHY:` comments and ADR or RFC references become nodes linked to the code.
- Extras include `graphify hook install` (rebuild on commit and checkout), `graphify watch`, `/graphify add <url>` for papers and YouTube videos, a PR dashboard (`graphify prs`), and a local MCP server (`graphify-mcp`) with tools such as `query_graph`, `affected`, and `shortest_path`.

## Best for
- Getting oriented in an unfamiliar codebase ("explain how the main components connect").
- Checking the blast radius before changing a shared component (callers, dependencies, what breaks).
- Tracing a bug path, for example between an endpoint and storage.
- Giving coding agents persistent, reusable codebase context across sessions instead of re-reading files.

## Quick start
Needs Python 3.11.5 to 3.14 and uv (or pipx). The PyPI package name is `graphifyy` (double y):

```bash
uv tool install graphifyy      # or: pipx install graphifyy
graphify install               # sets up Claude Code (the default)
```

For other assistants:

```bash
graphify cursor install
graphify install --platform codex
```

Then in your assistant:

```text
/graphify .
/graphify query "what connects auth to the database?"
```

On Windows, uv can be installed with `winget install astral-sh.uv`. For the local MCP server:

```bash
uv tool install "graphifyy[mcp]"
graphify-mcp
```

## Things to know
- Install `graphifyy` with two y's. Other `graphify*` packages on PyPI are not affiliated with this project.
- The open-source CLI is free and local-first. Graphify Labs (YC S26) also sells a hosted product at app.graphify.com with cross-repo graphs, SDLC-wide code review, and Sentry and Jira connectors, and the README promotes it heavily.
- Every query is logged to `~/.cache/graphify-queries.log` by default. Set `GRAPHIFY_QUERY_LOG_DISABLE=1` to opt out.
- Works with Claude Code, Cursor, Codex, Gemini CLI, GitHub Copilot, and about 20 more assistants on macOS, Linux, and Windows. `graphify uninstall` removes it from all platforms.
- Apache 2.0 license. Written in Python.
- Added from a direct link; no reel source was recorded.

## Repo facts
<!-- repo-facts:start -->
- Repo: [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) · Python · Apache-2.0
- Stars: 164,562 · Forks: 15,902 · Open issues: 2,058
- Homepage: graphify.com
- Topics: ai-agents, antigravity, ast, claude-code, code-analysis, code-search, codex, cursor, developer-tools, gemini, graphify, graphrag, knowledge-graph, leiden, llm, mcp, openclaw, rag, skills, tree-sitter
- Last push: 2026-12-23
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links
- GitHub: https://github.com/Graphify-Labs/graphify
- Site: https://graphify.com
- Docs: https://docs.graphify.com
- PyPI: https://pypi.org/project/graphifyy/

## Related
- Category: [[Developer Tools & CLIs]]
- See also: [[Understand-Anything]] (also builds an interactive knowledge graph of a codebase)
- See also: [[claude-mem]] (another way to give agents memory across sessions)
- See also: [[OpenWiki]] (Graphify can also build a markdown wiki from the graph)
