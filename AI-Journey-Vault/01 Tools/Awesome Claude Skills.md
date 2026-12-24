---
type: tool
name: "Awesome Claude Skills"
category: "Skills & Agent Frameworks"
category_id: "skills-prompts"
tool_type: "repo"
url: "https://github.com/ComposioHQ/awesome-claude-skills"
repo: "ComposioHQ/awesome-claude-skills"
status: "reviewed"
description: "Composio's curated list of Claude Skills, plugins, and resources by use case, plus Composio-backed app automation skills."
tags:
  - "tool"
  - "category/skills-prompts"
  - "awesome-list"
  - "claude-skills"
  - "agent-skills"
  - "claude-code"
  - "composio"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# Awesome Claude Skills

> [!summary] Awesome Claude Skills is Composio's curated list of Claude Skills, plugins, and resources, grouped by use case, that work in Claude.ai, Claude Code, and other agents such as Codex, Cursor, and Gemini CLI.

## What it does

- It catalogues skills by category: Document Processing, Development & Code Tools, Data & Analysis, Business & Marketing, Communication & Writing, Creative & Media, Productivity, Collaboration & Project Management, Security & Systems, and Assistive Technology.
- It links both official Anthropic skills (docx, pdf, pptx, xlsx, artifacts-builder) and community skills with author credits.
- An "App Automation via Composio" section ships pre-built workflow skills for 78 SaaS apps (HubSpot, Salesforce, Jira, Linear, Notion, Slack, and more) that use Composio's Rube MCP.
- It includes a `connect-apps` Claude Code plugin that connects Claude to 1000+ apps through Composio so it can send emails, create issues, or post to Slack.
- It explains what skills are (a folder with `SKILL.md` plus optional scripts and references, loaded progressively) and gives a skill template and best practices for writing your own.

## Best for

- Browsing for ready-made skills before writing your own.
- Learning the SKILL.md format and how skills differ from MCP servers and tools.
- Giving Claude Code real actions in SaaS apps through the Composio-backed skills and plugin.

## Quick start

This is a list, so start by browsing the README and opening the linked skill repos. To use a skill in Claude Code, copy its folder into your skills directory (path as given in the README):

```bash
mkdir -p ~/.config/claude-code/skills/
cp -r skill-name ~/.config/claude-code/skills/
claude
```

To try the bundled Composio plugin from a clone of the repo:

```bash
claude --plugin-dir ./connect-apps-plugin
```

Then run `/connect-apps:setup` inside Claude Code and paste a Composio API key.

## Things to know

- The list itself is Apache-2.0 licensed; individual skills may have different licenses, so check each skill's folder.
- It is maintained by Composio and promotes its MCP Gateway and Rube MCP; the app-automation skills and `connect-apps` plugin require a Composio account and API key.
- The README claims 1000+ skills and plugins; quality varies because many entries are community submissions.
- The skills directory path shown in the README (`~/.config/claude-code/skills/`) may differ from your setup; current Claude Code installs commonly use `~/.claude/skills/`.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [ComposioHQ/awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills) · Python · No license listed
- Stars: 82,111 · Forks: 10,514 · Open issues: 1,994
- Topics: agent-skills, ai-agents, antigravity, automation, claude, claude-code, codex, composio, cursor, developer-tools, gemini-cli, mcp, openai-codex, rube, saas, skill, workflow-automation
- Last push: 2026-09-18
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/ComposioHQ/awesome-claude-skills
- Composio toolkits: https://composio.dev/toolkits
- Official Anthropic skills: https://github.com/anthropics/skills

## Related

- Category: [[Skills & Agent Frameworks]]
- See also: [[MemStack]] (a large skill pack for Claude Code)
- See also: [[slide-maker]] (a presentation skill that installs the same way)
