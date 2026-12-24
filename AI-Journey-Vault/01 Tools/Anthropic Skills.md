---
type: tool
name: "Anthropic Skills"
category: "Skills & Agent Frameworks"
category_id: "skills-prompts"
tool_type: "repo"
url: "https://github.com/anthropics/skills"
repo: "anthropics/skills"
status: "reviewed"
description: "Anthropic's official repo of example Agent Skills for Claude, including the docx, pdf, pptx and xlsx document skills and the skills spec."
tags:
  - "tool"
  - "category/skills-prompts"
  - "agent-skills"
  - "claude-code"
  - "anthropic"
  - "plugin-marketplace"
  - "documents"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# Anthropic Skills

> [!summary] Anthropic Skills is Anthropic's official repository of example Agent Skills for Claude, including the production document skills (docx, pdf, pptx, xlsx), creative and developer skills, a skill template, and the Agent Skills specification.

## What it does
- Each skill is a self-contained folder with a `SKILL.md` file (YAML frontmatter with `name` and `description`, then instructions), plus optional scripts and resources that Claude loads only when the skill is relevant.
- The `skills/` folder covers Creative & Design (for example frontend-design), Development & Technical (for example skill-creator, MCP server generation, web app testing), Enterprise & Communication (branding, communications), and Document skills.
- The document skills in `skills/docx`, `skills/pdf`, `skills/pptx` and `skills/xlsx` are the same ones that power Claude's file creation features, shared as references for complex production skills.
- The `spec/` folder holds the Agent Skills specification and `template/` holds a starter skill to copy.
- The repo doubles as a Claude Code plugin marketplace (`anthropic-agent-skills`) with two installable plugins: `document-skills` and `example-skills`.

## Best for
- Installing ready-made document skills so Claude Code can read and produce Word, PDF, PowerPoint and Excel files.
- Learning how to structure your own skills by reading real, production-grade examples.
- Starting a new skill from the official template and spec.

## Quick start
In Claude Code, register the repo as a plugin marketplace, then install a plugin:

```text
/plugin marketplace add anthropics/skills
/plugin install document-skills@anthropic-agent-skills
/plugin install example-skills@anthropic-agent-skills
```

Then just mention a skill in a prompt, for example: "Use the PDF skill to extract the form fields from path/to/some-file.pdf".

A minimal custom skill is a folder with a `SKILL.md` like:

```markdown
---
name: my-skill-name
description: A clear description of what this skill does and when to use it
---

# My Skill Name
[Instructions Claude will follow when this skill is active]
```

In Claude.ai these example skills are already available on paid plans; via the API, see the Skills API quickstart.

## Things to know
- Many skills are Apache 2.0, and the README states the document skills are also open source under Apache 2.0.
- Anthropic says the skills are for demonstration and education; behavior in Claude may differ, so test before relying on them.
- For the cross-vendor Agent Skills standard, the README points to agentskills.io.
- Added from a direct link; no reel source was recorded.

## Repo facts
<!-- repo-facts:start -->
- Repo: [anthropics/skills](https://github.com/anthropics/skills) · Python · No license listed
- Stars: 211,574 · Forks: 24,682 · Open issues: 1,673
- Topics: agent-skills
- Last push: 2026-12-22
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links
- GitHub: https://github.com/anthropics/skills
- Docs: https://support.claude.com/en/articles/12512176-what-are-skills
- Docs: https://support.claude.com/en/articles/12512198-creating-custom-skills
- Spec: https://agentskills.io

## Related
- Category: [[Skills & Agent Frameworks]]
- See also: [[Skill Creator]] (the skill in this repo for building and evaluating new skills)
- See also: [[Frontend Design Skill]] (design skill from this repo)
- See also: [[XLSX Skill]] (spreadsheet document skill from this repo)
- See also: [[Awesome Claude Skills]] (community list of more skills)
