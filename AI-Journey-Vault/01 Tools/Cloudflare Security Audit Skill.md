---
type: tool
name: "Cloudflare Security Audit Skill"
category: "Skills & Agent Frameworks"
category_id: "skills-prompts"
tool_type: "skill"
url: "https://github.com/cloudflare/security-audit-skill"
repo: "cloudflare/security-audit-skill"
status: "reviewed"
description: "Cloudflare's coding-agent skill for full codebase security audits, CI diff reviews and a six-phase audit with independently verified findings."
tags:
  - "tool"
  - "category/skills-prompts"
  - "security"
  - "audit"
  - "agent-skill"
  - "ci"
  - "cloudflare"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# Cloudflare Security Audit Skill

> [!summary] A coding-agent skill from Cloudflare that turns your agent into a security auditor, running full codebase audits, per-change diff reviews in CI, and a deeper six-phase audit with independently verified, machine-readable findings.

## What it does

- You ask your agent in plain language ("security audit this codebase", "security review of this branch against main", "write a threat model file for this repository") and it picks the matching workflow.
- Full audit (unit review): splits the repo into units of about 12 files, runs one read-only reviewer per unit in parallel, then a second independent check of each finding and later passes (cross-unit, lifecycle, dependency check via OSV, entry points, variants, history). Output is `FINAL-REPORT.md`, `final.json`, `findings.json`, SARIF and a `baseline.json`.
- Diff review: one read-only agent reviews a single change against the last audit's baseline and writes a merge request comment, SARIF or Code Quality reports, and a pipeline status, so it fits CI.
- Six-phase audit: a deeper mode with isolated hunters, critics and verifiers, sandboxed reproduction and a coverage ledger (120-150 agents, 6-9 hours).
- Before starting agents it runs `advise.cjs` to show the plan, number of agents, time and cost, and asks before sending package names to OSV or fetching dependency source.
- Reports rank findings by severity with attack path, impact, fix and the second-check verdict, plus "primitives", open questions for owners, and refuted items.

## Best for

- Auditing a repository for security defects with an existing coding agent such as Claude Code, Codex or OpenCode.
- Adding an automated security review of each pull request or merge request in CI.
- Running incremental nightly audits that re-review only changed units against a baseline.
- Drafting a first `THREAT-MODEL.md` for a repository that the owners then correct.

## Quick start

Clone the repo and copy (not symlink) the skill into your harness's skills directory, for example Claude Code uses `~/.claude/skills/` and Codex uses `~/.codex/skills/`:

```bash
git clone https://github.com/cloudflare/security-audit-skill.git ~/src/security-audit-skill
SKILLS=~/.config/opencode/skills   # the directory of your harness
mkdir -p "$SKILLS"
rm -rf "${SKILLS:?}/security-audit" && cp -rL ~/src/security-audit-skill/skills/security-audit "$SKILLS/security-audit"
ls "$SKILLS/security-audit/SKILL.md"
```

Start your agent outside the target repository, give it the path, and ask:

```
security audit this codebase
```

## Things to know

- Needs a coding agent with sub-agents (OpenCode, Claude Code, Codex, GitHub Copilot, or Pi / oh-my-pi), Node.js 18 or later, and git; the scripts have no other dependencies.
- Cloudflare strongly recommends running the agent in a disposable container or VM with the repo mounted read-only, because the skill reads untrusted code with an agent that can run commands. A container kit is in `containers/`.
- Cost and time: a medium repository full audit takes about 1-2.5 hours and $17-51 at effort `medium`; a small one 20-40 minutes.
- Findings come from reading code (no code runs in the default audit), so treat them as strong leads; the README says about half of medium and low findings were noise, and two runs find different defects.
- Codex reviewers cannot start inside the provided container kit yet; the README recommends OpenCode or Claude Code there.
- This skill seeded Cloudflare's vulnerability discovery harness described in the blog post "Build your own vulnerability harness".
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) · JavaScript · MIT
- Stars: 89,740 · Forks: 6,186 · Open issues: 48
- Last push: 2026-12-17
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/cloudflare/security-audit-skill
- Blog: https://blog.cloudflare.com/build-your-own-vulnerability-harness

## Related

- Category: [[Skills & Agent Frameworks]]
- See also: [[Codex]] (one of the supported harnesses)
