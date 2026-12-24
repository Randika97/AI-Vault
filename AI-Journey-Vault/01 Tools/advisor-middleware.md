---
type: tool
name: "advisor-middleware"
category: "Skills & Agent Frameworks"
category_id: "skills-prompts"
tool_type: "repo"
url: "https://github.com/emanueleielo/advisor-middleware"
repo: "emanueleielo/advisor-middleware"
status: "reviewed"
description: "Python DeepAgents middleware implementing Anthropic's Advisor Strategy: a cheap executor model consults a stronger advisor only on hard decisions."
tags:
  - "tool"
  - "category/skills-prompts"
  - "python"
  - "langchain"
  - "deepagents"
  - "middleware"
  - "claude"
  - "cost-optimization"
  - "agents"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# advisor-middleware

> [!summary] advisor-middleware is a Python drop-in middleware for LangChain DeepAgents that implements Anthropic's Advisor Strategy, letting a cheap executor model consult a stronger advisor model only on hard decisions.

## What it does
- It pairs a fast, cheap executor (for example Sonnet or Haiku) that runs the task end to end with a powerful advisor (for example Opus) that is consulted only when the executor is stuck on a critical decision.
- Native mode: when the executor is an Anthropic model, it injects Anthropic's server-side `advisor_20260301` tool, so there are no extra round-trips and no overhead on simple turns.
- Fallback mode: for any other provider (or with `prefer_native=False`), it exposes an `advisor` tool backed by a direct LLM call, so any executor and advisor combination works, such as GPT-4o advised by Claude Opus.
- Cost guardrails via `AdvisorConfig`: `max_uses_per_turn`, `max_uses_per_session` and `max_tokens`, plus `ContextCurationConfig` to limit how many messages, characters or tool results are forwarded to the advisor.
- Introspection API (`get_total_uses`, `get_total_advisor_tokens`, `get_events`, `clear_thread`) tracks consultations per LangGraph thread.
- Composes with the author's `compact-middleware` for context compaction; in the README benchmark, Haiku plus one Opus consultation passed 12 of 12 tests in 6 turns, versus 11 of 12 in 11 turns for Haiku alone.

## Best for
- Cutting agent cost by running a small model by default while keeping big-model judgement for cross-file reasoning and tricky fixes.
- Adding an advisor pattern to existing DeepAgents or LangGraph agents with a single import.
- Experimenting with cross-provider executor and advisor pairs.

## Quick start
```bash
pip install "advisor-middleware[anthropic]"   # native mode needs langchain-anthropic>=1.7
# or from source
pip install git+https://github.com/emanueleielo/advisor-middleware.git
```

```python
from deepagents import create_deep_agent
from advisor_middleware import AdvisorMiddleware

mw = AdvisorMiddleware(advisor_model="claude-opus-4-6")

agent = create_deep_agent(
    model="anthropic:claude-sonnet-4-6",
    system_prompt="You are a senior software engineer.",
    backend=backend,
    middleware=[mw],
)
```

## Things to know
- Requires Python 3.11 or later and is built for LangChain's DeepAgents. Outside an agent loop you must call `mw.set_messages(...)` before each executor step so the fallback tool has context.
- Native mode needs both an Anthropic executor and an Anthropic advisor; the API rejects pairs where the advisor is less capable than the executor (HTTP 400). Per-consultation token usage is not exposed in native mode.
- With thinking-enabled executors, per-turn and per-session caps become best-effort in native mode, because the tool set must stay identical for the rest of the conversation.
- The benchmark is a single run on one debugging task, so treat the numbers as illustrative.
- MIT licensed, by Emanuele Ielo (also author of CianaParrot and compact-middleware). Published on PyPI.
- Added from a direct link; no reel source was recorded.

## Repo facts
<!-- repo-facts:start -->
- Repo: [emanueleielo/advisor-middleware](https://github.com/emanueleielo/advisor-middleware) · Python · MIT
- Stars: 44 · Forks: 2 · Open issues: 0
- Homepage: https://pypi.org/project/advisor-middleware/
- Topics: advisor-strategy, ai-agents, anthropic, deepagents, langchain, langgraph, middleware, python
- Last push: 2026-12-09
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links
- GitHub: https://github.com/emanueleielo/advisor-middleware
- PyPI: https://pypi.org/project/advisor-middleware
- Background: https://claude.com/blog/the-advisor-strategy

## Related
- Category: [[Skills & Agent Frameworks]]
- See also: [[TokenEconomizer]] (another approach to cutting LLM agent cost)
- See also: [[Hermes Agent]] (agent framework where a similar executor and advisor split could apply)
