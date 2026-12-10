# Self-hosted model servers with built-in galleries

*Family: [Ecosystems, hubs & catalogs](README.md) · 12 entries · maturity: moving-fast · researched 2026-12-02*

Model servers and desktop runners that download, list and run open model files from a built-in catalogue, so a user can pick a model from a menu instead of finding weights by hand.

**Uses:** Replace a cloud API with a home server; Serve STT, TTS, image and chat from one box; Use AMD NPUs or iGPUs; Browse a curated list of quantized chat models and download one with a click; Pull a named model from a registry with one command and serve it over an OpenAI-style API; Run a catalogue of vision, speech and embedding models next to chat models; Switch between models in a local desktop chat app without touching a terminal; Give a team one local server that everyone on the network can query

## State of play

Most people who run models locally now start from a gallery rather than from raw weight files. Ollama's registry and LM Studio's catalogue are the most used entry points, and Jan and GPT4All offer desktop-first catalogues. Server-side projects such as LocalAI and Xinference ship their own lists of supported models, and llamafile packages model and runtime into one file. Many galleries are thin wrappers over Hugging Face files, so the real question is which quantization and which runtime a given entry uses. Recent changes include more vision and embedding models in the galleries and more support for the same file across several runners.

## What's still missing

Galleries rarely state footprint, context limit or tested hardware for each model, so the user must check file size against memory. Entries can point to repackaged copies whose licence differs from the upstream model, and model licences are often custom terms rather than OSI open source. Some catalogues mix free local models with paid cloud models, so the list must be filtered for local use. Several projects in this group are closed source (LM Studio) or have a slower release cadence than the models they list.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Docker Model Runner](#docker-model-runner) | tool-app | ? | ? | cpu, nvidia, apple | Apache-2.0 (per the project metadata; container images carry extra terms) | active |
| [Jan (desktop app and model hub)](#jan-desktop-app-and-model-hub) | tool-app | ? | ? | cpu, nvidia, amd, apple | Apache-2.0 (per the official site) | active |
| [Lemonade](#lemonade) | tool-app | ? | ? | cpu, amd, nvidia, apple, npu | Apache-2.0 | active |
| [llamafile](#llamafile) | tool-app | 1 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 (changes to llama.cpp and whisper.cpp are MIT) | maintained |
| [llmfit](#llmfit) | tool-app | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [LM Studio (desktop app and llmster)](#lm-studio-desktop-app-and-llmster) | tool-app | ? | ? | cpu, nvidia, amd, apple | Proprietary freeware: licence for personal and internal business use, no source; hosted cloud tiers are paid | active |
| [LocalAI](#localai) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT (name and logo reserved) | active |
| [Ollama (registry and local server)](#ollama-registry-and-local-server) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT (source); free app; paid cloud tiers excluded here | active |
| [RamaLama](#ramalama) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [Xinference (Xorbits Inference)](#xinference-xorbits-inference) | tool-app | ? | ? | cpu, nvidia, amd, apple | Apache-2.0 (per the PyPI package metadata) | active |
| [GPT4All](#gpt4all) | tool-app | 4 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | stale |
| [OpenLLM (BentoML)](#openllm-bentoml) | tool-app | ? | ? | nvidia, cpu | Apache-2.0 (per the PyPI package metadata) | superseded |

## Entries

### Docker Model Runner

**tool-app** · by Docker · memory need unknown · runs on cpu, nvidia, apple · licence: Apache-2.0 (per the project metadata; container images carry extra terms) · released unknown · active

- **What it does:** A Docker-integrated runner that pulls packaged models and serves them through a local, OpenAI-compatible endpoint.
- **Good at:** Familiar workflow for people who already use Docker, with a model catalogue on Docker Hub.
- **Weak at:** Container images for CUDA variants carry NVIDIA base-layer terms in addition to the project licence.
- **What people say:** One commenter praises Docker Model Runner for being built on llama.cpp, which they see as a better base than Ollama's. Another notes that Apple GPU use is possible from containers through Docker's vLLM Metal backend.
- **Links:** [Repo](https://github.com/docker/model-runner) · [Home](https://docs.docker.com/ai/model-runner/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47089908) · [2](https://news.ycombinator.com/item?id=48530275)
- **Popularity:** 670 GitHub stars · licence on record: Apache-2.0

### Jan (desktop app and model hub)

**tool-app** · by janhq · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 (per the official site) · released unknown · active

- **What it does:** A desktop chat app with a built-in model hub that downloads local models and can also connect to remote APIs.
- **Good at:** Friendly interface for choosing and switching local models without a terminal.
- **Weak at:** Hub contents depend on upstream Hugging Face files; footprint and tested hardware are not always listed.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/janhq/jan) · [Home](https://jan.ai)
- **Popularity:** 46,354 GitHub stars

### Lemonade

**tool-app** · by AMD-sponsored community · memory need unknown · runs on cpu, amd, nvidia, apple, npu · licence: Apache-2.0 · released 2025 · active

- **What it does:** Local server for LLM, speech and image models with AMD XDNA2 NPU, ROCm and Vulkan backends and OpenAI/Ollama-compatible APIs.
- **Good at:** Best path to AMD NPUs and Strix Halo; GGUF, FLM and ONNX formats.
- **Weak at:** Backends differ by OS; NPU paths are partly Windows only.
- **Research note (no link, unverified):** About 6.3k stars and an active issue tracker.
- **Links:** [Repo](https://github.com/lemonade-sdk/lemonade) · [Home](https://lemonade-server.ai/models.html)
- **Popularity:** 6,324 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/lemonade-sdk/lemonade/issues/5) · [2](https://github.com/lemonade-sdk/lemonade/pull/3930)

### llamafile

**tool-app** · by Mozilla.ai · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 (changes to llama.cpp and whisper.cpp are MIT) · released 2023-09 · maintained

- **What it does:** A single-file packaging of a model with a built-in runtime; the file runs on several operating systems without an install step.
- **Good at:** Portable one-file distribution that is easy to hand to someone else.
- **Weak at:** Each file is one model, so the gallery is a set of separate downloads rather than a managed library.
- **What people say:** One 2023 commenter hopes llamafiles become a standard way to distribute local models. A 2024 commenter lists llamafile alongside Ollama as a self-hosting option.
- **Links:** [Repo](https://github.com/mozilla-ai/llamafile) · [Home](https://mozilla-ai.github.io/llamafile/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=38822935) · [2](https://news.ycombinator.com/item?id=40882722)
- **Popularity:** 26,767 GitHub stars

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

### LM Studio (desktop app and llmster)

**tool-app** · by LM Studio · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Proprietary freeware: licence for personal and internal business use, no source; hosted cloud tiers are paid · released 2023-05 · active

- **What it does:** A desktop app with a model catalogue that downloads and runs local models and exposes a local server.
- **Good at:** Clear catalogue with size and format hints and a local server for other tools.
- **Weak at:** Closed source, so the runtime cannot be audited or rebuilt; the licence is freeware, not open source.
- **What people say:** Several 2026 commenters say LM Studio is out of date and suggest newer stacks or Unsloth Desktop, which one says is better at finding settings that fit the hardware. One user reports slow generation with a large model fully offloaded to the GPU.
- **Links:** [Repo](https://github.com/lmstudio-ai/lmstudio-js) · [Home](https://lmstudio.ai)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50821670) · [2](https://news.ycombinator.com/item?id=50821659) · [3](https://news.ycombinator.com/item?id=50760997) · [4](https://news.ycombinator.com/item?id=50759426)

### LocalAI

**tool-app** · by Ettore Di Giacinto / community · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT (name and logo reserved) · released 2023 · active

- **What it does:** Self-hosted engine with OpenAI and Anthropic-compatible APIs and over 80 installable backends (llama.cpp, vLLM, whisper.cpp and its own).
- **Good at:** Wide modality coverage in one server; pulls from HF, Ollama and OCI registries.
- **Weak at:** Large surface area; backends are separate images that pull on demand.
- **What people say:** Users report a Docker error, 'no matching manifest for windows/amd64', when starting LocalAI on Windows. One thread reports a Java LocalAiChatModel client that times out with InterruptedIOException even after the timeout was raised.
- **Links:** [Repo](https://github.com/mudler/LocalAI)
- **Discussion:** [1](https://stackoverflow.com/questions/77096001) · [2](https://stackoverflow.com/questions/77257074)
- **Popularity:** 50,664 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “LocalAI runs open models for chat, images, speech and video on your own machines.” [source](https://github.com/mudler/LocalAI)
- **Discussions that name it:** [1](https://github.com/mudler/LocalAI/issues/1592) · [2](https://github.com/mudler/LocalAI/issues/771)

### Ollama (registry and local server)

**tool-app** · by Ollama · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT (source); free app; paid cloud tiers excluded here · released 2023-07 · active

- **What it does:** A local model server with a public model library; a single command downloads a quantized model and serves it over a local API.
- **Good at:** Simple pull-and-run workflow and a large public library of tagged models.
- **Weak at:** Library entries are repackaged copies, so the upstream licence and the exact quantization must be checked on each page.
- **What people say:** Commenters praise Ollama's organisation and user experience, arguing it is more than a thin layer over llama.cpp. One simply calls self-hosted Ollama the best option.
- **Links:** [Repo](https://github.com/ollama/ollama) · [Home](https://ollama.com/library)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40192852) · [2](https://news.ycombinator.com/item?id=49699736)
- **Popularity:** 188,919 GitHub stars · licence on record: MIT

### RamaLama

**tool-app** · by Containers project (Red Hat) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2024-09 · active

- **What it does:** A command-line tool that pulls models from several registries and runs them in a container or on the host with a matching runtime.
- **Good at:** Pulls from multiple model registries with one tool and picks a runtime for the local hardware.
- **Weak at:** Depends on container tooling for the isolated path; the list of supported runtimes changes between releases.
- **What people say:** Commenters describe RamaLama as a container-based alternative to Ollama from the Podman team. One found that a small model ran with uvx on Fedora without fuss, another reports it working on AMD hardware, and a third hit a startup error on first run.
- **Links:** [Repo](https://github.com/containers/ramalama) · [Home](https://ramalama.ai)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45386193) · [2](https://news.ycombinator.com/item?id=46196716) · [3](https://news.ycombinator.com/item?id=47790142)
- **Popularity:** 3,124 GitHub stars · licence on record: MIT

### Xinference (Xorbits Inference)

**tool-app** · by Xorbits · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 (per the PyPI package metadata) · released unknown · active

- **What it does:** A model serving framework with a built-in model list covering language, embedding, image, audio and rerank models, plus custom model registration.
- **Good at:** Covers many model types in one server with a single launch command.
- **Weak at:** Built-in model list is long and uneven, so each entry needs its own footprint and licence check.
- **What people say:** One thread reports slow responses, around 16 seconds even for simple prompts, and extra unwanted text in the output when serving Llama 3 8B through Xinference, and asks which configuration to change.
- **Links:** [Repo](https://github.com/xorbitsai/inference) · [Home](https://inference.readthedocs.io)
- **Discussion:** [1](https://stackoverflow.com/questions/78440609)

### GPT4All

**tool-app** · by Nomic · needs about 4 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2023-03 · stale

- **What it does:** A desktop runner with a curated model list and a local document feature for question answering over files.
- **Good at:** Runs on ordinary CPUs and includes a short, curated list of models.
- **Weak at:** The curated list is small and updated less often than the larger hubs.
- **What people say:** Commenters place GPT4All in a crowded group of desktop local-model apps that largely wrap llama.cpp, alongside Jan, LM Studio and PocketPal. One who tried it says it was not suitable for their needs, without giving details.
- **Links:** [Repo](https://github.com/nomic-ai/gpt4all) · [Home](https://www.nomic.ai/gpt4all)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47519359) · [2](https://news.ycombinator.com/item?id=47705602)
- **Popularity:** 77,333 GitHub stars · licence on record: MIT

### OpenLLM (BentoML)

**tool-app** · by BentoML · memory need unknown · runs on nvidia, cpu · licence: Apache-2.0 (per the PyPI package metadata) · released 2023-05 · superseded

- **What it does:** A command-line tool that started as a model gallery and serving wrapper, later reduced to a vLLM-based backend.
- **Good at:** Gives a repeatable way to serve a few supported open models behind an API.
- **Weak at:** Its docs now point to the BentoVLLM route, so it is not a good starting point for new setups; check the current BentoML pages before use.
- **What people say:** Users report install and startup errors: a 'bad marshal data' error after installing on Python 3.11, a build failure on RHEL ppc64le about a missing optimum version file, and a connection-refused error when calling the local HTTP client. One user asks how to expose a LangChain PDF chatbot as an API using OpenLLM or vLLM.
- **Links:** [Repo](https://github.com/bentoml/OpenLLM) · [Home](https://pypi.org/project/openllm/)
- **Discussion:** [1](https://stackoverflow.com/questions/77779488) · [2](https://stackoverflow.com/questions/77155775) · [3](https://stackoverflow.com/questions/76794069) · [4](https://stackoverflow.com/questions/77223081)

## Where to watch

- github.com/mudler/LocalAI
- github.com/lemonade-sdk/lemonade
- <https://ollama.com/blog>
- <https://github.com/ollama/ollama/releases>
- <https://github.com/xorbitsai/inference/releases>
- <https://github.com/mozilla-ai/llamafile/releases>
