# Mobile and edge LLM runtimes with NPU delegates (LiteRT-LM, ExecuTorch, MLC, Cactus)

*Family: [Runtimes, tooling & serving](README.md) · 9 entries · maturity: moving-fast · researched 2026-12-02*

Run small language models on phones, SBCs and laptops, using the GPU or vendor NPU through a delegate or compiled bundle.

**Uses:** offline assistants on Android and iOS; on-device function calling; privacy-preserving chat and transcription; Snapdragon, Tensor and MediaTek NPU inference

## State of play

Google's LiteRT-LM (the successor to the MediaPipe LLM path) runs Gemma, Llama, Phi and Qwen bundles with GPU and NPU backends and has stable Python, Kotlin and C++ APIs. PyTorch's ExecuTorch exports to backend-specific files for XNNPACK, Core ML, Qualcomm, MediaTek and Vulkan and now has LLM runners and an experimental local server. MLC LLM compiles models for WebGPU, Metal, Vulkan and OpenCL, Cactus has been rebuilt around its own tiny task models, and Alibaba's MNN, mllm and Qualcomm's GenieX add NPU paths. The user-facing apps are Google AI Edge Gallery and PocketPal. Open problems are NPU bundles that silently drop prefill chunks, precision bugs on mobile GPUs, per-device compile steps and narrow NPU model coverage.

## What's still missing

Reliable, vendor-neutral NPU coverage is still missing: each runtime supports a few NPUs and a few models, and the open threads show silent correctness bugs on NPU and mobile GPU paths.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Cactus](#cactus) | library | 0.5 GB | ≤16 GB | phone, cpu, apple | Apache-2.0 | active |
| [ExecuTorch](#executorch) | library | 1 GB | ≤16 GB | phone, cpu, npu, mcu, browser | BSD-style (GitHub shows no SPDX id; see the repo LICENSE) | active |
| [GenieX (Qualcomm; formerly the Nexa SDK)](#geniex-qualcomm-formerly-the-nexa-sdk) | library | 2 GB | ≤16 GB | phone, npu, cpu | BSD-3-Clause (subject to Qualcomm's Terms of Use per the README) | active |
| [Google AI Edge Gallery](#google-ai-edge-gallery) | tool-app | 1 GB | ≤16 GB | phone, apple | Apache-2.0 | active |
| [LiteRT-LM](#litert-lm) | library | 1 GB | ≤16 GB | phone, cpu, npu, browser | Apache-2.0 | active |
| [MLC LLM](#mlc-llm) | library | 2 GB | ≤16 GB | phone, nvidia, amd, apple, browser | Apache-2.0 | maintained |
| [mllm](#mllm) | library | 1 GB | ≤16 GB | phone, cpu, npu, nvidia | MIT | active |
| [MNN and MNN-LLM](#mnn-and-mnn-llm) | library | 0.5 GB | ≤16 GB | phone, cpu, nvidia, apple, npu | Apache-2.0 | active |
| [PocketPal AI](#pocketpal-ai) | tool-app | 2 GB | ≤16 GB | phone, npu | MIT (store builds offer an optional one-time paid Plus unlock for hands-free voice and the local API server) | active |

## Entries

### Cactus

**library** · by Cactus Compute · tiny task models params · needs about 0.5 GB of memory (estimate) · runs on phone, cpu, apple · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** Python package and runtime centred on its own compact task models: Needle 3 for tool calling, structured extraction and embeddings, Whistle for speech transcription and Mirage for image description, plus an MLX adapter for a Nemotron-H checkpoint on Apple silicon.
- **Good at:** Tiny models for on-device function calling and extraction; fine-tuning extras.
- **Weak at:** The version read does not mention NPUs or a general model zoo; MLX path supports only specific checkpoints; telemetry is on by default.
- **What people say:** Its tracker has a proposal for a pure-Rust and WASM port for browsers and embedded use; the research read no user comparison threads.
- **Links:** [Repo](https://github.com/cactus-compute/cactus)
- **Discussion:** [1](https://github.com/cactus-compute/cactus/issues/32)
- **Popularity:** 15,050 GitHub stars · licence on record: Apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Whistle transcribes speech in seven languages, with word timestamps and speech embeddings.” [source](https://github.com/cactus-compute/cactus)
- **Discussions that name it:** [1](https://github.com/cactus-compute/cactus/issues/142) · [2](https://github.com/cactus-compute/cactus/issues/136)

### ExecuTorch

**library** · by PyTorch (Meta) · needs about 1 GB of memory (estimate) · runs on phone, cpu, npu, mcu, browser · licence: BSD-style (GitHub shows no SPDX id; see the repo LICENSE) · released 2022-02 · active

- **What it does:** PyTorch on-device runtime that exports models to .pte files with backends for XNNPACK CPU, Core ML, Qualcomm, MediaTek, Samsung Exynos, Arm VGF and Vulkan, with LLM runners for C++, Python, Android and Apple and an experimental OpenAI-compatible server.
- **Good at:** Broadest list of vendor delegates and platform targets from phone down to MCUs; text-generation export with quantisation and speculative decoding.
- **Weak at:** A .pte is tied to one backend so each target needs its own export; several backends (MLX on iOS, WebGPU, Cortex-M, ESP32) are experimental; depends on torch.export coverage.
- **What people say:** Several threads report setup and build trouble: an import error from torch.export when exporting Llama on macOS, a CMake generator error in the install script on Windows, and an undefined-symbol link error when building the iOS example in Xcode. One thread asks about a warning that mutated buffers have an uninitialized state in the exported model.
- **Links:** [Repo](https://github.com/pytorch/executorch)
- **Discussion:** [1](https://stackoverflow.com/questions/79303262) · [2](https://stackoverflow.com/questions/79323285) · [3](https://stackoverflow.com/questions/79670155) · [4](https://stackoverflow.com/questions/79295498)
- **Popularity:** 5,209 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48655974) · [2](https://news.ycombinator.com/item?id=48459512) · [3](https://news.ycombinator.com/item?id=49248246)

### GenieX (Qualcomm; formerly the Nexa SDK)

**library** · by Qualcomm (Nexa team) · needs about 2 GB of memory (estimate) · runs on phone, npu, cpu · licence: BSD-3-Clause (subject to Qualcomm's Terms of Use per the README) · released 2024-08 · active

- **What it does:** Developer-preview runtime for Snapdragon laptops, phones and Linux boards that runs GGUF models on NPU, GPU or CPU via llama.cpp and pre-compiled Qualcomm AI Hub bundles on the NPU, exposed as CLI, Python, Kotlin, Docker and an OpenAI-compatible server.
- **Good at:** Easiest official path to the Hexagon NPU on Snapdragon X and 8 Elite devices.
- **Weak at:** Snapdragon only; Q4_0 is recommended for best NPU support; still marked developer preview.
- **What people say:** Earlier Nexa SDK users hit NPU activation failures because a licence server was unreachable; a maintainer reply says the licence and activation step was dropped entirely.
- **Links:** [Repo](https://github.com/qualcomm/GenieX)
- **Discussion:** [1](https://github.com/qualcomm/GenieX/issues/1073)
- **Popularity:** 8,573 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “GenieX is an on-device Gen AI inference runtime for Qualcomm devices.” [source](https://github.com/qualcomm/GenieX)
- **Discussions that name it:** [1](https://github.com/qualcomm/GenieX/issues/864) · [2](https://github.com/qualcomm/GenieX/issues/79)

### Google AI Edge Gallery

**tool-app** · by Google AI Edge · needs about 1 GB of memory (estimate) · runs on phone, apple · licence: Apache-2.0 · released 2025-03 · active

- **What it does:** Android, iOS and macOS app for trying on-device generative models (Gemma, FunctionGemma 270M, EmbeddingGemma) with chat, audio scribe, image questions, agent skills and benchmarking, running on LiteRT-LM.
- **Good at:** Quickest way to see what a phone can run; good demos of small function-calling models.
- **Weak at:** Labelled an experimental beta; Android without Google Play needs a side-loaded APK.
- **What people say:** One commenter uses it on an M1 Max to try the smaller Gemma models, though the QAT variants were missing at the time. Another used a 2.5 GB Gemma 4 build offline on a long flight and found its answers useful, and a third says the latest version works well.
- **Links:** [Repo](https://github.com/google-ai-edge/gallery)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48986384) · [2](https://news.ycombinator.com/item?id=48985020) · [3](https://news.ycombinator.com/item?id=48028641)
- **Popularity:** 25,559 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49532931) · [2](https://github.com/google-ai-edge/gallery/issues/280) · [3](https://github.com/google-ai-edge/gallery/issues/64)

### LiteRT-LM

**library** · by Google AI Edge · needs about 1 GB of memory (estimate) · runs on phone, cpu, npu, browser · licence: Apache-2.0 · released 2025-04 · active

- **What it does:** Cross-platform runtime for language-model pipelines on Android, iOS, web, desktop and IoT with GPU and NPU backends (Qualcomm, MediaTek, Google Tensor) and multimodal inputs; Gemma family, Llama, Phi-4 and Qwen bundles.
- **Good at:** Official route for Gemma on phones with first-party NPU support; stable Python, Kotlin and C++ APIs.
- **Weak at:** Swift and JavaScript APIs are early preview; NPU handwritten components are off by default; NPU needs vendor runtime libraries on the device.
- **What people say:** Open threads report Gemma 3 NPU bundles losing every prefill chunk after the first on Qualcomm and Intel NPUs (Gemma 4 fine), and an iOS GPU float16 bug that duplicates digits at a few thousand tokens of context unless float32 or CPU is used.
- **Links:** [Repo](https://github.com/google-ai-edge/LiteRT-LM) · [Home](https://developers.google.com/edge/litert/next/litert_lm_npu)
- **Discussion:** [1](https://github.com/google-ai-edge/LiteRT-LM/issues/3508) · [2](https://github.com/google-ai-edge/LiteRT-LM/issues/3913)
- **Popularity:** 6,982 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50482633) · [2](https://news.ycombinator.com/item?id=49435608) · [3](https://news.ycombinator.com/item?id=49157339) · [4](https://github.com/google-ai-edge/LiteRT-LM/issues/3165)

### MLC LLM

**library** · by MLC AI (community, CMU and others) · needs about 2 GB of memory (estimate) · runs on phone, nvidia, amd, apple, browser · licence: Apache-2.0 · released 2023-04 · maintained

- **What it does:** ML-compiler-based deployment engine that builds models for CUDA, ROCm, Vulkan, Metal, OpenCL (Adreno, Mali) and WebGPU with an OpenAI-compatible MLCEngine for REST, Python, JS, iOS and Android.
- **Good at:** One compile pipeline from browser WebGPU to Android and iOS.
- **Weak at:** Per-model compile and prebuilt-weight steps; the project's early survey and build-error threads show friction for new models; no NPU delegate listed in its support table.
- **What people say:** The most-commented threads are an early hardware and speed survey plus Android build and model-request issues, suggesting a steep setup curve.
- **Links:** [Repo](https://github.com/mlc-ai/mlc-llm)
- **Discussion:** [1](https://github.com/mlc-ai/mlc-llm/issues/15)
- **Popularity:** 23,495 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “MLC LLM is a machine learning compiler and high-performance deployment engine for large language models.” [source](https://github.com/mlc-ai/mlc-llm)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49547311) · [2](https://news.ycombinator.com/item?id=45169122) · [3](https://news.ycombinator.com/item?id=44840825) · [4](https://news.ycombinator.com/item?id=42501857)

### mllm

**library** · by UbiquitousLearning (academic) · needs about 1 GB of memory (estimate) · runs on phone, cpu, npu, nvidia · licence: MIT · released 2023-08 · active

- **What it does:** Inference engine for multimodal LLMs on mobile and edge with a Python-like eager API, quantisation and a Qualcomm QNN NPU path (full-graph ahead-of-time mode added in 2026); tested on Snapdragon 8 Elite phones.
- **Good at:** Research-grade NPU execution of small Qwen models on Snapdragon.
- **Weak at:** NPU model list is narrow compared with the CPU list and you must install the proprietary QNN SDK yourself; v1 is being retired for v2.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/UbiquitousLearning/mllm)
- **Popularity:** 1,652 GitHub stars · licence on record: MIT

### MNN and MNN-LLM

**library** · by Alibaba · needs about 0.5 GB of memory (estimate) · runs on phone, cpu, nvidia, apple, npu · licence: Apache-2.0 · released 2019-04 · active

- **What it does:** Lightweight inference engine used in many Alibaba apps; MNN-LLM runs Qwen, Llama and others on phones with OpenCL, Metal, Vulkan, CUDA and NPU backends (Core ML, Qualcomm QNN and Hexagon, MediaTek NeuroPilot); includes the MNN Chat Android and iOS apps and a 300M mobile model.
- **Good at:** Mature mobile engine with wide NPU coverage and ready chat apps.
- **Weak at:** Several NPU backends are flagged buggy or unoptimised; community discussion is mostly in Chinese.
- **Research note (no link, unverified):** Its tracker's top threads are older build and Vulkan accuracy questions, many in Chinese; the research read no recent LLM-specific user threads.
- **Links:** [Repo](https://github.com/alibaba/MNN)
- **Popularity:** 16,694 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “MNN is a highly efficient and lightweight deep learning framework.” [source](https://github.com/alibaba/MNN)
- **Discussions that name it:** [1](https://github.com/alibaba/MNN/issues/2433) · [2](https://github.com/alibaba/MNN/issues/2424)

### PocketPal AI

**tool-app** · by community (Asghar Ghorbani) · needs about 2 GB of memory (estimate) · runs on phone, npu · licence: MIT (store builds offer an optional one-time paid Plus unlock for hands-free voice and the local API server) · released 2024-08 · active

- **What it does:** React Native phone app that runs GGUF models through llama.cpp (llama.rn), Whisper speech input and on-device TTS voices, with Hugging Face search, benchmarks and optional Qualcomm Hexagon or Apple Neural Engine use on supported devices.
- **Good at:** Free, open, easiest way to run GGUF models on iOS and Android.
- **Weak at:** Model choice limited by phone memory; web search and remote servers send data off-device when switched on.
- **What people say:** One commenter calls PocketPal AI a really good app on Android and iOS for running Hugging Face models, and suggests it as a GUI option for people who do not want to use a terminal. Another lists it among established alternatives to a newer phone app.
- **Links:** [Repo](https://github.com/a-ghorbani/pocketpal-ai)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44805797) · [2](https://news.ycombinator.com/item?id=49532931)
- **Popularity:** 9,992 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47653770) · [2](https://news.ycombinator.com/item?id=47022047) · [3](https://news.ycombinator.com/item?id=44903099) · [4](https://news.ycombinator.com/item?id=41946812) · [5](https://github.com/a-ghorbani/pocketpal-ai/issues/55)

## Where to watch

- google-ai-edge/LiteRT-LM
- pytorch/executorch
- qualcomm/GenieX
- alibaba/MNN
- r/LocalLLaMA and r/androidapps
- Qualcomm AI Hub
