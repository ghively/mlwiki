# Local VLM runtimes and image-token budgeting (mmproj, ubatch, vision flags)

*Family: [Runtimes, tooling & serving](README.md) · 18 entries · maturity: moving-fast · researched 2026-12-02*

Run a vision-language model on your own machine, which needs a projector file (mmproj) plus runtime settings that decide how many tokens each image costs.

**Uses:** Screenshot and photo Q&A on a home GPU or Mac; OCR and document reading with a local VLM behind an OpenAI-style API; Phone or Raspberry Pi image description; Tuning image cost against context length and VRAM

## State of play

In the llama.cpp family a vision model is two GGUF files, the language model and an mmproj projector, handled by the libmtmd sub-project, which the maintainers describe as under very heavy development. The per-image token cost is set with --image-min-tokens and --image-max-tokens, and for encoders with non-causal attention (Gemma 4) every image token has to fit in one physical micro-batch, so --ubatch-size and --batch-size must be raised to match or the server aborts. Other engines (mistral.rs, MLX-VLM, vLLM, KoboldCpp, Ollama, MNN, LiteRT-LM) expose the same trade-off through their own knobs, usually a pixel or token cap. People mostly report trial and error: a cap that works for Qwen does not carry over to Gemma, and OCR needs a high cap while captioning does not. Open problems are VRAM peaks when the vision tower and the LLM are both resident, a 2 GB tensor-copy limit on very large images in the CUDA path, and weak documentation of the flags.

## What's still missing

No single, maintained reference that maps each model to its safe image-token range and the ubatch it needs; the knowledge lives in issues and blog posts. Projector memory (vision tower residency) is rarely reported in numbers.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Gemma 3 27B IT QAT (Q4_0 GGUF)](#gemma-3-27b-it-qat-q4_0-gguf) | neural-model | 17 GB | 32 GB class | nvidia, apple, amd, cpu | Gemma terms | active |
| [Gemma 4 26B-A4B IT (UD-Q4_K_M GGUF)](#gemma-4-26b-a4b-it-ud-q4_k_m-gguf) | neural-model | 19 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Gemma 4 31B IT (Q4_K_M GGUF)](#gemma-4-31b-it-q4_k_m-gguf) | neural-model | 21 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Gemma 4 vision (E2B, E4B, 12B, 26B-A4B) with token budgets](#gemma-4-vision-e2b-e4b-12b-26b-a4b-with-token-budgets) | neural-model | 5.5 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | see model card (not verified) | active |
| [KoboldCpp](#koboldcpp) | tool-app | ? | ? | cpu, nvidia, amd, apple, phone | AGPL-3.0 | active |
| [LiteRT-LM](#litert-lm) | library | ? | ? | cpu, phone, npu, browser | Apache-2.0 | active |
| [llama-cpp-python](#llama-cpp-python) | library | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [llama.cpp multimodal (libmtmd, llama-server, llama-mtmd-cli)](#llamacpp-multimodal-libmtmd-llama-server-llama-mtmd-cli) | library | ? | ? | cpu, nvidia, amd, apple, phone | MIT | active |
| [MiniCPM-V](#minicpm-v) | neural-model | ? | ? | cpu, nvidia, apple, phone, npu | Apache-2.0 | active |
| [mistral.rs](#mistralrs) | library | ? | ? | cpu, nvidia, apple | MIT | active |
| [MLC LLM](#mlc-llm) | library | ? | ? | cpu, nvidia, amd, apple, phone, browser | Apache-2.0 | maintained |
| [MLX-VLM](#mlx-vlm) | library | ? | ? | apple, nvidia | MIT | active |
| [MNN and MNN Chat](#mnn-and-mnn-chat) | library | ? | ? | cpu, phone, nvidia, apple, npu | Apache-2.0 | active |
| [Ollama](#ollama) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [PrismML Bonsai-demo vision setup](#prismml-bonsai-demo-vision-setup) | tool-app | ? | ? | cpu, nvidia, amd, apple | unknown | active |
| [Qwen3-VL-30B-A3B-Instruct (Q4_K_M + mmproj)](#qwen3-vl-30b-a3b-instruct-q4_k_m--mmproj) | neural-model | 21 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Qwen3-VL-32B-Instruct (Q4_K_M + mmproj)](#qwen3-vl-32b-instruct-q4_k_m--mmproj) | neural-model | 22 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [vLLM multimodal inputs](#vllm-multimodal-inputs) | library | ? | ? | nvidia, amd | Apache-2.0 | active |

## Entries

### Gemma 3 27B IT QAT (Q4_0 GGUF)

**neural-model** · by Google · 27B params · needs about 17 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Gemma terms · released 2025-04 · active

- **What it does:** Quantisation-aware-trained 27B VLM; Q4_0 GGUF is 15.6 GB, ~17 GB with mmproj and context.
- **Good at:** QAT keeps quality at Q4; fits a 24 GB GPU with room.
- **Weak at:** Gemma licence terms, not OSI open.
- **What people say:** One commenter likes it for README generation. In an MLX speed comparison on Apple silicon it ran noticeably slower than the other models listed.
- **Links:** [Hugging Face](https://huggingface.co/bartowski/google_gemma-3-27b-it-qat-GGUF)
- **Family** (as declared on Hugging Face): quantized from [google/gemma-3-27b-it-qat-q4_0-unquantized](https://huggingface.co/google/gemma-3-27b-it-qat-q4_0-unquantized)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45778011) · [2](https://news.ycombinator.com/item?id=45775449)
- **Popularity:** 37 Hugging Face likes · 29,980 recent downloads · licence on record: gemma

### Gemma 4 26B-A4B IT (UD-Q4_K_M GGUF)

**neural-model** · by Google · 26B MoE (4B active) params · needs about 19 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** MoE Gemma 4; UD-Q4_K_M GGUF is 16.9 GB, ~19 GB with context.
- **Good at:** Fast MoE on 24 GB GPUs; fits with long context.
- **Weak at:** Quantising KV cache can disable MTP speculative decoding.
- **What people say:** One commenter uses it as a daily driver on a 16 GB RTX 4080, valuing its speed as a mixture-of-experts model. On a RISC-V single-board computer another reports that it runs slowly but efficiently, at low power.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/gemma-4-26B-A4B-it-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Gemma 4 26B-A4B-it (UD-Q4_K_M)](../mid-size-single-job-llms/small-coding-agents.md#gemma-4-26b-a4b-it-ud-q4_k_m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50337615) · [2](https://news.ycombinator.com/item?id=49151178)
- **Popularity:** 1,344 Hugging Face likes · 5,271,584 recent downloads · licence on record: apache-2.0

### Gemma 4 31B IT (Q4_K_M GGUF)

**neural-model** · by Google · 31B params · needs about 21 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** Dense Gemma 4 multimodal model; 18.3 GB Q4_K_M GGUF.
- **Good at:** Strong dense model for 24 GB GPUs and 32 GB Macs.
- **Weak at:** Needs a runtime build that supports Gemma 4 and its MTP drafter correctly.
- **What people say:** One commenter used it for a camera task at very low cost, but found it missed distant objects at lower resolution, which pushed the setup to costlier settings. Another reports slow generation on an M1 Max laptop, and a third points to a possible chat-template problem.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/gemma-4-31B-it-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Gemma 4 31B-it (Q4_K_M)](../mid-size-single-job-llms/small-coding-agents.md#gemma-4-31b-it-q4_k_m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49527182) · [2](https://news.ycombinator.com/item?id=49100850) · [3](https://news.ycombinator.com/item?id=48727874)
- **Popularity:** 694 Hugging Face likes · 561,565 recent downloads · licence on record: apache-2.0

### Gemma 4 vision (E2B, E4B, 12B, 26B-A4B) with token budgets

**neural-model** · by Google · E2B / E4B / 12B / 26B-A4B / 31B params · needs about 5.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: see model card (not verified) · released 2026 · active

- **What it does:** A family of multimodal models whose visual token budget per image is selectable (70, 140, 280, 560 or 1120); E2B, E4B and 12B also take audio. Run in llama.cpp with a separate mmproj file.
- **Good at:** Low budgets suit captioning and video; 560 or 1120 suit OCR and document parsing. E4B at 4-bit is quoted at roughly 5.5 to 6 GB of total memory.
- **Weak at:** Budgets above 1120 are not supported; the large budgets need a matching ubatch and batch size in llama.cpp (2048 reported to work), or the runtime aborts.
- **What people say:** A community write-up says the Qwen 3.5 image settings did not transfer to Gemma 4 and the missing ubatch setting was the cause of the crash. Unsloth's guide recommends putting image content before text and using a high visual budget for OCR.
- **Links:** [Home](https://unsloth.ai/docs/models/gemma-4)
- **Discussion:** [1](https://dev.to/someoddcodeguy/a-quick-note-on-gemma-4-image-settings-in-llamacpp-39ng) · [2](https://github.com/ggml-org/llama.cpp/issues/21461)

### KoboldCpp

**tool-app** · by community (LostRuins) · memory need unknown · runs on cpu, nvidia, amd, apple, phone · licence: AGPL-3.0 · released 2023 · active

- **What it does:** A single-executable llama.cpp fork with a bundled web UI; vision works by loading an MMProj file in the launcher or passing --mmproj.
- **Good at:** Zero-install use on Windows, Linux and Apple Silicon, with Termux and Raspberry Pi source builds.
- **Weak at:** Image token settings are not documented on the README page; you need the matching projector for the model.
- **What people say:** Commenters are generally positive about the wider ecosystem. One likes koboldcpp with its koboldlite front end and its presets for text, voice, music and images, though with a jack-of-all-trades risk. Another reports that a model needed prodding before it would use the web search being tested in KoboldCPP.
- **Links:** [Repo](https://github.com/LostRuins/koboldcpp)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50252072) · [2](https://news.ycombinator.com/item?id=49732549)
- **Popularity:** 12,442 GitHub stars · licence on record: AGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “KoboldCpp is free and open-source software for running GGUF large language models (LLMs) on your own computer.” [source](https://github.com/LostRuins/koboldcpp)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Chat with an AI assistant, write stories, roleplay, or connect other apps to a local API.” “Local text generation: Run any GGUF language model to generate text in chat, adventure, instruct, or story writing modes.” [source](https://github.com/LostRuins/koboldcpp)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50115398)

### LiteRT-LM

**library** · by Google · memory need unknown · runs on cpu, phone, npu, browser · licence: Apache-2.0 · released 2025 · active

- **What it does:** Google's on-device LLM framework with Python, Kotlin and C++ APIs, vision and audio input, tool calling, GPU and NPU acceleration and MTP speculative drafters; examples use Gemma 4 E4B and Gemma 3n E2B.
- **Good at:** Phones and Raspberry Pi-class devices with Gemma-family models.
- **Weak at:** Swift and JavaScript APIs are early preview; Python 3.10 support ends after 0.20.0.
- **What people say:** One commenter reports running a Gemma model locally on a Mac with the command-line tool and its GPU backend. Another argues that for an iOS app, MLX Swift is a better fit than generalist frameworks such as llama.cpp and LiteRT-LM.
- **Links:** [Repo](https://github.com/google-ai-edge/LiteRT-LM)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48416486) · [2](https://news.ycombinator.com/item?id=49435608)
- **Popularity:** 6,982 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50482633) · [2](https://github.com/google-ai-edge/LiteRT-LM/issues/3508) · [3](https://github.com/google-ai-edge/LiteRT-LM/issues/3913) · [4](https://github.com/google-ai-edge/LiteRT-LM/issues/3165)

### llama-cpp-python

**library** · by community (abetlen) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2023 · active

- **What it does:** Python bindings and an OpenAI-compatible server for llama.cpp. Vision works through chat handlers (LLaVA, Moondream, MiniCPM-V 2.6, Qwen2.5-VL, Gemma 4) and a generic mtmd handler for projector GGUFs.
- **Good at:** Embedding a local VLM in Python code with JSON mode and function calling.
- **Weak at:** Each vision model needs its own handler or the generic mtmd one; it follows llama.cpp rather than leading it.
- **What people say:** Commenters use llama-cpp-python for constrained generation with grammar files, for multi-model harnesses that switch models quickly, and for offline demo apps. One flags CVE-2024-34359, a remote-code-execution bug in the library's handling of crafted GGUF files, and advises checksum verification for community checkpoints.
- **Links:** [Repo](https://github.com/abetlen/llama-cpp-python)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49813156) · [2](https://news.ycombinator.com/item?id=49276630) · [3](https://news.ycombinator.com/item?id=47713340) · [4](https://news.ycombinator.com/item?id=47170009) · [5](https://news.ycombinator.com/item?id=46031464)
- **Popularity:** 10,709 GitHub stars · licence on record: MIT
- **When to use it, from the project's page** (picked by a model, not rewritten): “Text completion is available through the call and create_completion methods of the Llama class.” “The high-level API also provides a simple interface for chat completion.” [source](https://github.com/abetlen/llama-cpp-python)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46762322) · [2](https://github.com/abetlen/llama-cpp-python/issues/40) · [3](https://github.com/abetlen/llama-cpp-python/issues/714) · [4](https://github.com/abetlen/llama-cpp-python/issues/243)

### llama.cpp multimodal (libmtmd, llama-server, llama-mtmd-cli)

**library** · by ggml-org / community · memory need unknown · runs on cpu, nvidia, amd, apple, phone · licence: MIT · released 2025 · active

- **What it does:** Loads a GGUF language model plus an mmproj projector and accepts image, audio and some video input through llama-server's OpenAI-style API or the mtmd CLI. -hf downloads the projector automatically; --mmproj supplies a custom one and --no-mmproj-offload keeps it off the GPU.
- **Good at:** Widest range of supported vision models (Gemma, Qwen-VL, SmolVLM, Pixtral, InternVL, MiniCPM-V and more), runs on almost any hardware, and gives direct control over per-image token budgets.
- **Weak at:** Flags are poorly documented; non-causal vision encoders crash if the image token count exceeds ubatch; very large images can hit a 2 GB tensor-copy limit on CUDA; audio input is described as highly experimental; breaking changes are expected.
- **What people say:** A Gemma 4 user got a GGML_ASSERT abort when raising the image cap until the ubatch was raised to match, and the same flag crash was reported as a bug that was closed as not planned. Another user who hit the 2 GB copy limit on a 4K image proposed streaming vision weights, but the maintainer declined because libmtmd must stay backend-agnostic (phones, ARM).
- **Links:** [Repo](https://github.com/ggml-org/llama.cpp) · [Home](https://github.com/ggml-org/llama.cpp/blob/master/docs/multimodal.md)
- **Discussion:** [1](https://github.com/ggml-org/llama.cpp/issues/21461) · [2](https://github.com/ggml-org/llama.cpp/issues/17801) · [3](https://github.com/ggml-org/llama.cpp/discussions/13759) · [4](https://dev.to/someoddcodeguy/a-quick-note-on-gemma-4-image-settings-in-llamacpp-39ng)
- **Popularity:** 137,067 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42887126) · [2](https://news.ycombinator.com/item?id=44002109)

### MiniCPM-V

**neural-model** · by OpenBMB / ModelBest · 1B and 35B-A3B (V 4.7); 9B (o 4.5) params · memory need unknown · runs on cpu, nvidia, apple, phone, npu · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** A vision-language family designed for phones and edge chips, using 4x and 16x visual token compression so an image costs few tokens. Ships GGUF, int4, AWQ and GPTQ builds and llama.cpp and Ollama guides.
- **Good at:** Cheap per-image token cost, OCR variants (MiniCPM-OCR), and broad chip support including Rockchip.
- **Weak at:** The 35B-A3B variant will not fit 16 GB at usable quantization on most machines; the 1B variant is the practical small one.
- **What people say:** One commenter tested 13 models for generating alt-text and found MiniCPM-V reliable but prone to missing some details. Another says local vision models including MiniCPM-V seemed resistant to a basic prompt-injection test.
- **Links:** [Repo](https://github.com/OpenBMB/MiniCPM-V)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42920904) · [2](https://news.ycombinator.com/item?id=43162341)
- **Popularity:** 27,226 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49330376) · [2](https://news.ycombinator.com/item?id=48628512) · [3](https://github.com/OpenBMB/MiniCPM-V/issues/447)

### mistral.rs

**library** · by community (EricLBuehler) · memory need unknown · runs on cpu, nvidia, apple · licence: MIT · released 2024 · active

- **What it does:** A Rust inference engine with CLI, Python SDK and OpenAI-compatible server handling text, image, video and audio input, with in-situ quantization of Hugging Face weights and GGUF, GPTQ, AWQ, HQQ and FP8 support.
- **Good at:** Loading vision models straight from Hugging Face weights without a separate projector file, and Metal PagedAttention.
- **Weak at:** Large open-issue and open-PR backlog; smaller community than llama.cpp.
- **What people say:** Commenters describe mistral.rs as a full inference library written in Rust that, like llama.cpp, supports many model families and hardware backends rather than only Mistral models. Some question its name, since it does not explain the link to Mistral AI, and one says the website was unreachable when they tried it.
- **Links:** [Repo](https://github.com/EricLBuehler/mistral.rs)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46956428) · [2](https://news.ycombinator.com/item?id=46956127) · [3](https://news.ycombinator.com/item?id=43840925)
- **Popularity:** 7,890 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46956010)

### MLC LLM

**library** · by MLC AI · memory need unknown · runs on cpu, nvidia, amd, apple, phone, browser · licence: Apache-2.0 · released 2023 · maintained

- **What it does:** A compiler-based deployment engine (MLCEngine) with an OpenAI-compatible API for iOS, Android, WebGPU, Vulkan, CUDA, ROCm and Metal.
- **Good at:** Running the same model in a browser tab, on a phone GPU and on a desktop.
- **Weak at:** The repo page does not mention vision-language support, so check per model; the compile step adds friction.
- **What people say:** One commenter says it has been mostly abandoned since NVIDIA acquired OctoAI in late 2024. Another notes its catch is that models must be defined and compiled with TVM, so only listed architectures work.
- **Links:** [Repo](https://github.com/mlc-ai/mlc-llm)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49547311) · [2](https://news.ycombinator.com/item?id=42501857)
- **Popularity:** 23,495 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “MLC LLM is a machine learning compiler and high-performance deployment engine for large language models.” [source](https://github.com/mlc-ai/mlc-llm)

### MLX-VLM

**library** · by Neywa Labs / community (Blaizzy) · memory need unknown · runs on apple, nvidia · licence: MIT · released 2024 · active

- **What it does:** Runs and fine-tunes vision-language, OCR and audio models on Apple Silicon with MLX, with an OpenAI-compatible server, continuous batching, prefix caching, KV-cache quantization and speculative decoding.
- **Good at:** Mac-native VLM and OCR models (Qwen, Gemma 4, PaliGemma, Molmo, DeepSeek-OCR, PaddleOCR-VL and others) with 4-bit conversion built in.
- **Weak at:** Mac-first; an optional CUDA backend exists but is newer. Memory budgeting is up to you.
- **What people say:** Users run it on Macs with their own harnesses, and one asks how the speed of its multi-token-prediction draft setup compares with Ollama's MLX backend. Another wishes it supported audio and omni models, and another is waiting on a pending branch for a newer model.
- **Links:** [Repo](https://github.com/Blaizzy/mlx-vlm)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50013940) · [2](https://news.ycombinator.com/item?id=49373391) · [3](https://news.ycombinator.com/item?id=50264968) · [4](https://news.ycombinator.com/item?id=48999012)
- **Popularity:** 5,961 GitHub stars · licence on record: MIT

### MNN and MNN Chat

**library** · by Alibaba · memory need unknown · runs on cpu, phone, nvidia, apple, npu · licence: Apache-2.0 · released 2019 · active

- **What it does:** A lightweight inference engine behind the MNN Chat Android and iOS apps, which run local LLMs with text, image and audio input (Qwen3-VL listed), with backends for OpenCL, Vulkan, Metal, CUDA and several phone NPUs.
- **Good at:** Phone-first VLM and LLM use with a tiny runtime footprint.
- **Weak at:** Smaller English-language community; the repo page gives no token-budget guidance.
- **Links:** [Repo](https://github.com/alibaba/MNN)
- **Popularity:** 16,694 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47016560) · [2](https://github.com/alibaba/MNN/issues/2433) · [3](https://github.com/alibaba/MNN/issues/2424)

### Ollama

**tool-app** · by Ollama · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2023 · active

- **What it does:** A local model runner with a CLI and REST API and a model library; vision models such as MiniCPM-V are pulled from its library and bundle their projector.
- **Good at:** Easiest one-command start; hides the mmproj file entirely.
- **Weak at:** Hides the image-token knobs, so budgeting is harder than in llama-server; the repo page did not describe its own vision engine.
- **What people say:** Commenters are split on Ollama. Some value its ease of switching models, and one says that is the main reason they keep using it. Others dismiss it as a thin wrapper around an outdated vendored copy of llama.cpp. One reverted to an older release to get reproducible output.
- **Links:** [Repo](https://github.com/ollama/ollama)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49447305) · [2](https://news.ycombinator.com/item?id=44578802) · [3](https://news.ycombinator.com/item?id=44431010) · [4](https://news.ycombinator.com/item?id=45380609)
- **Popularity:** 188,919 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50728617) · [2](https://news.ycombinator.com/item?id=50728838) · [3](https://news.ycombinator.com/item?id=50729994)

### PrismML Bonsai-demo vision setup

**tool-app** · by PrismML · 27B (per its guide) params · memory need unknown · runs on cpu, nvidia, amd, apple · licence: unknown · released 2026 · active

- **What it does:** A demo repo whose VISION.md documents a concrete budgeting policy: roughly one token per 32x32 patch up to about 4096, a default cap of 1024 on Metal, Vulkan and CPU, uncapped on CUDA and ROCm, and an option to keep the projector in system RAM.
- **Good at:** A worked example of capping image tokens per platform and of freeing about 0.9 GiB of VRAM by running the mmproj on the CPU.
- **Weak at:** A single vendor demo, not a general runtime; the 27B model it targets is outside the 16 GB scope unless quantized hard.
- **Research note (no link, unverified):** The guide itself says OCR of small print and serial numbers degrades as the cap shrinks, and advises raising the cap or cropping to the region of interest.
- **Links:** [Repo](https://github.com/PrismML-Eng/Bonsai-demo)
- **Popularity:** 3,704 GitHub stars · licence on record: Apache-2.0

### Qwen3-VL-30B-A3B-Instruct (Q4_K_M + mmproj)

**neural-model** · by Qwen · 30B MoE (3B active) params · needs about 21 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-10 · active

- **What it does:** MoE vision-language model; 18.6 GB Q4_K_M plus mmproj.
- **Good at:** Fast VLM on 32 GB Macs.
- **Weak at:** Less accurate than the dense 32B.
- **What people say:** One commenter reports very accurate bounding-box grounding from this model, noting that its coordinates come back normalised to a 0 to 1000 range rather than pixels. Another says that under llama.cpp, on their machine, it runs about 1.5 times faster than a comparable setup.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Qwen3-VL-30B-A3B-Instruct-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen/Qwen3-VL-30B-A3B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-30B-A3B-Instruct)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46130801) · [2](https://news.ycombinator.com/item?id=46008969)
- **Popularity:** 123 Hugging Face likes · 37,886 recent downloads · licence on record: apache-2.0

### Qwen3-VL-32B-Instruct (Q4_K_M + mmproj)

**neural-model** · by Qwen · 32B params · needs about 22 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-10 · active

- **What it does:** Dense vision-language model; 19.8 GB Q4_K_M plus the mmproj projector and image-token budget.
- **Good at:** Document and screenshot understanding.
- **Weak at:** Large image budgets push it past 24 GB.
- **What people say:** Users ask whether the F32 or F16 vision projector file helps, and replies say BF16 or F16 is enough. A llama.cpp error with all projector files turned out to come from a wrong model filename, and the projector files worked once the right model was used.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Qwen3-VL-32B-Instruct-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen/Qwen3-VL-32B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct)
- **Discussion:** [1](https://huggingface.co/unsloth/Qwen3-VL-32B-Instruct-GGUF/discussions/1) · [2](https://huggingface.co/unsloth/Qwen3-VL-32B-Instruct-GGUF/discussions/2)
- **Popularity:** 31 Hugging Face likes · 28,606 recent downloads · licence on record: apache-2.0

### vLLM multimodal inputs

**library** · by vLLM project · memory need unknown · runs on nvidia, amd · licence: Apache-2.0 · released 2023 · active

- **What it does:** A GPU serving engine that bounds image cost with --limit-mm-per-prompt (for example 2 images, or 0 to switch vision off) and prunes video tokens with --video-pruning-rate.
- **Good at:** Batched serving of VLMs to many clients on a single GPU.
- **Weak at:** The docs page read does not document a direct per-image token cap; max_model_len often has to be lowered to fit smaller GPUs.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://docs.vllm.ai/en/latest/features/multimodal_inputs.html)

## Where to watch

- ggml-org/llama.cpp (tools/mtmd, issues tagged multimodal)
- r/LocalLLaMA
- Unsloth docs model pages
- mistral.rs and MLX-VLM releases
- OpenBMB and Google Gemma release notes
