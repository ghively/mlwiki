# Hailo Model Zoo and Raspberry Pi AI HAT

*Family: [Ecosystems, hubs & catalogs](README.md) · 3 entries · maturity: moving-fast · researched 2026-12-02*

Pre-trained, pre-compiled vision models and a compiler toolchain for Hailo NPU accelerators sold as Raspberry Pi AI Kit and AI HAT boards.

**Uses:** Raspberry Pi camera detection; Frigate NVR object detection; edge pose and face recognition

## State of play

Hailo's model zoo ships ONNX/TensorFlow models plus compiled HEF binaries, driven by the hailomz CLI. Hailo-8 and 8L support lives on the older v2.x branch while master targets Hailo-10 and Hailo-15. The accelerators are vision-first: Hailo staff say most users pair them with cameras, and a user who bought one for audio and text found the zoo has no NLP models and BERT is out of scope, though YAMNet and Whisper can be coerced through with model-specific patches. The newer AI HAT+ 2 uses the Hailo-10H for generative models. The compile-your-own-model workflow needs calibration data and often model edits.

## What's still missing

No open audio or text models ship in the Hailo zoo.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Hailo Model Zoo (hailo_model_zoo)](#hailo-model-zoo-hailo_model_zoo) | library | ? | ? | npu | MIT | active |
| [Raspberry Pi AI HAT+ and AI HAT+ 2 (Hailo-8L/8/10H boards)](#raspberry-pi-ai-hat-and-ai-hat-2-hailo-8l810h-boards) | tool-app | ? | ? | npu, cpu | Hardware; Hailo runtime is proprietary, rpicam-apps are BSD | active |
| [Raspberry Pi IMX500 AI camera model zoo](#raspberry-pi-imx500-ai-camera-model-zoo) | library | ? | ? | npu | Mixed per model: Apache-2.0, BSD-3-Clause, MIT, AGPL-3.0, Apple sample code | maintained |

## Entries

### Hailo Model Zoo (hailo_model_zoo)

**library** · by Hailo · memory need unknown · runs on npu · licence: MIT · released 2021 · active

- **What it does:** Repository of public and in-house pre-trained models with a CLI that evaluates, quantizes and compiles them into HEF files for Hailo accelerators.
- **Good at:** Ready-made detection, classification, segmentation and pose models for Hailo-8, 8L, 10H and 15; reproducing quantized accuracy in the Hailo emulator.
- **Weak at:** Vision-only in practice; Hailo-8/8L users must stay on the v2.x branch; the repo has no GitHub releases and no stated model count.
- **What people say:** Forum users report the zoo has no audio or NLP examples and that YAMNet fails to compile on the 1D waveform input without Hailo's workaround; another asks where Hailo-8L models are when some are missing. Hailo staff reply that vision is the focus and BERT is not supported.
- **Links:** [Repo](https://github.com/hailo-ai/hailo_model_zoo) · [Home](https://hailo.ai)
- **Discussion:** [1](https://community.hailo.ai/t/raspberry-pi-ai-hat-disappointment/18099) · [2](https://community.hailo.ai/t/model-zoo-for-hailo-8l/6155) · [3](https://community.hailo.ai/t/using-unsupported-ai-models-on-hailo8l-rpi5/12178)
- **Popularity:** 728 GitHub stars · licence on record: MIT
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The master branch is intended for Hailo-10 and Hailo-15 devices only.” [source](https://github.com/hailo-ai/hailo_model_zoo)
- **Discussions that name it:** [1](https://github.com/hailo-ai/hailo_model_zoo/pull/41)

### Raspberry Pi AI HAT+ and AI HAT+ 2 (Hailo-8L/8/10H boards)

**tool-app** · by Raspberry Pi / Hailo · memory need unknown · runs on npu, cpu · licence: Hardware; Hailo runtime is proprietary, rpicam-apps are BSD · released 2024 · active

- **What it does:** M.2 accelerator boards for the Raspberry Pi 5; the original AI Kit is out of production, and the HAT+ 2 uses a Hailo-10H aimed at small generative models.
- **Good at:** Cheap camera-pipeline detection and pose at low power.
- **Weak at:** Mostly useful for models Hailo has already compiled; arbitrary models need conversion work.
- **What people say:** Frigate users are discussing the Hailo-10H HAT+ 2 and Raspberry Pi 5 performance on GitHub, and Hailo's own forum has a long thread of disappointed non-vision users.
- **Links:** [Home](https://www.raspberrypi.com/news/raspberry-pi-ai-kit/)
- **Discussion:** [1](https://github.com/blakeblackshear/frigate/discussions/21667) · [2](https://github.com/blakeblackshear/frigate/discussions/21137)

### Raspberry Pi IMX500 AI camera model zoo

**library** · by Raspberry Pi / Sony · memory need unknown · runs on npu · licence: Mixed per model: Apache-2.0, BSD-3-Clause, MIT, AGPL-3.0, Apple sample code · released 2024 · maintained

- **What it does:** 25 pre-compiled .rpk models (classification, YOLO11n/YOLOv8n and other detectors, DeepLabv3Plus segmentation, HigherHRNet pose) that run on the Sony IMX500 sensor itself, installed with apt.
- **Good at:** Inference inside the camera with zero host load; apt-installable with picamera2 demo scripts.
- **Weak at:** Small fixed model list; AGPL-3.0 entries matter for products.
- **What people say:** Raspberry Pi points Hailo users to this separate repo as its own model zoo for the camera.
- **Links:** [Repo](https://github.com/raspberrypi/imx500-models)
- **Discussion:** [1](https://community.hailo.ai/t/model-zoo-for-hailo-8l/6155)
- **Popularity:** 155 GitHub stars
- **Discussions that name it:** [1](https://github.com/raspberrypi/imx500-models/pull/6) · [2](https://github.com/raspberrypi/imx500-models/pull/4)

## Where to watch

- hailo-ai GitHub
- community.hailo.ai
- r/raspberry_pi
- Frigate discussions
