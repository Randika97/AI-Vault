---
type: tool
name: "Hermes Agent"
category: "AI Apps & Media"
category_id: "ai-apps-media"
tool_type: "app"
url: "https://github.com/NousResearch/hermes-agent"
repo: "NousResearch/hermes-agent"
status: "reviewed"
description: "Nous Research's self-improving AI agent with persistent memory, auto-created skills, cron jobs, and CLI, desktop, mobile, and chat-app access."
tags:
  - "tool"
  - "category/ai-apps-media"
  - "ai-agent"
  - "assistant"
  - "memory"
  - "skills"
  - "messaging"
  - "self-hosted"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# Hermes Agent

> [!summary] Hermes Agent is Nous Research's open-source, self-improving AI agent that keeps persistent memory, writes its own reusable skills, and runs from a terminal UI, desktop app, phone, or messaging apps with any LLM provider.

## What it does

- It provides a full terminal UI (`hermes`) with multiline editing, slash-command autocomplete, conversation history, interrupt-and-redirect, and streaming tool output, plus Desktop and iOS/Android apps.
- A single gateway process (`hermes gateway`) connects the same agent to Telegram, Discord, Slack, WhatsApp, Signal, and Email, with voice memo transcription and cross-platform conversation continuity.
- It runs a closed learning loop: agent-curated memory, autonomous skill creation after complex tasks, skills that improve during use, and FTS5 session search with LLM summarization; skills follow the agentskills.io open standard.
- It is model-agnostic: Nous Portal, OpenRouter, OpenAI, custom endpoints, and many others, switched with `hermes model` or `/model provider:model`.
- A built-in cron scheduler runs natural-language automations (daily reports, backups, audits) and delivers results to any connected platform; it can also spawn isolated subagents for parallel work.
- Six terminal backends (local, Docker, SSH, Modal, Daytona, Vercel Sandbox) let it run on a laptop, a cheap VPS, or serverless infrastructure; it also supports MCP servers and 40+ tools.

## Best for

- Running a personal assistant on a server and talking to it from your phone or a chat app.
- Scheduling unattended recurring jobs such as daily briefings or weekly audits.
- Building up a reusable library of skills and memories across many sessions.
- Migrating an existing setup from OpenClaw, Claude Code, Codex CLI, or Cursor into one agent.

## Quick start

Install the CLI on Linux, macOS, or WSL2:

```bash
curl -fsSL https://hermesagent.com/install.sh | bash
source ~/.bashrc    # reload shell (or: source ~/.zshrc)
hermes              # start chatting!
```

On native Windows (PowerShell):

```powershell
iex (irm https://hermesagent.com/install.ps1)
```

Then configure it:

```bash
hermes setup        # full setup wizard
hermes model        # choose provider and model
hermes gateway      # start the messaging gateway
hermes doctor       # diagnose issues
```

`hermes setup --portal` logs into Nous Portal via OAuth and enables its Tool Gateway (web search, image generation, TTS, cloud browser) under one subscription instead of separate API keys.

## Things to know

- License is MIT; it is built by Nous Research.
- Native Windows is fully supported and installs under `%LOCALAPPDATA%\hermes`; antivirus tools sometimes flag the bundled `uv.exe` as a false positive, and the README documents how to verify and whitelist it.
- `hermes import-agent openclaw|claude-code|codex|cursor` (via the `agent-importers` plugin) imports settings, memories, and skills; API keys are migrated only with `--migrate-secrets`.
- Android users should use the Termux APT package rather than the desktop installer.
- Bring-your-own keys still work per tool; Nous Portal is optional.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) · Python · Other
- Stars: 275,603 · Forks: 63,077 · Open issues: 58,331
- Homepage: https://hermesagent.com
- Topics: ai, ai-agent, ai-agents, anthropic, chatgpt, claude, claude-code, codex, hermes, hermes-agent, llm, nous-research, openai
- Last push: 2026-12-23
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/NousResearch/hermes-agent
- Site: https://hermesagent.com/
- Docs: https://hermesagent.com/docs/

## Related

- Category: [[AI Apps & Media]]
- See also: [[Claudexor]] (Claudexor can be installed into Hermes as its coding-agent execution layer)
- See also: [[OpenCompany]] (another persistent, self-improving agent you can reach through messaging apps)
