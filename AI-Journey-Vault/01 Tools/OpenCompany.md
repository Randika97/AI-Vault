---
type: tool
name: "OpenCompany"
category: "Automation & Workflows"
category_id: "automation"
tool_type: "app"
url: "https://github.com/zeenie-ai/OpenCompany"
repo: "zeenie-ai/OpenCompany"
status: "reviewed"
description: "Open-source desktop and self-hosted OS for AI employees that use browsers, apps, and your computer to complete delegated jobs."
tags:
  - "tool"
  - "category/automation"
  - "ai-employees"
  - "multi-agent"
  - "automation"
  - "self-hosted"
  - "workflows"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# OpenCompany

> [!summary] OpenCompany is an open-source desktop and self-hosted "operating system for AI employees" where you describe a job in plain words and an AI employee with its own Orchestrator and team uses browsers, apps, and your computer to do it.

## What it does

- You hire an employee by describing the job (for example, drafting email replies and asking before sending); OpenCompany creates the employee, its Orchestrator, and a team of workers with their tools and reporting lines.
- Example roles include Builder, Grower, Chief of Staff, Front Desk, Researcher, and Treasurer, plus five starter jobs such as Receptionist, Inbox assistant, and Daily briefer.
- Jobs arrive through Home chat, email (Gmail, Outlook, IMAP), WhatsApp, Telegram, Discord, schedules, or webhooks (in Dev mode); the Orchestrator assigns work and reviews results before the employee reports back.
- Employees can use a live browser you can take over, integrations (Google Workspace, Microsoft 365, Stripe, GitHub, Vercel, Cloudflare, X, and more), files, terminal, code execution, web search, and a knowledge base.
- They improve through memory, chat coaching, and written skill playbooks; it does not retrain the underlying model.
- Under the hood it is a React UI with a React Flow team editor, a Python backend that saves each hire as a workflow, Temporal for durable background work and schedules, and a node plugin system.

## Best for

- Delegating recurring office work such as inbox triage, daily briefings, or customer replies with approval gates.
- Running a small team of agents that research, build software, or publish content using your own tools.
- Self-hosting an agent workforce with local models via Ollama or LM Studio.

## Quick start

Download the desktop app for Windows, macOS (Apple Silicon), or Linux from the latest GitHub release, connect an AI model in **Settings > Connectors**, then describe and hire your first employee from Home.

Server install (macOS/Linux):

```bash
curl -fsSL https://opencompany.sh/install.sh | bash
company start
```

Windows PowerShell:

```powershell
iwr -useb https://opencompany.sh/install.ps1 | iex
company start
```

Then open the printed URL (default http://localhost:5678). Docker self-hosting is `git clone` followed by `docker compose up -d --build`.

## Things to know

- Builds are not yet code-signed, so macOS and Windows warn on first launch; the README explains how to allow them.
- Running from source needs Bun 1.4+ and Python 3.12; data lives in `~/.opencompany`.
- New hires ask before sending by default, and browser use is read-only while "Ask first" is on; the app must stay running and the computer awake for background work.
- The optional Android workspace currently runs only on Windows x64.
- You bring your own provider keys or local model; provider and connected-service charges still apply. License is MIT.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [zeenie-ai/OpenCompany](https://github.com/zeenie-ai/OpenCompany) · Python · MIT
- Stars: 1,142 · Forks: 172 · Open issues: 3
- Homepage: https://opencompany.sh/
- Topics: ai-agents, ai-employee, ai-employees, assistant, autonomous-agents, co-employees, company, grok-bot, instinct, loop-agents, muse, own-your-data, personal, self-hosted
- Last push: 2026-12-23
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/zeenie-ai/OpenCompany
- Docs: https://docs.opencompany.sh
- npm: https://www.npmjs.com/package/@zeenie-ai/opencompany

## Related

- Category: [[Automation & Workflows]]
- See also: [[Hermes Agent]] (another self-improving agent reachable from messaging apps)
