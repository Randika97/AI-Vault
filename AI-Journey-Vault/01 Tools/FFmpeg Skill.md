---
type: tool
name: "FFmpeg Skill"
category: "Skills & Agent Frameworks"
category_id: "skills-prompts"
tool_type: "skill"
url: "https://github.com/n0an/ffmpeg-skill"
repo: "n0an/ffmpeg-skill"
status: "reviewed"
description: "Agent skill with vetted FFmpeg recipes so Claude Code, Codex, Cursor and Gemini build correct video and audio commands."
tags:
  - "tool"
  - "category/skills-prompts"
  - "ffmpeg"
  - "agent-skill"
  - "video"
  - "audio"
  - "claude-code"
  - "codex"
  - "cursor"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# FFmpeg Skill

> [!summary] FFmpeg Skill is an Agent Skills package that gives coding agents like Claude Code, Codex, Cursor and Gemini a vetted library of FFmpeg recipes so they build correct media-processing commands instead of recalling them from memory.

## What it does
- It packages a categorized cheatsheet of tested FFmpeg commands (adapted from the Rendi FFmpeg cheatsheet) into reference files that the agent loads only when needed, keeping token cost low.
- It covers format conversion and remuxing, aspect-ratio-preserving resize with padding, frame-accurate trimming, and audio work such as replacing, extracting, mixing, crossfading and normalizing tracks.
- It includes advanced editing recipes: speed changes without pitch shift, jump cuts, drawtext overlays, burned-in subtitles, watermarks, stacking and intro/main/outro assembly.
- It also generates assets: image-to-video, slideshows with crossfades, Ken Burns zoom, looping GIFs, scene-change thumbnails and storyboards, plus encoding templates (libx264 CRF, libx265 with `hvc1`, VP9, `+faststart`, NVENC/QSV/VAAPI hardware encoding).
- It bakes in common traps, such as where `-ss` goes relative to `-i`, the need for `-pix_fmt yuv420p` for QuickTime, `setpts=PTS-STARTPTS` after `trim`, and `-vtag hvc1` for iOS.
- You trigger it with `/ffmpeg` in Claude Code, `$ffmpeg` in Codex, or plain language; the agent returns a one-line command plus a short explanation of the non-obvious flags.

## Best for
- Asking an agent for quick, correct FFmpeg one-liners, for example cropping a clip to 9:16 for Shorts with captions, or shrinking an MP4 under an upload limit.
- Content and video-automation pipelines where the agent writes FFmpeg steps in scripts.
- Learning FFmpeg flag and filter syntax through the included glossary (stream selectors, `-map`, `-c copy` rules).

## Quick start
Install with the `skills` CLI (requires Node.js):

```bash
npx skills add https://github.com/n0an/ffmpeg-skill --skill ffmpeg
```

Alternatives:

```bash
# Claude Code
/plugin install n0an/ffmpeg-skill

# Gemini CLI
gemini extensions install https://github.com/n0an/ffmpeg-skill.git --consent
```

Then use it, for example: `/ffmpeg convert this MOV to a web-optimized MP4 with faststart`.

## Things to know
- It is a skill (Markdown reference files), not an FFmpeg wrapper; you still need FFmpeg installed to run the commands it produces.
- The README calls the project "FFmpeg Agent Skill" and the skill itself "FFmpeg Recipes".
- Sample URLs in the references point at `storage.rendi.dev`, so example commands can be run without local files.
- The author suggests a global install because FFmpeg tasks come up across many projects.
- MIT licensed.
- Added from a direct link; no reel source was recorded.

## Repo facts
<!-- repo-facts:start -->
- Repo: [n0an/ffmpeg-skill](https://github.com/n0an/ffmpeg-skill) · Language not listed · MIT
- Stars: 25 · Forks: 1 · Open issues: 0
- Last push: 2026-11-29
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links
- GitHub: https://github.com/n0an/ffmpeg-skill
- Source cheatsheet: https://github.com/rendi-api/ffmpeg-cheatsheet
- Agent Skills format: https://agentskills.io/home

## Related
- Category: [[Skills & Agent Frameworks]]
- See also: [[yt-dlp]] (download media first, then process it with FFmpeg)
- See also: [[HyperFrames]] (another agent-driven video tool)
- See also: [[MoneyPrinterTurbo]] (automated short-video generation that relies on FFmpeg-style processing)
