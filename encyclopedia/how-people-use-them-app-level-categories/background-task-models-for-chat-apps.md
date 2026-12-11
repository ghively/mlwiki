# Background task models for chat apps

*Family: [How people use them (app-level categories)](README.md) · 13 entries · maturity: mature · researched 2026-12-02*

A small fast model that silently writes chat titles, tags, follow-up suggestions, autocomplete and search queries so the main chat model is not interrupted.

**Uses:** Open WebUI title, tag and follow-up generation; LibreChat conversation titles; Coding-agent session titles via a small_model setting; Search and retrieval query rewriting

## State of play

Chat front ends route housekeeping calls to a separate task model: Open WebUI has TASK_MODEL and TASK_MODEL_EXTERNAL, LibreChat has titleModel, and some coding agents have a small_model setting. Documentation and maintainers consistently advise a small, fast, non-reasoning model; reasoning models burn their token budget on thinking, return cut-off titles, or break JSON extraction with think tags. Common picks are Qwen3 0.6B to 1.7B, Gemma 3 1B or 270M, Granite 4 micro, Llama 3.2 1B and SmolLM3. Purpose-built title models are tiny (a few MB) but English only. The main user pain is single-model setups where the title call evicts or recomputes the main model's cache.

## What's still missing

There is no widely adopted open model trained specifically for chat titles, tags and follow-ups with a documented licence and multilingual coverage; most users repurpose general 0.3-1B instruct models, and thinking-mode leakage is the persistent failure.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Gemma 3 270M and 1B](#gemma-3-270m-and-1b) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | Gemma terms of use (gated on Hugging Face) | active |
| [Gemma 4 E2B / E4B](#gemma-4-e2b--e4b) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 | active |
| [Granite 4.0 Micro and H-Tiny](#granite-40-micro-and-h-tiny) | neural-model | 2.2 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [LFM2.5 350M](#lfm25-350m) | neural-model | 0.3 GB | ≤16 GB | cpu, apple, phone, nvidia | LFM Open License v1.0 (not a plain OSI licence) | active |
| [LFM3 1.7B](#lfm3-17b) | neural-model | 1.5 GB | ≤16 GB | cpu, phone, apple | LFM Open License (HF tag "other") | active |
| [LibreChat titleModel](#librechat-titlemodel) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT (per project; not re-checked) | active |
| [Llama 3.2 1B Instruct](#llama-32-1b-instruct) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | Llama 3.2 community licence (gated) | maintained |
| [Open WebUI task model](#open-webui-task-model) | tool-app | ? | ? | cpu, nvidia, amd, apple | Open WebUI License (BSD-3-Clause based with a branding-preservation clause since 2025) | active |
| [OpenCode small_model](#opencode-small_model) | tool-app | ? | ? | cpu, nvidia, amd, apple | open source (check repo) | active |
| [Qwen3 0.6B and 1.7B](#qwen3-06b-and-17b) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | Apache-2.0 | active |
| [Qwen3.5 0.8B](#qwen35-08b) | neural-model | 0.7 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | Apache-2.0 | active |
| [SmolLM3 3B](#smollm3-3b) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Titler (v2 and v1.5)](#titler-v2-and-v15) | neural-model | 30 MB | ≤16 GB | cpu, browser | dual MIT or Apache-2.0 (code and models) | active |

## Entries

### Gemma 3 270M and 1B

**neural-model** · by Google · 270M and 1B params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: Gemma terms of use (gated on Hugging Face) · released 2025-08 · active

- **What it does:** Very small Gemma instruct models with QAT GGUF builds, suited to fine-tuning narrow tasks like titles.
- **Good at:** Fast on CPU; the 270M is among the smallest usable general instruct models.
- **Weak at:** Gated licence terms; 270M is weak outside narrow, fine-tuned tasks.
- **What people say:** A commenter in an Open WebUI thread cited gemma3 1B as the kind of small fast non-reasoning model the docs recommend for task work.
- **Links:** [Hugging Face](https://huggingface.co/google/gemma-3-270m-it)
- **Family** (as declared on Hugging Face): fine-tuned from [Gemma 3 270M](../tiny-tinyml-on-device/tiny-language-models-100-600m.md#gemma-3-270m); others here built on it: [FoodExtract Gemma-3-270M](../long-tail-domains/ingredient-parsing.md#foodextract-gemma-3-270m), [git-diff-to-commit (Gemma 3 270M)](../mid-size-single-job-llms/commit-message-and-pr-review-models.md#git-diff-to-commit-gemma-3-270m)
- **Discussion:** [1](https://github.com/open-webui/open-webui/issues/24159)
- **Popularity:** 743 Hugging Face likes · 29,902 recent downloads · licence on record: gemma

### Gemma 4 E2B / E4B

**neural-model** · by Google · E2B ~2B effective, E4B ~4B effective params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 · released 2026-03 · active

- **What it does:** Edge-sized Gemma 4 models, both with multimodal input; LiteRT-LM and GGUF builds are widely downloaded (E4B and E2B each several million downloads) and make good title and tag models.
- **Good at:** Strong instruction following for its size; Apache licence.
- **Weak at:** Thinking mode must be handled for short utility prompts.
- **What people say:** Users recommend the Gemma 4 E2B and E4B models as small local options for simple tasks with clear instructions, and one reports they are stronger than Gemini Nano-based options. The E2B and E4B also accept audio, with an MLX transcription recipe limited to about 30 seconds per clip.
- **Links:** [Hugging Face](https://huggingface.co/google/gemma-4-E4B-it)
- **Family** (as declared on Hugging Face): fine-tuned from [google/gemma-4-E4B](https://huggingface.co/google/gemma-4-E4B); others here built on it: [OpenVINO model hub on Hugging Face (LLMs, Whisper, Kokoro, rerankers as -ov repos)](../ecosystems-hubs-catalogs/intel-geti-and-openvino-open-model-zoo.md#openvino-model-hub-on-hugging-face-llms-whisper-kokoro-rerankers-as--ov-repos), [Gemma-4-E4B Godot (bekoozkan)](../mid-size-single-job-llms/engine-verified-language-coders.md#gemma-4-e4b-godot-bekoozkan), [HeliosLM HDL E4B](../mid-size-single-job-llms/hardware-description-verilog-rtl-coders.md#helioslm-hdl-e4b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50610756) · [2](https://news.ycombinator.com/item?id=48275240) · [3](https://news.ycombinator.com/item?id=47919278) · [4](https://news.ycombinator.com/item?id=49329901)
- **Popularity:** 1,984 Hugging Face likes · 3,782,915 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “They are well-suited for reasoning, agentic workflows, coding, and multimodal understanding.” [source](https://huggingface.co/google/gemma-4-E4B-it)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48816443) · [2](https://news.ycombinator.com/item?id=49017798)

### Granite 4.0 Micro and H-Tiny

**neural-model** · by IBM · 3.4B dense (Micro) and about 6.9B hybrid MoE (H-Tiny) params · needs about 2.2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-10 · active

- **What it does:** Enterprise-tuned small models with strong instruction following and tool calling used for background tasks.
- **Good at:** Apache-2.0, structured output, long context in the hybrid versions.
- **Weak at:** Larger than 0.6B-class task models so slower for per-message calls.
- **What people say:** Users ask why the dense Granite 4.0 Micro reports the GraniteMoeHybridForCausalLM architecture, and report that optimized runtimes such as exllamav2 reject that name. The maintainer agrees the name is confusing for the dense variants.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-4.0-micro)
- **Discussion:** [1](https://huggingface.co/ibm-granite/granite-4.0-micro/discussions/4)
- **Popularity:** 275 Hugging Face likes · 19,441 recent downloads · licence on record: apache-2.0

### LFM2.5 350M

**neural-model** · by Liquid AI · 0.35B params · needs about 0.3 GB of memory (estimate) · runs on cpu, apple, phone, nvidia · licence: LFM Open License v1.0 (not a plain OSI licence) · released 2026 · active

- **What it does:** Edge-oriented hybrid small model with multilingual support (English, Arabic, Chinese, French, German, Japanese, Korean, Spanish, Portuguese) and GGUF builds.
- **Good at:** Very small footprint with broad languages.
- **Weak at:** Custom licence; fine-tunes of the earlier LFM2 350M are used for chat titles.
- **What people say:** One user found it works far better than FunctionGemma for them, though their praise centred on the 230M sibling.
- **Links:** [Hugging Face](https://huggingface.co/LiquidAI/LFM2.5-350M)
- **Family** (as declared on Hugging Face): fine-tuned from [LiquidAI/LFM2.5-350M-Base](https://huggingface.co/LiquidAI/LFM2.5-350M-Base); others here built on it: [LFM2.5-350M ONNX](../ecosystems-hubs-catalogs/browser-runtimes-webllm-transformers-js-litert-lm.md#lfm25-350m-onnx)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49568989)
- **Popularity:** 450 Hugging Face likes · 79,165 recent downloads · licence on record: other

### LFM3 1.7B

**neural-model** · by Liquid AI · 1.7B params · needs about 1.5 GB of memory (estimate) · runs on cpu, phone, apple · licence: LFM Open License (HF tag "other") · released 2026-10 · active

- **What it does:** Liquid AI third-generation edge model with MLX, ONNX and GGUF builds, plus VL, Audio and Omni 2B siblings.
- **Good at:** Fast on CPU and phones.
- **Weak at:** Custom licence with revenue limits to check.
- **What people say:** Users point to it as a strong small text model and pair it with the LFM3 audio model for meeting transcripts and action items. One user got a simple factual answer wrong, attributed it to quantization, and found the VL-2B sibling better on that test.
- **Links:** [Hugging Face](https://huggingface.co/LiquidAI/LFM3-1.7B-MLX-4bit)
- **Family** (as declared on Hugging Face): quantized from [LFM3 family (1.7B, VL-2B, Audio-2B, Omni-2B)](../ecosystems-hubs-catalogs/ollama-library.md#lfm3-family-17b-vl-2b-audio-2b-omni-2b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50440552) · [2](https://news.ycombinator.com/item?id=50266953) · [3](https://news.ycombinator.com/item?id=50265767)
- **Popularity:** 25 Hugging Face likes · 11,034 recent downloads · licence on record: other

### LibreChat titleModel

**tool-app** · by LibreChat (danny-avila) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT (per project; not re-checked) · released 2023 · active

- **What it does:** Per-endpoint titleConvo, titleModel, titleMethod (completion or structured) and titlePrompt settings so a cheap model writes conversation titles.
- **Good at:** Explicit per-endpoint control with a custom prompt.
- **Weak at:** Docs give no model recommendation; examples use small cloud models; titles only, not tags or follow-ups.
- **What people say:** Few local-model threads in the discussion list; the visible title bug thread was about OpenRouter.
- **Links:** [Home](https://www.librechat.ai/docs/configuration/librechat_yaml/object_structure/custom_endpoint)
- **Discussion:** [1](https://github.com/danny-avila/LibreChat/discussions?discussions_q=titleModel)

### Llama 3.2 1B Instruct

**neural-model** · by Meta · 1.2B params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: Llama 3.2 community licence (gated) · released 2024-09 · maintained

- **What it does:** Older small instruct model still used by many as a default task model because it is in every runtime.
- **Good at:** Universal support and tiny footprint.
- **Weak at:** Gated custom licence and weaker than newer Qwen3 and Gemma 3 at the same size.
- **What people say:** Used as a draft model for speculative decoding with a large Llama, with no visible quality loss. Others fine-tune it with LoRA for function calling, and one found a browser build with a q4f16 quantization gave less coherent answers than a hosted run.
- **Links:** [Hugging Face](https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct)
- **Family** (as declared on Hugging Face): others here built on it: [BrickGPT](../generation-image-3d-animation/voxel-and-brick-models.md#brickgpt), [Skywork-Reward-V2 (0.6B and 1B models)](../agents-safety/ensembles-voting-and-mixture-of-agents-with-small-models.md#skywork-reward-v2-06b-and-1b-models), [llama-midi (dx2102)](../generation-video-music-sound/text-to-midi-and-symbolic-music.md#llama-midi-dx2102), [Regex-AI-Llama-3.2-1B](../documents-text/text-to-regex-and-spreadsheet-formula-generation.md#regex-ai-llama-32-1b), [Fine-tuned small LLMs for stance (Llama-3.2-1B stance fine-tunes)](../documents-text/stance-detection-and-argument-mining.md#fine-tuned-small-llms-for-stance-llama-32-1b-stance-fine-tunes)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46460724) · [2](https://news.ycombinator.com/item?id=44116419) · [3](https://news.ycombinator.com/item?id=44770815)
- **Popularity:** 2,049 Hugging Face likes · 1,412,466 recent downloads · licence on record: llama3.2

### Open WebUI task model

**tool-app** · by Open WebUI · n/a (any small model) params · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Open WebUI License (BSD-3-Clause based with a branding-preservation clause since 2025) · released 2024 · active

- **What it does:** TASK_MODEL (Ollama) and TASK_MODEL_EXTERNAL (OpenAI-compatible) pick the model for titles, tags, follow-ups, autocomplete and search or retrieval query generation; built-in prompts see only the last few messages, truncated to 1,000 characters.
- **Good at:** Clean separation of chat model and background model; each task can be switched off.
- **Weak at:** Reasoning models as task models return cut-off titles or break RAG query JSON; title calls miss the chat KV cache; a disabled model silently drops out as task model.
- **What people say:** Maintainers say reasoning models are generally not recommended as task models; a commenter said the docs recommend a small fast non-reasoning model such as gemma3 1B; one user runs a small static model on a separate server with caching off and reasoning disabled for titles and tags.
- **Links:** [Repo](https://github.com/open-webui/open-webui) · [Home](https://docs.openwebui.com/reference/env-configuration)
- **Discussion:** [1](https://github.com/open-webui/open-webui/issues/24159) · [2](https://github.com/open-webui/open-webui/issues/21888) · [3](https://github.com/open-webui/open-webui/discussions/25017) · [4](https://github.com/open-webui/open-webui/issues/16236)
- **Popularity:** 160,100 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42810807) · [2](https://news.ycombinator.com/item?id=39412058)

### OpenCode small_model

**tool-app** · by OpenCode (sst/anomalyco) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: open source (check repo) · released 2025 · active

- **What it does:** A separate small-model setting that a Hacker News user said routes session-title generation to their own local model instead of a default external one.
- **Good at:** Keeps background calls on a local model.
- **Weak at:** The config page read did not document the option, so verify in the schema; without it titles may go to an external model.
- **What people say:** One commenter found chat titles still worked with their llama.cpp server off and traced it to an external default; setting small_model fixed it.
- **Links:** [Home](https://opencode.ai/docs/config/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47467464)

### Qwen3 0.6B and 1.7B

**neural-model** · by Alibaba (Qwen) · 0.6B (0.75B counted) and 1.7B (2.0B counted) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: Apache-2.0 · released 2025-04 · active

- **What it does:** Tiny dense models with an optional thinking mode that serve as default task models for titles and tags.
- **Good at:** Cheap, fast, Apache-2.0, widely packaged in Ollama and llama.cpp.
- **Weak at:** Thinking mode must be off for task use; the 0.5B Qwen2.5 was called too weak for large system prompts in an Open WebUI thread.
- **What people say:** Common recommendation for task models; reasoning-enabled Qwen variants cause think-tag problems in query generation.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-0.6B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3-0.6B-Base](https://huggingface.co/Qwen/Qwen3-0.6B-Base); others here built on it: [LittleLamb 0.3B Tool-Calling](../agents-safety/tool-function-calling-small-llms.md#littlelamb-03b-tool-calling), [NobodyWho](../robotics-games-simulation/npc-dialogue-fine-tunes.md#nobodywho), [Qwen3Guard-Gen (0.6B / 4B / 8B)](../agents-safety/safety-and-content-moderation-guards.md#qwen3guard-gen-06b--4b--8b), [Qwen3Guard-Stream (0.6B / 4B / 8B)](../agents-safety/safety-and-content-moderation-guards.md#qwen3guard-stream-06b--4b--8b), [Skywork-Reward-V2-Qwen3-0.6B](../agents-safety/judges-and-reward-models.md#skywork-reward-v2-qwen3-06b), [Tencent Yuanbao Reranker (0.4B to 8B)](../retrieval-embeddings/rerankers.md#tencent-yuanbao-reranker-04b-to-8b) and 13 more
- **Discussion:** [1](https://github.com/open-webui/open-webui/issues/16236) · [2](https://github.com/open-webui/open-webui/issues/21888)
- **Popularity:** 1,843 Hugging Face likes · 12,643,068 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44083027)

### Qwen3.5 0.8B

**neural-model** · by Alibaba (Qwen) · 0.8B params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: Apache-2.0 · released 2026-03 · active

- **What it does:** Newest small Qwen with image input that can double as a vision-capable task model.
- **Good at:** Small multimodal model under Apache-2.0.
- **Weak at:** Thinking behaviour must be controlled for task use.
- **What people say:** Users find it very usable for small-model experiments, but one reports it hallucinated confidently on a simple factual question even with a verify prompt. Another ran it on the integrated GPU of an old thin-client PC at a slow speed and found no agentic task for it.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3.5-0.8B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3.5-0.8B-Base](https://huggingface.co/Qwen/Qwen3.5-0.8B-Base); others here built on it: [OvisOCR3](../documents-text/document-ocr-and-parsing-small-vlms.md#ovisocr3), [Holo3.1 (0.8B, 4B, 9B)](../agents-safety/gui-action-and-computer-use-agent-models-ui-tars-fara-holo-ui-venus-ma.md#holo31-08b-4b-9b), [Hindsight (agent memory system) and hs-decide-1-flash](../agents-safety/memory-extraction-and-query-expansion.md#hindsight-agent-memory-system-and-hs-decide-1-flash), [Umless-Lite-0.8B (and Umless app)](../how-people-use-them-app-level-categories/dictation-transcript-clean-up-and-rewrite-models.md#umless-lite-08b-and-umless-app), [ColQwen3.5-0.8B / 2B Embedding (leo-vnuuet)](../retrieval-embeddings/visual-document-retrieval.md#colqwen35-08b--2b-embedding-leo-vnuuet), [vLLM Semantic Router d3 decision models (d3-edge, d3-lite, d3-nano, d3-mini)](../documents-text/zero-shot-and-few-shot-text-classification.md#vllm-semantic-router-d3-decision-models-d3-edge-d3-lite-d3-nano-d3-mini)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50681419) · [2](https://news.ycombinator.com/item?id=50471963)
- **Popularity:** 861 Hugging Face likes · 1,811,347 recent downloads · licence on record: apache-2.0

### SmolLM3 3B

**neural-model** · by Hugging Face · 3B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-07 · active

- **What it does:** Open small multilingual model with dual-mode reasoning, one of the options for local background tasks.
- **Good at:** Fully open, Apache-2.0, six or more languages.
- **Weak at:** Larger than titling needs; reasoning mode needs to be off.
- **What people say:** Users like its dual reasoning and non-reasoning modes, and one ran it on an iPhone with speech input and output. Its chat template needed fixes for llama.cpp, and one fine-tuner reports that training it takes a lot of GPU memory.
- **Links:** [Hugging Face](https://huggingface.co/HuggingFaceTB/SmolLM3-3B)
- **Family** (as declared on Hugging Face): fine-tuned from [HuggingFaceTB/SmolLM3-3B-Base](https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45201174) · [2](https://news.ycombinator.com/item?id=44504715) · [3](https://news.ycombinator.com/item?id=44501814) · [4](https://news.ycombinator.com/item?id=46351354)
- **Popularity:** 1,086 Hugging Face likes · 142,179 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44507822)

### Titler (v2 and v1.5)

**neural-model** · by community (Cyronius) · 5.84M (v2, Llama-style) and 7.61M (v1.5, T5) params · needs about 30 MB of memory (estimate) · runs on cpu, browser · licence: dual MIT or Apache-2.0 (code and models) · released 2026-10 · active

- **What it does:** A 4 MB distilled model that turns the first prompt into a 3 to 8 word title; v2 is a Llama GGUF run through a small engine with beam search and clean-up, English only.
- **Good at:** Milliseconds on CPU with about 25 MB of memory; runs in WebAssembly; deterministic output.
- **Weak at:** English only, reads about the first 1,000 characters, titles only; LM Studio and Ollama do not run the v1.5 T5 model correctly.
- **Research note (no link, unverified):** The author says v2 title wins about two-thirds of pairs against v1.5.
- **Links:** [Hugging Face](https://huggingface.co/Cyronius/titler) · [Repo](https://github.com/Cyronius/model-experiments/tree/main/titler)
- **Popularity:** 4 GitHub stars · 3 Hugging Face likes · 1,261 recent downloads · licence on record: apache-2.0

## Where to watch

- docs.openwebui.com env-configuration changelog
- github.com/open-webui/open-webui issues labelled task model
- huggingface.co/LiquidAI and huggingface.co/Qwen small models
- r/OpenWebUI and r/LocalLLaMA
