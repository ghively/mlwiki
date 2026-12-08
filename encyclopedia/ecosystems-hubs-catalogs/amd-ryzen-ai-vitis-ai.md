# AMD Ryzen AI / Vitis AI

*Family: [Ecosystems, hubs & catalogs](README.md) · 14 entries · maturity: moving-fast · researched 2026-12-02*

AMD's software and model bundles for running AI on the XDNA NPU and integrated GPU of Ryzen AI PCs, plus the older Vitis AI stack for Xilinx FPGAs and adaptive SoCs.

**Uses:** local Whisper and Parakeet transcription on a Ryzen AI laptop; small private LLMs and VLMs running on the NPU while the GPU stays free; ResNet and YOLO inference on Windows through ONNX Runtime; NPU image generation with SD-Turbo and SDXL variants; FPGA and Versal edge inference through Vitis AI

## State of play

Ryzen AI Software is at 1.9.0 (2026-10-31) and the Windows route is ONNX Runtime with the Vitis AI execution provider for CNN and transformer models (quantized with AMD Quark), and ONNX Runtime GenAI or Lemonade for LLMs. Release 1.9 adds Gemma-4-E2B and E4B, Hy-MT2-1.8B, longer NPU contexts and dynamic LoRA for Qwen2.5-3B, Qwen3-4B and Qwen3.5-4B, while Phi-4-14B, Qwen3.5-9B, Granite-4.1-8B and Gemma-4-12B work without optimisation. BF16 and LLM paths run only on the newer XDNA 2 parts (Strix, Strix Halo, Krackan, Gorgon Point), while INT8 CNNs also run on Phoenix and Hawk Point. Linux NPU use has long been the loudest request (a 1,100-comment issue titled 'Linux?'), and in 2026 it arrived through the amdxdna kernel driver and the FastFlowLM runtime, not the official SDK. Lemonade is the open server that unifies NPU, iGPU and Vulkan backends. Vitis AI is on a slow path (5.0 in Feb 2026, 'no update' to the model zoo and no Vitis AI Library) and is relevant mainly to FPGA users. Open problems are closed or account-gated SDK downloads, proprietary NPU kernels, XRT errors that persist for several releases, and breaking changes inside patch versions of FastFlowLM.

## What's still missing

No fully open NPU kernel stack and no official Linux Ryzen AI SDK; custom fine-tunes cannot be converted for FastFlowLM without help; no open small speech-to-speech or vision models designed specifically for XDNA beyond the demos.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AMD GAIA (local agent factory)](#amd-gaia-local-agent-factory) | tool-app | ? | ? | npu, amd, cpu | MIT | active |
| [AMD Quark (quantizer) and Ryzen AI model compression](#amd-quark-quantizer-and-ryzen-ai-model-compression) | library | ? | ? | nvidia, amd, cpu | MIT | active |
| [AMD small research models (AMD-Llama-135m, PARD draft models)](#amd-small-research-models-amd-llama-135m-pard-draft-models) | neural-model | 0.5 GB | ≤16 GB | cpu, amd, nvidia | AMD-Llama-135m Apache-2.0; PARD-Qwen3-0.6B MIT (check the other PARD cards) | maintained |
| [amdxdna Linux driver, MLIR-AIE and XDNA toolchain](#amdxdna-linux-driver-mlir-aie-and-xdna-toolchain) | library | ? | ? | npu, amd | Driver and tools mostly open (some components NOASSERTION in GitHub); Xilinx/mlir-air MIT | active |
| [FastFlowLM (NPU-native LLM runtime)](#fastflowlm-npu-native-llm-runtime) | tool-app | 3 GB | ≤16 GB | npu, amd | Runtime MIT; NPU kernels and engine libraries are proprietary binaries that may be redistributed unmodified (not open source) | active |
| [Lemonade (local AI server and SDK)](#lemonade-local-ai-server-and-sdk) | tool-app | ? | ? | npu, amd, cpu, nvidia, apple | Apache-2.0 | active |
| [NPU image generation bundles (amd/sd-turbo-amdnpu, sdxl-turbo-amdnpu, sdxl-base, sd1.5-controlnet-canny) and Nitro](#npu-image-generation-bundles-amdsd-turbo-amdnpu-sdxl-turbo-amdnpu-sdxl-base-sd15-controlnet-canny-and-nitro) | neural-model | 6 GB | ≤16 GB | npu, amd | Nitro-E MIT; Stable Diffusion variants under their upstream licences | active |
| [NPU TTS, embedding and translation bundles (neutts-air, neutts-nano, embeddinggemma-300m, translategemma-4b-it)](#npu-tts-embedding-and-translation-bundles-neutts-air-neutts-nano-embeddinggemma-300m-translategemma-4b-it) | neural-model | 1 GB | ≤16 GB | npu, amd | Per upstream (Gemma Terms for EmbeddingGemma and TranslateGemma) | active |
| [Ryzen AI LLM, VLM and translation bundles on Hugging Face (amd/*_rai_1.9.0_npu and hybrid)](#ryzen-ai-llm-vlm-and-translation-bundles-on-hugging-face-amd_rai_190_npu-and-hybrid) | neural-model | 3 GB | ≤16 GB | npu, amd | Per upstream: Qwen3.5, Gemma 4, Hy-MT2 and SmolLM2 Apache-2.0; Phi-4 MIT; Llama 3.2 under the Llama licence | active |
| [Ryzen AI Software (ONNX Runtime Vitis AI EP and OGA)](#ryzen-ai-software-onnx-runtime-vitis-ai-ep-and-oga) | library | ? | ? | npu, amd | AMD EULA for the Windows installer (AMD account required); MIT for the RyzenAI-SW examples repo | active |
| [RyzenAI-SW examples and demos](#ryzenai-sw-examples-and-demos) | library | ? | ? | npu, amd | MIT | active |
| [Vitis AI (Xilinx FPGA and Versal inference stack)](#vitis-ai-xilinx-fpga-and-versal-inference-stack) | library | ? | ? | npu, amd | Apache-2.0 | maintained |
| [Whisper and Parakeet on the Ryzen AI NPU (amd/whisper-*-onnx-npu, NPU-Whisper-Base-Small)](#whisper-and-parakeet-on-the-ryzen-ai-npu-amdwhisper--onnx-npu-npu-whisper-base-small) | neural-model | 1.5 GB | ≤16 GB | npu, amd | Whisper bundles MIT; Parakeet CC-BY-4.0 | active |
| [Vitis AI Model Zoo CNNs on Hugging Face (amd/resnet50, yolov8m, yolov5s, yolov3, yolox-s)](#vitis-ai-model-zoo-cnns-on-hugging-face-amdresnet50-yolov8m-yolov5s-yolov3-yolox-s) | neural-model | 0.2 GB | ≤16 GB | npu, amd, mcu | Apache-2.0 | stale |

## Entries

### AMD GAIA (local agent factory)

**tool-app** · by AMD · memory need unknown · runs on npu, amd, cpu · licence: MIT · released unknown · active

- **What it does:** Open-source desktop app and SDK for building local agents with coding-agent skills, evals and an auto-fix loop on Lemonade, with optional cloud providers that can be disabled entirely.
- **Good at:** A fully local agent stack for Ryzen AI machines on Windows, Linux or macOS.
- **Weak at:** Cloud chat options exist and send history to the provider if enabled.
- **Research note (no link, unverified):** Listed on Lemonade's marketplace; no independent threads found.
- **Links:** [Repo](https://github.com/amd/gaia)
- **Popularity:** 1,668 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48559461)

### AMD Quark (quantizer) and Ryzen AI model compression

**library** · by AMD · memory need unknown · runs on nvidia, amd, cpu · licence: MIT · released unknown · active

- **What it does:** AMD's PyTorch and ONNX quantization toolkit that produces INT8, BF16, int4 AWQ and MXFP4 models; used to prepare Ryzen AI NPU models and the many MXFP4 checkpoints under amd/ on Hugging Face.
- **Good at:** Official route to 8-bit CNNs and 4-bit LLMs for Ryzen AI.
- **Weak at:** Most amd/ Quark checkpoints on Hugging Face are datacentre-sized (hundreds of billions of parameters) and irrelevant to 16 GB boxes.
- **Research note (no link, unverified):** No community threads found.
- **Links:** [Repo](https://github.com/amd/Quark)
- **Popularity:** 193 GitHub stars · licence on record: MIT

### AMD small research models (AMD-Llama-135m, PARD draft models)

**neural-model** · by AMD · 0.135B to 1B params · needs about 0.5 GB of memory (estimate) · runs on cpu, amd, nvidia · licence: AMD-Llama-135m Apache-2.0; PARD-Qwen3-0.6B MIT (check the other PARD cards) · released 2024-07 · maintained

- **What it does:** AMD's 135M language model trained from scratch as a speculative-decoding draft, and PARD parallel-draft models (Qwen3-0.6B, Llama-3.2-1B) that speed up their larger siblings.
- **Good at:** Cheap draft models for speculative decoding.
- **Weak at:** Limited standalone use; 135M model dates from 2024.
- **Research note (no link, unverified):** AMD-Llama-135m has 121 likes and about 7k downloads; threads about it are scarce.
- **Links:** [Hugging Face](https://huggingface.co/amd/AMD-Llama-135m)
- **Popularity:** 121 Hugging Face likes · 6,858 recent downloads · licence on record: apache-2.0

### amdxdna Linux driver, MLIR-AIE and XDNA toolchain

**library** · by AMD · memory need unknown · runs on npu, amd · licence: Driver and tools mostly open (some components NOASSERTION in GitHub); Xilinx/mlir-air MIT · released unknown · active

- **What it does:** The amdxdna Linux kernel driver and XRT shim library, and mlir-aie, a Python API and MLIR compiler for writing kernels directly for Ryzen AI NPUs.
- **Good at:** Gives Linux and hobbyists a way to use the NPU without Windows and to write custom kernels.
- **Weak at:** Firmware and kernel version mismatches (a user's flm validate failed on an NPU firmware check); little tooling for model conversion.
- **What people say:** A user on Linux with kernel 6.19 hit an 'NPU firmware version is incompatible' error in April 2026 and asked how to update firmware.
- **Links:** [Repo](https://github.com/amd/xdna-driver) · [Home](https://github.com/Xilinx/mlir-aie)
- **Discussion:** [1](https://github.com/lemonade-sdk/lemonade/issues/5)
- **Popularity:** 627 GitHub stars
- **Discussions that name it:** [1](https://github.com/amd/xdna-driver/pull/328) · [2](https://github.com/amd/xdna-driver/pull/1233) · [3](https://github.com/amd/xdna-driver/pull/866)

### FastFlowLM (NPU-native LLM runtime)

**tool-app** · by FastFlowLM (now under AMD ROCm) · n/a (runs 0.1B to 27B models; small ones fit 16 GB) params · needs about 3 GB of memory (estimate) · runs on npu, amd · licence: Runtime MIT; NPU kernels and engine libraries are proprietary binaries that may be redistributed unmodified (not open source) · released unknown · active

- **What it does:** Command-line runtime built only for XDNA 2 NPUs (Strix, Strix Halo, Krackan, Gorgon Point) that runs LLMs with vision, audio, embedding and MoE support; v1.0.13 added an iGPU backend and v1.0.14 shipped 2026-11-25; also runs a SmolVLA robot policy.
- **Good at:** Easiest path to LLMs on the NPU with one command; works on Linux (one report needed kernel 6.17) and underpins Lemonade's NPU backend; a user reports about 60 tokens per second on the NPU.
- **Weak at:** Closed kernels; converting your own fine-tuned models is not documented, and the GitHub plea to open the converters collected 43 comments; breaking changes hidden in patch versions; NPU firmware mismatches on Linux.
- **What people say:** A user wrote that anyone wanting a custom fine-tune is stuck on version 1.0.1 or must pay for conversion, and asked AMD to document breaking changes. Another thread, 'No Linux like Fedora', ended with a Fedora on Strix Halo guide.
- **Links:** [Repo](https://github.com/ROCm/FastFlowLM) · [Home](https://fastflowlm.com)
- **Discussion:** [1](https://github.com/ROCm/FastFlowLM/issues/690) · [2](https://github.com/ROCm/FastFlowLM/issues/103) · [3](https://github.com/amd/RyzenAI-SW/issues/2)
- **Popularity:** 2,112 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49994956) · [2](https://news.ycombinator.com/item?id=47824599) · [3](https://news.ycombinator.com/item?id=47615328)

### Lemonade (local AI server and SDK)

**tool-app** · by AMD-supported community project (lemonade-sdk) · memory need unknown · runs on npu, amd, cpu, nvidia, apple · licence: Apache-2.0 · released unknown · active

- **What it does:** Local server exposing OpenAI, Anthropic and Ollama-compatible APIs that auto-selects backends (FastFlowLM on the NPU, llama.cpp with ROCm or Vulkan, Stable Diffusion, speech) and an embeddable binary; runs on Windows, Linux, macOS and Docker and has iOS and Android clients.
- **Good at:** The simplest way to try NPU and iGPU models on a Ryzen AI box and plug them into apps such as Open WebUI, n8n, AnythingLLM, OpenHands and Claude Code.
- **Weak at:** NPU detection regressed for unprivileged Docker containers; large prompts timed out in version 10.0 through AnythingLLM; users report the rocm backend setting being lost after upgrade.
- **What people say:** Open issues describe an NPU permission problem for /dev/accel in Docker and a long-running timeout with large prompts on Windows. The original Linux request issue gathered 127 comments before closing.
- **Links:** [Repo](https://github.com/lemonade-sdk/lemonade)
- **Discussion:** [1](https://github.com/lemonade-sdk/lemonade/issues/2742) · [2](https://github.com/lemonade-sdk/lemonade/issues/1364) · [3](https://github.com/lemonade-sdk/lemonade/issues/5)
- **Popularity:** 6,324 GitHub stars · licence on record: Apache-2.0

### NPU image generation bundles (amd/sd-turbo-amdnpu, sdxl-turbo-amdnpu, sdxl-base, sd1.5-controlnet-canny) and Nitro

**neural-model** · by AMD · about 1B to 3.5B pipelines (Nitro models not checked) params · needs about 6 GB of memory (estimate) · runs on npu, amd · licence: Nitro-E MIT; Stable Diffusion variants under their upstream licences · released 2026 · active

- **What it does:** Stable Diffusion Turbo, SDXL, ControlNet-canny and SD3-inpainting pipelines compiled for the NPU (release 1.8 adds dynamic resolutions and FLUX.2-Klein-4B text-to-image) along with AMD's own efficient diffusion Nitro-1-SD and Nitro-E.
- **Good at:** Running diffusion on the NPU so the iGPU stays free; 1.8 supports big models on low-memory machines.
- **Weak at:** Need the Ryzen AI SDK; SDXL-class pipelines compete with other apps for 16 GB.
- **Research note (no link, unverified):** Nitro-E has 101 likes on Hugging Face; the NPU SD bundles have zero download counts because they are fetched through SDK tools.
- **Links:** [Hugging Face](https://huggingface.co/amd/Nitro-E) · [Home](https://ryzenai.docs.amd.com/en/latest/relnotes.html)
- **Popularity:** 101 Hugging Face likes · 1,284 recent downloads · licence on record: mit

### NPU TTS, embedding and translation bundles (neutts-air, neutts-nano, embeddinggemma-300m, translategemma-4b-it)

**neural-model** · by AMD (models by Neuphonic and Google) · 0.1B to 4B params · needs about 1 GB of memory (estimate) · runs on npu, amd · licence: Per upstream (Gemma Terms for EmbeddingGemma and TranslateGemma) · released 2026-07 · active

- **What it does:** Ryzen AI 1.8 added NeuTTS-Air and NeuTTS-Nano voice models, EmbeddingGemma-300M and TranslateGemma-4B bundles built for the NPU.
- **Good at:** A complete on-NPU voice and retrieval toolkit for a Windows laptop agent.
- **Weak at:** Very low download counts so far; 4K-context variants only.
- **Research note (no link, unverified):** No threads found; bundles are about 20 to 25 downloads each.
- **Links:** [Hugging Face](https://huggingface.co/amd/embeddinggemma-300m_npu_rai_1.8.0_npu_4K)
- **Popularity:** 21 recent downloads · licence on record: gemma

### Ryzen AI LLM, VLM and translation bundles on Hugging Face (amd/*_rai_1.9.0_npu and hybrid)

**neural-model** · by AMD · 0.135B to 14B params · needs about 3 GB of memory (estimate) · runs on npu, amd · licence: Per upstream: Qwen3.5, Gemma 4, Hy-MT2 and SmolLM2 Apache-2.0; Phi-4 MIT; Llama 3.2 under the Llama licence · released 2026-11 · active

- **What it does:** Pre-built NPU-only and NPU-plus-iGPU 'hybrid' ONNX bundles for Qwen3.5 (4B and 9B), Gemma 4 (E2B, 12B), Phi-4, Llama 3.2 1B, Mistral 7B, Hy-MT2-1.8B translation, Qwen3-VL-4B and SmolLM2-135M. Older 1.8.0 hybrid and 2025 'onnx-ryzenai-npu' versions still sit beside them.
- **Good at:** Gives Ryzen AI users a tested model list; the 3B to 4B class runs comfortably in 16 GB of shared memory.
- **Weak at:** Downloads are low (tens to hundreds each) because most users go through Lemonade or FastFlowLM instead; 1.9 releases may be incompatible with older SDK versions; Phi-4 14B and Qwen3.5-9B are functional but not tuned.
- **Research note (no link, unverified):** Download counts of 100 to 270 per bundle suggest these are mostly consumed through AMD's tools. No forum threads compare them with GGUF on the iGPU.
- **Links:** [Hugging Face](https://huggingface.co/amd/Qwen3.5_4B_rai_1.9.0_npu) · [Home](https://ryzenai.docs.amd.com/en/latest/relnotes.html)
- **Popularity:** 2 Hugging Face likes · 211 recent downloads · licence on record: apache-2.0

### Ryzen AI Software (ONNX Runtime Vitis AI EP and OGA)

**library** · by AMD · memory need unknown · runs on npu, amd · licence: AMD EULA for the Windows installer (AMD account required); MIT for the RyzenAI-SW examples repo · released 2023 · active

- **What it does:** AMD's SDK that compiles and runs quantized or BF16 models on the XDNA NPU and iGPU of Ryzen AI PCs. Version 1.9.0 supports Phoenix, Hawk Point, Strix, Strix Halo, Krackan and Gorgon Point chips; LLM and BF16 paths need the newer XDNA 2 chips.
- **Good at:** The supported way to get Windows applications onto the NPU, with ResNet, YOLOv8, DistilBERT, Whisper, Parakeet and vision-language examples.
- **Weak at:** Installer and model-generation tools are behind an AMD account; the Linux release in 1.6.1 required old distributions and compiler or library workarounds; model generation is not supported on Linux in 1.8.
- **What people say:** The 1.6.1 Linux feedback thread complained about outdated distribution requirements and unusual library linking, saying it was nonetheless a step toward Linux use. A user with Ryzen AI 1.6, 1.7 and 1.8 reported the same XRT 'no such process' error on quicktest.py across releases.
- **Links:** [Repo](https://github.com/amd/RyzenAI-SW) · [Home](https://ryzenai.docs.amd.com/en/latest/index.html)
- **Discussion:** [1](https://github.com/amd/RyzenAI-SW/issues/313) · [2](https://github.com/amd/RyzenAI-SW/issues/334) · [3](https://github.com/amd/RyzenAI-SW/issues/2)
- **Popularity:** 903 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “AMD Ryzen™ AI Software includes the tools and runtime libraries for optimizing and deploying AI inference on your AMD Ryzen™ AI based PC.” [source](https://github.com/amd/RyzenAI-SW)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=39138821) · [2](https://news.ycombinator.com/item?id=39151774)

### RyzenAI-SW examples and demos

**library** · by AMD · memory need unknown · runs on npu, amd · licence: MIT · released 2023 · active

- **What it does:** Public repo with tutorials and demos: ResNet and YOLOv8 CNN examples, DistilBERT text classification in BF16, super-resolution, Nemotron OCR v2 on the NPU, an NPU plus GPU pipeline, Whisper and Parakeet-TDT speech demos with an OpenAI-compatible API, and WinML samples.
- **Good at:** Copyable end-to-end Ryzen AI recipes, including a Parakeet demo that splits encoder, decoder and mel work across NPU, GPU and CPU.
- **Weak at:** Git LFS needed; examples assume the closed SDK is installed.
- **What people say:** The repo's most active issue, titled 'Linux?', started in June 2023 and was still collecting comments in 2026, including a user who got FastFlowLM running on Linux in March 2026 and reports about 60 tokens a second on the NPU.
- **Links:** [Repo](https://github.com/amd/RyzenAI-SW)
- **Discussion:** [1](https://github.com/amd/RyzenAI-SW/issues/2)
- **Popularity:** 903 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/amd/RyzenAI-SW/issues/313)

### Vitis AI (Xilinx FPGA and Versal inference stack)

**library** · by AMD (Xilinx) · memory need unknown · runs on npu, amd · licence: Apache-2.0 · released 2019 · maintained

- **What it does:** Development stack for deploying neural networks on AMD adaptable SoCs and Alveo cards, with a DPU IP, quantizer, compiler, runtime and the Vitis ONNX Runtime EP. Release 5.0 (2026-02) targets Vitis and PetaLinux 2025.1 and says the model zoo and compiler have no update.
- **Good at:** FPGA-based fixed-latency vision inference and the lineage of the VitisAI EP now used by Ryzen AI.
- **Weak at:** Vitis AI Library is not available in 5.0; the stack has seen few model updates since 3.5 (2023); needs Vivado and PetaLinux.
- **Research note (no link, unverified):** I found no active community threads; Ryzen AI users have effectively moved to the NPU path while FPGA users stay on older releases.
- **Links:** [Repo](https://github.com/Xilinx/Vitis-AI) · [Home](https://xilinx.github.io/Vitis-AI/)
- **Popularity:** 1,820 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45401374) · [2](https://news.ycombinator.com/item?id=40622966) · [3](https://news.ycombinator.com/item?id=40616642)

### Whisper and Parakeet on the Ryzen AI NPU (amd/whisper-*-onnx-npu, NPU-Whisper-Base-Small)

**neural-model** · by AMD (models by OpenAI and NVIDIA) · 39M to 809M (Whisper); 0.6B (Parakeet) params · needs about 1.5 GB of memory (estimate) · runs on npu, amd · licence: Whisper bundles MIT; Parakeet CC-BY-4.0 · released 2025-07 · active

- **What it does:** ONNX Whisper tiny, small, medium and large-turbo builds for the NPU, plus a Parakeet TDT 0.6B demo that runs the Conformer encoder on the NPU, the decoder on the iGPU and feature extraction on the CPU. Release 1.8 also reports faster short-audio whisper.cpp transcription.
- **Good at:** Low-power dictation and meeting transcription without using the GPU.
- **Weak at:** NPU builds target specific chips and SDK versions; whisper-medium encoder BF16 needs an extra compiler option.
- **What people say:** The comments are about the Ryzen AI software stack in general, not these Whisper or Parakeet builds, and they mostly report friction. Users complain that the demo code was Windows-only, that Linux support in 1.6.1 needed a gated package and was tied to outdated distributions, and that the NPU was not detected on some machines (a 7940HS mini PC). Others hit XRT errors running the quicktest even after upgrading to 1.7, and one could not run a quantized model on the NPU.
- **Links:** [Hugging Face](https://huggingface.co/amd/whisper-large-turbo-onnx-npu) · [Repo](https://github.com/amd/RyzenAI-SW/tree/main/Demos/ASR/Parakeet-TDT)
- **Family** (as declared on Hugging Face): quantized from [Whisper large-v3-turbo (as dictation engine)](../how-people-use-them-app-level-categories/desktop-dictation-apps.md#whisper-large-v3-turbo-as-dictation-engine)
- **Discussion:** [1](https://github.com/amd/RyzenAI-SW/issues/2) · [2](https://github.com/amd/RyzenAI-SW/issues/5) · [3](https://github.com/amd/RyzenAI-SW/issues/313) · [4](https://github.com/amd/RyzenAI-SW/issues/334) · [5](https://github.com/amd/RyzenAI-SW/issues/172)
- **Popularity:** 903 GitHub stars · 4 Hugging Face likes · licence on record: mit
- **Discussions that name it:** [1](https://github.com/amd/RyzenAI-SW/issues/18)

### Vitis AI Model Zoo CNNs on Hugging Face (amd/resnet50, yolov8m, yolov5s, yolov3, yolox-s)

**neural-model** · by AMD (Xilinx) · 7M to about 62M params · needs about 0.2 GB of memory (estimate) · runs on npu, amd, mcu · licence: Apache-2.0 · released 2023-12 · stale

- **What it does:** Quantized ResNet50 and YOLO models from the Vitis AI zoo re-published on Hugging Face for use with Ryzen AI and Vitis AI Execution Provider.
- **Good at:** Reference models for getting a CNN onto the NPU or a DPU.
- **Weak at:** Dated architectures; effectively unmaintained (YOLOv8m last updated January 2024).
- **Research note (no link, unverified):** Near-zero download counts; Ryzen AI users generally quantize a current model with Quark instead.
- **Links:** [Hugging Face](https://huggingface.co/amd/resnet50)
- **Popularity:** 37 recent downloads · licence on record: apache-2.0

## Where to watch

- github.com/amd/RyzenAI-SW releases (1.9.0 on 2026-10-31) and issue #2 (Linux)
- github.com/lemonade-sdk/lemonade
- github.com/ROCm/FastFlowLM releases
- huggingface.co/amd (rai_1.9.0 bundles)
- ryzenai.docs.amd.com release notes
- github.com/amd/xdna-driver
- Phoronix coverage of amdxdna
