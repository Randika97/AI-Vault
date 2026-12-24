---
type: tool
name: "OpenFuse"
category: "AI Apps & Media"
category_id: "ai-apps-media"
tool_type: "repo"
url: "https://github.com/CopilotKit/openfuse"
repo: "CopilotKit/openfuse"
status: "reviewed"
description: "CopilotKit's personal agent app with its own browser, terminal, files, email and background tasks; discontinued and merged into OpenBot."
tags:
  - "tool"
  - "category/ai-apps-media"
  - "personal-agent"
  - "copilotkit"
  - "ag-ui"
  - "autonomous"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# OpenFuse

> [!summary] CopilotKit's open-source personal agent app with its own browser, Linux terminal, files, email/calendar and long-running tasks — now discontinued and folded into OpenBot as a skin.

## What it does

- Personal-agent app (iOS, Android, web via Expo/React Native) where you ask for an outcome, follow the plan, approve actions and come back to the result.
- **Agent computer:** persistent Chromium browser (Playwright worker) with a "Take control" console, plus an optional sandboxed Linux container for commands and files.
- **Durable tasks:** plans, progress, pause/resume/cancel/retry and approvals stored in PGlite/Postgres, so work keeps going in the background.
- Gmail and Google Calendar adapters (every send or change needs your review), PDF form filling, goal tracking and page-change alerts, and a CSV spending summary.
- Built on CopilotKit and the AG-UI protocol; works with OpenAI, Anthropic or Google models.

## Best for

- Studying a full reference architecture for a self-hosted "agent with a computer".
- Trying the experience today through OpenBot (Settings → Skin → OpenFuse).

## Quick start

Recommended: use [OpenBot](https://open.bot) and pick **Settings → Skin → OpenFuse**.

To run the archived code (Node 24, pnpm 11, a CopilotKit Intelligence key):

```bash
git clone https://github.com/CopilotKit/openfuse.git && cd openfuse
pnpm install --frozen-lockfile
cp .env.example .env
npx copilotkit@latest login && npx copilotkit@latest project select
pnpm dev        # API on :8787
pnpm dev:web    # UI on :8081
```

## Things to know

- **No longer maintained** — new work happens in [CopilotKit/OpenBot](https://github.com/CopilotKit/OpenBot).
- Was alpha quality; requires a CopilotKit Intelligence project key (a separate, non-MIT service) even for local use.
- Single-owner deployment protected by a shared access key; not multi-tenant.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [CopilotKit/openfuse](https://github.com/CopilotKit/openfuse) · TypeScript · MIT
- Stars: 6,728 · Forks: 991 · Open issues: 70
- Homepage: https://open.bot
- Last push: 2026-12-22
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/CopilotKit/openfuse
- Successor: https://open.bot · https://github.com/CopilotKit/OpenBot

## Related

- Category: [[AI Apps & Media]]
- See also: [[agent-browser]] (browser control for agents)
