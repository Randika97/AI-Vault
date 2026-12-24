---
type: tool
name: "n8n-mcp"
category: "Skills & Agent Frameworks"
category_id: "skills-prompts"
tool_type: "repo"
url: "https://github.com/czlonkowski/n8n-mcp"
repo: "czlonkowski/n8n-mcp"
status: "reviewed"
description: "MCP server that lets Claude, ChatGPT, Cursor, and other AI assistants debug, edit, validate, test, and build workflows on any n8n instance."
tags:
  - "tool"
  - "category/skills-prompts"
  - "mcp"
  - "n8n"
  - "automation"
  - "workflows"
  - "claude"
  - "server"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# n8n-mcp

> [!summary] n8n-mcp is an open-source MCP server that lets AI assistants such as Claude, ChatGPT, and Cursor operate n8n: read failed executions, edit and validate workflows, test them, manage credentials, and build new workflows.

## What it does

- Debugging: `n8n_executions` with `mode: "error"` returns the error, the failing node, and sample input items.
- Editing: `n8n_update_partial_workflow` applies targeted node and connection changes instead of resending the whole workflow, and snapshots versions first so `n8n_workflow_versions` can diff and roll back.
- Validation and repair: `validate_node`, `validate_workflow`, and `n8n_validate_workflow` catch unknown nodes, missing fields, and broken connections or expressions; `n8n_autofix_workflow` fixes common issues.
- Bundled offline knowledge of 4,213 n8n nodes and 2,352 workflow templates, so documentation and validation tools work without connecting to n8n.
- Instance management: credentials, data tables, folders, variables, and a security audit (`n8n_audit_instance`); can also route to n8n's built-in MCP server through one connection.
- Runs locally via npx or Docker, or as a hosted service; supports several n8n instances and a read-only mode via `DISABLED_TOOLS`.

## Best for

- Letting Claude or Cursor build n8n workflows from real node schemas instead of guessing.
- Diagnosing why an n8n workflow execution failed.
- Managing several n8n instances (production, staging, clients) from one AI assistant.
- Validating and auto-fixing workflows before deploying them.

## Quick start

Run it locally with npx (Node.js required), then add it to your MCP client config:

```bash
npx n8n-mcp
```

```json
{
  "mcpServers": {
    "n8n-mcp": {
      "command": "npx",
      "args": ["n8n-mcp"],
      "env": {
        "MCP_MODE": "stdio",
        "LOG_LEVEL": "error",
        "DISABLE_CONSOLE_OUTPUT": "true",
        "N8N_API_URL": "https://your-n8n-instance.com",
        "N8N_API_KEY": "your-api-key"
      }
    }
  }
}
```

Leave out `N8N_API_URL` and `N8N_API_KEY` to use only the documentation and validation tools. The hosted option at dashboard.n8n-mcp.com needs no install (free tier: 100 tool calls per day).

## Things to know

- MIT licensed; it is a separate project from n8n's own built-in instance MCP server, even though n8n docs sometimes use `n8n-mcp` as a connection name.
- Management tools need an n8n instance with the Public API enabled and an API key.
- It can change live workflows: the README advises testing on a copy or staging instance, and warns that edits made in the n8n UI at the same time get overwritten.
- `MCP_MODE: "stdio"` is required for Claude Desktop, otherwise you see JSON parsing errors.
- The hosted service is run by the author; a companion n8n-skills repo adds Claude skills for building workflows.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [czlonkowski/n8n-mcp](https://github.com/czlonkowski/n8n-mcp) · TypeScript · MIT
- Stars: 23,443 · Forks: 3,687 · Open issues: 65
- Homepage: https://www.n8n-mcp.com/
- Topics: mcp, mcp-server, n8n, workflows
- Last push: 2026-12-21
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/czlonkowski/n8n-mcp
- Hosted dashboard: https://dashboard.n8n-mcp.com
- Site: https://www.n8n-mcp.com
- Companion skills: https://github.com/czlonkowski/n8n-skills

## Related

- Category: [[Skills & Agent Frameworks]]
