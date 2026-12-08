# Licence plate recognition

*Family: [Vision](README.md) · 13 entries · maturity: mature · researched 2026-12-02*

Finds vehicle plates in images or video and reads the characters.

**Uses:** Driveway and gate arrival logging; Parking and tolling; Home automation via NVR events; Fleet monitoring

## State of play

The open stack is a two-step pipeline: a plate detector (typically YOLOv9-sized) and a small OCR model on the crop. Frigate's built-in LPR uses a lightweight YOLOv9 detector plus PaddleOCR, while fast-plate-ocr and fast-alpr (MIT) offer a very small CCT-based reader for custom builds. Intel ships an OpenVINO YOLOv8 plus PP-OCRv4 reference, and the old OpenALPR line (AGPL) is long past its prime. Real-world problems are not the model: angle, resolution, motion blur and few frames per car dominate failures in Frigate threads. Open-data coverage skews towards European, US and Chinese plates, with regional OCR models for Persian, Brazilian and other plates scattered and under-documented.

## What's still missing

No well-documented open model covering many countries' plate formats with angle robustness; most open weights are regional or trained on a single Roboflow-sized dataset.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ALPR Database](#alpr-database) | tool-app | 1 GB | ≤16 GB | cpu | MIT | active |
| [EasyOCR](#easyocr) | library | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [fast-alpr](#fast-alpr) | library | 0.3 GB | ≤16 GB | cpu, nvidia, npu | MIT | active |
| [fast-plate-ocr](#fast-plate-ocr) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, npu, apple | MIT | active |
| [Frigate LPR](#frigate-lpr) | tool-app | 4 GB | ≤16 GB | cpu, nvidia, amd, npu | MIT (app) | active |
| [Intel license-plate-recognition (OpenVINO)](#intel-license-plate-recognition-openvino) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, npu | MIT | active |
| [LPD-YuNet (OpenCV Zoo)](#lpd-yunet-opencv-zoo) | neural-model | 50 MB | ≤16 GB | cpu, phone, npu | Apache-2.0 | maintained |
| [Nomeroff Net](#nomeroff-net) | library | 2 GB | ≤16 GB | nvidia, cpu | GPL-3.0 | maintained |
| [open-image-models plate detectors (YOLOv9)](#open-image-models-plate-detectors-yolov9) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, npu | MIT | active |
| [PaddleOCR (PP-OCR text recognition)](#paddleocr-pp-ocr-text-recognition) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, npu, phone | Apache-2.0 | active |
| [Regional plate OCR (hezarai CRNN, Persian and others)](#regional-plate-ocr-hezarai-crnn-persian-and-others) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia | unknown; check each HF card | maintained |
| [YOLO plate-detector fine-tunes (yolov11, yolov5, rtdetr)](#yolo-plate-detector-fine-tunes-yolov11-yolov5-rtdetr) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, apple | AGPL-3.0 for Ultralytics-based; varies | maintained |
| [OpenALPR](#openalpr) | library | 0.2 GB | ≤16 GB | cpu | AGPL-3.0 (commercial licence by contact) | superseded |

## Entries

### ALPR Database

**tool-app** · by community (algertc) · n/a (uses CodeProject.AI plate reads) params · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2025 · active

- **What it does:** Self-hosted Docker app with Postgres that stores and searches plate reads from Blue Iris and CodeProject.AI, with fuzzy search, known-vehicle records, notifications and Home Assistant hooks.
- **Good at:** Search, analytics and alerting layer on top of any plate reader.
- **Weak at:** Does no recognition itself; author calls it work in progress.
- **Research note (no link, unverified):** Fills the gap between raw reads and usable history for Blue Iris users.
- **Links:** [Repo](https://github.com/algertc/ALPR-Database)
- **Popularity:** 107 GitHub stars · licence on record: MIT

### EasyOCR

**library** · by JaidedAI · CRAFT detector plus CRNN recogniser, tens of M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2020 · maintained

- **What it does:** General scene-text OCR in 80+ languages; often used as a quick plate reader by cropping the plate region.
- **Good at:** One-line setup, many scripts, works without training.
- **Weak at:** Not plate-specific so it confuses look-alike characters; last release 1.7.2 was September 2024.
- **Research note (no link, unverified):** Common first attempt for plates in tutorials, typically replaced by fast-plate-ocr or a trained CRNN once accuracy matters.
- **Links:** [Repo](https://github.com/JaidedAI/EasyOCR)
- **Popularity:** 30,189 GitHub stars · licence on record: Apache-2.0

### fast-alpr

**library** · by ankandrew · YOLOv9-t detector + CCT OCR params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, npu · licence: MIT · released 2024 · active

- **What it does:** One pip package that wires open-image-models plate detection to fast-plate-ocr; lets you swap in your own detector or OCR such as Tesseract.
- **Good at:** Quickest start for a custom ALPR script.
- **Weak at:** No bundled tracker or voting across frames.
- **What people say:** Several GitHub projects use it as the engine behind privacy-aware ALPR demos.
- **Links:** [Repo](https://github.com/ankandrew/fast-alpr)
- **Discussion:** [1](https://github.com/mftnakrsu/Automatic_Number_Plate_Recognition_YOLO_OCR)
- **Popularity:** 877 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “FastALPR is a high-performance, customizable Automatic License Plate Recognition (ALPR) system.” [source](https://github.com/ankandrew/fast-alpr)

### fast-plate-ocr

**neural-model** · by ankandrew · CCT-S / CCT-XS (small) params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, npu, apple · licence: MIT · released 2024 · active

- **What it does:** Compact Convolutional Transformer OCR models for cropped plates with a global model and optional region prediction; ONNX runtime with CPU, CUDA, OpenVINO, DirectML and QNN extras; trainable in Keras 3.
- **Good at:** Tiny, very fast OCR; easy to retrain on a country dataset.
- **Weak at:** Needs an upstream detector; global model's country coverage is not spelled out.
- **What people say:** Third-party pipelines pair it with YOLOv9 detectors, reporting the s-608 plus cct-s combo as the accuracy pick and t-384 plus cct-xs as the speed pick.
- **Links:** [Repo](https://github.com/ankandrew/fast-plate-ocr)
- **Discussion:** [1](https://github.com/mftnakrsu/Automatic_Number_Plate_Recognition_YOLO_OCR)
- **Popularity:** 822 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Lightweight and fast OCR models for license plate text recognition.” [source](https://github.com/ankandrew/fast-plate-ocr)

### Frigate LPR

**tool-app** · by Frigate · YOLOv9 plate detector + PaddleOCR params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia, amd, npu · licence: MIT (app) · released 2025 · active

- **What it does:** NVR enrichment that reads plates from tracked vehicles; models download once from GitHub then run offline; small (Latin and Chinese) and large (Latin multi-line) text-region sizes.
- **Good at:** Plug-and-play for home NVR with recognised-plate sub labels and Home Assistant events.
- **Weak at:** Needs clear head-on plates and enough frames; GPU speedup for the detector is slight.
- **What people say:** Threads blame camera angle and low sub-stream resolution; a maintainer explained reads are clustered across frames, so short driveways yield partial plates.
- **Links:** [Repo](https://github.com/blakeblackshear/frigate) · [Home](https://docs.frigate.video/configuration/license_plate_recognition)
- **Discussion:** [1](https://github.com/blakeblackshear/frigate/discussions/20106) · [2](https://github.com/blakeblackshear/frigate/discussions/20432)
- **Popularity:** 38,170 GitHub stars · licence on record: MIT

### Intel license-plate-recognition (OpenVINO)

**neural-model** · by Intel · YOLOv8 oriented detector + PP-OCRv4 params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, npu · licence: MIT · released 2026-11 · active

- **What it does:** Reference pipeline: oriented-box plate detector followed by PaddleOCR PP-OCRv4 recogniser, for CPU, Intel GPU or NPU.
- **Good at:** Intel hardware acceleration and DLStreamer integration.
- **Weak at:** Trained mostly on European and US plates; Intel advises fine-tuning for other regions.
- **Research note (no link, unverified):** Model card is explicit about the regional skew of the detector.
- **Links:** [Hugging Face](https://huggingface.co/Intel/license-plate-recognition)
- **Popularity:** 12 Hugging Face likes · 158 recent downloads · licence on record: mit

### LPD-YuNet (OpenCV Zoo)

**neural-model** · by Watrix (contributed to OpenCV Zoo) · tiny params · needs about 50 MB of memory (estimate) · runs on cpu, phone, npu · licence: Apache-2.0 · released 2023 · maintained

- **What it does:** YuNet-based licence plate detector with int8 block-quantised builds; trained on Chinese plates.
- **Good at:** Very small and fast; permissive.
- **Weak at:** Chinese plates only per the model card.
- **Research note (no link, unverified):** Listed as the plate example in the OpenCV Zoo README.
- **Links:** [Hugging Face](https://huggingface.co/opencv/license_plate_detection_yunet)
- **Popularity:** 4 Hugging Face likes
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Please note that the model is trained with Chinese license plates, so the detection results of other license plates with this model may be limited.” [source](https://huggingface.co/opencv/license_plate_detection_yunet)

### Nomeroff Net

**library** · by RIA.com · YOLOv8-based detection + RNN OCR params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: GPL-3.0 · released 2018 · maintained

- **What it does:** Python ANPR framework with plate-corner detection and OCR datasets for Ukraine, EU, Russia, Kazakhstan and neighbours; a short pipeline suits small GPUs.
- **Good at:** Rich Eastern-European plate coverage and perspective correction.
- **Weak at:** GPL; plate-type classifier tuned to Ukrainian plates; other countries need retraining.
- **Research note (no link, unverified):** Maintainers also sell a hosted API built on the open engine.
- **Links:** [Repo](https://github.com/ria-com/nomeroff-net)
- **Popularity:** 521 GitHub stars · licence on record: GPL-3.0

### open-image-models plate detectors (YOLOv9)

**neural-model** · by ankandrew · YOLOv9-t and -s sizes params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, npu · licence: MIT · released 2024 · active

- **What it does:** ONNX end-to-end plate detectors at several input sizes (256 to 640, plus a larger s-608).
- **Good at:** Permissive licence alternative to AGPL Ultralytics plate models; sized ladder for speed versus recall.
- **Weak at:** Smallest size misses more plates; regional bias unknown.
- **What people say:** Users say the bundled end-to-end ONNX plate detector works well, but regenerating ONNX from the .pt weights failed with an architecture error and the exported files lacked metadata for other runtimes. Commercial evaluators have asked whether the MIT licence covers the weights and their training data, and a Termux user was blocked by the opencv-python-headless dependency.
- **Links:** [Repo](https://github.com/ankandrew/open-image-models)
- **Discussion:** [1](https://github.com/ankandrew/open-image-models/issues/24) · [2](https://github.com/ankandrew/open-image-models/issues/12) · [3](https://github.com/ankandrew/open-image-models/issues/2) · [4](https://github.com/ankandrew/open-image-models/issues/22) · [5](https://github.com/ankandrew/open-image-models/issues/18)
- **Popularity:** 129 GitHub stars · licence on record: MIT

### PaddleOCR (PP-OCR text recognition)

**neural-model** · by PaddlePaddle / Baidu · mobile versions a few M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, npu, phone · licence: Apache-2.0 · released 2020 · active

- **What it does:** General multilingual text detector and recogniser used inside Frigate and Intel's LPR reference for reading plates.
- **Good at:** Strong general OCR across Latin and Chinese; multi-line plates in the large detector.
- **Weak at:** Not plate-specific; Frigate users say the large model finds text better than it reads it.
- **What people say:** Frigate defaults to it; threads suggest model_size small unless plates are multi-line.
- **Links:** [Repo](https://github.com/PaddlePaddle/PaddleOCR)
- **Discussion:** [1](https://github.com/blakeblackshear/frigate/discussions/20106)
- **Popularity:** 93,646 GitHub stars · licence on record: Apache-2.0

### Regional plate OCR (hezarai CRNN, Persian and others)

**neural-model** · by community · small CRNN params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia · licence: unknown; check each HF card · released 2024-11 · maintained

- **What it does:** Small recognisers for specific plate formats such as Persian plates, shared as Hugging Face repos.
- **Good at:** Covers formats the global models skip.
- **Weak at:** Sparse documentation and unclear licences.
- **Research note (no link, unverified):** Typical of the long tail of country-specific models on the Hub.
- **Links:** [Hugging Face](https://huggingface.co/hezarai/crnn-fa-license-plate-recognition-v2)
- **Family** (as declared on Hugging Face): fine-tuned from [hezarai/crnn-base-fa-v2](https://huggingface.co/hezarai/crnn-base-fa-v2)
- **Popularity:** 6 Hugging Face likes · 1,714 recent downloads

### YOLO plate-detector fine-tunes (yolov11, yolov5, rtdetr)

**neural-model** · by community · nano to x params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: AGPL-3.0 for Ultralytics-based; varies · released 2023 · maintained

- **What it does:** Community plate-detection checkpoints on Hugging Face (morsetechlab yolov11, keremberke yolov5, RT-DETR versions).
- **Good at:** Quick start with nano to x model ladder.
- **Weak at:** AGPL; many trained on one Roboflow dataset with split overlap, so published scores are optimistic.
- **What people say:** The morsetechlab card itself warns that train and test images overlap and metrics are overestimated.
- **Links:** [Hugging Face](https://huggingface.co/morsetechlab/yolov11-license-plate-detection)
- **Discussion:** [1](https://huggingface.co/morsetechlab/yolov11-license-plate-detection)
- **Popularity:** 50 Hugging Face likes · 78,592 recent downloads · licence on record: agpl-3.0

### OpenALPR

**library** · by OpenALPR Technology · n/a (classical + Tesseract) params · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 (commercial licence by contact) · released 2014 · superseded

- **What it does:** The classic C++ ALPR library: image-processing plate localisation with Tesseract OCR and bindings in several languages.
- **Good at:** Light CPU run with historical integrations.
- **Weak at:** Dated build instructions (Ubuntu 16.04 era); weaker than modern deep detectors and OCR.
- **Research note (no link, unverified):** Appears mostly in old guides and is routinely replaced by Frigate LPR or fast-plate-ocr stacks.
- **Links:** [Repo](https://github.com/openalpr/openalpr)
- **Popularity:** 11,494 GitHub stars · licence on record: AGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “OpenALPR is an open source *Automatic License Plate Recognition* library written in C++ with bindings in C#, Java, Node.js, Go, and Python.” “The library analyzes images and video streams to identify license plates.” [source](https://github.com/openalpr/openalpr)

## Where to watch

- ankandrew/fast-plate-ocr and open-image-models
- Frigate discussions and docs
- Intel open-edge-platform edge-ai-resources
- HF object-detection results for license-plate
- CodeProject.AI community
