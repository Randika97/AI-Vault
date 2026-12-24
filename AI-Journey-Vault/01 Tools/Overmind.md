---
type: tool
name: "Overmind"
category: "Skills & Agent Frameworks"
category_id: "skills-prompts"
tool_type: "repo"
url: "https://github.com/overmind-core/overmind"
repo: "overmind-core/overmind"
status: "reviewed"
description: "Agent training platform that turns production traces into evals and fine-tuned models, served via one OpenAI-compatible API and an MCP server."
tags:
  - "tool"
  - "category/skills-prompts"
  - "agents"
  - "fine-tuning"
  - "observability"
  - "evals"
  - "opentelemetry"
  - "mcp"
  - "self-hosted"
  - "python"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# Overmind

> [!summary] Overmind is a training platform for specialized AI agents that turns your agent's production traces into evaluated, fine-tuned models served behind one OpenAI-compatible API.

## What it does
- You point it at your agent's codebase and it scans the repo into a graph of the agent's capabilities, prompts, tools and tasks, which everything else (traces, evals, models) is attached to.
- The `overmind` Python SDK instruments the LLM SDKs you already use over OpenTelemetry (`providers="auto"`), and each trace is scored as it arrives and matched to the capability that produced it. It can also sync existing traces from Langfuse, LangSmith, Braintrust or Galileo.
- Production traces or uploaded files become versioned eval and training datasets; you define what "good" means per capability and measure it on live traces and in batch.
- It fine-tunes models on your data, benchmarks them against production, and serves both your fine-tunes and frontier models through one OpenAI-compatible API. The weights are yours to download, retrain or roll back.
- It ships an MCP server (`/api/mcp/`) for Cursor, Claude Code, OpenCode and Codex, with tools for observability, datasets, evaluations, training, connectors and instrumentation. Each tool declares its cost (`free`, `compute`, `llm`, `gpu`) and whether it is destructive.
- Inside your coding agent, workflows run as slash commands: `/overmind ensure-tracing`, `/overmind dataset`, `/overmind finetune`, `/overmind improve` and `/overmind compare-models`.

## Best for
- Teams running an LLM agent in production who want to replace an expensive frontier model with a cheaper fine-tune trained on their own traces.
- Adding tracing, scoring and evals to an existing agent without building ML infrastructure.
- Driving the whole improve-measure-fine-tune loop from inside Cursor or Claude Code through MCP.
- Organisations that need traces and training data to stay inside their own network (self-hosted stack).

## Quick start
Hosted: sign up at the Console, copy the onboarding prompt from **Get started**, and paste it into your coding agent with your agent's repo open. It installs `overmind` and runs `overmind init` and `overmind sync`.

Send a first trace:

```bash
pip install "overmind[tracing]"
export OVERMIND_API_KEY=ovr_...   # project key from the Console; add OVERMIND_API_URL for self-host
```

```python
import overmind

overmind.init(service_name="support-agent", capability_id="<capability-uuid>", providers="auto")
```

Connect Claude Code to the MCP server:

```bash
claude mcp add --transport http overmind https://api.overmindlab.ai/api/mcp/ --header "X-Api-Key: ovr_..."
```

Self-host:

```bash
git clone https://github.com/overmind-core/overmind.git && cd overmind
cp .env.example .env    # set the required keys
make up                 # Postgres, Redis, API on :8000, Console on :5173, collector on :4318, worker, Grafana
```

## Things to know
- Dual licence: the SDK, CLI and client libraries under `overmind/` are MIT, while the platform (backend and frontend) is AGPL-3.0. A paid commercial licence is available from Overmind Ltd.
- Self-hosting is not lightweight: the API refuses to boot without keys for OpenRouter, Modal (training and serving workers), an inference endpoint, AWS S3 (checkpoint archive) and Hugging Face, plus deployed Modal workers.
- The SDK and CLI send anonymous usage analytics to PostHog; opt out with `OVERMIND_ANALYTICS_ENABLED=false` or `DO_NOT_TRACK=1`.
- The platform backend is mainly Python (Django, Python 3.13+), with some Rust workspace packages (OpenTelemetry, signals, evals) and a separate frontend.
- Without an API key, tracing is simply off and the instrumented app keeps working.
- Added from a direct link; no reel source was recorded.

## Repo facts
<!-- repo-facts:start -->
- Repo: [overmind-core/overmind](https://github.com/overmind-core/overmind) · Python · AGPL-3.0
- Stars: 826 · Forks: 90 · Open issues: 5
- Homepage: https://overmindlab.ai
- Topics: ai-agents, evals, fine-tuning, llm, llm-evaluation, llmops, lora, mcp, observability, python
- Last push: 2026-12-23
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links
- GitHub: https://github.com/overmind-core/overmind
- Site: https://www.overmindlab.ai
- Console: https://console.overmindlab.ai
- Docs: https://docs.overmindlab.ai

## Related
- Category: [[Skills & Agent Frameworks]]
- See also: [[Effective Harnesses for Long-Running Agents]] (background on building and improving production agents)
- See also: [[Hermes Agent]] (an agent you could trace and fine-tune with a platform like this)
