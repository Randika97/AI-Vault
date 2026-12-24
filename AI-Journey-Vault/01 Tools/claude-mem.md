---
type: tool
name: "claude-mem"
category: "Skills & Agent Frameworks"
category_id: "skills-prompts"
tool_type: "plugin"
url: "https://github.com/thedotmack/claude-mem"
repo: "thedotmack/claude-mem"
status: "reviewed"
description: "Persistent memory for coding agents: records sessions, compresses them into observations, and injects relevant context into future sessions."
tags:
  - "tool"
  - "category/skills-prompts"
  - "memory"
  - "claude-code"
  - "mcp"
  - "plugin"
  - "context"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# claude-mem

> [!summary] claude-mem gives coding agents persistent memory across sessions by recording what they do, compressing it into observations with a second AI agent, and injecting the relevant context into future sessions.

## What it does

- Hooks into your agent's lifecycle events and passes each tool call (reads, edits, commands) to a small local worker service run by Bun.
- An observer agent turns that activity into short observations and writes a summary when the session ends, stored in SQLite at `~/.claude-mem/claude-mem.db`.
- Each new session in a project starts with a compact, layered index of past observations; the agent fetches full details only when needed.
- Exposes MCP search tools (`search`, `timeline`, `get_observations`) and a mem-search skill, plus code-navigation tools and `save_memory`.
- Serves a local web UI: "My Work" (focus areas, requests, review stack, suggested rules) at `/` and the memory viewer at `/viewer`.
- `<private>` blocks in prompts and tool data are stripped before storage, search and sync.

## Best for

- Stopping Claude Code, Codex, Cursor or OpenCode from re-learning the same project every session.
- Searching what you and your agent did on a project weeks ago.
- Front-loading a repo into memory with `/learn-codebase`.
- Optionally sharing findings with a team through the TeamBrain workspace.

## Quick start

```bash
npx claude-mem install
```

The installer finds the agents on your machine and asks which ones to set up. Memory injection starts on your second session in a project. Inside Claude Code you can instead run:

```bash
/plugin marketplace add thedotmack/claude-mem
/plugin install claude-mem
```

Use `npx claude-mem install --ide opencode` (or another `--ide` value) to target one agent, and `npx claude-mem doctor` to troubleshoot.

## Things to know

- Requires Node.js 20.19+ or 22.12+; Bun is auto-installed and SQLite is bundled.
- `npm install -g claude-mem` installs only the SDK library, not the hooks or worker, so always use `npx claude-mem install` or the plugin commands.
- Anonymous usage analytics are on by default (`npx claude-mem telemetry disable` turns them off), and it auto-updates daily unless you set `CLAUDE_MEM_AUTO_UPDATE` to false.
- Memory stays local by default; Cloud Sync is an opt-in paid service ($12/month after a 30-day trial). Copilot CLI, Goose, Roo Code, Warp, Zed and Amp can only search memory, not record sessions.
- Apache 2.0 licensed. The README also promotes a third-party crypto token (CMEM) endorsed by the author.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem) · TypeScript · Apache-2.0
- Stars: 123,904 · Forks: 10,924 · Open issues: 111
- Homepage: https://claude-mem.ai
- Topics: ai, ai-agents, ai-memory, anthropic, artificial-intelligence, chromadb, claude, claude-agent-sdk, claude-agents, claude-code, claude-code-plugin, claude-skills, embeddings, long-term-memory, mem0, memory-engine, openmemory, rag, sqlite, supermemory
- Last push: 2026-12-23
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/thedotmack/claude-mem
- Docs: https://docs.claude-mem.ai/
- Site: https://cmem.ai

## Related

- Category: [[Skills & Agent Frameworks]]
- See also: [[i-have-adhd]] (another add-on that changes coding agent behavior)
