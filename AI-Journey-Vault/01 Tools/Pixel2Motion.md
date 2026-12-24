---
type: tool
name: "Pixel2Motion"
category: "Design & Frontend"
category_id: "design-frontend"
tool_type: "skill"
url: "https://github.com/nolangz/pixel2motion"
repo: "nolangz/pixel2motion"
status: "reviewed"
description: "Codex and Claude skill that turns a raster logo into a clean SVG and a choreographed HTML logo animation with GIF or MP4 previews."
tags:
  - "tool"
  - "category/design-frontend"
  - "logo-animation"
  - "svg"
  - "motion-design"
  - "agent-skill"
  - "codex"
  - "claude"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# Pixel2Motion

> [!summary] Pixel2Motion is an open-source Codex and Claude skill that turns a raster logo (PNG, JPG, WebP or a screenshot) into a clean, motion-ready SVG and then into an animated logo delivered as standalone HTML, with GIF or MP4 previews.

## What it does
- Rebuilds a pixel logo as a smooth, minimal SVG. The vector is repeatedly overlaid on the source image and checked for mark scale, dot placement, baseline and ink weight; smoothness and clean structure are hard gates, while IoU (overlap with the source) is tracked as a diagnostic rather than a target.
- Splits the logo into separate addressable parts (for example mark, dot and wordmark) so each piece can be animated, then authors choreography in `motion.css` using Disney's 12 animation principles.
- Produces a dependency-free `logo_motion.html` showcase with replay, slow motion, speed control and QA hooks, plus a `motion_spec.md` brief with the timeline, easing tokens and QA notes.
- Ships Python helper scripts for each step: `render_overlay.py` (fit checks), `svg_path_audit.py` (curve smoothness), `animate_svg_showcase.py` (build the HTML), `capture_motion_frames.py` (deterministic frame strips) and `probe_motion_continuity.py` (checks risky draw-on, mask or handoff moments).
- Can score the finished animation with synced sound effects and a short brand "motif" tune. In Codex it calls the Sound plugin; in Claude and other hosts it uses bundled CC0 recordings and can export MIDI. `export_video.py` renders an MP4 with the same mix.

## Best for
- Turning a static brand logo into a logo reveal, splash screen or brand intro for a website or app.
- Getting a clean, editable SVG out of a low-quality logo image before doing any motion work.
- Creating loading, idle or hover animations for a brand mark with reviewable QA evidence.

## Quick start
The README does not give a one-line skill install command; clone the repo into your agent's skills folder (for example `~/.claude/skills/` or your Codex skills directory) so the agent can read `SKILL.md`.

```bash
git clone https://github.com/nolangz/pixel2motion.git
```

Recommended local setup from the README:

```bash
python3 -m venv .venv
.venv/bin/pip install pillow numpy playwright
.venv/bin/python -m playwright install chromium
```

Then ask your agent to animate a logo, or run the steps yourself:

```bash
python3 scripts/render_overlay.py logo.svg source.png \
  --out outputs/fit_iterations/01_overlay.png \
  --render-out outputs/final_render.png \
  --report outputs/fit_metrics.json

python3 scripts/animate_svg_showcase.py logo.svg \
  --css motion.css \
  --out logo_motion.html \
  --title "Logo Motion" \
  --duration-hint 1500
```

## Things to know
- Requires Python 3.10+, Pillow, numpy, Chrome or Chromium, and Playwright; `ffmpeg` is optional for MP4 export and audio. If Chrome is not on the default path, set `CHROME_BIN`.
- The README commands use macOS/Linux paths (`.venv/bin/...`, `export`). On Windows use `.venv\Scripts\...` and set environment variables with PowerShell syntax.
- The static vector-fitting method is documented in the companion project Pixel2SVG-HTML (`nolangz/pixel2svg-html`).
- The author is launching a paid commercial service at pixel2motion.com; the open-source skill is the free part.
- MIT licensed. The repo is mostly Python helper scripts plus Markdown references and demo assets, and was actively updated (sound support was added on 2026-12-24).
- Added from a direct link; no reel source was recorded.

## Repo facts
<!-- repo-facts:start -->
- Repo: [nolangz/pixel2motion](https://github.com/nolangz/pixel2motion) · Python · MIT
- Stars: 2,822 · Forks: 230 · Open issues: 7
- Homepage: https://nolangz.github.io/pixel2motion/
- Topics: ai-animation, ai-design-tools, animated-logo, brand-motion, claude-skill, codex-skill, creative-coding, generative-ai, html-animation, logo-animation, logo-design, logo-motion, logo-reveal, motion-design, pixel-to-svg, raster-to-svg, svg, svg-animation, svg-motion, vector-animation
- Last push: 2026-12-24
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links
- GitHub: https://github.com/nolangz/pixel2motion
- Live demo: https://nolangz.github.io/pixel2motion/
- Site: https://www.pixel2motion.com
- Docs: https://github.com/nolangz/pixel2motion/blob/main/SKILL.md

## Related
- Category: [[Design & Frontend]]
- See also: [[Frontend Design Skill]] (another agent skill for producing polished visual front-end output)
- See also: [[Diagram Design]] (agent-driven SVG and visual asset creation)
