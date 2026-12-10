# Local LLM desktop front ends and launchers (LM Studio, Jan, GPT4All, KoboldCpp, llamafile, SillyTavern)

*Family: [Runtimes, tooling & serving](README.md) · 13 entries · maturity: mature · researched 2026-12-02*

Give a point-and-click or browser interface for downloading, loading and chatting with local open-weight models, usually on top of llama.cpp.

**Uses:** chat with a local model without a terminal; serve an OpenAI-compatible endpoint for other apps; roleplay and long-form story writing; private document chat (RAG); ship one-file model demos

## State of play

Nearly every desktop app is a wrapper around llama.cpp (with MLX added on Mac in LM Studio and a few others), so model support follows llama.cpp releases. LM Studio is the polished closed-source freeware default, Jan is the open-source (Apache-2.0) alternative, KoboldCpp is the single-file power-user and roleplay option that now bundles image, speech and music generation, and SillyTavern is a pure front end for character chat that needs a separate backend. GPT4All, once the beginner default, has had no release since 2024 on the page read and users openly ask whether it is dead. Newer entrants (Unsloth Studio, Lemonade, Atomic Chat, the 'Llama' menu-bar app) are being listed alongside the older apps in the Hugging Face 'Use this model' menu. Open problems are model-template and KV-cache regressions after each new architecture lands, and the fact that most apps give little guidance on whether a model will actually fit.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AnythingLLM](#anythingllm) | tool-app | 2 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [Jan](#jan) | tool-app | 2 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 (GitHub's licence detector reports it as undetermined, the README says Apache 2.0) | active |
| [KoboldCpp](#koboldcpp) | tool-app | 2 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | AGPL-3.0 (bundled ggml, llama.cpp, stable-diffusion.cpp etc. keep their MIT/Apache licences) | active |
| [Lemonade](#lemonade) | tool-app | 2 GB | ≤16 GB | cpu, nvidia, amd, apple, npu | Apache-2.0 | active |
| [llamafile](#llamafile) | tool-app | 1 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 (changes to llama.cpp and whisper.cpp are MIT) | maintained |
| [LM Studio](#lm-studio) | tool-app | 2 GB | ≤16 GB | cpu, nvidia, amd, apple | closed-source freeware; the Hugging Face docs page says free for personal and commercial use (older write-ups say commercial use needed a paid licence, so read the current terms); CLI 'lms' is MIT | active |
| [LocalAI](#localai) | tool-app | 2 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | active |
| [Ollama](#ollama) | tool-app | 1 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | active |
| [Open WebUI](#open-webui) | tool-app | 1 GB | ≤16 GB | cpu, nvidia | custom Open WebUI licence that requires keeping the Open WebUI branding (earlier contributions under their original licences); not a plain OSI licence | active |
| [SillyTavern](#sillytavern) | tool-app | 0.5 GB | ≤16 GB | cpu, phone, browser | AGPL-3.0 | active |
| [TextGen (formerly text-generation-webui, 'oobabooga')](#textgen-formerly-text-generation-webui-oobabooga) | tool-app | 2 GB | ≤16 GB | cpu, nvidia, amd, apple | AGPL-3.0 | maintained |
| [Unsloth Studio (Unsloth Desktop)](#unsloth-studio-unsloth-desktop) | tool-app | 4 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 per the repository metadata (check the repo for the licence of the UI components) | active |
| [GPT4All](#gpt4all) | tool-app | 4 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | stale |

## Entries

### AnythingLLM

**tool-app** · by Mintplex Labs · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2023-06 · active

- **What it does:** Local-first desktop and Docker app for chatting with your documents and running agents; connects to bundled or external local model servers.
- **Good at:** Out-of-the-box document workspace without wiring a vector store yourself.
- **Weak at:** Relies on an external runtime for heavy models; timeouts have been reported when paired with other local servers on long prompts.
- **What people say:** A Lemonade user hit repeated curl timeouts when AnythingLLM sent large prompts, fixed by raising the server's global timeout.
- **Links:** [Repo](https://github.com/Mintplex-Labs/anything-llm)
- **Discussion:** [1](https://github.com/lemonade-sdk/lemonade/issues/1364)
- **Popularity:** 68,868 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50637061) · [2](https://github.com/Mintplex-Labs/anything-llm/issues/2962) · [3](https://github.com/Mintplex-Labs/anything-llm/issues/898)

### Jan

**tool-app** · by Jan (janhq) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 (GitHub's licence detector reports it as undetermined, the README says Apache 2.0) · released 2023-08 · active

- **What it does:** Open-source desktop chat app built on Tauri and llama.cpp, with a local server on port 1337, MCP tool support, custom assistants and optional cloud providers in the same UI.
- **Good at:** Open, auditable code; local-first storage with no account; engine variants for CPU, Vulkan, CUDA, ROCm and Metal.
- **Weak at:** UI is described as rougher than LM Studio's and hardware tuning is less granular; occasional regressions in model download between versions.
- **What people say:** Reviewers value it for privacy and for being Apache-licensed but say it is still maturing. A Linux user reported model downloads stalling in one release and confirmed it fixed in a later one.
- **Links:** [Repo](https://github.com/janhq/jan) · [Home](https://jan.ai)
- **Discussion:** [1](https://dev.to/synsun/running-local-llms-in-2026-ollama-lm-studio-and-jan-compared-121c) · [2](https://github.com/janhq/jan/issues/7728)
- **Popularity:** 46,354 GitHub stars
- **Discussions that name it:** [1](https://github.com/janhq/jan/pull/9241) · [2](https://github.com/janhq/jan/pull/9129)

### KoboldCpp

**tool-app** · by LostRuins (community) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: AGPL-3.0 (bundled ggml, llama.cpp, stable-diffusion.cpp etc. keep their MIT/Apache licences) · released 2023-03 · active

- **What it does:** Single-file launcher around llama.cpp with the KoboldAI Lite web UI, story and adventure modes, and bundled image, video, Whisper speech-to-text, TTS and ACE-Step music generation plus MCP tool support.
- **Good at:** Zero-install single binary; very wide backend choice (CPU, Vulkan, CUDA, ROCm, Metal, Termux on Android); good long-form writing features such as world info and memory.
- **Weak at:** Intel Macs need a source build; Docker is expert-only; GPU-layer autofit is only an estimate and may need hand tuning.
- **What people say:** Active maintainer who answers bug threads quickly; users report that context shift plus quantised KV cache broke on new Gemma releases until later builds, and the maintainer asks reporters to test the rolling build first.
- **Links:** [Repo](https://github.com/LostRuins/koboldcpp)
- **Discussion:** [1](https://github.com/LostRuins/koboldcpp/issues/2088)
- **Popularity:** 12,442 GitHub stars · licence on record: AGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “KoboldCpp is free and open-source software for running GGUF large language models (LLMs) on your own computer.” [source](https://github.com/LostRuins/koboldcpp)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Chat with an AI assistant, write stories, roleplay, or connect other apps to a local API.” “Local text generation: Run any GGUF language model to generate text in chat, adventure, instruct, or story writing modes.” [source](https://github.com/LostRuins/koboldcpp)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50252072) · [2](https://news.ycombinator.com/item?id=50115398) · [3](https://github.com/LostRuins/koboldcpp/issues/492)

### Lemonade

**tool-app** · by Lemonade SDK (AMD-backed open project) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, npu · licence: Apache-2.0 · released 2025-05 · active

- **What it does:** Local AI server and model manager that serves OpenAI, Anthropic and Ollama style APIs over llama.cpp, vLLM, FastFlowLM and Ryzen AI NPU engines, plus whisper.cpp, Kokoro and stable-diffusion.cpp for speech and images.
- **Good at:** Best route to AMD Ryzen AI NPU and hybrid models; one server for chat, speech, image and classification.
- **Weak at:** Many backends are marked experimental; GPU support lists are limited to specific architectures.
- **What people say:** Linux NPU support was a long-running request, and users have reported timeouts on large prompts and an NPU-detection regression inside Docker after a major release.
- **Links:** [Repo](https://github.com/lemonade-sdk/lemonade) · [Home](https://lemonade-server.ai)
- **Discussion:** [1](https://github.com/lemonade-sdk/lemonade/issues/1364)
- **Popularity:** 6,324 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/lemonade-sdk/lemonade/issues/5) · [2](https://github.com/lemonade-sdk/lemonade/pull/1559) · [3](https://github.com/lemonade-sdk/lemonade/pull/3697) · [4](https://github.com/lemonade-sdk/lemonade/pull/3930)

### llamafile

**tool-app** · by Mozilla.ai · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 (changes to llama.cpp and whisper.cpp are MIT) · released 2023-09 · maintained

- **What it does:** Packs model weights and a llama.cpp-based runtime into a single executable that runs on most operating systems via Cosmopolitan Libc; also ships whisperfile for speech-to-text.
- **Good at:** Distribute one file to a non-technical user and it just runs; good for offline demos and USB-stick deployment.
- **Weak at:** Windows refuses executables over 4 GB so big models need external weights; since 0.10 the build system was changed and some classic-edition features may be missing.
- **Research note (no link, unverified):** Older issue threads are mostly about GPU detection (AMD HIP, LLaVA loading, embedded kernels) rather than the packaging idea itself.
- **Links:** [Repo](https://github.com/mozilla-ai/llamafile)
- **Popularity:** 26,767 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50265182) · [2](https://news.ycombinator.com/item?id=49501874) · [3](https://github.com/mozilla-ai/llamafile/issues/188) · [4](https://github.com/mozilla-ai/llamafile/issues/104)

### LM Studio

**tool-app** · by LM Studio (company) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: closed-source freeware; the Hugging Face docs page says free for personal and commercial use (older write-ups say commercial use needed a paid licence, so read the current terms); CLI 'lms' is MIT · released 2023 · active

- **What it does:** Desktop app with a Hugging Face model browser, chat UI, side-by-side comparison and a local OpenAI-compatible server. Runs GGUF through llama.cpp and MLX models on Apple silicon.
- **Good at:** Easiest path from zero to a running local model; clear controls for GPU offload and context length; developer API and CLI.
- **Weak at:** Not open source; needs a desktop session so it is awkward on headless boxes; being an Electron app it carries a noticeable baseline memory cost.
- **What people say:** Comparison write-ups praise the model browser and live tokens-per-second feedback and call the UI more polished than Jan's. Users file feature requests for newer KV-cache compression types and ask for a free-form extra-parameters field so they can pass llama-server flags the UI does not expose.
- **Links:** [Repo](https://github.com/lmstudio-ai/lms) · [Home](https://lmstudio.ai/)
- **Discussion:** [1](https://dev.to/synsun/running-local-llms-in-2026-ollama-lm-studio-and-jan-compared-121c) · [2](https://github.com/lmstudio-ai/lmstudio-bug-tracker/issues/1719)
- **Popularity:** 5,461 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50711021) · [2](https://news.ycombinator.com/item?id=50710411)

### LocalAI

**tool-app** · by Ettore Di Giacinto (mudler) and community · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2023-03 · active

- **What it does:** Self-hosted drop-in OpenAI-style API engine that serves LLMs, vision, voice, image and video models on whatever hardware is available.
- **Good at:** One server covering several modalities behind a familiar API.
- **Weak at:** Broad scope means many backends of varying maturity.
- **What people say:** Users report a Docker error, 'no matching manifest for windows/amd64', when starting LocalAI on Windows. One thread reports a Java LocalAiChatModel client that times out with InterruptedIOException even after the timeout was raised.
- **Links:** [Repo](https://github.com/mudler/LocalAI)
- **Discussion:** [1](https://stackoverflow.com/questions/77096001) · [2](https://stackoverflow.com/questions/77257074)
- **Popularity:** 50,664 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “LocalAI runs open models for chat, images, speech and video on your own machines.” [source](https://github.com/mudler/LocalAI)
- **Discussions that name it:** [1](https://github.com/mudler/LocalAI/issues/1592) · [2](https://github.com/mudler/LocalAI/issues/771)

### Ollama

**tool-app** · by Ollama · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2023-06 · active

- **What it does:** Headless-friendly local model server with a one-line pull-and-run CLI, a stable REST and OpenAI-compatible API and a desktop app; can pull GGUF straight from the Hugging Face Hub.
- **Good at:** Scriptable, stable, lightweight; the default backend many other tools expect.
- **Weak at:** No GUI of its own beyond the basic app; RamaLama's README notes Ollama's model files are no longer compatible with plain llama.cpp.
- **What people say:** Comparison posts praise its CLI and stable API and say the lack of a rich GUI forces a terminal or a third-party front end.
- **Links:** [Repo](https://github.com/ollama/ollama) · [Home](https://ollama.com)
- **Discussion:** [1](https://dev.to/synsun/running-local-llms-in-2026-ollama-lm-studio-and-jan-compared-121c)
- **Popularity:** 188,919 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50728617) · [2](https://news.ycombinator.com/item?id=50728838) · [3](https://news.ycombinator.com/item?id=50728667)

### Open WebUI

**tool-app** · by Open WebUI · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: custom Open WebUI licence that requires keeping the Open WebUI branding (earlier contributions under their original licences); not a plain OSI licence · released 2023-10 · active

- **What it does:** Self-hosted browser UI that talks to Ollama and any OpenAI-compatible server, with accounts, RAG, tools and agent support; Docker images come in main, slim, cuda and ollama-bundled variants.
- **Good at:** Multi-user home or team chat front end for a local server; large feature set.
- **Weak at:** Branding clause in the licence; the full image carries local embedding dependencies so it is heavier than a plain chat page.
- **What people say:** Commenters run Open WebUI as the front end for local models, often as a Docker container on a home server with llama.cpp or LiteLLM behind it. One calls a customized setup pretty great, and another says it has replaced most of their conversational cloud use.
- **Links:** [Repo](https://github.com/open-webui/open-webui)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50698593) · [2](https://news.ycombinator.com/item?id=50604665) · [3](https://news.ycombinator.com/item?id=50594364) · [4](https://news.ycombinator.com/item?id=50562661)
- **Popularity:** 160,100 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Connect local models through Ollama, use OpenAI-compatible APIs for local and cloud models, or add agents through Agent Client Protocol (ACP) .” [source](https://github.com/open-webui/open-webui)
- **Discussions that name it:** [1](https://github.com/open-webui/open-webui/issues/8074)

### SillyTavern

**tool-app** · by SillyTavern community · needs about 0.5 GB of memory (estimate) · runs on cpu, phone, browser · licence: AGPL-3.0 · released 2023-02 · active

- **What it does:** Locally hosted Node.js front end for character chat with lorebooks (World Info), visual novel mode, image and TTS hooks and auto-translate; it does not run models itself but connects to KoboldCpp, Ooba, Tabby, OpenAI-style APIs and others.
- **Good at:** Deep roleplay and prompt-management controls; works with almost any backend; runs on Termux.
- **Weak at:** Steep learning curve; needs a separate inference backend; reasoning-model handling has produced bugs (for example duplicated think blocks after swiping).
- **Research note (no link, unverified):** Seen as the power-user front end of choice for roleplay; the issue tracker is dominated by feature requests (swipes on every message, RAG docs) and reasoning-block handling bugs.
- **Links:** [Repo](https://github.com/SillyTavern/SillyTavern)
- **Popularity:** 36,337 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49717062) · [2](https://news.ycombinator.com/item?id=50730927)

### TextGen (formerly text-generation-webui, 'oobabooga')

**tool-app** · by oobabooga (community) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: AGPL-3.0 · released 2022-12 · maintained

- **What it does:** Now packaged as an offline desktop app with portable builds; switches between llama.cpp, ik_llama.cpp, Transformers, ExLlamaV3 and TensorRT-LLM backends without restarting and adds LoRA training and a diffusers image tab.
- **Good at:** The one front end that exposes many backends and quant formats including EXL3 and Transformers loaders, plus LoRA training.
- **Weak at:** Portable builds only cover GGUF; EXL3, Transformers and training need the full install of about 10 GB.
- **Research note (no link, unverified):** Long-standing tinkerer favourite.
- **Links:** [Repo](https://github.com/oobabooga/textgen)
- **Popularity:** 47,759 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49404999) · [2](https://github.com/oobabooga/textgen/issues/3759) · [3](https://github.com/oobabooga/textgen/issues/1456)

### Unsloth Studio (Unsloth Desktop)

**tool-app** · by Unsloth · needs about 4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 per the repository metadata (check the repo for the licence of the UI components) · released 2026 · active

- **What it does:** Local UI from the fine-tuning project to run and train LLMs and diffusion models; supports GGUF, MLX and Unsloth's own models and appears in the Hugging Face 'Use this model' menu.
- **Good at:** Joins running and fine-tuning in one app and ships Unsloth's Dynamic GGUF quantisations.
- **Weak at:** Young product; the research did not verify packaging details beyond the repo and the Hub docs.
- **What people say:** One user in the GPT4All thread says they are switching to it from GPT4All and LM Studio.
- **Links:** [Repo](https://github.com/unslothai/unsloth) · [Home](https://unsloth.ai/docs)
- **Discussion:** [1](https://github.com/nomic-ai/gpt4all/issues/3558)
- **Popularity:** 80,694 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50736824) · [2](https://news.ycombinator.com/item?id=50645378) · [3](https://news.ycombinator.com/item?id=50635553) · [4](https://news.ycombinator.com/item?id=50610474)

### GPT4All

**tool-app** · by Nomic · needs about 4 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2023-03 · stale

- **What it does:** Cross-platform desktop chat app with a LocalDocs feature for private chat over your own files, plus a Python package.
- **Good at:** Low hardware floor and simple setup; LocalDocs was an early easy RAG feature.
- **Weak at:** The README's newest dated release is mid-2024 and the repo shows no commits after May 2025, so new architectures and newer model families are not supported promptly.
- **What people say:** An issue titled 'Development stopped?' has dozens of replies, and one commenter says they are migrating to Unsloth Studio and deleting GPT4All and LM Studio.
- **Links:** [Repo](https://github.com/nomic-ai/gpt4all)
- **Discussion:** [1](https://github.com/nomic-ai/gpt4all/issues/3558)
- **Popularity:** 77,333 GitHub stars · licence on record: MIT
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The Linux build is x86-64 only (no ARM).” [source](https://github.com/nomic-ai/gpt4all)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47704620) · [2](https://news.ycombinator.com/item?id=47705602) · [3](https://news.ycombinator.com/item?id=47517877)

## Where to watch

- r/LocalLLaMA
- github.com/ggml-org/llama.cpp releases
- huggingface.co/docs/hub/local-apps
- lmstudio-ai/lmstudio-bug-tracker
- r/SillyTavernAI
- LostRuins/koboldcpp releases
