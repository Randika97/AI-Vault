---
type: tool
name: "Google Assistant Unofficial Desktop Client"
category: "AI Apps & Media"
category_id: "ai-apps-media"
tool_type: "repo"
url: "https://github.com/Melvin-Abraham/Google-Assistant-Unofficial-Desktop-Client"
repo: "Melvin-Abraham/Google-Assistant-Unofficial-Desktop-Client"
status: "reviewed"
description: "Cross-platform Electron app bringing Google Assistant to Windows, macOS and Linux via the Assistant SDK, with a global hotkey."
tags:
  - "tool"
  - "category/ai-apps-media"
  - "google-assistant"
  - "desktop-app"
  - "electron"
  - "cross-platform"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# Google Assistant Unofficial Desktop Client

> [!summary] Cross-platform Electron app that brings Google Assistant to Windows, macOS and Linux desktops via the Google Assistant SDK, with a Chrome OS-style UI and a global hotkey.

## What it does

- Desktop client for Google Assistant built on the official **Google Assistant SDK** (through the Node `google-assistant` library).
- Voice or text queries with a mic visualizer, audio playback of replies, and an optional hotword.
- Chrome OS-inspired design with dark mode and a light mode (beta).
- Opens from anywhere with a global shortcut: **Win+Shift+A** (Windows), **Cmd+Shift+A** (macOS), **Super+Shift+A** (Linux) — configurable in settings.

## Best for

- Asking Google Assistant questions or running its actions from your PC without a phone or smart speaker.
- People who want a keyboard-shortcut voice assistant on Linux or Windows.

## Quick start

```powershell
# Windows
winget install "g-assist" -e
```

```bash
# macOS
brew install --cask google-assistant
# Linux
sudo snap install g-assist
```

Then set up authentication: register a device in a Google Cloud project, download the key file, generate tokens, and point **Settings → Key File Path / Saved Tokens Path** at them. Follow the wiki: https://github.com/Melvin-Abraham/Google-Assistant-Unofficial-Desktop-Client/wiki/Setup-Authentication-for-Google-Assistant-Unofficial-Desktop-Client

## Things to know

- Authentication setup (device registration + OAuth tokens) is the main hurdle; budget 15–30 minutes the first time.
- Unofficial and still marked "under development"; it depends on Google keeping the Assistant SDK available.
- Preview builds: `winget install "g-assist-preview"` or `snap install g-assist --beta`.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [Melvin-Abraham/Google-Assistant-Unofficial-Desktop-Client](https://github.com/Melvin-Abraham/Google-Assistant-Unofficial-Desktop-Client) · JavaScript · Apache-2.0
- Stars: 3,628 · Forks: 411 · Open issues: 344
- Topics: cross-platform, desktop-app, desktop-assistant, electron, electron-app, g-assist, gassist, gaudc, google-assistant, google-assistant-sdk, linux, macos, virtual-assistant, windows
- Last push: 2024-01-25
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/Melvin-Abraham/Google-Assistant-Unofficial-Desktop-Client
- Releases: https://github.com/Melvin-Abraham/Google-Assistant-Unofficial-Desktop-Client/releases

## Related

- Category: [[AI Apps & Media]]
