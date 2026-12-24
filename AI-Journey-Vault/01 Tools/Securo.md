---
type: tool
name: "Securo"
category: "Open Source & Self-Hosted"
category_id: "opensource-selfhost"
tool_type: "app"
url: "https://github.com/securo-finance/securo"
repo: "securo-finance/securo"
status: "reviewed"
description: "Open-source, self-hosted finance manager for personal and small-business budgets, accounts, investments and categorized transactions."
tags:
  - "tool"
  - "category/opensource-selfhost"
  - "finance"
  - "self-hosted"
  - "budgeting"
  - "docker"
  - "open-source"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# Securo

> [!summary] Securo is an open-source, self-hosted finance manager for personal and small-business money that brings accounts, cards, investments and budgets together and categorizes your transactions.

## What it does

- Manages multiple accounts with running balances, transaction search and filters, CSV export, and file import (OFX, QIF, CAMT, CSV).
- Auto-categorizes transactions with a rules engine and tracks recurring transactions, budgets, loans, goals and savings targets.
- Tracks assets and portfolio performance with time-weighted returns compared against market indices (Yahoo Finance, Brazil's Índice DI); benchmarks can be turned off.
- Produces Net Worth and Income vs Expenses reports, supports multi-currency with automatic FX, and multi-user workspaces with roles and an admin panel.
- Security features include passkeys, TOTP two-factor and OIDC single sign-on.
- Optional extras (off by default): bank sync via Pluggy (Brazil), Enable Banking (European PSD2) and SimpleFIN, community plugins, S3 attachment storage, and self-hosted AI agents with tools, MCP servers and memory that can read PDF statements and receipts.

## Best for

- Keeping personal or household finances in one place without handing data to a SaaS.
- Small businesses that want budgets, cash flow and reports on their own server.
- Tracking investments and net worth across currencies.

## Quick start

On Linux or macOS (uses Docker or Podman, installs Docker if neither is present):

```bash
curl -fsSL https://usesecuro.com/install.sh | bash
```

On Windows, install Docker Desktop, then:

```bash
git clone https://github.com/securo-finance/securo.git && cd securo
docker compose up --build
```

Open http://localhost:3000 and create an account. Re-running the install script updates it while keeping your data.

## Things to know

- Runs on your own server via Docker; your data stays local, and optional features cost nothing until you enable them through environment variables.
- Bank sync coverage is regional: Pluggy for Brazil, Enable Banking for European banks, SimpleFIN for the US and international.
- An Android app is on Google Play; an iOS app is listed as coming soon. A public demo is available.
- Licensed under AGPL-3.0, so modifications offered as a network service must also be released.
- Parts of the codebase were built with AI help; the maintainers say all code is human-reviewed.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [securo-finance/securo](https://github.com/securo-finance/securo) · Python · AGPL-3.0
- Stars: 4,974 · Forks: 731 · Open issues: 259
- Homepage: https://usesecuro.com/
- Topics: expense-tracker, finance-management, python
- Last push: 2026-12-23
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/securo-finance/securo
- Site: https://usesecuro.com/
- Docs: https://docs.usesecuro.com/
- Demo: https://demo.usesecuro.com/

## Related

- Category: [[Open Source & Self-Hosted]]
