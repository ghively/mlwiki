# Typography and visual text rendering in images (AnyText, Glyph-ByT5)

*Family: [Generation: image, 3D & animation](README.md) · 8 entries · maturity: moving-fast · researched 2026-12-02*

Models and encoders that make diffusion models spell text correctly inside an image, in many fonts and languages, or edit text already in a picture.

**Uses:** Posters, logos and social graphics with exact wording; Chinese and multilingual signage; Editing text in existing images; Infographics and UI-like mockups

## State of play

Early open work (TextDiffuser, AnyText, Glyph-ByT5) added glyph-aware control modules or character-level encoders to SD1.5 and SDXL. Since 2025 the big general models (Qwen-Image, Z-Image-Turbo, ERNIE-Image, MOSS-Image) do dense bilingual text natively, which has shifted practice away from special adapters. The older projects are still the options on small SD1.5/SDXL hardware and for font and colour control (AnyText2). Open problems: long paragraphs, rare scripts, exact font matching, and stable results on small models.

## What's still missing

No small (under 4 GB) model handles long paragraphs or arbitrary fonts reliably; the dedicated adapters are all SD1.5/SDXL-era.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ERNIE-Image / ERNIE-Image-Turbo](#ernie-image--ernie-image-turbo) | neural-model | 10 GB | ≤16 GB | nvidia, apple | Apache-2.0 | active |
| [MOSS-Image (text placement via JSON)](#moss-image-text-placement-via-json) | neural-model | 10 GB | ≤16 GB | nvidia, apple | Apache-2.0 | active |
| [Qwen-Image](#qwen-image) | neural-model | 14 GB | ≤16 GB | nvidia, apple | Apache-2.0 | active |
| [Z-Image-Turbo](#z-image-turbo) | neural-model | 8 GB | ≤16 GB | nvidia, amd, apple | Apache-2.0 | active |
| [AnyText](#anytext) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 | stale |
| [AnyText2](#anytext2) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 | stale |
| [Glyph-ByT5 / Glyph-SDXL](#glyph-byt5--glyph-sdxl) | neural-model | 9 GB | ≤16 GB | nvidia | Apache-2.0 | stale |
| [TextDiffuser-2](#textdiffuser-2) | neural-model | 8 GB | ≤16 GB | nvidia | MIT (unilm repo) | stale |

## Entries

### ERNIE-Image / ERNIE-Image-Turbo

**neural-model** · by Baidu · 8.0B params · needs about 10 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** A single-stream DiT whose card highlights dense, long-form and layout-sensitive text for posters, infographics and UI-like images.
- **Good at:** Text-heavy layouts at 8 steps (Turbo) or 50 steps (SFT).
- **Weak at:** Card quotes 24 GB for plain use, so 16 GB needs a quant.
- **Research note (no link, unverified):** Fast community uptake with GGUF and MLX quants.
- **Links:** [Hugging Face](https://huggingface.co/baidu/ERNIE-Image-Turbo)
- **Popularity:** 340 Hugging Face likes · 2,596 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “In particular, ERNIE-Image-Turbo remains strong on complex instruction following, text rendering, and structured image generation, making it well suited for posters, comics, multi-panel layouts, and other content creation tasks that require both visual quality and efficiency.” [source](https://huggingface.co/baidu/ERNIE-Image-Turbo)

### MOSS-Image (text placement via JSON)

**neural-model** · by OpenMOSS Team · 5.1B params · needs about 10 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** A 5B DiT built for high-quality text rendering that can also place text with a JSON layout.
- **Good at:** Clear multi-line text and layout control, including Chinese handwriting-style notes in the model card's example.
- **Weak at:** Stripe artefacts in SFT; large text encoder.
- **What people say:** See the layout category for the community threads.
- **Links:** [Hugging Face](https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base) · [Repo](https://github.com/OpenMOSS/MOSS-Image)
- **Family** (as declared on Hugging Face): others here built on it: [SnapRef Moss PRE1](../generation-video-music-sound/character-and-pose-driven-animation.md#snapref-moss-pre1), [MOSS-Image PixelArt 16x16](../generation-image-3d-animation/pixel-art-and-sprites.md#moss-image-pixelart-16x16), [MOSS-Image](../ecosystems-hubs-catalogs/civitai.md#moss-image), [Kromoss (MOSS-Image full fine-tune)](../generation-image-3d-animation/text-to-image-general.md#kromoss-moss-image-full-fine-tune)
- **Discussion:** [1](https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT/discussions/2)
- **Popularity:** 3,157 GitHub stars · 687 Hugging Face likes · 8,047 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50728671) · [2](https://news.ycombinator.com/item?id=50636865) · [3](https://github.com/OpenMOSS/MOSS-Image/issues/9)

### Qwen-Image

**neural-model** · by Qwen (Alibaba) · 20B params · needs about 14 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2025-08 · active

- **What it does:** A 20B text-to-image model known for rendering dense English and Chinese text; the same family includes Qwen-Image-Edit and Layered variants, with GGUF quants and Lightning LoRAs.
- **Good at:** Long, accurate text in posters and signs.
- **Weak at:** Needs quantization and offload on 16 GB cards; slow without a Lightning LoRA.
- **What people say:** Its family dominates recent LoRA activity on the Hub; Lightning LoRAs have hundreds of thousands of downloads.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen-Image-Edit-2511) · [Repo](https://github.com/QwenLM/Qwen-Image-Layered)
- **Family** (as declared on Hugging Face): others here built on it: [Qwen-Image-Edit multiple-angles / relight / texture-apply LoRAs](../generation-image-3d-animation/image-editing-and-inpainting.md#qwen-image-edit-multiple-angles--relight--texture-apply-loras), [Marigold V2 roughness adapter (test)](../generation-image-3d-animation/pbr-texture-and-material-generation.md#marigold-v2-roughness-adapter-test), [Qwen-Image-Edit-2511 Lightning (4-step)](../generation-image-3d-animation/image-editing-and-inpainting.md#qwen-image-edit-2511-lightning-4-step), [Character turnaround-sheet LoRAs (Qwen-Image-Edit and FLUX Kontext)](../generation-image-3d-animation/multi-view-and-turnaround-image-generation-for-3d-pipelines.md#character-turnaround-sheet-loras-qwen-image-edit-and-flux-kontext), [Style-transfer LoRA for Qwen-Image-Edit-2511 (zooeyy)](../generation-image-3d-animation/neural-style-transfer.md#style-transfer-lora-for-qwen-image-edit-2511-zooeyy)
- **Discussion:** [1](https://huggingface.co/lightx2v/Qwen-Image-Lightning/discussions/17)
- **Popularity:** 2,219 GitHub stars · 1,574 Hugging Face likes · 247,029 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “The model can perform imaginative edits based on an input portrait while preserving the identity and visual characteristics of the subject.” [source](https://huggingface.co/Qwen/Qwen-Image-Edit-2511)
- **Discussions that name it:** [1](https://github.com/QwenLM/Qwen-Image-Layered/issues/8) · [2](https://github.com/QwenLM/Qwen-Image-Layered/issues/29)

### Z-Image-Turbo

**neural-model** · by Tongyi-MAI (Alibaba) · 6.15B params · needs about 8 GB of memory (estimate) · runs on nvidia, amd, apple · licence: Apache-2.0 · released 2025-11 · active

- **What it does:** A fast 6B model that the card says renders complex Chinese and English text accurately.
- **Good at:** Short to medium bilingual text with photoreal scenes on small hardware.
- **Weak at:** Long paragraphs and rare scripts remain hit and miss.
- **Research note (no link, unverified):** Very widely run locally (millions of downloads).
- **Links:** [Hugging Face](https://huggingface.co/Tongyi-MAI/Z-Image-Turbo)
- **Family** (as declared on Hugging Face): others here built on it: [NitroFusion2](../generation-image-3d-animation/tiny-trainable-text-to-image.md#nitrofusion2), [Pixel Art Style LoRA for Z-Image Turbo](../generation-image-3d-animation/pixel-art-and-sprites.md#pixel-art-style-lora-for-z-image-turbo)
- **Popularity:** 5,350 Hugging Face likes · 868,169 recent downloads · licence on record: apache-2.0

### AnyText

**neural-model** · by Alibaba Tongyi Lab · SD1.5-based with glyph and text-embedding modules params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2023-12 · stale

- **What it does:** Multilingual visual text generation and editing: a text-control diffusion pipeline with an auxiliary latent module, a text embedding module and a text-perceptual loss; trained on the AnyWord-3M dataset.
- **Good at:** Chinese and English text in scenes, and editing text in images; you can merge weights from other SD1.5 checkpoints and LoRAs.
- **Weak at:** SD1.5 resolution and aesthetics; the README says one 512px image takes about 7.5 GB in fp16 without the translation model.
- **What people say:** Issues show people failing to download checkpoints, getting no output for Chinese prompts, and trying to reproduce training; the README advertises a meme-sticker app built on it.
- **Links:** [Repo](https://github.com/tyxsspa/AnyText) · [Home](https://modelscope.cn/studios/damo/studio_anytext/summary)
- **Discussion:** [1](https://github.com/tyxsspa/AnyText/issues/118) · [2](https://github.com/tyxsspa/AnyText/issues/25) · [3](https://github.com/tyxsspa/AnyText/issues/16)
- **Popularity:** 4,897 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/tyxsspa/AnyText/issues/98) · [2](https://github.com/tyxsspa/AnyText/issues/83)

### AnyText2

**neural-model** · by Alibaba Tongyi Lab · WriteNet+AttnX added to a pretrained text-to-image model params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-03 · stale

- **What it does:** A follow-up that adds per-text control of font and colour and is faster than AnyText.
- **Good at:** Setting font and colour for each text region.
- **Weak at:** Small community; research release with limited tooling.
- **Research note (no link, unverified):** The AnyText README promotes it as faster and better; little third-party discussion found.
- **Links:** [Repo](https://github.com/tyxsspa/AnyText2)
- **Popularity:** 230 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “AnyText2 is a novel method that enables precise control over multilingual text attributes in natural scene image generation and editing.” “First, we propose a WriteNet+AttnX architecture that injects text rendering capabilities into a pre-trained T2I model.” [source](https://github.com/tyxsspa/AnyText2)
- **Discussions that name it:** [1](https://github.com/tyxsspa/AnyText2/issues/12) · [2](https://github.com/tyxsspa/AnyText2/issues/1) · [3](https://github.com/tyxsspa/AnyText2/issues/19) · [4](https://github.com/tyxsspa/AnyText2/issues/17) · [5](https://github.com/tyxsspa/AnyText2/issues/16)

### Glyph-ByT5 / Glyph-SDXL

**neural-model** · by Microsoft Research and partners (AIGText) · byT5-small glyph encoder plus SDXL adapters params · needs about 9 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-03 · stale

- **What it does:** A customised byT5 character-level text encoder aligned with glyph images, integrated into SDXL through a region-wise attention mechanism for design-style text rendering; v2 extends languages but dropped the editing feature.
- **Good at:** Accurate short text in graphic-design images.
- **Weak at:** Needs bounding boxes and glyph-specific prompts; early releases had missing inference code.
- **What people say:** Issues ask for checkpoints, missing code in the diffusers folder, ComfyUI usage and why v2 removed text editing.
- **Links:** [Hugging Face](https://huggingface.co/nlpcvcode/Glyph-SDXL-v2) · [Repo](https://github.com/AIGText/Glyph-ByT5)
- **Discussion:** [1](https://github.com/AIGText/Glyph-ByT5/issues/10) · [2](https://github.com/AIGText/Glyph-ByT5/issues/17) · [3](https://github.com/AIGText/Glyph-ByT5/issues/7)
- **Popularity:** 627 GitHub stars · 2 Hugging Face likes · 554 recent downloads · licence on record: Apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “As an extension of Glyph-SDXL, our multilingual version supports visual text rendering for up to 10 different languages: English, Chinese, Japanese, Korean, French, German, Spanish, Italian, Portuguese and Russian.” [source](https://huggingface.co/nlpcvcode/Glyph-SDXL-v2)
- **Discussions that name it:** [1](https://github.com/AIGText/Glyph-ByT5/issues/3) · [2](https://github.com/AIGText/Glyph-ByT5/issues/1)

### TextDiffuser-2

**neural-model** · by Microsoft (JingyeChen) · LLM layout planner plus fine-tuned diffusion model params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: MIT (unilm repo) · released 2023-12 · stale

- **What it does:** Uses a language model as a layout planner to place text and then a diffusion model fine-tuned (full or LoRA) to render it.
- **Good at:** Planning where text should go before drawing.
- **Weak at:** Old base model; checkpoints have few downloads.
- **Research note (no link, unverified):** Mostly cited in papers; Hub numbers show very low usage.
- **Links:** [Hugging Face](https://huggingface.co/JingyeChen22/textdiffuser2_layout_planner) · [Repo](https://github.com/microsoft/unilm)
- **Popularity:** 22,254 GitHub stars · 5 Hugging Face likes · 2,087 recent downloads · licence on record: mit

## Where to watch

- huggingface.co/Qwen
- huggingface.co/Tongyi-MAI
- huggingface.co/baidu
- github.com/tyxsspa
- r/StableDiffusion
