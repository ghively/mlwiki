# Layout-controlled and structured-prompt image generation (JSON captions, boxes, palettes: Bria FIBO, MOSS-Image)

*Family: [Generation: image, 3D & animation](README.md) · 8 entries · maturity: moving-fast · researched 2026-12-02*

Image generators that take a structured description (JSON with objects, positions, camera, lighting, colour palette or text boxes) instead of, or beside, free text so each attribute can be edited independently.

**Uses:** Reproducible product and brand imagery; Edit one attribute (camera angle, colour) without changing the scene; Place text and objects in exact positions for posters and infographics; Drive generation from a design tool or script

## State of play

2025-26 produced the first open models trained directly on structured captions. Bria FIBO (8B, trained only on long JSON captions) needs a vision-language bridge to expand short prompts into JSON; Fibo 2.0 merged generation and editing. MOSS-Image from OpenMOSS (5B, Apache-2.0) accepts natural language, tag lists or JSON layouts that place text and objects. Older box-based methods (GLIGEN, InstanceDiffusion, MIGC) and region prompting extensions work on SD1.x/SDXL and remain useful on small GPUs. Open problems: licences (Bria weights are non-commercial and gated), the JSON bridge often assumes a cloud LLM, and tooling beyond ComfyUI is thin.

## What's still missing

No small open model offers drag-and-drop palette or box control with a local JSON bridge that is permissively licensed and fully tested; palette-specific control is mostly done through prompts or controlnets.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Bria FIBO](#bria-fibo) | neural-model | 8 GB | ≤16 GB | nvidia, apple | Bria non-commercial licence, gated on Hugging Face; commercial use via Bria | maintained |
| [Fibo 2.0 dev / Fibo-2.0-edit-turbo](#fibo-20-dev--fibo-20-edit-turbo) | neural-model | 8 GB | ≤16 GB | nvidia, apple | Bria licence (non-commercial, gated); a ComfyUI repack is tagged CC-BY-NC-4.0 | active |
| [FIBO-VLM (structured-prompt bridge)](#fibo-vlm-structured-prompt-bridge) | neural-model | 6 GB | ≤16 GB | nvidia, apple | not stated on the card; see Bria licence | maintained |
| [MOSS-Image (Base and SFT)](#moss-image-base-and-sft) | neural-model | 10 GB | ≤16 GB | nvidia, apple | Apache-2.0 | active |
| [Regional Prompter (sd-webui-regional-prompter)](#regional-prompter-sd-webui-regional-prompter) | tool-app | 4 GB | ≤16 GB | nvidia, amd, apple | AGPL-3.0 | maintained |
| [GLIGEN](#gligen) | neural-model | 6 GB | ≤16 GB | nvidia, cpu | MIT | stale |
| [InstanceDiffusion](#instancediffusion) | neural-model | ? | ? | nvidia | Apache-2.0 | stale |
| [MIGC / MIGC++](#migc--migc) | neural-model | ? | ? | nvidia | not clearly stated in the repo | stale |

## Entries

### Bria FIBO

**neural-model** · by Bria AI · 8.3B params · needs about 8 GB of memory (estimate) · runs on nvidia, apple · licence: Bria non-commercial licence, gated on Hugging Face; commercial use via Bria · released 2025-10 · maintained

- **What it does:** A text-to-image model trained only on long structured JSON captions (1,000+ words covering lighting, camera, composition, depth of field), with a Generate, Refine and Inspire workflow driven by a vision-language bridge.
- **Good at:** Changing one attribute (angle, light, colour) while keeping the rest of the scene; repeatable outputs; trained on licensed data.
- **Weak at:** Does not work with free-form prompts without the bridge; non-commercial weights; the default bridge in the README is Gemini (cloud), local use needs FIBO-VLM.
- **What people say:** The repo's early issues ask for an editing version and a technical report, which Bria answered with Fibo-Edit and later Fibo 2.0.
- **Links:** [Hugging Face](https://huggingface.co/briaai/FIBO) · [Repo](https://github.com/Bria-AI/FIBO) · [Paper](https://arxiv.org/pdf/2511.06876)
- **Discussion:** [1](https://github.com/Bria-AI/FIBO/issues/6) · [2](https://github.com/Bria-AI/FIBO/issues/4)
- **Popularity:** 366 GitHub stars · 335 Hugging Face likes · 149 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://github.com/Bria-AI/FIBO/pull/10) · [2](https://github.com/Bria-AI/FIBO/pull/9)

### Fibo 2.0 dev / Fibo-2.0-edit-turbo

**neural-model** · by Bria AI · 8.1B params · needs about 8 GB of memory (estimate) · runs on nvidia, apple · licence: Bria licence (non-commercial, gated); a ComfyUI repack is tagged CC-BY-NC-4.0 · released 2026-10 · active

- **What it does:** One model for text-to-image and image editing (masked and multi-reference) that uses the same structured JSON prompts; an edit-turbo variant is distilled for few steps.
- **Good at:** Structured editing and generation in one checkpoint; community GGUF Q4_K_M files are about 5.5 GB.
- **Weak at:** Gated, non-commercial; JSON prompt authoring has a learning curve.
- **What people say:** The Comfy-Org repack passed 270k downloads and many community GGUF and MLX quants appeared within weeks, so people clearly run it locally; a face-swap LoRA thread even asks to try it on Fibo-2.0-dev.
- **Links:** [Hugging Face](https://huggingface.co/briaai/Fibo-2.0-dev) · [Repo](https://github.com/Bria-AI/FIBO)
- **Family** (as declared on Hugging Face): others here built on it: [RMBG-3.0](../vision/background-removal-and-matting.md#rmbg-30)
- **Discussion:** [1](https://huggingface.co/Alissonerdx/BFS-Best-Face-Swap/discussions)
- **Popularity:** 366 GitHub stars · 233 Hugging Face likes · 1,203 recent downloads · licence on record: other

### FIBO-VLM (structured-prompt bridge)

**neural-model** · by Bria AI · 4.4B params · needs about 6 GB of memory (estimate) · runs on nvidia, apple · licence: not stated on the card; see Bria licence · released 2025-10 · maintained

- **What it does:** The local vision-language model that turns a short prompt or an image into the long JSON FIBO expects, replacing the Gemini API option.
- **Good at:** Makes the FIBO pipeline fully local.
- **Weak at:** Adds a second multi-GB model to load; only useful with FIBO-family generators.
- **Research note (no link, unverified):** Bria says pairing it with the lite model makes the whole pipeline local; there is little independent discussion yet.
- **Links:** [Hugging Face](https://huggingface.co/briaai/FIBO-vlm)
- **Popularity:** 12 Hugging Face likes · 3,660 recent downloads

### MOSS-Image (Base and SFT)

**neural-model** · by OpenMOSS Team · 5.1B DiT plus an LLM text encoder params · needs about 10 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** A 5B base DiT that accepts natural-language prompts, tag sequences and JSON layouts for placing text and objects; Base and SFT checkpoints, with SFT giving cleaner text grouping.
- **Good at:** Readable text and layout control through JSON; permissive licence; Q4_K_M GGUF of the DiT is about 3.2 GB.
- **Weak at:** The text encoder is large (about 17 GB in bf16 per the repo files) so you need a quantized encoder or offload; SFT shows vertical stripe artefacts; no official edit model yet.
- **What people say:** Very popular (millions of downloads of the ComfyUI repack). Threads ask for an edit model, report stripe artefacts in SFT with workarounds from the community, and ask for a Mac Mini 16 GB build.
- **Links:** [Hugging Face](https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT) · [Repo](https://github.com/OpenMOSS/MOSS-Image)
- **Family** (as declared on Hugging Face): fine-tuned from [MOSS-Image (text placement via JSON)](../generation-image-3d-animation/typography-and-visual-text-rendering-in-images-anytext-glyph-byt5.md#moss-image-text-placement-via-json); others here built on it: [MOSS-Image edit LoRAs (chinoll, HQ)](../generation-image-3d-animation/image-editing-and-inpainting.md#moss-image-edit-loras-chinoll-hq), [MOSS-Image DMD LoRAs (8-step and 4-step)](../generation-image-3d-animation/step-distillation-loras-and-few-step-samplers-lightning-hyper-sd-dmd2-.md#moss-image-dmd-loras-8-step-and-4-step)
- **Discussion:** [1](https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT/discussions/2) · [2](https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT/discussions/1) · [3](https://github.com/OpenMOSS/MOSS-Image/issues/16) · [4](https://github.com/OpenMOSS/MOSS-Image/issues/9)
- **Popularity:** 3,157 GitHub stars · 986 Hugging Face likes · 13,561 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50728671) · [2](https://news.ycombinator.com/item?id=50636865)

### Regional Prompter (sd-webui-regional-prompter)

**tool-app** · by hako-mikan · n/a (attention-masking extension) params · needs about 4 GB of memory (estimate) · runs on nvidia, amd, apple · licence: AGPL-3.0 · released 2023-03 · maintained

- **What it does:** A WebUI extension that splits the canvas into regions (rows, columns or masks) and applies a different prompt to each, without any extra model.
- **Good at:** Simple left-right or top-bottom layouts and keeping two characters apart on SD1.5/SDXL.
- **Weak at:** Region borders can bleed; LoRA interactions are fragile; Forge support needed workarounds.
- **What people say:** The most commented issues cover LoRA key errors, quality loss in latent mode with two LoRAs, and Forge compatibility.
- **Links:** [Repo](https://github.com/hako-mikan/sd-webui-regional-prompter)
- **Discussion:** [1](https://github.com/hako-mikan/sd-webui-regional-prompter/issues/42) · [2](https://github.com/hako-mikan/sd-webui-regional-prompter/issues/342) · [3](https://github.com/hako-mikan/sd-webui-regional-prompter/issues/191)
- **Popularity:** 1,820 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=37776161) · [2](https://news.ycombinator.com/item?id=37743573) · [3](https://news.ycombinator.com/item?id=37205410) · [4](https://news.ycombinator.com/item?id=36442502)

### GLIGEN

**neural-model** · by Microsoft / Wisconsin / Columbia · adapter layers on SD1.4/1.5 params · needs about 6 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2023-01 · stale

- **What it does:** Adds gated attention layers so you can ground phrases to bounding boxes (and keypoints or depth) while keeping the base SD weights frozen.
- **Good at:** Placing named objects in boxes on small SD1.x models.
- **Weak at:** Old base model, often crude object shapes; no major update since 2024.
- **Research note (no link, unverified):** Supported in diffusers and some UIs, but newer instance-level methods and modern base models get more attention.
- **Links:** [Repo](https://github.com/gligen/GLIGEN)
- **Popularity:** 2,219 GitHub stars · licence on record: MIT
- **When to use it, from the project's page** (picked by a model, not rewritten): “It is important to note that our model GLIGEN is designed for open-world grounded text-to-image generation with caption and various condition inputs (e.g. bounding box).” [source](https://github.com/gligen/GLIGEN)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “While the grounding ability generalizes well to novel spatial configuration and concepts, our model may not perform well in scenarios that are out of scope or beyond the intended use case.” [source](https://github.com/gligen/GLIGEN)
- **Discussions that name it:** [1](https://github.com/gligen/GLIGEN/issues/46) · [2](https://github.com/gligen/GLIGEN/issues/97) · [3](https://github.com/gligen/GLIGEN/issues/49)

### InstanceDiffusion

**neural-model** · by UC Berkeley / Meta (frank-xwang) · unknown params · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2024-02 · stale

- **What it does:** Instance-level control: each object gets its own prompt plus a box, point, scribble or mask.
- **Good at:** Per-object prompts and shapes in crowded scenes.
- **Weak at:** Research code on an older base model.
- **Research note (no link, unverified):** Referred to in layout-to-image surveys; no active user community found.
- **Links:** [Repo](https://github.com/frank-xwang/InstanceDiffusion)
- **Popularity:** 616 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “We introduce InstanceDiffusion that adds precise instance-level control to text-to-image diffusion models.” “InstanceDiffusion enhances text-to-image models by providing additional instance-level control.” “In additon to a global text prompt, InstanceDiffusion allows for paired instance-level prompts and their locations (e.g. points, boxes, scribbles or instance masks) to be specified when generating images.” [source](https://github.com/frank-xwang/InstanceDiffusion)
- **When to use it, from the project's page** (picked by a model, not rewritten): “InstanceDiffusion supports image compositions with granularity spanning from entire instances to parts and subparts.” “InstanceDiffusion supports generating images using points (with one point each instance) and corresponding instance captions.” [source](https://github.com/frank-xwang/InstanceDiffusion)
- **Discussions that name it:** [1](https://github.com/frank-xwang/InstanceDiffusion/issues/17) · [2](https://github.com/frank-xwang/InstanceDiffusion/issues/14) · [3](https://github.com/frank-xwang/InstanceDiffusion/issues/11) · [4](https://github.com/frank-xwang/InstanceDiffusion/issues/10) · [5](https://github.com/frank-xwang/InstanceDiffusion/issues/22)

### MIGC / MIGC++

**neural-model** · by limuloo · attention controller on SD1.x params · memory need unknown · runs on nvidia · licence: not clearly stated in the repo · released 2024-02 · stale

- **What it does:** Multi-instance generation controller: each box-and-description pair is handled by a dedicated attention step so attributes do not leak between objects.
- **Good at:** Keeping attributes (colour, class) attached to the right object when several are requested.
- **Weak at:** Research release tied to SD1.x; unclear licence.
- **Research note (no link, unverified):** Cited as a CVPR 2024 highlight; no practitioner threads found.
- **Links:** [Repo](https://github.com/limuloo/MIGC)
- **Popularity:** 607 GitHub stars
- **Discussions that name it:** [1](https://github.com/limuloo/MIGC/issues/1) · [2](https://github.com/limuloo/MIGC/issues/6) · [3](https://github.com/limuloo/MIGC/issues/16) · [4](https://github.com/limuloo/MIGC/issues/9) · [5](https://github.com/limuloo/MIGC/issues/4)

## Where to watch

- huggingface.co/briaai
- github.com/Bria-AI/FIBO
- github.com/OpenMOSS/MOSS-Image
- huggingface.co/Comfy-Org
- r/StableDiffusion
- r/comfyui
