---
type: tool
name: "Impeccable"
category: "Design & Frontend"
category_id: "design-frontend"
tool_type: "skill"
url: "https://github.com/pbakaus/impeccable"
repo: "pbakaus/impeccable"
status: "reviewed"
description: "Design skill, CLI and detector for coding agents that removes AI slop UI, polishes interfaces and audits design quality."
tags:
  - "tool"
  - "category/design-frontend"
  - "design"
  - "frontend"
  - "agent-skills"
  - "ui"
  - "accessibility"
  - "lint"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# Impeccable

> [!summary] A design skill, CLI and detector for AI coding agents that removes generic "AI slop" UI, steers and polishes interfaces with 24 commands, and checks results with UX critiques, technical audits and 63 deterministic anti-pattern rules.

## What it does
- It installs an `/impeccable` skill into your coding agent. `init` reads your code and writes `PRODUCT.md`, and `document` captures your visual system in `DESIGN.md`, so later commands stay on-brand.
- Its 24 commands are grouped as Steer (`bolder`, `quieter`, `distill`, `colorize`, `typeset`, `layout`, `animate`, `delight`, `overdrive`), Review (`critique`, `audit`), Finish (`polish`, `harden`, `clarify`, `adapt`, `optimize`, `onboard`), Iterate live (`live`, `generate`) and Plan (`shape`, `init`, `document`, `extract`).
- `critique` scores a design against usability heuristics, and `audit` checks accessibility, performance, theming and responsiveness, ranking findings from P0 (blocking) to P3 (polish).
- A slop detector with 63 deterministic rules (no LLM or API key) flags tells like overused fonts, purple-to-blue gradients, nested cards and cramped padding. It runs as an agent hook, as a CLI with JSON, SARIF, GitHub and GitLab output for CI, and as a Chrome extension.
- `/impeccable live` overlays your running dev server (Vite, Next, SvelteKit, Astro, Nuxt or plain HTML) so you can pick an element, cycle through variants and write the chosen one back to source.
- Setting `## Platform` in `PRODUCT.md` to `ios`, `android` or `adaptive` switches the design commands to Apple HIG or Material 3.

## Best for
- Making AI-built interfaces look intentional instead of the default AI look.
- Reviewing and polishing one existing component or page at a time, for example "critique the pricing cards".
- Adding a design-quality gate to CI with SARIF or GitLab Code Quality reports.
- Iterating on UI variants directly in the browser.

## Quick start
From your project root:

```bash
npx impeccable install
```

Reload your coding tool, then run in your agent:

```text
/impeccable init
/impeccable critique the pricing cards
```

On Codex, use `$impeccable init` instead.

Run the detector without an agent:

```bash
npx impeccable detect src/
npx impeccable detect https://example.com
npx impeccable detect --sarif src/ > impeccable.sarif
```

Claude Code plugin alternative: `/plugin marketplace add pbakaus/impeccable`, then install Impeccable from `/plugin`.

## Things to know
- Apache 2.0 license, created by Paul Bakaus. It started from Anthropic's frontend-design skill. Main language is JavaScript (npm package `impeccable`, Node 18.19+ needed only for `npx`).
- Works with Claude Code, Grok Build, Codex CLI, GitHub Copilot, Gemini CLI, OpenCode, Antigravity, Kiro, Trae, Hermes Agent and more. No account is needed.
- Design hooks run outside model approval in Claude Code, so review installed hooks before unattended runs. Live mode is for local checkouts only and may run a `package.json` validation script.
- Anonymous telemetry about chosen design directions is opt-in when first asked. Turn it off with `npx impeccable telemetry off` or `DO_NOT_TRACK=1`, or skip all network fetches with `IMPECCABLE_OFFLINE=1`.
- The detector, live mode and edit hook are web-only; native app support covers the design commands and audit.
- Added from a direct link; no reel source was recorded.

## Repo facts
<!-- repo-facts:start -->
- Repo: [pbakaus/impeccable](https://github.com/pbakaus/impeccable) · Rust · Apache-2.0
- Stars: 130,441 · Forks: 7,979 · Open issues: 71
- Homepage: https://impeccable.style
- Topics: agent-skills, ai, anti-slop, design, slop
- Last push: 2026-12-24
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links
- GitHub: https://github.com/pbakaus/impeccable
- Site and docs: https://impeccable.style/docs
- Chrome extension: https://chromewebstore.google.com/detail/impeccable/bdkgmiklpdmaojlpflclinlofgjfpabf

## Related
- Category: [[Design & Frontend]]
- See also: [[Frontend Design Skill]] (Anthropic's skill that Impeccable started from)
- See also: [[Taste Skill]] (another skill for less generic agent-built UI)
- See also: [[UI UX Pro Max]] (another design-intelligence skill for coding agents)
- See also: [[Unslop (heydamir)]] (another anti-slop tool)
