---
type: tool
name: "Council"
category: "Skills & Agent Frameworks"
category_id: "skills-prompts"
tool_type: "skill"
url: "https://github.com/chaseai-yt/council"
repo: "chaseai-yt/council"
status: "reviewed"
description: "Agent skill that brings Codex, Claude or Gemini into your session for cross-model second opinions, builds and plan-review loops."
tags:
  - "tool"
  - "category/skills-prompts"
  - "agent-skills"
  - "claude-code"
  - "codex"
  - "gemini"
  - "code-review"
  - "multi-model"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# Council

> [!summary] An agent skill (formerly Claudex Loop) that brings a coding agent from a different model family, such as Codex, Claude or Gemini, into your current session for blind second opinions, debates, delegated builds, or a full plan, review, build and cold-check loop.

## What it does
- It works at four levels, and your agent picks the lowest one that fits: Ask (one guest, one blind round), Back and forth (more rounds up to a cap), Hand-off (the guest builds in its own folder and your agent checks everything before it lands) and Loop (recon, requirements, plan review, build and a cold inspection).
- It follows three rules: the outside view comes from a different model family, whoever built the code never grades it, and guests only advise while your host agent checks their claims and decides.
- In the Loop, a guest returns a structured review with a verdict (`APPROVED`, `REVISE` or `BLOCKED`) and findings. Results are logged to `PLAN.md` and `PLAN-REVIEW-LOG.md`, and approvals are tied to the plan's SHA-256 so any edit invalidates them.
- Guest permissions are enforced with each CLI's own switches. Read rounds cannot write, write rounds are confined to one folder, and connectors and MCP servers stay off by default.
- `/council live` opens a local web room where you can watch the host and guest debate, add notes, request a challenge or tie-break, and replay a finished session.
- It ships two Python runners: `ask.py` for free-form rounds and `runner.py` for plan-bound `review`, `build`, `inspect`, `check`, `seats` and `setup`.

## Best for
- Getting a blind second opinion on a plan, migration or bug from a different model family.
- Having Codex build a feature while Claude Code does the docs, with independent review before merging.
- Running a disciplined plan, review, build and inspect loop on bigger features.
- Users with only one subscription, since it can fall back to a fresh copy of the same tool (with the caveat that it shares blind spots).

## Quick start
Install Python 3.10+ and sign in to at least one of `claude`, `codex` or `agy` (Gemini through Antigravity).

Claude Code plugin:

```text
/plugin marketplace add chaseai-yt/council
/plugin install claudex-loop@claudex-loop
```

Manual install for Codex, Antigravity or Claude Code (Windows PowerShell, from a clone of the repo):

```powershell
New-Item -ItemType Directory -Force "$env:USERPROFILE\.agents\skills", "$env:USERPROFILE\.claude\skills" | Out-Null
Copy-Item -Recurse -Force skills\* "$env:USERPROFILE\.agents\skills\"
Copy-Item -Recurse -Force skills\* "$env:USERPROFILE\.claude\skills\"
```

Then open a new session and ask, for example: "get a second opinion from Codex on this migration plan" or "council this feature". Use `/council` in Claude Code or `$council` in Codex.

Optional checks:

```text
python skills/council/scripts/ask.py --check --host claude
python skills/council/scripts/runner.py seats --host claude
```

## Things to know
- MIT license, by Chase AI. It was previously named `grill-me-codex`, `crucible` and `claudex-loop`; old commands and GitHub redirects still work, and the plugin install keeps the `claudex-loop` name.
- Supported hosts are Claude Code, Codex and Antigravity. It needs no extra Python packages and uses your existing CLI accounts and quotas. The first reviewer selection sends a tiny connection test that can use model quota.
- Settings are saved in `~/.council/config.json`. The automatic guest order is Gemini, Codex, then Claude.
- Folder confinement differs by family: Codex is fully sandboxed, Claude is limited by its tool list, and Gemini builds go to a staging folder.
- Main language is Python. Legacy interview skills are credited to Matt Pocock, and the Codex-as-builder pattern is adapted from Peter Steinberger.
- Added from a direct link; no reel source was recorded.

## Repo facts
<!-- repo-facts:start -->
- Repo: [chaseai-yt/council](https://github.com/chaseai-yt/council) · Python · Other
- Stars: 4,004 · Forks: 472 · Open issues: 16
- Last push: 2026-12-16
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links
- GitHub: https://github.com/chaseai-yt/council
- Skill ZIP: https://github.com/chaseai-yt/council/releases/latest/download/council.zip

## Related
- Category: [[Skills & Agent Frameworks]]
- See also: [[Superpowers]] (another skill pack for structured planning and review workflows)
- See also: [[BMAD-METHOD]] (a multi-role, plan-first agent development method)
- See also: [[Spec Kit]] (spec-driven planning before agents build)
