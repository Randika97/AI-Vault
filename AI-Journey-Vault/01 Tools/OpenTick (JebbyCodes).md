---
type: tool
name: "OpenTick (JebbyCodes)"
category: "Productivity & Knowledge"
category_id: "productivity"
tool_type: "app"
url: "https://github.com/JebbyCodes/OpenTick"
repo: "JebbyCodes/OpenTick"
status: "reviewed"
description: "Local-first TickTick-style task, notes and habit app built with Tauri for desktop, mobile, web, e-ink and smartwatches, with no account needed."
tags:
  - "tool"
  - "category/productivity"
  - "task-manager"
  - "productivity"
  - "tauri"
  - "local-first"
  - "pwa"
  - "self-hosted"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# OpenTick (JebbyCodes)

> [!summary] A local-first, TickTick-style task manager, notes and habit app built with Tauri that runs on desktop, mobile, web, e-ink readers and smartwatches from one codebase, with no account required.

## What it does
- Manages tasks and lists with priorities, tags, sub-task trees, recurring tasks, multiple reminders, attachments and batch editing, plus natural-language Quick add for dates, times, repeats and tags.
- Gives planning views including a calendar, kanban boards, a projects dashboard, an Eisenhower matrix and a Gantt chart, plus habits with streaks and a Pomodoro focus timer.
- Includes Markdown notes with live task cards, note links and a drawing editor with pen pressure and palm rejection, plus contacts, a timetable and classes for students.
- Stores data on the device by default, with optional AES-256-GCM encryption and optional sync over WebDAV, a synced JSON file, Git or S3-compatible storage.
- Is extensible with "packs": small files that add custom sections, themes, icon sets, fields and quick buttons, installable by short code from a pack library.
- Ships builds for Windows, macOS, Linux, Android, iOS, the web (PWA and Docker), Android e-ink devices and Wear OS or Tizen watches.

## Best for
- People who want a TickTick or Todoist-style planner without an account, subscription or hosted sync server.
- Students who need tasks, a timetable, classes, homework and exams in one app.
- Self-hosters who want to serve a task app from a NAS or home server with Docker.
- Using the same planner across a phone, desktop, e-ink reader and smartwatch.

## Quick start
Download a build from GitHub Releases, the Microsoft Store, Chocolatey, Scoop, the Snap Store or Homebrew:

```sh
brew install --cask JebbyCodes/tap/opentick
```

Self-host the web app with Docker, then open http://localhost:8080:

```sh
docker run -d -p 8080:8080 --name opentick ghcr.io/jebbycodes/opentick:latest
```

Build from source (web / PWA):

```sh
git clone https://github.com/JebbyCodes/OpenTick.git
cd OpenTick
npm install
npm run build:app
```

Desktop development (needs Rust and the Tauri prerequisites):

```sh
npm run tauri dev
```

## Things to know
- This is a productivity app. It is a different project from [[OpenTick (RitOnchain)]], which is a trading chart terminal.
- The README states the project is "currently AI generated", and the author intends to gradually replace the AI-written code with human edits over time.
- The app is written in HTML, CSS and JavaScript, with a Tauri 2 (Rust) shell for desktop and mobile builds.
- Needs Android 7+, Windows 10+ or macOS 10.15+. The macOS build is not always notarised, so you may need to allow it in Privacy & Security on first open. iOS builds require your own Apple signing.
- Sync conflicts are resolved by timestamps, so device clocks should be accurate. Encrypted data cannot be recovered without the passphrase or recovery key.
- Released under the Unlicense (public domain). Actively released; version 0.11.0 at the time of writing.
- Added from a direct link; no reel source was recorded.

## Repo facts
<!-- repo-facts:start -->
- Repo: [JebbyCodes/OpenTick](https://github.com/JebbyCodes/OpenTick) · JavaScript · Other
- Stars: 24 · Forks: 7 · Open issues: 0
- Homepage: https://jebbycodes.github.io/OpenTick/
- Topics: alternative, extensible, multiplatform, opentick, private, productivity, sync, tarui, task-management
- Last push: 2026-12-24
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links
- GitHub: https://github.com/JebbyCodes/OpenTick
- Releases: https://github.com/JebbyCodes/OpenTick/releases/latest
- Pack library: https://github.com/JebbyCodes/OpenTick-Packs

## Related
- Category: [[Productivity & Knowledge]]
- See also: [[OpenTick (RitOnchain)]] (same name, but an unrelated trading terminal)
