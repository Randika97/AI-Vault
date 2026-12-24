# AI Journey — Tool Mind Graph

An Obsidian vault plus a small Python script (`scripts/journey.py`) that turns saved links (Facebook reels, YouTube videos, posts, repos) into detailed tool notes (what it does, best for, quick start, things to know, live GitHub facts) organized into 10 categories. From those notes it generates category Maps of Content, a Home dashboard, a source index, a Mermaid mind map, and a standalone interactive HTML graph.

- Python 3 (tested on 3.13), standard library only — no `pip install` needed.
- Works on Windows, macOS and Linux (all paths use `pathlib`, all files are UTF-8).
- The vault lives in `AI-Journey-Vault/` next to this README.

## Quick start

1. Install Obsidian if you don't have it: <https://obsidian.md/download>.
2. In Obsidian choose **Open folder as vault** and pick the `AI-Journey-Vault` folder. Trust the vault when asked.
3. Start at `Home.md`. No community plugins are required — core **Templates** is the only optional one used by the manual flow.
4. Open `Mind Map.html` in a browser for the interactive graph, or `Mind Map.md` inside Obsidian for the Mermaid version. Obsidian's built-in Graph View (`Ctrl+G`) also shows the notes and their links.

## Vault layout

```
AI-Journey-Vault/
  Home.md                    dashboard: stats, categories table, recent tools
  Mind Map.md                Mermaid mind map (generated block)
  Mind Map.html              standalone graph viewer (generated, overwritten on every rebuild)
  00 Inbox/Inbox.md          drop raw links here for the assistant to process
  01 Tools/<Tool Name>.md    one note per tool
  02 Categories/<Name>.md    one Map of Content per category
  03 Sources/<Source>.md     one note per reel/video/post
  03 Sources/Sources.md      index of all sources
  _System/
    taxonomy.json            categories, colors, tool types, statuses (source of truth)
    graph-template.html      viewer template (owned by design; contains /*__GRAPH_DATA__*/)
    graph-data.json          generated graph data
scripts/
  journey.py                 the automation
  tests/test_journey.py      stdlib unittest tests (temporary fixture vaults only)
```

### Category notes

Each note in `02 Categories\` is matched to a taxonomy category by its frontmatter `category_id`, never by filename. That is why the unsorted category (display name `Unsorted / To Review`, which is not a legal Windows filename) lives in `Unsorted & To Review.md`. Wikilinks in `Home.md` and in new tool notes use the category note's file stem (for example `[[Unsorted & To Review]]`); display names stay in `category:` frontmatter, page titles and graph data. If no note with a matching `category_id` exists, `rebuild` skips that category with a warning and `validate` reports an error.

## Adding links (main flow)

Paste reel or tool links in chat (or drop them into `00 Inbox\Inbox.md`). The assistant — or you — researches each link and turns it into a tool note with the `add` command. `add` creates the note, creates (or reuses) a source note, and runs a full rebuild.

```powershell
python scripts\journey.py add --name "Claude Code" --url "https://github.com/anthropics/claude-code" --category "AI Coding Agents" --tool-type repo --description "Agentic coding CLI that lives in your terminal." --source-url "https://www.facebook.com/reel/..."
```

Common options:

| Option | Meaning |
| --- | --- |
| `--name "..."` | **Required.** Tool name; also used for the filename (sanitized for Windows). |
| `--url "..."` | Main tool link. |
| `--category "..."` | Category display name **or** id, case-insensitive. Default `Unsorted / To Review`. Unknown categories are rejected. |
| `--tool-type ...` | `repo`, `site`, `app`, `skill`, `prompt`, `plugin`, `article`, `video`, `other` (default `other`). |
| `--status ...` | `inbox`, `reviewed`, `active`, `archived` (default `inbox`). |
| `--repo owner/repo` | Optional repository slug. |
| `--description "..."` | One-sentence summary used in MOCs, tables and the graph. |
| `--tags "a,b"` | Extra tags, comma-separated. `tool` and `category/<id>` are always added. |
| `--source-url URL` | Where you found it. Repeatable. An existing source note with the same URL is reused. |
| `--source-name "Title"` | Title for the first source note (default `Reel - <8-char hash>`). |
| `--added YYYY-MM-DD` | Date added (default today). |
| `--body-file PATH` | Use your own Markdown body instead of the default template. |
| `--dry-run` | Print the planned files and frontmatter; write nothing. |

Duplicate tool names are an error (existing notes are never overwritten).

### Tool note layout

Every tool note (from `add`, or from `Templates/Tool.md` in Obsidian) uses the same sections:

| Section | What goes in it |
| --- | --- |
| `> [!summary]` | One sentence: what it is and what it does. |
| `## What it does` | How it works, main features, notable commands. |
| `## Best for` | Concrete use cases. |
| `## Quick start` | Install and first-run commands. |
| `## Things to know` | Requirements, caveats, licensing, maintenance status, where it was found. |
| `## Repo facts` | Generated by `fetch` between `<!-- repo-facts:start -->` … `<!-- repo-facts:end -->` (GitHub tools only). |
| `## Links` / `## Related` | Main link, docs, site; category link, source notes, related tools. |

### Filling in details

```powershell
python scripts\journey.py todo                     # which notes still have empty sections or unfetched repo facts
python scripts\journey.py update --name "Claude Code" --body-file notes\claude-code.md --status reviewed
python scripts\journey.py fetch --name "Claude Code"   # or: fetch --all
```

- `update` finds the note by name (case-insensitive) and keeps its frontmatter. Options: `--body-file` (replace the body), `--description`, `--status`, `--tags` (added), `--source-url`/`--source-name` (attach sources; existing source notes are reused), `--dry-run`. If the new body keeps the repo-facts markers, previously fetched facts are carried over. It rebuilds afterwards.
- `fetch` reads the GitHub API for tools whose `repo` is `owner/name` or whose URL is on github.com, and writes language, license, stars, forks, open issues, homepage, topics, last push and archived status into the repo-facts block (adding the section before `## Links` if a note doesn't have one). Unauthenticated requests are limited to 60 per hour; set `GITHUB_TOKEN` or `GH_TOKEN` for more. Exits 1 if any fetch failed.
- `todo` lists notes with empty `- ` template bullets, a missing summary, or unfetched repo facts. It never fails the build; `validate` is unchanged.

Then use:

```powershell
python scripts\journey.py rebuild                 # regenerate all derived content
python scripts\journey.py validate                # check notes, markers, taxonomy (exit 1 on errors)
python scripts\journey.py list                    # table: Name | Category | Type | Status | URL
python scripts\journey.py list --category automation
python scripts\journey.py categories              # taxonomy categories with tool counts
```

Every command accepts `--vault PATH`; the default is `AI-Journey-Vault` next to `scripts/`. `python scripts/journey.py --help` (or `<command> --help`) lists everything.

## What `rebuild` updates

`rebuild` never touches tool note bodies; the repo-facts block is written only by `fetch`.

It also sets `colorGroups` in `.obsidian/graph.json` (other Graph View settings are kept): Home plus one group per category, matching `tag:#category/<id>` with the taxonomy color, so Obsidian's Graph View colors each category hub and its tools. If Obsidian is open when this changes, close and reopen the Graph View (or reload the vault) to pick it up.

`rebuild` reads `01 Tools\*.md`, `03 Sources\*.md` and `_System\taxonomy.json`, then rewrites only the text between these markers (the markers themselves are kept):

| File | Markers |
| --- | --- |
| `02 Categories\<Name>.md` | `<!-- tools:start -->` … `<!-- tools:end -->` |
| `Home.md` | `<!-- stats:start -->` … `<!-- stats:end -->`, `<!-- categories:start -->` … `<!-- categories:end -->`, `<!-- recent:start -->` … `<!-- recent:end -->` |
| `03 Sources\Sources.md` | `<!-- sources:start -->` … `<!-- sources:end -->` |
| `03 Sources\<Source>.md` | `<!-- linked-tools:start -->` … `<!-- linked-tools:end -->` |
| `Mind Map.md` | `<!-- mindmap:start -->` … `<!-- mindmap:end -->` |

It also writes `_System\graph-data.json` and regenerates `Mind Map.html` from `_System\graph-template.html`.

**Do not edit between markers** — those blocks are generated and will be overwritten. Everything outside the markers is preserved, so put your own notes there. If a file or a marker pair is missing, `rebuild` prints a warning and skips it instead of failing. If `graph-template.html` is missing, `graph-data.json` is still written and `Mind Map.html` is skipped with a warning.

### Graph viewer

`Mind Map.html` is a single self-contained page: open it in any browser. It is produced by inserting the graph JSON (tools, categories, colors, descriptions, source links) into `_System\graph-template.html` at the `/*__GRAPH_DATA__*/` token. If you change the design, edit the template — never `Mind Map.html` directly, since every rebuild overwrites it.

## Validation

`validate` prints `ERROR [file] message` / `WARN [file] message` lines and exits 1 only on errors.

- **Errors:** missing/invalid `_System\taxonomy.json`, missing category notes, unknown category id on a tool, missing `name`, missing/malformed frontmatter, invalid `tool_type` or `status`, duplicate non-empty tool URLs, missing generated markers in category notes, `Home.md`, `Mind Map.md` or `03 Sources\Sources.md`.
- **Warnings:** missing URL, empty description, tool without `source_urls`/`source_notes`, `source_notes` link that points at no source note.

Tools with an unknown category are parked under `Unsorted / To Review` in generated output so a rebuild never loses them, but validation keeps reporting the error until it is fixed.

## Frontmatter format

Notes use a small, predictable YAML subset: `key: "quoted"`, `key: plain`, `key: [inline, "list"]`, block lists (`key:` followed by `  - item`), and `key: []`. Values are written JSON-style (`json.dumps`), so colons, `#`, quotes, em dashes, emoji and `[[wikilinks]]` are safe. Tool frontmatter order: `type, name, category, category_id, tool_type, url, repo, status, description, tags, source_urls, source_notes, added`.

## Tests

```powershell
python -m unittest discover -s scripts/tests -v
```

The tests build throwaway fixture vaults inside `tempfile` directories and never touch `AI-Journey-Vault/`.
