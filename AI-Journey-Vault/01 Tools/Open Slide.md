---
type: tool
name: "Open Slide"
category: "AI Apps & Media"
category_id: "ai-apps-media"
tool_type: "repo"
url: "https://github.com/open-slide/open-slide"
repo: "open-slide/open-slide"
status: "reviewed"
description: "Slide framework for coding agents: describe a deck and Claude Code or Codex writes each slide as React, with editing and export."
tags:
  - "tool"
  - "category/ai-apps-media"
  - "slides"
  - "presentations"
  - "ai-agents"
  - "framework"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# Open Slide

> [!summary] Slide framework built for coding agents: describe a deck and Claude Code or Codex writes each slide as a React component on a 1920×1080 canvas, with live editing, comments, present mode and export.

## What it does

- Every slide is a React component; open-slide handles the canvas, scaling, navigation, hot reload, editing and presenting.
- **Agent panel** (press `A`): drive your existing Claude Code or Codex login from the browser — draft a new deck page by page, or say "make this bigger" about the selected element.
- **Comment mode** (press `C`): pin notes on elements; they're saved as `@slide-comment` markers and the agent applies them in one pass.
- Visual editor (drag, resize, guides, inline text), themes, transitions, step reveals, shared-element morphs, brand-logo search and Google Fonts.
- Present mode with presenter view (next slide, notes, timer); export to static HTML, PDF and PPTX.

## Best for

- Developers who'd rather prompt a deck than drag boxes in PowerPoint.
- Technical talks with code, diagrams and animations, deployed as a static site.
- Iterating on slides through comments instead of manual edits.

## Quick start

```bash
npx @open-slide/cli init my-deck
cd my-deck
npm run dev
```

Then open the app, click **New deck**, describe it, and let the agent write it. Terminal agents can use the bundled skills `/create-slide`, `/apply-comments` and `/create-theme`.

## Things to know

- No API keys needed for the agent panel — it reuses your Claude Code / Codex login and installs its SDK into the workspace on first use.
- Static build deploys to Vercel, Cloudflare Pages, Netlify or any static host.
- Part of the Vercel OSS Program; MIT licensed by Yiwei Ho.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [open-slide/open-slide](https://github.com/open-slide/open-slide) · TypeScript · MIT
- Stars: 10,417 · Forks: 756 · Open issues: 147
- Homepage: https://open-slide.dev
- Topics: agent, react, slides
- Last push: 2026-12-23
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/open-slide/open-slide
- Docs: https://open-slide.dev/docs

## Related

- Category: [[AI Apps & Media]]
- See also: [[MoneyPrinterTurbo]] (AI video generation)
