# Civitai

*Family: [Ecosystems, hubs & catalogs](README.md) · 13 entries · maturity: moving-fast · researched 2026-12-02*

A community hub for image-generation checkpoints, LoRAs, embeddings, upscalers and detectors, with a public REST API and an on-site generator.

**Uses:** Finding SDXL, Illustrious, Pony, Anima and Krea 2 checkpoints and LoRAs; ESRGAN-style upscalers for hires fixes; ADetailer YOLO detectors for face and hand repair; Textual inversions such as EasyNegative

## State of play

The Civitai API shows the all-time download leaders are still SD 1.5 and SDXL-era models (Realistic Vision V6.0 at 2.4 million, DreamShaper, majicMIX, Pony Diffusion V6 XL, epiCRealism, EasyNegative), but the last month's most-downloaded non-NSFW items are almost all on new bases: Anima (2B anime model from CircleStone Labs and Comfy Org), MOSS Image (OpenMOSS 5B, Apache-2.0), Krea 2 and Krea 2 Turbo (12.8B), MiniMax H3 Image, Illustrious and Z-Image Turbo. LoRAs account for over half of the top monthly downloads and a tenth are workflows. Upscalers and detectors are old and stable: 4x-UltraSharp, Remacri and NMKD Superscale are 64 MB ESRGAN files from 2023, and ADetailer detectors run 6 to 137 MB. The platform tightened its rules in 2025 after payment-processor pressure and a ban on real-person likeness models, and users archived removed models on Hugging Face; the licence field on each Civitai upload is a per-model rental/sell permission list, not an SPDX licence. The site source is open (civitai/civitai, Apache-2.0) and a new civitai CLI and agent skill read and download via the public API.

## What's still missing

No stable permanent archive: removed models survive only as community mirrors; licences are per-upload permission flags rather than SPDX; the web site cannot be scraped, so completeness depends on the API.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ADetailer YOLO detectors](#adetailer-yolo-detectors) | neural-model | 0.2 GB | ≤16 GB | nvidia, amd, cpu | Per upload; many are YOLOv8-derived and carry the Ultralytics AGPL-3.0 terms | maintained |
| [Anima (CircleStone Labs x Comfy Org)](#anima-circlestone-labs-x-comfy-org) | neural-model | 5 GB | ≤16 GB | nvidia, amd, apple | CircleStone Labs non-commercial licence | active |
| [Civitai (civitai.com)](#civitai-civitaicom) | tool-app | ? | ? |  | Hosting service; platform source Apache-2.0; each upload lists its own permissions (Image, RentCivit, Rent, Sell, SellMerge) | active |
| [civitai CLI](#civitai-cli) | tool-app | ? | ? | cpu | Apache-2.0 | active |
| [ESRGAN upscalers (4x-UltraSharp, Remacri, NMKD Superscale)](#esrgan-upscalers-4x-ultrasharp-remacri-nmkd-superscale) | neural-model | 0.3 GB | ≤16 GB | nvidia, amd, cpu, apple | Per-model; usually shown as image use allowed | maintained |
| [Illustrious XL](#illustrious-xl) | neural-model | 6 GB | ≤16 GB | nvidia, amd, apple | Fair AI Public License 1.0-SD | maintained |
| [Krea 2 and Krea 2 Turbo](#krea-2-and-krea-2-turbo) | neural-model | 14 GB | ≤16 GB | nvidia | Krea 2 Community License | active |
| [MOSS-Image](#moss-image) | neural-model | 6 GB | ≤16 GB | nvidia, amd, apple | Apache-2.0 | active |
| [Pony Diffusion V6 XL](#pony-diffusion-v6-xl) | neural-model | 6 GB | ≤16 GB | nvidia, amd, apple | Custom per-model licence on the Civitai page | maintained |
| [SDXL realism checkpoints (RealVisXL V5, DreamShaper XL, epiCRealism XL)](#sdxl-realism-checkpoints-realvisxl-v5-dreamshaper-xl-epicrealism-xl) | neural-model | 6 GB | ≤16 GB | nvidia, amd, apple | Per-model | maintained |
| [Style and concept LoRAs](#style-and-concept-loras) | neural-model | 0.3 GB | ≤16 GB | nvidia, amd, apple | Per-model | active |
| [EasyNegative (textual inversion)](#easynegative-textual-inversion) | neural-model | 1 MB | ≤16 GB | nvidia, amd, apple, cpu | Per-model (image, rent and sell permissions) | stale |
| [SD 1.5 realism checkpoints (Realistic Vision, DreamShaper, majicMIX, epiCRealism)](#sd-15-realism-checkpoints-realistic-vision-dreamshaper-majicmix-epicrealism) | neural-model | 3 GB | ≤16 GB | nvidia, amd, apple, cpu, phone | Per-model (typically image use and rent allowed; check each page) | stale |

## Entries

### ADetailer YOLO detectors

**neural-model** · by community · 3M-70M (6-137 MB files) params · needs about 0.2 GB of memory (estimate) · runs on nvidia, amd, cpu · licence: Per upload; many are YOLOv8-derived and carry the Ultralytics AGPL-3.0 terms · released 2023 · maintained

- **What it does:** Detection and segmentation weights (eyes, hands, anime faces, mouths, speech bubbles, teeth) that tell ADetailer or ComfyUI nodes which region to re-draw.
- **Good at:** Automatic fix-ups of small faces and hands in generated images at almost no cost.
- **Weak at:** Licence is murky for commercial use because of AGPL lineage; each file is single purpose.
- **Research note (no link, unverified):** The Eyeful and Eyes-detection uploads have 40 to 60 thousand downloads each.
- **Links:** [Home](https://civitai.com/models/178518)

### Anima (CircleStone Labs x Comfy Org)

**neural-model** · by CircleStone Labs / Comfy Org · 2B params · needs about 5 GB of memory (estimate) · runs on nvidia, amd, apple · licence: CircleStone Labs non-commercial licence · released 2026-01 · active

- **What it does:** A 2-billion-parameter anime and illustration text-to-image model with Base, Aesthetic and Turbo (CFG 1, 8-12 steps) versions; a 4.1 GB bf16 checkpoint plus separate text encoder and VAE.
- **Good at:** Fast anime and stylised art on small GPUs; the biggest base model by downloads on Civitai this month.
- **Weak at:** Non-commercial licence; poor at realism; trained on anime data cut off in September 2025.
- **Research note (no link, unverified):** Its Turbo v1.2 release was the top monthly checkpoint on Civitai (about 325 thousand downloads), and its author recommends starting with Turbo for iteration.
- **Links:** [Hugging Face](https://huggingface.co/circlestone-labs/Anima) · [Home](https://civitai.com/models/2458426)
- **Family** (as declared on Hugging Face): fine-tuned from [nvidia/Cosmos-Predict2-2B-Text2Image](https://huggingface.co/nvidia/Cosmos-Predict2-2B-Text2Image); others here built on it: [Anima-RGBA (RGBA VAE plus LoRA)](../generation-image-3d-animation/layer-decomposition-and-transparent-rgba-generation-layerdiffuse-qwen-.md#anima-rgba-rgba-vae-plus-lora)
- **Popularity:** 2,690 Hugging Face likes · 2,026,743 recent downloads · licence on record: other
- **When to use it, from the project's page** (picked by a model, not rewritten): “The model is designed for making illustrations and artistic images, and will not work well at realism.” [source](https://huggingface.co/circlestone-labs/Anima)

### Civitai (civitai.com)

**tool-app** · by Civitai · memory need unknown · licence: Hosting service; platform source Apache-2.0; each upload lists its own permissions (Image, RentCivit, Rent, Sell, SellMerge) · released 2022 · active

- **What it does:** A model-sharing site with a public REST API (/api/v1/models filterable by type, base model, period and NSFW), an on-site generator, articles and a new Apps beta.
- **Good at:** By far the largest catalog of community diffusion checkpoints and LoRAs, with example images and version history.
- **Weak at:** Content policy has changed repeatedly and models vanish; the site blocks scripted page fetches (HTTP 403) so only the API is usable; most downloads need a token.
- **What people say:** 404 Media reported in May 2025 that Civitai banned models generating real people's likeness, partly under pressure from payment processors and new AI laws, and users then mirrored removed models onto Hugging Face.
- **Links:** [Repo](https://github.com/civitai/civitai) · [Home](https://civitai.com)
- **Discussion:** [1](https://404media.co/civitai-ban-of-real-people-content-deals-major-blow-to-the-nonconsensual-ai-porn-ecosystem)
- **Popularity:** 7,333 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50419886)

### civitai CLI

**tool-app** · by Civitai · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2026 · active

- **What it does:** A single static binary that browses and downloads models, images and articles from the public API and scaffolds and validates Civitai Apps (submission is invite-only beta).
- **Good at:** Scripted model downloads without the web UI; anonymous reads, token for most downloads.
- **Weak at:** Apps submission is gated; project is only a few weeks old.
- **Research note (no link, unverified):** It ships an agent-onboarding prompt and an agent skill for image generation.
- **Links:** [Repo](https://github.com/civitai/cli)
- **Popularity:** 16 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/civitai/cli/pull/663) · [2](https://github.com/civitai/cli/pull/777) · [3](https://github.com/civitai/cli/pull/791)

### ESRGAN upscalers (4x-UltraSharp, Remacri, NMKD Superscale)

**neural-model** · by community · about 16M (64 MB files) params · needs about 0.3 GB of memory (estimate) · runs on nvidia, amd, cpu, apple · licence: Per-model; usually shown as image use allowed · released 2023 · maintained

- **What it does:** ESRGAN-family .pth upscalers used in hires fix and tile upscaling; 4x-UltraSharp has about 271 thousand downloads, Remacri 183 thousand.
- **Good at:** Sharp 4x upscales for diffusion output; run on 2-4 GB VRAM.
- **Weak at:** Can add artefacts and an over-sharp look; no generative detail.
- **What people say:** Commenters treat ESRGAN-family upscalers as a standard, easy fix for weak-looking images. They run them before img2img or ControlNet passes, and they are also built into apps like Draw Things. Real-ESRGAN gets praise for cleaning up old low-res anime. One caveat is that upscalers can't recover lost information and effectively hallucinate detail, and one user saw fine-tuning ESRGAN on earlier upscales amplify subtle artifacts.
- **Links:** [Home](https://civitai.com/models/116225)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44837380) · [2](https://news.ycombinator.com/item?id=34089437) · [3](https://news.ycombinator.com/item?id=39123364) · [4](https://news.ycombinator.com/item?id=39890956) · [5](https://news.ycombinator.com/item?id=35332972)

### Illustrious XL

**neural-model** · by OnomaAI Research · 2.57B (SDXL-class) params · needs about 6 GB of memory (estimate) · runs on nvidia, amd, apple · licence: Fair AI Public License 1.0-SD · released 2024-09 · maintained

- **What it does:** An SDXL-based anime base model that many fine-tunes (Babes, Pie and others) and LoRAs use.
- **Good at:** Large LoRA ecosystem; runs in 8 GB VRAM.
- **Weak at:** Being displaced by newer small bases (Anima) for anime work.
- **Research note (no link, unverified):** Illustrious LoRAs and checkpoints still hold about 5 to 11 of the weekly top 100 on Civitai, down from earlier dominance.
- **Links:** [Hugging Face](https://huggingface.co/OnomaAIResearch/Illustrious-xl-early-release-v0)
- **Family** (as declared on Hugging Face): fine-tuned from [KBlueLeaf/kohaku-xl-beta5](https://huggingface.co/KBlueLeaf/kohaku-xl-beta5)
- **Popularity:** 445 Hugging Face likes · 211,058 recent downloads · licence on record: other

### Krea 2 and Krea 2 Turbo

**neural-model** · by Krea · 12.8B params · needs about 14 GB of memory (estimate) · runs on nvidia · licence: Krea 2 Community License · released 2026-06 · active

- **What it does:** A 12.8B open-weight text-to-image model with Raw and Turbo versions; Comfy-Org repacks include fp8 and int8 files that bring it near 13 GB.
- **Good at:** High-quality general image generation with a growing set of official style LoRAs (watercolor, tarot, retro anime and more).
- **Weak at:** Barely fits 16 GB even at fp8; bespoke community licence.
- **What people say:** Practitioners note that Krea released both Turbo and a fine-tunable Raw version, and that Koboldcpp already runs Krea 2 Turbo via GGUF. One commenter objects that it isn't truly open source because the license caps commercial use at companies under $1M in annual revenue. Another says hosted Krea 2 Medium Turbo is cheap per image and comparable in quality to a cheap competing flash model.
- **Links:** [Hugging Face](https://huggingface.co/Comfy-Org/Krea-2)
- **Family** (as declared on Hugging Face): fine-tuned from [krea/Krea-2-Raw](https://huggingface.co/krea/Krea-2-Raw)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48678407) · [2](https://news.ycombinator.com/item?id=48670478) · [3](https://news.ycombinator.com/item?id=50548797) · [4](https://news.ycombinator.com/item?id=48661957)
- **Popularity:** 900 Hugging Face likes · 5,108,140 recent downloads · licence on record: other

### MOSS-Image

**neural-model** · by OpenMOSS-Team (Comfy-Org repack) · 5B (plus Qwen3.5-9B text encoder) params · needs about 6 GB of memory (estimate) · runs on nvidia, amd, apple · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** A bilingual (English and Chinese) text-to-image diffusion model in Base and SFT versions with an 8-step distilled variant, ComfyUI-ready int8 builds and Unsloth GGUF quants as small as 2.8 GB.
- **Good at:** Apache-licensed base with Civitai LoRAs already in the monthly top list; runs in under 16 GB with the text encoder quantized.
- **Weak at:** Very new; ecosystem tooling and the text encoder add memory.
- **What people say:** Users are impressed that a 5B model gets fine details like eyes right, with some calling it better than Flux 2 Klein for text-to-image and praising its design capabilities out of the box. Reports of problems are milder: occasional bad anatomy that a different seed fixes, and the step-distilled version struggling with photo-quality skin. People run it in ComfyUI on machines like a DGX Spark, where one user saw 30-step 1-megapixel images take roughly 2-3 minutes.
- **Links:** [Hugging Face](https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT)
- **Family** (as declared on Hugging Face): fine-tuned from [MOSS-Image (text placement via JSON)](../generation-image-3d-animation/typography-and-visual-text-rendering-in-images-anytext-glyph-byt5.md#moss-image-text-placement-via-json); others here built on it: [MOSS-Image edit LoRAs (chinoll, HQ)](../generation-image-3d-animation/image-editing-and-inpainting.md#moss-image-edit-loras-chinoll-hq), [MOSS-Image DMD LoRAs (8-step and 4-step)](../generation-image-3d-animation/step-distillation-loras-and-few-step-samplers-lightning-hyper-sd-dmd2-.md#moss-image-dmd-loras-8-step-and-4-step)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50728671) · [2](https://news.ycombinator.com/item?id=50636865) · [3](https://news.ycombinator.com/item?id=50377455) · [4](https://news.ycombinator.com/item?id=50132525) · [5](https://news.ycombinator.com/item?id=50124379)
- **Popularity:** 986 Hugging Face likes · 13,561 recent downloads · licence on record: apache-2.0

### Pony Diffusion V6 XL

**neural-model** · by Pony Diffusion team (community) · SDXL-class (6.6 GB file) params · needs about 6 GB of memory (estimate) · runs on nvidia, amd, apple · licence: Custom per-model licence on the Civitai page · released 2024 · maintained

- **What it does:** An SDXL model trained for stylised and character content with tag-style prompts, base for many LoRAs and mixes (CyberRealistic Pony, Not Artists Styles).
- **Good at:** Character and style flexibility; very large LoRA library.
- **Weak at:** Prompting depends on score tags; superseded in mindshare by newer bases.
- **Research note (no link, unverified):** Over 1.1 million downloads on its page; Pony LoRAs are still among the all-time top uploads.
- **Links:** [Home](https://civitai.com/models/257749)

### SDXL realism checkpoints (RealVisXL V5, DreamShaper XL, epiCRealism XL)

**neural-model** · by community · about 2.6B (6.6 GB files) params · needs about 6 GB of memory (estimate) · runs on nvidia, amd, apple · licence: Per-model · released 2024 · maintained

- **What it does:** SDXL fine-tunes with 0.6 to 0.7 million downloads each; the Lightning and Hyper variants work in 4-8 steps.
- **Good at:** 1024-pixel output on an 8 GB card.
- **Weak at:** Superseded for new work by 2026 bases.
- **What people say:** One commenter says SDXL is still very viable for realism thanks to the large number of fine-tuned checkpoints and LoRAs. They add that prompt adherence is weak: newer models like Qwen-Image, Z-Image and Flux.2 crush it on moderately complex scenes.
- **Links:** [Home](https://civitai.com/models/139562)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48201311)

### Style and concept LoRAs

**neural-model** · by community · rank-limited adapters (55-265 MB) params · needs about 0.3 GB of memory (estimate) · runs on nvidia, amd, apple · licence: Per-model · released 2023 · active

- **What it does:** Small adapter files that bolt a style, character or concept onto a base model; LoRAs were 54 of the 100 most-downloaded items last month.
- **Good at:** Cheap specialisation without a new checkpoint.
- **Weak at:** Tied to one base model; quality and safety of uploads vary.
- **What people say:** Users describe a large community that teaches Stable Diffusion new styles and concepts at home cheaply with LoRAs, alongside textual inversions, checkpoints and ControlNet. Others report limits: grabbing LoRAs from Civitai to force a model to draw something unfamiliar runs into entangled form and style in the base model, and flaws like mangled hands or concept bleed seem too deep for fine-tuning to fix.
- **Links:** [Home](https://civitai.com/models/599757)
- **Discussion:** [1](https://news.ycombinator.com/item?id=38012163) · [2](https://news.ycombinator.com/item?id=35818514) · [3](https://news.ycombinator.com/item?id=41130829) · [4](https://news.ycombinator.com/item?id=34261120)

### EasyNegative (textual inversion)

**neural-model** · by community · embedding (KB-sized) params · needs about 1 MB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Per-model (image, rent and sell permissions) · released 2023-02 · stale

- **What it does:** A negative-prompt embedding for SD 1.5 that suppresses common defects; about 764 thousand downloads.
- **Good at:** One-token fix for SD 1.5 artefacts.
- **Weak at:** Only for SD 1.5 family; newer bases do not use it.
- **Research note (no link, unverified):** Its 51 thousand likes show how embedded it is in older prompt recipes.
- **Links:** [Home](https://civitai.com/models/7808)

### SD 1.5 realism checkpoints (Realistic Vision, DreamShaper, majicMIX, epiCRealism)

**neural-model** · by community · about 0.9B (2 GB files) params · needs about 3 GB of memory (estimate) · runs on nvidia, amd, apple, cpu, phone · licence: Per-model (typically image use and rent allowed; check each page) · released 2023 · stale

- **What it does:** Fine-tuned Stable Diffusion 1.5 checkpoints; Realistic Vision V6.0 has about 2.4 million downloads, DreamShaper 1.7 million, majicMIX 1.3 million, epiCRealism 0.9 million.
- **Good at:** Run in 4 GB VRAM or on phones and Macs; huge LoRA and ControlNet compatibility.
- **Weak at:** Low native resolution and weak text and hands compared with SDXL and newer bases.
- **Research note (no link, unverified):** Still lead the all-time download table, but are absent from the monthly top list, which is now dominated by newer bases.
- **Links:** [Home](https://civitai.com/models/4201)

## Where to watch

- civitai.com/api/v1/models?sort=Most Downloaded&period=Month
- github.com/civitai/cli and civitai/civitai
- Comfy-Org and circlestone-labs repos on the Hub
- 404 Media and Decrypt policy reporting
- r/StableDiffusion and r/comfyui
