# Car damage and vehicle diagnostics

*Family: [Long-tail domains](README.md) · 16 entries · maturity: early · researched 2026-12-02*

Finds dents, scratches and broken parts in vehicle photos, and reads or interprets on-board diagnostic data (OBD-II codes, sensor streams, dashboard lights).

**Uses:** Pre-rental or pre-loaner damage check; Triage of a claim photo set; Local assistant that explains trouble codes; Predictive-maintenance experiments on OBD data

## State of play

Visual damage detection is mostly YOLO11 detectors fine-tuned on a few public datasets (CarDD, about 4,000 images with six damage types; a Roboflow set of about 6,900), plus a few Mask R-CNN and RT-DETR models. Dents, cracks and scratches are the weak classes, and datasets come with unclear licences (the CarDD authors require a licence form even though some mirrors say Apache-2.0). A new twist is detecting AI-edited claim photos. Ultralytics YOLO is AGPL-3.0, which matters for products. On diagnostics the picture is thinner: python-OBD and ELM327 adapters read the data, DBC databases like opendbc decode CAN, and a few Raspberry Pi projects wrap a 3B local LLM with tool calls to read PIDs. Predictive maintenance work is almost all classic gradient boosting and anomaly detection, mostly academic or toy-scale.

## What's still missing

No open, well-licensed dataset and model pair for car damage that a business can ship; no open small model for OBD-II or CAN anomaly detection with real-vehicle validation; AI-edited claim photos are only beginning to be addressed.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [car-ai (Pi 5 plus llama3.2:3b)](#car-ai-pi-5-plus-llama323b) | tool-app | 3 GB | ≤16 GB | cpu | unspecified | active |
| [car-damage-photo-integrity](#car-damage-photo-integrity) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 declared; upstream data terms unresolved | active |
| [car-damage-yolo11m-ft](#car-damage-yolo11m-ft) | neural-model | 0.5 GB | ≤16 GB | nvidia, cpu | unspecified; use must respect the CarDD agreement | maintained |
| [Dashboard warning-light detectors](#dashboard-warning-light-detectors) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, phone | unspecified | maintained |
| [Gradient boosting and anomaly detection on OBD data](#gradient-boosting-and-anomaly-detection-on-obd-data) | classical-method | 0.2 GB | ≤16 GB | cpu, mcu | n/a (scikit-learn BSD, LightGBM MIT) | maintained |
| [Naiscorp car-damage-detection](#naiscorp-car-damage-detection) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu | proprietary-weights (check terms) | maintained |
| [opendbc](#opendbc) | library | 50 MB | ≤16 GB | cpu, mcu | MIT | active |
| [python-OBD](#python-obd) | library | 50 MB | ≤16 GB | cpu, mcu | GPL-2.0 | maintained |
| [YOLO11m-Car-Damage-Detector](#yolo11m-car-damage-detector) | neural-model | 0.5 GB | ≤16 GB | nvidia, cpu | MIT repo (Ultralytics AGPL-3.0 applies; CarDD data terms apply) | maintained |
| [yolov11n-car-damage](#yolov11n-car-damage) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, phone | Apache-2.0 on the card (Ultralytics code AGPL-3.0) | maintained |
| [car_damage_detection (ViT classifier)](#car_damage_detection-vit-classifier) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [Engine-sound fault classification](#engine-sound-fault-classification) | classical-method | 0.1 GB | ≤16 GB | cpu, mcu | n/a | stale |
| [Florence-2 car-damage fine-tunes](#florence-2-car-damage-fine-tunes) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | unspecified | stale |
| [Mask R-CNN car-damage-detector](#mask-r-cnn-car-damage-detector) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | MIT | superseded |
| [OBD trouble-code assistant fine-tunes](#obd-trouble-code-assistant-fine-tunes) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 (Epitech) | stale |
| [RT-DETR v2 car damage](#rt-detr-v2-car-damage) | neural-model | 0.5 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | stale |

## Entries

### car-ai (Pi 5 plus llama3.2:3b)

**tool-app** · by iqureshi123 · llama3.2:3b Q4_K_M (~2 GB) params · needs about 3 GB of memory (estimate) · runs on cpu · licence: unspecified · released 2026-07 · active

- **What it does:** On-device car assistant on a 16 GB Raspberry Pi 5 that answers questions by calling six tools (speed, RPM, coolant, fuel, load, fault codes) over an ELM327 link instead of guessing values.
- **Good at:** Shows tool calls keep a small model grounded in real sensor values
- **Weak at:** Live OBD reads are not yet in the repo; no latency or accuracy measurements
- **Research note (no link, unverified):** Zero stars; a design sketch more than a product.
- **Links:** [Repo](https://github.com/iqureshi123/car-ai)

### car-damage-photo-integrity

**neural-model** · by obuladinnesai · 29.4M (ConvNeXt-Tiny plus noise-residual stream) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 declared; upstream data terms unresolved · released 2026-10 · active

- **What it does:** Does not find damage but localises AI-inpainted edits in car-damage photos, producing a tamper heatmap and suspicion score.
- **Good at:** Candid card: small edits and fully generated scenes are weaker; sensitive to JPEG re-encoding
- **Weak at:** Not a fraud decision tool; large images can use about 14 GB RAM unless downscaled to the recommended upload mode
- **Research note (no link, unverified):** The card warns human review is needed and the scores are not calibrated probabilities.
- **Links:** [Hugging Face](https://huggingface.co/obuladinnesai/car-damage-photo-integrity-v9)
- **Family** (as declared on Hugging Face): fine-tuned from [timm/convnext_tiny.fb_in22k](https://huggingface.co/timm/convnext_tiny.fb_in22k)
- **Popularity:** 1 Hugging Face likes · 92 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “A PyTorch research model for detecting and localizing AI-edited regions in car-damage photos.” [source](https://huggingface.co/obuladinnesai/car-damage-photo-integrity-v9)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “It does not assess damage severity, estimate repair costs or prove fraud.” “The model returns an image-level suspicion score and a localization heatmap; it does not assess damage severity or certify authenticity.” [source](https://huggingface.co/obuladinnesai/car-damage-photo-integrity-v9)

### car-damage-yolo11m-ft

**neural-model** · by shanexf · YOLO11m (20.1M) params · needs about 0.5 GB of memory (estimate) · runs on nvidia, cpu · licence: unspecified; use must respect the CarDD agreement · released 2026-10 · maintained

- **What it does:** YOLO11m fine-tuned on CarDD with undamaged negatives from Carparts-Seg to cut false alarms on intact glass and lights.
- **Good at:** Reports a large drop in false alarms on undamaged cars compared with the base model
- **Weak at:** Weights licence follows the CarDD agreement
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/shanexf/car-damage-yolo11m-ft)
- **Popularity:** 295 recent downloads
- **When to use it, from the project's page** (picked by a model, not rewritten): “Detects 6 damage types on car photos: dent, scratch, crack, shattered_glass, broken_lamp, flat_tire.” [source](https://huggingface.co/shanexf/car-damage-yolo11m-ft)

### Dashboard warning-light detectors

**neural-model** · by Dyaus2 and others · YOLO11s params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: unspecified · released 2026-10 · maintained

- **What it does:** Hobby YOLO detectors that name warning icons in a dashboard photo (the Telltale demo, a CNN transfer-learning project and a YOLOv8 plus EasyOCR project).
- **Good at:** Quick icon lookup for owners
- **Weak at:** Brand-specific icons and no standard dataset; tiny projects
- **Research note (no link, unverified):** All under ten stars.
- **Links:** [Repo](https://github.com/Dyaus2/dashboard-warning-light-detector)

### Gradient boosting and anomaly detection on OBD data

**classical-method** · by community · LightGBM, isolation forest, SHAP params · needs about 0.2 GB of memory (estimate) · runs on cpu, mcu · licence: n/a (scikit-learn BSD, LightGBM MIT) · released unknown · maintained

- **What it does:** Classic predictive-maintenance toolkit: gradient-boosted trees, isolation forests and SHAP explanations on logged OBD or telemetry data, as in several 2025-26 repos.
- **Good at:** Runs anywhere; explainable; right tool for tabular sensor logs
- **Weak at:** Almost all examples are toy datasets or academic; little vehicle-grade validation
- **Research note (no link, unverified):** GitHub repos for ESP32 edge predictive maintenance and LightGBM-with-SHAP exist but are tiny.
- **Links:** [Repo](https://github.com/Kushalk0677/AI-Driven-Predictive-Maintenance-with-Real-Time-Contextual-Data-Fusion-for-Connected-Vehicles)
- **Popularity:** 4 GitHub stars

### Naiscorp car-damage-detection

**neural-model** · by Naiscorp · Mask R-CNN R101 (0.19B) params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu · licence: proprietary-weights (check terms) · released 2026-08 · maintained

- **What it does:** Instance segmentation of seven damage types (dent, paint scratch, tear, missing part, puncture, broken lamp, broken glass) with pixel masks, boxes and scores via the cardamage package.
- **Good at:** Masks, not just boxes; labels in Vietnamese and English
- **Weak at:** Proprietary weights; a visible bonnet dent was missed at the default threshold and found at a lower one
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/Naiscorp/car-damage-detection)
- **Popularity:** 201 recent downloads · licence on record: other

### opendbc

**library** · by commaai · needs about 50 MB of memory (estimate) · runs on cpu, mcu · licence: MIT · released 2017-05 · active

- **What it does:** Python API and database of CAN signal definitions (DBC files) for many car models; the standard way to turn raw CAN frames into named signals.
- **Good at:** Large community-maintained signal coverage
- **Weak at:** Not a diagnostic or ML tool by itself
- **What people say:** Contributors use opendbc as the base for porting car support, adding CAN signal definitions for new models such as a 2025 Subaru Crosstrek with angle-based steering and Toyota SECOC longitudinal control. The steering-limit code is being refactored so other ports can reuse it.
- **Links:** [Repo](https://github.com/commaai/opendbc)
- **Discussion:** [1](https://github.com/commaai/opendbc/pull/2864) · [2](https://github.com/commaai/opendbc/pull/1385) · [3](https://github.com/commaai/opendbc/pull/2503)
- **Popularity:** 3,616 GitHub stars · licence on record: MIT

### python-OBD

**library** · by brendan-w · needs about 50 MB of memory (estimate) · runs on cpu, mcu · licence: GPL-2.0 · released 2014-10 · maintained

- **What it does:** Python module that reads live OBD-II data (PIDs, trouble codes) through ELM327 adapters; the data source for most hobby diagnostic assistants.
- **Good at:** Simple, widely used with Raspberry Pi projects
- **Weak at:** Last pushed April 2025; only standard PIDs
- **What people say:** People seem to have success with python-OBD on a Raspberry Pi and a Bluetooth OBD-II adapter for logging car diagnostics. A recent change adds Mode 9 support, so it can read the VIN and calibration IDs across several adapters.
- **Links:** [Repo](https://github.com/brendan-w/python-OBD)
- **Discussion:** [1](https://news.ycombinator.com/item?id=20265341) · [2](https://news.ycombinator.com/item?id=17293620) · [3](https://github.com/brendan-w/python-OBD/pull/151)
- **Popularity:** 1,338 GitHub stars · licence on record: GPL-2.0
- **Discussions that name it:** [1](https://github.com/brendan-w/python-OBD/issues/175) · [2](https://github.com/brendan-w/python-OBD/issues/22) · [3](https://github.com/brendan-w/python-OBD/issues/21)

### YOLO11m-Car-Damage-Detector

**neural-model** · by ReverendBayes · YOLO11m (~20M) params · needs about 0.5 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT repo (Ultralytics AGPL-3.0 applies; CarDD data terms apply) · released 2025-04 · maintained

- **What it does:** Detects six classes (dent, scratch, crack, shattered glass, broken lamp, flat tire) on a fine-tuned CarDD set.
- **Good at:** Reliable on shattered glass and flat tires
- **Weak at:** Dents, cracks and scratches are the weak classes with missed detections and loose boxes
- **Research note (no link, unverified):** The author frames it as an assistant for human advisors in a BMW pre-loaner workflow.
- **Links:** [Repo](https://github.com/ReverendBayes/YOLO11m-Car-Damage-Detector)
- **Popularity:** 46 GitHub stars · licence on record: MIT
- **When not to use it, from the project's page** (picked by a model, not rewritten): “It is intended as an assistive tool—not a replacement—for human service advisors.” [source](https://github.com/ReverendBayes/YOLO11m-Car-Damage-Detector)

### yolov11n-car-damage

**neural-model** · by vineetsarpal · YOLO11-nano (~6 MB) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: Apache-2.0 on the card (Ultralytics code AGPL-3.0) · released 2026-01 · maintained

- **What it does:** Detects 14 damage categories (windscreen, lights, mirrors, dents on bonnet, doors, fenders, bumpers, roof and more) at 640 px, trained on about 6,900 images from a Roboflow Universe set.
- **Good at:** Fine-grained panel-level classes in a 6 MB model
- **Weak at:** Boot dents are rare in the data; degrades on small, dark or low-contrast images
- **Research note (no link, unverified):** Seven likes and a few hundred downloads.
- **Links:** [Hugging Face](https://huggingface.co/vineetsarpal/yolov11n-car-damage)
- **Family** (as declared on Hugging Face): fine-tuned from [Ultralytics/YOLO11](https://huggingface.co/Ultralytics/YOLO11)
- **Popularity:** 7 Hugging Face likes · 265 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “A lightweight YOLOv11-Nano model fine-tuned for automated detection and classification of automobile damage across 14 damage categories.” [source](https://huggingface.co/vineetsarpal/yolov11n-car-damage)
- **When to use it, from the project's page** (picked by a model, not rewritten): “A lightweight YOLOv11-Nano model fine-tuned for automated detection and classification of automobile damage across 14 damage categories.” [source](https://huggingface.co/vineetsarpal/yolov11n-car-damage)

### car_damage_detection (ViT classifier)

**neural-model** · by beingamit99 · 85.8M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023-12 · stale

- **What it does:** Image classifier with six classes: crack, scratch, flat tire, dent, glass shatter, lamp broken.
- **Good at:** Simple whole-image labelling; 31 likes make it the most-liked classifier
- **Weak at:** No metrics or dataset in the card; the example code prints a raw logit as a probability
- **What people say:** Users ask whether the car damage classifier can be retrained or used in a mobile app for real-time camera detection, and the author says others are welcome to use it.
- **Links:** [Hugging Face](https://huggingface.co/beingamit99/car_damage_detection)
- **Discussion:** [1](https://huggingface.co/beingamit99/car_damage_detection/discussions/1)
- **Popularity:** 31 Hugging Face likes · 181 recent downloads · licence on record: mit

### Engine-sound fault classification

**classical-method** · by community · MFCC features plus small classifiers params · needs about 0.1 GB of memory (estimate) · runs on cpu, mcu · licence: n/a · released unknown · stale

- **What it does:** Student-style projects that extract MFCC features from engine audio and classify faults with classic ML or small CNNs.
- **Good at:** Cheap, microphone-only
- **Weak at:** No standard dataset or validation; only two tiny repos found
- **Research note (no link, unverified):** Academic style.
- **Links:** [Repo](https://github.com/Kazim71/Intelligent_Motorcycle_Fault_Detection-)
- **Popularity:** 2 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “This project introduces an intelligent fault detection system for motorcycles that leverages machine learning techniques on engine acoustic signals, enabling non-intrusive and efficient diagnosis.” “The system captures audio signals from a running motorcycle and processes them using advanced audio feature extraction techniques to accurately classify engine conditions and detect potential faults.” [source](https://github.com/Kazim71/Intelligent_Motorcycle_Fault_Detection-)
- **When to use it, from the project's page** (picked by a model, not rewritten): “This project introduces an intelligent fault detection system for motorcycles that leverages machine learning techniques on engine acoustic signals, enabling non-intrusive and efficient diagnosis.” “The system captures audio signals from a running motorcycle and processes them using advanced audio feature extraction techniques to accurately classify engine conditions and detect potential faults.” [source](https://github.com/Kazim71/Intelligent_Motorcycle_Fault_Detection-)

### Florence-2 car-damage fine-tunes

**neural-model** · by Mohit1Kulkarni and others · 0.27B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: unspecified · released 2024-11 · stale

- **What it does:** Florence-2 fine-tunes that caption or locate car damage with a vision-language prompt.
- **Good at:** Small VLM that can emit text and boxes
- **Weak at:** Old, undocumented
- **Research note (no link, unverified):** A few dozen downloads.
- **Links:** [Hugging Face](https://huggingface.co/Mohit1Kulkarni/Florence-2-FT-CarDamage)
- **Popularity:** 37 recent downloads

### Mask R-CNN car-damage-detector

**neural-model** · by nicolasmetallo · Mask R-CNN (Keras) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2018-10 · superseded

- **What it does:** Early dent and scratch detector with instance masks; the best-known classic open repo (about 150 stars).
- **Good at:** Historical reference
- **Weak at:** Old TensorFlow/Keras stack
- **Research note (no link, unverified):** Still cloned in tutorials; superseded by YOLO11 detectors.
- **Links:** [Repo](https://github.com/nicolasmetallo/car-damage-detector)
- **Popularity:** 146 GitHub stars · licence on record: MIT

### OBD trouble-code assistant fine-tunes

**neural-model** · by Epitech, neuroX3 and others · Gemma 3 4B 4-bit LoRA params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 (Epitech) · released 2025-05 · stale

- **What it does:** LoRA fine-tunes meant to explain OBD-II fault codes in plain language.
- **Good at:** Small enough for a laptop
- **Weak at:** No evaluation, no grounding in live data; a generic LLM plus a code lookup table may do as well
- **Research note (no link, unverified):** Single-digit downloads.
- **Links:** [Hugging Face](https://huggingface.co/Epitech/obd-code-finetune)
- **Family** (as declared on Hugging Face): fine-tuned from [unsloth/gemma-3-4b-it-unsloth-bnb-4bit](https://huggingface.co/unsloth/gemma-3-4b-it-unsloth-bnb-4bit)
- **Popularity:** 9 recent downloads · licence on record: apache-2.0

### RT-DETR v2 car damage

**neural-model** · by tumul31 · 42.9M params · needs about 0.5 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2025-02 · stale

- **What it does:** RT-DETR-v2 R50 detector fine-tuned for 40 epochs on car damage.
- **Good at:** Permissive licence, transformer detector without YOLO's AGPL
- **Weak at:** Undocumented data and classes in the card summary
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/tumul31/rtdetr-v2-r50-cardamage-40ep)
- **Family** (as declared on Hugging Face): fine-tuned from [PekingU/rtdetr_r50vd](https://huggingface.co/PekingU/rtdetr_r50vd)
- **Popularity:** 59 recent downloads · licence on record: apache-2.0

## Where to watch

- cardd-ustc.github.io (CarDD dataset terms)
- huggingface.co search car-damage
- github.com/commaai/opendbc
- r/MechanicAdvice and r/Cartalk (not searched)
