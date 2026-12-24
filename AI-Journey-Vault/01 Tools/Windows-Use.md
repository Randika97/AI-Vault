---
type: tool
name: "Windows-Use"
category: "Automation & Workflows"
category_id: "automation"
tool_type: "repo"
url: "https://github.com/Jeomon/Windows-Use"
repo: "Jeomon/Windows-Use"
status: "reviewed"
description: "Python AI agent that controls Windows at the GUI level via the UI Automation accessibility tree, driven by any LLM."
tags:
  - "tool"
  - "category/automation"
  - "computer-use"
  - "windows"
  - "agent"
  - "automation"
  - "python"
  - "llm"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# Windows-Use

> [!summary] Windows-Use is a Python AI agent that controls Windows at the GUI level, reading the screen through the Windows UI Automation (accessibility) API and letting any LLM decide what to click, type, scroll or run.

## What it does
- Takes a plain-English task and works through it step by step, using the Windows accessibility tree instead of a computer-vision model (screenshots and annotated screenshots are optional via `use_vision` and `use_annotation`).
- Ships core tools for clicking, typing, scrolling, dragging, keyboard shortcuts, launching and resizing app windows, running PowerShell commands, scraping web pages through the browser accessibility tree, and managing Windows virtual desktops.
- Experimental tools (enabled with `experimental=True`) add file read/write, a markdown-based memory that persists across steps, multi-select and multi-field form editing.
- Works with many LLM providers through small wrapper classes: Anthropic, OpenAI, Google, Groq, Ollama, Mistral, Cerebras, DeepSeek, Azure OpenAI, OpenRouter, LiteLLM, NVIDIA, vLLM and others.
- Includes an interactive `windows-use` CLI with in-session commands such as `\llm` (switch model), `\key`, `\speech` and `\voice`, plus voice input and spoken output through several STT/TTS providers.
- Exposes an event system (`THOUGHT`, `TOOL_CALL`, `TOOL_RESULT`, `DONE`, `ERROR`) so you can log or react to every step, and supports async use through `agent.ainvoke`.

## Best for
- Automating repetitive desktop tasks on Windows that have no API, such as filling forms in legacy apps or arranging windows.
- Experimenting with computer-use agents on Windows using cheap or local models, since it does not require a vision model.
- Building your own Windows automation scripts in Python with an LLM in the loop and hooks for logging each action.

## Quick start
Requires Python 3.10+ on Windows 7, 8, 10 or 11.

```bash
pip install windows-use
# or
uv add windows-use
```

Run a task from Python (Anthropic example from the README):

```python
from windows_use.providers.anthropic import ChatAnthropic
from windows_use import Agent, Browser

llm = ChatAnthropic(model="claude-sonnet-4-5")
agent = Agent(llm=llm, browser=Browser.EDGE)
agent.invoke(task="Open Notepad and write a short poem about Windows")
```

Or start the interactive CLI:

```bash
windows-use
```

## Things to know
- The agent can modify files and system settings and make irreversible changes; the project provides no sandbox, and the README strongly recommends running it inside a virtual machine or Windows Sandbox.
- It sends anonymized telemetry by default; set `ANONYMIZED_TELEMETRY=false` to turn it off.
- The README recommends Claude Haiku, Sonnet or Opus 4-series models for the best results. Default `max_steps` is 25 in code and 200 in the CLI.
- Virtual desktop management needs Windows 10 build 17763 or newer, or Windows 11.
- MIT licensed and written mainly in Python; the README also references the `CursorTouch/Windows-Use` organization path for the same project.
- Added from a direct link; no reel source was recorded.

## Repo facts
<!-- repo-facts:start -->
- Repo: [Jeomon/Windows-Use](https://github.com/Jeomon/Windows-Use) · Python · MIT
- Stars: 763 · Forks: 101 · Open issues: 12
- Last push: 2026-11-24
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links
- GitHub: https://github.com/Jeomon/Windows-Use
- PyPI: https://pypi.org/project/windows-use/
- Discord: https://discord.com/invite/Aue9Yj2VzS

## Related
- Category: [[Automation & Workflows]]
- See also: [[agent-browser]] (browser automation counterpart for agents, while Windows-Use drives the whole desktop)
- See also: [[Playwright]] (scripted browser automation when you do not need an LLM deciding each step)
