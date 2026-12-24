---
type: tool
name: "TradingAgents"
category: "Research, Data & RAG"
category_id: "research-data"
tool_type: "repo"
url: "https://github.com/TauricResearch/TradingAgents"
repo: "TauricResearch/TradingAgents"
status: "reviewed"
description: "Terminal multi-agent finance research tool that answers company and market questions with sourced figures and exportable reports."
tags:
  - "tool"
  - "category/research-data"
  - "finance"
  - "multi-agent"
  - "research"
  - "cli"
  - "llm"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# TradingAgents

> [!summary] TradingAgents is a terminal-based multi-agent finance research tool from Tauric Research that answers market and company questions with cited sources, using specialist LLM agents.

## What it does

- Runs as an interactive terminal app: you type a question and get an answer where every figure is marked with its source, followed by a numbered source list.
- A main agent plans the research, reads data with its data tools and computes numbers with compute tools, then briefs specialist agents for depth.
- Specialist agents cover Equity Research, Macro Strategy, Quant Research and Risk Analysis, each in its own context.
- Built-in skills handle known research types, such as earnings previews, filing reviews, DCF and relative valuation, macro outlooks, technical analysis and portfolio risk reviews.
- Slash commands include `/model`, `/resume`, `/export` (PDF report or Markdown session) and `/copy`; Shift+Tab switches to plan mode.
- You can add your own agents and skills as Markdown files.

## Best for

- Researching a company's filings, statements, valuation and news in one session.
- Producing a sourced PDF research report on a stock or sector.
- Experimenting with multi-agent LLM workflows applied to finance.

## Quick start

1. Sign up at https://tauric.ai/signup and create a Tauric API key.
2. Install and run:

```bash
curl -fsSL https://tauric.ai/tradingagents/install.sh | sh
# or: npm i -g @tauric/tradingagents

tradingagents
```

## Things to know

- It researches and answers but does not place trades.
- Models can be Tauric AI, OpenAI, Anthropic, Google, DeepSeek, OpenRouter, self-hosted vLLM or Ollama, or a ChatGPT subscription via `tradingagents login chatgpt`. With another provider you still add a Tauric API key for filings, statements and news.
- Based on the paper "TradingAgents: Multi-agents LLM financial trading framework" (arXiv 2412.20138).
- Apache 2.0 licensed.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [TauricResearch/TradingAgents](https://github.com/TauricResearch/TradingAgents) · TypeScript · Apache-2.0
- Stars: 127,127 · Forks: 24,228 · Open issues: 183
- Homepage: https://tauric.ai
- Topics: agent, finance, investment, llm, multiagent, trading
- Last push: 2026-12-22
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/TauricResearch/TradingAgents
- Site: https://tauric.ai/
- Docs: https://tauricresearch.github.io/TradingAgents/
- Paper: https://arxiv.org/abs/2412.20138

## Related

- Category: [[Research, Data & RAG]]
