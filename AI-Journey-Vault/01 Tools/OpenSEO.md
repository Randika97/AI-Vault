---
type: tool
name: "OpenSEO"
category: "Research, Data & RAG"
category_id: "research-data"
tool_type: "app"
url: "https://github.com/every-app/open-seo"
repo: "every-app/open-seo"
status: "reviewed"
description: "Open-source, self-hostable alternative to Semrush and Ahrefs, pay-as-you-go via DataForSEO, with an MCP server and agent skills."
tags:
  - "tool"
  - "category/research-data"
  - "seo"
  - "self-hosted"
  - "mcp"
  - "analytics"
  - "keyword-research"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# OpenSEO

> [!summary] OpenSEO is an open-source alternative to Semrush and Ahrefs that you self-host or use hosted, paying only for DataForSEO API usage, with an MCP server and skills so AI agents can use your SEO data.

## What it does

- Main workflows are keyword research, rank tracking, competitor insights, backlinks, site audits and AI visibility.
- It has a modern, focused UI instead of a large SEO suite.
- An MCP server lets Claude Code, OpenClaw, Hermes, ChatGPT, Codex and Cursor query SEO data, and agent skills guide agents through SEO tasks.
- Data comes from your own DataForSEO API key (or a treg account), so there is no subscription when self-hosting.
- Self-hosting options are EveryApp on Cloudflare, Docker (works with Coolify, Portainer, Dokploy) or a direct Cloudflare deploy.

## Best for

- Doing keyword research and rank tracking without a Semrush or Ahrefs subscription.
- Letting an AI agent run SEO audits and competitor analysis through MCP.
- Self-hosting an SEO tool for a small team.
- Forking it to build a custom SEO tool.

## Quick start

Recommended self-host via EveryApp (runs in your Cloudflare account):

```bash
npm install -g everyapp
everyapp setup --domain apps.yourcompany.com
everyapp install https://github.com/every-app/open-seo
```

You also need a DataForSEO API key (see `docs/DATAFORSEO_API_KEY.md`). Docker and plain Cloudflare guides are in `docs/SELF_HOSTING_DOCKER.md` and `docs/SELF_HOSTING_CLOUDFLARE.md`. A hosted version is at https://openseo.so.

## Things to know

- You pay DataForSEO directly for data when self-hosting; the hosted service adds 28% to each DataForSEO request, or costs $10/month as a supporter subscription.
- Self-hosted accounts use email and password; the first visitor becomes admin and teammates join by invitation.
- Advanced setups can replace sign-in with Cloudflare Access or a private network such as Tailscale.
- The README does not state a license.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [every-app/open-seo](https://github.com/every-app/open-seo) · TypeScript · MIT
- Stars: 31,207 · Forks: 4,595 · Open issues: 116
- Homepage: https://openseo.so
- Topics: backlink-analysis, google-search-console-mcp, keyword-research, mcp, seo, seo-agent, seo-audit, seo-automation, seo-skills, seo-tools, site-audit
- Last push: 2026-12-21
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/every-app/open-seo
- Site: https://openseo.so
- Docs: https://openseo.so/docs/mcp
- Self-host: https://everyapp.com/docs/apps/openseo

## Related

- Category: [[Research, Data & RAG]]
