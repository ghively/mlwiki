# Hardware-fit and memory estimators (hf-mem, llmfit, Hub hardware panel)

*Family: [Runtimes, tooling & serving](README.md) · 4 entries · maturity: moving-fast · researched 2026-12-02*

Estimate whether a given model and quantisation will fit in your RAM or VRAM, and roughly how fast it will run, without downloading or loading it.

**Uses:** pick a quant before a multi-gigabyte download; size a GPU purchase; plan context length against KV-cache cost; check whether a model fits across a multi-GPU or offload split

## State of play

Two approaches exist: tools that read just the file metadata (safetensors headers, GGUF metadata, ONNX graph) over HTTP range requests and compute weights, KV cache and overhead (hf-mem, gguf-parser-go), and catalogue tools that detect your hardware and rank a database of models (llmfit). The Hugging Face Hub shows file sizes per quantisation and a 'Hardware compatibility' section on GGUF pages that asks you to log in and add your hardware. All of them are estimates, and their own docs say engine and kernel choices change real use. Open problems are unified-memory machines, integrated-versus-discrete GPU detection, MoE offload and NPUs.

## What's still missing

No estimator I read models NPUs, hybrid MoE with experts on CPU, or measured speed across engines well; all of them are estimates that disagree with real usage by an engine-dependent margin.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [gguf-parser-go](#gguf-parser-go) | library | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [hf-mem](#hf-mem) | tool-app | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [Hugging Face Hub hardware compatibility panel and quant size list](#hugging-face-hub-hardware-compatibility-panel-and-quant-size-list) | tool-app | ? | ? | browser | free hosted feature | active |
| [llmfit](#llmfit) | tool-app | 0.1 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | active |

## Entries

### gguf-parser-go

**library** · by GPUStack · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2024-05 · active

- **What it does:** Go library and CLI that reads GGUF metadata (local, remote, Hugging Face, ModelScope or the Ollama library) and estimates host RAM, VRAM and remote-device memory, with unified-memory and non-unified-memory views and layer-offload options.
- **Good at:** Detailed splits for context size, flash attention, multi-GPU tensor splits and RPC offload; also understands embedding, reranker, LoRA and diffusion GGUFs.
- **Weak at:** Needs explicit offload settings (the automatic setting cannot be resolved offline); split GGUF files need all parts for metadata.
- **Research note (no link, unverified):** Used underneath GPUStack's own scheduling; I read no independent practitioner thread.
- **Links:** [Repo](https://github.com/gpustack/gguf-parser-go)
- **Popularity:** 318 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/gpustack/gguf-parser-go/issues/2)

### hf-mem

**tool-app** · by community (Alvaro Bartolome) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2025-12 · active

- **What it does:** CLI and Python library that reads only the metadata of Hub model files (safetensors, GGUF, ONNX) with HTTP range requests and estimates weights, KV cache and runtime overhead; can check against a stated GPU memory.
- **Good at:** Fast, no download; covers Transformers, Diffusers and Sentence Transformers models; accounts for sliding-window and recurrent attention in the KV estimate.
- **Weak at:** No ONNX overhead estimate; encoder-decoder models such as Whisper have no KV estimate; pickle formats unsupported; real usage depends on the engine.
- **What people say:** Early users asked for GGUF support, which was added after a thread noting GGUF files mix several tensor types; a commenter pointed to a separate estimate-vram tool as an alternative.
- **Links:** [Repo](https://github.com/alvarobartt/hf-mem)
- **Discussion:** [1](https://github.com/alvarobartt/hf-mem/issues/22)
- **Popularity:** 958 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/alvarobartt/hf-mem/pull/95) · [2](https://github.com/alvarobartt/hf-mem/pull/67)

### Hugging Face Hub hardware compatibility panel and quant size list

**tool-app** · by Hugging Face · memory need unknown · runs on browser · licence: free hosted feature · released 2024 · active

- **What it does:** GGUF model pages list each quantisation grouped by bit width with its file size and a 'Hardware compatibility' section that invites you to log in and add your hardware; the Hub also has a GGUF metadata and tensor viewer and a 'Use this model' menu that only offers apps compatible with the files.
- **Good at:** Zero-install size comparison where people already download models.
- **Weak at:** I could not see the hardware-matching logic in the page text; file size is not the same as run-time memory once KV cache and context are added.
- **Research note (no link, unverified):** No practitioner thread read in this pass.
- **Links:** [Repo](https://huggingface.co/docs/hub/local-apps) · [Home](https://huggingface.co/docs/hub/gguf)

### llmfit

**tool-app** · by community (Alex Jones) · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2026-02 · active

- **What it does:** Terminal UI, CLI, web dashboard and REST API that detect your CPU, RAM and GPU (CUDA, Apple silicon, ROCm, oneAPI), then score a model catalogue on fit, speed, quality and context and pick the best quantisation that fits.
- **Good at:** One command to see which models suit this machine; plan mode estimates what hardware a model would need; can substitute your own measured benchmarks for estimates.
- **Weak at:** Scores come from a database and a bandwidth model, not from running models; breaks down on very low-end devices; hardware detection bugs on newer unified-memory and mixed iGPU/dGPU machines.
- **What people say:** Early issues show it misreporting an NVIDIA GB10 box as no-GPU and picking an integrated instead of a discrete GPU, both fixed in later releases. A reviewer calls it a useful first filter but says to test on your own workload.
- **Links:** [Repo](https://github.com/AlexsJones/llmfit)
- **Discussion:** [1](https://github.com/AlexsJones/llmfit/issues/17) · [2](https://github.com/AlexsJones/llmfit/issues/303) · [3](https://betterstack.com/community/guides/ai/llmfit-llm/)
- **Popularity:** 39,553 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49199198) · [2](https://news.ycombinator.com/item?id=50130881)

## Where to watch

- alvarobartt/hf-mem
- AlexsJones/llmfit
- gpustack/gguf-parser-go
- huggingface.co/docs/hub
- r/LocalLLaMA 'will it fit' threads
