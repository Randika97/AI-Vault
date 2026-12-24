---
type: tool
name: "ARTEMIS"
category: "Automation & Workflows"
category_id: "automation"
tool_type: "repo"
url: "https://github.com/google/artemis"
repo: "google/artemis"
status: "reviewed"
description: "Google's agent that operates real Android phones from natural-language instructions, for testing via MCP, CLI, web console or Python SDK."
tags:
  - "tool"
  - "category/automation"
  - "android"
  - "mobile-automation"
  - "google"
  - "ai-agents"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# ARTEMIS

> [!summary] Google's open-source agent that operates real Android phones from natural-language instructions — for automated testing or everyday tasks — usable from AI IDEs via MCP, a web console, a CLI or a Python SDK.

## What it does

- Observes the phone screen and acts like a person: taps, types and navigates across apps from a plain-English instruction.
- Finds elements through the accessibility tree and OCR, with visual-model fallback for custom Canvas, Compose and Flutter UIs.
- **Flash profile:** fast single-model observe-and-act loop (~3–5 s per step) for routine tasks.
- **Pro profile:** planner + operator + checker agents (~15–40 s per step) with pre-action safety checks, recovery and a final report; handles 100+ step workflows.
- MCP server lets Antigravity, Claude Code, Codex, Cursor and Windsurf drive the device and collect Logcat logs and screenshots.
- Reports 99%+ task completion on Google Research's AndroidWorld benchmark.

## Best for

- Mobile QA: "build the APK, install it, log in with a test account, check for popups, screenshot the result."
- Reproducing Android bugs from inside your AI coding assistant.
- Adding natural-language device tests to pytest or CI via the Python SDK.

## Quick start

Connect an Android device with USB debugging (or start an emulator), then:

```powershell
git clone https://github.com/google/artemis.git
cd artemis
.\start.bat
```

(macOS/Linux: `./start.sh`.) The script installs ADB, scrcpy, FFmpeg and Python deps, offers to register the MCP server in your IDEs, and opens the console at http://localhost:8000.

```bash
uv run artemis run "Open Settings, find Battery and tell me current level" --profile flash
uv run artemis mcp --install all
```

## Things to know

- Python 3.12+; needs a multimodal model (Gemini, Claude, GPT-4o or Qwen-VL).
- Installs a small "Artemis Accessibility Helper" service on the phone (remove with `uv run artemis helper uninstall`).
- Android only for now; iOS and an Android Studio plugin are on the roadmap.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [google/artemis](https://github.com/google/artemis) · Python · Apache-2.0
- Stars: 19,369 · Forks: 2,210 · Open issues: 204
- Topics: ai-agents, android, google, test-automation, testing
- Last push: 2026-10-01
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/google/artemis
- AndroidWorld benchmark: https://github.com/google-research/android_world

## Related

- Category: [[Automation & Workflows]]
- See also: [[agent-browser]] (the same idea for web browsers)
