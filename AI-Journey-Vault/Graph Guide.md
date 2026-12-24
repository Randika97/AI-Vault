# Graph Guide

## What the graph shows

Graph View draws one node per note and one line per `[[wikilink]]`. This vault is arranged so the shape stays readable:

- **Tool notes** (`01 Tools`) link to their category hub and to the source reel note that introduced them, so tools from the same category sit together.
- **Category hubs** (`02 Categories`) link back to [[Home]] and list their own tools.
- **Source notes** (`03 Sources`) link to the tools they mention and to [[Sources]]. A reel that mentions tools from several categories visibly bridges those clusters.
- **Home** links every category and the source index, which holds the clusters together.

The default filter shows only Home, `01 Tools`, `02 Categories`, and `03 Sources`. Templates, Inbox, this guide, Mind Map, and `_System` are deliberately left out.

## Open Graph View

1. Open `D:\dev\AI-Journey\AI-Journey-Vault` as a vault in Obsidian.
2. Press `Ctrl+G`, or click the graph icon in the left ribbon.
3. Click the settings (gear) icon at the top of the graph pane if the settings panel is not already open.
4. Use its **Filters**, **Groups**, **Display**, and **Forces** sections to adjust what you see.

## What is configured

These values come from `.obsidian\graph.json` and are applied when the vault opens:

| Setting | Value | Effect |
| --- | --- | --- |
| Filter | `path:"Home" OR path:"01 Tools" OR path:"02 Categories" OR path:"03 Sources"` | Hides notes outside the four content roots |
| Orphans | off | Notes with no links are hidden |
| Tags | off | Tag nodes are not drawn |
| Attachments | off | Files in `99 Attachments` are hidden |
| Arrows | on | Link direction is visible |
| Node size | 1.15× | Slightly larger nodes |
| Link distance | 170 | Compact clusters |
| Repel force | 12 | Nodes spread enough to read |
| Link force | 1 | Linked notes stay together |
| Center force | 0.5 | Clusters are pulled gently toward the middle |

Changing a setting in the panel saves it straight back to `.obsidian\graph.json`.

## Color groups

Colors are driven by tags, so each tool inherits the color of its category and each category hub matches its tools. Groups are checked from the top of the list down:

| Order | Query | Color | Applies to |
| --- | --- | --- | --- |
| 1 | `path:"Home"` | `#F5C451` gold | Home |
| 2 | `tag:#source` | `#B07CFF` violet | Source notes and [[Sources]] |
| 3 | `tag:#category/ai-coding-agents` | `#4F8BFF` | AI Coding Agents |
| 4 | `tag:#category/skills-prompts` | `#9B7BFF` | Skills & Agent Frameworks |
| 5 | `tag:#category/dev-tools` | `#22C7A9` | Developer Tools & CLIs |
| 6 | `tag:#category/productivity` | `#F5B84B` | Productivity & Knowledge |
| 7 | `tag:#category/automation` | `#FF8A5B` | Automation & Workflows |
| 8 | `tag:#category/design-frontend` | `#F06AA6` | Design & Frontend |
| 9 | `tag:#category/ai-apps-media` | `#F25F5C` | AI Apps & Media |
| 10 | `tag:#category/research-data` | `#3FB6E8` | Research, Data & RAG |
| 11 | `tag:#category/opensource-selfhost` | `#7BC96F` | Open Source & Self-Hosted |
| 12 | `tag:#category/unsorted` | `#9AA4B2` | Unsorted / To Review |

A tool gets its color from the `category/<id>` tag in its frontmatter; its category hub carries the same tag (plus `category-hub`). Home is matched by path, and source notes by their `source` tag.

## Add links and rebuild

- Links are ordinary wikilinks. New tool notes link to their category hub, and source notes list their tools between the `linked-tools` markers; the automation writes both.
- From `D:\dev\AI-Journey`, run `python scripts\journey.py rebuild` after notes change. It refreshes category hub lists, Home's stats and category table, the Mermaid map in [[Mind Map]], and `Mind Map.html` (the browser viewer built from `_System\graph-template.html`).
- The full command reference lives at `D:\dev\AI-Journey\README.md` (a plain file path, not a vault note).

## Troubleshooting

- **A note is missing.** Check the search filter first: only notes under Home, `01 Tools`, `02 Categories`, and `03 Sources` are drawn. Then remember that orphans are hidden, so a tool note with no category or source link will not show up until it is linked.
- **A new note does not appear yet.** Close and reopen the graph tab, or restart Obsidian. Graph settings and color groups are read when the vault loads.
- **There are no colors.** The color groups live in `.obsidian\graph.json`; reopen the vault so Obsidian loads them. Confirm the note has the expected tag (`source`, `category/<id>`) and that the group query matches it. Do not switch on "Tags" in Display to fix colors: color groups work with tags hidden, and tag nodes only add clutter.
- **The graph is empty.** The filter is excluding everything. Clear the search box or restore `path:"Home" OR path:"01 Tools" OR path:"02 Categories" OR path:"03 Sources"`, and confirm notes exist under those roots. Before any tools exist, the graph shows Home and the ten category hubs.
- **The layout looks off.** Forces behave differently at different pane sizes and node counts. Reset the Force sliders to the values above. Screenshots cannot be embedded in this note, so each setting is described by its name in Graph View.

## Plugins are optional

The vault uses Obsidian's core plugins only. The core **Templates** plugin is already pointed at `Templates` with date format `YYYY-MM-DD` and time format `HH:mm`. Dataview, Templater, and other community plugins are not required: every generated section (stats, category tables, tool lists, the mind map, the source index) is written directly into the Markdown between HTML comment markers.
