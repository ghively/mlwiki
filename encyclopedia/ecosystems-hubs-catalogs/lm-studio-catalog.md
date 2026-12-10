# LM Studio catalog

*Family: [Ecosystems, hubs & catalogs](README.md) · 15 entries · maturity: mature · researched 2026-12-02*

The curated model browser inside the LM Studio desktop app, plus a public lmstudio.ai/models page of staff-picked GGUF and MLX builds with capability tags.

**Uses:** Picking a ready local LLM on Mac, Windows or Linux; Running an OpenAI-compatible local server; Local models behind coding agents and MCP clients; Headless serving with llmster and the lms CLI

## State of play

The public catalog lists 60 models on 2026-12-02: 50 local and 11 cloud (one is both), and none is tagged for embeddings. Most are chat and agent models, so the small-specialist picks are few: FunctionGemma 270M, LFM2 350M-1.2B, LFM3-VL-2B, Granite 4.1 (3B, 8B), Qwen3.5 2B-9B, Gemma 4 (5.1B-12B), Ministral 3 (3B, 8B, 14B), GLM-4.6V-Flash 9B, olmOCR 2 7B, Rnj-1 8B, ternary Bonsai 27B and Inkling 2 Mini. A growing share is cloud-only (GLM 5.4, Kimi K3.1 Pro, DeepSeek V4, Beam, Muse Spark Open), because LM Studio now sells hosted inference ('Bionic' tiers at $20 and $100 per month) next to the free local app, which is out of scope here. The app is proprietary freeware: the terms grant personal and internal-business use, and the CLI, SDKs and MLX engine are MIT. Real model discovery happens through Hugging Face search inside the app and the lmstudio-community Hub org. Recurring bug-tracker pain is GPU runtime detection (a ROCm failure after an AMD driver update left some users with zero detected GPUs).

## What's still missing

The catalog has no embedding, speech, OCR (beyond olmOCR) or classification models; specialist models must be found through Hugging Face search. Licence terms for the app itself are not a standard open licence.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Bonsai 27B (LM Studio listing)](#bonsai-27b-lm-studio-listing) | neural-model | 7 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [FunctionGemma 270M (LM Studio listing)](#functiongemma-270m-lm-studio-listing) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple, phone | Gemma terms | active |
| [Gemma 4 (E2B to 12B) in LM Studio](#gemma-4-e2b-to-12b-in-lm-studio) | neural-model | 5.2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [GLM-4.6V-Flash](#glm-46v-flash) | neural-model | 6.5 GB | ≤16 GB | nvidia, apple, cpu | MIT | maintained |
| [Granite 4.1 (3B, 8B)](#granite-41-3b-8b) | neural-model | 2.1 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Inkling 2 Mini (LM Studio listing)](#inkling-2-mini-lm-studio-listing) | neural-model | 12 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [LFM2 (350M, 700M, 1.2B)](#lfm2-350m-700m-12b) | neural-model | 0.3 GB | ≤16 GB | cpu, phone, apple, nvidia, browser | LFM Open License v1 | maintained |
| [LFM3-VL-2B](#lfm3-vl-2b) | neural-model | 1.7 GB | ≤16 GB | cpu, nvidia, apple, phone | LFM Open License v1 | active |
| [LM Studio (desktop app and llmster)](#lm-studio-desktop-app-and-llmster) | tool-app | ? | ? | cpu, nvidia, amd, apple | Proprietary freeware: licence for personal and internal business use, no source; hosted cloud tiers are paid | active |
| [LM Studio mlx-engine](#lm-studio-mlx-engine) | library | ? | ? | apple | MIT | active |
| [lms CLI and LM Studio SDKs](#lms-cli-and-lm-studio-sdks) | library | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [Ministral 3 (3B, 8B, 14B)](#ministral-3-3b-8b-14b) | neural-model | 2.5 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 | maintained |
| [olmOCR 2 (7B)](#olmocr-2-7b) | neural-model | 6 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [Qwen3.5 (2B, 4B, 9B) in LM Studio](#qwen35-2b-4b-9b-in-lm-studio) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Rnj-1 (8B)](#rnj-1-8b) | neural-model | 5.5 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | maintained |

## Entries

### Bonsai 27B (LM Studio listing)

**neural-model** · by Prism ML · 27B (1-bit and ternary) params · needs about 7 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-09 · active

- **What it does:** A 27B vision, reasoning and tool-use model in 1-bit and ternary weights.
- **Good at:** About 804 thousand LM Studio downloads, the highest of any local model in the catalog after Qwen3.8; the ternary 27B package is 8.3 GB on Ollama.
- **Weak at:** Needs the LM Studio runtime that supports the low-bit format.
- **What people say:** Users running Bonsai 2 27B on 16GB Macs report it fits with around 100k context, but it is slow, roughly 4-8 tok/s. They call it almost usable for coding assistants and better suited to async workflows. Others say it runs in about 8.5GB on a MacBook Air M3, and one notes it seems to struggle on long-horizon benchmarks.
- **Links:** [Hugging Face](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF) · [Home](https://lmstudio.ai/models)
- **Family** (as declared on Hugging Face): quantized from [Qwen3.8-27B](../mid-size-single-job-llms/mid-size-vision-language-models.md#qwen38-27b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50622180) · [2](https://news.ycombinator.com/item?id=50622057) · [3](https://news.ycombinator.com/item?id=50620674)
- **Popularity:** 1,168 Hugging Face likes · 962,541 recent downloads · licence on record: apache-2.0

### FunctionGemma 270M (LM Studio listing)

**neural-model** · by Google · 270M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Gemma terms · released 2025-12 · active

- **What it does:** The smallest model in the catalog and the only one tagged for tool use at 270M.
- **Good at:** A tool-call front end small enough for any laptop.
- **Weak at:** Needs fine-tuning for your tools.
- **What people say:** People see FunctionGemma 270M as a starter model for local agent setups that call out to bigger models, and most of the enthusiasm is about fine-tuning it on your own functions, including one walkthrough that takes it from about 50% to 95%+ accuracy. Without fine-tuning, though, one user says it never worked well and found Liquid's 230M and 350M models far better, and another lumps it in with very small models that are "very stupid" and only feasible for narrow use cases.
- **Links:** [Hugging Face](https://huggingface.co/google/functiongemma-270m-it) · [Home](https://lmstudio.ai/models)
- **Family** (as declared on Hugging Face): others here built on it: [Home LLM (Home-FunctionGemma-270m, Home-Llama-3.2-3B)](../ecosystems-hubs-catalogs/home-assistant-add-ons-and-hacs.md#home-llm-home-functiongemma-270m-home-llama-32-3b), [Community tool-calling fine-tunes (distil-labs, Home-FunctionGemma, Qwen3 tool-calling)](../agents-safety/tool-function-calling-small-llms.md#community-tool-calling-fine-tunes-distil-labs-home-functiongemma-qwen3-tool-calling)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46317511) · [2](https://news.ycombinator.com/item?id=46336496) · [3](https://news.ycombinator.com/item?id=49568989) · [4](https://news.ycombinator.com/item?id=48709078)
- **Popularity:** 1,139 Hugging Face likes · 15,913 recent downloads · licence on record: gemma
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49249984)

### Gemma 4 (E2B to 12B) in LM Studio

**neural-model** · by Google · 5.1B, 7.9B, 12B (plus 26B, 31B) params · needs about 5.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-03 · active

- **What it does:** Google's open multimodal family listed with tool use, reasoning and vision.
- **Good at:** First-party QAT builds and good Mac MLX support.
- **Weak at:** The 26B and 31B sizes exceed 16 GB at normal quants.
- **What people say:** Users recommend LM Studio as a low-friction way to run Gemma 4 and find it useful for learning: one has the 12B QAT version drive search/browse tools to write starter documentation, though they note its limits. Reports are mixed on stability and speed: one user's LM Studio setup locked up a 32GB M5 with the 26B model while llama.cpp ran it fine and impressed them, and another found MLX builds had much slower time to first token than GGUF. Gemma and Llama families are also said to be prone to repetitive looping in long agentic editing tasks.
- **Links:** [Hugging Face](https://huggingface.co/google/gemma-4-E4B-it) · [Home](https://lmstudio.ai/models)
- **Family** (as declared on Hugging Face): fine-tuned from [google/gemma-4-E4B](https://huggingface.co/google/gemma-4-E4B); others here built on it: [OpenVINO model hub on Hugging Face (LLMs, Whisper, Kokoro, rerankers as -ov repos)](../ecosystems-hubs-catalogs/intel-geti-and-openvino-open-model-zoo.md#openvino-model-hub-on-hugging-face-llms-whisper-kokoro-rerankers-as--ov-repos), [Gemma-4-E4B Godot (bekoozkan)](../mid-size-single-job-llms/engine-verified-language-coders.md#gemma-4-e4b-godot-bekoozkan), [HeliosLM HDL E4B](../mid-size-single-job-llms/hardware-description-verilog-rtl-coders.md#helioslm-hdl-e4b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48556989) · [2](https://news.ycombinator.com/item?id=48723108) · [3](https://news.ycombinator.com/item?id=47626657) · [4](https://news.ycombinator.com/item?id=47804628) · [5](https://news.ycombinator.com/item?id=48824232)
- **Popularity:** 1,984 Hugging Face likes · 3,782,915 recent downloads · licence on record: apache-2.0

### GLM-4.6V-Flash

**neural-model** · by Z.ai · 10.3B (9B class) params · needs about 6.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT · released 2025-12 · maintained

- **What it does:** A vision-language model with tool use and reasoning, tagged for local use in LM Studio.
- **Good at:** MIT-licensed multimodal model in 16 GB.
- **Weak at:** Larger than other small VLMs; Ollama carries newer glm-ocr instead for documents.
- **What people say:** One user running it in LM Studio on a 32GB RAM, 12GB VRAM gaming PC found it fast and was stunned by its image analysis, especially guessing photo locations from landmarks, writing and traffic signs. It also shows up on lists of free hosted API tiers, including Z.ai's own and a third-party gateway offering it at no cost.
- **Links:** [Hugging Face](https://huggingface.co/zai-org/GLM-4.6V-Flash) · [Home](https://lmstudio.ai/models)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46987423) · [2](https://news.ycombinator.com/item?id=47821043) · [3](https://news.ycombinator.com/item?id=47309662)
- **Popularity:** 635 Hugging Face likes · 74,625 recent downloads · licence on record: mit

### Granite 4.1 (3B, 8B)

**neural-model** · by IBM · 3B, 8B, 30B params · needs about 2.1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** Enterprise-oriented tool-use models; Granite 4.1 3B is a 3.4B dense model, with Switch, Vision (4B) and Guardian variants alongside.
- **Good at:** Permissive licence with tool calling at 2-5 GB.
- **Weak at:** The 30B size does not fit 16 GB.
- **What people say:** Users describe Granite 4.1 3B as small and fast, taking about 2GB of memory, running quietly on Mac laptops (even an M1, faster with MLX builds), supporting tool calling, and giving good results compared with much larger models. One person says it works fine for agentic tasks, but they still switch to larger models for coding and heavier lifting. The Granite Speech and Vision 4B variants also get mentions, with Speech called a reliable workhorse though larger than Parakeet.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-4.1-3b) · [Home](https://lmstudio.ai/models)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48695558) · [2](https://news.ycombinator.com/item?id=48565964) · [3](https://news.ycombinator.com/item?id=48559371) · [4](https://news.ycombinator.com/item?id=48895258) · [5](https://news.ycombinator.com/item?id=48568714)
- **Popularity:** 118 Hugging Face likes · 258,225 recent downloads · licence on record: apache-2.0

### Inkling 2 Mini (LM Studio listing)

**neural-model** · by Thinking Machines Lab · 26.4B MoE params · needs about 12 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** A looped-layer vision-language model with adjustable reasoning and 1M context; the catalog's newest local entry.
- **Good at:** Large-model capability with 5.4B active parameters.
- **Weak at:** Needs 32 GB for comfortable use; only IQ3 or smaller GGUFs fit 16 GB.
- **What people say:** Users who switched to it from Qwen and DeepSeek models praise its blunt, succinct output and more coherent prose, including in code comments, and one finds it comparable to a 27B model but faster on a Spark. One tester found that raising reasoning effort helped only for the first few levels, after which calls came back without an answer or never finished thinking. Others note there are few public benchmarks across effort levels, and a skeptic calls the LM Studio packaging rebranded vLLM with a draft model behind the speedup.
- **Links:** [Hugging Face](https://huggingface.co/thinkingmachines/Inkling-2-Mini) · [Home](https://lmstudio.ai/models)
- **Family** (as declared on Hugging Face): others here built on it: [Inkling-2-Mini Uncensored (AtomicChat)](../mid-size-single-job-llms/abliterated-uncensored-builds.md#inkling-2-mini-uncensored-atomicchat), [Inkling-2-Mini GSQ-RCO GGUF](../mid-size-single-job-llms/multilingual-small-chat.md#inkling-2-mini-gsq-rco-gguf), [Tess-4.5-26B-A3B](../agents-safety/local-coding-agent-harnesses-and-chat-template-compatibility-openhands.md#tess-45-26b-a3b), [Inkling-2-Mini-Ora-GGUF](../vision/small-vision-language-models-image-chat.md#inkling-2-mini-ora-gguf)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50721975) · [2](https://news.ycombinator.com/item?id=50718946) · [3](https://news.ycombinator.com/item?id=50716380) · [4](https://news.ycombinator.com/item?id=50732401) · [5](https://news.ycombinator.com/item?id=50724266) · [6](https://news.ycombinator.com/item?id=50732969)
- **Popularity:** 4,023 Hugging Face likes · 300,528 recent downloads · licence on record: apache-2.0

### LFM2 (350M, 700M, 1.2B)

**neural-model** · by Liquid AI · 350M-1.2B params · needs about 0.3 GB of memory (estimate) · runs on cpu, phone, apple, nvidia, browser · licence: LFM Open License v1 · released 2025-07 · maintained

- **What it does:** Hybrid on-device language models; the 350M size is also used in Transformers.js (LFM2.5-350M ONNX is 255 MB at q4f16).
- **Good at:** Tiny sizes with fast CPU decoding; LFM2.5-350M powers a structured-output demo in the Transformers.js 4.3 release notes.
- **Weak at:** LFM licence conditions; older than LFM3.
- **What people say:** Practitioners mostly talk about the newer LFM2.5 line rather than LFM2 itself. A developer running LFM2.5 1.2B on budget Android phones, CPU only, says 1.2B models turn out to be decent at asking reflective questions in a journal app, and another uses an LFM2.5 mode for note taking on a homemade voice device. The larger LFM2.5-24B-A2B gets called surprisingly good, with one Mac user saying it writes Python scripts well.
- **Links:** [Home](https://lmstudio.ai/models)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50330022) · [2](https://news.ycombinator.com/item?id=50568806) · [3](https://news.ycombinator.com/item?id=50253704) · [4](https://news.ycombinator.com/item?id=50242394)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50264594)

### LFM3-VL-2B

**neural-model** · by Liquid AI · 1.92B params · needs about 1.7 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: LFM Open License v1 · released 2026-10 · active

- **What it does:** A vision-language model for on-device image (and soon video) understanding with reasoning, tool use and 128K context.
- **Good at:** Image Q&A at under 2 GB.
- **Weak at:** Video input not yet available; licence conditions.
- **What people say:** Commenters describe LFM3-VL-2B as a very strong OCR model for its size that improves a lot when fine-tuned to a specific output format. One user found it gave better text-only answers than LFM3-1.7B in the playground, though they suspected a low-quant issue, since Q8 builds of both gave the right answer. A Liquid representative says it beats the Omni variant on text and vision tasks, and one user asked whether to pick the model matching the needed capability or just use Omni.
- **Links:** [Hugging Face](https://huggingface.co/LiquidAI/LFM3-VL-2B) · [Home](https://lmstudio.ai/models)
- **Family** (as declared on Hugging Face): fine-tuned from [LiquidAI/LFM3-1.7B-Base](https://huggingface.co/LiquidAI/LFM3-1.7B-Base)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50264926) · [2](https://news.ycombinator.com/item?id=50265767) · [3](https://news.ycombinator.com/item?id=50268047) · [4](https://news.ycombinator.com/item?id=50267304)
- **Popularity:** 290 Hugging Face likes · 29,531 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “LFM3-VL-2B is a vision-language model for on-device visual understanding.” [source](https://huggingface.co/LiquidAI/LFM3-VL-2B)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Video understanding: the first LFM vision model that takes video as input.” “Ask questions about a recorded lecture, a walkthrough filmed on your phone, or a clip from a camera feed.” [source](https://huggingface.co/LiquidAI/LFM3-VL-2B)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “It is not recommended for coding, multi-turn conversations, or complex reasoning.” [source](https://huggingface.co/LiquidAI/LFM3-VL-2B)

### LM Studio (desktop app and llmster)

**tool-app** · by LM Studio · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Proprietary freeware: licence for personal and internal business use, no source; hosted cloud tiers are paid · released 2023-05 · active

- **What it does:** A desktop app for macOS, Windows and Linux that downloads models through Hugging Face search, runs llama.cpp (GGUF) and Apple MLX runtimes, serves OpenAI-compatible and REST APIs, acts as an MCP client, and has a headless build (llmster) plus LM Link for routing across devices.
- **Good at:** Friendliest GUI for local models with a per-runtime manager; the most recommended easy option in the Ollama-alternative Hacker News thread.
- **Weak at:** Closed source; GPU runtime handling breaks after some driver updates; the catalog page is small.
- **What people say:** Hacker News readers name LM Studio as the most frequently recommended easy alternative to Ollama because it credits llama.cpp, but some note it is not fully open source; a bug-tracker thread shows AMD RX 9070 XT users losing ROCm detection after a driver update.
- **Links:** [Repo](https://github.com/lmstudio-ai/lms) · [Home](https://lmstudio.ai)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47788385) · [2](https://github.com/lmstudio-ai/lmstudio-bug-tracker/issues/1906)
- **Popularity:** 5,461 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50711021) · [2](https://news.ycombinator.com/item?id=50710411)

### LM Studio mlx-engine

**library** · by LM Studio · memory need unknown · runs on apple · licence: MIT · released 2025 · active

- **What it does:** The Apple MLX inference engine used by LM Studio for MLX-format models.
- **Good at:** Fast Apple-silicon decoding in the same GUI as GGUF.
- **Weak at:** Mac only.
- **Links:** [Repo](https://github.com/lmstudio-ai/mlx-engine)
- **Popularity:** 1,207 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44775033) · [2](https://news.ycombinator.com/item?id=44397175) · [3](https://github.com/lmstudio-ai/mlx-engine/issues/301) · [4](https://github.com/lmstudio-ai/mlx-engine/issues/29) · [5](https://github.com/lmstudio-ai/mlx-engine/pull/346)

### lms CLI and LM Studio SDKs

**library** · by LM Studio · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2024 · active

- **What it does:** A command-line client (lms chat, get, server, runtime) and Python and TypeScript SDKs for loading models, generating text, embedding and building agents.
- **Good at:** Scriptable runtime management; in one bug thread the fix for a broken ROCm runtime was lms runtime ls, remove and get.
- **Weak at:** Python SDK has had no push since 2025-10.
- **What people say:** The user fix for the ROCm detection failure was to run lms runtime commands, which shows the CLI is the recovery path when the GUI is stuck.
- **Links:** [Repo](https://github.com/lmstudio-ai/lms)
- **Discussion:** [1](https://github.com/lmstudio-ai/lmstudio-bug-tracker/issues/1906)
- **Popularity:** 5,461 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/lmstudio-ai/lms/issues/30)

### Ministral 3 (3B, 8B, 14B)

**neural-model** · by Mistral AI · 3B, 8B, 14B params · needs about 2.5 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 · released 2025-12 · maintained

- **What it does:** Edge-oriented vision models with tool use and reasoning variants (8B Reasoning exists on the Hub).
- **Good at:** A European-origin small model line with an Apache licence.
- **Weak at:** Not updated in the catalog for a year.
- **What people say:** Users run the small Ministral 3 models locally as everyday workhorses: the 3B Reasoning variant for fast coding lookups (one prefers it to similarly sized Qwen), the 8B for document summarization and MCP/agent chat over business tools, and the 14B Reasoning for prototyping and some production systems, where it is said to punch above its weight. Instruction-following is called good enough, though the 14B missed an exact syllable count on a haiku a couple of times. One commenter dismisses Ministral 3 as a boring release compared with Mistral's best models, and another notes it won't replace top models for agentic coding beyond small refactors.
- **Links:** [Hugging Face](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512) · [Home](https://lmstudio.ai/models)
- **Family** (as declared on Hugging Face): quantized from [mistralai/Ministral-3-8B-Base-2512](https://huggingface.co/mistralai/Ministral-3-8B-Base-2512)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48174686) · [2](https://news.ycombinator.com/item?id=48647304) · [3](https://news.ycombinator.com/item?id=48171876) · [4](https://news.ycombinator.com/item?id=48853510) · [5](https://news.ycombinator.com/item?id=49607711) · [6](https://news.ycombinator.com/item?id=48237809)
- **Popularity:** 228 Hugging Face likes · 66,641 recent downloads · licence on record: apache-2.0

### olmOCR 2 (7B)

**neural-model** · by Allen Institute for AI · 8.3B params · needs about 6 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2025-10 · active

- **What it does:** A fine-tuned vision-language model that turns PDF pages into clean text; FP8 and GGUF builds exist.
- **Good at:** Open, fully reproducible PDF-to-text with an FP8 version that has 132 thousand downloads.
- **Weak at:** Large for an OCR model (8B).
- **What people say:** Practitioners mention olmOCR 2 as one of the stronger open OCR models, ranking above DeepSeek OCR on the OCR Arena leaderboard and often named alongside dots.ocr, Chandra and PaddleOCR-VL. One person running olmocr-2-7b over roughly 500K page images from document dumps found it handled garbled, half-redacted text surprisingly well, though at that scale it ran slowly.
- **Links:** [Hugging Face](https://huggingface.co/allenai/olmOCR-2-7B-1025) · [Home](https://lmstudio.ai/models)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen2.5-VL 3B / 7B](../vision/small-vision-language-models-image-chat.md#qwen25-vl-3b--7b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47034720) · [2](https://news.ycombinator.com/item?id=46887445) · [3](https://news.ycombinator.com/item?id=46887306) · [4](https://news.ycombinator.com/item?id=46330558)
- **Popularity:** 163 Hugging Face likes · 84,009 recent downloads · licence on record: apache-2.0

### Qwen3.5 (2B, 4B, 9B) in LM Studio

**neural-model** · by Alibaba Qwen · 2B, 4B, 9B (plus 27B, 35B) params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** Multimodal tool-use and reasoning models; the catalog lists 2B to 35B.
- **Good at:** A single family that covers 4-16 GB machines.
- **Weak at:** 27B and 35B need a bigger machine.
- **What people say:** Users report that LM Studio runs Qwen3.5-9B much faster than raw llama.cpp did for one beginner (77 vs 9 tokens/s), and the 4B and 9B sizes are recommended as starting points for modest hardware. At the larger end, one user found Qwen3.5 122B in LM Studio with Opencode close to Claude Code in feel, while another found the 35B-A3B model started well but fell apart over several tool calls in a coding agent.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3.5-4B) · [Home](https://lmstudio.ai/models)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3.5-4B-Base](https://huggingface.co/Qwen/Qwen3.5-4B-Base); others here built on it: [Qwen3.5-4B-SFT-decompiler-O0 (community fine-tune)](../security-ops/neural-decompilation.md#qwen35-4b-sft-decompiler-o0-community-fine-tune), [EnAmouur Qwen3.5-4B BetterNote v1 (French meeting notes)](../documents-text/summarization.md#enamouur-qwen35-4b-betternote-v1-french-meeting-notes), [qwen3.5-4b-memory-v2 (ZeroMem)](../agents-safety/memory-extraction-and-query-expansion.md#qwen35-4b-memory-v2-zeromem), [chart2table-qwen3.5-4b-v1](../documents-text/chart-and-figure-to-data-table.md#chart2table-qwen35-4b-v1), [Transliteration 2.0 (UnimeType)](../documents-text/transliteration-romanisation-and-diacritic-restoration.md#transliteration-20-unimetype), [DR-Tulu2-4B](../agents-safety/memory-extraction-and-query-expansion.md#dr-tulu2-4b) and 15 more
- **Discussion:** [1](https://news.ycombinator.com/item?id=49328415) · [2](https://news.ycombinator.com/item?id=48873369) · [3](https://news.ycombinator.com/item?id=47204963) · [4](https://news.ycombinator.com/item?id=48302188)
- **Popularity:** 1,276 Hugging Face likes · 3,014,678 recent downloads · licence on record: apache-2.0

### Rnj-1 (8B)

**neural-model** · by Essential AI · 8.3B params · needs about 5.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2025-12 · maintained

- **What it does:** An 8B dense model trained from scratch with tool use and reasoning tags; a Rnj-1.5 update exists on the Hub.
- **Good at:** Open-weight US-built 8B with Apache licence.
- **Weak at:** Low download counts, small community.
- **What people say:** One user who tried many models on 16GB and 32GB Macs called rnj-1 a pretty good small reasoning model, listing it alongside small Mistral models as a favorite for limited memory.
- **Links:** [Hugging Face](https://huggingface.co/EssentialAI/rnj-1-instruct) · [Home](https://lmstudio.ai/models)
- **Family** (as declared on Hugging Face): fine-tuned from [EssentialAI/rnj-1](https://huggingface.co/EssentialAI/rnj-1)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47076799)
- **Popularity:** 326 Hugging Face likes · 3,485 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46680651)

## Where to watch

- lmstudio.ai/models (Recently added sort)
- huggingface.co/lmstudio-community
- github.com/lmstudio-ai/lmstudio-bug-tracker
- r/LocalLLaMA and r/LMStudio
- LM Studio blog and changelog
