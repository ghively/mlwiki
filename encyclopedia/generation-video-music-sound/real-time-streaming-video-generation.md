# Real-time / streaming video generation

*Family: [Generation: video, music & sound](README.md) · 8 entries · maturity: early · researched 2026-12-02*

Generates frames continuously as you watch (or play) with autoregressive few-step models, KV caches and 1-2 step distillations instead of rendering a clip then showing it.

**Uses:** interactive world models and game prototypes; live visuals and VJ tools; streaming avatars; low-latency previews

## State of play

Self-Forcing (1.3B, Apache) set the template in 2025, and 2026 brought LongLive 2.0 (5B), Matrix-Game 2.0/3.0/4.0, Overworld's Waypoint-1.5 (1B) with a local client and Apple's FastFrames-S. Real-time here usually means an RTX 4090/5090-class GPU at 480p, with quantised builds enabling RTX 30/40 cards at lower rates. Krea Realtime 14B and Hallo-Live need 32 GB or datacentre GPUs and are out of scope. Open problems are long-horizon memory (scenes morph), drift, and that most fast paths are Blackwell/CUDA only.

## What's still missing

No open streaming generator keeps scenes coherent beyond seconds on a 16 GB card; 14B real-time models (Krea Realtime) need 32 GB-class GPUs; no AMD/Apple real-time path found.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [FastFrames-S (and LingBot camera control)](#fastframes-s-and-lingbot-camera-control) | neural-model | 10 GB | ≤16 GB | nvidia | Apple AMLR licence (research use; non-commercial) | active |
| [LongLive 2.0 (and 1.3B)](#longlive-20-and-13b) | neural-model | 12 GB | ≤16 GB | nvidia | Apache-2.0 (code); 5B checkpoint licence 'other' | active |
| [Matrix-Game 2.0](#matrix-game-20) | neural-model | 8 GB | ≤16 GB | nvidia | MIT | maintained |
| [Matrix-Game 3.0 / 4.0](#matrix-game-30--40) | neural-model | 16 GB | ≤16 GB | nvidia | Apache-2.0 (3.0 card); MIT (repo) | active |
| [Self-Forcing](#self-forcing) | neural-model | 12 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [Waypoint-1.5 (1B)](#waypoint-15-1b) | neural-model | 12 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [CausVid](#causvid) | neural-model | 12 GB | ≤16 GB | nvidia | CC-BY-NC-4.0 (HF checkpoints; code NOASSERTION) | superseded |
| [StreamDiffusion](#streamdiffusion) | library | 8 GB | ≤16 GB | nvidia | Apache-2.0 | stale |

## Entries

### FastFrames-S (and LingBot camera control)

**neural-model** · by Apple ML Research · 1.3B (FastFrames-L is 14B) params · needs about 10 GB of memory (estimate) · runs on nvidia · licence: Apple AMLR licence (research use; non-commercial) · released 2026-11 · active

- **What it does:** Two-step autoregressive video diffusion models distilled from Wan2.1 that reach interactive latency at 480p, plus an optimised LingBot 1.3B for camera-controlled interaction.
- **Good at:** Interactive-latency T2V and camera control from a small 1.3B model; training recipe published (arXiv 2611.23226).
- **Weak at:** Research licence (Apple AMLR; code under Apple Sample Code License, LingBot parts CC BY-NC-SA 4.0), CUDA-only; the 14B FastFrames-L is shown on 8 GPUs and is too large for 16 GB.
- **Research note (no link, unverified):** Very new; downloads are minimal but it has hundreds of likes; no forum threads found.
- **Links:** [Hugging Face](https://huggingface.co/apple/FastFrames-L) · [Paper](https://arxiv.org/abs/2611.23226) · [Home](https://huggingface.co/apple/FastFrames-S)
- **Family** (as declared on Hugging Face): fine-tuned from [Wan-AI/Wan2.1-T2V-14B](https://huggingface.co/Wan-AI/Wan2.1-T2V-14B)
- **Popularity:** 439 Hugging Face likes · licence on record: apple-amlr

### LongLive 2.0 (and 1.3B)

**neural-model** · by NVIDIA Labs (NVlabs) / MIT Han Lab · 1.3B (v1) and 5B (v2, Wan2.2-TI2V-5B-based) params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 (code); 5B checkpoint licence 'other' · released 2026-05 · active

- **What it does:** Interactive real-time long-video generation: autoregressive Wan-based generators with DMD few-step LoRAs, prompt switching mid-stream and NVFP4 builds, aimed at RTX 5090/DGX Spark runtimes; also plug-ins for Wan2.2-5B and MiniMax-H3.
- **Good at:** Minutes-long streams with prompt changes, small 5B size, NVFP4 for Blackwell, active NVIDIA research repo.
- **Weak at:** Fast paths are Blackwell- or datacentre-oriented; 5B checkpoint licence is not plain Apache; documentation changes quickly.
- **Research note (no link, unverified):** Repository emphasises RTX 5090 and DGX Spark deployment profiles; community discussion is small so far.
- **Links:** [Hugging Face](https://huggingface.co/Efficient-Large-Model/LongLive-2.0-5B) · [Repo](https://github.com/NVlabs/LongLive) · [Paper](https://arxiv.org/abs/2605.18739)
- **Popularity:** 2,956 GitHub stars · 31 Hugging Face likes · licence on record: other
- **Discussions that name it:** [1](https://github.com/NVlabs/LongLive/issues/7) · [2](https://github.com/NVlabs/LongLive/issues/15) · [3](https://github.com/NVlabs/LongLive/issues/55) · [4](https://github.com/NVlabs/LongLive/issues/1) · [5](https://github.com/NVlabs/LongLive/pull/47)

### Matrix-Game 2.0

**neural-model** · by Skywork AI · 1.8B (Wan-derived) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2025-08 · maintained

- **What it does:** An open interactive world model: from one image plus keyboard/mouse actions it streams minute-long game-like video autoregressively with few-step distillation.
- **Good at:** Real-time interactive control, small distilled checkpoints (6.5 GB), MIT licence, game-specific variants (Temple Run style).
- **Weak at:** Frame drift and consistency over long play; scenes restricted to its data domains; not text-driven.
- **What people say:** Hacker News posted it as an open Genie-3 alternative; GitHub issues are mostly about running real-time inference and model paths.
- **Links:** [Hugging Face](https://huggingface.co/Skywork/Matrix-Game-2.0) · [Repo](https://github.com/SkyworkAI/Matrix-Game)
- **Family** (as declared on Hugging Face): fine-tuned from [Skywork/SkyReels-V2-I2V-1.3B-540P](https://huggingface.co/Skywork/SkyReels-V2-I2V-1.3B-540P)
- **Discussion:** [1](https://github.com/SkyworkAI/Matrix-Game/issues/21)
- **Popularity:** 3,022 GitHub stars · 304 Hugging Face likes · 314 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/SkyworkAI/Matrix-Game/issues/20) · [2](https://github.com/SkyworkAI/Matrix-Game/issues/46) · [3](https://github.com/SkyworkAI/Matrix-Game/issues/10) · [4](https://github.com/SkyworkAI/Matrix-Game/issues/12)

### Matrix-Game 3.0 / 4.0

**neural-model** · by Skywork AI · 5B (3.0); 4.0 unspecified params · needs about 16 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 (3.0 card); MIT (repo) · released 2026-03 · active

- **What it does:** Memory-augmented interactive world models for 720p long-horizon streaming; Matrix-Game 4.0 adds streaming neural rendering of low-poly game frames and optimised paths for RTX 5070 Ti, 5080 and 5090.
- **Good at:** Long-horizon memory, INT8/FP8 paths for consumer RTX 50-series.
- **Weak at:** Optimised paths target recent RTX 50 cards; 16 GB is the floor of those paths.
- **What people say:** Skywork's repo notes dedicated RTX 5080 and 5070 Ti inference guides, showing the 16 GB class is a target.
- **Links:** [Hugging Face](https://huggingface.co/Skywork/Matrix-Game-3.0) · [Repo](https://github.com/SkyworkAI/Matrix-Game)
- **Family** (as declared on Hugging Face): fine-tuned from [Wan2.2 TI2V-5B](../generation-video-music-sound/text-to-video.md#wan22-ti2v-5b)
- **Discussion:** [1](https://github.com/SkyworkAI/Matrix-Game/issues/21)
- **Popularity:** 3,022 GitHub stars · 135 Hugging Face likes · 221 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/SkyworkAI/Matrix-Game/issues/20) · [2](https://github.com/SkyworkAI/Matrix-Game/issues/46) · [3](https://github.com/SkyworkAI/Matrix-Game/issues/10) · [4](https://github.com/SkyworkAI/Matrix-Game/issues/12)

### Self-Forcing

**neural-model** · by Adobe / UT Austin (Xun Huang et al.) · 1.3B (Wan2.1-based autoregressive) params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-06 · maintained

- **What it does:** A training method plus 1.3B checkpoints that turn Wan2.1-1.3B into a few-step autoregressive streaming generator with a KV cache, so frames appear continuously instead of after a full clip.
- **Good at:** Streams 480p video on a single RTX 4090-class GPU; Apache licence; the template for LongLive, Krea Realtime and many derivatives; GGUF and ComfyUI ports exist.
- **Weak at:** Official repo wants a 24 GB GPU and 64 GB RAM; drift on very long rollouts; 480p; community still debates how to reproduce the ODE initialisation.
- **What people say:** Hacker News posted it as 'real-time streaming video on a single RTX 4090' and the repo's most-discussed issue is about reproducing the ODE init step; Comfy users run the 1.3B VACE-merge GGUF builds on smaller cards.
- **Links:** [Hugging Face](https://huggingface.co/gdhe17/Self-Forcing) · [Repo](https://github.com/guandeh17/Self-Forcing) · [Home](https://huggingface.co/Nichonauta/Self-Forcing2.1-T2V-1.3B-GGUF)
- **Discussion:** [1](https://github.com/guandeh17/Self-Forcing/issues/64)
- **Popularity:** 3,574 GitHub stars · 131 Hugging Face likes · 29,380 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/guandeh17/Self-Forcing/issues/50) · [2](https://github.com/guandeh17/Self-Forcing/issues/39)

### Waypoint-1.5 (1B)

**neural-model** · by Overworld · 1.2B (1.86B including components) params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** A real-time interactive video world model: give it a starting image or video plus keyboard/mouse input and it streams generated frames; ships a 720p and a 360p tier and a local desktop client (Biome, GPL-3.0).
- **Good at:** Runs locally on RTX 30 to 50 cards, Apache licence, quantised w8a8 builds, open client app.
- **Weak at:** Context memory lasts seconds, so scenes morph and blur as you move; best experience wants an RTX 5090.
- **What people say:** Hacker News users call it an open-weights Genie, report that a few seconds in the world blends into abstract sci-fi, and note that needing an RTX 5090 for the small model's real-time rates was 'not as unreasonable as I had feared'.
- **Links:** [Hugging Face](https://huggingface.co/Overworld/Waypoint-1.5-1B) · [Repo](https://github.com/Overworldai/Biome)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46733301)
- **Popularity:** 149 GitHub stars · 72 Hugging Face likes · 1,594 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/Overworldai/Biome/issues/92)

### CausVid

**neural-model** · by MIT / Adobe (Tianwei Yin et al.) · 1.3B and 14B Wan2.1 distillations params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: CC-BY-NC-4.0 (HF checkpoints; code NOASSERTION) · released 2025-03 · superseded

- **What it does:** The first distillation of a bidirectional video diffusion model into a few-step causal autoregressive generator; its Wan2.1-14B CausVid LoRA (by Kijai) became the default 4-step accelerator in ComfyUI before LightX2V.
- **Good at:** Showed the recipe for streaming generation; LoRA form is tiny and widely compatible.
- **Weak at:** Non-commercial checkpoint licence; replaced by Self-Forcing and LightX2V distills.
- **Research note (no link, unverified):** Many Wan users still mention CausVid LoRAs as the origin of 4-step workflows; most have moved to Self-Forcing/LightX2V LoRAs.
- **Links:** [Hugging Face](https://huggingface.co/tianweiy/CausVid) · [Repo](https://github.com/tianweiy/CausVid)
- **Popularity:** 1,458 GitHub stars · 65 Hugging Face likes · licence on record: cc-by-nc-4.0
- **Discussions that name it:** [1](https://github.com/tianweiy/CausVid/issues/7) · [2](https://github.com/tianweiy/CausVid/issues/18) · [3](https://github.com/tianweiy/CausVid/issues/5) · [4](https://github.com/tianweiy/CausVid/issues/44) · [5](https://github.com/tianweiy/CausVid/issues/29)

### StreamDiffusion

**library** · by Cumulo Autumn et al. · SD1.5/SDXL-Turbo class (about 1B) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2023-12 · stale

- **What it does:** A pipeline-level batching and caching scheme that makes image-diffusion models generate stylised video frames continuously (image-to-image on a webcam) at interactive rates.
- **Good at:** Real-time stylisation, live VJ/streaming use, runs on 8 GB cards.
- **Weak at:** Frame-to-frame flicker and style rather than true video model; repo untouched since December 2024.
- **Research note (no link, unverified):** Still the base of many live-art demos, but practitioners now try Self-Forcing and Waypoint for coherent output.
- **Links:** [Repo](https://github.com/cumulo-autumn/StreamDiffusion)
- **Popularity:** 10,839 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “StreamDiffusion is an innovative diffusion pipeline designed for real-time interactive generation.” [source](https://github.com/cumulo-autumn/StreamDiffusion)
- **Discussions that name it:** [1](https://github.com/cumulo-autumn/StreamDiffusion/issues/20) · [2](https://github.com/cumulo-autumn/StreamDiffusion/issues/114)

## Where to watch

- github.com/NVlabs/LongLive
- github.com/SkyworkAI/Matrix-Game
- huggingface.co/Overworld
- github.com/Overworldai/Biome
- r/StableDiffusion
