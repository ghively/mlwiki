# Point-cloud processing and registration (Open3D, PCL, CloudCompare, PDAL, KISS-ICP)

*Family: [Classic CV, audio signal & search engines (pre-deep-learning)](README.md) · 15 entries · maturity: mature · researched 2026-12-02*

Load, clean, align, map and measure 3D point clouds from LiDAR, depth cameras and photogrammetry.

**Uses:** Aligning two scans (registration) and building maps; LiDAR odometry on robots and cars; Survey and drone point-cloud pipelines; Cleaning, filtering, segmenting and comparing scans; Reading and writing LAS/LAZ files at scale

## State of play

Open3D is the Python-first library most people start with, PCL is the long-standing C++ one, CloudCompare is the GUI for inspecting and comparing clouds, and PDAL is the pipeline tool for large survey data. For registration and odometry the fast, simple classical methods have become the practical default: KISS-ICP (no tuning), small_gicp (fast GICP), and for lidar-inertial work FAST-LIO2 and DLIO. Learned registration such as GeoTransformer exists but needs a GPU and a CUDA stack. PCL's tracker signals a maintainer shortage (a pinned request for volunteers, build breaks with new VTK), while Open3D's open issues are mostly packaging and rendering. Most of this runs well inside 16 GB.

## What's still missing

Learned registration models are not widely packaged for easy install; most useful learned tools need GPU and old dependency stacks. GPU-accelerated open classical registration beyond Open3D CUDA is thin.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [CloudCompare](#cloudcompare) | tool-app | 2 GB | ≤16 GB | cpu, nvidia, amd, apple | GPL (v3) | active |
| [DLIO (Direct LiDAR-Inertial Odometry)](#dlio-direct-lidar-inertial-odometry) | library | 2 GB | ≤16 GB | cpu | MIT | maintained |
| [FAST-LIO / FAST-LIO2](#fast-lio--fast-lio2) | library | 2 GB | ≤16 GB | cpu | GPL-2.0 | maintained |
| [ICP with FPFH / RANSAC (classical registration)](#icp-with-fpfh--ransac-classical-registration) | classical-method | 1 GB | ≤16 GB | cpu, nvidia | n/a (published methods, implemented in Open3D, PCL and others) | maintained |
| [KISS-ICP](#kiss-icp) | library | 1 GB | ≤16 GB | cpu, apple | MIT | active |
| [KISS-Matcher](#kiss-matcher) | library | 1 GB | ≤16 GB | cpu | MIT | active |
| [laspy](#laspy) | library | 0.2 GB | ≤16 GB | cpu | BSD-style (see LICENSE.txt) | active |
| [libpointmatcher](#libpointmatcher) | library | 1 GB | ≤16 GB | cpu | BSD-3-Clause | maintained |
| [MeshLab](#meshlab) | tool-app | 2 GB | ≤16 GB | cpu, nvidia, amd, apple | GPL-3.0 | active |
| [Open3D](#open3d) | library | 2 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [PCL (Point Cloud Library)](#pcl-point-cloud-library) | library | 2 GB | ≤16 GB | cpu, nvidia | BSD-3-Clause | maintained |
| [PDAL](#pdal) | library | 2 GB | ≤16 GB | cpu | BSD-style (see LICENSE.txt) | active |
| [small_gicp](#small_gicp) | library | 1 GB | ≤16 GB | cpu, apple | MIT | active |
| [TEASER++](#teaser) | library | 1 GB | ≤16 GB | cpu | MIT | maintained |
| [GeoTransformer](#geotransformer) | neural-model | ? | ? | nvidia | MIT | stale |

## Entries

### CloudCompare

**tool-app** · by community (Daniel Girardeau-Montaut and contributors) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: GPL (v3) · released unknown · active

- **What it does:** Free desktop application for viewing, editing, segmenting, comparing and aligning point clouds and meshes, with a plugin system. Runs on Windows, Linux (also on Flathub) and macOS.
- **Good at:** Inspecting and comparing large scans by hand; cloud-to-cloud and cloud-to-mesh distances; ICP alignment through the GUI.
- **Weak at:** No undo/redo; macOS plugin and signing problems; some crashes in segmentation and noise removal on large clouds.
- **What people say:** Open issues mention macOS plugin crashes, no SpaceMouse support, freezes in statistical outlier removal, and requests for undo, redo and level-of-detail rendering.
- **Links:** [Repo](https://github.com/CloudCompare/CloudCompare)
- **Discussion:** [1](https://github.com/CloudCompare/CloudCompare/issues)
- **Popularity:** 4,910 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “CloudCompare is a 3D point cloud (and triangular mesh) processing software.” [source](https://github.com/CloudCompare/CloudCompare)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9255163) · [2](https://news.ycombinator.com/item?id=49951623) · [3](https://github.com/CloudCompare/CloudCompare/pull/1617) · [4](https://github.com/CloudCompare/CloudCompare/issues/268)

### DLIO (Direct LiDAR-Inertial Odometry)

**library** · by UCLA VECTR Lab · needs about 2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2023 · maintained

- **What it does:** LiDAR-inertial odometry using a coarse-to-fine approach with continuous-time motion correction; can save the map as a .pcd file. Tested on ROS Noetic, with ROS 2 on a feature branch.
- **Good at:** Lightweight, fast LIO with simple setup.
- **Weak at:** About 48 open issues; ROS 2 and Livox support live on separate branches.
- **What people say:** A user reports that with a Livox LiDAR and a 200 Hz IMU the odometry pose stayed at the origin and never changed, even though the LiDAR and IMU topics looked correct.
- **Links:** [Repo](https://github.com/vectr-ucla/direct_lidar_inertial_odometry)
- **Discussion:** [1](https://github.com/vectr-ucla/direct_lidar_inertial_odometry/issues/5)
- **Popularity:** 1,078 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “DLIO is a new lightweight LiDAR-inertial odometry algorithm with a novel coarse-to-fine approach in constructing continuous-time trajectories for precise motion correction.” [source](https://github.com/vectr-ucla/direct_lidar_inertial_odometry)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Also note that the LiDAR and IMU sensors _need_ to be properly time-synchronized, otherwise DLIO will not work.” [source](https://github.com/vectr-ucla/direct_lidar_inertial_odometry)
- **Discussions that name it:** [1](https://github.com/vectr-ucla/direct_lidar_inertial_odometry/issues/18)

### FAST-LIO / FAST-LIO2

**library** · by HKU MARS Lab · needs about 2 GB of memory (estimate) · runs on cpu · licence: GPL-2.0 · released 2021-07 · maintained

- **What it does:** Tightly coupled LiDAR-inertial odometry using an iterated extended Kalman filter. FAST-LIO2 adds an incremental ikd-tree map and works with spinning (Velodyne, Ouster) and solid-state (Livox) LiDARs.
- **Good at:** Robust fast-motion LiDAR-IMU odometry on modest CPUs.
- **Weak at:** ROS 1 (catkin) code base; GPL licence limits commercial reuse.
- **What people say:** Users find it built mainly around Livox LiDARs, so using Velodyne, Hesai or Mid-70 sensors has needed manual code edits, and a ROS 2 port was requested. Reported problems include odometry drift and a PCL voxel-grid overflow with a Mid-70.
- **Links:** [Repo](https://github.com/hku-mars/FAST_LIO)
- **Discussion:** [1](https://github.com/hku-mars/FAST_LIO/issues/410) · [2](https://github.com/hku-mars/FAST_LIO/issues/101) · [3](https://github.com/hku-mars/FAST_LIO/issues/52) · [4](https://github.com/hku-mars/FAST_LIO/issues/234)
- **Popularity:** 5,443 GitHub stars · licence on record: GPL-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “FAST-LIO (Fast LiDAR-Inertial Odometry) is a computationally efficient and robust LiDAR-inertial odometry package.” “It fuses LiDAR feature points with IMU data using a tightly-coupled iterated extended Kalman filter to allow robust navigation in fast-motion, noisy or cluttered environments where degeneration occurs.” [source](https://github.com/hku-mars/FAST_LIO)
- **Discussions that name it:** [1](https://github.com/hku-mars/FAST_LIO/issues/25)

### ICP with FPFH / RANSAC (classical registration)

**classical-method** · by community · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: n/a (published methods, implemented in Open3D, PCL and others) · released 1992 · maintained

- **What it does:** Iterative Closest Point refines an alignment from a rough start; FPFH features with RANSAC give a rough global alignment first. Still the baseline most pipelines use.
- **Good at:** Fine alignment of overlapping scans.
- **Weak at:** ICP needs a good starting pose and fails with little overlap; FPFH+RANSAC is slow on big clouds.
- **What people say:** One Stack Overflow question asks how to save and merge two point clouds after Open3D RANSAC and ICP registration.
- **Links:** [Home](https://www.open3d.org/docs/latest/tutorial/pipelines/global_registration.html)
- **Discussion:** [1](https://stackoverflow.com/questions/76556292)

### KISS-ICP

**library** · by University of Bonn (PRBonn) · needs about 1 GB of memory (estimate) · runs on cpu, apple · licence: MIT · released 2023 · active

- **What it does:** A LiDAR odometry pipeline built on point-to-point ICP with adaptive thresholds. The project says it works on most cases without tuning any parameter and ships with ROS 2 support.
- **Good at:** Getting a working LiDAR trajectory and map with no per-sensor tuning.
- **Weak at:** Sparse LiDARs need smarter downsampling (open feature request); LiDAR only, no IMU fusion.
- **What people say:** Recent issues include a pip install failing in the CMake stage, a missing sensor-to-base-frame transform in the ROS 2 local map, and a request to add sparse-LiDAR downsampling.
- **Links:** [Repo](https://github.com/PRBonn/kiss-icp)
- **Discussion:** [1](https://github.com/PRBonn/kiss-icp/issues)
- **Popularity:** 2,397 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/PRBonn/kiss-icp/pull/252) · [2](https://github.com/PRBonn/kiss-icp/pull/318)

### KISS-Matcher

**library** · by MIT SPARK Lab · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2024 · active

- **What it does:** Fast, scalable global point cloud registration in C++ and Python, with ROS 2 SLAM examples. A Python package was announced on PyPI in May 2026.
- **Good at:** Global registration for loop closure and map merging.
- **Weak at:** Young project.
- **What people say:** Running many registrations in a loop has produced a double free crash after a few hundred alignments, which a later pull request addressed by pre-reserving a hash map to avoid rehashing during parallel work. Installing the Python bindings has hit a missing shared library ImportError, and a ROS 2 RViz visualisation was added.
- **Links:** [Repo](https://github.com/MIT-SPARK/KISS-Matcher)
- **Discussion:** [1](https://github.com/MIT-SPARK/KISS-Matcher/issues/30) · [2](https://github.com/MIT-SPARK/KISS-Matcher/pull/33) · [3](https://github.com/MIT-SPARK/KISS-Matcher/issues/37)
- **Popularity:** 827 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/MIT-SPARK/KISS-Matcher/issues/57)

### laspy

**library** · by community · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: BSD-style (see LICENSE.txt) · released unknown · active

- **What it does:** Python library for reading, modifying and creating LAS 1.0-1.4 and LAZ files, with chunked streaming, COPC support (local or over HTTPS) and CRS handling.
- **Good at:** Pure-Python access to LiDAR file formats.
- **Weak at:** I/O only, not processing.
- **What people say:** A contributor added full-waveform read and write support, lazy or eager, with external WDP files. This lets a large LAS file be tiled without fully copying the accompanying waveform file.
- **Links:** [Repo](https://github.com/laspy/laspy)
- **Discussion:** [1](https://github.com/laspy/laspy/pull/360)
- **Popularity:** 511 GitHub stars
- **Discussions that name it:** [1](https://github.com/laspy/laspy/issues/41) · [2](https://github.com/laspy/laspy/pull/219) · [3](https://github.com/laspy/laspy/pull/197) · [4](https://github.com/laspy/laspy/issues/32)

### libpointmatcher

**library** · by Norlab, Universite Laval · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released unknown · maintained

- **What it does:** A modular C++ ICP library with Python bindings, where each stage (matching, outlier rejection, error minimiser, filters) is configurable by YAML.
- **Good at:** Configurable ICP for mobile robot mapping research.
- **Weak at:** Windows support is partial; many open issues (92).
- **What people say:** Praised as a strong option for point-cloud alignment. Its pipeline stages are configured by YAML, and Python bindings were added through a contributed PR. Recent work includes outlier filter documentation, a 4-DOF point-to-Gaussian minimisation option and a modernised CMake build.
- **Links:** [Repo](https://github.com/norlab-ulaval/libpointmatcher)
- **Discussion:** [1](https://news.ycombinator.com/item?id=23128772) · [2](https://github.com/norlab-ulaval/libpointmatcher/pull/397) · [3](https://github.com/norlab-ulaval/libpointmatcher/pull/360) · [4](https://github.com/norlab-ulaval/libpointmatcher/pull/392)
- **Popularity:** 1,847 GitHub stars · licence on record: BSD-3-Clause

### MeshLab

**tool-app** · by ISTI-CNR Visual Computing Lab · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: GPL-3.0 · released unknown · active

- **What it does:** Open-source system for processing and editing 3D triangle meshes and point clouds, built on the VCGlib library, with binaries for Windows, macOS and Linux.
- **Good at:** Mesh cleaning, simplification, normal estimation and surface reconstruction from clouds.
- **Weak at:** Mesh-centric rather than large-scan survey workflows.
- **What people say:** Praised for reducing dense meshes from millions of triangles to a few thousand with good results, and recommended alongside COLMAP and CloudCompare in photogrammetry pipelines. Also cited as a free viewer for checking point clouds. A GitHub issue reports that the 2016 release crashed on launch on dual Intel and Nvidia GPU laptops.
- **Links:** [Repo](https://github.com/cnr-isti-vclab/meshlab)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49266537) · [2](https://news.ycombinator.com/item?id=48473615) · [3](https://news.ycombinator.com/item?id=49951623) · [4](https://github.com/cnr-isti-vclab/meshlab/issues/29)
- **Popularity:** 5,945 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “MeshLab is an open source, portable, and extensible system for the processing and editing of unstructured large 3D triangular meshes.” [source](https://github.com/cnr-isti-vclab/meshlab)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It is aimed to help the processing of the typical not-so-small unstructured models arising in 3D scanning, providing a set of tools for editing, cleaning, healing, inspecting, rendering and converting this kind of meshes.” [source](https://github.com/cnr-isti-vclab/meshlab)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9549672) · [2](https://news.ycombinator.com/item?id=8375119) · [3](https://news.ycombinator.com/item?id=7647223) · [4](https://github.com/cnr-isti-vclab/meshlab/issues/1177)

### Open3D

**library** · by Intel / Open3D team (isl-org) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2018 · active

- **What it does:** Library for 3D data with C++ and Python APIs: point cloud and mesh processing, ICP and feature-based registration, scene reconstruction, visualisation, and PyTorch and TensorFlow integration. Pre-built pip packages cover Linux, macOS and Windows.
- **Good at:** Quick Python scripts for registration, downsampling, normals and viewing.
- **Weak at:** Packaging breaks around new Python and CMake versions; some GPU rendering regressions.
- **What people say:** The tracker (about 1,300 open issues) shows trouble with development wheels, CMake 4.x, a macOS wheel linking to a Homebrew libusb, and offscreen rendering returning black images on NVIDIA Vulkan.
- **Links:** [Repo](https://github.com/isl-org/Open3D)
- **Discussion:** [1](https://github.com/isl-org/Open3D/issues)
- **Popularity:** 14,278 GitHub stars
- **Discussions that name it:** [1](https://github.com/isl-org/Open3D/pull/60) · [2](https://github.com/isl-org/Open3D/pull/41) · [3](https://github.com/isl-org/Open3D/pull/4898) · [4](https://github.com/isl-org/Open3D/pull/1730)

### PCL (Point Cloud Library)

**library** · by community (PointCloudLibrary) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-3-Clause · released 2011 · maintained

- **What it does:** The long-standing C++ library for 2D/3D point cloud processing: filters, features, segmentation, registration, surface reconstruction and I/O. Latest tagged release seen is 1.15.1.
- **Good at:** Breadth of C++ algorithms and a huge installed base in robotics code.
- **Weak at:** Dependency pain (VTK, FLANN, Qhull) on Windows and with new library versions; slower-moving than newer tools.
- **What people say:** Recent issues report compile failures with new VTK versions, missing DLLs on Windows, CUDA race conditions on newer NVIDIA GPUs, and there is a pinned request for maintainers and volunteers.
- **Links:** [Repo](https://github.com/PointCloudLibrary/pcl)
- **Discussion:** [1](https://github.com/PointCloudLibrary/pcl/issues)
- **Popularity:** 11,242 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “The Point Cloud Library (PCL) is a standalone, large scale, open project for 2D/3D image and point cloud processing.” [source](https://github.com/PointCloudLibrary/pcl)
- **Discussions that name it:** [1](https://github.com/PointCloudLibrary/pcl/pull/4190) · [2](https://github.com/PointCloudLibrary/pcl/pull/2214)

### PDAL

**library** · by community (PDAL project) · needs about 2 GB of memory (estimate) · runs on cpu · licence: BSD-style (see LICENSE.txt) · released unknown · active

- **What it does:** Described as GDAL for point cloud data: a library and command-line pipeline tool for reading, filtering, reprojecting and writing LAS/LAZ and many other point-cloud formats.
- **Good at:** Batch processing of large survey, drone and airborne LiDAR data.
- **Weak at:** Not a viewer or a registration research tool.
- **What people say:** A pipeline tool for point clouds that Python-based geospatial and ML users pair with GDAL, for example for tree segmentation with its litree filter. A PR adds GDAL virtual file system input and output so remote files in cloud storage can be read, at the cost of extra seeks.
- **Links:** [Repo](https://github.com/PDAL/PDAL)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47446115) · [2](https://news.ycombinator.com/item?id=47413016) · [3](https://github.com/PDAL/PDAL/pull/4647)
- **Popularity:** 1,445 GitHub stars
- **Discussions that name it:** [1](https://github.com/PDAL/PDAL/pull/2391) · [2](https://github.com/PDAL/PDAL/pull/3337)

### small_gicp

**library** · by community (Kenji Koide) · needs about 1 GB of memory (estimate) · runs on cpu, apple · licence: MIT · released 2024 · active

- **What it does:** Header-only C++ library (with Python bindings) for ICP, point-to-plane ICP, GICP and VGICP, plus parallel downsampling, KD-tree and normal estimation using OpenMP or TBB. Its README claims it is faster than PCL's GICP and the author's earlier fast_gicp.
- **Good at:** Fast multi-threaded registration on CPU, optional drop-in PCL interface.
- **Weak at:** No GPU implementation; needs C++17 and Eigen.
- **What people say:** The maintainer is a researcher rather than a full-time open-source developer, and asks users to post how they use the library, since that helps justify continued work on it.
- **Links:** [Repo](https://github.com/koide3/small_gicp)
- **Discussion:** [1](https://github.com/koide3/small_gicp/issues/3)
- **Popularity:** 1,088 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/koide3/small_gicp/issues/33)

### TEASER++

**library** · by MIT SPARK Lab · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2020 · maintained

- **What it does:** Fast, certifiably robust registration: finds the rigid transform between two point clouds even when most of the given correspondences are wrong. C++ with Python and MATLAB bindings.
- **Good at:** Global alignment from noisy feature matches with no initial guess.
- **Weak at:** Needs feature correspondences from elsewhere (FPFH or learned features).
- **What people say:** Users report the registration example running very slowly on clouds of around 10k points, and some get unexpected FPFH example output. The README build steps have been hard to follow for the CMake build folder, and a pull request added pip installation for Python users.
- **Links:** [Repo](https://github.com/MIT-SPARK/TEASER-plusplus)
- **Discussion:** [1](https://github.com/MIT-SPARK/TEASER-plusplus/issues/150) · [2](https://github.com/MIT-SPARK/TEASER-plusplus/issues/2) · [3](https://github.com/MIT-SPARK/TEASER-plusplus/pull/196)
- **Popularity:** 2,372 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “TEASER++ is a fast and certifiably-robust point cloud registration library written in C++, with Python and MATLAB bindings.” “TEASER++ can solve the rigid body transformation problem between two point clouds in 3D.” [source](https://github.com/MIT-SPARK/TEASER-plusplus)
- **Discussions that name it:** [1](https://github.com/MIT-SPARK/TEASER-plusplus/issues/53) · [2](https://github.com/MIT-SPARK/TEASER-plusplus/issues/147)

### GeoTransformer

**neural-model** · by Zheng Qin et al. · unknown params · memory need unknown · runs on nvidia · licence: MIT · released 2022 · stale

- **What it does:** A PyTorch model (CVPR 2022 oral) that matches superpoints using pairwise distances and triplet angles for learned point cloud registration. Pretrained weights for 3DMatch, KITTI and ModelNet40.
- **Good at:** Learned registration with low overlap between scans, per the paper.
- **Weak at:** Old CUDA/PyTorch stack (PyTorch 1.7, CUDA 11) is awkward to install; many open issues (50).
- **Research note (no link, unverified):** Repo page shows about 1,000 stars and 50 open issues.
- **Links:** [Repo](https://github.com/qinzheng93/GeoTransformer)
- **Popularity:** 991 GitHub stars · licence on record: MIT

## Where to watch

- github.com/PRBonn (KISS-ICP)
- github.com/koide3
- github.com/MIT-SPARK
- github.com/isl-org/Open3D
- r/robotics
- r/computervision
- ROS Discourse
