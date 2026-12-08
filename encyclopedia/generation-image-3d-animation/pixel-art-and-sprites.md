# Pixel art and sprites

*Family: [Generation: image, 3D & animation](README.md) · 26 entries · maturity: moving-fast · researched 2026-12-02*

Produces or cleans up small-grid pixel art (icons, sprites, tiles) either by drawing natively on a tiny pixel grid or by repairing the 'fake pixel' output of ordinary image models.

**Uses:** Game icons and item sprites; Placeholder and prototype game art; Cleaning AI-generated 'pixel art' into a real pixel grid; Palette-limited retro art

## State of play

Two camps coexist. Native pixel models (RD Flow 64, LiliPixel, the pixelsprite autoregressive pair, sprite-diffusion, pixel-forge) draw the real grid directly and run in 0.1-2 GB, even on phones and in browsers; most are non-commercial or very new. The other camp is style LoRAs on general image models (SDXL, FLUX.2 klein, Z-Image Turbo, Krea 2, MOSS-Image) that draw at 1024 px and need a downscale step. Because general models draw 'fake' pixels (blurry blocks, drifting grid), a whole family of classical clean-up tools (proper-pixel-art, unfake, PixelOE, pyxelate) is still widely used and is often the real quality step. Open problem: consistent palettes, commercial-safe training data, and licences; several of the small native models are non-commercial or trained partly on outputs of restricted models. A second tier of tiny from-scratch models has appeared on the Hub (a 50M icon model, a 190M model, 16x16 LoRAs), mostly trained on CC0 sprites, which is the cleanest route if licence matters. Search over sprite libraries is also now covered by a 39M pixel-art CLIP.

## What's still missing

No commercially clean native pixel model above 64x64: RD Flow 64 and the pixelsprite pair are non-commercial, LiliPixel's OpenMDW terms need review, and the permissive ones (sprite-diffusion, pixel-forge) are toys. No open model enforces a user-supplied palette and a consistent tile style across a set.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ComfyUI-PixelArt-Detector](#comfyui-pixelart-detector) | tool-app | 0.1 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [Dotsmith](#dotsmith) | tool-app | ? | ? | nvidia | MIT (free desktop app, Windows; own Rust + CUDA engine) | active |
| [Krea 2 Pixel Art LoRAs (32/64/128)](#krea-2-pixel-art-loras-3264128) | neural-model | ? | ? | nvidia | MIT (LoRA); base Krea 2 has its own gated 'other' licence | active |
| [Krea 2 PixelArt 16x16 (Angais, single-icon and 2x2 sheet LoRAs)](#krea-2-pixelart-16x16-angais-single-icon-and-2x2-sheet-loras) | neural-model | ? | ? | nvidia | Krea 2 Community Licence (custom, link on card) | active |
| [LiliPixel-V1-190M](#lilipixel-v1-190m) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple, phone | OpenMDW-1.1 | active |
| [MOSS-Image PixelArt 16x16](#moss-image-pixelart-16x16) | neural-model | 10 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [Pixel art LoRA for FLUX.2 klein 4B](#pixel-art-lora-for-flux2-klein-4b) | neural-model | 8 GB | ≤16 GB | nvidia, apple | unstated on card (base FLUX.2 klein 4B is Apache-2.0) | active |
| [Pixel Art Redmond (SD 1.5 / SDXL / FLUX.2 klein 9B LoRAs)](#pixel-art-redmond-sd-15--sdxl--flux2-klein-9b-loras) | neural-model | 4 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 on the klein 9B card; older SD LoRAs inherit their base licence | maintained |
| [Pixel Art Sprite LoRA for FLUX.2-klein-4B (Limbicnation)](#pixel-art-sprite-lora-for-flux2-klein-4b-limbicnation) | neural-model | 8 GB | ≤16 GB | nvidia, apple | Apache-2.0 (card); trained on CC0 public-domain data per the card | active |
| [Pixel Art Style LoRA for Z-Image Turbo](#pixel-art-style-lora-for-z-image-turbo) | neural-model | 12 GB | ≤16 GB | nvidia, apple, amd | Apache-2.0 | maintained |
| [Pixel Art XL (LoRA)](#pixel-art-xl-lora) | neural-model | 6 GB | ≤16 GB | nvidia, amd, apple, cpu | CreativeML OpenRAIL-M | maintained |
| [pixel-forge](#pixel-forge) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | Unlicense | active |
| [pixelart-50m](#pixelart-50m) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [PixelOE](#pixeloe) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [pixelsprite canvas v3](#pixelsprite-canvas-v3) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, browser | CC-BY-NC-4.0 (non-commercial) | active |
| [proper-pixel-art](#proper-pixel-art) | library | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [pyxelate](#pyxelate) | classical-method | 0.1 GB | ≤16 GB | cpu | MIT | maintained |
| [RD Flow 64](#rd-flow-64) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple | custom rd-flow-64-model-license; non-commercial, may not sell the model, access to it or derivatives | active |
| [sprite-diffusion](#sprite-diffusion) | neural-model | 0.1 GB | ≤16 GB | cpu, browser, nvidia | Apache-2.0 | active |
| [SpriteKiln](#spritekiln) | tool-app | ? | ? | apple, nvidia | GPL-3.0 | active |
| [TinyCLIP-39M-PixelArt](#tinyclip-39m-pixelart) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | active |
| [unfake.js / unfake.py](#unfakejs--unfakepy) | library | 0.1 GB | ≤16 GB | browser, cpu | MIT | active |
| [pixelsprite canvas v2](#pixelsprite-canvas-v2) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, browser | CC-BY-NC-4.0 (non-commercial; training data included Qwen-Image outputs) | superseded |
| [PixelWave FLUX.1-dev](#pixelwave-flux1-dev) | neural-model | 12 GB | ≤16 GB | nvidia, apple, amd | FLUX.1-dev non-commercial licence | stale |
| [SD PixelArt SpriteSheet Generator](#sd-pixelart-spritesheet-generator) | neural-model | 4 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 | superseded |
| [sprite-flow](#sprite-flow) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | MIT | stale |

## Entries

### ComfyUI-PixelArt-Detector

**tool-app** · by dimtoneff (community) · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023-08 · maintained

- **What it does:** ComfyUI nodes (built on Astropulse's pixeldetector) to downscale, re-palette and restore pixel art from SDXL images.
- **Good at:** Drop-in clean-up and palette-swapping inside a ComfyUI graph.
- **Weak at:** Breaks when ComfyUI changes; the top issues are import failures and missing-dependency errors.
- **What people say:** Users report repeated import/dependency failures after ComfyUI updates; the maintainer confirms upstream changes broke an input and points to older Comfy commits as a workaround.
- **Links:** [Repo](https://github.com/dimtoneff/ComfyUI-PixelArt-Detector)
- **Discussion:** [1](https://github.com/dimtoneff/ComfyUI-PixelArt-Detector/issues/8)
- **Popularity:** 457 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/dimtoneff/ComfyUI-PixelArt-Detector/issues/28) · [2](https://github.com/dimtoneff/ComfyUI-PixelArt-Detector/issues/2) · [3](https://github.com/dimtoneff/ComfyUI-PixelArt-Detector/issues/6) · [4](https://github.com/dimtoneff/ComfyUI-PixelArt-Detector/issues/10)

### Dotsmith

**tool-app** · by michyaraque (community) · n/a (bundles Qwen-Image 2.1, Krea 2, LiliPixel, RD Flow) params · memory need unknown · runs on nvidia · licence: MIT (free desktop app, Windows; own Rust + CUDA engine) · released 2026-11 · active

- **What it does:** A native desktop pixel-art studio that makes sprites (16-192 px, transparent), item packs, wall sets, 8-frame walk cycles in 1 or 4 directions, variants, angle changes and region repaints, all locally.
- **Good at:** One app that front-ends several local models and exports GIFs; no account or per-image cost.
- **Weak at:** Windows and NVIDIA only; days old with only a handful of stars.
- **Research note (no link, unverified):** Too new for outside discussion; only dependency-bump PRs on the tracker.
- **Links:** [Repo](https://github.com/michyaraque/dotsmith)
- **Popularity:** 6 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Dotsmith is a desktop app for making game-ready pixel art.” [source](https://github.com/michyaraque/dotsmith)

### Krea 2 Pixel Art LoRAs (32/64/128)

**neural-model** · by e-n-v-y (community) · LoRA (0.07 GB each) on Krea 2 Raw (12.8B) params · memory need unknown · runs on nvidia · licence: MIT (LoRA); base Krea 2 has its own gated 'other' licence · released 2026-09 · active

- **What it does:** Three LoRAs for the Krea 2 image model that draw 32x32, 64x64 or 128x128 style pixel art at 1024 px; the author recommends a companion ComfyUI refiner node for post-processing.
- **Good at:** Higher-fidelity pixel looks than older SDXL LoRAs.
- **Weak at:** The 12.8B base needs 8-bit or GGUF-style quantization to fit 16 GB; base weights are gated.
- **Research note (no link, unverified):** Popular on the Hub (about 4,500 downloads, 68 likes); the author says the 64x64 version works best without the trigger word.
- **Links:** [Hugging Face](https://huggingface.co/e-n-v-y/Krea-2-Pixel-Art) · [Repo](https://github.com/envy-ai/ComfyUI-Krea2-Pixel-Art-Refiner)
- **Family** (as declared on Hugging Face): adapter on [krea/Krea-2-Raw](https://huggingface.co/krea/Krea-2-Raw)
- **Popularity:** 38 GitHub stars · 69 Hugging Face likes · 5,121 recent downloads · licence on record: mit

### Krea 2 PixelArt 16x16 (Angais, single-icon and 2x2 sheet LoRAs)

**neural-model** · by Angais (community) · LoRAs on Krea 2 (Turbo) params · memory need unknown · runs on nvidia · licence: Krea 2 Community Licence (custom, link on card) · released 2026-11 · active

- **What it does:** Two LoRAs that draw 16x16 pixel-art game icons with dark outlines on a flat magenta key colour, one icon or a 2x2 sheet; you sample one pixel from each 32x32 block and key out the magenta.
- **Good at:** Small icon sets with consistent outlines; objects outside the training set (snowman, anchor, teapot) reportedly come out as well as trained ones; 8 steps, no guidance.
- **Weak at:** Needs the Krea 2 base (size not confirmed here, so footprint is unknown); fixed 16x16 grid and a licence that is not OSI-open.
- **Research note (no link, unverified):** Same author as the MOSS-Image 16x16 LoRA and the large Angais pixel-art atlas dataset; uptake is modest (about 800 downloads) and no threads were found.
- **Links:** [Hugging Face](https://huggingface.co/Angais/Krea-2-PixelArt-16x16)
- **Family** (as declared on Hugging Face): adapter on [krea/Krea-2-Raw](https://huggingface.co/krea/Krea-2-Raw)
- **Popularity:** 21 Hugging Face likes · 784 recent downloads · licence on record: other

### LiliPixel-V1-190M

**neural-model** · by Pinkstack · 0.19B (frozen 0.35B text encoder downloaded separately) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: OpenMDW-1.1 · released 2026-11 · active

- **What it does:** A from-scratch single-stream diffusion transformer that generates native 16x16, 32x32 or 64x64 RGBA pixel art from text, in about 1 GB with BF16.
- **Good at:** Tiny native sprites and icons; extremely cheap to run; a community port runs it on a low-end 32-bit Android phone CPU.
- **Weak at:** Nothing above 64x64; prompts truncated at 96 tokens; 64x64 on very weak hardware is slow.
- **What people say:** A community member reported adapting it to run CPU-only on a low-end 32-bit Samsung Galaxy A02 with a NumPy/OpenBLAS port; the author called it a cool edge showcase and noted 64x64 is the demanding size.
- **Links:** [Hugging Face](https://huggingface.co/Pinkstack/LiliPixel-V1-190M)
- **Discussion:** [1](https://huggingface.co/Pinkstack/LiliPixel-V1-190M/discussions/2)
- **Popularity:** 71 Hugging Face likes · 1,083 recent downloads · licence on record: openmdw-1.1

### MOSS-Image PixelArt 16x16

**neural-model** · by Angais (community) · LoRA (0.15 GB) on MOSS-Image-Base (5.1B) params · needs about 10 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** A LoRA that draws 16x16 pixel-art game icons, one item per image with dark outline and flat shading, on a flat magenta background that a colour key removes cleanly (including holes in handles and rings).
- **Good at:** Icon sets with easy cut-out; Apache-2.0 base and data synthesised from another open model.
- **Weak at:** Icons only, 16x16 grid, a base model that is new and less supported than SDXL/FLUX.
- **Research note (no link, unverified):** Modest uptake so far (about 1,300 downloads); no threads found.
- **Links:** [Hugging Face](https://huggingface.co/Angais/MOSS-Image-PixelArt-16x16) · [Repo](https://github.com/OpenMOSS/MOSS-Image)
- **Family** (as declared on Hugging Face): adapter on [MOSS-Image (text placement via JSON)](../generation-image-3d-animation/typography-and-visual-text-rendering-in-images-anytext-glyph-byt5.md#moss-image-text-placement-via-json)
- **Popularity:** 3,157 GitHub stars · 30 Hugging Face likes · 1,370 recent downloads · licence on record: apache-2.0

### Pixel art LoRA for FLUX.2 klein 4B

**neural-model** · by adirik (community) · LoRA on FLUX.2 klein 4B (3.9B) params · needs about 8 GB of memory (estimate) · runs on nvidia, apple · licence: unstated on card (base FLUX.2 klein 4B is Apache-2.0) · released 2026-08 · active

- **What it does:** A trigger-word (PXART4) pixel-art LoRA for the 4B FLUX.2 klein model, one of several klein pixel LoRAs; AssetFurnace notes a 'klein Light' build at about 5 GB.
- **Good at:** Small base model (fits well under 16 GB) with Apache-2.0 terms and image-edit abilities that SpriteKiln uses for rotations and inpainting.
- **Weak at:** Licence of the LoRA itself is not stated on the card.
- **Research note (no link, unverified):** Few downloads so far; most practical use is through packaged workflows such as SpriteKiln and Dotsmith rather than the raw LoRA.
- **Links:** [Hugging Face](https://huggingface.co/adirik/pixel-art-lora-flux.2-klein-4B) · [Repo](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B)
- **Family** (as declared on Hugging Face): adapter on [black-forest-labs/FLUX.2-klein-base-4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B)
- **Popularity:** 1,166 Hugging Face likes · 2,351 recent downloads · licence on record: apache-2.0

### Pixel Art Redmond (SD 1.5 / SDXL / FLUX.2 klein 9B LoRAs)

**neural-model** · by artificialguybr · LoRAs (SD1.5, SDXL, klein 9B bases) params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 on the klein 9B card; older SD LoRAs inherit their base licence · released 2023-2026 · maintained

- **What it does:** A long-running family of pixel-art style LoRAs, refreshed in 2026 for FLUX.2 klein 9B, so one author covers old SD 1.5 hardware through current bases.
- **Good at:** A general retro 8/16-bit look with a trigger word; the SD 1.5 version runs on very small GPUs.
- **Weak at:** Style, not true pixel grids; the klein 9B base is about 18 GB in bf16 so it needs a quantised build to fit 16 GB.
- **Research note (no link, unverified):** Among the most-liked pixel-art LoRAs on the Hub (about 90 likes on the main repo); common first stop in ComfyUI pixel workflows.
- **Links:** [Hugging Face](https://huggingface.co/artificialguybr/PixelArtRedmond)
- **Family** (as declared on Hugging Face): adapter on [Stable Diffusion XL 1.0 + Illustrious / NoobAI-XL](../generation-image-3d-animation/text-to-image-general.md#stable-diffusion-xl-10--illustrious--noobai-xl)
- **Popularity:** 90 Hugging Face likes · 1,733 recent downloads · licence on record: creativeml-openrail-m

### Pixel Art Sprite LoRA for FLUX.2-klein-4B (Limbicnation)

**neural-model** · by Limbicnation (community) · LoRA on a 4B base params · needs about 8 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 (card); trained on CC0 public-domain data per the card · released 2026 · active

- **What it does:** A LoRA for the distilled FLUX.2 klein 4B model that makes 512x512 RGBA pixel-art character sprites on transparent backgrounds in four steps.
- **Good at:** Quick character and monster sprite drafts with a clean trigger-phrase workflow ("pixel art sprite, ... game asset, transparent background"); training data stated to be fully public domain.
- **Weak at:** Output is a pixel-style render at 512x512, not a true small pixel grid, so it still wants a down-scaler such as proper-pixel-art or PixelOE; diffusers needs a recent git build.
- **Research note (no link, unverified):** The card pitches it at Godot and Unity users who want no copyright worry; it is a newer, more permissive alternative to the adirik klein LoRA, and no community threads were found yet.
- **Links:** [Hugging Face](https://huggingface.co/Limbicnation/pixel-art-lora)
- **Family** (as declared on Hugging Face): adapter on [FLUX.2 klein 4B](../generation-image-3d-animation/text-to-image-general.md#flux2-klein-4b)
- **Popularity:** 68 Hugging Face likes · 11,462 recent downloads · licence on record: apache-2.0

### Pixel Art Style LoRA for Z-Image Turbo

**neural-model** · by tarn59 (community) · LoRA (0.17 GB) on Z-Image Turbo (6.2B) params · needs about 12 GB of memory (estimate) · runs on nvidia, apple, amd · licence: Apache-2.0 · released 2025-11 · maintained

- **What it does:** A pixel-art style LoRA for the Apache-licensed Z-Image Turbo model; trigger phrase 'Pixel art style.'
- **Good at:** Permissive licence chain and a base model that fits in 12-16 GB; used inside the SpriteKiln ComfyUI pack for text-to-pixel-art.
- **Weak at:** Draws at full resolution, so it still needs a grid-snap clean-up step.
- **Research note (no link, unverified):** About 18,000 downloads, which makes it one of the more used Z-Image LoRAs of any kind.
- **Links:** [Hugging Face](https://huggingface.co/tarn59/pixel_art_style_lora_z_image_turbo)
- **Family** (as declared on Hugging Face): adapter on [Z-Image-Turbo](../ecosystems-hubs-catalogs/modelscope.md#z-image-turbo)
- **Popularity:** 61 Hugging Face likes · 18,595 recent downloads · licence on record: apache-2.0

### Pixel Art XL (LoRA)

**neural-model** · by nerijs · LoRA on SDXL (0.17 GB file) params · needs about 6 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: CreativeML OpenRAIL-M · released 2023-08 · maintained

- **What it does:** The most-downloaded pixel-art LoRA for SDXL; generates 1024 px images that you downscale 8x with nearest neighbour to get the pixel look; pairs with an LCM LoRA for 8-step generation.
- **Good at:** Wide ecosystem support, easy in ComfyUI/A1111, runs on a 6-8 GB GPU.
- **Weak at:** Output is a 'fake' pixel grid until you downscale; a community thread asks how to get 16x16 or 32x32 directly (the model does not do that).
- **What people say:** A commenter shared a tip: after the 8x nearest downscale, remap every pixel to a fixed console palette (PICO-8, Game Boy, CGA, EGA) in OKLab with light Floyd-Steinberg dithering to remove near-duplicate colours.
- **Links:** [Hugging Face](https://huggingface.co/nerijs/pixel-art-xl)
- **Family** (as declared on Hugging Face): adapter on [Stable Diffusion XL 1.0 + Illustrious / NoobAI-XL](../generation-image-3d-animation/text-to-image-general.md#stable-diffusion-xl-10--illustrious--noobai-xl)
- **Discussion:** [1](https://huggingface.co/nerijs/pixel-art-xl/discussions/24) · [2](https://huggingface.co/nerijs/pixel-art-xl/discussions/21)
- **Popularity:** 671 Hugging Face likes · 41,918 recent downloads · licence on record: creativeml-openrail-m
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=39476043)

### pixel-forge

**neural-model** · by cochranblock (community) · 1M-17M (three models, EDM diffusion) params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: Unlicense · released 2026-03 · active

- **What it does:** A pure-Rust trainer and runner for three tiny Karras-EDM diffusion models that generate 32x32 pixel-art sprites on CPU, Metal, CUDA or Vulkan, with no Python and no cloud.
- **Good at:** Offline, dependency-free generation; the Hacker News title advertises it as a pixel-art diffusion app running on a mobile phone.
- **Weak at:** Fixed 32x32 output; a pull request documents Windows installation blockers and unavailable model assets.
- **What people say:** Posted to Hacker News with almost no discussion (3 points, 1 comment); the only issue-tracker activity is a PR about Windows install problems and missing model files.
- **Links:** [Repo](https://github.com/cochranblock/pixel-forge) · [Home](https://cochranblock.github.io/pixel-forge/)
- **Discussion:** [1](https://github.com/cochranblock/pixel-forge/pull/1)
- **Popularity:** 14 GitHub stars · licence on record: Unlicense
- **How it works, from the project's page** (picked by a model, not rewritten): “Trains and runs Karras EDM diffusion models that generate 32×32 pixel art sprites.” [source](https://github.com/cochranblock/pixel-forge)

### pixelart-50m

**neural-model** · by azygod (community) · 49.8M (plus frozen CLIP ViT-B/32 text encoder) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2026-10 · active

- **What it does:** A small flow-matching UNet trained from scratch on about 175,000 sprites that draws native 32x32 RGBA game icons with transparent backgrounds; output is thresholded and quantised to at most 16 colours.
- **Good at:** Single-object icons (potions, armchairs, crowns, slimes) on a laptop CPU; clean native pixel grids with real transparency; style prefixes that switch to the look of one CC0 source pack.
- **Weak at:** Fixed 32x32 size and one object per prompt; no characters in poses, scenes or animation; vocabulary limited to what the training sprites cover.
- **Research note (no link, unverified):** The card is candid about scope (icons only, CPU is slow but works) and the training data is almost all CC0, which makes it one of the few commercially clean pixel models; Hub traction is small so far and no forum threads were found.
- **Links:** [Hugging Face](https://huggingface.co/azygod/pixelart-50m) · [Home](https://huggingface.co/datasets/azyg0s/pixelart-172k)
- **Popularity:** 4 Hugging Face likes · 327 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “A small text-to-image model that draws 32×32 RGBA pixel-art game icons with transparent backgrounds.” [source](https://huggingface.co/azygod/pixelart-50m)

### PixelOE

**library** · by KohakuBlueleaf · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2024-03 · maintained

- **What it does:** Contrast-aware outline expansion: a detail-preserving way to pixelize any image to a chosen pixel size.
- **Good at:** Keeps small features and outlines visible when shrinking photos or renders to pixel art.
- **Weak at:** Install friction on newer Python versions (the most-commented issue is a Python 3.11 error).
- **What people say:** Around 600 stars; a ComfyUI wrapper, browser JS port and GLSL shader exist, which suggests wide reuse.
- **Links:** [Repo](https://github.com/KohakuBlueleaf/PixelOE)
- **Discussion:** [1](https://github.com/KohakuBlueleaf/PixelOE/issues/2)
- **Popularity:** 614 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “PixelOE is a Python library that generates high-quality pixel art from standard images using a novel, contrast-aware approach.” [source](https://github.com/KohakuBlueleaf/PixelOE)
- **Discussions that name it:** [1](https://github.com/KohakuBlueleaf/PixelOE/issues/17) · [2](https://github.com/KohakuBlueleaf/PixelOE/issues/9) · [3](https://github.com/KohakuBlueleaf/PixelOE/issues/7) · [4](https://github.com/KohakuBlueleaf/PixelOE/issues/3)

### pixelsprite canvas v3

**neural-model** · by ihor-umanets (community) · 101M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: CC-BY-NC-4.0 (non-commercial) · released 2026-11 · active

- **What it does:** An autoregressive transformer that writes a 16x16 or 32x32 sprite pixel by pixel from a caption, choosing one of 1,024 palette colours or transparent per pixel; 'with outline' or 'no outline' in the caption controls the outline.
- **Good at:** Small sprites with optional silhouette-locked colouring; multilingual captions; ONNX export for browsers.
- **Weak at:** Only 16/32 px (24 px is a window in a 32 px canvas); non-commercial licence; supersedes canvas v2 (older 39M version).
- **Research note (no link, unverified):** Too new for forum threads (about 160 downloads at check time); its sibling AnimGPT v3 is the intended animation partner.
- **Links:** [Hugging Face](https://huggingface.co/ihor-umanets/pixelsprite-canvas-v3)
- **Popularity:** 3 Hugging Face likes · 171 recent downloads · licence on record: cc-by-nc-4.0

### proper-pixel-art

**library** · by KennethJAllen (community) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2024-09 · active

- **What it does:** A Python tool (CLI and web upload) that detects the real pixel grid in blurry AI pixel art, images or video and snaps it to true pixels.
- **Good at:** Fixing fake-pixel output from diffusion models with no GPU; actively maintained.
- **Weak at:** Palette quantization can shift colours on some inputs; a documented counter-example shows colours drifting even with a high -c value.
- **What people say:** Issue threads show active maintenance: one user found colours shifted and the author explained the trade-off between quantizer methods (fast octree vs k-means) and test-case results.
- **Links:** [Repo](https://github.com/KennethJAllen/proper-pixel-art)
- **Discussion:** [1](https://github.com/KennethJAllen/proper-pixel-art/issues/12)
- **Popularity:** 617 GitHub stars · licence on record: MIT
- **When to use it, from the project's page** (picked by a model, not rewritten): “Converts noisy, high-resolution pixel-art-style images (from generative models or low-quality web uploads) into clean, true-resolution assets.” [source](https://github.com/KennethJAllen/proper-pixel-art)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46731103) · [2](https://github.com/KennethJAllen/proper-pixel-art/issues/19) · [3](https://github.com/KennethJAllen/proper-pixel-art/issues/69)

### pyxelate

**classical-method** · by sedthh (community) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2020 · maintained

- **What it does:** Classic Python class that downsamples a photo to pixel art using histogram-of-gradients patching and Bayesian Gaussian-mixture palette fitting.
- **Good at:** No neural net, predictable output, works offline on any CPU.
- **Weak at:** Aimed at photos rather than repairing AI output; slower than newer tools and reported hard to set up for non-Python users.
- **What people say:** Beginner issue threads show non-Python users struggle with installation; a community helper had to walk one through installing Python and pip from git.
- **Links:** [Repo](https://github.com/sedthh/pyxelate)
- **Discussion:** [1](https://github.com/sedthh/pyxelate/issues/23)
- **Popularity:** 1,720 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Super Pyxelate converts images to 8-bit pixel art.” “Pyxelate downsamples images by (iteratively) dividing it to 3x3 tiles and calculating the orientation of edges inside them.” [source](https://github.com/sedthh/pyxelate)
- **Discussions that name it:** [1](https://github.com/sedthh/pyxelate/pull/27)

### RD Flow 64

**neural-model** · by Retro Diffusion · 0.27B (plus a 3.1B text encoder cut from Qwen3-VL-4B, read on CPU) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: custom rd-flow-64-model-license; non-commercial, may not sell the model, access to it or derivatives · released 2026-11 · active

- **What it does:** A flow-matching model that works directly on a 64x64 grid and picks each pixel from a palette it generates with the image, so output is real pixel art with true transparency.
- **Good at:** Clean 64x64 sprites and small scenes with limited palettes; fast on small hardware (a 2 GB GPU, a laptop CPU, an 8 GB Mac mini).
- **Weak at:** Fixed 64x64 size; licence forbids commercial sale of the model and fine-tunes.
- **What people say:** Very new (released days before this check); the model page only had a request for a Spaces demo so far, so public practitioner feedback is thin. Dotsmith (a pixel-art studio app) already lists it as one of its engines.
- **Links:** [Hugging Face](https://huggingface.co/Retro-Diffusion/rd-flow-64) · [Repo](https://github.com/Retro-Diffusion/rd-flow-64) · [Home](https://retrodiffusion.ai)
- **Discussion:** [1](https://huggingface.co/Retro-Diffusion/rd-flow-64/discussions/1)
- **Popularity:** 78 GitHub stars · 62 Hugging Face likes · 6,207 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50665115)

### sprite-diffusion

**neural-model** · by Cyronius (community) · 24M params · needs about 0.1 GB of memory (estimate) · runs on cpu, browser, nvidia · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** A small category-conditioned rectified-flow transformer that draws 32x32 RGBA sprites from one of eight class labels, with ONNX exports that run in a browser.
- **Good at:** A tiny, permissively licensed browser sprite toy and a clear small-model teaching example.
- **Weak at:** Not a text model: only eight category labels.
- **Research note (no link, unverified):** No forum discussion found; zero downloads at check time.
- **Links:** [Hugging Face](https://huggingface.co/Cyronius/sprite-diffusion) · [Repo](https://github.com/Cyronius/model-experiments/tree/main/sprite-diffusion)
- **Popularity:** 4 GitHub stars · 6 Hugging Face likes · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “A 24.2M-parameter, category-conditioned rectified-flow transformer for 32×32 RGBA pixel-art sprites.” [source](https://huggingface.co/Cyronius/sprite-diffusion)

### SpriteKiln

**tool-app** · by brunocpf (community) · n/a (ComfyUI pack; Z-Image Turbo, FLUX.2 klein, Qwen-Image-Edit) params · memory need unknown · runs on apple, nvidia · licence: GPL-3.0 · released 2026-10 · active

- **What it does:** A ComfyUI node pack with 41 nodes and 30 workflows for local text-to-pixel-art, image-to-pixel-art, rotations, spritesheets, tilesets, equipment layers, cutout-rig parts and normal maps, modelled on hosted tools like Retro Diffusion and PixelLab.
- **Good at:** The most complete open local equivalent of the hosted pixel-art services; Apple Silicon tested.
- **Weak at:** About 73 GB of models for the full install; developed on a 48 GB M5 Pro and NVIDIA is untested per the README.
- **Research note (no link, unverified):** Quick traction (about 40 stars in its first week); no issue threads yet.
- **Links:** [Repo](https://github.com/brunocpf/spritekiln)
- **Popularity:** 43 GitHub stars · licence on record: GPL-3.0

### TinyCLIP-39M-PixelArt

**neural-model** · by tomaarsen (Hugging Face) · 39M (text tower exported separately) params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** A CLIP-style embedder fine-tuned on a 1.4M pixel-art image atlas so short English descriptions find matching pixel-art images; Matryoshka sizes 512/256/128.
- **Good at:** Searching and de-duplicating a large sprite or icon library by text on CPU; text-only tower available for cheap query encoding.
- **Weak at:** A retrieval model, not a generator; English only; tuned to pixel art, so general photos search worse.
- **Research note (no link, unverified):** A clean reference example of fine-tuning a tiny CLIP for a niche art style; practitioners would use it as the search layer over a generated sprite library. No outside threads found.
- **Links:** [Hugging Face](https://huggingface.co/tomaarsen/TinyCLIP-39M-PixelArt)
- **Family** (as declared on Hugging Face): fine-tuned from [wkcn/TinyCLIP-ViT-39M-16-Text-19M-YFCC15M](https://huggingface.co/wkcn/TinyCLIP-ViT-39M-16-Text-19M-YFCC15M)
- **Popularity:** 12 Hugging Face likes · 1,091 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “This is a Sentence Transformers model fine-tuned from TinyCLIP-ViT-39M on Angais/pixel-art-atlas-1.4m for finding pixel-art images from short English descriptions.” [source](https://huggingface.co/tomaarsen/TinyCLIP-39M-PixelArt)

### unfake.js / unfake.py

**library** · by jenissimo / painebenjamin (community) · needs about 0.1 GB of memory (estimate) · runs on browser, cpu · licence: MIT · released 2025-07 · active

- **What it does:** Browser (unfake.js) and Python (unfake.py) tools that turn fake or blurry AI pixel art and vector images into pixel-perfect art with scale detection, downscale and palette options; wrapped as ComfyUI nodes.
- **Good at:** Runs entirely in the browser; the maintainer responds fast (raised the colour cap to 1024 within a day of a request).
- **Weak at:** Quality depends on picking the right downscale method per image.
- **What people say:** Over 1,000 stars on GitHub; users report that it works well and the maintainer ships requested options quickly.
- **Links:** [Repo](https://github.com/jenissimo/unfake.js)
- **Discussion:** [1](https://github.com/jenissimo/unfake.js/issues/2)
- **Popularity:** 1,004 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/jenissimo/unfake.js/pull/1)

### pixelsprite canvas v2

**neural-model** · by ihor-umanets (community) · 39M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: CC-BY-NC-4.0 (non-commercial; training data included Qwen-Image outputs) · released 2026-11 · superseded

- **What it does:** The first version of the autoregressive pixel-by-pixel sprite drawer, 2.6x smaller than v3.
- **Good at:** Fast tiny sprite drafts from a caption.
- **Weak at:** Superseded by canvas v3; outline is not a caption word; non-commercial.
- **Research note (no link, unverified):** No community threads found; superseded within weeks by v3.
- **Links:** [Hugging Face](https://huggingface.co/ihor-umanets/pixelsprite-canvas-v2)
- **Popularity:** 12 Hugging Face likes · 500 recent downloads · licence on record: cc-by-nc-4.0

### PixelWave FLUX.1-dev

**neural-model** · by mikeyandfriends (community) · 12B fine-tune params · needs about 12 GB of memory (estimate) · runs on nvidia, apple, amd · licence: FLUX.1-dev non-commercial licence · released 2024-10 · stale

- **What it does:** A general-purpose art/photo fine-tune of FLUX.1-dev popular with pixel-art users.
- **Good at:** Painterly and stylised looks on a 12 GB-class card with 8-bit weights.
- **Weak at:** Not pixel-grid aware; non-commercial base licence; overtaken by klein/Z-Image-based options.
- **Research note (no link, unverified):** About 200 likes; used mostly as a style checkpoint in ComfyUI rather than a dedicated sprite tool.
- **Links:** [Hugging Face](https://huggingface.co/mikeyandfriends/PixelWave_FLUX.1-dev_03)
- **Popularity:** 196 Hugging Face likes · 2,677 recent downloads · licence on record: other

### SD PixelArt SpriteSheet Generator

**neural-model** · by Onodofthenorth · SD 1.x checkpoint (0.86B) params · needs about 4 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 · released 2022-11 · superseded

- **What it does:** An early Stable Diffusion checkpoint that makes pixel-art sprite sheets showing a character from four angles; the author suggests merging with a character model and mirroring left/right.
- **Good at:** Historic reference for four-angle sheets on very modest GPUs.
- **Weak at:** Murky colours, needs manual clean-up and background removal; replaced by FLUX.2 klein LoRAs and native pixel models.
- **Research note (no link, unverified):** Still among the most-liked pixel/sprite repos on the Hub (several hundred likes) but largely a legacy pick now.
- **Links:** [Hugging Face](https://huggingface.co/Onodofthenorth/SD_PixelArt_SpriteSheet_Generator)
- **Popularity:** 469 Hugging Face likes · 2,623 recent downloads · licence on record: apache-2.0

### sprite-flow

**neural-model** · by mradovic38 (community) · unknown params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2025-07 · stale

- **What it does:** A flow-based generative model for unguided generation of 128x128 RGBA pixel-art characters (no text prompt).
- **Good at:** A compact study of unconditional sprite generation at 128x128.
- **Weak at:** Unprompted and unmaintained since late 2025.
- **Research note (no link, unverified):** Hobby repo with a handful of stars; no community discussion found.
- **Links:** [Repo](https://github.com/mradovic38/sprite-flow)
- **Popularity:** 5 GitHub stars · licence on record: MIT

## Where to watch

- huggingface.co/Retro-Diffusion
- Pinkstack and ihor-umanets on the Hub
- r/PixelArt and r/aseprite
- github.com/topics/pixel-art
- ComfyUI custom-node registry (sprite and pixel nodes)
- Angais pixel-art datasets on the Hub
- huggingface.co/Angais, azygod and Limbicnation (small, CC0-trained pixel models)
- Hub filters: tags pixel-art / sprites sorted by likes and recent
- OpenGameArt CC0 packs (the training source for several small models)
