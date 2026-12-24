---
type: tool
name: "Frontend Slides"
category: "AI Apps & Media"
category_id: "ai-apps-media"
tool_type: "skill"
url: "https://github.com/zarazhangrui/frontend-slides"
repo: "zarazhangrui/frontend-slides"
status: "reviewed"
description: "Coding-agent skill that builds animated single-file HTML presentations from scratch or from PowerPoint files, with visual style previews."
tags:
  - "tool"
  - "category/ai-apps-media"
  - "presentations"
  - "slides"
  - "html"
  - "agent-skill"
  - "claude-code"
  - "pptx"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# Frontend Slides

> [!summary] Frontend Slides is a coding-agent skill that builds animated, single-file HTML presentations from scratch or by converting PowerPoint files, letting non-designers pick a style from generated visual previews.

## What it does
- Uses a "show, don't tell" flow: it asks about your content, generates three visual style previews (one safe preset, at least one bold template, and one wildcard), lets you pick one, then builds the full deck and opens it in your browser.
- Outputs zero-dependency HTML files with inline CSS and JavaScript, a fixed 16:9 stage, and commented code you can edit; no npm, build tools or frameworks.
- Converts `.pptx` files with `scripts/extract-pptx.py`, extracting text, images and speaker notes, confirming the content with you, and re-creating it in the chosen style.
- Includes 12 curated presets (such as Bold Signal, Swiss Modern, Terminal Green, Paper & Ink) plus 34 optional bold design systems from the author's `beautiful-html-templates` library, chosen to avoid the generic "purple gradient" AI look.
- Uses progressive disclosure: `SKILL.md` is the workflow map, and style files, CSS, templates and animation references load only when needed.
- Shares results with `scripts/deploy.sh` (deploys to Vercel's free tier for a live URL) or `scripts/export-pdf.sh` (Playwright screenshots each slide at 1920x1080 into a PDF).

## Best for
- Making a pitch deck, talk or demo-day presentation without writing CSS or JavaScript.
- Turning an existing PowerPoint into a modern web slideshow you can host by link.
- Getting distinctive slide designs instead of default template looks.

## Quick start
Claude Code plugin; send these as two separate messages and use the HTTPS URL (the short form may try SSH):

```text
/plugin marketplace add https://github.com/zarazhangrui/frontend-slides
```

```text
/plugin install frontend-slides@frontend-slides
```

Then run:

```text
/frontend-slides:frontend-slides

> "I want to create a pitch deck for my AI startup"
```

Manual install as a standalone skill (invoked as `/frontend-slides`):

```bash
git clone https://github.com/zarazhangrui/frontend-slides.git ~/.claude/skills/frontend-slides
```

Share a finished deck:

```bash
bash scripts/deploy.sh ./presentation.html
bash scripts/export-pdf.sh ./presentation.html ./output.pdf
```

## Things to know
- Needs a local coding agent with filesystem and shell access. Codex, Gemini CLI, OpenCode and similar agents can use it by reading `SKILL.md` from the repo; only Claude Code gets the plugin command.
- PPT conversion needs Python with `python-pptx`. Deploying needs Node.js and a free Vercel account; PDF export needs Node.js (Playwright installs itself). PDF export is a static snapshot, so animations are lost.
- The deploy and export helpers are Bash scripts, so on Windows you need Git Bash or WSL to run them directly.
- The repo is mostly Markdown, CSS and small Python and shell helpers. MIT licensed; a beginner YouTube walkthrough is linked from the README.
- Added from a direct link; no reel source was recorded.

## Repo facts
<!-- repo-facts:start -->
- Repo: [zarazhangrui/frontend-slides](https://github.com/zarazhangrui/frontend-slides) · JavaScript · MIT
- Stars: 35,062 · Forks: 2,648 · Open issues: 73
- Topics: ai-slides, anthropic, claude, claude-code, claude-skill, generative-ui, html, presentation, slides, vibe-coding
- Last push: 2026-06-23
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links
- GitHub: https://github.com/zarazhangrui/frontend-slides
- Templates: https://github.com/zarazhangrui/beautiful-html-templates
- Walkthrough video: https://www.youtube.com/watch?v=372Iksaz8b0

## Related
- Category: [[AI Apps & Media]]
- See also: [[Open Slide]] (another tool for AI-generated presentations)
- See also: [[slide-maker]] (alternative slide-generation approach)
- See also: [[Frontend Design Skill]] (similar anti-generic design guidance for agents)
