---
type: tool
name: "Effective Harnesses for Long-Running Agents"
category: "Skills & Agent Frameworks"
category_id: "skills-prompts"
tool_type: "article"
url: "https://www.anthropic.com/research/effective-harnesses-for-long-running-agents"
repo: ""
status: "reviewed"
description: "Anthropic article on initializer and coding agents, feature lists, progress files and git for multi-session agent work."
tags:
  - "tool"
  - "category/skills-prompts"
  - "anthropic"
  - "agent-harness"
  - "long-running-agents"
  - "context-engineering"
  - "claude-agent-sdk"
  - "article"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# Effective Harnesses for Long-Running Agents

> [!summary] An Anthropic engineering article (Nov 2025) explaining how an initializer agent plus an incremental coding agent, a JSON feature list, a progress file and git history let Claude make steady progress across many context windows.

## What it does
- Names the core problem: long-running agents work in separate sessions, each starting with no memory, and compaction alone does not stop them from failing on large tasks like "build a clone of claude.ai".
- Identifies two main failure modes: the agent tries to one-shot the whole app and runs out of context mid-feature, and later sessions see some progress and declare the project done too early.
- Proposes an initializer agent for the first session that writes an `init.sh` script, a `claude-progress.txt` log, a comprehensive feature list and an initial git commit; every later session uses a coding agent that works on one feature at a time.
- Recommends a JSON feature list (over 200 entries in their example), each with a description, test steps and a `passes: false` flag that agents may only flip, because models are less likely to wrongly rewrite JSON than Markdown.
- Asks each session to end in a "clean state": commit to git with descriptive messages and update the progress file, so the next session can recover or revert.
- Stresses end-to-end testing: prompting Claude to test like a human user with browser automation (Puppeteer MCP) caught bugs that unit tests and curl did not, though some issues like native alert modals stay hard to see.

## Best for
- Anyone building agent harnesses (for example on the Claude Agent SDK) that must run for hours or days across multiple context windows.
- Developers using coding agents on large greenfield projects who see them stall, half-finish features or claim success too early.
- Teams designing prompts and artifacts for multi-session or multi-agent workflows; the article notes the lessons may also apply to research or financial modeling tasks.

## Quick start
Apply the pattern the article describes:

1. First session (initializer prompt): expand the user's spec into `feature_list.json` with every end-to-end feature marked `"passes": false`, write `init.sh` that starts the dev server, create `claude-progress.txt`, and make an initial git commit.
2. Every later session (coding prompt) starts by getting its bearings:

```text
pwd
read claude-progress.txt
read feature_list.json
git log --oneline -20
run init.sh, then run a basic end-to-end test of core features
```

3. Fix anything broken first, then pick the highest-priority failing feature and work on only that one.
4. Verify the feature end to end (for web apps, with a browser automation tool) before setting `passes` to `true`; tell the agent it is unacceptable to remove or edit tests.
5. End the session with a descriptive git commit and a progress-file update.

Example feature entry from the article:

```json
{
  "category": "functional",
  "description": "New chat button creates a fresh conversation",
  "steps": ["Navigate to main interface", "Click the 'New Chat' button", "Verify a new conversation is created"],
  "passes": false
}
```

## Things to know
- The "two agents" share the same system prompt, tools and harness; only the initial user prompt differs.
- The demo targets full-stack web apps with Claude Opus 4.5; open questions remain about whether specialized agents (testing, QA, cleanup) would do better than one general coding agent.
- The article links an accompanying quickstart with code examples on the Claude Developer Platform.
- Written by Justin Young at Anthropic. Added from a direct link; no reel source was recorded.

## Links
- Article: https://www.anthropic.com/research/effective-harnesses-for-long-running-agents

## Related
- Category: [[Skills & Agent Frameworks]]
- See also: [[Loop Engineering]] (related ideas on structuring long agent loops)
- See also: [[Superpowers]] (skill set that also enforces planning, incremental work and verification)
- See also: [[claude-mem]] (another way to carry memory across agent sessions)
