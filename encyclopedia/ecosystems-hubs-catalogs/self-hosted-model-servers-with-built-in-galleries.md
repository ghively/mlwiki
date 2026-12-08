# Self-hosted model servers with built-in galleries

*Family: [Ecosystems, hubs & catalogs](README.md) · 3 entries · maturity: moving-fast · researched 2026-12-02*

Local servers that expose an OpenAI-style API and ship their own installable model gallery or catalog.

**Uses:** Replace a cloud API with a home server; Serve STT, TTS, image and chat from one box; Use AMD NPUs or iGPUs

## State of play

LocalAI (about 50k stars) bundles 80+ swappable backends and a gallery spanning chat, vision, speech and image. Lemonade, AMD-sponsored but community-built, targets Ryzen NPUs and Vulkan/ROCm GPUs and pulls from Hugging Face or ModelScope. llmfit complements both by recommending which models fit given hardware. All three overlap with Ollama and LM Studio but differ in breadth of modalities.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Lemonade](#lemonade) | tool-app | ? | ? | cpu, amd, nvidia, apple, npu | Apache-2.0 | active |
| [llmfit](#llmfit) | tool-app | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [LocalAI](#localai) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT (name and logo reserved) | active |

## Entries

### Lemonade

**tool-app** · by AMD-sponsored community · memory need unknown · runs on cpu, amd, nvidia, apple, npu · licence: Apache-2.0 · released 2025 · active

- **What it does:** Local server for LLM, speech and image models with AMD XDNA2 NPU, ROCm and Vulkan backends and OpenAI/Ollama-compatible APIs.
- **Good at:** Best path to AMD NPUs and Strix Halo; GGUF, FLM and ONNX formats.
- **Weak at:** Backends differ by OS; NPU paths are partly Windows only.
- **Research note (no link, unverified):** About 6.3k stars and an active issue tracker.
- **Links:** [Repo](https://github.com/lemonade-sdk/lemonade) · [Home](https://lemonade-server.ai/models.html)
- **Popularity:** 6,324 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/lemonade-sdk/lemonade/issues/5) · [2](https://github.com/lemonade-sdk/lemonade/pull/3930)

### llmfit

**tool-app** · by community · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2025 · active

- **What it does:** Terminal tool that detects CPU, RAM and GPU and ranks models by memory fit, speed estimate and context, with an optional local benchmark.
- **Good at:** Answers the 16 GB question directly.
- **Weak at:** Estimates come from parameter counts and bandwidth models, not measurement until you benchmark.
- **What people say:** Users recommend it as a terminal tool that filters models by what fits their machine and shows the speeds to expect. One developer vibe-coded a replacement after finding it annoying, and another says it is a great terminal alternative that filters out models compatible with the machine.
- **Links:** [Repo](https://github.com/AlexsJones/llmfit)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49199198) · [2](https://news.ycombinator.com/item?id=48999097) · [3](https://news.ycombinator.com/item?id=48398747) · [4](https://news.ycombinator.com/item?id=49353473)
- **Popularity:** 39,553 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50130881)

### LocalAI

**tool-app** · by Ettore Di Giacinto / community · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT (name and logo reserved) · released 2023 · active

- **What it does:** Self-hosted engine with OpenAI and Anthropic-compatible APIs and over 80 installable backends (llama.cpp, vLLM, whisper.cpp and its own).
- **Good at:** Wide modality coverage in one server; pulls from HF, Ollama and OCI registries.
- **Weak at:** Large surface area; backends are separate images that pull on demand.
- **Research note (no link, unverified):** About 50.7k stars; used as the all-in-one self-hosting option.
- **Links:** [Repo](https://github.com/mudler/LocalAI)
- **Popularity:** 50,664 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “LocalAI runs open models for chat, images, speech and video on your own machines.” [source](https://github.com/mudler/LocalAI)
- **Discussions that name it:** [1](https://github.com/mudler/LocalAI/issues/1592) · [2](https://github.com/mudler/LocalAI/issues/771)

## Where to watch

- github.com/mudler/LocalAI
- github.com/lemonade-sdk/lemonade
