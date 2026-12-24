---
type: tool
name: "PegaInfer"
category: "Open Source & Self-Hosted"
category_id: "opensource-selfhost"
tool_type: "repo"
url: "https://github.com/pegainfer-project/pegainfer"
repo: "pegainfer-project/pegainfer"
status: "reviewed"
description: "Pure Rust and CUDA LLM inference server with an OpenAI-compatible API, no PyTorch, serving Qwen3 by default and more models via features."
tags:
  - "tool"
  - "category/opensource-selfhost"
  - "llm-inference"
  - "rust"
  - "cuda"
  - "openai-compatible"
  - "self-hosted"
source_urls: []
source_notes: []
added: "2026-12-23"
---

# PegaInfer

> [!summary] PegaInfer is an LLM inference server written in pure Rust and CUDA, with no PyTorch or Python runtime, that serves models such as Qwen3 through an OpenAI-compatible API.

## What it does

- It serves models over `/v1/completions` and `/v1/chat/completions` (both with streaming) on port 8000, so any OpenAI-compatible client can point at `http://localhost:8000/v1`.
- Each model line owns its own scheduler, state, and kernels, while serving, sampling, and KV-cache infrastructure are shared across models.
- Only Qwen3 (dense 0.6B to 32B) is enabled by default; other lines are built with Cargo features: `qwen35`, `gemma4`, `deepseek-v2-lite`, `kimi-k2`, `glm52`, and `k3`.
- Qwen3 supports greedy and sampling decoding, tensor parallelism, prefix cache, KV offload, and DFlash/DSpark speculative decoding on the 4B model.
- The workspace is split into crates: `pegainfer-server` (launcher), `pegainfer-frontend` (OpenAI protocol, tokenization, streaming, metrics, built on vLLM's Rust frontend crates), per-model crates, shared core/sampling crates, native kernels, and KV storage backed by PegaFlow.
- The README reports a Qwen3-4B snapshot on one RTX 5090 using 771 MB resident memory and about 3 s cold startup, versus 3814 MB and 70 s for vLLM 0.24.0 under the stated conditions.

## Best for

- Self-hosting a lightweight, fast-starting OpenAI-compatible endpoint for Qwen3 on an NVIDIA GPU.
- Experimenting with LLM serving internals in Rust instead of a Python stack.
- Benchmarking inference engines against vLLM on dense, hybrid-attention, and MoE models.

## Quick start

Prebuilt binary (Qwen3 only, Linux x86_64):

```bash
curl -fsSL https://raw.githubusercontent.com/pegainfer-project/pegainfer/main/install.sh | bash
pegainfer --model-path models/Qwen3-4B
```

Download the Qwen3-4B weights from Hugging Face into `models/Qwen3-4B` first. Build from source instead with:

```bash
export CUDA_HOME=/usr/local/cuda
cargo run --release -- --model-path models/Qwen3-4B
```

Test it:

```bash
curl -s http://localhost:8000/v1/completions \
  -H "Content-Type: application/json" \
  -d '{"model":"models/Qwen3-4B","prompt":"The capital of France is","max_tokens":32}'
```

## Things to know

- The prebuilt binary needs Linux x86_64, an NVIDIA GPU with compute capability 8.x to 12.x, driver 580+, glibc 2.35+, and OpenSSL 3; model weights are downloaded separately.
- Always build with `--release` for GPU builds; Qwen3.5 needs Python and Triton at build time, and some model lines (GLM-5.2, Kimi-K3) are marked as bring-up and target Blackwell or multi-GPU setups.
- Windows source builds are documented with `CUDA_PATH` and `triton-windows`.
- License is Apache-2.0.
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [pegainfer-project/pegainfer](https://github.com/pegainfer-project/pegainfer) · Rust · Apache-2.0
- Stars: 771 · Forks: 126 · Open issues: 40
- Homepage: https://pegainfer.org/
- Topics: cuda, cuda-kernels, deepseek, gpu, inference, inference-engine, kimi, kimi-k2, kv-cache, llm, llm-inference, llm-serving, model-serving, moe, openai-api, paged-attention, qwen, qwen3, rust, vllm
- Last push: 2026-12-22
- _Fetched 2026-12-23 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/pegainfer-project/pegainfer
- Site and docs: https://pegainfer.org/
- Blog: https://pegainfer.org/blog/

## Related

- Category: [[Open Source & Self-Hosted]]
