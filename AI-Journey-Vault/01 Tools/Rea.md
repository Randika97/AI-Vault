---
type: tool
name: "Rea"
category: "Developer Tools & CLIs"
category_id: "dev-tools"
tool_type: "repo"
url: "https://github.com/morluto/rea"
repo: "morluto/rea"
status: "reviewed"
description: "Reverse Engineer Anything: lets coding agents inspect apps, websites and binaries locally and explain features with evidence."
tags:
  - "tool"
  - "category/dev-tools"
  - "reverse-engineering"
  - "binaries"
  - "security"
  - "dev-tools"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# Rea

> [!summary] REA ("Reverse Engineer Anything") lets your coding agent look inside apps, games, websites and binaries locally, explain how a feature works with evidence, and help rebuild it.

## What it does

- MCP server + CLI (`rea-agents` on npm) that gives agents reverse-engineering tools and returns **evidence**: functions, module relationships, network requests, and the limits of what was examined.
- Covers native binaries, JavaScript/Electron apps, websites, .NET assemblies, Android apps, firmware, and recorded runtime or network activity.
- Native decompilation through Hopper, Ghidra, IDA or Kuna; live inspection with Frida, GDB or Rizin.
- Can build local practice environments (recorded web sessions, Linux desktop apps) so an agent can rehearse and verify a task.
- Showcases include tracing Notion's copy-to-clipboard path, rebuilding Aegis 2FA code generation, and solving a CTF flag checker.

## Best for

- "How does feature X in this app work?" questions answered with actual code evidence.
- Security research, CTFs, interoperability and software preservation.
- Using Ghidra or IDA through an AI agent instead of by hand.

## Quick start

Needs Node.js. Run from a trusted folder outside the project you will analyze:

```bash
npx rea-agents setup
```

Pick your agent, approve the plan (it backs up your config), restart the agent, then ask a specific question about a target. Single CLI analysis:

```bash
npx -y rea-agents@latest analyze-javascript-application /path/to/app --json
```

Update later with `npx rea-agents@latest setup`.

## Things to know

- Runs locally on artifacts you have; the guide at https://rea.tools/get-started/ walks through each OS and agent.
- Only for software you own or are authorized to examine. Commercial tools (IDA, Hopper, JEB) need your own legitimate licenses.
- Get it only from the repo, rea.tools, or the `rea-agents` npm package.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [morluto/rea](https://github.com/morluto/rea) · TypeScript · MIT
- Stars: 508,366 · Forks: 121,113 · Open issues: 1,202
- Homepage: https://rea.tools
- Topics: agent-skills, ai, android, claude-code, cli, cpp, dsh-plugin, html, java, javascript, linux, mcp, nodejs, python, rea, react, rust, security, touhou, typescript
- Last push: 2026-12-23
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/morluto/rea
- Site and guides: https://rea.tools
- npm: https://www.npmjs.com/package/rea-agents

## Related

- Category: [[Developer Tools & CLIs]]
