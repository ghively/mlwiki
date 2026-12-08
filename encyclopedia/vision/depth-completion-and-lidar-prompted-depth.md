# Depth completion and LiDAR-prompted depth

*Family: [Vision](README.md) · 5 entries · maturity: moving-fast · researched 2026-12-02*

Fills in or upsamples a sparse or low-resolution depth measurement (LiDAR, ToF, SfM points) into a dense, sharp depth map guided by the RGB image.

**Uses:** Upsampling iPhone/iPad LiDAR to 4K depth; Turning sparse SLAM or SfM points into dense depth; Depth supervision for splat/NeRF training; Dense depth from automotive LiDAR scans

## State of play

The field moved from dataset-specific networks trained on KITTI/NYU to foundation-model-based methods that generalise to unseen sensors. Prompt Depth Anything feeds a low-res depth map as a prompt into a Depth Anything backbone and gives sharp metric depth; Marigold-DC does it with no training by guiding a diffusion model at test time; OMNI-DC trains one model for many sparsity patterns. Small and permissive options exist (PromptDA ViT-S, 25M, Apache-2.0). Open problems are vehicle-LiDAR checkpoints, long range, and speed for real-time use.

## What's still missing

Few open checkpoints for outdoor vehicle LiDAR beyond research code; no ready-made real-time small model for mobile ToF depth; PromptDA++ is announced but not released.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Classical guided depth densification (bilateral/guided filters, IP-Basic style)](#classical-guided-depth-densification-bilateralguided-filters-ip-basic-style) | classical-method | 1 GB | ≤16 GB | cpu, phone | varies by implementation (OpenCV Apache-2.0) | maintained |
| [Marigold-DC](#marigold-dc) | neural-model | 8 GB | ≤16 GB | nvidia | Code Apache-2.0 (Marigold depth weights are OpenRAIL++) | maintained |
| [OMNI-DC](#omni-dc) | neural-model | ? | ? | nvidia | BSD-3-Clause | maintained |
| [Prompt Depth Anything (ViT-L)](#prompt-depth-anything-vit-l) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [Prompt Depth Anything (ViT-S and Transparent)](#prompt-depth-anything-vit-s-and-transparent) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |

## Entries

### Classical guided depth densification (bilateral/guided filters, IP-Basic style)

**classical-method** · by community · needs about 1 GB of memory (estimate) · runs on cpu, phone · licence: varies by implementation (OpenCV Apache-2.0) · released 2018 · maintained

- **What it does:** Morphological dilation, hole filling and RGB-guided or joint-bilateral filtering turn sparse LiDAR returns into a dense map with no weights.
- **Good at:** Runs anywhere in milliseconds; a fair baseline that is still competitive on dense 64-beam LiDAR.
- **Weak at:** Cannot recover fine structure or large gaps; no metric scene understanding.
- **Research note (no link, unverified):** Typically used as a baseline or pre-processing step before learned models.
- **Links:** [Repo](https://github.com/opencv/opencv)
- **Popularity:** 91,819 GitHub stars · licence on record: Apache-2.0

### Marigold-DC

**neural-model** · by ETH Zurich PRS (prs-eth) · ~0.87B (Marigold depth backbone, no extra training) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Code Apache-2.0 (Marigold depth weights are OpenRAIL++) · released 2024-12 · maintained

- **What it does:** Zero-shot depth completion: guides Marigold's diffusion denoising with sparse measurements through test-time optimisation, so nothing is trained.
- **Good at:** Works with very sparse and odd input patterns on unseen data; fine edge detail from the diffusion prior.
- **Weak at:** Slow: README reports about 3.7-18 seconds per image on an A100 depending on bf16, tiny VAE and compile options.
- **What people say:** Users ask how the baselines were adapted for depth completion and report unexpected point clouds and strange artifacts on KITTI-DC, even though quantitative results match the paper. One asks for the ScanNet evaluation splits.
- **Links:** [Repo](https://github.com/prs-eth/Marigold-DC)
- **Discussion:** [1](https://github.com/prs-eth/Marigold-DC/issues/11) · [2](https://github.com/prs-eth/Marigold-DC/issues/2) · [3](https://github.com/prs-eth/Marigold-DC/issues/3) · [4](https://github.com/prs-eth/Marigold-DC/issues/15)
- **Popularity:** 273 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Depth completion upgrades sparse depth measurements into dense depth maps, guided by a conventional image.” [source](https://github.com/prs-eth/Marigold-DC)

### OMNI-DC

**neural-model** · by Princeton Vision & Learning Lab · not stated params · memory need unknown · runs on nvidia · licence: BSD-3-Clause · released 2024-11 · maintained

- **What it does:** Depth completion trained to handle many LiDAR scan patterns, keypoint sparsity levels and noise; v1.1 adds a Depth Anything V2 prior.
- **Good at:** Robust across sensors and sparsity patterns; can regularise Gaussian splatting or densify LiDAR maps.
- **Weak at:** Old environment pins (Python 3.8, PyTorch 1.10, CUDA 11.3, Apex); v1.1 is not uniformly better than v1.0; training needs very large GPUs.
- **Research note (no link, unverified):** Little forum discussion; README is candid that v1.1 needs a separate Depth Anything V2 checkpoint and has patchy regressions.
- **Links:** [Repo](https://github.com/princeton-vl/OMNI-DC)
- **Popularity:** 134 GitHub stars · licence on record: BSD-3-Clause

### Prompt Depth Anything (ViT-L)

**neural-model** · by Depth Anything team (ByteDance / HKU et al.) · 340M params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2024-12 · maintained

- **What it does:** Uses a low-resolution depth map (e.g. 192x256 ARKit LiDAR) as a prompt next to the RGB image and outputs a sharp metric depth map at image resolution (project claims up to 4K).
- **Good at:** Sharp edges and metric accuracy from phone LiDAR; also useful for transparent objects with the dedicated checkpoint.
- **Weak at:** Only the Large model was benchmarked; no checkpoint for vehicle LiDAR yet; training code and datasets were still being requested in the issue tracker; the HF demo has been reported down several times.
- **What people say:** Issue titles show demand for vehicle-LiDAR and Waymo checkpoints, for running it on an iPhone, and for real-time resolutions; ARKit LiDAR beyond about 5 m is a recurring question.
- **Links:** [Hugging Face](https://huggingface.co/depth-anything/prompt-depth-anything-vitl-hf) · [Repo](https://github.com/DepthAnything/PromptDA)
- **Discussion:** [1](https://github.com/DepthAnything/PromptDA/issues/42) · [2](https://github.com/DepthAnything/PromptDA/issues/31) · [3](https://github.com/DepthAnything/PromptDA/issues/38)
- **Popularity:** 1,191 GitHub stars · 4 Hugging Face likes · 1,060 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Prompt Depth Anything benefits downstream applications, including 3D reconstruction and generalized robotic grasping.” [source](https://huggingface.co/depth-anything/prompt-depth-anything-vitl-hf)

### Prompt Depth Anything (ViT-S and Transparent)

**neural-model** · by Depth Anything team · 25.1M params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2024-12 · maintained

- **What it does:** Small version of Prompt Depth Anything; a 'Transparent' checkpoint was fine-tuned on the HAMMER dataset for glass and other transparent objects.
- **Good at:** Tiny, permissive and fast enough to try on modest hardware.
- **Weak at:** Not benchmarked in the paper; lower capacity than ViT-L.
- **What people say:** A user reported suboptimal scene reconstruction results when applying the method to Waymo street scenes.
- **Links:** [Hugging Face](https://huggingface.co/depth-anything/prompt-depth-anything-vits-hf) · [Repo](https://github.com/DepthAnything/PromptDA)
- **Discussion:** [1](https://github.com/DepthAnything/PromptDA/issues/8)
- **Popularity:** 1,191 GitHub stars · 6 Hugging Face likes · 999 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Prompt Depth Anything benefits downstream applications, including 3D reconstruction and generalized robotic grasping.” [source](https://huggingface.co/depth-anything/prompt-depth-anything-vits-hf)

## Where to watch

- DepthAnything/PromptDA
- prs-eth
- princeton-vl
- KITTI depth completion and NYU sparse-to-dense follow-up papers
- r/computervision
