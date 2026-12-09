# Kalman filters and state estimation

*Family: [Time series, tabular & classic ML](README.md) · 34 entries · maturity: mature · researched 2026-12-02*

Recursively fuse noisy sensor readings with a motion model to keep a running best estimate of a hidden state such as position, velocity or a smoothed time-series level.

**Uses:** drone and robot localisation (IMU + GPS + wheel odometry); object tracking behind detectors; smoothing and forecasting noisy sensor streams; state-space time-series models (structural trend/seasonal); LiDAR/visual-inertial odometry; microcontroller sensor fusion

## State of play

The maths is decades old and the core filters (KF, EKF, UKF, particle, smoothers) are everywhere; the interesting changes are in packaging. FilterPy, the teaching library behind a famous Python book, shipped a long-awaited v2.0.0 in October 2026 after users had spent years asking for a release newer than 2018's 1.4.5. pykalman was handed to the sktime organisation and has made post-handover releases, while JAX-based Dynamax and the defence-lab Stone Soup framework cover differentiable state-space models and multi-target tracking. In robotics the real-world estimators live inside flight stacks and ROS packages (PX4 EKF2, ArduPilot EKF3, robot_localization, FAST-LIO), where most user pain is frames, timing and covariance tuning rather than the filter itself. Neural hybrids such as KalmanNet are research code with thin maintenance; nobody ships them as products. Everything here fits in megabytes of RAM, so the 16 GB limit never bites. Camera tracking is the other big home of Kalman filters: SORT, ByteTrack and OC-SORT each pair a per-object Kalman filter with matching, and BoxMOT and Roboflow trackers package them (BoxMOT is AGPL-3.0, Roboflow trackers Apache-2.0). On microcontrollers, Madgwick-style orientation filters such as Fusion are used far more than full EKFs.

## What's still missing

No maintained, permissively licensed neural-Kalman hybrid with a model card; KalmanNet-style code has no stated licence. Few outside-the-repo community threads were located in this pass.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [adskalman (Rust)](#adskalman-rust) | library | 1 MB | ≤16 GB | cpu, mcu | Apache-2.0 OR MIT | active |
| [AHRS (Python)](#ahrs-python) | library | 50 MB | ≤16 GB | cpu, apple | MIT | active |
| [ArduPilot EKF3](#ardupilot-ekf3) | library | 10 MB | ≤16 GB | mcu, cpu | GPL-3.0 | active |
| [BoxMOT](#boxmot) | library | 1 GB | ≤16 GB | cpu, nvidia, apple | AGPL-3.0 | active |
| [Ceres Solver](#ceres-solver) | library | 0.5 GB | ≤16 GB | cpu, apple, phone | BSD-3-Clause | active |
| [Dynamax](#dynamax) | library | 0.5 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [FAST-LIO / FAST-LIO2](#fast-lio--fast-lio2) | library | 2 GB | ≤16 GB | cpu, nvidia, phone | GPL-2.0 | maintained |
| [FilterPy](#filterpy) | library | 50 MB | ≤16 GB | cpu, apple, nvidia, amd | MIT | active |
| [Fusion (xioTechnologies)](#fusion-xiotechnologies) | library | 0 MB | ≤16 GB | mcu, cpu | MIT | active |
| [g2o](#g2o) | library | 0.5 GB | ≤16 GB | cpu, apple | BSD-3-Clause for the core; some parts LGPL-2.1+ or GPL | active |
| [GLIM](#glim) | library | 4 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [GTSAM](#gtsam) | library | 0.5 GB | ≤16 GB | cpu, apple, phone | BSD (simplified); bundles third-party libraries with their own licences | active |
| [KF-GINS](#kf-gins) | library | 50 MB | ≤16 GB | cpu | GPL-3.0 | maintained |
| [LIO-SAM](#lio-sam) | library | 2 GB | ≤16 GB | cpu, nvidia | BSD-3-Clause | maintained |
| [Norfair](#norfair) | library | 0.1 GB | ≤16 GB | cpu, nvidia, apple | BSD-3-Clause | maintained |
| [OC-SORT](#oc-sort) | library | 0.1 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [OpenCV cv::KalmanFilter](#opencv-cvkalmanfilter) | library | 10 MB | ≤16 GB | cpu, phone, browser, mcu | Apache-2.0 | active |
| [OpenVINS](#openvins) | library | 1 GB | ≤16 GB | cpu, phone | GPL-3.0 | maintained |
| [particles (SMC)](#particles-smc) | library | 0.2 GB | ≤16 GB | cpu, apple | MIT | maintained |
| [PX4 EKF2](#px4-ekf2) | library | 10 MB | ≤16 GB | mcu, cpu | BSD-3-Clause | active |
| [pykalman](#pykalman) | library | 50 MB | ≤16 GB | cpu, apple, nvidia, amd | BSD-3-Clause (utils.py carries a separate licence file) | maintained |
| [Roboflow trackers](#roboflow-trackers) | library | 0.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [robot_localization](#robot_localization) | library | 0.1 GB | ≤16 GB | cpu, phone | BSD-3-Clause | maintained |
| [simdkalman](#simdkalman) | library | 50 MB | ≤16 GB | cpu, apple, nvidia, amd | MIT | maintained |
| [statsmodels state-space (SARIMAX, UnobservedComponents, DynamicFactor)](#statsmodels-state-space-sarimax-unobservedcomponents-dynamicfactor) | library | 0.2 GB | ≤16 GB | cpu, apple, nvidia, amd | BSD-3-Clause | active |
| [Stone Soup](#stone-soup) | library | 0.5 GB | ≤16 GB | cpu, apple, nvidia, amd | MIT | active |
| [TinyEKF](#tinyekf) | library | 0 MB | ≤16 GB | mcu, cpu | MIT | maintained |
| [ByteTrack](#bytetrack) | library | 0.5 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [Invariant EKF (inekf)](#invariant-ekf-inekf) | library | 10 MB | ≤16 GB | cpu | BSD-3-Clause | stale |
| [KalmanNet](#kalmannet) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia | none stated in repository | stale |
| [mherb/kalman (C++ templates)](#mherbkalman-c-templates) | library | 1 MB | ≤16 GB | cpu | MIT | stale |
| [ORB-SLAM3](#orb-slam3) | library | 2 GB | ≤16 GB | cpu | GPL-3.0 | stale |
| [SORT](#sort) | library | 0.1 GB | ≤16 GB | cpu | GPL-3.0 | stale |
| [VINS-Fusion](#vins-fusion) | library | 2 GB | ≤16 GB | cpu | GPL-3.0 | stale |

## Entries

### adskalman (Rust)

**library** · by Strawlab (Andrew Straw) · needs about 1 MB of memory (estimate) · runs on cpu, mcu · licence: Apache-2.0 OR MIT · released 2020-05 · active

- **What it does:** Rust Kalman filter and Rauch-Tung-Striebel smoother on nalgebra with compile-time dimension checking and no_std support.
- **Good at:** Type-safe, allocation-free filtering in Rust firmware or services.
- **Weak at:** Linear filter only; small community.
- **What people say:** Most-commented GitHub issues (read this pass): "Covariance Matrix Symmetry assertion." (5 comments); "Question on how to implement simple kalman filter" (5 comments).
- **Links:** [Repo](https://github.com/strawlab/adskalman-rs)
- **Discussion:** [1](https://github.com/strawlab/adskalman-rs/issues/18) · [2](https://github.com/strawlab/adskalman-rs/issues/20)
- **Popularity:** 91 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=29477982) · [2](https://github.com/strawlab/adskalman-rs/issues/19)

### AHRS (Python)

**library** · by Mario Garcia (Mayitzin) · needs about 50 MB of memory (estimate) · runs on cpu, apple · licence: MIT · released 2019-04 · active

- **What it does:** Python collection of attitude estimators (Madgwick, Mahony, complementary, EKF and others) with helper maths for quaternions and sensor data.
- **Good at:** Comparing orientation filters on logged IMU data.
- **Weak at:** Not meant for embedded deployment; the EKF path has had bug reports.
- **What people say:** Top threads include a request to compare Madgwick, Mahony and EKF filters, a broadcasting error in the EKF and a data-type error with gyro input.
- **Links:** [Repo](https://github.com/Mayitzin/ahrs)
- **Discussion:** [1](https://github.com/Mayitzin/ahrs/issues/12) · [2](https://github.com/Mayitzin/ahrs/issues/32) · [3](https://github.com/Mayitzin/ahrs/issues/11)
- **Popularity:** 739 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/Mayitzin/ahrs/issues/136) · [2](https://github.com/Mayitzin/ahrs/issues/98)

### ArduPilot EKF3

**library** · by ArduPilot community · needs about 10 MB of memory (estimate) · runs on mcu, cpu · licence: GPL-3.0 · released 2013-01 (project) · active

- **What it does:** ArduPilot's navigation EKF family (EKF2/EKF3 lanes) that fuses IMU, GPS, compass, barometer and other sensors for copters, planes, rovers and subs.
- **Good at:** Large user base on cheap flight controllers; multiple parallel lanes for redundancy.
- **Weak at:** GPL-3.0 means copyleft if you fold it into your own firmware; tightly bound to the ArduPilot code base.
- **What people say:** Most-commented GitHub issues (read this pass): "Support for native FrSky telemetry" (334 comments); "Cube/Here GPS heading off by 90deg sometimes" (104 comments); "Copter: handle boat take-off and landings" (103 comments).
- **Links:** [Repo](https://github.com/ArduPilot/ardupilot)
- **Discussion:** [1](https://github.com/ArduPilot/ardupilot/issues/1587) · [2](https://github.com/ArduPilot/ardupilot/issues/6633)
- **Popularity:** 16,475 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=22878267) · [2](https://news.ycombinator.com/item?id=36973099)

### BoxMOT

**library** · by Mikel Broström and contributors · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: AGPL-3.0 · released 2020-06 · active

- **What it does:** Pluggable multi-object-tracking package that wraps BoT-SORT, ByteTrack, OC-SORT, StrongSORT and other trackers (some with ReID networks) behind one interface, with evaluation tooling.
- **Good at:** Trying several Kalman-based trackers on your own detector quickly.
- **Weak at:** AGPL-3.0 is a blocker for closed products; custom-dataset results depend heavily on tuning.
- **What people say:** By far its busiest issue (over 150 comments) is bad StrongSORT results on a custom dataset; others cover evaluating custom MOT data and a user surprised that OC-SORT scored above its deep variant.
- **Links:** [Repo](https://github.com/mikel-brostrom/boxmot)
- **Discussion:** [1](https://github.com/mikel-brostrom/boxmot/issues/669) · [2](https://github.com/mikel-brostrom/boxmot/issues/883) · [3](https://github.com/mikel-brostrom/boxmot/issues/1015)
- **Popularity:** 8,333 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Pluggable Python and C++ multi-object tracking modules for axis-aligned and oriented bounding box detections from any model.” [source](https://github.com/mikel-brostrom/boxmot)
- **Discussions that name it:** [1](https://github.com/mikel-brostrom/boxmot/issues/1620) · [2](https://github.com/mikel-brostrom/boxmot/pull/1839)

### Ceres Solver

**library** · by Google and contributors · needs about 0.5 GB of memory (estimate) · runs on cpu, apple, phone · licence: BSD-3-Clause · released 2014-01 (GitHub) · active

- **What it does:** Large-scale nonlinear least-squares library used for bundle adjustment, calibration and batch state estimation (the smoothing counterpart to filtering).
- **Good at:** Robust batch estimation with automatic differentiation and sparse solvers.
- **Weak at:** Batch rather than recursive; you must build the estimation problem yourself.
- **What people say:** Most-commented GitHub issues (read this pass): "Local Parameterization treatment of Jacobians is inefficient" (34 comments); "Improve the polynomial solvers" (29 comments); "Performance decreasing in CERES Solver v2.2.0" (27 comments).
- **Links:** [Repo](https://github.com/ceres-solver/ceres-solver) · [Home](https://ceres-solver.github.io/ceres-solver/)
- **Discussion:** [1](https://github.com/ceres-solver/ceres-solver/issues/615) · [2](https://github.com/ceres-solver/ceres-solver/issues/168)
- **Popularity:** 4,618 GitHub stars
- **When to use it, from the project's page** (picked by a model, not rewritten): “Non-linear Least Squares problems with bounds constraints.” [source](https://github.com/ceres-solver/ceres-solver)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=6607068)

### Dynamax

**library** · by probml (Kevin Murphy's group) · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2022-04 · active

- **What it does:** JAX library for probabilistic state-space models: linear-Gaussian SSMs with Kalman filtering and smoothing, EKF/UKF-style nonlinear filters, HMMs, and parameter learning by EM or gradient methods.
- **Good at:** Differentiable, jit-compiled and vmap-able filtering over many series, parameter fitting and Bayesian variants.
- **Weak at:** Tied to JAX and TensorFlow Probability version churn (a recent issue is tests breaking on JAX 0.7); smaller user base than FilterPy.
- **What people say:** The most-discussed issues are about HMMs on variable-length series, TFP/JAX incompatibilities, Rao-Blackwellised particle filtering with blackjax and an EKF example with inputs. Users mostly ask for features and compatibility, not speed complaints.
- **Links:** [Repo](https://github.com/probml/dynamax) · [Home](https://probml.github.io/dynamax/)
- **Discussion:** [1](https://github.com/probml/dynamax/issues?q=is%3Aissue+sort%3Acomments-desc)
- **Popularity:** 1,027 GitHub stars · licence on record: MIT

### FAST-LIO / FAST-LIO2

**library** · by HKU MARS Lab · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: GPL-2.0 · released 2020-10 · maintained

- **What it does:** LiDAR-inertial odometry using an iterated extended Kalman filter on a manifold with a direct point-to-map registration, built for ROS.
- **Good at:** Fast, low-latency LiDAR odometry on modest computers.
- **Weak at:** Memory growth, drift in long corridors, in-place rotations and non-default LiDARs; GPL-2.0.
- **What people say:** The busiest issues ask for ROS 2 support and for adapting it to other LiDAR and IMU brands, with recurring reports of odometry drift, memory use and trouble saving maps.
- **Links:** [Repo](https://github.com/hku-mars/FAST_LIO)
- **Discussion:** [1](https://github.com/hku-mars/FAST_LIO/issues?q=is%3Aissue+sort%3Acomments-desc)
- **Popularity:** 5,443 GitHub stars · licence on record: GPL-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “FAST-LIO (Fast LiDAR-Inertial Odometry) is a computationally efficient and robust LiDAR-inertial odometry package.” “It fuses LiDAR feature points with IMU data using a tightly-coupled iterated extended Kalman filter to allow robust navigation in fast-motion, noisy or cluttered environments where degeneration occurs.” [source](https://github.com/hku-mars/FAST_LIO)
- **Discussions that name it:** [1](https://github.com/hku-mars/FAST_LIO/issues/234) · [2](https://github.com/hku-mars/FAST_LIO/issues/25) · [3](https://github.com/hku-mars/FAST_LIO/issues/52) · [4](https://github.com/hku-mars/FAST_LIO/issues/101) · [5](https://github.com/hku-mars/FAST_LIO/issues/410)

### FilterPy

**library** · by Roger Labbe (rlabbe) · needs about 50 MB of memory (estimate) · runs on cpu, apple, nvidia, amd · licence: MIT · released 2014-07 · active

- **What it does:** NumPy/SciPy Python library with Kalman, extended, unscented, ensemble, fading-memory and g-h filters, smoothers, particle filters and discrete Bayes, written to match textbook equations line for line.
- **Good at:** Learning and prototyping: readable code, many filter types in one package, and a companion free Jupyter book.
- **Weak at:** Pure Python so slow on thousands of series; teaching clarity is prioritised over speed; vectorised batch filtering is not its aim.
- **What people say:** Issue threads show users using it to debug UKF-versus-EKF behaviour, and one such report led to a sigma-point fix merged in 2020. A request for a release newer than 1.4.5 drew replies that the pip package was out of date and buggy, and the owner closed it as fixed by the 2.0.0 release.
- **Links:** [Repo](https://github.com/rlabbe/filterpy) · [Home](https://filterpy.readthedocs.org/)
- **Discussion:** [1](https://github.com/rlabbe/filterpy/issues/277) · [2](https://github.com/rlabbe/filterpy/issues/172)
- **Popularity:** 3,908 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/rlabbe/filterpy/issues/25) · [2](https://github.com/rlabbe/filterpy/issues/42) · [3](https://github.com/rlabbe/filterpy/issues/283) · [4](https://github.com/rlabbe/filterpy/issues/154)

### Fusion (xioTechnologies)

**library** · by x-io Technologies · needs about 0 MB of memory (estimate) · runs on mcu, cpu · licence: MIT · released 2022-03 · active

- **What it does:** Small C library (with Python bindings) for IMU orientation: a Madgwick-style AHRS that fuses gyroscope, accelerometer and optional magnetometer, with gyro-bias and magnetic-rejection handling.
- **Good at:** Orientation on microcontrollers with no dynamic memory.
- **Weak at:** Orientation only (not position); yaw drifts without a magnetometer.
- **What people say:** Issue threads are mostly users asking how to apply it, why yaw differs between devices and how the output quaternion maps to NWU/ENU axes.
- **Links:** [Repo](https://github.com/xioTechnologies/Fusion)
- **Discussion:** [1](https://github.com/xioTechnologies/Fusion/issues/168) · [2](https://github.com/xioTechnologies/Fusion/issues/66) · [3](https://github.com/xioTechnologies/Fusion/issues/51)
- **Popularity:** 1,782 GitHub stars · licence on record: MIT

### g2o

**library** · by Rainer Kuemmerle and contributors · needs about 0.5 GB of memory (estimate) · runs on cpu, apple · licence: BSD-3-Clause for the core; some parts LGPL-2.1+ or GPL · released 2012-01 · active

- **What it does:** C++ general framework for graph-based nonlinear least squares, the backend of many SLAM and bundle-adjustment systems.
- **Good at:** Sparse pose-graph and bundle-adjustment optimisation.
- **Weak at:** Licensing is mixed by module; you build the problem yourself.
- **What people say:** Long threads cover the g2o_viewer tool, a segfault on a basic example and how to retrieve posterior uncertainty after optimisation.
- **Links:** [Repo](https://github.com/RainerKuemmerle/g2o)
- **Discussion:** [1](https://github.com/RainerKuemmerle/g2o/issues/151) · [2](https://github.com/RainerKuemmerle/g2o/issues/309) · [3](https://github.com/RainerKuemmerle/g2o/issues/667)
- **Popularity:** 3,484 GitHub stars
- **Discussions that name it:** [1](https://github.com/RainerKuemmerle/g2o/pull/312)

### GLIM

**library** · by Kenji Koide · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2021-11 · active

- **What it does:** Extensible 3D localisation and mapping from LiDAR point clouds with optional IMU, using GPU-accelerated scan matching and factor-graph optimisation.
- **Good at:** Dense accurate mapping with a plug-in architecture, MIT licensed.
- **Weak at:** Wants a CUDA GPU for full speed; ROS-oriented.
- **What people say:** Busy threads include a design proposal for extensible point attributes, a megathread where users post how they use it and a timestamp mismatch in saved trajectories.
- **Links:** [Repo](https://github.com/koide3/glim)
- **Discussion:** [1](https://github.com/koide3/glim/issues/290) · [2](https://github.com/koide3/glim/issues/19) · [3](https://github.com/koide3/glim/issues/52)
- **Popularity:** 1,965 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “GLIM is a versatile and extensible range-based 3D mapping framework.” “GLIM provides several estimation modules to cover use scenarios, from robust and accurate mapping with a GPU to lightweight real-time mapping with a low-specification PC like Raspberry Pi.” [source](https://github.com/koide3/glim)
- **When to use it, from the project's page** (picked by a model, not rewritten): “GLIM provides several estimation modules to cover use scenarios, from robust and accurate mapping with a GPU to lightweight real-time mapping with a low-specification PC like Raspberry Pi.” [source](https://github.com/koide3/glim)

### GTSAM

**library** · by Georgia Tech Borg Lab · needs about 0.5 GB of memory (estimate) · runs on cpu, apple, phone · licence: BSD (simplified); bundles third-party libraries with their own licences · released 2017-03 (GitHub) · active

- **What it does:** C++ library with Python bindings for factor-graph smoothing and mapping (iSAM2, fixed-lag smoothers, IMU preintegration), an optimisation-based alternative to the Kalman filter for SLAM and sensor fusion.
- **Good at:** Batch and incremental smoothing with proper manifold maths and IMU preintegration factors.
- **Weak at:** Steep learning curve; builds are fiddly and crash reports (double free) appear in discussions.
- **What people say:** Discussions centre on IMU preintegration factors, Python wrapper gaps, Windows install requests and build failures on the develop branch.
- **Links:** [Repo](https://github.com/borglab/gtsam) · [Home](https://borglab.github.io/gtsam/)
- **Discussion:** [1](https://github.com/borglab/gtsam/discussions)
- **Popularity:** 3,815 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40584059) · [2](https://news.ycombinator.com/item?id=7021121)

### KF-GINS

**library** · by i2Nav group, Wuhan University · needs about 50 MB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2022-10 · maintained

- **What it does:** Loosely coupled GNSS/INS extended Kalman filter in C++ with an open dataset and documentation.
- **Good at:** A readable, complete GNSS plus inertial navigation example.
- **Weak at:** GPL-3.0; tied to specific data formats.
- **What people say:** Few threads; users ask about dataset hardware and how to diagnose yaw drift.
- **Links:** [Repo](https://github.com/i2Nav-WHU/KF-GINS)
- **Discussion:** [1](https://github.com/i2Nav-WHU/KF-GINS/issues/2) · [2](https://github.com/i2Nav-WHU/KF-GINS/issues/18)
- **Popularity:** 1,234 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/i2Nav-WHU/KF-GINS/issues/26) · [2](https://github.com/i2Nav-WHU/KF-GINS/issues/14) · [3](https://github.com/i2Nav-WHU/KF-GINS/issues/13)

### LIO-SAM

**library** · by Tixiao Shan · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-3-Clause · released 2020-07 · maintained

- **What it does:** Tightly coupled LiDAR-inertial odometry built on a GTSAM factor graph with optional GPS and loop-closure factors, for ROS.
- **Good at:** Smooth, drift-limited LiDAR mapping with IMU and GPS factors.
- **Weak at:** Strict about IMU extrinsics and point-cloud format; ROS 1 heritage.
- **What people say:** Most-commented issues are about the extrinsicRPY description in the readme, an Ouster LiDAR/IMU error and the 'point cloud is not in dense format' NaN message, i.e. setup and sensor integration.
- **Links:** [Repo](https://github.com/TixiaoShan/LIO-SAM)
- **Discussion:** [1](https://github.com/TixiaoShan/LIO-SAM/issues/335) · [2](https://github.com/TixiaoShan/LIO-SAM/issues/94) · [3](https://github.com/TixiaoShan/LIO-SAM/issues/175)
- **Popularity:** 4,993 GitHub stars · licence on record: BSD-3-Clause
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Note that only mechanical lidars are supported by the package currently.” [source](https://github.com/TixiaoShan/LIO-SAM)
- **Discussions that name it:** [1](https://github.com/TixiaoShan/LIO-SAM/issues/220)

### Norfair

**library** · by Tryolabs · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: BSD-3-Clause · released 2020-07 · maintained

- **What it does:** Python multi-object tracker that attaches to any detector and uses Kalman-style motion filters to keep identities across frames.
- **Good at:** Quickly adding tracking to YOLO-style detectors with minimal code.
- **Weak at:** Last release April 2025; not a full tracking-benchmark stack.
- **What people say:** Most-commented GitHub issues (read this pass): "Embeddings in TrackedObject" (19 comments); "How to evalaute norfair on my own dataset ?" (18 comments); "Darknet integration" (16 comments).
- **Links:** [Repo](https://github.com/tryolabs/norfair) · [Home](https://tryolabs.github.io/norfair/)
- **Discussion:** [1](https://github.com/tryolabs/norfair/issues/36) · [2](https://github.com/tryolabs/norfair/issues/42)
- **Popularity:** 2,710 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “Norfair is a customizable lightweight Python library for real-time multi-object tracking.” [source](https://github.com/tryolabs/norfair)
- **Discussions that name it:** [1](https://github.com/tryolabs/norfair/pull/211)

### OC-SORT

**library** · by Jinkun Cao and co-authors (noahcao) · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022-03 · maintained

- **What it does:** SORT variant that re-updates the Kalman filter from real observations after an occlusion, so motion noise does not build up while a target is hidden.
- **Good at:** Non-linear motion and occlusions in crowded scenes without any appearance network.
- **Weak at:** Motion-only: it cannot tell similar-looking people apart after long gaps.
- **What people say:** Issues discuss combining it with ByteTrack, running the DanceTrack evaluation and a groundtruth-comparison error in the evaluation script.
- **Links:** [Repo](https://github.com/noahcao/OC_SORT)
- **Discussion:** [1](https://github.com/noahcao/OC_SORT/issues/12) · [2](https://github.com/noahcao/OC_SORT/issues/20) · [3](https://github.com/noahcao/OC_SORT/issues/44)
- **Popularity:** 1,167 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Observation-Centric SORT (OC-SORT) is a pure motion-model-based multi-object tracker.” [source](https://github.com/noahcao/OC_SORT)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It aims to improve tracking robustness in crowded scenes and when objects are in non-linear motion.” [source](https://github.com/noahcao/OC_SORT)
- **Discussions that name it:** [1](https://github.com/noahcao/OC_SORT/pull/96)

### OpenCV cv::KalmanFilter

**library** · by OpenCV · needs about 10 MB of memory (estimate) · runs on cpu, phone, browser, mcu · licence: Apache-2.0 · released unknown · active

- **What it does:** Small built-in linear Kalman filter class in OpenCV, often used to smooth tracked points or box centres.
- **Good at:** Zero extra dependencies when you are already using OpenCV for tracking.
- **Weak at:** Linear only (EKF requires your own code); few diagnostics.
- **What people say:** Most-commented GitHub issues (read this pass): "Plan-V4D: A task graph engine with support for 2D/3D graphics as well as G…" (113 comments); "Issues with recognition whilst using IP Stream only" (99 comments); "VideoCapture::set (CAP_PROP_POS_FRAMES, frameNumber) not exact in opencv 3…" (87 comments).
- **Links:** [Repo](https://github.com/opencv/opencv) · [Home](https://opencv.org)
- **Discussion:** [1](https://github.com/opencv/opencv/issues/22923) · [2](https://github.com/opencv/opencv/issues/8188)
- **Popularity:** 91,819 GitHub stars · licence on record: Apache-2.0

### OpenVINS

**library** · by RPNG, University of Delaware · needs about 1 GB of memory (estimate) · runs on cpu, phone · licence: GPL-3.0 · released 2019-01 · maintained

- **What it does:** Research platform for visual-inertial navigation built on a multi-state constraint Kalman filter (MSCKF) with calibration and simulation tools.
- **Good at:** Filter-based visual-inertial odometry with online calibration.
- **Weak at:** GPL-3.0; last tagged release in 2023.
- **What people say:** Most-commented GitHub issues (read this pass): "Discrete Orientation Error State Derivation" (25 comments); "Camera frame moves crazy in RVIZ with D435i" (23 comments); "Gazebo simulation: Assertion `!found_neg' failed." (21 comments).
- **Links:** [Repo](https://github.com/rpng/open_vins) · [Home](https://docs.openvins.com)
- **Discussion:** [1](https://github.com/rpng/open_vins/issues/112) · [2](https://github.com/rpng/open_vins/issues/64)
- **Popularity:** 3,209 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/rpng/open_vins/issues/244) · [2](https://github.com/rpng/open_vins/issues/239) · [3](https://github.com/rpng/open_vins/issues/350)

### particles (SMC)

**library** · by Nicolas Chopin · needs about 0.2 GB of memory (estimate) · runs on cpu, apple · licence: MIT · released 2018-11 · maintained

- **What it does:** Python sequential Monte Carlo library: bootstrap and guided particle filters, particle smoothers and PMCMC for nonlinear or non-Gaussian state-space models.
- **Good at:** Particle filtering where the Kalman family fails (multimodal, nonlinear).
- **Weak at:** Research-oriented; no ready tracker or sensor stack.
- **What people say:** Most-commented GitHub issues (read this pass): "Is there a fast way to define a vector of parameters?" (17 comments); "multiSMC functions not ok" (16 comments); "Customizing MH Kernel for SMC in Binary Parameter Spaces" (9 comments).
- **Links:** [Repo](https://github.com/nchopin/particles)
- **Discussion:** [1](https://github.com/nchopin/particles/issues/83) · [2](https://github.com/nchopin/particles/issues/27)
- **Popularity:** 517 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/nchopin/particles/issues/3)

### PX4 EKF2

**library** · by PX4 / Dronecode · needs about 10 MB of memory (estimate) · runs on mcu, cpu · licence: BSD-3-Clause · released unknown · active

- **What it does:** The extended Kalman filter inside the PX4 autopilot: IMU-driven prediction fused with GNSS, barometer, rangefinder, magnetometer, airspeed and optical flow to estimate attitude, velocity, position, sensor biases, wind and terrain height.
- **Good at:** Flight-proven multi-sensor fusion on a microcontroller, with many tunable delay and gating parameters.
- **Weak at:** Not a general library; tuning means learning PX4's parameter set and replay does not work with multiple instances.
- **What people say:** The official tuning guide spends most of its effort on sensor delays, GNSS quality gates and barometer compensation, which is where users hit trouble. Most-commented GitHub issues (read this pass): "\[FeatureRequest\] Support VISLAM with PX4 Stack on Snapdragon Platform" (158 comments); "\[v1.14 Release Candidate\] - Flight testing & Flight Issues (logs)" (148 comments); "LPE: LocalPos-Z not accurate with latest changes" (87 comments).
- **Links:** [Repo](https://github.com/PX4/PX4-Autopilot) · [Home](https://docs.px4.io/main/en/advanced_config/tuning_the_ecl_ekf.html)
- **Discussion:** [1](https://github.com/PX4/PX4-Autopilot/issues/6562) · [2](https://github.com/PX4/PX4-Autopilot/issues/21358)
- **Popularity:** 13,129 GitHub stars · licence on record: BSD-3-Clause

### pykalman

**library** · by community (sktime organisation maintainers) · needs about 50 MB of memory (estimate) · runs on cpu, apple, nvidia, amd · licence: BSD-3-Clause (utils.py carries a separate licence file) · released 2012-08 · maintained

- **What it does:** Kalman filter, smoother and unscented filter with EM parameter learning, scikit-learn-style API; handles missing observations via masked arrays.
- **Good at:** Fitting noise parameters from data with EM and smoothing a handful of series; minimal dependencies.
- **Weak at:** No GPU, little nonlinear support beyond the UKF (EKF and ensemble KF were still only a proposed enhancement), and masked-array handling has had bugs.
- **What people say:** The tracker holds threads asking 'is this repo dead?' and a user claiming it was abandoned and pointing at simdkalman, followed by a handover and a first post-handover release. A maintenance thread about integrating with the sktime organisation shows it is alive again.
- **Links:** [Repo](https://github.com/pykalman/pykalman) · [Home](https://pypi.org/project/pykalman)
- **Discussion:** [1](https://github.com/pykalman/pykalman/issues?q=is%3Aissue+sort%3Acomments-desc)
- **Popularity:** 1,344 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “It includes tools for linear dynamical systems, parameter estimation, and sequential data modeling.” “The library supports the Kalman Filter, Unscented Kalman Filter, and EM algorithm for parameter learning.” [source](https://github.com/pykalman/pykalman)
- **Discussions that name it:** [1](https://github.com/pykalman/pykalman/pull/162) · [2](https://github.com/pykalman/pykalman/pull/164) · [3](https://github.com/pykalman/pykalman/pull/127) · [4](https://github.com/pykalman/pykalman/pull/171) · [5](https://github.com/pykalman/pykalman/pull/159)

### Roboflow trackers

**library** · by Roboflow · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-04 · active

- **What it does:** Clean, modular, permissively licensed re-implementations of leading multi-object trackers (SORT-family) that work with any detector, with a command line for benchmarks.
- **Good at:** Permissive-licence alternative to AGPL trackers; tidy API.
- **Weak at:** Young project; the busiest issues are still about adding CLI features.
- **What people say:** Open issues are developer-side work such as a command to download benchmark datasets, hyperparameter tuning for trackers and input shifting.
- **Links:** [Repo](https://github.com/roboflow/trackers)
- **Discussion:** [1](https://github.com/roboflow/trackers/issues/246) · [2](https://github.com/roboflow/trackers/issues/240)
- **Popularity:** 4,026 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50660658) · [2](https://github.com/roboflow/trackers/pull/511) · [3](https://github.com/roboflow/trackers/pull/40) · [4](https://github.com/roboflow/trackers/pull/89) · [5](https://github.com/roboflow/trackers/pull/207)

### robot_localization

**library** · by Charles River Analytics / ROS community (cra-ros-pkg) · needs about 0.1 GB of memory (estimate) · runs on cpu, phone · licence: BSD-3-Clause · released 2014-03 · maintained

- **What it does:** ROS package with EKF and UKF nodes that fuse odometry, IMU, GPS and other sources into a pose estimate, plus a navsat transform for GPS.
- **Good at:** Drop-in sensor fusion for ROS robots with configurable per-sensor inputs.
- **Weak at:** Coordinate-frame and covariance configuration is easy to get wrong; no sensor bias estimation; recent code churn has caused hangs.
- **What people say:** The most-commented issues are about IMU reference frames, missing transforms, missed update rates, ROS 2 porting, UTM zone crossings and requests for sensor bias estimation. One open issue reports a UKF cleanup causing infinite loops that hang the whole estimator.
- **Links:** [Repo](https://github.com/cra-ros-pkg/robot_localization)
- **Discussion:** [1](https://github.com/cra-ros-pkg/robot_localization/issues?q=is%3Aissue+sort%3Acomments-desc) · [2](https://github.com/cra-ros-pkg/robot_localization/issues/22)
- **Popularity:** 1,991 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47735568) · [2](https://news.ycombinator.com/item?id=47969326)

### simdkalman

**library** · by Otto Seiskari (oseiskar) · needs about 50 MB of memory (estimate) · runs on cpu, apple, nvidia, amd · licence: MIT · released unknown · maintained

- **What it does:** Kalman filters vectorised over many independent series at once (not CPU SIMD), with smooth and predict calls.
- **Good at:** Running the same filter over thousands of series in one NumPy call; the author's own benchmark claims big speed-ups over pykalman and FilterPy when vectorised.
- **Weak at:** Linear models only; the speed-up shrinks to a small factor for a single series.
- **What people say:** A pykalman issue about the project looking abandoned pointed users to simdkalman as the alternative. Most-commented GitHub issues (read this pass): "porting from pykalman to simdkalman" (12 comments); "Coupled observations example" (5 comments); "Parameter estimation" (5 comments).
- **Links:** [Repo](https://github.com/oseiskar/simdkalman)
- **Discussion:** [1](https://github.com/pykalman/pykalman/issues?q=is%3Aissue+sort%3Acomments-desc) · [2](https://github.com/oseiskar/simdkalman/issues/12) · [3](https://github.com/oseiskar/simdkalman/issues/4)
- **Popularity:** 190 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/oseiskar/simdkalman/issues/16) · [2](https://github.com/oseiskar/simdkalman/issues/6)

### statsmodels state-space (SARIMAX, UnobservedComponents, DynamicFactor)

**library** · by statsmodels developers · needs about 0.2 GB of memory (estimate) · runs on cpu, apple, nvidia, amd · licence: BSD-3-Clause · released 2011-06 · active

- **What it does:** Mature Python implementation of a Kalman-filter engine under ARIMA, structural time-series and dynamic factor models, with missing-data handling and maximum-likelihood fitting.
- **Good at:** Econometric and forecasting state-space models with diagnostics, handling gaps in the data.
- **Weak at:** Not meant for real-time tracking or custom nonlinear dynamics; CPU only.
- **What people say:** The comparison guide of the newer dynaris library describes statsmodels as mature, well tested and strong on econometrics, though that guide is written by a competitor. Most-commented GitHub issues (read this pass): "New version of the Univariate KDE estimator" (102 comments); "Repeated Measures ANOVA" (79 comments); "REL: release 0.8 - changes 0.8rc1" (78 comments).
- **Links:** [Repo](https://github.com/statsmodels/statsmodels) · [Home](http://www.statsmodels.org/devel/)
- **Discussion:** [1](https://dynaris.readthedocs.io/en/latest/comparison.html) · [2](https://github.com/statsmodels/statsmodels/issues/1871) · [3](https://github.com/statsmodels/statsmodels/issues/749)
- **Popularity:** 11,783 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=24548188) · [2](https://news.ycombinator.com/item?id=19681698)

### Stone Soup

**library** · by Dstl (UK Defence Science and Technology Laboratory) · needs about 0.5 GB of memory (estimate) · runs on cpu, apple, nvidia, amd · licence: MIT · released 2017-07 · active

- **What it does:** Python framework for building and testing target tracking and state estimation: filters (Kalman family, particle), data association, multi-target trackers, sensor models and simulators.
- **Good at:** Multi-target tracking and sensor-fusion experiments with a modular component design and many worked tutorials.
- **Weak at:** A framework rather than a drop-in filter: heavier to learn than FilterPy; not tuned for embedded or real-time use.
- **What people say:** The repo shows steady development (a GM-PHD filter pull request from 2019 and a 2026 pull request on multi-target tracking error measures still being discussed), and releases continue. Most-commented GitHub issues (read this pass): "StateVector indexing leads to unnecessarily complicated code" (19 comments); "Implementing multiple models (GPB, IMM)" (14 comments); "Unscented Kalman Filter transform : Cannot cast ufunc 'add' output from dt…" (12 comments).
- **Links:** [Repo](https://github.com/dstl/Stone-Soup) · [Home](https://stonesoup.rtfd.io)
- **Discussion:** [1](https://github.com/dstl/Stone-Soup/issues/186) · [2](https://github.com/dstl/Stone-Soup/issues/129)
- **Popularity:** 691 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/dstl/Stone-Soup/pull/88) · [2](https://github.com/dstl/Stone-Soup/pull/1275)

### TinyEKF

**library** · by Simon D. Levy · needs about 0 MB of memory (estimate) · runs on mcu, cpu · licence: MIT · released 2015-10 · maintained

- **What it does:** Header-only C/C++ extended Kalman filter with static (no malloc) memory, single or double precision, plus a Python class for prototyping.
- **Good at:** Running sensor fusion on Arduino Uno, Teensy and STM32-class parts.
- **Weak at:** Plain EKF only; you write the Jacobians yourself.
- **What people say:** The author reports running the sensor-fusion example on an Arduino Uno and a Teensy 3.2. Most-commented GitHub issues (read this pass): "Examples ekf.step(z) call does return an failure value (=1) - Why?" (6 comments); "TinyEKF For GPS filtering?" (6 comments).
- **Links:** [Repo](https://github.com/simondlevy/TinyEKF)
- **Discussion:** [1](https://github.com/simondlevy/TinyEKF/issues/11) · [2](https://github.com/simondlevy/TinyEKF/issues/23)
- **Popularity:** 1,225 GitHub stars
- **Discussions that name it:** [1](https://github.com/simondlevy/TinyEKF/pull/17) · [2](https://github.com/simondlevy/TinyEKF/issues/18) · [3](https://github.com/simondlevy/TinyEKF/issues/3)

### ByteTrack

**library** · by Yifu Zhang and co-authors (ifzhang) · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2021-08 · stale

- **What it does:** Tracker that also associates low-confidence detections to existing Kalman-predicted tracks instead of throwing them away, which recovers occluded objects.
- **Good at:** Strong, simple motion-only tracker that slots behind any detector.
- **Weak at:** Reference code is tied to an old YOLOX setup; last push mid 2024.
- **Links:** [Repo](https://github.com/ifzhang/ByteTrack)
- **Popularity:** 6,850 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=37314744) · [2](https://github.com/FoundationVision/ByteTrack/issues/99) · [3](https://github.com/FoundationVision/ByteTrack/issues/174) · [4](https://github.com/FoundationVision/ByteTrack/issues/5)

### Invariant EKF (inekf)

**library** · by Ross Hartley (University of Michigan) · needs about 10 MB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2018-09 · stale

- **What it does:** C++ library for invariant extended Kalman filtering on matrix Lie groups, with a legged-robot kinematics example.
- **Good at:** Principled estimation on rotations and poses with better consistency than a plain EKF.
- **Weak at:** No code since 2019; research code.
- **What people say:** Issues are few and low-traffic (questions about the kinematic example and equations, a Mac compile question).
- **Links:** [Repo](https://github.com/RossHartley/invariant-ekf)
- **Discussion:** [1](https://github.com/RossHartley/invariant-ekf/issues/9) · [2](https://github.com/RossHartley/invariant-ekf/issues/8)
- **Popularity:** 572 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “This repository contains a C++ library that implements an invariant extended Kalman filter (InEKF) for 3D aided inertial navigation.” [source](https://github.com/RossHartley/invariant-ekf)
- **When to use it, from the project's page** (picked by a model, not rewritten): “This filter can be used to estimate a robot's 3D pose and velocity using an IMU motion model for propagation.” [source](https://github.com/RossHartley/invariant-ekf)
- **Discussions that name it:** [1](https://github.com/RossHartley/invariant-ekf/issues/11) · [2](https://github.com/RossHartley/invariant-ekf/issues/5)

### KalmanNet

**neural-model** · by Guy Revach, Nir Shlezinger, Yonina Eldar and co-authors · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia · licence: none stated in repository · released 2021-07 · stale

- **What it does:** Recurrent network that learns the Kalman gain while keeping the Kalman filter structure, for systems with partly unknown dynamics or noise.
- **Good at:** Cases where the process or noise model is wrong or partly unknown but sample trajectories exist.
- **Weak at:** Research code with no stated licence, simulations only (Lorenz, linear), last commit in 2024.
- **What people say:** The repo shows 28 open issues and a single dated update note from February 2023. Most-commented GitHub issues (read this pass): "SectionIV.B "here F takes the controllable canonical form." "H to take the…" (7 comments); "Why" (7 comments).
- **Links:** [Repo](https://github.com/KalmanNet/KalmanNet_TSP) · [Paper](https://arxiv.org/abs/2107.10043)
- **Discussion:** [1](https://github.com/KalmanNet/KalmanNet_TSP/issues/30) · [2](https://github.com/KalmanNet/KalmanNet_TSP/issues/17)
- **Popularity:** 470 GitHub stars

### mherb/kalman (C++ templates)

**library** · by Markus Herb · needs about 1 MB of memory (estimate) · runs on cpu · licence: MIT · released 2015-08 · stale

- **What it does:** Header-only C++11 Eigen-based library of EKF and UKF with typed state, control and measurement models.
- **Good at:** Compile-time-checked EKF/UKF code in C++ projects.
- **Weak at:** No commits since 2023; small ecosystem.
- **Links:** [Repo](https://github.com/mherb/kalman)
- **Popularity:** 1,509 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/mherb/kalman/pull/21) · [2](https://github.com/mherb/kalman/issues/34) · [3](https://github.com/mherb/kalman/pull/25) · [4](https://github.com/mherb/kalman/issues/12)

### ORB-SLAM3

**library** · by UZ SLAMLab (University of Zaragoza) · needs about 2 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2020-07 · stale

- **What it does:** Feature-based visual, visual-inertial and multi-map SLAM for monocular, stereo and RGB-D cameras (pinhole or fisheye).
- **Good at:** Real-time camera-only SLAM and map reuse on a laptop CPU.
- **Weak at:** GPL-3.0; last push mid 2024; map save/load and inertial modes cause user trouble.
- **What people say:** Top issues ask how to load and save maps for relocalisation and report the monocular-inertial mode not working on a RealSense D455.
- **Links:** [Repo](https://github.com/UZ-SLAMLab/ORB_SLAM3)
- **Discussion:** [1](https://github.com/UZ-SLAMLab/ORB_SLAM3/issues/443) · [2](https://github.com/UZ-SLAMLab/ORB_SLAM3/issues/128) · [3](https://github.com/UZ-SLAMLab/ORB_SLAM3/issues/346)
- **Popularity:** 9,284 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “ORB-SLAM3 is the first real-time SLAM library able to perform Visual, Visual-Inertial and Multi-Map SLAM with monocular, stereo and RGB-D cameras, using pin-hole and fisheye lens models.” [source](https://github.com/UZ-SLAMLab/ORB_SLAM3)

### SORT

**library** · by Alex Bewley (abewley) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2016-02 · stale

- **What it does:** Original 'simple online realtime tracking' Python code: one Kalman filter per detected box plus Hungarian matching between frames. Most modern trackers descend from it.
- **Good at:** Tiny, fast, appearance-free tracking on top of any detector; easy to read.
- **Weak at:** Loses identities through occlusions and crowds; GPL-3.0 copyleft; no commits since 2023.
- **What people say:** The most-commented issues ask why track IDs keep increasing after re-creating the tracker, how to improve it, and why identities get skipped.
- **Links:** [Repo](https://github.com/abewley/sort)
- **Discussion:** [1](https://github.com/abewley/sort/issues/106) · [2](https://github.com/abewley/sort/issues/9) · [3](https://github.com/abewley/sort/issues/134)
- **Popularity:** 4,397 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “A simple online and realtime tracking algorithm for 2D multiple object tracking in video sequences.” “SORT is a barebones implementation of a visual multiple object tracking framework based on rudimentary data association and state estimation techniques.” “It is designed for online tracking applications where only past and current frames are available and the method produces object identities on the fly.” [source](https://github.com/abewley/sort)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It is designed for online tracking applications where only past and current frames are available and the method produces object identities on the fly.” [source](https://github.com/abewley/sort)

### VINS-Fusion

**library** · by HKUST Aerial Robotics Group · needs about 2 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2019-01 · stale

- **What it does:** Optimisation-based multi-sensor state estimator fusing stereo or mono cameras with IMU and optionally GPS.
- **Good at:** A well-known visual-inertial baseline with stereo and GPS support.
- **Weak at:** GPL-3.0; no code changes since 2024; hardware-specific setup pain.
- **What people say:** The busiest issues are about RealSense D435i and T265 problems and whether the D435i is good enough.
- **Links:** [Repo](https://github.com/HKUST-Aerial-Robotics/VINS-Fusion)
- **Discussion:** [1](https://github.com/HKUST-Aerial-Robotics/VINS-Fusion/issues/36) · [2](https://github.com/HKUST-Aerial-Robotics/VINS-Fusion/issues/57) · [3](https://github.com/HKUST-Aerial-Robotics/VINS-Fusion/issues/6)
- **Popularity:** 4,803 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “VINS-Fusion is an optimization-based multi-sensor state estimator, which achieves accurate self-localization for autonomous applications (drones, cars, and AR/VR).” “VINS-Fusion is an extension of VINS-Mono, which supports multiple visual-inertial sensor types (mono camera + IMU, stereo cameras + IMU, even stereo cameras only).” [source](https://github.com/HKUST-Aerial-Robotics/VINS-Fusion)
- **Discussions that name it:** [1](https://github.com/HKUST-Aerial-Robotics/VINS-Fusion/issues/53) · [2](https://github.com/HKUST-Aerial-Robotics/VINS-Fusion/issues/41)

## Where to watch

- github.com/dstl/Stone-Soup
- github.com/probml/dynamax
- github.com/cra-ros-pkg/robot_localization
- PX4 and ArduPilot discourse forums
- r/robotics and r/ROS
- arXiv eess.SY and cs.RO
