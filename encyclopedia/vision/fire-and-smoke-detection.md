# Fire and smoke detection

*Family: [Vision](README.md) · 8 entries · maturity: moving-fast · researched 2026-12-02*

Detects flames and smoke in camera images or video so a person can be alerted early.

**Uses:** wildfire watchtower and PTZ camera early warning; CCTV and warehouse fire alerts; forestry and drone patrols; home camera add-ons; industrial safety monitoring

## State of play

The practical open approach is a small object detector (YOLOv8, YOLO11 or newer, often exported to ONNX) trained on fire and smoke images, and almost every Hub model is a hobbyist or student fine-tune of Ultralytics YOLO, which makes it AGPL. The serious open effort is Pyronear, a French non-profit, with a full chain: dataset (pyro-dataset), training pipeline, edge engine, camera API and alert API, plus temporal models that require smoke to persist across consecutive frames. The D-Fire dataset (21,000+ images) is the common benchmark data but its trained weights are not distributed. Newer experiments use small vision-language models (Qwen3.5-2B, LFM2.5-VL) as natural-language fire alerts. Classic colour and motion rules (HSV or YCbCr flame colour plus flicker) still exist but give many false alarms, and thin early smoke far away is the hard case.

## What's still missing

No small open detector with commercial-friendly weights (everything is Ultralytics AGPL or research data), no widely agreed benchmark for early distant smoke, and almost no open smoke-versus-cloud-versus-steam hard-negative sets.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [D-Fire dataset and baseline detectors](#d-fire-dataset-and-baseline-detectors) | neural-model | 0.5 GB | ≤16 GB | nvidia, cpu | dataset terms in repo (not auto-detected); trained weights not distributed | maintained |
| [Fire-Detection-Siglip2 and vit-fire-detection](#fire-detection-siglip2-and-vit-fire-detection) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [Intel fire-and-smoke-detection (Qwen3.5-2B VLM)](#intel-fire-and-smoke-detection-qwen35-2b-vlm) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, npu | MIT (base model Apache-2.0) | active |
| [Pyronear (pyro-engine, pyro-train, models and dataset)](#pyronear-pyro-engine-pyro-train-models-and-dataset) | library | 0.5 GB | ≤16 GB | cpu, nvidia, phone | Apache-2.0 (code and temporal model); YOLO weights AGPL-3.0 | active |
| [Small wildfire VLMs (Qwen2-Wildfire-2B, lfm2.5-vl-450m-wildfire)](#small-wildfire-vlms-qwen2-wildfire-2b-lfm25-vl-450m-wildfire) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [YOLO fire and smoke fine-tunes (rabahdev, fireviewer and others)](#yolo-fire-and-smoke-fine-tunes-rabahdev-fireviewer-and-others) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, apple, phone | AGPL-3.0 (Ultralytics derived) | active |
| [Colour and motion rule-based flame and smoke detection](#colour-and-motion-rule-based-flame-and-smoke-detection) | classical-method | 10 MB | ≤16 GB | cpu, mcu, phone | n/a (published methods; OpenCV Apache-2.0) | superseded |
| [FireNET and YOLOv5 fire detection repos](#firenet-and-yolov5-fire-detection-repos) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia | MIT code (YOLOv5 weights AGPL) | stale |

## Entries

### D-Fire dataset and baseline detectors

**neural-model** · by Gaia Solutions on Demand · YOLO-family baselines params · needs about 0.5 GB of memory (estimate) · runs on nvidia, cpu · licence: dataset terms in repo (not auto-detected); trained weights not distributed · released 2022 · maintained

- **What it does:** Over 21,000 images with YOLO-format boxes for fire (14.7k) and smoke (11.9k), plus a companion repository with training code.
- **Good at:** Large labelled set with images that contain neither fire nor smoke as negatives.
- **Weak at:** Download links break; authors say they cannot publish trained weights for copyright reasons.
- **What people say:** Users keep asking for pre-trained smoke weights; the authors point to the companion repo and say weights cannot be shared.
- **Links:** [Repo](https://github.com/gaiasd/DFireDataset)
- **Discussion:** [1](https://github.com/gaia-solutions-on-demand/DFireDataset/issues/5)
- **Popularity:** 491 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “D-Fire is an image dataset of fire and smoke occurrences designed for machine learning and object detection algorithms.” [source](https://github.com/gaiasd/DFireDataset)

### Fire-Detection-Siglip2 and vit-fire-detection

**neural-model** · by prithivMLmods; Edoardo Bianchi · 93M (SigLIP2 base); ViT-base params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2022 · maintained

- **What it does:** Image classifiers that label an image as fire, smoke or normal (SigLIP2) or fire versus not (ViT).
- **Good at:** Cheap whole-image alert without box labels.
- **Weak at:** No localisation, so small distant smoke is easily missed; evaluation on a benchmark of similar images may overstate real-world accuracy.
- **Research note (no link, unverified):** Low download counts; used as a simple baseline.
- **Links:** [Hugging Face](https://huggingface.co/prithivMLmods/Fire-Detection-Siglip2)
- **Family** (as declared on Hugging Face): fine-tuned from [SigLIP 2 (as a pet-breed backbone or zero-shot classifier)](../long-tail-domains/pet-breed-and-animal-pose.md#siglip-2-as-a-pet-breed-backbone-or-zero-shot-classifier)
- **Popularity:** 4 Hugging Face likes · 179 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The Fire-Detection-Siglip2 model is designed to classify images into three categories: fire, smoke, or normal conditions.” [source](https://huggingface.co/prithivMLmods/Fire-Detection-Siglip2)

### Intel fire-and-smoke-detection (Qwen3.5-2B VLM)

**neural-model** · by Intel · 2B (INT4) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, npu · licence: MIT (base model Apache-2.0) · released 2026-08 · active

- **What it does:** A Qwen3.5-2B vision-language model in OpenVINO INT4 prepared for fire and smoke alerting from prompts, intended for DL Streamer pipelines.
- **Good at:** Describes what it sees and can be steered by prompt; runs on CPU or Intel GPU.
- **Weak at:** Slow compared with a YOLO detector; no documented accuracy.
- **Research note (no link, unverified):** Too new for community feedback.
- **Links:** [Hugging Face](https://huggingface.co/Intel/fire-and-smoke-detection)
- **Popularity:** 2 Hugging Face likes · 125 recent downloads · licence on record: mit
- **When not to use it, from the project's page** (picked by a model, not rewritten): “This prompt-based demo is not a substitute for certified fire detection or emergency alerting.” [source](https://huggingface.co/Intel/fire-and-smoke-detection)

### Pyronear (pyro-engine, pyro-train, models and dataset)

**library** · by Pyronear (non-profit) · YOLO11n/s detectors, small temporal model params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: Apache-2.0 (code and temporal model); YOLO weights AGPL-3.0 · released 2020 · active

- **What it does:** End-to-end open wildfire-detection stack: PyroEngine runs the model on edge devices and talks to a camera control API and an alert API; pyro-train trains YOLO models with DVC and exports them to ONNX and NCNN, with a temporal model and grid search over consecutive-frame and confidence settings.
- **Good at:** Purpose-built for early smoke on tower cameras, with persistence logic that cuts false alarms and real field deployments.
- **Weak at:** Aimed at the organisation's own camera deployment; AGPL on the YOLO weights; documentation assumes DIY hardware knowledge.
- **What people say:** Very active repositories (daily pushes in late 2026); open issues show real field problems such as autofocus and camera-API warnings rather than model complaints.
- **Links:** [Hugging Face](https://huggingface.co/pyronear/yolo11s_rapid-raccoon_v8.1.0) · [Repo](https://github.com/pyronear/pyro-engine) · [Home](https://github.com/pyronear/pyro-train)
- **Discussion:** [1](https://github.com/pyronear/pyro-engine/issues/495)
- **Popularity:** 21 GitHub stars · 1 Hugging Face likes · licence on record: agpl-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44520026) · [2](https://news.ycombinator.com/item?id=50477285)

### Small wildfire VLMs (Qwen2-Wildfire-2B, lfm2.5-vl-450m-wildfire)

**neural-model** · by community (hiko1999, badluma) · 2.2B; 0.45B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024 · active

- **What it does:** Vision-language models fine-tuned to describe or flag wildfire scenes; the 450M model is small enough for edge boxes and GGUF builds of the 2B model exist.
- **Good at:** Natural-language output on a tiny model.
- **Weak at:** No benchmark, tiny user base and unclear training data.
- **Research note (no link, unverified):** Experimental, used by hobbyists on local runtimes.
- **Links:** [Hugging Face](https://huggingface.co/badluma/lfm2.5-vl-450m-wildfire)
- **Family** (as declared on Hugging Face): quantized from [LiquidAI/LFM2-VL-450M](https://huggingface.co/LiquidAI/LFM2-VL-450M)
- **Popularity:** 71 recent downloads · licence on record: apache-2.0

### YOLO fire and smoke fine-tunes (rabahdev, fireviewer and others)

**neural-model** · by community · 3M (nano) to 25M (medium/large) params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: AGPL-3.0 (Ultralytics derived) · released 2026 · active

- **What it does:** Dozens of YOLOv8, YOLO11 and YOLO26 detectors for flame and smoke published on the Hub; the most downloaded (fire-smoke-yolov8n) is a nano model.
- **Good at:** Ready-made detectors that run on CPU, Jetson or phones after export.
- **Weak at:** Unknown or small training sets, little validation on distant haze versus cloud or steam; AGPL.
- **Research note (no link, unverified):** People treat them as starting points; practitioners warn that false alarms from sunsets, steam and lights are the main issue.
- **Links:** [Hugging Face](https://huggingface.co/rabahdev/fire-smoke-yolov8n)
- **Popularity:** 10 Hugging Face likes · 11,797 recent downloads · licence on record: agpl-3.0

### Colour and motion rule-based flame and smoke detection

**classical-method** · by classical computer vision (Celik, Chen and others) · needs about 10 MB of memory (estimate) · runs on cpu, mcu, phone · licence: n/a (published methods; OpenCV Apache-2.0) · released 2004 · superseded

- **What it does:** Rules that flag pixels in flame colour ranges (RGB, HSV or YCbCr), check flicker and growth over frames and apply background subtraction.
- **Good at:** Needs no model or training; runs on microcontrollers and cheap cameras.
- **Weak at:** Many false alarms from lights, sunsets and red objects; poor on grey smoke.
- **Research note (no link, unverified):** Common as a first project and for IoT demos; replaced by learned detectors for real alerts.
- **Links:** [Repo](https://github.com/opencv/opencv)
- **Popularity:** 91,819 GitHub stars · licence on record: Apache-2.0

### FireNET and YOLOv5 fire detection repos

**neural-model** · by Moses Olafenwa; spacewalk01 · small CNN; YOLOv5s params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT code (YOLOv5 weights AGPL) · released 2019 · stale

- **What it does:** Early open fire detectors for video and camera streams, widely copied in tutorials.
- **Good at:** Simple starting points.
- **Weak at:** Old frameworks, no smoke class in the original FireNET, unmaintained since 2023-2024.
- **Research note (no link, unverified):** Still ranked in tutorials but largely replaced by YOLO11-class models.
- **Links:** [Repo](https://github.com/OlafenwaMoses/FireNET)
- **Popularity:** 336 GitHub stars · licence on record: MIT

## Where to watch

- pyronear on GitHub and Hugging Face
- gaiasd D-Fire dataset
- Ultralytics releases and Roboflow Universe fire datasets
- r/computervision and r/homeassistant
- Frigate community (custom detectors)
- ALERTCalifornia and AI wildfire camera projects
