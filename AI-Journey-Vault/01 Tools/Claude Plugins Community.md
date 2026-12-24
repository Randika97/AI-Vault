---
type: tool
name: "Claude Plugins Community"
category: "Skills & Agent Frameworks"
category_id: "skills-prompts"
tool_type: "plugin"
url: "https://github.com/anthropics/claude-plugins-community"
repo: "anthropics/claude-plugins-community"
status: "reviewed"
description: "Deprecated read-only mirror of Anthropic's community plugin marketplace for Claude Code and Claude Cowork."
tags:
  - "tool"
  - "category/skills-prompts"
  - "claude-code"
  - "plugins"
  - "marketplace"
  - "anthropic"
  - "deprecated"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# Claude Plugins Community

> [!summary] A read-only mirror of Anthropic's community plugin marketplace for Claude Code and Claude Cowork, now deprecated in favor of claude.ai/plugins.

## What it does

- The repo's `.claude-plugin/marketplace.json` lists community plugins that can be installed into Claude Code.
- It is synced nightly from Anthropic's internal review pipeline.
- Every listed plugin was submitted through claude.ai, passed automated security scanning and was approved for distribution.
- Pull requests opened against the repo are closed automatically; submissions go through https://clau.de/plugin-directory-submission.

## Best for

- Browsing vetted community plugins for Claude Code.
- Adding the community marketplace to Claude Code to install a specific plugin.
- Seeing how an official plugin marketplace manifest is structured.

## Quick start

In Claude Code:

```bash
claude plugin marketplace add anthropics/claude-plugins-community
claude plugin install <plugin-name>@claude-community
```

For Claude Cowork, install plugins from https://claude.com/plugins/.

## Things to know

- The repository is deprecated and will be archived and then deleted; plugins installed from it may stop loading, so reinstall them from https://claude.ai/plugins.
- It is a mirror only and contains a marketplace list rather than plugin source you can contribute to.
- Related repos are anthropics/claude-plugins-official (Anthropic-maintained) and anthropics/knowledge-work-plugins.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [anthropics/claude-plugins-community](https://github.com/anthropics/claude-plugins-community) · JavaScript · Apache-2.0
- Stars: 5,019 · Forks: 381 · Open issues: 783
- Last push: 2026-12-16
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/anthropics/claude-plugins-community
- Site: https://claude.ai/plugins

## Related

- Category: [[Skills & Agent Frameworks]]
- See also: [[Cursor Team Marketplace Template]] (a similar plugin marketplace idea for Cursor)
