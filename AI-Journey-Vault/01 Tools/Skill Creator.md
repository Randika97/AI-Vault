---
type: tool
name: "Skill Creator"
category: "Skills & Agent Frameworks"
category_id: "skills-prompts"
tool_type: "skill"
url: "https://github.com/anthropics/skills/tree/main/skills/skill-creator"
repo: "anthropics/skills"
status: "reviewed"
description: "Official Anthropic meta-skill that drafts new skills, tests them with evals and benchmarks, and optimizes their trigger descriptions."
tags:
  - "tool"
  - "category/skills-prompts"
  - "agent-skills"
  - "claude-code"
  - "anthropic"
  - "evals"
  - "skill-authoring"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# Skill Creator

> [!summary] Skill Creator is Anthropic's official meta-skill that helps Claude draft new Agent Skills, test them with evals and benchmarks, review results with you, and optimize skill descriptions so they trigger reliably.

## What it does
- Walks through a loop: capture intent (what the skill should do, when it should trigger, output format), interview for edge cases, write a draft `SKILL.md`, run test prompts, review, rewrite, and repeat at larger scale.
- Can turn an existing conversation into a skill by extracting the tools used, step order and corrections you made.
- Teaches skill structure: `SKILL.md` plus optional `scripts/`, `references/` and `assets/`, using progressive disclosure (metadata always loaded, body under about 500 lines, resources loaded on demand).
- Runs evals with and without the skill, grades assertions, and aggregates a benchmark (pass rate, time, tokens, mean and standard deviation) with `python -m scripts.aggregate_benchmark`.
- Opens an HTML review viewer (`eval-viewer/generate_review.py`) with Outputs and Benchmark tabs so you can leave feedback; a `--static` mode writes a standalone HTML file for headless setups.
- Optimizes the skill's `description` with `python -m scripts.run_loop`, which uses a 60/40 train and held-out split, repeats each query three times, and picks the best description by test score; `python -m scripts.package_skill` packages the result as a `.skill` file.

## Best for
- Building a new custom skill from scratch with a structured interview and test cases.
- Improving an existing skill that does not trigger when it should, or produces inconsistent output.
- Measuring whether a skill actually helps compared with running without it.

## Quick start
Install Anthropic's example skills plugin in Claude Code (Skill Creator is part of it):

```text
/plugin marketplace add anthropics/skills
/plugin install example-skills@anthropic-agent-skills
```

Then ask Claude something like "Help me create a skill for X" or "Turn this workflow into a skill". For description optimization, the skill runs (from its own directory):

```bash
python -m scripts.run_loop --eval-set <path-to-trigger-eval.json> --skill-path <path-to-skill> --model <model-id> --max-iterations 5 --verbose
```

## Things to know
- This is one skill inside the [[Anthropic Skills]] repo (anthropics/skills), at `skills/skill-creator`; it is licensed Apache 2.0.
- Description optimization needs the `claude` CLI (`claude -p`), so it works in Claude Code and Cowork but not in Claude.ai; Claude.ai also lacks subagents, so tests run one at a time there.
- The eval scripts need Python; the browser viewer needs a display (otherwise use `--static`).
- Added from a direct link; no reel source was recorded.

## Repo facts
<!-- repo-facts:start -->
- Repo: [anthropics/skills](https://github.com/anthropics/skills) · Python · No license listed
- Stars: 211,574 · Forks: 24,682 · Open issues: 1,673
- Topics: agent-skills
- Last push: 2026-12-22
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links
- GitHub: https://github.com/anthropics/skills/tree/main/skills/skill-creator
- Docs: https://raw.githubusercontent.com/anthropics/skills/main/skills/skill-creator/SKILL.md

## Related
- Category: [[Skills & Agent Frameworks]]
- See also: [[Anthropic Skills]] (the parent repo)
- See also: [[Superpowers]] (another skill library with its own skill-writing workflow)
- See also: [[Matt Pocock Skills]] (example personal skill collection to learn from)
