---
type: tool
name: "YouTube Automation Agent"
category: "AI Apps & Media"
category_id: "ai-apps-media"
tool_type: "app"
url: "https://github.com/darkzOGx/youtube-automation-agent"
repo: "darkzOGx/youtube-automation-agent"
status: "reviewed"
description: "Self-hosted AI video generator that turns a topic, article or repo into narrated YouTube videos and Shorts, with review and scheduling."
tags:
  - "tool"
  - "category/ai-apps-media"
  - "youtube"
  - "video-generation"
  - "automation"
  - "self-hosted"
  - "mcp"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# YouTube Automation Agent

> [!summary] A self-hosted AI video studio that turns a topic, article or GitHub repo into narrated YouTube videos and vertical Shorts with captions, thumbnails and SEO metadata, then reviews, schedules and learns from analytics.

## What it does

- A web dashboard (localhost:3456) walks through writing a brief, pausing to edit the script, rendering, reviewing scenes and exporting.
- You can replace visuals, regenerate narration lines or rebuild scenes before publishing, and download a review ZIP with the MP4, thumbnail, captions, Shorts and metadata.
- It works with local models (Ollama or OpenAI-compatible servers, Kokoro or Piper for voice) or hosted providers such as Gemini and OpenAI, plus stock footage or generated video.
- Features include channel strategy, a content calendar, Shorts repurposing, localized subtitles and dubbing, scene-level retention analysis and multi-channel workspaces.
- A CLI (`node bin/cli.js create ...`), an MCP stdio server (`mcp/server.js`) and Docker Compose are included.
- With YouTube Data and Analytics APIs connected, it can schedule uploads; manual approval is on by default.

## Best for

- Producing faceless explainer or history videos from a topic or URL.
- Turning a GitHub repo or article into a narrated video and Shorts.
- Running a local, key-free video pipeline with Ollama and local TTS.
- Letting an AI agent queue and review YouTube content through MCP.

## Quick start

Needs Node.js 22.13+ and FFmpeg. Render a sample video with no API keys:

```bash
git clone https://github.com/darkzOGx/youtube-automation-agent.git
cd youtube-automation-agent
npm ci
npm run sample
```

Run `npm run demo` and open http://localhost:3456 to try the local storyboard editor. For real productions, configure providers with `npm run walkthrough`, then `npm start`. From the CLI:

```bash
node bin/cli.js create "Why Concorde retired" --recipe faceless-history --review-script
```

## Things to know

- The license is MIT; the README asks you to use content you have rights to and follow YouTube's Terms of Service.
- Hosted providers may charge per request, and the default slideshow renderer can still request images from configured cloud providers.
- Publishing requires a Google Cloud project with YouTube Data API v3, YouTube Analytics API and a Desktop OAuth client.
- Keep the dashboard private; Docker Compose binds it to localhost.
- The instructions follow `master`, which can be ahead of the latest release.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [darkzOGx/youtube-automation-agent](https://github.com/darkzOGx/youtube-automation-agent) · JavaScript · MIT
- Stars: 5,789 · Forks: 1,836 · Open issues: 34
- Homepage: https://github.com/darkzOGx/youtube-automation-agent#readme
- Topics: ai-agents, ai-video-generator, content-automation, content-creation, faceless-youtube, ffmpeg, mcp-server, nodejs, ollama, self-hosted, text-to-speech, text-to-video, video-automation, video-generation, youtube, youtube-api, youtube-automation, youtube-seo, youtube-shorts, youtube-uploader
- Last push: 2026-12-21
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/darkzOGx/youtube-automation-agent
- Docs: https://github.com/darkzOGx/youtube-automation-agent/blob/master/docs/features.md

## Related

- Category: [[AI Apps & Media]]
- See also: [[MoneyPrinterTurbo]] (another AI short-video generator)
- See also: [[Invidious]] (YouTube front-end, different purpose)
