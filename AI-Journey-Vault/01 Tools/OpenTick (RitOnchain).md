---
type: tool
name: "OpenTick (RitOnchain)"
category: "Open Source & Self-Hosted"
category_id: "opensource-selfhost"
tool_type: "app"
url: "https://github.com/RitOnchain/opentick"
repo: "RitOnchain/opentick"
status: "reviewed"
description: "Self-hosted TradingView alternative written in Rattle: charts, indicators, alerts, bar replay and paper trading from one dependency-free binary."
tags:
  - "tool"
  - "category/opensource-selfhost"
  - "trading"
  - "charting"
  - "paper-trading"
  - "self-hosted"
  - "rattle"
  - "crypto"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# OpenTick (RitOnchain)

> [!summary] A lightweight, self-hosted, open-source alternative to TradingView, written in Anthropic's Rattle language, that serves a charting and paper-trading terminal from one dependency-free native binary.

## What it does
- Serves a full trading terminal UI (a single ~130 KB HTML file with its chart engine) from one static x86-64 Linux binary with zero runtime dependencies, using about 8 MB of RAM for four markets.
- Draws candlestick charts in 8 timeframes (1m to 1w) with 8 indicators: SMA, EMA, Bollinger Bands, VWAP, RSI, MACD, Stochastic and ATR.
- Provides 11 drawing tools such as trend lines, rays, Fibonacci retracement and long or short position boxes, plus server-side price alerts on lines.
- Includes bar replay, a 14-level depth-of-market ladder, and paper trading with a $100,000 account, market, limit, stop and stop-limit orders, stop loss and take profit, margin and liquidation.
- Exposes a JSON HTTP API and a Server-Sent Events stream for candles, orders, positions, alerts and replay.
- The native binary uses a built-in, reproducible data generator (offline, no API key), while the browser live demo uses real Binance public prices for BTC, ETH, SOL and XRP.

## Best for
- Practising trading strategies with paper trading and bar replay, without signing up or risking money.
- Running a private, self-hosted charting terminal on your own Linux machine or a `FROM scratch` Docker container.
- Developers who want a scriptable chart and paper-trading backend over a small HTTP API.
- Studying a real project written in Rattle, with memory-safety proofs and checked contracts.

## Quick start
Try the live demo in a browser first: https://ritonchain.github.io/opentick/

Native build (x86-64 Linux with AVX2, gcc, Bazelisk installed as `bazel`, and rustup). Bootstrapping Rattle is a one-time step that takes 4 to 6 hours and 32 GiB of RAM:

```sh
git clone https://github.com/anthropics/rattle.git
(cd rattle/antt && rustup target add x86_64-unknown-linux-musl)
(cd rattle/rattle && ./bootstrap.sh)

git clone https://github.com/RitOnchain/opentick.git
cd opentick
bazel run //crates/server:opentick
```

Then open http://127.0.0.1:8080. To work on the UI without building Rattle:

```sh
node tools/dev-server.mjs
```

## Things to know
- This is a trading terminal. It is a different project from [[OpenTick (JebbyCodes)]], which is a task manager.
- Written in Rattle (Anthropic's memory-safety-proven language with a Rust dialect), about 3,600 lines across 9 crates. Rattle only runs on x86-64 Linux, and building needs a lot of RAM (16 GiB after bootstrap).
- Nothing here is financial advice: every trade is simulated, and the native binary's market data is generated. To use a real exchange you must implement the `MarketDataProvider` trait yourself.
- The server listens on 127.0.0.1 by default. If you expose it on your network, set `OPENTICK_TOKEN` so other users need a token.
- The watchlist is limited to BTCUSD, ETHUSD, SOLUSD and XRPUSD. Licensed MIT.
- Added from a direct link; no reel source was recorded.

## Repo facts
<!-- repo-facts:start -->
- Repo: [RitOnchain/opentick](https://github.com/RitOnchain/opentick) · HTML · MIT
- Stars: 1,506 · Forks: 206 · Open issues: 8
- Homepage: https://x.com/RitOnchain
- Topics: anthropic, rattle, self-hosted, tradingview-alternative
- Last push: 2026-12-20
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links
- GitHub: https://github.com/RitOnchain/opentick
- Live demo: https://ritonchain.github.io/opentick/
- Rattle: https://github.com/anthropics/rattle

## Related
- Category: [[Open Source & Self-Hosted]]
- See also: [[TradingAgents]] (multi-agent LLM trading research framework)
- See also: [[Claude Trading Skills]] (agent skills for trading analysis)
- See also: [[OpenTick (JebbyCodes)]] (same name, but an unrelated task manager)
