---
type: tool
name: "TokenEconomizer"
category: "Developer Tools & CLIs"
category_id: "dev-tools"
tool_type: "plugin"
url: "https://github.com/microsoft/TokenEconomizer"
repo: "microsoft/TokenEconomizer"
status: "reviewed"
description: "Microsoft Research plugin that cuts coding-agent costs by learning repo facts, pruning unused tools and breaking failure loops across sessions."
tags:
  - "tool"
  - "category/dev-tools"
  - "token-optimization"
  - "cost"
  - "claude-code"
  - "codex"
  - "copilot"
  - "plugin"
  - "research"
  - "python"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# TokenEconomizer

> [!summary] A Microsoft Research and UC Berkeley plugin that makes coding agents cheaper to run in repositories you use often, by learning from past sessions to cut repeated discovery, unused tools, and stuck loops.

## What it does
- Works as a "black-box" plugin: it does not change the agent's model or code, but learns from the sessions an agent has already run in a repository and applies that experience to later sessions.
- Micro-skills: learns repo-specific facts (for example "run tests with `python -m pytest`", a build step that must run first, or a required environment variable) from repeated failures and from a periodic model review of recent sessions. A fact is injected at session start once three sessions confirm it, and dropped if later sessions contradict it.
- Tool pruning: tools that go unused over many prompts and sessions are left out of later sessions through the agent's own settings, so their definitions stop costing tokens. `toolprune restore` brings them back.
- Failure-loop intervention (the loop guard): when a turn keeps hitting the same failures, a judge model checks whether it is stuck and, if confident, adds one short redirect note. It never stops a turn itself; it tells you how to stop it.
- Commands are the same on every agent: `status` (what it learned and what sessions cost), `microskills`, `toolprune`, `config`, and `feedback`. In Claude Code you type `/tokeneconomizer:status`; in Codex, `$tokeneconomizer:status`; in Pi, `/te status`.
- The paper reports 18.4 to 30.9 percent lower mean cost on SWE-Bench tasks across five agent and model combinations, cheaper in all 30 repository-by-combination cells, with Pass@1 up in four of five.

## Best for
- Cutting the token bill when you use Claude Code, Codex, Copilot CLI, or Pi on the same repositories every day.
- Stopping agents from rediscovering the same build and test commands each session.
- Trimming large MCP or tool lists that the agent never actually uses in a given repo.
- Catching agents that get stuck retrying the same failing approach.

## Quick start
You need a signed-in agent and Python 3.10 or newer on `PATH`. No separate API key is required.

Claude Code:

```bash
git clone https://github.com/microsoft/TokenEconomizer.git
claude plugin marketplace add "$PWD/TokenEconomizer"
claude plugin install tokeneconomizer@tokeneconomizer
```

Start `claude`, trust the folder, and run `/tokeneconomizer:status`. Once per machine (and after Claude Code updates), run `/tokeneconomizer:toolprune refresh-catalog`.

Codex:

```bash
git clone https://github.com/microsoft/TokenEconomizer.git
codex plugin marketplace add "$PWD/TokenEconomizer"
codex plugin add tokeneconomizer@tokeneconomizer
```

Pi:

```bash
pi install git:github.com/microsoft/TokenEconomizer
```

## Things to know
- Fully supported on Claude Code, Codex, GitHub Copilot CLI (and Copilot in VS Code), and Pi. Support for opencode, Cursor Agent, Grok Build, Hermes Agent, Antigravity CLI, Factory Droid, and DeepSeek Harness is experimental, and several of those lack tool pruning.
- Cursor Agent support is macOS and Linux only, because Cursor runs hooks through PowerShell on Windows and the launcher is a POSIX shell script.
- For Claude Code, Codex, Copilot CLI, and opencode the plugin runs from the cloned folder, so keep the clone where you made it.
- Its own model calls (the fact proposer and the loop-guard judge) run through your agent on your plan, and their cost is included in its reports. Everything it learns stays in `~/.tokeneconomizer`. It occasionally asks for feedback and sends nothing unless you choose Share.
- It pays off over repeated sessions in the same repository; the first sessions in a repo start with nothing learned.
- Research project with an arXiv paper (2610.22732). MIT license. Written in Python.
- Added from a direct link; no reel source was recorded.

## Repo facts
<!-- repo-facts:start -->
- Repo: [microsoft/TokenEconomizer](https://github.com/microsoft/TokenEconomizer) · Python · MIT
- Stars: 9,681 · Forks: 709 · Open issues: 49
- Topics: agentic-ai, agentic-coding, ai-coding, ai-coding-assistant, anthropic, artificial-intelligence, claude-code, codex, coding-agent, coding-agents, cost-optimization, cost-reduction, developer-tools, github-copilot, llm, open-source, openai, productivity, token-optimization
- Last push: 2026-12-18
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links
- GitHub: https://github.com/microsoft/TokenEconomizer
- Site: https://tokeneconomizer.github.io
- Paper: https://arxiv.org/abs/2610.22732

## Related
- Category: [[Developer Tools & CLIs]]
- See also: [[Caveman]] (another approach to cutting agent token usage)
- See also: [[claude-mem]] (also carries knowledge across agent sessions)
- See also: [[Superpowers]] (a plugin that shapes agent behavior across the same set of agents)
