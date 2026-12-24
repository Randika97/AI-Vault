---
type: tool
name: "Phone Harness"
category: "Automation & Workflows"
category_id: "automation"
tool_type: "repo"
url: "https://github.com/phone-harness/phone-harness"
repo: "phone-harness/phone-harness"
status: "reviewed"
description: "CLI and agent skill that lets Claude Code, Codex or any agent control a real iPhone or Android phone by reading the screen and tapping."
tags:
  - "tool"
  - "category/automation"
  - "phone-automation"
  - "iphone"
  - "android"
  - "adb"
  - "agent-skill"
  - "computer-use"
  - "python"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# Phone Harness

> [!summary] Phone Harness is a Python CLI and agent skill that lets Claude Code, Codex or any agent drive a real iPhone or Android phone by reading the screen and sending taps, swipes and typing, with nothing installed on the phone.

## What it does
- The agent writes short Python scripts using pre-imported helpers such as `open_app`, `tap_text`, `type_text`, `find_text`, `screen()` and `screenshot()`, and pipes them into the `phone-harness` CLI. The same helpers work on every kind of phone.
- On a Mac it drives your iPhone through Apple's iPhone Mirroring window, reading it with Vision OCR and sending input events; on Windows and Linux (experimental) it uses the BetterMirroring app, which mirrors over AirPlay and sends touch input over Bluetooth.
- Android phones are driven over adb (USB or Wi-Fi), using screenshots, input events and the accessibility tree for text.
- Phone Harness Cloud offers hosted Android phones (temporary or saved) and dedicated real iPhones driven over HTTPS, with commands like `phone-harness cloud start`, `cloud ls` and `cloud stop`, and cloud iPhones can send and receive iMessages.
- It registers itself as an agent skill (`phone-harness skill`), and there is an MCP server for cloud phones plus plugins for Hermes Agent and OpenClaw.
- The agent can save its own reusable helpers in `~/.phone-harness/agent-workspace`.

## Best for
- Letting a coding agent complete real tasks on your phone, such as ordering a ride or posting in an app (the README demo books a Waymo).
- Testing mobile apps on real iPhones and Android devices from an agent or script.
- Running phone automations at scale on cloud phones without devices on your desk.

## Quick start
The recommended setup is to send this prompt to your coding agent:

```text
Install or upgrade phone-harness to the latest stable version with uv using Python 3.12, register the skill from `phone-harness skill`, then read https://github.com/phone-harness/phone-harness/blob/main/onboarding.md and walk me through it. Follow https://github.com/phone-harness/phone-harness/blob/main/install.md if setup or connection fails.
```

Check a personal iPhone and run a first script:

```bash
phone-harness doctor ios
phone-harness <<'PY'
open_app("Notes")
tap_text("New Note")
type_text("hello from the harness")
print([o["text"] for o in screen()][:10])
PY
```

Pick the default phone with `phone-harness config set platform ios` (or `android`).

## Things to know
- Requirements: iPhone on Mac needs macOS 15+, iOS 18+ iPhone Mirroring, and Accessibility plus Screen Recording permissions; Windows/Linux iPhone support is experimental and needs Bluetooth LE peripheral support; Android needs adb and USB debugging.
- Limits: OCR sees text, not icons, so unlabeled buttons need a screenshot and a vision model; there is no multi-touch, camera or Face ID support, DRM video renders black, and unlocking the iPhone pauses mirroring.
- Connecting the phone is always the user's job; the agent cannot pair it for you.
- The open-source CLI is MIT licensed (Python 3.10+, alpha status) and maintained by one developer; Phone Harness Cloud is a paid hosted service (cloud iPhones need a refundable deposit to reserve).
- Giving an agent control of your personal phone is powerful; supervise it around payments, messages and accounts.
- Added from a direct link; no reel source was recorded.

## Repo facts
<!-- repo-facts:start -->
- Repo: [phone-harness/phone-harness](https://github.com/phone-harness/phone-harness) · Python · MIT
- Stars: 7,807 · Forks: 803 · Open issues: 146
- Homepage: phone-harness.com
- Topics: agent, ai, automation, developer-tools, mobile-ai, mobile-development
- Last push: 2026-12-24
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links
- GitHub: https://github.com/phone-harness/phone-harness
- Site: https://phone-harness.com
- Docs: https://phone-harness.com/docs
- MCP server: https://github.com/phone-harness/mcp

## Related
- Category: [[Automation & Workflows]]
- See also: [[Windows-Use]] (the same idea for controlling a Windows desktop)
- See also: [[agent-browser]] (agent control of a browser instead of a phone)
- See also: [[Hermes Agent]] (has a Phone Harness plugin)
