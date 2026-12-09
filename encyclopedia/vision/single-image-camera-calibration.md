# Single-image camera calibration

*Family: [Vision](README.md) · 11 entries · maturity: moving-fast · researched 2026-12-02*

Recovers camera intrinsics (focal length, field of view, sometimes lens distortion) and orientation (roll, pitch, gravity direction) from one image.

**Uses:** Metric measurement from photos; Matching renders to photos; AR anchoring; Pre-step for depth and SfM pipelines

## State of play

Dedicated single-image calibrators are few: GeoCalib (ECCV 2024, Apache-2.0) combines a network that predicts a perspective field with a classical optimiser and is the best-supported open choice. Perspective Fields (2023) is older and non-commercial. Most new capability now arrives as a side output of depth or geometry models: Depth Pro 2 ships a 23.5M focal estimator, MoGe-2/3 and UniDepth V2 output FOV or intrinsics, and VGGT/DA3-style models predict intrinsics for sets of views. Classical routes (checkerboard or ChArUco calibration with OpenCV, vanishing-point and line-based methods, EXIF focal length) remain the gold standard for accuracy when you control the camera. Edited, cropped or phone-processed images remain a weak spot for learned methods.

## What's still missing

Thin category. No small, permissive, maintained model estimates gravity, intrinsics and lens distortion together for arbitrary cropped images; GeoCalib is the only actively maintained dedicated option, and newer capability is mostly bundled inside depth models.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Depth Pro 2 focal-length estimator](#depth-pro-2-focal-length-estimator) | neural-model | 0.2 GB | ≤16 GB | apple, nvidia, cpu | Apple AMLR (research use only) | active |
| [GeoCalib](#geocalib) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [MoGe-2 / MoGe-3 field-of-view output](#moge-2--moge-3-field-of-view-output) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu, apple, browser | MIT | active |
| [OpenCV camera calibration (checkerboard, ChArUco, fisheye)](#opencv-camera-calibration-checkerboard-charuco-fisheye) | classical-method | 0.1 GB | ≤16 GB | cpu, phone, mcu | Apache-2.0 | active |
| [UniDepth V2 intrinsics head](#unidepth-v2-intrinsics-head) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu | CC-BY-NC-4.0 | maintained |
| [camera_calibration (generic camera models)](#camera_calibration-generic-camera-models) | library | 0.2 GB | ≤16 GB | cpu | BSD-3-Clause | stale |
| [DeepCalib](#deepcalib) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | no licence stated | stale |
| [DeepSingleImageCalibration](#deepsingleimagecalibration) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | no licence stated | stale |
| [OnlinefR](#onlinefr) | classical-method | 0.1 GB | ≤16 GB | cpu | no licence stated | stale |
| [Perspective Fields](#perspective-fields) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Adobe Research License (non-commercial) | stale |
| [WildCamera](#wildcamera) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | stale |

## Entries

### Depth Pro 2 focal-length estimator

**neural-model** · by Apple · 23.5M params · needs about 0.2 GB of memory (estimate) · runs on apple, nvidia, cpu · licence: Apple AMLR (research use only) · released 2026-11 · active

- **What it does:** Small shared network that predicts the focal length when the image has no EXIF value; used by every Depth Pro 2 size.
- **Good at:** 94 MB download, runs anywhere Depth Pro 2 does.
- **Weak at:** Research-only licence; no pose or distortion output.
- **What people say:** The repo says a wrong focal length rescales all depths proportionally, so people are told to prefer EXIF values when present.
- **Links:** [Hugging Face](https://huggingface.co/apple/DepthPro2-focal) · [Repo](https://github.com/apple-aiml-research/ml-depth-pro-2)
- **Discussion:** [1](https://www.orcarouter.ai/blog/depth-pro-2-vs-depth-anything-3)
- **Popularity:** 924 GitHub stars · 24 Hugging Face likes · 1,708 recent downloads · licence on record: other

### GeoCalib

**neural-model** · by ETH Zurich CVG · small (a few tens of millions) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-09 · active

- **What it does:** Estimates focal length and gravity direction from one image by fitting a neural-predicted perspective field with a Levenberg-Marquardt optimiser; supports priors, simple radial distortion and multi-image shared intrinsics.
- **Good at:** Strong accuracy with known gravity or focal priors; clean API (calibrate()); handles radial distortion models.
- **Weak at:** Custom-trained checkpoints were not loadable for inference at one point; default model is pinhole only without extras.
- **What people say:** On the issue tracker a user asked how to run inference with their own trained checkpoint; the maintainers said only the original weights were supported and offered a workaround.
- **Links:** [Repo](https://github.com/cvg/GeoCalib) · [Paper](https://arxiv.org/abs/2409.06704)
- **Discussion:** [1](https://github.com/cvg/GeoCalib/issues/14)
- **Popularity:** 966 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “GeoCalib is an algorithm for single-image calibration: it estimates the camera intrinsics and gravity direction from a single image only.” [source](https://github.com/cvg/GeoCalib)

### MoGe-2 / MoGe-3 field-of-view output

**neural-model** · by Microsoft Research · 35M-1B depending on size params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu, apple, browser · licence: MIT · released 2025-07 · active

- **What it does:** Returns normalised camera intrinsics and horizontal FOV together with its point map, and accepts a known FOV to improve geometry.
- **Good at:** Permissive licence; a feature request in a 3D project names MoGe-2 as the reference single-image FOV estimator.
- **Weak at:** No gravity or distortion estimate; FOV accuracy depends on scene.
- **What people say:** A Pixal3D tracker issue asks for an in-browser single-image FOV estimator and names MoGe-2 as the current reference.
- **Links:** [Hugging Face](https://huggingface.co/Ruicheng/moge-2-vits-normal) · [Repo](https://github.com/microsoft/MoGe)
- **Family** (as declared on Hugging Face): fine-tuned from [DINOv2 (small, base) frozen features](../vision/image-classification.md#dinov2-small-base-frozen-features)
- **Discussion:** [1](https://github.com/raven38/pixal3d.cpp/issues/12)
- **Popularity:** 3,194 GitHub stars · 3 Hugging Face likes · licence on record: mit

### OpenCV camera calibration (checkerboard, ChArUco, fisheye)

**classical-method** · by OpenCV · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, mcu · licence: Apache-2.0 · released 2000 · active

- **What it does:** Target-based calibration (calibrateCamera and the fisheye module) that solves intrinsics and distortion from several photos of a board.
- **Good at:** Most accurate route when you control the camera; the standard everyone benchmarks against.
- **Weak at:** Needs a printed target and many views; not a single-image method.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/opencv/opencv)
- **Popularity:** 91,819 GitHub stars · licence on record: Apache-2.0

### UniDepth V2 intrinsics head

**neural-model** · by ETH Zurich · 34M-354M params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu · licence: CC-BY-NC-4.0 · released 2024-06 · maintained

- **What it does:** Predicts a camera representation alongside depth so intrinsics come out of a single image.
- **Good at:** Used by third-party agents as a convenient focal-length source.
- **Weak at:** Non-commercial.
- **What people say:** Users report a segfault when running the demo script, an AssertionError during inference, and install trouble on newer CUDA and PyTorch that one user fixed by swapping in an older xformers component. Others ask how to fine-tune it and what data the released V2 model was trained on.
- **Links:** [Hugging Face](https://huggingface.co/lpiccinelli/unidepth-v2-vitl14) · [Repo](https://github.com/lpiccinelli-eth/UniDepth)
- **Discussion:** [1](https://github.com/lpiccinelli-eth/UniDepth/issues/1) · [2](https://github.com/lpiccinelli-eth/UniDepth/issues/45) · [3](https://github.com/lpiccinelli-eth/UniDepth/issues/107) · [4](https://github.com/lpiccinelli-eth/UniDepth/issues/117) · [5](https://github.com/lpiccinelli-eth/UniDepth/issues/100)
- **Popularity:** 1,294 GitHub stars · 16 Hugging Face likes · 612,433 recent downloads

### camera_calibration (generic camera models)

**library** · by community (Schops) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2019 · stale

- **What it does:** Accurate calibration with generic, non-parametric camera models from dense pattern images.
- **Good at:** Very precise for unusual lenses.
- **Weak at:** Needs special calibration patterns; last updated mid 2024.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/puzzlepaint/camera_calibration)
- **Popularity:** 832 GitHub stars · licence on record: BSD-3-Clause

### DeepCalib

**neural-model** · by academic (Bogdan et al.) · small CNN params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: no licence stated · released 2018 · stale

- **What it does:** CNN that estimates focal length and a distortion parameter for wide field-of-view and fisheye cameras.
- **Good at:** Handles fisheye, which most newer models ignore.
- **Weak at:** Old, no licence file, built for video frames.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/alexvbogdan/DeepCalib)
- **Popularity:** 402 GitHub stars

### DeepSingleImageCalibration

**neural-model** · by ETH Zurich (thesis, Savio) · small CNN params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: no licence stated · released 2023 · stale

- **What it does:** Estimates roll, tilt, focal length (via field of view) and first radial distortion coefficient; suggested as a gravity prior for SfM and SLAM.
- **Good at:** Covers distortion plus orientation in one network.
- **Weak at:** Thesis code, few stars, no licence.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/AlanSavio25/DeepSingleImageCalibration)
- **Popularity:** 37 GitHub stars

### OnlinefR

**classical-method** · by York University (ElderLab) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: no licence stated · released 2021 · stale

- **What it does:** MATLAB method that estimates focal length and rotation angle from one image using line segment cues, no neural network.
- **Good at:** No training or GPU; useful for surveillance cameras with straight lines.
- **Weak at:** Needs scenes with clear lines; MATLAB.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/ElderLab-York-University/OnlinefR)
- **Popularity:** 19 GitHub stars

### Perspective Fields

**neural-model** · by Adobe Research / University of Michigan · about 50M-100M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Adobe Research License (non-commercial) · released 2023-03 · stale

- **What it does:** Predicts a per-pixel up-vector and latitude field from which roll, pitch and field of view are derived (ParamNet).
- **Good at:** Works across paintings, photos and renders; the representation GeoCalib builds on.
- **Weak at:** Non-commercial; repo untouched since late 2024.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/jinlinyi/PerspectiveFields)
- **Popularity:** 319 GitHub stars

### WildCamera

**neural-model** · by academic (Zhu et al.) · ConvNeXt/ViT scale params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2023-12 · stale

- **What it does:** In-the-wild monocular intrinsic calibration that can also detect crops and resizes of the image.
- **Good at:** Accounts for image editing such as cropping, useful for web photos.
- **Weak at:** Repo inactive since end 2023.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/ShngJZ/WildCamera)
- **Popularity:** 91 GitHub stars · licence on record: Apache-2.0

## Where to watch

- cvg/GeoCalib
- microsoft/MoGe
- apple-aiml-research
- arXiv cs.CV camera calibration
- r/computervision
