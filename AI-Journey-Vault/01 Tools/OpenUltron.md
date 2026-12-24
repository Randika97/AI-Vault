---
type: tool
name: "OpenUltron"
category: "AI Apps & Media"
category_id: "ai-apps-media"
tool_type: "app"
url: "https://github.com/codeWithNitish01/OpenUltron"
repo: "codeWithNitish01/OpenUltron"
status: "reviewed"
description: "Free open-source voice assistant for Windows and Android that answers questions and, in Pilot mode, clicks and taps through apps for you."
tags:
  - "tool"
  - "category/ai-apps-media"
  - "voice-assistant"
  - "computer-use"
  - "windows"
  - "android"
  - "ollama"
  - "local-ai"
  - "python"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# OpenUltron

> [!summary] A free, open-source voice assistant for Windows and Android that answers spoken questions and, in Pilot mode, drives the mouse or touchscreen to do tasks in your apps for you.

## What it does
- On Windows, listens for the offline "Ultron" wake word, transcribes speech locally, and answers in a deep metallic voice. Voice ID learns your voice and ignores others, such as the TV.
- Pilot mode drives Windows apps and websites with its own red cursor (for example "Pilot mode. Open Calculator and add 12 and 30"). It reads button and field names as text, sends one window picture only when an icon has no name, and asks for a "yes" before posting, sending, buying, or deleting. Press Esc twice or move the mouse to stop it.
- Handles everyday tasks: weather, news, web search, reminders, a morning brief, Google Calendar, Gmail (reads and drafts but never sends), music, volume, opening apps, PC status, and clearing temporary files. Instant commands such as time and volume run in about 0.1 seconds with no AI call.
- "What's on my screen?" uses a local vision model, and Vision mode answers questions about what you show your webcam. It also takes requests over Telegram.
- The Android app (test version 1.0.4) offers voice and typed chat, phone Pilot through Accessibility (refusing banking, payment, and password apps), camera translation, memory, alarms, and the flashlight. It can think with your linked PC, free AI keys, or Google Gemma running on the phone.
- Routes AI requests through a local server on `127.0.0.1:8000` to OmniRoute (free NVIDIA Nemotron and OpenRouter free models) with Ollama as a local fallback. The PC and phone link over Tailscale with a QR code and share one chat history.

## Best for
- A free, privacy-minded Jarvis-style voice assistant on a Windows PC.
- Trying hands-free computer-use automation (an agent clicking through real apps) without a paid plan.
- Running a mostly local assistant with Ollama, or an offline phone assistant with Gemma.
- Experimenting with phone automation through Android Accessibility.

## Quick start
On Windows 10 or 11, install [uv](https://docs.astral.sh/uv/getting-started/installation/), Node.js 22.22 or newer, and have a microphone:

```bash
git clone https://github.com/codeWithNitish01/OpenUltron.git
cd OpenUltron
uv sync --extra desktop --extra voice --extra ultron-desktop --extra browser
cd frontend && npx -y npm@11.19.0 install && cd ..
```

Get a free NVIDIA key at build.nvidia.com and set up the model router (steps 3 and 4 in the README). For a local fallback model:

```bash
ollama pull qwen3.5:2b
```

Then double-click `Start Ultron.cmd` and say "Ultron, what's the weather?".

On Android, download `Ultron-1.0.4-test-arm64.apk` from the releases page, allow the install, and pick how it thinks (linked PC, AI key, or on-phone Gemma).

## Things to know
- The desktop orb, Pilot, and most PC control need Windows 10 or 11. The server, CLI, and HUD also run on macOS and Linux. Python 3.11 to 3.13 is required; Rust is only needed for the optional native extension.
- The Android app is a test build installed from an APK, not the Play Store. There is no iPhone version yet.
- By default Pilot uses a free cloud model, so on-screen button names (and occasionally one window image) go to that provider, and Google's free plan may use what you send. API keys, one-time codes, and card numbers are scrubbed before reaching cloud models.
- How well Pilot works depends on the app and the model. It looks at up to eight screens per request before asking to continue.
- Apache 2.0 license. Mainly Python with a Node.js HUD frontend. Not affiliated with OpenAI.
- Added from a direct link; no reel source was recorded.

## Repo facts
<!-- repo-facts:start -->
- Repo: [codeWithNitish01/OpenUltron](https://github.com/codeWithNitish01/OpenUltron) · Python · Apache-2.0
- Stars: 3,684 · Forks: 595 · Open issues: 89
- Topics: ai-agent, ai-assistant, android, computer-use, jarvis, llm, local-first, nemotron, ollama, openjarvis, openrouter, privacy, python, react, speech-recognition, ultron, voice-assistant, wake-word, whisper, windows
- Last push: 2026-12-24
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links
- GitHub: https://github.com/codeWithNitish01/OpenUltron
- Android release: https://github.com/codeWithNitish01/OpenUltron/releases/tag/android-v1.0.4-test
- Security write-up: https://github.com/codeWithNitish01/OpenUltron/blob/HEAD/SECURITY-ASSESSMENT.md

## Related
- Category: [[AI Apps & Media]]
- See also: [[Hermes Agent]] (another self-hosted personal AI agent)
- See also: [[FreeLLMAPI]] (also built around free LLM API access)
