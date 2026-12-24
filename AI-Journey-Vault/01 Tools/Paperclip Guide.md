---
type: tool
name: "Paperclip Guide"
category: "Skills & Agent Frameworks"
category_id: "skills-prompts"
tool_type: "repo"
url: "https://github.com/theNetworkChuck/paperclip-guide"
repo: "theNetworkChuck/paperclip-guide"
status: "reviewed"
description: "NetworkChuck's step-by-step guide to installing Paperclip and building an AI IT department of Claude Code, Codex, Hermes and local-model agents."
tags:
  - "tool"
  - "category/skills-prompts"
  - "paperclip"
  - "multi-agent"
  - "guide"
  - "orchestration"
  - "networkchuck"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# Paperclip Guide

> [!summary] NetworkChuck's companion guide for the Paperclip video, walking you step by step through installing Paperclip and building an "AI IT department" of agents that run like a company.

## What it does

- It is an 11-chapter written guide that follows the video: picking a machine, installing Paperclip, creating a company and CEO, hiring agents, assigning work, approvals, routines, a Flare integration, exporting the company, and troubleshooting.
- It explains Paperclip itself: an open-source app where AI agents become employees with managers, job descriptions and tasks, and you sit at the top as "the board" that approves hires and can stop anything.
- Paperclip is described as a "meta-harness": it does not replace Claude Code, Codex, Hermes or Pi, it hires them, so different agents can work in the same company.
- The example department has a Claude Code CEO, remote Hermes agents, Codex agents (security reviewer, tooling engineer), and local-model agents running on Pi.
- It ships take-home files: the CEO job description, plain-English hire tickets, task and routine prompts (daily storage check, daily agent standup), and a Paperclip skill for the Flare threat-intel feed.
- Every chapter ends with a fix-it table for problems people actually hit.

## Best for

- Following along with the NetworkChuck Paperclip video and reproducing the same agent "company".
- Learning how to orchestrate several coding agents (Claude Code, Codex, Hermes, local models) under one manager with human approvals.
- Reusing ready-made prompts for agent job descriptions, hiring tickets and scheduled standups.

## Quick start

There is nothing to install from this repo itself; read the chapters in order starting with `guide/01-pick-a-machine.md`. Chapter 2 covers installing Paperclip (Node 24) and onboarding.

```bash
git clone https://github.com/theNetworkChuck/paperclip-guide.git
```

Then copy the prompts from `prompts/` and the Flare skill from `skills/flare/` into your Paperclip setup as the chapters describe.

## Things to know

- Requirements: a Mac, a Linux box, or Windows with WSL2; Node.js 24.11 or newer; and at least one AI account (a Claude subscription or API key, an OpenAI account for Codex, or a local model through Ollama). A Hermes agent is optional.
- The guide was tested on Paperclip 2026.916.1 (September 2026); Paperclip moves fast, and the official docs win if screens differ.
- The guide, prompts and Flare skill are MIT licensed; Paperclip itself is a separate project (paperclipai/paperclip) with its own license.
- The video was sponsored by Flare, an identity threat-intelligence platform; chapter 9 connects it to Paperclip.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [theNetworkChuck/paperclip-guide](https://github.com/theNetworkChuck/paperclip-guide) · TypeScript · MIT
- Stars: 239 · Forks: 30 · Open issues: 0
- Homepage: https://youtu.be/7RVf25Rg0Mc
- Topics: ai-agents, ai-company, claude-code, codex, flare, hermes, homelab, networkchuck, paperclip
- Last push: 2026-09-24
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/theNetworkChuck/paperclip-guide
- Paperclip site: https://paperclip.ing
- Paperclip docs: https://docs.paperclip.ing
- Paperclip on GitHub: https://github.com/paperclipai/paperclip
- Video: https://youtu.be/7RVf25Rg0Mc

## Related

- Category: [[Skills & Agent Frameworks]]
- See also: [[Codex]] (Paperclip hires Codex agents as team members)
