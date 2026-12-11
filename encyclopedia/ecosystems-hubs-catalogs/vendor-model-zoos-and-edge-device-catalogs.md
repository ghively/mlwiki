# Vendor model zoos and edge-device catalogs

*Family: [Ecosystems, hubs & catalogs](README.md) · 11 entries · maturity: moving-fast · researched 2026-12-02*

Collections of pre-trained models that a chip or board vendor has converted, tested and documented for its own neural accelerator or microcontroller, so developers can start from a known-good file.

**Uses:** Deploy a detector on a Snapdragon phone or Windows-on-Arm laptop; Run a quantized classifier on an ESP32-S3; Find a ready ONNX or TFLite model for an edge board; Start from a tested keyword-spotting or person-detection model for a microcontroller; Compile a vendor-tested detector for a small NPU board instead of converting it by hand; Compare a few vendor-tested models on one edge board; Pick a pose or face model that already has vendor quantization settings; Learn a vendor toolchain from its sample models before building a product

## State of play

Every major edge accelerator vendor now publishes a model zoo or a model explorer. Most entries are convolutional vision models (classification, detection, pose, segmentation) and small audio models, pre-converted for the vendor's compiler. Software stacks differ, so a model that compiles for one chip usually needs a separate conversion for another. Several vendors have recently moved from static zoos to searchable explorers that show measured figures and compiled files. The useful entries are the ones with a documented conversion path and a licence on the model files, and many zoos do not state the model licence separately from the toolkit licence.

## What's still missing

Model licences are often unstated or differ from the toolkit licence, so each model file must be checked before a product ships. Compiled files only run on the matching chip, and vendor compilers are sometimes proprietary (for example the Axelera EULA). Zoos can lag behind newer architectures, so transformer and large-language-model support on small NPUs is thin. Some well-known zoos are archived or no longer updated.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Axelera Metis and Voyager SDK](#axelera-metis-and-voyager-sdk) | tool-app | ? | ? | npu | Axelera End User Licence Agreement (proprietary, must be accepted) | active |
| [Coral model catalogue (Edge TPU)](#coral-model-catalogue-edge-tpu) | neural-model | 0.1 GB | ≤16 GB | npu | Unknown for the model files; code samples are Apache-2.0 | maintained |
| [ESP-DL and its model zoo](#esp-dl-and-its-model-zoo) | library | ? | ? | mcu | MIT | active |
| [Hailo Model Zoo](#hailo-model-zoo) | library | 0.5 GB | ≤16 GB | npu | MIT (code); licence for pre-trained model files not stated in the sources reviewed, check each model | maintained |
| [MediaPipe Solutions and samples](#mediapipe-solutions-and-samples) | library | ? | ? | phone, browser, cpu | Apache-2.0 | active |
| [MemryX Model Explorer and developer hub](#memryx-model-explorer-and-developer-hub) | library | ? | ? | npu | Software repositories vary (MIT, MPL-2.0); each model follows its upstream licence | active |
| [Qualcomm AI Hub Models](#qualcomm-ai-hub-models) | library | ? | ? | phone, npu, cpu | BSD-3-Clause for the repo; individual model licences vary | active |
| [ST Edge AI Model Explorer (successor to STM32 AI Model Zoo)](#st-edge-ai-model-explorer-successor-to-stm32-ai-model-zoo) | library | 0.1 GB | ≤16 GB | mcu, npu, cpu | mixed (per model; service code under the stm32ai-modelzoo-services licence) | active |
| [Synaptics Astra SR100 person detection and pose models](#synaptics-astra-sr100-person-detection-and-pose-models) | neural-model | ? | ? | mcu, npu | Apache-2.0 | active |
| [ONNX Model Zoo](#onnx-model-zoo) | library | ? | ? | cpu, browser | Apache-2.0 | superseded |
| [Open Model Zoo (OpenVINO)](#open-model-zoo-openvino) | library | ? | ? | cpu, nvidia, npu | Apache-2.0 | stale |

## Entries

### Axelera Metis and Voyager SDK

**tool-app** · by Axelera AI · memory need unknown · runs on npu · licence: Axelera End User Licence Agreement (proprietary, must be accepted) · released 2024 · active

- **What it does:** A toolkit and model set for the Metis accelerator that compiles vision models for on-device inference.
- **Good at:** Ships tested pipelines for common vision tasks on the accelerator.
- **Weak at:** Proprietary licence and a hardware-specific compiler; models do not move to other accelerators.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/axelera-ai-hub/voyager-sdk) · [Home](https://www.axelera.ai)
- **Popularity:** 168 GitHub stars

### Coral model catalogue (Edge TPU)

**neural-model** · by Google · small (per model) params · needs about 0.1 GB of memory (estimate) · runs on npu · licence: Unknown for the model files; code samples are Apache-2.0 · released unknown · maintained

- **What it does:** A catalogue of image classification, detection and pose models compiled for the Coral Edge TPU.
- **Good at:** Small models that run on very low-power hardware with a long track record in tutorials.
- **Weak at:** Models target older TensorFlow Lite conversions and a single accelerator family; licence of each model file must be checked.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://coral.ai/models/all/)

### ESP-DL and its model zoo

**library** · by Espressif · n/a (models from 1M to a few M) params · memory need unknown · runs on mcu · licence: MIT · released 2021 · active

- **What it does:** Inference framework and quantization flow for ESP32-S3 and ESP32-P4 with ready models: YOLO11n and YOLO26 detectors, ESPDet-Pico, MobileNetV2 and PP-OCR text recognition.
- **Good at:** Genuine neural inference on microcontrollers with a documented quantize-and-deploy path.
- **Weak at:** Only Espressif chips; models are tiny and narrow; needs ESP-IDF 5.3 or later.
- **Research note (no link, unverified):** The README shows continued releases through late 2026 (v3.3.x).
- **Links:** [Repo](https://github.com/espressif/esp-dl)
- **Popularity:** 1,248 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “ESP-DL is a lightweight and efficient neural network inference framework designed specifically for ESP series chips.” [source](https://github.com/espressif/esp-dl)
- **Discussions that name it:** [1](https://github.com/espressif/esp-dl/issues/241) · [2](https://github.com/espressif/esp-dl/issues/66) · [3](https://github.com/espressif/esp-dl/issues/59) · [4](https://github.com/espressif/esp-dl/issues/277)

### Hailo Model Zoo

**library** · by Hailo · n/a (per model) params · needs about 0.5 GB of memory (estimate) · runs on npu · licence: MIT (code); licence for pre-trained model files not stated in the sources reviewed, check each model · released unknown · maintained

- **What it does:** A repository and model documentation set of vision models compiled for Hailo accelerators, with evaluation scripts.
- **Good at:** Clear per-model documentation and a single toolchain path for the Hailo-8 family.
- **Weak at:** Support depends on which Hailo generation and branch is used; model file terms need separate checking.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/hailo-ai/hailo_model_zoo) · [Home](https://hailo.ai/developer-zone/model-zoo/)
- **Popularity:** 728 GitHub stars · licence on record: MIT

### MediaPipe Solutions and samples

**library** · by Google AI Edge · memory need unknown · runs on phone, browser, cpu · licence: Apache-2.0 · released 2019 · active

- **What it does:** Low-code Tasks API and web demos for on-device vision, audio and text tasks with bundled small models.
- **Good at:** Landmarks, detection, classification and embeddings on phone and web.
- **Weak at:** Task models are fixed Google builds; custom models go through Model Maker or LiteRT.
- **Research note (no link, unverified):** Official samples repo is the practical entry point.
- **Links:** [Repo](https://github.com/google-ai-edge/mediapipe-samples)
- **Popularity:** 2,906 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “MediaPipe Solutions streamlines on-device ML development and deployment with flexible low-code / no-code tools that provide the modular building blocks for creating custom high-performance solutions for cross-platform deployment.” [source](https://github.com/google-ai-edge/mediapipe-samples)
- **Discussions that name it:** [1](https://github.com/google-ai-edge/mediapipe-samples/issues/201)

### MemryX Model Explorer and developer hub

**library** · by MemryX · n/a (per model) params · memory need unknown · runs on npu · licence: Software repositories vary (MIT, MPL-2.0); each model follows its upstream licence · released 2024-11 · active

- **What it does:** A reference catalogue of public models compiled for the MX3 accelerator, with compiled files and runtime examples; source models are kept unchanged.
- **Good at:** Keeps original model graphs intact, which simplifies tracing back to the upstream model.
- **Weak at:** Coverage is a selected list rather than a full zoo, and the catalogue is oriented to the vendor's own hardware.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://developer.memryx.com)

### Qualcomm AI Hub Models

**library** · by Qualcomm · varies (about 270 models) params · memory need unknown · runs on phone, npu, cpu · licence: BSD-3-Clause for the repo; individual model licences vary · released 2024 · active

- **What it does:** Pre-optimized vision, audio, generative and multimodal models exported to Qualcomm AI Engine Direct, LiteRT and ONNX for Snapdragon phones, PCs and IoT boards.
- **Good at:** Ready-to-run on-device builds with per-device packaging; broad vision and audio coverage.
- **Weak at:** Tuned for Snapdragon; export and profiling lean on Qualcomm's cloud Workbench; per-model licences must be checked.
- **Research note (no link, unverified):** Listed device support covers Galaxy S21-S25, Xiaomi 12-17, Snapdragon X Elite and RB3/RB5 boards. Radxa documents using it for its Qualcomm boards.
- **Links:** [Hugging Face](https://huggingface.co/qualcomm) · [Repo](https://github.com/quic/ai-hub-models) · [Home](https://aihub.qualcomm.com/compute/models)
- **Popularity:** 1,280 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=39539393) · [2](https://github.com/qualcomm/ai-hub-models/issues/164) · [3](https://github.com/qualcomm/ai-hub-models/issues/62)

### ST Edge AI Model Explorer (successor to STM32 AI Model Zoo)

**library** · by STMicroelectronics · n/a (per model) params · needs about 0.1 GB of memory (estimate) · runs on mcu, npu, cpu · licence: mixed (per model; service code under the stm32ai-modelzoo-services licence) · released 2026 · active

- **What it does:** A browsable catalogue of models with conversion and deployment options for ST microcontrollers and neural accelerators.
- **Good at:** Covers microcontroller-class models with a documented deployment path.
- **Weak at:** Licence terms differ per model and per service; check each entry before shipping.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/STMicroelectronics/stm32ai-modelzoo-services) · [Home](https://edgeai.st.com/model-explorer/models)
- **Popularity:** 174 GitHub stars

### Synaptics Astra SR100 person detection and pose models

**neural-model** · by Synaptics · unknown params · memory need unknown · runs on mcu, npu · licence: Apache-2.0 · released 2025-09 · active

- **What it does:** Person detection and pose estimation models published on Hugging Face for a Synaptics edge processor.
- **Good at:** Ready-made person models for a low-power edge board.
- **Weak at:** Limited documentation of the model architecture and size on the public page.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/Synaptics)

### ONNX Model Zoo

**library** · by ONNX community · varies params · memory need unknown · runs on cpu, browser · licence: Apache-2.0 · released 2018 · superseded

- **What it does:** Historical set of ONNX-format vision, language and speech models.
- **Good at:** A reference set of classic ONNX models.
- **Weak at:** Git LFS downloads stopped 1 July 2025; no new models.
- **Research note (no link, unverified):** Preserved for history only; weights now live under huggingface.co/onnxmodelzoo.
- **Links:** [Repo](https://github.com/onnx/models)
- **Popularity:** 9,869 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=39493707) · [2](https://github.com/onnx/models/issues/91) · [3](https://news.ycombinator.com/item?id=16172464)

### Open Model Zoo (OpenVINO)

**library** · by Intel · varies params · memory need unknown · runs on cpu, nvidia, npu · licence: Apache-2.0 · released 2018 · stale

- **What it does:** Collection of Intel and public pre-trained models with a downloader, demos and accuracy checker for the OpenVINO toolkit.
- **Good at:** Classic detection, face, pose and OCR IR models for Intel CPUs and iGPUs.
- **Weak at:** Repo declares itself in maintenance mode; docs reference OpenVINO 2023.
- **Research note (no link, unverified):** The README itself redirects to openvino_notebooks; treat as legacy.
- **Links:** [Repo](https://github.com/openvinotoolkit/open_model_zoo)
- **Popularity:** 4,446 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46778168)

## Where to watch

- huggingface.co/qualcomm
- github.com/espressif/esp-dl
- github.com/google-ai-edge
- huggingface.co/OpenVINO
- <https://developer.memryx.com>
- <https://www.hailo.ai/developer-zone/>
- <https://edgeai.st.com/model-explorer/models>
- <https://huggingface.co/Synaptics>
