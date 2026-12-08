# Vendor model zoos and edge-device catalogs

*Family: [Ecosystems, hubs & catalogs](README.md) · 5 entries · maturity: moving-fast · researched 2026-12-02*

Hardware vendors publish pre-converted, device-tuned model collections so small models run on their phones, NPUs and microcontrollers without conversion work.

**Uses:** Deploy a detector on a Snapdragon phone or Windows-on-Arm laptop; Run a quantized classifier on an ESP32-S3; Find a ready ONNX or TFLite model for an edge board

## State of play

Qualcomm AI Hub Models is the largest living vendor catalog, with roughly 270 models across vision, audio, generative and multimodal, mirrored on Hugging Face. Espressif's ESP-DL ships a small zoo for microcontrollers (YOLO-class detectors, MobileNetV2, PP-OCR). Intel's Open Model Zoo and the ONNX Model Zoo are both frozen: Intel points people to openvino_notebooks and the Hugging Face OpenVINO org, and ONNX moved its weights to Hugging Face. The trend is that vendor zoos are becoming Hub organisations rather than separate sites. Model licences vary per model even when the code repo has a single licence.

## What's still missing

NVIDIA NGC and Jetson model catalogs were not verified in this pass (search budget exhausted); Jetson-targeted small models still need a dedicated check.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ESP-DL and its model zoo](#esp-dl-and-its-model-zoo) | library | ? | ? | mcu | MIT | active |
| [MediaPipe Solutions and samples](#mediapipe-solutions-and-samples) | library | ? | ? | phone, browser, cpu | Apache-2.0 | active |
| [Qualcomm AI Hub Models](#qualcomm-ai-hub-models) | library | ? | ? | phone, npu, cpu | BSD-3-Clause for the repo; individual model licences vary | active |
| [ONNX Model Zoo](#onnx-model-zoo) | library | ? | ? | cpu, browser | Apache-2.0 | superseded |
| [Open Model Zoo (OpenVINO)](#open-model-zoo-openvino) | library | ? | ? | cpu, nvidia, npu | Apache-2.0 | stale |

## Entries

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

### Qualcomm AI Hub Models

**library** · by Qualcomm · varies (about 270 models) params · memory need unknown · runs on phone, npu, cpu · licence: BSD-3-Clause for the repo; individual model licences vary · released 2024 · active

- **What it does:** Pre-optimized vision, audio, generative and multimodal models exported to Qualcomm AI Engine Direct, LiteRT and ONNX for Snapdragon phones, PCs and IoT boards.
- **Good at:** Ready-to-run on-device builds with per-device packaging; broad vision and audio coverage.
- **Weak at:** Tuned for Snapdragon; export and profiling lean on Qualcomm's cloud Workbench; per-model licences must be checked.
- **Research note (no link, unverified):** Listed device support covers Galaxy S21-S25, Xiaomi 12-17, Snapdragon X Elite and RB3/RB5 boards. Radxa documents using it for its Qualcomm boards.
- **Links:** [Hugging Face](https://huggingface.co/qualcomm) · [Repo](https://github.com/quic/ai-hub-models) · [Home](https://aihub.qualcomm.com/compute/models)
- **Popularity:** 1,280 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=39539393) · [2](https://github.com/qualcomm/ai-hub-models/issues/164) · [3](https://github.com/qualcomm/ai-hub-models/issues/62)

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
