---
type: tool
name: "MoneyPrinterTurbo"
category: "AI Apps & Media"
category_id: "ai-apps-media"
tool_type: "repo"
url: "https://github.com/harry0703/MoneyPrinterTurbo"
repo: "harry0703/MoneyPrinterTurbo"
status: "reviewed"
description: "Turns a topic or keyword into a finished HD short video: AI script, stock or AI footage, voiceover, subtitles and music."
tags:
  - "tool"
  - "category/ai-apps-media"
  - "video-generation"
  - "short-video"
  - "llm"
  - "automation"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# MoneyPrinterTurbo

> [!summary] Give it a topic or keyword and it writes the script, finds footage, adds voiceover, subtitles and music, and renders an HD short video — via WebUI, API, CLI or AI agent.

## What it does

- End-to-end short-video pipeline: LLM script → search keywords → stock or AI-generated footage → text-to-speech voiceover → subtitles → background music → final edit.
- Scripts from many LLM providers (OpenAI, Claude, Gemini, DeepSeek, Qwen, Kimi, Azure OpenAI, Grok, Ollama-style gateways and more).
- Footage from your own files, free stock (Pexels, Pixabay, Coverr), or AI video models (Seedance, MiniMax, Wan, Kling and others through API providers).
- Voices: free Edge TTS by default, plus Azure, Gemini, ElevenLabs, MiniMax, self-hosted Kokoro/Chatterbox and more. Subtitles from TTS timing or local Whisper, with word-by-word styles.
- Portrait 9:16 and landscape 16:9 output; batch generation; Streamlit WebUI, FastAPI service and a no-browser CLI.

## Best for

- Faceless YouTube Shorts / TikTok / Reels channels and quick explainer clips.
- Batch-producing many variations of a video from different topics.
- Self-hosting a video generator instead of paying for a SaaS tool.

## Quick start

```bash
python -m pip install mpt
mpt webui
```

Or with Docker:

```bash
git clone https://github.com/harry0703/MoneyPrinterTurbo.git && cd MoneyPrinterTurbo
docker compose -f docker-compose.release.yml up
```

Add your LLM and footage API keys (e.g. a free Pexels key) in the WebUI basic settings, enter a topic, and generate. Windows source install: `.\webui.bat`; API server: `python main.py`.

## Things to know

- Python 3.11+. Desktop installers are also published on the Releases page.
- Whisper subtitles download a ~3 GB model on first use (`large-v3-turbo` is ~1.6 GB).
- The local `docker compose up` build uses mainland-China mirrors by default; outside China use the release compose file or `--build-arg DOCKER_BUILD_MIRROR=default`.
- The README is heavy with sponsor offers for paid API providers; the free path is Edge TTS + Pexels/Pixabay + your own LLM key.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [harry0703/MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) · Python · MIT
- Stars: 150,436 · Forks: 24,323 · Open issues: 105
- Topics: ai-video-generator, content-creation, ffmpeg, instagram-reels, llm, python, short-video, subtitles, text-to-speech, tiktok, video-automation, video-workflow, workflow-automation, youtube-shorts
- Last push: 2026-12-23
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/harry0703/MoneyPrinterTurbo
- English README: https://github.com/harry0703/MoneyPrinterTurbo/blob/main/README-en.md

## Related

- Category: [[AI Apps & Media]]
- See also: [[Open Slide]] (agent-generated presentations)
