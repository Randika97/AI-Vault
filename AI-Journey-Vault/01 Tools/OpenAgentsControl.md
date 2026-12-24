---
type: tool
name: "OpenAgentsControl"
category: "AI Coding Agents"
category_id: "ai-coding-agents"
tool_type: "repo"
url: "https://github.com/darrenhinde/OpenAgentsControl"
repo: "darrenhinde/OpenAgentsControl"
status: "reviewed"
description: "OpenCode agent pack (also a Claude Code plugin) that learns your coding patterns and works plan, approve, then execute."
tags:
  - "tool"
  - "category/ai-coding-agents"
  - "ai-agents"
  - "plan-first"
  - "opencode"
  - "code-review"
  - "testing"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# OpenAgentsControl

> [!summary] Agent pack for OpenCode (also a Claude Code plugin) that teaches agents your project's coding patterns up front, then works plan → approve → execute so generated code matches your conventions.

## What it does

- Extends [OpenCode](https://opencode.ai) with a main `OpenAgent` plus specialist subagents (task manager, context scout, coder, test engineer, code reviewer, external scout).
- **Context system:** `/add-context` asks six questions (stack, an API example, a component example, naming, standards, security) and stores the answers as small context files the agents load before writing code.
- **Approval gates:** the agent always proposes a plan and waits for your approval before executing step by step with validation.
- **Token efficiency ("MVI"):** context files stay under ~200 lines and are lazy-loaded, so only relevant patterns enter the prompt.
- Agents are plain Markdown files you can edit; works with any model (Claude, GPT, Gemini, local) and any language.

## Best for

- Teams with established conventions who want AI code that ships without heavy refactoring.
- Committing shared coding standards to the repo so every developer's agent follows them.
- People who prefer human-in-the-loop control over fully autonomous agents.

## Quick start

Needs the OpenCode CLI (installer adds it if missing), Bash 3.2+ and Git.

```bash
curl -fsSL https://raw.githubusercontent.com/darrenhinde/OpenAgentsControl/main/install.sh | bash -s developer
opencode --agent OpenAgent
> "Create a user authentication system"
```

Claude Code (beta plugin):

```text
/plugin marketplace add darrenhinde/OpenAgentsControl
/plugin install oac
/oac:setup --core
```

## Things to know

- Current version targets **OpenCode v1**; the README warns that a large rewrite is coming that will replace much of it.
- Slower than autonomous tools by design: steps run sequentially and wait for approval.
- Update with `curl -fsSL https://raw.githubusercontent.com/darrenhinde/OpenAgentsControl/main/update.sh | bash`.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [darrenhinde/OpenAgentsControl](https://github.com/darrenhinde/OpenAgentsControl) · TypeScript · MIT
- Stars: 5,008 · Forks: 393 · Open issues: 69
- Topics: ai-agents, ai-agents-framework, ai-t, automation, code-generation, code-validation, developer-tools, opencode, prompt-engineering
- Last push: 2026-11-24
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/darrenhinde/OpenAgentsControl
- OpenCode: https://opencode.ai

## Related

- Category: [[AI Coding Agents]]
- See also: [[BMAD-METHOD]] (spec-driven agent workflow)
