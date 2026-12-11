# Video depth with temporal consistency

*Family: [Vision](README.md) · 5 entries · maturity: moving-fast · researched 2026-12-02*

Predicts depth for every frame of a video so that the depth stays stable over time instead of flickering frame to frame.

**Uses:** 2D-to-3D and VR conversion of footage; Depth maps for compositing, VFX and relighting; Robot navigation from monocular video; Depth priors for dynamic-scene reconstruction

## State of play

Two approaches coexist: video diffusion models (DepthCrafter, built on a video generator) and a lighter feed-forward temporal head on top of Depth Anything (Video Depth Anything, with a 28M Apache-2.0 Small model and an experimental streaming mode). Depth Anything 3 and FlashDepth target long or streaming video. VRAM is the main limit: DepthCrafter needs about 26 GB at full resolution but about 9 GB at 512x256, while Video Depth Anything Small needs about 7 GB. Licences are split, with Base/Large and DepthCrafter restricted. Fine structures such as trees and very long clips remain weak points.

## What's still missing

No small, permissively licensed model that is both real-time and fully consistent on long clips; metric video depth at under 8 GB is limited to Video Depth Anything Small.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Depth Anything 3 (streaming mode)](#depth-anything-3-streaming-mode) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 for Small, Base, Metric and Mono; CC BY-NC 4.0 for Large, Giant and Nested | active |
| [DepthCrafter](#depthcrafter) | neural-model | 9 GB | ≤16 GB | nvidia | Tencent custom licence (HF tag 'other'); business use by contacting the authors | maintained |
| [FlashDepth](#flashdepth) | neural-model | 4.9 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [Video Depth Anything (Base and Large)](#video-depth-anything-base-and-large) | neural-model | 16 GB | ≤16 GB | nvidia, apple | CC-BY-NC-4.0 (non-commercial); commercial use by contacting the authors | maintained |
| [Video Depth Anything (Small)](#video-depth-anything-small) | neural-model | 7 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | maintained |

## Entries

### Depth Anything 3 (streaming mode)

**neural-model** · by ByteDance Seed · 0.08B (Small) to 1.4B (Nested-Giant-Large) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 for Small, Base, Metric and Mono; CC BY-NC 4.0 for Large, Giant and Nested · released 2025 · active

- **What it does:** Spatially consistent depth and camera pose from any number of views; the DA3-Streaming sliding-window mode handles ultra-long video with under 12 GB.
- **Good at:** Multi-view-consistent depth plus poses in one model; Apache-2.0 small models.
- **Weak at:** Large and Giant weights are non-commercial; older GPUs without XFormers support have problems.
- **What people say:** One question asks how the DA3-Streaming mode performs compared with standard Depth Anything 3. A GitHub report describes many artifacts in depth maps and almost empty point clouds from multi-view reconstruction.
- **Links:** [Repo](https://github.com/ByteDance-Seed/Depth-Anything-3)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47931280) · [2](https://github.com/ByteDance-Seed/Depth-Anything-3/issues/22)
- **Popularity:** 6,771 GitHub stars · licence on record: Apache-2.0

### DepthCrafter

**neural-model** · by Tencent ARC · video-diffusion scale (~1.5B class) params · needs about 9 GB of memory (estimate) · runs on nvidia · licence: Tencent custom licence (HF tag 'other'); business use by contacting the authors · released 2024-09 · maintained

- **What it does:** Generates temporally consistent long depth sequences for open-world videos with a video diffusion model, without camera poses or optical flow. ComfyUI nodes, Nuke plugin and EXR output exist.
- **Good at:** Fine detail and consistent depth on varied footage; popular in VFX and ComfyUI workflows.
- **Weak at:** About 26 GB at 1024x576 (about 2 fps on an A100) but about 9 GB at 512x256; long clips need windowing (issue on over 110 frames); 16 GB laptop GPU out-of-memory reports.
- **What people say:** Issue titles show memory management is the open request; a user on a 16 GB RTX 4090 laptop hit out-of-memory, and others ask how to run clips beyond 110 frames.
- **Links:** [Hugging Face](https://huggingface.co/tencent/DepthCrafter) · [Repo](https://github.com/Tencent/DepthCrafter)
- **Discussion:** [1](https://github.com/Tencent/DepthCrafter/issues/10) · [2](https://github.com/Tencent/DepthCrafter/issues/18) · [3](https://github.com/Tencent/DepthCrafter/issues/56)
- **Popularity:** 1,601 GitHub stars · 124 Hugging Face likes · 5,305 recent downloads · licence on record: other

### FlashDepth

**neural-model** · by Eyeline Labs · not stated params · needs about 4.9 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025 · maintained

- **What it does:** ICCV 2025 model aimed at real-time streaming video depth at high resolution.
- **Good at:** Streaming-oriented design with a permissive licence.
- **Weak at:** Not verified beyond the repo description; resource needs not checked.
- **What people say:** One commenter points to it as a depth model that can do much the same, used for real-time visualisation rather than production-quality output.
- **Links:** [Repo](https://github.com/Eyeline-Labs/FlashDepth)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50253506)
- **Popularity:** 409 GitHub stars · licence on record: Apache-2.0

### Video Depth Anything (Base and Large)

**neural-model** · by ByteDance / Depth Anything team · 113.1M (Base), 381.8M (Large) params · needs about 16 GB of memory (estimate) · runs on nvidia, apple · licence: CC-BY-NC-4.0 (non-commercial); commercial use by contacting the authors · released 2025-01 · maintained

- **What it does:** Larger Video Depth Anything checkpoints, with relative and metric variants (metric trained on Virtual KITTI and IRS).
- **Good at:** Best temporal consistency and detail in the family.
- **Weak at:** Non-commercial; README measures about 23.6 GB at fp16 for Large at a 32-frame window, so Large needs shorter windows or offload to fit 16 GB; Base figure not published.
- **What people say:** People raised the Base/Large licence question early; low-VRAM users ask for CPU offload.
- **Links:** [Hugging Face](https://huggingface.co/depth-anything/Video-Depth-Anything-Large) · [Repo](https://github.com/DepthAnything/Video-Depth-Anything)
- **Discussion:** [1](https://github.com/DepthAnything/Video-Depth-Anything/issues/19) · [2](https://github.com/DepthAnything/Video-Depth-Anything/issues/37)
- **Popularity:** 2,374 GitHub stars · 11 Hugging Face likes · licence on record: cc-by-nc-4.0

### Video Depth Anything (Small)

**neural-model** · by ByteDance / Depth Anything team · 28.4M params · needs about 7 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2025-01 · maintained

- **What it does:** Depth Anything V2 backbone plus a spatio-temporal head, giving consistent depth over super-long videos; relative and metric versions, with an experimental training-free streaming mode.
- **Good at:** Small, permissive, and consistent over time; README reports about 7 GB VRAM at 32 frames of 518 px; MLX, LiteRT and ONNX ports exist on the Hub.
- **Weak at:** Streaming mode loses accuracy versus offline; fine structures such as trees show artefacts; long clips reported to stop after a few seconds on some setups.
- **What people say:** Issue titles: people ask for real-time processing, CPU-offload for 6-8 GB cards like an RTX 2060, metric depth, and stereo 3D output; one open issue says estimation only works for a few seconds.
- **Links:** [Hugging Face](https://huggingface.co/depth-anything/Video-Depth-Anything-Small) · [Repo](https://github.com/DepthAnything/Video-Depth-Anything)
- **Discussion:** [1](https://github.com/DepthAnything/Video-Depth-Anything/issues/3) · [2](https://github.com/DepthAnything/Video-Depth-Anything/issues/16) · [3](https://github.com/DepthAnything/Video-Depth-Anything/issues/92)
- **Popularity:** 2,374 GitHub stars · 12 Hugging Face likes · licence on record: apache-2.0

## Where to watch

- DepthAnything and ByteDance-Seed GitHub orgs
- Tencent ARC
- r/StableDiffusion and r/comfyui for DepthCrafter workflows
- mlx-community on the Hub
