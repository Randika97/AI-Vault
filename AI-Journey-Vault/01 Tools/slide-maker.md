---
type: tool
name: "slide-maker"
category: "AI Apps & Media"
category_id: "ai-apps-media"
tool_type: "skill"
url: "https://github.com/addsumtech/slides_maker"
repo: "addsumtech/slides_maker"
status: "reviewed"
description: "Agent skill for Codex and Claude Code that turns papers, repos, and docs into natively editable PPTX decks with notes and critic review."
tags:
  - "tool"
  - "category/ai-apps-media"
  - "presentations"
  - "pptx"
  - "agent-skill"
  - "claude-code"
  - "codex"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# slide-maker

> [!summary] slide-maker is an open-source agent skill for Codex, Claude Code, and similar assistants that turns papers, repositories, documents, or a topic into natively editable PowerPoint decks with speaker notes and an independent review pass.

## What it does

- You give it source material (papers, repos, Word, Excel, CSV, images, audio, video, or just a topic) and it plans the content, designs the slides, and builds a `.pptx` plus the Python script that generated it.
- Output uses real text boxes, native shapes, and native charts you can edit in PowerPoint, with editable equations where possible, per-slide speaker notes, and optional click-build animations; it also produces a PDF and browser preview.
- It ships 30 visual templates (each with two palettes and seven page types) or can follow a reference PPTX or brand guidelines for fonts, colours, and layouts.
- Work is split across agent roles: a content planner proposes competing story arcs, an art director writes the design plan, deterministic gates check overflow, overlaps, fonts, contrast and number sourcing, and independent critics review before delivery (`review:` fast, standard, thorough, or none).
- It keeps a local memory (`memory.py recall`, `memory.py forget`) of your preferences and taught rules, plus version history to compare and restore decks or slides.
- Supports 16:9, 4:3, 1:1, 3:4 rednote cards, 9:16 portrait, and A4 canvases.

## Best for

- Turning a research paper into a lab-meeting or conference talk.
- Introducing a codebase's architecture to new teammates as a deck.
- Producing lessons, pitches, quarterly reviews, or social carousels that stay editable afterwards.

## Quick start

Install the skill into your assistant (choose the assistant and scope when prompted):

```bash
npx skills add addsumtech/slides_maker
```

Then ask your assistant, for example:

```text
Use slide-maker to turn paper.pdf into an English lab-meeting presentation.
Audience: my advisor and labmates. A 12-minute live talk, about 15 slides.
Keep it visual and concise. Show me the outline and design directions first.
```

In Claude Code you can also install it as a plugin with `/plugin marketplace add addsumtech/slides_maker` then `/plugin install slide-maker@slides-maker`, and invoke it with `/slide-maker`.

## Things to know

- It needs Node.js 22.20+ for `npx skills`, Python 3.9+, LibreOffice for page previews, and librsvg, cairosvg, or a Chrome-family browser for SVG icons; the first run checks and helps install missing dependencies.
- Windows has less test coverage; run `scripts/check_env.py` from the installed skill folder to diagnose problems.
- The skill is free (MIT license), but it uses your AI subscription or API credits; slide count, review tier, and image generation affect cost and time.
- Image generation is optional and uses your assistant's image tool or an OpenAI API key.
- The README includes a sponsored section for a third-party API reseller; that is unrelated to the skill itself.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [addsumtech/slides_maker](https://github.com/addsumtech/slides_maker) · Python · MIT
- Stars: 756 · Forks: 76 · Open issues: 0
- Homepage: https://slides.addsumtech.com/
- Topics: agent, ai-agent, claude, claude-code, codex, powerpoint, ppt, pptx, presentation, presentation-generator, python, skill, slides
- Last push: 2026-12-23
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/addsumtech/slides_maker
- Site and template library: https://slides.addsumtech.com/?lang=en
- Tencent SkillHub: https://skillhub.cloud.tencent.com/skills/slides-maker

## Related

- Category: [[AI Apps & Media]]
- See also: [[Open Slide]] (another AI presentation tool in the vault)
- See also: [[Awesome Claude Skills]] (directory of other Claude/agent skills)
