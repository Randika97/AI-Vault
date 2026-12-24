---
type: tool
name: "HyperFrames"
category: "AI Apps & Media"
category_id: "ai-apps-media"
tool_type: "repo"
url: "https://github.com/heygen-com/hyperframes"
repo: "heygen-com/hyperframes"
status: "reviewed"
description: "HeyGen's open-source AI video editor and framework that renders HTML, CSS and JS to MP4, with skills for coding agents."
tags:
  - "tool"
  - "category/ai-apps-media"
  - "video"
  - "motion-graphics"
  - "agent-skills"
  - "html"
  - "cli"
  - "heygen"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# HyperFrames

> [!summary] HeyGen's open-source AI video editor and framework that turns HTML, CSS, JavaScript and media into deterministic MP4 videos, usable from a Studio app, a CLI or AI coding agents through skills.

## What it does
- You write a video as HTML, CSS and seekable animations, and the `hyperframes` CLI previews and renders it to MP4. No React is required.
- It ships 10 agent skills. The core set includes `/hyperframes` (the render contract and work loop), `/hyperframes-cli`, `/hyperframes-registry` (about 450 ready-made blocks such as transitions, captions, charts, maps and 3D), `/media-use`, `/reverse-any-video` and `/style-sampling`.
- On-demand skills cover Figma-to-motion (`/figma`), presentation decks (`/slideshow`), porting Remotion projects (`/remotion-to-hyperframes`) and a personal "Wrapped" film from agent history (`/agent-wrapped`).
- HyperFrames Studio (browser or desktop app for Mac, Windows and Linux) lets you describe a video, drop in footage or remake an existing video, then edit just one part by typing or pointing.
- It can render locally, in the cloud with `hyperframes cloud render`, or on your own AWS Lambda, and `hyperframes share` publishes a review link.
- A connector lets Claude, ChatGPT or Grok make videos inside chat (beta).

## Best for
- Making product launch videos, explainers, social clips with kinetic captions, and PR or changelog walkthroughs from a coding agent.
- Code-based motion graphics that fit automated content pipelines instead of After Effects.
- Remaking a video you like as an editable project, or porting a Remotion project.
- Data visualizations, chart races and map animations.

## Quick start
Give your coding agent the skills:

```bash
npx skills add heygen-com/hyperframes     # pick "Core Skills" in the picker
# or, with no picker (scripts, CI):
npx hyperframes skills update
```

Claude Code plugin:

```bash
claude plugin marketplace add heygen-com/hyperframes
claude plugin install hyperframes@hyperframes
```

By hand with the CLI:

```bash
npx hyperframes init my-video
cd my-video
npx hyperframes preview      # live preview in the browser
npx hyperframes render       # render to MP4
```

Then ask your agent something like: "Using `/hyperframes`, create a 10-second product intro with a fade-in title, a background video, and subtle background music."

## Things to know
- Requires Node.js 22.19+ and FFmpeg for local rendering.
- The framework is open source under Apache 2.0. HyperFrames Studio has a free plan (a new web account gets 20,000 credits once) and a Pro plan at $25 a month with premium video, image, voice and music models.
- Works with Claude Code, Codex, Cursor, Gemini CLI, IBM Bob and other agents that support skills. `npx hyperframes skills update` installs skills matching your CLI version, while `skills add` can lag `main` by hours.
- Community skills live in a separate repo and should be reviewed before use.
- Built by HeyGen; written in TypeScript/JavaScript and distributed through npm as `hyperframes`.
- Added from a direct link; no reel source was recorded.

## Repo facts
<!-- repo-facts:start -->
- Repo: [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) · TypeScript · Apache-2.0
- Stars: 113,257 · Forks: 10,683 · Open issues: 328
- Homepage: https://hyperframes.studio
- Topics: agent-skills, ai, ai-agents, ai-video, ai-video-editor, animation, claude-code, ffmpeg, gsap, html, html-to-video, mcp, motion-graphics, puppeteer, remotion-alternative, rendering, typescript, video-editing, video-editor, video-generation
- Last push: 2026-12-24
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links
- GitHub: https://github.com/heygen-com/hyperframes
- Docs: https://hyperframes.heygen.com/introduction
- Studio: https://hyperframes.studio
- npm: https://www.npmjs.com/package/hyperframes

## Related
- Category: [[AI Apps & Media]]
- See also: [[MoneyPrinterTurbo]] (another AI pipeline for generating short videos)
- See also: [[Pixel2Motion]] (another tool for turning visuals into motion)
- See also: [[Frontend Slides]] (HTML-based presentations, similar to the `/slideshow` skill)
