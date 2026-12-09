# Face liveness / anti-spoofing

*Family: [Security & ops](README.md) · 11 entries · maturity: mature · researched 2026-12-02*

Decides whether a face in front of a camera is a live person rather than a printed photo, a screen replay or a mask.

**Uses:** face login and unlock; e-KYC and attendance systems; door and kiosk access; protecting face-recognition pipelines

## State of play

Open options are small CNN classifiers from 2019-2021 research, most importantly Minivision's Silent-Face-Anti-Spoofing (MiniFASNet), which is reused by DeepFace, UniFace, LiteRT and ONNX ports. They are tiny (a couple of MB) and run on a phone, but they are trained on print and replay attacks and users complain that they are easy to fool at close range. Active alternatives are challenge-response methods (blink or head-turn using landmarks), temporal and rPPG pulse methods from research code, and permissively licensed small CNN training pipelines. Production-grade 3D and injection-attack defence is commercial; many GitHub repos titled liveness SDK are proprietary, so they were left out. Dataset licences, especially CelebA-Spoof, are a trap for commercial reuse.

## What's still missing

No open, permissively licensed model handles replay with screens, 3D masks or injection of virtual cameras; training datasets such as CelebA-Spoof carry research terms. Passive liveness is mostly 2019-2021 research code.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [DeepFace anti-spoofing](#deepface-anti-spoofing) | library | 1 GB | ≤16 GB | cpu, nvidia | MIT (inherits licences of its models and datasets) | active |
| [face-antispoof-onnx (MiniFAS)](#face-antispoof-onnx-minifas) | neural-model | 50 MB | ≤16 GB | cpu, phone | Apache-2.0 | active |
| [Landmark-based challenge-response (MediaPipe)](#landmark-based-challenge-response-mediapipe) | classical-method | 0.1 GB | ≤16 GB | cpu, phone, browser | Apache-2.0 (MediaPipe) | active |
| [Silent-Face LiteRT port](#silent-face-litert-port) | neural-model | 0.1 GB | ≤16 GB | phone, browser, cpu, npu | Apache-2.0 | active |
| [UniFace](#uniface) | library | 0.3 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [dinov2_Liveness_detection](#dinov2_liveness_detection) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia | not stated on the Hub | stale |
| [FeatherNets](#feathernets) | neural-model | 50 MB | ≤16 GB | cpu, phone | no SPDX id on GitHub; check before reuse | stale |
| [light-weight-face-anti-spoofing](#light-weight-face-anti-spoofing) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [rPPG pulse-signal methods (pyVHR)](#rppg-pulse-signal-methods-pyvhr) | classical-method | 0.5 GB | ≤16 GB | cpu | GPL-3.0 | stale |
| [Silent-Face-Anti-Spoofing (MiniFASNet)](#silent-face-anti-spoofing-minifasnet) | neural-model | 0.1 GB | ≤16 GB | cpu, phone | Apache-2.0 | stale |
| [Zeusee Face-Anti-spoofing](#zeusee-face-anti-spoofing) | classical-method | 0.1 GB | ≤16 GB | cpu, phone | Apache-2.0 | stale |

## Entries

### DeepFace anti-spoofing

**library** · by community (Sefik Serengil) · MiniFASNet weights params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT (inherits licences of its models and datasets) · released 2020-02 · active

- **What it does:** A flag in DeepFace (anti_spoofing=True) that runs a FasNet check during face extraction and analysis, using the Silent-Face weights.
- **Good at:** One switch added to a library many people already use.
- **Weak at:** The README warns that licence types inherit from the underlying models and training data.
- **Research note (no link, unverified):** The README itself says to check licences for production use.
- **Links:** [Repo](https://github.com/serengil/deepface)
- **Popularity:** 23,768 GitHub stars · licence on record: MIT

### face-antispoof-onnx (MiniFAS)

**neural-model** · by Facenox · under 1M params · needs about 50 MB of memory (estimate) · runs on cpu, phone · licence: Apache-2.0 · released 2025-12 · active

- **What it does:** A 600 KB quantized MiniFAS real versus spoof classifier on 128x128 input, validated on CelebA-Spoof, with an Arm64 benchmark workflow.
- **Good at:** Runs on very old CPUs; clear ONNX packaging.
- **Weak at:** Trained and tested on one dataset whose terms should be checked before commercial use; print and screen attacks only.
- **What people say:** Users want to convert the quantized model to pure INT8, removing its int64 and float32 tensors, and to deploy it on an ESP32-S3 EYE board.
- **Links:** [Repo](https://github.com/facenox/face-antispoof-onnx)
- **Discussion:** [1](https://github.com/facenox/face-antispoof-onnx/issues/10) · [2](https://github.com/facenox/face-antispoof-onnx/issues/8)
- **Popularity:** 286 GitHub stars · licence on record: Apache-2.0

### Landmark-based challenge-response (MediaPipe)

**classical-method** · by Google AI Edge; community recipes · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser · licence: Apache-2.0 (MediaPipe) · released 2019-06 · active

- **What it does:** Detect blink, mouth and head-turn from face landmarks to ask a user to perform a random action, a classic liveness method implemented in repos such as juan-csv's MIT-licensed liveness project.
- **Good at:** No spoof dataset needed; runs in the browser.
- **Weak at:** Defeated by replayed video or virtual cameras; annoying for users.
- **Links:** [Repo](https://github.com/google-ai-edge/mediapipe)
- **Popularity:** 37,998 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/google-ai-edge/mediapipe/issues/1325) · [2](https://github.com/google-ai-edge/mediapipe/issues/3130)

### Silent-Face LiteRT port

**neural-model** · by litert-community · about 0.4M params · needs about 0.1 GB of memory (estimate) · runs on phone, browser, cpu, npu · licence: Apache-2.0 · released 2026-07 · active

- **What it does:** MiniFASNetV2 converted to LiteRT so it runs on phone GPUs, a Raspberry Pi 5 and WebGPU in the browser.
- **Good at:** Ready-to-use mobile and web build of the standard model.
- **Weak at:** Inherits the original model's limits.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/litert-community/Silent-Face-Anti-Spoofing-LiteRT)
- **Popularity:** 2 Hugging Face likes · 23,350 recent downloads · licence on record: apache-2.0

### UniFace

**library** · by community (yakhyo) · MiniFASNet params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2024-11 · active

- **What it does:** Unified Python library for detection, landmarks, recognition, parsing, gaze and anti-spoofing with a MiniFASNet liveness model.
- **Good at:** One library for the whole face pipeline.
- **Weak at:** Same MiniFASNet limits.
- **Links:** [Repo](https://github.com/yakhyo/uniface)
- **Popularity:** 2,362 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/yakhyo/uniface/issues/107)

### dinov2_Liveness_detection

**neural-model** · by nguyenkhoa · 22M params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia · licence: not stated on the Hub · released 2025-01 · stale

- **What it does:** A DINOv2-small image classifier for live versus spoof on the Hub with several versions.
- **Good at:** Modern backbone, small.
- **Weak at:** No licence or card detail; low usage.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/nguyenkhoa/dinov2_Liveness_detection_v2.2.3)
- **Family** (as declared on Hugging Face): fine-tuned from [nguyenkhoa/dinov2_Liveness_detection_v2.2.2](https://huggingface.co/nguyenkhoa/dinov2_Liveness_detection_v2.2.2)
- **Popularity:** 2 Hugging Face likes · 126 recent downloads

### FeatherNets

**neural-model** · by community (CVPR 2019 competition entry) · 0.35M params · needs about 50 MB of memory (estimate) · runs on cpu, phone · licence: no SPDX id on GitHub; check before reuse · released 2019-03 · stale

- **What it does:** A tiny network that took third place in the CVPR 2019 multi-modal anti-spoofing challenge using depth and IR as well as RGB.
- **Good at:** Tiny; designed for depth and IR cameras.
- **Weak at:** Dated; licence unclear.
- **Links:** [Repo](https://github.com/SoftwareGift/FeatherNets_Face-Anti-spoofing-Attack-Detection-Challenge-CVPR2019)
- **Popularity:** 954 GitHub stars
- **Discussions that name it:** [1](https://github.com/SoftwareGift/FeatherNets_Face-Anti-spoofing-Attack-Detection-Challenge-CVPR2019/issues/72) · [2](https://github.com/SoftwareGift/FeatherNets_Face-Anti-spoofing-Attack-Detection-Challenge-CVPR2019/issues/36) · [3](https://github.com/SoftwareGift/FeatherNets_Face-Anti-spoofing-Attack-Detection-Challenge-CVPR2019/issues/12) · [4](https://github.com/SoftwareGift/FeatherNets_Face-Anti-spoofing-Attack-Detection-Challenge-CVPR2019/issues/5) · [5](https://github.com/SoftwareGift/FeatherNets_Face-Anti-spoofing-Attack-Detection-Challenge-CVPR2019/issues/2)

### light-weight-face-anti-spoofing

**neural-model** · by community (kprokofi) · MobileNetV3 class params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2020-07 · stale

- **What it does:** Training and evaluation pipeline with MobileNetV2 and V3 models for RGB-only anti-spoofing, trained on CelebA-Spoof and others, with webcam demo and ONNX export.
- **Good at:** Open training pipeline with regularisation methods and cross-domain focus.
- **Weak at:** Not updated since 2023.
- **Links:** [Repo](https://github.com/kprokofi/light-weight-face-anti-spoofing)
- **Popularity:** 193 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/kprokofi/light-weight-face-anti-spoofing/issues/13) · [2](https://github.com/kprokofi/light-weight-face-anti-spoofing/issues/43) · [3](https://github.com/kprokofi/light-weight-face-anti-spoofing/issues/12)

### rPPG pulse-signal methods (pyVHR)

**classical-method** · by PHUSE Lab · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2020-07 · stale

- **What it does:** Estimates heart rate from facial video colour changes, which printed photos and many screens lack, so it can serve as a liveness cue.
- **Good at:** A physiological signal that is hard for flat replays to fake.
- **Weak at:** Needs steady lighting and several seconds of video; research code and GPL.
- **Research note (no link, unverified):** Included as the main open non-appearance method.
- **Links:** [Repo](https://github.com/phuselab/pyVHR)
- **Popularity:** 600 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Package pyVHR (short for Python framework for Virtual Heart Rate) is a comprehensive framework for studying methods of pulse rate estimation relying on video, also known as remote photoplethysmography (rPPG).” [source](https://github.com/phuselab/pyVHR)
- **Discussions that name it:** [1](https://github.com/phuselab/pyVHR/issues/90) · [2](https://github.com/phuselab/pyVHR/issues/13) · [3](https://github.com/phuselab/pyVHR/issues/65) · [4](https://github.com/phuselab/pyVHR/issues/46) · [5](https://github.com/phuselab/pyVHR/issues/29)

### Silent-Face-Anti-Spoofing (MiniFASNet)

**neural-model** · by Minivision · about 0.4M (two small CNNs) params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone · licence: Apache-2.0 · released 2020-06 · stale

- **What it does:** Two tiny CNNs (MiniFASNetV2 and V1SE) that classify a face crop as live or spoof from an 80x80 image, with a Fourier-spectrum auxiliary during training; an Android APK exists.
- **Good at:** Extremely small and fast; the reference many ports build on.
- **Weak at:** Weak against close-up photos and phone screens; training code is hard to reproduce; last updated 2023.
- **What people say:** Users complain that a photo held close can still score real above 0.9 whatever threshold they set, and that nobody has reproduced training with their own data.
- **Links:** [Repo](https://github.com/minivision-ai/Silent-Face-Anti-Spoofing)
- **Discussion:** [1](https://github.com/minivision-ai/Silent-Face-Anti-Spoofing/issues/39) · [2](https://github.com/minivision-ai/Silent-Face-Anti-Spoofing/issues/100)
- **Popularity:** 1,860 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/minivision-ai/Silent-Face-Anti-Spoofing/issues/13) · [2](https://github.com/minivision-ai/Silent-Face-Anti-Spoofing/issues/17) · [3](https://github.com/minivision-ai/Silent-Face-Anti-Spoofing/issues/41) · [4](https://github.com/minivision-ai/Silent-Face-Anti-Spoofing/issues/12)

### Zeusee Face-Anti-spoofing

**classical-method** · by community (zeusees) · small CNN with cooperative actions params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone · licence: Apache-2.0 · released 2018-02 · stale

- **What it does:** Open source cooperative liveness check where the user performs prompted actions.
- **Good at:** Challenge-response is harder to defeat with static photos.
- **Weak at:** Dated; screen-replay of the actions can still work.
- **Links:** [Repo](https://github.com/zeusees/Zeusee-Face-Anti-spoofing)
- **Popularity:** 674 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/zeusees/Zeusee-Face-Anti-spoofing/issues/19) · [2](https://github.com/zeusees/Zeusee-Face-Anti-spoofing/issues/18) · [3](https://github.com/zeusees/Zeusee-Face-Anti-spoofing/issues/21) · [4](https://github.com/zeusees/Zeusee-Face-Anti-spoofing/issues/15) · [5](https://github.com/zeusees/Zeusee-Face-Anti-spoofing/issues/8)

## Where to watch

- github.com/RizhaoCai/Awesome-FAS
- github.com/ZitongYu/DeepFAS
- huggingface.co/litert-community
- r/computervision
