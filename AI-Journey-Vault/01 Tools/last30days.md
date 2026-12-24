---
type: tool
name: "last30days"
category: "Research, Data & RAG"
category_id: "research-data"
tool_type: "skill"
url: "https://github.com/mvanhorn/last30days-skill"
repo: "mvanhorn/last30days-skill"
status: "reviewed"
description: "Agent skill that researches a topic across Reddit, X, YouTube, HN, Polymarket and more from the last 30 days and writes one cited brief."
tags:
  - "tool"
  - "category/research-data"
  - "research"
  - "social-search"
  - "agent-skill"
  - "claude-code"
  - "reddit"
  - "trends"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# last30days

> [!summary] last30days is an agent skill that researches any topic, person or company across Reddit, X, YouTube, TikTok, Hacker News, Polymarket, GitHub and many other sources from the last 30 days, ranks results by real engagement, and writes one cited brief.

## What it does
- You run `/last30days <topic>` (a person, company, product, technology or "X vs Y"). The agent first resolves who matters, such as X handles, GitHub repos, subreddits, hashtags and YouTube channels, then searches all enabled sources in parallel.
- Scores results by engagement (upvotes, likes, views, prediction-market money), relevance and freshness, merges the same story across platforms into one cluster, and synthesizes a brief with quotes and citations.
- Reddit, Hacker News, Polymarket and GitHub work with zero configuration, as do US patent filings and careers pages when the topic is a company. A first-run setup wizard unlocks X, YouTube, TikTok, arXiv, Techmeme, Yahoo Finance and more; dozens of other sources (LinkedIn, Amazon reviews, Bluesky, Perplexity, Chinese platforms, local files) are opt-in.
- Company runs add "Secret Signals" from patent filings and job postings that hint at unannounced products, plus a 30-day share-price line against the S&P 500.
- Discovery mode (`/last30days what's exploding in AI agents?`) returns 5 to 10 velocity-ranked topics with ready-to-run follow-ups.
- Saves briefs locally (default `~/Documents/Last30Days/`), can emit JSON (`--emit=json`), persist findings to SQLite with `--store`, run scheduled watchlists, and build a searchable local library with an Atom feed.

## Best for
- Preparing for a meeting or sales call by seeing what a person or company has actually been doing this month.
- Keeping up with fast-moving AI tools and learning the prompting tricks the community figured out recently.
- Comparing tools or products using current community opinion and live GitHub stats instead of stale blog posts.
- Watching a topic over time with scheduled runs and daily or weekly digests.

## Quick start
Claude Code (recommended; updates through the marketplace):

```text
/plugin marketplace add mvanhorn/last30days-skill
/plugin install last30days
```

Codex, Cursor, Copilot, Gemini CLI and other Agent Skills hosts:

```bash
npx skills add mvanhorn/last30days-skill -g
```

Grok Build CLI:

```bash
grok plugin marketplace add mvanhorn/last30days-skill
grok plugin install last30days
```

First run:

```text
/last30days Peter Steinberger
```

Optional check of what a run would read and write, from a source checkout:

```bash
python3 skills/last30days/scripts/last30days.py --preflight
```

## Things to know
- Built on Python 3.12+, with yt-dlp for YouTube and a vendored Node.js client for X search. The repo is mostly Python, with smaller Go and Rust parts.
- Extra sources need your own keys or tools: `X_BEARER_TOKEN` or a logged-in browser for X, `yt-dlp` for YouTube, a ScrapeCreators key for TikTok, Instagram and Threads, a Brave key for web search, and a paid treg key for LinkedIn and Amazon (billed per call).
- Data stays on your machine except for calls to the search APIs you enable. If an OpenAI, xAI, OpenRouter or Gemini key is present in your shell, the engine may send the topic and snippets to it for reranking; see CONFIGURATION.md to keep reranking local.
- The Claude Desktop `.mcpb` bundle is available for macOS and Linux only; Windows support for that bundle is deferred. Do not mix the marketplace plugin and the `npx skills` install on one machine, or `/last30days` shows up twice.
- MIT licensed, very actively developed (v5 at the time of writing), and was GitHub's #1 trending repository of the day.
- Added from a direct link; no reel source was recorded.

## Repo facts
<!-- repo-facts:start -->
- Repo: [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) · Python · MIT
- Stars: 87,262 · Forks: 7,760 · Open issues: 42
- Topics: agent-skills, ai-agents, artificial-intelligence, automation, claude-code, claude-code-plugin, claude-code-skills, claude-skills, codex, cursor, instagram, llms, mcp-server, openclaw, osint, python3, reddit, tiktok, twitter, youtube
- Last push: 2026-12-24
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links
- GitHub: https://github.com/mvanhorn/last30days-skill
- Docs: https://github.com/mvanhorn/last30days-skill/blob/main/skills/last30days/SKILL.md
- Configuration: https://github.com/mvanhorn/last30days-skill/blob/main/CONFIGURATION.md

## Related
- Category: [[Research, Data & RAG]]
- See also: [[Agent-Reach]] (also gives agents access to social platforms like X, Reddit and YouTube)
- See also: [[NotebookLM MCP]] (another research helper for agents)
