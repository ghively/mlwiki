# Image relighting (IC-Light and relighting models)

*Family: [Generation: image, 3D & animation](README.md) · 7 entries · maturity: moving-fast · researched 2026-12-02*

Models that change the lighting of an existing image (direction, colour, mood, background-matching light) while keeping the subject's identity and shape.

**Uses:** Product and portrait photo relighting; Matching a subject to a new background; Cinematic or studio lighting looks; Fixing flat lighting

## State of play

IC-Light (lllyasviel, 2024) was the first widely used open relighter, built on SD1.5 with text-conditioned and background-conditioned variants. Its SDXL and FLUX versions were not released with open weights: IC-Light V2 was shown as a hosted demo and API with a non-commercial licence, and the demo later broke. Practice now centres on LoRAs for instruction-edit models (Qwen-Image-Edit relight, FLUX.1 Kontext relighting) and research models such as LBM (one-step bridge matching, non-commercial) and DiLightNet. Open problems: consistent colour and skin tone, full-body subjects, and licences.

## What's still missing

No open-weights SDXL or FLUX-class IC-Light; IC-Light V2 is not downloadable, and LTX's 22B relight IC-LoRA for video is too big for 16 GB.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Classical lighting correction (Retinex, CLAHE, normal-map shading)](#classical-lighting-correction-retinex-clahe-normal-map-shading) | classical-method | 0.1 GB | ≤16 GB | cpu, phone, browser | various (OpenCV is Apache-2.0) | maintained |
| [FLUX.1 Kontext relighting LoRAs](#flux1-kontext-relighting-loras) | neural-model | 12 GB | ≤16 GB | nvidia, apple | FLUX.1-dev non-commercial licence (and 'other' on the community repo) | maintained |
| [LBM relighting (Latent Bridge Matching)](#lbm-relighting-latent-bridge-matching) | neural-model | 8 GB | ≤16 GB | nvidia | CC-BY-NC-4.0 | maintained |
| [Qwen-Image-Edit relight LoRA](#qwen-image-edit-relight-lora) | neural-model | 14 GB | ≤16 GB | nvidia, apple | Apache-2.0 | maintained |
| [DiLightNet](#dilightnet) | neural-model | 1.8 GB | ≤16 GB | nvidia | MIT | stale |
| [IC-Light (v1, SD1.5)](#ic-light-v1-sd15) | neural-model | 6 GB | ≤16 GB | nvidia, apple | Apache-2.0 repo; weights CreativeML OpenRAIL-M | stale |
| [RGB<->X](#rgb-x) | neural-model | 6.2 GB | ≤16 GB | nvidia | not clearly stated (GitHub reports non-standard licence) | stale |

## Entries

### Classical lighting correction (Retinex, CLAHE, normal-map shading)

**classical-method** · by community / OpenCV · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser · licence: various (OpenCV is Apache-2.0) · released unknown · maintained

- **What it does:** Non-neural ways to adjust illumination: Retinex-style shading separation, adaptive histogram equalisation (CLAHE), gamma curves, and simple shading from estimated normals.
- **Good at:** Instant, deterministic exposure fixes on any device.
- **Weak at:** Cannot invent new light sources, cast shadows or change direction.
- **Research note (no link, unverified):** Mentioned as pre-processing steps before neural relighters.

### FLUX.1 Kontext relighting LoRAs

**neural-model** · by kontext-community and others (prithivMLmods, linoyts) · LoRAs on FLUX.1 Kontext dev params · needs about 12 GB of memory (estimate) · runs on nvidia, apple · licence: FLUX.1-dev non-commercial licence (and 'other' on the community repo) · released 2025-07 · maintained

- **What it does:** LoRAs that teach FLUX.1 Kontext to relight an input image from a short instruction (cinematic, studio, window light).
- **Good at:** Quick relighting with a fast-moving ecosystem; Kontext is a 12 GB-class model with GGUF builds.
- **Weak at:** Non-commercial licence; results vary across LoRAs.
- **Research note (no link, unverified):** Several rival LoRAs appeared within weeks of the Kontext release with modest download counts, showing it is a craft area rather than a single winner.
- **Links:** [Hugging Face](https://huggingface.co/kontext-community/relighting-kontext-dev-lora-v3)
- **Family** (as declared on Hugging Face): adapter on [FLUX.1 Kontext dev](../generation-image-3d-animation/subject-driven-and-multi-reference-image-generation-uno-uso-dreamo.md#flux1-kontext-dev)
- **Popularity:** 74 Hugging Face likes · 231 recent downloads · licence on record: other

### LBM relighting (Latent Bridge Matching)

**neural-model** · by Jasper Research · 2.5B params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: CC-BY-NC-4.0 · released 2025-03 · maintained

- **What it does:** A fast image-to-image translation method (one-step) applied to controllable relighting and shadow generation; the released model handles relighting for product images.
- **Good at:** Single-step relighting that is fast and keeps shapes.
- **Weak at:** Non-commercial; fewer prompt controls than LoRA editors.
- **What people say:** Issues show users 'eager to play with the model', asking for a demo of controllable relighting and shadow generation, and pointing out possible bugs in the training math.
- **Links:** [Hugging Face](https://huggingface.co/jasperai/LBM_relighting) · [Repo](https://github.com/gojasper/LBM)
- **Family** (as declared on Hugging Face): fine-tuned from [Stable Diffusion XL 1.0 + Illustrious / NoobAI-XL](../generation-image-3d-animation/text-to-image-general.md#stable-diffusion-xl-10--illustrious--noobai-xl)
- **Discussion:** [1](https://github.com/gojasper/LBM/issues/4) · [2](https://github.com/gojasper/LBM/issues/16)
- **Popularity:** 870 GitHub stars · 104 Hugging Face likes · 281 recent downloads · licence on record: cc-by-nc-4.0
- **Discussions that name it:** [1](https://github.com/gojasper/LBM/issues/36) · [2](https://github.com/gojasper/LBM/issues/7) · [3](https://github.com/gojasper/LBM/issues/25)

### Qwen-Image-Edit relight LoRA

**neural-model** · by dx8152 (community) · LoRA on 20B Qwen-Image-Edit 2509 params · needs about 14 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2025-10 · maintained

- **What it does:** A LoRA triggered with a relighting phrase (for example soft light through curtains) that makes Qwen-Image-Edit change the light of a picture; used together with Lightning LoRAs.
- **Good at:** Natural-language lighting instructions; the card also points to relight LoRAs for Kontext.
- **Weak at:** Needs a 20B editor (quantized on 16 GB cards); instructions in the card are partly in Chinese.
- **Research note (no link, unverified):** Over 230 likes on the Hub; part of a larger set of Qwen-Edit LoRAs from the same author.
- **Links:** [Hugging Face](https://huggingface.co/dx8152/Qwen-Image-Edit-2509-Relight)
- **Family** (as declared on Hugging Face): adapter on [Qwen-Image-Edit-2509 (Q8_0 GGUF)](../generation-image-3d-animation/image-editing-and-inpainting.md#qwen-image-edit-2509-q8_0-gguf)
- **Popularity:** 233 Hugging Face likes · 4,446 recent downloads · licence on record: apache-2.0

### DiLightNet

**neural-model** · by Microsoft / HKU (iamNCJ) · controlnet-style network on SD params · needs about 1.8 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2024-03 · stale

- **What it does:** Fine-grained lighting control for diffusion models using radiance hints rendered from a proxy geometry, so you can specify exact light positions.
- **Good at:** Precise lighting direction and material cues.
- **Weak at:** Needs a geometry estimate and a two-step pipeline; research code.
- **Research note (no link, unverified):** SIGGRAPH 2024 paper.
- **Links:** [Repo](https://github.com/iamNCJ/DiLightNet)
- **Popularity:** 216 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “DiLightNet is a novel method for exerting *fine-grained lighting control* during text-driven diffusion-based image generation.” “It involves a three stage method for controlling the lighting during image generation: provisional image generation, foreground synthesis and background inpainting.” [source](https://github.com/iamNCJ/DiLightNet)
- **Discussions that name it:** [1](https://github.com/iamNCJ/DiLightNet/issues/16) · [2](https://github.com/iamNCJ/DiLightNet/issues/4)

### IC-Light (v1, SD1.5)

**neural-model** · by Lvmin Zhang (lllyasviel) · SD1.5 UNet with extra input channels params · needs about 6 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 repo; weights CreativeML OpenRAIL-M · released 2024-05 · stale

- **What it does:** Relights a foreground image using a text prompt (and light direction) or a background image, with models for foreground-conditioned and background-conditioned relighting.
- **Good at:** Dramatic, plausible relighting of portraits and products; ComfyUI and Forge nodes exist.
- **Weak at:** SD1.5 resolution, tendency toward dark low-key looks, no SDXL or FLUX open weights, and install compatibility problems.
- **What people say:** Issues ask for SDXL support, how to avoid dramatic low-key outputs, and how to light faces from the front; the maintainer posted an 'alternative' stronger V2-Vary model as a demo and a FLUX note, but weights were not released. The README warns that 'iclightai dot com' is a scam site.
- **Links:** [Hugging Face](https://huggingface.co/lllyasviel/IC-Light) · [Repo](https://github.com/lllyasviel/IC-Light)
- **Discussion:** [1](https://github.com/lllyasviel/IC-Light/issues/37) · [2](https://github.com/lllyasviel/IC-Light/issues/56) · [3](https://github.com/lllyasviel/IC-Light/discussions/98) · [4](https://github.com/lllyasviel/IC-Light/discussions/109)
- **Popularity:** 8,593 GitHub stars · 305 Hugging Face likes · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41875309) · [2](https://github.com/lllyasviel/IC-Light/issues/50) · [3](https://github.com/lllyasviel/IC-Light/issues/104)

### RGB<->X

**neural-model** · by Adobe / Zheng et al. · SD-based intrinsic decomposition and rendering params · needs about 6.2 GB of memory (estimate) · runs on nvidia · licence: not clearly stated (GitHub reports non-standard licence) · released 2024-09 · stale

- **What it does:** Decomposes an image into intrinsic maps (albedo, normals, roughness, irradiance) and can re-synthesise the image under new lighting.
- **Good at:** Explicit lighting and material control.
- **Weak at:** Research release; licence unclear.
- **Research note (no link, unverified):** Mentioned in relighting surveys.
- **Links:** [Repo](https://github.com/zheng95z/rgbx)
- **Popularity:** 533 GitHub stars
- **Discussions that name it:** [1](https://github.com/zheng95z/rgbx/issues/9) · [2](https://github.com/zheng95z/rgbx/issues/11) · [3](https://github.com/zheng95z/rgbx/issues/7) · [4](https://github.com/zheng95z/rgbx/issues/5)

## Where to watch

- github.com/lllyasviel/IC-Light
- huggingface.co/dx8152
- huggingface.co/kontext-community
- github.com/gojasper/LBM
- r/StableDiffusion
