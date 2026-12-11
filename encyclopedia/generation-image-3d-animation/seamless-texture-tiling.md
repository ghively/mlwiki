# Seamless texture tiling

*Family: [Generation: image, 3D & animation](README.md) · 12 entries · maturity: early · researched 2026-12-02*

Makes images whose left/right and top/bottom edges match so they repeat without visible seams, either at generation time or as a post-process.

**Uses:** Game and 3D tileable textures; Wallpapers and patterns; Terrain and material maps; Repeating sprite backgrounds

## State of play

Seamless generation is still dominated by a UNet-era trick: circular padding in the convolution layers plus a circular VAE decode, packaged as ComfyUI-seamless-tiling and A1111's old 'Tiling' option. That trick does not carry to diffusion transformers, as the node's maintainer says; users ask for Flux, SD3 and Qwen Image support and get no commitment. For DiT models, people rely on LoRAs (a FLUX.1 seamless-texture LoRA, a Krea 2/MOSS/Z-Image albedo-tileable LoRA) and on post-processing: radial-mask offset-and-blend nodes, delighting plus seam repair, or inpaint along the wrap seam. Purpose-built models (StableMaterials, MatFuse, Ubisoft's texture stage) tile by design but are small, older or only partly released; classic procedural tools (Material Maker) and texture-synthesis algorithms (Resynthesizer, WFC) remain reliable. A tile that is seamless on its edges can still show repetition or uneven lighting.

## What's still missing

No model-patch method for DiTs equals the UNet circular-padding trick; no open model that natively generates tileable PBR at 1K-4K from text; a maintained seamless tool covering Flux.2, Z-Image, Qwen and MOSS does not exist.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ComfyUI-MakeSeamlessTexture](#comfyui-makeseamlesstexture) | classical-method | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple | no licence listed | maintained |
| [ComfyUI-Seamless-Texture (delight + tile)](#comfyui-seamless-texture-delight--tile) | classical-method | 1 GB | ≤16 GB | cpu, nvidia, amd, apple | no licence listed | active |
| [ComfyUI-seamless-tiling (circular padding + circular VAE)](#comfyui-seamless-tiling-circular-padding--circular-vae) | classical-method | 6 GB | ≤16 GB | cpu, nvidia, amd, apple | GPL-3.0 | maintained |
| [Dream Textures (Seamless option)](#dream-textures-seamless-option) | tool-app | 6 GB | ≤16 GB | nvidia, apple | GPL-3.0 | maintained |
| [Flux Seamless Texture LoRA](#flux-seamless-texture-lora) | neural-model | 8 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 (base is non-commercial) | maintained |
| [Resynthesizer (GIMP) / image quilting](#resynthesizer-gimp--image-quilting) | classical-method | 0.2 GB | ≤16 GB | cpu | GPL-3.0 | maintained |
| [Sint Albedo Tileable Textures LoRA](#sint-albedo-tileable-textures-lora) | neural-model | 10 GB | ≤16 GB | cpu, nvidia, amd, apple | Sint.fyi Model License plus base licence | active |
| [tgen (JS procedural texture generator)](#tgen-js-procedural-texture-generator) | classical-method | 0.1 GB | ≤16 GB | browser, cpu | see repo | maintained |
| [Ubisoft Generative Base Material (texture stage)](#ubisoft-generative-base-material-texture-stage) | neural-model | ? | ? | nvidia | research-only (CHORD); stage-1 licence not stated | active |
| [Wave Function Collapse](#wave-function-collapse) | classical-method | 0.1 GB | ≤16 GB | cpu, nvidia, amd, apple, browser, mcu | see repo (MIT-style, no SPDX) | maintained |
| [MatFuse (tileable svBRDF)](#matfuse-tileable-svbrdf) | neural-model | 3 GB | ≤16 GB | nvidia | MIT | stale |
| [StableMaterials (tileable mode)](#stablematerials-tileable-mode) | neural-model | 4 GB | ≤16 GB | nvidia | OpenRAIL | stale |

## Entries

### ComfyUI-MakeSeamlessTexture

**classical-method** · by SparknightLLC · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: no licence listed · released unknown · maintained

- **What it does:** Offset-and-blend nodes with a radial mask, pre-crop and lighting correction to make any image seamless; its README recommends klein 4B or Z-Image Turbo with the circular-VAE node first, then this to repair seams.
- **Good at:** Model-agnostic cleanup that works on DiT outputs.
- **Weak at:** Blends can look soft or smeary; 32 stars.
- **Research note (no link, unverified):** Author claims it is the only offline open implementation of the radial-mask web-tool technique.
- **Links:** [Repo](https://github.com/SparknightLLC/ComfyUI-MakeSeamlessTexture)
- **Popularity:** 33 GitHub stars

### ComfyUI-Seamless-Texture (delight + tile)

**classical-method** · by vanillasoap · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: no licence listed · released 2026-02 · active

- **What it does:** Custom nodes for texture delighting and seamless tiling for production PBR work.
- **Good at:** Combines de-lighting and tiling.
- **Weak at:** Tiny project (3 stars).
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/vanillasoap/ComfyUI-Seamless-Texture)
- **Popularity:** 3 GitHub stars

### ComfyUI-seamless-tiling (circular padding + circular VAE)

**classical-method** · by spinagon · n/a (a model patch) params · needs about 6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: GPL-3.0 · released unknown · maintained

- **What it does:** ComfyUI nodes that patch a UNet's convolutions and VAE to wrap, with independent X/Y tiling and an Offset Image node to check seams.
- **Good at:** Works with SD1.5/SDXL/Juggernaut-style UNets.
- **Weak at:** Does not work on DiT architectures; may degrade quality ('messes quality') in img2img; broken on some ComfyUI versions.
- **What people say:** Maintainer: 'Flux has a different architecture, so this trick doesn't work'; a user reports it flawless on SDXL; another asked for Qwen Image support and got 'I have no idea'.
- **Links:** [Repo](https://github.com/spinagon/ComfyUI-seamless-tiling)
- **Discussion:** [1](https://github.com/spinagon/ComfyUI-seamless-tiling/issues/11) · [2](https://github.com/spinagon/ComfyUI-seamless-tiling/issues/16) · [3](https://github.com/spinagon/ComfyUI-seamless-tiling/issues/15)
- **Popularity:** 297 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/spinagon/ComfyUI-seamless-tiling/issues/9) · [2](https://github.com/spinagon/ComfyUI-seamless-tiling/issues/7) · [3](https://github.com/spinagon/ComfyUI-seamless-tiling/issues/8) · [4](https://github.com/spinagon/ComfyUI-seamless-tiling/issues/17)

### Dream Textures (Seamless option)

**tool-app** · by Carson Katri · SD-based params · needs about 6 GB of memory (estimate) · runs on nvidia, apple · licence: GPL-3.0 · released 2022 · maintained

- **What it does:** Blender add-on running Stable Diffusion locally with a Seamless toggle, depth-to-image projection, inpaint and 4x upscale; >4 GB VRAM recommended.
- **Good at:** Blender-native tiling and projection.
- **Weak at:** SD-era models only; install issues dominate.
- **What people say:** ~8.3k stars; most-commented issues are Linux/Snap installs and model downloads.
- **Links:** [Repo](https://github.com/carson-katri/dream-textures)
- **Discussion:** [1](https://github.com/carson-katri/dream-textures/issues/446)
- **Popularity:** 8,284 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/carson-katri/dream-textures/issues/34) · [2](https://github.com/carson-katri/dream-textures/issues/422) · [3](https://news.ycombinator.com/item?id=35002250)

### Flux Seamless Texture LoRA

**neural-model** · by gokaygokay · LoRA on FLUX.1-dev params · needs about 8 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 (base is non-commercial) · released 2026 · maintained

- **What it does:** LoRA that generates tileable stone, wood, metal, fabric and foliage patterns with the trigger 'smlstxtr'.
- **Good at:** Seamless output without a model patch on a DiT.
- **Weak at:** Tied to FLUX.1-dev (non-commercial base); no listed limits.
- **Research note (no link, unverified):** ~54 likes.
- **Links:** [Hugging Face](https://huggingface.co/gokaygokay/Flux-Seamless-Texture-LoRA)
- **Family** (as declared on Hugging Face): adapter on [FLUX.1-dev (bf16 transformer)](../generation-image-3d-animation/text-to-image-general.md#flux1-dev-bf16-transformer)
- **Popularity:** 54 Hugging Face likes · 215 recent downloads · licence on record: apache-2.0

### Resynthesizer (GIMP) / image quilting

**classical-method** · by bootchk; research lineage · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2005 · maintained

- **What it does:** Patch-based texture synthesis for GIMP that fills and extends textures, including 'Make seamless'-style tiling.
- **Good at:** Deterministic, no GPU.
- **Weak at:** Repetition and artefacts on structured images.
- **What people say:** Users praise the Resynthesizer heal-selection tool, but one reports it heals only part of a selection. A PR was filed to keep the plugin working on GIMP 2.99.
- **Links:** [Repo](https://github.com/bootchk/resynthesizer)
- **Discussion:** [1](https://github.com/bootchk/resynthesizer/issues/63) · [2](https://github.com/bootchk/resynthesizer/pull/136)
- **Popularity:** 1,894 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/bootchk/resynthesizer/issues/30)

### Sint Albedo Tileable Textures LoRA

**neural-model** · by Sapiensinteticos · LoRA on Krea 2 / MOSS / Z-Image / Qwen 2.1 params · needs about 10 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Sint.fyi Model License plus base licence · released 2026-12 · active

- **What it does:** Flat, top-down unlit albedo LoRA with variants for Krea 2, MOSS-Image, Z-Image Turbo and Qwen-Image 2.1; some organic materials tile without a node.
- **Good at:** Game-ready albedo style on modern DiTs.
- **Weak at:** Albedo only, square only, seams vary (MOSS 1.0 does not wrap).
- **Research note (no link, unverified):** Brand-new; card candidly lists seam failures.
- **Links:** [Hugging Face](https://huggingface.co/Sapiensinteticos/Krea-2-Sint-Albedo-Tileable-Textures)
- **Family** (as declared on Hugging Face): adapter on [Krea 2 (Turbo / Raw)](../generation-image-3d-animation/text-to-image-general.md#krea-2-turbo--raw)
- **Popularity:** 66 recent downloads · licence on record: other

### tgen (JS procedural texture generator)

**classical-method** · by schalkt · needs about 0.1 GB of memory (estimate) · runs on browser, cpu · licence: see repo · released 2020 · maintained

- **What it does:** Browser-side seamless texture generator in JavaScript.
- **Good at:** Tiny and instant.
- **Weak at:** Procedural patterns only.
- **What people say:** One GitHub user found the generator hard to use because its functions and input parameters are undocumented, and asked for a help page or wiki.
- **Links:** [Repo](https://github.com/schalkt/tgen)
- **Discussion:** [1](https://github.com/schalkt/tgen/issues/15)
- **Popularity:** 124 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/schalkt/tgen/issues/3) · [2](https://github.com/schalkt/tgen/issues/23) · [3](https://github.com/schalkt/tgen/issues/8) · [4](https://github.com/schalkt/tgen/issues/33)

### Ubisoft Generative Base Material (texture stage)

**neural-model** · by Ubisoft La Forge · unknown params · memory need unknown · runs on nvidia · licence: research-only (CHORD); stage-1 licence not stated · released 2025-12 · active

- **What it does:** Stage 1 of the pipeline generates a seamless tileable 2D texture from text or sketches; CHORD then estimates PBR maps.
- **Good at:** Tileable synthesis feeding PBR.
- **Weak at:** Not clear that the first-stage weights are public; PBR stage is research-only.
- **Research note (no link, unverified):** Artists call the whole pipeline 'not production-ready yet'.
- **Links:** [Home](https://www.ubisoft.com/en-us/studio/laforge/news/1i3YOvQX2iArLlScBPqBZs/generative-base-material-an-opensource-prototype-for-pbr-material-estimation-debuting-at-siggraph-asia-2025)

### Wave Function Collapse

**classical-method** · by Maxim Gumin (mxgmn) · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, browser, mcu · licence: see repo (MIT-style, no SPDX) · released 2016 · maintained

- **What it does:** Constraint-solving algorithm that generates bitmaps and tilemaps from a single example with local pattern matching; periodic output is seamless.
- **Good at:** Perfectly tileable tilemaps and pixel textures.
- **Weak at:** Needs a good example and tuned patterns.
- **What people say:** One GitHub user shared build steps for running the project on a Mac with Mono, noting that it starts using the CPU once running.
- **Links:** [Repo](https://github.com/mxgmn/WaveFunctionCollapse)
- **Discussion:** [1](https://github.com/mxgmn/WaveFunctionCollapse/issues/3)
- **Popularity:** 25,589 GitHub stars
- **Discussions that name it:** [1](https://github.com/mxgmn/WaveFunctionCollapse/pull/10) · [2](https://github.com/mxgmn/WaveFunctionCollapse/issues/25) · [3](https://github.com/mxgmn/WaveFunctionCollapse/issues/19) · [4](https://github.com/mxgmn/WaveFunctionCollapse/issues/74)

### MatFuse (tileable svBRDF)

**neural-model** · by gvecchio · 0.4B params · needs about 3 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2024-06 · stale

- **What it does:** Tileable material generator with sketch, text, image and palette inputs.
- **Good at:** MIT, controllable.
- **Weak at:** Old, small.
- **What people say:** One thread asks whether a ComfyUI extension built for the older MatForger repo works with this model, and the author replies that the architecture is the same and the successor StableMaterials should be compatible.
- **Links:** [Hugging Face](https://huggingface.co/gvecchio/MatFuse)
- **Discussion:** [1](https://huggingface.co/gvecchio/MatFuse/discussions/1)
- **Popularity:** 8 Hugging Face likes · 78 recent downloads · licence on record: mit

### StableMaterials (tileable mode)

**neural-model** · by gvecchio · 0.9B params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: OpenRAIL · released 2024-06 · stale

- **What it does:** Feature-rolling inside UNet convolution and attention (tileable=True) for seamless PBR sets at 512 px.
- **Good at:** Tiles by construction.
- **Weak at:** 512 px; older.
- **Research note (no link, unverified):** Small following.
- **Links:** [Hugging Face](https://huggingface.co/gvecchio/StableMaterials)
- **Popularity:** 37 Hugging Face likes · 922 recent downloads · licence on record: openrail
- **How it works, from the project's page** (picked by a model, not rewritten): “StableMaterials is a diffusion-based model designed for generating photorealistic physical-based rendering (PBR) materials.” “This model integrates semi-supervised learning with Latent Diffusion Models (LDMs) to produce high-resolution, tileable material maps from text or image prompts.” [source](https://huggingface.co/gvecchio/StableMaterials)

## Where to watch

- spinagon/ComfyUI-seamless-tiling issues
- ComfyUI node registry search 'seamless'
- Civitai 'tileable' LoRAs for MOSS/Krea 2/Z-Image
- gvecchio on the Hub
- Material Maker releases
