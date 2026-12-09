# Frigate+ and Roboflow Universe

*Family: [Ecosystems, hubs & catalogs](README.md) · 13 entries · maturity: moving-fast · researched 2026-12-02*

A paid fine-tuning service that trains a detector on your own camera frames for Frigate, and a community hub of datasets and trained detectors that you can pull into your own pipelines.

**Uses:** Package, delivery-logo, animal and bin detection in home security cameras; Fine-tuning a small detector to cut false alerts at night and in rain; Finding a labelled dataset or starting checkpoint for an odd object class; Running permissively licensed real-time detectors on edge boards

## State of play

Frigate+ is a $50 per year subscription with 12 trainings per year, adding $5 per extra training; its yolov9 models are recommended, yolonas is for hardware that cannot run yolov9, and mobiledet is legacy and planned for removal in 2027. Models are drop-in replacements trained from images users submit, and trained models stay downloadable after cancelling. In late 2026 a community project published free open-data YOLOv9 models for Coral and for ONNX and OpenVINO, and the Frigate maintainer welcomed it. Roboflow Universe claims over a million datasets and about 50,000 trained models, and weights can be downloaded through the Python SDK even on the free plan, but licences follow the model: RF-DETR Nano to Large are Apache-2.0, while Atto, Femto, Pico, XL and 2XL are under Roboflow's Platform Model License, and AGPL YOLO weights need an enterprise add-on for commercial self-hosting. Open problems are the cost of a closed training service, licence traps, and detectors not supported by every Frigate accelerator.

## What's still missing

No fully open, community-trained detector with Frigate+-scale surveillance data and licence-plate and face labels. Roboflow Universe lacks a clear, uniform dataset licence page, so provenance of hosted models needs checking per project.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Frigate (NVR, open source core)](#frigate-nvr-open-source-core) | tool-app | 2 GB | ≤16 GB | cpu, nvidia, amd, npu | MIT (code); Frigate name and logo are trademarks | active |
| [Frigate default detectors (SSD MobileDet on Coral, CPU TFLite)](#frigate-default-detectors-ssd-mobiledet-on-coral-cpu-tflite) | neural-model | 50 MB | ≤16 GB | npu, cpu | Apache-2.0 | maintained |
| [Frigate+ (service)](#frigate-service) | tool-app | ? | ? | cpu, nvidia, amd, npu | proprietary subscription ($50 per year, 12 trainings, $5 per extra); models usable on cameras you own or operate, commercial licence needed to serve customers or bundle with hardware | active |
| [Frigate+ yolonas](#frigate-yolonas) | neural-model | ? | ? | nvidia, amd, cpu | delivered by Frigate+ subscription | maintained |
| [Frigate+ yolov9 (t, s, m, c and Edge TPU)](#frigate-yolov9-t-s-m-c-and-edge-tpu) | neural-model | ? | ? | cpu, nvidia, amd, npu | delivered by Frigate+ subscription; see FAQ for use terms | active |
| [Open-data YOLOv9 for Frigate (frigate-detector-edgetpu-yolo9)](#open-data-yolov9-for-frigate-frigate-detector-edgetpu-yolo9) | neural-model | ? | ? | npu, cpu, nvidia, amd | MIT for the repo; trained from the GPL-licensed YOLOv9 codebase on open-licensed public surveillance datasets | active |
| [RF-DETR (Nano, Small, Medium, Large; segmentation sizes)](#rf-detr-nano-small-medium-large-segmentation-sizes) | neural-model | 0.3 GB | ≤16 GB | nvidia, cpu, npu, apple | Apache-2.0 | active |
| [RF-DETR Atto, Femto, Pico, XL and 2XL (rfdetr\[plus\])](#rf-detr-atto-femto-pico-xl-and-2xl-rfdetrplus) | neural-model | 50 MB | ≤16 GB | nvidia, cpu, npu | Roboflow Platform Model License 1.0: commercial use included on Roboflow, commercial self-hosting needs the Enterprise add-on | active |
| [Roboflow Inference](#roboflow-inference) | tool-app | ? | ? | cpu, nvidia, phone, npu | core Apache-2.0; enterprise folder source-available under a separate licence; models follow their own licences | active |
| [Roboflow Trackers](#roboflow-trackers) | library | ? | ? | cpu | Apache-2.0 | active |
| [Roboflow Universe](#roboflow-universe) | tool-app | ? | ? | browser, cpu, nvidia | service terms; datasets carry their own per-project licences; model weights follow each model's licence | active |
| [Supervision](#supervision) | library | ? | ? | cpu | MIT | active |
| [Frigate+ mobiledet](#frigate-mobiledet) | neural-model | 50 MB | ≤16 GB | npu, cpu | delivered by Frigate+ subscription; architecture Apache-2.0 | superseded |

## Entries

### Frigate (NVR, open source core)

**tool-app** · by Frigate / Blake Blackshear · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, npu · licence: MIT (code); Frigate name and logo are trademarks · released 2019 · active

- **What it does:** Self-hosted network video recorder that runs object detection locally on camera streams, with a pluggable detector backend (CPU, Coral, GPU and other accelerators per its detector docs).
- **Good at:** Local real-time person/car/animal alerts without cloud.
- **Weak at:** A GPU or accelerator is recommended by the README; CPU detection is slow at scale.
- **What people say:** A user reported Frigate with a Coral TPU repeatedly freezing an entire Docker host, roughly every 48 hours, and tried moving the container to a second host that also had a Coral.
- **Links:** [Repo](https://github.com/blakeblackshear/frigate)
- **Discussion:** [1](https://github.com/blakeblackshear/frigate/issues/8470)
- **Popularity:** 38,170 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/blakeblackshear/frigate/issues/2030) · [2](https://github.com/blakeblackshear/frigate/pull/6458)

### Frigate default detectors (SSD MobileDet on Coral, CPU TFLite)

**neural-model** · by Frigate / Google · MobileDet small SSD params · needs about 50 MB of memory (estimate) · runs on npu, cpu · licence: Apache-2.0 · released 2020 · maintained

- **What it does:** COCO-trained default for Coral and the CPU detector. Frigate docs call the CPU detector not recommended and suggest OpenVINO in CPU mode instead.
- **Good at:** Runs on almost anything including a Coral stick.
- **Weak at:** Trained on COCO daytime images, so it is weaker in night, rain and IR footage than surveillance-trained models.
- **What people say:** In the late-2026 Coral discussion, the free model's author argues COCO-only training is the reason for the gap and Frigate's maintainer agreed that models trained on different sets are hard to compare.
- **Links:** [Repo](https://github.com/google-coral/test_data)
- **Discussion:** [1](https://github.com/blakeblackshear/frigate/discussions/25135)
- **Popularity:** 57 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/google-coral/test_data/issues/4)

### Frigate+ (service)

**tool-app** · by Frigate · memory need unknown · runs on cpu, nvidia, amd, npu · licence: proprietary subscription ($50 per year, 12 trainings, $5 per extra); models usable on cameras you own or operate, commercial licence needed to serve customers or bundle with hardware · released 2023-09 · active

- **What it does:** You verify images from your own cameras, request a fine-tuned detector from a shared base model (new base models roughly twice a year), and download it as plus:// model; supports faces, plates, packages, delivery logos, animals and bins with fixed labels.
- **Good at:** Much fewer false positives for Frigate users; base models trained on real surveillance images, not COCO.
- **Weak at:** Fixed label set, no custom classes yet; model requests can take up to 36 hours; needs a subscription to train new models; only verified images count.
- **What people say:** Subscribers say they get more than their share of value and a new base model gave an immediate improvement in night-time vehicle detection. A 2026 asker wants to know whether Frigate+ is the only Frigate-provided path to models that keep improving.
- **Links:** [Repo](https://github.com/blakeblackshear/frigate) · [Home](https://frigate.video/plus/)
- **Discussion:** [1](https://github.com/blakeblackshear/frigate/discussions/21659) · [2](https://github.com/blakeblackshear/frigate/discussions/23982) · [3](https://docs.frigate.video/plus/faq/)
- **Popularity:** 38,170 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “A complete and local NVR designed for Home Assistant with AI object detection.” [source](https://github.com/blakeblackshear/frigate)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49960798)

### Frigate+ yolonas

**neural-model** · by Frigate / Deci · S, M, L params · memory need unknown · runs on nvidia, amd, cpu · licence: delivered by Frigate+ subscription · released 2023 · maintained

- **What it does:** Frigate+ option for Intel and NVIDIA/AMD GPUs where yolov9 will not run.
- **Good at:** Hardware where yolov9 is unsupported.
- **Weak at:** Frigate docs say YOLO-NAS models are known to run poorly on integrated GPUs under ROCm.
- **Research note (no link, unverified):** Frigate docs describe yolov9 as more accurate at similar speeds, so yolonas is a fallback.
- **Links:** [Repo](https://github.com/Deci-AI/super-gradients) · [Home](https://docs.frigate.video/plus/)
- **Popularity:** 5,078 GitHub stars · licence on record: Apache-2.0

### Frigate+ yolov9 (t, s, m, c and Edge TPU)

**neural-model** · by Frigate · tiny, small, medium, compact variants params · memory need unknown · runs on cpu, nvidia, amd, npu · licence: delivered by Frigate+ subscription; see FAQ for use terms · released 2025 · active

- **What it does:** Recommended Frigate+ architecture, with small at 320x320 as a starting point; pairs with OpenVINO, ONNX, ROCm, Hailo, Rockchip RKNN and Coral Edge TPU detectors.
- **Good at:** Broad hardware coverage and the best default for most users.
- **Weak at:** Larger sizes on iGPUs can misbehave: one user's yolov9m returned no detections on an Intel Arc with OpenVINO until an OpenVINO bug fix in Frigate 0.19 development builds.
- **What people say:** The Intel Arc report was resolved after the fixed OpenVINO packages arrived; the user confirmed it worked on 0.19.
- **Links:** [Home](https://docs.frigate.video/plus/)
- **Discussion:** [1](https://github.com/blakeblackshear/frigate/discussions/25096)

### Open-data YOLOv9 for Frigate (frigate-detector-edgetpu-yolo9)

**neural-model** · by community (dbro) · t, s, m, c at 320 and 640; slim s for Coral params · memory need unknown · runs on npu, cpu, nvidia, amd · licence: MIT for the repo; trained from the GPL-licensed YOLOv9 codebase on open-licensed public surveillance datasets · released 2025-11 · active

- **What it does:** Free YOLOv9 models for Frigate: a Coral Edge TPU model with a custom detector plugin and ONNX models for OpenVINO, ONNX and ROCm detectors, with PyTorch checkpoints and an in-browser tester; 18 classes.
- **Good at:** A free middle ground between COCO defaults and paid Frigate+ models, especially for Coral and iGPU users.
- **Weak at:** Fewer classes than Frigate+ and no licence-plate support; the Coral plugin is not in official Frigate yet; recommended threshold is lower than the Frigate default.
- **What people say:** One user swapped yolo11s for the v2.2 small model on an old iGPU and said it felt like an upgrade for cats. The Frigate maintainer said models trained on different data are hard to compare and that he would look at incorporating the optimisations into Frigate+.
- **Links:** [Repo](https://github.com/dbro/frigate-detector-edgetpu-yolo9)
- **Discussion:** [1](https://github.com/blakeblackshear/frigate/discussions/25135) · [2](https://github.com/blakeblackshear/frigate/discussions/24865)
- **Popularity:** 167 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/dbro/frigate-detector-edgetpu-yolo9/issues/15) · [2](https://github.com/dbro/frigate-detector-edgetpu-yolo9/issues/17) · [3](https://github.com/dbro/frigate-detector-edgetpu-yolo9/issues/1) · [4](https://github.com/dbro/frigate-detector-edgetpu-yolo9/issues/4) · [5](https://github.com/dbro/frigate-detector-edgetpu-yolo9/issues/6)

### RF-DETR (Nano, Small, Medium, Large; segmentation sizes)

**neural-model** · by Roboflow · about 30M to 34M (detection), up to 39M (seg) params · needs about 0.3 GB of memory (estimate) · runs on nvidia, cpu, npu, apple · licence: Apache-2.0 · released 2025-03 · active

- **What it does:** Real-time DETR-style detector and segmenter on a DINOv2 backbone, found with architecture search; the pip package rfdetr ships only Apache-licensed weights and supports fine-tuning, keypoints in preview and export.
- **Good at:** Commercially usable real-time detection and fine-tuning on your own dataset.
- **Weak at:** Larger than tiny YOLO models; Frigate does not list DETR-family support yet.
- **What people say:** A user questioned the 1.4.0 licence change; a maintainer clarified that all models except XL and 2XL stay Apache-2.0 and promised to keep Apache models Apache in perpetuity. Third-party posts show people exporting it to ONNX, TensorRT and CoreML and splitting it across a Rockchip NPU.
- **Links:** [Repo](https://github.com/roboflow/rf-detr) · [Paper](https://arxiv.org/abs/2511.09554)
- **Discussion:** [1](https://github.com/roboflow/rf-detr/issues/592)
- **Popularity:** 10,223 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48644088) · [2](https://news.ycombinator.com/item?id=48643825) · [3](https://news.ycombinator.com/item?id=48643402)

### RF-DETR Atto, Femto, Pico, XL and 2XL (rfdetr\[plus\])

**neural-model** · by Roboflow · 7.4M to 8.4M (Atto to Pico), about 126M (XL, 2XL) params · needs about 50 MB of memory (estimate) · runs on nvidia, cpu, npu · licence: Roboflow Platform Model License 1.0: commercial use included on Roboflow, commercial self-hosting needs the Enterprise add-on · released 2026 · active

- **What it does:** The smallest and largest RF-DETR sizes. The tiny three are the ones that would suit very small boards, but they sit under the platform licence.
- **Good at:** Very small DETR models for edge use.
- **Weak at:** Not freely usable for commercial self-hosting.
- **What people say:** Maintainers explain the XL line moved to the new licence because it uses a larger DINOv2 backbone; the pull request adding plain-language licence docs shows the confusion this caused.
- **Links:** [Repo](https://github.com/roboflow/rf-detr) · [Home](https://github.com/roboflow/rf-detr_plus/blob/main/LICENSE)
- **Discussion:** [1](https://github.com/roboflow/rf-detr/issues/592) · [2](https://github.com/roboflow/rf-detr/pull/1623)
- **Popularity:** 10,223 GitHub stars · licence on record: Apache-2.0

### Roboflow Inference

**tool-app** · by Roboflow · memory need unknown · runs on cpu, nvidia, phone, npu · licence: core Apache-2.0; enterprise folder source-available under a separate licence; models follow their own licences · released 2023 · active

- **What it does:** Self-hosted inference server and Python package that runs pretrained detectors, foundation models and Workflows on Jetson, Raspberry Pi, Windows, macOS and Docker; local inference does not use credits.
- **Good at:** One server for many CV models and chained workflows; runs offline with cached models on enterprise setups.
- **Weak at:** Cloud features need an API key; commercial self-hosting of AGPL or platform-licensed models requires an Enterprise add-on.
- **Research note (no link, unverified):** Docs say a commercial licence for self-hosted deployment of AGPL YOLO weights is an Enterprise add-on, otherwise the model's own licence applies.
- **Links:** [Repo](https://github.com/roboflow/inference)
- **Popularity:** 2,506 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=39816327) · [2](https://news.ycombinator.com/item?id=40769574)

### Roboflow Trackers

**library** · by Roboflow · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2025 · active

- **What it does:** Clean re-implementations of leading multi-object tracking algorithms released under permissive licences, designed to plug into any detector.
- **Good at:** Adding tracking to a detector without AGPL code.
- **Weak at:** Smaller than older tracking libraries.
- **Links:** [Repo](https://github.com/roboflow/trackers)
- **Popularity:** 4,026 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50660658) · [2](https://github.com/roboflow/trackers/pull/511) · [3](https://github.com/roboflow/trackers/pull/40) · [4](https://github.com/roboflow/trackers/pull/89) · [5](https://github.com/roboflow/trackers/pull/207)

### Roboflow Universe

**tool-app** · by Roboflow · memory need unknown · runs on browser, cpu, nvidia · licence: service terms; datasets carry their own per-project licences; model weights follow each model's licence · released 2021 · active

- **What it does:** Public hub of more than a million datasets and about 50,000 trained models you can search, fork into your workspace, test in the browser, or run through Roboflow Inference by model ID.
- **Good at:** Finding labelled data for odd object classes; forking a dataset and training a small detector.
- **Weak at:** Quality varies widely; Universe models are normally run via Roboflow cloud or local Inference with an API key; classification weights need separate workspace access.
- **What people say:** No reliable practitioner threads could be read; a 2022 Show HN introduced it as 90k datasets and 7k pretrained models and drew a single comment.
- **Links:** [Repo](https://docs.roboflow.com/datasets/universe/universe/what-is-roboflow-universe) · [Home](https://universe.roboflow.com/)
- **Discussion:** [1](https://docs.roboflow.com/models/model-weights/download-roboflow-model-weights) · [2](https://docs.roboflow.com/models/model-licenses)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40769574) · [2](https://news.ycombinator.com/item?id=39816302) · [3](https://news.ycombinator.com/item?id=39815848) · [4](https://news.ycombinator.com/item?id=38290047) · [5](https://news.ycombinator.com/item?id=38289967)

### Supervision

**library** · by Roboflow · memory need unknown · runs on cpu · licence: MIT · released 2022 · active

- **What it does:** Model-agnostic Python toolkit for drawing, filtering, counting and tracking detections from any detector, with dataset loaders and converters.
- **Good at:** Glue code around detection output; very widely starred.
- **Weak at:** No models of its own.
- **Research note (no link, unverified):** Widely adopted across detection projects; pushed daily in December 2026.
- **Links:** [Repo](https://github.com/roboflow/supervision)
- **Popularity:** 51,787 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/roboflow/supervision/pull/500) · [2](https://github.com/roboflow/supervision/pull/150) · [3](https://github.com/roboflow/supervision/pull/203) · [4](https://github.com/roboflow/supervision/pull/177) · [5](https://github.com/roboflow/supervision/pull/125)

### Frigate+ mobiledet

**neural-model** · by Frigate / Google · about 4 MB class params · needs about 50 MB of memory (estimate) · runs on npu, cpu · licence: delivered by Frigate+ subscription; architecture Apache-2.0 · released 2023 · superseded

- **What it does:** Legacy Coral and CPU detector; base model 2026.3 is the last update and removal is planned for 2027.
- **Good at:** Fast on Coral with tiny memory use.
- **Weak at:** Superseded by yolov9 Edge TPU models, which Frigate+ users on Coral are told to request instead.
- **What people say:** Coral users compare it with newer YOLOv9 builds in the late-2026 Coral model discussions.
- **Links:** [Home](https://docs.frigate.video/plus/)
- **Discussion:** [1](https://github.com/blakeblackshear/frigate/discussions/24865)

## Where to watch

- github.com/blakeblackshear/frigate discussions (Frigate+ base model announcements)
- github.com/dbro/frigate-detector-edgetpu-yolo9 releases
- github.com/roboflow/rf-detr releases and licence issues
- docs.roboflow.com changelog
- r/frigate_nvr
