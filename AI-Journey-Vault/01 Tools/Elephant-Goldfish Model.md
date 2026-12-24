---
type: tool
name: "Elephant-Goldfish Model"
category: "Skills & Agent Frameworks"
category_id: "skills-prompts"
tool_type: "plugin"
url: "https://github.com/google/elephant-goldfish-model"
repo: "google/elephant-goldfish-model"
status: "reviewed"
description: "Google's open-source agent plugin that drafts design specs with full context and reviews them with fresh context-free subagents."
tags:
  - "tool"
  - "category/skills-prompts"
  - "plugin"
  - "skills"
  - "design-docs"
  - "code-review"
  - "claude-code"
  - "codex"
  - "google"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# Elephant-Goldfish Model

> [!summary] Elephant-Goldfish Model (EGM) is Google's open-source plugin for AI coding assistants that drafts design specs with full project context and reviews them with fresh, context-free subagents.

## What it does
- The "Elephant" holds your project context and drafts the specification; "Goldfish" reviewers read only the document and its referenced source, without the earlier conversation, to expose unstated assumptions and blind spots; you make the trade-offs and approve.
- `/egm` starts or resumes the right workflow from your task and project context. Specialist skills cover Brainstorm (writes `concepts_brief.md`), Draft (writes `design_draft.md` section by section), Resolve, Bootstrap, Lite, Review and Review loop.
- `/egm-review <doc>` runs a staged review across five stages (design, clarity, fit with the code, implementation plan), writing each stage to a report file such as `zoom_out_report.md` and pausing for your decision.
- `/egm-drift-report <folder>` compares checked-in design docs with the current source code and writes a dated `YYYY-MM-DD_DRIFT_REPORT.md`.
- Works on single-file Markdown designs under `docs/designs/` by default, and can optionally work on OpenSpec Change bundles when `@fission-ai/openspec` is installed.
- Runs in Claude Code, Codex CLI and desktop, ChatGPT, Antigravity CLI and app, Claude Cowork and other hosts.

## Best for
- Writing and stress-testing software design documents before implementation.
- Reviewing an existing design doc, README or PR plan against the live code.
- Catching drift between documentation and code over time.
- Bootstrapping documentation for an existing codebase.

## Quick start
Claude Code:

```bash
claude plugin marketplace add google/elephant-goldfish-model
claude plugin install egm@egm
```

Codex CLI:

```bash
codex plugin marketplace add google/elephant-goldfish-model
codex plugin add egm@egm
```

Antigravity CLI:

```bash
agy plugin install https://github.com/google/elephant-goldfish-model
```

Start a new session, then try a review or a new design (use the `/egm:` prefix in Claude Code and Antigravity):

```text
/egm:egm-review docs/designs/webhooks.md
/egm:egm-brainstorm Add webhook delivery to this project.
/egm:egm-draft
```

## Things to know
- Goldfish reviews need a host session that can create fresh subagents; if it cannot, EGM stops the review.
- A review does not replace tests, code review or human judgment, as the README states plainly.
- Bootstrap and drift reporting apply to software codebases; for other documents, pick reviewers with `/egm-review-loop`.
- Apache 2.0 licensed. It is "not an officially supported Google product." Based on Dave Rensin's essay on elephants and goldfish in software engineering.
- Added from a direct link; no reel source was recorded.

## Repo facts
<!-- repo-facts:start -->
- Repo: [google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model) · Python · Apache-2.0
- Stars: 28,158 · Forks: 2,103 · Open issues: 150
- Homepage: https://egm.dev
- Topics: agent-skills, ai-agents, antigravity, claude-code, claude-code-plugin, claude-skills, codex, codex-plugin, coding-agents, context-engineering, developer-tools, gemini, llm, multi-agent, prompt-engineering, spec-driven-development
- Last push: 2026-12-22
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links
- GitHub: https://github.com/google/elephant-goldfish-model
- Site: https://egm.dev
- Docs: https://github.com/google/elephant-goldfish-model/blob/main/docs/getting_started.md

## Related
- Category: [[Skills & Agent Frameworks]]
- See also: [[Superpowers]] (another skills plugin with a brainstorm, plan and review workflow)
- See also: [[Karpathy Skills]] (skills that shape how coding agents think and plan)
