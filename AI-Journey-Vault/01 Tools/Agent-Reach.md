---
type: tool
name: "Agent-Reach"
category: "Research, Data & RAG"
category_id: "research-data"
tool_type: "repo"
url: "https://github.com/Panniantong/Agent-Reach"
repo: "Panniantong/Agent-Reach"
status: "reviewed"
description: "Free read-only CLI and skill that lets AI agents search and read X, Reddit, YouTube, GitHub, Bilibili, XiaoHongShu and more."
tags:
  - "tool"
  - "category/research-data"
  - "web-search"
  - "scraping"
  - "cli"
  - "ai-agents"
  - "social-media"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# Agent-Reach

> [!summary] Free, local, read-only toolkit that lets your AI agent search and read Twitter/X, Reddit, YouTube, GitHub, Bilibili, XiaoHongShu, LinkedIn and more — subtitles, comments and full threads, not just page titles.

## What it does

- One CLI (`agent-reach <channel> <action>`) plus an agent skill, installed into Claude Code, Codex, Cursor, OpenClaw and other agents.
- **Default channels (no login):** web search/reading, GitHub (repos, READMEs, issues, PRs), YouTube (search, info, subtitles, speech-to-text), Bilibili, V2EX.
- **Optional / experimental channels (login):** Reddit, Twitter/X, XiaoHongShu, LinkedIn jobs, Xueqiu stock data, Boss Zhipin jobs, Xiaoyuzhou podcasts, Facebook, Instagram.
- Reuses the login for one site copied from your Chrome into a separate background browser; never posts, likes or messages.
- Everything lives in `~/.agent-reach/`, so status, upgrade and uninstall are one sentence to your agent.

## Best for

- Research prompts like "summarize what Reddit and V2EX say about tool X" or "pull this YouTube video's subtitles and summarize".
- Reading Chinese platforms (XiaoHongShu, Bilibili) that general web search barely covers.
- Avoiding paid social-media APIs.

## Quick start

Tell your agent:

```text
Install Agent Reach: https://raw.githubusercontent.com/Panniantong/Agent-Reach/main/docs/install.md
```

The agent installs `uv` if needed and the tool from the GitHub release. Manual commands afterwards:

```bash
agent-reach channels
agent-reach read https://github.com/vercel-labs/agent-browser
```

Ask "add Reddit" (or any channel) to enable optional channels.

## Things to know

- **Do not `pip install agent-reach`** — the PyPI package with that name is an unrelated project. Use the install doc above.
- Use a secondary account for logged-in platforms; platforms may restrict accounts used for automated access.
- Speech-to-text needs a Groq or OpenAI key, set with `agent-reach configure groq-key`.
- A paid hosted version (agent-reach.ai) adds 60+ sources and remote MCP; the open-source version is free (MIT). README is mainly Chinese; English docs are in `docs/README_en.md`.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach) · Python · MIT
- Stars: 123,098 · Forks: 11,193 · Open issues: 245
- Homepage: https://agent-reach.ai
- Topics: agent-infrastructure, ai-agent, ai-search, automation, bilibili, claude-code, cli, cursor, free-api, llm-tools, mcp, python, reddit-scraper, twitter-scraper, web-scraper, xiaohongshu, youtube-transcript
- Last push: 2026-12-22
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/Panniantong/Agent-Reach
- English README: https://github.com/Panniantong/Agent-Reach/blob/main/docs/README_en.md
- Cloud version: https://agent-reach.ai

## Related

- Category: [[Research, Data & RAG]]
- See also: [[agent-browser]] (interactive browser control)
