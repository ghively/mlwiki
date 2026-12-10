# Microsoft Foundry Local and Windows on-device AI

*Family: [Ecosystems, hubs & catalogs](README.md) · 7 entries · maturity: moving-fast · researched 2026-12-02*

Microsoft's stack for running models on Windows PCs and Macs, from a local model runtime and SDK down to built-in OS models and the ONNX conversion and optimisation tools that feed them.

**Uses:** shipping offline Windows apps; NPU LLMs on Copilot+ PCs; Running an open chat or transcription model on a Windows laptop through a local REST endpoint or the Python SDK; Using the built-in Phi Silica model from a Windows app on a Copilot+ PC without shipping model weights; Converting and quantising a Hugging Face model to ONNX for NPU or GPU execution with Olive; Trying catalogue models from VS Code with the AI Toolkit extension before writing code; Running a custom ONNX model inside a Windows app through Windows ML with hardware selection across CPU, GPU and NPU

## State of play

The stack has three layers. Foundry Local runs open models on the device and is available on Windows, macOS (Apple silicon) and Linux, with no Azure subscription needed according to its documentation. Its catalogue covers chat models such as GPT OSS, Qwen, DeepSeek, Mistral and Phi, plus Whisper for transcription. Windows AI APIs expose built-in models that ship with the OS, Phi Silica being the main one, and these need a Copilot+ PC with an NPU. Windows ML and ONNX Runtime GenAI handle custom ONNX models, and Olive and the AI Toolkit extension handle conversion, optimisation and trying models out. Much of this is recent, and Microsoft's product names have shifted: the AI Toolkit was earlier called Windows AI Studio, and newer VS Code material refers to a Foundry Toolkit extension.

## What's still missing

Foundry Local and the Windows AI APIs are hardware- and OS-bound, so the same app cannot assume an NPU everywhere. Built-in models cannot be replaced or inspected. The Windows ML CLI is still in preview. Several packages (foundry-local-sdk, the AI Toolkit extension, Windows ML) do not state a licence in the metadata gathered for this entry, so check each product's terms before redistributing anything. Model licences come from each model's own terms, which Foundry Local passes through.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AI Toolkit for Visual Studio Code](#ai-toolkit-for-visual-studio-code) | tool-app | ? | ? | cpu, nvidia, amd, npu | unknown (VS Code extension; check its marketplace listing) | active |
| [Foundry Local](#foundry-local) | tool-app | ? | ? | cpu, nvidia, npu | SDK MIT; CLI under Microsoft Software License Terms; models per model | active |
| [Foundry Local Python SDK (foundry-local-sdk)](#foundry-local-python-sdk-foundry-local-sdk) | library | ? | ? | cpu, nvidia, amd, apple, npu | unknown (PyPI metadata does not state one) | active |
| [Olive (olive-ai)](#olive-olive-ai) | tool-app | ? | ? | cpu, nvidia, amd, npu | MIT | active |
| [ONNX Runtime GenAI (onnxruntime-genai)](#onnx-runtime-genai-onnxruntime-genai) | library | ? | ? | cpu, nvidia, amd, apple, npu | MIT | active |
| [Windows AI APIs (built-in Phi Silica model)](#windows-ai-apis-built-in-phi-silica-model) | library | ? | ? | npu | unknown (OS-provided API; check Microsoft terms) | active |
| [Windows ML](#windows-ml) | library | ? | ? | cpu, nvidia, amd, npu | unknown | active |

## Entries

### AI Toolkit for Visual Studio Code

**tool-app** · by Microsoft · memory need unknown · runs on cpu, nvidia, amd, npu · licence: unknown (VS Code extension; check its marketplace listing) · released unknown · active

- **What it does:** A VS Code extension for downloading catalogue models, testing them in a playground, and converting models with Olive, with ONNX Runtime and DirectML underneath.
- **Good at:** Lets a developer try a local model and call it over a REST endpoint from inside the editor.
- **Weak at:** Product naming has changed (Windows AI Studio, then a Foundry Toolkit extension), so older guides may not match the current extension.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://learn.microsoft.com/en-us/windows/ai/toolkit/)

### Foundry Local

**tool-app** · by Microsoft · memory need unknown · runs on cpu, nvidia, npu · licence: SDK MIT; CLI under Microsoft Software License Terms; models per model · released 2025 · active

- **What it does:** On-device runtime, CLI, SDK and curated model catalog with OpenAI-compatible API that auto-selects hardware-optimised variants.
- **Good at:** Zero-setup hardware matching on Windows including NPUs.
- **Weak at:** Curated catalog only; CLI is not open source.
- **What people say:** Commenters mention Foundry Local as an existing on-device inference option that supports GPU, NPU and CPU. One says teams they work with point developers to it alongside Ollama when their hardware is good enough, and one quotes its description as automatically choosing a hardware-optimised model variant.
- **Links:** [Repo](https://github.com/microsoft/Foundry-Local) · [Home](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50026066) · [2](https://news.ycombinator.com/item?id=48280246) · [3](https://news.ycombinator.com/item?id=44033832)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49041621) · [2](https://news.ycombinator.com/item?id=48389140) · [3](https://news.ycombinator.com/item?id=48359899)

### Foundry Local Python SDK (foundry-local-sdk)

**library** · by Microsoft · memory need unknown · runs on cpu, nvidia, amd, apple, npu · licence: unknown (PyPI metadata does not state one) · released unknown · active

- **What it does:** Python bindings for the Foundry Local runtime, so a script can load and call local models in-process.
- **Good at:** Keeps model calls inside the Python program instead of requiring a separate client setup.
- **Weak at:** Tied to the Foundry Local runtime and its supported platforms; the SDK licence is not stated in its package metadata.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/microsoft/Foundry-Local) · [Home](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local)

### Olive (olive-ai)

**tool-app** · by Microsoft · memory need unknown · runs on cpu, nvidia, amd, npu · licence: MIT · released 2023-03 · active

- **What it does:** Optimisation toolchain that fine-tunes, converts and quantises models into formats for CPU, GPU and NPU targets.
- **Good at:** One command-line workflow that chains export, quantisation and hardware-specific passes.
- **Weak at:** Many passes depend on the target hardware and the installed execution providers, so results vary by machine.
- **What people say:** One 2023 commenter, while Olive was still pre-release, found its documentation decent though its educational material was thin.
- **Links:** [Repo](https://github.com/microsoft/Olive) · [Home](https://pypi.org/pypi/olive-ai/json)
- **Discussion:** [1](https://news.ycombinator.com/item?id=37284007)

### ONNX Runtime GenAI (onnxruntime-genai)

**library** · by Microsoft · memory need unknown · runs on cpu, nvidia, amd, apple, npu · licence: MIT · released 2024-03 · active

- **What it does:** The generative-AI loop for ONNX models: logits processing, search and sampling, and key-value cache management, on top of ONNX Runtime.
- **Good at:** Runs LLMs exported to ONNX on whichever execution provider is installed, through a small API.
- **Weak at:** Needs models exported in its expected format; the package covers the loop, not model conversion.
- **What people say:** One commenter describes using it from .NET to run the Phi-3-vision multimodal model, in a blog write-up.
- **Links:** [Home](https://pypi.org/pypi/onnxruntime-genai/json)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40584009)

### Windows AI APIs (built-in Phi Silica model)

**library** · by Microsoft · unknown params · memory need unknown · runs on npu · licence: unknown (OS-provided API; check Microsoft terms) · released unknown · active

- **What it does:** A small language model that ships with Copilot+ PC Windows and is exposed through Windows AI APIs, so an app can call it without packaging or downloading a model.
- **Good at:** No model download or packaging inside the app; uses the NPU on supported PCs.
- **Weak at:** Only on supported Windows hardware; the model cannot be swapped for another one or inspected.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://learn.microsoft.com/en-us/windows/ai/overview)

### Windows ML

**library** · by Microsoft · memory need unknown · runs on cpu, nvidia, amd, npu · licence: unknown · released unknown · active

- **What it does:** Windows runtime for running custom ONNX models, built on ONNX Runtime, with hardware abstraction across CPU, GPU and NPU.
- **Good at:** One Windows-side API for several hardware targets; works with ONNX models that an app ships itself.
- **Weak at:** Windows only. The CLI for converting, optimising and benchmarking models is in preview.
- **What people say:** One commenter says the newer Windows ML tooling still has a better C++ and Python story than C#, which they read as a sign that the Windows team favours native code and Python over .NET.
- **Links:** [Home](https://learn.microsoft.com/en-us/windows/ai/overview)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50639480)

## Where to watch

- devblogs.microsoft.com/foundry
- <https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local>
- <https://learn.microsoft.com/en-us/windows/ai/overview>
- <https://learn.microsoft.com/en-us/windows/ai/toolkit/>
- <https://pypi.org/pypi/foundry-local-sdk/json>
- <https://pypi.org/pypi/onnxruntime-genai/json>
