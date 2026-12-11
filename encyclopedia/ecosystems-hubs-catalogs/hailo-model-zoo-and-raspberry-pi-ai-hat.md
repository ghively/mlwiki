# Hailo Model Zoo and Raspberry Pi AI HAT

*Family: [Ecosystems, hubs & catalogs](README.md) · 8 entries · maturity: moving-fast · researched 2026-12-02*

Hailo's model zoo, generative-AI model set and reference applications for Hailo accelerators, including the Hailo-8, Hailo-8L and Hailo-10H modules used in Raspberry Pi AI HAT boards and in some camera NVR systems.

**Uses:** Raspberry Pi camera detection; Frigate NVR object detection; edge pose and face recognition; Running a compiled Whisper model on a Hailo-10H board for speech-to-text; Serving a Hailo-10H LLM through a local Ollama-style server; Using the Frigate NVR object detector on a Hailo-8 or Hailo-8L module; Running the reference applications in hailo-apps as a starting point for a camera or voice pipeline

## State of play

Hailo's zoo covers vision models for Hailo-8 and Hailo-8L, and its newer generative set targets the Hailo-10H with a list that includes LLMs, vision-language models and speech models. Hailo's model explorer lists the Hailo-10H builds, several of which are also available for the earlier modules. The community GenAI repository provides precompiled models and a Hailo-Ollama server, while hailo-apps holds reference Python applications, including a GenAI folder for LLM, VLM and speech workflows. Frigate can use Hailo-8 and Hailo-8L modules as an object detector, and it selects the right build from the Hailo CLI. The Raspberry Pi AI HAT line uses these modules, so most hobby users reach the stack through the Pi.

## What's still missing

Generative models for the Hailo-10H are compiled by Hailo, so users cannot easily bring their own model, and only some models exist for the Hailo-8 family. Install steps have been reported as fragile in community forum threads (for example, a 2026 report that a GenAI package did not install on a Raspberry Pi with a Hailo-10H), so check the current README before following old guides. Licences for individual compiled models are not always stated in the listing; the GenAI repository is MIT-licensed according to its listing. Tool and model versions move quickly.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Frigate object detector (Hailo backend)](#frigate-object-detector-hailo-backend) | tool-app | ? | ? | npu | unknown (check the Frigate repository) | active |
| [Hailo Model Zoo (hailo_model_zoo)](#hailo-model-zoo-hailo_model_zoo) | library | ? | ? | npu | MIT | active |
| [Hailo Model Zoo GenAI (hailo_model_zoo_genai)](#hailo-model-zoo-genai-hailo_model_zoo_genai) | tool-app | ? | ? | npu | MIT (per the repository listing) | active |
| [hailo-apps reference application suite](#hailo-apps-reference-application-suite) | tool-app | ? | ? | npu | unknown (check the repository) | active |
| [Qwen3-4B-Instruct (Hailo-10H build)](#qwen3-4b-instruct-hailo-10h-build) | neural-model | ? | ? | npu | unknown (check the Hailo model listing) | active |
| [Raspberry Pi AI HAT+ and AI HAT+ 2 (Hailo-8L/8/10H boards)](#raspberry-pi-ai-hat-and-ai-hat-2-hailo-8l810h-boards) | tool-app | ? | ? | npu, cpu | Hardware; Hailo runtime is proprietary, rpicam-apps are BSD | active |
| [Raspberry Pi IMX500 AI camera model zoo](#raspberry-pi-imx500-ai-camera-model-zoo) | library | ? | ? | npu | Mixed per model: Apache-2.0, BSD-3-Clause, MIT, AGPL-3.0, Apple sample code | maintained |
| [Whisper-Medium (Hailo-10H build)](#whisper-medium-hailo-10h-build) | neural-model | ? | ? | npu | unknown (check the Hailo model listing) | active |

## Entries

### Frigate object detector (Hailo backend)

**tool-app** · by community (Frigate project) · memory need unknown · runs on npu · licence: unknown (check the Frigate repository) · released unknown · active

- **What it does:** The Frigate NVR detection stage running on a Hailo-8 or Hailo-8L module, which the integration detects through the Hailo CLI.
- **Good at:** Moves camera object detection off the host CPU, through a documented configuration.
- **Weak at:** Detector choice and supported models follow Frigate's own release notes; configuration is manual.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://docs.frigate.video/configuration/object_detectors/)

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

### Hailo Model Zoo GenAI (hailo_model_zoo_genai)

**tool-app** · by Hailo · memory need unknown · runs on npu · licence: MIT (per the repository listing) · released unknown · active

- **What it does:** Precompiled generative models and example applications for the Hailo-10H, with a Hailo-Ollama server that exposes them through an Ollama-style interface.
- **Good at:** Ready-to-run compiled LLM, vision-language and speech models without compiling them yourself.
- **Weak at:** Limited to models Hailo has compiled; builds for Linux and Windows follow different steps.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/hailo-ai/hailo_model_zoo_genai) · [Home](https://hailo.ai/products/hailo-software/model-explorer/generative-ai/)
- **Popularity:** 120 GitHub stars · licence on record: MIT

### hailo-apps reference application suite

**tool-app** · by Hailo · memory need unknown · runs on npu · licence: unknown (check the repository) · released unknown · active

- **What it does:** Reference Python applications for Hailo devices, including a GenAI folder for LLM, VLM and speech workflows on the Hailo-10H.
- **Good at:** Working examples of camera and voice pipelines to copy and adapt.
- **Weak at:** Installation depends on the Hailo software versions on the device, and not every example works on every module.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/hailo-ai/hailo-apps) · [Home](https://hailo.ai/products/hailo-software/model-explorer/generative-ai/)
- **Popularity:** 544 GitHub stars · licence on record: MIT

### Qwen3-4B-Instruct (Hailo-10H build)

**neural-model** · by Hailo · 4B params · memory need unknown · runs on npu · licence: unknown (check the Hailo model listing) · released unknown · active

- **What it does:** A text-only instruction-tuned chat model compiled for the Hailo-10H and listed in Hailo's model explorer.
- **Good at:** Chat and text generation on a low-power accelerator instead of the host CPU.
- **Weak at:** Text only on this build; context length and speed depend on the compiled configuration.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://hailo.ai/products/hailo-software/model-explorer/generative-ai/)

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

### Whisper-Medium (Hailo-10H build)

**neural-model** · by Hailo · 769M params · memory need unknown · runs on npu · licence: unknown (check the Hailo model listing) · released unknown · active

- **What it does:** Speech-to-text model compiled for the Hailo-10H, with multilingual transcription and translation of speech to English.
- **Good at:** Offloads transcription from the host CPU to the accelerator.
- **Weak at:** Only the Hailo-10H build is compiled; other Whisper sizes and the original weights need separate conversion.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://hailo.ai/products/hailo-software/model-explorer/generative-ai/)

## Where to watch

- hailo-ai GitHub
- community.hailo.ai
- r/raspberry_pi
- Frigate discussions
- <https://github.com/hailo-ai/hailo_model_zoo>
- <https://github.com/hailo-ai/hailo_model_zoo_genai>
- <https://github.com/hailo-ai/hailo-apps>
- <https://hailo.ai/products/hailo-software/model-explorer/generative-ai/>
- <https://community.hailo.ai/tag/hailo10h>
