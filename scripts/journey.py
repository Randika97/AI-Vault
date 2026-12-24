#!/usr/bin/env python3
"""journey.py - automation for the AI Journey Obsidian vault.

Commands: add, update, fetch, todo, rebuild, validate, list, categories.
Standard library only. Run `python scripts/journey.py --help`.
"""
from __future__ import annotations

import argparse
import datetime as _dt
import hashlib
import json
import os
import re
import sys
import unicodedata
import urllib.error
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import urlparse

DEFAULT_VAULT = Path(__file__).resolve().parent.parent / "AI-Journey-Vault"

TOOLS_DIR = "01 Tools"
CATEGORIES_DIR = "02 Categories"
SOURCES_DIR = "03 Sources"
SYSTEM_DIR = "_System"
TAXONOMY_FILE = "_System/taxonomy.json"
TEMPLATE_FILE = "_System/graph-template.html"
GRAPH_DATA_FILE = "_System/graph-data.json"
MINDMAP_HTML = "Mind Map.html"
OBSIDIAN_GRAPH = ".obsidian/graph.json"
HOME_COLOR = "#F5B84B"
MINDMAP_MD = "Mind Map.md"
HOME_MD = "Home.md"
SOURCES_INDEX = "03 Sources/Sources.md"
GRAPH_TOKEN = "/*__GRAPH_DATA__*/"
UNSORTED_ID = "unsorted"
UNSORTED_NAME = "Unsorted / To Review"
RECENT_LIMIT = 8
MAX_FILENAME = 120

M_TOOLS = ("<!-- tools:start -->", "<!-- tools:end -->")
M_LINKED = ("<!-- linked-tools:start -->", "<!-- linked-tools:end -->")
M_SOURCES = ("<!-- sources:start -->", "<!-- sources:end -->")
M_STATS = ("<!-- stats:start -->", "<!-- stats:end -->")
M_CATEGORIES = ("<!-- categories:start -->", "<!-- categories:end -->")
M_RECENT = ("<!-- recent:start -->", "<!-- recent:end -->")
M_MINDMAP = ("<!-- mindmap:start -->", "<!-- mindmap:end -->")
M_FACTS = ("<!-- repo-facts:start -->", "<!-- repo-facts:end -->")
FACTS_PLACEHOLDER = "_Not fetched yet."
GITHUB_API = "https://api.github.com/repos/"


class JourneyError(Exception):
    """Fatal, user-facing error."""


class FrontmatterError(ValueError):
    """Raised when a note's YAML frontmatter is missing or malformed."""


def today_iso() -> str:
    return _dt.date.today().isoformat()


def now_stamp() -> str:
    return _dt.datetime.now().strftime("%Y-%m-%d %H:%M")


# ---------------------------------------------------------------------------
# Frontmatter parser / serializer (small YAML subset)
# ---------------------------------------------------------------------------

def _parse_double_quoted(text: str) -> str:
    try:
        value = json.loads(text)
        if isinstance(value, str):
            return value
    except ValueError:
        pass
    return text[1:-1].replace('\\"', '"').replace("\\\\", "\\")


def _unquote(raw: str) -> str:
    s = raw.strip()
    if len(s) >= 2 and s[0] == '"' and s[-1] == '"':
        return _parse_double_quoted(s)
    if len(s) >= 2 and s[0] == "'" and s[-1] == "'":
        return s[1:-1].replace("''", "'")
    return s


def _split_inline_list(inner: str) -> list[str]:
    items: list[str] = []
    buf: list[str] = []
    quote = ""
    escaped = False
    for ch in inner:
        if quote:
            buf.append(ch)
            if escaped:
                escaped = False
            elif ch == "\\" and quote == '"':
                escaped = True
            elif ch == quote:
                quote = ""
        elif ch in ('"', "'"):
            quote = ch
            buf.append(ch)
        elif ch == ",":
            items.append("".join(buf))
            buf = []
        else:
            buf.append(ch)
    items.append("".join(buf))
    return [part.strip() for part in items]


def parse_inline_list(text: str) -> list[str]:
    s = text.strip()
    inner = s[1:-1] if s.startswith("[") and s.endswith("]") else s
    if not inner.strip():
        return []
    out: list[str] = []
    for part in _split_inline_list(inner):
        if part == "":
            continue
        out.append(_unquote(part))
    return out


def parse_frontmatter(text: str) -> tuple[dict, str]:
    """Return (fields, body). Scalars are strings; lists are lists of strings."""
    if text.startswith("\ufeff"):
        text = text[1:]
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise FrontmatterError("missing opening '---'")
    close = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() in ("---", "..."):
            close = idx
            break
    if close is None:
        raise FrontmatterError("missing closing '---'")
    body = "\n".join(lines[close + 1:])
    if body:
        body += "\n"
    fields: dict = {}
    i = 1
    while i < close:
        line = lines[i]
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            i += 1
            continue
        if line[0] in (" ", "\t"):
            raise FrontmatterError(f"unexpected indentation at line {i + 1}")
        if ":" not in line:
            raise FrontmatterError(f"expected 'key: value' at line {i + 1}")
        key, _, rest = line.partition(":")
        key = key.strip()
        if not key:
            raise FrontmatterError(f"empty key at line {i + 1}")
        rest = rest.strip()
        if rest == "":
            items: list[str] = []
            j = i + 1
            while j < close and re.match(r"^[ \t]*-([ \t]+.*|[ \t]*)$", lines[j]):
                item_raw = lines[j].lstrip()[1:].strip()
                items.append(_unquote(item_raw) if item_raw else "")
                j += 1
            fields[key] = items if items else ""
            i = j
            continue
        if rest.startswith("[") and rest.endswith("]"):
            fields[key] = parse_inline_list(rest)
        else:
            fields[key] = _unquote(rest)
        i += 1
    return fields, body


def yaml_scalar(value: object) -> str:
    """Render any scalar as a JSON-style double-quoted YAML string."""
    if value is None:
        return '""'
    if isinstance(value, bool):
        return "true" if value else "false"
    return json.dumps(str(value), ensure_ascii=False)


def dump_frontmatter(fields: dict) -> str:
    """Serialize fields (insertion order preserved) as a YAML frontmatter block."""
    out = ["---"]
    for key, value in fields.items():
        if isinstance(value, (list, tuple)):
            if not value:
                out.append(f"{key}: []")
            else:
                out.append(f"{key}:")
                for item in value:
                    out.append(f"  - {yaml_scalar(item)}")
        elif key == "type":
            # plain identifier, matches the vault's existing note style: `type: tool`
            out.append(f"{key}: {value}")
        else:
            out.append(f"{key}: {yaml_scalar(value)}")
    out.append("---")
    return "\n".join(out) + "\n"


def as_str(value: object) -> str:
    if value is None:
        return ""
    if isinstance(value, list):
        return ", ".join(str(x) for x in value)
    return str(value).strip()


def as_list(value: object) -> list[str]:
    if value is None or value == "":
        return []
    if isinstance(value, list):
        return [str(x).strip() for x in value if str(x).strip()]
    return [str(value).strip()]


# ---------------------------------------------------------------------------
# Small text / naming helpers
# ---------------------------------------------------------------------------

_INVALID_FN = re.compile(r'[<>:"/\\|?*\x00-\x1f\x7f]')


def sanitize_filename(name: str, max_len: int = MAX_FILENAME) -> str:
    s = _INVALID_FN.sub("-", str(name))
    s = re.sub(r"\s+", " ", s).strip()
    if len(s) > max_len:
        s = s[:max_len]
    s = s.rstrip(" .")
    return s or "Untitled"


def slugify(name: str) -> str:
    s = unicodedata.normalize("NFKD", str(name)).encode("ascii", "ignore").decode("ascii").lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s


def one_line(text: str) -> str:
    return " ".join(str(text).split())


def wikilink_target(link: str) -> str:
    """Extract the note basename from '[[path/Title#h|alias]]'."""
    s = str(link).strip()
    if "[[" in s and "]]" in s:
        s = s[s.index("[[") + 2: s.index("]]")]
    s = s.split("|", 1)[0]
    s = s.split("#", 1)[0]
    s = s.replace("\\", "/").rsplit("/", 1)[-1]
    return s.strip()


def guess_platform(url: str) -> str:
    try:
        host = urlparse(url).netloc.lower()
    except ValueError:
        host = ""
    if not host:
        host = url.lower()
    if any(h in host for h in ("facebook.com", "fb.watch", "fb.com")):
        return "Facebook"
    if any(h in host for h in ("youtube.com", "youtu.be", "youtube")):
        return "YouTube"
    if "instagram.com" in host:
        return "Instagram"
    return "Web"


_GITHUB_SLUG = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")


def github_slug(repo: str, url: str = "") -> str:
    """'owner/repo' from the repo field or a github.com URL; '' when neither is GitHub."""
    candidate = str(repo or "").strip().strip("/")
    if candidate.lower().startswith(("http://", "https://")):
        url, candidate = candidate, ""
    if candidate and _GITHUB_SLUG.match(candidate):
        return candidate
    try:
        parsed = urlparse(str(url or "").strip())
    except ValueError:
        return ""
    if parsed.netloc.lower() not in ("github.com", "www.github.com"):
        return ""
    parts = [p for p in parsed.path.split("/") if p]
    if len(parts) < 2:
        return ""
    slug = f"{parts[0]}/{parts[1].removesuffix('.git')}"
    return slug if _GITHUB_SLUG.match(slug) else ""


_HEX_COLOR = re.compile(r"^#(?:[0-9A-Fa-f]{6}|[0-9A-Fa-f]{3})$")


def safe_color(value: object) -> str:
    s = str(value or "").strip()
    return s if _HEX_COLOR.match(s) else "#9AA4B2"


def plural(count: int, word: str) -> str:
    if count == 1:
        return f"{count} {word}"
    if word == "category":
        return f"{count} categories"
    return f"{count} {word}s"


def replace_marker_block(text: str, start: str, end: str, content: str) -> str | None:
    """Replace everything between the markers (keeping the markers). None if absent."""
    i = text.find(start)
    if i < 0:
        return None
    j = text.find(end, i + len(start))
    if j < 0:
        return None
    block = f"{start}\n{content.strip(chr(10))}\n{end}"
    return text[:i] + block + text[j + len(end):]


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def read_note(path: Path) -> tuple[dict, str]:
    return parse_frontmatter(read_text(path))


# ---------------------------------------------------------------------------
# Taxonomy and model
# ---------------------------------------------------------------------------

def load_taxonomy(vault: Path) -> dict:
    path = vault / TAXONOMY_FILE
    if not path.is_file():
        raise JourneyError(f"missing taxonomy file: {TAXONOMY_FILE}")
    try:
        data = json.loads(read_text(path))
    except (OSError, ValueError) as exc:
        raise JourneyError(f"invalid taxonomy JSON in {TAXONOMY_FILE}: {exc}") from exc
    if not isinstance(data, dict) or not isinstance(data.get("categories"), list) or not data["categories"]:
        raise JourneyError(f"invalid taxonomy in {TAXONOMY_FILE}: 'categories' must be a non-empty list")
    cats: list[dict] = []
    seen: set[str] = set()
    for idx, raw in enumerate(data["categories"]):
        if not isinstance(raw, dict) or not str(raw.get("id", "")).strip() or not str(raw.get("name", "")).strip():
            raise JourneyError(f"invalid taxonomy in {TAXONOMY_FILE}: category #{idx} needs non-empty 'id' and 'name'")
        cid = str(raw["id"]).strip()
        if cid in seen:
            raise JourneyError(f"invalid taxonomy in {TAXONOMY_FILE}: duplicate category id '{cid}'")
        seen.add(cid)
        cats.append({
            "id": cid,
            "name": str(raw["name"]).strip(),
            "parent": str(raw.get("parent") or "").strip(),
            "color": safe_color(raw.get("color")),
            "description": str(raw.get("description") or "").strip(),
        })
    for cat in cats:
        parent = cat["parent"]
        if parent and (parent not in seen or parent == cat["id"]):
            raise JourneyError(
                f"invalid taxonomy in {TAXONOMY_FILE}: category '{cat['id']}' has invalid parent '{parent}'"
            )
    tool_types = [str(x).strip() for x in data.get("tool_types", []) if str(x).strip()]
    statuses = [str(x).strip() for x in data.get("statuses", []) if str(x).strip()]
    return {
        "vault_name": str(data.get("vault_name") or "AI Journey Vault"),
        "categories": cats,
        "tool_types": tool_types or ["repo", "site", "app", "skill", "prompt", "plugin", "article", "video", "other"],
        "statuses": statuses or ["inbox", "reviewed", "active", "archived"],
    }


def resolve_category(taxonomy: dict, value: str) -> dict | None:
    """Match a category by id or display name, case-insensitively."""
    needle = str(value).strip().casefold()
    if not needle:
        return None
    for cat in taxonomy["categories"]:
        if needle in (cat["id"].casefold(), cat["name"].casefold()):
            return cat
    return None


def category_note_paths(vault: Path, categories: list[dict]) -> dict[str, Path]:
    """Map category id -> note path in 02 Categories.

    Notes are matched only by their frontmatter `category_id`, never by display
    name: display names are not always valid filenames ("Unsorted / To Review"
    lives in "Unsorted & To Review.md"), so the note stem is the wikilink target.
    """
    found: dict[str, Path] = {}
    folder = vault / CATEGORIES_DIR
    ids = {c["id"] for c in categories}
    if not folder.is_dir():
        return found
    for path in sorted(folder.iterdir(), key=lambda p: p.name.casefold()):
        if not path.is_file() or path.suffix.lower() != ".md" or path.name.startswith("_"):
            continue
        try:
            fm, _body = read_note(path)
        except (OSError, FrontmatterError):
            continue
        cid = as_str(fm.get("category_id"))
        if cid in ids and cid not in found:
            found[cid] = path
    return found


def category_link(vault: Path, categories: list[dict], cat: dict, note_paths: dict[str, Path] | None = None) -> str:
    """Wikilink target for a category: its note stem, or a filename-safe fallback."""
    paths = category_note_paths(vault, categories) if note_paths is None else note_paths
    path = paths.get(cat["id"])
    return path.stem if path is not None else sanitize_filename(cat["name"])


@dataclass
class Tool:
    stem: str
    rel: str
    name: str
    category_id: str
    category_name: str
    tool_type: str
    url: str
    repo: str
    status: str
    description: str
    tags: list[str]
    source_urls: list[str]
    source_notes: list[str]
    added: str
    frontmatter: dict = field(default_factory=dict)


@dataclass
class SourceNote:
    stem: str
    rel: str
    title: str
    platform: str
    url: str
    captured: str
    frontmatter: dict = field(default_factory=dict)


@dataclass
class Model:
    vault: Path
    taxonomy: dict | None
    tools: list[Tool] = field(default_factory=list)
    sources: list[SourceNote] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    categories: list[dict] = field(default_factory=list)
    cat_by_id: dict[str, dict] = field(default_factory=dict)
    cat_links: dict[str, str] = field(default_factory=dict)  # category id -> note stem (wikilink target)
    tools_by_cat: dict[str, list[Tool]] = field(default_factory=dict)
    sources_by_key: dict[str, SourceNote] = field(default_factory=dict)

    def source_for_link(self, link: str) -> SourceNote | None:
        return self.sources_by_key.get(wikilink_target(link).casefold())

    def child_categories(self, cid: str) -> list[dict]:
        return [c for c in self.categories if c.get("parent") == cid]

    def category_total_tools(self, cid: str) -> int:
        total = len(self.tools_by_cat.get(cid, []))
        for child in self.child_categories(cid):
            total += self.category_total_tools(child["id"])
        return total


def _note_files(folder: Path, exclude: tuple[str, ...] = ()) -> list[Path]:
    if not folder.is_dir():
        return []
    skip = {name.casefold() for name in exclude}
    out = []
    for path in sorted(folder.iterdir(), key=lambda p: p.name.casefold()):
        if not path.is_file() or path.suffix.lower() != ".md":
            continue
        if path.name.startswith("_") or path.name.casefold() in skip:
            continue
        out.append(path)
    return out


def _rel(vault: Path, path: Path) -> str:
    try:
        return path.relative_to(vault).as_posix()
    except ValueError:
        return path.as_posix()


def load_model(vault: Path) -> Model:
    errors: list[str] = []
    warnings: list[str] = []
    taxonomy: dict | None = None
    try:
        taxonomy = load_taxonomy(vault)
    except JourneyError as exc:
        errors.append(f"ERROR [{TAXONOMY_FILE}] {exc}")
    model = Model(vault=vault, taxonomy=taxonomy, errors=errors, warnings=warnings)
    cats = taxonomy["categories"] if taxonomy else []
    model.categories = cats
    model.cat_by_id = {c["id"]: c for c in cats}
    note_paths = category_note_paths(vault, cats)
    model.cat_links = {
        c["id"]: (note_paths[c["id"]].stem if c["id"] in note_paths else sanitize_filename(c["name"]))
        for c in cats
    }
    model.tools_by_cat = {c["id"]: [] for c in cats}
    tool_types = taxonomy["tool_types"] if taxonomy else []
    statuses = taxonomy["statuses"] if taxonomy else []

    # --- sources first (tools reference them) ---
    for path in _note_files(vault / SOURCES_DIR, exclude=("Sources.md",)):
        rel = _rel(vault, path)
        try:
            fm, _body = read_note(path)
        except (OSError, FrontmatterError) as exc:
            errors.append(f"ERROR [{rel}] malformed frontmatter: {exc}")
            continue
        title = as_str(fm.get("title")) or path.stem
        src = SourceNote(
            stem=path.stem,
            rel=rel,
            title=title,
            platform=as_str(fm.get("platform")),
            url=as_str(fm.get("url")),
            captured=as_str(fm.get("captured")),
            frontmatter=fm,
        )
        model.sources.append(src)
        model.sources_by_key[path.stem.casefold()] = src

    # --- tools ---
    for path in _note_files(vault / TOOLS_DIR):
        rel = _rel(vault, path)
        try:
            fm, _body = read_note(path)
        except (OSError, FrontmatterError) as exc:
            errors.append(f"ERROR [{rel}] malformed frontmatter: {exc}")
            continue
        name = as_str(fm.get("name"))
        if not name:
            errors.append(f"ERROR [{rel}] missing 'name' in frontmatter")
            name = path.stem
        raw_cid = as_str(fm.get("category_id"))
        raw_cname = as_str(fm.get("category"))
        cat: dict | None = None
        if taxonomy:
            if raw_cid:
                cat = resolve_category(taxonomy, raw_cid)
            if cat is None and raw_cname:
                cat = resolve_category(taxonomy, raw_cname)
        if cat is not None:
            cid, cname = cat["id"], cat["name"]
        else:
            cid = UNSORTED_ID
            cname = model.cat_by_id.get(UNSORTED_ID, {}).get("name", UNSORTED_NAME)
            if taxonomy:
                shown = raw_cid or raw_cname or "(none)"
                errors.append(f"ERROR [{rel}] unknown category '{shown}' (using '{UNSORTED_ID}' for generated output)")
        tool_type = as_str(fm.get("tool_type")).lower() or "other"
        if taxonomy and tool_type not in tool_types:
            errors.append(f"ERROR [{rel}] invalid tool_type '{tool_type}' (allowed: {', '.join(tool_types)})")
        status = as_str(fm.get("status")).lower() or "inbox"
        if taxonomy and status not in statuses:
            errors.append(f"ERROR [{rel}] invalid status '{status}' (allowed: {', '.join(statuses)})")
        tags: list[str] = ["tool", f"category/{cid}"]
        for tag in as_list(fm.get("tags")):
            if tag.startswith("category/") or tag in tags:
                continue
            tags.append(tag)
        tool = Tool(
            stem=path.stem,
            rel=rel,
            name=name,
            category_id=cid,
            category_name=cname,
            tool_type=tool_type,
            url=as_str(fm.get("url")),
            repo=as_str(fm.get("repo")),
            status=status,
            description=as_str(fm.get("description")),
            tags=tags,
            source_urls=as_list(fm.get("source_urls")),
            source_notes=as_list(fm.get("source_notes")),
            added=as_str(fm.get("added")),
            frontmatter=fm,
        )
        model.tools.append(tool)
        if cid in model.tools_by_cat:
            model.tools_by_cat[cid].append(tool)
    for cid in model.tools_by_cat:
        model.tools_by_cat[cid].sort(key=lambda t: t.name.casefold())
    return model


# ---------------------------------------------------------------------------
# Rendering generated blocks
# ---------------------------------------------------------------------------

def render_category_block(model: Model, cid: str) -> str:
    children = model.child_categories(cid)
    tools = model.tools_by_cat.get(cid, [])
    sections: list[str] = []
    if children:
        sub_lines = ["### Subcategories", ""]
        for child in children:
            link = model.cat_links.get(child["id"], sanitize_filename(child["name"]))
            count = model.category_total_tools(child["id"])
            desc = one_line(child.get("description") or "")
            suffix = f" — {desc}" if desc else ""
            sub_lines.append(f"- [[{link}]] ({count}){suffix}")
        sections.append("\n".join(sub_lines))
    if tools:
        tool_lines = []
        if children:
            tool_lines += ["### Direct tools", ""]
        for tool in tools:
            desc = one_line(tool.description) or "No description yet."
            tool_lines.append(f"- [[{tool.name}]] — {desc}")
        sections.append("\n".join(tool_lines))
    if not sections:
        return "_No tools yet._"
    return "\n\n".join(sections)


def render_home_stats(model: Model, stamp: str) -> str:
    n_tools, n_sources = len(model.tools), len(model.sources)
    return (
        f"**{len(model.categories)}** categories · **{n_tools}** {'tool' if n_tools == 1 else 'tools'}"
        f" · **{n_sources}** {'source' if n_sources == 1 else 'sources'}\n"
        f"_Last rebuilt: {stamp}_"
    )


def render_home_categories(model: Model) -> str:
    lines = ["| Category | Tools |", "| --- | ---: |"]
    for cat in model.categories:
        link = model.cat_links.get(cat["id"], sanitize_filename(cat["name"]))
        if cat.get("parent"):
            count = model.category_total_tools(cat["id"])
            lines.append(f"| ↳ [[{link}]] | {count} |")
        else:
            count = model.category_total_tools(cat["id"])
            lines.append(f"| [[{link}]] | {count} |")
    return "\n".join(lines)


def render_home_recent(model: Model) -> str:
    tools = sorted(model.tools, key=lambda t: t.name.casefold())
    tools.sort(key=lambda t: t.added or "", reverse=True)
    lines = []
    for tool in tools[:RECENT_LIMIT]:
        suffix = f" · added {tool.added}" if tool.added else ""
        lines.append(f"- [[{tool.name}]] — {tool.category_name}{suffix}")
    return "\n".join(lines) if lines else "_No tools yet — send your first links._"


def _tools_linked_to(model: Model, source: SourceNote) -> list[Tool]:
    linked = [t for t in model.tools if any(model.source_for_link(link) is source for link in t.source_notes)]
    linked.sort(key=lambda t: t.name.casefold())
    return linked


def render_sources_index(model: Model) -> str:
    if not model.sources:
        return "_No sources yet._"
    ordered = sorted(model.sources, key=lambda s: s.stem.casefold())
    ordered.sort(key=lambda s: s.captured or "", reverse=True)
    lines = ["| Source | Platform | Tools |", "| --- | --- | ---: |"]
    for src in ordered:
        link = f"[[{src.stem}]]"
        if src.title and src.title != src.stem:
            link = f"[[{src.stem}\\|{src.title}]]"
        lines.append(f"| {link} | {src.platform or 'Web'} | {len(_tools_linked_to(model, src))} |")
    return "\n".join(lines)


def render_linked_tools(model: Model, source: SourceNote) -> str:
    linked = _tools_linked_to(model, source)
    if not linked:
        return "_No tools linked yet._"
    lines = []
    for tool in linked:
        desc = one_line(tool.description) or "No description yet."
        lines.append(f"- [[{tool.name}]] — {desc}")
    return "\n".join(lines)


def mermaid_label(text: object, max_len: int = 48) -> str:
    s = one_line(str(text)).replace('"', "#quot;")
    s = re.sub(r"[\x00-\x1f\x7f]", " ", s)
    if len(s) > max_len:
        s = s[: max_len - 1].rstrip() + "…"
    return s or "Untitled"


def ordered_tools(model: Model) -> list[Tool]:
    """Tools in taxonomy category order, then name; leftovers after."""
    placed: list[Tool] = []
    seen: set[str] = set()
    for cat in model.categories:
        for tool in model.tools_by_cat.get(cat["id"], []):
            placed.append(tool)
            seen.add(tool.rel)
    rest = sorted((t for t in model.tools if t.rel not in seen), key=lambda t: (t.category_id, t.name.casefold()))
    return placed + rest


def render_mindmap(model: Model) -> str:
    tools = ordered_tools(model)
    index_by_rel = {t.rel: idx for idx, t in enumerate(tools)}
    lines = ["```mermaid", "flowchart LR", '  HOME["AI Journey"]']
    cat_idx_by_id = {cat["id"]: i for i, cat in enumerate(model.categories)}
    for i, cat in enumerate(model.categories):
        label = mermaid_label(f"{cat['name']} ({model.category_total_tools(cat['id'])})")
        lines.append(f'  CAT_{i}["{label}"]')
    for j, tool in enumerate(tools):
        lines.append(f'  TOOL_{j}["{mermaid_label(tool.name)}"]')
    for i, cat in enumerate(model.categories):
        parent_id = cat.get("parent") or ""
        if parent_id and parent_id in cat_idx_by_id:
            lines.append(f"  CAT_{cat_idx_by_id[parent_id]} --> CAT_{i}")
        else:
            lines.append(f"  HOME --> CAT_{i}")
        for tool in model.tools_by_cat.get(cat["id"], []):
            lines.append(f"  CAT_{i} --> TOOL_{index_by_rel[tool.rel]}")
    lines.append("  classDef home fill:#F5B84B,stroke:#F5B84B,color:#081018,stroke-width:2px;")
    lines.append("  class HOME home;")
    for i, cat in enumerate(model.categories):
        color = safe_color(cat["color"])
        lines.append(f"  classDef cat_{i} fill:{color},stroke:{color},color:#081018,stroke-width:2px;")
        lines.append(f"  classDef tool_{i} fill:#1e2430,stroke:{color},color:#E8ECF4,stroke-width:1px;")
        lines.append(f"  class CAT_{i} cat_{i};")
    for j, tool in enumerate(tools):
        cat_index = next((i for i, c in enumerate(model.categories) if c["id"] == tool.category_id), None)
        if cat_index is None:
            continue
        lines.append(f"  class TOOL_{j} tool_{cat_index};")
    lines.append("```")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Graph data
# ---------------------------------------------------------------------------

def build_graph_data(model: Model, generated: str) -> dict:
    tools = ordered_tools(model)
    used: set[str] = set()
    entries = []
    for tool in tools:
        base = slugify(tool.name) or slugify(tool.stem) or "tool"
        candidate, n = base, 2
        while candidate in used:
            candidate = f"{base}-{n}"
            n += 1
        used.add(candidate)
        sources_out: list[dict] = []
        seen_urls: set[str] = set()
        seen_titles: set[str] = set()
        for link in tool.source_notes:
            src = model.source_for_link(link)
            if src is not None:
                title, url = src.title, src.url
            else:
                title, url = wikilink_target(link) or str(link).strip(), ""
            if url:
                if url in seen_urls:
                    continue
                seen_urls.add(url)
            else:
                if title in seen_titles:
                    continue
            seen_titles.add(title)
            sources_out.append({"title": title, "url": url})
        for url in tool.source_urls:
            if url in seen_urls:
                continue
            seen_urls.add(url)
            sources_out.append({"title": "Source", "url": url})
        entries.append({
            "id": candidate,
            "name": tool.name,
            "categoryId": tool.category_id,
            "type": tool.tool_type,
            "url": tool.url,
            "repo": tool.repo,
            "description": tool.description,
            "tags": list(tool.tags),
            "sources": sources_out,
            "note": tool.rel,
        })
    categories = [
        {
            "id": cat["id"],
            "name": cat["name"],
            **({"parent": cat["parent"]} if cat.get("parent") else {}),
            "color": safe_color(cat["color"]),
            "description": cat["description"],
            "count": len(model.tools_by_cat.get(cat["id"], [])),
        }
        for cat in model.categories
    ]
    return {
        "title": "AI Journey — Mind Graph",
        "subtitle": "Productivity tools, repos, and AI resources saved from reels",
        "generated": generated,
        "stats": {"tools": len(model.tools), "categories": len(model.categories), "sources": len(model.sources)},
        "categories": categories,
        "tools": entries,
    }


def json_for_script(data: object) -> str:
    """Serialize JSON for safe inline embedding inside a <script> element."""
    text = json.dumps(data, ensure_ascii=False, indent=2)
    text = text.replace("<", "\\u003c").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
    return text


_TOKEN_NULL_RE = re.compile(re.escape(GRAPH_TOKEN) + r"[ \t]*null\b")


def inject_graph_data(template: str, json_text: str) -> str | None:
    """Insert JSON at the template token; None if the token is absent.

    Handles both `const DATA = /*__GRAPH_DATA__*/;` and the documented stub
    `const DATA = /*__GRAPH_DATA__*/ null;` (the placeholder `null` is dropped).
    """
    if GRAPH_TOKEN not in template:
        return None
    if _TOKEN_NULL_RE.search(template):
        return _TOKEN_NULL_RE.sub(lambda _m: json_text, template, count=1)
    return template.replace(GRAPH_TOKEN, json_text, 1)


def obsidian_color_groups(categories: list[dict]) -> list[dict]:
    """Graph View color groups: Home first, then one group per category tag.

    Tool notes and category hubs both carry `category/<id>` tags, so each
    category's hub and tools share its taxonomy color.
    """
    def color(hex_value: str) -> dict:
        h = safe_color(hex_value).lstrip("#")
        if len(h) == 3:
            h = "".join(ch * 2 for ch in h)
        return {"a": 1, "rgb": int(h, 16)}

    groups = [{"query": 'path:"Home"', "color": color(HOME_COLOR)}]
    for cat in categories:
        groups.append({"query": f"tag:#category/{cat['id']}", "color": color(cat["color"])})
    return groups


def sync_obsidian_graph(vault: Path, categories: list[dict], updated: list[str], warnings: list[str]) -> None:
    """Set colorGroups in .obsidian/graph.json; every other Graph View setting is kept."""
    path = vault / OBSIDIAN_GRAPH
    if not path.is_file() or not categories:
        return
    try:
        settings = json.loads(read_text(path))
    except (OSError, ValueError) as exc:
        warnings.append(f"WARN [{OBSIDIAN_GRAPH}] cannot read: {exc}; graph colors not updated")
        return
    if not isinstance(settings, dict):
        warnings.append(f"WARN [{OBSIDIAN_GRAPH}] not a JSON object; graph colors not updated")
        return
    groups = obsidian_color_groups(categories)
    if settings.get("colorGroups") == groups:
        return
    settings["colorGroups"] = groups
    write_text(path, json.dumps(settings, indent=2) + "\n")
    updated.append(OBSIDIAN_GRAPH)


# ---------------------------------------------------------------------------
# Rebuild
# ---------------------------------------------------------------------------

def _apply_block(path: Path, markers: tuple[str, str], content: str, rel: str, updated: list[str], warnings: list[str]) -> None:
    start, end = markers
    if not path.is_file():
        warnings.append(f"WARN [{rel}] file missing; skipped")
        return
    try:
        text = read_text(path)
    except OSError as exc:
        warnings.append(f"WARN [{rel}] cannot read: {exc}")
        return
    new_text = replace_marker_block(text, start, end, content)
    if new_text is None:
        warnings.append(f"WARN [{rel}] missing markers {start} ... {end}; skipped")
        return
    if new_text != text:
        write_text(path, new_text)
        updated.append(rel)


def rebuild_vault(vault: Path, generated: str | None = None) -> dict:
    model = load_model(vault)
    warnings: list[str] = list(model.warnings)
    updated: list[str] = []
    stamp = now_stamp()
    generated = generated or _dt.datetime.now().isoformat(timespec="seconds")

    # Category MOCs
    note_paths = category_note_paths(vault, model.categories)
    for cat in model.categories:
        path = note_paths.get(cat["id"])
        if path is None:
            warnings.append(
                f"WARN [{CATEGORIES_DIR}] no note with category_id '{cat['id']}' for '{cat['name']}'; skipped"
            )
            continue
        _apply_block(path, M_TOOLS, render_category_block(model, cat["id"]), _rel(vault, path), updated, warnings)

    # Home
    home_rel = HOME_MD
    home_path = vault / HOME_MD
    if not home_path.is_file():
        warnings.append(f"WARN [{home_rel}] file missing; skipped")
    else:
        text = read_text(home_path)
        new_text = text
        for markers, content in (
            (M_STATS, render_home_stats(model, stamp)),
            (M_CATEGORIES, render_home_categories(model)),
            (M_RECENT, render_home_recent(model)),
        ):
            replaced = replace_marker_block(new_text, markers[0], markers[1], content)
            if replaced is None:
                warnings.append(f"WARN [{home_rel}] missing markers {markers[0]} ... {markers[1]}; skipped")
            else:
                new_text = replaced
        if new_text != text:
            write_text(home_path, new_text)
            updated.append(home_rel)

    # Sources index
    _apply_block(vault / SOURCES_INDEX, M_SOURCES, render_sources_index(model), SOURCES_INDEX, updated, warnings)

    # Source notes: linked-tools backlinks (only when markers exist)
    for src in model.sources:
        path = vault / src.rel
        try:
            text = read_text(path)
        except OSError:
            continue
        new_text = replace_marker_block(text, M_LINKED[0], M_LINKED[1], render_linked_tools(model, src))
        if new_text is not None and new_text != text:
            write_text(path, new_text)
            updated.append(src.rel)

    sync_obsidian_graph(vault, model.categories, updated, warnings)

    # Mind Map.md
    _apply_block(vault / MINDMAP_MD, M_MINDMAP, render_mindmap(model), MINDMAP_MD, updated, warnings)

    # Graph data
    data = build_graph_data(model, generated)
    data_text = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    data_path = vault / GRAPH_DATA_FILE
    data_path.parent.mkdir(parents=True, exist_ok=True)
    if not data_path.is_file() or read_text(data_path) != data_text:
        write_text(data_path, data_text)
    updated.append(GRAPH_DATA_FILE)

    # Mind Map.html
    template_path = vault / TEMPLATE_FILE
    if not template_path.is_file():
        warnings.append(f"WARN [{TEMPLATE_FILE}] template missing; skipped writing {MINDMAP_HTML}")
    else:
        template = read_text(template_path)
        html = inject_graph_data(template, json_for_script(data))
        if html is None:
            warnings.append(f"WARN [{TEMPLATE_FILE}] token {GRAPH_TOKEN} not found; skipped writing {MINDMAP_HTML}")
        else:
            html_path = vault / MINDMAP_HTML
            if not html_path.is_file() or read_text(html_path) != html:
                write_text(html_path, html)
            updated.append(MINDMAP_HTML)

    return {
        "model": model,
        "data": data,
        "updated": updated,
        "warnings": warnings,
        "errors": list(model.errors),
    }


def print_rebuild_summary(result: dict, stream=None) -> None:
    stream = stream or sys.stdout
    model: Model = result["model"]
    data = result["data"]
    print(f"Vault: {model.vault}", file=stream)
    print(
        f"Tools: {data['stats']['tools']} · Sources: {data['stats']['sources']} · Categories: {data['stats']['categories']}",
        file=stream,
    )
    print("Tools by category:", file=stream)
    for cat in data["categories"]:
        print(f"  {cat['name']} ({cat['count']})", file=stream)
    print(f"Files updated: {len(result['updated'])}", file=stream)
    for line in result["errors"]:
        print(line, file=stream)
    for line in result["warnings"]:
        print(line, file=stream)
    print(f"Warnings: {len(result['warnings'])}", file=stream)


# ---------------------------------------------------------------------------
# Validate
# ---------------------------------------------------------------------------

def _check_markers(path: Path, rel: str, markers: list[tuple[str, str]], errors: list[str]) -> None:
    try:
        text = read_text(path)
    except OSError as exc:
        errors.append(f"ERROR [{rel}] cannot read: {exc}")
        return
    for start, end in markers:
        i = text.find(start)
        if i < 0 or text.find(end, i + len(start)) < 0:
            errors.append(f"ERROR [{rel}] missing generated markers {start} ... {end}")


def validate_vault(vault: Path) -> tuple[list[str], list[str], Model]:
    errors: list[str] = []
    warnings: list[str] = []
    if not (vault / SYSTEM_DIR).is_dir():
        errors.append(f"ERROR [{SYSTEM_DIR}] missing _System directory")
    elif not (vault / TAXONOMY_FILE).is_file():
        errors.append(f"ERROR [{TAXONOMY_FILE}] taxonomy.json missing")
    model = load_model(vault)
    errors.extend(model.errors)
    warnings.extend(model.warnings)

    if model.taxonomy is not None:
        note_paths = category_note_paths(vault, model.categories)
        for cat in model.categories:
            path = note_paths.get(cat["id"])
            if path is None:
                errors.append(
                    f"ERROR [{CATEGORIES_DIR}] missing category note for '{cat['name']}' (category_id '{cat['id']}')"
                )
            else:
                _check_markers(path, _rel(vault, path), [M_TOOLS], errors)
    for rel, markers in (
        (HOME_MD, [M_STATS, M_CATEGORIES, M_RECENT]),
        (MINDMAP_MD, [M_MINDMAP]),
        (SOURCES_INDEX, [M_SOURCES]),
    ):
        path = vault / rel
        if not path.is_file():
            errors.append(f"ERROR [{rel}] file missing")
        else:
            _check_markers(path, rel, markers, errors)

    url_first: dict[str, str] = {}
    for tool in model.tools:
        rel = tool.rel
        if not tool.url:
            warnings.append(f"WARN [{rel}] missing URL")
        elif tool.url in url_first:
            errors.append(f"ERROR [{rel}] duplicate URL '{tool.url}' (also used by {url_first[tool.url]})")
        else:
            url_first[tool.url] = rel
        if not tool.description:
            warnings.append(f"WARN [{rel}] empty description")
        if not tool.source_urls and not tool.source_notes:
            warnings.append(f"WARN [{rel}] no source_urls or source_notes")
        for link in tool.source_notes:
            if model.source_for_link(link) is None:
                warnings.append(f"WARN [{rel}] broken source link {link} (no matching note in {SOURCES_DIR})")

    errors.sort()
    warnings.sort()
    return errors, warnings, model


def cmd_validate(vault: Path) -> int:
    _require_vault(vault)
    errors, warnings, model = validate_vault(vault)
    for line in errors:
        print(line)
    for line in warnings:
        print(line)
    n_tools, n_sources = len(model.tools), len(model.sources)
    if errors:
        print(f"Validation failed: {len(errors)} errors, {len(warnings)} warnings ({n_tools} tools, {n_sources} sources).")
        return 1
    print(f"Validation passed: {n_tools} tools, {n_sources} sources, {len(warnings)} warnings.")
    return 0


# ---------------------------------------------------------------------------
# Add
# ---------------------------------------------------------------------------

def _strip_blank_edges(text: str) -> str:
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and not lines[-1].strip():
        lines.pop()
    return "\n".join(lines) + "\n" if lines else ""


def facts_placeholder(name: str) -> str:
    return f'{FACTS_PLACEHOLDER} Run `python scripts/journey.py fetch --name "{name}"`._'


def default_tool_body(
    name: str,
    description: str,
    url: str,
    category_link_target: str,
    repo_slug: str = "",
    source_links: list[str] | None = None,
) -> str:
    """Default tool body; category_link_target is the category note stem (wikilink target).

    The section layout matches the filled-in notes (What it does / Best for /
    Quick start / Things to know / Links); empty `- ` bullets are what `todo` reports.
    """
    summary = description or "Add a one-sentence summary here."
    lines = [
        f"# {name}",
        "",
        f"> [!summary] {summary}",
        "",
        "## What it does",
        "",
        "- ",
        "",
        "## Best for",
        "",
        "- ",
        "",
        "## Quick start",
        "",
        "- ",
        "",
        "## Things to know",
        "",
        "- ",
        "",
    ]
    if repo_slug:
        lines += ["## Repo facts", "", M_FACTS[0], facts_placeholder(name), M_FACTS[1], ""]
    lines += ["## Links", "", f"- Main link: {url or 'TBD'}"]
    if repo_slug and github_slug("", url) != repo_slug:
        lines.append(f"- GitHub: https://github.com/{repo_slug}")
    lines += ["", "## Related", "", f"- Category: [[{category_link_target}]]"]
    for link in source_links or []:
        lines.append(f"- Source: {link}")
    lines.append("")
    return "\n".join(lines)


def default_source_body(title: str, platform: str, url: str) -> str:
    return "\n".join([
        f"# {title}",
        "",
        "> [!info] Source",
        f"> Saved from {platform}: {url}",
        "",
        "## Why I saved it",
        "- ",
        "",
        "## Tools mentioned",
        "",
        M_LINKED[0],
        "_No tools linked yet._",
        M_LINKED[1],
        "",
        "## Notes",
        "- ",
        "",
        "## Related",
        "- [[Sources]]",
        "- [[Home]]",
        "",
    ])


def _existing_sources(vault: Path) -> list[tuple[str, str]]:
    out: list[tuple[str, str]] = []
    for path in _note_files(vault / SOURCES_DIR, exclude=("Sources.md",)):
        try:
            fm, _body = read_note(path)
        except (OSError, FrontmatterError):
            continue
        out.append((path.stem, as_str(fm.get("url"))))
    return out


def _clean_source_urls(raw_urls: list[str]) -> list[str]:
    urls: list[str] = []
    for raw in raw_urls:
        u = raw.strip()
        if u and u not in urls:
            urls.append(u)
    for u in urls:
        if not re.match(r"^https?://", u, re.IGNORECASE):
            print(f"WARN: source URL does not look like http(s): {u}", file=sys.stderr)
    return urls


def plan_source_notes(vault: Path, urls: list[str], source_name: str) -> tuple[list[tuple[str, str, str]], list[str]]:
    """Return (new source notes as (rel, stem, content), wikilinks for every URL).

    An existing source note with the same URL is reused instead of duplicated.
    """
    existing = _existing_sources(vault)
    used_stems = {stem.casefold() for stem, _url in existing}
    new_sources: list[tuple[str, str, str]] = []
    new_by_url: dict[str, str] = {}
    source_links: list[str] = []
    today = today_iso()
    for idx, src_url in enumerate(urls):
        match = next((stem for stem, u in existing if u and u == src_url), None)
        if match is None:
            match = new_by_url.get(src_url)
        if match is not None:
            if f"[[{match}]]" not in source_links:
                source_links.append(f"[[{match}]]")
            continue
        if idx == 0 and source_name:
            title = source_name
        else:
            title = f"Reel - {hashlib.sha1(src_url.encode('utf-8')).hexdigest()[:8]}"
        base = sanitize_filename(title)
        if base.casefold() == "sources":
            base = "Source"
        stem, n = base, 2
        while stem.casefold() in used_stems:
            stem = f"{base}-{n}"
            n += 1
        used_stems.add(stem.casefold())
        platform = guess_platform(src_url)
        s_fields = {
            "type": "source",
            "title": title,
            "platform": platform,
            "url": src_url,
            "creator": "",
            "captured": today,
            "tags": ["source", f"source/{platform.lower()}"],
        }
        s_content = dump_frontmatter(s_fields) + "\n" + default_source_body(title, platform, src_url)
        new_sources.append((f"{SOURCES_DIR}/{stem}.md", stem, s_content))
        new_by_url[src_url] = stem
        source_links.append(f"[[{stem}]]")
    return new_sources, source_links


def _read_body_file(path_text: str) -> str | None:
    body_path = Path(path_text)
    if not body_path.is_file():
        print(f"Error: body file not found: {path_text}", file=sys.stderr)
        return None
    try:
        return _strip_blank_edges(body_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError) as exc:
        print(f"Error: cannot read body file '{path_text}': {exc}", file=sys.stderr)
        return None


def cmd_add(vault: Path, opts: argparse.Namespace) -> int:
    _require_vault(vault)
    taxonomy = load_taxonomy(vault)

    name = (opts.name or "").strip()
    if not name:
        print("Error: --name must not be empty.", file=sys.stderr)
        return 1
    cat = resolve_category(taxonomy, opts.category)
    if cat is None:
        valid = ", ".join(f"{c['name']} ({c['id']})" for c in taxonomy["categories"])
        print(f"Error: unknown category '{opts.category}'. Valid categories: {valid}", file=sys.stderr)
        return 1
    tool_type = (opts.tool_type or "other").strip().lower()
    if tool_type not in taxonomy["tool_types"]:
        print(f"Error: invalid --tool-type '{opts.tool_type}'. Allowed: {', '.join(taxonomy['tool_types'])}", file=sys.stderr)
        return 1
    status = (opts.status or "inbox").strip().lower()
    if status not in taxonomy["statuses"]:
        print(f"Error: invalid --status '{opts.status}'. Allowed: {', '.join(taxonomy['statuses'])}", file=sys.stderr)
        return 1
    added = (opts.added or today_iso()).strip()
    try:
        _dt.date.fromisoformat(added)
    except ValueError:
        print(f"Error: invalid --added date '{opts.added}' (expected YYYY-MM-DD).", file=sys.stderr)
        return 1

    url = (opts.url or "").strip()
    repo = (opts.repo or "").strip()
    description = (opts.description or "").strip()

    tool_stem = sanitize_filename(name)
    tool_rel = f"{TOOLS_DIR}/{tool_stem}.md"
    tool_path = vault / tool_rel
    if tool_path.exists():
        print(f"Error: tool note already exists: {tool_rel} (duplicate name '{name}')", file=sys.stderr)
        return 1

    urls = _clean_source_urls(opts.source_url or [])
    new_sources, source_links = plan_source_notes(vault, urls, (opts.source_name or "").strip())

    if opts.body_file:
        body = _read_body_file(opts.body_file)
        if body is None:
            return 1
    else:
        body = default_tool_body(
            name, description, url, category_link(vault, taxonomy["categories"], cat),
            repo_slug=github_slug(repo, url), source_links=source_links,
        )

    # --- tool note ---
    tags: list[str] = ["tool", f"category/{cat['id']}"]
    for raw_tag in (opts.tags or "").split(","):
        tag = raw_tag.strip()
        if not tag or tag.startswith("category/") or tag in tags:
            continue
        tags.append(tag)
    fields = {
        "type": "tool",
        "name": name,
        "category": cat["name"],
        "category_id": cat["id"],
        "tool_type": tool_type,
        "url": url,
        "repo": repo,
        "status": status,
        "description": description,
        "tags": tags,
        "source_urls": urls,
        "source_notes": source_links,
        "added": added,
    }
    tool_content = dump_frontmatter(fields) + "\n" + body

    if opts.dry_run:
        print("Dry run: nothing written.")
        print()
        print(f"Planned tool note: {tool_rel}")
        print(tool_content, end="" if tool_content.endswith("\n") else "\n")
        for s_rel, _stem, s_content in new_sources:
            print(f"Planned source note: {s_rel}")
            print(s_content, end="" if s_content.endswith("\n") else "\n")
        for existing_stem in [wikilink_target(link) for link in source_links]:
            if existing_stem not in {stem for _rel, stem, _c in new_sources}:
                print(f"Existing source note reused: {SOURCES_DIR}/{existing_stem}.md")
        return 0

    for s_rel, _stem, s_content in new_sources:
        write_text(vault / s_rel, s_content)
        print(f"Created {s_rel}")
    write_text(tool_path, tool_content)
    print(f"Created {tool_rel}")

    result = rebuild_vault(vault)
    print()
    print_rebuild_summary(result)
    return 0


# ---------------------------------------------------------------------------
# Update / fetch / todo
# ---------------------------------------------------------------------------

def find_tool_note(vault: Path, name: str) -> Path | None:
    """Tool note whose frontmatter name (or file stem) matches, case-insensitively."""
    needle = name.strip().casefold()
    by_stem = None
    for path in _note_files(vault / TOOLS_DIR):
        try:
            fm, _body = read_note(path)
        except (OSError, FrontmatterError):
            fm = {}
        if as_str(fm.get("name")).casefold() == needle:
            return path
        if path.stem.casefold() == needle and by_stem is None:
            by_stem = path
    return by_stem


def marker_content(text: str, markers: tuple[str, str]) -> str | None:
    start, end = markers
    i = text.find(start)
    if i < 0:
        return None
    j = text.find(end, i + len(start))
    if j < 0:
        return None
    return text[i + len(start): j].strip("\n")


def _merge(items: list[str], extra: list[str]) -> list[str]:
    out = list(items)
    for item in extra:
        if item and item not in out:
            out.append(item)
    return out


def cmd_update(vault: Path, opts: argparse.Namespace) -> int:
    _require_vault(vault)
    taxonomy = load_taxonomy(vault)
    path = find_tool_note(vault, opts.name or "")
    if path is None:
        print(f"Error: no tool note named '{opts.name}' in {TOOLS_DIR}.", file=sys.stderr)
        return 1
    rel = _rel(vault, path)
    try:
        fm, old_body = read_note(path)
    except FrontmatterError as exc:
        print(f"Error: cannot update {rel}: malformed frontmatter ({exc}).", file=sys.stderr)
        return 1

    if opts.status is not None:
        status = opts.status.strip().lower()
        if status not in taxonomy["statuses"]:
            print(f"Error: invalid --status '{opts.status}'. Allowed: {', '.join(taxonomy['statuses'])}", file=sys.stderr)
            return 1
        fm["status"] = status
    if opts.description is not None:
        fm["description"] = opts.description.strip()
    if opts.tags:
        extra = [t.strip() for t in opts.tags.split(",") if t.strip() and not t.strip().startswith("category/")]
        fm["tags"] = _merge(as_list(fm.get("tags")), extra)

    urls = _clean_source_urls(opts.source_url or [])
    new_sources, source_links = plan_source_notes(vault, urls, (opts.source_name or "").strip())
    if urls:
        fm["source_urls"] = _merge(as_list(fm.get("source_urls")), urls)
        fm["source_notes"] = _merge(as_list(fm.get("source_notes")), source_links)

    body = old_body
    if opts.body_file:
        new_body = _read_body_file(opts.body_file)
        if new_body is None:
            return 1
        old_facts = marker_content(old_body, M_FACTS)
        if old_facts and not old_facts.startswith(FACTS_PLACEHOLDER):
            carried = replace_marker_block(new_body, M_FACTS[0], M_FACTS[1], old_facts)
            if carried is not None:
                new_body = carried
        body = new_body
    if not body.startswith("\n"):
        body = "\n" + body

    content = dump_frontmatter(fm) + body
    if opts.dry_run:
        print("Dry run: nothing written.")
        print()
        print(f"Planned update: {rel}")
        print(content, end="" if content.endswith("\n") else "\n")
        for s_rel, _stem, s_content in new_sources:
            print(f"Planned source note: {s_rel}")
            print(s_content, end="" if s_content.endswith("\n") else "\n")
        return 0

    for s_rel, _stem, s_content in new_sources:
        write_text(vault / s_rel, s_content)
        print(f"Created {s_rel}")
    write_text(path, content)
    print(f"Updated {rel}")
    result = rebuild_vault(vault)
    print()
    print_rebuild_summary(result)
    return 0


def fetch_github_repo(slug: str, token: str = "", timeout: float = 20.0) -> dict:
    """GET /repos/{slug} from the GitHub API. Raises JourneyError on failure."""
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "ai-journey-vault"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(GITHUB_API + slug, headers=headers)
    try:
        with urllib.request.urlopen(request, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        hint = " (rate limited: set GITHUB_TOKEN or GH_TOKEN)" if exc.code in (403, 429) else ""
        raise JourneyError(f"GitHub API {exc.code} for {slug}{hint}") from exc
    except (urllib.error.URLError, TimeoutError, ValueError) as exc:
        raise JourneyError(f"GitHub API request failed for {slug}: {exc}") from exc


def render_repo_facts(slug: str, data: dict, fetched: str) -> str:
    license_info = data.get("license") or {}
    license_name = license_info.get("spdx_id") or ""
    if not license_name or license_name == "NOASSERTION":
        license_name = license_info.get("name") or "No license listed"
    head = [f"[{slug}](https://github.com/{slug})", data.get("language") or "Language not listed", license_name]
    lines = [f"- Repo: {' · '.join(head)}"]
    lines.append(
        f"- Stars: {int(data.get('stargazers_count') or 0):,}"
        f" · Forks: {int(data.get('forks_count') or 0):,}"
        f" · Open issues: {int(data.get('open_issues_count') or 0):,}"
    )
    if data.get("homepage"):
        lines.append(f"- Homepage: {data['homepage']}")
    if data.get("topics"):
        lines.append(f"- Topics: {', '.join(data['topics'])}")
    pushed = str(data.get("pushed_at") or "")[:10]
    activity = f"- Last push: {pushed or 'unknown'}"
    if data.get("archived"):
        activity += " · **Archived (read-only)**"
    lines.append(activity)
    lines.append(f"- _Fetched {fetched} from the GitHub API; re-run `fetch` to refresh._")
    return "\n".join(lines)


def _insert_facts_section(body: str, block: str) -> str:
    """Add a '## Repo facts' section before '## Links' (or '## Related'), else at the end."""
    section = f"## Repo facts\n\n{M_FACTS[0]}\n{block}\n{M_FACTS[1]}\n\n"
    for heading in ("## Links", "## Related"):
        match = re.search(rf"^{re.escape(heading)}\s*$", body, re.M)
        if match:
            return body[: match.start()] + section + body[match.start():]
    return body.rstrip("\n") + "\n\n" + section.rstrip("\n") + "\n"


def cmd_fetch(vault: Path, opts: argparse.Namespace) -> int:
    _require_vault(vault)
    if not opts.all and not opts.name:
        print("Error: pass --name NAME or --all.", file=sys.stderr)
        return 1
    model = load_model(vault)
    if opts.all:
        tools = list(model.tools)
    else:
        path = find_tool_note(vault, opts.name)
        tools = [t for t in model.tools if path is not None and t.rel == _rel(vault, path)]
        if not tools:
            print(f"Error: no tool note named '{opts.name}' in {TOOLS_DIR}.", file=sys.stderr)
            return 1
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or ""
    fetched = today_iso()
    failures = 0
    updated = 0
    for tool in sorted(tools, key=lambda t: t.name.casefold()):
        slug = github_slug(tool.repo, tool.url)
        if not slug:
            if not opts.all:
                print(f"Error: {tool.rel} has no GitHub repo (set `repo: owner/name` or a github.com url).", file=sys.stderr)
                return 1
            print(f"SKIP [{tool.rel}] not a GitHub repo")
            continue
        try:
            data = fetch_github_repo(slug, token)
        except JourneyError as exc:
            print(f"FAIL [{tool.rel}] {exc}")
            failures += 1
            continue
        path = vault / tool.rel
        text = read_text(path)
        block = render_repo_facts(slug, data, fetched)
        new_text = replace_marker_block(text, M_FACTS[0], M_FACTS[1], block)
        if new_text is None:
            fm, body = parse_frontmatter(text)
            new_text = dump_frontmatter(fm) + _insert_facts_section(body, block)
        if new_text != text:
            write_text(path, new_text)
            updated += 1
        print(f"OK   [{tool.rel}] {slug} · {int(data.get('stargazers_count') or 0):,} stars")
    print(f"Repo facts updated: {updated} · failed: {failures}")
    return 1 if failures else 0


_EMPTY_BULLET = re.compile(r"^[ \t]*[-*][ \t]*$", re.M)


def note_gaps(body: str) -> list[str]:
    gaps: list[str] = []
    empty = len(_EMPTY_BULLET.findall(body))
    if empty:
        gaps.append(f"{empty} empty template {'bullet' if empty == 1 else 'bullets'}")
    facts = marker_content(body, M_FACTS)
    if facts is not None and facts.startswith(FACTS_PLACEHOLDER):
        gaps.append("repo facts not fetched")
    if "Add a one-sentence summary here." in body:
        gaps.append("summary missing")
    return gaps


def cmd_todo(vault: Path) -> int:
    _require_vault(vault)
    model = load_model(vault)
    rows = []
    for tool in sorted(model.tools, key=lambda t: t.name.casefold()):
        try:
            _fm, body = read_note(vault / tool.rel)
        except (OSError, FrontmatterError):
            continue
        gaps = note_gaps(body)
        if gaps:
            rows.append([tool.name, tool.status, "; ".join(gaps)])
    if not rows:
        print(f"All {plural(len(model.tools), 'tool')} have filled-in notes.")
        return 0
    _print_table(["Name", "Status", "Missing"], rows)
    print(f"\n{plural(len(rows), 'tool')} still need details.")
    return 0


# ---------------------------------------------------------------------------
# List / categories
# ---------------------------------------------------------------------------

def _print_table(headers: list[str], rows: list[list[str]]) -> None:
    widths = [len(h) for h in headers]
    for row in rows:
        for i, cell in enumerate(row):
            widths[i] = max(widths[i], len(cell))
    def fmt(cells: list[str]) -> str:
        return " | ".join(str(c).ljust(widths[i]) for i, c in enumerate(cells)).rstrip()
    print(fmt(headers))
    print("-+-".join("-" * w for w in widths))
    for row in rows:
        print(fmt(row))


def cmd_list(vault: Path, category: str | None) -> int:
    _require_vault(vault)
    model = load_model(vault)
    tools = list(model.tools)
    label = "all categories"
    if category:
        if model.taxonomy is None:
            print(f"Error: {TAXONOMY_FILE} is not available.", file=sys.stderr)
            return 1
        cat = resolve_category(model.taxonomy, category)
        if cat is None:
            print(f"Error: unknown category '{category}'.", file=sys.stderr)
            return 1
        tools = [t for t in tools if t.category_id == cat["id"]]
        label = cat["name"]
    tools.sort(key=lambda t: t.name.casefold())
    if not tools:
        print(f"No tools found ({label}).")
        return 0
    rows = [[t.name, t.category_name, t.tool_type, t.status, t.url or "-"] for t in tools]
    _print_table(["Name", "Category", "Type", "Status", "URL"], rows)
    print(f"\n{plural(len(tools), 'tool')} ({label}).")
    return 0


def cmd_categories(vault: Path) -> int:
    _require_vault(vault)
    model = load_model(vault)
    if model.taxonomy is None:
        print(f"Error: {TAXONOMY_FILE} is missing or invalid.", file=sys.stderr)
        return 1
    rows = [
        [cat["id"], str(len(model.tools_by_cat.get(cat["id"], []))), cat["name"], cat["description"] or "-"]
        for cat in model.categories
    ]
    _print_table(["ID", "Tools", "Name", "Description"], rows)
    return 0


def cmd_rebuild(vault: Path) -> int:
    _require_vault(vault)
    result = rebuild_vault(vault)
    print_rebuild_summary(result)
    return 0


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def _require_vault(vault: Path) -> None:
    if not vault.is_dir():
        raise JourneyError(f"vault folder not found: {vault}")


def build_parser() -> argparse.ArgumentParser:
    epilog = (
        "Examples:\n"
        '  python scripts/journey.py add --name "Claude Code" --url "https://github.com/anthropics/claude-code" '
        '--category "AI Coding Agents" --tool-type repo --description "Agentic coding CLI." --source-url "https://www.facebook.com/reel/..."\n'
        '  python scripts/journey.py update --name "Claude Code" --body-file notes/claude-code.md --status reviewed\n'
        '  python scripts/journey.py fetch --name "Claude Code"      (or: fetch --all)\n'
        "  python scripts/journey.py todo\n"
        "  python scripts/journey.py rebuild\n"
        "  python scripts/journey.py validate\n"
        "  python scripts/journey.py list --category automation\n"
        "  python scripts/journey.py categories"
    )
    parser = argparse.ArgumentParser(
        prog="journey.py",
        description="Automation for the AI Journey Obsidian tool-mind-graph vault (add, update, fetch, todo, rebuild, validate, list, categories).",
        epilog=epilog,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    sub = parser.add_subparsers(dest="command", metavar="<command>", required=True)

    def add_vault(p: argparse.ArgumentParser) -> None:
        p.add_argument("--vault", default=str(DEFAULT_VAULT), metavar="PATH", help="vault folder (default: AI-Journey-Vault next to scripts/)")

    p_add = sub.add_parser("add", help="create a tool note (+ optional source notes) and rebuild derived content", description="Create a tool note and optional source notes, then rebuild generated blocks.")
    add_vault(p_add)
    p_add.add_argument("--name", required=True, help="tool display name (also used for the note filename)")
    p_add.add_argument("--url", default="", help="main tool URL")
    p_add.add_argument("--category", default=UNSORTED_NAME, help="category display name or id, case-insensitive (default: %(default)s)")
    p_add.add_argument("--tool-type", dest="tool_type", default="other", help="repo, site, app, skill, prompt, plugin, article, video, other (default: %(default)s)")
    p_add.add_argument("--status", default="inbox", help="inbox, reviewed, active, archived (default: %(default)s)")
    p_add.add_argument("--repo", default="", help="owner/repo, if any")
    p_add.add_argument("--description", default="", help="one-sentence description")
    p_add.add_argument("--tags", default="", help="extra tags, comma-separated")
    p_add.add_argument("--source-url", dest="source_url", action="append", default=[], metavar="URL", help="source URL where you found the tool (repeatable)")
    p_add.add_argument("--source-name", dest="source_name", default="", help="title for the first source note (default: Reel - <hash>)")
    p_add.add_argument("--added", default=None, metavar="YYYY-MM-DD", help="date added (default: today)")
    p_add.add_argument("--body-file", dest="body_file", default="", metavar="PATH", help="markdown body to use instead of the default template")
    p_add.add_argument("--dry-run", dest="dry_run", action="store_true", help="print planned files and frontmatter; write nothing")

    p_update = sub.add_parser("update", help="replace a tool note's body, edit fields, or attach sources; then rebuild", description="Update an existing tool note. Fetched repo facts are carried into a new body that keeps the repo-facts markers.")
    add_vault(p_update)
    p_update.add_argument("--name", required=True, help="tool name (frontmatter name or note filename)")
    p_update.add_argument("--body-file", dest="body_file", default="", metavar="PATH", help="markdown to use as the new note body")
    p_update.add_argument("--description", default=None, help="new one-sentence description")
    p_update.add_argument("--status", default=None, help="inbox, reviewed, active, archived")
    p_update.add_argument("--tags", default="", help="extra tags to add, comma-separated")
    p_update.add_argument("--source-url", dest="source_url", action="append", default=[], metavar="URL", help="source URL to attach (repeatable)")
    p_update.add_argument("--source-name", dest="source_name", default="", help="title for the first new source note")
    p_update.add_argument("--dry-run", dest="dry_run", action="store_true", help="print the planned note; write nothing")

    p_fetch = sub.add_parser("fetch", help="pull GitHub stars, language, license, topics into each note's repo-facts block", description="Fetch live GitHub metadata into the <!-- repo-facts --> block. Uses GITHUB_TOKEN or GH_TOKEN when set.")
    add_vault(p_fetch)
    p_fetch.add_argument("--name", default="", help="one tool to refresh")
    p_fetch.add_argument("--all", action="store_true", help="refresh every tool that has a GitHub repo")

    p_todo = sub.add_parser("todo", help="list tool notes whose details are still empty", description="Report tool notes with empty template bullets, a missing summary, or unfetched repo facts.")
    add_vault(p_todo)

    p_rebuild = sub.add_parser("rebuild", help="regenerate category MOCs, Home, Sources, Mind Map, graph data and Mind Map.html", description="Regenerate all derived blocks between markers, plus _System/graph-data.json and Mind Map.html.")
    add_vault(p_rebuild)

    p_validate = sub.add_parser("validate", help="check notes, markers and taxonomy; exit 1 on errors", description="Validate the vault. Errors exit 1; warnings exit 0.")
    add_vault(p_validate)

    p_list = sub.add_parser("list", help="list tools as a table", description="List tool notes as a plain table.")
    add_vault(p_list)
    p_list.add_argument("--category", default=None, help="only tools in this category (name or id)")

    p_categories = sub.add_parser("categories", help="list taxonomy categories with tool counts", description="List taxonomy categories with ids, counts and descriptions.")
    add_vault(p_categories)

    return parser


def _force_utf8_streams() -> None:
    """Emit UTF-8 even when stdout/stderr is redirected on Windows (pipes, files)."""
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError, OSError):
            pass


def main(argv: list[str] | None = None) -> int:
    _force_utf8_streams()
    parser = build_parser()
    args = parser.parse_args(argv)
    vault = Path(args.vault).expanduser()
    try:
        if args.command == "add":
            return cmd_add(vault, args)
        if args.command == "update":
            return cmd_update(vault, args)
        if args.command == "fetch":
            return cmd_fetch(vault, args)
        if args.command == "todo":
            return cmd_todo(vault)
        if args.command == "rebuild":
            return cmd_rebuild(vault)
        if args.command == "validate":
            return cmd_validate(vault)
        if args.command == "list":
            return cmd_list(vault, args.category)
        if args.command == "categories":
            return cmd_categories(vault)
    except JourneyError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    parser.print_help()
    return 1


if __name__ == "__main__":
    sys.exit(main())
