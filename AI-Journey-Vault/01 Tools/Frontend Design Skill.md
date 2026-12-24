---
type: tool
name: "Frontend Design Skill"
category: "Design & Frontend"
category_id: "design-frontend"
tool_type: "skill"
url: "https://github.com/anthropics/skills/tree/main/skills/frontend-design"
repo: "anthropics/skills"
status: "reviewed"
description: "Official Anthropic skill that steers Claude toward distinctive, intentional UI design and away from generic AI-looking pages."
tags:
  - "tool"
  - "category/design-frontend"
  - "agent-skills"
  - "frontend"
  - "ui-design"
  - "typography"
  - "anthropic"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# Frontend Design Skill

> [!summary] Frontend Design is Anthropic's official Agent Skill that steers Claude toward distinctive, intentional UI design and away from templated, generic-looking AI output when building or reshaping interfaces.

## What it does
- Frames Claude as the design lead at a studio known for distinct visual identities, and asks it to ground every design in the real subject, audience and primary job of the product (proposing them if the brief is vague).
- Works in two passes: first a compact design plan (4 to 6 named hex colors, typefaces and roles, a layout concept with ASCII wireframes, and guiding principles), then a review of that plan against the brief to replace anything that reads as a default before writing code.
- Lists the common tells of AI-generated pages to avoid unless the brief asks for them: cream background with terracotta accent, near-black with one acid accent, broadsheet hairline layouts, the identical rounded SaaS card kit, all-caps eyebrow labels, middle-dot meta strings, and arrow-suffixed buttons.
- Gives concrete typography rules (one or two clearly distinct families, a real type scale, line length under about 80 characters) and limits motion to one orchestrated moment plus motion that responds to user actions.
- Sets a quality floor: responsive to mobile, visible keyboard focus, reduced motion respected, accessible color, and self-critique with screenshots where possible.
- Includes UX writing guidance: plain user-facing names, active-voice CTAs that keep the same verb through a flow, and errors that explain how to fix the problem.

## Best for
- Landing pages, marketing sites and dashboards where you want a design that does not look AI-generated.
- Redesigning an existing UI with a clearer visual point of view.
- Giving an agent a repeatable design process (plan, review, build, critique) instead of jumping straight to code.

## Quick start
In Claude Code, install Anthropic's example skills plugin:

```text
/plugin marketplace add anthropics/skills
/plugin install example-skills@anthropic-agent-skills
```

Then ask for UI work, for example "Build a landing page for a local pottery studio", and the skill loads automatically. It is also available on paid Claude.ai plans.

## Things to know
- This is one skill inside the [[Anthropic Skills]] repo (anthropics/skills), at `skills/frontend-design`; it is licensed Apache 2.0.
- It is pure guidance (a single `SKILL.md`), with no scripts or dependencies; the brief's explicit visual direction always overrides its defaults.
- AgenticSkills.io lists it as one of its most popular design skills.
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
- GitHub: https://github.com/anthropics/skills/tree/main/skills/frontend-design
- Docs: https://raw.githubusercontent.com/anthropics/skills/main/skills/frontend-design/SKILL.md

## Related
- Category: [[Design & Frontend]]
- See also: [[Anthropic Skills]] (the parent repo)
- See also: [[Taste Skill]] (another skill for less generic web design)
- See also: [[UI UX Pro Max]] (design intelligence skill with style and palette databases)
- See also: [[Frontend Slides]] (design-focused skill for HTML slide decks)
