---
type: tool
name: "Humanizer"
category: "AI Apps & Media"
category_id: "ai-apps-media"
tool_type: "skill"
url: "https://github.com/blader/humanizer"
repo: "blader/humanizer"
status: "reviewed"
description: "Agent skill that rewrites AI-sounding English prose to read naturally, checking drafts against 26 known AI writing patterns."
tags:
  - "tool"
  - "category/ai-apps-media"
  - "writing"
  - "editing"
  - "agent-skill"
  - "claude-code"
  - "prose"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# Humanizer

> [!summary] Humanizer is an agent skill that rewrites AI-sounding English prose so it reads like a person wrote it, by checking drafts against 26 known AI writing patterns.

## What it does
- Reads the whole draft first, keeps specific details that sound like the writer, and rewrites passages that feel generic, stiff or padded. Before returning, it checks the rewrite against the original so quotes, numbers and conclusions stay intact.
- Checks 26 writing patterns drawn from Wikipedia's "Signs of AI writing", grouped into staging ("not X but Y", dramatic one-line closers), rhythm (forced triads, dashes everywhere), inflation (words like "delve", sales language, borrowed authority), formatting (decorative bold and headings) and chatbot leftovers ("Great question!").
- Weaker signals only trigger when other tells appear nearby, and drafts that already read well are left alone.
- Can match your voice: paste two or three paragraphs of your own writing as a sample, and it uses that for style while taking facts only from the draft.
- Supports several modes: `Humanize this:` for a rewrite, `Humanize this and show the edits.` for an explanation, `Review this for AI writing patterns. Don't rewrite it.` for feedback only, and file edits that skip code, data, metadata and link targets. Clients with skill shortcuts can run `/humanizer`.

## Best for
- Cleaning up AI-drafted emails, release notes, blog posts and support replies before sending them.
- Getting a checklist-style review of where a piece of writing sounds machine-generated.
- Rewriting announcements or messages so they match your usual tone.

## Quick start
Any agent supported by the Skills CLI:

```bash
npx skills add blader/humanizer
```

Claude Code plugin (needs Claude Code 2.1.142 or newer):

```text
/plugin marketplace add blader/humanizer
/plugin install humanizer@humanizer
```

Cursor or Codex as a global skill:

```bash
npx skills add blader/humanizer --global --agent cursor
npx skills add blader/humanizer --global --agent codex
```

Then paste a draft:

```text
Humanize this:

We're excited to announce Undo Send. It's not just a 10-second delay — it's
a smarter way to catch typos or missing attachments. Send with confidence.
```

## Things to know
- English prose only. The author states it is not built to bypass AI detectors, and in a community test AI detectors still flagged most rewrites.
- It can add specific facts that were not in your draft, so check new details before publishing; ask it to use only the facts you supplied for a strict copyedit.
- Also installable through the GitHub CLI (`gh skill install blader/humanizer humanizer`), pi, the Codex plugin marketplace, or by uploading the repo ZIP as a skill in Claude.ai and Claude Desktop. Without a terminal you can paste `SKILL.md` into any chat.
- The project is essentially a Markdown prompt (`SKILL.md`) with a small Python validation script. MIT licensed, with a changelog and active issue tracker.
- Added from a direct link; no reel source was recorded.

## Repo facts
<!-- repo-facts:start -->
- Repo: [blader/humanizer](https://github.com/blader/humanizer) · Python · MIT
- Stars: 84,088 · Forks: 6,704 · Open issues: 16
- Homepage: https://skills.sh/blader/humanizer
- Topics: agent-skills, ai-humanizer, ai-writing, chatgpt, claude, claude-code, codex, cursor, humanize-ai-text, humanizer, llm, prompt-engineering, writing-tools
- Last push: 2026-12-24
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links
- GitHub: https://github.com/blader/humanizer
- Docs: https://github.com/blader/humanizer/blob/main/SKILL.md
- Source list: https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing

## Related
- Category: [[AI Apps & Media]]
- See also: [[Caveman]] (another skill that changes how an agent writes)
- See also: [[Anthropic Skills]] (official skills with the same SKILL.md format)
