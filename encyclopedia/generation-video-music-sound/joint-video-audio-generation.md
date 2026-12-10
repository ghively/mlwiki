# Joint video + audio generation

*Family: [Generation: video, music & sound](README.md) · 8 entries · maturity: moving-fast · researched 2026-12-02*

Generates picture and matching sound (speech, effects, ambience) together in one model so lip movement and sound events line up.

**Uses:** talking characters and dialogue scenes; ads and social clips with sound; game and film previz with temp audio; music-video style content

## State of play

This became the headline category of 2026: Lightricks' LTX-2.x and MiniMax-H3 (33B, with pruned and Q4/Q2 GGUF builds) both make speech-bearing clips, and Kandinsky 6.0 Lite (3B, MIT) shows a small route. Community distillations (Turbo, DMAD) bring step counts to 4-8, and Wan2GP, ComfyUI and audio.cpp host them. Several big open models (MAGI-2 114B MoE, MOVA 32B, Ovi 11B needing 24 GB, daVinci-MagiHuman 15B) do not fit 16 GB and are excluded. Open problems: voice/identity bleed between reference subjects (reported on H3), 2K regenerate stages that are not open, and licences that exclude the US/EU/UK.

## What's still missing

No sub-16 GB open model yet matches H3/LTX-2.5 dialogue quality natively; Ovi (11B, 24 GB with fp8), MOVA (about 30B), MAGI-2 (114B) and daVinci-MagiHuman (15B) lack workable 16 GB builds; a good tiny AV model with controllable voice is missing.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [JavisDiT++](#javisdit) | neural-model | 8 GB | ≤16 GB | nvidia | MIT | active |
| [Kandinsky 6.0 Video Lite](#kandinsky-60-video-lite) | neural-model | 8 GB | ≤16 GB | nvidia | MIT | active |
| [LTX-2 19B (fp4)](#ltx-2-19b-fp4) | neural-model | 26 GB | 32 GB class | nvidia | LTX-2 community licence | active |
| [LTX-2.3](#ltx-23) | neural-model | 12 GB | ≤16 GB | nvidia, apple | LTX-2 Community License (free below USD 10M annual revenue, paid licence above; use restrictions apply) | active |
| [LTX-2.3 22B distilled (GGUF Q4_0)](#ltx-23-22b-distilled-gguf-q4_0) | neural-model | 24 GB | 32 GB class | nvidia, apple, amd | LTX-2 community licence | active |
| [LTX-2.5](#ltx-25) | neural-model | 14 GB | ≤16 GB | nvidia, apple | LTX-2 Community License (gated on Hugging Face; free below USD 10M revenue) | active |
| [MiniMax-H3](#minimax-h3) | neural-model | 14 GB | ≤16 GB | nvidia, apple, amd | MiniMax H3 Community License (royalty-free; not authorised in the US, EU, UK and South Korea; permission needed above USD 20M revenue) | active |
| [MiniMax-H3-Tiny (community pruning)](#minimax-h3-tiny-community-pruning) | neural-model | 16 GB | ≤16 GB | nvidia, apple | MiniMax H3 Community License (inherits base terms) | active |

## Entries

### JavisDiT++

**neural-model** · by JavisVerse (research group, ICLR 2026) · small (about 4-5 GB of weights) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2026-02 · active

- **What it does:** A compact joint audio-video diffusion transformer with hierarchical spatio-temporal prior synchronisation, producing temporally aligned sounding clips from text; part of the JavisVerse project with a JavisGPT companion LLM.
- **Good at:** Tiny enough to run on modest GPUs; MIT licence; focuses on audio-video sync.
- **Weak at:** Lower fidelity and shorter clips than LTX-2.x/H3; modest community; checkpoints stored as .bin shards.
- **Research note (no link, unverified):** Almost no forum chatter; downloads on the Hub are tiny; included as a research-grade small option.
- **Links:** [Hugging Face](https://huggingface.co/JavisVerse/JavisDiT-v1.0-jav) · [Paper](https://arxiv.org/pdf/2602.19163)
- **Popularity:** 2 Hugging Face likes · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “We model JAVG via joint self-attention to enable dense inter-modal interaction, with modality-specific MoE (MS-MoE) design to refine intra-modal representation.” [source](https://huggingface.co/JavisVerse/JavisDiT-v1.0-jav)

### Kandinsky 6.0 Video Lite

**neural-model** · by Kandinsky Lab (Sber) · 3B (Pro is 29B and does not fit) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2026-09 · active

- **What it does:** A 3B diffusion model that generates 5-second clips with synchronized 44 kHz audio (including lip-sync) from text or an image, with a 10-step distilled checkpoint and a plug-in 1.4B super-resolution model to reach Full HD.
- **Good at:** Small enough for 8-12 GB with diffusers CPU offload; MIT licence; audio and video in one go; matching S2V avatar and VSR models from the same lab.
- **Weak at:** Only 5-second clips; Lite quality sits below the 29B Pro; very new with few community reports.
- **Research note (no link, unverified):** The Diffusers model card advertises enable_model_cpu_offload at 480x864 and 10 steps as the default path.
- **Links:** [Hugging Face](https://huggingface.co/kandinskylab/Kandinsky-6.0-Lite-distill-5s-Diffusers) · [Home](https://huggingface.co/kandinskylab/Kandinsky-6.0-Lite-5s-Diffusers)
- **Popularity:** 34 Hugging Face likes · 2,162 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “We present Kandinsky 6.0 Video, a family of foundation diffusion models for synchronized text-to-audio-video generation, comprising Kandinsky 6.0 Video Lite (3B parameters) and Kandinsky 6.0 Video Pro (29B parameters).” “Both models generate 5-second video clips with synchronized 44 kHz audio, including lip-sync, in text-to-audio-video (T2AV) and image-to-audio-video (TI2AV) modes; a plug-in super-resolution model raises the output resolution to Full-HD (1920×1080).” [source](https://huggingface.co/kandinskylab/Kandinsky-6.0-Lite-distill-5s-Diffusers)

### LTX-2 19B (fp4)

**neural-model** · by Lightricks · 19B params · needs about 26 GB of memory (estimate) · runs on nvidia · licence: LTX-2 community licence · released 2026-01 · active

- **What it does:** Joint audio-video DiT; fp4 checkpoint 20 GB, fp8 27 GB, plus Gemma text encoder.
- **Good at:** Synchronized dialogue and sound.
- **Weak at:** fp4 wants Blackwell; tight on 24 GB.
- **What people say:** Users say the license is not open source because it restricts large companies, and some replies defend the limits. Several threads report unreliable image-to-video output, with one saying it fails most of the time and another saying it works reliably. Users share example prompts and settings, some report out-of-memory errors on high-end cards, and a request for separate VAE and vocoder files was later met by the repository.
- **Links:** [Hugging Face](https://huggingface.co/Lightricks/LTX-2)
- **Family** (as declared on Hugging Face): superseded by [LTX-2.3](../generation-video-music-sound/text-to-video.md#ltx-23)
- **Discussion:** [1](https://huggingface.co/Lightricks/LTX-2/discussions/33) · [2](https://huggingface.co/Lightricks/LTX-2/discussions/34) · [3](https://huggingface.co/Lightricks/LTX-2/discussions/6) · [4](https://huggingface.co/Lightricks/LTX-2/discussions/11)
- **Popularity:** 1,775 Hugging Face likes · 565,576 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “LTX-2 is a DiT-based audio-video foundation model designed to generate synchronized video and audio within a single model.” [source](https://huggingface.co/Lightricks/LTX-2)

### LTX-2.3

**neural-model** · by Lightricks · 22B (distilled and LoRA variants) params · needs about 12 GB of memory (estimate) · runs on nvidia, apple · licence: LTX-2 Community License (free below USD 10M annual revenue, paid licence above; use restrictions apply) · released 2026-03 · active

- **What it does:** A 22B diffusion-transformer that generates video and synchronized audio in one pass from text or an image; ships a distilled 8-step build, a distill LoRA and latent upscalers. Community GGUF builds (Q3_K_M about 10.6 GB, Q4_K_M about 14.2 GB) make it reachable on 12-16 GB cards.
- **Good at:** Fast iteration (8-step distilled), clips with sound and speech in one model, long 4K-capable clips with the upscalers, strong ComfyUI and Wan2GP support, many community fine-tunes.
- **Weak at:** Full bf16 checkpoint is 46 GB so 16 GB cards need GGUF/fp8 plus text-encoder offload; image-to-video sometimes returns a nearly frozen image; the licence is not OSI open and has revenue and competing-product limits.
- **What people say:** Users on the repo report text-to-video 'works well' while image-to-video can come back frozen unless the prompt describes a scene; a Hub thread says the latent spatial upscaler can distort faces and the first stage, so some people strip upscaling from their workflows. Community guides recommend GGUF Q4-class files for 12-16 GB and say fp8 looks better when VRAM allows.
- **Links:** [Hugging Face](https://huggingface.co/Lightricks/LTX-2.3) · [Repo](https://github.com/Lightricks/LTX-2) · [Paper](https://arxiv.org/abs/2601.03233) · [Home](https://huggingface.co/unsloth/LTX-2.3-GGUF)
- **Family** (as declared on Hugging Face): others here built on it: [Sulphur-2 (community LTX-2.3 fine-tune)](../generation-video-music-sound/text-to-video.md#sulphur-2-community-ltx-23-fine-tune), [LTX-2.3 22B (UD-Q4_K_M GGUF)](../runtimes-tooling-serving/local-diffusion-and-video-generation-runtimes-and-offload-stable-diffu.md#ltx-23-22b-ud-q4_k_m-gguf)
- **Discussion:** [1](https://github.com/Lightricks/LTX-2/issues/11) · [2](https://huggingface.co/Lightricks/LTX-2.3/discussions/41) · [3](https://news.ycombinator.com/item?id=43944974)
- **Popularity:** 10,494 GitHub stars · 2,038 Hugging Face likes · 962,451 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “LTX-2.3 is a DiT-based audio-video foundation model designed to generate synchronized video and audio within a single model.” [source](https://huggingface.co/Lightricks/LTX-2.3)
- **Discussions that name it:** [1](https://github.com/Lightricks/LTX-2/issues/250)

### LTX-2.3 22B distilled (GGUF Q4_0)

**neural-model** · by Lightricks / unsloth · 22B params · needs about 24 GB of memory (estimate) · runs on nvidia, apple, amd · licence: LTX-2 community licence · released 2026-04 · active

- **What it does:** Updated joint audio-video model; unsloth GGUF distilled Q4_0 is 12.7 GB, plus Gemma encoder and VAE.
- **Good at:** Runs in ComfyUI on 24 GB cards.
- **Weak at:** Quant quality loss; footprint estimated.
- **What people say:** Users ask what changed when the GGUF dev files were re-uploaded, and one reply says only the metadata formatting changed for the non-UD files. One thread reports glitch frames and over-bright skin texture in the UD dev GGUFs, and maintainers ask for workflows to investigate. Users ask whether the GGUF build supports image-to-video, and one shares a working workflow.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/LTX-2.3-GGUF)
- **Family** (as declared on Hugging Face): quantized from [LTX-2.3](../generation-video-music-sound/text-to-video.md#ltx-23)
- **Discussion:** [1](https://huggingface.co/unsloth/LTX-2.3-GGUF/discussions/16) · [2](https://huggingface.co/unsloth/LTX-2.3-GGUF/discussions/7) · [3](https://huggingface.co/unsloth/LTX-2.3-GGUF/discussions/6) · [4](https://huggingface.co/unsloth/LTX-2.3-GGUF/discussions/8)
- **Popularity:** 597 Hugging Face likes · 560,555 recent downloads · licence on record: other

### LTX-2.5

**neural-model** · by Lightricks · 22B (dev, distilled; Gemma-4-12B text encoder) params · needs about 14 GB of memory (estimate) · runs on nvidia, apple · licence: LTX-2 Community License (gated on Hugging Face; free below USD 10M revenue) · released 2026-07 · active

- **What it does:** The current LTX audio-video model: text, image and audio-conditioned video with synchronized sound, 22B transformer in bf16, int8 and NVFP4 builds, distilled LoRA, spatial/temporal latent upscalers and a duration head. Unsloth and other GGUF builds exist.
- **Good at:** Image-to-video with matching sound and speech, 4K-class output through the upscaler path, workable on 16 GB with int8/NVFP4 or GGUF plus text-encoder offload; huge download counts and community LoRAs.
- **Weak at:** The weights are gated; the 22B bf16 file is about 45 GB so quantised builds are required; NVFP4 needs Blackwell GPUs for speed; sources disagree on the true VRAM floor (16 GB quantised versus 32 GB).
- **What people say:** Guides say 16 GB is the quantised floor with Blackwell-only NVFP4 speedups, and NVIDIA's own quick-start recommends 540p 4-second clips for 8-16 GB cards. LTX-2 repo issues note frozen-image I2V failures that prompts can fix. Hub threads report banding in saturated areas from the bf16 VAE decode and, after an early upload, a text-encoder checkpoint that did not match the video model and gave odd prompt following.
- **Links:** [Hugging Face](https://huggingface.co/Lightricks/LTX-2.5) · [Repo](https://github.com/Lightricks/LTX-2) · [Paper](https://arxiv.org/abs/2601.03233) · [Home](https://huggingface.co/unsloth/LTX-2.5-GGUF)
- **Discussion:** [1](https://github.com/Lightricks/LTX-2/issues/11) · [2](https://huggingface.co/Lightricks/LTX-2.5/discussions/89) · [3](https://huggingface.co/Lightricks/LTX-2.5/discussions/62)
- **Popularity:** 10,494 GitHub stars · 13,853 Hugging Face likes · 3,030,400 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50666159)

### MiniMax-H3

**neural-model** · by MiniMax · 33B (pruned variants roughly 20B) params · needs about 14 GB of memory (estimate) · runs on nvidia, apple, amd · licence: MiniMax H3 Community License (royalty-free; not authorised in the US, EU, UK and South Korea; permission needed above USD 20M revenue) · released 2026-08 · active

- **What it does:** An omni-modal 33B system that makes 4-15 s video with 32 kHz stereo audio at 768p from text, first/last frames or up to 9 image, 3 video and 3 audio references. The pruned checkpoints plus Q4_K_M GGUF (11.4 GB) or Q2_K_M (6.7 GB) are what fit consumer hardware.
- **Good at:** Cinematic output with dialogue in 11 languages and reference-conditioned characters; broad tooling on day one (ComfyUI, Wan2GP, GGUF, Metal, ncnn ports).
- **Weak at:** The full 33B weights are about 42 GB even after pruning, so 12-16 GB cards depend on GGUF plus heavy offload and large system RAM; the 2K regenerate stage is not part of the open weights; slow on laptops.
- **What people say:** On Hacker News people called the samples a leap over earlier open models and argued about the region-limited licence; a MacBook user reports about an hour for a 9 s 480p clip on Q5_K_M. A Hub thread shows one user running it on 8 GB VRAM and 16 GB RAM through ComfyUI offload with a ~34 GiB working set, and the Hub is full of requests for the not-yet-released 2K regenerate weights. A ComfyUI issue says the full int8/bf16 checkpoints flicker while the pruned ones are stable.
- **Links:** [Hugging Face](https://huggingface.co/MiniMaxAI/MiniMax-H3) · [Repo](https://github.com/MiniMax-AI/MiniMax-H3) · [Home](https://huggingface.co/leejet/MiniMax-H3-GGUF)
- **Family** (as declared on Hugging Face): others here built on it: [Open-H3-Regenerate-2K](../generation-video-music-sound/video-to-video-and-video-upscaling.md#open-h3-regenerate-2k), [MiniMax-H3-Tiny (community pruning)](../generation-video-music-sound/joint-video-audio-generation.md#minimax-h3-tiny-community-pruning), [MiniMax-H3-Image](../generation-image-3d-animation/text-to-image-general.md#minimax-h3-image), [MiniMax-H3 Turbo, DMAD and pi-H3 few-step LoRAs](../generation-video-music-sound/stylised-distilled-fast-animation.md#minimax-h3-turbo-dmad-and-pi-h3-few-step-loras)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49155629) · [2](https://news.ycombinator.com/item?id=49252179) · [3](https://github.com/MiniMax-AI/MiniMax-H3/issues/85) · [4](https://huggingface.co/MiniMaxAI/MiniMax-H3/discussions/104) · [5](https://huggingface.co/MiniMaxAI/MiniMax-H3/discussions/92)
- **Popularity:** 12,432 GitHub stars · 6,729 Hugging Face likes · 5,450,856 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “It supports unified understanding of multimodal contexts composed of text, images, video, and audio, and can generate video with native stereo audio at resolutions up to 2K and durations of up to 15 seconds.” “H3\-Base encodes different modalities using their corresponding encoders or VAEs and organizes the encoded representations into a unified packed multimodal sequence\.” [source](https://huggingface.co/MiniMaxAI/MiniMax-H3)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50405264) · [2](https://github.com/MiniMax-AI/MiniMax-H3/issues/56)

### MiniMax-H3-Tiny (community pruning)

**neural-model** · by H3-Tiny project (fuyi25 and collaborators) · 14B and 17B pruned from 33B params · needs about 16 GB of memory (estimate) · runs on nvidia, apple · licence: MiniMax H3 Community License (inherits base terms) · released 2026-11 · active

- **What it does:** Structured pruning of MiniMax-H3 into 17B (T2VA, FL2VA, Ref2VA) and 14B 'OKD' (Ref2VA) checkpoints with ComfyUI single-file packaging; int8 files are 15-18 GB and need no custom node except the few-step variant.
- **Good at:** Cuts the 33B model roughly in half while keeping joint audio and video; fewer weights to offload on 16 GB cards.
- **Weak at:** Still 15-18 GB at int8, so 16 GB cards depend on offload or GGUF; very new and version churn; inherited licence limits.
- **What people say:** Download counts reached 98k within days and a GitHub issue says the full int8/bf16 checkpoints flicker while pruned ones are stable, making pruned builds the practical choice.
- **Links:** [Hugging Face](https://huggingface.co/H3-Tiny/MiniMax-H3-Tiny-ComfyUI) · [Repo](https://github.com/fuyi25/MiniMax-H3-Tiny)
- **Family** (as declared on Hugging Face): fine-tuned from [MiniMax-H3 (pruned, quantised)](../generation-video-music-sound/text-to-video.md#minimax-h3-pruned-quantised)
- **Discussion:** [1](https://github.com/MiniMax-AI/MiniMax-H3/issues/85)
- **Popularity:** 164 GitHub stars · 41 Hugging Face likes · 104,198 recent downloads · licence on record: other

## Where to watch

- github.com/Lightricks/LTX-2
- github.com/MiniMax-AI/MiniMax-H3
- huggingface.co/kandinskylab
- github.com/0xShug0/audio.cpp
- github.com/deepbeepmeep/WanGP
- Hacker News threads on H3 and LTX
