---
type: tool
name: "ARTEX Global"
category: "Open Source & Self-Hosted"
category_id: "opensource-selfhost"
tool_type: "repo"
url: "https://github.com/jiwoochris/artex-global"
repo: "jiwoochris/artex-global"
status: "reviewed"
description: "Localized global edition of the ARTEX LLM multi-agent autonomous pentest system, with multilingual output and detection material."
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

# ARTEX Global

> [!summary] A localized global edition of the ARTEX autonomous penetration-testing system, where LLM planner and worker agents run real security tools and record assets and findings in a graph, with English, Korean, Chinese, Spanish and Japanese output.

## What it does
- Several LLM-driven agents run a penetration test on their own: a goals agent breaks down the objective, a planner produces intents, and worker agents execute real tools (the image bundles nmap, curl, ripgrep and more).
- Results go into a dual graph in PostgreSQL: a shared asset graph (domains, subdomains, IPs, services, endpoints) and a per-task exploration graph (goals, intents, facts, findings, hints), linked by anchors.
- It ships as a single Go binary with an embedded Next.js web UI: dashboard, findings with CSV export, coverage graph, traffic recording proxy, tool approval gate and a human-in-the-loop chat.
- This edition forces user-facing output (findings, summaries, reports, chat replies) into the selected language while keeping the original agent reasoning prompts unchanged, to preserve benchmarked behavior.
- It supports Anthropic or OpenAI keys, or any OpenAI-compatible endpoint via `ARTEX_LLM_BASE_URL`.
- It adds defensive material: a defense and detection guide, Sigma and Suricata rules, an ATT&CK Navigator layer, an indicator CSV and MISP event, and a read-only host triage script.

## Best for
- Security researchers studying how autonomous AI attack frameworks work, in an isolated lab.
- Authorized penetration testers who want to try an agentic pentest platform against deliberately vulnerable targets such as OWASP Juice Shop or DVWA.
- Defenders who want ARTEX-specific detection rules and indicators alongside the tool itself.
- Teams that need ARTEX output in English or another non-Chinese language.

## Quick start
Docker Compose (requires Docker; an LLM key is needed for exploration):

```bash
git clone https://github.com/jiwoochris/artex-global.git
cd artex-global
cp .env.example .env          # set POSTGRES_PASSWORD; ANTHROPIC_API_KEY is optional
docker compose up -d
# open http://localhost:8787 and set the admin password at /setup
docker compose logs artex | grep -F '[auth]'   # prints the setup token
```

Single-binary build from source:

```bash
cd web && npm ci && npm run build:static && cd ..
rm -rf server/webui/dist && mkdir -p server/webui/dist && cp -a web/out/. server/webui/dist/
CGO_ENABLED=0 go build -tags embedui -o artex ./cmd/artex
./start.sh
```

## Things to know
- This is an offensive security tool. Only use it against systems you own or have explicit written authorization to test. The README warns that the upstream ARTEX was reportedly linked to data breaches against Korean financial institutions in October 2026, and CISA has named ARTEX in an alert about agentic offensive frameworks.
- It is a localized edition of the Chinese project Autumn-27/ARTEX, whose repository the README describes as unreachable as of October 2026. It is a sibling of [[ARTEX (BaaRai)]], which is a separate community continuation of the same upstream, not a fork of this repo.
- License is AGPL-3.0, with extra usage restrictions and a disclaimer from the original author.
- Main language is Go (backend) with a TypeScript/Next.js frontend. The image is published as `ghcr.io/jiwoochris/artex-global`; the old `autumn27/artex` Docker Hub image is gone.
- The UI binds to 127.0.0.1 by default and first-run setup is protected by a setup token. On OpenAI-compatible endpoints, set `max_tokens` to 16,384 or lower for models like `gpt-4o` to avoid 400 errors.
- Added from a direct link; no reel source was recorded.

## Repo facts
<!-- repo-facts:start -->
- Repo: [jiwoochris/artex-global](https://github.com/jiwoochris/artex-global) · Go · AGPL-3.0
- Stars: 6,844 · Forks: 4,851 · Open issues: 19
- Topics: ai-agent, autonomous-agents, blue-team, cybersecurity, detection-engineering, i18n, korean, llm, penetration-testing, security, security-research, security-tools, sigma-rules, threat-detection
- Last push: 2026-11-19
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links
- GitHub: https://github.com/jiwoochris/artex-global
- Defense guide: https://github.com/jiwoochris/artex-global/blob/main/docs/defense-en.md
- Upstream (unreachable): https://github.com/Autumn-27/ARTEX
- Agent SDK: https://github.com/Autumn-27/norma

## Related
- Category: [[Open Source & Self-Hosted]]
- See also: [[ARTEX (BaaRai)]] (another continuation of the same upstream ARTEX, with more features)
- See also: [[Agentic Attack Detections]] (detection rules and indicators for ARTEX)
- See also: [[ARTEMIS]] (another AI penetration-testing agent)
- See also: [[Strix]] (another autonomous AI pentest agent)
