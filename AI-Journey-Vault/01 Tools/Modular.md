---
type: tool
name: "Modular"
category: "Developer Tools & CLIs"
category_id: "dev-tools"
tool_type: "repo"
url: "https://github.com/modular/modular"
repo: "modular/modular"
status: "reviewed"
description: "Open-source Modular Platform: the Mojo language and MAX framework for building, optimizing and serving AI models on GPUs."
tags:
  - "tool"
  - "category/dev-tools"
  - "mojo"
  - "max"
  - "ai-inference"
  - "gpu"
  - "compiler"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# Modular

> [!summary] Modular is the open-source home of the Modular Platform, which combines the Mojo programming language and the MAX framework for building, optimizing and serving AI models.

## What it does

- Hosts the open-source parts of the Modular Platform, a unified platform for AI development and deployment built around the MAX Framework and the Mojo language.
- Includes the Mojo compiler (open since August 2026) and the Mojo standard library (open since March 2024).
- Includes MAX components: GPU programming abstractions in Mojo, the MAX accelerator library of Mojo compute kernels, the graph compiler, runtime and driver.
- Ships the MAX AI framework for authoring models in Python, prebuilt model pipelines, and an inference server that exposes an OpenAI-compatible endpoint.
- Builds with Bazel through the bundled `./bazelw` wrapper, so you can run `mojo` or `max` straight from a checkout.

## Best for

- Learning or writing Mojo, a Python-style language aimed at high-performance and GPU code.
- Serving open models such as Qwen behind an OpenAI-compatible API on your own GPU.
- Writing custom GPU kernels or model graphs without dropping to CUDA.
- Contributing to the Mojo standard library or MAX kernels.

## Quick start

For normal use, follow the [MAX get started guide](https://max.modular.com/get-started) and the [Mojo quickstart](https://mojolang.org/docs/manual/quickstart/). To experiment from the repository itself:

```bash
# Run mojo on a file
./bazelw run //Mojo:mojo -- Mojo/examples/hello.mojo
```

```bash
# Generate text with a model through MAX (needs a compatible GPU)
./bazelw run //max/python/max/_entrypoints:pipelines -- generate \
  --model Qwen/Qwen3.5-0.8B --max-batch-size 1 --max-length 8000 \
  --prompt "The sky is blue because"
```

## Things to know

- Running models with `max` requires a [compatible GPU](https://max.modular.com/system-requirements/#gpu-compatibility).
- Licensing is split: Mojo is Apache 2.0 with LLVM Exceptions, while portions of MAX source and its binary distribution are under a separate MAX license.
- You are responsible for checking the licenses of third-party models and libraries you download, such as those from Hugging Face.
- Modular says it is still open-sourcing more of the platform over time, so not every component is in this repo yet.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [modular/modular](https://github.com/modular/modular) · Mojo · Other
- Stars: 30,315 · Forks: 3,304 · Open issues: 1,277
- Homepage: https://docs.modular.com/
- Topics: ai, language, machine-learning, max, modular, mojo, programming-language
- Last push: 2026-12-22
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/modular/modular
- Site: https://www.modular.com/
- MAX docs: https://max.modular.com/
- Mojo docs: https://mojolang.org/docs/

## Related

- Category: [[Developer Tools & CLIs]]
