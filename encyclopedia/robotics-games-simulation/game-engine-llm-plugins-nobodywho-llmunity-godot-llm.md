# Game-engine LLM plugins (NobodyWho, LLMUnity, godot-llm)

*Family: [Robotics, games & simulation](README.md) · 8 entries · maturity: moving-fast · researched 2026-12-02*

Plugins that embed a local language model (usually llama.cpp) in a game engine so NPCs can talk, reason and call functions without a cloud API.

**Uses:** Dynamic NPC dialogue in Godot or Unity games; Tool-calling characters that act on game state; On-device chat and assistants on mobile; Speech in and out for characters using local STT/TTS

## State of play

Almost all plugins wrap llama.cpp (or a Rust engine built on it) so any GGUF model works, with the model usually 1B to 8B and shipped or downloaded alongside the game. NobodyWho (Rust core, EUPL licence) now covers Godot, Flutter, Kotlin, Swift, React Native and Python with tool calling and speech; LLMUnity is the leading Unity package; Unreal and Godot-only options are smaller. GPU backend support is the recurring issue (AMD on Windows, Vulkan, iOS libraries). Models for games are tiny and fine-tuned, but shipping 2-8 GB of weights with a game remains a real distribution problem.

## What's still missing

Overlaps with the NPC dialogue category (NobodyWho, LLMUnity and godot-llm already appear there); this category emphasises the engine-integration view. No mature, actively maintained Unreal-first plugin with broad GPU support was found.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Llama-Unreal (UELlama)](#llama-unreal-uellama) | library | 4 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [LLamaSharp](#llamasharp) | library | 4 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | active |
| [LLM for Unity (LLMUnity)](#llm-for-unity-llmunity) | library | 4 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 | maintained |
| [NobodyWho](#nobodywho) | library | 2 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | EUPL-1.2 | active |
| [NVIDIA In-Game Inferencing (NVIGI)](#nvidia-in-game-inferencing-nvigi) | library | 8 GB | ≤16 GB | nvidia | custom NVIDIA SDK licence (see repo) | active |
| [Unity Inference Engine (formerly Sentis)](#unity-inference-engine-formerly-sentis) | library | 2 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser | Unity package terms (free with Unity); models on the Hub have their own licences | active |
| [godot-llm](#godot-llm) | library | 4 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [whisper.unity](#whisperunity) | library | 1 GB | ≤16 GB | cpu, nvidia, apple, phone | MIT | stale |

## Entries

### Llama-Unreal (UELlama)

**library** · by getnamo (community) · n/a (any GGUF model) params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023-11 · maintained

- **What it does:** A llama.cpp plugin for Unreal Engine 5 with Blueprint nodes for chat and basic RAG.
- **Good at:** Lets Blueprint-only teams run a local model.
- **Weak at:** Build and module-loading problems are common; the author discusses refactoring to a more modern backend API.
- **What people say:** The most commented issue is the plugin failing to load its UELlama module; others are build errors and RAG setup questions.
- **Links:** [Repo](https://github.com/getnamo/Llama-Unreal)
- **Discussion:** [1](https://github.com/getnamo/Llama-Unreal/issues/7) · [2](https://github.com/getnamo/Llama-Unreal/issues/17)
- **Popularity:** 197 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/getnamo/Llama-Unreal/issues/43)

### LLamaSharp

**library** · by SciSharp community · n/a (any GGUF model) params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2023-05 · active

- **What it does:** A C# / .NET binding to llama.cpp that is commonly used in Unity and other .NET game projects for local LLMs.
- **Good at:** A native .NET API with GPU backends and active updates, including Gemma 3n support work.
- **Weak at:** Needs the matching native llama.cpp binaries for each version.
- **What people say:** The busy threads are performance regressions after version upgrades and model-support pull requests.
- **Links:** [Repo](https://github.com/SciSharp/LLamaSharp) · [Home](https://scisharp.github.io/LLamaSharp/)
- **Discussion:** [1](https://github.com/SciSharp/LLamaSharp/issues/225) · [2](https://github.com/SciSharp/LLamaSharp/pull/1248)
- **Popularity:** 3,833 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “LLamaSharp is a cross-platform library to run 🦙LLaMA model (and others) on your local device.” [source](https://github.com/SciSharp/LLamaSharp)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41142758) · [2](https://news.ycombinator.com/item?id=41132404) · [3](https://news.ycombinator.com/item?id=41136463)

### LLM for Unity (LLMUnity)

**library** · by UndreamAI · n/a (any GGUF model) params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 · released 2023-12 · maintained

- **What it does:** A Unity package that runs GGUF models through llama.cpp with a character/chat component, RAG, model downloading and mobile builds, backed by the LlamaLib C++ library.
- **Good at:** The most polished way to put a local LLM into a Unity game; Android and iOS samples.
- **Weak at:** Past issues include crashes on AMD GPUs under Windows and failing to load the iOS library; last release push 2026-04.
- **What people say:** A well-known issue reports editor crashes on an AMD RX 6800 XT that the maintainer attributes to upstream llama.cpp; another thread has iOS library load failures.
- **Links:** [Repo](https://github.com/undreamai/LLMUnity) · [Home](https://github.com/undreamai/LlamaLib)
- **Discussion:** [1](https://github.com/undreamai/LLMUnity/issues/202) · [2](https://github.com/undreamai/LLMUnity/issues/286)
- **Popularity:** 1,743 GitHub stars · licence on record: Apache-2.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Larger models will typically not work due to the limited mobile hardware.” [source](https://github.com/undreamai/LLMUnity)
- **Discussions that name it:** [1](https://github.com/undreamai/LLMUnity/issues/294)

### NobodyWho

**library** · by NobodyWho (Danish indie studio and contributors) · n/a (runs any GGUF chat model) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: EUPL-1.2 · released 2024-09 · active

- **What it does:** A Rust inference engine with bindings for Godot, Flutter, Kotlin, Swift, React Native and Python that runs local chat LLMs with type-safe tool calling, image and audio input, Whisper STT, local TTS and a classifier mode.
- **Good at:** The widest platform coverage including Android and iOS (except Godot on iOS), schema-free tool calling and active development (Vulkan and OpenCL linking, an experimental OpenAI-compatible server).
- **Weak at:** No Unity or Unreal binding; the EUPL copyleft licence can be a concern for closed games; Godot has no iOS export.
- **What people say:** The Godot asset library lists it as 'Local LLMs for dialogue'; the tracker's busiest pull requests are about dynamic GGML/llama.cpp linking and Vulkan/OpenCL builds, meaning users mostly care about GPU speed and packaging.
- **Links:** [Repo](https://github.com/nobodywho-ooo/nobodywho) · [Home](https://docs.nobodywho.ooo)
- **Discussion:** [1](https://github.com/nobodywho-ooo/nobodywho/pull/608) · [2](https://github.com/nobodywho-ooo/nobodywho/pull/750)
- **Popularity:** 1,718 GitHub stars · licence on record: EUPL-1.2
- **How it works, from the project's page** (picked by a model, not rewritten): “NobodyWho is an inference engine that lets you run LLMs locally and efficiently.” [source](https://github.com/nobodywho-ooo/nobodywho)
- **Discussions that name it:** [1](https://github.com/nobodywho-ooo/nobodywho/pull/707) · [2](https://github.com/nobodywho-ooo/nobodywho/pull/691)

### NVIDIA In-Game Inferencing (NVIGI)

**library** · by NVIDIA · n/a (wraps SLMs and speech models) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: custom NVIDIA SDK licence (see repo) · released 2025-02 · active

- **What it does:** An open-sourced SDK that integrates local language, speech and other models into games on RTX GPUs, the local-inference part of NVIDIA ACE.
- **Good at:** Tuned for sharing the GPU with game rendering; plugin architecture.
- **Weak at:** Windows and NVIDIA RTX only (minimum 8 GB VRAM, 12 GB recommended); some plugins need RTX 40-series.
- **Research note (no link, unverified):** Little independent commentary found; adoption looks limited to studios already in NVIDIA's developer programme.
- **Links:** [Repo](https://github.com/NVIDIA-RTX/NVIGI-Core) · [Home](https://developer.nvidia.com/rtx/in-game-inferencing)
- **Popularity:** 48 GitHub stars

### Unity Inference Engine (formerly Sentis)

**library** · by Unity Technologies · n/a (runs ONNX models; Hub has Whisper-tiny, Phi-1.5, JETS TTS, TinyStories and more) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser · licence: Unity package terms (free with Unity); models on the Hub have their own licences · released 2023-09 · active

- **What it does:** Unity's built-in neural-network runtime for ONNX models on every Unity platform, with example models published on Hugging Face.
- **Good at:** No native plugin to ship; runs small models on GPU or CPU on all Unity targets, including WebGL.
- **Weak at:** Not llama.cpp: large modern LLMs are not supported as well; mainly small models such as speech and vision.
- **Research note (no link, unverified):** Community conversions like LFM2.5-VL-450M Sentis builds appear on the Hub, suggesting people use it for small on-device models.
- **Links:** [Hugging Face](https://huggingface.co/unity/inference-engine-whisper-tiny) · [Repo](https://github.com/Unity-Technologies/sentis-samples) · [Home](https://unity.com/features/sentis)
- **Popularity:** 359 GitHub stars · 60 Hugging Face likes · 159 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/Unity-Technologies/sentis-samples/pull/26) · [2](https://github.com/Unity-Technologies/sentis-samples/issues/2) · [3](https://github.com/Unity-Technologies/sentis-samples/issues/4)

### godot-llm

**library** · by Adriankhl (community) · n/a (any GGUF model) params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024-04 · stale

- **What it does:** A Godot GDExtension that runs llama.cpp models and an embedding/RAG helper inside Godot 4.
- **Good at:** Includes a vector-database style knowledge base for RAG in-engine.
- **Weak at:** Not updated since 2024-06; building on Windows or Linux has been difficult.
- **What people say:** Issues are about build failures on Windows and Arch Linux and editor crashes; NobodyWho has taken over most new Godot users.
- **Links:** [Repo](https://github.com/Adriankhl/godot-llm)
- **Discussion:** [1](https://github.com/Adriankhl/godot-llm/issues/2) · [2](https://github.com/Adriankhl/godot-llm/issues/12)
- **Popularity:** 251 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=37854216) · [2](https://github.com/Adriankhl/godot-llm/issues/4) · [3](https://github.com/Adriankhl/godot-llm/issues/10)

### whisper.unity

**library** · by Macoron (community) · n/a (Whisper models) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: MIT · released 2023-03 · stale

- **What it does:** Runs Whisper speech-to-text locally in Unity through whisper.cpp, for voice input to NPC dialogue.
- **Good at:** Offline voice commands and transcription inside a Unity game.
- **Weak at:** Not updated since 2025-04.
- **Research note (no link, unverified):** Used together with LLM plugins in voice-controlled NPC demos.
- **Links:** [Repo](https://github.com/Macoron/whisper.unity)
- **Popularity:** 762 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “It provides high-performance inference of OpenAI's Whisper automatic speech recognition (ASR) model running on your local machine.” [source](https://github.com/Macoron/whisper.unity)
- **Discussions that name it:** [1](https://github.com/Macoron/whisper.unity/issues/70) · [2](https://github.com/Macoron/whisper.unity/issues/88) · [3](https://github.com/Macoron/whisper.unity/issues/20) · [4](https://github.com/Macoron/whisper.unity/issues/23)

## Where to watch

- nobodywho-ooo
- undreamai
- Godot Asset Library (AI category)
- r/gamedev, r/godot, r/Unity3D
- r/LocalLLaMA
