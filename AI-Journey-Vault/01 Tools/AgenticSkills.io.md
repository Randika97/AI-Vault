---
type: tool
name: "AgenticSkills.io"
category: "Skills & Agent Frameworks"
category_id: "skills-prompts"
tool_type: "site"
url: "https://agenticskills.io/"
repo: ""
status: "reviewed"
description: "Curated directory of AI agent skills, MCP servers, skill and MCP workflow bundles, and agent infrastructure tools."
tags:
  - "tool"
  - "category/skills-prompts"
  - "agent-skills"
  - "mcp"
  - "directory"
  - "workflows"
  - "claude-code"
  - "cursor"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# AgenticSkills.io

> [!summary] AgenticSkills.io is a curated web directory of AI agent skills, MCP servers, ready-made skill and MCP workflow bundles, and agent infrastructure tools, with install guidance for Claude Code, Codex, Cursor, Gemini CLI and other agents.

## What it does
- The Skills directory (/skills) indexes about 209 curated agent skills across 16 categories (design, web dev, backend, DevOps, security, marketing, SEO, data, testing and more), each tagged with the agent platforms it supports, a popularity count, and an S/A-style rank.
- The MCP directory (/mcp) lists about 182 MCP servers across 21 categories, marks which are official, verified or community-built, shows transport and language (for example stdio, Streamable HTTP, Python, Go), and gives each one an audit score out of 7. Setup steps are copied from each server's own docs where the site could verify them.
- The Workflows section (/workflows) offers 26 curated bundles that combine skills and MCP servers for a whole job, such as a web app QA loop, an SEO content sprint, a cited research brief, or a Better Auth plus shadcn plus Resend auth flow, with setup steps in order and a difficulty level.
- The Tools section (/tools) covers about 60 infrastructure tools underneath agents: agent frameworks (LangGraph, Pydantic AI, CrewAI, Mastra), AI sandboxes, coding CLIs, MCP infrastructure, observability and evals, memory, vector databases and data backends, with filters for open source and self-hostable.
- Search with a command palette (Ctrl/Cmd+K), filters by category, platform, rank and recency, a "My Stack" collection, and submission forms for new skills and MCP servers.
- A Learn section publishes guides and news, for example how to vet a skill before installing it and coverage of the Agent Skills standard moving to the Linux Foundation.

## Best for
- Finding a well-regarded skill or MCP server for a specific job before searching GitHub by hand.
- Comparing MCP servers by whether they are official and how they scored in the site's audit.
- Picking a complete starter stack (skills plus MCP servers) for a task such as QA, SEO or research.
- Surveying agent frameworks, sandboxes and observability tools in one place.

## Quick start
There is nothing to install. Open the directory in a browser and search or filter:

```text
https://agenticskills.io/skills      # browse and filter agent skills
https://agenticskills.io/mcp         # browse MCP servers
https://agenticskills.io/workflows   # skill + MCP bundles for whole jobs
https://agenticskills.io/tools       # frameworks, sandboxes, observability
```

Each entry page links to the skill or server's own repo and install instructions; install from there.

## Things to know
- It is a directory, not a tool you run; install commands come from each listed project, so check the source repo before installing (the site itself publishes a guide on vetting skills).
- The site is reader-supported and states it may earn affiliate commissions on some tool links.
- Counts above (209 skills, 182 MCP servers, 26 workflows, 60 tools) were read from the site on Dec 24, 2026 and will change as the index grows.
- Not to be confused with agentskills.io, the site for the Agent Skills specification itself.
- Added from a direct link; no reel source was recorded.

## Links
- Site: https://agenticskills.io/
- Skills: https://agenticskills.io/skills
- MCP servers: https://agenticskills.io/mcp
- Workflows: https://agenticskills.io/workflows
- Tools: https://agenticskills.io/tools

## Related
- Category: [[Skills & Agent Frameworks]]
- See also: [[Awesome Claude Skills]] (another curated list of skills, as a GitHub repo)
- See also: [[Anthropic Skills]] (the official skills repo several of its top entries come from)
- See also: [[Claude Plugins Community]] (community plugin and skill catalog)
