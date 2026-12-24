---
type: tool
name: "Headroom"
category: "Developer Tools & CLIs"
category_id: "dev-tools"
tool_type: "repo"
url: "https://github.com/headroomlabs-ai/headroom"
repo: "headroomlabs-ai/headroom"
status: "reviewed"
description: "Local context compression library, proxy, and MCP server that shrinks tool outputs, logs, and history before they reach the LLM."
tags:
  - "tool"
  - "category/dev-tools"
  - "token-optimization"
  - "context-compression"
  - "proxy"
  - "mcp"
  - "llm"
  - "python"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# Headroom

> [!summary] Headroom is a local context compression layer for AI agents that shrinks tool outputs, logs, RAG chunks, files, and chat history before they reach the LLM, cutting input tokens while keeping the answers the same.

## What it does
- Works in four modes: an inline library (`compress(messages)` in Python or TypeScript), a drop-in proxy (`headroom proxy --port 8787`), a one-command agent wrapper (`headroom wrap claude`, also `codex`, `copilot`, `aider`, `opencode`, `cline`, `goose`, and more), and an MCP server with `headroom_compress`, `headroom_retrieve`, and `headroom_stats` tools.
- Routes each piece of content to a specialized compressor: SmartCrusher for JSON, an AST-aware CodeCompressor for source code, and its own Kompress-v2-base Hugging Face model for prose, with a CacheAligner that keeps provider prompt-cache prefixes stable.
- Compression is reversible (CCR): originals are cached locally and the model can call `headroom_retrieve` to get the full text when it needs it.
- Reports 21 to 57 percent fewer input tokens on four agent benchmark scenarios and over 90 percent on repetitive JSON arrays and log lines, at well under a millisecond per call; prose compresses very little.
- Optionally trims output tokens too (verbosity steering via `HEADROOM_OUTPUT_SHAPER=1`), and `headroom learn` mines failed sessions to write corrections into `CLAUDE.local.md`, `AGENTS.md`, or `GEMINI.md`.
- Includes cross-agent memory shared across Claude, Codex, Gemini, and Grok, plus `headroom doctor`, `headroom perf`, and a live savings `headroom dashboard`.

## Best for
- Cutting token costs on coding agents that read large tool outputs, logs, or search results, without changing any code.
- Apps that forward tool results, database rows, or long chat history to a model and want an in-process `compress()` step.
- Teams running several agents that want one shared memory store and measurable savings.

## Quick start
For coding agents:

```bash
uv tool install --python 3.13 "headroom-ai[all]"
headroom wrap claude
```

For your own Python app:

```bash
pip install headroom-ai
```

```python
from headroom import compress

result = compress(messages, model="gpt-4o")  # OpenAI or Anthropic message dicts
client.chat.completions.create(model="gpt-4o", messages=result.messages)
```

Check it is working:

```bash
headroom doctor
headroom dashboard   # live savings, proxy must be running
```

## Things to know
- Requires Python 3.11 or newer; the `headroom` CLI ships only in the PyPI package, while the npm `headroom-ai` package is a TypeScript SDK that talks to the proxy.
- The codebase is mostly Python with a Rust core (built with maturin); prebuilt wheels exist for Windows, Linux, and macOS, and ONNX features need AVX2 on x86.
- An anonymous telemetry beacon is on by default (no prompts or code are sent); disable it with `HEADROOM_TELEMETRY=off` or `HEADROOM_OFFLINE=1`.
- Cursor and ZCode need manual setup (the proxy prints base URLs to paste); third-party OpenAI-compatible providers need `--openai-api-url`.
- Apache 2.0 licensed; a paid Headroom Enterprise tier is offered for teams.
- Added from a direct link; no reel source was recorded.

## Repo facts
<!-- repo-facts:start -->
- Repo: [headroomlabs-ai/headroom](https://github.com/headroomlabs-ai/headroom) · Python · Apache-2.0
- Stars: 82,538 · Forks: 6,557 · Open issues: 426
- Homepage: https://docs.headroomlabs.ai/docs
- Topics: agent, ai, anthropic, claude-code, compression, context-engineering, context-window, cursor, fastapi, langchain, llm, mcp, openai, prompt-engineering, proxy, python, rag, token-optimization, tokens, typescript
- Last push: 2026-12-24
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links
- GitHub: https://github.com/headroomlabs-ai/headroom
- Site: https://headroomlabs.ai
- Docs: https://docs.headroomlabs.ai/docs

## Related
- Category: [[Developer Tools & CLIs]]
- See also: [[TokenEconomizer]] (another approach to reducing agent token usage)
- See also: [[Caveman]] (the README names Caveman as compatible; it trims model output while Headroom compresses input)
