# Camera calibration and fiducial markers (OpenCV calib, Kalibr, AprilTag, ArUco)

*Family: [Classic CV, audio signal & search engines (pre-deep-learning)](README.md) · 14 entries · maturity: mature · researched 2026-12-02*

Recover a camera's lens and pose parameters (and its position relative to other cameras, IMUs, LiDARs or robot arms) from images of known patterns, and detect printed square markers to give a camera a known reference in the scene.

**Uses:** Intrinsic and distortion calibration before any measurement or SLAM; Camera-IMU and multi-camera rig calibration for robots and drones; Marker-based robot localisation and AR anchoring; Hand-eye calibration of a camera on a robot arm; Targetless LiDAR-camera extrinsic calibration

## State of play

This whole area is classical geometry and optimisation, not neural networks, and the tools have barely changed shape in a decade. OpenCV (calib3d plus the ArUco/ChArUco module) is the default for single cameras, AprilTag is the default fiducial for robotics, and Kalibr is the usual answer for camera-IMU and multi-camera rigs, although it is still ROS 1 only. Newer toolkits such as mrcal (strong on lens models and uncertainty estimates) and direct_visual_lidar_calibration (no target needed) fill specific gaps. OpenCV maintainers have an open proposal to overhaul the ArUco module for OpenCV 5.0. Recurring problems are bad results from poor capture technique rather than software, ROS 1 end-of-life friction, and ROS 2 ports lagging behind. No neural model is needed or widely used here.

## What's still missing

Kalibr has no ROS 2 port in its repo, and no single open tool covers camera, IMU, LiDAR and radar rigs with easy-to-read quality diagnostics.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AprilTag (AprilTag 3 C library)](#apriltag-apriltag-3-c-library) | library | 0.1 GB | ≤16 GB | cpu, phone, browser | BSD-2-Clause | active |
| [apriltag_ros (ROS 2 node)](#apriltag_ros-ros-2-node) | library | 0.2 GB | ≤16 GB | cpu | MIT | maintained |
| [Basalt (camera-IMU calibration tools)](#basalt-camera-imu-calibration-tools) | library | 1 GB | ≤16 GB | cpu, apple | BSD-3-Clause | maintained |
| [direct_visual_lidar_calibration](#direct_visual_lidar_calibration) | library | 4 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [easy_handeye](#easy_handeye) | library | 0.5 GB | ≤16 GB | cpu | see LICENSE.md in repo (not confirmed) | maintained |
| [Kalibr](#kalibr) | library | 2 GB | ≤16 GB | cpu | BSD-style (with advertising and no-endorsement clauses) | maintained |
| [mrcal](#mrcal) | library | 1 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [OpenCV calib3d with ArUco / ChArUco](#opencv-calib3d-with-aruco--charuco) | library | 0.1 GB | ≤16 GB | cpu, phone, browser, apple | Apache-2.0 | active |
| [pupil-apriltags](#pupil-apriltags) | library | 0.1 GB | ≤16 GB | cpu | BSD-style (inherits AprilTag; check the repo LICENSE) | maintained |
| [TagSLAM](#tagslam) | library | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [Ubiquity Robotics fiducials](#ubiquity-robotics-fiducials) | library | 0.2 GB | ≤16 GB | cpu | BSD-3-Clause | maintained |
| [Zhang-style checkerboard calibration](#zhang-style-checkerboard-calibration) | classical-method | 0.1 GB | ≤16 GB | cpu, phone, browser, mcu | n/a (published method) | maintained |
| [CamOdoCal](#camodocal) | library | 1 GB | ≤16 GB | cpu | see LICENSE.txt in repo (not confirmed) | stale |
| [STag](#stag) | library | 0.1 GB | ≤16 GB | cpu | MIT | stale |

## Entries

### AprilTag (AprilTag 3 C library)

**library** · by APRIL Robotics Lab, University of Michigan / AprilRobotics · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser · licence: BSD-2-Clause · released 2011 · active

- **What it does:** A visual fiducial system: detects square tags and returns each tag's ID and 3D pose relative to the camera. The C library has no external dependencies and is described as able to run in real time on phone-grade processors.
- **Good at:** Robust, fast marker detection for robot localisation, calibration targets and tracking; many tag families including ones for small tags.
- **Weak at:** Missed or ghost detections in low light, with rotated or occluded tags; official support is Linux only (Windows works for many users).
- **What people say:** Open issues are mostly about missed detections on clearly visible tags, ghost tags, low-light detection, slow frame rates on a Jetson Nano and questions about improving pose accuracy over a generic PnP solve.
- **Links:** [Repo](https://github.com/AprilRobotics/apriltag) · [Home](https://april.eecs.umich.edu/software/apriltag)
- **Discussion:** [1](https://github.com/AprilRobotics/apriltag/issues)
- **Popularity:** 2,638 GitHub stars
- **Discussions that name it:** [1](https://github.com/AprilRobotics/apriltag/pull/95) · [2](https://github.com/AprilRobotics/apriltag/issues/109)

### apriltag_ros (ROS 2 node)

**library** · by community (Christian Rauch) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · maintained

- **What it does:** A ROS 2 node that runs AprilTag detection on rectified images and publishes tag poses on /tf and a detections topic. Can run standalone or as a composable node.
- **Good at:** Dropping marker detection into a ROS 2 robot stack.
- **Weak at:** Needs rectified images and camera_info; ROS 2 only.
- **What people say:** A ROS 2 node for AprilTag detection that publishes tag poses on tf. A PR adds tag bundles solved with PnP, configured by tag IDs, sizes and transforms. On AprilTags generally, practitioners note they hold up well at range but degrade under fast motion and motion blur, and need markers large enough in frame.
- **Links:** [Repo](https://github.com/christianrauch/apriltag_ros)
- **Discussion:** [1](https://github.com/christianrauch/apriltag_ros/pull/59) · [2](https://news.ycombinator.com/item?id=28257006)
- **Popularity:** 387 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “This ROS 2 node uses the AprilTag library to detect AprilTags in images and publish their pose, id and additional metadata.” [source](https://github.com/christianrauch/apriltag_ros)
- **Discussions that name it:** [1](https://github.com/christianrauch/apriltag_ros/issues/47) · [2](https://github.com/christianrauch/apriltag_ros/issues/43)

### Basalt (camera-IMU calibration tools)

**library** · by TUM / Vladyslav Usenko · needs about 1 GB of memory (estimate) · runs on cpu, apple · licence: BSD-3-Clause · released unknown · maintained

- **What it does:** Visual-inertial odometry library that also ships camera, camera-IMU and motion-capture calibration tools, built around a double-sphere camera model and B-spline trajectories.
- **Good at:** Calibrating wide-angle cameras together with an IMU and consuming Kalibr datasets.
- **Weak at:** GitHub copy is a mirror; issues go to GitLab.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/VladyslavUsenko/basalt)
- **Popularity:** 1,045 GitHub stars · licence on record: BSD-3-Clause

### direct_visual_lidar_calibration

**library** · by community (Kenji Koide) · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023 · maintained

- **What it does:** Targetless LiDAR-camera extrinsic calibration from a single LiDAR scan and image pair using pixel-level direct registration. Works with spinning and non-repetitive LiDARs and pinhole, fisheye or omnidirectional cameras; SuperGlue is optional.
- **Good at:** Getting a LiDAR-camera calibration without printing a target, with no initial guess.
- **Weak at:** Heavy dependency list (ROS, PCL, GTSAM, Ceres); about 70 open issues.
- **What people say:** A targetless LiDAR-camera calibration tool with reported build and setup problems, including CMake and Boost errors during install, a Docker initial-guess error, and a Blickfield lidar where the bag's intensity field was not read. A Velodyne 16-line calibration reportedly did not complete. Requests include a ROS 2 camera-LiDAR fusion node and better fisheye support.
- **Links:** [Repo](https://github.com/koide3/direct_visual_lidar_calibration)
- **Discussion:** [1](https://github.com/koide3/direct_visual_lidar_calibration/issues/14) · [2](https://github.com/koide3/direct_visual_lidar_calibration/issues/83) · [3](https://github.com/koide3/direct_visual_lidar_calibration/issues/85) · [4](https://github.com/koide3/direct_visual_lidar_calibration/issues/13) · [5](https://github.com/koide3/direct_visual_lidar_calibration/issues/48)
- **Popularity:** 1,617 GitHub stars
- **Discussions that name it:** [1](https://github.com/koide3/direct_visual_lidar_calibration/issues/23)

### easy_handeye

**library** · by IFL-CAMP, TU Munich · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: see LICENSE.md in repo (not confirmed) · released unknown · maintained

- **What it does:** ROS package and GUI to compute eye-in-hand or eye-on-base hand-eye calibration between a camera and a robot, using OpenCV's solvers (Tsai-Lenz, Park, Horaud, Andreff, Daniilidis), and publish the result as a tf transform.
- **Good at:** Quickly calibrating a camera on a robot arm with a marker.
- **Weak at:** ROS 1 original; a separate easy_handeye2 repo is the ROS 2 development version.
- **What people say:** Used for hand-eye calibration of a gripper and a Kinect 2 camera mounted on a UR robot arm.
- **Links:** [Repo](https://github.com/IFL-CAMP/easy_handeye)
- **Discussion:** [1](https://github.com/IFL-CAMP/easy_handeye/issues/32)
- **Popularity:** 1,181 GitHub stars
- **Discussions that name it:** [1](https://github.com/IFL-CAMP/easy_handeye/issues/137) · [2](https://github.com/IFL-CAMP/easy_handeye/issues/69) · [3](https://github.com/IFL-CAMP/easy_handeye/issues/19)

### Kalibr

**library** · by ETH Zurich Autonomous Systems Lab · needs about 2 GB of memory (estimate) · runs on cpu · licence: BSD-style (with advertising and no-endorsement clauses) · released 2013 · maintained

- **What it does:** Toolbox for multi-camera intrinsic and extrinsic calibration, camera-IMU spatial and temporal calibration, IMU-IMU calibration and rolling-shutter camera calibration, using an AprilGrid target.
- **Good at:** The reference tool for camera-IMU rigs on drones and robots, including time offsets.
- **Weak at:** ROS 1 only (Docker images for Ubuntu 16.04 to 20.04); initialisation failures on unusual setups; hard to judge whether a result is good.
- **What people say:** Recent issues include crashes during pinhole and EUCM intrinsic initialisation, broken dataset downloads, a Raspberry Pi 5 convergence problem, and people asking how to use results in a ROS 2 state estimator or whether their calibration is fine.
- **Links:** [Repo](https://github.com/ethz-asl/kalibr)
- **Discussion:** [1](https://github.com/ethz-asl/kalibr/issues)
- **Popularity:** 5,849 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Multi-Camera Calibration: Intrinsic and extrinsic calibration of a camera-systems with non-globally shared overlapping fields of view with support for a wide range of camera models.” “Rolling Shutter Camera Calibration: Full intrinsic calibration (projection, distortion and shutter parameters) of rolling shutter cameras.” [source](https://github.com/ethz-asl/kalibr)
- **Discussions that name it:** [1](https://github.com/ethz-asl/kalibr/issues/64) · [2](https://github.com/ethz-asl/kalibr/pull/175)

### mrcal

**library** · by Caltech JPL (Dima Kogan) · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released unknown · maintained

- **What it does:** A general toolkit for camera calibration and structure-from-motion style problems, with C and Python libraries and command-line tools such as mrcal-calibrate-cameras. Topics include lens modelling and uncertainty quantification.
- **Good at:** Rich lens models and quantifying how trustworthy a calibration is.
- **Weak at:** Smaller user base and less tutorial material than OpenCV.
- **What people say:** A calibration toolkit valued for high-precision lens models with uncertainty quantification. One user says its splined models fit every lens better than simpler models and that its validation shows this explicitly. Another user has used it for some time and says it inspired their own lens tool. A long-standing request is for a native Windows MSVC build.
- **Links:** [Repo](https://github.com/dkogan/mrcal)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40585332) · [2](https://news.ycombinator.com/item?id=47238396) · [3](https://github.com/dkogan/mrcal/issues/12)
- **Popularity:** 344 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40585152) · [2](https://news.ycombinator.com/item?id=47223245) · [3](https://news.ycombinator.com/item?id=50233712)

### OpenCV calib3d with ArUco / ChArUco

**library** · by OpenCV · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser, apple · licence: Apache-2.0 · released 2000 · active

- **What it does:** The standard open-source toolbox for checkerboard and ChArUco camera calibration (pinhole and fisheye) and for detecting ArUco markers and boards. ChArUco combines ArUco markers inside a checkerboard so corners are labelled and usable even when partly hidden.
- **Good at:** Calibrating one camera quickly from a printed board; marker detection that runs on almost any CPU, phone or browser; huge amount of tutorials and bindings.
- **Weak at:** Calibrating camera rigs with IMUs; giving uncertainty estimates for the result; detection is sensitive to settings and image size.
- **What people say:** The issue tracker shows users hitting inconsistent ChArUco calibration and corner-detection results across versions and platforms, and detection varying with image size. Maintainers have an open RFC to overhaul ArUco for OpenCV 5.0.
- **Links:** [Repo](https://github.com/opencv/opencv) · [Home](https://github.com/opencv/opencv_contrib/tree/4.x/modules/aruco)
- **Discussion:** [1](https://github.com/opencv/opencv/issues?q=is%3Aissue+aruco)
- **Popularity:** 91,819 GitHub stars · licence on record: Apache-2.0

### pupil-apriltags

**library** · by Pupil Labs · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: BSD-style (inherits AprilTag; check the repo LICENSE) · released unknown · maintained

- **What it does:** Python bindings for the AprilTag 3 library with pre-built wheels, installable with pip. Originated in duckietown's apriltags3-py.
- **Good at:** Getting AprilTag detection into a Python script in one pip install.
- **Weak at:** Thin wrapper only; no calibration tooling; the Releases page is empty so version tracking is by PyPI.
- **What people say:** Python bindings for AprilTag 3 with prebuilt wheels, though reported install and runtime problems are common. Reports include a DLL 'Could not find module' error on Windows with Python 3.8 and later (a fix PR addresses it), a wheel build that stalls on Windows, a segfault on exit on a Raspberry Pi 4 with Python 3.7, and no detections on some tagStandard52h13 and tagCircle21h7 test images.
- **Links:** [Repo](https://github.com/pupil-labs/apriltags)
- **Discussion:** [1](https://github.com/pupil-labs/apriltags/pull/48) · [2](https://github.com/pupil-labs/apriltags/issues/38) · [3](https://github.com/pupil-labs/apriltags/issues/34) · [4](https://github.com/pupil-labs/apriltags/issues/41) · [5](https://github.com/pupil-labs/apriltags/issues/32)
- **Popularity:** 170 GitHub stars
- **Discussions that name it:** [1](https://github.com/pupil-labs/apriltags/issues/30)

### TagSLAM

**library** · by community (Bernd Pfrommer) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released unknown · maintained

- **What it does:** Uses AprilTag detections from one or more cameras (plus optional odometry) to estimate camera and tag poses, from a rosbag or live. Includes a node that synchronises detections across cameras.
- **Good at:** Marker-based mapping and localisation with multiple cameras.
- **Weak at:** The ROS 2 version is marked work in progress with documentation to follow.
- **What people say:** One reported problem is a 'bayes tree node not found' error when tuning TagSLAM on a bag file from a Gazebo simulation, with markers placed in the global frame and odometry from the simulator.
- **Links:** [Repo](https://github.com/berndpfrommer/tagslam)
- **Discussion:** [1](https://github.com/berndpfrommer/tagslam/issues/33)
- **Popularity:** 378 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/berndpfrommer/tagslam/issues/38) · [2](https://github.com/berndpfrommer/tagslam/issues/8) · [3](https://github.com/berndpfrommer/tagslam/issues/9) · [4](https://github.com/berndpfrommer/tagslam/issues/5)

### Ubiquity Robotics fiducials

**library** · by Ubiquity Robotics · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released unknown · maintained

- **What it does:** A ROS package for fiducial-marker SLAM: ceiling or floor markers let a robot find its location, and the system builds a marker map from pairs seen in the same image.
- **Good at:** Cheap indoor robot localisation with printed markers and one camera.
- **Weak at:** Needs markers deployed in the space; ROS only.
- **What people say:** A ROS fiducial-marker SLAM package, since ported to ROS 2 Foxy, that gained parameters to ignore fiducial IDs and override marker sizes. One reported issue is pose jumps of about 180 degrees around the x-axis when a floor marker sits in the image centre. Fisheye support was added because the original algorithm did not undistort fisheye images.
- **Links:** [Repo](https://github.com/UbiquityRobotics/fiducials)
- **Discussion:** [1](https://github.com/UbiquityRobotics/fiducials/issues/223) · [2](https://github.com/UbiquityRobotics/fiducials/pull/248) · [3](https://github.com/UbiquityRobotics/fiducials/pull/113) · [4](https://github.com/UbiquityRobotics/fiducials/pull/232)
- **Popularity:** 284 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/UbiquityRobotics/fiducials/pull/167) · [2](https://github.com/UbiquityRobotics/fiducials/pull/243)

### Zhang-style checkerboard calibration

**classical-method** · by community · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser, mcu · licence: n/a (published method) · released 2000 · maintained

- **What it does:** Estimates a camera's focal length, principal point and lens distortion from several views of a flat checkerboard, then refines everything by minimising reprojection error. It is the method behind most calibrate-camera buttons and OpenCV's calibrateCamera.
- **Good at:** Cheap, repeatable single-camera calibration with a printed board.
- **Weak at:** Needs varied board poses to be accurate; weak on very wide fisheye lenses unless a fisheye model is used.
- **Research note (no link, unverified):** It is the baseline that the newer tools above are compared against in their own documentation.
- **Links:** [Paper](https://www.microsoft.com/en-us/research/publication/a-flexible-new-technique-for-camera-calibration/)

### CamOdoCal

**library** · by ETH Zurich (Lionel Heng et al.) · needs about 1 GB of memory (estimate) · runs on cpu · licence: see LICENSE.txt in repo (not confirmed) · released unknown · stale

- **What it does:** C++ library for generic camera intrinsic calibration (pinhole, unified Mei model, equidistant fisheye) and extrinsic self-calibration of multi-camera rigs using odometry.
- **Good at:** Self-calibrating a car or robot camera rig from driving data without a target.
- **Weak at:** Older code base; the page shows no recent activity dates.
- **Links:** [Repo](https://github.com/hengli/camodocal)
- **Popularity:** 1,308 GitHub stars
- **Discussions that name it:** [1](https://github.com/hengli/camodocal/pull/53) · [2](https://github.com/hengli/camodocal/issues/47) · [3](https://github.com/hengli/camodocal/issues/90) · [4](https://github.com/hengli/camodocal/issues/82)

### STag

**library** · by community (Burak Benligiray) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · stale

- **What it does:** A stable fiducial marker system designed for steady pose estimates. The original repository says it is no longer actively maintained and points to a maintained fork and Python package.
- **Good at:** Marker pose stability.
- **Weak at:** Original repo is not maintained.
- **Research note (no link, unverified):** Maintainer states in the README that the repo is no longer actively maintained.
- **Links:** [Repo](https://github.com/bbenligiray/stag)
- **Popularity:** 230 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/bbenligiray/stag/issues/29) · [2](https://github.com/bbenligiray/stag/issues/15) · [3](https://github.com/bbenligiray/stag/issues/10)

## Where to watch

- github.com/opencv/opencv issues for the ArUco 2.0 / OpenCV 5 overhaul
- github.com/AprilRobotics
- github.com/ethz-asl/kalibr
- r/computervision
- r/robotics
- ROS Discourse
