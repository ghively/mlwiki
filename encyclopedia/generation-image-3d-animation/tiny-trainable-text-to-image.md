# Tiny / trainable text-to-image

*Family: [Generation: image, 3D & animation](README.md) · 24 entries · maturity: moving-fast · researched 2026-12-02*

Small (roughly 0.2-2B) text-to-image models that run on phones, CPUs or 4-6 GB GPUs, or that can be trained or fine-tuned from scratch on a hobbyist or small-lab budget.

**Uses:** Phones, Raspberry Pi and laptop CPUs; Training a house-style model from scratch on a single node; Pixel-art and sprite specialists; Real-time one-step previews; Teaching and research on diffusion training

## State of play

General-purpose text-to-image below about 1B parameters is still mostly a research or hobby tier, but the 'trainable from scratch' corner is lively: AMD's Nitro-E (304M, MIT) trains in about 1.5 days on 8 MI300X, MicroDiT (1.16B) cost about US$1,900, Photoroom's PRX (1.3B) was trained entirely from scratch, and hobbyists release 166M-333M models. The other direction is compression: Prism ML's Bonsai Image squeezes FLUX.2 klein 4B to a ternary 1.2 GB transformer (4.5 GB total on CUDA), and a ternary port runs on a phone Adreno GPU. One-step distillations (SANA-Sprint 0.6B, SDXS, NitroFusion2, SD-Turbo) remain the practical route to real-time. Below about 200M parameters the results are specialist tools (pixel art, sprites) rather than general generators, and the text encoder often outweighs the denoiser.

## What's still missing

No tiny (<1B) model competes on general prompts with 4-6B models; a reported ternary SANA release could not be found on the Hub; no independent quality tests of the ternary/binary Bonsai models.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ai-toolkit and KohakuMossTrainer](#ai-toolkit-and-kohakumosstrainer) | library | 12 GB | ≤16 GB | nvidia | MIT (ai-toolkit) | active |
| [Bonsai Image (ternary / binary 4B)](#bonsai-image-ternary--binary-4b) | neural-model | 7 GB | ≤16 GB | nvidia, apple | Apache-2.0 | active |
| [Bonsai Image Ternary 4B OpenCL (Android)](#bonsai-image-ternary-4b-opencl-android) | neural-model | 6 GB | ≤16 GB | phone, npu | Apache-2.0 | active |
| [HobbyLM-image-2](#hobbylm-image-2) | neural-model | 2 GB | ≤16 GB | nvidia, apple | Apache-2.0 | active |
| [LiliPixel V1 190M](#lilipixel-v1-190m) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, amd, apple | openmdw-1.1 | active |
| [MiniT2I (B-16-MF compact)](#minit2i-b-16-mf-compact) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | active |
| [Nitro-E](#nitro-e) | neural-model | 2 GB | ≤16 GB | nvidia, amd, cpu | MIT | active |
| [Nitro-T 0.6B / 1.2B](#nitro-t-06b--12b) | neural-model | 3 GB | ≤16 GB | nvidia, amd | Apache-2.0 | maintained |
| [NitroFusion2](#nitrofusion2) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Otaku TTI 1.1](#otaku-tti-11) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, amd, apple | CC BY-NC 4.0 | active |
| [P-JiT 21K (Linum)](#p-jit-21k-linum) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 | research-only |
| [PRX (Photoroom Experimental)](#prx-photoroom-experimental) | neural-model | 4 GB | ≤16 GB | nvidia | Apache-2.0 with Gemma use restrictions | active |
| [RD Flow 64](#rd-flow-64) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, amd, apple | RD Flow 64 Model License (non-commercial; outputs yours) | active |
| [SANA 1.5 / SANA 1.6B](#sana-15--sana-16b) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 (see cards) | maintained |
| [SANA-Sprint 0.6B](#sana-sprint-06b) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 (card says research use only) | maintained |
| [SD-Turbo / SDXL-Turbo](#sd-turbo--sdxl-turbo) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, amd, apple | Stability AI community terms (card: non-commercial and commercial per licence page) | maintained |
| [SDXL-Lightning / Hyper-SD (step-distillation LoRAs)](#sdxl-lightning--hyper-sd-step-distillation-loras) | neural-model | 6 GB | ≤16 GB | nvidia, amd, apple | openrail++ (SDXL-Lightning); see Hyper-SD card | maintained |
| [SDXS-512](#sdxs-512) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | openrail++ | maintained |
| [Tessera-small](#tessera-small) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, browser | CC-BY-NC-4.0 (non-commercial) | active |
| [Meissonic](#meissonic) | neural-model | 4 GB | ≤16 GB | nvidia | Apache-2.0 | stale |
| [MicroDiT (micro_diffusion)](#microdit-micro_diffusion) | neural-model | 4 GB | ≤16 GB | nvidia | Apache-2.0 | stale |
| [miniSD / nano-SD (256 and 128 px SD fine-tunes)](#minisd--nano-sd-256-and-128-px-sd-fine-tunes) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, amd, apple | CreativeML OpenRAIL-M | stale |
| [PixArt-Sigma 0.6B (and 900M)](#pixart-sigma-06b-and-900m) | neural-model | 4 GB | ≤16 GB | cpu, nvidia, amd, apple | openrail++ | stale |
| [Segmind Vega / SSD-1B](#segmind-vega--ssd-1b) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 (Vega card) | stale |

## Entries

### ai-toolkit and KohakuMossTrainer

**library** · by ostris; KohakuBlueleaf · needs about 12 GB of memory (estimate) · runs on nvidia · licence: MIT (ai-toolkit) · released 2024 · active

- **What it does:** Training toolkits for LoRA and full fine-tuning of FLUX.2, Qwen-Image, Z-Image, MOSS and Krea 2 on one GPU; the practical route to a house-style model.
- **Good at:** Low-VRAM LoRA recipes, adapters for distilled models.
- **Weak at:** Hardware needs vary (a Krea 2 full finetune is reported at ~48 GB).
- **What people say:** Krea 2 and Anima LoRA threads use AI-Toolkit; ROCm training of MOSS on an iGPU worked but was very slow.
- **Links:** [Repo](https://github.com/ostris/ai-toolkit)
- **Discussion:** [1](https://huggingface.co/krea/Krea-2-Turbo/discussions) · [2](https://lilting.ch/en/articles/moss-image-kana-lora-evo-x2-rocm)
- **Popularity:** 12,762 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/ostris/ai-toolkit/issues/701) · [2](https://github.com/ostris/ai-toolkit/issues/953) · [3](https://github.com/ostris/ai-toolkit/issues/73) · [4](https://github.com/ostris/ai-toolkit/issues/108) · [5](https://github.com/ostris/ai-toolkit/issues/612)

### Bonsai Image (ternary / binary 4B)

**neural-model** · by Prism ML · 4B (transformer 1.21 GB packed) params · needs about 7 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2026-06 · active

- **What it does:** FLUX.2 klein 4B turned into a ternary (about 1.7 bits per weight) transformer with Qwen3-4B 4-bit encoder, 4 steps and no CFG; about 6.8 GiB peak at 1024 px on an RTX 3080; also a 1-bit binary variant and MLX 2-bit builds.
- **Good at:** Smallest klein-quality model; 6 GB-class GPUs and Macs.
- **Weak at:** Not bit-identical to klein; small text and fine detail need checking; ternary kernels not hardware-native yet.
- **What people say:** People are intrigued that it runs on small devices: one commenter got a WebGPU demo producing an image in about 7 seconds at 4 steps on an M4, and another has had some success porting it to Android. Others push back on the claim of being the first image model of its size to run directly on an iPhone, pointing to FLUX.2 klein 4B in Draw Things (8-bit or 6-bit) and SDXL as already running there. The paper's reported memory use is also noted as low, around 2 GB for the 1-bit model and a bit over 2 GB for the ternary one.
- **Links:** [Hugging Face](https://huggingface.co/prism-ml/bonsai-image-ternary-4B-gemlite-2bit)
- **Family** (as declared on Hugging Face): fine-tuned from [prism-ml/bonsai-image-ternary-4B-unpacked](https://huggingface.co/prism-ml/bonsai-image-ternary-4B-unpacked)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48356675) · [2](https://news.ycombinator.com/item?id=49073766) · [3](https://news.ycombinator.com/item?id=48350290) · [4](https://news.ycombinator.com/item?id=48347711) · [5](https://news.ycombinator.com/item?id=48347454)
- **Popularity:** 145 Hugging Face likes · 299 recent downloads · licence on record: apache-2.0

### Bonsai Image Ternary 4B OpenCL (Android)

**neural-model** · by nnopt-dev · ~4B ternary params · needs about 6 GB of memory (estimate) · runs on phone, npu · licence: Apache-2.0 · released 2026-12 · active

- **What it does:** A custom C++ OpenCL runtime that runs the Bonsai ternary model on a Snapdragon 8 Elite Adreno GPU; needs about 6 GB free RAM and 7.7 GB of weights.
- **Good at:** First sign of a >1B-class diffusion model on a phone GPU.
- **Weak at:** Verified on a single phone; full-image timing unclear.
- **Research note (no link, unverified):** Brand-new, no discussion.
- **Links:** [Hugging Face](https://huggingface.co/nnopt-dev/Bonsai-Image-Ternary-4B-OpenCL)
- **Family** (as declared on Hugging Face): fine-tuned from [prism-ml/bonsai-image-ternary-4B-unpacked](https://huggingface.co/prism-ml/bonsai-image-ternary-4B-unpacked)
- **Popularity:** 29 recent downloads · licence on record: apache-2.0

### HobbyLM-image-2

**neural-model** · by rootxhacker · 333M params · needs about 2 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** One 333M flow-matching DiT that does text-to-image, instruction editing and glyph-guided text rendering at 512/768 px.
- **Good at:** A hobbyist-scale one-in-all model.
- **Weak at:** Edits are unreliable, text only 1-3 words, small faces and hands fail.
- **Research note (no link, unverified):** New solo release; no threads.
- **Links:** [Hugging Face](https://huggingface.co/rootxhacker/HobbyLM-image-2)
- **Family** (as declared on Hugging Face): fine-tuned from [rootxhacker/HobbyLM-Image](https://huggingface.co/rootxhacker/HobbyLM-Image)
- **Popularity:** 8 Hugging Face likes · licence on record: apache-2.0

### LiliPixel V1 190M

**neural-model** · by Pinkstack · 191M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: openmdw-1.1 · released 2026-11 · active

- **What it does:** From-scratch text-to-pixel-art DiT producing 16/32/64 px RGBA sprites in about 1 GB of memory with a frozen 346M text encoder.
- **Good at:** Native tiny sprites that run on CPU.
- **Weak at:** Complex scenes fail; 64 px hallucinates, so generate 8-16 and pick.
- **Research note (no link, unverified):** A 'pixel-art' bucket model; cross-listed with the pixel-art category.
- **Links:** [Hugging Face](https://huggingface.co/Pinkstack/LiliPixel-V1-190M)
- **Popularity:** 71 Hugging Face likes · 1,083 recent downloads · licence on record: openmdw-1.1

### MiniT2I (B-16-MF compact)

**neural-model** · by lox9973 (MiniT2I port) · 0.3B pipeline (315M) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2026-11 · active

- **What it does:** Compact 512 px MeanFlow text-to-image model distilled in 4 steps, with FLAN-T5 conditioning; supported in stable-diffusion.cpp.
- **Good at:** Smallest runnable general text-to-image in sd.cpp.
- **Weak at:** Fixed 512x512, weak anatomy and text, no safety checker.
- **Research note (no link, unverified):** No discussion; appears in sd.cpp model list.
- **Links:** [Hugging Face](https://huggingface.co/lox9973/MiniT2I-B-16-MF-compact)
- **Family** (as declared on Hugging Face): fine-tuned from [MiniT2I/MiniT2I-B-16-MF-jax](https://huggingface.co/MiniT2I/MiniT2I-B-16-MF-jax)
- **Popularity:** 24 Hugging Face likes · 144 recent downloads · licence on record: mit

### Nitro-E

**neural-model** · by AMD · 304M params · needs about 2 GB of memory (estimate) · runs on nvidia, amd, cpu · licence: MIT · released 2025-11 · active

- **What it does:** Tiny E-MMDiT text-to-image model (512 px) trained from scratch in about 1.5 days on one 8x MI300X node; 20 steps base and a 4-step distilled version. Sister models Nitro-T 0.6B/1.2B and Nitro-1 distill SD and PixArt.
- **Good at:** Cheap to train and fine-tune, MIT, DC-AE latent, fits any GPU.
- **Weak at:** 512 px general quality limited; training instructions are in the repo, not the card.
- **What people say:** Users on the repo reported odd samples on A100/3090 until the AMD team fixed a bug, and others asked about ONNX export and diffusers integration; reviewers called samples 'surprisingly not bad for 300M'.
- **Links:** [Hugging Face](https://huggingface.co/amd/Nitro-E) · [Repo](https://github.com/AMD-AGI/Nitro-E)
- **Discussion:** [1](https://github.com/AMD-AGI/Nitro-E/issues/2) · [2](https://github.com/AMD-AGI/Nitro-E/issues/7)
- **Popularity:** 130 GitHub stars · 101 Hugging Face likes · 1,284 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “Nitro-E is a family of text-to-image diffusion models focused on highly efficient training.” [source](https://huggingface.co/amd/Nitro-E)
- **Discussions that name it:** [1](https://github.com/AMD-AGI/Nitro-E/issues/1) · [2](https://github.com/AMD-AGI/Nitro-E/issues/6) · [3](https://github.com/AMD-AGI/Nitro-E/issues/5)

### Nitro-T 0.6B / 1.2B

**neural-model** · by AMD · 0.6B / 1.2B params · needs about 3 GB of memory (estimate) · runs on nvidia, amd · licence: Apache-2.0 · released 2025-07 · maintained

- **What it does:** PixArt-alpha-like DiT trained from scratch in under a day on 32 MI300X with a Llama-3.2-1B text encoder; 512 px.
- **Good at:** Reproducible low-cost training recipe.
- **Weak at:** Needs diffusers 0.34+ and a separate Llama encoder; modest quality.
- **Research note (no link, unverified):** Very low download counts; mostly read as a training recipe.
- **Links:** [Hugging Face](https://huggingface.co/amd/Nitro-T-0.6B)
- **Popularity:** 6 Hugging Face likes · 172 recent downloads · licence on record: apache-2.0

### NitroFusion2

**neural-model** · by ChenDY (Chen et al.) · 6B (Z-Image-Turbo base) params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** 1-2 step adversarial distillation of Z-Image-Turbo; GGUF tiers from 2.0 GB (Q2) to 7.2 GB (Q8).
- **Good at:** One-step previews and live-prompt tools; very small GGUF.
- **Weak at:** Two-step artefacts need a de-distillation LoRA; depends on a ComfyUI bypass node.
- **What people say:** The only practitioner feedback is a complaint from someone who tried the 1-step demo on Hugging Face and could not get results that looked as good as the README images, and asked what the trick is for writing good prompts. Another comment only links to the project page and paper.
- **Links:** [Hugging Face](https://huggingface.co/ChenDY/NitroFusion2)
- **Family** (as declared on Hugging Face): quantized from [Z-Image-Turbo](../ecosystems-hubs-catalogs/modelscope.md#z-image-turbo)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42380119)
- **Popularity:** 54 Hugging Face likes · 27,363 recent downloads · licence on record: apache-2.0

### Otaku TTI 1.1

**neural-model** · by OtakuTTI · 166M UNet params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: CC BY-NC 4.0 · released 2026-11 · active

- **What it does:** Anime-only 512 px latent diffusion model trained under a 60 W laptop budget; 333 MB fp16, about 1.4 GB VRAM, 1-1.5 s per image on a laptop GPU.
- **Good at:** Runs in a second on entry laptops and on CPU.
- **Weak at:** Non-commercial; below ~200M parameters the results are modest.
- **Research note (no link, unverified):** An earlier community thread cited in the sweep answered with 'I dont see any value in this'; no first-hand thread read this pass.
- **Links:** [Hugging Face](https://huggingface.co/OtakuTTI/Otaku-TTI-1.1)
- **Popularity:** 4 Hugging Face likes

### P-JiT 21K (Linum)

**neural-model** · by Linum AI · 2.2B (+Qwen3.5-4B encoder) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2026-11 · research-only

- **What it does:** Pixel-space (no VAE) text-to-image diffusion model trained from scratch for about US$21K of compute on 660M samples, released as a research artefact.
- **Good at:** Shows how cheaply a decent 1 MP model can be trained, fully open weights and code.
- **Weak at:** Cannot write text (text images were deliberately filtered out), needs long 50-80 word captions, 50 sampling steps, rough edges per the authors.
- **Research note (no link, unverified):** The authors say the results surprised them for the size and that it is an experimental stepping stone for a video model, not a product.
- **Links:** [Hugging Face](https://huggingface.co/Linum-AI/pjit-21k) · [Repo](https://github.com/Linum-AI/pjit-21k) · [Home](https://www.linum.ai/field-notes/pjit-21k)
- **Popularity:** 87 GitHub stars · 78 Hugging Face likes · 1,085 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50382762)

### PRX (Photoroom Experimental)

**neural-model** · by Photoroom · 1.3B params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 with Gemma use restrictions · released 2025-11 · active

- **What it does:** Open text-to-image DiT trained entirely from scratch at 256/512/1024 px with T5-Gemma-2B encoder; 8-step distilled 512 px SFT variants exist and the training write-up is published in parts.
- **Good at:** Open training story, 8-step distilled variants, Apache.
- **Weak at:** 1024 px model still beta; training posts incomplete.
- **Research note (no link, unverified):** Small Hub following; the 1024 beta has the most likes.
- **Links:** [Hugging Face](https://huggingface.co/Photoroom/prx-512-t2i-sft-distilled)
- **Popularity:** 4 Hugging Face likes · 28 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “PRX generates high-quality images from text using a simplified MMDiT architecture where text tokens don’t update through transformer blocks.” [source](https://huggingface.co/Photoroom/prx-512-t2i-sft-distilled)

### RD Flow 64

**neural-model** · by Retro Diffusion · 271M (+3.1B prompt reader) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: RD Flow 64 Model License (non-commercial; outputs yours) · released 2026-11 · active

- **What it does:** Draws true 64x64 pixel art from a generated palette; the 271M drawer fits a 2 GB GPU while the Qwen3-VL-derived prompt reader (6.2 GB) can run on CPU.
- **Good at:** Real pixel grids with transparency.
- **Weak at:** Needs long captions, limited subject range, low seed variety.
- **What people say:** The one commenter guessed that Retro Diffusion's project is about generating pixel art for games from prompts, via a site plus the published rd-flow-64 weights. They didn't report using the model directly, so there's no firsthand feedback on quality or performance here.
- **Links:** [Hugging Face](https://huggingface.co/Retro-Diffusion/rd-flow-64)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50665115)
- **Popularity:** 62 Hugging Face likes · 6,207 recent downloads · licence on record: other

### SANA 1.5 / SANA 1.6B

**neural-model** · by NVIDIA / MIT HAN Lab · 1.6B / 4.8B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 (see cards) · released 2025 · maintained

- **What it does:** Linear-attention DiT family with DC-AE (32x) latents; the 1.6B model was the original efficiency pitch and has a Nunchaku 4-bit build.
- **Good at:** High resolution (up to 4K) at small size.
- **Weak at:** Superseded in quality by 2026 DiTs.
- **Research note (no link, unverified):** Little 2026 discussion; Hub listing shows 1.6B at ~220 likes.
- **Links:** [Hugging Face](https://huggingface.co/Efficient-Large-Model/Sana_1600M_1024px)
- **Popularity:** 224 Hugging Face likes · 413 recent downloads · licence on record: apache-2.0

### SANA-Sprint 0.6B

**neural-model** · by NVIDIA / MIT HAN Lab · 0.6B params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 (card says research use only) · released 2025 · maintained

- **What it does:** One-to-four-step distillation of SANA using a Gemma-2-2B text encoder and a 32x DC-AE; 1024 px images in a fraction of a second on a 4090; GGUF builds exist for stable-diffusion.cpp.
- **Good at:** Real-time generation at 1024 px, small.
- **Weak at:** Cannot render complex text; fingers; lossy autoencoder; card says research purposes.
- **Research note (no link, unverified):** Mostly seen through GGUF/ComfyUI repacks; it is regarded as the smallest generally useful current model.
- **Links:** [Hugging Face](https://huggingface.co/Efficient-Large-Model/Sana_Sprint_0.6B_1024px)
- **Popularity:** 12 Hugging Face likes · 361 recent downloads · licence on record: apache-2.0

### SD-Turbo / SDXL-Turbo

**neural-model** · by Stability AI · 0.9B / 3.5B params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Stability AI community terms (card: non-commercial and commercial per licence page) · released 2023-11 · maintained

- **What it does:** Adversarial-distilled SD2.1 and SDXL for one-step 512 px generation; SD-Turbo has about 340k monthly downloads.
- **Good at:** Fast previews and img2img.
- **Weak at:** 512 px, cannot render legible text, faces off.
- **Research note (no link, unverified):** Widely used as a speed baseline.
- **Links:** [Hugging Face](https://huggingface.co/stabilityai/sd-turbo)
- **Popularity:** 475 Hugging Face likes · 341,435 recent downloads

### SDXL-Lightning / Hyper-SD (step-distillation LoRAs)

**neural-model** · by ByteDance · LoRA or UNet on SDXL, SD1.5, FLUX.1 params · needs about 6 GB of memory (estimate) · runs on nvidia, amd, apple · licence: openrail++ (SDXL-Lightning); see Hyper-SD card · released 2024 · maintained

- **What it does:** 1-8 step distilled checkpoints and LoRAs that make SDXL, SD1.5 and FLUX.1 dev generate in a few steps.
- **Good at:** Large speed-up on old checkpoints, plug in as LoRAs.
- **Weak at:** Lower diversity and contrast than the full-step model, superseded by built-in turbo models for new releases.
- **What people say:** Between them over 10M downloads, and Spaces still use them for real-time demos.
- **Links:** [Hugging Face](https://huggingface.co/ByteDance/SDXL-Lightning) · [Paper](https://arxiv.org/abs/2402.13929)
- **Discussion:** [1](https://huggingface.co/ByteDance/Hyper-SD)
- **Popularity:** 2,216 Hugging Face likes · 290,892 recent downloads · licence on record: openrail++

### SDXS-512

**neural-model** · by IDKiro · 0.3B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: openrail++ · released 2024-04 · maintained

- **What it does:** One-step SD-Turbo-distilled model at 512 px with a TAESD decoder; the DreamShaper version is faster and better, and GGUF builds exist.
- **Good at:** Real-time on weak GPUs and CPUs.
- **Weak at:** Lower quality, fp16 TAESD can be poor, decoder not compatible with new diffusers.
- **What people say:** Still the model people reach for on phones and Raspberry-class boards; a koboldcpp-style GGUF has ~10k downloads.
- **Links:** [Hugging Face](https://huggingface.co/IDKiro/sdxs-512-0.9)
- **Discussion:** [1](https://github.com/leejet/stable-diffusion.cpp/issues/28)
- **Popularity:** 110 Hugging Face likes · 1,236 recent downloads · licence on record: openrail++
- **How it works, from the project's page** (picked by a model, not rewritten): “SDXS is a model that can generate high-resolution images in real-time based on prompt texts, trained using score distillation and feature matching.” [source](https://huggingface.co/IDKiro/sdxs-512-0.9)

### Tessera-small

**neural-model** · by thejagstudio (Jagrat Patel) · 47.6M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: CC-BY-NC-4.0 (non-commercial) · released 2026-11 · active

- **What it does:** Masked discrete-diffusion transformer that treats a 16x16 sprite as 256 palette tokens and unmasks them in parallel in about 16 steps, conditioned on a frozen CLIP text encoder; no VAE and no autoregression. An ONNX build (226 MB) runs in the browser on WebGPU.
- **Good at:** Tiny pixel-art icons and emoji, inpainting, runs in a browser tab.
- **Weak at:** Only 16x16 output, non-commercial licence, trained on one pixel-art dataset.
- **Research note (no link, unverified):** The Hub card reports it as a one-evening 5.5 h training run and the author ships a WebGPU Space; the repo has about 100 likes and is used by several emoji-maker Spaces.
- **Links:** [Hugging Face](https://huggingface.co/thejagstudio/tessera-small)
- **Popularity:** 100 Hugging Face likes · licence on record: cc-by-nc-4.0

### Meissonic

**neural-model** · by MeissonFlow (academic authors, see paper) · 1.0B params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-10 · stale

- **What it does:** Non-autoregressive masked generative transformer that makes about 1024 px images without a diffusion loop; designed to run on consumer cards.
- **Good at:** Small, fast token-based generator, Apache licence.
- **Weak at:** Quality is below modern DiTs, small community, low download counts.
- **Research note (no link, unverified):** Only about 3.7K downloads, so it is mostly a research reference for non-diffusion image generators.
- **Links:** [Hugging Face](https://huggingface.co/MeissonFlow/Meissonic) · [Repo](https://github.com/viiika/Meissonic) · [Paper](https://arxiv.org/abs/2410.08261)
- **Popularity:** 348 GitHub stars · 107 Hugging Face likes · 147 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Meissonic is a non-autoregressive mask image modeling text-to-image synthesis model that can generate high-resolution images.” [source](https://huggingface.co/MeissonFlow/Meissonic)

### MicroDiT (micro_diffusion)

**neural-model** · by Sony Research / Vikash Sehwag et al. · 1.16B params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-12 · stale

- **What it does:** Sparse DiT trained from scratch on a micro budget (about US$1,890, 2.6 days on 8xH100 per the card) at 256 then 512 px.
- **Good at:** Full public recipe and four checkpoints.
- **Weak at:** Older and the 16-channel VAE variant scores worse.
- **Research note (no link, unverified):** Cited as the reference 'diffusion for a couple of thousand dollars' study; the Hub repo has a few dozen likes.
- **Links:** [Hugging Face](https://huggingface.co/VSehwag24/MicroDiT)
- **Popularity:** 31 Hugging Face likes · licence on record: apache-2.0

### miniSD / nano-SD (256 and 128 px SD fine-tunes)

**neural-model** · by justinpinkney; bguisard · 0.86B (UNet) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: CreativeML OpenRAIL-M · released 2023-08 · stale

- **What it does:** SD 1.x/2.x fine-tuned to coherent 256 and 128 px output so CPU and laptop inference is feasible (about 63 s for a 128 px face at 40 steps on a Ryzen 7 4700U in the 2023 thread).
- **Good at:** Makes standard SD runtimes usable on weak CPUs.
- **Weak at:** Tiny output sizes; SD2 variants not supported by early sd.cpp.
- **What people say:** The sd.cpp thread shows people comparing laptop CPUs, a phone taking ~55 minutes for 512 px on CPU vs 13 minutes with Vulkan.
- **Links:** [Hugging Face](https://huggingface.co/justinpinkney/miniSD)
- **Discussion:** [1](https://github.com/leejet/stable-diffusion.cpp/issues/28)
- **Popularity:** 28 Hugging Face likes · licence on record: creativeml-openrail-m

### PixArt-Sigma 0.6B (and 900M)

**neural-model** · by PixArt-alpha team · 0.6B / 0.9B params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: openrail++ · released 2024-04 · stale

- **What it does:** Low-cost-training DiT with a T5 encoder; 4K variants; a 900M community enlargement exists and sd.cpp supports PixArt.
- **Good at:** Cheap to run, nice base for hobby training.
- **Weak at:** Outpaced by Flux/Z-Image-class models; T5-XXL encoder dominates VRAM.
- **Research note (no link, unverified):** Mentioned in sd.cpp docs; little 2026 chatter.
- **Links:** [Hugging Face](https://huggingface.co/PixArt-alpha/PixArt-Sigma-XL-2-1024-MS)
- **Popularity:** 112 Hugging Face likes · 7,962 recent downloads · licence on record: openrail++

### Segmind Vega / SSD-1B

**neural-model** · by Segmind · 0.7B (Vega) / 1.3B (SSD-1B) params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 (Vega card) · released 2023-12 · stale

- **What it does:** Pruned and distilled SDXL (Vega is 70% smaller) usable in sd.cpp and ONNX, with a 'VegaRT' realtime LCM variant.
- **Good at:** Smaller SDXL-compatible LoRA host.
- **Weak at:** Struggles with photorealism and text.
- **What people say:** Listed in sd.cpp docs as a distilled-SD option; one sd.cpp issue about Tiny-SD drew 33 comments.
- **Links:** [Hugging Face](https://huggingface.co/segmind/Segmind-Vega)
- **Discussion:** [1](https://github.com/leejet/stable-diffusion.cpp/issues/28)
- **Popularity:** 132 Hugging Face likes · 6,593 recent downloads · licence on record: apache-2.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The Segmind-Vega Model is not suitable for creating factual or accurate representations of people, events, or real-world information.” “The Segmind-Vega Model faces challenges in achieving absolute photorealism, especially in human depictions.” [source](https://huggingface.co/segmind/Segmind-Vega)

## Where to watch

- amd/Nitro-* on Hugging Face
- prism-ml (Bonsai)
- Photoroom PRX posts
- stable-diffusion.cpp new-model list
- r/StableDiffusion hobby training posts
- madebyollin and pixel-art model authors
- Linum AI field notes
- thejagstudio and other WebGPU image-model authors on Hugging Face
