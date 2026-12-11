# LLM inference engines and OpenAI-compatible local servers (llama.cpp, Ollama, vLLM, SGLang, MLX-LM, ExLlamaV3, mistral.rs)

*Family: [Runtimes, tooling & serving](README.md) · 17 entries · maturity: moving-fast · researched 2026-12-10*

Loads open-weight language models and runs token generation on a local machine, usually exposing an HTTP API that imitates the OpenAI chat and completions endpoints.

**Uses:** Serve a quantized chat model on a laptop through an OpenAI-style base URL for a local app; Host a multi-user chat endpoint on one GPU workstation with request batching; Run a model in Apple's MLX format on a Mac with unified memory; Run a mixture-of-experts model with some layers on the CPU and the rest on one consumer GPU; Give a local coding assistant or agent framework a self-hosted endpoint; Produce JSON or grammar-constrained output from a local model

## State of play

Local inference now has several mature options, each suited to different hardware. llama.cpp and its llama-server program form the most widely reused base layer: they run GGUF-quantized models on CPUs and on GPUs from several vendors, and many other tools wrap them. Ollama puts llama.cpp-style inference behind a one-command CLI, a model registry and a REST API, and its documentation calls the OpenAI compatibility layer experimental. For NVIDIA servers with many concurrent users, vLLM and SGLang use batching and key-value cache management; both are Apache-2.0 and both are the destinations Hugging Face's docs now recommend for new serving work, since its text-generation-inference project is in maintenance mode. On Apple silicon, MLX-LM runs MLX-format models and is maintained by Apple's ml-explore group. ExLlamaV3 with its EXL3 format targets consumer NVIDIA cards, and mistral.rs (a Rust engine) and LocalAI widen the choice of backends. Hybrid CPU-GPU engines such as KTransformers and PowerInfer aim at models larger than GPU memory, mainly mixture-of-experts models.

## What's still missing

OpenAI compatibility varies: several servers implement only part of the API, and Ollama documents its layer as experimental. Quantized formats are not interchangeable (GGUF, MLX, EXL3, AWQ, GPTQ), so a checkpoint for one engine often needs conversion or a different build for another. Multi-GPU and high-throughput features mostly assume datacentre-style NVIDIA setups, and TensorRT-LLM engines are compiled for one GPU architecture. Licence traps: LM Studio is proprietary freeware, TabbyAPI and Aphrodite/Sonar are AGPL-3.0 (network-use obligations if modified copies are served), and the Aphrodite name has changed to Sonar. Upkeep is uneven: Hugging Face TGI is in maintenance mode, and the status of PowerInfer could not be confirmed from the sources checked, so pin versions.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Aphrodite Engine (now Sonar)](#aphrodite-engine-now-sonar) | tool-app | ? | ? | nvidia, amd, cpu | AGPL-3.0-or-later | active |
| [ExLlamaV3](#exllamav3) | library | ? | ? | nvidia | MIT | active |
| [KTransformers](#ktransformers) | library | ? | ? | nvidia, cpu | Apache-2.0 | active |
| [llama-cpp-python](#llama-cpp-python) | library | ? | ? | cpu, nvidia, amd, apple | MIT | maintained |
| [llama.cpp (llama-server)](#llamacpp-llama-server) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [LM Studio](#lm-studio) | tool-app | ? | ? | cpu, nvidia, amd, apple | proprietary freeware (LM Studio Terms of Use); the lms CLI is reported as MIT in secondary sources | active |
| [LMDeploy](#lmdeploy) | library | ? | ? | nvidia | Apache-2.0 (not confirmed against the LICENSE file) | active |
| [LocalAI](#localai) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [mistral.rs](#mistralrs) | tool-app | ? | ? | cpu, nvidia, apple | MIT | active |
| [MLX-LM](#mlx-lm) | library | ? | ? | apple | MIT | active |
| [Ollama](#ollama) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [SGLang](#sglang) | library | ? | ? | nvidia, amd | Apache-2.0 | active |
| [TabbyAPI](#tabbyapi) | tool-app | ? | ? | nvidia | AGPL-3.0 | active |
| [TensorRT-LLM](#tensorrt-llm) | library | ? | ? | nvidia | Apache-2.0 (repo); NVIDIA Software License Agreement also applies to some packaged components | active |
| [Text Generation Inference (TGI)](#text-generation-inference-tgi) | tool-app | ? | ? | nvidia, amd | unknown (Hugging Face licence history: the repository has used more than one licence; check the LICENSE file) | maintained |
| [vLLM](#vllm) | library | ? | ? | nvidia, amd, cpu | Apache-2.0 | active |
| [PowerInfer](#powerinfer) | tool-app | ? | ? | cpu, nvidia | unknown | stale |

## Entries

### Aphrodite Engine (now Sonar)

**tool-app** · by dphnAI (Sonar; the project was previously named Aphrodite) · memory need unknown · runs on nvidia, amd, cpu · licence: AGPL-3.0-or-later · released 2023-09 · active

- **What it does:** A vLLM-based serving engine with an OpenAI-compatible API, extra quantization formats and sampling options; its PyPI package now says it was renamed to Sonar and should be installed with the official Sonar installer.
- **Good at:** Serving quantized models with many sampler options and an OpenAI-style API to multiple clients.
- **Weak at:** The name changed, so older install guides and the Aphrodite name are out of date; AGPL-3.0 applies if a modified version is offered over a network; the name also overlaps with unrelated Sonar products.
- **What people say:** One commenter says Aphrodite gives the most GPU throughput for hosting on the AI Horde. Another notes it supports tensor parallelism out of the box.
- **Links:** [Home](https://sonar.dphn.ai/getting-started/installation/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=38088970) · [2](https://news.ycombinator.com/item?id=40013978)

### ExLlamaV3

**library** · by turboderp (community) · memory need unknown · runs on nvidia · licence: MIT · released 2025-05 · active

- **What it does:** A GPU inference library for consumer NVIDIA cards that loads models quantized in its own EXL3 format, a variant of QTIP-style trellis quantization. It is the successor to ExLlamaV2.
- **Good at:** Squeezing mid-size models into limited consumer VRAM at a chosen bits-per-weight, and running parallel inference on a few GPUs.
- **Weak at:** Works only with its own EXL3 quants, so models must be converted or downloaded in that format; it is NVIDIA-focused and the ExLlamaV2 line is no longer developed.
- **What people say:** Commenters run ExLlamaV3 on RTX 3090-class cards with EXL3 quants, and one recommends a 4-bit EXL3 quant for any Nvidia card in the 3000 series or newer. Others caution that very low-bit quants such as 2-bit need checking for quality, and one finds the project's benchmarks hard to interpret.
- **Links:** [Hugging Face](https://huggingface.co/turboderp) · [Repo](https://github.com/turboderp-org/exllamav3)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50248661) · [2](https://news.ycombinator.com/item?id=49374734) · [3](https://news.ycombinator.com/item?id=47434182) · [4](https://news.ycombinator.com/item?id=47433081)
- **Popularity:** 1,900 GitHub stars · licence on record: MIT

### KTransformers

**library** · by kvcache-ai (Tsinghua MADSys group) · memory need unknown · runs on nvidia, cpu · licence: Apache-2.0 · released 2024-07 · active

- **What it does:** A CPU-GPU heterogeneous framework that keeps frequently used expert layers of mixture-of-experts models on the GPU and runs the rest on CPU kernels. Its design is described in a SOSP 2025 paper.
- **Good at:** Running very large MoE models that do not fit in GPU memory alone, using a single consumer GPU with a large amount of system RAM.
- **Weak at:** Needs a capable CPU (some kernels target specific instruction sets) plus a GPU; the feature set is tied to a small list of supported models.
- **What people say:** Commenters describe KTransformers as a way to run large mixture-of-experts models by keeping the active weights on one GPU and the rest in system RAM, and one points to its deployment guide. Another tried it but never got it working.
- **Links:** [Paper](https://madsys.cs.tsinghua.edu.cn/publication/ktransformers-unleashing-the-full-potential-of-cpu/gpu-hybrid-inference-for-moe-models/) · [Home](https://kvcache-ai.github.io/ktransformers/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47506058) · [2](https://news.ycombinator.com/item?id=45842680)

### llama-cpp-python

**library** · by abetlen (community) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2023-03 · maintained

- **What it does:** Python bindings for llama.cpp with a high-level Completion and Chat API and an optional OpenAI-compatible web server. It is the usual way to call llama.cpp from Python code.
- **Good at:** Scripting and integration with Python tools, an in-process model object, and a built-in server for quick experiments.
- **Weak at:** Wheels must be built for the right GPU backend, which often takes a manual compile step; it tracks llama.cpp with some lag.
- **What people say:** Commenters use llama-cpp-python for constrained generation with grammar files, for multi-model harnesses that switch models quickly, and for offline demo apps. One flags CVE-2024-34359, a remote-code-execution bug in the library's handling of crafted GGUF files, and advises checksum verification for community checkpoints.
- **Links:** [Home](https://llama-cpp-python.readthedocs.io/en/latest/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49813156) · [2](https://news.ycombinator.com/item?id=49276630) · [3](https://news.ycombinator.com/item?id=47713340) · [4](https://news.ycombinator.com/item?id=47170009) · [5](https://news.ycombinator.com/item?id=46031464)

### llama.cpp (llama-server)

**tool-app** · by ggml-org (community) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2023 · active

- **What it does:** A C/C++ inference engine for GGUF-quantized models, with llama-server as its HTTP server that offers OpenAI-compatible chat, responses and embeddings routes. It is the common base that many other local tools wrap.
- **Good at:** Broad hardware reach (CPU plus CUDA, ROCm, Vulkan and Metal backends), many quantization levels, grammar-constrained output and a large model ecosystem in GGUF.
- **Weak at:** Throughput under many simultaneous users is lower than batch-first servers such as vLLM; native endpoints are not all OpenAI-compatible; settings (context size, offload layers) need manual tuning.
- **What people say:** Commenters run llama.cpp on consumer hardware with partial GPU offload, often with quantized models. One says that when most of the model sits in system RAM it is slow but works. Another reports that quantizing the KV cache to lower bits gives visible degradation as the context fills.
- **Links:** [Hugging Face](https://huggingface.co/docs/hub/en/gguf) · [Home](https://ggml.ai)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50818561) · [2](https://news.ycombinator.com/item?id=50817536)

### LM Studio

**tool-app** · by Element Labs, Inc. · memory need unknown · runs on cpu, nvidia, amd, apple · licence: proprietary freeware (LM Studio Terms of Use); the lms CLI is reported as MIT in secondary sources · released 2023-05 · active

- **What it does:** A desktop app for downloading and chatting with local models, with a headless daemon (llmster) and an OpenAI-compatible server on port 1234 by default.
- **Good at:** Non-expert desktop use, a GUI for model discovery, and a headless server option on Linux.
- **Weak at:** Closed source, so the code cannot be audited or modified; licence terms should be read before commercial or redistributed use.
- **What people say:** Commenters are split on LM Studio. Two urge readers to move to newer stacks, and one suggests Unsloth Desktop for finding better settings, then copying them into LM Studio. An AMD user reports slow generation with full GPU offload and asks why.
- **Links:** [Home](https://lmstudio.ai)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50821670) · [2](https://news.ycombinator.com/item?id=50821659) · [3](https://news.ycombinator.com/item?id=50760997) · [4](https://news.ycombinator.com/item?id=50759426)

### LMDeploy

**library** · by InternLM (Shanghai AI Laboratory) · memory need unknown · runs on nvidia · licence: Apache-2.0 (not confirmed against the LICENSE file) · released 2023-09 · active

- **What it does:** A toolkit for quantizing, deploying and serving LLMs and VLMs, with a C++/CUDA TurboMind engine and a PyTorch engine, and an OpenAI-compatible server on one command.
- **Good at:** Quantized deployment of InternLM and other Hub models with a documented server command, and multi-GPU serving.
- **Weak at:** Most optimized paths target NVIDIA GPUs; the two engines support different model lists, so check compatibility first.
- **What people say:** Commenters are divided on LMDeploy. One says it was the first to support AWQ and gave strong throughput when serving several sessions at once. Others say published benchmarks overstate it, with one finding it slower than vLLM in their own tests.
- **Links:** [Home](https://lmdeploy.readthedocs.io/en/latest/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=38381759) · [2](https://news.ycombinator.com/item?id=40670127) · [3](https://news.ycombinator.com/item?id=40831360)

### LocalAI

**tool-app** · by mudler (Ettore Di Giacinto) and contributors · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released unknown · active

- **What it does:** A Go server that acts as an OpenAI-compatible drop-in API and loads pluggable backends, including llama.cpp, vLLM, transformers, whisper, diffusers and MLX. It also covers image, audio and embedding endpoints.
- **Good at:** Pointing existing OpenAI SDK code at a self-hosted endpoint, mixing text, image and speech models behind one URL, and container deployment.
- **Weak at:** Feature breadth means each backend is only as deep as its upstream project; configuration spans many files and backends.
- **What people say:** Users report a Docker error, 'no matching manifest for windows/amd64', when starting LocalAI on Windows. One thread reports a Java LocalAiChatModel client that times out with InterruptedIOException even after the timeout was raised.
- **Links:** [Repo](https://github.com/mudler/LocalAI) · [Home](https://localai.io)
- **Discussion:** [1](https://stackoverflow.com/questions/77096001) · [2](https://stackoverflow.com/questions/77257074)
- **Popularity:** 50,664 GitHub stars · licence on record: MIT

### mistral.rs

**tool-app** · by EricLBuehler (community) · memory need unknown · runs on cpu, nvidia, apple · licence: MIT · released 2024-04 · active

- **What it does:** A Rust inference engine built on the candle tensor library that serves text, vision and speech models, with an OpenAI-compatible HTTP server and a Python package. It supports in-flight LoRA adapter switching and several quantization formats.
- **Good at:** Single static-style binaries without a Python runtime, multimodal models, per-request adapter selection and a range of quantization options.
- **Weak at:** Smaller community and fewer tuned kernels than llama.cpp or vLLM; model support lags the newest architectures.
- **What people say:** Commenters describe mistral.rs as a full inference library written in Rust that, like llama.cpp, supports many model families and hardware backends rather than only Mistral models. Some question its name, since it does not explain the link to Mistral AI, and one says the website was unreachable when they tried it.
- **Links:** [Home](https://ericlbuehler.github.io/mistral.rs/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46956428) · [2](https://news.ycombinator.com/item?id=46956127) · [3](https://news.ycombinator.com/item?id=43840925)

### MLX-LM

**library** · by Apple ml-explore · memory need unknown · runs on apple · licence: MIT · released 2024-01 · active

- **What it does:** Apple's Python package for generating text, chatting and fine-tuning models in the MLX format on Apple silicon. It pulls MLX-converted checkpoints from the Hugging Face Hub and offers a simple server.
- **Good at:** Fast local generation on Macs with unified memory, LoRA and QLoRA fine-tuning on the same machine, and prompt caching for long contexts.
- **Weak at:** Works only on Apple silicon; MLX models are not interchangeable with GGUF or other formats; some large-model features need recent macOS versions.
- **What people say:** One commenter says MLX, not llama.cpp, is the right baseline on Apple Silicon, since llama.cpp is not the fast path for most models people run locally. Another is waiting for an mlx-lm branch that adds support for a newer model.
- **Links:** [Repo](https://github.com/ml-explore/mlx-lm) · [Home](https://pypi.org/project/mlx-lm/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49918132) · [2](https://news.ycombinator.com/item?id=48999012)
- **Popularity:** 7,819 GitHub stars · licence on record: MIT

### Ollama

**tool-app** · by Ollama (ollama.com) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2023-07 · active

- **What it does:** A local runtime and model registry with a one-command CLI, a background REST API and an OpenAI-compatible /v1 endpoint. It hides most llama.cpp-style setup behind pulled model tags.
- **Good at:** Simple installation and model management, a large model library, native desktop and CLI use, and a documented REST API for applications.
- **Weak at:** Its own documentation calls the OpenAI compatibility layer experimental and only partial; it offers less fine-grained control than running llama-server directly.
- **What people say:** Commenters are split on Ollama. Some value its ease of switching models, and one says that is the main reason they keep using it. Others dismiss it as a thin wrapper around an outdated vendored copy of llama.cpp. One reverted to an older release to get reproducible output.
- **Links:** [Home](https://ollama.com)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49447305) · [2](https://news.ycombinator.com/item?id=44578802) · [3](https://news.ycombinator.com/item?id=44431010) · [4](https://news.ycombinator.com/item?id=45380609)

### SGLang

**library** · by sgl-project (LMSYS origin) · memory need unknown · runs on nvidia, amd · licence: Apache-2.0 · released 2024-01 · active

- **What it does:** A serving framework for language and vision-language models that combines a fast runtime with a frontend language for structured prompts. It supports OpenAI-compatible serving, RadixAttention prefix reuse and constrained decoding.
- **Good at:** Structured and JSON-constrained generation, prefix caching across repeated prompts, and multi-LoRA serving.
- **Weak at:** Setup depends on matching CUDA and driver versions; most features are aimed at NVIDIA server GPUs and less at consumer hardware.
- **What people say:** One commenter reports that a community SGLang build on an RTX Pro 6000 gives much higher throughput than their own setup, but that it takes some work to set up.
- **Links:** [Home](https://docs.sglang.io)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50761619)

### TabbyAPI

**tool-app** · by theroyallab (community) · memory need unknown · runs on nvidia · licence: AGPL-3.0 · released unknown · active

- **What it does:** A FastAPI server that exposes an OpenAI-compatible API over ExLlamaV3 models, with model loading and unloading, Hugging Face downloads and embeddings. Its maintainers present it as the official server for ExLlamaV3.
- **Good at:** Running EXL3 models behind an OpenAI-style endpoint, hot-swapping models, and Docker deployment with CUDA images.
- **Weak at:** Requires an NVIDIA GPU and the EXL3 model format; AGPL-3.0 carries network-use obligations if a modified copy is served to others; the main branch dropped ExLlamaV2 support.
- **What people say:** Commenters describe TabbyAPI as a common way to serve EXL2 quantized models on Nvidia cards, with one using it alongside exLlamaV2. Its name is often confused with the separate TabbyML project.
- **Links:** [Repo](https://github.com/theroyallab/tabbyAPI) · [Home](https://tabbyapi.com)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44860743) · [2](https://news.ycombinator.com/item?id=42677569) · [3](https://news.ycombinator.com/item?id=42676768)

### TensorRT-LLM

**library** · by NVIDIA · memory need unknown · runs on nvidia · licence: Apache-2.0 (repo); NVIDIA Software License Agreement also applies to some packaged components · released 2023-10 · active

- **What it does:** NVIDIA's Python API and runtime for building compiled, GPU-specific inference engines from LLM definitions, with an OpenAI-compatible serving path via Triton or trtllm-serve.
- **Good at:** Squeezing maximum throughput from NVIDIA GPUs with compiled kernels, FP8 and in-flight batching.
- **Weak at:** Engines are compiled for a specific GPU architecture and must be rebuilt for another; setup is heavy; NVIDIA-only.
- **What people say:** Users report install and build trouble, including a Poetry install that fails to find installation candidates for pywin32 on Ubuntu. One thread reports that CMake cannot find ucx/libucx when compiling from source in a Docker image.
- **Links:** [Repo](https://github.com/NVIDIA/TensorRT-LLM) · [Home](https://nvidia.github.io/TensorRT-LLM/)
- **Discussion:** [1](https://stackoverflow.com/questions/79238821) · [2](https://stackoverflow.com/questions/79319212)

### Text Generation Inference (TGI)

**tool-app** · by Hugging Face · memory need unknown · runs on nvidia, amd · licence: unknown (Hugging Face licence history: the repository has used more than one licence; check the LICENSE file) · released unknown · maintained

- **What it does:** Hugging Face's Rust and Python server for serving Hub models with continuous batching and an OpenAI-style Messages API. The official docs say the project is in maintenance mode, accepting only minor fixes.
- **Good at:** Existing deployments that already run on it; wide Hub model coverage.
- **Weak at:** Not recommended for new deployments by its own maintainers, who point users to vLLM or SGLang; licence status could not be confirmed here.
- **What people say:** One commenter recommends TGI as a production option alongside SGLang and vLLM. Another notes that the project returned to Apache 2.0 licensing with its v2.0 release, after a period of concern.
- **Links:** [Home](https://huggingface.co/docs/text-generation-inference/index)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43405497) · [2](https://news.ycombinator.com/item?id=40015440)

### vLLM

**library** · by vLLM project (began at UC Berkeley; community-run) · memory need unknown · runs on nvidia, amd, cpu · licence: Apache-2.0 · released 2023-06 · active

- **What it does:** A high-throughput serving engine for LLMs built around PagedAttention, which manages the attention key-value cache in blocks, and continuous batching. It exposes an OpenAI-compatible server.
- **Good at:** Serving many concurrent requests on one GPU or a multi-GPU box, prefix caching, tensor parallelism and wide model coverage across Hugging Face checkpoints.
- **Weak at:** Heavier to install than llama.cpp, expects a CUDA or ROCm stack, and its memory reservation can make small GPUs look full; a single-user laptop setup is less efficient.
- **What people say:** Commenters use vLLM to serve models on multi-GPU rigs and rented GPUs. One says they are very happy with it for coding after switching to a new Qwen release. In one head-to-head, a commenter found vLLM and Basalt roughly comparable on single-request speed.
- **Links:** [Paper](https://arxiv.org/abs/2309.06180) · [Home](https://docs.vllm.ai/en/latest/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50812108) · [2](https://news.ycombinator.com/item?id=50807266) · [3](https://news.ycombinator.com/item?id=50794512)

### PowerInfer

**tool-app** · by SJTU IPADS (Shanghai Jiao Tong University) · memory need unknown · runs on cpu, nvidia · licence: unknown · released 2023-12 · stale

- **What it does:** A research inference engine, built on llama.cpp code, that keeps frequently activated neurons on the GPU and computes the rest on the CPU. Its design is described in an arXiv paper and a SOSP 2024 publication.
- **Good at:** Running models larger than GPU memory on a consumer GPU by exploiting activation sparsity.
- **Weak at:** Uses a custom GGUF variant, so standard llama.cpp weights gain nothing; upkeep since its paper could not be confirmed from the sources checked.
- **What people say:** One commenter says PowerInfer's speed gains appear mainly for models that do not fit in memory, and that its main benefit is lower memory use at similar speed. Another found the paper's marketing language off-putting.
- **Links:** [Paper](https://arxiv.org/abs/2312.12456)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40663932) · [2](https://news.ycombinator.com/item?id=40663880)

## Where to watch

- <https://docs.ollama.com>
- <https://docs.vllm.ai/en/latest/>
- <https://docs.sglang.io>
- <https://huggingface.co/docs/text-generation-inference/index>
- <https://lmdeploy.readthedocs.io/en/latest/>
- <https://llama-cpp-python.readthedocs.io/en/latest/>
- <https://pypi.org/project/mlx-lm/>
- <https://huggingface.co/turboderp>
- llama.cpp release notes on GitHub (github.com/ggml-org/llama.cpp)
