---
type: tool
name: "MarkItDown"
category: "Research, Data & RAG"
category_id: "research-data"
tool_type: "repo"
url: "https://github.com/microsoft/markitdown"
repo: "microsoft/markitdown"
status: "reviewed"
description: "Microsoft's Python tool that converts PDFs, Office docs, images, audio and more into Markdown for LLM pipelines."
tags:
  - "tool"
  - "category/research-data"
  - "python"
  - "markdown"
  - "document-conversion"
  - "rag"
  - "mcp"
  - "microsoft"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# MarkItDown

> [!summary] Microsoft's lightweight Python tool that converts PDFs, Office files, images, audio, HTML and more into clean Markdown for LLMs and text-analysis pipelines.

## What it does

- Converts PDF, Word, PowerPoint, Excel, Outlook messages, HTML, CSV/JSON/XML, ZIP archives (by walking their contents), EPUB and YouTube URLs into Markdown.
- Keeps document structure: headings, lists, tables and links.
- Images get EXIF metadata and optional captions, and audio gets speech transcription. Both rely on web-hosted services.
- Use it as a CLI, a Python API (`MarkItDown().convert(...)`), a Docker image, or through the `markitdown-mcp` package for agents.
- Optional Azure Document Intelligence and Content Understanding back ends, plus a third-party plugin system (`--use-plugins`).

## Best for

- Feeding documents to LLMs or RAG pipelines in a token-efficient format.
- Bulk-converting a folder of Office files and PDFs into Markdown notes (for example, into this vault).
- Giving an AI agent document-reading ability via MCP.

## Quick start

Needs Python 3.10–3.14 (a virtual environment is recommended):

```bash
pip install 'markitdown[all]'
markitdown path-to-file.pdf -o document.md
```

Python:

```python
from markitdown import MarkItDown
md = MarkItDown()
result = md.convert("test.xlsx")
print(result.text_content)
```

Install only what you need with extras, for example `pip install 'markitdown[pdf, docx, pptx]'`.

## Things to know

- Output is optimized for machines, not high-fidelity human-readable conversion.
- It reads files and URLs with the current process's privileges. In untrusted environments, sanitize inputs and use the narrowest `convert_*` function.
- Plugins are off by default; find them by searching GitHub for `#markitdown-plugin`.
- MIT license (Microsoft).
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [microsoft/markitdown](https://github.com/microsoft/markitdown) · Python · MIT
- Stars: 204,175 · Forks: 15,691 · Open issues: 1,000
- Topics: autogen, autogen-extension, langchain, markdown, microsoft-office, openai, pdf
- Last push: 2026-12-14
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/microsoft/markitdown
- PyPI: https://pypi.org/project/markitdown/

## Related

- Category: [[Research, Data & RAG]]
- See also: [[Agent-Reach]] (reading web and social content for agents)
