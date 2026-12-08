# 6-DoF object pose estimation (FoundationPose and similar)

*Family: [Robotics, games & simulation](README.md) · 11 entries · maturity: moving-fast · researched 2026-12-02*

Estimates the 3D position and orientation of known or novel objects from camera images and depth, so a robot knows exactly where something is.

**Uses:** Grasping known parts from a bin; Tracking a tool or object while a robot manipulates it; Augmented reality object anchoring; Calibration with fiducial markers

## State of play

The field moved from per-object trained networks (PoseCNN, DOPE) to model-based 'render-and-compare' foundation models that work on unseen objects given a CAD model or a few reference images (MegaPose, GigaPose, FoundationPose, SAM-6D). FoundationPose is the most widely deployed and NVIDIA ships an Isaac ROS node with TensorRT and ONNX weights. Classical methods (marker detection, PnP with RANSAC, ICP, point-pair features) are still the default for factory parts and fast tracking. Licensing matters: several leading research codes are non-commercial, though NVIDIA published FoundationPose weights under a commercial-friendly model licence.

## What's still missing

Pose methods are research-licensed more often than not; there is little permissive, actively maintained, one-install novel-object pose estimator.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [BOP toolkit](#bop-toolkit) | library | 0.5 GB | ≤16 GB | cpu | MIT | active |
| [Classical pose methods: AprilTag/ArUco markers, PnP with RANSAC, ICP, point-pair features](#classical-pose-methods-apriltagaruco-markers-pnp-with-ransac-icp-point-pair-features) | classical-method | 0.5 GB | ≤16 GB | cpu, phone, browser, mcu | Apache-2.0 (OpenCV), MIT (Open3D), BSD-2-Clause (AprilTag) | active |
| [DOPE (Deep Object Pose Estimation)](#dope-deep-object-pose-estimation) | neural-model | 2 GB | ≤16 GB | nvidia | NVIDIA Source Code License (non-commercial) | maintained |
| [FoundationPose](#foundationpose) | neural-model | 8 GB | ≤16 GB | nvidia | Research code under NVIDIA non-commercial licence; ONNX/TensorRT weights on HF under NVIDIA Open Model License (model card says ready for commercial use) | active |
| [Isaac ROS pose estimation (FoundationPose, DOPE, CenterPose nodes)](#isaac-ros-pose-estimation-foundationpose-dope-centerpose-nodes) | library | 8 GB | ≤16 GB | nvidia | Apache-2.0 (nodes); model weights under their own NVIDIA licences | active |
| [OnePose++](#onepose) | neural-model | ? | ? | nvidia | see repo (no SPDX identifier) | maintained |
| [CosyPose](#cosypose) | neural-model | ? | ? | nvidia | MIT | superseded |
| [Gen6D](#gen6d) | neural-model | ? | ? | nvidia | GPL-3.0 | stale |
| [GigaPose](#gigapose) | neural-model | 6 GB | ≤16 GB | nvidia | MIT | stale |
| [MegaPose](#megapose) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 | stale |
| [SAM-6D](#sam-6d) | neural-model | 12 GB | ≤16 GB | nvidia | see repo (no SPDX identifier) | stale |

## Entries

### BOP toolkit

**library** · by BOP challenge organisers (Tomas Hodan et al.) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released 2019-06 · active

- **What it does:** Datasets, evaluation scripts and utilities for 6D object pose research; the shared data format almost every pose method reads.
- **Good at:** The standard format and tools for comparing pose methods.
- **Weak at:** Evaluation tooling, not a model.
- **What people say:** FoundationPose users frequently ask how to run BOP evaluation on its outputs.
- **Links:** [Repo](https://github.com/thodan/bop_toolkit)
- **Discussion:** [1](https://github.com/NVlabs/FoundationPose/issues/276)
- **Popularity:** 539 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/thodan/bop_toolkit/pull/110) · [2](https://github.com/thodan/bop_toolkit/pull/73) · [3](https://github.com/thodan/bop_toolkit/pull/208) · [4](https://github.com/thodan/bop_toolkit/pull/131)

### Classical pose methods: AprilTag/ArUco markers, PnP with RANSAC, ICP, point-pair features

**classical-method** · by community (OpenCV, Open3D, AprilRobotics) · needs about 0.5 GB of memory (estimate) · runs on cpu, phone, browser, mcu · licence: Apache-2.0 (OpenCV), MIT (Open3D), BSD-2-Clause (AprilTag) · released 2012 · active

- **What it does:** Geometric pipelines for pose: fiducial markers solved with PnP, iterative closest point to register a CAD model to a point cloud, and point-pair-feature matching for untextured parts.
- **Good at:** Fast, predictable, runs on a CPU or microcontroller; the default when you can put a marker on the object or have a precise CAD model and clean depth.
- **Weak at:** Fails on clutter, occlusion and symmetric or texture-less parts without good initialisation.
- **What people say:** A user reports installation errors on macOS when building AprilTag from source. A contributor added a Windows build path that does not require pthreads.
- **Links:** [Repo](https://github.com/AprilRobotics/apriltag) · [Home](https://github.com/isl-org/Open3D)
- **Discussion:** [1](https://github.com/AprilRobotics/apriltag/issues/109) · [2](https://github.com/AprilRobotics/apriltag/pull/95)
- **Popularity:** 2,638 GitHub stars
- **Discussions that name it:** [1](https://github.com/AprilRobotics/apriltag/pull/346)

### DOPE (Deep Object Pose Estimation)

**neural-model** · by NVIDIA · small CNN per object params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: NVIDIA Source Code License (non-commercial) · released 2018-10 · maintained

- **What it does:** Trains a network per object on synthetic data to predict belief maps for 3D bounding-box corners, then solves pose with PnP.
- **Good at:** Lightweight, trained on synthetic data and available as a ROS package; the standard route for YCB objects.
- **Weak at:** Needs per-object training; the most common complaints are about training on custom objects and synthetic data generation.
- **What people say:** Its tracker has some of the longest threads in this category, mostly about training your own object and the NVISII data generation pipeline.
- **Links:** [Repo](https://github.com/NVlabs/Deep_Object_Pose) · [Paper](https://arxiv.org/abs/1809.10790)
- **Discussion:** [1](https://github.com/NVlabs/Deep_Object_Pose/issues/13) · [2](https://github.com/NVlabs/Deep_Object_Pose/issues/403)
- **Popularity:** 1,188 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “This is the official repository for NVIDIA's Deep Object Pose Estimation, which performs detection and 6-DoF pose estimation of known objects from an RGB camera.” [source](https://github.com/NVlabs/Deep_Object_Pose)
- **Discussions that name it:** [1](https://github.com/NVlabs/Deep_Object_Pose/issues/137)

### FoundationPose

**neural-model** · by NVIDIA · not stated params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Research code under NVIDIA non-commercial licence; ONNX/TensorRT weights on HF under NVIDIA Open Model License (model card says ready for commercial use) · released 2023-12 · active

- **What it does:** A unified model for 6-DoF pose estimation and tracking of novel objects, given either a CAD model or a few reference images, without fine-tuning.
- **Good at:** Zero-shot pose on unseen objects with tracking; a TensorRT build exists in Isaac ROS for real-time use.
- **Weak at:** Needs a good depth image and a clean object mask for the first frame; custom-camera setups often fail silently.
- **What people say:** Heavily discussed issues are depth preprocessing for model-based mode, running BOP evaluation, NaN scores in the demo and getting good results on a RealSense camera with your own object, where users report depth units and mask quality as the usual causes.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/foundationpose) · [Repo](https://github.com/NVlabs/FoundationPose) · [Paper](https://arxiv.org/abs/2312.08344) · [Home](https://nvlabs.github.io/FoundationPose/)
- **Discussion:** [1](https://github.com/NVlabs/FoundationPose/issues/44) · [2](https://github.com/NVlabs/FoundationPose/issues/53) · [3](https://github.com/NVlabs/FoundationPose/issues/25)
- **Popularity:** 3,726 GitHub stars · 11 Hugging Face likes · 1,678 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “FoundationPose is a unified foundation model for 6-DoF (Degrees of Freedom) object pose estimation and tracking.” [source](https://huggingface.co/nvidia/foundationpose)
- **When to use it, from the project's page** (picked by a model, not rewritten): “The primary application of these models is to estimate an object's pose from a single RGBD image or a sequence of RGBD video.” [source](https://huggingface.co/nvidia/foundationpose)
- **Discussions that name it:** [1](https://github.com/NVlabs/FoundationPose/issues/276) · [2](https://github.com/NVlabs/FoundationPose/issues/27)

### Isaac ROS pose estimation (FoundationPose, DOPE, CenterPose nodes)

**library** · by NVIDIA · n/a (wraps the models above) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 (nodes); model weights under their own NVIDIA licences · released 2021-11 · active

- **What it does:** ROS 2 packages that run TensorRT-accelerated pose estimators on Jetson or desktop NVIDIA GPUs and publish object poses.
- **Good at:** Turn-key deployment on Jetson with ROS 2 and the NVIDIA stack.
- **Weak at:** Locked to NVIDIA hardware and specific Isaac ROS releases.
- **What people say:** Users report an empty pose output in the quickstart demo, and results that differ from the offline FoundationPose implementation. Others hit errors with CenterPose timeouts, a 'no valid value in mask' failure and compressed depth transport on a RealSense D435.
- **Links:** [Repo](https://github.com/NVIDIA-ISAAC-ROS/isaac_ros_pose_estimation)
- **Discussion:** [1](https://github.com/NVIDIA-ISAAC-ROS/isaac_ros_pose_estimation/issues/13) · [2](https://github.com/NVIDIA-ISAAC-ROS/isaac_ros_pose_estimation/issues/95) · [3](https://github.com/NVIDIA-ISAAC-ROS/isaac_ros_pose_estimation/issues/43) · [4](https://github.com/NVIDIA-ISAAC-ROS/isaac_ros_pose_estimation/issues/75)
- **Popularity:** 524 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/NVIDIA-ISAAC-ROS/isaac_ros_pose_estimation/issues/34)

### OnePose++

**neural-model** · by Zhejiang University (ZJU3DV) · not stated params · memory need unknown · runs on nvidia · licence: see repo (no SPDX identifier) · released 2023-01 · maintained

- **What it does:** One-shot pose estimation of an object from a short reference video, without a CAD model, using keypoint-free feature matching (NeurIPS 2022).
- **Good at:** No CAD model required.
- **Weak at:** Needs a reference scan video.
- **Links:** [Repo](https://github.com/zju3dv/OnePose_Plus_Plus)
- **Popularity:** 456 GitHub stars
- **Discussions that name it:** [1](https://github.com/zju3dv/OnePose_Plus_Plus/issues/33) · [2](https://github.com/zju3dv/OnePose_Plus_Plus/issues/25) · [3](https://github.com/zju3dv/OnePose_Plus_Plus/issues/18) · [4](https://github.com/zju3dv/OnePose_Plus_Plus/issues/15) · [5](https://github.com/zju3dv/OnePose_Plus_Plus/issues/27)

### CosyPose

**neural-model** · by Inria / ENPC (Yann Labbe et al.) · not stated params · memory need unknown · runs on nvidia · licence: MIT · released 2020-08 · superseded

- **What it does:** Multi-view, multi-object 6D pose for known objects by consistent scene-level optimisation (ECCV 2020); predecessor of MegaPose.
- **Good at:** Multi-camera consistency for trained objects.
- **Weak at:** Needs per-object training; last updated 2022.
- **Research note (no link, unverified):** Mostly historical; the same authors' MegaPose replaced it.
- **Links:** [Repo](https://github.com/yannlabb/cosypose)
- **Popularity:** 353 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/yannlabb/cosypose/issues/17) · [2](https://github.com/yannlabb/cosypose/issues/25) · [3](https://github.com/yannlabb/cosypose/issues/1) · [4](https://github.com/yannlabb/cosypose/issues/2) · [5](https://github.com/yannlabb/cosypose/issues/18)

### Gen6D

**neural-model** · by HKU / UPenn (Yuan Liu et al.) · not stated params · memory need unknown · runs on nvidia · licence: GPL-3.0 · released 2022-04 · stale

- **What it does:** Model-free 6-DoF pose estimation of unseen objects from RGB using a set of reference images.
- **Good at:** No CAD model needed.
- **Weak at:** GPL licence; superseded by newer foundation approaches.
- **Links:** [Repo](https://github.com/liuyuan-pal/Gen6D)
- **Popularity:** 725 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/liuyuan-pal/Gen6D/issues/65) · [2](https://github.com/liuyuan-pal/Gen6D/issues/141) · [3](https://github.com/liuyuan-pal/Gen6D/issues/43) · [4](https://github.com/liuyuan-pal/Gen6D/issues/136) · [5](https://github.com/liuyuan-pal/Gen6D/issues/29)

### GigaPose

**neural-model** · by Inria / ENPC (Van Nguyen Nguyen et al.) · not stated params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2023-11 · stale

- **What it does:** Fast novel-object pose estimation that matches templates and then solves pose from a single correspondence, much faster than MegaPose.
- **Good at:** Speed while keeping RGB-only novel-object ability, MIT licence.
- **Weak at:** Last updated 2025-01.
- **Research note (no link, unverified):** Mentioned as the faster MegaPose alternative; no large threads read.
- **Links:** [Repo](https://github.com/nv-nguyen/gigapose) · [Paper](https://arxiv.org/abs/2311.14155)
- **Popularity:** 300 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “TL;DR: GigaPose is a "hybrid" template-patch correspondence approach to estimate 6D pose of novel objects in RGB images: GigaPose first uses templates, rendered images of the CAD models, to recover the out-of-plane rotation (2DoF) and then uses patch correspondences to estimate the remaining 4DoF.” [source](https://github.com/nv-nguyen/gigapose)
- **Discussions that name it:** [1](https://github.com/nv-nguyen/gigapose/issues/22) · [2](https://github.com/nv-nguyen/gigapose/issues/15) · [3](https://github.com/nv-nguyen/gigapose/issues/7) · [4](https://github.com/nv-nguyen/gigapose/issues/3)

### MegaPose

**neural-model** · by Inria and NVIDIA · not stated params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2022-11 · stale

- **What it does:** Render-and-compare 6D pose estimation of novel objects from an RGB image and a CAD model, with a coarse-to-fine refinement network (CoRL 2022).
- **Good at:** Permissively licensed, works on unseen objects with only RGB.
- **Weak at:** Slow multi-hypothesis rendering; last updated 2024-12.
- **What people say:** Issues are about custom-object predictions where the position looks right but visualisation fails, multiprocessing hangs and render caching.
- **Links:** [Repo](https://github.com/megapose6d/megapose6d) · [Paper](https://arxiv.org/abs/2212.06870)
- **Discussion:** [1](https://github.com/megapose6d/megapose6d/issues/12) · [2](https://github.com/megapose6d/megapose6d/issues/66)
- **Popularity:** 380 GitHub stars
- **Discussions that name it:** [1](https://github.com/megapose6d/megapose6d/issues/27) · [2](https://github.com/megapose6d/megapose6d/issues/65)

### SAM-6D

**neural-model** · by Jiehong Lin et al. · not stated (uses Segment Anything and point-cloud matching) params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: see repo (no SPDX identifier) · released 2023-09 · stale

- **What it does:** Zero-shot 6D pose for novel objects by combining Segment Anything based instance segmentation with a point-cloud matching network (CVPR 2024).
- **Good at:** Instance segmentation and pose in one pipeline for novel objects.
- **Weak at:** Heavy memory use and painful CUDA builds (PointNet2); last updated 2024-07.
- **What people say:** Issues report PointNet2 build failures, CUDA out-of-memory errors and confusion about running the Docker image.
- **Links:** [Repo](https://github.com/JiehongLin/SAM-6D) · [Paper](https://arxiv.org/abs/2311.15707)
- **Discussion:** [1](https://github.com/JiehongLin/SAM-6D/issues/32) · [2](https://github.com/JiehongLin/SAM-6D/issues/72)
- **Popularity:** 741 GitHub stars
- **Discussions that name it:** [1](https://github.com/JiehongLin/SAM-6D/issues/57) · [2](https://github.com/JiehongLin/SAM-6D/issues/28) · [3](https://github.com/JiehongLin/SAM-6D/issues/40)

## Where to watch

- NVlabs (FoundationPose, Deep_Object_Pose)
- NVIDIA-ISAAC-ROS
- BOP challenge
- Inria willow/gigapose authors
- r/robotics, r/computervision
