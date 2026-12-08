# Meter and gauge reading (AI-on-the-edge-device, analogue dials)

*Family: [Long-tail domains](README.md) · 7 entries · maturity: mature · researched 2026-12-02*

Reads numbers from utility meters, seven-segment displays and analogue gauges using a camera and small recognition models.

**Uses:** Adding a camera to an old water, gas or power meter and sending the reading to Home Assistant; Reading a digital display on lab or industrial equipment; Reading dial gauges from a photo during inspection rounds

## State of play

The hobby standard is AI-on-the-edge-device: an ESP32-CAM that crops regions, runs two small CNNs (one for digits, one for pointer dials), applies a plausibility check and publishes to MQTT or Home Assistant. A classic non-neural option for seven-segment displays is ssocr. For analogue gauges the open options are mostly research or small fine-tunes: a nuclear-plant inspection study (mv2npp) trained a pose model on synthetic renders, while the Hub also has water-meter detectors and segmenters. Users of the edge device mostly report misread analogue needles, particular digits and training-data requests, plus ESP32 boot, Wi-Fi and web interface bugs.

## What's still missing

No mature open model reads analogue dial gauges of arbitrary type from a casual photo; the strongest open fine-tune I found (a 28B vision-language adapter) is too big for 16 GB so I left it out. The Home Assistant forum was not searched because web search was exhausted in this run.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AI-on-the-edge-device](#ai-on-the-edge-device) | tool-app | 8 MB | ≤16 GB | mcu | see Licence.md in the repo (GitHub reports no standard SPDX) | active |
| [mv2npp gauge reader](#mv2npp-gauge-reader) | neural-model | 0.5 GB | ≤16 GB | cpu, browser | MIT | active |
| [rwanda-water-meter-reading-yolov8n](#rwanda-water-meter-reading-yolov8n) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, phone | AGPL-3.0 | maintained |
| [ssocr (Seven Segment Optical Character Recognition)](#ssocr-seven-segment-optical-character-recognition) | classical-method | 10 MB | ≤16 GB | cpu | GPL-3.0 | maintained |
| [neural-network-digital-counter-readout](#neural-network-digital-counter-readout) | neural-model | 1 MB | ≤16 GB | mcu, cpu | unknown (not shown on the page) | stale |
| [Seeed digital_meter_water (YOLOv5 Tiny seven-segment)](#seeed-digital_meter_water-yolov5-tiny-seven-segment) | neural-model | 10 MB | ≤16 GB | mcu, npu, cpu | MIT | stale |
| [water-meter-segmentation (Unet EfficientNet)](#water-meter-segmentation-unet-efficientnet) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | MIT | stale |

## Entries

### AI-on-the-edge-device

**tool-app** · by community (jomjol) · two small CNNs params · needs about 8 MB of memory (estimate) · runs on mcu · licence: see Licence.md in the repo (GitHub reports no standard SPDX) · released 2020 · active

- **What it does:** Firmware for an ESP32-CAM that photographs a meter, extracts regions, runs TFLite CNNs for digits and analogue pointers, and publishes results to MQTT, InfluxDB or a REST API, with a web UI, OTA updates and Home Assistant integration.
- **Good at:** Retrofitting old water, gas or power meters without touching the meter; runs entirely on a roughly 10 euro board.
- **Weak at:** Analogue pointer reads and odd digits fail often enough that users submit training images; setup depends on lighting and camera position; some boot and web UI bugs.
- **What people say:** The issue list is mostly analogue needle misreads, unrecognised digits and requests for new training data per meter model, plus a few reboot-loop and web UI reports. The latest release listed is v16.1.0.
- **Links:** [Repo](https://github.com/jomjol/AI-on-the-edge-device) · [Home](https://jomjol.github.io/AI-on-the-edge-device-docs/)
- **Discussion:** [1](https://github.com/jomjol/AI-on-the-edge-device/issues) · [2](https://github.com/jomjol/AI-on-the-edge-device/releases)
- **Popularity:** 9,039 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “This project demonstrates edge computing using the ESP32, a low-cost, AI-capable device, to digitize your analog meters—whether water, gas, or electricity.” [source](https://github.com/jomjol/AI-on-the-edge-device)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=39065967) · [2](https://news.ycombinator.com/item?id=34634702) · [3](https://news.ycombinator.com/item?id=39101362) · [4](https://github.com/jomjol/AI-on-the-edge-device/issues/1551) · [5](https://github.com/jomjol/AI-on-the-edge-device/issues/3425)

### mv2npp gauge reader

**neural-model** · by community (uhyon) · YOLO11s-pose params · needs about 0.5 GB of memory (estimate) · runs on cpu, browser · licence: MIT · released 2026-11 · active

- **What it does:** Reads analogue pressure, temperature and differential-pressure gauges from a photo: a pose model finds the gauge and seven keypoints (centre, needle tip, scale ends and arc points), then a homography straightens the dial and the needle is read three times; if the reads disagree it asks for a retake. Trained only on synthetic images.
- **Good at:** CPU-only, with browser, desktop and Gradio demos and a RETAKE guard against bad photos.
- **Weak at:** Research proof of concept with no real plant photos; dials rotated 90 degrees or more, dual-scale, tyre and very wide-arc gauges are weak; OCR needs a sharp photo.
- **Research note (no link, unverified):** Brand-new with almost no stars; the author is candid about test-set size limits.
- **Links:** [Hugging Face](https://huggingface.co/uhyon/mv2npp-gauge-pose) · [Repo](https://github.com/uhyon/mv2npp-gauge-reading)
- **Popularity:** 135 recent downloads · licence on record: mit
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Trained on synthetic renders only; no real nuclear plant photos were available.” [source](https://huggingface.co/uhyon/mv2npp-gauge-pose)

### rwanda-water-meter-reading-yolov8n

**neural-model** · by community (Beni4) · about 3M (YOLOv8n) params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: AGPL-3.0 · released 2026-07 · maintained

- **What it does:** YOLOv8n that detects the meter, the reading window and digits 0 to 9; the app keeps digits inside the best window and orders them left to right.
- **Good at:** End-to-end water meter reading with a live demo Space.
- **Weak at:** Custom Rwanda meter data; AGPL weights.
- **Research note (no link, unverified):** Small MVP; no discussion found.
- **Links:** [Hugging Face](https://huggingface.co/Beni4/rwanda-water-meter-reading-yolov8n)
- **Popularity:** 52 recent downloads · licence on record: agpl-3.0

### ssocr (Seven Segment Optical Character Recognition)

**classical-method** · by community (Erik Auerswald) · needs about 10 MB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released unknown · maintained

- **What it does:** Command-line program that reads a row of seven-segment digits from an image and prints the number, without machine learning.
- **Good at:** Fast reading of clean LCD or LED displays on tiny systems.
- **Weak at:** Only seven-segment; needs a tidy cropped image; no analogue dials.
- **What people say:** Commenters recommend ssocr for reading seven-segment displays from images, and one says it runs locally with the Home Assistant seven_segments integration, with ImageMagick cropping for a stationary camera. It is praised as available through apt and as old-school but simple. A GitHub issue asks for the -n option to also apply to detecting the digits 1 and minus.
- **Links:** [Repo](https://github.com/auerswal/ssocr)
- **Discussion:** [1](https://news.ycombinator.com/item?id=17315553) · [2](https://news.ycombinator.com/item?id=35461695) · [3](https://news.ycombinator.com/item?id=47761037) · [4](https://github.com/auerswal/ssocr/issues/21)
- **Popularity:** 227 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/auerswal/ssocr/issues/17) · [2](https://github.com/auerswal/ssocr/issues/29)

### neural-network-digital-counter-readout

**neural-model** · by community (jomjol) · small CNN (32x20 RGB input) params · needs about 1 MB of memory (estimate) · runs on mcu, cpu · licence: unknown (not shown on the page) · released 2019 · stale

- **What it does:** Digit classifier for rolling-digit counters: slices the counter into digit images and classifies each into 0 to 9 or a NaN class for half-rolled digits. TFLite models are included.
- **Good at:** The digit model behind AI-on-the-edge-device.
- **Weak at:** Training has moved to a separate autotrain repository; the version 13.3.0 entry is marked final.
- **Research note (no link, unverified):** The page records the latest model update in July 2024.
- **Links:** [Repo](https://github.com/jomjol/neural-network-digital-counter-readout)
- **Popularity:** 71 GitHub stars
- **When to use it, from the project's page** (picked by a model, not rewritten): “An image of a number between 0 and 9 should be recognized and converted to the corresponding digital value.” [source](https://github.com/jomjol/neural-network-digital-counter-readout)
- **Discussions that name it:** [1](https://github.com/jomjol/neural-network-digital-counter-readout/issues/14) · [2](https://github.com/jomjol/neural-network-digital-counter-readout/issues/9)

### Seeed digital_meter_water (YOLOv5 Tiny seven-segment)

**neural-model** · by Seeed Studio · 0.67M params · needs about 10 MB of memory (estimate) · runs on mcu, npu, cpu · licence: MIT · released 2023-08 · stale

- **What it does:** Tiny YOLOv5 detector for digits on a seven-segment meter display, shipped as PyTorch, ONNX and TFLite for Seeed's edge boards.
- **Good at:** Microcontroller-sized digit detection.
- **Weak at:** Trained on one Roboflow dataset of seven-segment meters; the card is a table of files, not a guide.
- **Research note (no link, unverified):** No discussion found.
- **Links:** [Hugging Face](https://huggingface.co/Seeed-Studio/digital_meter_water)
- **Popularity:** 1 Hugging Face likes · licence on record: mit

### water-meter-segmentation (Unet EfficientNet)

**neural-model** · by community (nitidpong) · 20M (EfficientNet-B4 Unet) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024-09 · stale

- **What it does:** Segmentation Unet trained on a water-meter dataset, with several encoder variants, as a first step to find the reading area.
- **Good at:** Cheap CPU-capable segmentation of meter regions.
- **Weak at:** Card documents only the dataset name and a metric, not what the classes are.
- **Research note (no link, unverified):** No discussion found.
- **Links:** [Hugging Face](https://huggingface.co/nitidpong/water-meter-segmentation-Unet-efficientnet-b4)
- **Popularity:** 28 recent downloads · licence on record: mit

## Where to watch

- jomjol/AI-on-the-edge-device and its docs site
- Home Assistant community forum threads on camera-based meter reading
- Seeed Studio EdgeLab model zoo
- Hugging Face models tagged gauge and water-meter
