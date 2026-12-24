---
type: tool
name: "NotebookLM MCP"
category: "Skills & Agent Frameworks"
category_id: "skills-prompts"
tool_type: "repo"
url: "https://github.com/PleasePrompto/notebooklm-mcp"
repo: "PleasePrompto/notebooklm-mcp"
status: "reviewed"
description: "MCP server that drives Chrome against Google NotebookLM so agents can query notebooks with citations, add sources and generate audio overviews."
tags:
  - "tool"
  - "category/skills-prompts"
  - "mcp"
  - "notebooklm"
  - "google"
  - "browser-automation"
  - "research"
  - "typescript"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# NotebookLM MCP

> [!summary] An MCP server that drives a real Chrome session against Google NotebookLM so coding agents can ask questions of your notebooks, add sources, generate audio overviews, and get cited answers.

## What it does
- Automates NotebookLM through a real Chrome browser using Patchright (stealth automation with a persistent fingerprint), so your agent talks to NotebookLM the same way a person would in the web UI.
- The `ask_question` tool queries a notebook and can return citations from NotebookLM's source panel as inline notes, footnotes, or a structured JSON `sources[]` array.
- Manages sources and studio output: `add_source` adds a URL or pasted text, `generate_audio` creates an Audio Overview, and `download_audio` saves it to a folder.
- Keeps a local notebook library (`add_notebook`, `list_notebooks`, `select_notebook`, `search_notebooks`) so the agent knows which notebook covers which topic.
- Supports two transports: stdio (the default) and Streamable-HTTP for HTTP-only clients such as n8n, Zapier, or Make.
- Tool profiles (`minimal`, `standard`, `full`) and a disabled-tools list keep the tool list small, and every answer carries a `_provenance` block plus an "AI-generated" prefix so the host agent treats it as untrusted synthesis.

## Best for
- Grounding a coding agent in documentation you have already loaded into NotebookLM, instead of pasting the docs into context.
- Getting cited answers from a curated set of PDFs or web pages during a coding or research session.
- Generating NotebookLM audio overviews from an agent or an automation workflow.
- Keeping separate work and personal Google accounts with the multi-account `--account` option.

## Quick start
Run the published package (Node.js 18 or newer):

```bash
npx notebooklm-mcp@latest
```

Add it to Claude Code or Codex:

```bash
claude mcp add notebooklm -- npx notebooklm-mcp@latest
codex mcp add notebooklm npx notebooklm-mcp@latest
```

For Cursor, add it to `~/.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "notebooklm": {
      "command": "npx",
      "args": ["notebooklm-mcp@latest"]
    }
  }
}
```

Then ask the agent to run `setup_auth`. A visible Chrome window opens, you sign in to Google once, and later runs reuse the saved profile. To run over HTTP instead:

```bash
npx notebooklm-mcp@latest --transport http --port 3000
```

## Things to know
- The project is no longer maintained. The README says the repository was archived in September 2026, the npm package will get no more releases, and it may break when NotebookLM changes. Forking is encouraged.
- It needs Node.js 18 or newer and Chrome (stable). It works on Linux, macOS, Windows, and WSL2 with WSLg, but not WSL1. On a headless Linux server, the one-time login needs a display, for example `xvfb-run -a npx notebooklm-mcp`.
- It automates your personal Google account through browser automation, not an official API. There is no encrypted credential store; accounts are isolated only by Chrome profile folders.
- Version 2 changed defaults: the answer timeout is 10 minutes, the follow-up reminder is off, and the AI-generated marker is on (`NOTEBOOKLM_AI_MARKER=false` turns it off).
- MIT license. Written in TypeScript.
- Added from a direct link; no reel source was recorded.

## Repo facts
<!-- repo-facts:start -->
- Repo: [PleasePrompto/notebooklm-mcp](https://github.com/PleasePrompto/notebooklm-mcp) · TypeScript · MIT
- Stars: 3,454 · Forks: 591 · Open issues: 0
- Last push: 2026-09-10 · **Archived (read-only)**
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links
- GitHub: https://github.com/PleasePrompto/notebooklm-mcp
- npm: https://www.npmjs.com/package/notebooklm-mcp
- Docs: https://github.com/PleasePrompto/notebooklm-mcp/tree/HEAD/docs

## Related
- Category: [[Skills & Agent Frameworks]]
- See also: [[Chrome DevTools MCP]] (another MCP server that gives agents a real Chrome browser)
- See also: [[n8n-mcp]] (the HTTP transport lets n8n workflows call NotebookLM)
- See also: [[Agent-Reach]] (another way to give agents access to outside content)
