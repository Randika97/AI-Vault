---
type: tool
name: "Marketing Skills"
category: "Skills & Agent Frameworks"
category_id: "skills-prompts"
tool_type: "skill"
url: "https://github.com/coreyhaines31/marketingskills"
repo: "coreyhaines31/marketingskills"
status: "reviewed"
description: "MIT-licensed library of 50+ Agent Skills for CRO, copywriting, SEO, analytics, ads, and growth work in Claude Code, Codex, and Cursor."
tags:
  - "tool"
  - "category/skills-prompts"
  - "agent-skills"
  - "marketing"
  - "seo"
  - "copywriting"
  - "cro"
  - "claude-code"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# Marketing Skills

> [!summary] Marketing Skills is a free, MIT-licensed library of more than 50 Agent Skills that let coding agents such as Claude Code, Codex, and Cursor do conversion optimization, copywriting, SEO, analytics, paid ads, and growth work.

## What it does
- Ships each marketing task as a markdown skill (`SKILL.md`) that the agent loads automatically when it recognizes the task, for example `cro`, `copywriting`, `seo-audit`, `ai-seo`, `emails`, `ads`, `analytics`, `pricing`, and `launch`.
- Uses a shared foundation skill, `product-marketing`, which writes a context file at `.agents/product-marketing.md` describing your product, audience, and positioning; every other skill reads it first.
- Covers seven areas: SEO and content, conversion optimization, content and copy, paid ads and measurement, growth and retention, sales and go-to-market, and strategy (for example `marketing-psychology` and `reverse-engineer-marketing`).
- Skills cross-reference each other, so `copywriting`, `cro`, and `ab-testing` hand work back and forth, and `customer-research` feeds into copy and competitor pages.
- Can be triggered by plain requests ("Help me optimize this landing page for conversions") or invoked directly as slash commands such as `/cro`, `/emails`, or `/seo-audit`.
- Supports per-client folders (`.agents/brands/<slug>/`) for agencies, plus a guided tool connection workflow (`tools/SETUP.md`) so the agent can read marketing accounts with scoped, read-only credentials.

## Best for
- Founders and technical marketers who want their coding agent to write landing page copy, email sequences, or ad creative with proven frameworks.
- Running SEO audits, schema markup fixes, programmatic SEO, and AI search (AEO/GEO) optimization from inside the repo of a marketing site.
- Planning launches, pricing changes, referral programs, and churn-prevention flows with a consistent product context.

## Quick start
Install with the `skills` CLI (recommended):

```bash
# Install all skills
npx skills add coreyhaines31/marketingskills --all

# Install only some skills
npx skills add coreyhaines31/marketingskills --skill cro copywriting

# When running from inside a Claude Code session, target Claude Code explicitly
npx skills add coreyhaines31/marketingskills -a claude-code
```

Or install as a Claude Code plugin (interactive CLI only):

```text
/plugin marketplace add coreyhaines31/marketingskills
/plugin install marketing-skills
```

Then ask your agent for a marketing task, for example "Write homepage copy for my SaaS", or run `/product-marketing` first to create the shared context file.

## Things to know
- The library is MIT-licensed and free; it is funded by "Verified Partners" (paid tool integrations such as ad, SEO-data, and webinar platforms) that are disclosed and listed alongside neutral options.
- Version 2.0 renamed 17 skills and merged `page-cro` and `form-cro` into `cro`; upgrading from v1.x leaves stale folders you must delete, and the context file moved from `.claude/` to `.agents/product-marketing.md`.
- When the `skills` CLI runs non-interactively inside an agent, it may install only to `.agents/skills/`, which Claude Code does not read, so pass `-a claude-code`.
- Also installable via `gh skill install`, the Codex plugin marketplace, SkillKit, git submodule, or per-skill ZIPs for Claude web and Perplexity Computer.
- Built by Corey Haines; the README links to his paid agency and courses.
- Added from a direct link; no reel source was recorded.

## Repo facts
<!-- repo-facts:start -->
- Repo: [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) · JavaScript · MIT
- Stars: 68,237 · Forks: 10,226 · Open issues: 87
- Homepage: https://marketing-skills.com
- Topics: agent-skills, ai-agents, ai-seo, claude, claude-code, claude-code-plugin, claude-skills, codex, content-marketing, conversion-rate-optimization, copywriting, cursor, email-marketing, generative-engine-optimization, growth-marketing, marketing, marketing-automation, saas-marketing, seo, skill-md
- Last push: 2026-12-22
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links
- GitHub: https://github.com/coreyhaines31/marketingskills
- Site: https://marketing-skills.com
- Agent Skills spec: https://agentskills.io

## Related
- Category: [[Skills & Agent Frameworks]]
- See also: [[OpenSEO]] (SEO tooling that pairs with the `seo-audit` and `ai-seo` skills)
- See also: [[Matt Pocock Skills]] (another installable Agent Skills library, focused on engineering)
