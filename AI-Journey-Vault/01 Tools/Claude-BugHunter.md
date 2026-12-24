---
type: tool
name: "Claude-BugHunter"
category: "Skills & Agent Frameworks"
category_id: "skills-prompts"
tool_type: "skill"
url: "https://github.com/elementalsouls/Claude-BugHunter"
repo: "elementalsouls/Claude-BugHunter"
status: "reviewed"
description: "Claude Code skill bundle of 88 skills and 17 commands for authorized bug bounty and external red-team work, built from disclosed reports."
tags:
  - "tool"
  - "category/skills-prompts"
  - "security"
  - "bug-bounty"
  - "pentest"
  - "red-team"
  - "agent-skills"
  - "claude-code"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# Claude-BugHunter

> [!summary] Claude-BugHunter is a Claude Code skill bundle of 88 skills and 17 slash commands that turns the agent into a bug-bounty and external red-team assistant, built from 681 disclosed HackerOne report patterns.

## What it does
- Stacks four layers: methodology and mindset (`bb-methodology`, `redteam-mindset`), 59 `hunt-*` skills for web vulnerability classes (XSS, SQLi, SSRF, IDOR, SSTI, OAuth, JWT, and more), enterprise perimeter attack chains (M365/Entra, Okta, vCenter, SSL VPN appliances, SharePoint, cloud IAM), and reporting (`triage-validation`, `evidence-hygiene`, report writing).
- Skills load automatically by topic: you describe what you are testing in plain English and the matching skills activate, with no need to call them by name.
- Follows a non-linear workflow of recon, map and rank, hunt, validate, and report, with scope enforced in code and a "7-Question Gate" (including in-scope and accepted-impact checks) before anything is submitted.
- Ships 17 slash commands (`/hunt`, `/recon`, `/report`, and others), a `hunt` engagement-folder scaffolder, and a terminal `cbh` CLI that orchestrates recon, classification, triage, and reporting, including `cbh scope import` from HackerOne, Bugcrowd, Intigriti, and YesWeHack.
- Integrates with Burp Suite through the Burp MCP server and includes a HackerOne MCP for duplicate search and program scope.
- The skills use the standard `SKILL.md` format, so the installer can also copy them to OpenCode, Codex CLI, Hermes Agent, and Google AntiGravity (slash commands stay Claude Code only).

## Best for
- Bug-bounty hunters testing in-scope web apps and APIs who want structured hunting patterns and VRT-aware reports.
- Authorized external red-team and pentest engagements against internet-facing enterprise estate.
- Keeping findings, evidence, and submissions organized per engagement, with PII redaction in screenshots.

## Quick start
As a Claude Code plugin (recommended), from inside Claude Code:

```text
/plugin marketplace add elementalsouls/Claude-BugHunter
/plugin install claude-bughunter@elementalsouls
```

Or a copy install from a clone:

```bash
git clone https://github.com/elementalsouls/Claude-BugHunter.git
cd Claude-BugHunter
bash scripts/install.sh          # macOS / Linux
pwsh ./scripts/install.ps1       # Windows PowerShell
```

Optional standalone CLI:

```bash
pipx install claude-bughunter
```

## Things to know
- Use it only against assets you own or have written authorization to test (in-scope bug-bounty programs, signed pentest engagements, CTFs, your own infrastructure); the bundle explicitly excludes weaponizing exploits against unauthorized targets.
- Scope is the external attack surface only; internal Active Directory attacks, C2 frameworks, post-exploitation, EDR evasion, and binary exploitation are deliberately out of scope.
- Anthropic's runtime cyber safeguards can refuse or switch models on offensive requests even when authorized; the README points to Anthropic's Cyber Verification Program for legitimate security work.
- The HackerOne API credentials asked for during plugin install are optional.
- Dual-licensed: code under MIT, skill content and docs under CC BY 4.0 (credit required). Mostly Markdown skills with Python and shell helpers; the `cbh` CLI needs Python 3.9 or newer.
- Added from a direct link; no reel source was recorded.

## Repo facts
<!-- repo-facts:start -->
- Repo: [elementalsouls/Claude-BugHunter](https://github.com/elementalsouls/Claude-BugHunter) · Python · MIT
- Stars: 40,701 · Forks: 3,527 · Open issues: 27
- Homepage: https://elementalsouls.github.io/Claude-BugHunter/
- Topics: ai-security, anthropic, application-security, bug-bounty, bugbounty, bugcrowd, claude, claude-code, claude-skills, ethical-hacking, hackerone, offensive-security, pentesting, red-team, security-tools, web-security
- Last push: 2026-12-24
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links
- GitHub: https://github.com/elementalsouls/Claude-BugHunter
- Docs: https://github.com/elementalsouls/Claude-BugHunter/blob/main/USAGE.md
- Sister project: https://github.com/elementalsouls/Claude-OSINT

## Related
- Category: [[Skills & Agent Frameworks]]
- See also: [[Strix]] (autonomous AI agents for finding and validating vulnerabilities)
- See also: [[Cloudflare Security Audit Skill]] (another security-focused agent skill)
- See also: [[ARTEMIS]] (AI-driven offensive security research)
