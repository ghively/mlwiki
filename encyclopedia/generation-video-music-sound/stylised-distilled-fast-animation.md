# Stylised / distilled fast animation

*Family: [Generation: video, music & sound](README.md) · 8 entries · maturity: moving-fast · researched 2026-12-02*

Fast few-step video generators and style-specific animation models: distilled copies of big video models, SD-based motion modules and anime specialists that turn minutes into seconds.

**Uses:** fast preview renders; anime and illustration loops; game and VTuber assets; cutting 40-step 14B jobs to 4 steps

## State of play

Speed is now delivered by distillation LoRAs (LightX2V 4-step for Wan2.2, DMAD and Turbo for MiniMax-H3, 8-step distilled LTX-2.3) rather than separate small models, and Wan2GP ships them as accelerator profiles. The older SD1.5-based AnimateDiff family (Lightning, LCM) survives for stylised loops on 6-8 GB cards. Anime and cartoon specialists (Index-AniSora, ToonCrafter) fill style gaps general models blur. Problems are over-smoothed 4-step output, base-version lock-in and licence inheritance from restricted bases.

## What's still missing

No open distilled model yet gives hand-drawn (non-CG) animation with consistent line art over many seconds; most anime tooling is Wan or SD1.5 LoRAs.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AnimateDiff-Lightning](#animatediff-lightning) | neural-model | 6 GB | ≤16 GB | nvidia, apple, amd | CreativeML OpenRAIL-M | maintained |
| [FastWan / FastVideo](#fastwan--fastvideo) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [Index-AniSora](#index-anisora) | neural-model | 12 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [LightX2V Wan2.2 distill LoRAs and engine](#lightx2v-wan22-distill-loras-and-engine) | neural-model | 12 GB | ≤16 GB | nvidia, amd | Apache-2.0 | active |
| [MiniMax-H3 Turbo, DMAD and pi-H3 few-step LoRAs](#minimax-h3-turbo-dmad-and-pi-h3-few-step-loras) | neural-model | 14 GB | ≤16 GB | nvidia, apple, amd | MiniMax H3 Community License (inherits base-model terms) | active |
| [AnimateDiff](#animatediff) | neural-model | 6 GB | ≤16 GB | nvidia, apple, amd | Apache-2.0 | stale |
| [AnimateLCM](#animatelcm) | neural-model | 6 GB | ≤16 GB | nvidia, apple | MIT (code); model card has no declared licence | stale |
| [ToonCrafter](#tooncrafter) | neural-model | 16 GB | ≤16 GB | nvidia | Apache-2.0 | stale |

## Entries

### AnimateDiff-Lightning

**neural-model** · by ByteDance · motion adapter (about 0.45B) on SD1.5 params · needs about 6 GB of memory (estimate) · runs on nvidia, apple, amd · licence: CreativeML OpenRAIL-M · released 2024-03 · maintained

- **What it does:** A cross-model distilled motion module for Stable Diffusion 1.5 that produces animated clips in 1, 2, 4 or 8 steps, so any SD1.5 anime or illustration checkpoint can be animated in seconds.
- **Good at:** Very fast, tiny, works with thousands of existing SD1.5 style checkpoints and LoRAs, ideal for stylised loops and GIF-like animation.
- **Weak at:** Short 16-frame 512px loops with limited motion; SD1.5-era look; no real prompt-level camera control.
- **What people say:** The only comment given lists AnimateDiff-Lightning, released in March, as one of the trending open video models on Hugging Face, with heavy download counts compared with newer rivals like Mochi 1 and CogVideoX-5B. It says nothing about output quality or how people use it.
- **Links:** [Hugging Face](https://huggingface.co/ByteDance/AnimateDiff-Lightning)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42368898)
- **Popularity:** 1,012 Hugging Face likes · 81,753 recent downloads · licence on record: creativeml-openrail-m

### FastWan / FastVideo

**neural-model** · by Hao AI Lab (UCSD) · 1.3B and 5B Wan derivatives params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-08 · active

- **What it does:** Sparse-distilled Wan models (FastWan2.1-1.3B, FastWan2.2-TI2V-5B) trained with video sparse attention and DMD so 480-720p clips take a few denoising steps; the FastVideo repo also hosts training recipes.
- **Good at:** Few-step generation with an Apache licence and diffusers format; clear distillation recipe to reuse.
- **Weak at:** Distillation code is demanding (multi-GPU); bugs appear for custom distills (an issue about noise-only output with Wan2.1).
- **What people say:** The FastWan2.2-TI2V-5B diffusers checkpoint has 130k+ downloads; the repo's own issue tracker shows training problems for people distilling their own models.
- **Links:** [Hugging Face](https://huggingface.co/FastVideo/FastWan2.2-TI2V-5B-FullAttn-Diffusers) · [Repo](https://github.com/hao-ai-lab/FastVideo)
- **Discussion:** [1](https://github.com/hao-ai-lab/FastVideo/issues/503)
- **Popularity:** 4,868 GitHub stars · 76 Hugging Face likes · 129,947 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “This approach jointly integrates DMD and VSA in a single training process, combining the benefits of both distillation to shorten diffusion steps and sparse attention to reduce attention computations, enabling even faster video generation.” [source](https://huggingface.co/FastVideo/FastWan2.2-TI2V-5B-FullAttn-Diffusers)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44791968)

### Index-AniSora

**neural-model** · by Bilibili (Index team) · 5B and 14B (Wan2.1-based) variants params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-05 · maintained

- **What it does:** An anime-specialised image-to-video model family (series episodes, manga adaptations, VTuber, PV) with a 5B diffusers build and a 14B Wan2.1-based version with fp8 and GGUF conversions.
- **Good at:** Flat-shaded anime motion and style that general models blur; IJCAI'25 paper; works at 480p on mid-range GPUs with GGUF.
- **Weak at:** Anime only; the headline releases are 2025 and the HF activity is mostly community conversions.
- **What people say:** The only substantive comment notes that a 5B diffusers-format build of Index-AniSora exists, made by Disty of SD.Next, and that SD.Next's dev branch already supports it. Another comment just links the official Hugging Face release, so there are no real opinions on output quality or comparisons yet.
- **Links:** [Hugging Face](https://huggingface.co/IndexTeam/Index-anisora) · [Paper](http://arxiv.org/abs/2412.10255)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44019326) · [2](https://news.ycombinator.com/item?id=44018003)
- **Popularity:** 230 Hugging Face likes · 4 recent downloads · licence on record: apache-2.0

### LightX2V Wan2.2 distill LoRAs and engine

**neural-model** · by ModelTC / LightX2V team · LoRA (about 0.5-1B) plus inference framework params · needs about 12 GB of memory (estimate) · runs on nvidia, amd · licence: Apache-2.0 · released 2025-10 · active

- **What it does:** 4-step distilled LoRAs for Wan2.2 (and now MiniMax-H3 Turbo) paired with the LightX2V inference framework with quantisation and sparse attention, turning 40-step 14B generation into 4 steps.
- **Good at:** Order-of-magnitude speed-up with small quality loss; plugs into ComfyUI, Wan2GP and diffusers; covers T2V, I2V, S2V and H3.
- **Weak at:** LoRAs are tied to specific base versions; quality can look over-smoothed or oversaturated at 4 steps; many sibling variants cause confusion.
- **Research note (no link, unverified):** The Wan2.2 Lightning/Distill LoRAs are among the most downloaded Wan add-ons on the Hub, and Wan2GP bundles them as 'accelerator profiles'.
- **Links:** [Hugging Face](https://huggingface.co/lightx2v/Wan2.2-Distill-Loras) · [Repo](https://github.com/ModelTC/LightX2V) · [Home](https://huggingface.co/lightx2v/Wan2.2-Lightning)
- **Family** (as declared on Hugging Face): adapter on [Wan-AI/Wan2.2-I2V-A14B](https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B)
- **Popularity:** 3,048 GitHub stars · 296 Hugging Face likes · 144,357 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/ModelTC/LightX2V/pull/1152)

### MiniMax-H3 Turbo, DMAD and pi-H3 few-step LoRAs

**neural-model** · by LightX2V / Zhengming Yu et al. / community · LoRA on 33B base params · needs about 14 GB of memory (estimate) · runs on nvidia, apple, amd · licence: MiniMax H3 Community License (inherits base-model terms) · released 2026-08 · active

- **What it does:** Few-step (2, 4 or 8 step) distillations of MiniMax-H3, including LightX2V Turbo, DMAD distribution-matching adversarial distillation and the 'pi-H3 DWD' variant that skips the VAE decoder.
- **Good at:** Bring 33B-class audio-video generation to about 4-8 steps; included as accelerator profiles in Wan2GP.
- **Weak at:** Inherit the base model's region-limited licence; many overlapping versions (v1.0 to v1.3, 4 vs 8 step); flicker issues for some full-size checkpoints.
- **What people say:** Wan2GP's changelog treats the 8-step Lightx2v fusion LoRA as the recommended default and keeps adding variants.
- **Links:** [Hugging Face](https://huggingface.co/lightx2v/Minimax-h3-Turbo) · [Paper](https://arxiv.org/abs/2610.02188) · [Home](https://huggingface.co/ZhengmingYu/DMAD)
- **Family** (as declared on Hugging Face): adapter on [MiniMax-H3 (pruned, quantised)](../generation-video-music-sound/text-to-video.md#minimax-h3-pruned-quantised)
- **Discussion:** [1](https://github.com/MiniMax-AI/MiniMax-H3/issues/85)
- **Popularity:** 1,216 Hugging Face likes · 1,859,344 recent downloads · licence on record: other

### AnimateDiff

**neural-model** · by Shanghai AI Lab / CUHK (guoyww) · motion modules (about 0.45B) on SD1.5/SDXL params · needs about 6 GB of memory (estimate) · runs on nvidia, apple, amd · licence: Apache-2.0 · released 2023-07 · stale

- **What it does:** The original plug-and-play motion module that turns any personalised Stable Diffusion image model into a video generator; the base of the A1111/ComfyUI animation scene.
- **Good at:** Reuse of existing LoRAs and checkpoints, ControlNet and IP-Adapter support, cheap on 6-8 GB cards.
- **Weak at:** Short clips, flicker, weak temporal consistency compared with DiT video models; repo not updated since mid 2024.
- **What people say:** GitHub issues show many errors for SDXL and web-UI integration; the community kept it alive via ComfyUI and A1111 extensions.
- **Links:** [Hugging Face](https://huggingface.co/guoyww/animatediff) · [Repo](https://github.com/guoyww/AnimateDiff)
- **Discussion:** [1](https://github.com/guoyww/AnimateDiff/issues/198)
- **Popularity:** 12,307 GitHub stars · 1,017 Hugging Face likes · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/guoyww/AnimateDiff/issues/103) · [2](https://github.com/guoyww/AnimateDiff/issues/116) · [3](https://github.com/guoyww/AnimateDiff/issues/294) · [4](https://news.ycombinator.com/item?id=42368898) · [5](https://news.ycombinator.com/item?id=41256850)

### AnimateLCM

**neural-model** · by G-U-N (Fu-Yun Wang) and collaborators · motion adapter on SD1.5; SVD and I2V variants params · needs about 6 GB of memory (estimate) · runs on nvidia, apple · licence: MIT (code); model card has no declared licence · released 2024-02 · stale

- **What it does:** Applies latent consistency distillation to AnimateDiff so personalised-style video needs only 2-4 steps, with AnimateLCM-SVD-xt and I2V variants.
- **Good at:** Four-step stylised animation and fast I2V from SVD on small GPUs.
- **Weak at:** Same 16-frame limits and SD1.5 look; updates stopped in 2024.
- **What people say:** AnimateDiff users asked for LCM sampler support early in 2023-24 and the AnimateLCM adaptor is the usual answer.
- **Links:** [Hugging Face](https://huggingface.co/wangfuyun/AnimateLCM) · [Repo](https://github.com/G-U-N/AnimateLCM)
- **Discussion:** [1](https://github.com/guoyww/AnimateDiff/issues/198)
- **Popularity:** 658 GitHub stars · 353 Hugging Face likes · 18,213 recent downloads · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/G-U-N/AnimateLCM/issues/22) · [2](https://github.com/G-U-N/AnimateLCM/issues/24)

### ToonCrafter

**neural-model** · by Tencent ARC / CUHK (Doubiiu) · about 10 GB checkpoint (DynamiCrafter-based) params · needs about 16 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-05 · stale

- **What it does:** A generative cartoon interpolation model that fills in the motion between two keyframes (with optional sketch guidance) for 2D animation workflows.
- **Good at:** Hand-drawn style in-betweening that classic flow interpolation cannot do (big motion, occlusion).
- **Weak at:** 512x320-class output, memory-hungry (users report 24-27 GB at first), slow, no updates since March 2025.
- **What people say:** A GitHub thread asked about VRAM: replies said it required 27 GB at release, one user ran it on 24 GB with crashes, another needed 12 minutes on a 4060 Ti 16 GB through a Windows fork.
- **Links:** [Hugging Face](https://huggingface.co/Doubiiu/ToonCrafter) · [Repo](https://github.com/Doubiiu/ToonCrafter)
- **Discussion:** [1](https://github.com/Doubiiu/ToonCrafter/issues/2) · [2](https://github.com/Doubiiu/ToonCrafter/issues/28)
- **Popularity:** 6,079 GitHub stars · 210 Hugging Face likes · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “ToonCrafter (512x320) is a video diffusion model that takes in two still images as conditioning images and text prompt describing dynamics, and generates interpolation videos from them.” [source](https://huggingface.co/Doubiiu/ToonCrafter)
- **Discussions that name it:** [1](https://github.com/Doubiiu/ToonCrafter/issues/41) · [2](https://github.com/Doubiiu/ToonCrafter/issues/3)

## Where to watch

- github.com/ModelTC/LightX2V
- github.com/hao-ai-lab/FastVideo
- huggingface.co/lightx2v
- r/StableDiffusion (anime video threads)
- Wan2GP changelog
