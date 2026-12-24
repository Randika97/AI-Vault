---
type: tool
name: "FreeLLMAPI"
category: "Developer Tools & CLIs"
category_id: "dev-tools"
tool_type: "repo"
url: "https://github.com/tashfeenahmed/freellmapi"
repo: "tashfeenahmed/freellmapi"
status: "reviewed"
description: "Self-hosted router that combines free tiers of many LLM providers behind one OpenAI-compatible endpoint with smart routing and failover."
tags:
  - "tool"
  - "category/dev-tools"
  - "llm-router"
  - "free-tier"
  - "openai-compatible"
  - "self-hosted"
  - "api"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# FreeLLMAPI

> [!summary] FreeLLMAPI is a self-hosted router that stacks the free tiers of dozens of LLM providers behind one OpenAI-compatible `/v1` endpoint, with smart routing, automatic failover and encrypted key storage.

## What it does

- You add free API keys from providers such as Google, Groq, Cerebras, Mistral, OpenRouter, Cloudflare, Cohere, NVIDIA and HuggingFace (the README claims 87 providers and 1,313 free endpoints), and your apps use one unified `freellmapi-...` key.
- It exposes OpenAI-style endpoints (`/v1/chat/completions`, `/v1/responses`, `/v1/embeddings`, images, video, speech, transcription), an Anthropic `/v1/messages` endpoint for Claude Code, a Gemini `/v1beta` surface and optional Ollama emulation.
- A router ranks models by live speed, capability and reliability, falls over to the next model on 429/5xx errors, and tracks per-key RPM/RPD/TPM/TPD so you stay under every free-tier cap.
- Extras include a virtual `fusion` model (fans a prompt out to several models, then a judge synthesizes one answer), sticky sessions, opt-in prompt compression, response caching, and custom OpenAI-compatible endpoints like llama.cpp, LM Studio, vLLM or Ollama.
- A React admin dashboard manages keys, fallback chains and profiles, has a playground and latency analytics; an MCP server lets ChatGPT and agents call it.
- One-command setup helpers configure coding agents, for example `npx freellmapi setup-claude`.

## Best for

- Experimenting with many models and coding agents (Claude Code, Codex CLI, Gemini CLI, Cursor, Cline, Aider and others) without paying for API usage.
- Personal projects and prototypes that need a single OpenAI-compatible endpoint across many free providers.
- Learning how LLM routing, failover and rate-limit tracking work.

## Quick start

One-liner install (Docker required; sets up `~/freellmapi`, generates an encryption key and starts the container):

```bash
curl -fsSL https://freellmapi.co/install.sh | bash
```

Open http://localhost:3001, add provider keys on the **Keys** page, reorder the **Fallback Chain**, and copy your unified API key. Or let your agent install it via the setup MCP server:

```bash
claude mcp add --scope user freellmapi -- npx -y freellmapi mcp   # Claude Code
codex mcp add freellmapi -- npx -y freellmapi mcp                 # Codex CLI
```

Desktop apps for macOS and Windows (Microsoft Store), plus Android and iOS apps, are also available.

## Things to know

- The README states it is for personal experimentation and learning, not production; provider terms of service still apply to proxied traffic and you are responsible for complying.
- Limitations: no frontier models, variable latency, no SLA, and quality dips late in the day as top models hit daily caps. Claude model names are routing aliases, not real Claude unless you pin a provider that serves one.
- Free installs get the monthly model catalog snapshot (models arrive 30 days after the live feed); a premium plan ($19/yr) gets same-day catalog updates.
- Runs anywhere Node 20+ runs, including a Raspberry Pi; keys are AES-256-GCM encrypted in SQLite.
- The Windows `.exe` from Releases is unsigned; the Microsoft Store build is signed.
- MIT licensed.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [tashfeenahmed/freellmapi](https://github.com/tashfeenahmed/freellmapi) · TypeScript · MIT
- Stars: 68,269 · Forks: 10,440 · Open issues: 67
- Homepage: https://freellmapi.co
- Last push: 2026-12-23
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/tashfeenahmed/freellmapi
- Site: https://freellmapi.co
- Model catalog: https://freellmapi.co/models.html

## Related

- Category: [[Developer Tools & CLIs]]
- See also: [[Codex]] (works with Codex CLI through `/v1/responses`)
