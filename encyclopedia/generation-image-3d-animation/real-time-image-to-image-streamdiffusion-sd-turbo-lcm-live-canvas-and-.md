# Real-time image-to-image (StreamDiffusion, SD-Turbo, LCM live canvas and webcam)

*Family: [Generation: image, 3D & animation](README.md) · 8 entries · maturity: moving-fast · researched 2026-12-02*

Pipelines and apps that run a distilled diffusion model fast enough (several to tens of frames per second) to restyle a webcam, screen or sketch live.

**Uses:** Live painting where a rough sketch turns into an image; Webcam restyling for streaming and VJ work; Interactive installations in TouchDesigner; Fast ideation with instant feedback

## State of play

StreamDiffusion (2023) set the pattern: stream batching, residual CFG, an input queue, TensorRT and a tiny VAE with SD-Turbo or LCM. Its repo has been quiet since late 2024, and attention moved to StreamDiffusionV2 for video, Krita AI Diffusion's live painting, and Daydream's Scope for real-time pipelines. SD-Turbo and SDXL-Turbo remain the usual engines; newer few-step models (SANA-Sprint, FLUX.2 klein, Z-Image-Turbo) are starting to make live use feasible on bigger cards. Open problems: temporal consistency, SDXL support in StreamDiffusion, Blackwell/50-series and Mac support, and virtual-camera plumbing.

## What's still missing

No maintained real-time pipeline for SDXL or FLUX-class models with temporal consistency that runs cleanly on AMD, Apple and Blackwell cards; StreamDiffusion itself is no longer updated.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Daydream Scope](#daydream-scope) | tool-app | ? | ? | nvidia | see repo (GitHub reports no standard licence) | active |
| [Krita AI Diffusion (Live Painting)](#krita-ai-diffusion-live-painting) | tool-app | 6 GB | ≤16 GB | nvidia, amd, apple, cpu | GPL-3.0 | active |
| [SD-Turbo / SDXL-Turbo as live engines](#sd-turbo--sdxl-turbo-as-live-engines) | neural-model | 4 GB | ≤16 GB | nvidia, amd, apple, cpu, phone | Stability AI community licence (non-commercial by default) | maintained |
| [stable-fast and Nunchaku (speed engines)](#stable-fast-and-nunchaku-speed-engines) | library | 4 GB | ≤16 GB | nvidia | MIT (stable-fast), Apache-2.0 (Nunchaku) | active |
| [StreamDiffusionV2](#streamdiffusionv2) | library | ? | ? | nvidia | Apache-2.0 | active |
| [Real-Time Latent Consistency Model app](#real-time-latent-consistency-model-app) | tool-app | 6 GB | ≤16 GB | nvidia, apple | Apache-2.0 | stale |
| [StreamDiffusion](#streamdiffusion) | library | 6 GB | ≤16 GB | nvidia | Apache-2.0 | stale |
| [TouchDiffusion](#touchdiffusion) | tool-app | 6 GB | ≤16 GB | nvidia | not stated | stale |

## Entries

### Daydream Scope

**tool-app** · by Daydream (Livepeer ecosystem) · memory need unknown · runs on nvidia · licence: see repo (GitHub reports no standard licence) · released 2025-10 · active

- **What it does:** A tool for running and customising real-time, interactive generative AI pipelines, including StreamDiffusionV2.
- **Good at:** Packaging real-time video models for live streaming workflows.
- **Weak at:** Licence unclear; young project.
- **Research note (no link, unverified):** Hosts StreamDiffusionV2 weights on Hugging Face; few independent reviews found.
- **Links:** [Repo](https://github.com/daydreamlive/scope)
- **Popularity:** 466 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Scope is a tool for running and customizing real-time, interactive generative AI pipelines and models.” [source](https://github.com/daydreamlive/scope)
- **Discussions that name it:** [1](https://github.com/daydreamlive/scope/pull/632)

### Krita AI Diffusion (Live Painting)

**tool-app** · by Acly · n/a (drives ComfyUI) params · needs about 6 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: GPL-3.0 · released 2023-09 · active

- **What it does:** A Krita plugin with a Live Painting mode where the canvas is reinterpreted by a few-step model as you draw, plus inpaint, outpaint and regions; supports SD1.5, SDXL, Illustrious, Flux 2 and Z-Image.
- **Good at:** The best-integrated live canvas for artists; needs at least 6 GB of NVIDIA VRAM per the README; AMD via ROCm and Apple via MPS.
- **Weak at:** CPU mode is very slow; live speed depends on picking a distilled model.
- **What people say:** Users call it a fun way to paint with Stable Diffusion models inside Krita, running against a ComfyUI backend often set up through Stability Matrix. One user advises avoiding it for commercial use, and others ask for Kontext support.
- **Links:** [Repo](https://github.com/Acly/krita-ai-diffusion)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46579560) · [2](https://news.ycombinator.com/item?id=46176039) · [3](https://news.ycombinator.com/item?id=44886958) · [4](https://news.ycombinator.com/item?id=44389535)
- **Popularity:** 10,986 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/Acly/krita-ai-diffusion/pull/639)

### SD-Turbo / SDXL-Turbo as live engines

**neural-model** · by Stability AI · 0.87B / 2.6B params · needs about 4 GB of memory (estimate) · runs on nvidia, amd, apple, cpu, phone · licence: Stability AI community licence (non-commercial by default) · released 2023-11 · maintained

- **What it does:** The single-step distilled SD 2.1 and SDXL models used by most real-time pipelines; mobile (LiteRT INT8), GGUF and Nunchaku versions exist.
- **Good at:** One-step img2img at low resolution on small GPUs, phones and even CPUs.
- **Weak at:** Fixed small resolutions and modest prompt adherence.
- **Research note (no link, unverified):** Hundreds of thousands of monthly downloads; community mobile ports appeared in 2026.
- **Links:** [Hugging Face](https://huggingface.co/stabilityai/sd-turbo)
- **Popularity:** 475 Hugging Face likes · 341,435 recent downloads

### stable-fast and Nunchaku (speed engines)

**library** · by chengzeyi / MIT HAN Lab · needs about 4 GB of memory (estimate) · runs on nvidia · licence: MIT (stable-fast), Apache-2.0 (Nunchaku) · released 2023-10 · active

- **What it does:** Inference accelerators: stable-fast compiles diffusers pipelines, while Nunchaku runs 4-bit SVDQuant versions of FLUX, Qwen-Image and SDXL-Turbo.
- **Good at:** Lowering VRAM and latency so live use is practical on 12-16 GB cards.
- **Weak at:** NVIDIA-only and fragile across CUDA/PyTorch versions.
- **What people say:** Users report it can be slower than plain diffusers for SDXL, fails to install with SD.Next, and conflicts with xformers when IP-Adapter is used. One user calls it the best optimization framework they have tested.
- **Links:** [Repo](https://github.com/chengzeyi/stable-fast) · [Home](https://github.com/mit-han-lab/nunchaku)
- **Discussion:** [1](https://github.com/chengzeyi/stable-fast/issues/81) · [2](https://github.com/chengzeyi/stable-fast/issues/16) · [3](https://github.com/chengzeyi/stable-fast/issues/119) · [4](https://github.com/chengzeyi/stable-fast/issues/49)
- **Popularity:** 1,305 GitHub stars · licence on record: MIT

### StreamDiffusionV2

**library** · by Berkeley / MIT-led team (chenfengxu714) · built on a Wan 1.3B-class video model params · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2025-07 · active

- **What it does:** A streaming video-to-video system with rolling KV cache, sink tokens and motion-aware noise control for real-time video diffusion.
- **Good at:** Temporally consistent live video restyling when compared with frame-by-frame methods.
- **Weak at:** Heavier than SD-Turbo; Blackwell GPU and Windows support questions; quality complaints against other video editors.
- **What people say:** Issues ask for evaluation code, report poor results on a handstand pixel-art prompt, and ask about RTX 50-series support.
- **Links:** [Hugging Face](https://huggingface.co/daydreamlive/StreamDiffusionV2) · [Repo](https://github.com/chenfengxu714/StreamDiffusionV2)
- **Discussion:** [1](https://github.com/chenfengxu714/StreamDiffusionV2/issues/20) · [2](https://github.com/chenfengxu714/StreamDiffusionV2/issues/23)
- **Popularity:** 602 GitHub stars · 132 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/chenfengxu714/StreamDiffusionV2/issues/10) · [2](https://github.com/chenfengxu714/StreamDiffusionV2/issues/22) · [3](https://github.com/chenfengxu714/StreamDiffusionV2/issues/21) · [4](https://news.ycombinator.com/item?id=50452373)

### Real-Time Latent Consistency Model app

**tool-app** · by radames (Hugging Face) · needs about 6 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2023-10 · stale

- **What it does:** A diffusers-based web app showing LCM and other fast pipelines with webcam and image input.
- **Good at:** Easy-to-read reference code for webcam LCM demos with ControlNet options.
- **Weak at:** Dependencies pinned to 2023 versions; macOS and virtual camera trouble.
- **What people say:** Issues are about Apple-silicon installs, OBS virtual cameras not showing up, and the webcam selector missing in a browser.
- **Links:** [Repo](https://github.com/radames/Real-Time-Latent-Consistency-Model)
- **Discussion:** [1](https://github.com/radames/Real-Time-Latent-Consistency-Model/issues/15) · [2](https://github.com/radames/Real-Time-Latent-Consistency-Model/issues/20) · [3](https://github.com/radames/Real-Time-Latent-Consistency-Model/issues/17)
- **Popularity:** 913 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/radames/Real-Time-Latent-Consistency-Model/issues/30) · [2](https://github.com/radames/Real-Time-Latent-Consistency-Model/issues/10)

### StreamDiffusion

**library** · by cumulo-autumn (Tokyo group) · n/a (pipeline around SD-Turbo / LCM) params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2023-11 · stale

- **What it does:** A pipeline-level solution for real-time interactive generation with stream batching, residual classifier-free guidance, input-output queues and optional TensorRT acceleration.
- **Good at:** Webcam and canvas img2img at interactive frame rates on a consumer NVIDIA GPU.
- **Weak at:** Repo untouched since 2024; SDXL support was a long-standing request; TensorRT builds break between versions.
- **What people say:** Highly commented issues are about adding ControlNet, TensorRT build errors, SDXL support and NaN output with SDXL VAEs.
- **Links:** [Repo](https://github.com/cumulo-autumn/StreamDiffusion)
- **Discussion:** [1](https://github.com/cumulo-autumn/StreamDiffusion/issues/132) · [2](https://github.com/cumulo-autumn/StreamDiffusion/issues/19) · [3](https://github.com/cumulo-autumn/StreamDiffusion/issues/20)
- **Popularity:** 10,839 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “StreamDiffusion is an innovative diffusion pipeline designed for real-time interactive generation.” [source](https://github.com/cumulo-autumn/StreamDiffusion)
- **Discussions that name it:** [1](https://github.com/cumulo-autumn/StreamDiffusion/issues/114) · [2](https://news.ycombinator.com/item?id=45652330)

### TouchDiffusion

**tool-app** · by olegchomp · needs about 6 GB of memory (estimate) · runs on nvidia · licence: not stated · released 2024-05 · stale

- **What it does:** A TouchDesigner implementation for real-time Stable Diffusion with StreamDiffusion-style acceleration.
- **Good at:** Live visuals inside TouchDesigner.
- **Weak at:** No updates since mid-2024.
- **Research note (no link, unverified):** Used mostly by creative-coding artists; little forum discussion found in this sweep.
- **Links:** [Repo](https://github.com/olegchomp/TouchDiffusion)
- **Popularity:** 308 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “TouchDesigner implementation for real-time Stable Diffusion interactive generation with StreamDiffusion.” [source](https://github.com/olegchomp/TouchDiffusion)
- **Discussions that name it:** [1](https://github.com/olegchomp/TouchDiffusion/issues/5) · [2](https://github.com/olegchomp/TouchDiffusion/issues/26) · [3](https://github.com/olegchomp/TouchDiffusion/issues/20) · [4](https://github.com/olegchomp/TouchDiffusion/issues/14) · [5](https://github.com/olegchomp/TouchDiffusion/issues/9)

## Where to watch

- github.com/cumulo-autumn/StreamDiffusion
- github.com/Acly/krita-ai-diffusion
- github.com/daydreamlive
- r/StableDiffusion
- r/TouchDesigner
