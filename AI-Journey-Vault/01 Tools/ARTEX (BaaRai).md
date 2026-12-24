---
type: tool
name: "ARTEX (BaaRai)"
category: "Open Source & Self-Hosted"
category_id: "opensource-selfhost"
tool_type: "repo"
url: "https://github.com/BaaRai/ARTEX"
repo: "BaaRai/ARTEX"
status: "reviewed"
description: "Community continuation of ARTEX, a self-hosted multi-agent pentest platform that ties every finding to assets and captured traffic."
tags:
  - "tool"
  - "category/opensource-selfhost"
  - "security"
  - "pentest"
  - "ai-agents"
  - "self-hosted"
  - "go"
  - "red-team"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# ARTEX (BaaRai)

> [!summary] The actively maintained community continuation of ARTEX, a self-hosted multi-agent penetration-testing platform where a planner explores, workers run real tools, and every finding is tied to the assets and HTTP traffic that prove it.

## What it does
- A planner splits a goal into intents, workers execute them with real tools in per-task sandbox containers, and results are written back into two linked graphs: a shared asset graph and a per-task exploration graph.
- A recording MITM proxy and a browser extension capture real traffic, so findings, evidence quotes and retests are bound to the exact request and response.
- Guardrails include human-in-the-loop approvals, argv-prefix rules, scope and deny gates, token and turn budgets, a target noise governor (`ARTEX_NOISE_PROFILE=quiet|balanced|aggressive`) and prompt-injection framing on tool output.
- LLM profiles support Anthropic, OpenAI, OpenAI-compatible relays, keyless Ollama and a Bedrock gateway, with automatic failover and optional multi-provider worker rotation.
- Extras include a coverage ledger and graph, ScopeSentry asset sync, MCP servers, skills, memory, web search (Brave, Tavily or Keenable), token accounting and an optional Ghidra sidecar for binary analysis.
- It ships as one Go binary with the Next.js UI embedded; PostgreSQL is the only external dependency.

## Best for
- Authorized red teams and penetration testers who want an auditable, self-hosted agentic pentest platform.
- Security researchers comparing autonomous attack tooling in an isolated lab.
- Teams that want to run agentic testing on local models through Ollama.
- Defenders studying ARTEX behavior to build detections.

## Quick start
Docker Compose build from a checkout:

```bash
git clone https://github.com/BaaRai/ARTEX.git
cd ARTEX
cp .env.example .env            # set POSTGRES_PASSWORD, ARTEX_RUNNER_TOKEN (and optionally an LLM key)
docker compose build artex artex-runner
docker compose --profile build-only build artex-worker artex-egress-proxy
docker compose up -d
docker compose logs artex | grep "Setup token"
# open http://localhost:8787 and enter the setup token at /setup
```

Or use the install script:

```bash
git clone https://github.com/BaaRai/ARTEX.git
cd ARTEX
./install.sh
```

On Docker Desktop for Windows or macOS, start with `docker compose -f docker-compose.yml -f docker-compose.desktop.yml up -d`, or the `artex` container crash-loops on the isolation self-test.

## Things to know
- This is an offensive security tool. Only test systems you own or have explicit written authorization to test; the license does not restrict use, but the project's usage restrictions and disclaimer do.
- It describes itself as the actively maintained community continuation of ARTEX, originally by Autumn-27, whose repository is no longer public. It diverges from the original with its own features and fixes. It is a sibling of [[ARTEX Global]] (a localization of the same upstream), not a fork of it.
- License is AGPL-3.0. Main language is Go, with a TypeScript/Next.js frontend.
- Prebuilt multi-arch images are on GHCR at `ghcr.io/baarai/artex` (anonymous pulls from 0.7.1). The `artex-worker` and `artex-egress-proxy` images must be built separately or the first task fails.
- The UI listens on 127.0.0.1 by default; set `ARTEX_BIND_ADDR=0.0.0.0` only if you need remote access.
- Added from a direct link; no reel source was recorded.

## Repo facts
<!-- repo-facts:start -->
- Repo: [BaaRai/ARTEX](https://github.com/BaaRai/ARTEX) · Go · AGPL-3.0
- Stars: 51,344 · Forks: 18,518 · Open issues: 268
- Topics: ai, ai-agents, artex, autonomous-agents, bug-bounty, docker, golang, linux, llm, mcp, nextjs, penetration-testing, pentest, postgresql, rea, red-team, security, security-automation, sqlite, typescript
- Last push: 2026-12-24
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links
- GitHub: https://github.com/BaaRai/ARTEX
- Install guide: https://github.com/BaaRai/ARTEX/blob/main/INSTALL.md
- Discord: https://discord.gg/VKyvMTcgXh

## Related
- Category: [[Open Source & Self-Hosted]]
- See also: [[ARTEX Global]] (localized edition of the same upstream ARTEX)
- See also: [[Agentic Attack Detections]] (detection rules and indicators for ARTEX and its forks)
- See also: [[ARTEMIS]] (another AI penetration-testing agent)
- See also: [[Strix]] (another autonomous AI pentest agent)
