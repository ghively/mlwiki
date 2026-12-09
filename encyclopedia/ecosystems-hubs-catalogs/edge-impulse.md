# Edge Impulse

*Family: [Ecosystems, hubs & catalogs](README.md) · 14 entries · maturity: mature · researched 2026-12-02*

A hosted studio plus open on-device runtimes for training small sensor, audio and camera models and exporting them as C++ libraries or Linux binaries for microcontrollers and small boards.

**Uses:** Keyword spotting and sound classification on microcontrollers; Accelerometer and vibration anomaly detection on factory machines; Tiny object counting with a camera on an ESP32 or Cortex-M board; Visual defect detection trained on good parts only

## State of play

Edge Impulse is a closed web platform for training, with the on-device side (C++ inferencing SDK, CLIs, Linux runner, firmware repos) published on GitHub under BSD-3-Clause-Clear. Qualcomm announced the acquisition in March 2025 and Edge Impulse says it stays hardware agnostic, while Arduino UNO Q and Qualcomm Dragonwing boards, Zephyr support and a VLM cascade demo show where it is heading. New model blocks since 2025 include YOLO-Pro (a family of its own edge detectors), FOMO-AD for visual anomalies, and on-device object tracking; YOLOv5 stopped being a built-in block on 2025-02-28 and now has to be pushed as a custom block. The free Developer plan is limited to internal research and pre-production use, and the licence wording on generated code is a recurring source of confusion in the forum. There is no open re-implementation of the Studio itself; the closest open pieces are the DSP blocks, the exported runtime and the community TinyML toolchains.

## What's still missing

No open, self-hostable equivalent of the Studio's data-to-MCU pipeline with hardware-aware search; the pieces exist separately (emlearn, TFLite Micro, CMSIS-NN, vendor model zoos) but are not one tool. Licence terms for generated code remain unclear to practitioners.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Edge Impulse for Linux (EIM runner, SDKs, GStreamer plugin)](#edge-impulse-for-linux-eim-runner-sdks-gstreamer-plugin) | tool-app | ? | ? | cpu, nvidia, npu | BSD-3-Clause-Clear (CLI, Python and Go SDKs, GStreamer plugin) | active |
| [Edge Impulse inferencing SDK (C++)](#edge-impulse-inferencing-sdk-c) | library | ? | ? | mcu, cpu, npu | BSD-3-Clause-Clear for most files; bundled third-party folders keep their own licences (Apache-2.0, BSD-3-Clause); generated model files may carry a separate subscription notice | active |
| [Edge Impulse Studio](#edge-impulse-studio) | tool-app | ? | ? | browser | proprietary hosted service; free Developer plan for internal R&D and pre-production use, Enterprise subscription for distribution to third parties | active |
| [EON Tuner](#eon-tuner) | tool-app | ? | ? | browser | proprietary (part of Studio) | active |
| [FOMO (Faster Objects, More Objects)](#fomo-faster-objects-more-objects) | neural-model | 0 MB | ≤16 GB | mcu, cpu, nvidia, npu | usable through Edge Impulse terms (platform); exported code BSD-3-Clause-Clear in the SDK | active |
| [FOMO-AD (visual anomaly detection)](#fomo-ad-visual-anomaly-detection) | neural-model | ? | ? | mcu, cpu, nvidia, npu | usable through Edge Impulse terms (platform) | active |
| [Image transfer learning block (MobileNetV1/V2, EfficientNet)](#image-transfer-learning-block-mobilenetv1v2-efficientnet) | neural-model | 0 MB | ≤16 GB | mcu, cpu, nvidia, phone | usable through Edge Impulse terms; backbones Apache-2.0 | active |
| [K-means and GMM anomaly blocks](#k-means-and-gmm-anomaly-blocks) | classical-method | 0 MB | ≤16 GB | mcu, cpu | BSD-3-Clause-Clear (SDK) | active |
| [Keyword spotting transfer-learning block](#keyword-spotting-transfer-learning-block) | neural-model | ? | ? | mcu, cpu, phone | usable through Edge Impulse terms | maintained |
| [MFCC / MFE audio DSP blocks](#mfcc--mfe-audio-dsp-blocks) | classical-method | 0 MB | ≤16 GB | mcu, cpu, phone | BSD-3-Clause-Clear (in the inferencing SDK) | active |
| [MobileNetV2 SSD FPN block](#mobilenetv2-ssd-fpn-block) | neural-model | ? | ? | cpu, nvidia | usable through Edge Impulse terms; architecture Apache-2.0 | maintained |
| [On-device object tracking post-processor](#on-device-object-tracking-post-processor) | classical-method | ? | ? | mcu, cpu | usable through Edge Impulse terms | active |
| [YOLO-Pro](#yolo-pro) | neural-model | ? | ? | mcu, cpu, nvidia, npu | not stated in the docs; check Edge Impulse terms | active |
| [YOLOv5 custom learning block](#yolov5-custom-learning-block) | neural-model | ? | ? | cpu, nvidia, npu | block code BSD-3-Clause-Clear; the Ultralytics YOLOv5 training code it calls is AGPL-3.0 | superseded |

## Entries

### Edge Impulse for Linux (EIM runner, SDKs, GStreamer plugin)

**tool-app** · by Edge Impulse · memory need unknown · runs on cpu, nvidia, npu · licence: BSD-3-Clause-Clear (CLI, Python and Go SDKs, GStreamer plugin) · released 2020 · active

- **What it does:** A .eim file is a self-contained native Linux or macOS binary with an impulse inside; CLI, Python, Go and Node SDKs launch it and talk to it over a socket, and a GStreamer plugin runs models in video pipelines.
- **Good at:** Dropping a trained model onto a Raspberry Pi, Jetson or similar without a Python ML stack; only glibc needed.
- **Weak at:** Each file is built for one CPU architecture and one project; first download needs an account login.
- **What people say:** Forum posts show people running .eim files for FOMO people detection on a Jetson Nano and hitting questions about missing bounding boxes, reflecting FOMO's centroid-only output.
- **Links:** [Repo](https://github.com/edgeimpulse/edge-impulse-linux-cli) · [Home](https://docs.edgeimpulse.com/hardware/deployments/run-linux-eim.md)
- **Discussion:** [1](https://forum.edgeimpulse.com/latest)
- **Popularity:** 13 GitHub stars · licence on record: BSD-3-Clause-Clear

### Edge Impulse inferencing SDK (C++)

**library** · by Edge Impulse · memory need unknown · runs on mcu, cpu, npu · licence: BSD-3-Clause-Clear for most files; bundled third-party folders keep their own licences (Apache-2.0, BSD-3-Clause); generated model files may carry a separate subscription notice · released unknown · active

- **What it does:** Portable C++ library containing the DSP blocks and the glue for TensorFlow Lite Micro, CMSIS-NN, ESP-NN and Ethos drivers; every exported library embeds it.
- **Good at:** Running a trained impulse on almost any C++ target with a permissive licence on the runtime.
- **Weak at:** Useless without a model exported from the Studio; Wear OS and other less common ABIs have had missing-library problems.
- **What people say:** A 2026 forum post notes generated SDK files claiming a paid subscription is required to use the software for any purpose, which clashes with the open repo licence.
- **Links:** [Repo](https://github.com/edgeimpulse/inferencing-sdk-cpp)
- **Discussion:** [1](https://forum.edgeimpulse.com/t/license-price/784)
- **Popularity:** 108 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=22657055) · [2](https://github.com/edgeimpulse/inferencing-sdk-cpp/issues/8) · [3](https://github.com/edgeimpulse/inferencing-sdk-cpp/pull/10) · [4](https://github.com/edgeimpulse/inferencing-sdk-cpp/issues/3) · [5](https://github.com/edgeimpulse/inferencing-sdk-cpp/pull/6) · [6](https://github.com/edgeimpulse/inferencing-sdk-cpp/issues/7)

### Edge Impulse Studio

**tool-app** · by Edge Impulse (Qualcomm) · memory need unknown · runs on browser · licence: proprietary hosted service; free Developer plan for internal R&D and pre-production use, Enterprise subscription for distribution to third parties · released 2019 · active

- **What it does:** Web studio that takes labelled sensor, audio or image data, runs DSP blocks and a learning block, and exports a model plus signal processing as an Arduino library, C++ library, WebAssembly or Linux binary. Developer plan limits listed on the pricing page include 60 minutes of compute per job, 3 private projects and 3 collaborators per project.
- **Good at:** Getting from raw sensor data to a deployable MCU model without writing training code; hardware-aware search of model and DSP settings; broad board support.
- **Weak at:** Training lives on the vendor's servers so you cannot self-host the Studio; free-plan terms limit what you may ship; some features such as RAM-optimised compiling are Enterprise only.
- **What people say:** Forum users keep asking how older 'Apache 2.0, royalty-free' statements square with the current non-commercial wording on the free tier, and one 2026 poster found a generated C++ file saying it needs an active paid subscription. The only reply advised treating the file's licence text as binding and getting written confirmation. Others mostly post board-specific build and memory errors.
- **Links:** [Repo](https://github.com/edgeimpulse) · [Home](https://edgeimpulse.com/pricing)
- **Discussion:** [1](https://forum.edgeimpulse.com/t/license-price/784) · [2](https://forum.edgeimpulse.com/latest) · [3](https://edgeimpulse.com/blog/edge-impulse-2025-in-review/) · [4](https://edgeimpulse.com/blog/edge-impulse-qualcomm-acquisition/)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=26661962)

### EON Tuner

**tool-app** · by Edge Impulse · memory need unknown · runs on browser · licence: proprietary (part of Studio) · released 2021 · active

- **What it does:** Hardware-aware search that varies the input, DSP, learning block and augmentation of a whole impulse against RAM, flash and latency budgets of the chosen device. Bayesian optimisation replaced the earlier random search in 2025.
- **Good at:** Finding a configuration that fits a specific MCU without hand-tuning.
- **Weak at:** Needs data and a target device first; runs are bounded by compute time on your plan; the closely related EON Compiler has failed on some ESP32-S3 boards in forum reports.
- **What people say:** A September 2026 forum thread reports the EON Compiler consistently failing on a XIAO ESP32-S3 Sense.
- **Links:** [Home](https://docs.edgeimpulse.com/studio/projects/eon-tuner.md)
- **Discussion:** [1](https://forum.edgeimpulse.com/latest)

### FOMO (Faster Objects, More Objects)

**neural-model** · by Edge Impulse · MobileNetV2 trunk cut early; alpha 0.1-0.35 typical params · needs about 0 MB of memory (estimate) · runs on mcu, cpu, nvidia, npu · licence: usable through Edge Impulse terms (platform); exported code BSD-3-Clause-Clear in the SDK · released 2022 · active

- **What it does:** Fully convolutional detector that outputs a coarse heat map of class centroids instead of bounding boxes, so it counts and locates objects on devices with a few hundred kilobytes of RAM. Accepts any square input and greyscale.
- **Good at:** Counting small, similar-sized objects from a fixed camera on very constrained hardware; scales from microcontrollers to a Raspberry Pi or GPU.
- **Weak at:** No box sizes; overlapping or touching objects cannot be separated; very small or dense objects are limited by the heat-map resolution; rare classes need tuning of the object weight.
- **What people say:** Forum threads are mostly about centroid offsets, arena-allocation failures on Nano 33 BLE and heap crashes on ESP32-S3 boards. In one thread the cause of badly placed centroids was a changed MobileNet cut point, and the helpers said the default 1/8 resolution should be kept.
- **Links:** [Home](https://docs.edgeimpulse.com/studio/projects/learning-blocks/blocks/object-detection/fomo.md)
- **Discussion:** [1](https://forum.edgeimpulse.com/t/object-detection-fomo-model-not-predicting-centroids-correctly/6137)

### FOMO-AD (visual anomaly detection)

**neural-model** · by Edge Impulse · n/a (backbone plus PatchCore or GMM scorer) params · memory need unknown · runs on mcu, cpu, nvidia, npu · licence: usable through Edge Impulse terms (platform) · released unknown · active

- **What it does:** Learns what normal images look like from good samples only and scores each grid cell of a new image, so defects show up as hot cells. Gaussian-mixture scoring is the default for low-power targets and PatchCore for stronger hardware.
- **Good at:** Factory-style defect finding when defect examples are scarce; gives a location, not just a yes/no.
- **Weak at:** Treats any change in lighting, fixtures or orientation as anomalous unless that variation is in the training set; thresholds must be tuned per project.
- **Research note (no link, unverified):** The docs themselves warn about background and orientation sensitivity and show a project where the suggested threshold had to be lowered by hand.
- **Links:** [Home](https://docs.edgeimpulse.com/studio/projects/learning-blocks/blocks/visual-anomaly-detection-fomo-ad.md)

### Image transfer learning block (MobileNetV1/V2, EfficientNet)

**neural-model** · by Edge Impulse · MobileNetV1 96x96, MobileNetV2 96/160, EfficientNet B0-B5 (4M-28M) params · needs about 0 MB of memory (estimate) · runs on mcu, cpu, nvidia, phone · licence: usable through Edge Impulse terms; backbones Apache-2.0 · released 2019 · active

- **What it does:** Fine-tunes an ImageNet-pretrained classifier on your labelled images. Docs list RAM for the smallest MobileNetV1 variant around 53K and about 683K for MobileNetV2 160x160 at 0.35 alpha.
- **Good at:** Small image classifiers from a few hundred labelled frames on MCUs and Linux boards.
- **Weak at:** 160x160 variants are RGB only; EfficientNet is too big for tiny MCUs; no guidance on minimum image counts.
- **Research note (no link, unverified):** Forum users with their own quantised TFLite models report constant-output problems on ESP32-S3 when running outside the Studio flow, which is why most stay inside the provided blocks.
- **Links:** [Home](https://docs.edgeimpulse.com/studio/projects/learning-blocks/blocks/transfer-learning-images.md)

### K-means and GMM anomaly blocks

**classical-method** · by Edge Impulse · n/a (K clusters or Gaussian components) params · needs about 0 MB of memory (estimate) · runs on mcu, cpu · licence: BSD-3-Clause-Clear (SDK) · released 2020 · active

- **What it does:** Unsupervised anomaly detection on DSP features: K-means stores cluster centres and sizes and reports distance from the nearest cluster edge; a Gaussian mixture variant models normal data as several Gaussians.
- **Good at:** Spotting abnormal vibration or sensor behaviour with training data that contains only normal operation.
- **Weak at:** Choosing K is hard as the data drifts; outliers can be absorbed into clusters; accuracy cannot be measured during training.
- **Research note (no link, unverified):** The docs themselves caution that many outliers can pass under the radar and that the right K may change over time.
- **Links:** [Home](https://docs.edgeimpulse.com/studio/projects/learning-blocks/blocks/anomaly-detection-k-means.md)

### Keyword spotting transfer-learning block

**neural-model** · by Edge Impulse · MobileNetV1/V2 backbones params · memory need unknown · runs on mcu, cpu, phone · licence: usable through Edge Impulse terms · released 2021 · maintained

- **What it does:** Applies image-style transfer learning (ImageNet MobileNets) to audio spectrograms for custom keyword models; the docs say it can beat the plain classification block on small keyword datasets.
- **Good at:** Custom wake or command words from small recorded datasets.
- **Weak at:** Docs give no sample counts or memory figures; keywords are fixed at training time.
- **Research note (no link, unverified):** Most hobbyist wake-word work in Home Assistant has moved to microWakeWord and openWakeWord instead.
- **Links:** [Home](https://docs.edgeimpulse.com/studio/projects/learning-blocks/blocks/transfer-learning-keyword.md)

### MFCC / MFE audio DSP blocks

**classical-method** · by Edge Impulse · needs about 0 MB of memory (estimate) · runs on mcu, cpu, phone · licence: BSD-3-Clause-Clear (in the inferencing SDK) · released 2019 · active

- **What it does:** Non-neural feature extractors: MFE builds a Mel filter-bank spectrogram, MFCC adds a discrete cosine transform and keeps about 13 coefficients. Tunable frame length, stride, FFT size and filter count, with an autotuner.
- **Good at:** Cheap, deterministic front end for keyword spotting and sound classification on MCUs.
- **Weak at:** Parameters strongly affect results and must be tuned to the data; no guidance on microcontroller budgets in the docs.
- **What people say:** Forum posts ask how Studio resizing and feature extraction can be replicated exactly on ESP32-S3 firmware, which is the usual gotcha when moving off the exported library.
- **Links:** [Repo](https://github.com/edgeimpulse/inferencing-sdk-cpp) · [Home](https://docs.edgeimpulse.com/studio/projects/processing-blocks/blocks/audio-mfcc.md)
- **Discussion:** [1](https://forum.edgeimpulse.com/latest)
- **Popularity:** 108 GitHub stars
- **Discussions that name it:** [1](https://github.com/edgeimpulse/inferencing-sdk-cpp/issues/8) · [2](https://github.com/edgeimpulse/inferencing-sdk-cpp/pull/10) · [3](https://github.com/edgeimpulse/inferencing-sdk-cpp/issues/3) · [4](https://github.com/edgeimpulse/inferencing-sdk-cpp/pull/6) · [5](https://github.com/edgeimpulse/inferencing-sdk-cpp/issues/7)

### MobileNetV2 SSD FPN block

**neural-model** · by Edge Impulse (Google architecture) · memory need unknown · runs on cpu, nvidia · licence: usable through Edge Impulse terms; architecture Apache-2.0 · released unknown · maintained

- **What it does:** Classic single-shot box detector with a fixed 320x320 input, offered for Linux-class and GPU targets only.
- **Good at:** Plain bounding boxes for objects that are large in the frame.
- **Weak at:** Not for microcontrollers; compute heavy for edge boards; struggles with small objects.
- **Research note (no link, unverified):** The docs steer small-device users to FOMO or YOLO-Pro instead.
- **Links:** [Home](https://docs.edgeimpulse.com/studio/projects/learning-blocks/blocks/object-detection.md)

### On-device object tracking post-processor

**classical-method** · by Edge Impulse · memory need unknown · runs on mcu, cpu · licence: usable through Edge Impulse terms · released 2025-09 · active

- **What it does:** Post-processing layer that turns per-frame detections into persistent object IDs. The September 2025 version targeted conveyor belts; a general-purpose algorithm was announced in the forum in November 2026.
- **Good at:** Counting objects that pass a fixed camera at steady speed and direction.
- **Weak at:** The first version assumed steady linear motion; details of the new general-purpose tracker were not available beyond the forum stub.
- **What people say:** Only the announcement stub was readable.
- **Links:** [Home](https://forum.edgeimpulse.com/t/new-in-studio-a-general-purpose-object-tracking-algorithm/18920)
- **Discussion:** [1](https://forum.edgeimpulse.com/t/new-in-studio-a-general-purpose-object-tracking-algorithm/18920)

### YOLO-Pro

**neural-model** · by Edge Impulse · 682K (pico) to 35M (xlarge) params · memory need unknown · runs on mcu, cpu, nvidia, npu · licence: not stated in the docs; check Edge Impulse terms · released 2025 · active

- **What it does:** Edge Impulse's own YOLO-style box detector family, created because standard YOLO licences are awkward for commercial products. Six sizes from pico to xlarge, with an attention-free ReLU variant for hardware that handles attention or SiLU poorly.
- **Good at:** Bounding-box detection on edge targets from high-end MCUs to GPUs, with an auto-configure button that picks a size from the target's memory.
- **Weak at:** Described as an initial release; no published benchmarks or example projects in the docs; docs say it does better at int8 than float32.
- **What people say:** Edge Impulse's own 2025 year-in-review presents it as the answer to YOLO licensing headaches.
- **Links:** [Home](https://docs.edgeimpulse.com/studio/projects/learning-blocks/blocks/object-detection/yolo-pro.md)
- **Discussion:** [1](https://edgeimpulse.com/blog/edge-impulse-2025-in-review/)

### YOLOv5 custom learning block

**neural-model** · by Edge Impulse / Ultralytics · memory need unknown · runs on cpu, nvidia, npu · licence: block code BSD-3-Clause-Clear; the Ultralytics YOLOv5 training code it calls is AGPL-3.0 · released 2021 · superseded

- **What it does:** Repository that pushes a YOLOv5 training pipeline into your own Edge Impulse organisation as a custom block and converts the result to TFLite.
- **Good at:** Lets you keep using YOLOv5-format workflows inside the Studio.
- **Weak at:** No longer a built-in block since 2025-02-28; you maintain it yourself, and the AGPL on the underlying trainer is your problem.
- **Research note (no link, unverified):** The repo README states the removal was due to a new policy on hosting third-party training pipelines; YOLO-Pro was introduced as the in-house replacement.
- **Links:** [Repo](https://github.com/edgeimpulse/learning-block-yolov5)
- **Popularity:** 18 GitHub stars · licence on record: BSD-3-Clause-Clear

## Where to watch

- github.com/edgeimpulse (inferencing-sdk-cpp, edge-impulse-sdk-pack, learning-block repos)
- forum.edgeimpulse.com
- edgeimpulse.com blog and Qualcomm Dragonwing / Arduino UNO Q announcements
- docs.edgeimpulse.com/llms.txt for new learning blocks
