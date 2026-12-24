---
type: tool
name: "Strix"
category: "Developer Tools & CLIs"
category_id: "dev-tools"
tool_type: "repo"
url: "https://github.com/usestrix/strix"
repo: "usestrix/strix"
status: "reviewed"
description: "Open-source AI pentesting tool where autonomous agents find, validate with PoCs and help fix app vulnerabilities."
tags:
  - "tool"
  - "category/dev-tools"
  - "security"
  - "pentesting"
  - "ai-agents"
  - "appsec"
  - "ci"
  - "python"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# Strix

> [!summary] Strix is an open-source AI penetration testing tool in which teams of autonomous agents run your app, find vulnerabilities, validate them with real proof-of-concept exploits and suggest fixes.

## What it does
- Runs autonomous AI pentesting agents in a Docker sandbox against a local codebase, a GitHub repository, a live web app, or an API spec (OpenAPI, Swagger or Postman) paired with its base URL.
- Gives agents a full offensive toolkit: a Caido-based HTTP interception proxy, browser automation for XSS/CSRF/auth flows, shell access, a Python exploit runtime, recon and OSINT, and static plus dynamic analysis.
- Uses a "graph of agents" where specialized agents for recon, exploitation and post-exploitation work in parallel, share findings and chain vulnerabilities.
- Covers OWASP Top 10 classes and beyond: access control, injection, SSRF/XXE/RCE, XSS, business-logic flaws, JWT and session issues, cloud misconfigurations and API security, with CVSS-scored findings and remediation guidance.
- Supports headless runs (`strix -n`) that exit non-zero when vulnerabilities are found, GitHub Actions on pull requests, a local results dashboard (`strix view`), custom MCP servers, and nine agent skills for Claude Code, Cursor or Codex (`npx skills add usestrix/strix`).
- Works with many LLM providers through LiteLLM, local models via `LLM_API_BASE`, or a ChatGPT Plus/Pro subscription; `strix cloud` drives the paid hosted platform from the terminal.

## Best for
- Developers who want a fast, automated security test of their own app with validated findings instead of noisy static-scan output.
- Adding a security gate to CI that scans changed files on every pull request.
- Bug bounty researchers automating recon and PoC generation on in-scope targets.

## Quick start
Requires Docker (running) and an LLM API key.

```bash
# Install Strix
curl -sSL https://strix.ai/install | bash

# Configure your AI provider
export STRIX_LLM="vercel_ai_gateway/zai/glm-5.3"
export LLM_API_KEY="your-api-key"

# Run your first security assessment
strix --target ./app-directory

# Open the results dashboard
strix view
```

The first run pulls the sandbox Docker image, and results are saved to `strix_runs/<run-name>`. Update later with `strix --update`.

## Things to know
- Authorized use only: Strix actively attacks the targets you give it, so only run it on systems you own or have explicit written permission to test, and stay in scope. Unauthorized testing is illegal in most jurisdictions.
- Some recommended frontier models require special security-research access programs from their providers.
- Configuration is saved to `~/.strix/cli-config.json`; the `strix view` link carries an access token, so share it carefully.
- The open-source CLI is free under Apache 2.0; Strix Cloud and Enterprise are paid offerings with autofix PRs, continuous scanning and compliance reports. Written mainly in Python (published on PyPI as `strix-agent`).
- Added from a direct link; no reel source was recorded.

## Repo facts
<!-- repo-facts:start -->
- Repo: [usestrix/strix](https://github.com/usestrix/strix) · Python · Apache-2.0
- Stars: 81,993 · Forks: 9,613 · Open issues: 785
- Homepage: https://strix.ai
- Topics: agents, ai-hacking, ai-penetration-testing, ai-pentesting, ai-security, artificial-intelligence, bug-bounty, code-quality, ctf-tools, cybersecurity, cybersecurity-tools, ethical-hacking, hacking, llm-security, offensive-security, penetration-testing, pentesting-tools, red-teaming, security, security-automation
- Last push: 2026-12-24
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links
- GitHub: https://github.com/usestrix/strix
- Site: https://strix.ai
- Docs: https://docs.strix.ai

## Related
- Category: [[Developer Tools & CLIs]]
- See also: [[ARTEMIS]] (another AI-driven offensive security agent)
- See also: [[Claude-BugHunter]] (agent-based bug hunting workflow)
- See also: [[DevOps Security Agent Skills]] (security skills for coding agents)
