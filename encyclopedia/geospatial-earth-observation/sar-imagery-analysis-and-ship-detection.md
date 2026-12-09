# SAR imagery analysis and ship detection

*Family: [Geospatial & earth observation](README.md) · 15 entries · maturity: moving-fast · researched 2026-12-02*

Processes synthetic aperture radar (radar) satellite imagery, mainly Sentinel-1, to detect ships and other objects, map floods and land cover, filter speckle noise, and measure ground motion with interferometry.

**Uses:** Detecting ships that do not broadcast AIS (dark vessels) for maritime monitoring and fisheries enforcement; Flood extent mapping through cloud; Terrain-corrected radar backscatter for time-series analysis; Ground deformation and subsidence monitoring with InSAR; Speckle removal and SAR-optical land-cover work

## State of play

SAR work splits into two toolchains. Processing is dominated by classical, mature open software: ESA SNAP, pyroSAR, the OPERA RTC chain on ISCE3, and InSAR packages like ISCE and MintPy. Detection and mapping uses neural nets: small YOLO-class ship detectors trained on HRSID, SSDD, LS-SSDD or xView3 data, Ai2's Skylight vessel models for Sentinel-1, the OpenSAR Insight pose-style detector that works directly on range-compressed raw data, and Microsoft's compact Sentinel-1 flood model. Many public ship repos are student projects, so check the training data and class of ships. The xView3 first-place solution has heavy inference needs (a 24 GB card ran out of memory in one report), so it is left out. SAR foundation models and SAR-CLIP models exist but are new. Speckle, geometry (layover and shadow) and the need for careful calibration make off-the-shelf optical models a poor fit.

## What's still missing

There are few open, well-documented SAR ship detectors trained on diverse sensors and sea states; many Hub checkpoints are small-dataset experiments. No open SAR foundation model has a mature, easy-to-run fine-tuning path.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Classical speckle filters (Lee, refined Lee, Frost)](#classical-speckle-filters-lee-refined-lee-frost) | classical-method | 0.5 GB | ≤16 GB | cpu | n/a (standard algorithms; GPL-3.0 inside SNAP) | active |
| [Community SAR ship YOLO fine-tunes (HRSID and SSDD)](#community-sar-ship-yolo-fine-tunes-hrsid-and-ssdd) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | varies per repository | active |
| [ESA SNAP (Sentinel-1 toolbox)](#esa-snap-sentinel-1-toolbox) | tool-app | 8 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [ISCE2 and ISCE3](#isce2-and-isce3) | library | ? | ? | cpu | custom licence (not detected by GitHub; check repository) | active |
| [Marine vessel YOLO models for Sentinel-2](#marine-vessel-yolo-models-for-sentinel-2) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | AGPL-3.0 | maintained |
| [Microsoft AI for Good SAR flood model](#microsoft-ai-for-good-sar-flood-model) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [MintPy](#mintpy) | library | ? | ? | cpu | custom licence (not detected by GitHub; check repository) | active |
| [OpenSAR Insight vessel detection](#opensar-insight-vessel-detection) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | AGPL-3.0 (weights); MIT for other pipeline components | active |
| [OPERA RTC-S1 processor](#opera-rtc-s1-processor) | library | ? | ? | cpu | Apache-2.0 | maintained |
| [pyroSAR](#pyrosar) | library | 4 GB | ≤16 GB | cpu | MIT | active |
| [SARCLIP](#sarclip) | neural-model | 4 GB | ≤16 GB | nvidia | MIT | maintained |
| [Two-parameter CFAR ship detection](#two-parameter-cfar-ship-detection) | classical-method | 0.5 GB | ≤16 GB | cpu | MIT (example repository) | active |
| [Ai2 vessel-detection-sentinels (Skylight)](#ai2-vessel-detection-sentinels-skylight) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | Apache-2.0 (repository archived) | stale |
| [SAR2SAR despeckling](#sar2sar-despeckling) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | no licence file | stale |
| [SARfish](#sarfish) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | MIT | stale |

## Entries

### Classical speckle filters (Lee, refined Lee, Frost)

**classical-method** · by community (implemented in SNAP and pyroSAR) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: n/a (standard algorithms; GPL-3.0 inside SNAP) · released 1980 · active

- **What it does:** Adaptive local-statistics filters that reduce speckle while trying to preserve edges.
- **Good at:** Fast, deterministic cleanup before detection or classification.
- **Weak at:** Blurs thin features; one size does not fit all scenes.
- **Research note (no link, unverified):** Standard first step in all SAR workflows.

### Community SAR ship YOLO fine-tunes (HRSID and SSDD)

**neural-model** · by community (various Hub users) · YOLOv5, YOLOv8n and small DETR variants params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: varies per repository · released 2023 · active

- **What it does:** Hub checkpoints trained on public SAR ship datasets such as HRSID, SSDD and LS-SSDD; the datasets themselves have open licences (HRSID GPL-3.0, SSDD and LS-SSDD Apache-2.0).
- **Good at:** Quick experiments and teaching with tiny detectors.
- **Weak at:** Small chips from a few sensors; sensitive to sea state, port clutter and resolution; many are untested personal projects.
- **Research note (no link, unverified):** Download counts are in the single or low double digits.
- **Links:** [Hugging Face](https://huggingface.co/PUSHPENDAR/hrsid-ship-detection) · [Repo](https://github.com/chaozhong2010/HRSID)
- **Popularity:** 312 GitHub stars · 1 Hugging Face likes · 13 recent downloads · licence on record: apache-2.0

### ESA SNAP (Sentinel-1 toolbox)

**tool-app** · by European Space Agency (SNAP development team) · needs about 8 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released unknown · active

- **What it does:** The desktop and command-line toolbox for Sentinel data: calibration, terrain correction, speckle filtering, coregistration and object detection graphs for Sentinel-1.
- **Good at:** The reference workflow for SAR preprocessing, used by almost every open SAR project.
- **Weak at:** Java and large-memory; graph XML is fiddly; Python access via snappy is awkward.
- **What people say:** SNAP is praised as a powerful free toolkit for downloading and processing ESA satellite imagery, and it pairs well with QGIS through their Python bindings. Developers have also contributed fixes to its engine, such as clipping and rounding in tile sample writes.
- **Links:** [Repo](https://github.com/senbox-org/snap-engine)
- **Discussion:** [1](https://news.ycombinator.com/item?id=29696429) · [2](https://github.com/senbox-org/snap-engine/pull/267)
- **Popularity:** 218 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/senbox-org/snap-engine/pull/160) · [2](https://github.com/senbox-org/snap-engine/pull/427)

### ISCE2 and ISCE3

**library** · by NASA JPL and Caltech · memory need unknown · runs on cpu · licence: custom licence (not detected by GitHub; check repository) · released 2019 · active

- **What it does:** InSAR Scientific Computing Environment: C++ and Python software for SAR focusing, coregistration and interferogram formation; ISCE3 is the new generation used for NASA missions.
- **Good at:** Rigorous interferogram generation for research and operations.
- **Weak at:** Hard to install and configure; research-lab documentation.
- **Links:** [Repo](https://github.com/isce-framework/isce3)
- **Popularity:** 255 GitHub stars
- **Discussions that name it:** [1](https://github.com/isce-framework/isce3/pull/231) · [2](https://github.com/isce-framework/isce3/pull/235) · [3](https://github.com/isce-framework/isce3/pull/173) · [4](https://github.com/isce-framework/isce3/pull/144)

### Marine vessel YOLO models for Sentinel-2

**neural-model** · by Janne Mäyrä and colleagues · YOLOv8 and YOLO11 small (tens of MB) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: AGPL-3.0 · released 2023-08 · maintained

- **What it does:** YOLO detectors for marine vessels in Sentinel-2 RGB imagery from a Remote Sensing of Environment study on recreational boat traffic, with newer weights and a TorchGeo re-host.
- **Good at:** Detecting small boats in optical imagery when radar is not available.
- **Weak at:** Optical only (clouds block it); AGPL; an older YOLOv8 release is marked mostly obsolete by the author.
- **Research note (no link, unverified):** Small download counts; the card flags the older repo as obsolete in favour of the newer one.
- **Links:** [Hugging Face](https://huggingface.co/torchgeo/yolo11s_marine_vessel_detection)
- **Popularity:** 2 Hugging Face likes · 21 recent downloads · licence on record: agpl-3.0

### Microsoft AI for Good SAR flood model

**neural-model** · by Microsoft AI for Good · small (checkpoint ~30 MB) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024-09 · maintained

- **What it does:** Maps flood extent from a pre- and post-event Sentinel-1 pair; see the land-cover and flood category for details.
- **Good at:** Through-the-cloud flood mapping on a laptop.
- **Weak at:** Needs matching acquisitions and terrain-corrected data.
- **What people say:** Windows users report a NotImplementedError when loading the checkpoint, because it was saved on Linux or macOS with PosixPath objects. A pull request adds a fix for this cross-platform loading problem.
- **Links:** [Repo](https://github.com/microsoft/ai4g-flood)
- **Discussion:** [1](https://github.com/microsoft/ai4g-flood/issues/15) · [2](https://github.com/microsoft/ai4g-flood/pull/16)
- **Popularity:** 74 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “This repository contains a flood detection model that uses Synthetic Aperture Radar (SAR) imagery from the Planetary Computer to identify flooded areas.” “The flood detection model is based on a U-Net architecture with a MobileNetV2 encoder.” “It takes SAR imagery (VV and VH polarizations) as input and produces binary flood maps.” [source](https://github.com/microsoft/ai4g-flood)

### MintPy

**library** · by Zhang Yunjun, Heresh Fattahi and the InSAR community · memory need unknown · runs on cpu · licence: custom licence (not detected by GitHub; check repository) · released 2014-08 · active

- **What it does:** Python toolbox that takes stacks of interferograms and produces displacement time series and velocity maps for ground deformation.
- **Good at:** Subsidence, landslide and earthquake deformation mapping with a well-documented workflow.
- **Weak at:** Memory use grows quickly with large stacks.
- **What people say:** A long-running issue reports MemoryError on a 15-degree swath with more than 1000 interferograms.
- **Links:** [Repo](https://github.com/insarlab/MintPy)
- **Discussion:** [1](https://github.com/insarlab/MintPy/issues/216)
- **Popularity:** 857 GitHub stars
- **Discussions that name it:** [1](https://github.com/insarlab/MintPy/pull/765) · [2](https://github.com/insarlab/MintPy/issues/540) · [3](https://github.com/insarlab/MintPy/pull/696) · [4](https://github.com/insarlab/MintPy/pull/685)

### OpenSAR Insight vessel detection

**neural-model** · by OpenSAR Insight consortium (ESA Phi-Lab code, University of Alcala project site) · YOLO26s-Pose teacher and distilled YOLO26n-Pose student params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: AGPL-3.0 (weights); MIT for other pipeline components · released 2026-07 · active

- **What it does:** Ultralytics YOLO-pose checkpoints that detect vessels, including those not broadcasting AIS, in range-compressed Sentinel-1 data, outputting a box plus heading keypoints. A lightweight student is meant for fast or onboard use.
- **Good at:** Dark-vessel detection from very early processing levels with tiny models; open dataset and pipeline.
- **Weak at:** Very new, with few stars and no community reports; AGPL for the weights.
- **Research note (no link, unverified):** The project is at an early stage.
- **Links:** [Hugging Face](https://huggingface.co/opensar-insight/vessel-detection-model) · [Repo](https://github.com/ESA-PhiLab/OpenSARInsight) · [Home](https://opensarinsightweb.web.uah.es/)
- **Popularity:** 5 GitHub stars · 35 recent downloads · licence on record: agpl-3.0

### OPERA RTC-S1 processor

**library** · by NASA JPL OPERA project · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2022-07 · maintained

- **What it does:** NASA's software that produces radiometrically terrain-corrected Sentinel-1 backscatter on ISCE3, the basis for several OPERA products.
- **Good at:** Carefully calibrated, analysis-ready backscatter.
- **Weak at:** Heavy installation (conda with ISCE3) and compute.
- **Links:** [Repo](https://github.com/opera-adt/RTC)
- **Popularity:** 29 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/opera-adt/RTC/pull/9) · [2](https://github.com/opera-adt/RTC/pull/16) · [3](https://github.com/opera-adt/RTC/pull/35) · [4](https://github.com/opera-adt/RTC/pull/47)

### pyroSAR

**library** · by John Truckenbrodt and contributors · needs about 4 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · active

- **What it does:** A Python framework for large-scale SAR processing that drives SNAP and GAMMA, handles scene metadata, geocoding and archive management.
- **Good at:** Scripting Sentinel-1 processing chains at scale.
- **Weak at:** Depends on SNAP or GAMMA installs; learning curve.
- **What people say:** Newcomers ask for help starting out and report geocoding errors; the maintainers answer in issues.
- **Links:** [Repo](https://github.com/johntruckenbrodt/pyroSAR)
- **Discussion:** [1](https://github.com/johntruckenbrodt/pyroSAR/issues/297)
- **Popularity:** 616 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/johntruckenbrodt/pyroSAR/issues/46) · [2](https://github.com/johntruckenbrodt/pyroSAR/issues/191)

### SARCLIP

**neural-model** · by BiliSakura (Hub user) · CLIP ViT-L/14 class params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2026-02 · maintained

- **What it does:** A CLIP-style image-text model for SAR imagery that supports zero-shot classification, retrieval and image-text inference.
- **Good at:** Zero-shot labelling and search over SAR chips.
- **Weak at:** Third-party release; the card recommends a 12 GB GPU.
- **Research note (no link, unverified):** Roughly tens of downloads.
- **Links:** [Hugging Face](https://huggingface.co/BiliSakura/SARCLIP-ViT-L-14)
- **Popularity:** 2 Hugging Face likes · 34 recent downloads · licence on record: mit

### Two-parameter CFAR ship detection

**classical-method** · by community (classical radar detection; example MATLAB code) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT (example repository) · released unknown · active

- **What it does:** A constant false alarm rate detector that estimates local sea-clutter statistics and flags pixels brighter than a threshold; improved variants add Rayleigh models and morphology.
- **Good at:** No training data, interpretable, runs anywhere, and is the standard method in ESA's tools.
- **Weak at:** False alarms on rough seas and ports; hard to tune for different incidence angles.
- **What people say:** A user studying the CFAR code asks where its threshold formula comes from and whether the mean-and-deviation test carries over to Rayleigh-distributed sea clutter.
- **Links:** [Repo](https://github.com/Rc-W024/SAR_Ship_detection_CFAR)
- **Discussion:** [1](https://github.com/Rc-W024/SAR_Ship_detection_CFAR/issues/2)
- **Popularity:** 118 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “In this project, an improved two-parameter CFAR algorithm based on Rayleigh distribution and morphological processing is proposed to perform ship detection and recognition in high resolution SAR images.” [source](https://github.com/Rc-W024/SAR_Ship_detection_CFAR)

### Ai2 vessel-detection-sentinels (Skylight)

**neural-model** · by Allen Institute for AI (Ai2) · detector models for Sentinel-1 and Sentinel-2 (details not checked) params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 (repository archived) · released 2023-08 · stale

- **What it does:** Open code, annotations and models for detecting vessels in Sentinel-1 radar and Sentinel-2 optical/infrared imagery, the same models that run in production in the Skylight ocean-conservation platform.
- **Good at:** A production-hardened, openly documented training set and tools for maritime detection.
- **Weak at:** The repository is archived; training imagery must be downloaded from ESA.
- **Research note (no link, unverified):** The card links to a 2023 paper on deploying satellite AI for ocean conservation.
- **Links:** [Repo](https://github.com/allenai/vessel-detection-sentinels) · [Paper](https://arxiv.org/abs/2312.03207)
- **Popularity:** 53 GitHub stars · licence on record: Apache-2.0

### SAR2SAR despeckling

**neural-model** · by Emanuele Dalsasso (Telecom Paris) and colleagues · small CNN (~1M-class) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: no licence file · released 2020-06 · stale

- **What it does:** A self-supervised despeckling network that trains on pairs of independent speckle realisations of the same scene, with a notebook implementation.
- **Good at:** Removing speckle without clean reference images.
- **Weak at:** Tied to the sensor statistics it was trained on; stale since 2021.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/emanueledalsasso/SAR2SAR)
- **Popularity:** 49 GitHub stars

### SARfish

**neural-model** · by MJCruickshank (GitHub) · Faster R-CNN with ResNet-50-FPN (LS-SSDD trained) params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2022-08 · stale

- **What it does:** A command-line OSINT helper that splits a Sentinel-1 VH GeoTIFF into 800 by 800 tiles, detects possible ships and writes a GeoJSON of points.
- **Good at:** A simple, readable baseline to see Sentinel-1 ship detection end to end.
- **Weak at:** The README warns outputs should not be relied on; trained on one dataset; low maintenance.
- **What people say:** An issue proposes making it pip- and conda-installable and the maintainers welcomed the idea; another asks for an older GDAL version.
- **Links:** [Repo](https://github.com/MJCruickshank/SARfish)
- **Discussion:** [1](https://github.com/MJCruickshank/SARfish/issues/5)
- **Popularity:** 163 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “SARfish is a program designed to help Open Source Intelligence (OSINT) researchers investigate maritime traffic.” “The program runs on a Faster R-CNN model with a ResNet-50-FPN backbone retrained on the Large-Scale SAR Ship Detection Dataset-v1.0 (LS-SSDD-v1.0).” [source](https://github.com/MJCruickshank/SARfish)

## Where to watch

- ESA Phi-Lab and Copernicus
- Ai2 Skylight and Global Fishing Watch
- NASA JPL OPERA and ASF
- IEEE GRSS SAR challenges (xView3, SpaceNet 6)
- Hugging Face tags for SAR and remote sensing
