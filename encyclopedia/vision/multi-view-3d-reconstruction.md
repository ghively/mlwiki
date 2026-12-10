# Multi-view 3D reconstruction

*Family: [Vision](README.md) · 30 entries · maturity: moving-fast · researched 2026-12-02*

Builds a 3D scene (camera poses and dense points or depth) from several ordinary photos or a video, either with classic SfM/MVS pipelines or with a single feed-forward transformer.

**Uses:** Room and object scans; Photogrammetry and mapping; Initialising Gaussian-splat or NeRF training; Robot and AR mapping

## State of play

VGGT (CVPR 2025 best paper) made feed-forward reconstruction mainstream: one pass predicts cameras, depth and point maps for tens of images, and a crowd of follow-ups appeared. Meta's own VGGT-Omega (2026) and the Apache-licensed MapAnything (which optionally takes intrinsics, poses or depth) lead the Meta side; Pi3 (BSD) and Pi3X/Pi4 (non-commercial) from the community; NVIDIA's VGG-T3 (linear scaling) and DVLT (a 117M looped transformer); ByteDance's Depth Anything 3; Tencent's HunyuanWorld-Mirror; and streaming models such as LingBot-Map for long video. Almost all weights are non-commercial: MapAnything-Apache, Pi3 and LingBot-Map v1 are the main permissive exceptions. Classical stacks (COLMAP, OpenMVG/OpenMVS, Meshroom, OpenSfM, hloc) remain more accurate and the safer choice for large photo sets, though much slower and needing more images. Practitioners treat feed-forward models as great initialisers or for quick previews, and report scale or pose mismatches on out-of-domain scenes and out-of-memory at 16 GB with careless preprocessing.

## What's still missing

Permissively licensed feed-forward models are scarce (MapAnything-Apache, Pi3, LingBot-Map v1, DA3 Small/Base). Reliable scale on out-of-domain scenes and robust handling of many images in 16 GB remain open problems.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [4DAnything](#4danything) | neural-model | 24 GB | 32 GB class | nvidia | SAM License (derived from SAM 3D Objects) | active |
| [COLMAP](#colmap) | classical-method | 2 GB | ≤16 GB | cpu, nvidia, apple | BSD-3-Clause (some optional dependencies GPL) | active |
| [CUT3R](#cut3r) | neural-model | 5 GB | ≤16 GB | nvidia | CC-BY-NC-SA 4.0 | maintained |
| [Depth Anything 3 (any-view mode)](#depth-anything-3-any-view-mode) | neural-model | 2 GB | ≤16 GB | nvidia, apple, cpu, phone | Apache-2.0 (Small, Base); CC-BY-NC-4.0 (Large, Giant, Nested) | active |
| [DVLT (Deja View Looping Transformer)](#dvlt-deja-view-looping-transformer) | neural-model | 2 GB | ≤16 GB | nvidia | NVIDIA OneWay Noncommercial licence for weights; code mostly Apache-2.0 | active |
| [hloc (Hierarchical-Localization) with LightGlue](#hloc-hierarchical-localization-with-lightglue) | library | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [LingBot-Map](#lingbot-map) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 (v1) | active |
| [LingBot-Map 2.0 (base streaming)](#lingbot-map-20-base-streaming) | neural-model | 8 GB | ≤16 GB | nvidia | CC-BY-NC-4.0 | active |
| [LoGeR](#loger) | neural-model | 6 GB | ≤16 GB | nvidia | no licence stated | active |
| [MapAnything](#mapanything) | neural-model | 8 GB | ≤16 GB | nvidia, apple | Apache-2.0 (map-anything-apache) or CC-BY-NC-4.0 (map-anything) | active |
| [MASt3R and MASt3R-SfM / MASt3R-SLAM](#mast3r-and-mast3r-sfm--mast3r-slam) | neural-model | 5 GB | ≤16 GB | nvidia | CC-BY-NC-SA 4.0 | maintained |
| [Meshroom / AliceVision](#meshroom--alicevision) | tool-app | 4 GB | ≤16 GB | cpu, nvidia | MPL-2.0 | active |
| [OpenMVG and OpenMVS](#openmvg-and-openmvs) | library | 2 GB | ≤16 GB | cpu, nvidia | MPL-2.0 (OpenMVG); AGPL-3.0 (OpenMVS) | active |
| [OpenSfM](#opensfm) | library | 2 GB | ≤16 GB | cpu | BSD-2-Clause | active |
| [Pi3 (pi-cubed)](#pi3-pi-cubed) | neural-model | 6 GB | ≤16 GB | nvidia, apple | BSD-2-Clause (weights), BSD-3-Clause (code) | active |
| [Pi3X](#pi3x) | neural-model | 8 GB | ≤16 GB | nvidia | CC-BY-NC-4.0 | active |
| [Pi4](#pi4) | neural-model | 4 GB | ≤16 GB | nvidia | CC-BY-NC-4.0 | active |
| [SOLV3R](#solv3r) | neural-model | 0.6 GB | ≤16 GB | nvidia | other (see model card) | active |
| [StreamVGGT](#streamvggt) | neural-model | 8 GB | ≤16 GB | nvidia | CC-BY-NC-SA 4.0 | maintained |
| [SURGE](#surge) | neural-model | 3 GB | ≤16 GB | nvidia | CC-BY-NC-4.0 (weights); MIT code | active |
| [VGG-T3](#vgg-t3) | neural-model | 8 GB | ≤16 GB | nvidia | NVIDIA OneWay Noncommercial | active |
| [VGGT-1B](#vggt-1b) | neural-model | 8 GB | ≤16 GB | nvidia, apple, cpu | VGGT License v1 (non-commercial); a gated commercial checkpoint exists | active |
| [VGGT-1B-Commercial](#vggt-1b-commercial) | neural-model | 8 GB | ≤16 GB | nvidia, apple | VGGT acceptable-use licence (gated, manual approval) | maintained |
| [VGGT-Omega](#vggt-omega) | neural-model | 6 GB | ≤16 GB | nvidia, apple | FAIR Noncommercial Research License (gated manual) | active |
| [ZipSplat](#zipsplat) | neural-model | ? | ? | nvidia | CC-BY-NC-4.0 | active |
| [DUSt3R](#dust3r) | neural-model | 4 GB | ≤16 GB | nvidia, apple | CC-BY-NC-SA 4.0 | superseded |
| [Fast3R](#fast3r) | neural-model | 6 GB | ≤16 GB | nvidia | FAIR non-commercial (repo archived) | stale |
| [GLOMAP (global SfM)](#glomap-global-sfm) | classical-method | 2 GB | ≤16 GB | cpu, nvidia | BSD-3-Clause | superseded |
| [HunyuanWorld-Mirror (WorldMirror)](#hunyuanworld-mirror-worldmirror) | neural-model | 8 GB | ≤16 GB | nvidia | Tencent HunyuanWorld-Mirror Community Licence (not valid in the EU, UK and South Korea) | superseded |
| [ORB-SLAM3](#orb-slam3) | classical-method | 1 GB | ≤16 GB | cpu | GPL-3.0 | stale |

## Entries

### 4DAnything

**neural-model** · by ncc2 (4DAnything project) · unknown params · needs about 24 GB of memory (estimate) · runs on nvidia · licence: SAM License (derived from SAM 3D Objects) · released 2026-11 · active

- **What it does:** Feed-forward 4D reconstruction from video: builds a canonical set of 3D Gaussians plus per-frame deformation so a scene can be replayed over time, using a fine-tuned SAM 3D Objects video backbone with sparse-structure, structured-latent and decoder stages.
- **Good at:** Turning in-the-wild video into a time-varying 3D Gaussian representation without per-scene optimisation.
- **Weak at:** Requires gated SAM 3D Objects access and its weights are unpublished in size; the card gives no hardware figures.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/ncc2/4DAnything)

### COLMAP

**classical-method** · by community (Schonberger et al.) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: BSD-3-Clause (some optional dependencies GPL) · released 2016 · active

- **What it does:** Standard structure-from-motion and multi-view stereo pipeline: feature matching, incremental or global mapping (GLOMAP folded in), bundle adjustment and dense fusion.
- **Good at:** Accuracy and robustness with many photos; the reference everyone compares to; baseline for NeRF and Gaussian-splat datasets.
- **Weak at:** Slow and needs many well-overlapping images; failures are hard to debug.
- **What people say:** On a Hacker News VGGT thread a commenter says COLMAP does a great job on accuracy but is slow and needs many images with known calibration, which is why feed-forward models are attractive as initialisers.
- **Links:** [Repo](https://github.com/colmap/colmap)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43470651)
- **Popularity:** 13,354 GitHub stars

### CUT3R

**neural-model** · by academic (Wang et al.) · about 0.8B params · needs about 5 GB of memory (estimate) · runs on nvidia · licence: CC-BY-NC-SA 4.0 · released 2025-01 · maintained

- **What it does:** Continuous 3D perception model with a persistent state that updates as new frames arrive.
- **Good at:** Online reconstruction of video streams.
- **Weak at:** Non-commercial.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/CUT3R/CUT3R)
- **Popularity:** 1,526 GitHub stars

### Depth Anything 3 (any-view mode)

**neural-model** · by ByteDance Seed · 34M (Small) to 1.15B (Giant); nested 1.7B params · needs about 2 GB of memory (estimate) · runs on nvidia, apple, cpu, phone · licence: Apache-2.0 (Small, Base); CC-BY-NC-4.0 (Large, Giant, Nested) · released 2025-11 · active

- **What it does:** Predicts consistent depth, pose and Gaussian splats from any number of views with a plain transformer; includes a streaming mode that handles long videos in under 12 GB.
- **Good at:** Small Apache variants usable commercially; Blender add-on, COLMAP-style exports and a gallery UI.
- **Weak at:** Users ask how to merge separately reconstructed scenes; the Gaussian export had a bug in means calculation reported on the tracker.
- **What people say:** The tracker contains questions on merging reconstructed scenes and a bug report about Gaussian means; the README says DA3-Large reaches VGGT-comparable results.
- **Links:** [Hugging Face](https://huggingface.co/depth-anything/DA3-BASE) · [Repo](https://github.com/ByteDance-Seed/Depth-Anything-3)
- **Family** (as declared on Hugging Face): others here built on it: [depth-anything.cpp](../vision/relative-depth-estimation.md#depth-anythingcpp)
- **Discussion:** [1](https://github.com/ByteDance-Seed/Depth-Anything-3/issues/159)
- **Popularity:** 6,771 GitHub stars · 47 Hugging Face likes · 90,170 recent downloads · licence on record: apache-2.0

### DVLT (Deja View Looping Transformer)

**neural-model** · by NVIDIA / ETH Zurich / University of Toronto · 117M params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: NVIDIA OneWay Noncommercial licence for weights; code mostly Apache-2.0 · released 2026-05 · active

- **What it does:** Weight-tied looped transformer that applies one shared block K times (8-16) over a DINOv2 init to output depth, ray maps and camera parameters from unposed images.
- **Good at:** Tiny at 117M and exposes iteration count as a compute-quality dial from one checkpoint.
- **Weak at:** Non-commercial research-and-development only.
- **What people say:** One user asked for a runtime comparison against VGGT, worried that the multi-step iterative refinement would make latency a bottleneck.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/dvlt) · [Repo](https://github.com/nv-tlabs/dvlt) · [Paper](https://arxiv.org/abs/2605.30215)
- **Family** (as declared on Hugging Face): fine-tuned from [facebook/dinov2-base](https://huggingface.co/facebook/dinov2-base)
- **Discussion:** [1](https://github.com/nv-tlabs/dvlt/issues/8)
- **Popularity:** 583 GitHub stars · 69 Hugging Face likes · 925 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “Déjà View Looping Transformer (DVLT) is a feed-forward three-dimensional (3D) reconstruction model that takes unposed Red, Green, Blue (RGB) images or video and predicts per-pixel depth, ray maps (and thus 3D points), and per-view camera intrinsics/extrinsics in a single pass.” [source](https://huggingface.co/nvidia/dvlt)

### hloc (Hierarchical-Localization) with LightGlue

**library** · by ETH Zurich CVG · n/a (plus learned matchers) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2019 · active

- **What it does:** Toolbox that swaps learned features and matchers (SuperPoint, LightGlue and others) into COLMAP-style SfM and visual localisation.
- **Good at:** Best route to more robust SfM on hard image sets while staying in the COLMAP ecosystem.
- **Weak at:** Several third-party model licences to check.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/cvg/Hierarchical-Localization)
- **Popularity:** 4,280 GitHub stars · licence on record: Apache-2.0

### LingBot-Map

**neural-model** · by Robbyant (Ant Group) · about 1.2B params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 (v1) · released 2026-04 · active

- **What it does:** Streaming feed-forward 3D reconstruction with paged KV-cache attention that stays stable over sequences exceeding ten thousand frames at about 20 FPS at 518x378.
- **Good at:** Long-video streaming with drift correction; Apache-2.0 on v1; very popular (about 19k GitHub stars).
- **Weak at:** Frame rate depends on newer GPUs; v2 weights are non-commercial.
- **What people say:** One user reported loop-closure drift when reconstructing a circular drone flight: the point cloud showed duplicate layers and the end point did not align with the start.
- **Links:** [Hugging Face](https://huggingface.co/robbyant/lingbot-map) · [Repo](https://github.com/robbyant/lingbot-map)
- **Discussion:** [1](https://github.com/Robbyant/lingbot-map/issues/60)
- **Popularity:** 19,486 GitHub stars · 374 Hugging Face likes · 29,541 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/Robbyant/lingbot-map/issues/27) · [2](https://github.com/Robbyant/lingbot-map/issues/78) · [3](https://github.com/Robbyant/lingbot-map/issues/99)

### LingBot-Map 2.0 (base streaming)

**neural-model** · by Robbyant (Ant Group) · 1.16B params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: CC-BY-NC-4.0 · released 2026-11 · active

- **What it does:** Second generation geometric streaming base model released the first days of December 2026.
- **Good at:** Newest streaming reconstruction model with a Space.
- **Weak at:** Non-commercial; brand new.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/robbyant/lingbot-map-v2-base-streaming) · [Repo](https://github.com/Robbyant/lingbot-map-v2)
- **Popularity:** 643 GitHub stars · 14 Hugging Face likes · 15,203 recent downloads · licence on record: cc-by-nc-4.0

### LoGeR

**neural-model** · by academic (Junyi42 reimplementation) · unknown params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: no licence stated · released 2026-03 · active

- **What it does:** Long-context geometric reconstruction with hybrid memory for long videos.
- **Good at:** Targets very long sequences.
- **Weak at:** Reimplementation; licence and memory undocumented.
- **What people say:** One commenter notes that the initial release was described as a reimplementation, with full code and models to follow later.
- **Links:** [Hugging Face](https://huggingface.co/Junyi42/LoGeR) · [Repo](https://github.com/Junyi42/LoGeR) · [Paper](https://arxiv.org/abs/2603.03269)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47320332)
- **Popularity:** 633 GitHub stars · 10 Hugging Face likes
- **How it works, from the project's page** (picked by a model, not rewritten): “LoGeR processes long video streams in chunks with a hybrid memory design to improve large-scale geometric reconstruction quality and consistency.” [source](https://huggingface.co/Junyi42/LoGeR)

### MapAnything

**neural-model** · by Meta Reality Labs / CMU · 1.23B params · needs about 8 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 (map-anything-apache) or CC-BY-NC-4.0 (map-anything) · released 2025-09 · active

- **What it does:** Universal feed-forward metric 3D reconstruction that accepts images plus optional intrinsics, poses, depth or partial reconstructions and supports many tasks with one model.
- **Good at:** Permissively licensed variant; metric scale; flexible inputs; used in room-scanner demos; over a hundred thousand monthly downloads of the Apache variant.
- **Weak at:** Pose input scale must match its metric prior; known to struggle with toy-scale objects and aerial domains; trajectory drift on sharp turns.
- **What people say:** A user supplying ground-truth poses got incoherent clouds and a maintainer explained the model expects pose scale to match its internal metric prior, and that toy objects and aerial scenes are outside its training metric data.
- **Links:** [Hugging Face](https://huggingface.co/facebook/map-anything-apache) · [Repo](https://github.com/facebookresearch/map-anything) · [Paper](https://arxiv.org/abs/2509.13414)
- **Discussion:** [1](https://github.com/facebookresearch/map-anything/issues/93)
- **Popularity:** 3,992 GitHub stars · 45 Hugging Face likes · 114,985 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “MapAnything is a simple, end-to-end trained transformer model that directly regresses the factored metric 3D geometry of a scene given various types of modalities as inputs.” “A single feed-forward model supports over 12 different 3D reconstruction tasks including multi-image sfm, multi-view stereo, monocular metric depth estimation, registration, depth completion and more.” [source](https://huggingface.co/facebook/map-anything-apache)
- **When to use it, from the project's page** (picked by a model, not rewritten): “A single feed-forward model supports over 12 different 3D reconstruction tasks including multi-image sfm, multi-view stereo, monocular metric depth estimation, registration, depth completion and more.” [source](https://huggingface.co/facebook/map-anything-apache)

### MASt3R and MASt3R-SfM / MASt3R-SLAM

**neural-model** · by Naver Labs Europe; Imperial College (SLAM) · 689M params · needs about 5 GB of memory (estimate) · runs on nvidia · licence: CC-BY-NC-SA 4.0 · released 2024-06 · maintained

- **What it does:** DUSt3R extension with dense local features for matching and a metric variant; MASt3R-SLAM adds real-time dense SLAM.
- **Good at:** Reliable matching and metric scale; used as the front end for other pipelines (for example SpatialLM's video examples).
- **Weak at:** Non-commercial share-alike.
- **What people say:** Users report good SfM reconstructions but weak Gaussian splatting PSNR when MASt3R output is used as training input, and ask how to convert its poses and point clouds into COLMAP or NeRF formats. Others ask how to set up scene graphs for sets of over 100 images and how to run at 256x256 to fit memory limits.
- **Links:** [Hugging Face](https://huggingface.co/naver/MASt3R_ViTLarge_BaseDecoder_512_catmlpdpt_metric) · [Repo](https://github.com/naver/mast3r)
- **Discussion:** [1](https://github.com/naver/mast3r/issues/100) · [2](https://github.com/naver/mast3r/issues/32) · [3](https://github.com/naver/mast3r/issues/21) · [4](https://github.com/naver/mast3r/issues/35)
- **Popularity:** 3,185 GitHub stars · 21 Hugging Face likes · 66,952 recent downloads

### Meshroom / AliceVision

**tool-app** · by AliceVision · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: MPL-2.0 · released 2017 · active

- **What it does:** Free node-based photogrammetry application built on the AliceVision framework, producing textured meshes from photos.
- **Good at:** Graphical pipeline with no coding; actively updated.
- **Weak at:** Dense stage wants an NVIDIA GPU with CUDA; slower than feed-forward approaches.
- **What people say:** One commenter calls Meshroom a good free photogrammetry tool, while naming Agisoft Metashape as the most popular option.
- **Links:** [Repo](https://github.com/alicevision/Meshroom)
- **Discussion:** [1](https://news.ycombinator.com/item?id=33090713)
- **Popularity:** 13,131 GitHub stars

### OpenMVG and OpenMVS

**library** · by community · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MPL-2.0 (OpenMVG); AGPL-3.0 (OpenMVS) · released 2012 · active

- **What it does:** OpenMVG provides SfM and multiple-view geometry; OpenMVS creates dense point clouds, meshes and textures from it.
- **Good at:** Modular C++ libraries used inside many products.
- **Weak at:** OpenMVS's AGPL licence affects closed-source use.
- **What people say:** One hobbyist reports running a personal set of photos of a family apartment through OpenMVG and OpenMVS to build a 3D model.
- **Links:** [Repo](https://github.com/cdcseacave/openMVS)
- **Discussion:** [1](https://news.ycombinator.com/item?id=36225141)
- **Popularity:** 4,334 GitHub stars · licence on record: AGPL-3.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “OpenMVS (Multi-View Stereo) is a library for computer-vision scientists and especially targeted to the Multi-View Stereo reconstruction community.” [source](https://github.com/cdcseacave/openMVS)

### OpenSfM

**library** · by Mapillary · needs about 2 GB of memory (estimate) · runs on cpu · licence: BSD-2-Clause · released 2014 · active

- **What it does:** Python/C++ SfM pipeline used for street-level and drone imagery (basis of OpenDroneMap's pipeline).
- **Good at:** Handles GPS-tagged large collections; BSD.
- **Weak at:** Less accurate and polished than COLMAP in difficult scenes.
- **What people say:** One commenter using OpenDroneMap, which builds on OpenSfM, reports that switching to OpenSfM's non-default planar mode gave much better reliability in the reconstruction stage.
- **Links:** [Repo](https://github.com/mapillary/OpenSfM)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44810480)
- **Popularity:** 3,831 GitHub stars · licence on record: BSD-2-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “OpenSfM is a Structure from Motion library written in Python.” “The library serves as a processing pipeline for reconstructing camera poses and 3D scenes from multiple images.” “It consists of basic modules for Structure from Motion (feature detection/matching, minimal solvers) with a focus on building a robust and scalable reconstruction pipeline.” [source](https://github.com/mapillary/OpenSfM)

### Pi3 (pi-cubed)

**neural-model** · by community (yyfz) · 959M params · needs about 6 GB of memory (estimate) · runs on nvidia, apple · licence: BSD-2-Clause (weights), BSD-3-Clause (code) · released 2025-07 · active

- **What it does:** Permutation-equivariant visual geometry model that needs no fixed reference view and outputs points and poses.
- **Good at:** Permissive licence, strong results, close to 400k downloads; ICLR 2026.
- **Weak at:** The Pi3X refresh and Pi4 moved to non-commercial licences.
- **What people say:** One user asked whether the training code would be released.
- **Links:** [Hugging Face](https://huggingface.co/yyfz233/Pi3) · [Repo](https://github.com/yyfz/Pi3)
- **Discussion:** [1](https://github.com/yyfz/Pi3/issues/16)
- **Popularity:** 2,283 GitHub stars · 22 Hugging Face likes · 413,556 recent downloads · licence on record: bsd-2-clause
- **Discussions that name it:** [1](https://github.com/yyfz/Pi3/issues/60) · [2](https://github.com/yyfz/Pi3/issues/90)

### Pi3X

**neural-model** · by community (yyfz) · 1.36B params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: CC-BY-NC-4.0 · released 2025-12 · active

- **What it does:** Larger Pi3 refresh with extra conditioning, popular on the Hub (over a hundred thousand downloads).
- **Good at:** Improved accuracy over Pi3.
- **Weak at:** Non-commercial.
- **What people say:** One user asked whether the training code would be released.
- **Links:** [Hugging Face](https://huggingface.co/yyfz233/Pi3X) · [Repo](https://github.com/yyfz/Pi3)
- **Discussion:** [1](https://github.com/yyfz/Pi3/issues/16)
- **Popularity:** 2,283 GitHub stars · 22 Hugging Face likes · 105,718 recent downloads · licence on record: cc-by-nc-4.0

### Pi4

**neural-model** · by community (yyfz) · 499M params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: CC-BY-NC-4.0 · released 2026-11 · active

- **What it does:** Foundation model for 4D scene geometry and motion with point-tracking output from video.
- **Good at:** Handles moving scenes, not just static geometry.
- **Weak at:** Very new, non-commercial.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/yyfz233/Pi4) · [Repo](https://github.com/yyfz/Pi4)
- **Popularity:** 574 GitHub stars · 12 Hugging Face likes · licence on record: cc-by-nc-4.0

### SOLV3R

**neural-model** · by academic (Kwak et al.) · unknown params · needs about 0.6 GB of memory (estimate) · runs on nvidia · licence: other (see model card) · released 2026-11 · active

- **What it does:** Feed-forward multi-view structure-from-motion model producing camera poses and point clouds with a Gradio demo.
- **Good at:** Recent entry with weights and demo on the Hub.
- **Weak at:** Very little documentation was read.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/jgkwak/solv3r) · [Paper](https://arxiv.org/abs/2611.02857)
- **Popularity:** 25 Hugging Face likes · 5,160 recent downloads · licence on record: other

### StreamVGGT

**neural-model** · by academic (Zheng et al.) · about 1.2B params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: CC-BY-NC-SA 4.0 · released 2025-07 · maintained

- **What it does:** Streaming 4D visual geometry transformer that caches keys and values to process frames causally.
- **Good at:** Causal streaming variant of VGGT; ICLR 2026.
- **Weak at:** Non-commercial.
- **What people say:** A user following the training instructions hit a tensor shape mismatch in the loss on VKITTI and WOD data.
- **Links:** [Repo](https://github.com/wzzheng/StreamVGGT)
- **Discussion:** [1](https://github.com/wzzheng/StreamVGGT/issues/5)
- **Popularity:** 1,002 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “StreamVGGT, a causal transformer architecture for real-time streaming 4D visual geometry perception compatiable with LLM-targeted attention mechanism (e.g., FlashAttention), delivers both fast inference and high-quality 4D reconstruction.” [source](https://github.com/wzzheng/StreamVGGT)

### SURGE

**neural-model** · by academic (Knaebel et al.) · 366M params · needs about 3 GB of memory (estimate) · runs on nvidia · licence: CC-BY-NC-4.0 (weights); MIT code · released 2026-06 · active

- **What it does:** DINOv2-large based feed-forward reconstruction model for depth and 3D from images (NeurIPS 2026).
- **Good at:** Compact (366M) with ready HF weights.
- **Weak at:** Little information beyond the paper; non-commercial weights.
- **What people say:** One user asked how the paper's PGM loss handles occlusion boundaries, since it omits pairs near them.
- **Links:** [Hugging Face](https://huggingface.co/karimknaebel/surge-large) · [Repo](https://github.com/karimknaebel/surge) · [Paper](https://arxiv.org/abs/2605.31577)
- **Family** (as declared on Hugging Face): fine-tuned from [facebook/dinov2-large](https://huggingface.co/facebook/dinov2-large)
- **Discussion:** [1](https://github.com/karimknaebel/surge/issues/5)
- **Popularity:** 102 GitHub stars · 4 Hugging Face likes · 409 recent downloads · licence on record: cc-by-nc-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “SurGe is a feedforward 3D reconstruction method that predicts point maps and estimates global 3D geometry.” “It addresses inaccuracies in local surface geometry through a point gradient matching loss and a Neighborhood Attention Decoder (NAD) that progressively upsamples features and uses Neighborhood Attention for local feature mixing.” [source](https://huggingface.co/karimknaebel/surge-large)

### VGG-T3

**neural-model** · by NVIDIA / University of Toronto / Vector Institute · 1.21B params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: NVIDIA OneWay Noncommercial · released 2026-05 · active

- **What it does:** VGGT variant whose cost grows linearly with the number of images, for large photo sets and long videos.
- **Good at:** Scales to many images where quadratic memory kills VGGT.
- **Weak at:** Non-commercial; research release.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/vgg-ttt) · [Repo](https://github.com/nv-dvl/vgg-ttt) · [Paper](https://arxiv.org/abs/2602.23361)
- **Family** (as declared on Hugging Face): fine-tuned from [VGGT (Visual Geometry Grounded Transformer)](../classic-cv-audio-signal-search-engines-pre-deep-learning/photogrammetry-photos-to-3d.md#vggt-visual-geometry-grounded-transformer)
- **Popularity:** 214 GitHub stars · 32 Hugging Face likes · 348 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “VGG-T³ reconstructs 3D geometry and camera parameters from image collections and videos.” [source](https://huggingface.co/nvidia/vgg-ttt)

### VGGT-1B

**neural-model** · by Meta AI / Oxford VGG · 1.26B params · needs about 8 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: VGGT License v1 (non-commercial); a gated commercial checkpoint exists · released 2025-03 · active

- **What it does:** Feed-forward transformer that predicts camera parameters, depth, point maps and 3D tracks for one to hundreds of images in a single forward pass.
- **Good at:** Fast, accurate for typical scenes, huge ecosystem (HF downloads near 900k, GGUF and MLX conversions); a memory bug fix in May 2026 lets it process two to three times more frames in the same VRAM.
- **Weak at:** Non-commercial; memory grows with frames; OOM on 16 GB cards in the stock COLMAP demo due to square resizing; mediocre on some outputs per HN testers.
- **What people say:** On Hacker News a tester said the HF demo missed about half the features of the input; others praised that it replaces slow COLMAP initialisation. On GitHub users hit 16 GB OOM in demo_colmap and found the cause was resizing to 518x518 instead of preserving aspect ratio.
- **Links:** [Hugging Face](https://huggingface.co/facebook/VGGT-1B) · [Repo](https://github.com/facebookresearch/vggt) · [Paper](https://arxiv.org/abs/2503.11651)
- **Family** (as declared on Hugging Face): others here built on it: [VGG-T3](../vision/multi-view-3d-reconstruction.md#vgg-t3)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43470651) · [2](https://github.com/facebookresearch/vggt/issues/470)
- **Popularity:** 14,713 GitHub stars · 154 Hugging Face likes · 901,351 recent downloads · licence on record: cc-by-nc-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Visual Geometry Grounded Transformer (VGGT, CVPR 2025) is a feed-forward neural network that directly infers all key 3D attributes of a scene, including extrinsic and intrinsic camera parameters, point maps, depth maps, and 3D point tracks, from one, a few, or hundreds of its views, within seconds.” [source](https://huggingface.co/facebook/VGGT-1B)

### VGGT-1B-Commercial

**neural-model** · by Meta AI · 1.26B params · needs about 8 GB of memory (estimate) · runs on nvidia, apple · licence: VGGT acceptable-use licence (gated, manual approval) · released 2025-07 · maintained

- **What it does:** Same architecture as VGGT-1B with weights licensed for commercial use under an acceptable-use policy.
- **Good at:** The legitimate route to commercial VGGT use.
- **Weak at:** Gated with manual approval.
- **What people say:** One user found its monocular depth almost state of the art even though it is not trained for that task. Users ask how to get absolute scale from ground-truth poses, why Gaussian splatting results lag when they use its COLMAP-exported poses, and how to run it on videos of 1.5k+ frames.
- **Links:** [Hugging Face](https://huggingface.co/facebook/VGGT-1B-Commercial) · [Repo](https://github.com/facebookresearch/vggt)
- **Discussion:** [1](https://github.com/facebookresearch/vggt/issues/45) · [2](https://github.com/facebookresearch/vggt/issues/67) · [3](https://github.com/facebookresearch/vggt/issues/79) · [4](https://github.com/facebookresearch/vggt/issues/37)
- **Popularity:** 14,713 GitHub stars · 179 Hugging Face likes · 3,941 recent downloads · licence on record: other

### VGGT-Omega

**neural-model** · by Meta AI · 1.14B params · needs about 6 GB of memory (estimate) · runs on nvidia, apple · licence: FAIR Noncommercial Research License (gated manual) · released 2026-05 · active

- **What it does:** Successor to VGGT announced in May 2026; community GGUF and MLX bf16 conversions already exist.
- **Good at:** Official next step of VGGT with a project page; Apple-silicon MLX builds.
- **Weak at:** Gated non-commercial; limited public detail read.
- **Research note (no link, unverified):** GGUF and MLX conversions show community effort to run it on consumer hardware.
- **Links:** [Hugging Face](https://huggingface.co/facebook/VGGT-Omega) · [Repo](https://github.com/facebookresearch/vggt) · [Home](https://vggt-omega.github.io/)
- **Popularity:** 14,713 GitHub stars · 967 Hugging Face likes · licence on record: other

### ZipSplat

**neural-model** · by academic (Veichta et al.) · unknown params · memory need unknown · runs on nvidia · licence: CC-BY-NC-4.0 · released 2026-10 · active

- **What it does:** Feed-forward Gaussian-splat reconstruction and novel view synthesis from image sets.
- **Good at:** Direct splats without per-scene optimisation; strong HF download volume (over 40k).
- **Weak at:** Non-commercial.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/veichta/zipsplat) · [Paper](https://arxiv.org/abs/2606.05102)
- **Popularity:** 8 Hugging Face likes · 41,385 recent downloads · licence on record: cc-by-nc-4.0

### DUSt3R

**neural-model** · by Naver Labs Europe · 571M params · needs about 4 GB of memory (estimate) · runs on nvidia, apple · licence: CC-BY-NC-SA 4.0 · released 2023-12 · superseded

- **What it does:** Pairwise pointmap regression plus global alignment that started the feed-forward reconstruction wave.
- **Good at:** Still the base for many SLAM and mapping systems.
- **Weak at:** Pairwise only; slower and less accurate than VGGT-style models; non-commercial.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/naver/DUSt3R_ViTLarge_BaseDecoder_512_dpt) · [Repo](https://github.com/naver/dust3r)
- **Popularity:** 7,398 GitHub stars · 18 Hugging Face likes · 12,447 recent downloads

### Fast3R

**neural-model** · by Meta FAIR · about 0.6B params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: FAIR non-commercial (repo archived) · released 2025-01 · stale

- **What it does:** Reconstructs a thousand or more images in one forward pass.
- **Good at:** Large image counts.
- **Weak at:** Repository archived in May 2025.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/facebookresearch/fast3r)
- **Popularity:** 1,590 GitHub stars

### GLOMAP (global SfM)

**classical-method** · by ETH Zurich / COLMAP team · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-3-Clause · released 2024-07 · superseded

- **What it does:** Global structure-from-motion that runs much faster than incremental COLMAP; now exposed as the 'global' mapper inside COLMAP.
- **Good at:** Speed on large unordered image sets.
- **Weak at:** Standalone repo is deprecated.
- **Research note (no link, unverified):** The repo's own notice says it has fully migrated to COLMAP.
- **Links:** [Repo](https://github.com/colmap/glomap) · [Paper](https://arxiv.org/abs/2407.20219)
- **Popularity:** 2,343 GitHub stars · licence on record: BSD-3-Clause

### HunyuanWorld-Mirror (WorldMirror)

**neural-model** · by Tencent Hunyuan · 1.26B params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Tencent HunyuanWorld-Mirror Community Licence (not valid in the EU, UK and South Korea) · released 2025-10 · superseded

- **What it does:** Universal feed-forward reconstruction that accepts optional priors (poses, intrinsics, depth) and outputs depth, normals, cameras and 3D Gaussians.
- **Good at:** Many output types in one model; ICML 2026; popular on the Hub.
- **Weak at:** Geographic exclusions in the licence.
- **What people say:** Users report poor Gaussian splat output from the latest code, while the video output from the same run looks normal. One got it running on Windows with a small server-name and onnxruntime change, and a commenter says it is slower than alternatives but better suited to level-design meshes than a quick pinhole export. One user says loading their own intrinsics and extrinsics made results worse than no priors.
- **Links:** [Hugging Face](https://huggingface.co/tencent/HunyuanWorld-Mirror) · [Repo](https://github.com/Tencent-Hunyuan/HunyuanWorld-Mirror) · [Paper](https://arxiv.org/abs/2510.10726)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46403413) · [2](https://github.com/Tencent-Hunyuan/HunyuanWorld-Mirror/issues/40) · [3](https://github.com/Tencent-Hunyuan/HunyuanWorld-Mirror/issues/15) · [4](https://github.com/Tencent-Hunyuan/HunyuanWorld-Mirror/issues/39)
- **Popularity:** 1,240 GitHub stars · 275 Hugging Face likes · 3,618 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “It integrates diverse geometric priors (camera poses, calibrated intrinsics, depth maps) and simultaneously generates various 3D representations (point clouds, multi-view depths, camera parameters, surface normals, 3D Gaussians) in a single forward pass.” [source](https://huggingface.co/tencent/HunyuanWorld-Mirror)

### ORB-SLAM3

**classical-method** · by University of Zaragoza · needs about 1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2020 · stale

- **What it does:** Feature-based real-time visual, visual-inertial and multi-map SLAM.
- **Good at:** Runs on CPU in real time and gives sparse maps and poses.
- **Weak at:** Sparse output only; last push mid 2024; GPL.
- **What people say:** One commenter reports converting ORB-SLAM3 into a standalone program that does not need ROS, with a built-in interface for saving maps and calibrating the camera.
- **Links:** [Repo](https://github.com/UZ-SLAMLab/ORB_SLAM3)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47693455)
- **Popularity:** 9,284 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “ORB-SLAM3 is the first real-time SLAM library able to perform Visual, Visual-Inertial and Multi-Map SLAM with monocular, stereo and RGB-D cameras, using pin-hole and fisheye lens models.” [source](https://github.com/UZ-SLAMLab/ORB_SLAM3)

## Where to watch

- facebookresearch/vggt and map-anything
- yyfz (Pi3, Pi4)
- robbyant (LingBot-Map)
- nv-dvl and nv-tlabs
- ByteDance-Seed/Depth-Anything-3
- colmap/colmap
- r/computervision
- r/GaussianSplatting
- Hacker News 3D reconstruction threads
