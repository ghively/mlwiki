# Feature matching

*Family: [Vision](README.md) · 20 entries · maturity: moving-fast · researched 2026-12-02*

Finds the same physical points across two or more photos so you can stitch, localise or reconstruct.

**Uses:** Panorama stitching; Photogrammetry and structure-from-motion; Visual localisation and SLAM front ends; Image registration across thermal/visible or medical modalities

## State of play

The practical default is LightGlue with a learned detector (SuperPoint, ALIKED or DISK), now also built into Hugging Face Transformers and kornia. XFeat is the pick when CPU or embedded speed matters, and detector-free matchers (LoFTR, Efficient LoFTR, RoMa) are used when texture is poor. 2026 brought a wave of LightGlue-style successors (LoMa, FlexGlue, RaCo and others listed in the vismatch table) that are not yet widely field-tested. Licences are the tripwire: SuperPoint and SuperGlue carry Magic Leap's restrictive terms (OpenCV declined to ship SuperPoint over legal concerns), and DUSt3R/MASt3R are CC BY-NC-SA. Classical SIFT/ORB plus RANSAC remains the reliable, dependency-free baseline. For unusual image pairs, two more options exist: OmniGlue (generalisation via DINOv2, repo archived October 2025) and MINIMA (cross-modal, infrared and sketch to photo); both are reachable through the vismatch wrapper.

## What's still missing

No small, fully permissive matcher that is robust to cross-season and cross-modal changes on CPU; the strongest 2026 matchers are GPU-first and several tie to the DINOv3 or non-commercial licences.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ALIKED](#aliked) | neural-model | 0.3 GB | ≤16 GB | nvidia, cpu | BSD-3-Clause | maintained |
| [DeDoDe v2](#dedode-v2) | neural-model | 1 GB | ≤16 GB | nvidia | MIT (descriptor-G Apache-2.0) | maintained |
| [DISK](#disk) | neural-model | 0.5 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [DUSt3R / MASt3R](#dust3r--mast3r) | neural-model | 4 GB | ≤16 GB | nvidia | CC BY-NC-SA 4.0 (non-commercial) | maintained |
| [Efficient LoFTR](#efficient-loftr) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [GIM](#gim) | neural-model | 1 GB | ≤16 GB | nvidia | see repo LICENSE | maintained |
| [kornia (feature module)](#kornia-feature-module) | library | 0.5 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 | active |
| [LightGlue](#lightglue) | neural-model | 0.5 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 (code and LightGlue weights; SuperPoint weights keep their own licence) | maintained |
| [LoMa](#loma) | neural-model | 1 GB | ≤16 GB | nvidia | MIT code, Apache-2.0 matcher heritage | active |
| [MatchAnything (ELoFTR)](#matchanything-eloftr) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [MINIMA](#minima) | neural-model | 1.5 GB | ≤16 GB | nvidia | Apache-2.0; the minima_lightglue variant uses SuperPoint which is academic/non-commercial only | maintained |
| [RaCo](#raco) | neural-model | 0.3 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [RoMa / RoMa v2 / Tiny-RoMa](#roma--roma-v2--tiny-roma) | neural-model | ? | ? | nvidia | MIT code, but DINOv3 backbone has its own custom licence | active |
| [SIFT / ORB / AKAZE with RANSAC (OpenCV)](#sift--orb--akaze-with-ransac-opencv) | classical-method | 0.1 GB | ≤16 GB | cpu, phone, browser, apple, nvidia, amd | Apache-2.0 (OpenCV 4.5+); SIFT patent expired | maintained |
| [SuperPoint](#superpoint) | neural-model | 0.2 GB | ≤16 GB | nvidia, cpu, apple | restrictive Magic Leap licence (HF tag: other); not freely commercial | maintained |
| [vismatch (image-matching-models)](#vismatch-image-matching-models) | library | 1 GB | ≤16 GB | nvidia, cpu, apple | BSD-3-Clause wrapper; each matcher keeps its own licence | active |
| [XFeat (accelerated features)](#xfeat-accelerated-features) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, phone, apple | Apache-2.0 | active |
| [LoFTR](#loftr) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | superseded |
| [OmniGlue](#omniglue) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | Apache-2.0 code; pipeline downloads SuperPoint weights which carry a restrictive licence | stale |
| [SuperGlue](#superglue) | neural-model | 0.3 GB | ≤16 GB | nvidia, cpu | restrictive Magic Leap licence (HF tag: other) | superseded |

## Entries

### ALIKED

**neural-model** · by Shiaoming Zhao et al. · small (t16/n16/n32 variants) params · needs about 0.3 GB of memory (estimate) · runs on nvidia, cpu · licence: BSD-3-Clause · released 2023 · maintained

- **What it does:** Lightweight keypoint detector with a deformable-descriptor head; variants including a rotation-augmented n16rot; paired with LightGlue.
- **Good at:** Small, accurate, permissive licence; a SuperPoint replacement.
- **Weak at:** Large in-plane rotation; the reference build needs a custom CUDA op.
- **What people say:** A VIO paper had to write a custom CUDA kernel to deploy it, so it is more work than XFeat or SuperPoint to integrate.
- **Links:** [Hugging Face](https://huggingface.co/bukuroo/ALIKED-LightGlue-ONNX) · [Repo](https://github.com/Shiaoming/ALIKED)
- **Discussion:** [1](https://arxiv.org/abs/2607.01757)
- **Popularity:** 408 GitHub stars · 4 Hugging Face likes · licence on record: apache-2.0

### DeDoDe v2

**neural-model** · by Parskatt (Edstedt et al.) · not stated params · needs about 1 GB of memory (estimate) · runs on nvidia · licence: MIT (descriptor-G Apache-2.0) · released 2023-08 · maintained

- **What it does:** Detects 3D-consistent keypoints and describes them with separate models (descriptor B or DINOv2-based G); in kornia.
- **Good at:** Strong with LightGlue; good in 3D reconstruction.
- **Weak at:** Larger than XFeat-class models; CPU support is weak.
- **What people say:** A user could not reproduce the reported MegaDepth-1500 evaluation numbers and asked for the experimental parameters.
- **Links:** [Repo](https://github.com/Parskatt/DeDoDe) · [Paper](https://arxiv.org/abs/2308.08479)
- **Discussion:** [1](https://github.com/Parskatt/DeDoDe/issues/12)
- **Popularity:** 502 GitHub stars · licence on record: MIT

### DISK

**neural-model** · by EPFL CVLab · small params · needs about 0.5 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2020 · maintained

- **What it does:** Local features trained with policy gradient; outputs go straight into a COLMAP database; has a LightGlue weight set.
- **Good at:** Dense, repeatable keypoints with a permissive licence.
- **Weak at:** Input sizes must be multiples of 16; older design.
- **What people say:** A user asks whether models trained from scratch reach the same final performance across runs.
- **Links:** [Hugging Face](https://huggingface.co/ETH-CVG/lightglue_disk) · [Repo](https://github.com/cvlab-epfl/disk)
- **Discussion:** [1](https://github.com/cvlab-epfl/disk/issues/18)
- **Popularity:** 386 GitHub stars · 18 Hugging Face likes · 1,338 recent downloads · licence on record: apache-2.0

### DUSt3R / MASt3R

**neural-model** · by NAVER Labs · ViT-L encoder + ViT-B decoder params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: CC BY-NC-SA 4.0 (non-commercial) · released 2023-12 · maintained

- **What it does:** Predict 3D pointmaps from image pairs without calibration; MASt3R adds descriptors for pixel matching and sparse global alignment for scenes.
- **Good at:** Matching and pose when there is little overlap or no camera calibration.
- **Weak at:** Non-commercial licence; heavy; restrictive training-set licences.
- **What people say:** Used as the camera and point-cloud front end for Gaussian splatting, as in Wild Gaussian Splatting. Users find it hard to know how to use them and ask for simple tools, and one reports weak splat PSNR when feeding MASt3R SfM output into Gaussian splatting.
- **Links:** [Hugging Face](https://huggingface.co/naver/DUSt3R_ViTLarge_BaseDecoder_512_dpt) · [Repo](https://github.com/naver/mast3r) · [Paper](https://arxiv.org/abs/2406.09756)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42216135) · [2](https://news.ycombinator.com/item?id=40989226) · [3](https://github.com/naver/mast3r/issues/100) · [4](https://github.com/naver/mast3r/issues/32)
- **Popularity:** 3,185 GitHub stars · 18 Hugging Face likes · 12,447 recent downloads

### Efficient LoFTR

**neural-model** · by Zhejiang University · 16.1M params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2024-03 · maintained

- **What it does:** Faster semi-dense matcher; available in Hugging Face Transformers.
- **Good at:** LoFTR-style quality at lower cost; ready in Transformers.
- **Weak at:** Still heavier than sparse LightGlue pipelines.
- **Research note (no link, unverified):** Used as the base for MatchAnything; a hosted demo Space exists.
- **Links:** [Hugging Face](https://huggingface.co/zju-community/efficientloftr) · [Paper](https://arxiv.org/abs/2403.04765)
- **Popularity:** 23 Hugging Face likes · 8,970 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Efficient LoFTR is a neural network designed for semi-dense local feature matching across images, building upon and significantly improving the detector-free matcher LoFTR.” [source](https://huggingface.co/zju-community/efficientloftr)

### GIM

**neural-model** · by xuelunshen (academic) · wraps LightGlue, DKM, LoFTR, RoMa params · needs about 1 GB of memory (estimate) · runs on nvidia · licence: see repo LICENSE · released 2024 · maintained

- **What it does:** Training recipe (ICLR 2024) that learns generalisable matchers from internet videos; released as retrained checkpoints of existing matchers.
- **Good at:** Better out-of-domain robustness than the same architectures trained only on MegaDepth.
- **Weak at:** A recipe and weights, not a new architecture; licence needs checking per checkpoint.
- **What people say:** A user found the online demo very accurate but got a much worse, incorrect result running the released weights offline on their own machine.
- **Links:** [Repo](https://github.com/xuelunshen/gim)
- **Discussion:** [1](https://github.com/xuelunshen/gim/issues/12)
- **Popularity:** 914 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/xuelunshen/gim/issues/71) · [2](https://github.com/xuelunshen/gim/issues/61)

### kornia (feature module)

**library** · by kornia community · needs about 0.5 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 · released 2019 · active

- **What it does:** Differentiable CV library with SIFT, HardNet, DISK, DeDoDe, LoFTR, LightGlue and RANSAC in PyTorch.
- **Good at:** Permissive, pure-PyTorch route to learned matching.
- **Weak at:** Large API surface; model licences vary.
- **Research note (no link, unverified):** Commonly the first thing people try for LoFTR or LightGlue without separate repos.
- **Links:** [Repo](https://github.com/kornia/kornia)
- **Popularity:** 12,499 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Kornia is a differentiable computer vision library that provides a rich set of differentiable image processing and geometric vision algorithms.” “Kornia provides a comprehensive suite of image processing operators, all differentiable and ready to integrate into deep learning pipelines.” [source](https://github.com/kornia/kornia)

### LightGlue

**neural-model** · by ETH Zurich CVG · 13.7M (with SuperPoint, HF) params · needs about 0.5 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 (code and LightGlue weights; SuperPoint weights keep their own licence) · released 2023 · maintained

- **What it does:** Attention-based sparse matcher with adaptive depth and width that stops early on easy pairs; weights for SuperPoint, DISK, ALIKED and SIFT features.
- **Good at:** Best default sparse matcher; fast; in Transformers and kornia; community ONNX/TensorRT exports.
- **Weak at:** A new feature type generally needs its own trained matcher; pruning only helps above a keypoint count.
- **What people say:** A 2026 paper notes that LightGlue models for some detectors underperform and each new feature may need retraining. Pairing XFeat or ALIKED with it is a common recipe. The Hugging Face Transformers port (ETH-CVG/lightglue_superpoint, 13.7M params) is the easiest way in, but its licence tag is "other" because SuperPoint weights are restrictive.
- **Links:** [Hugging Face](https://huggingface.co/ETH-CVG/lightglue_superpoint) · [Repo](https://github.com/cvg/LightGlue) · [Paper](https://arxiv.org/abs/2306.13643)
- **Discussion:** [1](https://arxiv.org/abs/2602.08430)
- **Popularity:** 4,914 GitHub stars · 77 Hugging Face likes · 23,892 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “We introduce LightGlue, a deep neural network that learns to match local features across images.” “LightGlue is a neural network that matches two sets of local features by jointly finding correspondences and rejecting non-matchable points.” [source](https://huggingface.co/ETH-CVG/lightglue_superpoint)
- **When to use it, from the project's page** (picked by a model, not rewritten): “This model is useful for tasks such as image matching, homography estimation, etc.” “LightGlue is designed for feature matching and pose estimation tasks in computer vision.” [source](https://huggingface.co/ETH-CVG/lightglue_superpoint)

### LoMa

**neural-model** · by community (davnords) · B similar to LightGlue; G much larger params · needs about 1 GB of memory (estimate) · runs on nvidia · licence: MIT code, Apache-2.0 matcher heritage · released 2026-04 · active

- **What it does:** LightGlue-style local feature matcher family (B, L, G, rotation-invariant R); accepted to ECCV 2026 as an oral.
- **Good at:** Authors claim stronger robustness than LightGlue and the RoMa family on hard benchmarks.
- **Weak at:** Very new; training needs a multi-GPU setup; little independent validation.
- **What people say:** Listed at the top of the vismatch table; no substantial community feedback yet.
- **Links:** [Repo](https://github.com/davnords/LoMa) · [Paper](https://arxiv.org/abs/2604.04931)
- **Discussion:** [1](https://vismatch.readthedocs.io/en/latest/model_details.html)
- **Popularity:** 518 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “LoMa is a fast and accurate family of local feature matchers.” [source](https://github.com/davnords/LoMa)

### MatchAnything (ELoFTR)

**neural-model** · by Zhejiang University / Shandong University · ~16M params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2025 · maintained

- **What it does:** Efficient LoFTR pretrained on cross-modality synthetic data so it matches thermal to visible, CT to MRI and other different-looking image types.
- **Good at:** Cross-modal registration where classic features fail.
- **Weak at:** General same-modality photos are better served by LightGlue pipelines.
- **Research note (no link, unverified):** Seen as the practical choice for medical, thermal and remote-sensing registration.
- **Links:** [Hugging Face](https://huggingface.co/zju-community/matchanything_eloftr)
- **Popularity:** 86 Hugging Face likes · 5,146 recent downloads · licence on record: apache-2.0

### MINIMA

**neural-model** · by LSXI7 (academic) · LightGlue, LoFTR, RoMa, ELoFTR and XoFTR variants params · needs about 1.5 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0; the minima_lightglue variant uses SuperPoint which is academic/non-commercial only · released 2024-12 · maintained

- **What it does:** Matchers retrained on synthetic multimodal data so one set of weights matches across infrared, depth, event, sketch, normal-map and painting images as well as normal photos.
- **Good at:** Cross-modal matching (visible to infrared, photo to sketch) where ordinary matchers fail.
- **Weak at:** GPU-first; five separate checkpoints; one variant inherits SuperPoint terms.
- **What people say:** One user reports an import failure ('type' object is not subscriptable) under Python 3.8 with ms-swift, which blocks the code flow.
- **Links:** [Repo](https://github.com/LSXI7/MINIMA)
- **Discussion:** [1](https://github.com/LSXI7/MINIMA/issues/51)
- **Popularity:** 696 GitHub stars · licence on record: Apache-2.0

### RaCo

**neural-model** · by ETH Zurich CVG / Microsoft · lightweight params · needs about 0.3 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** Keypoint detector with a differentiable ranker and per-keypoint covariance estimates, trained without covisible image pairs; designed to pair with LightGlue.
- **Good at:** Gives uncertainty per keypoint, useful in SfM and SLAM.
- **Weak at:** Brand new; repo has only a handful of commits.
- **What people say:** One user asks whether the reranker actually beats plain detector-score top-k when feeding LightGlue, with no answer shown.
- **Links:** [Repo](https://github.com/cvg/RaCo) · [Paper](https://arxiv.org/abs/2602.15755)
- **Discussion:** [1](https://github.com/cvg/RaCo/issues/8)
- **Popularity:** 301 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “We introduce RaCo, a lightweight neural network designed to learn robust and versatile keypoints suitable for a variety of 3D computer vision tasks.” “The model integrates three key components: the repeatable keypoint detector, a differentiable ranker to maximize matches with a limited number of keypoints, and a covariance estimator to quantify spatial uncertainty in metric scale.” “RaCo is a rotationally equivariant keypoint detector that identifies stable and repeatable keypoints in images.” [source](https://github.com/cvg/RaCo)

### RoMa / RoMa v2 / Tiny-RoMa

**neural-model** · by Parskatt (Edstedt et al.) · not stated params · memory need unknown · runs on nvidia · licence: MIT code, but DINOv3 backbone has its own custom licence · released 2025-11 · active

- **What it does:** Dense matcher that outputs a warp and certainty for every pixel; v2 uses a DINOv3 backbone; Tiny-RoMa is a small variant.
- **Good at:** Hard cases: extreme viewpoint change, repeated structure.
- **Weak at:** Heavier; GPU-oriented; DINOv3 licence caveat for v2.
- **What people say:** In the vismatch speed table full RoMa is roughly an order of magnitude slower than XFeat, with Tiny-RoMa in between.
- **Links:** [Hugging Face](https://huggingface.co/image-matching-models/romav2) · [Repo](https://github.com/Parskatt/RoMaV2) · [Paper](https://arxiv.org/abs/2511.15706)
- **Discussion:** [1](https://vismatch.readthedocs.io/en/latest/model_details.html)
- **Popularity:** 792 GitHub stars · 1 Hugging Face likes · 14 recent downloads · licence on record: apache-2.0

### SIFT / ORB / AKAZE with RANSAC (OpenCV)

**classical-method** · by community (OpenCV) · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser, apple, nvidia, amd · licence: Apache-2.0 (OpenCV 4.5+); SIFT patent expired · released 2004 · maintained

- **What it does:** Hand-designed keypoint detectors and descriptors matched by nearest neighbour, then filtered with RANSAC or MAGSAC to estimate homographies and fundamental matrices.
- **Good at:** Zero training, runs anywhere, predictable, great for planar and well-textured scenes.
- **Weak at:** Breaks under big viewpoint, lighting or season change; poor in low-texture scenes.
- **Research note (no link, unverified):** Still the default sanity baseline in comparison tables such as vismatch, and the reference that learned methods are measured against.
- **Links:** [Paper](https://www.cs.ubc.ca/~lowe/papers/ijcv04.pdf) · [Home](https://docs.opencv.org/4.x/d7/d60/classcv_1_1SIFT.html)

### SuperPoint

**neural-model** · by Magic Leap · 1.3M params · needs about 0.2 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: restrictive Magic Leap licence (HF tag: other); not freely commercial · released 2017 · maintained

- **What it does:** Self-supervised convolutional keypoint detector and 256-d descriptor; the long-time standard front end for learned matching.
- **Good at:** Fast, robust, supported everywhere (Transformers, kornia, hloc, LightGlue).
- **Weak at:** Restrictive weights licence; OpenCV chose not to ship it for legal reasons.
- **What people say:** OpenCV's dev notes record that SuperPoint support was skipped over potential legal issues, and XFeat and ALIKED were run through OpenCV DNN instead.
- **Links:** [Hugging Face](https://huggingface.co/magic-leap-community/superpoint) · [Paper](https://arxiv.org/abs/1712.07629)
- **Discussion:** [1](https://github.com/opencv/opencv/wiki/2026/f22234c4ba669c04c8f8b08f76861358e21b1bd8)
- **Popularity:** 28 Hugging Face likes · 18,161 recent downloads · licence on record: other

### vismatch (image-matching-models)

**library** · by community (gmberton) · needs about 1 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: BSD-3-Clause wrapper; each matcher keeps its own licence · released 2024 · active

- **What it does:** One interface to 50+ matchers (sparse, semi-dense, dense) with auto-downloaded weights, CLI scripts and a model-details table.
- **Good at:** Fast way to try many matchers on your own pairs; tracks 2026 releases.
- **Weak at:** Licence hygiene is on you; some models need heavy extras.
- **Research note (no link, unverified):** Maintains the most complete public list of matchers, and warns that wrapped models can have different licences.
- **Links:** [Repo](https://github.com/gmberton/vismatch) · [Home](https://vismatch.readthedocs.io/en/latest/model_details.html)
- **Popularity:** 954 GitHub stars · licence on record: BSD-3-Clause

### XFeat (accelerated features)

**neural-model** · by VeRLab (UFMG) · tiny (not stated; CPU-real-time) params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, phone, apple · licence: Apache-2.0 · released 2024-04 · active

- **What it does:** Very small keypoint and 64-d descriptor network with a reliability map; supports sparse and semi-dense matching and a small LighterGlue matcher.
- **Good at:** Real-time on a laptop CPU at VGA size; suitable for Jetson and Raspberry Pi class devices.
- **Weak at:** Slightly less accurate than SuperPoint plus LightGlue; the demo is planar only.
- **What people say:** Proposed as the lightest CPU option for SLAM; the cost is float descriptors and swapping Hamming for L2 matching.
- **Links:** [Hugging Face](https://huggingface.co/image-matching-models/xfeat) · [Repo](https://github.com/verlab/accelerated_features) · [Paper](https://arxiv.org/abs/2404.19174)
- **Discussion:** [1](https://github.com/kornia/kornia-slam/issues/49)
- **Popularity:** 1,774 GitHub stars · 11 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/verlab/accelerated_features/issues/34) · [2](https://github.com/verlab/accelerated_features/issues/32) · [3](https://github.com/verlab/accelerated_features/pull/5) · [4](https://github.com/verlab/accelerated_features/issues/100)

### LoFTR

**neural-model** · by Zhejiang University / SenseTime · ~11M params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2021 · superseded

- **What it does:** Detector-free transformer matcher that produces semi-dense correspondences without keypoint detection; indoor and outdoor weights; in kornia.
- **Good at:** Low-texture and blurred scenes where detectors fail.
- **Weak at:** Slower and more memory-hungry than sparse pipelines; superseded by Efficient LoFTR.
- **Research note (no link, unverified):** Still widely used via kornia; the repo carries many open issues.
- **Links:** [Repo](https://github.com/zju3dv/LoFTR) · [Paper](https://arxiv.org/abs/2104.00680)
- **Popularity:** 2,985 GitHub stars · licence on record: Apache-2.0

### OmniGlue

**neural-model** · by Google Research · matcher on top of SuperPoint and DINOv2 ViT-B/14 params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 code; pipeline downloads SuperPoint weights which carry a restrictive licence · released 2024-05 · stale

- **What it does:** Learnable sparse matcher that uses a DINOv2 foundation model to guide matching so it holds up on image types it was not trained on.
- **Good at:** Generalising to new domains (different scenes, viewpoints, modalities) better than SuperGlue-style matchers trained on one domain.
- **Weak at:** Repo archived read-only in October 2025; needs three separate weight downloads; SuperPoint licence limits commercial use.
- **Research note (no link, unverified):** Mostly met through wrappers such as vismatch and the Image Matching WebUI rather than used directly; the archived repo means no fixes are coming.
- **Links:** [Repo](https://github.com/google-research/omniglue) · [Paper](https://arxiv.org/abs/2405.12979)
- **Popularity:** 712 GitHub stars · licence on record: Apache-2.0

### SuperGlue

**neural-model** · by Magic Leap · ~12M params · needs about 0.3 GB of memory (estimate) · runs on nvidia, cpu · licence: restrictive Magic Leap licence (HF tag: other) · released 2019 · superseded

- **What it does:** Graph-neural-network matcher that pairs SuperPoint features with optimal-transport assignment and rejects unmatchable points.
- **Good at:** Was state of the art for sparse matching; indoor and outdoor weights.
- **Weak at:** Slower than LightGlue and not freely licensed.
- **Research note (no link, unverified):** LightGlue's authors position it as a 4-10x faster successor, and most new code uses LightGlue instead.
- **Links:** [Hugging Face](https://huggingface.co/magic-leap-community/superglue_outdoor) · [Paper](https://arxiv.org/abs/1911.11763)
- **Popularity:** 4 Hugging Face likes · 1,798 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “SuperGlue is a neural network that matches two sets of local features by jointly finding correspondences and rejecting non-matchable points.” [source](https://huggingface.co/magic-leap-community/superglue_outdoor)
- **When to use it, from the project's page** (picked by a model, not rewritten): “This model is useful for tasks such as image matching, homography estimation, etc.” “SuperGlue is designed for feature matching and pose estimation tasks in computer vision.” [source](https://huggingface.co/magic-leap-community/superglue_outdoor)

## Where to watch

- cvg (ETH CVG) repos: LightGlue, glue-factory, RaCo
- gmberton/vismatch model table
- Parskatt (RoMa, DeDoDe, DaD)
- verlab/accelerated_features
- kornia/kornia releases
- Image Matching Workshop (CVPR) challenges
