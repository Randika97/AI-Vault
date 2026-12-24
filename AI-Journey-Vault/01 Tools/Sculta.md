---
type: tool
name: "Sculta"
category: "Rust AI & Agents"
category_id: "rust-ai-agents"
tool_type: "repo"
url: "https://github.com/wrong-nebula/sculta"
repo: "wrong-nebula/sculta"
status: "reviewed"
description: "Pure-Rust headless 3D modeling engine for AI agents with a pipe language, CSG, renderer, converter, CLI, WASM and MCP server."
tags:
  - "tool"
  - "category/rust-ai-agents"
  - "rust"
  - "3d-modeling"
  - "cad"
  - "mcp"
  - "wasm"
  - "ai-agents"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# Sculta

> [!summary] Sculta is a compact pure-Rust headless 3D modeling engine built for AI agents, offering a declarative pipe language, watertight CSG booleans, a zero-GPU renderer, a 20-format converter, a CLI, WASM build and a 4-tool MCP server.

## What it does
- Replaces headless Blender `bpy` scripting for agents with `Sculta-Pipe`, a short declarative language that chains primitives and operations (for example `box(4, 2, 0.4) | cut(cyl(0.5, 1))`) and uses semantic selectors like `top_rim` or `vertical` instead of vertex indices.
- Provides a double-precision watertight mesh kernel with strict-by-default manifold booleans, bevels, shells, subdivision, lofts, sweeps, threads, 3D text, 2D sketch primitives with extrusion, smooth SDF blends and mesh repair, all inside transactional snapshots that roll back on failure.
- Lets agents check their work with inline `assert` contracts, clearance and motion checks, cross sections, geometric feature extraction and `sculta lint`, then renders 4-view studio PNG previews and dimensioned SVG/PDF blueprints without a GPU.
- Converts between 20 formats including GLB/glTF, OBJ, STL, 3MF, USD/USDZ, FBX import, STEP, DXF and SVG, with unit and up-axis conversion.
- Exposes an MCP server with just four tools (`eval`, `inspect`, `tx`, `export`, about 1,265 tokens of schema), a CLI, an npm package `sculta-3d` running a 2.96 MB WASM build, an agent skill and a GBNF grammar for constrained decoding.
- The README's benchmarks report much faster cold starts, about 3.5 times fewer completion tokens and higher pass rates than headless Blender across 12 models.

## Best for
- Letting coding agents generate exact-dimension mechanical parts, enclosures or 3D-printable models from text.
- Running 3D generation in constrained places such as edge functions, serverless, agent VMs or offline sandboxes where Blender is too heavy.
- Converting or repairing meshes between CAD, game-engine, AR and 3D-printing formats from the command line.

## Quick start
Zero-install via npm (WASM):

```bash
npx -y sculta-3d eval --strict --out flange.glb --render flange.png --draw flange.svg <<'EOF'
flange = box(4, 2, 0.4)
  | cut(cyl(0.5, 1))
  | cut(cyl(0.25, 1), at=[(-1.4,-0.5,0), (-1.4,0.5,0), (1.4,-0.5,0), (1.4,0.5,0)])
EOF
```

Native binaries:

```bash
# Linux / macOS
curl -fsSL https://raw.githubusercontent.com/wrong-nebula/sculta/main/scripts/install.sh | sh
```

```powershell
# Windows x64
irm https://raw.githubusercontent.com/wrong-nebula/sculta/main/scripts/install.ps1 | iex
```

Add the MCP server to an MCP client:

```json
{
  "mcpServers": {
    "sculta": {
      "command": "npx",
      "args": ["-y", "-p", "sculta-3d", "sculta-mcp", "--root", "/path/to/project"]
    }
  }
}
```

Install the agent skill with `npx skills add wrong-nebula/sculta`, or build from source with `cargo build --release` (Rust 1.82+).

## Things to know
- Licensed GPL-3.0-or-later, which matters if you embed it in other software.
- Pull requests are disabled; contributions go through GitHub Issues only and maintainers implement changes.
- Strict mode rolls back approximate booleans with `SCULTA_BOOLEAN_APPROXIMATE` and exit code 3; use `--no-strict` to inspect such results.
- Only download from GitHub Releases or the `sculta-3d` npm package; the README warns that third-party sites such as `sculta.cc` are not affiliated.
- Benchmark numbers come from the project itself. Use `--root` on the MCP server to confine file access when agents handle untrusted content. Written mainly in Rust.
- Added from a direct link; no reel source was recorded.

## Repo facts
<!-- repo-facts:start -->
- Repo: [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta) · Rust · GPL-3.0
- Stars: 37,295 · Forks: 2,861 · Open issues: 216
- Topics: 3d, 3mf, ai-agents, cad, gltf, mcp, rust, step
- Last push: 2026-12-24
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links
- GitHub: https://github.com/wrong-nebula/sculta
- npm: https://www.npmjs.com/package/sculta-3d
- Docs: https://github.com/wrong-nebula/sculta/blob/main/docs/README.md

## Related
- Category: [[Rust AI & Agents]]
- See also: [[Diagram Design]] (another agent skill for generating visual artifacts)
- See also: [[Reclaim]] (another pure-Rust tool in Rust World)
