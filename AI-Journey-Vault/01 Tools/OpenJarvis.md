---
type: tool
name: "OpenJarvis"
category: "Skills & Agent Frameworks"
category_id: "skills-prompts"
tool_type: "repo"
url: "https://github.com/open-jarvis/openjarvis"
repo: "open-jarvis/openjarvis"
status: "reviewed"
description: "Stanford SAIL's local-first personal AI agent framework with 8 built-in agents, skills import, and energy/latency-aware benchmarks."
tags:
  - "tool"
  - "category/skills-prompts"
  - "local-ai"
  - "agents"
  - "ollama"
  - "python"
  - "stanford"
  - "skills"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# OpenJarvis

> [!summary] Stanford SAIL's local-first personal AI agent framework with eight built-in agents, energy/latency-aware benchmarks, skills import and a trace-based learning loop.

## What it does

- Runs personal AI agents locally by default (via Ollama and local models), falling back to cloud APIs only when needed.
- Ships eight built-in agents across on-demand, scheduled and continuous modes: `morning_digest` (spoken daily briefing), `deep_research`, `monitor_operative`, `orchestrator`, `native_react`, `operative`, `native_openhands` (CodeAct) and `simple`.
- Supports Agent Skills (`agentskills.io` spec) with one-command import from Hermes Agent, OpenClaw or any GitHub repo, plus DSPy-based skill optimization from your local trace history.
- Evaluates agents on energy, FLOPs, latency and dollar cost alongside accuracy; includes both a CLI (`jarvis`) and a browser/desktop GUI (`jarvis gui`).

## Best for

- Running a private, local-first personal assistant (daily briefings, deep research, scheduled monitoring, coding) on your own hardware.
- Researching and benchmarking on-device agent efficiency ("Intelligence Per Watt").

## Quick start

One-line installer (sets up `uv`, Python venv, Ollama and a starter model):

```powershell
# Windows
irm https://open-jarvis.github.io/OpenJarvis/install.ps1 | iex
```

```bash
# macOS / Linux / WSL2
curl -fsSL https://open-jarvis.github.io/OpenJarvis/install.sh | bash
```

Then start chatting or launch the GUI:

```bash
jarvis
jarvis gui
jarvis init --preset deep-research --force
```

## Things to know

- Developed at Hazy Research and the Scaling Intelligence Lab at Stanford SAIL (arXiv:2605.17172); Apache 2.0 license.
- Requires Python 3.11+ (and Node.js 22+ if running `jarvis gui` from source); packaged desktop installers are also on GitHub Releases.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [open-jarvis/openjarvis](https://github.com/open-jarvis/openjarvis) · Python · Apache-2.0
- Stars: 23,690 · Forks: 5,903 · Open issues: 166
- Homepage: https://openjarvis.stanford.edu/
- Last push: 2026-12-24
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/open-jarvis/openjarvis
- Site: https://openjarvis.stanford.edu/
- Docs: https://open-jarvis.github.io/OpenJarvis/
- Paper: https://arxiv.org/abs/2605.17172

## Related

- Category: [[Skills & Agent Frameworks]]
- See also: [[Hermes Agent]] (OpenJarvis imports its skills directly), [[OpenUltron]] (open-source voice assistant for Windows and Android), [[Overmind]] (turns agent traces into evals and fine-tuned models)
