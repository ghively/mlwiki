# Browser runtimes (WebLLM, Transformers.js, LiteRT-LM)

*Family: [Ecosystems, hubs & catalogs](README.md) · 16 entries · maturity: moving-fast · researched 2026-12-02*

Libraries that run models inside a web page (WebGPU or WebAssembly) or in an Android or iOS app with no server.

**Uses:** Offline in-page chat, embeddings and speech; Private on-device PII redaction or classification; Edge agents on phones with Gemma 4; Demos and dashboards that need no backend

## State of play

Transformers.js v4 (npm 4.0.0 on 2026-03-30, v4.3.2 on 2026-10-28) moved to a new C++ WebGPU runtime built with the ONNX Runtime team, supports about 200 architectures, can run models over 8B parameters, added structured JSON-schema output in 4.3 and Safari 26 WebGPU. WebLLM (v0.2.89, 2026-11-17) ships 177 prebuilt model ids that now include Gemma 4 E2B and Qwen3.5 0.8B to 9B, with the smallest needing about 240 MB of VRAM. LiteRT-LM (v0.20.0, 2026-11-23) is Google's production edge LLM runtime that powers Chrome, Chromebook Plus and Pixel Watch, with stable Python, Kotlin and C++ bindings and an early JavaScript web binding; Gemma 4 E2B has a 2.0 GB web bundle. Newer models need new compiler or operator support first, so the browser lags the Hub by weeks to months. Open issues show where the pain is: LiteRT-LM NPU bundles for Gemma 3 lose prefill chunks on Qualcomm and Intel and iOS GPU float16 duplicates digits at long context, and WebLLM needed a TVM change for Qwen3.5. WebNN is a W3C spec still in draft and TensorFlow.js has seen few updates since mid-2026.

## What's still missing

No browser-ready catalog filtered by size and task; WebGPU support differs by browser and OS, and there is no robust cross-browser benchmark of what actually runs.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ExecuTorch](#executorch) | library | ? | ? | phone, mcu, npu, cpu | BSD-style (GitHub shows NOASSERTION) | active |
| [Gemma 4 E2B web bundle (LiteRT-LM and WebLLM)](#gemma-4-e2b-web-bundle-litert-lm-and-webllm) | neural-model | 2.5 GB | ≤16 GB | browser, phone, cpu | Apache-2.0 | active |
| [Google AI Edge Gallery](#google-ai-edge-gallery) | tool-app | ? | ? | phone | Apache-2.0 | active |
| [Kokoro-82M ONNX (Transformers.js)](#kokoro-82m-onnx-transformersjs) | neural-model | 0.1 GB | ≤16 GB | browser, cpu | Apache-2.0 | active |
| [LFM2.5-350M ONNX](#lfm25-350m-onnx) | neural-model | 0.3 GB | ≤16 GB | browser, cpu, phone | LFM Open License v1 | active |
| [LiteRT (TensorFlow Lite successor)](#litert-tensorflow-lite-successor) | library | ? | ? | phone, cpu, npu, mcu | Apache-2.0 | active |
| [LiteRT-LM](#litert-lm) | library | ? | ? | phone, browser, cpu, npu, nvidia | Apache-2.0 | active |
| [MLC LLM](#mlc-llm) | library | ? | ? | phone, browser, nvidia, amd, apple | Apache-2.0 | active |
| [ONNX Runtime Web](#onnx-runtime-web) | library | ? | ? | browser, cpu, nvidia, npu | MIT | active |
| [TensorFlow.js](#tensorflowjs) | library | ? | ? | browser, cpu | Apache-2.0 | maintained |
| [Transformers.js](#transformersjs) | library | ? | ? | browser, cpu | Apache-2.0 | active |
| [WebLLM (MLC)](#webllm-mlc) | library | ? | ? | browser | Apache-2.0 | active |
| [WebNN (W3C Web Neural Network API)](#webnn-w3c-web-neural-network-api) | library | ? | ? | browser, npu, cpu | W3C spec licence (GitHub shows NOASSERTION) | active |
| [Whisper tiny.en (Transformers.js)](#whisper-tinyen-transformersjs) | neural-model | 0.1 GB | ≤16 GB | browser, cpu, phone | Apache-2.0 | maintained |
| [wllama](#wllama) | library | ? | ? | browser | MIT | maintained |
| [Xenova all-MiniLM-L6-v2 (ONNX)](#xenova-all-minilm-l6-v2-onnx) | neural-model | 30 MB | ≤16 GB | browser, cpu, phone | Apache-2.0 | maintained |

## Entries

### ExecuTorch

**library** · by PyTorch (Meta) · memory need unknown · runs on phone, mcu, npu, cpu · licence: BSD-style (GitHub shows NOASSERTION) · released 2023 · active

- **What it does:** PyTorch's on-device runtime for mobile, embedded and edge devices.
- **Good at:** PyTorch-native export to phones and microcontrollers.
- **Weak at:** Smaller model catalog than LiteRT.
- **What people say:** Several threads report setup and build trouble: an import error from torch.export when exporting Llama on macOS, a CMake generator error in the install script on Windows, and an undefined-symbol link error when building the iOS example in Xcode. One thread asks about a warning that mutated buffers have an uninitialized state in the exported model.
- **Links:** [Repo](https://github.com/pytorch/executorch)
- **Discussion:** [1](https://stackoverflow.com/questions/79303262) · [2](https://stackoverflow.com/questions/79323285) · [3](https://stackoverflow.com/questions/79670155) · [4](https://stackoverflow.com/questions/79295498)
- **Popularity:** 5,209 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48655974) · [2](https://news.ycombinator.com/item?id=49248246) · [3](https://news.ycombinator.com/item?id=48459512)

### Gemma 4 E2B web bundle (LiteRT-LM and WebLLM)

**neural-model** · by Google (litert-community, MLC) · E2B params · needs about 2.5 GB of memory (estimate) · runs on browser, phone, cpu · licence: Apache-2.0 · released 2026 · active

- **What it does:** Gemma 4 E2B packaged as a 2.0 GB .litertlm web bundle and as a WebLLM q4f16 build, plus E4B web bundles of about 3.0 GB.
- **Good at:** A multimodal-capable model that loads in a browser tab on a decent GPU.
- **Weak at:** Multi-gigabyte first download; WebGPU required.
- **Research note (no link, unverified):** Hugging Face's v4 demo collection includes a Gemma 4 WebGPU demo.
- **Links:** [Hugging Face](https://huggingface.co/litert-community/gemma-4-E2B-it-litert-lm)
- **Family** (as declared on Hugging Face): quantized from [Gemma 4 E2B / E4B (audio input)](../speech-audio/small-audio-llms-and-speech-to-speech.md#gemma-4-e2b--e4b-audio-input)
- **Popularity:** 564 Hugging Face likes · 1,668,506 recent downloads · licence on record: apache-2.0

### Google AI Edge Gallery

**tool-app** · by Google AI Edge · memory need unknown · runs on phone · licence: Apache-2.0 · released unknown · active

- **What it does:** A gallery app that lets people try on-device ML and GenAI use cases and run models locally on a phone.
- **Good at:** Fastest way to try Gemma and other LiteRT-LM bundles on a phone; about 25.5 thousand GitHub stars.
- **Weak at:** A showcase, not a general chat client.
- **What people say:** One commenter uses it on an M1 Max to try the smaller Gemma models, though the QAT variants were missing at the time. Another used a 2.5 GB Gemma 4 build offline on a long flight and found its answers useful, and a third says the latest version works well.
- **Links:** [Repo](https://github.com/google-ai-edge/gallery)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48986384) · [2](https://news.ycombinator.com/item?id=48985020) · [3](https://news.ycombinator.com/item?id=48028641)
- **Popularity:** 25,559 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/google-ai-edge/gallery/issues/280) · [2](https://github.com/google-ai-edge/gallery/issues/64)

### Kokoro-82M ONNX (Transformers.js)

**neural-model** · by onnx-community · 82M params · needs about 0.1 GB of memory (estimate) · runs on browser, cpu · licence: Apache-2.0 · released 2025-02 · active

- **What it does:** ONNX text-to-speech weights (86 MB q8f16, 155 MB q4f16) for in-browser TTS.
- **Good at:** Natural English TTS in a tab; about 1 million downloads.
- **Weak at:** Fixed voices.
- **What people say:** Users ask how to convert the ONNX model to fp16, and one reports that the converted model then produced broken output. Others ask how to use the model in other languages, such as Spanish, and whether Indian accents can be added; one reply says a Spanish phonemizer for JavaScript is still needed. One thread traced a voice-file load error to a corrupted download.
- **Links:** [Hugging Face](https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX)
- **Family** (as declared on Hugging Face): quantized from [Kokoro-82M](../ecosystems-hubs-catalogs/hugging-face-hub.md#kokoro-82m)
- **Discussion:** [1](https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX/discussions/9) · [2](https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX/discussions/6) · [3](https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX/discussions/11) · [4](https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX/discussions/10)
- **Popularity:** 298 Hugging Face likes · 1,019,309 recent downloads · licence on record: apache-2.0

### LFM2.5-350M ONNX

**neural-model** · by Liquid AI (onnx-community) · 350M params · needs about 0.3 GB of memory (estimate) · runs on browser, cpu, phone · licence: LFM Open License v1 · released 2026 · active

- **What it does:** A small language model whose q4f16 ONNX build is 255 MB; used as the example for Transformers.js structured-output (JSON-schema constrained generation).
- **Good at:** Schema-constrained classification in a tab.
- **Weak at:** Small model; LFM licence.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/onnx-community/LFM2.5-350M-ONNX)
- **Family** (as declared on Hugging Face): quantized from [LFM2.5 350M](../how-people-use-them-app-level-categories/background-task-models-for-chat-apps.md#lfm25-350m)
- **Popularity:** 5 Hugging Face likes · 3,057 recent downloads · licence on record: other

### LiteRT (TensorFlow Lite successor)

**library** · by Google AI Edge · memory need unknown · runs on phone, cpu, npu, mcu · licence: Apache-2.0 · released 2024 · active

- **What it does:** Google's on-device ML runtime that replaces TensorFlow Lite, with model conversion and GPU and NPU delegates; the base LiteRT-LM is built on.
- **Good at:** Vision, audio and small NLP models on Android and iOS; sample apps and recipes are in litert-samples.
- **Weak at:** Conversion pipelines are model specific.
- **What people say:** Users ask how to convert PyTorch models to quantized LiteRT format. One thread reports that the ai-edge-litert nightly package needed for the conversion was not installable on Windows, and that the Colab notebook crashed at the ai_edge_torch import. Another asks how to call TFLite model signatures after moving to the Play Services InterpreterApi, which exposes no runSignature method.
- **Links:** [Repo](https://github.com/google-ai-edge/LiteRT)
- **Discussion:** [1](https://stackoverflow.com/questions/79710042) · [2](https://stackoverflow.com/questions/79914968)
- **Popularity:** 3,642 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50482633) · [2](https://news.ycombinator.com/item?id=49435608)

### LiteRT-LM

**library** · by Google AI Edge · memory need unknown · runs on phone, browser, cpu, npu, nvidia · licence: Apache-2.0 · released 2025 · active

- **What it does:** An edge LLM runtime on top of LiteRT for Android, iOS, web, desktop and Raspberry Pi with GPU and NPU acceleration, vision and audio input, tool use and .litertlm model bundles; CLI via uv tool install litert-lm.
- **Good at:** Official Gemma 3n and Gemma 4 E2B/E4B bundles (E2B web build 2.0 GB, E4B 3.0 GB), multi-token-prediction speculative decoding, production use in Chrome and Pixel Watch.
- **Weak at:** NPU and float16 GPU paths have open correctness bugs; JavaScript and Swift bindings are early previews.
- **What people say:** On Galaxy S25-class phones a tester found Google's Gemma 3 NPU bundles dropped everything after the first 128-token prefill chunk on Qualcomm and Intel NPUs while Gemma 4 was fine, and another reported Gemma 4 E4B repeating digits on iPhone GPU at about 3.7K tokens until float32 activations were used.
- **Links:** [Hugging Face](https://huggingface.co/litert-community/gemma-4-E2B-it-litert-lm) · [Repo](https://github.com/google-ai-edge/LiteRT-LM)
- **Family** (as declared on Hugging Face): quantized from [Gemma 4 E2B / E4B (audio input)](../speech-audio/small-audio-llms-and-speech-to-speech.md#gemma-4-e2b--e4b-audio-input)
- **Discussion:** [1](https://github.com/google-ai-edge/LiteRT-LM/issues/3508) · [2](https://github.com/google-ai-edge/LiteRT-LM/issues/3913)
- **Popularity:** 6,982 GitHub stars · 564 Hugging Face likes · 1,668,506 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50482633) · [2](https://news.ycombinator.com/item?id=49435608) · [3](https://news.ycombinator.com/item?id=49307279) · [4](https://news.ycombinator.com/item?id=49157339)

### MLC LLM

**library** · by MLC AI · memory need unknown · runs on phone, browser, nvidia, amd, apple · licence: Apache-2.0 · released 2023-04 · active

- **What it does:** A machine-learning compiler and deployment engine that builds the MLC weights and WASM libraries WebLLM uses, and also targets Android, iOS and desktop GPUs.
- **Good at:** One compiled path to many GPUs; about 23.5 thousand stars.
- **Weak at:** Each new architecture needs compiler work.
- **Links:** [Repo](https://github.com/mlc-ai/mlc-llm)
- **Discussion:** [1](https://github.com/mlc-ai/web-llm/issues/778)
- **Popularity:** 23,495 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “MLC LLM is a machine learning compiler and high-performance deployment engine for large language models.” [source](https://github.com/mlc-ai/mlc-llm)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49547311) · [2](https://news.ycombinator.com/item?id=44840825)

### ONNX Runtime Web

**library** · by Microsoft · memory need unknown · runs on browser, cpu, nvidia, npu · licence: MIT · released 2021 · active

- **What it does:** The inference engine under Transformers.js, with WASM and WebGPU back ends; v4 of Transformers.js ships a rewritten C++ WebGPU runtime developed with the ONNX Runtime team.
- **Good at:** Broadest operator coverage for browser inference; custom operators such as fused attention.
- **Weak at:** Models must be exported to ONNX first.
- **Research note (no link, unverified):** Its link is shown only via the Transformers.js release notes.
- **Links:** [Home](https://onnxruntime.ai/docs/tutorials/web/)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50478410)

### TensorFlow.js

**library** · by Google · memory need unknown · runs on browser, cpu · licence: Apache-2.0 · released 2018 · maintained

- **What it does:** The older WebGL-accelerated JavaScript ML library that hosts MediaPipe, MoveNet, BlazeFace and toxicity models.
- **Good at:** Mature ecosystem of tiny pre-trained models.
- **Weak at:** Last push in June 2026; most new work happens in Transformers.js and LiteRT.
- **What people say:** Commenters describe TensorFlow.js as large (one says 10MB+) with a steep learning curve, and one says its API feels unfamiliar to people coming from PyTorch. One commenter adds that it and other browser options are not yet efficient enough for lightweight text tasks.
- **Links:** [Repo](https://github.com/tensorflow/tfjs)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47254889) · [2](https://news.ycombinator.com/item?id=46812588) · [3](https://news.ycombinator.com/item?id=46366671)
- **Popularity:** 19,157 GitHub stars · licence on record: Apache-2.0

### Transformers.js

**library** · by Hugging Face · memory need unknown · runs on browser, cpu · licence: Apache-2.0 · released 2023 · active

- **What it does:** A JavaScript port of the Transformers pipeline API on ONNX Runtime with WASM (default q8) and WebGPU (fp32 default; fp16, q8, q4 available) back ends, also for Node, Deno and Bun.
- **Good at:** Many tasks in one library (embeddings, ASR, TTS, detection, segmentation, depth, OCR, small LLMs); roughly 200 architectures; thousands of ONNX models on the Hub under the transformers.js tag.
- **Weak at:** No video classification, text-to-image or tabular tasks; WebGPU is still experimental in many browsers.
- **Research note (no link, unverified):** Release notes claim a roughly 4x speedup for BERT-style embedding models from a fused attention operator and GPT-OSS 20B at about 60 tokens per second on a high-end M4 Mac; those are the team's own numbers, not independent checks.
- **Links:** [Repo](https://github.com/huggingface/transformers.js) · [Home](https://huggingface.co/blog/transformersjs-v4)
- **Popularity:** 16,466 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Transformers.js is designed to be functionally equivalent to Hugging Face's transformers python library, meaning you can run the same pretrained models using a very similar API.” [source](https://github.com/huggingface/transformers.js)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50495661) · [2](https://news.ycombinator.com/item?id=50478410) · [3](https://news.ycombinator.com/item?id=50244180) · [4](https://news.ycombinator.com/item?id=49954873)

### WebLLM (MLC)

**library** · by MLC AI · memory need unknown · runs on browser · licence: Apache-2.0 · released 2023-04 · active

- **What it does:** An in-browser LLM engine on WebGPU with an OpenAI-compatible API, streaming, JSON mode, Web Worker and Service Worker support and a Chrome-extension path; models are MLC-compiled weights plus a WASM model library.
- **Good at:** The most polished in-browser chat stack; 177 prebuilt model ids including SmolLM2-135M (about 360 MB) up to Qwen3.5-9B.
- **Weak at:** Needs WebGPU; new architectures need a TVM recompilation; some devices hit buffer-size limits.
- **What people say:** A Qwen3.5 model-request issue asked for the 35B-A3B MoE because only 3B active parameters suit browsers, and a maintainer said a new release would follow subgroup-operation support; one commenter on that thread noted old AMD cards do better with llama.cpp Vulkan.
- **Links:** [Repo](https://github.com/mlc-ai/web-llm)
- **Discussion:** [1](https://github.com/mlc-ai/web-llm/issues/778)
- **Popularity:** 19,432 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “WebLLM is a high-performance in-browser LLM inference engine that brings language model inference directly onto web browsers with hardware acceleration.” “In-Browser Inference: WebLLM is a high-performance, in-browser language model inference engine that leverages WebGPU for hardware acceleration, enabling powerful LLM operations directly within web browsers without server-side processing.” [source](https://github.com/mlc-ai/web-llm)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49614840) · [2](https://news.ycombinator.com/item?id=49542923) · [3](https://news.ycombinator.com/item?id=49547311) · [4](https://github.com/mlc-ai/web-llm/issues/209)

### WebNN (W3C Web Neural Network API)

**library** · by W3C Web Machine Learning WG · memory need unknown · runs on browser, npu, cpu · licence: W3C spec licence (GitHub shows NOASSERTION) · released 2020 · active

- **What it does:** A draft browser API that lets pages use NPUs, GPUs and CPUs for neural networks; the TF.js-based polyfill is archived.
- **Good at:** Potential access to NPUs from the browser.
- **Weak at:** Not a stable standard; limited browser support.
- **What people say:** Commenters mention WebNN mostly as a target for hands-on projects, such as one developer implementing the spec on a personal browser-engine branch and another planning to use it in a spreadsheet app. One commenter says WebNN has not gone anywhere and is too restrictive, and prefers ONNX Runtime Web, which has more models and WebGPU support.
- **Links:** [Repo](https://github.com/webmachinelearning/webnn)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47149618) · [2](https://news.ycombinator.com/item?id=46276146) · [3](https://news.ycombinator.com/item?id=46518011)
- **Popularity:** 574 GitHub stars

### Whisper tiny.en (Transformers.js)

**neural-model** · by OpenAI (Xenova ONNX) · 39M params · needs about 0.1 GB of memory (estimate) · runs on browser, cpu, phone · licence: Apache-2.0 · released 2023-05 · maintained

- **What it does:** Smallest English Whisper in ONNX; encoder is 6 MB at q4f16.
- **Good at:** In-browser transcription with no upload; about 911 thousand downloads.
- **Weak at:** Lower accuracy than larger Whisper or Parakeet; hallucinates on silence.
- **What people say:** Practitioners treat tiny.en as a small, fast English-only model that is surprisingly usable: one person found it transcribed a dictated minute of audio accurately where Siri did poorly, with medium.en adding only a few commas. It is widely used for in-browser demos via Transformers.js (the whisper-web site), though one commenter noted the model download is sizable for real apps. Users of the browser version report practical snags like Firefox worker-module setup, CORS when hosting it, and token errors after upgrading Transformers.js.
- **Links:** [Hugging Face](https://huggingface.co/Xenova/whisper-tiny.en) · [Repo](https://github.com/xenova/whisper-web)
- **Family** (as declared on Hugging Face): quantized from [Whisper tiny / base / small](../tiny-tinyml-on-device/tiny-speech-recognition-cpu-phone.md#whisper-tiny--base--small)
- **Discussion:** [1](https://news.ycombinator.com/item?id=32933888) · [2](https://news.ycombinator.com/item?id=35454063) · [3](https://news.ycombinator.com/item?id=33894793) · [4](https://github.com/xenova/whisper-web/issues/8) · [5](https://github.com/xenova/whisper-web/issues/65) · [6](https://github.com/xenova/whisper-web/issues/60)
- **Popularity:** 3,343 GitHub stars · 28 Hugging Face likes · 882,030 recent downloads · licence on record: apache-2.0

### wllama

**library** · by community (ngxson) · memory need unknown · runs on browser · licence: MIT · released 2024 · maintained

- **What it does:** A WebAssembly binding for llama.cpp so GGUF models run in the browser on CPU without WebGPU.
- **Good at:** Runs any GGUF where WebGPU is not available; pushes in late November 2026.
- **Weak at:** CPU speed; an old open issue reports 'data cannot be cloned' out-of-memory errors when moving large models.
- **Research note (no link, unverified):** The most-commented issue is a postMessage out-of-memory error from May 2024, still open, which points to the browser memory ceiling.
- **Links:** [Repo](https://github.com/ngxson/wllama)
- **Popularity:** 1,431 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46609605) · [2](https://github.com/ngxson/wllama/issues/12)

### Xenova all-MiniLM-L6-v2 (ONNX)

**neural-model** · by Hugging Face (Xenova) · 22.7M params · needs about 30 MB of memory (estimate) · runs on browser, cpu, phone · licence: Apache-2.0 · released 2023-05 · maintained

- **What it does:** The ONNX conversion of MiniLM used for in-browser embedding; 23 MB at uint8.
- **Good at:** Semantic search in a web page with no server; about 4.8 million downloads.
- **Weak at:** English short text only.
- **Research note (no link, unverified):** Top of the Transformers.js model list among MiniLM variants.
- **Links:** [Hugging Face](https://huggingface.co/Xenova/all-MiniLM-L6-v2)
- **Family** (as declared on Hugging Face): quantized from [all-MiniLM-L6-v2](../ecosystems-hubs-catalogs/hugging-face-hub.md#all-minilm-l6-v2)
- **Popularity:** 168 Hugging Face likes · 5,115,737 recent downloads · licence on record: apache-2.0

## Where to watch

- github.com/huggingface/transformers.js and huggingface.co/webml-community
- github.com/mlc-ai/web-llm releases
- github.com/google-ai-edge/LiteRT-LM and litert-community on the Hub
- W3C Web Machine Learning WG (WebNN)
- r/LocalLLaMA and r/webdev for WebGPU reports
