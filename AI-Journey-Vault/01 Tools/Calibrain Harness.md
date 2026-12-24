---
type: tool
name: "Calibrain Harness"
category: "Research, Data & RAG"
category_id: "research-data"
tool_type: "app"
url: "https://github.com/zadescoxp/calibrain-harness"
repo: "zadescoxp/calibrain-harness"
status: "reviewed"
description: "Forward-testing trading harness and terminal that runs classification models on Bybit Demo/Testnet and scores every forecast."
tags:
  - "tool"
  - "category/research-data"
  - "trading"
  - "evaluation"
  - "bybit"
  - "classification"
  - "terminal"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# Calibrain Harness

> [!summary] Forward-testing trading harness and Bloomberg-style terminal that connects fast classification models (Kairos, Jev) to live Bybit Demo/Testnet perpetual markets and scores every prediction.

## What it does

- On each closed bar, asks a classification model labellable questions (such as which price level will be touched first) alongside the instrument's historical base rates, converts probabilities into expected value, and trades signals that clear its gates.
- Evaluates every prediction against what the market actually did (traded or not) using Brier/RPS skill scores and a calibration layer that blends model probabilities with base rates.
- Supports **Kairos** (DMind via Minara Cloud) and **Jev** (TypeSafe) behind one interface, with live model switching and separate per-model evaluation runs.
- Ships a Next.js Bloomberg-style desktop terminal with candles, order book depth, liquidation tape, raw vs calibrated EV, and a full request/response decision blotter.

## Best for

- Honestly forward-testing whether a fast classification model has a real edge on live perpetual futures before risking capital.
- Comparing models side by side with proper calibration and execution accounting.

## Quick start

Download the desktop installer for macOS (Apple Silicon or Intel `.dmg`) or Windows 64-bit (`.exe`, per-user, no admin rights) from [GitHub Releases](https://github.com/zadescoxp/calibrain-harness/releases/latest).

1. Launch the app and type or click **KEYS** to add a Kairos or Jev API key plus Bybit Demo Trading API keys (read + trade, no withdrawals).
2. Watch signals in observe-only mode first, then toggle **AUTO-TRADE** to place demo orders.

## Things to know

- **Demo accounts only:** orders go strictly to Bybit Demo Trading or Bybit Testnet; there is no real-money venue. Nothing in the project is financial advice.
- Desktop builds are unsigned, so macOS Gatekeeper or Windows SmartScreen will prompt on first launch.
- Under active development (MIT license); interfaces and defaults may change between releases.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [zadescoxp/calibrain-harness](https://github.com/zadescoxp/calibrain-harness) · Python · MIT
- Stars: 647 · Forks: 128 · Open issues: 3
- Homepage: https://zadescoxp.github.io/calibrain-harness/
- Topics: classification-model, classifier, harness, harness-engineering, stock-analysis, stock-market, trading-harness
- Last push: 2026-11-30
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/zadescoxp/calibrain-harness
- Site: https://zadescoxp.github.io/calibrain-harness/
- Releases: https://github.com/zadescoxp/calibrain-harness/releases

## Related

- Category: [[Research, Data & RAG]]
- See also: [[TradingAgents]] (multi-agent LLM trading framework), [[Claude Trading Skills]] (Claude skills for market analysis and backtesting), [[OpenTick (RitOnchain)]] (self-hosted TradingView alternative)
