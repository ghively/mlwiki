# Step-distillation LoRAs and few-step samplers (Lightning, Hyper-SD, DMD2, turbo LoRAs)

*Family: [Generation: image, 3D & animation](README.md) · 14 entries · maturity: mature · researched 2026-12-02*

Distilled models or LoRAs that let a diffusion model make a good image in 1-8 steps instead of 20-50, trading some diversity and fine detail for speed.

**Uses:** Fast previews on small GPUs; Interactive and live generation; Cheaper batch generation; Speeding up large editors such as Qwen-Image-Edit

## State of play

For SD1.5 and SDXL the main options are LCM-LoRA, SDXL-Turbo, SDXL-Lightning, Hyper-SD, DMD2 and PCM, usually loaded as LoRAs. For newer big models the speed-up is a LoRA from the community (Qwen-Image-Lightning from lightx2v, FLUX.1 Turbo-Alpha, MOSS-Image DMD) or the model ships natively distilled (FLUX.1 schnell, Z-Image-Turbo, ERNIE-Image-Turbo, FLUX.2 klein). Known tradeoffs: lower diversity, CFG disabled or limited, and some LoRAs make negative prompts ineffective or produce blur when paired with the wrong host version. Open problems: licences (DMD2 is CC-BY-NC), mixing distillation LoRAs with style LoRAs, and keeping fine text sharp.

## What's still missing

No single permissively licensed, drop-in distillation LoRA works across base models; DMD2 is non-commercial and most FLUX-family LoRAs inherit the FLUX.1 dev licence.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [DMD2](#dmd2) | neural-model | 8 GB | ≤16 GB | nvidia, apple | CC-BY-NC-4.0 on Hugging Face | maintained |
| [ERNIE-Image-Turbo](#ernie-image-turbo) | neural-model | 10 GB | ≤16 GB | nvidia, apple | Apache-2.0 | active |
| [FLUX.1 schnell](#flux1-schnell) | neural-model | 10 GB | ≤16 GB | nvidia, apple, amd | Apache-2.0 | maintained |
| [Hyper-SD](#hyper-sd) | neural-model | 8 GB | ≤16 GB | nvidia, amd, apple | not stated on the card (users ask about it in the discussions) | maintained |
| [MOSS-Image DMD LoRAs (8-step and 4-step)](#moss-image-dmd-loras-8-step-and-4-step) | neural-model | 10 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [Qwen-Image-Lightning (and Edit / 2512 / 2.1 variants)](#qwen-image-lightning-and-edit--2512--21-variants) | neural-model | 14 GB | ≤16 GB | nvidia, apple | Apache-2.0 | active |
| [SANA-Sprint](#sana-sprint) | neural-model | 4 GB | ≤16 GB | nvidia, apple | Apache-2.0 (0.6B card) | maintained |
| [SDXL-Lightning](#sdxl-lightning) | neural-model | 8 GB | ≤16 GB | nvidia, amd, apple | OpenRAIL++ | maintained |
| [SDXL-Turbo / SD-Turbo](#sdxl-turbo--sd-turbo) | neural-model | 4 GB | ≤16 GB | nvidia, amd, apple, cpu, phone | Stability AI community licence (non-commercial by default; commercial use needs the Stability licence) | maintained |
| [Z-Image-Turbo](#z-image-turbo) | neural-model | 8 GB | ≤16 GB | nvidia, amd, apple | Apache-2.0 | active |
| [FLUX.1 Turbo-Alpha](#flux1-turbo-alpha) | neural-model | 12 GB | ≤16 GB | nvidia, apple | FLUX.1-dev non-commercial licence | stale |
| [LCM / LCM-LoRA](#lcm--lcm-lora) | neural-model | 4 GB | ≤16 GB | nvidia, amd, apple, cpu | OpenRAIL++ (LoRAs), MIT (LCM Dreamshaper v7 and code) | superseded |
| [PCM (Phased Consistency Model) LoRAs](#pcm-phased-consistency-model-loras) | neural-model | 8 GB | ≤16 GB | nvidia, apple | Apache-2.0 | stale |
| [TCD (Trajectory Consistency Distillation)](#tcd-trajectory-consistency-distillation) | neural-model | 8 GB | ≤16 GB | nvidia, apple | not stated in the repo | stale |

## Entries

### DMD2

**neural-model** · by MIT / Adobe (tianweiy) · SDXL UNet/LoRA params · needs about 8 GB of memory (estimate) · runs on nvidia, apple · licence: CC-BY-NC-4.0 on Hugging Face · released 2024-05 · maintained

- **What it does:** Distribution Matching Distillation 2 that makes SDXL a 4-step (or 1-step) generator with no GAN-free instabilities and high diversity compared with older distillations.
- **Good at:** Visually strong 4-step SDXL; community 'DMD2 speed LoRA' versions exist for Pony and Illustrious.
- **Weak at:** Non-commercial licence; CFG behaves differently, so prompts need retuning.
- **What people say:** Users training 4-step SDXL with DMD2 hit distributed-training assertion and CUDA kernel errors, and some asked for a single-file checkpoint export for the Krita plugin. One user saw generator loss rise while discriminator loss fell in stage 2 and was unsure whether that was expected.
- **Links:** [Hugging Face](https://huggingface.co/tianweiy/DMD2) · [Repo](https://github.com/tianweiy/DMD2)
- **Discussion:** [1](https://github.com/tianweiy/DMD2/issues/41) · [2](https://github.com/tianweiy/DMD2/issues/47) · [3](https://github.com/tianweiy/DMD2/issues/39) · [4](https://github.com/tianweiy/DMD2/issues/20)
- **Popularity:** 1,484 GitHub stars · 250 Hugging Face likes · 29,348 recent downloads · licence on record: cc-by-nc-4.0

### ERNIE-Image-Turbo

**neural-model** · by Baidu · 8.0B params · needs about 10 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** The DMD plus RL distilled version of ERNIE-Image that works in 8 steps, aimed at dense text and layout-sensitive images.
- **Good at:** Text-heavy images (posters, infographics, UI-like) at 8 steps; GGUF and MLX quants available.
- **Weak at:** The card quotes 24 GB for plain use, so 16 GB needs a quant.
- **Research note (no link, unverified):** Community quants (Unsloth GGUF, MLX) and a prompt-enhancer GGUF followed within weeks.
- **Links:** [Hugging Face](https://huggingface.co/baidu/ERNIE-Image-Turbo)
- **Popularity:** 340 Hugging Face likes · 2,596 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “ERNIE-Image-Turbo is an open text-to-image generation model developed by the ERNIE-Image team at Baidu.” “It is the distilled release of ERNIE-Image, built on the same single-stream Diffusion Transformer (DiT) family and designed for fast generation with strong fidelity in only 8 inference steps.” [source](https://huggingface.co/baidu/ERNIE-Image-Turbo)
- **When to use it, from the project's page** (picked by a model, not rewritten): “In particular, ERNIE-Image-Turbo remains strong on complex instruction following, text rendering, and structured image generation, making it well suited for posters, comics, multi-panel layouts, and other content creation tasks that require both visual quality and efficiency.” [source](https://huggingface.co/baidu/ERNIE-Image-Turbo)

### FLUX.1 schnell

**neural-model** · by Black Forest Labs · 11.9B params · needs about 10 GB of memory (estimate) · runs on nvidia, apple, amd · licence: Apache-2.0 · released 2024-07 · maintained

- **What it does:** A 1-4 step distilled FLUX.1 for fast local generation under a permissive licence.
- **Good at:** Permissive licence with decent prompt following; GGUF and Nunchaku builds exist.
- **Weak at:** Large for 16 GB without quantization; less detail than dev.
- **What people say:** Users hit out-of-memory errors that were worked around with sequential CPU offload or quantization. On Apple silicon, float64 tensors blocked the GPU path until changed to float32, and one user found its content restrictions limiting.
- **Links:** [Hugging Face](https://huggingface.co/black-forest-labs/FLUX.1-schnell) · [Repo](https://github.com/black-forest-labs/flux)
- **Discussion:** [1](https://github.com/black-forest-labs/flux/issues/185) · [2](https://github.com/black-forest-labs/flux/issues/30) · [3](https://github.com/black-forest-labs/flux/issues/25) · [4](https://github.com/black-forest-labs/flux/issues/9)
- **Popularity:** 26,092 GitHub stars · 6,961 Hugging Face likes · 294,128 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43671555) · [2](https://news.ycombinator.com/item?id=42483496) · [3](https://news.ycombinator.com/item?id=42383167)

### Hyper-SD

**neural-model** · by ByteDance · LoRAs for SD1.5, SDXL, SD3 and FLUX.1 dev params · needs about 8 GB of memory (estimate) · runs on nvidia, amd, apple · licence: not stated on the card (users ask about it in the discussions) · released 2024-04 · maintained

- **What it does:** A trajectory-segmented consistency distillation framework released as LoRAs (1 to 16 steps, with CFG-preserving 12-step variants) for several base models.
- **Good at:** Wide coverage of bases; CFG-preserved versions keep guidance control.
- **Weak at:** Reports of colour blotches in CFG variants, stylised faces in the SD3 8-step LoRA and prompt-understanding loss.
- **What people say:** Discussion threads cover ComfyUI weight settings, Flux 8-step LoRA not loading in diffusers, GGUF requests, requests for HiDream and video versions, and a licence question.
- **Links:** [Hugging Face](https://huggingface.co/ByteDance/Hyper-SD) · [Paper](https://arxiv.org/abs/2404.13686)
- **Family** (as declared on Hugging Face): adapter on [FLUX.1-dev (bf16 transformer)](../generation-image-3d-animation/text-to-image-general.md#flux1-dev-bf16-transformer)
- **Discussion:** [1](https://huggingface.co/ByteDance/Hyper-SD/discussions) · [2](https://huggingface.co/ByteDance/Hyper-SD/discussions/79) · [3](https://huggingface.co/ByteDance/Hyper-SD/discussions/82)
- **Popularity:** 1,362 Hugging Face likes · 87,289 recent downloads
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41386678)

### MOSS-Image DMD LoRAs (8-step and 4-step)

**neural-model** · by lodestones and community · LoRA on 5B MOSS-Image params · needs about 10 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** Data-space DMD distillation of MOSS-Image SFT to 8 steps without CFG (a 4-step eDMD plus LADD LoRA also exists), loaded through a normal ComfyUI LoRA loader.
- **Good at:** Cuts the 50-step, CFG-3 MOSS-Image workflow to 8 evaluations.
- **Weak at:** Marked work in progress; the full weights need fp32 for the distillation delta to survive, so the LoRA route is recommended.
- **What people say:** The 8-step SFT LoRA has about 80k downloads, and a 4-step LoRA announcement is in the model-page discussions.
- **Links:** [Hugging Face](https://huggingface.co/lodestones/MOSS-Image-SFT-8-steps-dmd)
- **Family** (as declared on Hugging Face): fine-tuned from [MOSS-Image](../ecosystems-hubs-catalogs/civitai.md#moss-image)
- **Discussion:** [1](https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT/discussions/21) · [2](https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT/discussions/7)
- **Popularity:** 277 Hugging Face likes · 82,771 recent downloads · licence on record: apache-2.0

### Qwen-Image-Lightning (and Edit / 2512 / 2.1 variants)

**neural-model** · by lightx2v (ModelTC) · LoRAs on 20B Qwen-Image and Qwen-Image-Edit params · needs about 14 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2025-08 · active

- **What it does:** 4-step and 8-step distillation LoRAs for Qwen-Image, Qwen-Image-Edit 2509/2511, Qwen-Image 2512 and Qwen-Image 2.1.
- **Good at:** Turns a slow 20B model into a few-step workflow; the Edit 2511 LoRA is one of the most downloaded LoRAs of its kind.
- **Weak at:** Blurry output when the host UI version is wrong or the Edit LoRA is used for text-to-image; limited training data transparency.
- **What people say:** Over 900k downloads of the Edit-2511 LoRA. Threads cover blurry 4-step results (maintainer blamed the ComfyUI version), LoRA key errors, and questions about training data.
- **Links:** [Hugging Face](https://huggingface.co/lightx2v/Qwen-Image-Lightning) · [Repo](https://github.com/ModelTC/LightX2V-Qwen-Image-Lightning)
- **Family** (as declared on Hugging Face): adapter on [Qwen-Image (original / 2512)](../generation-image-3d-animation/text-to-image-general.md#qwen-image-original--2512)
- **Discussion:** [1](https://huggingface.co/lightx2v/Qwen-Image-Lightning/discussions/11) · [2](https://huggingface.co/lightx2v/Qwen-Image-Lightning/discussions/7) · [3](https://huggingface.co/lightx2v/Qwen-Image-Lightning/discussions/17)
- **Popularity:** 1,368 GitHub stars · 845 Hugging Face likes · 194,567 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/ModelTC/LightX2V-Qwen-Image-Lightning/issues/64) · [2](https://github.com/ModelTC/LightX2V-Qwen-Image-Lightning/issues/75) · [3](https://github.com/ModelTC/LightX2V-Qwen-Image-Lightning/issues/55)

### SANA-Sprint

**neural-model** · by NVIDIA / MIT (Efficient-Large-Model) · 0.6B and 1.6B params · needs about 4 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 (0.6B card) · released 2025-03 · maintained

- **What it does:** A 1-4 step distillation of the efficient SANA linear-attention model for 1024px output, with GGUF builds for sd.cpp.
- **Good at:** Very small and fast; suited to low-VRAM and live use.
- **Weak at:** Less prompt understanding and fine detail than FLUX-class models.
- **What people say:** Training attempts have hit out-of-memory errors on A40 setups. Users report bf16 training with loss spikes and poor samples, fp16 with occasional NaN losses, and ask about Windows support without Triton.
- **Links:** [Hugging Face](https://huggingface.co/Efficient-Large-Model/Sana_Sprint_0.6B_1024px) · [Repo](https://github.com/NVlabs/Sana)
- **Discussion:** [1](https://github.com/NVlabs/Sana/issues/49) · [2](https://github.com/NVlabs/Sana/issues/47) · [3](https://github.com/NVlabs/Sana/issues/27)
- **Popularity:** 9,954 GitHub stars · 12 Hugging Face likes · 361 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/NVlabs/Sana/issues/203) · [2](https://github.com/NVlabs/Sana/pull/251)

### SDXL-Lightning

**neural-model** · by ByteDance · LoRA and full UNet checkpoints params · needs about 8 GB of memory (estimate) · runs on nvidia, amd, apple · licence: OpenRAIL++ · released 2024-02 · maintained

- **What it does:** Progressive adversarial distillation of SDXL into 1, 2, 4 and 8 step checkpoints and LoRAs.
- **Good at:** Keeps SDXL detail at 4-8 steps; widely supported in UIs.
- **Weak at:** Little negative-prompt effect; 1-step output is rough.
- **Research note (no link, unverified):** Very high download counts (about 285k) and over 2k likes show it is a default for fast SDXL.
- **Links:** [Hugging Face](https://huggingface.co/ByteDance/SDXL-Lightning)
- **Popularity:** 2,216 Hugging Face likes · 290,892 recent downloads · licence on record: openrail++
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The 1-step model is only experimental and the quality is much less stable.” [source](https://huggingface.co/ByteDance/SDXL-Lightning)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40084277) · [2](https://news.ycombinator.com/item?id=43544892)

### SDXL-Turbo / SD-Turbo

**neural-model** · by Stability AI · 2.6B (SDXL-Turbo), 0.87B (SD-Turbo) params · needs about 4 GB of memory (estimate) · runs on nvidia, amd, apple, cpu, phone · licence: Stability AI community licence (non-commercial by default; commercial use needs the Stability licence) · released 2023-11 · maintained

- **What it does:** Adversarial Diffusion Distillation models that generate a 512px (SD-Turbo) or 512-768px (SDXL-Turbo) image in 1-4 steps.
- **Good at:** Very fast single-step previews; small enough for phones and CPUs (GGUF, LiteRT and CoreML ports exist).
- **Weak at:** Low resolution, limited prompt understanding, non-commercial by default.
- **Research note (no link, unverified):** Still downloaded hundreds of thousands of times a month; used as the engine for most real-time webcam demos.
- **Links:** [Hugging Face](https://huggingface.co/stabilityai/sdxl-turbo)
- **Popularity:** 2,654 Hugging Face likes · 475,050 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “SDXL-Turbo is a fast generative text-to-image model that can synthesize photorealistic images from a text prompt in a single network evaluation.” “SDXL-Turbo is a distilled version of SDXL 1.0, trained for real-time synthesis.” [source](https://huggingface.co/stabilityai/sdxl-turbo)

### Z-Image-Turbo

**neural-model** · by Tongyi-MAI (Alibaba) · 6.15B params · needs about 8 GB of memory (estimate) · runs on nvidia, amd, apple · licence: Apache-2.0 · released 2025-11 · active

- **What it does:** A distilled 6B image model that renders in 8 steps and the card says fits within 16 GB VRAM; good at bilingual Chinese-English text.
- **Good at:** Fast photoreal output and text rendering on consumer GPUs; GGUF builds are widely used.
- **Weak at:** Less diverse than the full model; limited native editing in the Turbo checkpoint.
- **Research note (no link, unverified):** Over 5k likes and more than 11 million downloads of the ComfyUI repack, making it one of the most used local image models.
- **Links:** [Hugging Face](https://huggingface.co/Tongyi-MAI/Z-Image-Turbo)
- **Family** (as declared on Hugging Face): others here built on it: [NitroFusion2](../generation-image-3d-animation/tiny-trainable-text-to-image.md#nitrofusion2), [Pixel Art Style LoRA for Z-Image Turbo](../generation-image-3d-animation/pixel-art-and-sprites.md#pixel-art-style-lora-for-z-image-turbo)
- **Popularity:** 5,350 Hugging Face likes · 868,169 recent downloads · licence on record: apache-2.0

### FLUX.1 Turbo-Alpha

**neural-model** · by AlimamaCreative · 0.35B LoRA params · needs about 12 GB of memory (estimate) · runs on nvidia, apple · licence: FLUX.1-dev non-commercial licence · released 2024-10 · stale

- **What it does:** An 8-step LoRA for FLUX.1 dev trained with adversarial distillation.
- **Good at:** Cuts FLUX.1 dev from about 28 steps to 8.
- **Weak at:** Non-commercial; some quality loss in fine textures.
- **Research note (no link, unverified):** Moderate use (about 15k downloads) beside Hyper-SD's FLUX LoRAs; many switched to schnell or Z-Image-Turbo.
- **Links:** [Hugging Face](https://huggingface.co/alimama-creative/FLUX.1-Turbo-Alpha)
- **Family** (as declared on Hugging Face): fine-tuned from [FLUX.1-dev (bf16 transformer)](../generation-image-3d-animation/text-to-image-general.md#flux1-dev-bf16-transformer)
- **Popularity:** 642 Hugging Face likes · 15,291 recent downloads · licence on record: other

### LCM / LCM-LoRA

**neural-model** · by Tsinghua IIIS / Hugging Face · LoRA about 0.07B (SD1.5), about 0.2B (SDXL) params · needs about 4 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: OpenRAIL++ (LoRAs), MIT (LCM Dreamshaper v7 and code) · released 2023-11 · superseded

- **What it does:** Latent Consistency Models and the LoRA version that turn most SD1.5, SDXL and SSD-1B checkpoints into 2-8 step generators.
- **Good at:** Works with almost any fine-tuned checkpoint; first practical real-time diffusion.
- **Weak at:** Softer detail and lower diversity than newer methods; superseded by Lightning, Hyper-SD and DMD2 for quality.
- **Research note (no link, unverified):** Hugging Face counts show LCM-LoRA SD1.5 still getting over 100k downloads, mainly from legacy workflows and live-canvas tools.
- **Links:** [Hugging Face](https://huggingface.co/latent-consistency/lcm-lora-sdv1-5) · [Repo](https://github.com/luosiallen/latent-consistency-model)
- **Family** (as declared on Hugging Face): adapter on [runwayml/stable-diffusion-v1-5](https://huggingface.co/runwayml/stable-diffusion-v1-5)
- **Popularity:** 4,599 GitHub stars · 538 Hugging Face likes · 117,218 recent downloads · licence on record: openrail++
- **When to use it, from the project's page** (picked by a model, not rewritten): “LCM-LoRA can be applied to image-to-image tasks too.” “LCM-LoRA can be used for inpainting as well.” [source](https://huggingface.co/latent-consistency/lcm-lora-sdv1-5)

### PCM (Phased Consistency Model) LoRAs

**neural-model** · by CUHK / community (G-U-N) · LoRAs for SD1.5 and SDXL params · needs about 8 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2024-05 · stale

- **What it does:** Consistency distillation split into phases so that 1-8 steps work with CFG and negative prompts intact.
- **Good at:** Keeps negative prompts and CFG usable at low step counts.
- **Weak at:** Overtaken in mindshare by Hyper-SD and DMD2; repo quiet since late 2024.
- **Research note (no link, unverified):** Appears in ComfyUI sampler lists, with less discussion than Lightning or Hyper-SD.
- **Links:** [Repo](https://github.com/G-U-N/Phased-Consistency-Model)
- **Popularity:** 526 GitHub stars · licence on record: Apache-2.0

### TCD (Trajectory Consistency Distillation)

**neural-model** · by Zheng et al. · LoRA params · needs about 8 GB of memory (estimate) · runs on nvidia, apple · licence: not stated in the repo · released 2024-02 · stale

- **What it does:** A distillation method with a sampler that adds a 'gamma' stochasticity control so fewer steps keep more detail.
- **Good at:** Adjustable detail-versus-smoothness at 4-8 steps; a sampler is included in diffusers.
- **Weak at:** Small community; quiet repo.
- **Research note (no link, unverified):** Mentioned in samplers lists in diffusers and ComfyUI but rarely discussed.
- **Links:** [Repo](https://github.com/jabir-zheng/TCD)
- **Popularity:** 361 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “TCD, inspired by Consistency Models, is a novel distillation technology that enables the distillation of knowledge from pre-trained diffusion models into a few-step sampler.” [source](https://github.com/jabir-zheng/TCD)

## Where to watch

- huggingface.co/lightx2v
- huggingface.co/ByteDance
- huggingface.co/tianweiy
- github.com/mit-han-lab/nunchaku
- r/StableDiffusion
- r/comfyui
