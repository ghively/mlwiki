# Fall detection

*Family: [Tiny, TinyML & on-device](README.md) · 17 entries · maturity: unsolved · researched 2026-12-02*

Detects that a person has fallen, from a wearable accelerometer, a camera pose, a radar or Wi-Fi signal, and raises an alert.

**Uses:** elder care and assisted living; lone-worker safety; bathroom or bedroom monitoring without a camera; smart-home alerts

## State of play

There is no validated, permissively licensed, ready-to-flash fall model; what exists is a scatter of research and hobby projects in four families. Wearable IMU detectors are mostly threshold rules or small classifiers trained on datasets like SisFall. Camera systems run a pose model (OpenPifPaf, YOLO-pose, MoveNet) and add an LSTM or geometry rule, and several popular ones inherit AGPL terms. mmWave radar is the most promising privacy-friendly route and has cheap hardware (Seeed 60 GHz modules, open-hardware Stillpoint) but placement-sensitive firmware. Wi-Fi CSI sensing on ESP32 boards has many repos but practitioners report it cannot reliably separate a fall from lying down. Real-world false alarms and missed falls on older adults remain the open problem.

## What's still missing

No open, validated fall model that is permissively licensed and tested on real older adults. No pretrained IMU fall model with a clean licence on Hugging Face (the downloaded ones are camera YOLO fine-tunes under AGPL). No ST or Edge Impulse reference fall model I could verify. No shared field benchmark for false alarms.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [csi-pose (Wi-Fi CSI pose with rule-based fall detection)](#csi-pose-wi-fi-csi-pose-with-rule-based-fall-detection) | neural-model | 0.3 GB | ≤16 GB | cpu, mcu | MIT | active |
| [FallLab v2.1 (dual ESP32-S3 Wi-Fi CSI fall detector)](#falllab-v21-dual-esp32-s3-wi-fi-csi-fall-detector) | tool-app | 0.1 GB | ≤16 GB | mcu, cpu | MIT | active |
| [Human Fall Detection (YOLO11 fine-tune)](#human-fall-detection-yolo11-fine-tune) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | AGPL-3.0 | maintained |
| [HumanFallDetection (OpenPifPaf + LSTM)](#humanfalldetection-openpifpaf--lstm) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | MIT repo, but depends on OpenPifPaf which is AGPL-3.0 or later | maintained |
| [Kisum fall-detection prototype (Wi-Fi CSI + 60 GHz fusion)](#kisum-fall-detection-prototype-wi-fi-csi--60-ghz-fusion) | tool-app | 0.1 GB | ≤16 GB | mcu, cpu | MIT | maintained |
| [MAFN (mmWave radar + wearable IMU fusion)](#mafn-mmwave-radar--wearable-imu-fusion) | neural-model | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [MediaPipe Pose Landmarker (BlazePose)](#mediapipe-pose-landmarker-blazepose) | neural-model | 50 MB | ≤16 GB | phone, browser, cpu, npu | Apache-2.0 | active |
| [MMWave radar multi-human tracking and fall detection](#mmwave-radar-multi-human-tracking-and-fall-detection) | neural-model | 0.5 GB | ≤16 GB | cpu | MIT | maintained |
| [RTMPose / MMPose](#rtmpose--mmpose) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, phone | Apache-2.0 | maintained |
| [RuView (WiFi sensing platform)](#ruview-wifi-sensing-platform) | tool-app | ? | ? | cpu, mcu | MIT | active |
| [Seeed 60 GHz mmWave fall-detection modules (MR60FDA1, MR60FDA2) with ESPHome](#seeed-60-ghz-mmwave-fall-detection-modules-mr60fda1-mr60fda2-with-esphome) | tool-app | 0 MB | ≤16 GB | mcu | commercial hardware with closed on-module firmware; community ESPHome integrations have varied or no licences | active |
| [SisFall-style classical ML (SVM, random forest, XGBoost)](#sisfall-style-classical-ml-svm-random-forest-xgboost) | classical-method | 0.1 GB | ≤16 GB | cpu, mcu | varies; most example repos have no licence | maintained |
| [ST MoveNet and YOLOv8n-pose (STM32 zoo pose backbones)](#st-movenet-and-yolov8n-pose-stm32-zoo-pose-backbones) | neural-model | 50 MB | ≤16 GB | mcu, npu | ST custom licence (shown as 'other' on Hugging Face) | active |
| [WiSense (Wi-Fi CSI presence, falls, breathing)](#wisense-wi-fi-csi-presence-falls-breathing) | library | 0.2 GB | ≤16 GB | cpu | MIT | active |
| [mmFall (4D mmWave radar + variational RNN autoencoder)](#mmfall-4d-mmwave-radar--variational-rnn-autoencoder) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | no licence file detected | stale |
| [Threshold and posture heuristics (classical accelerometer)](#threshold-and-posture-heuristics-classical-accelerometer) | classical-method | 0 MB | ≤16 GB | mcu, phone, cpu | varies by repo; many have no licence | stale |
| [YOLOv8-pose rule-based fall detector (ncnn)](#yolov8-pose-rule-based-fall-detector-ncnn) | neural-model | 0.5 GB | ≤16 GB | cpu, phone | Apache-2.0 repo; the YOLOv8 pose weights it relies on are AGPL-3.0 from Ultralytics | stale |

## Entries

### csi-pose (Wi-Fi CSI pose with rule-based fall detection)

**neural-model** · by community (sel00000) · needs about 0.3 GB of memory (estimate) · runs on cpu, mcu · licence: MIT · released 2026 · active

- **What it does:** Estimates a 2D 18-joint skeleton from Wi-Fi CSI across six ESP32-S3 boards (3 by 3 link matrix), using a webcam pose model as teacher, then applies rules for falls.
- **Good at:** Camera needed only for training, not at inference.
- **Weak at:** Needs six boards and per-room training; a port of research hardware ideas.
- **What people say:** A GitHub user asked detailed questions about the project's experimental setup, hardware configuration and data collection process.
- **Links:** [Repo](https://github.com/sel00000/csi-pose)
- **Discussion:** [1](https://github.com/sel00000/csi-pose/issues/1)
- **Popularity:** 16 GitHub stars · licence on record: MIT

### FallLab v2.1 (dual ESP32-S3 Wi-Fi CSI fall detector)

**tool-app** · by community (TonyBucket) · needs about 0.1 GB of memory (estimate) · runs on mcu, cpu · licence: MIT · released 2026 · active

- **What it does:** Two ESP32-S3 boards stream about 100 Hz Wi-Fi CSI; a signal-processing chain and a three-phase state machine decide fall or not, with an optional YOLO11n-pose tool to auto-label training data.
- **Good at:** Fully open pipeline from firmware to kiosk, rule-based so easy to inspect.
- **Weak at:** Student science-fair project; no external validation.
- **Research note (no link, unverified):** No community discussion yet.
- **Links:** [Repo](https://github.com/TonyBucket/wifi-csi-falldetect)
- **Popularity:** 6 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Hệ thống phát hiện té ngã và giám sát hiện diện thụ động dùng sóng Wi-Fi 2,4 GHz trên hai vi điều khiển ESP32-S3.” [source](https://github.com/TonyBucket/wifi-csi-falldetect)

### Human Fall Detection (YOLO11 fine-tune)

**neural-model** · by community (melihuzunoglu) · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: AGPL-3.0 · released 2026-01 · maintained

- **What it does:** An Ultralytics YOLO11 detector fine-tuned to label people as fallen, sitting or standing at 640 by 640 input.
- **Good at:** One-file download and three clear classes; the most-downloaded fall model on Hugging Face (hundreds of downloads).
- **Weak at:** AGPL terms; per-frame detection with no temporal logic, so a person lying down on purpose looks like a fall.
- **Research note (no link, unverified):** No discussion threads exist on the model page; downloads suggest hobbyist use.
- **Links:** [Hugging Face](https://huggingface.co/melihuzunoglu/human-fall-detection)
- **Popularity:** 11 Hugging Face likes · 521 recent downloads · licence on record: agpl-3.0

### HumanFallDetection (OpenPifPaf + LSTM)

**neural-model** · by community (taufeeque9) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT repo, but depends on OpenPifPaf which is AGPL-3.0 or later · released 2020 · maintained

- **What it does:** Real-time multi-person, multi-camera fall detector: OpenPifPaf finds body keypoints, five spatial and temporal features are extracted, and an LSTM labels 'fall' or 'no fall'.
- **Good at:** A complete runnable camera pipeline with tracking across cameras.
- **Weak at:** AGPL dependency is a licence trap for products; needs a reasonably fast CPU or GPU and cameras that see the person.
- **What people say:** Users report no output on a sample video and a TypeError about the force_complete_pose argument after installing the requirements. One reported a very low frame rate on an M2 MacBook, and others asked for the training script and data and how to save detected falls to a file.
- **Links:** [Repo](https://github.com/taufeeque9/HumanFallDetection)
- **Discussion:** [1](https://github.com/taufeeque9/HumanFallDetection/issues/13) · [2](https://github.com/taufeeque9/HumanFallDetection/issues/6) · [3](https://github.com/taufeeque9/HumanFallDetection/issues/20) · [4](https://github.com/taufeeque9/HumanFallDetection/issues/9) · [5](https://github.com/taufeeque9/HumanFallDetection/issues/15)
- **Popularity:** 357 GitHub stars · licence on record: MIT

### Kisum fall-detection prototype (Wi-Fi CSI + 60 GHz fusion)

**tool-app** · by community (ki-sum) · needs about 0.1 GB of memory (estimate) · runs on mcu, cpu · licence: MIT · released 2026-07 · maintained

- **What it does:** A Python dashboard fusing two ESP32-C6 Wi-Fi CSI boards with Seeed MR60FDA2 and MR60BHA2 radar modules, published with an unusually candid lab notebook.
- **Good at:** A reality check: shows what worked and what did not for one home setup.
- **Weak at:** Explicitly one person, one home, one hardware set; not a validated study.
- **What people say:** The author's main finding is that single-antenna Wi-Fi CSI could not separate a fall from lying down or sitting still, and that Wi-Fi sensing is oversold.
- **Links:** [Repo](https://github.com/ki-sum/kisum-fall-detection)
- **Discussion:** [1](https://github.com/ki-sum/kisum-fall-detection)
- **Popularity:** licence on record: MIT

### MAFN (mmWave radar + wearable IMU fusion)

**neural-model** · by community (bursonz) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2026-06 · active

- **What it does:** A lightweight fusion network that does 12-class activity recognition and binary fall detection from radar point clouds, IMU, or both, with one checkpoint that tolerates a missing sensor.
- **Good at:** Graceful degradation when one modality drops out, small design.
- **Weak at:** Repo has model definition and evaluation only; training code and baselines are not included.
- **Research note (no link, unverified):** Too new for community discussion.
- **Links:** [Repo](https://github.com/bursonz/MAFN)
- **Popularity:** 1 GitHub stars · licence on record: MIT

### MediaPipe Pose Landmarker (BlazePose)

**neural-model** · by Google · about 3M (lite variant) params · needs about 50 MB of memory (estimate) · runs on phone, browser, cpu, npu · licence: Apache-2.0 · released 2020 · active

- **What it does:** On-device single-person body landmark tracking used as the front end for rule-based fall and posture checks.
- **Good at:** Real-time on phones, browsers and CPUs with no training.
- **Weak at:** Single person; falls need extra logic on top; occlusion and camera angle hurt.
- **What people say:** Users report install and import problems with MediaPipe, including pip not finding the package and a ModuleNotFoundError for mediapipe.python._framework_bindings on a Raspberry Pi 3. Others ask how to integrate its graphs into C++ Visual Studio or web projects.
- **Links:** [Repo](https://github.com/google-ai-edge/mediapipe)
- **Discussion:** [1](https://github.com/google-ai-edge/mediapipe/issues/1325) · [2](https://github.com/google-ai-edge/mediapipe/issues/3130) · [3](https://github.com/google-ai-edge/mediapipe/issues/1162) · [4](https://github.com/google-ai-edge/mediapipe/issues/2506)
- **Popularity:** 37,998 GitHub stars · licence on record: Apache-2.0

### MMWave radar multi-human tracking and fall detection

**neural-model** · by community (DarkSZChao) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released 2024 · maintained

- **What it does:** Companion code for a 2024 Sensors paper: tracks several people with mmWave radars and classifies body status including falls in real time.
- **Good at:** MIT-licensed, multi-person, and recently updated (late 2025).
- **Weak at:** Needs the paper's radar hardware setup; no pretrained plug-and-play model for other sensors.
- **What people say:** Users adapting the code to their own mmWave radars report ghost detections in the visualizer and ask how to set radar pos_offset and facing_angle values in the demo_3R configuration, and how point cloud density affects results.
- **Links:** [Repo](https://github.com/DarkSZChao/MMWave-radar-human-tracking-and-fall-detection)
- **Discussion:** [1](https://github.com/DarkSZChao/MMWave-radar-human-tracking-and-fall-detection/issues/2) · [2](https://github.com/DarkSZChao/MMWave-radar-human-tracking-and-fall-detection/issues/1) · [3](https://github.com/DarkSZChao/MMWave-radar-human-tracking-and-fall-detection/issues/3)
- **Popularity:** 84 GitHub stars · licence on record: MIT
- **When to use it, from the project's page** (picked by a model, not rewritten): “Real-Time Fall Detection: Accurately predicts and classifies human body statuses, including falls.” [source](https://github.com/DarkSZChao/MMWave-radar-human-tracking-and-fall-detection)

### RTMPose / MMPose

**neural-model** · by OpenMMLab · from about 3M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: Apache-2.0 · released 2023 · maintained

- **What it does:** Real-time pose estimation models (RTMPose, RTMO, RTMW whole-body) in the MMPose toolbox, often used for fall detectors on edge boxes.
- **Good at:** Fast multi-person pose at low compute; whole-body variants.
- **Weak at:** Last tagged release in view is v1.3.0 (January 2024); many open issues.
- **Research note (no link, unverified):** Stars around 8k and 310 open issues; a common alternative to YOLO-pose.
- **Links:** [Repo](https://github.com/open-mmlab/mmpose)
- **Popularity:** 8,106 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “MMPose is an open-source toolbox for pose estimation based on PyTorch.” [source](https://github.com/open-mmlab/mmpose)
- **When to use it, from the project's page** (picked by a model, not rewritten): “We support a wide spectrum of mainstream pose analysis tasks in current research community, including 2d multi-person human pose estimation, 2d hand pose estimation, 2d face landmark detection, 133 keypoint whole-body human pose estimation, 3d human mesh recovery, fashion landmark detection and animal pose estimation.” [source](https://github.com/open-mmlab/mmpose)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=35226619)

### RuView (WiFi sensing platform)

**tool-app** · by community (ruvnet) · memory need unknown · runs on cpu, mcu · licence: MIT · released 2025 · active

- **What it does:** A large project that markets 'seeing through walls with WiFi': presence, breathing, heart rate and movement from ordinary Wi-Fi signals with Home Assistant integrations.
- **Good at:** Very actively developed and heavily integrated with smart-home ecosystems.
- **Weak at:** Claims are broad; another experimenter writing up a prototype called Wi-Fi DensePose-style sensing oversold for fall detection.
- **What people say:** Treat the headline claims with caution; independent testing (see the Kisum notes) found Wi-Fi alone unreliable for falls.
- **Links:** [Repo](https://github.com/ruvnet/RuView)
- **Discussion:** [1](https://github.com/ki-sum/kisum-fall-detection)
- **Popularity:** 105,954 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47238371) · [2](https://news.ycombinator.com/item?id=48235950)

### Seeed 60 GHz mmWave fall-detection modules (MR60FDA1, MR60FDA2) with ESPHome

**tool-app** · by Seeed Studio · needs about 0 MB of memory (estimate) · runs on mcu · licence: commercial hardware with closed on-module firmware; community ESPHome integrations have varied or no licences · released 2022 · active

- **What it does:** Ready-made radar boards that report presence and fall events over a serial protocol and integrate with Home Assistant through ESPHome; a US$40-class module was posted to Hacker News in 2022 and an ESP32-C6 kit in 2024.
- **Good at:** The cheapest off-the-shelf privacy-preserving fall sensor path today.
- **Weak at:** Not an open model; the author of a popular ESPHome integration says the Seeed forums are full of threads about how fall detection depends on placement, angle and field of view. Power draw of about 500 mW drew criticism.
- **What people say:** Hacker News commenters liked the idea of replacing wearables with a wireless sensor but questioned the 500 mW draw and whether an accelerometer would be simpler. Home Assistant users repeatedly report placement sensitivity.
- **Links:** [Repo](https://github.com/DuncanIdahoCT/espresence-mr60fda1-mmwave-sensor) · [Home](https://www.seeedstudio.com/24GHz-mmWave-Radar-Sensor-Fall-Detection-Module-p-5268.html)
- **Discussion:** [1](https://news.ycombinator.com/item?id=30146374) · [2](https://news.ycombinator.com/item?id=41913821)
- **Popularity:** 13 GitHub stars

### SisFall-style classical ML (SVM, random forest, XGBoost)

**classical-method** · by community · needs about 0.1 GB of memory (estimate) · runs on cpu, mcu · licence: varies; most example repos have no licence · released 2018 · maintained

- **What it does:** Feature-based classifiers trained on public wearable fall datasets (SisFall; a wrist heart-rate plus IMU dataset called HIFD with 19 scenarios including falls, near-falls and daily activities).
- **Good at:** Small and interpretable; good for prototyping a wearable and for comparing against deep models.
- **Weak at:** Datasets are young-adult actors simulating falls, so real elderly performance is unknown; repos are unlicensed student projects.
- **Research note (no link, unverified):** Repos mostly report results on the dataset they were trained on; I found no independent field validation.
- **Links:** [Repo](https://github.com/MelihCan9/Fall_Detection-Sisfall) · [Home](https://github.com/nhoyh/HR_IMU_falldetection_dataset)
- **Popularity:** 9 GitHub stars

### ST MoveNet and YOLOv8n-pose (STM32 zoo pose backbones)

**neural-model** · by STMicroelectronics · needs about 50 MB of memory (estimate) · runs on mcu, npu · licence: ST custom licence (shown as 'other' on Hugging Face) · released 2024-12 · active

- **What it does:** Quantised pose estimation models packaged for ST's STM32 edge AI toolchain; they give you body keypoints on a camera-equipped STM32, but the fall logic is left to you.
- **Good at:** Gets a person-pose backbone onto a microcontroller-class NPU board.
- **Weak at:** No fall classifier is included; ST's licence terms apply.
- **What people say:** Users deploying the model zoo's models to STM32N6 boards report deployment errors, and one custom object detection model trained fine but did not detect anything from the camera. Another user could not get a pose model to overfit a 10-image training set.
- **Links:** [Hugging Face](https://huggingface.co/STMicroelectronics/movenet) · [Repo](https://github.com/STMicroelectronics/stm32ai-modelzoo-services) · [Home](https://edgeai.st.com/model-explorer/models)
- **Discussion:** [1](https://github.com/STMicroelectronics/stm32ai-modelzoo-services/issues/9) · [2](https://github.com/STMicroelectronics/stm32ai-modelzoo-services/issues/46) · [3](https://github.com/STMicroelectronics/stm32ai-modelzoo-services/issues/29)
- **Popularity:** 174 GitHub stars · 1 Hugging Face likes · licence on record: other

### WiSense (Wi-Fi CSI presence, falls, breathing)

**library** · by community (collabray) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2026 · active

- **What it does:** Python package for Wi-Fi channel-state-information sensing: presence, falls, breathing rate, coarse activity and occupant count, with a statistical (non-ML) path that needs no model file and no GPU.
- **Good at:** Camera-free sensing from cheap ESP32 CSI streams; honest about alpha status.
- **Weak at:** Version 0.1.0 alpha; fall accuracy in real homes is unproven.
- **What people say:** One experimenter who fused Wi-Fi CSI with a 60 GHz module concluded single-antenna CSI could not reliably tell a fall from lying down in bed or sitting still, so radar was needed.
- **Links:** [Repo](https://github.com/collabray/wisense)
- **Discussion:** [1](https://github.com/ki-sum/kisum-fall-detection)
- **Popularity:** 37 GitHub stars · licence on record: MIT

### mmFall (4D mmWave radar + variational RNN autoencoder)

**neural-model** · by radar-lab (research) · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: no licence file detected · released 2020 · stale

- **What it does:** Treats a fall as an anomaly in radar point-cloud motion: a hybrid variational RNN autoencoder scores how unlike normal movement the current body motion is.
- **Good at:** Trains on normal motion only, which avoids collecting scarce real fall data.
- **Weak at:** Research code last updated in 2022 and tied to a specific TI radar.
- **Research note (no link, unverified):** No forum threads read; the repo is mainly a paper companion.
- **Links:** [Repo](https://github.com/radar-lab/mmfall) · [Paper](https://arxiv.org/abs/2003.02386)
- **Popularity:** 156 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “In this paper, we propose mmFall - a novel fall detection system, which comprises of (i) the emerging millimeter-wave (mmWave) radar sensor to collect the human body’s point cloud along with the body centroid, and (ii) a Hybrid Variational RNN AutoEncoder (HVRAE) to compute the anomaly level of the body motion based on the acquired point cloud.” [source](https://github.com/radar-lab/mmfall)

### Threshold and posture heuristics (classical accelerometer)

**classical-method** · by community · needs about 0 MB of memory (estimate) · runs on mcu, phone, cpu · licence: varies by repo; many have no licence · released 2013 · stale

- **What it does:** The original approach: detect a free-fall dip, an impact spike and then stillness or a changed orientation in accelerometer magnitude, using fixed thresholds. Open Android and Arduino examples show the pattern.
- **Good at:** Runs on anything, no training data, explainable.
- **Weak at:** Sensitive to wear location; confuses sitting down hard, dropping the device and bed transfers with falls.
- **What people say:** On Hacker News, a commenter on a radar fall sensor asked whether an accelerometer would not simply suit fall detection better, which captures why wearables remain the default despite compliance problems.
- **Links:** [Repo](https://github.com/BharadwajS/Fall-detection-in-Android)
- **Discussion:** [1](https://news.ycombinator.com/item?id=30146374)
- **Popularity:** 48 GitHub stars

### YOLOv8-pose rule-based fall detector (ncnn)

**neural-model** · by community (zhahoi) · 3M-11M (YOLOv8 nano/small pose) params · needs about 0.5 GB of memory (estimate) · runs on cpu, phone · licence: Apache-2.0 repo; the YOLOv8 pose weights it relies on are AGPL-3.0 from Ultralytics · released 2024 · stale

- **What it does:** Uses YOLOv8-pose keypoints and geometric rules between body points to flag a fall, deployed with the ncnn runtime and a ByteTrack tracker.
- **Good at:** Light enough for edge CPUs and a clear, hackable rule layer on top of a pose model.
- **Weak at:** Rule thresholds are camera-angle dependent; the author notes they could not find a free pre-built fall model so built their own.
- **Research note (no link, unverified):** The author wrote that existing fall-detection resources they found were either paid or had dead links, which is a common complaint in this space.
- **Links:** [Repo](https://github.com/zhahoi/yolov8-pose-fall-detection)
- **Popularity:** 138 GitHub stars · licence on record: Apache-2.0

## Where to watch

- radar-lab (UCI) GitHub
- Home Assistant community and ESPHome Seeed/LD radar integrations
- Seeed Studio mmWave forums
- r/homeassistant
- SisFall, MobiAct and UP-Fall dataset updates
- IEEE Sensors Journal and Sensors (MDPI) papers on fall detection
