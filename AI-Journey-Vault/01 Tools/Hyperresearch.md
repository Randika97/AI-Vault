---
type: tool
name: "Hyperresearch"
category: "Research, Data & RAG"
category_id: "research-data"
tool_type: "repo"
url: "https://github.com/jordan-gibbs/hyperresearch"
repo: "jordan-gibbs/hyperresearch"
status: "reviewed"
description: "Deep research harness for Claude Code and Codex: a 16-step pipeline producing cite-checked reports with a persistent searchable source vault."
tags:
  - "tool"
  - "category/research-data"
  - "deep-research"
  - "claude-code"
  - "codex"
  - "python"
  - "citations"
  - "scholarly-search"
  - "mcp"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# Hyperresearch

> [!summary] Hyperresearch is a Python deep-research harness that turns Claude Code or OpenAI Codex into a deep research agent, running a 16-step pipeline that produces an adversarially audited, cite-checked report and keeps every source in a persistent searchable vault.

## What it does
- Takes one prompt and runs a tier-adaptive pipeline: decompose the question, sweep the web and scholarly sources with parallel fetcher subagents, find contradictions, investigate in depth, write three drafts, synthesize, then attack the draft with four critics and apply only surgical "patch, never regenerate" edits.
- Verifies before shipping: a skeptical cite-checker audits whether each source supports its sentence, quoted text must exist verbatim in the vault, and citing a retracted paper without saying so blocks the report.
- Searches eight scholarly and specialist sources in one call with `hpr scholar search`: OpenAlex, Crossref, CORE, DOAB, ClinicalTrials.gov, SEC EDGAR and FRED, deduplicated by DOI and title, and finds legal open-access full text through Unpaywall, Europe PMC and CORE.
- Stores every source as markdown with YAML frontmatter in `research/notes/`, indexed in SQLite, so later sessions search the vault before fetching; it supports full-text and optional semantic search, a link graph, quality scoring, deduplication, and export.
- Scales by tier and gear: a `light` path takes about 30 to 40 minutes, the default `full` tier about 1.5 to 2.5 hours, and an experimental `dissertation` tier 4 to 8 hours; `hyperresearch profile use premier` raises source targets to 100 to 130.
- Makes runs resumable and budgeted (`run resume`, `run init --budget 50`), and offers an MCP server (`hyperresearch mcp`) and a local web UI (`hyperresearch serve --open`) for using the vault outside Claude Code.

## Best for
- Long, well-sourced research reports such as competitor analyses, due diligence, literature reviews and market research.
- Academic, medical, financial and economic questions that benefit from papers, clinical trials, SEC filings and FRED data.
- Building a reusable research library that grows across sessions instead of one-shot answers.

## Quick start
Requires Python 3.11 to 3.14 and Claude Code or the OpenAI Codex CLI.

```bash
cd your-project
pip install hyperresearch

hyperresearch install                    # Claude Code, then: /hyperresearch <anything>
hyperresearch install . --target codex   # OpenAI Codex, then: $hyperresearch <anything>
```

Or install the bootstrap skill as a Claude Code plugin (it still needs the pip package):

```text
/plugin marketplace add jordan-gibbs/hyperresearch
/plugin install hyperresearch@hyperresearch
```

On Codex, start the session with file writes and network enabled:

```bash
codex --sandbox workspace-write -c sandbox_workspace_write.network_access=true
```

## Things to know
- It uses a lot of model calls: Opus for drafting and critics, Sonnet for fetching and analysis by default, configurable per role in `.hyperresearch/config.toml`. Usage scales with tier, gear and corpus size.
- The README says Codex support ships in the next PyPI release; until then install from GitHub with `pip install git+https://github.com/jordan-gibbs/hyperresearch`. The Codex port has no browser lane and its tool locks are instructions rather than enforcement.
- Several optional providers need API keys (Exa, Tavily, Firecrawl, CORE, FRED). Set `HYPERRESEARCH_CONTACT_EMAIL` for SEC EDGAR and the OpenAlex and Crossref polite pools.
- The lint gate catches structural failures, not factual errors; the author says accuracy is still your call. CAPTCHAs, 2FA and logins are never solved automatically.
- A hosted version (hyperresearch.ai) offers the same pipeline plus a REST API and remote MCP; the author claims it ranks first on the DRACO deep-research benchmark at 77.7.
- Written in Python (pyproject, package version 0.13.3, alpha). MIT licensed.
- Added from a direct link; no reel source was recorded.

## Repo facts
<!-- repo-facts:start -->
- Repo: [jordan-gibbs/hyperresearch](https://github.com/jordan-gibbs/hyperresearch) · Python · MIT
- Stars: 5,484 · Forks: 555 · Open issues: 27
- Homepage: https://hyperresearch.ai
- Topics: agents, agentskills, citations, claude-code, codex, codex-plugin, codex-skill, deep-research, deep-research-agent, deepresearch, mcp-server, research, research-agent, research-tools
- Last push: 2026-12-08
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links
- GitHub: https://github.com/jordan-gibbs/hyperresearch
- PyPI: https://pypi.org/project/hyperresearch/
- Site: https://hyperresearch.ai/

## Related
- Category: [[Research, Data & RAG]]
- See also: [[last30days]] (lighter research skill focused on recent discussion)
- See also: [[Agent-Reach]] (gives agents access to more web platforms for research)
- See also: [[NotebookLM MCP]] (another way to ground answers in a source library)
