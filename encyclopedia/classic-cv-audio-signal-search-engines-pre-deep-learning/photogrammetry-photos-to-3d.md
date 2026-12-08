# Photogrammetry (photos to 3D)

*Family: [Classic CV, audio signal & search engines (pre-deep-learning)](README.md) · 22 entries · maturity: moving-fast · researched 2026-12-02*

Rebuilds camera positions and 3D shape (point cloud, mesh, textured model) from overlapping photographs, using geometry solvers or, increasingly, feed-forward neural networks.

**Uses:** 3D-scanning objects and small scenes with a phone or camera; drone mapping: orthophotos, elevation models, point clouds; heritage and archaeology capture; camera poses to seed NeRF and Gaussian-splat training; game and VFX asset capture

## State of play

Classical structure-from-motion plus multi-view stereo is mature and open: COLMAP (4.2.1 on 2026-09-29) now contains the former GLOMAP as its global mapper, ships learned LoMa matching through ONNX and added HIP/ROCm dense reconstruction for AMD, while OpenMVS, OpenMVG, Meshroom (AliceVision) and OpenDroneMap cover meshing, texturing and drone workflows. The 16 GB budget is tight but workable: ODM's own table lists 4 GB for about 40 images and 16 GB for about 250, scaling roughly linearly, and Meshroom's depth maps require an NVIDIA CUDA GPU. The newest wave is feed-forward geometry transformers (DUSt3R, MASt3R, VGGT, MapAnything, Pi3, Depth Anything 3) that output poses and depth from a handful of images in one pass and fit in 16 GB, but many ship non-commercial weights and run out of memory on dozens of images. Practitioners treat them as seeds or fill-ins for classical pipelines rather than a full replacement. Open problems are metric scale, large image sets in limited VRAM, and the licence split between research and commercial weights.

## What's still missing

No open feed-forward reconstructor under a permissive licence scales past a few dozen images inside 16 GB; classic pipelines remain the only open path for hundreds of photos, and open, properly textured, scale-aware mesh output from the neural models is missing.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ACE Zero (ACE0)](#ace-zero-ace0) | neural-model | 8 GB | ≤16 GB | nvidia | Niantic research licence (all rights reserved; non-commercial) | maintained |
| [Agisoft Metashape](#agisoft-metashape) | tool-app | 16 GB | ≤16 GB | cpu, nvidia, amd, apple | Proprietary, paid (standard and professional editions) | active |
| [COLMAP](#colmap) | library | 8 GB | ≤16 GB | cpu, nvidia, amd, apple | BSD-3-Clause (new BSD, per its README) | active |
| [CUT3R](#cut3r) | neural-model | ? | ? | nvidia | see repo LICENSE (not confirmed) | active |
| [Depth Anything 3](#depth-anything-3) | neural-model | 1 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 for small and base; CC BY-NC 4.0 for large and giant | active |
| [DUSt3R](#dust3r) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | CC BY-NC-SA 4.0 (non-commercial) | maintained |
| [Fast3R](#fast3r) | neural-model | ? | ? | nvidia, cpu | FAIR NC Research License (non-commercial) | active |
| [hloc (Hierarchical Localization)](#hloc-hierarchical-localization) | library | 4 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [MapAnything](#mapanything) | neural-model | 6 GB | ≤16 GB | nvidia | Apache-2.0 variant (map-anything-apache); original CC BY-NC 4.0 | active |
| [MASt3R and MASt3R-SfM](#mast3r-and-mast3r-sfm) | neural-model | 5 GB | ≤16 GB | nvidia | CC BY-NC-SA 4.0 (non-commercial) | maintained |
| [Meshroom and AliceVision](#meshroom-and-alicevision) | tool-app | 8 GB | ≤16 GB | nvidia, cpu | MPL-2.0 | active |
| [MicMac](#micmac) | library | 8 GB | ≤16 GB | cpu | CeCILL-B (BSD-like French licence) | maintained |
| [MoGe, MoGe-2 and MoGe-3](#moge-moge-2-and-moge-3) | neural-model | 0.5 GB | ≤16 GB | nvidia, cpu | MIT code (DINOv2 parts Apache-2.0); check checkpoint card | active |
| [OpenDroneMap (ODM) and WebODM](#opendronemap-odm-and-webodm) | tool-app | 4 GB | ≤16 GB | cpu | AGPL-3.0 | active |
| [OpenMVG](#openmvg) | library | 4 GB | ≤16 GB | cpu | MPL-2.0 | maintained |
| [OpenMVS](#openmvs) | library | 8 GB | ≤16 GB | cpu, nvidia | AGPL-3.0 | active |
| [OpenSfM](#opensfm) | library | 4 GB | ≤16 GB | cpu | BSD-2-Clause | maintained |
| [Pi3](#pi3) | neural-model | 6 GB | ≤16 GB | nvidia | Pi3 weights BSD-2-Clause on the Hub; Pi3X CC BY-NC 4.0 | active |
| [RealityScan (formerly RealityCapture)](#realityscan-formerly-realitycapture) | tool-app | 16 GB | ≤16 GB | nvidia | Proprietary; per a 2026 roundup free only under stated exceptions, check Epic's current terms | active |
| [StreamVGGT](#streamvggt) | neural-model | ? | ? | nvidia | see repo LICENSE.txt (not confirmed) | active |
| [VGGT (Visual Geometry Grounded Transformer)](#vggt-visual-geometry-grounded-transformer) | neural-model | 8 GB | ≤16 GB | nvidia | Original weights CC BY-NC 4.0; a separate VGGT-1B-Commercial release under a custom Meta licence | active |
| [GLOMAP](#glomap) | library | 4 GB | ≤16 GB | cpu | BSD-3-Clause | superseded |

## Entries

### ACE Zero (ACE0)

**neural-model** · by Niantic · small scene-specific network trained per scene params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Niantic research licence (all rights reserved; non-commercial) · released 2024-04 · maintained

- **What it does:** Learns the scene as a coordinate regression network during reconstruction, estimating camera parameters for unposed images without a classical SfM front end.
- **Good at:** Fast, retrieval-free structure from motion for the many unposed images used to seed splat training.
- **Weak at:** Per-scene training on a GPU and a restrictive licence.
- **What people say:** Practitioners on GitHub call it amazing work and are pairing its estimated poses with Gaussian splatting (a community Docker setup runs it alongside nerfstudio), though some features such as visualization rendering don't work in the container. Users also report setup trouble under WSL2 and ask for official high-quality settings guidance and for ways to freeze all camera intrinsics.
- **Links:** [Repo](https://github.com/nianticlabs/acezero)
- **Discussion:** [1](https://github.com/nianticlabs/acezero/pull/31) · [2](https://github.com/nianticlabs/acezero/issues/9) · [3](https://github.com/nianticlabs/acezero/issues/40) · [4](https://github.com/nianticlabs/acezero/issues/39) · [5](https://github.com/nianticlabs/acezero/issues/8)
- **Popularity:** 811 GitHub stars

### Agisoft Metashape

**tool-app** · by Agisoft · needs about 16 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Proprietary, paid (standard and professional editions) · released 2010 · active

- **What it does:** A paid, closed photogrammetry package with Windows, macOS and Linux builds and a Python API, popular in survey, heritage and mapping work.
- **Good at:** Reliable end-to-end pipeline with good survey tooling and cross-platform support.
- **Weak at:** Paid licence and closed source; large projects want far more than 16 GB.
- **What people say:** Hobbyists and small-scale users call Metashape pretty good and a strong, affordable option, and one says its results are comparable to RealityCapture. People often feed drone or hand-taken photos into it to get meshes, and it is commonly run on NVIDIA GPUs with plenty of RAM. Meshroom is named as the free alternative.
- **Links:** [Home](https://www.agisoft.com)
- **Discussion:** [1](https://news.ycombinator.com/item?id=23127133) · [2](https://news.ycombinator.com/item?id=33090713) · [3](https://news.ycombinator.com/item?id=28937116) · [4](https://news.ycombinator.com/item?id=37328482) · [5](https://news.ycombinator.com/item?id=28084546)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44086653)

### COLMAP

**library** · by Johannes Schoenberger and contributors (ETH Zurich, UNC) · needs about 8 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: BSD-3-Clause (new BSD, per its README) · released 2014 · active

- **What it does:** General-purpose structure-from-motion and multi-view stereo with a GUI, CLI and Python bindings (pycolmap). Version 4.2 adds the incremental, global (ex-GLOMAP) and hierarchical mappers, learned LoMa matching via ONNX, ROCm patch-match stereo, a local browser 3D viewer and many solver fixes.
- **Good at:** Accurate camera poses, handles ordered and unordered sets, the de facto pose provider for NeRF and Gaussian splatting, sparse reconstruction works on CPU, runs on Linux, Windows, macOS and in Docker.
- **Weak at:** Dense reconstruction needs an NVIDIA (or newer AMD) GPU; meshes are plain and usually textured with OpenMVS; big sets use a lot of RAM and VRAM, and the learning curve is real.
- **What people say:** A long GitHub issue shows dense patch-match returning empty or noise depth maps on RTX 50-series and DGX Spark (compute capability 100 and above) with pre-built 3.13 binaries, while some self-built versions worked. Users on a 2026 discussion say sequential matching misses loop closures unless loop detection is enabled, and another thread confirms the 'Discarding reconstruction' log lines are normal output when the mapper keeps trying to seed extra models. On Hacker News a commenter recommends it for handheld video walkthroughs and geotagged photo sets.
- **Links:** [Repo](https://github.com/colmap/colmap) · [Home](https://colmap.github.io)
- **Discussion:** [1](https://github.com/colmap/colmap/issues/3514) · [2](https://github.com/colmap/colmap/discussions/4811) · [3](https://github.com/colmap/colmap/discussions/4302) · [4](https://news.ycombinator.com/item?id=32094603)
- **Popularity:** 13,354 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50732368) · [2](https://news.ycombinator.com/item?id=49424912) · [3](https://news.ycombinator.com/item?id=49306481) · [4](https://news.ycombinator.com/item?id=49296538)

### CUT3R

**neural-model** · by CUT3R authors (CVPR 2025 Oral) · memory need unknown · runs on nvidia · licence: see repo LICENSE (not confirmed) · released 2025-01 · active

- **What it does:** Continuous 3D perception model with a persistent state: it ingests frames online and updates the reconstruction, with linear memory growth in frame count.
- **Good at:** Streaming, online reconstruction from video or image folders; viser viewer.
- **Weak at:** Checkpoints on Google Drive; licence not stated on the page.
- **Research note (no link, unverified):** No forum thread read.
- **Links:** [Repo](https://github.com/CUT3R/CUT3R) · [Paper](https://arxiv.org/abs/2501.12387)
- **Popularity:** 1,526 GitHub stars

### Depth Anything 3

**neural-model** · by ByteDance Seed · 34M (small), 135M (base), 410M (large), 1.36B (giant) params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 for small and base; CC BY-NC 4.0 for large and giant · released 2025-11 · active

- **What it does:** A visual-geometry model that predicts consistent depth and camera pose from any number of images, spanning monocular depth to multi-view reconstruction, with sizes small enough for laptops.
- **Good at:** A permissively licensed small and base tier, very light on memory, folded into pySLAM as a depth source.
- **Weak at:** Best accuracy sits in the non-commercial large and giant sizes; not a full photogrammetry pipeline.
- **What people say:** Most of the feedback comes from GitHub issues, where users run into rough edges: depth maps with artifacts or odd patterns, sparse or duplicated point clouds from multi-view input, COLMAP exports that fail when training Gaussian splatting, and garbled splats when extrinsics are supplied. Others note the Gaussian splatting output is not perfectly aligned across views, and that removing the predicted position offset fixes alignment but hurts novel-view rendering. One commenter says the Depth Anything family is too heavy for microcontrollers, where small CNNs still dominate.
- **Links:** [Hugging Face](https://huggingface.co/depth-anything/DA3-BASE) · [Repo](https://github.com/ByteDance-Seed/Depth-Anything-3)
- **Family** (as declared on Hugging Face): others here built on it: [depth-anything.cpp](../vision/relative-depth-estimation.md#depth-anythingcpp)
- **Discussion:** [1](https://github.com/ByteDance-Seed/Depth-Anything-3/issues/22) · [2](https://github.com/ByteDance-Seed/Depth-Anything-3/issues/125) · [3](https://github.com/ByteDance-Seed/Depth-Anything-3/issues/117) · [4](https://github.com/ByteDance-Seed/Depth-Anything-3/issues/136) · [5](https://github.com/ByteDance-Seed/Depth-Anything-3/issues/46) · [6](https://github.com/ByteDance-Seed/Depth-Anything-3/issues/14)
- **Popularity:** 6,771 GitHub stars · 47 Hugging Face likes · 90,170 recent downloads · licence on record: apache-2.0

### DUSt3R

**neural-model** · by NAVER LABS Europe · 571M (ViT-Large, 512) params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: CC BY-NC-SA 4.0 (non-commercial) · released 2024-02 · maintained

- **What it does:** Predicts a pairwise 3D point map directly from two images without needing camera intrinsics or poses, then aligns many pairs globally to reconstruct a scene.
- **Good at:** Works from a few unposed images, even with very little overlap, and started the feed-forward 3D wave.
- **Weak at:** Non-commercial licence; relies on learned shape priors so fine detail and metric scale can be unreliable; pairwise alignment scales poorly with image count.
- **What people say:** On Hacker News people shared apartment-listing and kitchen reconstructions from two photos; one commenter noted it relies heavily on learned prior shapes like monocular depth models, which explains why it still works without overlap.
- **Links:** [Hugging Face](https://huggingface.co/naver/DUSt3R_ViTLarge_BaseDecoder_512_dpt) · [Repo](https://github.com/naver/dust3r) · [Home](https://dust3r.europe.naverlabs.com/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39581047)
- **Popularity:** 7,398 GitHub stars · 18 Hugging Face likes · 12,447 recent downloads
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45435568) · [2](https://news.ycombinator.com/item?id=42798260) · [3](https://news.ycombinator.com/item?id=42216135) · [4](https://github.com/naver/dust3r/issues/8) · [5](https://github.com/naver/dust3r/issues/54)

### Fast3R

**neural-model** · by Meta FAIR · memory need unknown · runs on nvidia, cpu · licence: FAIR NC Research License (non-commercial) · released 2025 · active

- **What it does:** Reconstructs a scene from many unposed images in one forward pass, returning a point map per view and PnP-estimated camera poses.
- **Good at:** One-pass multi-view reconstruction with a Gradio demo.
- **Weak at:** Non-commercial licence; VRAM limits for large image counts are not stated.
- **Research note (no link, unverified):** No forum thread read. Title claims 1000+ images in one pass but the page gives no tested limit.
- **Links:** [Repo](https://github.com/facebookresearch/fast3r)
- **Popularity:** 1,590 GitHub stars

### hloc (Hierarchical Localization)

**library** · by ETH Zurich CVG · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2020-07 · active

- **What it does:** A toolbox that plugs learned features and matchers (SuperPoint, DISK, ALIKED, LightGlue, LoMa) into COLMAP SfM and visual localization pipelines.
- **Good at:** Easy way to upgrade a COLMAP pipeline to learned features and retrieval-based pair selection.
- **Weak at:** Python research code; model weights carry their own licences.
- **What people say:** A contributor PR adds RobotCar-specific code to the toolbox.
- **Links:** [Repo](https://github.com/cvg/Hierarchical-Localization)
- **Discussion:** [1](https://github.com/cvg/Hierarchical-Localization/pull/31)
- **Popularity:** 4,280 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/cvg/Hierarchical-Localization/pull/162) · [2](https://github.com/cvg/Hierarchical-Localization/pull/467) · [3](https://github.com/cvg/Hierarchical-Localization/pull/478)

### MapAnything

**neural-model** · by Meta FAIR / Carnegie Mellon · 1.23B params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 variant (map-anything-apache); original CC BY-NC 4.0 · released 2025-09 · active

- **What it does:** A universal feed-forward model that returns metric 3D structure from images and optional extras (intrinsics, poses, depth) in one pass.
- **Good at:** Accepts partial known information to improve results, metric scale, has an Apache-licensed checkpoint.
- **Weak at:** Billion-parameter weights need a real GPU, and large image counts raise memory.
- **What people say:** Users find image-only inference gives reasonable-looking point clouds, but GitHub issues report problems when adding extra inputs: with ground-truth poses, scale improves but the cloud can turn incoherent, and posed multi-view input sometimes does worse than pose-free. Others report that outputs don't match LiDAR ground truth and that a recent update broke an integration. It's also used as a building block: a warehouse-dimensioning team cites it for predicting calibration directly, and ShapeR uses it to get metric points from monocular images.
- **Links:** [Hugging Face](https://huggingface.co/facebook/map-anything-apache) · [Repo](https://github.com/facebookresearch/map-anything)
- **Discussion:** [1](https://github.com/facebookresearch/map-anything/issues/93) · [2](https://github.com/facebookresearch/map-anything/issues/9) · [3](https://github.com/facebookresearch/map-anything/issues/33) · [4](https://github.com/facebookresearch/map-anything/issues/116) · [5](https://news.ycombinator.com/item?id=48465090) · [6](https://news.ycombinator.com/item?id=46683639)
- **Popularity:** 3,992 GitHub stars · 45 Hugging Face likes · 114,985 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “MapAnything is a simple, end-to-end trained transformer model that directly regresses the factored metric 3D geometry of a scene given various types of modalities as inputs.” “A single feed-forward model supports over 12 different 3D reconstruction tasks including multi-image sfm, multi-view stereo, monocular metric depth estimation, registration, depth completion and more.” [source](https://huggingface.co/facebook/map-anything-apache)
- **When to use it, from the project's page** (picked by a model, not rewritten): “A single feed-forward model supports over 12 different 3D reconstruction tasks including multi-image sfm, multi-view stereo, monocular metric depth estimation, registration, depth completion and more.” [source](https://huggingface.co/facebook/map-anything-apache)
- **Discussions that name it:** [1](https://github.com/facebookresearch/map-anything/issues/63) · [2](https://github.com/facebookresearch/map-anything/issues/2)

### MASt3R and MASt3R-SfM

**neural-model** · by NAVER LABS Europe · 689M (ViT-Large) params · needs about 5 GB of memory (estimate) · runs on nvidia · licence: CC BY-NC-SA 4.0 (non-commercial) · released 2024-06 · maintained

- **What it does:** Extends DUSt3R with dense local descriptors for accurate image matching, and a scalable SfM mode built on it; also the backbone of MASt3R-SLAM.
- **Good at:** Strong matches under big viewpoint change and metric-scale output, feeds many downstream SLAM and SfM tools.
- **Weak at:** Non-commercial licence; large collections exhaust RAM and VRAM.
- **What people say:** In a GitHub issue about running it on 1 to 5 thousand images, users report the process being killed for system RAM use and CUDA out-of-memory on a 230-photo phone set, with the only easy fix being smaller input images.
- **Links:** [Hugging Face](https://huggingface.co/naver/MASt3R_ViTLarge_BaseDecoder_512_catmlpdpt_metric) · [Repo](https://github.com/naver/mast3r)
- **Discussion:** [1](https://github.com/naver/mast3r/issues/61)
- **Popularity:** 3,185 GitHub stars · 21 Hugging Face likes · 66,952 recent downloads

### Meshroom and AliceVision

**tool-app** · by AliceVision association · needs about 8 GB of memory (estimate) · runs on nvidia, cpu · licence: MPL-2.0 · released 2018 · active

- **What it does:** A node-based photogrammetry app on the AliceVision framework. The 2025.1.0 release (August 2025) became a general visual-programming toolbox with a plugin system and optional AI plugins for segmentation, monocular depth, Gaussian splatting and geolocation.
- **Good at:** The friendliest free GUI from photos to textured mesh, with camera tracking, HDR panorama and photometric stereo nodes in the same tool.
- **Weak at:** Depth-map computation requires an NVIDIA CUDA GPU; no official macOS build; the 2025 release is over 10 GB to download.
- **What people say:** Hacker News readers call it fun and easy and report scans of toys and sculptures, but say speed lags RealityCapture and scale is arbitrary. A GPU-planning thread says VRAM matters most and one user had not seen more than 19 GB allocated even at full GPU use. Release-day comments complain about the 10 GB-plus size and broken download links.
- **Links:** [Repo](https://github.com/alicevision/Meshroom) · [Home](https://alicevision.org/#meshroom)
- **Discussion:** [1](https://news.ycombinator.com/item?id=23124417) · [2](https://github.com/alicevision/Meshroom/discussions/2727) · [3](https://github.com/alicevision/Meshroom/discussions/2839)
- **Popularity:** 13,131 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=23128168) · [2](https://news.ycombinator.com/item?id=34213365) · [3](https://github.com/alicevision/Meshroom/issues/595)

### MicMac

**library** · by IGN (French national mapping agency) and ENSG · needs about 8 GB of memory (estimate) · runs on cpu · licence: CeCILL-B (BSD-like French licence) · released 2016 · maintained

- **What it does:** An open photogrammetry suite from IGN for survey-grade work: bundle adjustment, dense matching, orthophoto and DEM production, with strong support for calibration and ground control.
- **Good at:** Metric accuracy and flexible camera models for surveyors and researchers, free for commercial use.
- **Weak at:** Steep learning curve and a command-line, parameter-heavy workflow.
- **What people say:** One commenter says they have not used MicMac but thinks it might be good. An issue reports that its user forum had been down for weeks.
- **Links:** [Repo](https://github.com/micmacIGN/micmac)
- **Discussion:** [1](https://news.ycombinator.com/item?id=23050272) · [2](https://github.com/micmacIGN/micmac/issues/161)
- **Popularity:** 941 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “MicMac is a free open-source photogrammetric software for 3D reconstruction under development at the National Institute of Geographic and Forestry Information - French Mapping Agency - (IGN) and the National School of Geographic Sciences (ENSG) withing the LASTIG lab.” [source](https://github.com/micmacIGN/micmac)
- **Discussions that name it:** [1](https://github.com/micmacIGN/micmac/issues/126) · [2](https://github.com/micmacIGN/micmac/issues/41) · [3](https://github.com/micmacIGN/micmac/issues/52)

### MoGe, MoGe-2 and MoGe-3

**neural-model** · by Microsoft · 35M to 1.25B (MoGe-2 vits/vitb/vitl, MoGe-3 vitl/vitg) params · needs about 0.5 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT code (DINOv2 parts Apache-2.0); check checkpoint card · released 2025 (MoGe-3 2026-08) · active

- **What it does:** Single-image geometry: metric point maps, depth, normals and camera field of view; the small MoGe-2 vits-normal is 35M parameters.
- **Good at:** Metric-scale geometry from one photo; sizes from tiny to ViT-g.
- **Weak at:** Single image only; weights licence must be read from the Hugging Face cards.
- **What people say:** Users on GitHub praise MoGe's results, with one amazed at how good equirectangular panoramas look when reprojected to point clouds. Common questions and complaints concern practical limits: scale is inconsistent between separate images of the same room and across video frames, and metric measurements from MoGe-2 can come out larger than real-life distances. Others ask for ONNX export, 360 panorama viewing, and whether the V2 data-refinement pipeline will be open sourced.
- **Links:** [Repo](https://github.com/microsoft/MoGe) · [Paper](https://arxiv.org/abs/2507.02546)
- **Discussion:** [1](https://github.com/microsoft/MoGe/issues/73) · [2](https://github.com/microsoft/MoGe/issues/6) · [3](https://github.com/microsoft/MoGe/issues/75) · [4](https://github.com/microsoft/MoGe/issues/20) · [5](https://github.com/microsoft/MoGe/issues/19) · [6](https://github.com/microsoft/MoGe/issues/81)
- **Popularity:** 3,194 GitHub stars

### OpenDroneMap (ODM) and WebODM

**tool-app** · by OpenDroneMap community · needs about 4 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 · released 2014 · active

- **What it does:** A toolkit and web interface that turn drone, balloon or kite photos into orthophotos, elevation models, point clouds and textured meshes; NodeODM exposes it over a REST API and can also drive MicMac.
- **Good at:** Turnkey aerial mapping with geotag handling and GCP support, Docker packaging, and a published RAM table so you can size hardware.
- **Weak at:** Memory scales with image count; the project's own docs say the GPU currently has no impact on performance; quality and ease of use trail the big commercial mapping suites.
- **What people say:** The ODM docs list 4 GB for about 40 images, 16 GB for 250, 32 GB for 500 and 64 GB for 1,500, scaling linearly. On Hacker News one commenter wanted their organisation to adopt it but found ease of use and output quality short of commercial mapping packages, while another said it was impressive on a recreational drone but missed guidance on how to shoot the photos.
- **Links:** [Repo](https://github.com/OpenDroneMap/ODM) · [Home](https://www.opendronemap.org/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=32094603) · [2](https://docs.opendronemap.org/installation/)
- **Popularity:** 6,665 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=37329092) · [2](https://news.ycombinator.com/item?id=14036684)

### OpenMVG

**library** · by Pierre Moulon and contributors · needs about 4 GB of memory (estimate) · runs on cpu · licence: MPL-2.0 · released 2013 · maintained

- **What it does:** A C++ multiple-view-geometry library and SfM pipelines (incremental and global) with clean, documented solvers, often paired with OpenMVS for dense output.
- **Good at:** Readable, modular geometry code, permissive MPL licence, good as a library inside other products.
- **Weak at:** Fewer new features than COLMAP, and lower-level to use for beginners.
- **What people say:** No forum thread read. The OpenMVS roadmap issue shows OpenMVG's author advising on scalable clustering for large scenes.
- **Links:** [Repo](https://github.com/openMVG/openMVG)
- **Discussion:** [1](https://github.com/cdcseacave/openMVS/issues/438)
- **Popularity:** 6,615 GitHub stars · licence on record: MPL-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “OpenMVG provides an end-to-end 3D reconstruction from images framework compounded of libraries, binaries, and pipelines.” [source](https://github.com/openMVG/openMVG)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42845078) · [2](https://news.ycombinator.com/item?id=36225141) · [3](https://github.com/openMVG/openMVG/issues/383) · [4](https://github.com/openMVG/openMVG/issues/938) · [5](https://news.ycombinator.com/item?id=48473615)

### OpenMVS

**library** · by Cosmin Cernazanu-Glavan (cdcseacave) and contributors · needs about 8 GB of memory (estimate) · runs on cpu, nvidia · licence: AGPL-3.0 · released 2015 · active

- **What it does:** Takes a sparse SfM result (from COLMAP, OpenMVG, Metashape and others) and produces dense point clouds, meshes, refined meshes and textures.
- **Good at:** Turns COLMAP poses into a textured mesh, runs on CPU with optional CUDA, an actively maintained community default for the MVS stage.
- **Weak at:** AGPL licence is awkward for commercial products; very large scenes need the scalable pipeline and a lot of RAM; historic reports of meshing stalls.
- **What people say:** An early issue titled 'ReconstructMesh taking forever' shows the maintainer treating long meshing runs as abnormal and asking for reproduction details, and the scalable-pipeline roadmap issue describes divide-and-conquer processing to handle scenes of any size.
- **Links:** [Repo](https://github.com/cdcseacave/openMVS)
- **Discussion:** [1](https://github.com/cdcseacave/openMVS/issues/180) · [2](https://github.com/cdcseacave/openMVS/issues/438)
- **Popularity:** 4,334 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=36225141) · [2](https://github.com/cdcseacave/openMVS/issues/11) · [3](https://github.com/cdcseacave/openMVS/issues/117)

### OpenSfM

**library** · by Mapillary (Meta); OpenDroneMap maintains a fork · needs about 4 GB of memory (estimate) · runs on cpu · licence: BSD-2-Clause · released 2014 · maintained

- **What it does:** A Python and C++ structure-from-motion pipeline with GPS and EXIF priors; it is the sparse reconstruction engine inside ODM.
- **Good at:** Handles large geotagged collections and street-level imagery, Python-friendly.
- **Weak at:** Dense reconstruction is left to other tools; less polished UI.
- **What people say:** Users running it through OpenDroneMap report much better reliability when they switch that pipeline to planar mode. One commenter says they love OpenSfM and OpenDroneMap, and a PR adds GPU SIFT for faster feature matching.
- **Links:** [Repo](https://github.com/mapillary/OpenSfM)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44810480) · [2](https://news.ycombinator.com/item?id=32127126) · [3](https://github.com/mapillary/OpenSfM/pull/623)
- **Popularity:** 3,831 GitHub stars · licence on record: BSD-2-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “OpenSfM is a Structure from Motion library written in Python.” “The library serves as a processing pipeline for reconstructing camera poses and 3D scenes from multiple images.” “It consists of basic modules for Structure from Motion (feature detection/matching, minimal solvers) with a focus on building a robust and scalable reconstruction pipeline.” [source](https://github.com/mapillary/OpenSfM)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=33949411)

### Pi3

**neural-model** · by Chinese academic team (yyfz233) · 959M (Pi3), 1.36B (Pi3X) params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: Pi3 weights BSD-2-Clause on the Hub; Pi3X CC BY-NC 4.0 · released 2025-07 · active

- **What it does:** A permutation-equivariant feed-forward reconstruction network that predicts poses and point maps without choosing a reference frame.
- **Good at:** No reference-view dependency, and the base Pi3 weights carry a permissive licence.
- **Weak at:** Same billion-parameter VRAM needs as VGGT; research code.
- **Research note (no link, unverified):** No forum thread read for this entry; the Hub shows the base model with by far the most downloads of the pair.
- **Links:** [Hugging Face](https://huggingface.co/yyfz233/Pi3) · [Repo](https://github.com/yyfz233/Pi3)
- **Popularity:** 22 Hugging Face likes · 413,556 recent downloads · licence on record: bsd-2-clause

### RealityScan (formerly RealityCapture)

**tool-app** · by Epic Games / Capturing Reality · needs about 16 GB of memory (estimate) · runs on nvidia · licence: Proprietary; per a 2026 roundup free only under stated exceptions, check Epic's current terms · released 2016 · active

- **What it does:** A closed, GPU-accelerated Windows photogrammetry and laser-scan app often named the speed and quality yardstick for photo-to-mesh work.
- **Good at:** Very fast alignment and meshing on NVIDIA GPUs, widely used in games and VFX.
- **Weak at:** Closed source and Windows-focused; licence terms depend on revenue.
- **What people say:** On Hacker News people ask when Meshroom will catch up with Reality Capture in speed, and one asked for a head-to-head comparison since it seems to become the standard in non-free photogrammetry.
- **Links:** [Home](https://www.unrealengine.com/realityscan)
- **Discussion:** [1](https://news.ycombinator.com/item?id=23124417)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47278130) · [2](https://news.ycombinator.com/item?id=47100749)

### StreamVGGT

**neural-model** · by wzzheng (academic) · memory need unknown · runs on nvidia · licence: see repo LICENSE.txt (not confirmed) · released 2025-07 · active

- **What it does:** Causal-attention VGGT variant with cached memory tokens that updates a reconstruction incrementally as frames arrive.
- **Good at:** Streaming 4D geometry without reprocessing past frames; FlashAttention-2 inference.
- **Weak at:** Licence and memory figures not stated.
- **Research note (no link, unverified):** No forum thread read.
- **Links:** [Repo](https://github.com/wzzheng/StreamVGGT)
- **Popularity:** 1,002 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “StreamVGGT, a causal transformer architecture for real-time streaming 4D visual geometry perception compatiable with LLM-targeted attention mechanism (e.g., FlashAttention), delivers both fast inference and high-quality 4D reconstruction.” [source](https://github.com/wzzheng/StreamVGGT)

### VGGT (Visual Geometry Grounded Transformer)

**neural-model** · by Meta AI and University of Oxford VGG · 1.26B params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Original weights CC BY-NC 4.0; a separate VGGT-1B-Commercial release under a custom Meta licence · released 2025-03 · active

- **What it does:** A single feed-forward transformer that takes one to hundreds of images and outputs camera poses, depth maps, point maps and tracks in one pass, with an export script to COLMAP format.
- **Good at:** Seconds-fast reconstruction from small sets, good as a pose initialiser for Gaussian splatting or a classical pipeline.
- **Weak at:** Memory grows with image count; the licence is restrictive; reports of out-of-memory on 24 GB cards with the bundle-adjusted COLMAP demo.
- **What people say:** Hacker News readers liked the paper but one found a Hugging Face demo result mediocre (half the features missing) and another suspected famous landmarks in training data inflate the showcase. A GitHub issue reports CUDA out-of-memory running the COLMAP demo on a 4090 with 40 images while an A100 ran it using about 10 GB.
- **Links:** [Hugging Face](https://huggingface.co/facebook/VGGT-1B) · [Repo](https://github.com/facebookresearch/vggt)
- **Family** (as declared on Hugging Face): others here built on it: [VGG-T3](../vision/multi-view-3d-reconstruction.md#vgg-t3)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43470651) · [2](https://github.com/facebookresearch/vggt/issues/238)
- **Popularity:** 14,713 GitHub stars · 154 Hugging Face likes · 901,351 recent downloads · licence on record: cc-by-nc-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Visual Geometry Grounded Transformer (VGGT, CVPR 2025) is a feed-forward neural network that directly infers all key 3D attributes of a scene, including extrinsic and intrinsic camera parameters, point maps, depth maps, and 3D point tracks, from one, a few, or hundreds of its views, within seconds.” [source](https://huggingface.co/facebook/VGGT-1B)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46181949) · [2](https://news.ycombinator.com/item?id=44452268) · [3](https://news.ycombinator.com/item?id=43825100) · [4](https://github.com/facebookresearch/vggt/issues/45)

### GLOMAP

**library** · by Linfei Pan, Daniel Barath, Marc Pollefeys, Johannes Schoenberger · needs about 4 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2024-05 · superseded

- **What it does:** A global structure-from-motion pipeline that solves all camera rotations and positions together instead of adding images one at a time. Its repository is now deprecated because the functionality moved into COLMAP as the global mapper.
- **Good at:** Much faster than incremental SfM on large sets with comparable quality, takes a COLMAP database as input.
- **Weak at:** Repository archived 2026-01; the old mapper_resume mode has no direct equivalent in colmap global_mapper yet.
- **What people say:** A 2026 COLMAP discussion asks how to reproduce glomap mapper_resume with the new colmap global_mapper; a reply confirms global_mapper still builds a fresh reconstruction manager and has no input-path option in 4.2.0.
- **Links:** [Repo](https://github.com/colmap/glomap) · [Paper](https://arxiv.org/pdf/2407.20219) · [Home](https://lpanaf.github.io/eccv24_glomap/)
- **Discussion:** [1](https://github.com/colmap/colmap/discussions/4493)
- **Popularity:** 2,343 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41944074) · [2](https://github.com/colmap/glomap/issues/128) · [3](https://github.com/colmap/glomap/issues/145)

## Where to watch

- github.com/colmap/colmap releases and discussions
- github.com/alicevision and github.com/meshroomHub
- community.opendronemap.org
- github.com/naver and github.com/facebookresearch (VGGT, MapAnything)
- github.com/cvg
- r/photogrammetry
- r/3Dscanning
- MeshLab and CloudCompare for mesh and cloud cleanup
