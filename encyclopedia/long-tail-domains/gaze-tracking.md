# Gaze tracking

*Family: [Long-tail domains](README.md) · 21 entries · maturity: moving-fast · researched 2026-12-02*

Estimates where a person is looking, either as a 3D gaze direction (yaw and pitch) from a face or eye image, or as a point on a screen after calibration, or as a target in a scene.

**Uses:** Hands-free computer control and AAC for people with ALS or motor disability; Usability and attention research with an ordinary webcam; Attention-aware apps such as pausing video when you look away; Driver and classroom attention monitoring; Robotics and human-robot interaction

## State of play

Two different jobs share the name. Appearance-based gaze direction models (L2CS-Net, MobileGaze, UniGaze, GazeTR) predict yaw and pitch from a face crop and are small enough for CPU or phone; getting a precise on-screen point needs per-user calibration on top, which webcam libraries such as EyeTrax, GazeFollower and WebGazer do with a regression over eye features or landmarks. Gaze target models such as Gaze-LLE predict what in the scene someone looks at. Classical geometric methods (MediaPipe iris landmarks, dlib pupil finding, OpenCV) remain popular because they are tiny and easy. Licence is the main trap: OpenFace, RT-GENE, GazeFollower and UniGaze are non-commercial, and WebGazer is GPL-3.0 with official maintenance ended in February 2026. Hardware trackers (Tobii, Pupil) still beat webcams for precision. Second pass: most new Hub uploads are conversions of L2CS-Net, MobileGaze or Gaze-LLE (a LiteRT L2CS, Gaze-LLE weights re-hosts); UniFace is the easiest bundle on GitHub; heavy newcomers like GazeAnywhere are gated and non-standard licences.

## What's still missing

No permissively licensed, maintained, screen-point webcam gaze model that works without per-user calibration; most strong gaze models are non-commercial. Browser tracking lost its main maintained library (WebGazer) in 2026.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [EyeTrax](#eyetrax) | library | 0.3 GB | ≤16 GB | cpu | MIT | maintained |
| [Gaze-LLE](#gaze-lle) | neural-model | ? | ? | nvidia, cpu | MIT | active |
| [GazeAnywhere](#gazeanywhere) | neural-model | 3.6 GB | ≤16 GB | nvidia, apple, cpu | custom "gazeanywhere" licence (gated; read the LICENSE file) | active |
| [GazeFollower](#gazefollower) | library | 0.5 GB | ≤16 GB | cpu, browser | CC-BY-NC-SA-4.0 (non-commercial) | active |
| [GazeInception-Lite](#gazeinception-lite) | neural-model | 50 MB | ≤16 GB | phone, cpu | MIT | active |
| [GazeMoE](#gazemoe) | neural-model | 1.5 GB | ≤16 GB | nvidia, apple, cpu | MIT | active |
| [GazeTracking (antoinelame)](#gazetracking-antoinelame) | classical-method | 0.1 GB | ≤16 GB | cpu | MIT | maintained |
| [L2CS-Gaze360 LiteRT (litert-community)](#l2cs-gaze360-litert-litert-community) | neural-model | 0.1 GB | ≤16 GB | phone, cpu, nvidia | MIT | active |
| [L2CS-Net](#l2cs-net) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, amd, phone, browser | MIT | maintained |
| [MediaPipe Face Landmarker (iris and blendshapes)](#mediapipe-face-landmarker-iris-and-blendshapes) | neural-model | 0.1 GB | ≤16 GB | cpu, phone, browser, nvidia | Apache-2.0 (MediaPipe code; check the model bundle card) | active |
| [MobileGaze](#mobilegaze) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [OpenFace 2.2 and 3.0](#openface-22-and-30) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | CMU academic or non-profit non-commercial research licence | maintained |
| [OptiKey](#optikey) | tool-app | 0.5 GB | ≤16 GB | cpu | GPL-3.0 | maintained |
| [ptgaze (pytorch_mpiigaze_demo)](#ptgaze-pytorch_mpiigaze_demo) | library | 0.3 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [Pupil Core software](#pupil-core-software) | tool-app | 2 GB | ≤16 GB | cpu | LGPL-3.0 (software); hardware is sold separately | maintained |
| [Qualcomm AI Hub EyeGaze (EyeNet)](#qualcomm-ai-hub-eyegaze-eyenet) | neural-model | 50 MB | ≤16 GB | phone, npu | BSD-3-Clause | active |
| [RT-GENE and RT-BENE](#rt-gene-and-rt-bene) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | CC-BY-NC-SA-4.0 (non-commercial) | maintained |
| [UniFace](#uniface) | library | 0.3 GB | ≤16 GB | cpu, nvidia, apple | MIT code (some pretrained weights carry other terms; check the licence page) | active |
| [UniGaze](#unigaze) | neural-model | 0.5 GB | ≤16 GB | nvidia, cpu | ModelGo Attribution-NonCommercial-ResponsibleAI 2.0 (non-commercial) | active |
| [gaze-estimation-adas-0002 (OpenVINO Open Model Zoo)](#gaze-estimation-adas-0002-openvino-open-model-zoo) | neural-model | 0.1 GB | ≤16 GB | cpu, npu | Apache-2.0 | stale |
| [WebGazer.js](#webgazerjs) | library | 0.2 GB | ≤16 GB | browser | GPL-3.0-or-later | stale |

## Entries

### EyeTrax

**library** · by community (ck-zhang) · n/a (feature extraction plus regression) params · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: MIT · released 2024-09 · maintained

- **What it does:** Python library for webcam eye tracking: extracts facial features, trains a small model during a calibration step and predicts screen gaze; published on PyPI.
- **Good at:** Fast to try: pip install, calibrate, get a screen coordinate; no GPU.
- **Weak at:** Per-session calibration; head movement and lighting changes degrade it.
- **What people say:** One user asks whether EyeTrax exposes head pose, arguing that combining eye-in-head with head-in-world would improve gaze accuracy. The request is for head pose detection to be added to the API.
- **Links:** [Repo](https://github.com/ck-zhang/EyeTrax) · [Home](https://pypi.org/project/eyetrax/)
- **Discussion:** [1](https://github.com/ck-zhang/EyeTrax/issues/19)
- **Popularity:** 362 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “EyeTrax is a Python library that provides webcam-based eye tracking.” [source](https://github.com/ck-zhang/EyeTrax)
- **Discussions that name it:** [1](https://github.com/ck-zhang/EyeTrax/issues/17)

### Gaze-LLE

**neural-model** · by University of Michigan / Georgia Tech · frozen DINOv2 encoder plus small decoder params · memory need unknown · runs on nvidia, cpu · licence: MIT · released 2024-12 · active

- **What it does:** Gaze target estimation: given an image and a person's head box, predicts where in the scene that person is looking, using a frozen large pre-trained image encoder and a light decoder.
- **Good at:** Social-scene analysis (who looks at what) with a small trainable part; CVPR 2025 highlight with MIT code.
- **Weak at:** Not a screen-point tracker and not meant for live cursor control; the encoder choice sets the memory cost.
- **Research note (no link, unverified):** No forum threads read; mostly cited from the paper and repo.
- **Links:** [Repo](https://github.com/fkryan/gazelle) · [Paper](https://arxiv.org/abs/2412.09586)
- **Popularity:** 885 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “This is the official implementation for Gaze-LLE, a transformer approach for estimating gaze targets that leverages the power of pretrained visual foundation models.” “Gaze-LLE provides a streamlined gaze architecture that learns only a lightweight gaze decoder on top of a frozen, pretrained visual encoder (DINOv2).” [source](https://github.com/fkryan/gazelle)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Gaze-LLE is set up for multi-person inference (e.g. for a single image, Gaze-LLE encodes the scene only once and then uses the features to predict the gaze of multiple people in the image).” [source](https://github.com/fkryan/gazelle)
- **Discussions that name it:** [1](https://github.com/fkryan/gazelle/issues/3) · [2](https://github.com/fkryan/gazelle/issues/4)

### GazeAnywhere

**neural-model** · by IrohXu · 889M (F32 weights, 7.1 GB; fp16 about 3.6 GB) params · needs about 3.6 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: custom "gazeanywhere" licence (gated; read the LICENSE file) · released 2025-11 · active

- **What it does:** Large gaze-estimation backbone with custom Transformers code aimed at generalising across datasets.
- **Good at:** Cross-dataset gaze features for research.
- **Weak at:** Gated download, custom licence, heavy for a gaze model; card has no prose.
- **What people say:** Only 4 likes and 15 downloads at time of reading, so little real-world feedback.
- **Links:** [Hugging Face](https://huggingface.co/IrohXu/GazeAnywhere)
- **Discussion:** [1](https://huggingface.co/IrohXu/GazeAnywhere)
- **Popularity:** 4 Hugging Face likes · 15 recent downloads · licence on record: other

### GazeFollower

**library** · by community (Gancheng Zhu) · needs about 0.5 GB of memory (estimate) · runs on cpu, browser · licence: CC-BY-NC-SA-4.0 (non-commercial) · released 2024-10 · active

- **What it does:** Pythonic webcam eye-tracking library with a newer browser version (GazeFollower2). Aimed at research experiments needing gaze points.
- **Good at:** Active development through December 2026 and a browser variant.
- **Weak at:** Non-commercial licence.
- **Research note (no link, unverified):** No forum feedback read.
- **Links:** [Repo](https://github.com/GanchengZhu/GazeFollower)
- **Popularity:** 44 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “GazeFollower is a powerful and easy-to-use gaze tracking system designed specifically for use with web cameras.” [source](https://github.com/GanchengZhu/GazeFollower)

### GazeInception-Lite

**neural-model** · by community (BcantCode) · tiny Gated Inception CNN params · needs about 50 MB of memory (estimate) · runs on phone, cpu · licence: MIT · released 2026-04 · active

- **What it does:** TFLite model (float16 and int8) estimating where on a phone screen you are looking, with single-eye and dual-eye variants trained with low-light and glasses augmentation.
- **Good at:** Very small phone-ready files.
- **Weak at:** Single-author project; accuracy claims are the author's own.
- **Research note (no link, unverified):** No third-party reports read.
- **Links:** [Hugging Face](https://huggingface.co/BcantCode/GazeInceptionLite)
- **Popularity:** 1 Hugging Face likes · 160 recent downloads · licence on record: mit
- **When to use it, from the project's page** (picked by a model, not rewritten): “Lightweight TFLite model that estimates where you're looking on a mobile phone screen.” [source](https://huggingface.co/BcantCode/GazeInceptionLite)

### GazeMoE

**neural-model** · by zdai257 · DINOv2-large backbone plus small mixture-of-experts head (14.6 MB checkpoint) params · needs about 1.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT · released 2026-02 · active

- **What it does:** Gaze-target estimation head (where in the scene a person looks) trained on GazeFollow on top of frozen DINOv2-large; cites arXiv 2603.06256.
- **Good at:** Scene-level gaze targets; checkpoint itself is tiny.
- **Weak at:** Needs the DINOv2-large backbone downloaded separately; almost no usage reports.
- **What people say:** No threads found.
- **Links:** [Hugging Face](https://huggingface.co/zdai257/GazeMoE)
- **Family** (as declared on Hugging Face): fine-tuned from [facebook/dinov2-large](https://huggingface.co/facebook/dinov2-large)
- **Discussion:** [1](https://huggingface.co/zdai257/GazeMoE)
- **Popularity:** 3 Hugging Face likes · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “GazeMoE is a lightweight gaze estimation model (14MB decoder) built on top of a frozen DINOv2 Vit-L/14 backbone.” “It uses a Mixture-of-Experts (MoE) transformer decoder to predict whether a person's gaze target is inside or outside the camera frame and generates a heatmap for the gaze location.” [source](https://huggingface.co/zdai257/GazeMoE)

### GazeTracking (antoinelame)

**classical-method** · by community · n/a (dlib landmarks plus pupil thresholding) params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2019-02 · maintained

- **What it does:** Python library that finds the pupil position and whether eyes are looking left, right, centre or blinking using classic computer vision and face landmarks.
- **Good at:** Dead simple and CPU-only; fine for blink and left/right detection demos.
- **Weak at:** Coarse; not a calibrated screen-point tracker; lighting sensitive.
- **What people say:** A user reports that pupil tracking follows the eyes only when the head moves, and that changing the contour index to -2 left no pupils detected.
- **Links:** [Repo](https://github.com/antoinelame/GazeTracking)
- **Discussion:** [1](https://github.com/antoinelame/GazeTracking/issues/12)
- **Popularity:** 2,652 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/antoinelame/GazeTracking/issues/51)

### L2CS-Gaze360 LiteRT (litert-community)

**neural-model** · by litert-community · L2CS ResNet fp16 params · needs about 0.1 GB of memory (estimate) · runs on phone, cpu, nvidia · licence: MIT · released 2026-06 · active

- **What it does:** 48 MB fp16 TFLite conversion of L2CS-Net trained on Gaze360, tagged for Android and GPU delegates.
- **Good at:** On-phone gaze direction from a face crop without PyTorch.
- **Weak at:** Needs an external face detector and crop; no model card prose.
- **What people say:** No threads found.
- **Links:** [Hugging Face](https://huggingface.co/litert-community/L2CS-Gaze360-LiteRT)
- **Discussion:** [1](https://huggingface.co/litert-community/L2CS-Gaze360-LiteRT)
- **Popularity:** 1 Hugging Face likes · 97 recent downloads · licence on record: mit

### L2CS-Net

**neural-model** · by Ahmednull (community, academic) · about 25M (ResNet-50 backbone) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, phone, browser · licence: MIT · released 2022-02 · maintained

- **What it does:** Predicts gaze yaw and pitch from a face image using two classification-style heads per angle. Official PyTorch code; ports exist for LiteRT, OpenVINO and ONNX, and a Gaze360 ResNet-50 checkpoint is the common default.
- **Good at:** A solid, widely copied baseline for in-the-wild gaze direction from a face crop; easy to run on a CPU or convert for mobile.
- **Weak at:** Gives a direction, not a screen point; you need a face detector in front and your own calibration. The repository has seen no commits since early 2024.
- **What people say:** Issues are mostly about training errors on MPIIGaze, why there are 15 MPIIGaze checkpoints, and a confusion over whether the demo swaps yaw and pitch. Many downstream projects (ptgaze, py-feat, LiteRT and OpenVINO ports) reuse it.
- **Links:** [Hugging Face](https://huggingface.co/litert-community/L2CS-Gaze360-LiteRT) · [Repo](https://github.com/Ahmednull/L2CS-Net)
- **Discussion:** [1](https://github.com/Ahmednull/L2CS-Net/issues/32) · [2](https://github.com/Ahmednull/L2CS-Net/issues/11)
- **Popularity:** 541 GitHub stars · 1 Hugging Face likes · 97 recent downloads · licence on record: mit

### MediaPipe Face Landmarker (iris and blendshapes)

**neural-model** · by Google · small TFLite bundle (size not stated on the page) params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser, nvidia · licence: Apache-2.0 (MediaPipe code; check the model bundle card) · released 2023 · active

- **What it does:** Face mesh with 478 landmarks, 52 blendshape scores (including eyeBlinkLeft and eyeBlinkRight) and an optional head-pose matrix, for Web, Android, iOS, Python and Flutter. Gaze and blink tools build geometry or regressors on top.
- **Good at:** Fast, cross-platform front end for webcam eye tracking, blink detection and head pose; the usual first stage in hobby gaze projects.
- **Weak at:** It is not a calibrated gaze model; accuracy depends on your own mapping; blendshape left/right is mirrored for selfie input.
- **What people say:** Users build cursor-prediction and eye-tracking side projects on MediaPipe face landmarks. Reported friction includes a Python install failure, an ImportError on a Raspberry Pi, and difficulty linking the C++ examples into an existing Visual Studio project.
- **Links:** [Repo](https://github.com/google-ai-edge/mediapipe) · [Home](https://developers.google.com/edge/mediapipe/solutions/vision/face_landmarker)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44254276) · [2](https://github.com/google-ai-edge/mediapipe/issues/3130) · [3](https://github.com/google-ai-edge/mediapipe/issues/1162)
- **Popularity:** 37,998 GitHub stars · licence on record: Apache-2.0

### MobileGaze

**neural-model** · by community (yakhyo) · ResNet / MobileNet / MobileOne variants (small) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2024-08 · active

- **What it does:** Real-time gaze estimation with pre-trained ResNet, MobileNet and MobileOne backbones, ONNX export and a webcam demo, built on a face detector from the same author.
- **Good at:** Lightweight real-time inference on laptops and edge boxes; actively updated as of late 2026.
- **Weak at:** Still direction-only; users report hard-to-reproduce training data prep and slow ONNX paths on Apple Silicon.
- **What people say:** Users ask for even lighter models (around 1-2 MB), for ONNX conversion help, and report slow performance on Apple Silicon because ONNX Runtime falls back to CPU.
- **Links:** [Repo](https://github.com/yakhyo/gaze-estimation)
- **Discussion:** [1](https://github.com/yakhyo/gaze-estimation/issues/24) · [2](https://github.com/yakhyo/gaze-estimation/issues/27)
- **Popularity:** 225 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “This project aims to perform gaze estimation using several deep learning models like ResNet, MobileNet v2, and MobileOne.” [source](https://github.com/yakhyo/gaze-estimation)

### OpenFace 2.2 and 3.0

**neural-model** · by Carnegie Mellon MultiComp Lab · several models (landmarks, AUs, gaze, emotion) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: CMU academic or non-profit non-commercial research licence · released 2016 · maintained

- **What it does:** Facial behaviour toolkit that includes landmark detection, head pose, action units and eye-gaze direction. OpenFace 3.0 is the 2025 PyTorch rewrite with RetinaFace detection and emotion recognition.
- **Good at:** All-in-one face analysis for research; widely cited baseline.
- **Weak at:** Licence forbids commercial use; the 2.2 line has had no commits since mid-2024.
- **What people say:** Users report build and integration friction with OpenFace, including a make error on Ubuntu 14.04, trouble loading the Windows binaries into Visual Studio, and porting to ARM. One user asked whether it could run on Android given its memory use.
- **Links:** [Repo](https://github.com/TadasBaltrusaitis/OpenFace) · [Paper](https://arxiv.org/abs/2506.02891)
- **Discussion:** [1](https://github.com/TadasBaltrusaitis/OpenFace/issues/1079) · [2](https://github.com/TadasBaltrusaitis/OpenFace/issues/457) · [3](https://github.com/TadasBaltrusaitis/OpenFace/issues/231) · [4](https://github.com/TadasBaltrusaitis/OpenFace/issues/9)
- **Popularity:** 7,807 GitHub stars
- **Discussions that name it:** [1](https://github.com/TadasBaltrusaitis/OpenFace/issues/409) · [2](https://github.com/TadasBaltrusaitis/OpenFace/pull/451)

### OptiKey

**tool-app** · by community (OptiKey project) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2014-07 · maintained

- **What it does:** Free on-screen keyboard and computer-control app for people with motor neuron disease, designed to be driven by an eye tracker.
- **Good at:** A real assistive end user for gaze input on Windows; works with low-cost trackers.
- **Weak at:** Windows-focused; needs a tracker or mouse substitute, it does not estimate gaze itself.
- **What people say:** A Hacker News post introduced it as free, open-source eye-tracking software for ALS users; it remains the usual open target app for gaze input.
- **Links:** [Repo](https://github.com/OptiKey/OptiKey) · [Home](http://www.optikey.org)
- **Discussion:** [1](https://news.ycombinator.com/item?id=10200016)
- **Popularity:** 4,434 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “OptiKey is an on-screen keyboard that is designed to help Motor Neuron Disease (MND) patients interact with Windows computers.” “When used with an eye-tracking device, OptiKey's on-screen keyboard allows MND patients to complete tasks, such as email composition, using only their eyes.” [source](https://github.com/OptiKey/OptiKey)
- **When to use it, from the project's page** (picked by a model, not rewritten): “When used with an eye-tracking device, OptiKey's on-screen keyboard allows MND patients to complete tasks, such as email composition, using only their eyes.” [source](https://github.com/OptiKey/OptiKey)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=37279287) · [2](https://news.ycombinator.com/item?id=32712293) · [3](https://news.ycombinator.com/item?id=32711398)

### ptgaze (pytorch_mpiigaze_demo)

**library** · by community (hysts) · ResNet and LeNet-style models params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2020-03 · maintained

- **What it does:** Demo package bundling MPIIGaze, MPIIFaceGaze and ETH-XGaze gaze models behind one webcam demo, published on PyPI.
- **Good at:** Quick way to compare older gaze models on your own webcam.
- **Weak at:** Models are older than UniGaze or L2CS-Gaze360 defaults.
- **What people say:** Users get wrong results when projecting ptgaze gaze vectors onto a screen, and one says the 2D gaze vectors are inaccurate after mirror-based calibration. Other reports cover Colab X server errors and inputs limited to .mp4 or .avi.
- **Links:** [Repo](https://github.com/hysts/pytorch_mpiigaze_demo)
- **Discussion:** [1](https://github.com/hysts/pytorch_mpiigaze_demo/issues/11) · [2](https://github.com/hysts/pytorch_mpiigaze_demo/issues/19) · [3](https://github.com/hysts/pytorch_mpiigaze_demo/issues/10) · [4](https://github.com/hysts/pytorch_mpiigaze_demo/issues/28)
- **Popularity:** 372 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/hysts/pytorch_mpiigaze_demo/issues/31)

### Pupil Core software

**tool-app** · by Pupil Labs · needs about 2 GB of memory (estimate) · runs on cpu · licence: LGPL-3.0 (software); hardware is sold separately · released 2013-08 · maintained

- **What it does:** Open-source eye-tracking platform in Python and C++ for head-mounted infrared eye cameras: pupil detection, calibration, recording and plugins.
- **Good at:** Research-grade, hackable gaze data when you have the hardware.
- **Weak at:** Not a webcam solution; needs the headset.
- **What people say:** On Hacker News, commenters describe eye trackers like this as research tools used for marketing, vehicle and sport studies, with price noted as a barrier.
- **Links:** [Repo](https://github.com/pupil-labs/pupil) · [Home](https://pupil-labs.com)
- **Discussion:** [1](https://news.ycombinator.com/item?id=29171416)
- **Popularity:** 1,756 GitHub stars · licence on record: LGPL-3.0
- **Discussions that name it:** [1](https://github.com/pupil-labs/pupil/pull/1268) · [2](https://github.com/pupil-labs/pupil/pull/1367) · [3](https://github.com/pupil-labs/pupil/pull/1334)

### Qualcomm AI Hub EyeGaze (EyeNet)

**neural-model** · by Qualcomm · small CNN on 96x160 grayscale eye images params · needs about 50 MB of memory (estimate) · runs on phone, npu · licence: BSD-3-Clause · released 2025-11 · active

- **What it does:** Pre-exported gaze pitch and yaw model from eye images, optimised for Qualcomm devices, based on the david-wb gaze-estimation EyeNet.
- **Good at:** On-device NPU deployment on Snapdragon phones.
- **Weak at:** Needs eye crops and a separate face pipeline; Qualcomm-targeted exports.
- **Research note (no link, unverified):** No forum feedback read.
- **Links:** [Hugging Face](https://huggingface.co/qualcomm/EyeGaze)
- **Popularity:** 2 Hugging Face likes · licence on record: bsd-3-clause
- **How it works, from the project's page** (picked by a model, not rewritten): “Predicts gaze direction (pitch, yaw) from 96x160 grayscale eye images using the EyeNet model.” [source](https://huggingface.co/qualcomm/EyeGaze)

### RT-GENE and RT-BENE

**neural-model** · by Imperial College Personal Robotics Lab · CNN ensembles params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: CC-BY-NC-SA-4.0 (non-commercial) · released 2018-10 · maintained

- **What it does:** Real-time gaze estimation from face and eye images and a separate blink estimator (RT-BENE), with ROS integration and open datasets.
- **Good at:** Gaze plus blink in one research package; datasets for training.
- **Weak at:** Non-commercial; ROS-oriented setup.
- **What people say:** Users have ported RT-BENE to PyTorch and report that RT-GENE standalone works on Windows for the bundled examples. Reported problems include an ImportError when deploying the ROS package to a TIAGo robot and unclear meaning of the gaze and head-pose output values.
- **Links:** [Repo](https://github.com/Tobias-Fischer/rt_gene)
- **Discussion:** [1](https://github.com/Tobias-Fischer/rt_gene/pull/91) · [2](https://github.com/Tobias-Fischer/rt_gene/issues/104) · [3](https://github.com/Tobias-Fischer/rt_gene/issues/115) · [4](https://github.com/Tobias-Fischer/rt_gene/issues/81)
- **Popularity:** 446 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “RT-GENE estimates gaze direction from face and eye images in natural environments.” [source](https://github.com/Tobias-Fischer/rt_gene)

### UniFace

**library** · by yakhyo (community) · bundles MobileGaze ResNet-18/34/50, MobileNetV2, MobileOne-S0 params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT code (some pretrained weights carry other terms; check the licence page) · released 2025 · active

- **What it does:** Python face-analysis library on ONNX Runtime covering detection, landmarks, recognition, gaze, attributes and anti-spoofing in one install; gaze uses the MobileGaze models.
- **Good at:** One pip install gives face boxes plus gaze direction on CPU, Apple Silicon or CUDA.
- **Weak at:** Gaze is one of 15 tasks and gets less attention than detection and recognition; weights download on first use.
- **What people say:** Most-starred active repo under the GitHub gaze-estimation topic page I read.
- **Links:** [Repo](https://github.com/yakhyo/uniface)
- **Discussion:** [1](https://github.com/topics/gaze-estimation)
- **Popularity:** 2,362 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/yakhyo/uniface/issues/107) · [2](https://github.com/yakhyo/uniface/issues/70)

### UniGaze

**neural-model** · by University of Tokyo / TU Delft · ViT-B / ViT-L / ViT-H (MAE pre-trained) params · needs about 0.5 GB of memory (estimate) · runs on nvidia, cpu · licence: ModelGo Attribution-NonCommercial-ResponsibleAI 2.0 (non-commercial) · released 2024-11 · active

- **What it does:** Gaze estimation with vision transformers pre-trained by masked autoencoding on large face datasets so it generalises across cameras and people. Offers a pip package, joint-dataset checkpoints and an online demo Space.
- **Good at:** Cross-dataset generalisation and clean installation via pip; the base-size model is modest.
- **Weak at:** Non-commercial licence; the largest checkpoint is heavy; older timm and torch pins in the install instructions.
- **What people say:** A GitHub issue asks the authors to release the pre-trained UniGaze checkpoints on Hugging Face.
- **Links:** [Hugging Face](https://huggingface.co/UniGaze/UniGaze-models) · [Repo](https://github.com/ut-vision/UniGaze) · [Paper](https://arxiv.org/pdf/2502.02307)
- **Discussion:** [1](https://github.com/ut-vision/UniGaze/issues/1)
- **Popularity:** 76 GitHub stars · 3 Hugging Face likes · licence on record: other

### gaze-estimation-adas-0002 (OpenVINO Open Model Zoo)

**neural-model** · by Intel · small VGG-like CNN params · needs about 0.1 GB of memory (estimate) · runs on cpu, npu · licence: Apache-2.0 · released 2018-10 · stale

- **What it does:** Takes left-eye crop, right-eye crop and head-pose angles and outputs a 3D gaze vector. The Open Model Zoo is now in maintenance mode as a source of models.
- **Good at:** Tiny and fast on Intel CPUs and NPUs; clear input and output definitions.
- **Weak at:** Needs separate face, landmark and head-pose models; no longer a growing zoo.
- **Research note (no link, unverified):** No recent discussion read.
- **Links:** [Repo](https://github.com/openvinotoolkit/open_model_zoo)
- **Popularity:** 4,446 GitHub stars · licence on record: Apache-2.0

### WebGazer.js

**library** · by Brown University · n/a (JS regression over eye patches) params · needs about 0.2 GB of memory (estimate) · runs on browser · licence: GPL-3.0-or-later · released 2016-02 · stale

- **What it does:** In-browser webcam eye tracking that learns from clicks and cursor movement. The repo states it is still functional but, as of 24 Feb 2026, official maintenance has ended and updates are not guaranteed.
- **Good at:** No install, runs in any web page, long list of research uses.
- **Weak at:** Accuracy and speed limits from running regression in JavaScript; maintenance ended; GPL licence.
- **What people say:** The author of GazeFilter said on Hacker News that WebGazer did not meet his needs because its computation is entirely in JavaScript and performance was lacking, so he built a replacement.
- **Links:** [Repo](https://github.com/brownhci/WebGazer) · [Home](https://webgazer.cs.brown.edu)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42117064)
- **Popularity:** 3,923 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “WebGazer.js is an eye tracking library that uses common webcams to infer the eye-gaze locations of web visitors on a page in real time.” [source](https://github.com/brownhci/WebGazer)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=23183533) · [2](https://news.ycombinator.com/item?id=23863669)

## Where to watch

- github.com/cvlab-uob/Awesome-Gaze-Estimation
- GazeHub (yihuacheng) and gaze datasets: Gaze360, ETH-XGaze, MPIIFaceGaze
- ut-vision (UniGaze) and Pupil Labs repos
- Google AI Edge MediaPipe releases
- r/EyeTracking and r/ALS accessibility threads
