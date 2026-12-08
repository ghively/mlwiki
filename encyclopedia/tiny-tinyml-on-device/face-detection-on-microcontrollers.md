# Face detection on microcontrollers

*Family: [Tiny, TinyML & on-device](README.md) · 10 entries · maturity: mature · researched 2026-12-02*

Locates faces (and often five landmarks) in a camera image using detectors small enough for a microcontroller or very weak CPU.

**Uses:** wake a device when someone looks at it; face-triggered doorbells and kiosks; autofocus and framing on tiny cameras; front-end for on-device face recognition; people-aware smart displays

## State of play

Face detection is the oldest solved vision task and has a long ladder of open tiny models. On microcontrollers the practical open option is Espressif's ESP-DL: a two-stage MSR+MNP detector (about 32 ms for the first stage on an ESP32-S3) and, newer, a one-stage ESPDet-Pico face model for ESP32-S3, S31 and P4. For anything above MCU class, YuNet (libfacedetection, in OpenCV Zoo) is the usual CPU pick, MediaPipe's BlazeFace is the phone and browser pick, and the 1 MB Ultra-Light face detector remains the permissively licensed classic. SCRFD is stronger but its weights come with research-style terms. Classical Haar cascades and dlib's HOG detector still ship in every OpenCV and Python install. The MCU gap is breadth: Espressif is effectively the only open, maintained full pipeline, and its INT8 kernels have open crash reports. Open problems are licence clarity on pretrained weights, small-face and profile robustness at 100-ish pixel inputs, and privacy-preserving defaults.

## What's still missing

Open, permissively licensed face detectors designed for Cortex-M (non-Espressif) targets: ST and NXP offer face models but through vendor model zoos with their own terms; the one-megabyte face detector is the only widely ported permissive option and it has not been updated in years.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [BlazeFace (MediaPipe Face Detector)](#blazeface-mediapipe-face-detector) | neural-model | 5 MB | ≤16 GB | phone, browser, cpu, npu | Apache-2.0 (MediaPipe; per-model cards link their own terms) | maintained |
| [dlib HOG and CNN face detectors](#dlib-hog-and-cnn-face-detectors) | classical-method | 20 MB | ≤16 GB | cpu, phone | BSL-1.0 (permissive, closed-source commercial use allowed) | maintained |
| [ESP-DL HumanFaceDetect (MSR+MNP and ESPDet-Pico face)](#esp-dl-humanfacedetect-msrmnp-and-espdet-pico-face) | neural-model | 2 MB | ≤16 GB | mcu | MIT (ESP-DL repository); model folder has its own LICENSE file | active |
| [Haar cascades (Viola-Jones, OpenCV)](#haar-cascades-viola-jones-opencv) | classical-method | 5 MB | ≤16 GB | cpu, phone, mcu | OpenCV licence (Apache-2.0 for current releases); legacy cascade files keep Intel/BSD headers | maintained |
| [InsightFace (detection and recognition packs)](#insightface-detection-and-recognition-packs) | library | 0.1 GB | ≤16 GB | cpu, nvidia | Code MIT-style; pretrained model packs are for non-commercial research use per the project README (GitHub shows no licence file); check before any product use | active |
| [MTCNN (ipazc/mtcnn)](#mtcnn-ipazcmtcnn) | library | 50 MB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [RetinaFace (retina-face package)](#retinaface-retina-face-package) | library | 0.1 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [SCRFD](#scrfd) | neural-model | 20 MB | ≤16 GB | cpu, nvidia, phone | code and weights governed by the InsightFace folder LICENSE; weights are research-style; verify before commercial use | maintained |
| [YuNet (libfacedetection)](#yunet-libfacedetection) | neural-model | 10 MB | ≤16 GB | cpu, phone, browser | see repository LICENSE (the README page does not name it) | active |
| [Ultra-Light-Fast-Generic-Face-Detector-1MB](#ultra-light-fast-generic-face-detector-1mb) | neural-model | 2 MB | ≤16 GB | cpu, phone, mcu | MIT | stale |

## Entries

### BlazeFace (MediaPipe Face Detector)

**neural-model** · by Google · under 1M params · needs about 5 MB of memory (estimate) · runs on phone, browser, cpu, npu · licence: Apache-2.0 (MediaPipe; per-model cards link their own terms) · released 2019 · maintained

- **What it does:** Short-range (128x128 input), full-range (192x192) and sparse full-range BlazeFace models, in float16, with six keypoints; offered through MediaPipe Tasks for web, Android, iOS, Python and Flutter and repackaged by Qualcomm AI Hub for Snapdragon NPUs.
- **Good at:** Sub-millisecond phone-GPU/NPU detection and the best-integrated browser and mobile API.
- **Weak at:** The short-range model suits selfie distance only; a macOS GPU regression made FaceDetector and hand tasks miss faces in MediaPipe 1.1.1; licence of some companion models is being asked about.
- **What people say:** The MediaPipe tracker has a November 2026 report that the macOS GPU path regressed so FaceDetector, HandLandmarker and GestureRecognizer miss faces and hands, plus requests for commercial-use clarity on bundled models.
- **Links:** [Hugging Face](https://huggingface.co/qualcomm/MediaPipe-Face-Detection) · [Home](https://developers.google.com/edge/mediapipe/solutions/vision/face_detector)
- **Discussion:** [1](https://github.com/google-ai-edge/mediapipe/issues)
- **Popularity:** 41 Hugging Face likes · 520 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44227491) · [2](https://news.ycombinator.com/item?id=43598383) · [3](https://news.ycombinator.com/item?id=39817251)

### dlib HOG and CNN face detectors

**classical-method** · by Davis King (dlib) · n/a (HOG+SVM; separate small CNN detector) params · needs about 20 MB of memory (estimate) · runs on cpu, phone · licence: BSL-1.0 (permissive, closed-source commercial use allowed) · released 2009 · maintained

- **What it does:** A C++/Python library with a classic histogram-of-oriented-gradients face detector and landmark predictor, plus a heavier max-margin CNN detector.
- **Good at:** No GPU or neural runtime, extremely permissive licence, still a common baseline in tutorials.
- **Weak at:** Struggles with non-frontal faces, small faces and low light compared with CNN detectors; the HOG detector is unforgiving on rotation.
- **Research note (no link, unverified):** A maintained project with about 14.5k stars; Python builds are the usual pain point.
- **Links:** [Repo](https://github.com/davisking/dlib)
- **Popularity:** 14,484 GitHub stars · licence on record: BSL-1.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=8556638) · [2](https://news.ycombinator.com/item?id=28336559)

### ESP-DL HumanFaceDetect (MSR+MNP and ESPDet-Pico face)

**neural-model** · by Espressif · tiny (two-stage MSR/MNP; ESPDet-Pico about 0.36M) params · needs about 2 MB of memory (estimate) · runs on mcu · licence: MIT (ESP-DL repository); model folder has its own LICENSE file · released 2021 · active

- **What it does:** An int8 face detector with landmarks for ESP32-S3, ESP32-S31 and ESP32-P4: the first stage MSR proposes candidates from a 120x160 image and MNP refines on 48x48 crops, with a one-stage ESPDet-Pico face alternative at 224 or 416 pixels; models can live in flash, a partition or on an SD card.
- **Good at:** The only maintained open full face-detection pipeline for a mass-market MCU, with first-stage latency in tens of milliseconds on an ESP32-S3 and faster on the P4.
- **Weak at:** The 416-pixel one-stage model takes hundreds of milliseconds on ESP32-S3; open reports of random INT8 depthwise-convolution crashes on ESP32-S3 in the face-detection sample, plus resize and calibration bugs.
- **What people say:** The tracker lists an October 2026 report of random crashes in an INT8 depthwise kernel during the human-face-detection sample and an illegal-instruction crash on ESP32-S3 with ESP-DL 3.3.13.
- **Links:** [Repo](https://github.com/espressif/esp-dl) · [Home](https://github.com/espressif/esp-dl/tree/master/models/human_face_detect)
- **Discussion:** [1](https://github.com/espressif/esp-dl/issues)
- **Popularity:** 1,248 GitHub stars · licence on record: MIT

### Haar cascades (Viola-Jones, OpenCV)

**classical-method** · by OpenCV (method by Viola and Jones) · needs about 5 MB of memory (estimate) · runs on cpu, phone, mcu · licence: OpenCV licence (Apache-2.0 for current releases); legacy cascade files keep Intel/BSD headers · released 2001 · maintained

- **What it does:** A cascade of simple rectangle-feature classifiers shipped as XML in every OpenCV install for frontal face and eye detection.
- **Good at:** Runs on almost any CPU including tiny Linux boards; no neural runtime; easy to understand.
- **Weak at:** Many false positives and misses on tilted, side-on or poorly lit faces compared with any CNN.
- **Research note (no link, unverified):** Still the first tutorial result for 'face detection in Python'; beginners are routinely steered to YuNet or MediaPipe instead.
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9777165) · [2](https://news.ycombinator.com/item?id=9486307) · [3](https://news.ycombinator.com/item?id=8714044) · [4](https://news.ycombinator.com/item?id=8657623)

### InsightFace (detection and recognition packs)

**library** · by InsightFace project · small packs (SCRFD-500M to larger) params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia · licence: Code MIT-style; pretrained model packs are for non-commercial research use per the project README (GitHub shows no licence file); check before any product use · released 2017-09 · active

- **What it does:** The most-used open face analysis toolkit: detection, landmarks, recognition embeddings and age/gender with ready-made ONNX packs.
- **Good at:** Complete face pipeline with excellent accuracy; the standard way to get face embeddings.
- **Weak at:** Weights are not licensed for commercial use without a deal; 1,200+ open issues.
- **Research note (no link, unverified):** About 30k stars; frequent threads about commercial licensing of the packs.
- **Links:** [Repo](https://github.com/deepinsight/insightface)
- **Popularity:** 30,351 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46404556) · [2](https://news.ycombinator.com/item?id=44426391) · [3](https://news.ycombinator.com/item?id=44133652) · [4](https://news.ycombinator.com/item?id=49156082)

### MTCNN (ipazc/mtcnn)

**library** · by ipazc (community) · about 0.5M across three stages params · needs about 50 MB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2018 · maintained

- **What it does:** A cascade of three tiny networks that detects faces and five landmarks, packaged for TensorFlow.
- **Good at:** Small and CPU-friendly; the classic pre-DNN-era detector with landmarks.
- **Weak at:** Slower and less accurate than YuNet or SCRFD; last pushed 2024-10.
- **Research note (no link, unverified):** About 2.5k stars; still widely used in tutorials and older pipelines.
- **Links:** [Repo](https://github.com/ipazc/mtcnn)
- **Popularity:** 2,495 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “MTCNN is a robust face detection and alignment library implemented for Python >= 3.10 and TensorFlow >= 2.12, designed to detect faces and their landmarks using a multitask cascaded convolutional network.” [source](https://github.com/ipazc/mtcnn)
- **When to use it, from the project's page** (picked by a model, not rewritten): “This library is ideal for applications requiring face detection and alignment, with support for both bounding box and landmark prediction.” [source](https://github.com/ipazc/mtcnn)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44426391) · [2](https://news.ycombinator.com/item?id=21287436) · [3](https://news.ycombinator.com/item?id=25780570)

### RetinaFace (retina-face package)

**library** · by Sefik Ilkin Serengil (community) · about 27M (ResNet50) / small backbones params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2021-04 · active

- **What it does:** A pip-installable face detector and aligner with five facial landmarks, wrapping the RetinaFace model; the detector behind the DeepFace library.
- **Good at:** Accurate on small and rotated faces; very easy Python use.
- **Weak at:** Not a microcontroller model; heavier than YuNet or BlazeFace.
- **Research note (no link, unverified):** About 2k stars and still updated in 2026-10; used as the accuracy option in DeepFace.
- **Links:** [Repo](https://github.com/serengil/retinaface)
- **Popularity:** 2,074 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=39503538)

### SCRFD

**neural-model** · by InsightFace · from about 0.5 GFLOPs to 34 GFLOPs variants params · needs about 20 MB of memory (estimate) · runs on cpu, nvidia, phone · licence: code and weights governed by the InsightFace folder LICENSE; weights are research-style; verify before commercial use · released 2021-10 · maintained

- **What it does:** A face detector family (0.5G, 1G, 2.5G, 10G, 34G FLOPs, optional five keypoints) from an ICLR 2022 paper, with training configs, WIDERFace evaluation and ONNX export.
- **Good at:** Strong small-face detection at tiny compute with ONNX exports used inside many face stacks.
- **Weak at:** Licence and download terms of pretrained weights are unclear on the repo page (weights hosted on OneDrive); not MCU-targeted.
- **Research note (no link, unverified):** Referenced widely in face-recognition toolkits; the repository page says nothing about maintenance.
- **Links:** [Repo](https://github.com/deepinsight/insightface/tree/master/detection/scrfd)
- **Popularity:** 30,351 GitHub stars

### YuNet (libfacedetection)

**neural-model** · by Shiqi Yu (SUSTech) · tens of thousands of parameters (very small CNN) params · needs about 10 MB of memory (estimate) · runs on cpu, phone, browser · licence: see repository LICENSE (the README page does not name it) · released 2019 · active

- **What it does:** A very small CNN face detector with five landmarks, delivered as C/C++ code with SIMD, an OpenCV DNN ONNX model and a Rust crate; the model that OpenCV Zoo ships as the default face detector.
- **Good at:** Fast on ordinary CPUs including Raspberry Pi 4; trivial to call from OpenCV.
- **Weak at:** Not documented for microcontrollers; the README page does not name the licence; the latest ONNX file needs exact input shapes in OpenCV DNN.
- **What people say:** Users run YuNet to pull faces out of images before a second-stage model, though one said the results may reflect too little training data or a poor model choice. On a Raspberry Pi 3 B+, one user found multi-core speed well below the figures in the libfacedetection README.
- **Links:** [Repo](https://github.com/ShiqiYu/libfacedetection)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45946601) · [2](https://github.com/ShiqiYu/libfacedetection/issues/238)
- **Popularity:** 12,834 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “This is an open source library for CNN-based face detection in images.” [source](https://github.com/ShiqiYu/libfacedetection)

### Ultra-Light-Fast-Generic-Face-Detector-1MB

**neural-model** · by Linzaer · about 0.3M params · needs about 2 MB of memory (estimate) · runs on cpu, phone, mcu · licence: MIT · released 2019-10 · stale

- **What it does:** Slim (1.04 MB) and RFB (1.11 MB) face detectors, with an int8 build of about 300 KB, with MNN, ncnn, ONNX and TFLite ports for edge devices.
- **Good at:** Permissive licence and very small files; the standard reference for people porting a face detector to a new board.
- **Weak at:** No release or visible update for years and 126 open issues; accuracy trails YuNet-class models.
- **Research note (no link, unverified):** About 7.6k stars: widely forked and ported to other runtimes, rarely updated itself.
- **Links:** [Repo](https://github.com/Linzaer/Ultra-Light-Fast-Generic-Face-Detector-1MB)
- **Popularity:** 7,555 GitHub stars · licence on record: MIT

## Where to watch

- github.com/espressif/esp-dl
- github.com/opencv/opencv_zoo and the Hugging Face opencv org
- github.com/ShiqiYu/libfacedetection
- MediaPipe Tasks release notes
- r/computervision and r/esp32
- STMicroelectronics Edge AI Model Explorer (STM32 face-detection models)
