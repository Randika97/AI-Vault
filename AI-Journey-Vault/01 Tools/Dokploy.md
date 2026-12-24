---
type: tool
name: "Dokploy"
category: "Open Source & Self-Hosted"
category_id: "opensource-selfhost"
tool_type: "repo"
url: "https://github.com/Dokploy/dokploy"
repo: "Dokploy/dokploy"
status: "reviewed"
description: "Free self-hostable PaaS for deploying apps, databases and Compose stacks on your VPS; open-source alternative to Vercel, Netlify and Heroku."
tags:
  - "tool"
  - "category/opensource-selfhost"
  - "paas"
  - "self-hosted"
  - "docker"
  - "deployment"
  - "devops"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# Dokploy

> [!summary] Dokploy is a free, self-hostable Platform as a Service that deploys and manages applications, databases and servers on your own VPS, as an open-source alternative to Vercel, Netlify and Heroku.

## What it does

- Deploys any kind of app (Node.js, PHP, Python, Go, Ruby and more) with Nixpacks, Railpack, Heroku or Paketo Buildpacks, a Dockerfile, or as a static site.
- Pulls from GitHub, GitLab, Bitbucket, Gitea, any Git repo, a Docker image or an upload, with auto-deploy on push, preview deployments per pull request and one-click rollbacks.
- Creates and backs up PostgreSQL, MySQL, MariaDB, MongoDB, Redis and libSQL databases, with scheduled backups to S3-compatible storage.
- Supports Docker Compose and Docker Swarm, 700+ one-click templates, Traefik routing with automatic Let's Encrypt certificates, and multi-server and multi-node setups.
- Includes monitoring, log and metric shipping, notifications, secrets from external vaults, an AI assistant, and an MCP server so agents like Claude, Cursor or Codex can operate your infrastructure.
- Can be managed from a CLI, REST API or TypeScript SDK, or run headless with `DOKPLOY_HEADLESS=true`.

## Best for

- Hosting side projects and production apps on a cheap VPS instead of paying for Vercel or Heroku.
- Running self-hosted open-source apps from templates (Plausible, Pocketbase, Cal.com and others).
- Giving a team preview environments and push-to-deploy on its own servers.
- Letting AI agents deploy and manage services through MCP.

## Quick start

Run this on a VPS:

```bash
curl -sSL https://dokploy.com/install.sh | bash
```

Then open the dashboard and follow the docs at https://docs.dokploy.com. A hosted Dokploy Cloud is also available at https://app.dokploy.com if you want to skip installation.

## Things to know

- Intended to be installed on a server (VPS), not a laptop.
- Licensed under Apache 2.0, except anything under a `/proprietary` directory, which has its own license. Some features (custom roles, SSO/SAML, SCIM, audit logs, whitelabeling) are marked Enterprise.
- Companion repos: the MCP server (Dokploy/mcp), CLI (Dokploy/cli) and SDK (Dokploy/sdk).
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [Dokploy/dokploy](https://github.com/Dokploy/dokploy) · TypeScript · Other
- Stars: 39,170 · Forks: 3,278 · Open issues: 722
- Homepage: https://dokploy.com/
- Topics: agents, ai, backend, backups, databases, deployment, deployments, devops, docker, frontend, mariadb, mongodb, mysql, nextjs, postgresql, railway, self-hosted, vps
- Last push: 2026-12-23
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/Dokploy/dokploy
- Site: https://dokploy.com
- Docs: https://docs.dokploy.com
- Video tutorial: https://youtu.be/mznYKPvhcfw

## Related

- Category: [[Open Source & Self-Hosted]]
- See also: [[Openship]] (another self-hosted deployment platform with push-to-deploy)
