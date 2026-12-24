---
type: tool
name: "Codex"
category: "AI Coding Agents"
category_id: "ai-coding-agents"
tool_type: "repo"
url: "https://github.com/openai/codex"
repo: "openai/codex"
status: "reviewed"
description: "OpenAI's open-source coding agent that runs locally in your terminal, also available in IDEs and as a desktop app."
tags:
  - "tool"
  - "category/ai-coding-agents"
  - "coding-agent"
  - "cli"
  - "openai"
  - "terminal"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# Codex

> [!summary] Codex CLI is OpenAI's open-source coding agent that runs locally in your terminal, reading and editing your code and running commands, with IDE and desktop app options.

## What it does

- It is a terminal coding agent you start with `codex` inside a project.
- The same agent is available in code editors (VS Code, Cursor, Windsurf) through an IDE extension, and as a desktop app via `codex app`.
- It is separate from Codex Web, OpenAI's cloud-based agent at chatgpt.com/codex.
- You can sign in with a ChatGPT account (Plus, Pro, Business, Edu or Enterprise plans) or use an OpenAI API key with extra setup.
- Prebuilt binaries are published for macOS (Apple Silicon and x86_64) and Linux (x86_64 and arm64), plus a Windows installer.

## Best for

- Having an AI agent write, refactor and debug code directly in your local repository from the terminal.
- Using your existing ChatGPT subscription for agentic coding instead of paying per token.
- Serving as a "worker" agent inside other tools and orchestrators that drive Codex.

## Quick start

Install on Mac or Linux:

```shell
curl -fsSL https://chatgpt.com/codex/install.sh | sh
```

Install on Windows (PowerShell):

```shell
powershell -ExecutionPolicy ByPass -c "irm https://chatgpt.com/codex/install.ps1 | iex"
```

Or use a package manager:

```shell
npm install -g @openai/codex
brew install --cask codex
```

Then run `codex` and choose **Sign in with ChatGPT**.

## Things to know

- The standalone installers download from releases.openai.com and fall back to GitHub Releases; set `CODEX_INSTALLER_USE_RELEASES_OPENAI_COM=false` to force GitHub Releases.
- Using an API key instead of a ChatGPT plan requires additional setup described in the docs.
- Licensed under Apache-2.0.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [openai/codex](https://github.com/openai/codex) · Rust · Apache-2.0
- Stars: 139,752 · Forks: 22,147 · Open issues: 30,654
- Last push: 2026-12-23
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/openai/codex
- Docs: https://developers.openai.com/codex
- IDE install: https://developers.openai.com/codex/ide
- Codex Web: https://chatgpt.com/codex

## Related

- Category: [[AI Coding Agents]]
- See also: [[OpenWiki]] (can generate repository wikis through Codex)
- See also: [[FreeLLMAPI]] (can serve Codex CLI through its `/v1/responses` endpoint)
