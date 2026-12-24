---
type: tool
name: "Claude Trading Skills"
category: "Research, Data & RAG"
category_id: "research-data"
tool_type: "skill"
url: "https://github.com/tradermonty/claude-trading-skills"
repo: "tradermonty/claude-trading-skills"
status: "reviewed"
description: "Collection of about 87 Claude skills for investors covering market regime checks, screening, position sizing, journaling and backtests."
tags:
  - "tool"
  - "category/research-data"
  - "trading"
  - "investing"
  - "backtesting"
  - "agent-skill"
  - "claude-code"
  - "finance"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# Claude Trading Skills

> [!summary] Claude Trading Skills is an open-source collection of about 87 Claude agent skills for individual investors and traders, covering market-regime checks, stock screening, position sizing, trade journaling, and quant strategy research with backtests.

## What it does
- Organizes skills into areas: market regime (`market-breadth-analyzer`, `uptrend-analyzer`, `exposure-coach`), core portfolio, dividend income, swing opportunities (`vcp-screener`, `canslim-screener`), trade planning (`position-sizer`, `pre-trade-discipline-gate`), trade memory (`trader-memory-core`, `signal-postmortem`) and strategy research (`backtest-expert`, `manifoldbt-backtester`).
- Provides ready-made workflow manifests in `workflows/`, such as a 15-minute daily market check, a weekly portfolio review, swing candidate screening that only runs when risk allows, a trade-memory loop and a monthly performance review.
- Includes a quant research path: record the hypothesis in `strategy-research-journal`, pick methods, check data quality, mine for edges, run a simple backtest with fees and slippage, then audit it with `trading-strategy-auditor` before any capital is involved.
- Offers a five-skill "no API key" starter path using public CSVs, chart screenshots and local YAML journals; other skills use optional FMP, FINVIZ Elite, Alpaca or web search integrations.
- Ships themed plugin packs (`analysis`, `screeners`, `backtesting`, `portfolio`) for Claude Code and Codex, plus pre-built `.skill` files for the Claude web app. A Trading Skills Navigator skill recommends a starting workflow from your goal.

## Best for
- Building a disciplined daily or weekly routine for reviewing market conditions and portfolio risk.
- Screening for swing-trade or dividend candidates with a consistent checklist, then sizing positions.
- Journaling trades and running post-mortems to improve your decision process.
- Testing a systematic strategy idea with realistic costs and a record of every trial.

## Quick start
Claude Code plugin pack (swap `analysis` for `screeners`, `backtesting` or `portfolio`):

```bash
claude plugin marketplace add tradermonty/claude-trading-skills
claude plugin install trading-skills-analysis@claude-trading-skills
```

Codex:

```bash
codex plugin marketplace add tradermonty/claude-trading-skills
codex plugin add trading-skills-analysis@claude-trading-skills
```

Manual install: clone the repo and copy a skill folder (for example `skills/position-sizer`) into `~/.claude/skills/`.

```bash
git clone https://github.com/tradermonty/claude-trading-skills.git
```

Claude web app: enable Code execution and file creation in Settings, then upload a single `.skill` file from `skill-packages/` (or a release) under Customize > Skills.

## Things to know
- Not financial advice. The README states the project is for education, research and process improvement only, is not a signal service or broker, and that trading involves risk including loss of principal; all decisions are the user's responsibility.
- It does not place orders or run auto-trading. The research skills test and audit strategies but never execute trades, and human decision gates stay central.
- Several skills need paid data or broker accounts (FMP, FINVIZ Elite, Alpaca). The portfolio manager can use a third-party Alpaca MCP server that you configure yourself.
- The shared environment supports Python 3.11 to 3.13 on Linux, Windows and macOS (the offline demo uses `uv`). Many newer research skills are marked experimental or beta. `skills-index.yaml` is the canonical list if docs disagree.
- Mostly Python, MIT licensed, actively maintained, with English and Japanese docs and a companion Hermes agent work package.
- Added from a direct link; no reel source was recorded.

## Repo facts
<!-- repo-facts:start -->
- Repo: [tradermonty/claude-trading-skills](https://github.com/tradermonty/claude-trading-skills) · Python · MIT
- Stars: 11,234 · Forks: 1,569 · Open issues: 25
- Homepage: https://tradermonty.github.io/claude-trading-skills/
- Topics: agent-skills, backtesting, claude-code, claude-skills, risk-management, trading
- Last push: 2026-12-24
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links
- GitHub: https://github.com/tradermonty/claude-trading-skills
- Docs: https://tradermonty.github.io/claude-trading-skills/
- Skill catalog: https://tradermonty.github.io/claude-trading-skills/en/skill-catalog/

## Related
- Category: [[Research, Data & RAG]]
- See also: [[TradingAgents]] (multi-agent LLM framework for trading research)
- See also: [[Anthropic Skills]] (the skill format these are built on)
