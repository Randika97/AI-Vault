---
type: tool
name: "Superpowers"
category: "Skills & Agent Frameworks"
category_id: "skills-prompts"
tool_type: "plugin"
url: "https://github.com/obra/superpowers"
repo: "obra/superpowers"
status: "reviewed"
description: "Skills-based development methodology for coding agents: brainstorm, plan, test-driven development, subagent execution and code review."
tags:
  - "tool"
  - "category/skills-prompts"
  - "agent-skills"
  - "claude-code"
  - "cursor"
  - "codex"
  - "tdd"
  - "workflow"
  - "plugin"
source_urls:
  - "https://github.com/topics/superpowers?o=desc&s=updated"
source_notes:
  - "[[GitHub topic- superpowers]]"
added: "2026-12-24"
---

# Superpowers

> [!summary] A complete software development methodology for coding agents, packaged as composable skills that make the agent brainstorm, plan, test first, and review its work before shipping.

## What it does
- Installs a library of skills plus a bootstrap instruction (`using-superpowers`) that makes the agent check for a relevant skill before every task. The skills trigger automatically, so you do not have to call them.
- Follows a fixed workflow: `brainstorming` draws out what you really want, `writing-plans` breaks the approved design into small tasks with exact file paths and checks, and `using-git-worktrees` sets up an isolated branch with a clean test baseline.
- Executes plans with `subagent-driven-development` (a fresh subagent per task with a review after each) or `executing-plans` (all tasks inline with one final review). Agents often work autonomously for a couple of hours without leaving the plan.
- Enforces true red/green test-driven development with `test-driven-development`, and deletes code that was written before its test.
- Includes debugging and review skills: `systematic-debugging` (a four-phase root-cause process), `verification-before-completion`, `requesting-code-review`, `receiving-code-review`, and `finishing-a-development-branch` (merge, PR, or keep).
- Has a `diagnosing-superpowers` skill. Ask "figure out what went wrong with superpowers in this session" and it reads the transcript and reports what happened with line-level evidence.

## Best for
- Turning a coding agent from "jump straight into code" into a disciplined spec, plan, test, and review process.
- Longer autonomous builds where the agent should follow a written plan and use subagents per task.
- Teams that want test-first development and evidence-based verification as default agent behavior.
- Writing your own skills with the `writing-skills` meta-skill.

## Quick start
Claude Code (official marketplace):

```text
/plugin install superpowers@claude-plugins-official
```

Cursor (in Agent chat):

```text
/add-plugin superpowers
```

Gemini CLI:

```bash
gemini extensions install https://github.com/obra/superpowers
```

Codex CLI: open `/plugins`, search for `superpowers`, and choose Install Plugin. Install separately for each agent you use; the README also covers Antigravity, Devin CLI, Factory Droid, GitHub Copilot CLI, Grok Build, Kimi Code, OpenCode, Pi, Qwen Code, Hermes Agent, and Muse.

To check it works, start a fresh session and send "Let's make a react todo list". A working install runs `brainstorming` before any code is written.

## Things to know
- Built by Jesse Vincent and Prime Radiant. MIT license. Commercial support is available for enterprise users.
- The brainstorming skill's optional visual companion loads a logo from Prime Radiant's site, which reports the Superpowers version as light telemetry. Turn it off with `SUPERPOWERS_DISABLE_TELEMETRY`; it also respects Claude Code's `DISABLE_TELEMETRY` and `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC`.
- The project generally does not accept new skill contributions, and skill changes must work across every supported agent.
- On Hermes Agent there is no post-compaction hook, so very long sessions can lose the bootstrap; start a fresh session if skills stop triggering.
- The skills themselves are Markdown files; the plugin wiring for each agent is a small amount of script code.
- Found through the GitHub topic page for "superpowers", which also lists related community repos worth browsing.

## Repo facts
<!-- repo-facts:start -->
- Repo: [obra/superpowers](https://github.com/obra/superpowers) · Shell · MIT
- Stars: 343,149 · Forks: 30,378 · Open issues: 254
- Topics: ai, brainstorming, coding, obra, sdlc, skills, subagent-driven-development, superpowers
- Last push: 2026-12-24
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links
- GitHub: https://github.com/obra/superpowers
- Topic page: https://github.com/topics/superpowers?o=desc&s=updated
- Announcement: https://blog.fsck.com/2025/10/09/superpowers/
- Claude plugin: https://claude.com/plugins/superpowers

## Related
- Category: [[Skills & Agent Frameworks]]
- See also: [[BMAD-METHOD]] (another structured methodology for agent-driven development)
- See also: [[Matt Pocock Skills]] (a different collection of coding-agent skills)
- See also: [[Skill Creator]] (for writing your own skills)
- See also: [[Addy Osmani Agent Skills]] (engineering-practice skills for agents)
