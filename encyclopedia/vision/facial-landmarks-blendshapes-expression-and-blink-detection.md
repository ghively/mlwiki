# Facial landmarks, blendshapes, expression and blink detection

*Family: [Vision](README.md) · 13 entries · maturity: mature · researched 2026-12-02*

Finds a face and returns dense landmarks, head pose, expression coefficients (blendshapes or action units) and eye state so that gaze, blinks, emotion or an avatar can be driven.

**Uses:** driver drowsiness and blink counting; VTuber and avatar face tracking; AR filters and virtual makeup; affective computing and user-study analysis; liveness and gaze-aware UI

## State of play

MediaPipe Face Landmarker is the practical default: 478 3D landmarks plus 52 ARKit-style blendshape scores and a head transformation matrix from a tiny model bundle that runs in a browser, on a phone or on CPU. For research on facial action units and emotion, OpenFace 2.x (non-commercial) is the long-standing reference, now joined by OpenFace 3.0, Py-Feat and LibreFace. Libraries such as UniFace bundle landmarks, gaze and face-state models behind one Python API. Blink and drowsiness detection is usually still the classic eye-aspect-ratio formula on top of any landmark model. Licensing of weights (iBUG, AffectNet and CelebA-derived training data) is the main trap for commercial use.

## What's still missing

No openly licensed model with MediaPipe-like blendshapes (ARKit 52) that also has permissive weights and training data you can inspect; the open AU models are mostly research-licensed. Robust blink detection for glasses, extreme angles and eyes-only IR cameras (driver monitoring) has no strong open model.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [dlib 68-point shape predictor](#dlib-68-point-shape-predictor) | classical-method | 0.2 GB | ≤16 GB | cpu, mcu | BSL-1.0 library; the 68-landmark model file is trained on iBUG 300-W (research terms, check before commercial use) | maintained |
| [EmotiEffLib (formerly HSEmotion)](#emotiefflib-formerly-hsemotion) | library | 0.2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [Eye Aspect Ratio (EAR) blink and drowsiness detection](#eye-aspect-ratio-ear-blink-and-drowsiness-detection) | classical-method | 10 MB | ≤16 GB | cpu, mcu, phone, browser | n/a (published formula, implementations are free) | maintained |
| [face-alignment (FAN)](#face-alignment-fan) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | BSD-3-Clause (check weights terms) | maintained |
| [LibreFace](#libreface) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | USC Research licence (non-commercial research; see LICENSE.rst) | active |
| [MediaPipe Face Landmarker](#mediapipe-face-landmarker) | neural-model | 50 MB | ≤16 GB | cpu, phone, browser, apple, nvidia | Apache-2.0 | active |
| [OpenFace 3.0](#openface-30) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | academic / non-profit non-commercial research only (CMU licence agreement) | maintained |
| [OpenSeeFace](#openseeface) | neural-model | 0.1 GB | ≤16 GB | cpu | BSD-2-Clause | maintained |
| [Py-Feat](#py-feat) | library | 1 GB | ≤16 GB | cpu, nvidia, apple | MIT code; pretrained weights, third-party code and datasets under separate terms | active |
| [UniFace](#uniface) | library | 0.5 GB | ≤16 GB | cpu, apple, nvidia | MIT code; some pretrained weights carry other licences | active |
| [3DDFA_V2](#3ddfa_v2) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia | MIT code (3DMM basis from BFM has its own terms) | stale |
| [OpenFace 2.x](#openface-2x) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | academic / non-profit non-commercial research only; commercial licence available from CMU | stale |
| [SMIRK / EMOCA (3D expression capture)](#smirk--emoca-3d-expression-capture) | neural-model | 2 GB | ≤16 GB | nvidia | SMIRK MIT code; EMOCA custom; both depend on FLAME model terms (non-commercial) | stale |

## Entries

### dlib 68-point shape predictor

**classical-method** · by Davis King (dlib) · ensemble of regression trees (~100 MB model file) params · needs about 0.2 GB of memory (estimate) · runs on cpu, mcu · licence: BSL-1.0 library; the 68-landmark model file is trained on iBUG 300-W (research terms, check before commercial use) · released 2014 · maintained

- **What it does:** Classic HOG face detector plus ensemble-of-regression-trees landmark model that gives 68 points; still the entry point for many blink and head-pose tutorials.
- **Good at:** Runs anywhere on CPU with a few lines of code; the 68-point layout makes eye-aspect-ratio blink code trivial.
- **Weak at:** Frontal faces only, jittery landmarks, no expression output; superseded by MediaPipe and ONNX models for new work.
- **Research note (no link, unverified):** Ubiquitous in drowsiness tutorials; people now recommend MediaPipe or similar when faces are not frontal.
- **Links:** [Repo](https://github.com/davisking/dlib)
- **Popularity:** 14,484 GitHub stars · licence on record: BSL-1.0

### EmotiEffLib (formerly HSEmotion)

**library** · by HSE University / sb-ai-lab · EfficientNet and MobileNet variants params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2021 · active

- **What it does:** Lightweight emotion and engagement recognition for photos and videos in Python and C++ with PyTorch and ONNX backends; predicts basic emotions and valence/arousal.
- **Good at:** Small, fast emotion recognition with an Apache-licensed library and a C++ implementation.
- **Weak at:** Models were trained on AffectNet, so use under that dataset's terms; emotion labels are a coarse proxy for real affect.
- **Research note (no link, unverified):** Used in many hobby and research pipelines as the easy emotion add-on; less discussion about accuracy than about integration.
- **Links:** [Repo](https://github.com/sb-ai-lab/EmotiEffLib)
- **Popularity:** 1,083 GitHub stars · licence on record: Apache-2.0

### Eye Aspect Ratio (EAR) blink and drowsiness detection

**classical-method** · by Soukupova and Cech (published method) · needs about 10 MB of memory (estimate) · runs on cpu, mcu, phone, browser · licence: n/a (published formula, implementations are free) · released 2016 · maintained

- **What it does:** Computes the ratio of eye height to width from six eye landmarks; a sustained drop below a threshold means a blink or closed eyes, and a long closure signals drowsiness (PERCLOS-style counting).
- **Good at:** Needs no extra model beyond any landmark detector; trivial to run in real time on cheap hardware.
- **Weak at:** Thresholds depend on the person, camera angle and landmark model; glasses and head tilt cause false alarms; can be improved with MediaPipe blendshape eyeBlink scores.
- **What people say:** Developers asking for blink triggers on MediaPipe web demos are pointed at landmark-based eye ratios, and liveness (blink-to-prove-human) use cases are common but spoofable.
- **Links:** [Paper](http://vision.fe.uni-lj.si/cvww2016/proceedings/papers/05.pdf)
- **Discussion:** [1](https://github.com/google-ai-edge/mediapipe/issues/2313)

### face-alignment (FAN)

**neural-model** · by Adrian Bulat · unknown params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-3-Clause (check weights terms) · released 2017 · maintained

- **What it does:** PyTorch library for 2D and 3D face landmark detection with the Face Alignment Network, using 68 points.
- **Good at:** Robust 68-point landmarks under pose variation with a one-line API.
- **Weak at:** Slower than MediaPipe or OpenSeeFace for live video; no expression outputs.
- **What people say:** A user wanted to plug in their own face detector and found that passing face_detector=None raises an error, so they asked for a way to pass boxes or cropped faces to get_landmarks.
- **Links:** [Repo](https://github.com/1adrianb/face-alignment)
- **Discussion:** [1](https://github.com/1adrianb/face-alignment/issues/163)
- **Popularity:** 7,551 GitHub stars · licence on record: BSD-3-Clause

### LibreFace

**neural-model** · by USC Institute for Creative Technologies · unknown params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: USC Research licence (non-commercial research; see LICENSE.rst) · released 2023 · active

- **What it does:** Open-source toolkit for facial action unit detection and intensity estimation plus facial expression recognition (WACV 2024; LibreFace 2.0 in FG 2026 trains with synthetic data).
- **Good at:** AU intensity and expression from a Python package built for research use.
- **Weak at:** Licence unclear from the repository metadata; modest community.
- **What people say:** A user reports that pip install of LibreFace 0.1.0 fails because it pins mediapipe==0.9.3, a version their index does not offer.
- **Links:** [Repo](https://github.com/ihp-lab/LibreFace)
- **Discussion:** [1](https://github.com/ihp-lab/LibreFace/issues/10)
- **Popularity:** 264 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “LibreFace is an open-source and comprehensive toolkit for accurate and real-time facial expression analysis with both CPU-only and GPU-acceleration versions.” “We propose to adaptively pre-train the vision encoders with various face datasets and then distillate them to a lightweight ResNet-18 and RepVGG models in a feature-wise matching manner.” [source](https://github.com/ihp-lab/LibreFace)

### MediaPipe Face Landmarker

**neural-model** · by Google · small (three tiny models: BlazeFace detector, landmark, blendshape) params · needs about 50 MB of memory (estimate) · runs on cpu, phone, browser, apple, nvidia · licence: Apache-2.0 · released 2023 · active

- **What it does:** Returns 478 3D face landmarks, 52 blendshape scores (when enabled) and an optional 4x4 facial transformation matrix for one or more faces, in image, video or livestream mode.
- **Good at:** Real-time expression and blink signals on phones and browsers; the standard choice for avatar driving and webcam apps.
- **Weak at:** Blendshape quality is not documented against other landmark models; temporal smoothing only applies when tracking a single face; install problems on Raspberry Pi and Windows are common.
- **What people say:** Users ask for documentation comparing the older FaceMesh landmarks with the Face Landmarker, and for how to get blink triggers (usually via eye landmark ratios). Maintainers often leave such questions to go stale.
- **Links:** [Repo](https://github.com/google-ai-edge/mediapipe) · [Home](https://developers.google.com/edge/mediapipe/solutions/vision/face_landmarker)
- **Discussion:** [1](https://github.com/google-ai-edge/mediapipe/issues/5129) · [2](https://github.com/google-ai-edge/mediapipe/issues/2313)
- **Popularity:** 37,998 GitHub stars · licence on record: Apache-2.0

### OpenFace 3.0

**neural-model** · by CMU MultiComp Lab · unknown params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: academic / non-profit non-commercial research only (CMU licence agreement) · released 2025 · maintained

- **What it does:** A PyTorch rewrite: RetinaFace detection, STAR landmarks, a multitask head for action-unit intensity and 8-class emotion, and a gaze (yaw and pitch) model.
- **Good at:** Python-native alternative to the C++ OpenFace with AU, emotion and gaze in one package.
- **Weak at:** Weights are downloaded separately; last push 2025-06; licence needs checking; small community.
- **What people say:** Users report that the demo scripts and the openface detect-video command crash or fail, and that installing from pip fails on Pillow. Others ask why only 8 action units are output when the DISFA dataset has 12.
- **Links:** [Repo](https://github.com/CMU-MultiComp-Lab/OpenFace-3.0)
- **Discussion:** [1](https://github.com/CMU-MultiComp-Lab/OpenFace-3.0/issues/17) · [2](https://github.com/CMU-MultiComp-Lab/OpenFace-3.0/issues/5) · [3](https://github.com/CMU-MultiComp-Lab/OpenFace-3.0/issues/13) · [4](https://github.com/CMU-MultiComp-Lab/OpenFace-3.0/issues/9)
- **Popularity:** 202 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “OpenFace is a comprehensive toolkit for facial feature extraction, supporting face landmark detection, action unit detection, emotion recognition, and gaze estimation.” “This package integrates models such as RetinaFace for face detection, STAR for landmark detection, and a multitask learning model for action unit, emotion, and gaze analysis.” [source](https://github.com/CMU-MultiComp-Lab/OpenFace-3.0)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Face Detection: Uses RetinaFace to detect faces in an image.” [source](https://github.com/CMU-MultiComp-Lab/OpenFace-3.0)

### OpenSeeFace

**neural-model** · by Emiliana (emilianavt) · MobileNetV3-based, four size tiers params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: BSD-2-Clause · released 2020 · maintained

- **What it does:** Realtime face and landmark tracking on CPU with ONNX Runtime at 30 to 60 fps for one face; the tracker behind VSeeFace avatars, with Unity sample and VMC protocol requests.
- **Good at:** Stability in low light and noisy webcams and across wide head poses (author says it is more stable than MediaPipe landmarks in adverse conditions).
- **Weak at:** Landmarks are close to iBUG 68 rather than the dense mesh; no blendshape model, expression is derived; Python 3.7-era scripts.
- **What people say:** Issue threads ask for training code and ways to rescale the network; VTuber users rely on it daily through VSeeFace.
- **Links:** [Repo](https://github.com/emilianavt/OpenSeeFace)
- **Discussion:** [1](https://github.com/emilianavt/OpenSeeFace/issues/1)
- **Popularity:** 2,118 GitHub stars · licence on record: BSD-2-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “This project implements a facial landmark detection model based on MobileNetV3.” [source](https://github.com/emilianavt/OpenSeeFace)

### Py-Feat

**library** · by Cosanlab (Dartmouth) · n/a (several detector models) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT code; pretrained weights, third-party code and datasets under separate terms · released 2021 · active

- **What it does:** Facial expression analysis toolbox that detects faces, landmarks, action units and emotions in images and video and provides analysis and plotting tools; Detectorv1 supports CPU, CUDA and Apple Metal.
- **Good at:** Research workflow (detect, analyse, visualise) in one Python package, with stated licence notices per model.
- **Weak at:** Weight and dataset permissions are split out and some are flagged as unresolved, so commercial use needs legal reading.
- **Research note (no link, unverified):** Popular in psychology and neuroscience labs; the README is unusually explicit that model weights and datasets have separate terms.
- **Links:** [Repo](https://github.com/cosanlab/py-feat)
- **Popularity:** 403 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “This package includes tools to detect faces, extract emotional facial expressions (e.g., happiness, sadness, anger), facial muscle movements (e.g., action units), and facial landmarks, from videos and images of faces, as well as methods to preprocess, analyze, and visualize FEX data.” [source](https://github.com/cosanlab/py-feat)

### UniFace

**library** · by Yakhyokhuja Valikhujaev (community) · n/a (bundles many ONNX models) params · needs about 0.5 GB of memory (estimate) · runs on cpu, apple, nvidia · licence: MIT code; some pretrained weights carry other licences · released 2024-11 · active

- **What it does:** Python face analysis library on ONNX Runtime: RetinaFace/SCRFD/YOLO detectors, 106-point, PIPNet and 468/478-point face-mesh landmarks, BiSeNet parsing, MobileGaze, MiniFASNet liveness, emotion, head pose, face-state (eyes, glasses, mask), tracking and anonymisation.
- **Good at:** One install for landmarks, gaze, parsing and recognition on CPU, Apple Silicon or CUDA; very active (daily pushes).
- **Weak at:** No blendshape output listed; check each weight licence before commercial use; GPU provider conflicts when both onnxruntime and onnxruntime-gpu are installed.
- **What people say:** Issues show the usual ONNX Runtime friction: GPU not detected when both onnxruntime packages are installed.
- **Links:** [Repo](https://github.com/yakhyo/uniface)
- **Discussion:** [1](https://github.com/yakhyo/uniface/issues/107) · [2](https://github.com/yakhyo/uniface/issues/77)
- **Popularity:** 2,362 GitHub stars · licence on record: MIT

### 3DDFA_V2

**neural-model** · by Jianzhu Guo (cleardusk) · MobileNet-based, a few million params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT code (3DMM basis from BFM has its own terms) · released 2020 · stale

- **What it does:** Fast 3D dense face alignment regressing 3DMM parameters; gives landmarks, pose and a mesh at video rate on CPU.
- **Good at:** Head pose and sparse and dense landmarks quickly on CPU.
- **Weak at:** Code unchanged since 2024-02; expression parameters are limited.
- **Research note (no link, unverified):** Often cited as the quick 3DMM option before MediaPipe became easy.
- **Links:** [Repo](https://github.com/cleardusk/3DDFA_V2)
- **Popularity:** 3,161 GitHub stars · licence on record: MIT
- **When not to use it, from the project's page** (picked by a model, not rewritten): “If the head pose > 90° or the motion is too fast, the alignment may fail.” [source](https://github.com/cleardusk/3DDFA_V2)

### OpenFace 2.x

**neural-model** · by Carnegie Mellon University (Tadas Baltrusaitis) · small CLNF/CE-CLM and CNN models params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: academic / non-profit non-commercial research only; commercial licence available from CMU · released 2016 · stale

- **What it does:** Toolkit for 2D and 3D facial landmarks, head pose, eye gaze and facial action unit detection from images, video and webcam.
- **Good at:** Action-unit intensity and gaze output that researchers can cite; runs on CPU.
- **Weak at:** C++ build pain (Visual Studio, old Ubuntu), non-commercial licence, last push 2024-06.
- **What people say:** Frequently asked whether it can be used commercially; the maintainer answers that a commercial licence is available from CMU. Many issues are build failures on current platforms.
- **Links:** [Repo](https://github.com/TadasBaltrusaitis/OpenFace)
- **Discussion:** [1](https://github.com/TadasBaltrusaitis/OpenFace/issues/113)
- **Popularity:** 7,807 GitHub stars

### SMIRK / EMOCA (3D expression capture)

**neural-model** · by Retsinas et al. (SMIRK); Max Planck (EMOCA) · unknown params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: SMIRK MIT code; EMOCA custom; both depend on FLAME model terms (non-commercial) · released 2022-2024 · stale

- **What it does:** Recovers FLAME 3D face meshes with expression and jaw pose from a single image, targeting emotionally accurate reconstruction (EMOCA) and fine expression (SMIRK).
- **Good at:** Subtle 3D expressions for animation and research.
- **Weak at:** FLAME licence restricts commercial use; GPU needed; code mostly unchanged since 2024.
- **Research note (no link, unverified):** Appears in research comparisons rather than forum threads.
- **Links:** [Repo](https://github.com/georgeretsi/smirk)
- **Popularity:** 405 GitHub stars · licence on record: MIT

## Where to watch

- google-ai-edge/mediapipe and mediapipe-samples
- yakhyo/uniface
- cosanlab/py-feat
- CMU-MultiComp-Lab/OpenFace-3.0
- VSeeFace / VTuber communities
- r/computervision and r/VirtualYoutubers
