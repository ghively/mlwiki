# SLAM (live mapping and localisation)

*Family: [Classic CV, audio signal & search engines (pre-deep-learning)](README.md) · 35 entries · maturity: mature · researched 2026-12-02*

Builds a map of the surroundings while estimating the sensor's own position in it, in real time, from cameras, lidar and inertial sensors.

**Uses:** robot vacuum and mobile-robot navigation; drone and handheld mapping; AR and VR headset tracking; lidar scanning of buildings and forests; relocalizing a robot in a saved map

## State of play

Classic SLAM is stable and mostly CPU-friendly: ORB-SLAM3 and RTAB-Map for cameras, slam_toolbox for 2D lidar in ROS 2 and Nav2, and FAST-LIO, LIO-SAM, KISS-ICP and GLIM for lidar-inertial mapping, with GTSAM, g2o and Ceres as the optimisation back ends. Maintenance has thinned: ORB-SLAM3 and Cartographer have not had code pushes since 2024, while RTAB-Map (0.24.2 on 2026-10-25), slam_toolbox and LIO-SAM are active. The fast-moving edge is learned and dense SLAM: DROID-SLAM and DPVO, MASt3R-SLAM, VGGT-SLAM 2.0 and Gaussian-splat SLAM produce dense maps from plain video but need a GPU and often carry non-commercial licences. NVIDIA's cuVSLAM is now a Python package and ROS node tied to NVIDIA hardware. Open problems are long-term maps in changing scenes, dynamic objects, robustness to bad IMU calibration, and commercially usable learned SLAM.

## What's still missing

No permissively licensed learned dense SLAM runs in real time inside 16 GB; most learned SLAM weights are non-commercial, and there is no actively maintained successor to ORB-SLAM3 under a permissive licence.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AirSLAM](#airslam) | neural-model | ? | ? | nvidia, phone | GPL-3.0 | maintained |
| [Basalt](#basalt) | library | 1 GB | ≤16 GB | cpu | BSD-3-Clause | maintained |
| [Ceres Solver](#ceres-solver) | library | 0.5 GB | ≤16 GB | cpu, phone | BSD-3-Clause | active |
| [DLIO (Direct LiDAR-Inertial Odometry)](#dlio-direct-lidar-inertial-odometry) | classical-method | 1 GB | ≤16 GB | cpu | MIT | maintained |
| [DPVO and DPV-SLAM](#dpvo-and-dpv-slam) | neural-model | ? | ? | nvidia | MIT | maintained |
| [DROID-SLAM](#droid-slam) | neural-model | 11 GB | ≤16 GB | nvidia | BSD-3-Clause | maintained |
| [FAST-LIO and FAST-LIO2 (with Point-LIO)](#fast-lio-and-fast-lio2-with-point-lio) | library | 2 GB | ≤16 GB | cpu | GPL-2.0 | maintained |
| [FAST-LIVO2](#fast-livo2) | classical-method | 2 GB | ≤16 GB | cpu | GPLv2 (alternative licence on request) | active |
| [g2o](#g2o) | library | 0.5 GB | ≤16 GB | cpu | BSD, with some modules LGPL-2.1+ or GPL-3+ (per its README) | active |
| [GLIM](#glim) | library | 4 GB | ≤16 GB | nvidia, cpu | MIT | active |
| [GTSAM](#gtsam) | library | 0.5 GB | ≤16 GB | cpu | BSD (simplified) | active |
| [Kimera-VIO](#kimera-vio) | library | 2 GB | ≤16 GB | cpu | BSD-2-Clause | maintained |
| [KISS-ICP](#kiss-icp) | library | 1 GB | ≤16 GB | cpu | MIT | active |
| [LIO-SAM](#lio-sam) | library | 2 GB | ≤16 GB | cpu | BSD-3-Clause | maintained |
| [MASt3R-SLAM](#mast3r-slam) | neural-model | ? | ? | nvidia | CC BY-NC-SA 4.0 (non-commercial; MASt3R checkpoints have their own notice) | maintained |
| [NVIDIA cuVSLAM and Isaac ROS Visual SLAM](#nvidia-cuvslam-and-isaac-ros-visual-slam) | library | 2 GB | ≤16 GB | nvidia | NVIDIA Community License for cuVSLAM (use on NVIDIA platforms); Apache-2.0 for the Isaac ROS wrapper package | active |
| [OKVIS2](#okvis2) | classical-method | 2 GB | ≤16 GB | cpu | BSD-3-Clause | maintained |
| [Open3D](#open3d) | library | 0.5 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [OpenVINS](#openvins) | library | 1 GB | ≤16 GB | cpu | GPL-3.0 | maintained |
| [ORB-SLAM3](#orb-slam3) | library | 2 GB | ≤16 GB | cpu | GPL-3.0 (closed-source commercial version available from the authors) | maintained |
| [PCL (Point Cloud Library)](#pcl-point-cloud-library) | library | 1 GB | ≤16 GB | cpu | BSD | active |
| [PIN-SLAM](#pin-slam) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [pySLAM](#pyslam) | library | 4 GB | ≤16 GB | cpu, nvidia | GPL-3.0 | active |
| [RTAB-Map](#rtab-map) | library | 2 GB | ≤16 GB | cpu, nvidia, apple, phone | BSD-3-Clause | active |
| [SLAM3R](#slam3r) | neural-model | 4 GB | ≤16 GB | nvidia | CC BY-NC-SA 4.0 (non-commercial) | maintained |
| [slam_toolbox](#slam_toolbox) | library | 1 GB | ≤16 GB | cpu | LGPL-2.1 | active |
| [stella_vslam (OpenVSLAM community fork)](#stella_vslam-openvslam-community-fork) | library | 2 GB | ≤16 GB | cpu | BSD-2-Clause (fork changes); see LICENSE.original and LICENSE.fork | maintained |
| [VGGT-SLAM 2.0](#vggt-slam-20) | neural-model | 8 GB | ≤16 GB | nvidia | BSD-2-Clause repository, but depends on VGGT, SAM 3 and Perception Encoder licences | active |
| [Cartographer](#cartographer) | library | 1 GB | ≤16 GB | cpu | Apache-2.0 | stale |
| [DSO and LSD-SLAM (direct methods)](#dso-and-lsd-slam-direct-methods) | library | 1 GB | ≤16 GB | cpu | GPL-3.0 | stale |
| [Gaussian-splatting SLAM (MonoGS and SplaTAM)](#gaussian-splatting-slam-monogs-and-splatam) | neural-model | 8 GB | ≤16 GB | nvidia | SplaTAM BSD-3-Clause; MonoGS custom non-commercial licence | stale |
| [GMapping and Hector SLAM](#gmapping-and-hector-slam) | library | 0.5 GB | ≤16 GB | cpu, mcu | See repos (BSD-style for the ROS wrappers) | stale |
| [Kalibr](#kalibr) | library | 2 GB | ≤16 GB | cpu | BSD-style with advertising clause | stale |
| [ORB-SLAM2](#orb-slam2) | library | 1 GB | ≤16 GB | cpu | GPL-3.0 | superseded |
| [VINS-Mono and VINS-Fusion](#vins-mono-and-vins-fusion) | library | 1 GB | ≤16 GB | cpu | GPL-3.0 | stale |

## Entries

### AirSLAM

**neural-model** · by SAIR Lab (CMU) · memory need unknown · runs on nvidia, phone · licence: GPL-3.0 · released 2024-08 · maintained

- **What it does:** Visual or visual-inertial SLAM that uses a CNN for keypoints and structural lines, built to survive lighting change, with TensorRT acceleration and a relocalisation pipeline.
- **Good at:** Robust to short- and long-term illumination change; reported real-time on PC and embedded.
- **Weak at:** GPL-3.0; Jetson deployment is involved because of ROS and custom operators; needs CUDA 12.1 and TensorRT.
- **Research note (no link, unverified):** No forum thread read. Page notes a Jetson port needs a third-party guide.
- **Links:** [Repo](https://github.com/sair-lab/AirSLAM)
- **Popularity:** 1,226 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Our system adopts a hybrid approach that combines deep learning techniques for feature detection and matching with traditional backend optimization methods.” “Specifically, we propose a unified convolutional neural network (CNN) that simultaneously extracts keypoints and structural lines.” [source](https://github.com/sair-lab/AirSLAM)

### Basalt

**library** · by TUM (Usenko and Demmel) · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2019-04 · maintained

- **What it does:** Visual-inertial odometry and mapping built on non-linear factor recovery, with camera and IMU calibration tools; GitHub is a mirror and development issues go to GitLab.
- **Good at:** Efficient, accurate VIO with good calibration tooling and a permissive licence.
- **Weak at:** Smaller community, research-style code.
- **Research note (no link, unverified):** No forum thread read for this entry.
- **Links:** [Repo](https://github.com/VladyslavUsenko/basalt)
- **Popularity:** 1,045 GitHub stars · licence on record: BSD-3-Clause

### Ceres Solver

**library** · by Google · needs about 0.5 GB of memory (estimate) · runs on cpu, phone · licence: BSD-3-Clause · released 2012 · active

- **What it does:** A large-scale non-linear least squares solver with automatic differentiation, used inside COLMAP, OpenMVG and many SLAM front and back ends.
- **Good at:** Mature, well documented, scales to big bundle adjustments.
- **Weak at:** A solver, not a SLAM pipeline; CUDA builds can be confusing (a COLMAP discussion asks why Ceres compiles without CUDA).
- **What people say:** A COLMAP discussion titled 'Why does CERES compile without CUDA?' shows users often assume GPU support that depends on build flags.
- **Links:** [Repo](https://github.com/ceres-solver/ceres-solver) · [Home](http://ceres-solver.org)
- **Discussion:** [1](https://github.com/colmap/colmap/discussions/4427)
- **Popularity:** 4,618 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9847752) · [2](https://news.ycombinator.com/item?id=6607068) · [3](https://github.com/ceres-solver/ceres-solver/issues/615) · [4](https://github.com/ceres-solver/ceres-solver/issues/168)

### DLIO (Direct LiDAR-Inertial Odometry)

**classical-method** · by UCLA VECTR lab · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2023 · maintained

- **What it does:** Lightweight LiDAR-inertial odometry building continuous-time trajectories for motion correction; ROS1 by default with a community ROS2 branch.
- **Good at:** Fast, light, MIT-licensed LiDAR odometry.
- **Weak at:** Odometry only; ROS1/Ubuntu 20.04 oriented.
- **What people say:** One user reported that with a Livox lidar the output pose stayed at the origin even though the lidar (10 Hz) and IMU (200 Hz) topics looked correct.
- **Links:** [Repo](https://github.com/vectr-ucla/direct_lidar_inertial_odometry)
- **Discussion:** [1](https://github.com/vectr-ucla/direct_lidar_inertial_odometry/issues/5)
- **Popularity:** 1,078 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “DLIO is a new lightweight LiDAR-inertial odometry algorithm with a novel coarse-to-fine approach in constructing continuous-time trajectories for precise motion correction.” [source](https://github.com/vectr-ucla/direct_lidar_inertial_odometry)
- **Discussions that name it:** [1](https://github.com/vectr-ucla/direct_lidar_inertial_odometry/issues/18)

### DPVO and DPV-SLAM

**neural-model** · by Princeton Vision and Learning Lab · small recurrent network params · memory need unknown · runs on nvidia · licence: MIT · released 2022-08 · maintained

- **What it does:** A lighter deep visual odometry that tracks sparse image patches instead of dense depth, with a SLAM extension adding loop closure.
- **Good at:** Far lighter on GPU memory than DROID-SLAM, MIT licence.
- **Weak at:** Still GPU-bound; sparse output only.
- **Research note (no link, unverified):** No forum thread read for this entry.
- **Links:** [Repo](https://github.com/princeton-vl/DPVO)
- **Popularity:** 1,154 GitHub stars · licence on record: MIT

### DROID-SLAM

**neural-model** · by Princeton Vision and Learning Lab · small (a few million) params · needs about 11 GB of memory (estimate) · runs on nvidia · licence: BSD-3-Clause · released 2021-08 · maintained

- **What it does:** A deep visual SLAM system that iteratively refines camera poses and per-pixel depth with a recurrent network and a differentiable bundle adjustment; works with monocular, stereo and RGB-D.
- **Good at:** Robust tracking on hard video where feature-based systems lose track; permissive licence.
- **Weak at:** Its README says running the demos needs a GPU with at least 11 GB; training needs 24 GB; not suited to weak devices.
- **What people say:** The GitHub issues thank the authors for the work, but the reports are mostly setup and usage trouble. Users hit errors running the demos, such as a missing liblietorch.so and an unpacking error at inference. Others struggle to load the released droid.pth weights for training, see no loss convergence after 80,000 training steps, or ask how to visualize saved .npy reconstructions in Open3D. One user also asks whether training really works on monocular data alone, since the training code seems to need depth.
- **Links:** [Repo](https://github.com/princeton-vl/DROID-SLAM) · [Paper](https://arxiv.org/abs/2108.10869)
- **Discussion:** [1](https://github.com/princeton-vl/DROID-SLAM/issues/75) · [2](https://github.com/princeton-vl/DROID-SLAM/issues/10) · [3](https://github.com/princeton-vl/DROID-SLAM/issues/52) · [4](https://github.com/princeton-vl/DROID-SLAM/issues/40) · [5](https://github.com/princeton-vl/DROID-SLAM/issues/115) · [6](https://github.com/princeton-vl/DROID-SLAM/issues/36)
- **Popularity:** 2,743 GitHub stars · licence on record: BSD-3-Clause

### FAST-LIO and FAST-LIO2 (with Point-LIO)

**library** · by HKU MARS Lab · needs about 2 GB of memory (estimate) · runs on cpu · licence: GPL-2.0 · released 2020-10 · maintained

- **What it does:** Fast lidar-inertial odometry using an iterated Kalman filter and an incremental k-d tree, supporting spinning and solid-state lidars; Point-LIO and FAST-LIVO2 extend it to high-bandwidth and lidar-visual-inertial use.
- **Good at:** Very efficient on embedded computers, supports many lidars including Livox, and is the base of many handheld scanners.
- **Weak at:** GPL; ROS 2 support came from community ports; drift reported on mismatched lidar-IMU setups.
- **What people say:** In the ROS 2 support issue maintainers promised a branch after a community member offered a Humble port, and other issues show users integrating new lidar brands such as Hesai.
- **Links:** [Repo](https://github.com/hku-mars/FAST_LIO)
- **Discussion:** [1](https://github.com/hku-mars/FAST_LIO/issues/234)
- **Popularity:** 5,443 GitHub stars · licence on record: GPL-2.0
- **Discussions that name it:** [1](https://github.com/hku-mars/FAST_LIO/issues/25) · [2](https://github.com/hku-mars/FAST_LIO/issues/52) · [3](https://github.com/hku-mars/FAST_LIO/issues/101) · [4](https://github.com/hku-mars/FAST_LIO/issues/410)

### FAST-LIVO2

**classical-method** · by HKU MARS lab · needs about 2 GB of memory (estimate) · runs on cpu · licence: GPLv2 (alternative licence on request) · released 2025-01 · active

- **What it does:** Fuses LiDAR, IMU and camera for real-time localisation and mapping in degraded scenes; authors also open-sourced a hardware-synced handheld rig and FAST-Calib.
- **Good at:** Direct, efficient LiDAR-inertial-visual fusion.
- **Weak at:** GPLv2; ROS1 and Ubuntu 18.04-20.04 build notes; needs calibrated multi-sensor hardware.
- **What people say:** Users have reproduced it with a Livox Mid-360 and a Hikvision camera, with calibration and camera driver setup named as the main hurdles. Memory growth is a recurring complaint: one user saw 40-45 GB used over an 8-minute mapping run on a 64 GB machine, and another ran out of memory after about ten minutes on 16 GB.
- **Links:** [Repo](https://github.com/hku-mars/FAST-LIVO2)
- **Discussion:** [1](https://github.com/hku-mars/FAST-LIVO2/issues/119) · [2](https://github.com/hku-mars/FAST-LIVO2/issues/280) · [3](https://github.com/hku-mars/FAST-LIVO2/issues/68) · [4](https://github.com/hku-mars/FAST-LIVO2/issues/258)
- **Popularity:** 4,946 GitHub stars · licence on record: GPL-2.0

### g2o

**library** · by Rainer Kuemmerle and contributors · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: BSD, with some modules LGPL-2.1+ or GPL-3+ (per its README) · released 2011 · active

- **What it does:** A general framework for graph-based non-linear least squares, widely used for bundle adjustment and pose graph optimisation (ORB-SLAM uses it).
- **Good at:** Fast sparse optimisation with many ready-made vertex and edge types.
- **Weak at:** Mixed licences by module; steeper API than modern alternatives.
- **What people say:** One user reported that g2o_viewer segfaulted at launch on Ubuntu 14.04.
- **Links:** [Repo](https://github.com/RainerKuemmerle/g2o)
- **Discussion:** [1](https://github.com/RainerKuemmerle/g2o/issues/151)
- **Popularity:** 3,484 GitHub stars
- **Discussions that name it:** [1](https://github.com/RainerKuemmerle/g2o/issues/667)

### GLIM

**library** · by Kenji Koide (AIST) · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2021-11 · active

- **What it does:** A point-cloud mapping framework using direct multi-scan registration on factor graphs with optional GPU acceleration, for lidar, IMU and RGB-D inputs.
- **Good at:** High consistency of the final map, GPU acceleration, Docker images for ROS 2, tested on Jetson Orin.
- **Weak at:** The GPU path needs CUDA; fewer tutorials than LIO-SAM.
- **What people say:** The maintainers' proposal says that adding point attributes such as intensity currently requires changes across preprocessing, voxelization, CUDA kernels, serialization and the viewer, and asks for an extensible attribute system.
- **Links:** [Repo](https://github.com/koide3/glim)
- **Discussion:** [1](https://github.com/koide3/glim/issues/290)
- **Popularity:** 1,965 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “GLIM is a versatile and extensible range-based 3D mapping framework.” [source](https://github.com/koide3/glim)
- **When to use it, from the project's page** (picked by a model, not rewritten): “GLIM provides several estimation modules to cover use scenarios, from robust and accurate mapping with a GPU to lightweight real-time mapping with a low-specification PC like Raspberry Pi.” [source](https://github.com/koide3/glim)
- **Discussions that name it:** [1](https://github.com/koide3/glim/issues/52)

### GTSAM

**library** · by Georgia Tech Borg Lab · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: BSD (simplified) · released 2017 · active

- **What it does:** A C++ factor-graph optimisation library with Python bindings, used as the back end of many SLAM systems (LIO-SAM, GLIM, Kimera, iSAM2 incremental smoothing).
- **Good at:** Clean probabilistic modelling of robot problems, incremental updates with iSAM2.
- **Weak at:** A toolkit, not an end-to-end SLAM app.
- **What people say:** Its maintainers describe it as a BSD-licensed C++ library with a MATLAB wrapper, actively maintained with new features as papers are published, and without a full out-of-the-box SLAM pipeline.
- **Links:** [Repo](https://github.com/borglab/gtsam) · [Home](https://gtsam.org)
- **Discussion:** [1](https://news.ycombinator.com/item?id=7021121)
- **Popularity:** 3,815 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40826379)

### Kimera-VIO

**library** · by MIT SPARK Lab · needs about 2 GB of memory (estimate) · runs on cpu · licence: BSD-2-Clause · released 2019-09 · maintained

- **What it does:** Visual-inertial odometry that also outputs a 3D mesh, with robust pose-graph optimisation (Kimera-RPGO) and semantic extensions.
- **Good at:** Produces a mesh and scene-graph friendly output rather than just a sparse map; permissive licence.
- **Weak at:** Research code and ROS 1 heritage.
- **What people say:** Users mostly report build trouble: Docker builds fail while building opengv, gtsam typedef errors break compiles, and make can stop silently on macOS. Contributors have patched the build to support OpenCV 3 and 4 and fixed the ROS dependency keys, and one user asked when the mono-only mode would ship.
- **Links:** [Repo](https://github.com/MIT-SPARK/Kimera-VIO)
- **Discussion:** [1](https://github.com/MIT-SPARK/Kimera-VIO/issues/15) · [2](https://github.com/MIT-SPARK/Kimera-VIO/issues/115) · [3](https://github.com/MIT-SPARK/Kimera-VIO/issues/35) · [4](https://github.com/MIT-SPARK/Kimera-VIO/pull/100) · [5](https://github.com/MIT-SPARK/Kimera-VIO/pull/32) · [6](https://github.com/MIT-SPARK/Kimera-VIO/issues/81)
- **Popularity:** 1,943 GitHub stars · licence on record: BSD-2-Clause

### KISS-ICP

**library** · by PRBonn, University of Bonn · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2022-09 · active

- **What it does:** A lidar odometry pipeline that aims to work on most sensors without parameter tuning, with Python and ROS 2 wrappers.
- **Good at:** Genuinely low-config: point it at a lidar dataset and get a trajectory; MIT licence.
- **Weak at:** Odometry, not a full loop-closing SLAM system.
- **Research note (no link, unverified):** No forum thread read for this entry; its README advertises that it works in most cases without tuning any parameter.
- **Links:** [Repo](https://github.com/PRBonn/kiss-icp)
- **Popularity:** 2,397 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/PRBonn/kiss-icp/pull/252) · [2](https://github.com/PRBonn/kiss-icp/pull/318)

### LIO-SAM

**library** · by Tixiao Shan · needs about 2 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2020-07 · maintained

- **What it does:** Tightly-coupled lidar-inertial odometry and mapping on a factor graph with optional GPS and loop closure.
- **Good at:** Robust on spinning lidars with an IMU, well-known ROS stack, permissive licence.
- **Weak at:** Needs accurate IMU extrinsics and time sync; ROS 1 heritage with community ROS 2 ports.
- **What people say:** Users find the extrinsicRPY description in the README's IMU alignment section confusing, and one issue asks what that rotation physically means. A question about a new lidar-inertial project also asks how it overlaps with LIO-SAM, FAST-LIO2 and KISS-ICP.
- **Links:** [Repo](https://github.com/TixiaoShan/LIO-SAM)
- **Discussion:** [1](https://github.com/TixiaoShan/LIO-SAM/issues/335) · [2](https://news.ycombinator.com/item?id=47969299)
- **Popularity:** 4,993 GitHub stars · licence on record: BSD-3-Clause
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Note that only mechanical lidars are supported by the package currently.” [source](https://github.com/TixiaoShan/LIO-SAM)
- **Discussions that name it:** [1](https://github.com/TixiaoShan/LIO-SAM/issues/94) · [2](https://github.com/TixiaoShan/LIO-SAM/issues/175) · [3](https://github.com/TixiaoShan/LIO-SAM/issues/220)

### MASt3R-SLAM

**neural-model** · by Imperial College London Dyson Robotics Lab · uses MASt3R (689M) params · memory need unknown · runs on nvidia · licence: CC BY-NC-SA 4.0 (non-commercial; MASt3R checkpoints have their own notice) · released 2025-02 · maintained

- **What it does:** Real-time dense monocular SLAM that uses MASt3R two-view priors for matching and pointmaps, producing consistent dense reconstructions from plain video without known intrinsics.
- **Good at:** Dense maps from a webcam-style video stream, handles unknown cameras.
- **Weak at:** Non-commercial; needs a real GPU and the README documents shared-memory multiprocessing problems.
- **Research note (no link, unverified):** No forum thread read for this entry. The README points users to a GitHub issue about a shared-memory problem and tells them to disable multiprocessing as a workaround.
- **Links:** [Repo](https://github.com/rmurai0610/MASt3R-SLAM)
- **Popularity:** 3,265 GitHub stars

### NVIDIA cuVSLAM and Isaac ROS Visual SLAM

**library** · by NVIDIA · needs about 2 GB of memory (estimate) · runs on nvidia · licence: NVIDIA Community License for cuVSLAM (use on NVIDIA platforms); Apache-2.0 for the Isaac ROS wrapper package · released 2024-12 · active

- **What it does:** CUDA-accelerated visual and visual-inertial odometry and SLAM for stereo and multi-camera rigs, shipped as a Python wheel for x86 and Jetson Orin or Thor, and as a ROS 2 package; place recognition uses an AnyLoc TensorRT engine.
- **Good at:** Low-latency tracking on Jetson modules, ROS 2 integration, GPU-offloaded feature work leaving CPU free.
- **Weak at:** Only for NVIDIA hardware and licence terms tie use to NVIDIA platforms; closed core.
- **What people say:** Its public pull requests describe a CUDA-accelerated visual SLAM library that gained place recognition on TensorRT, epipolar-guided tracking for multi-camera rigs, and a Tracker class promoted into the C++ API.
- **Links:** [Repo](https://github.com/nvidia-isaac/cuVSLAM) · [Home](https://github.com/NVIDIA-ISAAC-ROS/isaac_ros_visual_slam)
- **Discussion:** [1](https://github.com/nvidia-isaac/cuVSLAM/pull/206) · [2](https://github.com/nvidia-isaac/cuVSLAM/pull/71) · [3](https://github.com/nvidia-isaac/cuVSLAM/pull/87)
- **Popularity:** 1,939 GitHub stars · licence on record: Apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Global localization finds the robot in a saved map without a guess pose, using visual place recognition (VPR).” [source](https://github.com/nvidia-isaac/cuVSLAM)

### OKVIS2

**classical-method** · by Smart Robotics Lab (Imperial/TUM) · needs about 2 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2022 · maintained

- **What it does:** Keyframe visual-inertial SLAM with loop closure, runnable on EuRoC data, RealSense cameras or ROS2 bags, with optional CNN sky masking.
- **Good at:** Scalable VI SLAM with permissive licence.
- **Weak at:** Self-described bleeding-edge research software; needs careful calibration and time sync.
- **What people say:** Users report that it succeeded on EuRoC and HILTI 2022 data, but several hit problems on their own setups: a segfault in visual-only mode with a ZED 2 under WSL2, a segfault on macOS with a RealSense D435i, and a ROS 2 bag run that stalled at 3-4% with IMU enabled.
- **Links:** [Repo](https://github.com/smartroboticslab/okvis2)
- **Discussion:** [1](https://github.com/ethz-mrl/okvis2/issues/5) · [2](https://github.com/ethz-mrl/okvis2/issues/21) · [3](https://github.com/ethz-mrl/okvis2/issues/18)
- **Popularity:** 249 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Keyframe-based visual-inertial odometry using nonlinear optimization.” “Keyframe-Based Visual-Inertial SLAM using Nonlinear Optimization.” [source](https://github.com/smartroboticslab/okvis2)
- **Discussions that name it:** [1](https://github.com/ethz-mrl/okvis2/issues/14) · [2](https://github.com/ethz-mrl/okvis2/issues/4)

### Open3D

**library** · by Intel ISL and community · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2016-12 · active

- **What it does:** A 3D data library for point clouds, meshes, ICP registration, RGB-D odometry and TSDF integration, with Python bindings and a visualiser.
- **Good at:** Quickly prototyping registration and mapping, great visualisation.
- **Weak at:** Not a real-time SLAM stack by itself.
- **What people say:** A contributor's pull request added pose-graph optimisation written from scratch with an Euler-angle rotation model, which it said gives simpler Jacobians than g2o's quaternion approach, with both numeric and analytic Jacobians supported.
- **Links:** [Repo](https://github.com/isl-org/Open3D) · [Home](http://www.open3d.org)
- **Discussion:** [1](https://github.com/isl-org/Open3D/pull/60)
- **Popularity:** 14,278 GitHub stars
- **Discussions that name it:** [1](https://github.com/isl-org/Open3D/pull/41)

### OpenVINS

**library** · by RPNG, University of Delaware · needs about 1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2019-01 · maintained

- **What it does:** A modular multi-state constraint Kalman filter visual-inertial estimator with online calibration and a research-oriented evaluation toolkit.
- **Good at:** Lightweight filter-based VIO, modular and well documented for research.
- **Weak at:** GPL; no loop-closing map by default; reported crashes on very small boards such as Jetson Nano.
- **What people say:** A GitHub issue shows the estimator node dying on a Jetson Nano developer kit, a reminder that even filter-based VIO needs careful setup on tiny boards.
- **Links:** [Repo](https://github.com/rpng/open_vins)
- **Discussion:** [1](https://github.com/rpng/open_vins/issues/230)
- **Popularity:** 3,209 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/rpng/open_vins/issues/64) · [2](https://github.com/rpng/open_vins/issues/244) · [3](https://github.com/rpng/open_vins/issues/239) · [4](https://github.com/rpng/open_vins/issues/350)

### ORB-SLAM3

**library** · by University of Zaragoza (UZ-SLAMLab) · needs about 2 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 (closed-source commercial version available from the authors) · released 2020-07 · maintained

- **What it does:** Feature-based visual, visual-inertial and multi-map SLAM for monocular, stereo and RGB-D cameras (pinhole and fisheye), with loop closing and an Atlas of maps that can be saved and loaded.
- **Good at:** The reference open visual-inertial SLAM, runs on a normal CPU, many datasets and tutorials.
- **Weak at:** GPL licence, last code push in July 2024, tricky to build against current OpenCV and Eigen, sensitive to wrong camera-IMU calibration.
- **What people say:** Issue threads show the common pain points: a RealSense D455 mono-inertial setup failing until the camera-to-IMU transform and IMU noise were set from librealsense values, and users who hit segmentation faults saving or loading the atlas.
- **Links:** [Repo](https://github.com/UZ-SLAMLab/ORB_SLAM3)
- **Discussion:** [1](https://github.com/UZ-SLAMLab/ORB_SLAM3/issues/346) · [2](https://github.com/UZ-SLAMLab/ORB_SLAM3/issues/443)
- **Popularity:** 9,284 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “ORB-SLAM3 is the first real-time SLAM library able to perform Visual, Visual-Inertial and Multi-Map SLAM with monocular, stereo and RGB-D cameras, using pin-hole and fisheye lens models.” [source](https://github.com/UZ-SLAMLab/ORB_SLAM3)
- **Discussions that name it:** [1](https://github.com/UZ-SLAMLab/ORB_SLAM3/issues/128) · [2](https://github.com/UZ-SLAMLab/ORB_SLAM3/pull/310)

### PCL (Point Cloud Library)

**library** · by Open Perception community · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD · released 2010 · active

- **What it does:** C++ library for point cloud filtering, registration, segmentation and surface reconstruction.
- **Good at:** Long-standing non-neural point cloud toolbox, commercial use allowed.
- **Weak at:** Large API; C++ build effort.
- **Research note (no link, unverified):** No forum thread read.
- **Links:** [Repo](https://github.com/PointCloudLibrary/pcl)
- **Popularity:** 11,242 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “The Point Cloud Library (PCL) is a standalone, large scale, open project for 2D/3D image and point cloud processing.” [source](https://github.com/PointCloudLibrary/pcl)
- **Discussions that name it:** [1](https://github.com/PointCloudLibrary/pcl/pull/2214) · [2](https://github.com/PointCloudLibrary/pcl/pull/4190)

### PIN-SLAM

**neural-model** · by PRBonn (University of Bonn) · n/a (implicit neural point map) params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2024 · maintained

- **What it does:** LiDAR SLAM on a point-based implicit neural map with loop closure, also usable with RGB-D, and able to reconstruct meshes.
- **Good at:** Globally consistent maps and meshes; CPU mode works.
- **Weak at:** GPU above 4 GB recommended; CPU mode much slower.
- **What people say:** The GitHub issues show people appreciating the work and reproducing KITTI results close to the paper, but also hitting problems. These include z/attitude drift after turns on a custom dataset, crashes on SubT_MRS, a sanity-check failure during setup, and very poor results with the colour KITTI config. Users also ask for a pure-localization mode to localize inside a pre-built map.
- **Links:** [Repo](https://github.com/PRBonn/PIN_SLAM)
- **Discussion:** [1](https://github.com/PRBonn/PIN_SLAM/issues/3) · [2](https://github.com/PRBonn/PIN_SLAM/issues/49) · [3](https://github.com/PRBonn/PIN_SLAM/issues/31) · [4](https://github.com/PRBonn/PIN_SLAM/issues/52) · [5](https://github.com/PRBonn/PIN_SLAM/issues/16)
- **Popularity:** 639 GitHub stars · licence on record: MIT

### pySLAM

**library** · by Luigi Freda · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: GPL-3.0 · released 2019-04 · active

- **What it does:** A hybrid Python and C++ visual SLAM framework for experiments: many local features and global descriptors, loop closure, volumetric TSDF reconstruction, depth-prediction models, and feed-forward 3D models (DUSt3R, MASt3R, VGGT, Depth Anything V3).
- **Good at:** Fast way to try combinations of classic and learned components in one codebase, actively updated through late 2026.
- **Weak at:** A research testbed rather than a production system; inherits GPL and the licences of every model it wraps.
- **What people say:** One GitHub issue reports high trajectory error when running the main SLAM script on the KITTI 00 sequence and asks whether that is expected.
- **Links:** [Repo](https://github.com/luigifreda/pyslam)
- **Discussion:** [1](https://github.com/luigifreda/pyslam/issues/158)
- **Popularity:** 3,444 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “A modular sparse-SLAM core, implemented in both Python and C++ (with custom pybind11 bindings), allowing users to switch between _high-performance/speed_ and _high-flexibility_ modes.” “A C++ direct and semi-direct SLAM pipeline (main_slam_direct.py) with three tracking modes: *KLT* tracks, *hybrid* sparse photometric alignment, and an *SVO*-style semi-direct mode with a Bayesian inverse-depth filter.” [source](https://github.com/luigifreda/pyslam)
- **Discussions that name it:** [1](https://github.com/luigifreda/pyslam/issues/135) · [2](https://github.com/luigifreda/pyslam/issues/170) · [3](https://github.com/luigifreda/pyslam/issues/97) · [4](https://github.com/luigifreda/pyslam/issues/18)

### RTAB-Map

**library** · by IntRoLab, Universite de Sherbrooke · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: BSD-3-Clause · released 2014 · active

- **What it does:** Appearance-based graph SLAM for RGB-D, stereo and lidar, with a memory manager that keeps loop closure real-time over long sessions; ships a standalone app, ROS 1 and ROS 2 packages and an iOS app.
- **Good at:** Large-scale, long-term mapping, many sensor types, can use SuperPoint, SuperGlue-style learned features optionally, very active maintainer who answers issues.
- **Weak at:** Many parameters to tune; outdoor sunlight noise in depth cameras degrades occupancy maps.
- **What people say:** In an outdoor-mapping issue a user got false obstacles from a RealSense D415 in sunlight, and the maintainer pointed to camera visual presets and the Grid/ noise filters. In a memory-minimising discussion he advised starting from defaults, disabling unneeded features and lowering point-cloud density if loop closure is not needed.
- **Links:** [Repo](https://github.com/introlab/rtabmap) · [Home](http://introlab.github.io/rtabmap)
- **Discussion:** [1](https://github.com/introlab/rtabmap/issues/1484) · [2](https://github.com/introlab/rtabmap/discussions/1513)
- **Popularity:** 4,140 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=34840632) · [2](https://news.ycombinator.com/item?id=34840741) · [3](https://github.com/introlab/rtabmap/issues/427) · [4](https://github.com/introlab/rtabmap/issues/614)

### SLAM3R

**neural-model** · by Peking University VCL-3DV · about 533M (image-to-pointmap network) params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: CC BY-NC-SA 4.0 (non-commercial) · released 2024-12 · maintained

- **What it does:** Real-time dense reconstruction from an RGB video by regressing 3D pointmaps for short clips and aligning them, without explicit camera poses.
- **Good at:** Direct dense reconstruction from video, weights on Hugging Face.
- **Weak at:** Non-commercial; not a full SLAM with loop closure.
- **What people say:** Users on GitHub report that on a multi-room indoor scene of 525 images, SLAM3R ran in about 5 minutes but gave visibly worse results than MASt3R-SfM, which took over 8 hours. Several people ask how to feed it live camera input or why the demo doesn't show real-time reconstruction, and others hit setup problems such as a missing visualization output directory in the wild demo.
- **Links:** [Hugging Face](https://huggingface.co/siyan824/slam3r_i2p) · [Repo](https://github.com/PKU-VCL-3DV/SLAM3R)
- **Discussion:** [1](https://github.com/PKU-VCL-3DV/SLAM3R/issues/3) · [2](https://github.com/PKU-VCL-3DV/SLAM3R/issues/22) · [3](https://github.com/PKU-VCL-3DV/SLAM3R/issues/44) · [4](https://github.com/PKU-VCL-3DV/SLAM3R/issues/34) · [5](https://github.com/PKU-VCL-3DV/SLAM3R/issues/26)
- **Popularity:** 1,392 GitHub stars · 8 Hugging Face likes · 717 recent downloads
- **How it works, from the project's page** (picked by a model, not rewritten): “SLAM3R is a real-time RGB SLAM system that performs dense 3D reconstruction via points regression with feed-forward neural networks.” “This repository contains pre-trained weights for the Image-to-Points network, which converts short video clips into dense point clouds with all frames aligned in a unified coordinate system.” [source](https://huggingface.co/siyan824/slam3r_i2p)

### slam_toolbox

**library** · by Steve Macenski · needs about 1 GB of memory (estimate) · runs on cpu · licence: LGPL-2.1 · released 2018-05 · active

- **What it does:** 2D lidar SLAM for ROS 1 and 2 with synchronous and asynchronous mapping, lifelong mapping, serialised pose graphs, localisation mode and map merging; the currently supported ROS 2 SLAM library in Nav2.
- **Good at:** The default way to map a floor with a 2D lidar in ROS 2, handles very large maps, permissive-ish licence.
- **Weak at:** 2D only; localisation can jump on bad setups.
- **What people say:** Issue history shows user questions about localisation jumps and flipping maps with RPLidar drivers; in one thread the author acknowledged a refactor bug where the map-to-odom transform was not updated in localisation mode and fixed it.
- **Links:** [Repo](https://github.com/SteveMacenski/slam_toolbox)
- **Discussion:** [1](https://github.com/SteveMacenski/slam_toolbox/issues/112)
- **Popularity:** 2,742 GitHub stars · licence on record: LGPL-2.1
- **Discussions that name it:** [1](https://github.com/SteveMacenski/slam_toolbox/pull/561) · [2](https://github.com/SteveMacenski/slam_toolbox/pull/592) · [3](https://github.com/SteveMacenski/slam_toolbox/issues/198) · [4](https://github.com/SteveMacenski/slam_toolbox/issues/281)

### stella_vslam (OpenVSLAM community fork)

**library** · by stella-cv community · needs about 2 GB of memory (estimate) · runs on cpu · licence: BSD-2-Clause (fork changes); see LICENSE.original and LICENSE.fork · released 2021-01 · maintained

- **What it does:** A versatile visual SLAM framework that supports monocular, stereo, RGB-D and equirectangular (360) cameras, with map storage, ROS integration and a socket viewer. Created when the original OpenVSLAM repository was withdrawn.
- **Good at:** Permissive licence, supports 360 and fisheye cameras, map save and reload, ROS 2 wrappers.
- **Weak at:** Smaller user base and less recent code than ORB-SLAM3; no IMU fusion.
- **What people say:** In a GitHub issue a user hit an Illegal instruction crash on the tutorial and the maintainer asked for CMake cache settings and suggested disabling SSE ORB, showing CPU-instruction mismatches are a common build problem.
- **Links:** [Repo](https://github.com/stella-cv/stella_vslam) · [Home](https://stella-cv.readthedocs.io)
- **Discussion:** [1](https://github.com/stella-cv/stella_vslam/issues/455)
- **Popularity:** 1,276 GitHub stars
- **When to use it, from the project's page** (picked by a model, not rewritten): “Created maps can be stored and loaded, then stella_vslam can localize new images based on the prebuilt maps.” “One of the noteworthy features of stella_vslam is that the system can deal with various type of camera models, such as perspective, fisheye, and equirectangular.” [source](https://github.com/stella-cv/stella_vslam)
- **Discussions that name it:** [1](https://github.com/stella-cv/stella_vslam/pull/79) · [2](https://github.com/stella-cv/stella_vslam/issues/37) · [3](https://github.com/stella-cv/stella_vslam/issues/249)

### VGGT-SLAM 2.0

**neural-model** · by MIT SPARK Lab · uses VGGT (1.26B) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: BSD-2-Clause repository, but depends on VGGT, SAM 3 and Perception Encoder licences · released 2025-06 · active

- **What it does:** Dense RGB SLAM that stitches VGGT submaps together by optimising on the SL(4) manifold; version 2.0 adds real-time code (June 2026) and open-set object features.
- **Good at:** Dense maps from images alone, handles uncalibrated cameras, actively updated.
- **Weak at:** Dependency licences may bar commercial use; heavy GPU use.
- **What people say:** Users who tried it on GitHub call it excellent work, but their reports are mostly about problems. Several hit a "Matrix determinant must be positive for SL(4) normalization" error, one on a motion-capture video with people masked out. Others report a segmentation fault on the example office_loop data and drift that fails to close the loop with default settings. One user asks how to recover real physical scale for the camera trajectory.
- **Links:** [Repo](https://github.com/MIT-SPARK/VGGT-SLAM)
- **Discussion:** [1](https://github.com/MIT-SPARK/VGGT-SLAM/issues/5) · [2](https://github.com/MIT-SPARK/VGGT-SLAM/issues/7) · [3](https://github.com/MIT-SPARK/VGGT-SLAM/issues/15) · [4](https://github.com/MIT-SPARK/VGGT-SLAM/issues/9) · [5](https://github.com/MIT-SPARK/VGGT-SLAM/issues/14)
- **Popularity:** 1,199 GitHub stars · licence on record: BSD-2-Clause

### Cartographer

**library** · by Google (Cartographer project) · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2016-08 · stale

- **What it does:** Real-time 2D and 3D lidar SLAM with submaps and loop closure and optional IMU and odometry fusion.
- **Good at:** Still capable and widely deployed in older robots; permissive licence.
- **Weak at:** Effectively unmaintained: last push January 2024 and users in 2020 reported the original team had stopped responding.
- **What people say:** A 2020 'Project status update' issue asked if Google had dropped it; the slam_toolbox author replied he had heard enough from Google employees that it would probably not be resurrected, and users suggested LeGO-LOAM, hdl_graph_slam and SegMap instead.
- **Links:** [Repo](https://github.com/cartographer-project/cartographer)
- **Discussion:** [1](https://github.com/cartographer-project/cartographer/issues/1675)
- **Popularity:** 8,025 GitHub stars · licence on record: Apache-2.0

### DSO and LSD-SLAM (direct methods)

**library** · by Jakob Engel; TU Munich · needs about 1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2014 · stale

- **What it does:** Direct SLAM methods that use image intensities instead of feature descriptors: LSD-SLAM builds semi-dense maps from monocular video and DSO is a sparse direct visual odometry.
- **Good at:** Work in low-texture scenes where feature detectors fail, and were influential for later learned systems.
- **Weak at:** No code push since 2023 and 2024; need photometric calibration, GPL.
- **Research note (no link, unverified):** No forum thread read for this entry.
- **Links:** [Repo](https://github.com/JakobEngel/dso)
- **Popularity:** 2,459 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=12947309) · [2](https://github.com/JakobEngel/dso/issues/55) · [3](https://github.com/JakobEngel/dso/issues/22)

### Gaussian-splatting SLAM (MonoGS and SplaTAM)

**neural-model** · by Imperial College London; CMU and others · scene-specific Gaussians params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: SplaTAM BSD-3-Clause; MonoGS custom non-commercial licence · released 2023-11 · stale

- **What it does:** SLAM systems that represent the map as 3D Gaussians and track the camera by differentiable rendering, giving photo-realistic maps alongside poses.
- **Good at:** Photo-realistic live maps from RGB-D (and monocular for MonoGS) cameras.
- **Weak at:** Both repositories have had no code push since mid-2024, need a capable GPU, and splats are weak as geometry.
- **What people say:** On Hacker News a commenter lamented that the only live demo for the monocular-capable system used a RealSense D455 RGB-D camera, raising the bar for people to try it; another noted Gaussians share the weaknesses of point clouds when used as geometry rather than visualisation.
- **Links:** [Repo](https://github.com/muskie82/MonoGS) · [Home](https://rmurai.co.uk/projects/GaussianSplattingSLAM/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41221218)
- **Popularity:** 2,200 GitHub stars

### GMapping and Hector SLAM

**library** · by OpenSLAM / TU Darmstadt · needs about 0.5 GB of memory (estimate) · runs on cpu, mcu · licence: See repos (BSD-style for the ROS wrappers) · released 2013 · stale

- **What it does:** Classic 2D laser SLAM: GMapping uses a Rao-Blackwellised particle filter with odometry, Hector SLAM scan-matches without odometry.
- **Good at:** Run on tiny computers, beginner-friendly ROS tutorials.
- **Weak at:** Superseded by slam_toolbox for new ROS 2 work.
- **Research note (no link, unverified):** No forum thread read for this entry.
- **Links:** [Repo](https://github.com/tu-darmstadt-ros-pkg/hector_slam)
- **Popularity:** 747 GitHub stars
- **Discussions that name it:** [1](https://github.com/tu-darmstadt-ros-pkg/hector_slam/issues/62) · [2](https://github.com/tu-darmstadt-ros-pkg/hector_slam/issues/33) · [3](https://github.com/tu-darmstadt-ros-pkg/hector_slam/pull/86) · [4](https://github.com/tu-darmstadt-ros-pkg/hector_slam/pull/87) · [5](https://github.com/tu-darmstadt-ros-pkg/hector_slam/pull/45)

### Kalibr

**library** · by ETH Zurich ASL · needs about 2 GB of memory (estimate) · runs on cpu · licence: BSD-style with advertising clause · released 2014 · stale

- **What it does:** Calibration toolbox for multi-camera, camera-IMU, multi-IMU and rolling-shutter parameters, used to feed SLAM systems such as Basalt and OpenVINS.
- **Good at:** Spatial and temporal camera-IMU calibration.
- **Weak at:** ROS1 only; last news entry on the page is November 2022.
- **Research note (no link, unverified):** No forum thread read. Page shows 119 open issues.
- **Links:** [Repo](https://github.com/ethz-asl/kalibr)
- **Popularity:** 5,849 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Rolling Shutter Camera Calibration: Full intrinsic calibration (projection, distortion and shutter parameters) of rolling shutter cameras.” [source](https://github.com/ethz-asl/kalibr)
- **Discussions that name it:** [1](https://github.com/ethz-asl/kalibr/issues/64) · [2](https://github.com/ethz-asl/kalibr/pull/175)

### ORB-SLAM2

**library** · by Raul Mur-Artal and Juan Tardos · needs about 1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2016-01 · superseded

- **What it does:** Real-time monocular, stereo and RGB-D SLAM with loop detection and relocalisation; the base for many forks and for OpenVSLAM.
- **Good at:** Small and easy to read, still used as a teaching baseline.
- **Weak at:** No inertial support and no multi-map handling; superseded by ORB-SLAM3.
- **Links:** [Repo](https://github.com/raulmur/ORB_SLAM2)
- **Popularity:** 10,285 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “ORB-SLAM2 is a real-time SLAM library for Monocular, Stereo and RGB-D cameras that computes the camera trajectory and a sparse 3D reconstruction (in the stereo and RGB-D case with true scale).” [source](https://github.com/raulmur/ORB_SLAM2)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=30679529) · [2](https://news.ycombinator.com/item?id=30679903) · [3](https://github.com/raulmur/ORB_SLAM2/issues/19) · [4](https://github.com/raulmur/ORB_SLAM2/issues/220) · [5](https://github.com/raulmur/ORB_SLAM2/issues/68)

### VINS-Mono and VINS-Fusion

**library** · by HKUST Aerial Robotics Group · needs about 1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2017-05 · stale

- **What it does:** Optimisation-based visual-inertial estimators for monocular and stereo cameras, with loop closure and GPS fusion in VINS-Fusion.
- **Good at:** Popular drone-research baselines with ROS packages.
- **Weak at:** No code pushes since 2024; ROS 1 era, GPL.
- **Research note (no link, unverified):** No forum thread read for this entry.
- **Links:** [Repo](https://github.com/HKUST-Aerial-Robotics/VINS-Fusion)
- **Popularity:** 4,803 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “VINS-Fusion is an optimization-based multi-sensor state estimator, which achieves accurate self-localization for autonomous applications (drones, cars, and AR/VR).” [source](https://github.com/HKUST-Aerial-Robotics/VINS-Fusion)
- **Discussions that name it:** [1](https://github.com/HKUST-Aerial-Robotics/VINS-Fusion/issues/36) · [2](https://github.com/HKUST-Aerial-Robotics/VINS-Fusion/issues/57) · [3](https://github.com/HKUST-Aerial-Robotics/VINS-Fusion/issues/6) · [4](https://github.com/HKUST-Aerial-Robotics/VINS-Fusion/issues/53) · [5](https://github.com/HKUST-Aerial-Robotics/VINS-Fusion/issues/41)

## Where to watch

- github.com/introlab/rtabmap
- github.com/SteveMacenski/slam_toolbox and Nav2
- github.com/hku-mars and github.com/koide3
- github.com/princeton-vl
- github.com/MIT-SPARK
- ROS Discourse (discourse.ros.org)
- r/robotics
- r/ROS
- OpenCV 5 ptcloud module (TSDF and visual odometry)
