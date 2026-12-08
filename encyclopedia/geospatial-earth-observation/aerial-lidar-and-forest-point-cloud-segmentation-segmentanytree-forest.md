# Aerial LiDAR and forest point-cloud segmentation (SegmentAnyTree, ForestFormer3D, lasR)

*Family: [Geospatial & earth observation](README.md) · 14 entries · maturity: moving-fast · researched 2026-12-02*

Turns raw laser-scanning point clouds of forests into ground surfaces, canopy models and individually segmented trees, from which height, stem and crown metrics follow.

**Uses:** Individual tree detection and crown outlines from airborne laser scanning; Forest inventory from terrestrial or mobile scans; Canopy height model and terrain model generation; Biomass and carbon estimates for plots; Ground classification before any further modelling

## State of play

The classic route is still the workhorse: ground classification and canopy-height-model segmentation in lidR or its faster C++ successor lasR, or PDAL and CloudCompare plugins such as the cloth simulation filter. Deep-learning tree segmenters (ForAINet, TreeLearn, SegmentAnyTree, ForestFormer3D) now handle dense point clouds, are open, but are Linux, CUDA and Docker affairs that break on new GPUs. ForestFormer3D is non-commercial, SegmentAnyTree and TreeLearn are MIT. Open problems are cross-sensor generalisation, dense stands where trees are missed, and installation on current hardware.

## What's still missing

No small, maintained tree-segmentation model that installs cleanly on current NVIDIA cards; the best open deep models are Linux/CUDA/Docker research stacks and ForestFormer3D is non-commercial; nothing browser-side.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [3D Forest (VUKOZ)](#3d-forest-vukoz) | tool-app | 4 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [3DFIN (3D Forest INventory)](#3dfin-3d-forest-inventory) | tool-app | 8 GB | ≤16 GB | cpu | GPL-3.0 | maintained |
| [CloudCompare](#cloudcompare) | tool-app | 4 GB | ≤16 GB | cpu | GPL (mixed GPL/LGPL; GitHub reports other) | active |
| [CSF (Cloth Simulation Filter)](#csf-cloth-simulation-filter) | classical-method | 1 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [ForAINet](#forainet) | neural-model | ? | ? | nvidia | custom (GitHub lists it as other) | maintained |
| [ForestFormer3D](#forestformer3d) | neural-model | ? | ? | nvidia | CC BY-NC 4.0 (non-commercial) | active |
| [lasR](#lasr) | library | 2 GB | ≤16 GB | cpu | GPL-3.0 (bundled LGPL/MIT/BSD parts) | active |
| [lidR](#lidr) | library | 8 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [PDAL](#pdal) | library | 2 GB | ≤16 GB | cpu | BSD (GitHub reports mixed licences) | active |
| [Pointcept (Point Transformer V3 and Sonata)](#pointcept-point-transformer-v3-and-sonata) | library | ? | ? | nvidia | MIT (PTv3 repo listed other) | active |
| [SegmentAnyTree](#segmentanytree) | neural-model | ? | ? | nvidia | MIT | maintained |
| [TLS2trees](#tls2trees) | classical-method | 8 GB | ≤16 GB | cpu, nvidia | GPL-3.0 | maintained |
| [TreeLearn](#treelearn) | neural-model | ? | ? | nvidia | MIT | maintained |
| [FSCT (Forest Structural Complexity Tool)](#fsct-forest-structural-complexity-tool) | neural-model | ? | ? | nvidia, cpu | GPL-3.0 | stale |

## Entries

### 3D Forest (VUKOZ)

**tool-app** · by VUKOZ (Czech forest research institute) · needs about 4 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2020-06 · active

- **What it does:** Desktop application and plugin system for visualising and analysing forest LiDAR point clouds, handling files with terabytes of data.
- **Good at:** Open GUI for forest metrics that scales to big files.
- **Weak at:** Smaller user base; research focus.
- **What people say:** A user following the source install steps hit a linker error (undefined reference to pthread_create) when building the classification tool with CMake.
- **Links:** [Repo](https://github.com/VUKOZ-OEL/3d-forest)
- **Discussion:** [1](https://github.com/VUKOZ-OEL/3d-forest/issues/2)
- **Popularity:** 98 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/VUKOZ-OEL/3d-forest/issues/4) · [2](https://github.com/VUKOZ-OEL/3d-forest/issues/8) · [3](https://github.com/VUKOZ-OEL/3d-forest/issues/7)

### 3DFIN (3D Forest INventory)

**tool-app** · by 3DFIN team · needs about 8 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2023-02 · maintained

- **What it does:** Point-cloud tool that computes tree height and diameter at breast height and basal area from terrestrial scans, with a GUI and a Python library.
- **Good at:** Practical forest-inventory numbers without GPU.
- **Weak at:** Needs clean ground-normalised clouds; tuned for terrestrial scans.
- **What people say:** A user reported that the pip-installed package did not load as a CloudCompare Python plugin, failing with a 'no module three_d_fin found' error even though the package was installed.
- **Links:** [Repo](https://github.com/3DFin/3DFin)
- **Discussion:** [1](https://github.com/3DFin/3DFin/issues/45)
- **Popularity:** 106 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/3DFin/3DFin/issues/42) · [2](https://github.com/3DFin/3DFin/issues/73) · [3](https://github.com/3DFin/3DFin/issues/66)

### CloudCompare

**tool-app** · by CloudCompare community (Daniel Girardeau-Montaut) · needs about 4 GB of memory (estimate) · runs on cpu · licence: GPL (mixed GPL/LGPL; GitHub reports other) · released 2012 · active

- **What it does:** Free desktop point-cloud viewer and editor with plugins such as CSF ground filter and manual segmentation.
- **Good at:** Visual QC and hand-labelling of tree and ground points; used to annotate deep-learning training data.
- **Weak at:** Not automatic tree segmentation by itself.
- **What people say:** TreeLearn issues show users asking how to annotate trees by hand in CloudCompare. ~4,900 stars.
- **Links:** [Repo](https://github.com/CloudCompare/CloudCompare)
- **Discussion:** [1](https://github.com/ecker-lab/TreeLearn/issues/19)
- **Popularity:** 4,910 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “CloudCompare is a 3D point cloud (and triangular mesh) processing software.” [source](https://github.com/CloudCompare/CloudCompare)
- **Discussions that name it:** [1](https://github.com/CloudCompare/CloudCompare/pull/1617) · [2](https://news.ycombinator.com/item?id=49951623)

### CSF (Cloth Simulation Filter)

**classical-method** · by Jianbo Qi · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2016 · maintained

- **What it does:** Ground-point filter that drapes a simulated cloth over an inverted point cloud to separate ground from non-ground; available as a Python/C++ library and CloudCompare plugin.
- **Good at:** Few parameters, simple, widely used for bare-earth extraction under forest.
- **Weak at:** Struggles on steep terrain unless tuned; classic geometry, no learning.
- **What people say:** A user reported that building the Python module from source failed on 64-bit Windows with MinGW, and asked for help because they were unfamiliar with compiling from source.
- **Links:** [Repo](https://github.com/jianboqi/CSF)
- **Discussion:** [1](https://github.com/jianboqi/CSF/issues/2)
- **Popularity:** 658 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Airborne LiDAR filtering method based on Cloth Simulation.” [source](https://github.com/jianboqi/CSF)
- **Discussions that name it:** [1](https://github.com/jianboqi/CSF/issues/60) · [2](https://github.com/jianboqi/CSF/issues/39) · [3](https://github.com/jianboqi/CSF/issues/27)

### ForAINet

**neural-model** · by ETH Zurich PRS lab (Xiang et al.) · memory need unknown · runs on nvidia · licence: custom (GitHub lists it as other) · released 2024-02 · maintained

- **What it does:** 3D deep-learning pipeline for semantic and instance segmentation of high-density airborne LiDAR point clouds for forest inventory.
- **Good at:** Early open deep-learning tree segmenter; basis of the FOR-instance style benchmarks.
- **Weak at:** Research code with complex 3D dependencies.
- **Research note (no link, unverified):** No forum thread read; ~120 stars and a July 2026 push.
- **Links:** [Repo](https://github.com/prs-eth/ForAINet)
- **Popularity:** 120 GitHub stars
- **Discussions that name it:** [1](https://github.com/prs-eth/ForAINet/issues/20) · [2](https://github.com/prs-eth/ForAINet/issues/1) · [3](https://github.com/prs-eth/ForAINet/issues/10) · [4](https://github.com/prs-eth/ForAINet/issues/4) · [5](https://github.com/prs-eth/ForAINet/issues/8)

### ForestFormer3D

**neural-model** · by SmartForest (NMBU), Xiang et al. (ICCV 2025) · n/a (OneFormer3D based) params · memory need unknown · runs on nvidia · licence: CC BY-NC 4.0 (non-commercial) · released 2025 · active

- **What it does:** End-to-end transformer that does semantic and tree-instance segmentation on forest point clouds in one pass; pretrained checkpoint on Zenodo.
- **Good at:** Unified ground, wood, leaf and instance output; reports a second-pass script for dense plots.
- **Weak at:** Non-commercial licence; hard install (Docker, patched libraries, hardcoded paths); trained on one A100, no small-GPU figure; misses trees in dense stands.
- **What people say:** Open issues ask for Blackwell/Hopper and PyTorch 2 support, report a missing build library in the README flow, and ask about missed detections in dense test data.
- **Links:** [Repo](https://github.com/SmartForest-no/ForestFormer3D)
- **Discussion:** [1](https://github.com/SmartForest-no/ForestFormer3D/issues/32) · [2](https://github.com/SmartForest-no/ForestFormer3D/issues/31) · [3](https://github.com/SmartForest-no/ForestFormer3D/issues/35)
- **Popularity:** 137 GitHub stars
- **When not to use it, from the project's page** (picked by a model, not rewritten): “In extremely dense test plots, the initial inference run may miss some trees.” [source](https://github.com/SmartForest-no/ForestFormer3D)
- **Discussions that name it:** [1](https://github.com/SmartForest-no/ForestFormer3D/issues/11) · [2](https://github.com/SmartForest-no/ForestFormer3D/issues/18) · [3](https://github.com/SmartForest-no/ForestFormer3D/issues/15) · [4](https://github.com/SmartForest-no/ForestFormer3D/issues/24) · [5](https://github.com/SmartForest-no/ForestFormer3D/issues/17)

### lasR

**library** · by r-lidar (Jean-Romain Roussel) · needs about 2 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 (bundled LGPL/MIT/BSD parts) · released 2023-11 · active

- **What it does:** C++ airborne LiDAR toolkit with R and Python APIs: composable pipelines for reading LAS/LAZ/COPC, noise filtering, DTM/DSM/CHM rasters, area metrics and individual tree segmentation; processes files in chunks.
- **Good at:** Fast, low memory, pipelines run over whole tile collections in parallel.
- **Weak at:** Not on CRAN (installed from r-universe); smaller community than lidR; ground classification is not described in detail on its README.
- **What people say:** Open threads and PRs cover CRS reprojection (transform_crs), faster point reading and tree-top fixes, a sign of fast active development.
- **Links:** [Repo](https://github.com/r-lidar/lasR)
- **Discussion:** [1](https://github.com/r-lidar/lasR/issues/371) · [2](https://github.com/r-lidar/lasR/pull/364)
- **Popularity:** 94 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The lasr library (pronounced "laser") is a C++ library for large scale airborne point cloud processing with C++, R and Python APIs.” “It can read and write .las, .laz, .copc.laz (local and remote storage) and .pcd files, compute metrics using an area-based approach, generate digital canopy models, segment individual trees, decimate point data, and process collections of files using multicore processing strategies.” [source](https://github.com/r-lidar/lasR)
- **Discussions that name it:** [1](https://github.com/r-lidar/lasR/issues/247) · [2](https://github.com/r-lidar/lasR/pull/165)

### lidR

**library** · by r-lidar (Jean-Romain Roussel) · needs about 8 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2016-02 · active

- **What it does:** R package for airborne LiDAR forestry: ground classification, normalisation, CHM, several tree-segmentation algorithms (including li2012), metrics and catalogue processing.
- **Good at:** The most documented open route to individual tree detection from airborne data; large tutorials and community.
- **Weak at:** Holds points in memory as data frames; installation problems when dependencies leave CRAN; scaling varies with future backends.
- **What people say:** The tracker shows a CRAN removal (requires archived rlas), a macOS Sequoia build failure, S3 reading questions and a report that multisession processing does not scale on Linux while future.mirai does.
- **Links:** [Repo](https://github.com/r-lidar/lidR)
- **Discussion:** [1](https://github.com/r-lidar/lidR/issues/851) · [2](https://github.com/r-lidar/lidR/issues/855) · [3](https://github.com/r-lidar/lidR/issues/846)
- **Popularity:** 718 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/r-lidar/lidR/issues/485) · [2](https://github.com/r-lidar/lidR/issues/392)

### PDAL

**library** · by PDAL project · needs about 2 GB of memory (estimate) · runs on cpu · licence: BSD (GitHub reports mixed licences) · released 2011 · active

- **What it does:** 'GDAL for point clouds': a pipeline library and CLI for reading, filtering, ground-classifying and converting LAS/LAZ and many other point-cloud formats.
- **Good at:** Industry-standard for point-cloud ETL; scriptable; ground filters like SMRF.
- **Weak at:** Not forestry-specific; pipelines are JSON and need learning.
- **What people say:** PDAL is used alongside GDAL in Python-based LiDAR and machine learning workflows, since its tools have Python bindings. One user pointed to its Li tree filter as a starting point for tree segmentation while noting that perfect segmentation is hard, and another built a LiDAR viewer that avoids PDAL and GDAL.
- **Links:** [Repo](https://github.com/PDAL/PDAL)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47446115) · [2](https://news.ycombinator.com/item?id=47413016) · [3](https://news.ycombinator.com/item?id=48888458)
- **Popularity:** 1,445 GitHub stars
- **Discussions that name it:** [1](https://github.com/PDAL/PDAL/pull/4647) · [2](https://github.com/PDAL/PDAL/pull/2391) · [3](https://github.com/PDAL/PDAL/pull/3337)

### Pointcept (Point Transformer V3 and Sonata)

**library** · by Pointcept · n/a (many models) params · memory need unknown · runs on nvidia · licence: MIT (PTv3 repo listed other) · released 2023-03 · active

- **What it does:** Codebase for 3D point-cloud perception with Point Transformer V3 and self-supervised Sonata/Concerto/Utonia encoders; used as a general backbone for forest segmentation research.
- **Good at:** Strong general 3D backbone and trainer you can fine-tune on forest labels.
- **Weak at:** Not forest-specific; research dependency stack.
- **Research note (no link, unverified):** ~3,300 stars. No forum thread read.
- **Links:** [Repo](https://github.com/Pointcept/Pointcept)
- **Popularity:** 3,324 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/Pointcept/Pointcept/issues/108) · [2](https://github.com/Pointcept/Pointcept/issues/91) · [3](https://github.com/Pointcept/Pointcept/issues/8) · [4](https://github.com/Pointcept/Pointcept/issues/190) · [5](https://github.com/Pointcept/Pointcept/issues/40)

### SegmentAnyTree

**neural-model** · by SmartForest (NMBU), Wielgosz et al. · n/a (torch-points3d model) params · memory need unknown · runs on nvidia · licence: MIT · released 2024-07 · maintained

- **What it does:** Sensor-agnostic individual-tree segmentation for laser-scanned forests (LAS, LAZ, PLY), distributed as a ready Docker image.
- **Good at:** Works across airborne, mobile and terrestrial scans without retraining; simple Docker run.
- **Weak at:** Linux only; CUDA 11.8 image 'not well tested'; Minkowski Engine pins make newer GPUs hard.
- **What people say:** Open issues include 'Cannot install on RTX 5070 (Blackwell)' due to torch-points3d and Minkowski Engine, Docker pandas errors, a wrong pretrained checkpoint report, and questions about confidence thresholds.
- **Links:** [Repo](https://github.com/SmartForest-no/SegmentAnyTree)
- **Discussion:** [1](https://github.com/SmartForest-no/SegmentAnyTree/issues/38) · [2](https://github.com/SmartForest-no/SegmentAnyTree/issues/33) · [3](https://github.com/SmartForest-no/SegmentAnyTree/issues/34)
- **Popularity:** 174 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/SmartForest-no/SegmentAnyTree/issues/31) · [2](https://github.com/SmartForest-no/SegmentAnyTree/issues/10) · [3](https://github.com/SmartForest-no/SegmentAnyTree/issues/13) · [4](https://github.com/SmartForest-no/SegmentAnyTree/issues/15) · [5](https://github.com/SmartForest-no/SegmentAnyTree/issues/1)

### TLS2trees

**classical-method** · by Phil Wilkes · needs about 8 GB of memory (estimate) · runs on cpu, nvidia · licence: GPL-3.0 · released 2021 · maintained

- **What it does:** Pipeline for tree separation from terrestrial scans, using FSCT-style semantic labels followed by graph-based tree instance separation.
- **Good at:** Handles tropical and temperate TLS plots; used as a comparison baseline by TreeLearn.
- **Weak at:** Slow on large plots; depends on FSCT labels.
- **Research note (no link, unverified):** TreeLearn's README says it outperforms TLS2trees on its benchmark.
- **Links:** [Repo](https://github.com/philwilkes/TLS2trees)
- **Popularity:** 81 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “This repository describes methods to extract individual trees from TLS point clouds.” [source](https://github.com/philwilkes/TLS2trees)

### TreeLearn

**neural-model** · by ecker-lab (University of Goettingen) · n/a (sparse-conv network) params · memory need unknown · runs on nvidia · licence: MIT · released 2023-09 · maintained

- **What it does:** Deep-learning segmentation of individual trees from ground-based laser-scanned forest point clouds, trained on 6,665 labelled trees; fine-tunable on your own labels.
- **Good at:** Fully automatic with little tuning; pretrained weights; open benchmark data.
- **Weak at:** spconv versions must match your CUDA stack; the Colab demo is broken; sloped road surfaces cause errors.
- **What people say:** Open issues include performance on sloped road surfaces and a shift in points; the README itself says the Colab demo is broken due to a CUDA 12.2 and spconv incompatibility.
- **Links:** [Repo](https://github.com/ecker-lab/TreeLearn)
- **Discussion:** [1](https://github.com/ecker-lab/TreeLearn/issues/22) · [2](https://github.com/ecker-lab/TreeLearn/issues/20)
- **Popularity:** 161 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “In this study, we propose TreeLearn, a deep learning-based approach for tree instance segmentation of forest point clouds.” “TreeLearn is trained on already segmented point clouds in a data-driven manner, making it less reliant on predefined features and algorithms.” [source](https://github.com/ecker-lab/TreeLearn)

### FSCT (Forest Structural Complexity Tool)

**neural-model** · by Sean Krisanski and Phil Wilkes forks · memory need unknown · runs on nvidia, cpu · licence: GPL-3.0 · released 2021 · stale

- **What it does:** Pipeline that segments terrestrial or mobile laser scans into ground, vegetation, stems, then single trees and measures diameters and heights.
- **Good at:** Packaged end to end, produces tree metrics, not just labels.
- **Weak at:** Last push Mar 2024 on the original (Jan 2025 on a fork); one fork advertises a 'faster, reproducible build'.
- **Research note (no link, unverified):** A third-party 'FSCT-Turbo' repo exists to speed up and reproduce the tool, hinting at the original's rough edges.
- **Links:** [Repo](https://github.com/SKrisanski/FSCT)
- **Popularity:** 186 GitHub stars · licence on record: GPL-3.0

## Where to watch

- github.com/SmartForest-no
- github.com/r-lidar
- github.com/ecker-lab/TreeLearn
- FOR-instance dataset
- r/gis
- r/remotesensing
- r/lidar
