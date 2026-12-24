---
type: tool
name: "Openship"
category: "Open Source & Self-Hosted"
category_id: "opensource-selfhost"
tool_type: "repo"
url: "https://github.com/oblien/openship"
repo: "oblien/openship"
status: "reviewed"
description: "Self-hostable deployment platform with built-in CI/CD, domains and TLS, driven from a desktop app, web dashboard or CLI."
tags:
  - "tool"
  - "category/opensource-selfhost"
  - "deployment"
  - "self-hosted"
  - "ci-cd"
  - "paas"
  - "docker"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# Openship

> [!summary] Openship is an open-source, self-hostable deployment platform with built-in CI/CD that builds, ships, routes and adds TLS to your apps, driven from a desktop app, web dashboard or CLI.

## What it does

- Points at a GitHub repo, local folder or prebuilt artifact and runs one pipeline: detect the stack, build a Docker image or bare release, run it, then route it through an OpenResty edge with Let's Encrypt TLS.
- Detects framework, package manager, build and start commands and port automatically; an optional `openship.json` overrides the guesses.
- Push-to-deploy via GitHub webhook, rebuilding only the services a monorepo push touched, plus preview environments and rollbacks.
- Manages databases (Postgres, MySQL, MongoDB, Redis), domains, CDN, a built-in SMTP mail server, backups and real-time monitoring from one place.
- Offers a desktop app, web dashboard, CLI, a JavaScript/TypeScript SDK (`npm install openship`), a REST API and an MCP endpoint, plus a plugin for Codex and Claude Code.
- Supports Kubernetes (k3s) clusters and Docker Swarm deployments from self-hosted and desktop controllers.

## Best for

- Solo developers who want to deploy to their own server over SSH from a desktop app, without running an always-on control plane.
- Teams that want a self-hosted Vercel-style setup with push-to-deploy on a VPS or homelab.
- Deploying existing Docker Compose projects as-is.

## Quick start

Solo: download the desktop app for macOS, Windows or Linux from the GitHub releases page, connect a server over SSH, and deploy.

Team or always-on server:

```bash
curl -fsSL https://get.openship.io | sh          # or: npm i -g openship (needs Node 22+)
openship                                          # guided setup, then control panel
```

Deploy a project:

```bash
cd your-project
openship init
openship deploy
```

## Things to know

- `openship up` runs in Compose mode on Linux with Docker (hosts apps on the same box) and bare mode elsewhere (deploys out to a server or Openship Cloud).
- Push-to-deploy and public domains need an always-on server or Openship Cloud; the desktop app has no public endpoint for webhooks.
- The raw Docker Compose path is Linux-only and mounts the host Docker socket, so it should only run on a trusted host.
- Apache 2.0 for Openship's own code, but the bundled iRedMail engine is GPL. Self-hosting is free; Openship Cloud is a managed option.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [oblien/openship](https://github.com/oblien/openship) · TypeScript · Apache-2.0
- Stars: 15,634 · Forks: 1,435 · Open issues: 197
- Homepage: https://openship.io
- Topics: agents, ai, deployments, self-hosted
- Last push: 2026-12-23
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/oblien/openship
- Site: https://openship.io
- Docs: https://openship.io/docs

## Related

- Category: [[Open Source & Self-Hosted]]
- See also: [[Dokploy]] (similar self-hosted PaaS for deploying apps and databases)
