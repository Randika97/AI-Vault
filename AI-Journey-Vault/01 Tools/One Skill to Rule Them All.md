---
type: tool
name: "One Skill to Rule Them All"
category: "Skills & Agent Frameworks"
category_id: "skills-prompts"
tool_type: "skill"
url: "https://github.com/rebelytics/one-skill-to-rule-them-all"
repo: "rebelytics/one-skill-to-rule-them-all"
status: "reviewed"
description: "Home of task-observer, a self-improving meta-skill that logs observations from your agent sessions and turns them into reviewed skill improvements."
tags:
  - "tool"
  - "category/skills-prompts"
  - "claude-code"
  - "agent-skills"
  - "meta-skill"
  - "self-improving"
  - "skill-maintenance"
source_urls:
  - "https://github.com/iamneilroberts/claude-skills/tree/main/skills/task-observer"
source_notes:
  - "[[claude-skills- task-observer copy]]"
added: "2026-12-24"
---

# One Skill to Rule Them All

> [!summary] One Skill to Rule Them All is the home repo of task-observer, a self-improving meta-skill by Eoghan Henn that watches your agent sessions, logs observations about your skills, and turns them into reviewed skill improvements and new skill candidates.

## What it does
- Runs alongside your normal work and watches for three signals: corrections you make to the AI's output, repeated manual work that no skill covers yet, and its own blind spots (it observes itself too).
- Writes a structured observation log, with one small file per observation in `skill-observations/observation-log/`, and keeps a separate log of cross-cutting principles that every new or updated skill is checked against.
- Never edits your installed skills directly: an interactive review asks you to approve each change, and a scheduled review only writes staged copies to `skill-updates/`, so nothing goes live until you install the updated bundle.
- Ships as a small bundle: an always-loaded `SKILL.md` (about 600 lines, roughly 10,000 tokens per session), a `references/` folder loaded on demand, and twelve helper scripts in `scripts/`.
- Has two modes: a full filesystem mode in Claude Cowork, Dispatch and Claude Code, and a "handoff doc" mode in Claude.ai web, desktop chat and mobile, where it produces an end-of-session document you use to update skills later.
- Includes an `evals/` set that runs the skill headlessly with `claude -p` against fixture workspaces, so you can compare a new version's behaviour against `main` before upgrading.

## Best for
- People who already maintain many agent skills and want a systematic way to keep improving them instead of auditing each one by hand.
- Spotting repeated workflows in your own work that should become new skills.
- Teams that want a human review step between "the agent noticed something" and "a skill changed".

## Quick start
Install with Vercel's skills CLI (needs Node.js; add `-g` for all projects):

```bash
npx skills@1.8.1 add rebelytics/one-skill-to-rule-them-all --skill task-observer
```

Or install it as a Claude Code plugin:

```text
/plugin marketplace add rebelytics/one-skill-to-rule-them-all
/plugin install task-observer@one-skill-to-rule-them-all
/reload-plugins
```

Then activate it: in Claude Code, add the session-start hook from `references/environments.md`, and paste the activation block from the same file into your `CLAUDE.md`. Start a new session with ordinary work and check that `skill-observations/observation-log/` appears. In the Claude apps, upload the `.skill` bundle from the latest release under Settings, then Customize.

## Things to know
- Installing alone is not enough. The README stresses that description matching under-triggers, so you need the session-start hook and the activation block, and you should verify activation in a fresh session.
- It is designed and tested for Claude (Cowork, Dispatch, Claude Code, Claude.ai). Users report it working in Cursor, Hermes and OpenClaw, and community ports exist for Codex and OpenCode, but the content assumes Claude's skill architecture.
- The author says the formal log and review cycle pay off most with a large, growing skill library; with only a handful of skills, built-in memory features may be enough.
- No network access in normal operation; it reads and writes local files only. Keep the observation folder writable only by you, because it is input to an agent that can run commands.
- Licensed under CC BY 4.0 (credit Eoghan Henn / rebelytics.com). Actively maintained, with over 100 contributors and 440+ closed issues and pull requests according to the README.
- The same skill is copied unmodified into [iamneilroberts/claude-skills](https://github.com/iamneilroberts/claude-skills/tree/main/skills/task-observer), as an older single-file snapshot taken on 2026-04-28. That link is recorded as a source on this note.
- Added from a direct link; no reel source was recorded.

## Repo facts
<!-- repo-facts:start -->
- Repo: [rebelytics/one-skill-to-rule-them-all](https://github.com/rebelytics/one-skill-to-rule-them-all) · Markdown · CC-BY-4.0
- Stars: 4,261 · Forks: 442 · Open issues: 39
- Homepage: https://www.rebelytics.com/task-observer/
- Topics: agent-skills, ai-skills, augmented-expertise, awesome-skills, claude, claude-code, claude-code-skill, claude-code-skills, claude-cowork, claude-skills, meta-skill, rebelytics, skill-automation, skill-builder, skill-creation, skill-improvement, skill-management, skills
- Last push: 2026-12-23
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links
- GitHub: https://github.com/rebelytics/one-skill-to-rule-them-all
- User guide: https://github.com/rebelytics/one-skill-to-rule-them-all/blob/main/USER-GUIDE.md
- Methodology: https://www.rebelytics.com/augmented-expertise/

## Related
- Category: [[Skills & Agent Frameworks]]
- See also: [[Skill Creator]] (task-observer feeds observations to skill-creator for larger rebuilds)
- See also: [[claude-mem]] (another approach to carrying lessons across sessions, via memory instead of skill edits)
