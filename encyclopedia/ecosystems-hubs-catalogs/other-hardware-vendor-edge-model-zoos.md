# Other hardware-vendor edge model zoos

*Family: [Ecosystems, hubs & catalogs](README.md) · 17 entries · maturity: moving-fast · researched 2026-12-02*

Each silicon vendor ships a curated collection of pretrained models already converted (and often precompiled) for its own NPU/DSP toolchain, plus the compiler/runtime that turns a stock PyTorch/TFLite/ONNX model into a chip-specific binary.

**Uses:** picking a detector/classifier that is already known to compile and run on a specific camera, router, or microcontroller NPU; bringing up a new accelerator board without training anything from scratch; benchmarking a chip's real NPU throughput with a reference model instead of a vendor's marketing number; running small local LLMs/VLMs/ASR on dedicated edge NPUs (Hailo-10H, RK3588, AX650N) via an Ollama-like server; cross-compiling the same open architecture (YOLO, MobileNet, Whisper) across several vendors' toolchains for a product line that ships multiple SoCs

## State of play

Every edge-NPU vendor now runs the same playbook pioneered by OpenVINO's Open Model Zoo: a public GitHub repo of reference models (mostly YOLO variants, MobileNet/ResNet classifiers, face/pose/segmentation nets, and now small ASR/TTS/LLM demos), paired with a vendor compiler (Hailo Dataflow Compiler, RKNN-Toolkit2, ST Edge AI Core, TI TIDL, NXP eIQ, Qualcomm AI Hub tooling) that is itself usually closed-source or NDA-gated even though the model zoo and runtime wrapper are open. 2025-2026 saw a clear shift toward GenAI on these chips: Rockchip's RKLLM runtime now runs Qwen3.5, Gemma 4, DeepSeek-R1-Distill and several VLMs on RK3588/RK3576; Hailo shipped Hailo-Ollama (an Ollama-compatible server) for the Hailo-10H; AXERA-TECH republishes small LLMs and VLMs compiled for its AX650N/AX8860 line on Hugging Face. Several older zoos were formally deprecated in favor of a browser-based model catalog: Luxonis retired depthai-model-zoo for the HubAI zoo at models.luxonis.com, and ST retired the GitHub stm32ai-modelzoo for the web-based ST Edge AI Model Explorer (edgeai.st.com) built on the same model set as stm32ai-modelzoo-services. Community sentiment is consistent across vendors: the model lists are useful starting points but thin on choice at each resolution/precision, config and compilation is finicky (SDK version pinning, NDA-gated compilers, Python-version landmines), and people mostly consume these zoos indirectly through an app that already did the compiling (Frigate's Hailo/RKNN detectors, Home Assistant add-ons) rather than running the compiler themselves. Arm's own ML-Zoo (Cortex-M/Ethos-U reference models) and Google Coral's pycoral/test_data were both archived in 2025, with Coral's open-source successor CoralNPU (a RISC-V NPU core, not a product yet) signaling Google's exit from dedicated TPU silicon. Windows ML and MediaTek's NeuroPilot both now lean on ONNX Runtime execution providers as the "open" path, keeping the actual NPU compiler closed or NDA-only behind it.

## What's still missing

No vendor zoo in this set publishes genuinely open-weight LLMs/VLMs trained or fine-tuned for their own NPU from scratch; every GenAI entry (Hailo-Ollama, RKLLM, AXERA, NXP GenAI Flow) is a recompiled/quantized port of an existing open model (Qwen, Gemma, Llama, MiniCPM), and the compiler/toolchain that actually targets the NPU is closed or NDA-gated in nearly every case (Hailo Dataflow Compiler, MediaTek NeuroPilot Neuron SDK, NXP GenAI Flow's encrypted models, TI's unconfirmed-licence TIDL stack). The fully open exception is Renesas's Apache-2.0 TVM-based RUHMI stack, but it has by far the smallest community of the group. There is also no single cross-vendor index of these zoos (unlike Hugging Face for general models); someone has to know a specific vendor's GitHub org to find its zoo at all.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AXERA-TECH model zoo (AXERA-TECH on Hugging Face)](#axera-tech-model-zoo-axera-tech-on-hugging-face) | library | 2 GB | ≤16 GB | npu | mixed (per-model, mostly permissive upstream licences) | active |
| [CoralNPU](#coralnpu) | library | ? | ? | npu | Apache-2.0 | active |
| [Hailo Model Zoo (hailo_model_zoo)](#hailo-model-zoo-hailo_model_zoo) | library | 1 GB | ≤16 GB | npu | MIT (repo); Dataflow Compiler is closed/NDA | active |
| [Hailo-Ollama / Hailo Model Zoo GenAI](#hailo-ollama--hailo-model-zoo-genai) | tool-app | 8 GB | ≤16 GB | npu | MIT | active |
| [Luxonis Model Zoo (HubAI)](#luxonis-model-zoo-hubai) | library | 0.3 GB | ≤16 GB | npu | mixed (replaces MIT-licensed depthai-model-zoo) | active |
| [MediaTek Genio IoT AI Hub Model Zoo (NeuroPilot)](#mediatek-genio-iot-ai-hub-model-zoo-neuropilot) | library | ? | ? | npu, cpu | not open (reference/benchmark resource; NeuroPilot SDK is NDA-gated) | active |
| [NXP eIQ Model Zoo + GenAI Flow](#nxp-eiq-model-zoo--genai-flow) | library | 2 GB | ≤16 GB | npu, cpu | mixed (some models MIT, e.g. yolov4-tiny-imx on Hugging Face); GenAI Flow models are encrypted/NXP-distributed | maintained |
| [Raspberry Pi AI HAT+ / AI HAT+ 2 (Hailo-8L / 8 / 10H)](#raspberry-pi-ai-hat--ai-hat-2-hailo-8l--8--10h) | tool-app | 1 GB | ≤16 GB | npu | MIT (hailo-rpi5-examples / hailo-apps) | active |
| [Renesas RZ/V DRP-AI TVM (RUHMI)](#renesas-rzv-drp-ai-tvm-ruhmi) | library | 0.5 GB | ≤16 GB | npu, cpu | Apache-2.0 | maintained |
| [RKLLM (rknn-llm toolkit and runtime)](#rkllm-rknn-llm-toolkit-and-runtime) | library | 4 GB | ≤16 GB | npu | unknown (LICENSE file present, type not stated on repo page) | active |
| [RKNN Model Zoo (rknn_model_zoo)](#rknn-model-zoo-rknn_model_zoo) | library | 1 GB | ≤16 GB | npu | Apache-2.0 | active |
| [ST Edge AI Model Explorer (successor to STM32 AI Model Zoo)](#st-edge-ai-model-explorer-successor-to-stm32-ai-model-zoo) | library | 0.1 GB | ≤16 GB | mcu, npu, cpu | mixed (per-model; repo services under stm32ai-modelzoo-services licence) | active |
| [TI edgeai-tensorlab (edgeai-modelzoo, TIDL)](#ti-edgeai-tensorlab-edgeai-modelzoo-tidl) | library | 0.5 GB | ≤16 GB | npu, cpu | unknown (LICENSE file present, type not confirmed) | active |
| [Windows ML (execution-provider catalog)](#windows-ml-execution-provider-catalog) | library | ? | ? | cpu, nvidia, amd, npu | proprietary (Windows component); ONNX Runtime core is MIT | active |
| [Arm ML-Zoo](#arm-ml-zoo) | library | 20 MB | ≤16 GB | mcu, npu, cpu | Apache-2.0 | superseded |
| [depthai-model-zoo (legacy)](#depthai-model-zoo-legacy) | library | 0.3 GB | ≤16 GB | npu | MIT | superseded |
| [Google Coral Edge TPU models (test_data) + pycoral](#google-coral-edge-tpu-models-test_data--pycoral) | library | 0.1 GB | ≤16 GB | npu | Apache-2.0 | stale |

## Entries

### AXERA-TECH model zoo (AXERA-TECH on Hugging Face)

**library** · by AXERA-TECH · 0.5B-7B class LLM/VLM + vision/audio models params · needs about 2 GB of memory (estimate) · runs on npu · licence: mixed (per-model, mostly permissive upstream licences) · released 2023 · active

- **What it does:** 318+ models republished and compiled for AXERA's Pulsar2/PPQ-XS toolchains targeting AX650N/AX8860, AX630C/AX620Q, AX615 and AX637/AX520/AX513 NPUs, spanning small LLMs (Qwen2.5/3/3.5, MiniCPM, DeepSeek-R1-Distill, SmolLM), VLMs (Qwen2.5/3-VL, InternVL3.5, FastVLM, Janus-Pro), vision (YOLO, Depth-Anything-V2, Real-ESRGAN, LivePortrait) and audio (Whisper, SenseVoice, CosyVoice2, Kokoro).
- **Good at:** one of the most actively updated vendor zoos for running real chat-capable LLMs/VLMs on sub-$50 NPU boards; wide breadth across modalities
- **Weak at:** chip-to-model mapping is not documented on the org page itself; naming (AX8860 etc.) tracks very recent silicon that has little independent community documentation yet
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/AXERA-TECH)

### CoralNPU

**library** · by Google Research · n/a (IP core, not a model set) params · memory need unknown · runs on npu · licence: Apache-2.0 · released 2026 · active

- **What it does:** An open-source RISC-V-based (rv32imf_zve32x) ML accelerator core from Google Research aimed at ultra-low-power wearables (hearables, AR glasses, smartwatches); it is silicon IP and a Verilator/Cocotb/UVM simulation and Bazel build stack, not a shipping chip or a model zoo yet.
- **Good at:** signals where Google's edge-NPU effort is heading post-Coral: an open core others can integrate, rather than another closed Coral-branded accelerator
- **Weak at:** pre-silicon; no consumer hardware, no model zoo, and no drop-in replacement yet for the archived Coral TPU boards
- **Links:** [Repo](https://github.com/google-coral/coralnpu)
- **Popularity:** 2,734 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Coral NPU is a hardware accelerator for ML inferencing.” [source](https://github.com/google-coral/coralnpu)
- **Discussions that name it:** [1](https://github.com/google-coral/coralnpu/issues/13) · [2](https://github.com/google-coral/coralnpu/issues/37)

### Hailo Model Zoo (hailo_model_zoo)

**library** · by Hailo · n/a (per-model) params · needs about 1 GB of memory (estimate) · runs on npu · licence: MIT (repo); Dataflow Compiler is closed/NDA · released 2021 · active

- **What it does:** A GitHub repo of public and Hailo-trained vision models (classification, detection, segmentation, pose, OCR, depth, embeddings) with recipes for the full Dataflow Compiler flow: parse, optimize, compile, evaluate for Hailo-8/8L (v2.x branch) and Hailo-10H/15H/15L (master branch).
- **Good at:** known-good YOLO/MobileNet/ResNet/CLIP/SigLIP variants that are already verified to compile for a given Hailo chip; retraining recipes for Hailo's own detectors
- **Weak at:** the Dataflow Compiler itself is not public (non-customers must contact Hailo); pre-compiled HEFs only ship at fixed resolutions (e.g. YOLOv11s only at 640x640), so anything else needs a local recompile
- **What people say:** Frigate/Home Assistant users on the Hailo community forum say you can swap in any zoo model by changing the name in the config as long as it exists in the GitHub repo, and that Frigate defaults to YOLOv6n on both Hailo-8 and Hailo-8L; one Pi5+Hailo-8L user reported successfully swapping to yolov8s from the zoo for better accuracy at the cost of speed.
- **Links:** [Repo](https://github.com/hailo-ai/hailo_model_zoo)
- **Discussion:** [1](https://community.hailo.ai/t/hailo-official-integration-with-frigate/13679) · [2](https://community.hailo.ai/t/yolov11-models-compiled-at-320x320-resolution/19163) · [3](https://github.com/blakeblackshear/frigate/discussions/21137)
- **Popularity:** 728 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/hailo-ai/hailo_model_zoo/pull/41)

### Hailo-Ollama / Hailo Model Zoo GenAI

**tool-app** · by Hailo · needs about 8 GB of memory (estimate) · runs on npu · licence: MIT · released 2025 · active

- **What it does:** An Ollama-compatible C++ server built on HailoRT that serves small LLMs and VLMs on a Hailo-10H module, with an OpenAI-compatible /v1/chat/completions endpoint and tool-calling support; models are listed separately and pulled like Ollama models.
- **Good at:** drop-in local chat API on a dedicated Hailo-10H NPU instead of a GPU; can share the device with other HailoRT apps (e.g. Whisper) via a vdevice group ID
- **Weak at:** stateless API (clients must resend full message/tool history each call); requires the Hailo-10H specifically, not usable on Hailo-8/8L
- **What people say:** A pull request fixed failures (HAILO_INTERNAL_FAILURE from HailoRT) when prompts were serialized, by replacing manual JSON string building with nlohmann/json.
- **Links:** [Repo](https://github.com/hailo-ai/hailo_model_zoo_genai)
- **Discussion:** [1](https://github.com/hailo-ai/hailo_model_zoo_genai/pull/12)
- **Popularity:** 120 GitHub stars · licence on record: MIT

### Luxonis Model Zoo (HubAI)

**library** · by Luxonis · n/a (per-model) params · needs about 0.3 GB of memory (estimate) · runs on npu · licence: mixed (replaces MIT-licensed depthai-model-zoo) · released 2024 · active

- **What it does:** A web catalog (models.luxonis.com, 50+ models and growing) of pretrained models for Luxonis OAK cameras running DepthAI V3, spanning object detection, OCR, instance/semantic segmentation, keypoint and feature detection, classification, regression, line detection, low-light enhancement, denoising, embeddings and depth estimation (e.g. YOLOv6 Nano, YOLOv8 Nano Pose, MediaPipe Hand Landmarker, Depth Anything V2, RF-DETR Nano).
- **Good at:** wide and current task coverage for OAK/RVC-based cameras with a browsable, filterable catalog instead of a flat GitHub README
- **Weak at:** formally replaced the older depthai-model-zoo (now deprecated with a redirect notice), so older blobconverter-based tutorials/code pointing at the legacy repo are stale
- **What people say:** Contributors submit custom-trained models to the zoo, such as a yolov7-tiny variant that detects orange traffic cones and an overhead object detector. Listings are sometimes updated after Luxonis fixes bugs in its tools.
- **Links:** [Repo](https://github.com/luxonis/depthai-model-zoo) · [Home](https://models.luxonis.com)
- **Discussion:** [1](https://github.com/luxonis/depthai-model-zoo/issues/26) · [2](https://github.com/luxonis/depthai-model-zoo/pull/31) · [3](https://github.com/luxonis/depthai-model-zoo/pull/1) · [4](https://github.com/luxonis/depthai-model-zoo/pull/32)
- **Popularity:** 44 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/luxonis/depthai-model-zoo/pull/20)

### MediaTek Genio IoT AI Hub Model Zoo (NeuroPilot)

**library** · by MediaTek · n/a (per-model; GenAI models not independently listed) params · memory need unknown · runs on npu, cpu · licence: not open (reference/benchmark resource; NeuroPilot SDK is NDA-gated) · released 2023 · active

- **What it does:** A reference model collection for benchmarking CPU/GPU/NPU performance on MediaTek Genio SoCs (360/420/520/700/720/1200/350 and GenioPro 5100), covering TFLite analytical-AI models (MobileNet/SSD/YOLOv5s pre-converted and Neuron-compiled) and pointers to generative-AI capability data; also documents an ONNX Runtime path that avoids the proprietary NeuroPilot toolchain.
- **Good at:** comparing TFLite-delegate vs. ONNX Runtime performance on a given Genio chip without first obtaining the NeuroPilot SDK
- **Weak at:** explicitly a benchmarking/capability resource, not a production model source ("model accuracy is not addressed"); the Neuron SDK/NP Converter needed for real NPU acceleration is NDA-gated, and GenAI model deployment requires a MediaTek NDA entirely
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://genio.mediatek.com/doc/iot-aihub/ai_hub/model_zoo/overview.html)

### NXP eIQ Model Zoo + GenAI Flow

**library** · by NXP · varies; GenAI Flow LLMs are small (<4B) params · needs about 2 GB of memory (estimate) · runs on npu, cpu · licence: mixed (some models MIT, e.g. yolov4-tiny-imx on Hugging Face); GenAI Flow models are encrypted/NXP-distributed · released 2021 · maintained

- **What it does:** A domain/task/model-organized zoo (github.com/NXP/eiq-model-zoo) of classification, face-recognition and detection models for i.MX NPUs (Ethos-U65 on i.MX93, Neutron on i.MX95/943), plus GenAI Flow, a packaged pipeline that runs small LLM/speech/TTS models on the i.MX95's Neutron NPU with int8/int4 quantization.
- **Good at:** pointing at a model already matched to a specific i.MX NPU delegate; GenAI Flow gives a turnkey local voice-assistant pipeline on i.MX95 without hand-building a quantization flow
- **Weak at:** NXP community forum users call the zoo's navigation unclear and some reference models old; GenAI Flow's bundled models are encrypted (not inspectable/portable), and a documented bug produces garbled LLM output on i.MX95 with the Neutron NPU pending a BSP fix
- **What people say:** An NXP community member reported the eIQ Model Zoo "wasn't very clear" to navigate and that some reference models were old; a separate GenAI-Flow thread reports garbled LLM output on i.MX95/Neutron while waiting on a firmware/BSP patch.
- **Links:** [Repo](https://github.com/NXP/eiq-model-zoo)
- **Discussion:** [1](https://community.nxp.com/t5/Generative-AI-LLMs/Output-error-running-eiq-genai-flow-with-Neutron/m-p/2177539)
- **Popularity:** 58 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/NXP/eiq-model-zoo/issues/5) · [2](https://github.com/NXP/eiq-model-zoo/issues/7) · [3](https://github.com/NXP/eiq-model-zoo/issues/6) · [4](https://github.com/NXP/eiq-model-zoo/issues/3)

### Raspberry Pi AI HAT+ / AI HAT+ 2 (Hailo-8L / 8 / 10H)

**tool-app** · by Raspberry Pi / Hailo · needs about 1 GB of memory (estimate) · runs on npu · licence: MIT (hailo-rpi5-examples / hailo-apps) · released 2024 · active

- **What it does:** An add-on NPU board for Raspberry Pi 5 (13 or 26 TOPS Hailo-8L/8, newer 10H variant) with example pipelines (detection, pose, segmentation, depth) built on the Hailo Model Zoo and HailoRT.
- **Good at:** cheap, well-documented local object detection for a Pi5 camera rig; first-class Frigate 0.16+ integration
- **Weak at:** the older hailo-rpi5-examples repo is now marked outdated in favor of hailo-apps; still needs the closed Dataflow Compiler for anything beyond the shipped examples
- **What people say:** Jeff Geerling's and multiple Frigate/Home Assistant forum writeups treat the AI HAT+Frigate combo as the default cheap local-NVR AI setup for Pi5; HA forum threads discuss sharing one Hailo device across Frigate and other add-ons.
- **Links:** [Repo](https://github.com/hailo-ai/hailo-rpi5-examples)
- **Discussion:** [1](https://community.home-assistant.io/t/hailo8l-hat-pi5-integration-frigate-home-assistant-os/966185) · [2](https://www.jeffgeerling.com/blog/2026/frigate-with-hailo-for-object-detection-on-a-raspberry-pi/)
- **Popularity:** 961 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/hailo-ai/hailo-rpi5-examples/issues/98) · [2](https://github.com/hailo-ai/hailo-rpi5-examples/issues/189) · [3](https://github.com/hailo-ai/hailo-rpi5-examples/issues/37) · [4](https://github.com/hailo-ai/hailo-rpi5-examples/issues/23) · [5](https://github.com/hailo-ai/hailo-rpi5-examples/issues/63)

### Renesas RZ/V DRP-AI TVM (RUHMI)

**library** · by Renesas / EdgeCortix · n/a (per-model) params · needs about 0.5 GB of memory (estimate) · runs on npu, cpu · licence: Apache-2.0 · released 2022 · maintained

- **What it does:** A TVM-backend compiler stack (RUHMI, built on EdgeCortix MERA 2.0) that extends Renesas's DRP-AI Translator so CPU and the DRP-AI accelerator can jointly run inference on RZ/V2H, V2L, V2M, V2MA and V2N MPUs; ships a tested model list, a ResNet18 tutorial, and a pruning/QAT path via the DRP-AI Extension Package.
- **Good at:** open (Apache-2.0) compiler stack rather than a closed vendor tool, with EdgeCortix's TVM lineage giving reasonably broad model-architecture support
- **Weak at:** small community (dozens of stars/forks vs. thousands for Hailo/RKNN zoos); the tested-model list lives in a separate doc file rather than being prominent in the README
- **What people say:** Users report compile failures with compile_pytorch_model.py and difficulty deploying LLMs, since the DRP-AI Translator lacks some operators. One reports very slow YOLOv12 inference on RZ/V2H because its dynamic attention MatMul is unsupported, and others ask for a Python runtime.
- **Links:** [Repo](https://github.com/renesas-rz/rzv_drp-ai_tvm)
- **Discussion:** [1](https://github.com/renesas-rz/rzv_drp-ai_tvm/issues/22) · [2](https://github.com/renesas-rz/rzv_drp-ai_tvm/issues/38) · [3](https://github.com/renesas-rz/rzv_drp-ai_tvm/issues/72) · [4](https://github.com/renesas-rz/rzv_drp-ai_tvm/issues/29) · [5](https://github.com/renesas-rz/rzv_drp-ai_tvm/issues/7) · [6](https://github.com/renesas-rz/rzv_drp-ai_tvm/issues/56)
- **Popularity:** 66 GitHub stars · licence on record: Apache-2.0

### RKLLM (rknn-llm toolkit and runtime)

**library** · by Rockchip (airockchip) · 0.5B-8B class params · needs about 4 GB of memory (estimate) · runs on npu · licence: unknown (LICENSE file present, type not stated on repo page) · released 2023 · active

- **What it does:** A PC-side toolkit (RKLLM-Toolkit) that converts and quantizes LLMs/VLMs, plus a C/C++ runtime that runs them on RK3588/RK3576/RK3562/RV1126B NPUs; supports Qwen2/2.5/3/3.5, Llama, Phi, Gemma2/3/3n/4 (including audio input), MiniCPM3/4, DeepSeek-R1-Distill and VLMs like Qwen2.5/3-VL, InternVL2/3, MiniCPM-V and SmolVLM.
- **Good at:** running real chat-capable LLMs and small VLMs entirely on an RK3588 NPU instead of the CPU; broad and fast-growing model coverage (LFM2.5-VL and Spark-X2.5 added in the latest release)
- **Weak at:** w8a8-only quantization for most demo builds; Python 3.12 and RWKV conversion need special flags/requirements files; NPU-side bugs (use-after-free on multi-instance init, EOS token parsing) show up in recent release notes
- **What people say:** One RK3588 user with 8 GB of RAM reports an error when running Qwen2.5-VL-3B with the Qwen2-VL-2B demo program.
- **Links:** [Repo](https://github.com/airockchip/rknn-llm)
- **Discussion:** [1](https://github.com/airockchip/rknn-llm/issues/304)
- **Popularity:** 1,795 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “RKLLM-Toolkit is a software development kit for users to perform model conversionand quantization on PC.” [source](https://github.com/airockchip/rknn-llm)
- **Discussions that name it:** [1](https://github.com/airockchip/rknn-llm/issues/388) · [2](https://github.com/airockchip/rknn-llm/issues/480)

### RKNN Model Zoo (rknn_model_zoo)

**library** · by Rockchip (airockchip) · n/a (per-model) params · needs about 1 GB of memory (estimate) · runs on npu · licence: Apache-2.0 · released 2021 · active

- **What it does:** Deployment examples for vision, speech and translation models (YOLO v5-v8/v10/v11/26, ResNet/MobileNet, RetinaFace, PP-OCR, CLIP, Whisper, YAMNet) exported to RKNN format for Rockchip NPUs, with Python and C runtime APIs.
- **Good at:** wide chip coverage (RK3562/66/68/76/88, RV1103/1106, older RK3399Pro/RK1808/RV1109/1126) with per-chip FPS numbers; active YOLO26/YOLO-World support on RK3588
- **Weak at:** older RV1103/1106 and legacy RKNPU1 chips only get a small subset of models; toolchain requires pinned gcc-linaro/Android NDK versions or demo builds fail
- **What people say:** Users report output problems with the YOLO examples, including fragmented segmentation masks on RK3588, wrong pose post-processing and a C++ model that fails to load, plus garbled PP-OCRv5 results. One request asks for RF-DETR support, citing its Apache 2.0 licence against Ultralytics' AGPL.
- **Links:** [Repo](https://github.com/airockchip/rknn_model_zoo)
- **Discussion:** [1](https://github.com/airockchip/rknn_model_zoo/issues/303) · [2](https://github.com/airockchip/rknn_model_zoo/issues/302) · [3](https://github.com/airockchip/rknn_model_zoo/issues/193) · [4](https://github.com/airockchip/rknn_model_zoo/issues/366) · [5](https://github.com/airockchip/rknn_model_zoo/issues/333) · [6](https://github.com/airockchip/rknn_model_zoo/issues/199)
- **Popularity:** 2,941 GitHub stars · licence on record: Apache-2.0

### ST Edge AI Model Explorer (successor to STM32 AI Model Zoo)

**library** · by STMicroelectronics · n/a (per-model) params · needs about 0.1 GB of memory (estimate) · runs on mcu, npu, cpu · licence: mixed (per-model; repo services under stm32ai-modelzoo-services licence) · released 2026 · active

- **What it does:** A web catalog (edgeai.st.com/model-explorer) of pretrained models for STM32 microcontrollers and the STM32N6's Neural-ART NPU, replacing the GitHub-only STM32 AI Model Zoo; covers image classification, object detection, pose/hand/face, segmentation, audio event detection, time-series classification/regression, speech enhancement, re-identification, gaze estimation and neural style transfer.
- **Good at:** a single browsable place to find a model that is known to fit an STM32F4/F7/H7/L4/U5/MP1/N6 target, with YAML-driven training/quantization/benchmark workflows in the companion stm32ai-modelzoo-services repo
- **Weak at:** the GitHub STM32 AI Model Zoo repo itself is deprecated/thin (model list moved off-repo), so the browsable catalog is now the only up-to-date source; STM32N6-specific guidance (e.g. YAMNet-1024 recommended for audio event detection) is scattered across ST community forum posts rather than the docs
- **What people say:** ST community forum threads (e.g. on running model-zoo models on STM32N6, and on which model to use for audio event detection) show developers actively cross-referencing the zoo against the STM32N6-AI dev board rather than finding complete guidance in one place.
- **Links:** [Repo](https://github.com/STMicroelectronics/stm32ai-modelzoo-services) · [Home](https://edgeai.st.com/model-explorer/models)
- **Discussion:** [1](https://community.st.com/stm32-mcus-60/how-to-run-ai-models-from-model-zoo-on-stm32n6-153170) · [2](https://community.st.com/edge-ai-134/recommended-platforms-for-audio-event-detection-model-zoo-156321)
- **Popularity:** 174 GitHub stars
- **Discussions that name it:** [1](https://github.com/STMicroelectronics/stm32ai-modelzoo-services/issues/9) · [2](https://github.com/STMicroelectronics/stm32ai-modelzoo-services/issues/46) · [3](https://github.com/STMicroelectronics/stm32ai-modelzoo-services/pull/12)

### TI edgeai-tensorlab (edgeai-modelzoo, TIDL)

**library** · by Texas Instruments · n/a (per-model) params · needs about 0.5 GB of memory (estimate) · runs on npu, cpu · licence: unknown (LICENSE file present, type not confirmed) · released 2020 · active

- **What it does:** An umbrella repo bundling TI's edge-AI model training, quantization, compilation and benchmarking stack: edgeai-modelzoo (example pretrained models), edgeai-tidl-tools / edgeai-tidlrunner (TIDL compiler/benchmark), edgeai-modelmaker (bring-your-own-data CLI training) and edgeai-modeloptimization, built on mmdetection/mmpose/torchvision training repos, for TI's AM6x/TDA4-class MPUs.
- **Good at:** an end-to-end path from training to a TIDL-compiled binary without leaving TI's tooling; actively released (r11.2, March 2026) alongside matching edgeai-tidl-tools versions
- **Weak at:** documentation is spread across many sub-repos rather than one place; edgeai-yolox is already deprecated in favor of mmdetection/mmpose, and edgeai-benchmark is being phased out for edgeai-tidlrunner, so tooling churns under users
- **What people say:** Users report several breakages, including the modelmaker artifact step failing, the benchmark tutorial notebook not producing compiled artifacts, and an ImportError in run_detection_export.sh. One issue describes using edgeai-modeloptimization model surgery to make faster lite versions of mmyolo models.
- **Links:** [Repo](https://github.com/TexasInstruments/edgeai-tensorlab)
- **Discussion:** [1](https://github.com/TexasInstruments/edgeai-tensorlab/issues/10) · [2](https://github.com/TexasInstruments/edgeai-tensorlab/issues/3) · [3](https://github.com/TexasInstruments/edgeai-tensorlab/issues/16) · [4](https://github.com/TexasInstruments/edgeai-tensorlab/issues/7) · [5](https://github.com/TexasInstruments/edgeai-tensorlab/issues/20) · [6](https://github.com/TexasInstruments/edgeai-tensorlab/issues/14)
- **Popularity:** 98 GitHub stars

### Windows ML (execution-provider catalog)

**library** · by Microsoft · n/a (runtime, not a model set) params · memory need unknown · runs on cpu, nvidia, amd, npu · licence: proprietary (Windows component); ONNX Runtime core is MIT · released 2025 · active

- **What it does:** A Windows-maintained copy of ONNX Runtime that runs ONNX models locally and dynamically downloads vendor execution providers (AMD GPU, NVIDIA NvTensorRtRtx, Intel OpenVINO, Qualcomm QNN, AMD VitisAI, experimental WebGPU) so apps don't have to bundle IHV SDKs; feeds Microsoft's Foundry Local model catalog.
- **Good at:** letting one ONNX model/app target NPU, GPU or CPU across different Windows PCs without separate builds per vendor SDK; EPs stay centrally updated by Windows rather than the app
- **Weak at:** NPU and vendor-specific GPU EPs require Windows 11 24H2+ and matching drivers; it is a runtime/EP-management layer, not itself a source of models (models come from Foundry Local, Hugging Face, etc.); each EP carries its own separate licence to accept
- **What people say:** One commenter describes Windows ML as an inference framework with vendor-agnostic support across CPU, NPU and GPU. Another says Microsoft's recent developer conference focused heavily on local AI and Windows ML.
- **Links:** [Home](https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/overview)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50027716) · [2](https://news.ycombinator.com/item?id=48389140)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50639480)

### Arm ML-Zoo

**library** · by Arm · n/a (per-model, mostly <1M-10M params) params · needs about 20 MB of memory (estimate) · runs on mcu, npu, cpu · licence: Apache-2.0 · released 2020 · superseded

- **What it does:** A reference set of TFLite models (keyword spotting, visual wake words, anomaly detection, noise suppression, MobileNetV2, SSD MobileNet, tiny Wav2Letter ASR, SESR super-resolution) optimized and benchmarked for Cortex-A/M, Mali GPU and Ethos-U.
- **Good at:** long-standing, well-documented reference numbers for tiny MCU/Ethos-U inference loads (the baseline many TinyML papers compare against)
- **Weak at:** the repo was archived by Arm in mid-2025 (read-only, no more updates); several FP32 variants explicitly don't run on Ethos-U, and object detectors don't run on Cortex-M at all
- **Links:** [Repo](https://github.com/ARM-software/ml-zoo)
- **Popularity:** 264 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/Arm-Examples/ML-zoo/issues/58) · [2](https://github.com/Arm-Examples/ML-zoo/issues/60) · [3](https://github.com/Arm-Examples/ML-zoo/issues/19) · [4](https://github.com/Arm-Examples/ML-zoo/issues/54) · [5](https://github.com/Arm-Examples/ML-zoo/issues/21)

### depthai-model-zoo (legacy)

**library** · by Luxonis · needs about 0.3 GB of memory (estimate) · runs on npu · licence: MIT · released 2020 · superseded

- **What it does:** The original GitHub-based model zoo for DepthAI/OAK cameras, consumed via the blobconverter Python API (blobconverter.from_zoo(...)); formally deprecated in favor of the Luxonis Model Zoo (HubAI) at models.luxonis.com.
- **Good at:** still works for existing blobconverter-based pipelines on DepthAI V2
- **Weak at:** explicitly marked deprecated on the repo itself; not where new models are added
- **Links:** [Repo](https://github.com/luxonis/depthai-model-zoo)
- **Popularity:** 44 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/luxonis/depthai-model-zoo/issues/26)

### Google Coral Edge TPU models (test_data) + pycoral

**library** · by Google Coral · n/a (per-model, mostly MobileNet/EfficientNet/SSD class) params · needs about 0.1 GB of memory (estimate) · runs on npu · licence: Apache-2.0 · released 2019 · stale

- **What it does:** A fixed set of pre-quantized classification/detection TFLite models and the pycoral Python runtime for the Coral Edge TPU USB/M.2/dev-board accelerators.
- **Good at:** still the baseline detector Frigate's built-in Coral support and many existing Home Assistant/NVR setups use, since Coral hardware is already widely deployed
- **Weak at:** both pycoral and google-coral/test_data were archived (read-only) by Google in mid-2025, the libraries must be installed from apt rather than pip, and there is no path to new models or newer Python versions; Google's open-source successor CoralNPU is a RISC-V IP core with no shipping consumer hardware yet
- **Links:** [Repo](https://github.com/google-coral/pycoral)
- **Popularity:** 402 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/google-coral/pycoral/issues/137) · [2](https://github.com/google-coral/pycoral/issues/85) · [3](https://github.com/google-coral/pycoral/issues/34) · [4](https://github.com/google-coral/pycoral/issues/57) · [5](https://github.com/google-coral/pycoral/issues/110)

## Where to watch

- github.com/hailo-ai
- github.com/airockchip
- models.luxonis.com
- github.com/NXP/eiq-model-zoo
- edgeai.st.com
- github.com/TexasInstruments/edgeai-tensorlab
- github.com/renesas-rz
- huggingface.co/AXERA-TECH
- github.com/google-coral/coralnpu
- r/homeassistant
- r/frigate_nvr (via Frigate GitHub discussions)
- community.hailo.ai
