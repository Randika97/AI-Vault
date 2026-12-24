"""Tests for scripts/journey.py (stdlib unittest, temporary fixture vaults only)."""
from __future__ import annotations

import contextlib
import io
import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

import journey  # noqa: E402

TAXONOMY = {
    "vault_name": "AI Journey Vault",
    "categories": [
        {"id": "ai-coding-agents", "name": "AI Coding Agents", "color": "#4F8BFF", "description": "Coding agents."},
        {"id": "skills-prompts", "name": "Skills & Agent Frameworks", "color": "#9B7BFF", "description": "Skills."},
        {"id": "dev-tools", "name": "Developer Tools & CLIs", "color": "#22C7A9", "description": "Dev tools."},
        {"id": "productivity", "name": "Productivity & Knowledge", "color": "#F5B84B", "description": "Productivity."},
        {"id": "automation", "name": "Automation & Workflows", "color": "#FF8A5B", "description": "Automation."},
        {"id": "design-frontend", "name": "Design & Frontend", "color": "#F06AA6", "description": "Design."},
        {"id": "ai-apps-media", "name": "AI Apps & Media", "color": "#F25F5C", "description": "AI apps."},
        {"id": "research-data", "name": "Research, Data & RAG", "color": "#3FB6E8", "description": "RAG."},
        {"id": "opensource-selfhost", "name": "Open Source & Self-Hosted", "color": "#7BC96F", "description": "Self-hosted."},
        {"id": "unsorted", "name": "Unsorted / To Review", "color": "#9AA4B2", "description": "To review."},
    ],
    "tool_types": ["repo", "site", "app", "skill", "prompt", "plugin", "article", "video", "other"],
    "statuses": ["inbox", "reviewed", "active", "archived"],
}

TEMPLATE_STUB = (
    "<!doctype html>\n<html><body><div id=\"app\"></div>\n"
    "<script>const DATA = /*__GRAPH_DATA__*/ null;</script>\n</body></html>\n"
)


def build_vault(root: Path, *, template: bool = True) -> Path:
    vault = root / "AI-Journey-Vault"
    system = vault / "_System"
    system.mkdir(parents=True)
    (system / "taxonomy.json").write_text(json.dumps(TAXONOMY, indent=2), encoding="utf-8")
    (vault / "01 Tools").mkdir()
    (vault / "03 Sources").mkdir()
    for cat in TAXONOMY["categories"]:
        note_name = "Unsorted & To Review" if cat["id"] == "unsorted" else cat["name"]  # display name is not filename-safe
        path = vault / "02 Categories" / f"{note_name}.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            "---\n"
            "type: category\n"
            f"category_id: {cat['id']}\n"
            f'color: "{cat["color"]}"\n'
            "tags:\n  - category\n"
            "---\n\n"
            f"# {cat['name']}\n\n{cat['description']}\n\n## Tools\n\n"
            "<!-- tools:start -->\n_No tools yet._\n<!-- tools:end -->\n",
            encoding="utf-8",
        )
    (vault / "03 Sources" / "Sources.md").write_text(
        "# Sources\n\n"
        "<!-- sources:start -->\n_No sources yet._\n<!-- sources:end -->\n",
        encoding="utf-8",
    )
    (vault / "Home.md").write_text(
        "# AI Journey\n\n## Stats\n<!-- stats:start -->\n_Not built yet._\n<!-- stats:end -->\n\n"
        "## Categories\n<!-- categories:start -->\n_Not built yet._\n<!-- categories:end -->\n\n"
        "## Recent\n<!-- recent:start -->\n_Not built yet._\n<!-- recent:end -->\n",
        encoding="utf-8",
    )
    (vault / "Mind Map.md").write_text(
        "# Mind Map\n\n<!-- mindmap:start -->\n_Not built yet._\n<!-- mindmap:end -->\n",
        encoding="utf-8",
    )
    if template:
        (system / "graph-template.html").write_text(TEMPLATE_STUB, encoding="utf-8")
    return vault


def run_cli(*argv: str) -> tuple[int, str, str]:
    out, err = io.StringIO(), io.StringIO()
    code = 0
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        try:
            code = journey.main([str(a) for a in argv])
        except SystemExit as exc:  # argparse --help / usage errors
            code = exc.code if isinstance(exc.code, int) else 1
    return code, out.getvalue(), err.getvalue()


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def marker_content(text: str, start: str, end: str) -> str:
    i = text.index(start) + len(start)
    j = text.index(end, i)
    return text[i:j].strip("\n")


def write_tool(vault: Path, stem: str, name: str, url: str, category_id: str = "automation", category: str = "Automation & Workflows") -> Path:
    path = vault / "01 Tools" / f"{stem}.md"
    path.write_text(
        "---\n"
        "type: tool\n"
        f'name: "{name}"\n'
        f'category: "{category}"\n'
        f'category_id: "{category_id}"\n'
        'tool_type: "site"\n'
        f'url: "{url}"\n'
        'repo: ""\n'
        'status: "inbox"\n'
        'description: "Test tool."\n'
        "tags:\n  - tool\n  - category/automation\n"
        "source_urls: []\n"
        "source_notes: []\n"
        'added: "2026-12-23"\n'
        "---\n\n# " + name + "\n",
        encoding="utf-8",
    )
    return path


class FrontmatterTests(unittest.TestCase):
    def test_roundtrip_tricky_values(self):
        fields = {
            "type": "tool",
            "name": 'Weird "Quoted" \\ Tool',
            "category": "Research, Data & RAG",
            "tool_type": "repo",
            "url": "https://example.com:8080/path?a=1&b=2#frag",
            "description": "Saves #tags and colons: like this — plus [[wikilinks]] and emoji 🚀",
            "empty": "",
            "tags": ["tool", "category/research-data", "c++", 'say "hi"'],
            "no_tags": [],
            "source_notes": ["[[Reel - a1b2c3d4]]", "[[Reel - x|Alias]]"],
            "added": "2026-12-23",
        }
        dumped = journey.dump_frontmatter(fields)
        self.assertTrue(dumped.startswith("---\n"))
        self.assertTrue(dumped.endswith("\n---\n"))
        self.assertIn("no_tags: []\n", dumped)
        self.assertIn('  - "[[Reel - a1b2c3d4]]"\n', dumped)
        parsed, body = journey.parse_frontmatter(dumped + "\n# Body\n")
        self.assertEqual(parsed, fields)
        self.assertEqual(body, "\n# Body\n")

    def test_parse_handwritten_yaml(self):
        text = (
            "\ufeff---\n"
            "type: source\n"
            "title: Reel: thing #1\n"
            "url: https://www.facebook.com/reel/123#abc\n"
            'tags: [source, "source/facebook", \'a, b\']\n'
            "source_urls:\n"
            "  - https://example.com:9000/x\n"
            '  - "[[Nested [[link]]]]"\n'
            "empty:\n"
            "empty_inline: []\n"
            "# a comment line\n"
            "---\n"
            "Body text\n"
        )
        fm, body = journey.parse_frontmatter(text)
        self.assertEqual(fm["type"], "source")
        self.assertEqual(fm["title"], "Reel: thing #1")
        self.assertEqual(fm["url"], "https://www.facebook.com/reel/123#abc")
        self.assertEqual(fm["tags"], ["source", "source/facebook", "a, b"])
        self.assertEqual(fm["source_urls"], ["https://example.com:9000/x", "[[Nested [[link]]]]"])
        self.assertEqual(fm["empty"], "")
        self.assertEqual(fm["empty_inline"], [])
        self.assertIn("Body text", body)

    def test_malformed_frontmatter(self):
        with self.assertRaises(journey.FrontmatterError):
            journey.parse_frontmatter("# No frontmatter\n")
        with self.assertRaises(journey.FrontmatterError):
            journey.parse_frontmatter("---\nname: x\n")
        with self.assertRaises(journey.FrontmatterError):
            journey.parse_frontmatter("---\njust text without colon\n---\n")


class AddTests(unittest.TestCase):
    def test_add_creates_notes_and_updates_everything(self):
        with tempfile.TemporaryDirectory() as td:
            vault = build_vault(Path(td))
            code, out, err = run_cli(
                "add", "--vault", vault,
                "--name", "Claude Code",
                "--url", "https://github.com/anthropics/claude-code",
                "--category", "AI Coding Agents",
                "--tool-type", "repo",
                "--status", "inbox",
                "--repo", "anthropics/claude-code",
                "--description", "Agentic coding CLI that lives in your terminal.",
                "--tags", "cli, category/automation, terminal, cli,  open-source ",
                "--source-url", "https://www.facebook.com/reel/abc123",
                "--source-url", "https://www.facebook.com/reel/abc123",
                "--source-name", "Reel - My AI Find",
                "--added", "2026-12-23",
            )
            self.assertEqual(code, 0, err + out)

            tool_path = vault / "01 Tools" / "Claude Code.md"
            self.assertTrue(tool_path.is_file())
            tool_text = read(tool_path)
            self.assertTrue(tool_text.startswith(
                "---\n"
                "type: tool\n"
                'name: "Claude Code"\n'
                'category: "AI Coding Agents"\n'
                'category_id: "ai-coding-agents"\n'
                'tool_type: "repo"\n'
                'url: "https://github.com/anthropics/claude-code"\n'
                'repo: "anthropics/claude-code"\n'
                'status: "inbox"\n'
                'description: "Agentic coding CLI that lives in your terminal."\n'
                "tags:\n"
                '  - "tool"\n'
                '  - "category/ai-coding-agents"\n'
                '  - "cli"\n'
                '  - "terminal"\n'
                '  - "open-source"\n'
            ), tool_text)
            self.assertIn('source_urls:\n  - "https://www.facebook.com/reel/abc123"\n', tool_text)
            self.assertIn('source_notes:\n  - "[[Reel - My AI Find]]"\n', tool_text)
            self.assertIn('added: "2026-12-23"\n---\n\n# Claude Code\n', tool_text)
            self.assertIn("> [!summary] Agentic coding CLI that lives in your terminal.", tool_text)
            self.assertIn("- Category: [[AI Coding Agents]]", tool_text)
            fm, _body = journey.parse_frontmatter(tool_text)
            self.assertEqual(fm["tags"], ["tool", "category/ai-coding-agents", "cli", "terminal", "open-source"])
            self.assertEqual(list(fm.keys()), [
                "type", "name", "category", "category_id", "tool_type", "url", "repo", "status",
                "description", "tags", "source_urls", "source_notes", "added",
            ])

            src_path = vault / "03 Sources" / "Reel - My AI Find.md"
            self.assertTrue(src_path.is_file())
            src_text = read(src_path)
            sfm, sbody = journey.parse_frontmatter(src_text)
            self.assertEqual(sfm["type"], "source")
            self.assertEqual(sfm["title"], "Reel - My AI Find")
            self.assertEqual(sfm["platform"], "Facebook")
            self.assertEqual(sfm["url"], "https://www.facebook.com/reel/abc123")
            self.assertEqual(sfm["creator"], "")
            self.assertEqual(sfm["tags"], ["source", "source/facebook"])
            self.assertIn("> Saved from Facebook: https://www.facebook.com/reel/abc123", sbody)
            self.assertIn("<!-- linked-tools:start -->", src_text)
            linked = marker_content(src_text, "<!-- linked-tools:start -->", "<!-- linked-tools:end -->")
            self.assertEqual(linked, "- [[Claude Code]] — Agentic coding CLI that lives in your terminal.")
            self.assertIn("Created 01 Tools/Claude Code.md", out)
            self.assertIn("Created 03 Sources/Reel - My AI Find.md", out)

            # Category MOC
            cat_text = read(vault / "02 Categories" / "AI Coding Agents.md")
            self.assertIn(
                "- [[Claude Code]] — Agentic coding CLI that lives in your terminal.",
                marker_content(cat_text, "<!-- tools:start -->", "<!-- tools:end -->"),
            )
            self.assertIn("# AI Coding Agents", cat_text)  # content outside markers preserved

            # Home
            home = read(vault / "Home.md")
            stats = marker_content(home, "<!-- stats:start -->", "<!-- stats:end -->")
            self.assertIn("**10** categories · **1** tool · **1** source", stats)
            self.assertRegex(stats, r"_Last rebuilt: \d{4}-\d{2}-\d{2} \d{2}:\d{2}_")
            cats_block = marker_content(home, "<!-- categories:start -->", "<!-- categories:end -->")
            self.assertTrue(cats_block.startswith("| Category | Tools |\n| --- | ---: |\n"))
            self.assertIn("| [[AI Coding Agents]] | 1 |", cats_block)
            self.assertIn("| [[Unsorted & To Review]] | 0 |", cats_block)
            self.assertLess(cats_block.index("[[AI Coding Agents]]"), cats_block.index("[[Unsorted & To Review]]"))
            recent = marker_content(home, "<!-- recent:start -->", "<!-- recent:end -->")
            self.assertEqual(recent, "- [[Claude Code]] — AI Coding Agents · added 2026-12-23")

            # Sources index
            sources_md = read(vault / "03 Sources" / "Sources.md")
            table = marker_content(sources_md, "<!-- sources:start -->", "<!-- sources:end -->")
            self.assertIn("| Source | Platform | Tools |", table)
            self.assertIn("| [[Reel - My AI Find]] | Facebook | 1 |", table)

            # Mind Map.md
            mm = read(vault / "Mind Map.md")
            block = marker_content(mm, "<!-- mindmap:start -->", "<!-- mindmap:end -->")
            self.assertTrue(block.startswith("```mermaid\nflowchart LR\n"))
            self.assertTrue(block.endswith("```"))
            self.assertIn('  HOME["AI Journey"]', block)
            self.assertIn('  CAT_0["AI Coding Agents (1)"]', block)
            self.assertIn('  CAT_9["Unsorted / To Review (0)"]', block)
            self.assertIn('  TOOL_0["Claude Code"]', block)
            self.assertIn("  HOME --> CAT_0", block)
            self.assertIn("  CAT_0 --> TOOL_0", block)
            self.assertIn("classDef cat_0 fill:#4F8BFF,stroke:#4F8BFF,color:#081018,stroke-width:2px;", block)
            self.assertIn("classDef tool_0 fill:#1e2430,stroke:#4F8BFF,color:#E8ECF4,stroke-width:1px;", block)
            self.assertIn("class TOOL_0 tool_0;", block)
            self.assertIn("class HOME home;", block)

            # graph-data.json
            data = json.loads(read(vault / "_System" / "graph-data.json"))
            self.assertEqual(data["title"], "AI Journey — Mind Graph")
            self.assertEqual(data["stats"], {"tools": 1, "categories": 10, "sources": 1})
            self.assertRegex(data["generated"], r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}$")
            self.assertEqual([c["id"] for c in data["categories"]], [c["id"] for c in TAXONOMY["categories"]])
            counts = {c["id"]: c["count"] for c in data["categories"]}
            self.assertEqual(counts["ai-coding-agents"], 1)
            self.assertEqual(counts["unsorted"], 0)
            self.assertEqual(len(data["tools"]), 1)
            tool = data["tools"][0]
            self.assertEqual(tool["id"], "claude-code")
            self.assertEqual(tool["name"], "Claude Code")
            self.assertEqual(tool["categoryId"], "ai-coding-agents")
            self.assertEqual(tool["type"], "repo")
            self.assertEqual(tool["url"], "https://github.com/anthropics/claude-code")
            self.assertEqual(tool["repo"], "anthropics/claude-code")
            self.assertEqual(tool["tags"], ["tool", "category/ai-coding-agents", "cli", "terminal", "open-source"])
            self.assertEqual(tool["sources"], [{"title": "Reel - My AI Find", "url": "https://www.facebook.com/reel/abc123"}])
            self.assertEqual(tool["note"], "01 Tools/Claude Code.md")

            # Mind Map.html
            html = read(vault / "Mind Map.html")
            self.assertNotIn("/*__GRAPH_DATA__*/", html)
            match = re.search(r"const DATA = (\{.*\});\s*</script>", html, re.S)
            self.assertIsNotNone(match)
            self.assertEqual(json.loads(match.group(1)), data)

            # validate passes
            code, vout, _verr = run_cli("validate", "--vault", vault)
            self.assertEqual(code, 0, vout)
            self.assertIn("Validation passed: 1 tools, 1 sources, 0 warnings.", vout)

    def test_add_duplicate_name_and_unknown_category(self):
        with tempfile.TemporaryDirectory() as td:
            vault = build_vault(Path(td))
            args = ["add", "--vault", vault, "--name", "Dup Tool", "--url", "https://example.com/a",
                    "--category", "automation", "--description", "x", "--added", "2026-12-20"]
            code, out, err = run_cli(*args)
            self.assertEqual(code, 0, err)
            code, out, err = run_cli(*args)
            self.assertEqual(code, 1)
            self.assertIn("already exists", err)
            # different URL with same name is still rejected
            code, _out, err = run_cli("add", "--vault", vault, "--name", "Dup Tool", "--url", "https://example.com/b")
            self.assertEqual(code, 1)
            self.assertIn("already exists", err)
            # unknown category
            code, _out, err = run_cli("add", "--vault", vault, "--name", "Other Tool", "--category", "Nope Category")
            self.assertEqual(code, 1)
            self.assertIn("unknown category", err.lower())
            self.assertFalse((vault / "01 Tools" / "Other Tool.md").exists())
            # invalid tool type / status / date
            self.assertEqual(run_cli("add", "--vault", vault, "--name", "T1", "--tool-type", "banana")[0], 1)
            self.assertEqual(run_cli("add", "--vault", vault, "--name", "T2", "--status", "nope")[0], 1)
            self.assertEqual(run_cli("add", "--vault", vault, "--name", "T3", "--added", "23-12-2026")[0], 1)
            self.assertEqual(run_cli("add", "--vault", vault, "--name", "T4", "--body-file", str(Path(td) / "missing.md"))[0], 1)

    def test_add_accepts_category_by_name_or_id_case_insensitive(self):
        with tempfile.TemporaryDirectory() as td:
            vault = build_vault(Path(td))
            code, _out, err = run_cli("add", "--vault", vault, "--name", "Tool By Id", "--category", "AI-CODING-AGENTS")
            self.assertEqual(code, 0, err)
            fm, _ = journey.parse_frontmatter(read(vault / "01 Tools" / "Tool By Id.md"))
            self.assertEqual(fm["category_id"], "ai-coding-agents")
            self.assertEqual(fm["category"], "AI Coding Agents")

            code, _out, err = run_cli("add", "--vault", vault, "--name", "Tool By Name", "--category", "automation & workflows")
            self.assertEqual(code, 0, err)
            fm, _ = journey.parse_frontmatter(read(vault / "01 Tools" / "Tool By Name.md"))
            self.assertEqual(fm["category_id"], "automation")
            self.assertEqual(fm["category"], "Automation & Workflows")

            code, _out, err = run_cli("add", "--vault", vault, "--name", "Tool By Mixed Name", "--category", "Skills & Agent Frameworks")
            self.assertEqual(code, 0, err)
            fm, _ = journey.parse_frontmatter(read(vault / "01 Tools" / "Tool By Mixed Name.md"))
            self.assertEqual(fm["category_id"], "skills-prompts")

    def test_add_defaults_dry_run_and_body_file(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            vault = build_vault(root)
            # dry run writes nothing
            code, out, err = run_cli("add", "--vault", vault, "--name", "Dry Run Tool", "--dry-run")
            self.assertEqual(code, 0, err)
            self.assertIn("Dry run: nothing written.", out)
            self.assertIn("Planned tool note: 01 Tools/Dry Run Tool.md", out)
            self.assertIn('name: "Dry Run Tool"', out)
            self.assertFalse((vault / "01 Tools" / "Dry Run Tool.md").exists())
            self.assertFalse((vault / "_System" / "graph-data.json").exists())

            # default category/status/type and default body
            code, out, err = run_cli("add", "--vault", vault, "--name", "Plain Tool", "--added", "2026-12-01")
            self.assertEqual(code, 0, err)
            text = read(vault / "01 Tools" / "Plain Tool.md")
            fm, body = journey.parse_frontmatter(text)
            self.assertEqual(fm["category_id"], "unsorted")
            self.assertEqual(fm["category"], "Unsorted / To Review")
            self.assertEqual(fm["tool_type"], "other")
            self.assertEqual(fm["status"], "inbox")
            self.assertEqual(fm["url"], "")
            self.assertEqual(fm["source_urls"], [])
            self.assertEqual(fm["source_notes"], [])
            self.assertEqual(fm["tags"], ["tool", "category/unsorted"])
            self.assertIn("> [!summary] Add a one-sentence summary here.", body)
            self.assertIn("- Main link: TBD", body)
            self.assertIn("## Things to know", body)
            self.assertNotIn("<!-- repo-facts:start -->", body)  # not a GitHub tool
            self.assertIn("- Category: [[Unsorted & To Review]]", body)
            self.assertIn("- [[Plain Tool]]", marker_content(read(vault / "02 Categories" / "Unsorted & To Review.md"), "<!-- tools:start -->", "<!-- tools:end -->"))

            # body file verbatim (blank edges stripped, trailing newline ensured)
            bf = root / "body.md"
            bf.write_text("\n\n## Custom body\n\nLine with \"quotes\" and [[links]].\n\n\n", encoding="utf-8")
            code, out, err = run_cli("add", "--vault", vault, "--name", "Custom Body", "--body-file", str(bf), "--category", "dev-tools", "--added", "2026-12-02")
            self.assertEqual(code, 0, err)
            _fm, body = journey.parse_frontmatter(read(vault / "01 Tools" / "Custom Body.md"))
            self.assertEqual(body.strip("\n"), '## Custom body\n\nLine with "quotes" and [[links]].')

    def test_add_multiple_sources_single_name_and_source_reuse(self):
        with tempfile.TemporaryDirectory() as td:
            vault = build_vault(Path(td))
            code, _out, err = run_cli(
                "add", "--vault", vault, "--name", "Multi Source Tool",
                "--url", "https://example.com/multi", "--category", "automation",
                "--source-url", "https://www.youtube.com/watch?v=abc",
                "--source-url", "https://www.instagram.com/reel/xyz/",
                "--source-name", "My YouTube Find",
                "--description", "Has two sources.",
                "--added", "2026-12-10",
            )
            self.assertEqual(code, 0, err)
            fm, _ = journey.parse_frontmatter(read(vault / "01 Tools" / "Multi Source Tool.md"))
            self.assertEqual(fm["source_urls"], ["https://www.youtube.com/watch?v=abc", "https://www.instagram.com/reel/xyz/"])
            self.assertEqual(len(fm["source_notes"]), 2)
            self.assertEqual(fm["source_notes"][0], "[[My YouTube Find]]")
            auto = fm["source_notes"][1]
            self.assertRegex(auto, r"^\[\[Reel - [0-9a-f]{8}\]\]$")
            yt = journey.parse_frontmatter(read(vault / "03 Sources" / "My YouTube Find.md"))[0]
            self.assertEqual(yt["platform"], "YouTube")
            self.assertEqual(yt["tags"], ["source", "source/youtube"])
            second_stem = journey.wikilink_target(auto)
            ig = journey.parse_frontmatter(read(vault / "03 Sources" / f"{second_stem}.md"))[0]
            self.assertEqual(ig["platform"], "Instagram")
            self.assertEqual(ig["tags"], ["source", "source/instagram"])

            # source name collision gets -2 suffix, web platform fallback
            code, _out, err = run_cli(
                "add", "--vault", vault, "--name", "Collision Tool", "--category", "automation",
                "--source-url", "https://news.ycombinator.com/item?id=1",
                "--source-name", "My YouTube Find", "--added", "2026-12-11",
            )
            self.assertEqual(code, 0, err)
            fm, _ = journey.parse_frontmatter(read(vault / "01 Tools" / "Collision Tool.md"))
            self.assertEqual(fm["source_notes"], ["[[My YouTube Find-2]]"])
            web = journey.parse_frontmatter(read(vault / "03 Sources" / "My YouTube Find-2.md"))[0]
            self.assertEqual(web["platform"], "Web")
            self.assertEqual(web["tags"], ["source", "source/web"])


class MultiToolTests(unittest.TestCase):
    def test_multiple_tools_one_category_and_shared_source(self):
        with tempfile.TemporaryDirectory() as td:
            vault = build_vault(Path(td))
            src = "https://www.facebook.com/reel/shared1"
            for name, added, desc in (
                ("Zeta Tool", "2026-12-03", "Last alphabetically."),
                ("alpha tool", "2026-12-05", "First alphabetically."),
                ("Mid Tool", "2026-12-01", ""),
            ):
                code, _out, err = run_cli(
                    "add", "--vault", vault, "--name", name, "--url", f"https://example.com/{name.replace(' ', '-').lower()}",
                    "--category", "AI Coding Agents", "--description", desc, "--source-url", src, "--added", added,
                )
                self.assertEqual(code, 0, err)

            source_files = [p.name for p in (vault / "03 Sources").glob("Reel - *.md")]
            self.assertEqual(len(source_files), 1, source_files)
            src_stem = Path(source_files[0]).stem

            # Category MOC sorted case-insensitively by name
            cat_block = marker_content(read(vault / "02 Categories" / "AI Coding Agents.md"), "<!-- tools:start -->", "<!-- tools:end -->")
            self.assertEqual(cat_block.splitlines(), [
                "- [[alpha tool]] — First alphabetically.",
                "- [[Mid Tool]] — No description yet.",
                "- [[Zeta Tool]] — Last alphabetically.",
            ])
            # Source note backlinks: both tools, sorted
            src_block = marker_content(read(vault / "03 Sources" / f"{src_stem}.md"), "<!-- linked-tools:start -->", "<!-- linked-tools:end -->")
            self.assertEqual(src_block.splitlines(), [
                "- [[alpha tool]] — First alphabetically.",
                "- [[Mid Tool]] — No description yet.",
                "- [[Zeta Tool]] — Last alphabetically.",
            ])
            # Sources table count = 3
            table = marker_content(read(vault / "03 Sources" / "Sources.md"), "<!-- sources:start -->", "<!-- sources:end -->")
            self.assertIn(f"| [[{src_stem}]] | Facebook | 3 |", table)

            # Home stats + recent (added desc, max 8)
            home = read(vault / "Home.md")
            self.assertIn("**3** tools · **1** source", marker_content(home, "<!-- stats:start -->", "<!-- stats:end -->"))
            recent = marker_content(home, "<!-- recent:start -->", "<!-- recent:end -->").splitlines()
            self.assertEqual(recent, [
                "- [[alpha tool]] — AI Coding Agents · added 2026-12-05",
                "- [[Zeta Tool]] — AI Coding Agents · added 2026-12-03",
                "- [[Mid Tool]] — AI Coding Agents · added 2026-12-01",
            ])

            # Graph data: tools sorted by category order then name; ids unique
            data = json.loads(read(vault / "_System" / "graph-data.json"))
            self.assertEqual([t["name"] for t in data["tools"]], ["alpha tool", "Mid Tool", "Zeta Tool"])
            self.assertEqual([t["id"] for t in data["tools"]], ["alpha-tool", "mid-tool", "zeta-tool"])
            for tool in data["tools"]:
                self.assertEqual(tool["sources"], [{"title": src_stem, "url": src}])
            self.assertEqual({c["id"]: c["count"] for c in data["categories"]}["ai-coding-agents"], 3)

            # Mind map ordering: TOOL_0 alpha, TOOL_1 Mid, TOOL_2 Zeta, all from CAT_0
            mm = marker_content(read(vault / "Mind Map.md"), "<!-- mindmap:start -->", "<!-- mindmap:end -->")
            self.assertIn('CAT_0["AI Coding Agents (3)"]', mm)
            self.assertIn('TOOL_0["alpha tool"]', mm)
            self.assertIn('TOOL_2["Zeta Tool"]', mm)
            self.assertIn("  CAT_0 --> TOOL_0", mm)
            self.assertIn("  CAT_0 --> TOOL_1", mm)
            self.assertIn("  CAT_0 --> TOOL_2", mm)
            self.assertNotIn("CAT_1 --> TOOL", mm)

            code, vout, _ = run_cli("validate", "--vault", vault)
            self.assertEqual(code, 0, vout)

    def test_list_and_categories_commands(self):
        with tempfile.TemporaryDirectory() as td:
            vault = build_vault(Path(td))
            run_cli("add", "--vault", vault, "--name", "Alpha", "--url", "https://a.example", "--category", "AI Coding Agents", "--tool-type", "repo", "--description", "d", "--added", "2026-12-01")
            run_cli("add", "--vault", vault, "--name", "Beta", "--url", "https://b.example", "--category", "automation", "--tool-type", "site", "--description", "d", "--added", "2026-12-02")

            code, out, _ = run_cli("list", "--vault", vault)
            self.assertEqual(code, 0)
            self.assertIn("Name", out)
            self.assertIn("Alpha", out)
            self.assertIn("Beta", out)
            self.assertLess(out.index("Alpha"), out.index("Beta"))
            self.assertIn("2 tools (all categories).", out)

            code, out, _ = run_cli("list", "--vault", vault, "--category", "AI Coding Agents")
            self.assertEqual(code, 0)
            self.assertIn("Alpha", out)
            self.assertNotIn("Beta", out)
            self.assertIn("1 tool (AI Coding Agents).", out)

            code, out, _ = run_cli("list", "--vault", vault, "--category", "ai-coding-agents")
            self.assertEqual(code, 0)
            self.assertIn("Alpha", out)

            code, out, err = run_cli("list", "--vault", vault, "--category", "missing")
            self.assertEqual(code, 1)
            self.assertIn("unknown category", err.lower())

            code, out, _ = run_cli("categories", "--vault", vault)
            self.assertEqual(code, 0)
            self.assertIn("ai-coding-agents", out)
            self.assertIn("Unsorted / To Review", out)
            unsorted_row = [line for line in out.splitlines() if "unsorted" in line][0]
            self.assertIn("0", unsorted_row)


class ValidateTests(unittest.TestCase):
    def test_validate_passes_fixture(self):
        with tempfile.TemporaryDirectory() as td:
            vault = build_vault(Path(td))
            code, out, _ = run_cli("validate", "--vault", vault)
            self.assertEqual(code, 0, out)
            self.assertEqual(out.strip(), "Validation passed: 0 tools, 0 sources, 0 warnings.")

    def test_validate_catches_duplicate_url(self):
        with tempfile.TemporaryDirectory() as td:
            vault = build_vault(Path(td))
            write_tool(vault, "Tool One", "Tool One", "https://dupe.example/x")
            write_tool(vault, "Tool Two", "Tool Two", "https://dupe.example/x")
            code, out, _ = run_cli("validate", "--vault", vault)
            self.assertEqual(code, 1)
            self.assertIn("ERROR [01 Tools/Tool Two.md] duplicate URL 'https://dupe.example/x' (also used by 01 Tools/Tool One.md)", out)
            self.assertIn("Validation failed: 1 errors", out)
            # warnings are still listed: both have no source_urls/source_notes
            self.assertIn("WARN [01 Tools/Tool One.md] no source_urls or source_notes", out)

    def test_validate_catches_unknown_category_and_invalid_fields(self):
        with tempfile.TemporaryDirectory() as td:
            vault = build_vault(Path(td))
            path = write_tool(vault, "Bad Cat", "Bad Cat", "https://bad.example/1", category_id="not-a-cat", category="Nope")
            write_tool(vault, "Bad Type", "Bad Type", "https://bad.example/2").write_text(
                read(vault / "01 Tools" / "Bad Type.md").replace('tool_type: "site"', 'tool_type: "banana"').replace('status: "inbox"', 'status: "sleeping"'),
                encoding="utf-8",
            )
            (vault / "01 Tools" / "No Url.md").write_text(
                "---\ntype: tool\nname: \"No Url\"\ncategory: \"Automation & Workflows\"\ndescription: \"\"\ntags:\n  - tool\n---\n\n# No Url\n",
                encoding="utf-8",
            )
            (vault / "01 Tools" / "Broken.md").write_text("# no frontmatter here\n", encoding="utf-8")
            code, out, _ = run_cli("validate", "--vault", vault)
            self.assertEqual(code, 1)
            self.assertIn("ERROR [01 Tools/Bad Cat.md] unknown category 'not-a-cat'", out)
            self.assertIn("ERROR [01 Tools/Bad Type.md] invalid tool_type 'banana'", out)
            self.assertIn("ERROR [01 Tools/Bad Type.md] invalid status 'sleeping'", out)
            self.assertIn("ERROR [01 Tools/Broken.md] malformed frontmatter", out)
            self.assertIn("WARN [01 Tools/No Url.md] missing URL", out)
            self.assertIn("WARN [01 Tools/No Url.md] empty description", out)
            self.assertIn("WARN [01 Tools/No Url.md] no source_urls or source_notes", out)
            self.assertIn("Validation failed:", out)
            # rebuild still works and parks unknown category under unsorted
            code, rout, _ = run_cli("rebuild", "--vault", vault)
            self.assertEqual(code, 0)
            self.assertIn("ERROR [01 Tools/Bad Cat.md] unknown category", rout)
            data = json.loads(read(vault / "_System" / "graph-data.json"))
            bad = [t for t in data["tools"] if t["name"] == "Bad Cat"][0]
            self.assertEqual(bad["categoryId"], "unsorted")
            self.assertIn("category/unsorted", bad["tags"])

    def test_validate_catches_missing_markers_notes_and_taxonomy(self):
        with tempfile.TemporaryDirectory() as td:
            vault = build_vault(Path(td))
            # remove markers from Home recent + category note
            home = read(vault / "Home.md").replace("<!-- recent:start -->", "<!-- recent:gone -->")
            (vault / "Home.md").write_text(home, encoding="utf-8")
            cat_path = vault / "02 Categories" / "Design & Frontend.md"
            cat_path.write_text(read(cat_path).replace("<!-- tools:end -->", ""), encoding="utf-8")
            # missing category note
            (vault / "02 Categories" / "Productivity & Knowledge.md").unlink()
            # missing mind map file
            (vault / "Mind Map.md").unlink()
            code, out, _ = run_cli("validate", "--vault", vault)
            self.assertEqual(code, 1)
            self.assertIn("ERROR [Home.md] missing generated markers <!-- recent:start --> ... <!-- recent:end -->", out)
            self.assertIn("ERROR [02 Categories/Design & Frontend.md] missing generated markers <!-- tools:start --> ... <!-- tools:end -->", out)
            self.assertIn("ERROR [02 Categories] missing category note for 'Productivity & Knowledge' (category_id 'productivity')", out)
            self.assertIn("ERROR [Mind Map.md] file missing", out)

        with tempfile.TemporaryDirectory() as td:
            vault = build_vault(Path(td))
            (vault / "_System" / "taxonomy.json").write_text("{not json", encoding="utf-8")
            code, out, _ = run_cli("validate", "--vault", vault)
            self.assertEqual(code, 1)
            self.assertIn("ERROR [_System/taxonomy.json] invalid taxonomy JSON", out)

        with tempfile.TemporaryDirectory() as td:
            vault = build_vault(Path(td))
            (vault / "_System" / "taxonomy.json").unlink()
            code, out, _ = run_cli("validate", "--vault", vault)
            self.assertEqual(code, 1)
            self.assertIn("ERROR [_System/taxonomy.json]", out)

        with tempfile.TemporaryDirectory() as td:
            vault = build_vault(Path(td))
            write_tool(vault, "Broken Link", "Broken Link", "https://ok.example/1")
            text = read(vault / "01 Tools" / "Broken Link.md").replace(
                "source_notes: []", 'source_notes:\n  - "[[Does Not Exist]]"'
            )
            (vault / "01 Tools" / "Broken Link.md").write_text(text, encoding="utf-8")
            code, out, _ = run_cli("validate", "--vault", vault)
            self.assertEqual(code, 0, out)
            self.assertIn("WARN [01 Tools/Broken Link.md] broken source link [[Does Not Exist]]", out)


class RebuildTests(unittest.TestCase):
    def test_rebuild_is_idempotent_apart_from_timestamps(self):
        with tempfile.TemporaryDirectory() as td:
            vault = build_vault(Path(td))
            run_cli("add", "--vault", vault, "--name", "Idem Tool", "--url", "https://idem.example", "--category", "automation", "--description", "Stable.", "--source-url", "https://fb.watch/abc/", "--added", "2026-12-20")

            def snapshot():
                files = {}
                for rel in (
                    "Home.md", "Mind Map.md", "03 Sources/Sources.md", "_System/graph-data.json",
                    "02 Categories/Automation & Workflows.md", "02 Categories/Unsorted & To Review.md",
                ):
                    files[rel] = read(vault / rel)
                for p in (vault / "03 Sources").glob("Reel - *.md"):
                    files[f"03 Sources/{p.name}"] = read(p)
                return files

            first = snapshot()
            # second rebuild (same minute expected; timestamps normalised anyway)
            code, out, _ = run_cli("rebuild", "--vault", vault)
            self.assertEqual(code, 0, out)
            second = snapshot()

            stamp_re = re.compile(r"_Last rebuilt: \d{4}-\d{2}-\d{2} \d{2}:\d{2}_")
            for rel in first:
                a, b = first[rel], second[rel]
                if rel == "Home.md":
                    a, b = stamp_re.sub("_Last rebuilt: X_", a), stamp_re.sub("_Last rebuilt: X_", b)
                if rel == "_System/graph-data.json":
                    da, db = json.loads(a), json.loads(b)
                    da.pop("generated"), db.pop("generated")
                    a, b = json.dumps(da, sort_keys=True), json.dumps(db, sort_keys=True)
                self.assertEqual(a, b, f"{rel} changed between rebuilds")

            # No generated timestamp in marker blocks other than Home stats
            self.assertIn("_Last rebuilt:", marker_content(second["Home.md"], "<!-- stats:start -->", "<!-- stats:end -->"))

            # third rebuild: only graph-data.json / Mind Map.html may be reported as updated
            code, out, _ = run_cli("rebuild", "--vault", vault)
            self.assertEqual(code, 0)
            data = json.loads(read(vault / "_System" / "graph-data.json"))
            self.assertEqual(data["stats"], {"tools": 1, "categories": 10, "sources": 1})
            self.assertIn("Warnings: 0", out)

    def test_missing_template_and_missing_markers_do_not_crash(self):
        with tempfile.TemporaryDirectory() as td:
            vault = build_vault(Path(td), template=False)
            code, out, _ = run_cli("add", "--vault", vault, "--name", "No Template Tool", "--url", "https://nt.example", "--category", "dev-tools", "--description", "Works.", "--added", "2026-12-05")
            self.assertEqual(code, 0, out)
            self.assertTrue((vault / "_System" / "graph-data.json").is_file())
            self.assertFalse((vault / "Mind Map.html").exists())
            self.assertIn("WARN [_System/graph-template.html] template missing", out)
            self.assertIn("Warnings: 1", out)
            data = json.loads(read(vault / "_System" / "graph-data.json"))
            self.assertEqual(data["tools"][0]["name"], "No Template Tool")

        with tempfile.TemporaryDirectory() as td:
            vault = build_vault(Path(td))
            # strip markers from several targets
            for rel, marker in (
                ("02 Categories/Developer Tools & CLIs.md", "<!-- tools:start -->"),
                ("03 Sources/Sources.md", "<!-- sources:start -->"),
                ("Mind Map.md", "<!-- mindmap:start -->"),
                ("Home.md", "<!-- categories:start -->"),
            ):
                p = vault / rel
                p.write_text(read(p).replace(marker, "<!-- removed -->"), encoding="utf-8")
            # delete Sources.md entirely as well
            (vault / "03 Sources" / "Sources.md").unlink()
            (vault / "Home.md").write_text(read(vault / "Home.md").replace("<!-- categories:start -->", "<!-- cats:start -->"), encoding="utf-8")

            code, out, err = run_cli("rebuild", "--vault", vault)
            self.assertEqual(code, 0, err + out)
            self.assertIn("WARN [02 Categories/Developer Tools & CLIs.md] missing markers", out)
            self.assertIn("WARN [03 Sources/Sources.md] file missing; skipped", out)
            self.assertIn("WARN [Mind Map.md] missing markers", out)
            self.assertIn("WARN [Home.md] missing markers <!-- categories:start --> ... <!-- categories:end -->", out)
            # Home stats/recent still updated even though categories marker is gone
            home = read(vault / "Home.md")
            self.assertIn("_Last rebuilt:", marker_content(home, "<!-- stats:start -->", "<!-- stats:end -->"))
            self.assertEqual(marker_content(home, "<!-- recent:start -->", "<!-- recent:end -->"), "_No tools yet — send your first links._")
            self.assertTrue((vault / "_System" / "graph-data.json").is_file())
            self.assertTrue((vault / "Mind Map.html").is_file())
            # Category note content outside markers preserved
            self.assertIn("Dev tools.", read(vault / "02 Categories" / "Developer Tools & CLIs.md"))

    def test_category_notes_resolved_by_frontmatter_category_id(self):
        with tempfile.TemporaryDirectory() as td:
            vault = build_vault(Path(td))
            # rename the unsorted note to a stem unrelated to its display name
            old = vault / "02 Categories" / "Unsorted & To Review.md"
            parked = vault / "02 Categories" / "Parking Lot.md"
            old.rename(parked)
            code, out, err = run_cli("add", "--vault", vault, "--name", "Parked Tool", "--description", "Goes to unsorted.", "--added", "2026-12-04")
            self.assertEqual(code, 0, err + out)
            tool_text = read(vault / "01 Tools" / "Parked Tool.md")
            self.assertIn("- Category: [[Parking Lot]]", tool_text)
            self.assertNotIn("[[Unsorted / To Review]]", tool_text)
            cat_block = marker_content(read(parked), "<!-- tools:start -->", "<!-- tools:end -->")
            self.assertEqual(cat_block, "- [[Parked Tool]] — Goes to unsorted.")
            home = read(vault / "Home.md")
            cats_block = marker_content(home, "<!-- categories:start -->", "<!-- categories:end -->")
            self.assertIn("| [[Parking Lot]] | 1 |", cats_block)
            self.assertNotIn("[[Unsorted / To Review]]", cats_block)
            # display names in frontmatter / graph data stay human-readable
            fm, _ = journey.parse_frontmatter(tool_text)
            self.assertEqual(fm["category"], "Unsorted / To Review")
            self.assertEqual(fm["category_id"], "unsorted")
            data = json.loads(read(vault / "_System" / "graph-data.json"))
            self.assertEqual(data["tools"][0]["categoryId"], "unsorted")
            self.assertIn("Unsorted / To Review", [c["name"] for c in data["categories"]])
            code, vout, _ = run_cli("validate", "--vault", vault)
            self.assertEqual(code, 0, vout)

    def test_missing_category_note_reported_by_category_id(self):
        with tempfile.TemporaryDirectory() as td:
            vault = build_vault(Path(td))
            (vault / "02 Categories" / "Unsorted & To Review.md").unlink()
            code, out, _ = run_cli("validate", "--vault", vault)
            self.assertEqual(code, 1)
            self.assertIn("ERROR [02 Categories] missing category note for 'Unsorted / To Review' (category_id 'unsorted')", out)
            code, out, _ = run_cli("rebuild", "--vault", vault)
            self.assertEqual(code, 0, out)
            self.assertIn("WARN [02 Categories] no note with category_id 'unsorted' for 'Unsorted / To Review'; skipped", out)
            # fallback wikilink stays filename-safe when no note exists
            home = read(vault / "Home.md")
            cats_block = marker_content(home, "<!-- categories:start -->", "<!-- categories:end -->")
            self.assertIn("| [[Unsorted - To Review]] | 0 |", cats_block)

    def test_template_without_token_warns(self):
        with tempfile.TemporaryDirectory() as td:
            vault = build_vault(Path(td))
            (vault / "_System" / "graph-template.html").write_text("<html><body>no token</body></html>", encoding="utf-8")
            code, out, _ = run_cli("rebuild", "--vault", vault)
            self.assertEqual(code, 0, out)
            self.assertIn("not found; skipped writing Mind Map.html", out)
            self.assertFalse((vault / "Mind Map.html").exists())
            self.assertTrue((vault / "_System" / "graph-data.json").is_file())

    def test_graph_html_script_safety_and_generated_source_urls(self):
        with tempfile.TemporaryDirectory() as td:
            vault = build_vault(Path(td))
            code, _out, err = run_cli(
                "add", "--vault", vault, "--name", "Script </script> Tool", "--url", "https://x.example/?a=1&b=2",
                "--category", "automation", "--tool-type", "site",
                "--description", "Contains </script> and <b>tags</b> & ampersands.",
                "--added", "2026-12-09",
            )
            self.assertEqual(code, 0, err)
            html = read(vault / "Mind Map.html")
            self.assertNotIn("</script> Tool", html)  # inside DATA the '<' must be escaped
            self.assertEqual(html.count("</script>"), 1)  # only the template's own closing tag
            match = re.search(r"const DATA = (\{.*\});\s*</script>", html, re.S)
            self.assertIsNotNone(match)
            data = json.loads(match.group(1))
            self.assertEqual(data["tools"][0]["name"], "Script </script> Tool")
            self.assertEqual(data["tools"][0]["description"], "Contains </script> and <b>tags</b> & ampersands.")
            self.assertEqual(data["tools"][0]["sources"], [])

            # Tool written by hand with source_urls but no source_notes -> sources still appear in graph data
            write_tool(vault, "Hand Made", "Hand Made", "https://hand.example/1")
            p = vault / "01 Tools" / "Hand Made.md"
            p.write_text(read(p).replace("source_urls: []", 'source_urls:\n  - "https://www.facebook.com/reel/hand1"').replace(
                "source_notes: []", 'source_notes:\n  - "[[Missing Source]]"'
            ), encoding="utf-8")
            code, out, _ = run_cli("rebuild", "--vault", vault)
            self.assertEqual(code, 0, out)
            data = json.loads(read(vault / "_System" / "graph-data.json"))
            hand = [t for t in data["tools"] if t["name"] == "Hand Made"][0]
            self.assertEqual(hand["sources"], [
                {"title": "Missing Source", "url": ""},
                {"title": "Source", "url": "https://www.facebook.com/reel/hand1"},
            ])


class NamingTests(unittest.TestCase):
    def test_sanitize_filename(self):
        self.assertEqual(journey.sanitize_filename('A/B:C*D?"E<F>G|H'), "A-B-C-D--E-F-G-H")
        self.assertEqual(journey.sanitize_filename("  Spaced   Out   Name  "), "Spaced Out Name")
        self.assertEqual(journey.sanitize_filename("Trailing dots... "), "Trailing dots")
        self.assertEqual(journey.sanitize_filename("bad\x01ctl\x1fchars"), "bad-ctl-chars")
        self.assertEqual(journey.sanitize_filename("line\nbreak\ttab"), "line-break-tab")
        self.assertEqual(journey.sanitize_filename("", ), "Untitled")
        long_name = "x" * 200
        result = journey.sanitize_filename(long_name)
        self.assertEqual(len(result), 120)
        self.assertEqual(journey.sanitize_filename("a" * 119 + " ."), "a" * 119)

    def test_mermaid_label_escaping(self):
        self.assertEqual(journey.mermaid_label('He said "hi"\nnext'), "He said #quot;hi#quot; next")
        self.assertEqual(journey.mermaid_label("A [bracket] (paren)"), "A [bracket] (paren)")
        long_label = journey.mermaid_label("L" * 100)
        self.assertEqual(len(long_label), 48)
        self.assertTrue(long_label.endswith("…"))
        self.assertEqual(journey.mermaid_label(""), "Untitled")

    def test_add_sanitizes_filename_and_escapes_mermaid(self):
        with tempfile.TemporaryDirectory() as td:
            vault = build_vault(Path(td))
            code, out, err = run_cli(
                "add", "--vault", vault, "--name", 'Weird "Tool" [x]: A/B?', "--category", "automation",
                "--description", "Line one\nline two", "--added", "2026-12-07",
            )
            self.assertEqual(code, 0, err + out)
            tool_path = vault / "01 Tools" / 'Weird -Tool- [x]- A-B-.md'
            self.assertTrue(tool_path.is_file(), [p.name for p in (vault / "01 Tools").iterdir()])
            fm, _ = journey.parse_frontmatter(read(tool_path))
            self.assertEqual(fm["name"], 'Weird "Tool" [x]: A/B?')
            mm = marker_content(read(vault / "Mind Map.md"), "<!-- mindmap:start -->", "<!-- mindmap:end -->")
            self.assertIn('TOOL_0["Weird #quot;Tool#quot; [x]: A/B?"]', mm)
            # description with newline collapsed to one line in category MOC
            cat_block = marker_content(read(vault / "02 Categories" / "Automation & Workflows.md"), "<!-- tools:start -->", "<!-- tools:end -->")
            self.assertEqual(cat_block, '- [[Weird "Tool" [x]: A/B?]] — Line one line two')

            # duplicate slug names get unique graph ids
            code, _out, err = run_cli("add", "--vault", vault, "--name", "Café Tool", "--category", "automation", "--added", "2026-12-08")
            self.assertEqual(code, 0, err)
            code, _out, err = run_cli("add", "--vault", vault, "--name", "Cafe Tool", "--category", "automation", "--added", "2026-12-08")
            self.assertEqual(code, 0, err)
            code, _out, err = run_cli("add", "--vault", vault, "--name", "!!!", "--category", "automation", "--added", "2026-12-08")
            self.assertEqual(code, 0, err)
            data = json.loads(read(vault / "_System" / "graph-data.json"))
            ids = [t["id"] for t in data["tools"]]
            self.assertEqual(len(ids), len(set(ids)))
            self.assertIn("cafe-tool", ids)
            self.assertIn("cafe-tool-2", ids)
            self.assertIn("tool", ids)  # slug fallback when the name has no alnum characters


FAKE_REPO = {
    "language": "Rust",
    "license": {"spdx_id": "Apache-2.0", "name": "Apache License 2.0"},
    "stargazers_count": 56724,
    "forks_count": 3100,
    "open_issues_count": 42,
    "homepage": "https://agent-browser.dev",
    "topics": ["browser", "agents"],
    "pushed_at": "2026-12-20T10:00:00Z",
    "archived": False,
}


class DetailTests(unittest.TestCase):
    def setUp(self):
        self._real_fetch = journey.fetch_github_repo
        self.calls: list[str] = []

        def fake(slug, token="", timeout=20.0):
            self.calls.append(slug)
            if slug == "broken/repo":
                raise journey.JourneyError("GitHub API 403 for broken/repo")
            return dict(FAKE_REPO)

        journey.fetch_github_repo = fake

    def tearDown(self):
        journey.fetch_github_repo = self._real_fetch

    def _add_repo_tool(self, vault: Path, name: str = "agent-browser", repo: str = "vercel-labs/agent-browser") -> Path:
        code, _out, err = run_cli(
            "add", "--vault", vault, "--name", name, "--url", f"https://github.com/{repo}",
            "--repo", repo, "--category", "automation", "--tool-type", "repo",
            "--description", "Browser CLI for agents.", "--added", "2026-12-23",
            "--source-url", "https://www.facebook.com/reel/111", "--source-name", "Browser Reel",
        )
        self.assertEqual(code, 0, err)
        return vault / "01 Tools" / f"{name}.md"

    def test_github_slug(self):
        self.assertEqual(journey.github_slug("owner/repo"), "owner/repo")
        self.assertEqual(journey.github_slug("", "https://github.com/a/b.git"), "a/b")
        self.assertEqual(journey.github_slug("", "https://github.com/a/b/tree/main/x"), "a/b")
        self.assertEqual(journey.github_slug("https://github.com/c/d"), "c/d")
        self.assertEqual(journey.github_slug("", "https://example.com/a/b"), "")
        self.assertEqual(journey.github_slug("", "https://github.com/only-owner"), "")

    def test_default_body_has_facts_block_and_source_links(self):
        with tempfile.TemporaryDirectory() as td:
            vault = build_vault(Path(td))
            path = self._add_repo_tool(vault)
            _fm, body = journey.parse_frontmatter(read(path))
            self.assertIn("<!-- repo-facts:start -->\n_Not fetched yet.", body)
            self.assertIn("- Source: [[Browser Reel]]", body)
            self.assertNotIn("- GitHub:", body)  # main link already is the GitHub URL
            code, out, _ = run_cli("todo", "--vault", vault)
            self.assertEqual(code, 0)
            self.assertIn("agent-browser", out)
            self.assertIn("4 empty template bullets; repo facts not fetched", out)

    def test_fetch_fills_and_refreshes_facts(self):
        with tempfile.TemporaryDirectory() as td:
            vault = build_vault(Path(td))
            path = self._add_repo_tool(vault)
            code, out, err = run_cli("fetch", "--vault", vault, "--name", "AGENT-BROWSER")
            self.assertEqual(code, 0, err + out)
            self.assertEqual(self.calls, ["vercel-labs/agent-browser"])
            facts = marker_content(read(path), "<!-- repo-facts:start -->", "<!-- repo-facts:end -->")
            self.assertIn("- Repo: [vercel-labs/agent-browser](https://github.com/vercel-labs/agent-browser) · Rust · Apache-2.0", facts)
            self.assertIn("- Stars: 56,724 · Forks: 3,100 · Open issues: 42", facts)
            self.assertIn("- Homepage: https://agent-browser.dev", facts)
            self.assertIn("- Topics: browser, agents", facts)
            self.assertIn("- Last push: 2026-12-20", facts)
            # frontmatter untouched
            fm, _ = journey.parse_frontmatter(read(path))
            self.assertEqual(fm["repo"], "vercel-labs/agent-browser")

    def test_fetch_inserts_section_when_markers_missing_and_reports_failures(self):
        with tempfile.TemporaryDirectory() as td:
            vault = build_vault(Path(td))
            write_tool(vault, "Plain Site", "Plain Site", "https://example.com/site")
            legacy = write_tool(vault, "Legacy", "Legacy", "https://github.com/legacy/tool")
            legacy.write_text(read(legacy) + "\n## Links\n- x\n", encoding="utf-8")
            write_tool(vault, "Broken", "Broken", "https://github.com/broken/repo")
            code, out, _err = run_cli("fetch", "--vault", vault, "--all")
            self.assertEqual(code, 1)
            self.assertIn("SKIP [01 Tools/Plain Site.md] not a GitHub repo", out)
            self.assertIn("FAIL [01 Tools/Broken.md] GitHub API 403", out)
            text = read(legacy)
            self.assertLess(text.index("## Repo facts"), text.index("## Links"))
            self.assertIn("- Stars: 56,724", text)
            code, _out, err = run_cli("fetch", "--vault", vault, "--name", "Plain Site")
            self.assertEqual(code, 1)
            self.assertIn("has no GitHub repo", err)
            code, _out, err = run_cli("fetch", "--vault", vault)
            self.assertEqual(code, 1)
            self.assertIn("pass --name NAME or --all", err)

    def test_update_body_keeps_fetched_facts_and_attaches_sources(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            vault = build_vault(root)
            path = self._add_repo_tool(vault)
            run_cli("fetch", "--vault", vault, "--name", "agent-browser")
            body_file = root / "body.md"
            body_file.write_text(
                "# agent-browser\n\n> [!summary] Detailed.\n\n## What it does\n\n- Drives a real browser.\n\n"
                "## Repo facts\n\n<!-- repo-facts:start -->\n_Not fetched yet._\n<!-- repo-facts:end -->\n",
                encoding="utf-8",
            )
            code, out, err = run_cli(
                "update", "--vault", vault, "--name", "agent-browser", "--body-file", body_file,
                "--status", "active", "--description", "New summary.", "--tags", "cli,rust",
                "--source-url", "https://www.youtube.com/watch?v=zzz", "--source-url", "https://www.facebook.com/reel/111",
            )
            self.assertEqual(code, 0, err)
            self.assertIn("Updated 01 Tools/agent-browser.md", out)
            fm, body = journey.parse_frontmatter(read(path))
            self.assertEqual(fm["status"], "active")
            self.assertEqual(fm["description"], "New summary.")
            self.assertEqual(fm["tags"], ["tool", "category/automation", "cli", "rust"])
            self.assertEqual(fm["source_urls"], ["https://www.facebook.com/reel/111", "https://www.youtube.com/watch?v=zzz"])
            self.assertEqual(len(fm["source_notes"]), 2)
            self.assertEqual(fm["source_notes"][0], "[[Browser Reel]]")
            self.assertIn("- Drives a real browser.", body)
            self.assertIn("- Stars: 56,724", body)  # fetched facts carried over
            self.assertNotIn("_Not fetched yet._", body)
            self.assertIn("New summary.", read(vault / "02 Categories" / "Automation & Workflows.md"))
            self.assertEqual(len(list((vault / "03 Sources").glob("*.md"))), 3)  # index + 2 sources
            code, out, _ = run_cli("todo", "--vault", vault)
            self.assertIn("All 1 tool have filled-in notes.", out)

    def test_update_errors_and_dry_run(self):
        with tempfile.TemporaryDirectory() as td:
            vault = build_vault(Path(td))
            path = self._add_repo_tool(vault)
            before = read(path)
            code, _out, err = run_cli("update", "--vault", vault, "--name", "missing")
            self.assertEqual(code, 1)
            self.assertIn("no tool note named 'missing'", err)
            code, _out, err = run_cli("update", "--vault", vault, "--name", "agent-browser", "--status", "bogus")
            self.assertEqual(code, 1)
            self.assertIn("invalid --status", err)
            code, out, err = run_cli("update", "--vault", vault, "--name", "agent-browser", "--status", "active", "--dry-run")
            self.assertEqual(code, 0, err)
            self.assertIn('status: "active"', out)
            self.assertEqual(read(path), before)


class ObsidianGraphTests(unittest.TestCase):
    def test_rebuild_writes_color_groups_and_keeps_other_settings(self):
        with tempfile.TemporaryDirectory() as td:
            vault = build_vault(Path(td))
            graph = vault / ".obsidian" / "graph.json"
            graph.parent.mkdir()
            graph.write_text(json.dumps({"search": "path:x", "colorGroups": [], "repelStrength": 10}), encoding="utf-8")
            code, out, err = run_cli("rebuild", "--vault", vault)
            self.assertEqual(code, 0, err)
            data = json.loads(read(graph))
            self.assertEqual(data["search"], "path:x")
            self.assertEqual(data["repelStrength"], 10)
            groups = data["colorGroups"]
            self.assertEqual(groups[0], {"query": 'path:"Home"', "color": {"a": 1, "rgb": 0xF5B84B}})
            self.assertEqual(len(groups), 1 + len(TAXONOMY["categories"]))
            self.assertIn({"query": "tag:#category/ai-coding-agents", "color": {"a": 1, "rgb": 0x4F8BFF}}, groups)
            before = read(graph)
            run_cli("rebuild", "--vault", vault)
            self.assertEqual(read(graph), before)  # unchanged on second rebuild

    def test_rebuild_without_obsidian_folder_is_fine(self):
        with tempfile.TemporaryDirectory() as td:
            vault = build_vault(Path(td))
            code, _out, err = run_cli("rebuild", "--vault", vault)
            self.assertEqual(code, 0, err)
            self.assertFalse((vault / ".obsidian").exists())

    def test_nested_parent_categories(self):
        with tempfile.TemporaryDirectory() as td:
            vault = build_vault(Path(td))
            tax = json.loads(read(vault / "_System" / "taxonomy.json"))
            tax["categories"].extend([
                {"id": "rust-world", "name": "Rust World", "color": "#DE5B33", "description": "Rust tools."},
                {"id": "rust-cli", "name": "Rust CLIs", "parent": "rust-world", "color": "#E8744A", "description": "Rust CLIs."},
            ])
            (vault / "_System" / "taxonomy.json").write_text(json.dumps(tax, indent=2), encoding="utf-8")
            for cid, name, parent_link in (("rust-world", "Rust World", "Home"), ("rust-cli", "Rust CLIs", "Rust World")):
                (vault / "02 Categories" / f"{name}.md").write_text(
                    f"---\ntype: category\ncategory_id: {cid}\n---\n\n# {name}\n\n[[{parent_link}]]\n\n"
                    "<!-- tools:start -->\n_No tools yet._\n<!-- tools:end -->\n",
                    encoding="utf-8",
                )
            code, _out, err = run_cli(
                "add", "--vault", vault, "--name", "ripgrep", "--url", "https://github.com/BurntSushi/ripgrep",
                "--repo", "BurntSushi/ripgrep", "--category", "rust-cli", "--tool-type", "repo",
                "--description", "Fast grep in Rust.", "--added", "2026-12-24",
            )
            self.assertEqual(code, 0, err)
            self.assertIn("- [[Rust CLIs]] (1)", read(vault / "02 Categories" / "Rust World.md"))
            home = read(vault / "Home.md")
            self.assertIn("| [[Rust World]] | 1 |", home)
            self.assertIn("| ↳ [[Rust CLIs]] | 1 |", home)
            mm = read(vault / "Mind Map.md")
            self.assertIn("HOME --> CAT_10", mm)
            self.assertIn("CAT_10 --> CAT_11", mm)
            self.assertNotIn("HOME --> CAT_11", mm)
            gdata = json.loads(read(vault / "_System" / "graph-data.json"))
            sub = next(c for c in gdata["categories"] if c["id"] == "rust-cli")
            self.assertEqual(sub["parent"], "rust-world")


class CliTests(unittest.TestCase):
    def test_help_and_missing_vault(self):
        code, out, _ = run_cli("--help")
        self.assertEqual(code, 0)
        for cmd in ("add", "update", "fetch", "todo", "rebuild", "validate", "list", "categories"):
            self.assertIn(cmd, out)
        with tempfile.TemporaryDirectory() as td:
            missing = Path(td) / "nope"
            for cmd in ("rebuild", "validate", "list", "categories"):
                code, _out, err = run_cli(cmd, "--vault", missing)
                self.assertEqual(code, 1, cmd)
                self.assertIn("vault folder not found", err)

    def test_validate_without_system_dir(self):
        with tempfile.TemporaryDirectory() as td:
            vault = Path(td) / "vault"
            (vault / "01 Tools").mkdir(parents=True)
            code, out, _ = run_cli("validate", "--vault", vault)
            self.assertEqual(code, 1)
            self.assertIn("ERROR [_System] missing _System directory", out)
            self.assertIn("ERROR [_System/taxonomy.json]", out)


if __name__ == "__main__":
    unittest.main()
