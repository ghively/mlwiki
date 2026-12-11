# Image-to-Gaussian splat

*Family: [Generation: image, 3D & animation](README.md) · 13 entries · maturity: moving-fast · researched 2026-12-02*

Predicts a 3D Gaussian splat (a cloud of coloured, oriented blobs) from one image or a few images in a single feed-forward pass, without per-scene optimization.

**Uses:** Quick 3D view of a product or object from one photo; Parallax viewing of a photo; AR/VR assets; Splat input to game engines and viewers

## State of play

Single-image splats are now a seconds-long step: Apple SHARP regresses a metric-scale scene from one photo (research-only licence), while object-centric models (Idol, TripoSplat, Splatter Image, TriplaneGaussian) generate full objects including unseen sides. FreeSplatter, AnySplat, MVSplat and DepthSplat take a handful of views and need no camera poses or only rough ones. Viewing and editing is handled by existing tools (SuperSplat, Brush, gsplat). Recent change: Idol and TripoSplat (2026) are permissively licensed and run in 7 GB or on MLX. Open problems: reliability for arbitrary images (practitioners still see noise or wrong-class objects when moving the camera) and gated encoder dependencies. Outside the single-image generators, most hands-on work is multi-photo training and cleanup: Brush trains on AMD, Apple, Android and in the browser, gsplat is the memory-lean CUDA library most papers build on, and SuperSplat is the free browser editor for cleaning results.

## What's still missing

No open single-image model gives dependable, commercially usable, scene-scale splats with large camera movement; SHARP is research-only and object models are limited to centred objects.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AnySplat](#anysplat) | neural-model | 3.5 GB | ≤16 GB | nvidia | MIT | maintained |
| [Brush](#brush) | tool-app | ? | ? | nvidia, amd, apple, phone, browser | Apache-2.0 | active |
| [DepthSplat and MVSplat](#depthsplat-and-mvsplat) | neural-model | ? | ? | nvidia | MIT | maintained |
| [FreeSplatter](#freesplatter) | neural-model | 2 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 (HF card) | maintained |
| [gsplat](#gsplat) | library | ? | ? | nvidia | Apache-2.0 | active |
| [Idol (and Idol Turbo)](#idol-and-idol-turbo) | neural-model | 7.2 GB | ≤16 GB | nvidia, apple | Apache-2.0 (weights); needs gated Meta DINOv3 and FLUX.2-dev VAE access | active |
| [Open-DiffusionGS](#open-diffusiongs) | neural-model | ? | ? | nvidia | MIT | active |
| [SHARP (ml-sharp)](#sharp-ml-sharp) | neural-model | 3.4 GB | ≤16 GB | cpu, nvidia, apple | Apple ML Research Model licence (research only) | active |
| [StereoSplat](#stereosplat) | neural-model | ? | ? | nvidia | CC-BY-NC-4.0 (non-commercial); FoundationStereo carries NVIDIA terms | active |
| [SuperSplat Editor](#supersplat-editor) | tool-app | 0.5 GB | ≤16 GB | browser, cpu | MIT | active |
| [TripoSplat](#triposplat) | neural-model | 5.4 GB | ≤16 GB | nvidia, apple, amd | MIT | active |
| [Splatter Image](#splatter-image) | neural-model | 4.9 GB | ≤16 GB | nvidia | BSD-3-Clause | stale |
| [TriplaneGaussian](#triplanegaussian) | neural-model | 1.2 GB | ≤16 GB | nvidia | Apache-2.0 | stale |

## Entries

### AnySplat

**neural-model** · by InternRobotics / Sage Physical AI · unknown params · needs about 3.5 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2025-06 · maintained

- **What it does:** Feed-forward 3D Gaussian splatting from unposed images, predicting splats and camera poses together (SIGGRAPH Asia 2025).
- **Good at:** Pose-free reconstruction from casual photo sets.
- **Weak at:** Trained on up to about 24 views; far larger sets (hundreds) degrade, per a maintainer reply.
- **What people say:** A maintainer advised that 300 images is far too many for AnySplat and that disabling voxelization hurts rendering; users ask about clustering inputs.
- **Links:** [Repo](https://github.com/Sage-PhysicalAI/AnySplat)
- **Discussion:** [1](https://github.com/Sage-PhysicalAI/AnySplat/issues/45)
- **Popularity:** 980 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/Sage-PhysicalAI/AnySplat/issues/12) · [2](https://github.com/Sage-PhysicalAI/AnySplat/issues/64) · [3](https://github.com/Sage-PhysicalAI/AnySplat/issues/60) · [4](https://github.com/Sage-PhysicalAI/AnySplat/issues/50)

### Brush

**tool-app** · by ArthurBrussee (community) · memory need unknown · runs on nvidia, amd, apple, phone, browser · licence: Apache-2.0 · released 2024 · active

- **What it does:** A Rust and WebGPU Gaussian-splat trainer and viewer that fits splats from COLMAP or Nerfstudio-format photo sets on nearly any GPU vendor, including Android and in the browser (Chrome/Edge).
- **Good at:** Training your own splats without CUDA: AMD, Intel, Apple, mobile and WASM targets all work; doubles as a viewer and CLI.
- **Weak at:** Needs many posed photos rather than one image; browser WebGPU limited to recent Chrome/Edge; VRAM needs not stated.
- **Research note (no link, unverified):** About 5,400 GitHub stars with an active Discord and Discussions tab; widely named as the non-NVIDIA answer to splat training.
- **Links:** [Repo](https://github.com/ArthurBrussee/brush)
- **Popularity:** 5,439 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/ArthurBrussee/brush/issues/60) · [2](https://github.com/ArthurBrussee/brush/pull/365) · [3](https://github.com/ArthurBrussee/brush/pull/434)

### DepthSplat and MVSplat

**neural-model** · by Xu et al. (DepthSplat) / Chen et al. (MVSplat) · unknown (research-sized) params · memory need unknown · runs on nvidia · licence: MIT · released 2024-2025 · maintained

- **What it does:** Feed-forward Gaussian splatting from sparse (two or more) posed views, using multi-view depth (DepthSplat) or cost volumes (MVSplat).
- **Good at:** Fast two-view novel-view synthesis; both MIT licensed and actively cited.
- **Weak at:** Need known camera poses; research code.
- **Research note (no link, unverified):** Standard comparison baselines in later papers.
- **Links:** [Repo](https://github.com/cvg/depthsplat)
- **Popularity:** 1,287 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/cvg/depthsplat/issues/66) · [2](https://github.com/cvg/depthsplat/issues/63) · [3](https://github.com/cvg/depthsplat/issues/52) · [4](https://github.com/cvg/depthsplat/issues/80) · [5](https://github.com/cvg/depthsplat/issues/76)

### FreeSplatter

**neural-model** · by Tencent ARC · object model 0.6 GB as f16 GGUF params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 (HF card) · released 2024-12 · maintained

- **What it does:** Pose-free feed-forward model that turns 2-4 views of an object (or a scene) into Gaussians; a GGUF port (free-splatter.cpp) runs without PyTorch.
- **Good at:** No camera poses needed; the GGUF port runs on modest hardware.
- **Weak at:** Wants several views, not one image; users ask how to feed in their own multi-image sets.
- **What people say:** Issue threads ask how to use multiple own images and how to reproduce object-benchmark numbers.
- **Links:** [Hugging Face](https://huggingface.co/TencentARC/FreeSplatter) · [Repo](https://github.com/TencentARC/FreeSplatter)
- **Discussion:** [1](https://github.com/TencentARC/FreeSplatter/issues/14)
- **Popularity:** 261 GitHub stars · 7 Hugging Face likes · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “In this work, we present FreeSplatter, a highly scalable, feed-forward reconstruction framework capable of generating high-quality 3D Gaussians from uncalibrated sparse-view images and recovering their camera parameters in mere seconds.” “FreeSplatter is built upon a streamlined transformer architecture, comprising sequential self-attention blocks that facilitate information exchange among multi-view image tokens and decode them into pixel-wise 3D Gaussian primitives.” [source](https://huggingface.co/TencentARC/FreeSplatter)
- **Discussions that name it:** [1](https://github.com/TencentARC/FreeSplatter/issues/8) · [2](https://github.com/TencentARC/FreeSplatter/issues/5) · [3](https://github.com/TencentARC/FreeSplatter/issues/7) · [4](https://github.com/TencentARC/FreeSplatter/issues/3)

### gsplat

**library** · by Nerfstudio project · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2023 · active

- **What it does:** A CUDA Gaussian-splat rasteriser library with Python bindings that cuts training memory (project claims up to 4x less than the original implementation) and underpins many newer feed-forward and training tools.
- **Good at:** Memory-lean splat training and as a building block in research code and Nerfstudio.
- **Weak at:** CUDA only; a library, not a one-click app; the 1.6 changes were still unreleased on main at check time.
- **Research note (no link, unverified):** The de facto rasteriser dependency of most 2025-2026 splat papers; users report drop-in speed and memory gains over the original 3DGS code.
- **Links:** [Repo](https://github.com/nerfstudio-project/gsplat)
- **Popularity:** 5,994 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48988769) · [2](https://news.ycombinator.com/item?id=48362498)

### Idol (and Idol Turbo)

**neural-model** · by Sperid Labs · about 0.37B generator plus gated DINOv3-H+ and FLUX.2 VAE encoders params · needs about 7.2 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 (weights); needs gated Meta DINOv3 and FLUX.2-dev VAE access · released 2026-10 · active

- **What it does:** Turns one picture of an object into up to 1,048,576 Gaussians as a standard 3DGS .ply, including unseen sides, after removing the background; Idol Turbo adds few-step LoRAs.
- **Good at:** Object splats on consumer GPUs in 7.2 GB; MLX and ComfyUI ports exist.
- **Weak at:** Requires accepting two gated encoder licences; not for full scenes; speed varies widely (a 12 GB RTX 5070 user measured a median of 41.8 s per image at 262,144 Gaussians).
- **What people say:** A Gaussian-splat veteran noted single-image output has fewer references than a photo set and suggested multi-image input; another community benchmark reported 41.8 s on an RTX 5070.
- **Links:** [Hugging Face](https://huggingface.co/speridlabs/idol) · [Repo](https://github.com/speridlabs/idol-sdk) · [Home](https://speridlabs.com/research/idol)
- **Discussion:** [1](https://huggingface.co/speridlabs/idol/discussions/6) · [2](https://huggingface.co/speridlabs/idol/discussions/7)
- **Popularity:** 1,254 GitHub stars · 1,903 Hugging Face likes · 30,506 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/speridlabs/idol-sdk/issues/11) · [2](https://github.com/speridlabs/idol-sdk/pull/5) · [3](https://github.com/speridlabs/idol-sdk/issues/1)

### Open-DiffusionGS

**neural-model** · by caiyuanhao1998 (research) · unknown params · memory need unknown · runs on nvidia · licence: MIT · released unknown · active

- **What it does:** Open reimplementation of DiffusionGS: a single-stage diffusion denoiser that bakes Gaussian splats into the denoising step for image-to-3D.
- **Good at:** Single-stage image-to-3D with splat output; updated in late November 2026.
- **Weak at:** Research code; hardware needs not verified.
- **Research note (no link, unverified):** About 870 stars.
- **Links:** [Repo](https://github.com/caiyuanhao1998/Open-DiffusionGS)
- **Popularity:** 873 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/caiyuanhao1998/Open-DiffusionGS/issues/6) · [2](https://github.com/caiyuanhao1998/Open-DiffusionGS/issues/13) · [3](https://github.com/caiyuanhao1998/Open-DiffusionGS/issues/22)

### SHARP (ml-sharp)

**neural-model** · by Apple · unknown params · needs about 3.4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apple ML Research Model licence (research only) · released 2025-12 · active

- **What it does:** Regresses a metric-scale 3D Gaussian scene from a single photograph in a single feed-forward pass (under a second on a GPU) for real-time nearby-view rendering.
- **Good at:** Scene-level splats from any photo; prediction runs on CPU, CUDA or Apple MPS (video rendering needs CUDA).
- **Weak at:** Research-only licence; good only for small camera moves.
- **What people say:** On a Hacker News launch of a web demo, one commenter said that once the view moved more than a little the render was mostly noise; another asked for multi-photo fusion and was told that is photogrammetry (COLMAP, NeRF tools).
- **Links:** [Hugging Face](https://huggingface.co/apple/Sharp) · [Repo](https://github.com/apple/ml-sharp) · [Paper](https://arxiv.org/abs/2512.10685) · [Home](https://apple.github.io/ml-sharp/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46557352)
- **Popularity:** 9,402 GitHub stars · 434 Hugging Face likes · 20,312 recent downloads · licence on record: apple-amlr
- **How it works, from the project's page** (picked by a model, not rewritten): “We present SHARP, an approach to photorealistic view synthesis from a single image.” [source](https://huggingface.co/apple/Sharp)

### StereoSplat

**neural-model** · by Meta FAIR · unknown (needs frozen FoundationStereo ViT-S) params · memory need unknown · runs on nvidia · licence: CC-BY-NC-4.0 (non-commercial); FoundationStereo carries NVIDIA terms · released 2026-11 · active

- **What it does:** Predicts metric-scale Gaussians from a calibrated stereo pair in one pass and renders novel views and depth (NeurIPS 2026).
- **Good at:** Stereo cameras and robotics; metric scale.
- **Weak at:** Non-commercial; needs a stereo pair, not a single image.
- **Research note (no link, unverified):** Brand new.
- **Links:** [Hugging Face](https://huggingface.co/facebook/stereo-splat)
- **Popularity:** 1 Hugging Face likes · licence on record: cc-by-nc-4.0

### SuperSplat Editor

**tool-app** · by PlayCanvas · needs about 0.5 GB of memory (estimate) · runs on browser, cpu · licence: MIT · released 2023 · active

- **What it does:** A free browser editor for inspecting, cleaning, cropping and publishing Gaussian splats, with a timeline for camera keyframes.
- **Good at:** Cleaning floaters and cropping splats made by any generator or trainer, with nothing to install.
- **Weak at:** Editing only: it does not generate splats; large scenes depend on browser GPU memory.
- **What people say:** Users use it in the browser to crop and combine Gaussian splats. One reported that compressing a splat in SuperSplat moved the splat positions in one area, and another asked for measurement tools like those in Potree.
- **Links:** [Repo](https://github.com/playcanvas/supersplat) · [Home](https://superspl.at/editor)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43419290) · [2](https://github.com/playcanvas/supersplat/issues/356) · [3](https://github.com/playcanvas/supersplat/issues/35)
- **Popularity:** 10,764 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “The SuperSplat Editor is a free and open source tool for inspecting, editing, optimizing and publishing 3D Gaussian Splats.” [source](https://github.com/playcanvas/supersplat)

### TripoSplat

**neural-model** · by VAST-AI (Tripo) · flow transformer 0.74 GB fp16 plus VAE decoder 0.58 GB (MLX port) with DINOv3 encoder params · needs about 5.4 GB of memory (estimate) · runs on nvidia, apple, amd · licence: MIT · released 2026-05 · active

- **What it does:** Converts a single image into a variable number (up to 262,144) of 3D Gaussians; minimal two-file inference code, official ComfyUI template and an MLX port for Apple Silicon.
- **Good at:** Tiny dependency footprint and an MIT licence; arbitrary Gaussian count lets you trade quality for speed.
- **Weak at:** Image content is sometimes misread (a user's spaceship came out as an organic creature); training-code release was asked about.
- **What people say:** A user posted poor output on an 'unclear' source image; others advised simplifying the input or changing the view angle, which is the usual workaround.
- **Links:** [Hugging Face](https://huggingface.co/VAST-AI/TripoSplat) · [Repo](https://github.com/VAST-AI-Research/TripoSplat)
- **Discussion:** [1](https://github.com/VAST-AI-Research/TripoSplat/issues/1)
- **Popularity:** 1,497 GitHub stars · 153 Hugging Face likes · licence on record: mit
- **Discussions that name it:** [1](https://github.com/VAST-AI-Research/TripoSplat/issues/4) · [2](https://github.com/VAST-AI-Research/TripoSplat/issues/10)

### Splatter Image

**neural-model** · by Oxford VGG (Szymanowicz et al.) · small U-Net (single view) params · needs about 4.9 GB of memory (estimate) · runs on nvidia · licence: BSD-3-Clause · released 2023-12 · stale

- **What it does:** Ultra-fast single-view object reconstruction that outputs one Gaussian per pixel of a U-Net feature map (CVPR 2024).
- **Good at:** Very fast and simple; a reference design for later splat predictors.
- **Weak at:** Object classes it was trained on; repo dormant since 2024.
- **What people say:** Issue threads are about preprocessing CO3D and reproducing paper results rather than new use.
- **Links:** [Hugging Face](https://huggingface.co/szymanowiczs/splatter-image-v1) · [Repo](https://github.com/szymanowiczs/splatter-image)
- **Discussion:** [1](https://github.com/szymanowiczs/splatter-image/issues/11)
- **Popularity:** 1,117 GitHub stars · 4 Hugging Face likes · licence on record: mit

### TriplaneGaussian

**neural-model** · by VAST-AI · unknown params · needs about 1.2 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-01 · stale

- **What it does:** Single-view reconstruction with a hybrid point-cloud and triplane Gaussian representation.
- **Good at:** Permissive licence and early feed-forward single-view splat.
- **Weak at:** Unmaintained; build problems with pointnet2 CUDA kernels were a top issue.
- **What people say:** One user called setup 'very unstable' (CUDA kernel not found for the GPU); the maintainers said Windows was untested and a user fixed it by setting the CUDA arch in setup.py.
- **Links:** [Hugging Face](https://huggingface.co/VAST-AI/TriplaneGaussian) · [Repo](https://github.com/VAST-AI-Research/TriplaneGaussian)
- **Discussion:** [1](https://github.com/VAST-AI-Research/TriplaneGaussian/issues/1)
- **Popularity:** 927 GitHub stars · 87 Hugging Face likes · licence on record: apache-2.0

## Where to watch

- huggingface.co/speridlabs and VAST-AI
- github.com/playcanvas/supersplat (viewer/editor)
- github.com/nerfstudio-project/gsplat and ArthurBrussee/brush (optimization side)
- r/GaussianSplatting
- Pinokio and ComfyUI splat nodes
- github.com/ArthurBrussee/brush and nerfstudio-project/gsplat (non-NVIDIA and library layers)
- playcanvas/supersplat (editing)
- huggingface.co/facebook (gated splat research releases such as free-range-gaussians; weights not readable without access)
