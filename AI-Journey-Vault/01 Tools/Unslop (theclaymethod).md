---
type: tool
name: "Unslop (theclaymethod)"
category: "Skills & Agent Frameworks"
category_id: "skills-prompts"
tool_type: "skill"
url: "https://github.com/theclaymethod/unslop"
repo: "theclaymethod/unslop"
status: "reviewed"
description: "Agent skill with standalone Python scanners that finds AI-sounding writing and makes targeted edits while preserving facts, meaning and voice."
tags:
  - "tool"
  - "category/skills-prompts"
  - "agent-skill"
  - "writing"
  - "ai-detection"
  - "humanizer"
  - "python"
  - "claude-code"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# Unslop (theclaymethod)

> [!summary] An agent skill with standalone Python scanners that finds formulaic, AI-sounding writing and makes targeted edits while preserving meaning, facts and your own voice.

## What it does
- Offers four commands: `/unslop teach` builds a reusable voice from your writing samples, `/unslop cleanup` flags AI tells as reviewable suggestions without changing anything, `/unslop rewrite` (the default) diagnoses and rebuilds a draft, and `/unslop mimic` writes in a taught voice.
- Detects problems with three deterministic scanners that return JSON: a phrase layer (`banned_phrase_scan.py`), a structure layer for rhythm and listicle tells (`structure_scan.py`), and a silhouette layer that scores how ideas are arranged (`silhouette_scan.py`).
- Catches families such as throat-clearing openers, "it's not X, it's Y" contrasts, significance inflation, vague attribution, business jargon, chatbot residue, emoji headers and em-dash overuse, while sparing literal domain uses of the same words.
- Protects meaning during rewrites: `validate_preservation.py` checks that numbers, names, dates, units and negations survive, with magnitude awareness so "$47.3M" cannot silently become "$47.3 billion".
- Ships voice presets (crisp, warm, expert, story), a 40-point scoring rubric, and an optional sync with Wikipedia's "Signs of AI writing" guide.
- Is built eval-first: every pattern has a test row, and a `/unslop contribute` flow turns a newly spotted tell into a test and pull request.

## Best for
- Cleaning AI-drafted blog posts, LinkedIn posts, docs and emails so they read like a person wrote them.
- Running the scanners in CI or as a pre-publish check on documentation, without loading the agent skill at all.
- Teaching an agent to draft in your own writing voice, then checking drafts with "does this sound like me?" scores.
- Editing regulated text (legal, medical, security) where hedges and facts must not be dropped, using `--strict` preservation checks.

## Quick start
Install with the Skills CLI (recommended):

```bash
# Claude Code, global
npx skills add theclaymethod/unslop -g -a claude-code

# Several agents at once
npx skills add theclaymethod/unslop -g -a claude-code -a cursor -a codex
```

Manual install:

```bash
git clone https://github.com/theclaymethod/unslop.git ~/dev/unslop
ln -s ~/dev/unslop ~/.claude/skills/unslop
```

Use the standalone scanners (Python 3.8+, standard library only):

```bash
python3 scripts/banned_phrase_scan.py < input.txt
python3 scripts/structure_scan.py --genre docs < README.md
python3 scripts/silhouette_scan.py < input.txt
python3 scripts/validate_preservation.py original.txt transformed.txt
```

## Things to know
- This is a writing and prose skill. It is a different project from [[Unslop (heydamir)]], which redesigns AI-looking UI.
- The README is candid that the latest independent benchmark result is a "no-ship": the skill improved recall and repair over a plain model, but had not yet met its precision, damage and whole-document safety bar. Treat it as beta.
- English only. Non-English input is detected and declined.
- Follows the Agent Skills specification, so it works with Claude Code, Cursor, Codex, OpenCode, Cline, Roo Code and other compatible agents.
- Requires Python 3.8+ for the scripts. Licensed MIT.
- Added from a direct link; no reel source was recorded.

## Repo facts
<!-- repo-facts:start -->
- Repo: [theclaymethod/unslop](https://github.com/theclaymethod/unslop) · Python · No license listed
- Stars: 1,386 · Forks: 79 · Open issues: 16
- Last push: 2026-11-14
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links
- GitHub: https://github.com/theclaymethod/unslop
- Docs: https://github.com/theclaymethod/unslop/blob/main/README.md

## Related
- Category: [[Skills & Agent Frameworks]]
- See also: [[Humanizer]] (another skill for removing AI writing patterns from text)
- See also: [[Caveman]] (a skill that changes how an agent writes its output)
