---
type: tool
name: "Chrome DevTools MCP"
category: "Skills & Agent Frameworks"
category_id: "skills-prompts"
tool_type: "repo"
url: "https://github.com/ChromeDevTools/chrome-devtools-mcp"
repo: "ChromeDevTools/chrome-devtools-mcp"
status: "reviewed"
description: "Official Chrome MCP server and CLI that lets coding agents control and inspect a live Chrome browser for automation, debugging and performance work."
tags:
  - "tool"
  - "category/skills-prompts"
  - "mcp"
  - "chrome"
  - "devtools"
  - "browser-automation"
  - "debugging"
  - "performance"
  - "google"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# Chrome DevTools MCP

> [!summary] Google's official MCP server and CLI that let coding agents control and inspect a live Chrome browser with the full power of Chrome DevTools for automation, debugging, and performance analysis.

## What it does
- Runs as an MCP server (`chrome-devtools-mcp`) that gives agents such as Claude, Cursor, Copilot, Codex, Gemini CLI, and Antigravity a real Chrome browser to drive.
- Records performance traces with Chrome DevTools and turns them into actionable insights, optionally adding real-user field data from the Chrome UX Report (CrUX).
- Debugs pages: inspects network requests, takes screenshots, and reads console messages with source-mapped stack traces.
- Automates actions through Puppeteer and waits for their results automatically, which makes browser steps more reliable.
- Includes a `chrome-devtools` CLI so you can use the same tools from a terminal or shell script without MCP (for example `navigate_page`, `take_screenshot`, `stop`).
- Ships agent skills for common jobs: accessibility audits, cookie and session debugging, Largest Contentful Paint optimization, memory-leak hunting, and connection troubleshooting. A `--slim` flag exposes a smaller tool set for basic browsing.

## Best for
- Letting a coding agent check its own frontend changes in a real browser and read console or network errors.
- Performance work, such as asking the agent to profile a page and suggest fixes for LCP.
- Debugging accessibility, cookies, authentication flows, and memory leaks with agent help.
- Building a browser subagent into your own agent product (the Gemini CLI browser agent is the reference implementation).

## Quick start
Add the server to your MCP client config (needs Node.js LTS, npm, and current stable Chrome):

```json
{
  "mcpServers": {
    "chrome-devtools": {
      "command": "npx",
      "args": ["-y", "chrome-devtools-mcp@latest"]
    }
  }
}
```

Test it with a first prompt:

```text
Check the performance of https://developers.chrome.com
```

Or install the plugin, which includes the server and all skills, in Claude Code:

```text
/plugin marketplace add ChromeDevTools/chrome-devtools-mcp
/plugin install chrome-devtools-mcp@chrome-devtools-plugins
```

Use the CLI without MCP:

```bash
npm i chrome-devtools-mcp@latest -g
chrome-devtools navigate_page 1 --url "https://developers.chrome.com"
chrome-devtools take_screenshot 1 --filePath screenshot.png
chrome-devtools stop
```

## Things to know
- The server exposes everything in the browser instance to the MCP client, so avoid using it with sensitive or personal data you do not want the agent to see.
- Google collects usage statistics by default. Opt out with `--no-usage-statistics` or by setting `CHROME_DEVTOOLS_MCP_NO_USAGE_STATISTICS`. Performance tools may send trace URLs to the CrUX API; disable that with `--no-performance-crux`.
- Only Google Chrome and Chrome for Testing are officially supported. Other Chromium browsers may work but are not guaranteed.
- The browser starts only when the agent first calls a tool that needs it, not when the server connects.
- Update the skills whenever you update the server, because outdated skills can describe tools or parameters that have changed.
- The GitHub repo is a read-only mirror. The source lives in `for_agents/` in DevTools Frontend, and issues go to the Chromium issue tracker. Written in TypeScript.
- Added from a direct link; no reel source was recorded.

## Repo facts
<!-- repo-facts:start -->
- Repo: [ChromeDevTools/chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp) · TypeScript · BSD-3-Clause
- Stars: 64,486 · Forks: 4,575 · Open issues: 0
- Homepage: https://developer.chrome.com/docs/devtools/agents
- Topics: browser, chrome, chrome-devtools, debugging, devtools, mcp, mcp-server, puppeteer
- Last push: 2026-12-24
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links
- GitHub: https://github.com/ChromeDevTools/chrome-devtools-mcp
- npm: https://www.npmjs.com/package/chrome-devtools-mcp
- Docs: https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/main/docs/tool-reference.md

## Related
- Category: [[Skills & Agent Frameworks]]
- See also: [[agent-browser]] (another way to give agents browser control)
- See also: [[NotebookLM MCP]] (another MCP server built on driving Chrome)
- See also: [[Frontend Design Skill]] (pairs well for checking agent-built UI in a real browser)
