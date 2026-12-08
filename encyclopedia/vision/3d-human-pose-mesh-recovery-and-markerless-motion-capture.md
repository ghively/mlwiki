# 3D human pose, mesh recovery and markerless motion capture

*Family: [Vision](README.md) · 16 entries · maturity: moving-fast · researched 2026-12-02*

Recovers 3D joint positions, body meshes or full-body motion (including hands and sometimes face) from ordinary photos or video, without markers or suits.

**Uses:** indie game and film animation capture from phone video; sports and gait biomechanics with joint angles; clinical movement assessment; robot motion retargeting; VTuber and avatar driving

## State of play

Two worlds. Research-grade monocular models (SAM 3D Body from Meta in late 2025, NVIDIA GEM-X in 2026, GVHMR, WHAM, 4D-Humans, TokenHMR, NLF) produce meshes or SMPL-style parameters from a single camera, but weights often carry non-commercial or custom licences and the SMPL body model itself is non-commercial. Biomechanics toolchains (Pose2Sim, Sports2D, OpenCap, FreeMoCap) combine 2D detectors such as RTMPose with triangulation and OpenSim inverse kinematics and are open source and commercially usable. Real-time lightweight options (MediaPipe Pose) trade accuracy for speed. Hands, global trajectories under camera motion and occlusion remain the weak points.

## What's still missing

No fully permissive (Apache/MIT weights, commercial-safe body model) monocular video-to-motion model: SMPL is non-commercial, SAM 3D Body is gated under a custom licence, and GEM-X weights are under NVIDIA's model licence derived from SAM 3D Body. Real-time and CPU-friendly mesh recovery is also missing; most strong models assume an NVIDIA GPU.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [4D-Humans / HMR 2.0](#4d-humans--hmr-20) | neural-model | ? | ? | nvidia | MIT code; SMPL body model non-commercial | maintained |
| [FreeMoCap](#freemocap) | tool-app | 2 GB | ≤16 GB | cpu, nvidia | AGPL-3.0 | active |
| [GEM-X](#gem-x) | neural-model | ? | ? | nvidia | Code Apache-2.0; weights NVIDIA Open Model License | active |
| [GENMO / GEM (SMPL variant)](#genmo--gem-smpl-variant) | neural-model | ? | ? | nvidia | NVIDIA noncommercial terms for the SMPL variant (repo not auto-detected) | maintained |
| [GVHMR](#gvhmr) | neural-model | ? | ? | nvidia | non-commercial research and educational use only (ZJU licence; derivatives must be open source); also depends on SMPL terms | maintained |
| [MediaPipe Pose (BlazePose)](#mediapipe-pose-blazepose) | neural-model | 50 MB | ≤16 GB | cpu, phone, browser, apple, nvidia | Apache-2.0 | maintained |
| [MotionBERT](#motionbert) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [NLF (Neural Localizer Fields) / MeTRAbs](#nlf-neural-localizer-fields--metrabs) | neural-model | ? | ? | nvidia | MIT | active |
| [OpenCap (opencap-core)](#opencap-opencap-core) | library | ? | ? | nvidia, cpu | Apache-2.0 | active |
| [Pose2Sim](#pose2sim) | library | 2 GB | ≤16 GB | cpu, nvidia | BSD-3-Clause | active |
| [RTMPose / RTMW via rtmlib](#rtmpose--rtmw-via-rtmlib) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | maintained |
| [SAM 3D Body](#sam-3d-body) | neural-model | ? | ? | nvidia | SAM License (gated on Hugging Face; use restrictions); Momentum Human Rig is Apache-2.0 | active |
| [Sports2D](#sports2d) | library | 1 GB | ≤16 GB | cpu, nvidia | BSD-3-Clause | active |
| [TokenHMR](#tokenhmr) | neural-model | ? | ? | nvidia | Max Planck software licence for non-commercial scientific research | maintained |
| [OpenPose](#openpose) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | academic non-commercial (commercial licence from CMU) | superseded |
| [WHAM](#wham) | neural-model | ? | ? | nvidia | MIT code; SMPL model non-commercial | stale |

## Entries

### 4D-Humans / HMR 2.0

**neural-model** · by UC Berkeley (Goel et al.) · ~0.6B ViT-H params · memory need unknown · runs on nvidia · licence: MIT code; SMPL body model non-commercial · released 2023 · maintained

- **What it does:** Transformer-based mesh recovery with tracking (PHALP) for multiple people in video, outputting SMPL meshes.
- **Good at:** Multi-person tracking with meshes over time; used as a baseline and training-data generator for later models.
- **Weak at:** Superseded in single-image accuracy by SAM 3D Body; SMPL licence.
- **Research note (no link, unverified):** Compared directly against SAM 3D Body and NLF in Meta's qualitative figures, which indicates it remains the standard open reference.
- **Links:** [Repo](https://github.com/shubham-goel/4D-Humans)
- **Popularity:** 1,749 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/shubham-goel/4D-Humans/issues/33) · [2](https://github.com/shubham-goel/4D-Humans/issues/55) · [3](https://github.com/shubham-goel/4D-Humans/issues/21) · [4](https://github.com/shubham-goel/4D-Humans/issues/14) · [5](https://github.com/shubham-goel/4D-Humans/issues/140)

### FreeMoCap

**tool-app** · by FreeMoCap Foundation · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: AGPL-3.0 · released 2021 · active

- **What it does:** Free multi-camera motion capture app with a GUI: records from webcams, calibrates with a charuco board, tracks skeletons and exports to Blender.
- **Good at:** Approachable markerless mocap for artists and hobbyists with a GUI and Blender export.
- **Weak at:** Accuracy below biomechanics-grade pipelines; AGPL licence is copyleft.
- **Research note (no link, unverified):** Large GitHub following (over ten thousand stars) and very active development.
- **Links:** [Repo](https://github.com/freemocap/freemocap)
- **Popularity:** 10,960 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42006665) · [2](https://news.ycombinator.com/item?id=29435908)

### GEM-X

**neural-model** · by NVIDIA (NVlabs) · checkpoints ~3.5 GB body, 3.4 GB hand/ViTPose, 0.2 GB motion params · memory need unknown · runs on nvidia · licence: Code Apache-2.0; weights NVIDIA Open Model License · released 2026-03 · active

- **What it does:** Monocular body pose, hand pose and temporal body motion (camera-space and world-space) on the SOMA body model, with 77-joint output, BVH export and retargeting to a Unitree G1 humanoid.
- **Good at:** Video-to-animation with world-space trajectories; a commercially oriented licence (a rare thing for this class of model).
- **Weak at:** Model card says tested on an A100 80 GB; partial-body-out-of-frame tracking failures reported; weights are initialised from SAM 3D Body so its terms may also matter.
- **What people say:** Maintainers explain it uses SAM 3D Body only for image features and adds video motion; a developer asked whether shipped game animation derived from it is allowed and the licence relation to SAM 3D Body weights was still being clarified.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/GEM-X) · [Repo](https://github.com/NVlabs/GEM-X)
- **Discussion:** [1](https://github.com/NVlabs/GEM-X/issues/7) · [2](https://github.com/NVlabs/GEM-X/issues/32)
- **Popularity:** 681 GitHub stars · 45 Hugging Face likes · 60 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “Generalist Model for Human Motion (GEM) is a monocular video 3D human body pose estimation model developed by NVIDIA.” “GEM reconstructs full-body motion — including body and hands — from unconstrained video sequences with dynamic cameras, producing accurate per-frame 3D body pose and world-space global motion trajectories in SOMA (Unifying Parametric Human Body Models) format.” “The model outputs 77-joint poses using the SOMA parametric body model, recovering both local body kinematics and global motion trajectories from monocular video.” [source](https://huggingface.co/nvidia/GEM-X)

### GENMO / GEM (SMPL variant)

**neural-model** · by NVIDIA (NVlabs) · unknown params · memory need unknown · runs on nvidia · licence: NVIDIA noncommercial terms for the SMPL variant (repo not auto-detected) · released 2025-05 · maintained

- **What it does:** ICCV 2025 generalist human motion model that estimates motion from video and can also generate it, on the SMPL body model; the predecessor of GEM-X.
- **Good at:** Video motion estimation with global trajectories; ONNX and TensorRT demo acceleration added in 2025.
- **Weak at:** SMPL licence and NVIDIA noncommercial terms; hands and face are better in GEM-X.
- **Research note (no link, unverified):** Directed to GEM-X for hands and face; little independent discussion read.
- **Links:** [Repo](https://github.com/NVlabs/GENMO)
- **Popularity:** 549 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “GEM is a unified generative framework for human motion estimation and generation.” [source](https://github.com/NVlabs/GENMO)

### GVHMR

**neural-model** · by Zhejiang University (zju3dv) · unknown params · memory need unknown · runs on nvidia · licence: non-commercial research and educational use only (ZJU licence; derivatives must be open source); also depends on SMPL terms · released 2024 · maintained

- **What it does:** World-grounded human motion recovery from monocular video using gravity-view coordinates, outputting SMPL motion with global trajectory.
- **Good at:** Stable world-space body motion without a calibrated camera; commonly named by practitioners as a strong open baseline.
- **Weak at:** No hand tracking; SMPL licence limits commercial use.
- **What people say:** In a GEM-X thread a user calls GVHMR already quite good and says hands are the missing piece since GVHMR does not support them.
- **Links:** [Repo](https://github.com/zju3dv/GVHMR)
- **Discussion:** [1](https://github.com/NVlabs/GEM-X/issues/7)
- **Popularity:** 2,348 GitHub stars
- **Discussions that name it:** [1](https://github.com/zju3dv/GVHMR/issues/10) · [2](https://github.com/zju3dv/GVHMR/issues/9) · [3](https://github.com/zju3dv/GVHMR/issues/49)

### MediaPipe Pose (BlazePose)

**neural-model** · by Google · ~3M params · needs about 50 MB of memory (estimate) · runs on cpu, phone, browser, apple, nvidia · licence: Apache-2.0 · released 2020 · maintained

- **What it does:** Real-time single-person pose landmarks (33 points with approximate depth) designed for phones and browsers.
- **Good at:** Runs on a phone or in the browser at video rate; easy install; widely used in fitness apps and in FreeMoCap-style pipelines.
- **Weak at:** Single person; depth is relative, not metric; less accurate than RTMPose or SAM-class models for biomechanics.
- **What people say:** Hobbyists run MediaPipe pose in the browser for kids' motion games and like that it runs locally with nothing uploaded. Others doubt that a general body-pose estimator is accurate enough to judge exercise form.
- **Links:** [Repo](https://github.com/google-ai-edge/mediapipe) · [Home](https://ai.google.dev/edge/mediapipe)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49682478) · [2](https://news.ycombinator.com/item?id=43334727)
- **Popularity:** 37,998 GitHub stars · licence on record: Apache-2.0

### MotionBERT

**neural-model** · by Zhu et al. (Peking University / SenseTime) · unknown params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2023 · maintained

- **What it does:** Lifts 2D keypoint sequences to 3D skeleton motion with a pretrained motion encoder, also usable for action recognition and mesh recovery.
- **Good at:** Light 2D-to-3D lifting that bolts onto any 2D detector; permissive licence.
- **Weak at:** Depends on the quality of the 2D keypoints; skeleton only unless the mesh head is added.
- **What people say:** Users share 3D skeleton demos from MotionBERT and call the results impressive, and one says the output looks good in real-time visualisation. Common questions cover whether the Lite variant is fast enough for real-time use, how to map hip coordinates to world space, and the JSON input format for in-the-wild 2D keypoints.
- **Links:** [Repo](https://github.com/Walter0807/MotionBERT)
- **Discussion:** [1](https://github.com/Walter0807/MotionBERT/issues/31) · [2](https://github.com/Walter0807/MotionBERT/issues/29) · [3](https://github.com/Walter0807/MotionBERT/issues/28) · [4](https://github.com/Walter0807/MotionBERT/issues/16)
- **Popularity:** 1,469 GitHub stars · licence on record: Apache-2.0

### NLF (Neural Localizer Fields) / MeTRAbs

**neural-model** · by Istvan Sarandi (RWTH Aachen) · unknown params · memory need unknown · runs on nvidia · licence: MIT · released 2024 · active

- **What it does:** NeurIPS 2024 model estimating absolute 3D joint positions and SMPL parameters for arbitrary skeletons from RGB images; the successor to MeTRAbs.
- **Good at:** Absolute-scale 3D pose with flexible skeleton definitions, permissive MIT licence on the code.
- **Weak at:** Mesh output still ties into SMPL-family body models.
- **Research note (no link, unverified):** Named by Meta as a comparison baseline for SAM 3D Body; otherwise low-volume discussion.
- **Links:** [Repo](https://github.com/isarandi/nlf)
- **Popularity:** 470 GitHub stars · licence on record: MIT

### OpenCap (opencap-core)

**library** · by Stanford Neuromuscular Biomechanics Lab · memory need unknown · runs on nvidia, cpu · licence: Apache-2.0 · released 2022 · active

- **What it does:** Open pipeline behind the OpenCap smartphone mocap project: video from two or more phones to 3D kinematics and estimated dynamics via OpenSim.
- **Good at:** Clinical and sports biomechanics from smartphones with a validated workflow.
- **Weak at:** The usual workflow is a web service; running the core pipeline yourself needs more setup.
- **Research note (no link, unverified):** Used in research groups for accessible gait analysis; little casual hobbyist discussion.
- **Links:** [Repo](https://github.com/opencap-org/opencap-core)
- **Popularity:** 394 GitHub stars · licence on record: Apache-2.0

### Pose2Sim

**library** · by David Pagnon (community / INSA Lyon) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-3-Clause · released 2021 · active

- **What it does:** Multi-camera markerless kinematics: runs RTMPose (or custom) 2D detection, synchronises and calibrates cameras, triangulates, filters and feeds an OpenSim model for joint angles.
- **Good at:** Research-grade 3D joint angles from cheap cameras (phones, webcams, GoPros), multi-person support, fully local and GDPR-friendly.
- **Weak at:** Calibration and synchronisation take work; many support threads are about calibration and triangulation errors.
- **What people say:** The most-discussed threads are camera calibration failures and triangulation errors with empty arrays; the author is highly responsive in GitHub issues.
- **Links:** [Repo](https://github.com/perfanalytics/pose2sim) · [Home](https://perfanalytics.github.io/pose2sim/)
- **Discussion:** [1](https://github.com/perfanalytics/pose2sim/issues/39) · [2](https://github.com/perfanalytics/pose2sim/issues/108)
- **Popularity:** 910 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “Pose2Sim provides a workflow for 3D markerless kinematics (human or animal), as an alternative to traditional marker-based MoCap methods.” [source](https://github.com/perfanalytics/pose2sim)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Any combination of phones, webcams, or GoPros can be used with fully clothed subjects, so it is particularly adapted to the sports field, the doctor's office, or for outdoor 3D animation capture.” [source](https://github.com/perfanalytics/pose2sim)

### RTMPose / RTMW via rtmlib

**neural-model** · by OpenMMLab / community (rtmlib) · tiny to large (about 3M to 100M) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2023 · maintained

- **What it does:** Fast 2D whole-body pose models (body, feet, hands, face). rtmlib runs them with ONNX Runtime without installing the heavy mmpose stack.
- **Good at:** Real-time 2D keypoints on CPU or GPU; this is the detector inside Pose2Sim and Sports2D.
- **Weak at:** 2D only; mmpose itself has seen no push since 2025-08.
- **What people say:** rtmlib users ask whether the models can be used commercially and find the model zoo hard to browse. One contributor says the YOLOX and RTMDet detectors rtmlib relies on are dated and asks for RF-DETR to be added.
- **Links:** [Repo](https://github.com/Tau-J/rtmlib)
- **Discussion:** [1](https://github.com/Tau-J/rtmlib/issues/65) · [2](https://github.com/Tau-J/rtmlib/issues/36) · [3](https://github.com/Tau-J/rtmlib/issues/71)
- **Popularity:** 708 GitHub stars · licence on record: Apache-2.0

### SAM 3D Body

**neural-model** · by Meta Superintelligence Labs · checkpoints 1.7 GB (ViT-H) and 2.1 GB (DINOv3) params · memory need unknown · runs on nvidia · licence: SAM License (gated on Hugging Face; use restrictions); Momentum Human Rig is Apache-2.0 · released 2025-11 · active

- **What it does:** Promptable single-image full-body mesh recovery (body, feet and hands) on the Momentum Human Rig; accepts 2D keypoints and masks as prompts and a separate hand decoder.
- **Good at:** Robust per-frame body and hand reconstruction in difficult in-the-wild images; the encoder is reused by NVIDIA GEM-X.
- **Weak at:** Single frame only (no temporal smoothing or world-space motion); needs a detector and FOV estimator around it; detectron2 install is painful on Windows; licence is custom and gated.
- **What people say:** Users struggle with detectron2 and EGL on Windows and ask for Blender add-ons and MHR-to-SMPL-X conversion; practitioners treat it as the best single-image option and a base for video pipelines.
- **Links:** [Hugging Face](https://huggingface.co/facebook/sam-3d-body-dinov3) · [Repo](https://github.com/facebookresearch/sam-3d-body) · [Paper](https://arxiv.org/abs/2602.15989)
- **Discussion:** [1](https://github.com/facebookresearch/sam-3d-body/issues/58)
- **Popularity:** 3,789 GitHub stars · 2,281 Hugging Face likes · 25,805 recent downloads · licence on record: other

### Sports2D

**library** · by David Pagnon (community) · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-3-Clause · released 2023 · active

- **What it does:** Computes 2D keypoint trajectories and joint and segment angles from a single video or webcam, with optional OpenSim kinematics.
- **Good at:** Quick, free analysis of motion in the sagittal or frontal plane for sport and clinic use.
- **Weak at:** Only valid when movement stays in the image plane; angle accuracy limited by the pose model.
- **What people say:** Issues show confusion about angle differences between similar poses and first-run Colab errors; the README itself warns about the planar-motion limit.
- **Links:** [Repo](https://github.com/davidpagnon/Sports2D) · [Home](https://davidpagnon.github.io/Sports2D)
- **Discussion:** [1](https://github.com/davidpagnon/Sports2D/issues/31)
- **Popularity:** 362 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “Sports2D automatically computes 2D keypoint trajectories, as well as joint and segment angles from a single video or a webcam.” [source](https://github.com/davidpagnon/Sports2D)

### TokenHMR

**neural-model** · by Max Planck / Meshcapade (Dwivedi et al.) · unknown params · memory need unknown · runs on nvidia · licence: Max Planck software licence for non-commercial scientific research · released 2024 · maintained

- **What it does:** CVPR 2024 mesh recovery using a tokenized pose representation to reduce physically implausible poses.
- **Good at:** Plausible poses from single images.
- **Weak at:** Research-only licence terms.
- **Research note (no link, unverified):** Little community discussion read; appears in comparison tables.
- **Links:** [Repo](https://github.com/saidwivedi/TokenHMR)
- **Popularity:** 351 GitHub stars

### OpenPose

**neural-model** · by Carnegie Mellon (CMU Perceptual Computing Lab) · n/a (multi-stage CNN) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: academic non-commercial (commercial licence from CMU) · released 2017 · superseded

- **What it does:** The original real-time multi-person 2D keypoint detector (body, hands, face, feet) that started the open pose field; originally the front end of Pose2Sim.
- **Good at:** Historical baseline; huge back catalogue of tutorials.
- **Weak at:** Hard to build, non-commercial licence, no code push since 2024-08; replaced by RTMPose and others in current pipelines.
- **Research note (no link, unverified):** The Pose2Sim README itself notes it was swapped for RTMPose.
- **Links:** [Repo](https://github.com/CMU-Perceptual-Computing-Lab/openpose)
- **Popularity:** 34,631 GitHub stars

### WHAM

**neural-model** · by Yohan Shin et al. (academic) · unknown params · memory need unknown · runs on nvidia · licence: MIT code; SMPL model non-commercial · released 2023 · stale

- **What it does:** Estimates world-grounded SMPL motion with foot contact from video, combining 2D keypoints, image features and motion priors.
- **Good at:** Reasonable global trajectories and foot-ground contact in video.
- **Weak at:** Last code push 2024-04; superseded by GVHMR and GEM-style models on most comparisons people post.
- **Research note (no link, unverified):** Appears mainly as the earlier baseline other video mocap repos compare against.
- **Links:** [Repo](https://github.com/yohanshin/WHAM)
- **Popularity:** 1,184 GitHub stars · licence on record: MIT

## Where to watch

- facebookresearch/sam-3d-body and MHR
- NVlabs/GEM-X and SOMA-X
- perfanalytics/pose2sim and davidpagnon/Sports2D
- zju3dv/GVHMR
- r/computervision and r/gamedev (indie mocap threads)
- OpenSim community forum
- FreeMoCap Discord
