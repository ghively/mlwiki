# Metric depth estimation

*Family: [Vision](README.md) · 17 entries · maturity: moving-fast · researched 2026-12-02*

Estimates real distances in metres for every pixel from a single image or video (sometimes with extra hints like focal length or a sparse depth).

**Uses:** Measuring rooms and objects from photos; Robot and drone perception; AR placement and occlusion; Point clouds from a single camera

## State of play

The field moved to models that output a full geometry package (point map, normals, field of view): MoGe-2 (MIT) and the September 2026 MoGe-3 (MIT, with ViT-L and ViT-G sizes) lead the permissive options, while Apple's Depth Pro 2 (November 2026) adds sharp edges and video stability but is research-only at every size. Depth Anything 3 Metric-Large (Apache) is the commercially usable alternative and needs the focal length applied by hand. Independent studies are blunt: metric scale is the failure mode (shapes are usually right, absolute scale is wrong), the scale drifts outside the training resolution, and a Jetson benchmark found stereo vastly more accurate than monocular models, which also scatter points at depth edges. Practitioners on Hacker News echo this: scale cannot be recovered from a single arbitrary image without priors. In practice use known camera intrinsics, EXIF focal length, a LiDAR hint (Prompt Depth Anything) or stereo where accuracy matters.

## What's still missing

No small open model recovers trustworthy absolute scale on arbitrary scenes: independent studies show scale error dominates failures. Permissive licences are scarce (MoGe, DA3 Metric, Metric3D code); Depth Pro 2 and UniDepth are non-commercial.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Depth Anything 3 Metric-Large](#depth-anything-3-metric-large) | neural-model | 1.5 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [Depth Anything V2 Metric (Indoor / Outdoor)](#depth-anything-v2-metric-indoor--outdoor) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 (Small), CC-BY-NC-4.0 (Base, Large) | maintained |
| [Depth Pro 2](#depth-pro-2) | neural-model | 0.5 GB | ≤16 GB | apple, nvidia, cpu, phone | Apple AMLR (research use only) | active |
| [LingBot-Depth](#lingbot-depth) | neural-model | 2 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [Marigold-DC](#marigold-dc) | neural-model | ? | ? | nvidia | Apache-2.0 | maintained |
| [Metric3D v2](#metric3d-v2) | neural-model | 2 GB | ≤16 GB | nvidia | BSD-2-Clause (code) | maintained |
| [MoGe-2](#moge-2) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu, apple, browser, phone | MIT | maintained |
| [MoGe-3](#moge-3) | neural-model | 4 GB | ≤16 GB | nvidia, apple, browser | MIT | active |
| [OpenCV StereoSGBM / StereoBM](#opencv-stereosgbm--stereobm) | classical-method | 0.1 GB | ≤16 GB | cpu, phone, mcu | Apache-2.0 | active |
| [PaGeR (panoramic metric depth)](#pager-panoramic-metric-depth) | neural-model | 6.3 GB | ≤16 GB | nvidia | CC-BY-NC-4.0 | active |
| [Prompt Depth Anything](#prompt-depth-anything) | neural-model | 1.5 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [UniDepth V2](#unidepth-v2) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu | CC-BY-NC-4.0 | maintained |
| [UniK3D](#unik3d) | neural-model | 2 GB | ≤16 GB | nvidia | CC-BY-NC-SA 4.0 | maintained |
| [Video Depth Anything Metric](#video-depth-anything-metric) | neural-model | 3 GB | ≤16 GB | nvidia, apple | CC-BY-NC-4.0 for Large (smaller sizes per model card) | maintained |
| [Depth Pro (v1)](#depth-pro-v1) | neural-model | 3 GB | ≤16 GB | nvidia, apple, cpu | Apple AMLR (research use only) | superseded |
| [libSGM (CUDA semi-global matching)](#libsgm-cuda-semi-global-matching) | library | 0.2 GB | ≤16 GB | nvidia | Apache-2.0 | stale |
| [ZoeDepth](#zoedepth) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu | MIT | superseded |

## Entries

### Depth Anything 3 Metric-Large

**neural-model** · by ByteDance Seed · 334M params · needs about 1.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2025-11 · active

- **What it does:** Monocular metric depth in the DA3 family; to get metres you multiply the network output by the focal length in pixels divided by 300.
- **Good at:** Commercially usable, fast (tens of milliseconds on an Orin class GPU per the Jetson benchmark), sky segmentation included.
- **Weak at:** Needs intrinsics to scale correctly; users report scale errors on small objects until the focal scaling is applied.
- **What people say:** A user measuring a small object got a result about 70 percent too large until another user pointed to the README's focal-length scaling step; the Jetson benchmark found it faster than Depth Pro though still far from stereo accuracy.
- **Links:** [Hugging Face](https://huggingface.co/depth-anything/DA3METRIC-LARGE) · [Repo](https://github.com/ByteDance-Seed/Depth-Anything-3)
- **Discussion:** [1](https://github.com/ByteDance-Seed/Depth-Anything-3/issues/244) · [2](https://arxiv.org/abs/2610.27199)
- **Popularity:** 6,771 GitHub stars · 31 Hugging Face likes · 251,276 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “DA3 Metric Large model specialized for metric depth estimation in monocular settings, ideal for applications requiring real-world scale.” [source](https://huggingface.co/depth-anything/DA3METRIC-LARGE)

### Depth Anything V2 Metric (Indoor / Outdoor)

**neural-model** · by HKU / TikTok · 25M / 97M / 335M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 (Small), CC-BY-NC-4.0 (Base, Large) · released 2024-08 · maintained

- **What it does:** V2 fine-tuned on Hypersim (indoor, 20 m cap) or Virtual KITTI (outdoor, 80 m cap) for metric depth.
- **Good at:** Easy to run; GGUF, LiteRT and Core ML ports; small version commercially usable.
- **Weak at:** Domain-specific: indoor and outdoor are separate models; scale degrades off-domain.
- **What people say:** Users report that fine-tuning metric depth on sparse labels gave poor evaluation results even at very low learning rates, and that depth-to-point-cloud conversion came out distorted. A quoted paper figure in one Hacker News thread says its depth caused misalignment in novel view synthesis compared with Depth Pro.
- **Links:** [Hugging Face](https://huggingface.co/depth-anything/Depth-Anything-V2-Metric-Indoor-Small-hf) · [Repo](https://github.com/DepthAnything/Depth-Anything-V2)
- **Discussion:** [1](https://github.com/DepthAnything/Depth-Anything-V2/issues/99) · [2](https://github.com/DepthAnything/Depth-Anything-V2/issues/128) · [3](https://news.ycombinator.com/item?id=41744246)
- **Popularity:** 9,259 GitHub stars · 13 Hugging Face likes · 75,858 recent downloads · licence on record: Apache-2.0

### Depth Pro 2

**neural-model** · by Apple · 24M (S), 97M (B), 334M (L), 872M (H+); plus 23.5M focal estimator params · needs about 0.5 GB of memory (estimate) · runs on apple, nvidia, cpu, phone · licence: Apple AMLR (research use only) · released 2026-11 · active

- **What it does:** Sharp, temporally steady metric depth for a photo, a video file or a live feed from one network, with Core ML exports and a shared focal-length estimator.
- **Good at:** Crisp edges, video and live-stream modes with fixed buffering, tiny S size (97 MB download) for laptops, Apple Silicon support.
- **Weak at:** Research-only licence at every size; no camera pose or confidence output; sky is infinite depth and must be clipped; a wrong focal length scales all depths; the repo ships inference code only.
- **What people say:** A third-party write-up praises the video modes and Apple-silicon exports but flags the research-only licence and the missing confidence map. A separate Jetson benchmark reported the first Depth Pro was by far the slowest monocular model on that board.
- **Links:** [Hugging Face](https://huggingface.co/apple/DepthPro2) · [Repo](https://github.com/apple-aiml-research/ml-depth-pro-2) · [Paper](https://arxiv.org/abs/2611.26603) · [Home](https://apple-aiml-research.github.io/ml-depth-pro-2/)
- **Discussion:** [1](https://www.orcarouter.ai/blog/depth-pro-2-vs-depth-anything-3) · [2](https://arxiv.org/abs/2610.27199)
- **Popularity:** 924 GitHub stars · 626 Hugging Face likes · licence on record: other

### LingBot-Depth

**neural-model** · by Robbyant (Ant Group) · ViT-L/14 (about 0.3B) params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** Masked depth modelling: turns incomplete or noisy RGB-D sensor depth (holes from glass, mirrors, IR failure) into complete metric depth; a depth-completion variant takes sparse SfM depth.
- **Good at:** Repairs depth-camera holes with metric scale; Apache-2.0 code and weights on Hugging Face and ModelScope.
- **Weak at:** Large for a robot (a user measured about one second per frame on an RTX 3060 12 GB); needs a sensor depth input.
- **What people say:** On the issue tracker one user asked for distilled ViT-small/base versions for robots after measuring about one second of latency on a 3060; the maintainers said a small model was in progress, and others joined asking for it. Many ask for the 3M-image RGB-D dataset.
- **Links:** [Hugging Face](https://huggingface.co/robbyant/lingbot-depth) · [Repo](https://github.com/Robbyant/lingbot-depth)
- **Discussion:** [1](https://github.com/Robbyant/lingbot-depth/issues/20) · [2](https://github.com/Robbyant/lingbot-depth/issues/11)
- **Popularity:** 1,714 GitHub stars · 85 Hugging Face likes · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “LingBot-Depth transforms incomplete and noisy depth sensor data into high-quality, metric-accurate 3D measurements.” [source](https://huggingface.co/robbyant/lingbot-depth)

### Marigold-DC

**neural-model** · by ETH Zurich (PRS-ETH) · Stable Diffusion sized params · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2025-07 · maintained

- **What it does:** Zero-shot depth completion that guides Marigold with sparse depth measurements to get dense metric depth.
- **Good at:** Fills in sparse LiDAR or SfM depth with detailed structure.
- **Weak at:** Slow diffusion sampling; needs the sparse hints.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/prs-eth/marigold-dc)
- **Popularity:** 273 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Depth completion upgrades sparse depth measurements into dense depth maps, guided by a conventional image.” [source](https://github.com/prs-eth/marigold-dc)

### Metric3D v2

**neural-model** · by academic (Yin et al.) · ViT-S, ViT-L, ViT-giant2 params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: BSD-2-Clause (code) · released 2024-04 · maintained

- **What it does:** Zero-shot metric depth and surface normals after normalising for camera focal length.
- **Good at:** BSD licence on the code; good for pipelines with known intrinsics.
- **Weak at:** Needs known or estimated focal length; giant model large; last update March 2025.
- **What people say:** Appears as a named baseline in the Jetson benchmark where monocular models are seen as less accurate than stereo.
- **Links:** [Repo](https://github.com/YvanYin/Metric3D)
- **Discussion:** [1](https://arxiv.org/abs/2610.27199)
- **Popularity:** 2,356 GitHub stars · licence on record: BSD-2-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “Metric3D is a strong and robust geometry foundation model for high-quality and zero-shot metric depth and surface normal estimation from a single image.” [source](https://github.com/YvanYin/Metric3D)

### MoGe-2

**neural-model** · by Microsoft Research · ViT-S, ViT-B, ViT-L (about 35M-331M) params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu, apple, browser, phone · licence: MIT · released 2025-07 · maintained

- **What it does:** Metric-scale point maps, depth, normals and camera field of view from a single image in one forward pass.
- **Good at:** Strong geometry and sharp details, accepts optional known FOV, MIT licence, many ports (LiteRT, ExecuTorch, MLX, WebGPU, ComfyUI).
- **Weak at:** Metric scale is a learned guess; users report point clouds larger than real distances.
- **What people say:** A GitHub user measuring real-world distances with the ViT-L normal model got clouds 'larger than real life' and asked what was wrong; a Pixal3D tracker lists MoGe-2 as the reference FOV estimator.
- **Links:** [Hugging Face](https://huggingface.co/Ruicheng/moge-2-vitl-normal) · [Repo](https://github.com/microsoft/MoGe) · [Paper](https://arxiv.org/abs/2507.02546)
- **Family** (as declared on Hugging Face): fine-tuned from [facebook/dinov2-large](https://huggingface.co/facebook/dinov2-large)
- **Discussion:** [1](https://github.com/microsoft/MoGe/issues/75)
- **Popularity:** 3,194 GitHub stars · 23 Hugging Face likes · licence on record: mit

### MoGe-3

**neural-model** · by Microsoft Research · ViT-L and ViT-G params · needs about 4 GB of memory (estimate) · runs on nvidia, apple, browser · licence: MIT · released 2026-09 · active

- **What it does:** Adds a sparse-voxel refinement stage so thin structures and small objects keep fine 3D detail.
- **Good at:** Drop-in API replacement for MoGe-2 with a refine_steps option; MLX and LiteRT ports appeared quickly.
- **Weak at:** New sparse-convolution dependency (FlexGEMM) that currently needs Triton; users asked for a long time about weight release.
- **What people say:** On the project tracker users asked for a weights timeline and whether it is a drop-in for MoGe-2; the maintainers answered it keeps API compatibility with a few extra arguments.
- **Links:** [Hugging Face](https://huggingface.co/Ruicheng/moge-3-vitl) · [Repo](https://github.com/microsoft/MoGe) · [Paper](https://arxiv.org/abs/2607.17967)
- **Family** (as declared on Hugging Face): others here built on it: [SAM 3D Objects for Apple silicon (MLX bf16)](../generation-image-3d-animation/scene-level-image-to-3d-multi-object.md#sam-3d-objects-for-apple-silicon-mlx-bf16)
- **Discussion:** [1](https://github.com/microsoft/MoGe/issues/156)
- **Popularity:** 3,194 GitHub stars · 10 Hugging Face likes · licence on record: mit

### OpenCV StereoSGBM / StereoBM

**classical-method** · by OpenCV · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, mcu · licence: Apache-2.0 · released 2008 · active

- **What it does:** Classical semi-global block matching that computes disparity and thus metric depth from a calibrated stereo pair.
- **Good at:** No training, real-time on CPU, accuracy limited only by calibration and texture.
- **Weak at:** Fails on textureless, reflective or repeated patterns; needs good rectification.
- **What people say:** A 2026 Jetson benchmark found classical and learned stereo far more accurate than monocular deep models for metric depth.
- **Links:** [Repo](https://github.com/opencv/opencv)
- **Discussion:** [1](https://arxiv.org/abs/2610.27199)
- **Popularity:** 91,819 GitHub stars · licence on record: Apache-2.0

### PaGeR (panoramic metric depth)

**neural-model** · by ETH Zurich (PRS-ETH) · unknown params · needs about 6.3 GB of memory (estimate) · runs on nvidia · licence: CC-BY-NC-4.0 · released 2026-05 · active

- **What it does:** Metric depth (and normals) for equirectangular 360 panoramas, built from multi-view foundation models.
- **Good at:** Handles the whole panorama at high resolution in one pass.
- **Weak at:** Non-commercial; memory undocumented in what was read.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/prs-eth/PaGeR-metric-depth) · [Repo](https://github.com/prs-eth/PaGeR) · [Paper](https://arxiv.org/abs/2605.26368)
- **Popularity:** 163 GitHub stars · 2 Hugging Face likes · 58 recent downloads · licence on record: cc-by-nc-4.0

### Prompt Depth Anything

**neural-model** · by ByteDance / academic · ViT-S (about 25M) and ViT-L (about 340M) params · needs about 1.5 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-12 · maintained

- **What it does:** Uses a low-resolution depth hint (such as an iPhone LiDAR frame) as a prompt to produce 4K metric depth.
- **Good at:** Real metric scale from LiDAR-class sensors with sharp upsampled depth.
- **Weak at:** Needs the sparse depth input; not a pure single-image model.
- **What people say:** One user found scene reconstruction results suboptimal on Waymo street scenes and asked whether they were running the pipeline the same way the project does.
- **Links:** [Hugging Face](https://huggingface.co/depth-anything/promptda_vitl) · [Repo](https://github.com/DepthAnything/PromptDA)
- **Discussion:** [1](https://github.com/DepthAnything/PromptDA/issues/8)
- **Popularity:** 1,191 GitHub stars · 3 Hugging Face likes · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Prompt Depth Anything benefits downstream applications, including 3D reconstruction and generalized robotic grasping.” [source](https://huggingface.co/depth-anything/promptda_vitl)

### UniDepth V2

**neural-model** · by ETH Zurich (Piccinelli et al.) · 34M (ViT-S), 354M (ViT-L) params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu · licence: CC-BY-NC-4.0 · released 2024-06 · maintained

- **What it does:** Metric depth that also predicts camera intrinsics, so it works without a known focal length.
- **Good at:** Self-contained: depth and calibration in one model; popular as a baseline.
- **Weak at:** Non-commercial; last repo activity May 2025.
- **What people say:** Used as the intrinsics source in a spatial-memory agent paper, but the independent Jetson benchmark lists it among monocular methods well behind stereo in accuracy.
- **Links:** [Hugging Face](https://huggingface.co/lpiccinelli/unidepth-v2-vitl14) · [Repo](https://github.com/lpiccinelli-eth/UniDepth)
- **Discussion:** [1](https://arxiv.org/abs/2610.27199)
- **Popularity:** 1,294 GitHub stars · 16 Hugging Face likes · 612,433 recent downloads

### UniK3D

**neural-model** · by ETH Zurich (Piccinelli et al.) · about 0.35B params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: CC-BY-NC-SA 4.0 · released 2025-03 · maintained

- **What it does:** Monocular 3D point estimation for any camera model, including fisheye and 360 degree panoramas.
- **Good at:** Handles non-pinhole cameras that most models cannot.
- **Weak at:** Non-commercial share-alike.
- **What people say:** One user ported it to ONNX and built a Gradio app that exports 3D meshes, and another thought it may be the best option for single images. Users report frame-to-frame flicker in depth video and a 'Scale went less than 1' error when training on the example datasets.
- **Links:** [Repo](https://github.com/lpiccinelli-eth/UniK3D)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44980927) · [2](https://news.ycombinator.com/item?id=43724659) · [3](https://github.com/lpiccinelli-eth/UniK3D/issues/6) · [4](https://github.com/lpiccinelli-eth/UniK3D/issues/16)
- **Popularity:** 773 GitHub stars

### Video Depth Anything Metric

**neural-model** · by ByteDance · Small, Base, Large params · needs about 3 GB of memory (estimate) · runs on nvidia, apple · licence: CC-BY-NC-4.0 for Large (smaller sizes per model card) · released 2025-04 · maintained

- **What it does:** Metric variants of Video Depth Anything with a streaming mode.
- **Good at:** Temporally smooth metric depth on long videos; MLX ports exist.
- **Weak at:** Large is non-commercial.
- **What people say:** One user asked whether it can handle live video streams or only pre-recorded clips.
- **Links:** [Hugging Face](https://huggingface.co/depth-anything/Metric-Video-Depth-Anything-Large) · [Repo](https://github.com/DepthAnything/Video-Depth-Anything)
- **Discussion:** [1](https://github.com/DepthAnything/Video-Depth-Anything/issues/3)
- **Popularity:** 2,374 GitHub stars · 1 Hugging Face likes · licence on record: cc-by-nc-4.0

### Depth Pro (v1)

**neural-model** · by Apple · 952M params · needs about 3 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apple AMLR (research use only) · released 2024-10 · superseded

- **What it does:** First Depth Pro release: sharp metric depth with a focal-length estimate, advertised as under a second on a GPU for a 2.25 MP image.
- **Good at:** Strong edge sharpness; transformers support (DepthPro-hf).
- **Weak at:** Slow and heavy compared with newer models; research-only; superseded by Depth Pro 2.
- **What people say:** Hacker News readers asked whether it handles lens distortion, pointed out that false-colour depth maps hide artefacts (reproject to 3D to judge), and argued that metric depth from one arbitrary image cannot be immune to scale error.
- **Links:** [Hugging Face](https://huggingface.co/apple/DepthPro-hf) · [Repo](https://github.com/apple/ml-depth-pro)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41738022)
- **Popularity:** 5,814 GitHub stars · 120 Hugging Face likes · 25,570 recent downloads · licence on record: apple-amlr

### libSGM (CUDA semi-global matching)

**library** · by Fixstars · needs about 0.2 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2016 · stale

- **What it does:** GPU implementation of semi-global matching for fast disparity from a stereo pair.
- **Good at:** Tens of frames per second with strong accuracy per watt on Jetson-class boards according to the Jetson benchmark.
- **Weak at:** Last push mid 2024; needs a rectified stereo rig.
- **What people say:** A Jetson depth benchmark rates it a strong, lighter alternative to NVIDIA's ESS network for stereo at 30 fps.
- **Links:** [Repo](https://github.com/fixstars/libSGM)
- **Discussion:** [1](https://arxiv.org/abs/2610.27199)
- **Popularity:** 687 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=2131985)

### ZoeDepth

**neural-model** · by Intel ISL · 345M params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2023-02 · superseded

- **What it does:** MiDaS backbone with metric bins heads, one of the first widely used metric depth models.
- **Good at:** Still available in transformers; many tutorials.
- **Weak at:** Repo archived May 2025; superseded by newer metric models.
- **What people say:** One commenter used ZoeDepth in a 3D gameplay demo and describes it as a newer metric depth model. Another suggests pairing an image-to-depth model such as ZoeDepth with a NeRF-style tool to build 3D backgrounds.
- **Links:** [Hugging Face](https://huggingface.co/Intel/zoedepth-nyu-kitti) · [Repo](https://github.com/isl-org/ZoeDepth)
- **Discussion:** [1](https://news.ycombinator.com/item?id=35266272) · [2](https://news.ycombinator.com/item?id=37950842)
- **Popularity:** 2,834 GitHub stars · 27 Hugging Face likes · 24,979 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “ZoeDepth adapts DPT, a model for relative depth estimation, for so-called metric (also called absolute) depth estimation.” [source](https://huggingface.co/Intel/zoedepth-nyu-kitti)
- **When to use it, from the project's page** (picked by a model, not rewritten): “You can use the raw model for tasks like zero-shot monocular depth estimation.” [source](https://huggingface.co/Intel/zoedepth-nyu-kitti)

## Where to watch

- microsoft/MoGe
- apple-aiml-research
- depth-anything org
- prs-eth
- lpiccinelli-eth
- arXiv cs.CV metric depth benchmarks
- r/computervision and r/robotics
- Robbyant on Hugging Face (LingBot-Depth)
