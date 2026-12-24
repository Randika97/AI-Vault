---
type: tool
name: "XLSX Skill"
category: "Skills & Agent Frameworks"
category_id: "skills-prompts"
tool_type: "skill"
url: "https://github.com/anthropics/skills/tree/main/skills/xlsx"
repo: "anthropics/skills"
status: "reviewed"
description: "Official Anthropic skill for creating, editing and analyzing spreadsheets with live formulas, LibreOffice recalculation and clean formatting."
tags:
  - "tool"
  - "category/skills-prompts"
  - "agent-skills"
  - "excel"
  - "spreadsheets"
  - "openpyxl"
  - "anthropic"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# XLSX Skill

> [!summary] XLSX is Anthropic's official Agent Skill for creating, editing, analyzing and converting spreadsheet files (.xlsx, .xlsm, .csv, .tsv) with real formulas, verified recalculation and professional formatting.

## What it does
- Triggers whenever a spreadsheet file is the main input or output: opening or fixing a workbook, adding columns or formulas, charting, cleaning messy tabular data, or converting between tabular formats.
- Picks the right library per task: `openpyxl` for formulas and formatting, `pandas` for bulk data in or out, and `markitdown file.xlsx` for a quick text view of each sheet.
- Requires live formulas instead of hardcoded results, zero formula errors, a professional font, documented assumptions, and matching an existing file's conventions exactly when editing.
- Recalculates formulas through LibreOffice with `python scripts/recalc.py output.xlsx`, which returns JSON with status, total formulas, error counts and cell locations, and flags formulas LibreOffice cannot compute.
- Documents many openpyxl pitfalls: two loads needed to read formulas and values, `data_only=True` destroying formulas on save, `keep_vba=True` for macros, `_xlfn.` prefixes for newer functions, and chart settings that prevent Excel repair prompts.
- Applies financial model conventions by default: blue inputs, black formulas, green cross-sheet links, yellow key assumptions, parentheses for negatives, and percentages stored as fractions.

## Best for
- Building financial models or reports in Excel that recalculate correctly when inputs change.
- Cleaning or restructuring messy CSV or Excel data into a proper workbook.
- Safely editing an existing workbook without breaking its formulas or styling.

## Quick start
In Claude Code, install Anthropic's document skills plugin:

```text
/plugin marketplace add anthropics/skills
/plugin install document-skills@anthropic-agent-skills
```

Then ask, for example, "Use the xlsx skill to add a quarterly totals column to sales.xlsx". The skill's own recalculation step (run from the skill directory) is:

```bash
python scripts/recalc.py output.xlsx [timeout_seconds]
```

## Things to know
- This is one skill inside the [[Anthropic Skills]] repo (anthropics/skills), at `skills/xlsx`; it is one of the document skills that power Claude's built-in file creation, and it is licensed Apache 2.0.
- Needs Python with `openpyxl`, `pandas` and `markitdown`, plus LibreOffice (`soffice`) for recalculation.
- Avoid `XLOOKUP`, `XMATCH`, `SORT`, `FILTER`, `UNIQUE` and `SEQUENCE`, which LibreOffice cannot evaluate; a clean recalc proves formulas evaluate, not that they are correct.
- Not for Word reports, HTML output, standalone scripts or Google Sheets API work.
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
- GitHub: https://github.com/anthropics/skills/tree/main/skills/xlsx
- Docs: https://raw.githubusercontent.com/anthropics/skills/main/skills/xlsx/SKILL.md

## Related
- Category: [[Skills & Agent Frameworks]]
- See also: [[Anthropic Skills]] (the parent repo)
- See also: [[MarkItDown]] (the converter the skill uses for quick sheet previews)
- See also: [[Claude Trading Skills]] (finance-oriented skills that pair with spreadsheet work)
