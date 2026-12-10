# Thermal and infrared image analysis

*Family: [Vision](README.md) · 7 entries · maturity: early · researched 2026-12-02*

Detects people and objects, fuses with visible images, finds small heat targets and handles thermal-specific imagery from infrared cameras.

**Uses:** Person and animal detection at night; Fever screening camera aim; Infrared small-target detection; Fusing thermal with visible images; Search and rescue drone footage

## State of play

Thermal vision has few polished open models. Practitioners mostly fine-tune standard detectors (YOLO families, RT-DETR) on public thermal datasets, and the Hub is full of such small fine-tunes of uneven quality. Research code covers infrared-visible fusion (CDDFuse), infrared small-target detection (BasicIRSTD) and synthetic thermal generation (ThermalGen). A few older deployable models exist, such as Thermal Face for TFLite and Coral. Licences deserve care because many detector fine-tunes inherit AGPL-3.0 from Ultralytics. Open problems are small datasets, sensor differences, and calibration to real temperature values.

## What's still missing

No maintained open general-purpose thermal foundation model or well-documented multi-class thermal detector with a clear permissive licence.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ThermalGen](#thermalgen) | neural-model | 4 GB | ≤16 GB | nvidia | MIT | active |
| [Ultralytics YOLO (thermal fine-tuning)](#ultralytics-yolo-thermal-fine-tuning) | library | 0.5 GB | ≤16 GB | cpu, nvidia, apple, phone | AGPL-3.0 or paid Enterprise licence | active |
| [BasicIRSTD](#basicirstd) | library | 2 GB | ≤16 GB | nvidia | not shown on the repo page read | stale |
| [CDDFuse](#cddfuse) | neural-model | 2 GB | ≤16 GB | nvidia | not shown on the repo page read | stale |
| [Thermal Face](#thermal-face) | neural-model | 0.1 GB | ≤16 GB | cpu, npu, mcu | MIT | stale |
| [Thermal object detection fine-tune (FODUU)](#thermal-object-detection-fine-tune-foduu) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | not stated on the card read | stale |
| [YOLOv8 human detection (thermal)](#yolov8-human-detection-thermal) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, phone | AGPL-3.0 | stale |

## Entries

### ThermalGen

**neural-model** · by ARPL (NYU) · B, L and XL variants params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2025-09 · active

- **What it does:** Image-to-image generator that turns visible images into thermal-style images, useful for synthesising thermal training data.
- **Good at:** Making synthetic thermal data from visible images.
- **Weak at:** Synthetic; not a replacement for real thermal calibration.
- **What people say:** A user found ThermalGen inference output worse than expected and suspected the dataset_idx domain embedding was the cause.
- **Links:** [Hugging Face](https://huggingface.co/xjh19972/ThermalGen-B-2) · [Repo](https://github.com/arplaboratory/ThermalGen) · [Paper](https://www.arxiv.org/abs/2509.24878)
- **Discussion:** [1](https://github.com/arplaboratory/ThermalGen/issues/3)
- **Popularity:** 75 GitHub stars · 2 Hugging Face likes · 277 recent downloads · licence on record: mit

### Ultralytics YOLO (thermal fine-tuning)

**library** · by Ultralytics · YOLO26 nano 2.4M up to xlarge 55.7M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: AGPL-3.0 or paid Enterprise licence · released 2023 · active

- **What it does:** The common route to a thermal detector: fine-tune a YOLO model on your own thermal dataset using the CLI or Python API.
- **Good at:** Small models that run in real time on edge devices.
- **Weak at:** No thermal-specific models or datasets on the page read; copyleft licence.
- **What people say:** Practitioners find it relatively easy to fine-tune YOLO models, and one says the models are small enough to train from scratch on consumer hardware in a reasonable time. One commenter asks whether the AGPL licence of the Ultralytics code would extend to code that links with it.
- **Links:** [Repo](https://github.com/ultralytics/ultralytics)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44167253) · [2](https://news.ycombinator.com/item?id=44462022)
- **Popularity:** 63,976 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46752451)

### BasicIRSTD

**library** · by Xinyi Ying et al. · toolbox: ACM, ALCNet, ISNet, RDIAN, DNA-Net, ISTDU-Net, UIU-Net params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: not shown on the repo page read · released 2022 · stale

- **What it does:** PyTorch toolbox and benchmark for infrared small target detection, covering several published networks.
- **Good at:** Comparing methods on infrared small-target data.
- **Weak at:** No updates dated after May 2024; ISNet needs DCNv2 compiled; pretrained models on Baidu Drive.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/XinyiYing/BasicIRSTD)
- **Popularity:** 329 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “BasicIRSTD is a PyTorch-based open-source and easy-to-use toolbox for infrared small target detction (IRSTD).” [source](https://github.com/XinyiYing/BasicIRSTD)

### CDDFuse

**neural-model** · by Zixiang Zhao et al. · unknown params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: not shown on the repo page read · released 2023 · stale

- **What it does:** CVPR 2023 network that fuses infrared and visible images (and medical modalities) by separating shared and modality-specific features.
- **Good at:** Producing a single image that keeps thermal targets and visible detail.
- **Weak at:** Python 3.8.10 pin; training data downloaded separately; 45 open issues.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/Zhaozixiang1228/MMIF-CDDFuse)
- **Popularity:** 649 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “To tackle the challenge in modeling cross-modality features and decomposing desirable modality-specific and modality-shared features, we propose a novel Correlation-Driven feature Decomposition Fusion (CDDFuse) network.” [source](https://github.com/Zhaozixiang1228/MMIF-CDDFuse)

### Thermal Face

**neural-model** · by Max Braun · TFLite model (size not stated) params · needs about 0.1 GB of memory (estimate) · runs on cpu, npu, mcu · licence: MIT · released 2020 · stale

- **What it does:** Face detector for thermal images, built for a contactless fever thermometer; runs on Raspberry Pi with a Coral USB Accelerator or via plain TFLite.
- **Good at:** Fast face detection in thermal frames on tiny hardware.
- **Weak at:** Thermal training data was small and less diverse than the visible-light data it was mixed with.
- **Research note (no link, unverified):** About 71 stars.
- **Links:** [Repo](https://github.com/maxbbraun/thermal-face)
- **Popularity:** 71 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Thermal Face is a machine learning model for fast face detection in thermal images.” [source](https://github.com/maxbbraun/thermal-face)

### Thermal object detection fine-tune (FODUU)

**neural-model** · by FODUU AI · YOLOv8s params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: not stated on the card read · released 2023-08 · stale

- **What it does:** YOLOv8s model card for detecting objects in thermal images.
- **Good at:** A starting point to try on thermal images.
- **Weak at:** The card text is largely templated and unclear about classes and data.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/foduucom/thermal-image-object-detection)
- **Popularity:** 26 Hugging Face likes · 259 recent downloads
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Complex Object Arrangements: The model's accuracy may decrease when detecting objects within cluttered or complex scenes.” [source](https://huggingface.co/foduucom/thermal-image-object-detection)

### YOLOv8 human detection (thermal)

**neural-model** · by pitangent-ds (community) · YOLOv8n base params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: AGPL-3.0 · released 2024-05 · stale

- **What it does:** YOLOv8n fine-tuned on a Roboflow thermal person dataset that works on pseudo-colour and grayscale thermal images.
- **Good at:** Quick person detection baseline in thermal frames.
- **Weak at:** Humans only; AGPL licence restricts closed-source use; tiny training set.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/pitangent-ds/YOLOv8-human-detection-thermal)
- **Popularity:** 9 Hugging Face likes · 314 recent downloads · licence on record: agpl-3.0

## Where to watch

- huggingface.co tag 'thermal'
- r/computervision thermal threads
- FLIR ADAS and LLVIP dataset pages
- github.com/ultralytics
