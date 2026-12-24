---
type: tool
name: "Allium"
category: "Skills & Agent Frameworks"
category_id: "skills-prompts"
tool_type: "skill"
url: "https://github.com/juxt/allium"
repo: "juxt/allium"
status: "reviewed"
description: "Behavioural specification language plus agent skills that keep a .allium spec alongside code, catch design gaps, and generate tests."
tags:
  - "tool"
  - "category/skills-prompts"
  - "specification"
  - "agent-skills"
  - "claude-code"
  - "testing"
  - "spec-driven"
  - "cli"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# Allium

> [!summary] Allium is a behavioural specification language and set of agent skills from JUXT that has the LLM maintain a `.allium` spec next to your code, check it for contradictions and gaps, and generate tests from it.

## What it does

- A `.allium` file describes entities and rules; each rule has a `when` (trigger), `requires` (preconditions), and `ensures` (outcomes), describing behaviour rather than implementation.
- `/elicit` builds a spec through conversation, `/distill` extracts one from existing code, `/tend` edits it, `/weed` finds and fixes divergence between spec and code, and `/propagate` generates tests from the spec.
- `/allium` is the entry point: give it a goal and it drives the gather-context, act, verify loop until spec, tests, and code agree.
- The optional Allium CLI (`allium check`) validates specs structurally, traces data flow, and checks that entity lifecycles can reach terminal states; a post-edit hook feeds results back to the agent.
- The `allium-lsp` language server adds go-to-definition, hover, and inline errors for `.allium` files.
- Specs persist across sessions, so constraints from earlier work (for example audit or approval rules) are surfaced when new features touch them.

## Best for

- Spec-first development of new features with an AI coding agent.
- Recovering intended behaviour and hidden edge cases from an existing codebase.
- Keeping long-running agent work consistent across many sessions.
- Generating behaviour-level tests that check code against agreed rules.

## Quick start

Claude Code, via the JUXT plugin marketplace:

```
/plugin marketplace add juxt/claude-plugins
/plugin install allium
```

Cursor, Windsurf, Aider, Continue, and other skills-compatible tools:

```
npx skills add juxt/allium
```

Optionally install the CLI for formal checks (`brew trust juxt/allium && brew tap juxt/allium && brew install allium`, or `cargo install allium-cli`), then type `/allium` in your agent.

## Things to know

- MIT licensed, copyright JUXT Ltd.
- Allium has no compiler or runtime; it is purely descriptive, and the LLM acts as the bridge from spec to code.
- Claude Code is the reference harness and gets every layer (skills, subagents, auto-verify, LSP); other editors get the skills with git-hook or recipe-based verification.
- Autocomplete-only assistants are not supported because there is no agent to run the skills.
- The skills work without the CLI but fall back to the language reference instead of formal checks; `allium-lsp` must be installed separately from the allium-tools repo.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [juxt/allium](https://github.com/juxt/allium) · JavaScript · MIT
- Stars: 556 · Forks: 33 · Open issues: 33
- Homepage: https://allium-lang.org
- Topics: ai-agent-tools, behaviour-driven-development, formal-methods, spec-driven-development
- Last push: 2026-12-21
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/juxt/allium
- Site: https://allium-lang.org
- CLI and LSP: https://github.com/juxt/allium-tools

## Related

- Category: [[Skills & Agent Frameworks]]
- See also: [[Matt Pocock Skills]] (also focuses on pinning down intent before coding)
- See also: [[BMAD-METHOD]] (another structured, spec-driven agent workflow)
