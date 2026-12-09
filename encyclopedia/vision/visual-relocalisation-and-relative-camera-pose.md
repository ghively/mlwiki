# Visual relocalisation and relative camera pose

*Family: [Vision](README.md) · 10 entries · maturity: moving-fast · researched 2026-12-02*

Works out where a camera is, or the rotation and translation between two photos, by matching features or regressing pose directly.

**Uses:** AR anchoring from a single reference photo; Robot and phone relocalisation in a known map; Initialising SfM or SLAM; Image-pair geometry for 3D reconstruction pipelines

## State of play

Two families coexist: the classical pipeline (retrieval, local features and matchers, then RANSAC and PnP), packaged by hloc with SuperPoint, LightGlue, LoFTR and global descriptors; and feed-forward 3D models (DUSt3R, MASt3R, VGGT, Depth Anything 3, Reloc3r) that regress pose and metric geometry directly from image pairs or sets. Map-free relocalisation (one reference photo is the map) is the headline application. Many strong checkpoints are non-commercial (MASt3R, MicKey), with VGGT offering a separate commercial checkpoint. Failure on low-overlap pairs and scale ambiguity remain open problems.

## What's still missing

No permissively licensed, small, metric relative-pose model with MASt3R-level wide-baseline robustness; most strongest checkpoints are non-commercial.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Depth Anything 3](#depth-anything-3) | neural-model | 4 GB | ≤16 GB | nvidia | Apache-2.0 for Small, Base, Metric, Mono; CC BY-NC 4.0 for Large, Giant, Nested | active |
| [DUSt3R](#dust3r) | neural-model | 6 GB | ≤16 GB | nvidia, cpu | non-commercial research licence (GitHub shows NOASSERTION; read LICENSE) | maintained |
| [hloc (Hierarchical-Localization)](#hloc-hierarchical-localization) | library | 4 GB | ≤16 GB | nvidia, cpu | Apache-2.0 (individual wrapped models carry their own licences) | active |
| [LightGlue](#lightglue) | neural-model | 1 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 code (check licences of the SuperPoint/DISK features it is paired with) | maintained |
| [MASt3R](#mast3r) | neural-model | 6 GB | ≤16 GB | nvidia, cpu | CC BY-NC-SA 4.0 (non-commercial); training dataset licences also apply | maintained |
| [OpenCV essential matrix + RANSAC (classical relative pose)](#opencv-essential-matrix--ransac-classical-relative-pose) | classical-method | 1 GB | ≤16 GB | cpu, phone, browser | Apache-2.0 | active |
| [Reloc3r](#reloc3r) | neural-model | ? | ? | nvidia | not verified | active |
| [RoMa (Robust Dense Feature Matching)](#roma-robust-dense-feature-matching) | neural-model | 4 GB | ≤16 GB | nvidia | MIT | maintained |
| [VGGT (Visual Geometry Grounded Transformer)](#vggt-visual-geometry-grounded-transformer) | neural-model | 8 GB | ≤16 GB | nvidia | code relicensed for commercial use (no military); only the VGGT-1B-Commercial checkpoint is commercial, the original is non-commercial and gated | active |
| [MicKey](#mickey) | neural-model | 2 GB | ≤16 GB | nvidia | non-commercial, patent pending (README) | stale |

## Entries

### Depth Anything 3

**neural-model** · by ByteDance Seed · 0.08B Small, 0.12B Base, 0.35B Large, 1.15B Giant, 1.40B Nested params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 for Small, Base, Metric, Mono; CC BY-NC 4.0 for Large, Giant, Nested · released 2025 · active

- **What it does:** Predicts depth and camera extrinsics and intrinsics from any set of images, with optional ray-based pose refinement and 3D Gaussian output on the bigger models.
- **Good at:** Small Apache-2.0 models with pose output; metric variant (needs focal length).
- **Weak at:** Best models are non-commercial; ray-based pose is more accurate but slower and off by default.
- **What people say:** One question asks how the DA3-Streaming mode performs compared with standard Depth Anything 3. A GitHub report describes many artifacts in depth maps and almost empty point clouds from multi-view reconstruction.
- **Links:** [Repo](https://github.com/ByteDance-Seed/Depth-Anything-3)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47931280) · [2](https://github.com/ByteDance-Seed/Depth-Anything-3/issues/22)
- **Popularity:** 6,771 GitHub stars · licence on record: Apache-2.0

### DUSt3R

**neural-model** · by NAVER Labs Europe · ViT-Large encoder, ViT-Base decoder (about 0.6B) params · needs about 6 GB of memory (estimate) · runs on nvidia, cpu · licence: non-commercial research licence (GitHub shows NOASSERTION; read LICENSE) · released 2024-02 · maintained

- **What it does:** Pairwise pointmap regression without known intrinsics or poses; the ancestor of MASt3R, VGGT and MASt3R-SLAM.
- **Good at:** Pose-free geometry from uncalibrated photos; simple and influential.
- **Weak at:** Superseded by MASt3R for matching and VGGT for speed on many views; non-commercial.
- **What people say:** Practitioners say it works from as few as two images and infers approximate intrinsics and poses, where COLMAP needs intrinsics and takes much longer. One reports dense point clouds from arbitrary photos that suit point-cloud tooling better than splats, and a GitHub issue asks whether it can supply per-frame poses for video SLAM.
- **Links:** [Hugging Face](https://huggingface.co/naver/DUSt3R_ViTLarge_BaseDecoder_512_dpt) · [Repo](https://github.com/naver/dust3r)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41600911) · [2](https://news.ycombinator.com/item?id=41601626) · [3](https://github.com/naver/dust3r/issues/8)
- **Popularity:** 7,398 GitHub stars · 18 Hugging Face likes · 12,447 recent downloads
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43472212) · [2](https://news.ycombinator.com/item?id=42798260)

### hloc (Hierarchical-Localization)

**library** · by ETH CVG (Paul-Edouard Sarlin et al.) · n/a (wraps many models) params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 (individual wrapped models carry their own licences) · released 2020 · active

- **What it does:** Modular toolbox for 6-DoF localisation and SfM: global retrieval (NetVLAD, AP-GeM, OpenIBL, MegaLoc), local features (SuperPoint, DISK, SIFT, R2D2), matchers (SuperGlue, LightGlue, LoFTR), reconstruction via pycolmap.
- **Good at:** The standard glue for reproducible visual localisation pipelines; swap components with one config change; no separate COLMAP install since v1.3.
- **Weak at:** Plumbing is Python/HDF5 heavy; custom feature extractors and datasets trip people up.
- **What people say:** Issue titles show lots of 'how do I prepare my own dataset', Aachen/RobotCar pipeline errors and custom-extractor shape errors; users also ask for newer matchers.
- **Links:** [Repo](https://github.com/cvg/Hierarchical-Localization)
- **Discussion:** [1](https://github.com/cvg/Hierarchical-Localization/issues/7) · [2](https://github.com/cvg/Hierarchical-Localization/issues/80) · [3](https://github.com/cvg/Hierarchical-Localization/issues/17)
- **Popularity:** 4,280 GitHub stars · licence on record: Apache-2.0

### LightGlue

**neural-model** · by ETH CVG · about 12M (matcher) params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 code (check licences of the SuperPoint/DISK features it is paired with) · released 2023 · maintained

- **What it does:** Adaptive-depth transformer matcher for sparse keypoints (SuperPoint, DISK, ALIKED, SIFT); the default matcher in hloc.
- **Good at:** Fast and accurate sparse matching, ONNX-exportable, available in transformers and on the Hub.
- **Weak at:** Needs a separate feature detector; sparse so less robust than dense matchers in extreme cases.
- **What people say:** A GitHub report praises its inference speed but says the GPU is only fully used with batched input, and asks whether batching is supported.
- **Links:** [Hugging Face](https://huggingface.co/ETH-CVG/lightglue_superpoint) · [Repo](https://github.com/cvg/LightGlue)
- **Discussion:** [1](https://github.com/cvg/LightGlue/issues/11)
- **Popularity:** 4,914 GitHub stars · 77 Hugging Face likes · 23,892 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “We introduce LightGlue, a deep neural network that learns to match local features across images.” “LightGlue is a neural network that matches two sets of local features by jointly finding correspondences and rejecting non-matchable points.” [source](https://huggingface.co/ETH-CVG/lightglue_superpoint)
- **When to use it, from the project's page** (picked by a model, not rewritten): “This model is useful for tasks such as image matching, homography estimation, etc.” “LightGlue is designed for feature matching and pose estimation tasks in computer vision.” [source](https://huggingface.co/ETH-CVG/lightglue_superpoint)

### MASt3R

**neural-model** · by NAVER Labs Europe · ViT-Large encoder with ViT-Base decoder (about 0.69B counted on HF) params · needs about 6 GB of memory (estimate) · runs on nvidia, cpu · licence: CC BY-NC-SA 4.0 (non-commercial); training dataset licences also apply · released 2024-06 · maintained

- **What it does:** Predicts dense 3D points and per-pixel descriptors for an image pair so you get matches, metric-scaled geometry and relative pose; sparse global alignment scales to multi-image SfM.
- **Good at:** Wide-baseline and low-texture pairs where local features fail; metric scale from a pair.
- **Weak at:** Non-commercial; VRAM not documented; repo's mapping scripts are labelled toys that may fail on edge cases; MASt3R-SfM fails when not everything registers.
- **What people say:** Issue titles show demand for known-pose reconstruction, feeding results into Gaussian splatting, handling more than 100 images, and absolute pose estimation.
- **Links:** [Hugging Face](https://huggingface.co/naver/MASt3R_ViTLarge_BaseDecoder_512_catmlpdpt_metric) · [Repo](https://github.com/naver/mast3r)
- **Discussion:** [1](https://github.com/naver/mast3r/issues/100) · [2](https://github.com/naver/mast3r/issues/21) · [3](https://github.com/naver/mast3r/issues/131)
- **Popularity:** 3,185 GitHub stars · 21 Hugging Face likes · 66,952 recent downloads
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42798260) · [2](https://news.ycombinator.com/item?id=42216135) · [3](https://news.ycombinator.com/item?id=41369005) · [4](https://news.ycombinator.com/item?id=40989226)

### OpenCV essential matrix + RANSAC (classical relative pose)

**classical-method** · by OpenCV · needs about 1 GB of memory (estimate) · runs on cpu, phone, browser · licence: Apache-2.0 · released 2012 · active

- **What it does:** ORB/SIFT keypoints, matching, findEssentialMat and recoverPose give relative rotation and up-to-scale translation between two calibrated images.
- **Good at:** Runs anywhere with no weights; easy to debug.
- **Weak at:** Scale-free; fails on low texture, repeated patterns and wide baselines.
- **Research note (no link, unverified):** The baseline everything is compared against; still used as the fallback in robotics.
- **Links:** [Repo](https://github.com/opencv/opencv)
- **Popularity:** 91,819 GitHub stars · licence on record: Apache-2.0

### Reloc3r

**neural-model** · by Dong et al. · not verified params · memory need unknown · runs on nvidia · licence: not verified · released 2024-12 · active

- **What it does:** Large-scale-trained feed-forward relative camera pose regression for relocalisation (paper arXiv 2412.08376).
- **Good at:** Fast direct pose regression without matching or RANSAC.
- **Weak at:** Details beyond the paper listing were not verified.
- **Research note (no link, unverified):** Appears in Hugging Face Papers results alongside MASt3R-era relocalisation work.
- **Links:** [Repo](https://github.com/ffrivera0/reloc3r)
- **Popularity:** 342 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Reloc3r is a simple yet effective camera pose estimation framework that combines a pre-trained two-view relative camera pose regression network with a multi-view motion averaging module.” [source](https://github.com/ffrivera0/reloc3r)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Using Reloc3r, you can estimate camera poses for images and videos you captured.” [source](https://github.com/ffrivera0/reloc3r)

### RoMa (Robust Dense Feature Matching)

**neural-model** · by Johan Edstedt et al. (Linkoping) · not stated params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2024 · maintained

- **What it does:** Dense matcher with DINOv2 coarse features and warps plus confidence, good for wide-baseline pairs when essential-matrix estimation is needed.
- **Good at:** Very robust to large viewpoint and lighting change; MIT licence.
- **Weak at:** Slower and heavier than sparse matching.
- **What people say:** A GitHub issue asks which MegaDepth scenes and which reconstruction folder (dense0 or dense1) to use for training and testing to reproduce the paper's results.
- **Links:** [Repo](https://github.com/Parskatt/RoMa)
- **Discussion:** [1](https://github.com/Parskatt/RoMa/issues/54)
- **Popularity:** 1,349 GitHub stars · licence on record: MIT

### VGGT (Visual Geometry Grounded Transformer)

**neural-model** · by Meta AI and Oxford VGG · 1B params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: code relicensed for commercial use (no military); only the VGGT-1B-Commercial checkpoint is commercial, the original is non-commercial and gated · released 2025-03 · active

- **What it does:** Feed-forward transformer that returns camera parameters, depth maps, point maps and tracks for one to hundreds of views in seconds.
- **Good at:** Multi-view pose and geometry in one pass; a May 2026 memory fix allows about 2-3x more frames on the same GPU.
- **Weak at:** Single-view use not quantitatively tested; reflections, sky and water need masking; COLMAP demo is less robust in complex scenes.
- **What people say:** Practitioners call it impressive and a ground-breaking but brute-force approach that will likely be made more efficient. The Hugging Face demo is recommended for running it on your own data, with GLB output, and one reports good monocular depth results despite not being trained for that task.
- **Links:** [Hugging Face](https://huggingface.co/facebook/VGGT-1B-Commercial) · [Repo](https://github.com/facebookresearch/vggt)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46181949) · [2](https://news.ycombinator.com/item?id=43482966) · [3](https://news.ycombinator.com/item?id=43473069) · [4](https://github.com/facebookresearch/vggt/issues/45)
- **Popularity:** 14,713 GitHub stars · 179 Hugging Face likes · 3,941 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44452268)

### MicKey

**neural-model** · by Niantic Labs · small (not stated) params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: non-commercial, patent pending (README) · released 2024-03 · stale

- **What it does:** Regresses keypoint positions in camera space and matches descriptors to recover the metric relative pose between two images from known intrinsics; targets map-free AR where one photo is the map.
- **Good at:** Metric relative pose from a single reference image without a map or depth sensor.
- **Weak at:** Needs intrinsics per image; pinned to old PyTorch 2.0.1/CUDA 11.6/Python 3.8; non-commercial; no updates since late 2024.
- **Research note (no link, unverified):** Mostly encountered as the Map-free benchmark reference and as inspiration for later models such as Reloc3r and MASt3R-based relocalisation.
- **Links:** [Repo](https://github.com/nianticlabs/mickey)
- **Popularity:** 592 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “MicKey presents a differentiable approach to establish metric correspondences via descriptor matching.” [source](https://github.com/nianticlabs/mickey)

## Where to watch

- nianticlabs (Map-free benchmark)
- cvg (hloc, LightGlue, glue-factory)
- naver/mast3r and dust3r issues
- r/computervision and r/photogrammetry
- ECCV/CVPR relocalisation workshops
