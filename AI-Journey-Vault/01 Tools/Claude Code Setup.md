---
type: tool
name: "Claude Code Setup"
category: "Skills & Agent Frameworks"
category_id: "skills-prompts"
tool_type: "plugin"
url: "https://github.com/anthropics/claude-plugins-official/tree/main/plugins/claude-code-setup"
repo: "anthropics/claude-plugins-official"
status: "reviewed"
description: "Official Anthropic Claude Code plugin that scans a codebase and recommends tailored hooks, skills, MCP servers, subagents and slash commands."
tags:
  - "tool"
  - "category/skills-prompts"
  - "claude-code"
  - "plugin"
  - "anthropic"
  - "hooks"
  - "mcp"
  - "skills"
  - "setup"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# Claude Code Setup

> [!summary] Claude Code Setup is an official Anthropic Claude Code plugin that scans your codebase and recommends tailored automations such as hooks, skills, MCP servers, subagents and slash commands.

## What it does
- It ships a skill that Claude uses to analyze your project and recommend the top one or two automations in each category.
- MCP servers: external integrations, for example context7 for documentation or Playwright for frontend work.
- Skills and subagents: packaged expertise (such as a Plan agent or frontend-design) and specialized reviewers for security, performance or accessibility.
- Hooks and slash commands: automatic actions like auto-format, auto-lint or blocking sensitive files, and quick workflows like `/test`, `/pr-review` or `/explain`.
- It is read-only: it analyzes and recommends, but does not modify any files.

## Best for
- Getting a starting set of Claude Code automations for a new or unfamiliar repository.
- Finding out which hooks, MCP servers or subagents are worth adding to an existing project.
- Onboarding teammates who are new to Claude Code's extension points.

## Quick start
Install from Anthropic's official plugin marketplace inside Claude Code (the marketplace is `anthropics/claude-plugins-official`; it is usually available by default as `claude-plugins-official`):

```text
/plugin install claude-code-setup@claude-plugins-official
```

Then ask Claude in plain language:

```text
recommend automations for this project
help me set up Claude Code
what hooks should I use?
```

## Things to know
- Part of the official `anthropics/claude-plugins-official` repository; plugin version 1.0.1 per its `plugin.json`, authored by Isabella He at Anthropic.
- The README does not give an install command; the command above follows the standard `plugin@marketplace` pattern for the official marketplace. If the marketplace is missing, add it with `/plugin marketplace add anthropics/claude-plugins-official` first.
- It only recommends; you still install the suggested hooks, servers and skills yourself.
- Requires Claude Code with plugin support.
- Added from a direct link; no reel source was recorded.

## Repo facts
<!-- repo-facts:start -->
- Repo: [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) · Python · Apache-2.0
- Stars: 50,537 · Forks: 5,422 · Open issues: 1,434
- Homepage: https://code.claude.com/docs/en/plugins
- Topics: claude-code, mcp, skills
- Last push: 2026-12-21
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links
- GitHub: https://github.com/anthropics/claude-plugins-official/tree/main/plugins/claude-code-setup
- Repo: https://github.com/anthropics/claude-plugins-official

## Related
- Category: [[Skills & Agent Frameworks]]
- See also: [[Claude Plugins Community]] (community counterpart to the official plugin marketplace)
- See also: [[Anthropic Skills]] (Anthropic's official skill collection that this plugin may recommend)
- See also: [[Superpowers]] (a popular skills plugin you might install after the recommendations)
