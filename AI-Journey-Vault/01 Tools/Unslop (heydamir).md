---
type: tool
name: "Unslop (heydamir)"
category: "Design & Frontend"
category_id: "design-frontend"
tool_type: "skill"
url: "https://github.com/heydamir/unslop"
repo: "heydamir/unslop"
status: "reviewed"
description: "Agent skill for Claude Code, Codex and Antigravity that audits AI-looking vibecoded UI and redesigns it pass by pass into a distinctive interface."
tags:
  - "tool"
  - "category/design-frontend"
  - "claude-code"
  - "codex"
  - "agent-skill"
  - "ui-design"
  - "frontend"
  - "redesign"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# Unslop (heydamir)

> [!summary] An agent skill for Claude Code, Codex and Google Antigravity that audits vibecoded, AI-looking UI and redesigns it, pass by pass, into an interface with its own character.

## What it does
- Starts with an audit that lists every sign of "UI slop" and where it lives, such as purple gradients, glows, emoji labels, shouty copy and uneven spacing.
- Sets a design direction from your product (its character, world, where colour is used, and a signature detail) and proposes it before it edits anything, so you can steer early.
- Fixes the screen in ordered passes: spacing, colour, icons, copy, type, layout, details, visuals and motion, like a designer doing a redline review.
- Works with whatever the screen is built in (Next.js, React, Vue, Svelte, Tailwind or plain HTML and CSS), on dashboards, apps and landing pages, and can work from a live site link via Playwright snapshots.
- Can generate hero visuals through an image service such as fal, Replicate, OpenAI images or Higgsfield, and asks before every paid generation.
- Can produce a square story video under 10 seconds of the screen "unslopping itself", ready to post on social media.

## Best for
- Turning a quickly vibecoded dashboard or landing page into something that looks deliberately designed.
- Getting a designer-style audit of an AI-generated frontend before launch.
- Redesigning the hero of an existing live site when you only have its URL.
- Making before-and-after clips of a redesign for social posts.

## Quick start
Claude Code (plugin, available in every project):

```bash
claude plugin install unslop --marketplace heydamir/unslop
```

On an older Claude Code without `--marketplace`:

```bash
claude plugin marketplace add heydamir/unslop
claude plugin install unslop@heydamir
```

Codex:

```
$skill-installer install https://github.com/heydamir/unslop/tree/main/skills/unslop
```

Google Antigravity:

```bash
git clone https://github.com/heydamir/unslop
mkdir -p ~/.gemini/config/skills && cp -r unslop/skills/unslop ~/.gemini/config/skills/
```

Optional, for live-site snapshots and story videos (story videos also need ffmpeg on your PATH):

```bash
npm install -D playwright
npx playwright install chromium
```

Then, in a new session:

```
/unslop this dashboard
/unslop the hero of https://example.com
```

## Things to know
- This is a UI and frontend design skill. It is a different project from [[Unslop (theclaymethod)]], which removes AI tells from writing.
- In Claude Code, use `/unslop:unslop` if another skill already uses the `/unslop` name. In Codex, the command is `$unslop`.
- If you previously copied the skill into `~/.claude/skills/` or a project's `.claude/skills/`, delete that copy, or `/unslop` keeps running the old version instead of the plugin.
- If a screen is already good, it says so and suggests small refinements instead of redesigning it.
- Created by Damir Sokolovsky (@heydamir), who also sells a paid human review service. Licensed CC BY 4.0, so commercial use is allowed with credit and a link back.
- Added from a direct link; no reel source was recorded.

## Repo facts
<!-- repo-facts:start -->
- Repo: [heydamir/unslop](https://github.com/heydamir/unslop) · JavaScript · CC-BY-4.0
- Stars: 33,444 · Forks: 2,248 · Open issues: 5
- Last push: 2026-12-18
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links
- GitHub: https://github.com/heydamir/unslop
- Site: https://heydamir.design/unslop

## Related
- Category: [[Design & Frontend]]
- See also: [[Taste Skill]] (another skill for improving the visual taste of agent-built UI)
- See also: [[Frontend Design Skill]] (a skill for producing distinctive frontend designs instead of generic ones)
