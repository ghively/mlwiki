# Hugging Face Hub

*Family: [Ecosystems, hubs & catalogs](README.md) · 22 entries · maturity: mature · researched 2026-12-02*

The main public registry where open model weights, datasets and demo apps are published, versioned and downloaded, with built-in tooling for GGUF, ONNX, safetensors and 'use this model' commands for local apps.

**Uses:** Finding and downloading almost any open small model; Pulling GGUF or MLX builds straight into llama.cpp, LM Studio, Ollama or Jan; Checking whether a model fits your RAM or VRAM before downloading; Hosting your own fine-tunes, quants and ONNX exports

## State of play

The Hub is where everything lands first: of the 30 most-downloaded repos on 2026-12-02, the top slots are still 2022-2024 workhorses (all-MiniLM-L6-v2, ms-marco-MiniLM, bge-small, bert-base) while the trending list is full of Qwen3.8, Inkling 2 Mini, Gemma 4, ternary Bonsai builds and decision models. Local use is now a first-class feature: the 'Use this model' menu lists Llama, llama.cpp, LM Studio, Jan, Atomic Chat, Unsloth Desktop, Ollama, vLLM, SGLang, MLX LM, Docker Model Runner, Lemonade, Pi, Hermes Agent, OpenClaw, Draw Things, DiffusionBee and JoyFusion, and model pages with GGUF or MLX files show a hardware-compatibility estimate against hardware you save in settings. ggml.ai (llama.cpp) announced on 2026-02-20 that it is joining Hugging Face, so the Hub, the GGUF format and the main local runtime now sit under one roof; the project says it stays open source and community-led. Practical friction points are rate limits (anonymous clients get a few hundred API calls per 5 minutes per IP, and a plain curl loop from a home IP hit a 429 during this research), ambiguous quant tags in generated ollama commands, and a very uneven licence landscape (apache-2.0 and mit next to 'other', gated and non-commercial cards). Anything that must fit in 16 GB should be sized from the actual GGUF or safetensors file list, not the parameter count.

## What's still missing

No single 'fits in 16 GB' filter on the Hub; the hardware panel only estimates per quant after you open a model, so size has to be read from file lists or hf-mem.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [all-MiniLM-L6-v2](#all-minilm-l6-v2) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, apple, browser, phone | Apache-2.0 | maintained |
| [audio.cpp GGUF packages](#audiocpp-gguf-packages) | library | 0.5 GB | ≤16 GB | cpu, nvidia, apple | Per model ('other' on the repo card) | active |
| [bge-small-en-v1.5](#bge-small-en-v15) | neural-model | 0.15 GB | ≤16 GB | cpu, nvidia, apple, browser | MIT | maintained |
| [Florence-2-base](#florence-2-base) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple, browser | MIT | maintained |
| [hf-mem](#hf-mem) | library | ? | ? | cpu | MIT | maintained |
| [Hub kernels (kernels library)](#hub-kernels-kernels-library) | library | ? | ? | nvidia, amd, apple | Apache-2.0 | active |
| [Hub Local Apps and hardware-compatibility panel](#hub-local-apps-and-hardware-compatibility-panel) | tool-app | ? | ? | cpu, nvidia, amd, apple | Free feature of the Hub | active |
| [Hugging Face Hub](#hugging-face-hub) | tool-app | ? | ? |  | Hosting service (free tier plus paid PRO, Team and Enterprise); every repo carries its own licence, including gated and 'other' cards | active |
| [huggingface_hub library and hf CLI](#huggingface_hub-library-and-hf-cli) | library | ? | ? | cpu | Apache-2.0 | active |
| [Inkling 2 Mini](#inkling-2-mini) | neural-model | 12 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [Kokoro-82M](#kokoro-82m) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | active |
| [Llama (llama.app) desktop app](#llama-llamaapp-desktop-app) | tool-app | ? | ? | cpu, nvidia, apple | MIT (free, open source) | active |
| [llama.cpp and the GGUF format](#llamacpp-and-the-gguf-format) | library | ? | ? | cpu, nvidia, amd, apple, phone | MIT | active |
| [mlx-community (MLX conversions)](#mlx-community-mlx-conversions) | tool-app | ? | ? | apple | Per base model | active |
| [ms-marco-MiniLM-L6-v2 cross-encoder](#ms-marco-minilm-l6-v2-cross-encoder) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, browser | Apache-2.0 | maintained |
| [OpenAI privacy-filter](#openai-privacy-filter) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, browser | Apache-2.0 | active |
| [Optimum](#optimum) | library | ? | ? | cpu, nvidia, amd, npu | Apache-2.0 | active |
| [Ternary Bonsai 2.5 27B (GGUF)](#ternary-bonsai-25-27b-gguf) | neural-model | 7 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [Transformers](#transformers) | library | ? | ? | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Unsloth (Studio and GGUF publisher)](#unsloth-studio-and-gguf-publisher) | tool-app | ? | ? | cpu, nvidia, apple | Apache-2.0 (code); each published quant follows its base model's licence | active |
| [WhisperKit CoreML models](#whisperkit-coreml-models) | neural-model | 0.1 GB | ≤16 GB | apple | MIT | active |
| [Chronos-2](#chronos-2) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | superseded |

## Entries

### all-MiniLM-L6-v2

**neural-model** · by sentence-transformers · 22.7M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, apple, browser, phone · licence: Apache-2.0 · released 2022-03 · maintained

- **What it does:** A 384-dimension sentence embedding model that turns short text into vectors for semantic search, clustering and de-duplication.
- **Good at:** Tiny, fast on CPU, supported by every embedding runtime; the Hub's single most-downloaded model (about 158 million downloads).
- **Weak at:** English-focused, short context, older than current embedding models.
- **What people say:** Builders mostly pick it as a small, local default for embeddings: it runs via ONNX or Transformers.js with no cloud or API keys, and is used in hybrid search that pairs it with BM25, and in local agent memory tools. One commenter says it is small enough for mobile and edge and held up well on a banking intent classification test compared with a much larger bge model. The main limit mentioned is its 512-token window, which pushes people to chunk documents.
- **Links:** [Hugging Face](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2)
- **Family** (as declared on Hugging Face): quantized from [nreimers/MiniLM-L6-H384-uncased](https://huggingface.co/nreimers/MiniLM-L6-H384-uncased); others here built on it: [Xenova all-MiniLM-L6-v2 (ONNX)](../ecosystems-hubs-catalogs/browser-runtimes-webllm-transformers-js-litert-lm.md#xenova-all-minilm-l6-v2-onnx)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50487241) · [2](https://news.ycombinator.com/item?id=49886037) · [3](https://news.ycombinator.com/item?id=49833068) · [4](https://news.ycombinator.com/item?id=49739903) · [5](https://news.ycombinator.com/item?id=47623673)
- **Popularity:** 5,856 Hugging Face likes · 156,551,592 recent downloads · licence on record: apache-2.0

### audio.cpp GGUF packages

**library** · by audio-cpp (community) · 40M-7B (many models) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Per model ('other' on the repo card) · released 2026-07 · active

- **What it does:** A single Hub repo of audio.cpp-native GGUF conversions of dozens of speech and music models (Parakeet TDT, Qwen3-ASR, Kokoro-class TTS, MossFormer2 enhancement and separation, Sortformer diarization, ACE-Step music, Stable Audio 3 and more) for the audio.cpp runtime.
- **Good at:** One C++ runtime for ASR, TTS, voice conversion, source separation and diarization on CPU; reached about 10 million downloads.
- **Weak at:** Licences differ per bundled model; the card warns converted packages should be checked; the runtime is young.
- **What people say:** Users run its GGUF audio models on CPU and NVIDIA GPUs but report problems, such as Higgs TTS voice cloning failing and generation hitting max tokens before the end of speech. Requests include non-WAV uploads for Open WebUI and new music models, and an experimental ROCm build has been tried on AMD Strix Halo.
- **Links:** [Hugging Face](https://huggingface.co/audio-cpp/audio.cpp-gguf) · [Repo](https://github.com/0xShug0/audio.cpp)
- **Family** (as declared on Hugging Face): quantized from [ACE-Step 1.5 (Turbo / SFT / Base + 5Hz LM)](../generation-video-music-sound/song-generation-with-vocals.md#ace-step-15-turbo--sft--base--5hz-lm)
- **Discussion:** [1](https://github.com/0xShug0/audio.cpp/issues/471) · [2](https://github.com/0xShug0/audio.cpp/issues/313) · [3](https://github.com/0xShug0/audio.cpp/issues/499) · [4](https://github.com/0xShug0/audio.cpp/pull/48)
- **Popularity:** 4,562 GitHub stars · 337 Hugging Face likes · 10,246,465 recent downloads · licence on record: other

### bge-small-en-v1.5

**neural-model** · by BAAI · 33M params · needs about 0.15 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: MIT · released 2023-09 · maintained

- **What it does:** A 384-dimension English text embedder that is a step up from MiniLM for retrieval while staying tiny.
- **Good at:** Small, MIT-licensed, available as ONNX for Transformers.js and in most vector-DB stacks; about 42 million downloads.
- **Weak at:** English only; 512-token input.
- **What people say:** Practitioners mostly mention it as a default small embedder for local and offline setups: hybrid search over personal document stores on consumer hardware, a semantic code search CLI using ONNX and SQLite, agentic RAG demos, and local anomaly detection. People note its 384-dimension vectors are tiny, so brute-force similarity over small collections is very cheap, and one developer ported BERT inference to pure Go and matched Python embeddings. Some treat it as swappable, with one team considering a move to Google's Gemma embedding model.
- **Links:** [Hugging Face](https://huggingface.co/BAAI/bge-small-en-v1.5)
- **Family** (as declared on Hugging Face): others here built on it: [MCP ToolRank 33M](../how-people-use-them-app-level-categories/helper-model-slots-for-local-agents-vision-compression-web-extract-app.md#mcp-toolrank-33m), [SetFit-ABSA](../documents-text/aspect-based-sentiment-analysis.md#setfit-absa), [SetFit ABSA (aspect-based sentiment)](../documents-text/sentiment-and-emotion-classification.md#setfit-absa-aspect-based-sentiment)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48813994) · [2](https://news.ycombinator.com/item?id=47306582) · [3](https://news.ycombinator.com/item?id=46748307) · [4](https://news.ycombinator.com/item?id=45160130) · [5](https://news.ycombinator.com/item?id=43965384) · [6](https://news.ycombinator.com/item?id=42613891)
- **Popularity:** 575 Hugging Face likes · 41,698,530 recent downloads · licence on record: mit

### Florence-2-base

**neural-model** · by Microsoft · 231M params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: MIT · released 2024-06 · maintained

- **What it does:** A compact vision-language model driven by task prompts for captioning, object detection, OCR and region description.
- **Good at:** Many vision tasks from one 0.2B model on CPU; ONNX version runs in Transformers.js; about 22 million downloads.
- **Weak at:** Not a chat model; prompts are fixed task tokens.
- **What people say:** One commenter notes that Florence-2-base is tiny enough to run in a browser (via an ONNX build), but says that small size means it is not very smart.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/Florence-2-base)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47659383)
- **Popularity:** 421 Hugging Face likes · 21,332,930 recent downloads · licence on record: mit

### hf-mem

**library** · by community (Napuh) · memory need unknown · runs on cpu · licence: MIT · released unknown · maintained

- **What it does:** A command-line estimator that reads Safetensors, GGUF and ONNX metadata with HTTP range requests and tells you how much memory a Hub model needs, with an optional KV-cache estimate and a --gpu-memory fit check; no weights are downloaded.
- **Good at:** Answering 'will this fit in 16 GB' before a multi-gigabyte download (uvx hf-mem --model-id &lt;id>).
- **Weak at:** Marked experimental by its author with flags that may change before 1.0; the KV-cache estimate is an experimental option.
- **Research note (no link, unverified):** The PyPI page itself warns it is experimental.
- **Links:** [Repo](https://github.com/Napuh/hf-mem) · [Home](https://pypi.org/project/hf-mem/)
- **Popularity:** licence on record: MIT

### Hub kernels (kernels library)

**library** · by Hugging Face · memory need unknown · runs on nvidia, amd, apple · licence: Apache-2.0 · released unknown · active

- **What it does:** Lets you build compute kernels and load prebuilt ones from the Hub at run time instead of compiling them locally.
- **Good at:** Avoids long source builds of attention and quantization kernels when trying a new model.
- **Weak at:** Young project; coverage depends on which kernels publishers ship for your GPU and torch version.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/huggingface/kernels)
- **Popularity:** 799 GitHub stars · licence on record: Apache-2.0

### Hub Local Apps and hardware-compatibility panel

**tool-app** · by Hugging Face · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Free feature of the Hub · released unknown · active

- **What it does:** A 'Use this model' dropdown that only shows apps able to run that repo and copies the exact command, plus a panel that estimates whether each GGUF or MLX quant fits the hardware you saved at huggingface.co/settings/hardware.
- **Good at:** Turns a model page into a one-line run command for the runtime you actually use; filters the model list by app (for example apps=llama.cpp).
- **Weak at:** The generated Ollama command carries only the quant label, so a repo with two Q8_0 files can silently resolve to the wrong one; the fit estimate is only as good as the hardware you declared.
- **What people say:** A Hugging Face forum thread reports exactly that ambiguity: ollama run hf.co/...:Q8_0 pulled the V5 file instead of the V6 file in a repo with both, and the fix was to use the full filename as the tag.
- **Links:** [Home](https://huggingface.co/docs/hub/local-apps)
- **Discussion:** [1](https://discuss.huggingface.co/t/site-problem-for-ollama-pull/178339)

### Hugging Face Hub

**tool-app** · by Hugging Face · memory need unknown · licence: Hosting service (free tier plus paid PRO, Team and Enterprise); every repo carries its own licence, including gated and 'other' cards · released 2016 · active

- **What it does:** Hosts model, dataset and Space repos with git-style versioning, a search and filter UI by pipeline tag, library and 'apps' (llama.cpp, Ollama and so on), and a public API plus CLI.
- **Good at:** Widest coverage of open models in every format (safetensors, GGUF, ONNX, MLX, LiteRT), fast CDN downloads, tags that let you filter to a runtime, and a hardware-fit estimate on GGUF and MLX pages.
- **Weak at:** Quality and licences vary wildly; names are not unique across mirrors and re-quants; anonymous API use is rate limited per IP; some repos are gated or manual-approval.
- **What people say:** Hacker News readers calling the ggml deal news praised Hugging Face as the open steward of local AI ('the silent GOAT') while others doubted its independence pledge and said the transformers library breaks backward compatibility often. People who started with Ollama's smaller library say Hub GGUFs are where fresher models appear.
- **Links:** [Repo](https://github.com/huggingface/hub-docs) · [Home](https://huggingface.co)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47088037) · [2](https://news.ycombinator.com/item?id=49268552)
- **Popularity:** 627 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/huggingface/hub-docs/pull/1070) · [2](https://github.com/huggingface/hub-docs/pull/388) · [3](https://github.com/huggingface/hub-docs/pull/554) · [4](https://github.com/huggingface/hub-docs/pull/434) · [5](https://github.com/huggingface/hub-docs/pull/2052)

### huggingface_hub library and hf CLI

**library** · by Hugging Face · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2021 · active

- **What it does:** The official Python client and the 'hf' command line tool: login, download, upload, cache management, repo and bucket handling, jobs and an agent skill. Versions 1.2.0 and later read the RateLimit header and wait exactly the reset time on a 429.
- **Good at:** Resumable, deduplicated (Xet-backed) downloads with a local cache, --dry-run and cache prune/verify, machine-readable output for scripts and agents.
- **Weak at:** Still needs HF_TOKEN to avoid anonymous rate limits; the old huggingface-cli name is replaced by hf, so older tutorials are out of date.
- **Research note (no link, unverified):** Hugging Face's own rate-limit guidance says the number one cause of being throttled is not passing HF_TOKEN to downstream libraries and apps, and that programmatic users should go through huggingface_hub for its retry logic.
- **Links:** [Repo](https://github.com/huggingface/huggingface_hub) · [Home](https://huggingface.co/docs/huggingface_hub/guides/cli)
- **Popularity:** 4,101 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/huggingface/huggingface_hub/pull/678) · [2](https://github.com/huggingface/huggingface_hub/pull/888)

### Inkling 2 Mini

**neural-model** · by Thinking Machines Lab · 26.4B MoE (5.4B active) params · needs about 12 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** An open-weight multimodal (text and image in, text out) looped-layer MoE with adjustable reasoning and a 1M-token context; the shipped checkpoint is about 20 GB (NVFP4/MXFP8).
- **Good at:** Local agent and coding use on 32 GB machines; Unsloth GGUF files range from 7.8 GB (IQ1_S) to 22.9 GB, with IQ3_XXS at 11.7 GB.
- **Weak at:** Only the lowest quants fit 16 GB, and those lose quality; the maker recommends 32 GB or more.
- **What people say:** Users report it as succinct, with little overthinking and more coherent prose (including code comments) than Qwen or DeepSeek, and some switched to it from a Qwen model whose prose they disliked; one finds it comparable to a 27B model but faster on a Spark. Others note that higher reasoning effort helps only up to a point: in one local code-audit test on a 48GB MacBook, results improved for the first few levels, but at higher levels some calls returned no answer and the top level could not finish thinking. People also complain that effort levels are barely documented or benchmarked, and one commenter calls the speedup mostly a re-branded vLLM setup with a separate draft model.
- **Links:** [Hugging Face](https://huggingface.co/thinkingmachines/Inkling-2-Mini) · [Home](https://ollama.com/library/inkling-2-mini)
- **Family** (as declared on Hugging Face): others here built on it: [Inkling-2-Mini Uncensored (AtomicChat)](../mid-size-single-job-llms/abliterated-uncensored-builds.md#inkling-2-mini-uncensored-atomicchat), [Inkling-2-Mini GSQ-RCO GGUF](../mid-size-single-job-llms/multilingual-small-chat.md#inkling-2-mini-gsq-rco-gguf), [Tess-4.5-26B-A3B](../agents-safety/local-coding-agent-harnesses-and-chat-template-compatibility-openhands.md#tess-45-26b-a3b), [Inkling-2-Mini-Ora-GGUF](../vision/small-vision-language-models-image-chat.md#inkling-2-mini-ora-gguf)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50721975) · [2](https://news.ycombinator.com/item?id=50718946) · [3](https://news.ycombinator.com/item?id=50716380) · [4](https://news.ycombinator.com/item?id=50732401) · [5](https://news.ycombinator.com/item?id=50724266) · [6](https://news.ycombinator.com/item?id=50732969)
- **Popularity:** 4,023 Hugging Face likes · 300,528 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Inkling 2 Mini is a general-purpose multimodal model that accepts text and image inputs and generates text outputs.” [source](https://huggingface.co/thinkingmachines/Inkling-2-Mini)

### Kokoro-82M

**neural-model** · by hexgrad · 82M params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2024-12 · active

- **What it does:** A very small text-to-speech model with a fixed set of voices; ONNX builds run in the browser (86 MB at q8f16).
- **Good at:** Natural-sounding English speech at real-time speed on CPU; permissive licence; about 7,400 likes and 14 million downloads.
- **Weak at:** No voice cloning; fixed voice set.
- **What people say:** Users praise Kokoro as one of the best-sounding local TTS engines, light enough to run on CPU, an older 8GB MacBook Air, or even phones, and commonly use it to turn PDFs and EPUBs into audiobooks or to build small CLI and Mac tools. Complaints include occasional mispronunciations of common words and phrases, speed that is not real-time on a home server, a lack of the human touch needed for long listening (one commenter finds PocketTTS at 100M crosses that threshold), and requests for more languages such as German and Vietnamese.
- **Links:** [Hugging Face](https://huggingface.co/hexgrad/Kokoro-82M) · [Repo](https://github.com/hexgrad/kokoro)
- **Family** (as declared on Hugging Face): fine-tuned from [yl4579/StyleTTS2-LJSpeech](https://huggingface.co/yl4579/StyleTTS2-LJSpeech); others here built on it: [MediaPipe Text-to-Speech (Kokoro-82M, PocketTTS, Phonon-31M)](../ecosystems-hubs-catalogs/mediapipe-task-bundles.md#mediapipe-text-to-speech-kokoro-82m-pockettts-phonon-31m), [Kokoro-82M ONNX (Transformers.js)](../ecosystems-hubs-catalogs/browser-runtimes-webllm-transformers-js-litert-lm.md#kokoro-82m-onnx-transformersjs)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50683909) · [2](https://news.ycombinator.com/item?id=50605244) · [3](https://news.ycombinator.com/item?id=50233586) · [4](https://news.ycombinator.com/item?id=50169984) · [5](https://news.ycombinator.com/item?id=48850404) · [6](https://github.com/hexgrad/kokoro/issues/35)
- **Popularity:** 10,542 GitHub stars · 7,397 Hugging Face likes · 13,923,369 recent downloads · licence on record: apache-2.0

### Llama (llama.app) desktop app

**tool-app** · by Hugging Face / ggml-org · memory need unknown · runs on cpu, nvidia, apple · licence: MIT (free, open source) · released 2026-10 · active

- **What it does:** A native macOS menu-bar and Windows tray app (Windows build released 2026-10-13) that installs a GGUF from the Hub in one click, picks settings for your machine and serves an OpenAI-compatible endpoint; Linux gets a command-line tool only.
- **Good at:** No terminal, no build step, no admin rights; recommends models that suit the PC; plugs into agents such as Pi, Hermes Agent and OpenClaw.
- **Weak at:** Very new; reports mention Windows Smart App Control blocking the unsigned llama.exe server and no published privacy policy as of late October 2026; Windows NPU (Snapdragon) is not supported.
- **What people say:** Paul Thurrott's write-up frames it as the Windows counterpart of the Mac app and quotes Hugging Face on 'no terminal, no build step, no admin rights'.
- **Links:** [Repo](https://github.com/ggml-org/Llama-Windows) · [Home](https://llama.app)
- **Discussion:** [1](https://www.thurrott.com/a-i/local-ai/342899/hugging-face-releases-llama-windows)
- **Popularity:** 572 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/ggml-org/Llama-Windows/issues/110) · [2](https://github.com/ggml-org/Llama-Windows/issues/66) · [3](https://github.com/ggml-org/Llama-Windows/issues/196) · [4](https://github.com/ggml-org/Llama-Windows/issues/132)

### llama.cpp and the GGUF format

**library** · by ggml-org (joined Hugging Face 2026-02) · memory need unknown · runs on cpu, nvidia, amd, apple, phone · licence: MIT · released 2023-03 · active

- **What it does:** The C/C++ inference engine and single-file GGUF container (weights plus metadata) that most local LLM apps are built on; now ships an OpenAI-compatible server with a web UI, router mode and multimodal support.
- **Good at:** Runs quantized models on almost any CPU or GPU; GGUF is the default exchange format on the Hub and in LM Studio, Ollama and Jan.
- **Weak at:** New architectures need a recent build; command-line flags are many; chat-template and tool-call handling differ by model.
- **What people say:** In the Hacker News thread asking whether llama.cpp beats Ollama, commenters say 'people who have used them all converge on llama.cpp', while others still find it harder to use and note that new architectures fail on older builds. On the ggml-joins-Hugging-Face thread, praise centred on Georgi Gerganov starting the local-model revolution and concern on whether independence will last.
- **Links:** [Repo](https://github.com/ggml-org/llama.cpp) · [Home](https://huggingface.co/blog/ggml-joins-hf)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49268552) · [2](https://news.ycombinator.com/item?id=47088037)
- **Popularity:** 137,067 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=39996933) · [2](https://news.ycombinator.com/item?id=47583209) · [3](https://news.ycombinator.com/item?id=38377951)

### mlx-community (MLX conversions)

**tool-app** · by community (MLX community on the Hub) · memory need unknown · runs on apple · licence: Per base model · released 2023 · active

- **What it does:** A large organisation of Apple-silicon (MLX) conversions: 4-bit LLMs, Whisper and Parakeet speech models and more, runnable with MLX LM or LM Studio's MLX engine.
- **Good at:** Day-one Mac builds; Parakeet TDT 0.6B v3 and Whisper turbo conversions each have hundreds of thousands to millions of downloads.
- **Weak at:** Apple-only; quality and naming vary between uploaders.
- **Research note (no link, unverified):** Download counts on the org page show speech models (Parakeet, Whisper) sitting beside Qwen3.8-27B-4bit.
- **Links:** [Hugging Face](https://huggingface.co/mlx-community) · [Repo](https://github.com/ml-explore/mlx-lm)
- **Popularity:** 7,819 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50074285) · [2](https://news.ycombinator.com/item?id=49387167) · [3](https://news.ycombinator.com/item?id=49383808)

### ms-marco-MiniLM-L6-v2 cross-encoder

**neural-model** · by sentence-transformers (cross-encoder) · 22.7M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: Apache-2.0 · released 2022-03 · maintained

- **What it does:** A small cross-encoder that scores how relevant a passage is to a query, used as a cheap second-stage reranker.
- **Good at:** Reranking the top 20-100 hits from any retriever on CPU; about 52 million downloads.
- **Weak at:** English, trained on web-search style queries; short max length.
- **Research note (no link, unverified):** The download count shows it is the default lightweight reranker.
- **Links:** [Hugging Face](https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2)
- **Family** (as declared on Hugging Face): quantized from [cross-encoder/ms-marco-MiniLM-L12-v2](https://huggingface.co/cross-encoder/ms-marco-MiniLM-L12-v2)
- **Popularity:** 328 Hugging Face likes · 51,689,216 recent downloads · licence on record: apache-2.0

### OpenAI privacy-filter

**neural-model** · by OpenAI · 1.4B params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** An open token-classification model for finding personal-data spans in text so they can be redacted; it has ONNX weights and WebGPU demo Spaces.
- **Good at:** Local PII tagging without sending text to an API; browser demo exists.
- **Weak at:** At 1.4B it is much heavier than classic regex or NER taggers; coverage by language and PII type not checked here.
- **What people say:** People describe it as a decent, lightweight open PII-masking model that runs almost anywhere, including a Chrome extension that downloads it from Hugging Face into the browser. One developer reports it is under 1GB and runs at roughly a thousand tokens per second on a MacBook, and others suggest running requests through it locally before sending them to outside APIs. A competing release, GLiNER2-PII, claims to outperform it.
- **Links:** [Hugging Face](https://huggingface.co/openai/privacy-filter)
- **Family** (as declared on Hugging Face): others here built on it: [OpenMed privacy-filter fine-tunes (multilingual-v2, nemotron-v2)](../documents-text/pii-detection-and-scrubbing.md#openmed-privacy-filter-fine-tunes-multilingual-v2-nemotron-v2)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48886326) · [2](https://news.ycombinator.com/item?id=49997306) · [3](https://news.ycombinator.com/item?id=48586220) · [4](https://news.ycombinator.com/item?id=47918832) · [5](https://news.ycombinator.com/item?id=48137496)
- **Popularity:** 1,837 Hugging Face likes · 150,689 recent downloads · licence on record: apache-2.0

### Optimum

**library** · by Hugging Face · memory need unknown · runs on cpu, nvidia, amd, npu · licence: Apache-2.0 · released 2021 · active

- **What it does:** Hardware-optimization wrappers that export and run Transformers, Diffusers, TIMM and Sentence-Transformers models through ONNX Runtime, OpenVINO and other back ends; it is how most Transformers.js ONNX models are produced.
- **Good at:** Converting a Hub model to ONNX with quantization for CPU, browser or NPU use.
- **Weak at:** Per-architecture export gaps; each back end has its own sub-package and version pins.
- **Research note (no link, unverified):** The Transformers.js docs name Optimum as the supported route for converting custom PyTorch, TensorFlow or JAX models to ONNX.
- **Links:** [Repo](https://github.com/huggingface/optimum)
- **Popularity:** 3,541 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “It is possible to export Transformers, Diffusers, Sentence Transformers and Timm models to the ONNX format and perform graph optimization as well as quantization easily.” [source](https://github.com/huggingface/optimum)

### Ternary Bonsai 2.5 27B (GGUF)

**neural-model** · by Prism ML · 27B (ternary, 1.76 bits per weight) params · needs about 7 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** A ternary-weight rebuild of Qwen3.8-27B in 5.93 GB, targeted at tool-calling and agentic coding, with multi-token-prediction variants; the Q2_0 files run on stock llama.cpp and PTQ1_0 needs a patched fork.
- **Good at:** Fits a 27B-class hybrid-attention model into 6-8 GB; the vendor says tool calling stays close to full precision (vendor claim, not checked here).
- **Weak at:** Quality claims come from the publisher's own whitepaper; some quant types still depend on a fork pending upstream review.
- **What people say:** One Mac mini M5 Pro (24GB) user reports about 22-25 tokens/s with the Q2 GGUF and says 128k context fits in memory, calling it pretty impressive for a small model and potentially useful for batch agentic coding. They later reported roughly doubling decode speed with speculative decoding in the Splash app using the PQ2_0 quant, though the comparison was not controlled. Another commenter pointed to an uncensored community variant for people who dislike the model's refusals.
- **Links:** [Hugging Face](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF) · [Repo](https://github.com/PrismML-Eng/Bonsai-demo)
- **Family** (as declared on Hugging Face): quantized from [Qwen3.8-27B](../mid-size-single-job-llms/mid-size-vision-language-models.md#qwen38-27b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50635106) · [2](https://news.ycombinator.com/item?id=50736824) · [3](https://news.ycombinator.com/item?id=50635850)
- **Popularity:** 3,704 GitHub stars · 1,168 Hugging Face likes · 962,541 recent downloads · licence on record: apache-2.0

### Transformers

**library** · by Hugging Face · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2018 · active

- **What it does:** The model-definition framework in Python for text, vision, audio and multimodal models; its architecture code is the reference that GGUF, ONNX, MLX and Transformers.js ports are made from.
- **Good at:** Day-one support for new architectures and a huge number of checkpoints; Hugging Face says it wants new models to move from transformers into llama.cpp with minimal effort.
- **Weak at:** Heavy install and full-precision memory use compared with GGUF or ONNX builds; API churn between major versions.
- **What people say:** A Hacker News commenter on the ggml news said transformers, accelerate and datasets 'break backwards compatibility constantly' and worried about more llama.cpp work being pulled toward HF's Python stack.
- **Links:** [Repo](https://github.com/huggingface/transformers)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47088037)
- **Popularity:** 169,556 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Transformers is the model-definition framework for machine learning models in text, computer vision, audio, video, and multimodal tasks.” [source](https://github.com/huggingface/transformers)
- **Discussions that name it:** [1](https://github.com/huggingface/transformers/pull/43451) · [2](https://github.com/huggingface/transformers/pull/46419) · [3](https://github.com/huggingface/transformers/pull/21785) · [4](https://github.com/huggingface/transformers/pull/22289)

### Unsloth (Studio and GGUF publisher)

**tool-app** · by Unsloth · memory need unknown · runs on cpu, nvidia, apple · licence: Apache-2.0 (code); each published quant follows its base model's licence · released 2023 · active

- **What it does:** A local UI and library to run and fine-tune LLMs and diffusion models, and the most-downloaded publisher of dynamic-quant GGUFs on the Hub (Qwen3.8-27B-GGUF alone has over 8 million downloads).
- **Good at:** Fast same-day GGUF quants of new releases, many quant sizes per model, QLoRA fine-tuning recipes with low VRAM.
- **Weak at:** Quant choice is large and confusing; quality claims for individual dynamic quants are hard to check.
- **What people say:** On the ggml-joins-HF thread, readers called Unsloth's docs and quants 'a very trustworthy brand'; its maintainer replied that systematic quant benchmarking costs about $20 per quant on 8 GPUs and is still being worked out.
- **Links:** [Hugging Face](https://huggingface.co/unsloth) · [Repo](https://github.com/unslothai/unsloth)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47088037)
- **Popularity:** 80,694 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50724576) · [2](https://news.ycombinator.com/item?id=50736824)

### WhisperKit CoreML models

**neural-model** · by Argmax · 39M-1.5B (Whisper sizes) params · needs about 0.1 GB of memory (estimate) · runs on apple · licence: MIT · released 2024-02 · active

- **What it does:** CoreML builds of Whisper for Apple silicon, the model store behind the WhisperKit Swift package.
- **Good at:** On-device iPhone and Mac transcription using the Neural Engine; about 107 million downloads, second only to MiniLM, mostly app auto-downloads.
- **Weak at:** Apple platforms only; it is Whisper underneath, so it keeps Whisper's habits (hallucination on silence).
- **What people say:** The WhisperKit maintainer says longform transcription is sped up by splitting audio at the longest low-energy silence with a WebRTC-style VAD, which lets many concurrent inference requests run through CoreML's async prediction API. They add that Whisper already handles silent chunks cheaply by stopping after prefill, though a good VAD model could skip the roughly 100ms encoder run.
- **Links:** [Hugging Face](https://huggingface.co/argmaxinc/whisperkit-coreml)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47678515)
- **Popularity:** 217 Hugging Face likes · 106,335,267 recent downloads · licence on record: mit

### Chronos-2

**neural-model** · by Amazon (AutoGluon mirror) · 120M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2025-10 · superseded

- **What it does:** A pretrained time-series forecasting model that predicts new series without training, including with extra covariates.
- **Good at:** Zero-shot forecasting on CPU; the autogluon mirror shows about 80 million downloads, most likely automated pipeline pulls.
- **Weak at:** Forecasts only; no explanations; very long horizons need care.
- **What people say:** Commenters describe Chronos-2 as the current state of the art in time-series foundation models, built on a T5-style architecture much like an LLM, except that tokens map to real-valued subintervals. They say the promise mirrors LLMs: pretrain on large, varied time-series data and transfer to different use cases, though they advise checking what data the model was trained on.
- **Links:** [Hugging Face](https://huggingface.co/amazon/chronos-2)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46375288) · [2](https://news.ycombinator.com/item?id=46363153)
- **Popularity:** 508 Hugging Face likes · 10,964,371 recent downloads · licence on record: apache-2.0

## Where to watch

- huggingface.co/models?sort=trending and ?apps=llama.cpp
- ggml-org, unsloth, bartowski, mlx-community, lmstudio-community, litert-community, onnx-community on the Hub
- huggingface/hub-docs and huggingface_hub releases
- r/LocalLLaMA
- Hugging Face forum (discuss.huggingface.co) Site Feedback and Beginners boards
