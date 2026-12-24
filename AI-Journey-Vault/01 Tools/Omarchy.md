---
type: tool
name: "Omarchy"
category: "Open Source & Self-Hosted"
category_id: "opensource-selfhost"
tool_type: "repo"
url: "https://github.com/omacom/omarchy"
repo: "omacom/omarchy"
status: "reviewed"
description: "DHH's opinionated Linux distribution based on Arch and Hyprland, preconfigured with apps, themes and built-in AI coding agent support."
tags:
  - "tool"
  - "category/opensource-selfhost"
  - "linux"
  - "arch"
  - "hyprland"
  - "distro"
  - "desktop"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# Omarchy

> [!summary] Omarchy is DHH's opinionated, "omakase" Linux distribution based on Arch, the Hyprland tiling window manager and Quickshell, preconfigured with a full set of apps, themes and built-in AI coding agent support.

## What it does

- It installs a complete, themed desktop built on Arch Linux, Hyprland (tiling windows) and Quickshell, preloaded with tools such as Neovim, Google Chrome, Obsidian and LibreOffice.
- It is keyboard- and terminal-centric, with hotkeys for windows and workspaces, a top bar, unified clipboard history, screenshots and recording, text extraction and dictation.
- An agents panel (`Super + Ctrl + X`) sets up coding agents like Claude Code, Codex and OpenCode with one pick, shows usage limits for each subscription, and can run local models that fit your hardware.
- The `omarchy` command, themes, backgrounds, fonts and dotfiles let you customize the system; updates and system snapshots keep it safe.
- Installs are always fully encrypted, with full-disk or dual-boot (free-space) options and unattended installs.

## Best for

- Developers who want a beautiful, ready-to-go Linux workstation without assembling Arch and Hyprland themselves.
- Trying a keyboard-driven, tiling-window workflow with AI coding agents integrated into the desktop.
- Repurposing a PC, Snapdragon laptop or Apple Silicon Mac as a Linux dev machine.

## Quick start

1. Download the Omarchy ISO for your machine from https://omarchy.org/ (x86, ARM, or Snapdragon).
2. Write it to a USB stick with Rufus (Windows), balenaEtcher (Mac) or caligula (Linux).
3. Turn off Secure Boot in UEFI (leave TPM 2.0 on), boot from the stick, answer the setup questions, and pick a drive.

On an Apple Silicon Mac you install from macOS instead of a USB stick. Press `Space` on the installer welcome screen to try the desktop without touching your disks.

## Things to know

- A full-disk install wipes the selected drive; back up first. Dual boot with Windows requires turning off BitLocker.
- Use a wired or 2.4 GHz keyboard: the full-disk encryption password cannot be entered from a Bluetooth keyboard at boot.
- It is deliberately not like Windows or macOS: expect editing config files and heavy terminal use.
- The full manual lives in the repo's `manual/` folder; China users download ISOs from omarchy.cn.
- Released under the MIT License.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [omacom/omarchy](https://github.com/omacom/omarchy) · Shell · MIT
- Stars: 48,926 · Forks: 6,789 · Open issues: 8,039
- Homepage: https://omarchy.org
- Last push: 2026-12-23
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/omacom/omarchy
- Site: https://omarchy.org
- Manual: https://github.com/omacom/omarchy/tree/HEAD/manual

## Related

- Category: [[Open Source & Self-Hosted]]
- See also: [[Codex]] (one of the agents Omarchy sets up from its agents panel)
