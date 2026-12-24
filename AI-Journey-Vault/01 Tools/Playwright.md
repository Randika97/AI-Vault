---
type: tool
name: "Playwright"
category: "Developer Tools & CLIs"
category_id: "dev-tools"
tool_type: "repo"
url: "https://playwright.dev"
repo: "microsoft/playwright"
status: "reviewed"
description: "Microsoft framework for cross-browser web testing and automation, with a test runner, library, MCP server, and CLI for AI agents."
tags:
  - "tool"
  - "category/dev-tools"
  - "testing"
  - "e2e"
  - "browser-automation"
  - "mcp"
  - "typescript"
  - "microsoft"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# Playwright

> [!summary] Playwright is Microsoft's open-source framework for web testing and automation that drives Chromium, Firefox, and WebKit through one API, for end-to-end tests, scripts, and AI agents.

## What it does
- Playwright Test is a full test runner (`npx playwright test`) that runs tests in parallel across Chromium, Firefox, and WebKit, headless by default, with each test in its own isolated browser context.
- Auto-waits for elements to be actionable and uses web-first assertions that retry automatically, plus user-facing locators such as `getByRole`, `getByLabel`, and `getByTestId`.
- Captures traces, screenshots, and videos on failure; the Trace Viewer (`npx playwright show-trace trace.zip`) shows every action, DOM snapshot, network request, and console message.
- The Playwright library (`npm i playwright`) handles scripting jobs without a test runner: screenshots, PDF generation, mobile device emulation, and network interception.
- For AI agents it offers Playwright MCP (browser control through accessibility snapshots with element refs, no vision model needed) and Playwright CLI (`playwright-cli`), a more token-efficient command interface for coding agents.
- The VS Code extension runs and debugs tests, records new tests with CodeGen, and picks locators by hovering over elements.

## Best for
- Cross-browser end-to-end testing of web apps in CI.
- Browser automation scripts: scraping, screenshots, PDFs, and mocking network requests.
- Giving Claude Code, Copilot, or other agents reliable browser control through MCP or the CLI.

## Quick start
End-to-end testing:

```bash
npm init playwright@latest
npx playwright test
```

Browser control for AI agents:

```bash
# Playwright MCP in Claude Code
claude mcp add playwright npx @playwright/mcp@latest

# Or the token-efficient CLI for coding agents
npm install -g @playwright/cli@latest
playwright-cli open https://demo.playwright.dev/todomvc/ --headed
```

## Things to know
- Written in TypeScript and requires Node.js 20 or newer; official ports exist for Python, .NET, and Java.
- Runs headless or headed on Linux, macOS, and Windows; Chromium uses Chrome for Testing by default, and `npx playwright install` downloads the browsers.
- Apache 2.0 licensed and actively maintained by Microsoft.
- Added from a direct link; no reel source was recorded.

## Repo facts
<!-- repo-facts:start -->
- Repo: [microsoft/playwright](https://github.com/microsoft/playwright) · TypeScript · Apache-2.0
- Stars: 103,327 · Forks: 7,291 · Open issues: 25
- Homepage: https://playwright.dev
- Topics: automation, chrome, chromium, e2e-testing, electron, end-to-end-testing, firefox, javascript, playwright, test, test-automation, testing, testing-tools, web, webkit
- Last push: 2026-12-24
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links
- GitHub: https://github.com/microsoft/playwright
- Site and docs: https://playwright.dev
- MCP server: https://github.com/microsoft/playwright-mcp
- CLI for agents: https://github.com/microsoft/playwright-cli

## Related
- Category: [[Developer Tools & CLIs]]
- See also: [[agent-browser]] (another browser automation tool built for AI agents)
- See also: [[Chrome DevTools MCP]] (an alternative MCP server for browser control and debugging)
