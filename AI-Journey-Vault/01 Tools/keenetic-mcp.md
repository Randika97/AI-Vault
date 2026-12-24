---
type: tool
name: "keenetic-mcp"
category: "Skills & Agent Frameworks"
category_id: "skills-prompts"
tool_type: "plugin"
url: "https://github.com/salatmaster/keenetic-mcp"
repo: "salatmaster/keenetic-mcp"
status: "reviewed"
description: "MCP server and agent plugins to manage Keenetic and Netcraze routers (devices, Wi-Fi, VPN routing, isolated segments) via the router's RCI API."
tags:
  - "tool"
  - "category/skills-prompts"
  - "mcp-server"
  - "router"
  - "networking"
  - "vpn"
  - "homelab"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# keenetic-mcp

> [!summary] keenetic-mcp is an MCP server plus Claude Code and Codex plugins that let an AI agent configure Keenetic and Netcraze routers (devices, Wi-Fi, VPN routing, isolated segments) through the router's own RCI API.

## What it does

- It runs on your computer and talks to the router's RCI API (a JSON mirror of its command-line tree) over the LAN, so nothing is installed on the router and no cloud is involved.
- Change tools include `update_device` (rename, block, assign a routing policy, schedule, or priority), `create_segment` and `delete_segment` (guest or IoT networks with their own Wi-Fi, DHCP, isolation, and optional VPN), `set_interface_state`, and `save_config`.
- Read tools cover devices, policies, segments, interfaces, Wi-Fi status, internet status, routes, system info, config state, backups, and router-side `ping` and `traceroute`; `rci_call` reaches any other API path.
- Safety design: it backs up the config before the first change, reads every change back from the router to verify it, rolls back multi-step segment creation on failure, and never saves on its own, so a reboot undoes unsaved changes.
- The plugins add four skills (`keenetic-rci`, `keenetic-safe-changes`, `keenetic-segments`, `keenetic-troubleshoot`) that teach the agent the router's quirks.
- A `--read-only` mode removes all write tools, and named profiles (`init --profile <name>`, `KEENETIC_PROFILE`) handle several routers.

## Best for

- Routing only specific devices (for example a TV and a work laptop) through a WireGuard VPN with one sentence.
- Creating an isolated smart-home or guest Wi-Fi network correctly, including the VLAN the web UI needs.
- Troubleshooting "the internet is down" or finding bandwidth hogs on a home network.

## Quick start

Claude Code:

```
/plugin marketplace add salatmaster/keenetic-mcp
/plugin install keenetic@keenetic
npx -y keenetic-mcp init
```

Codex:

```
codex plugin marketplace add salatmaster/keenetic-mcp
codex plugin add keenetic@keenetic
npx -y keenetic-mcp init
```

Cursor, Claude Desktop, or another MCP client:

```json
{
  "mcpServers": {
    "keenetic": { "command": "npx", "args": ["-y", "keenetic-mcp"] }
  }
}
```

Then run `npx -y keenetic-mcp init` once; the wizard finds the router from your default gateway, verifies it, and stores the password in the system keychain.

## Things to know

- It only works with Keenetic and Netcraze routers on firmware 5.1 or 5.2; the README lists the specific models that have been tested.
- On firmware 5.2, use Node 24.7 or later, because newer 5.2 builds accept only the newer login scheme.
- In containers, set `KEENETIC_HOST`, `KEENETIC_USER`, and `KEENETIC_PASSWORD` instead of using the keychain.
- Tool output is sent to your agent's model like any other context, but the password never appears in it.
- License is MIT; not affiliated with Keenetic or Netcraze.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [salatmaster/keenetic-mcp](https://github.com/salatmaster/keenetic-mcp) · TypeScript · MIT
- Stars: 43 · Forks: 8 · Open issues: 3
- Homepage: https://www.npmjs.com/package/keenetic-mcp
- Topics: claude, claude-code, claude-plugin, codex, home-network, keenetic, keeneticos, mcp, mcp-server, model-context-protocol, ndms, netcraze, network-automation, rci, router, vpn, wifi
- Last push: 2026-12-20
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/salatmaster/keenetic-mcp
- npm: https://www.npmjs.com/package/keenetic-mcp

## Related

- Category: [[Skills & Agent Frameworks]]
