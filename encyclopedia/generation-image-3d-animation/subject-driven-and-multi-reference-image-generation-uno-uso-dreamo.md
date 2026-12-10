# Subject-driven and multi-reference image generation (UNO, USO, DreamO)

*Family: [Generation: image, 3D & animation](README.md) · 12 entries · maturity: moving-fast · researched 2026-12-10*

Models that take one or more reference images of a subject, character, product or style and generate new images that keep it consistent, usually without per-subject training.

**Uses:** Put a product or character into new scenes; Combine several references (person plus object plus style); Keep a character consistent across a comic or storyboard; Restyle a subject to a reference style

## State of play

The 2025 wave of ByteDance releases (UNO, USO, DreamO) built on FLUX.1 dev with LoRA-like adapters and offered fp8 or Nunchaku modes to squeeze into consumer cards. The field has since shifted toward general instruction-editing models that take several images (FLUX.1 Kontext, Qwen-Image-Edit 2509/2511, FLUX.2 klein, Fibo 2.0) which are easier to use. Face-identity adapters (InstantID, PuLID, IP-Adapter-FaceID) remain separate and carry InsightFace licence issues. Open problems: identity fidelity, licences inherited from FLUX.1 dev, and slow or fragile installs.

## What's still missing

No fully open, small (under 8 GB) multi-reference model with strong identity fidelity; the best options are 12-20B editors that need quantization.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [DreamO (on FLUX.1-dev bf16)](#dreamo-on-flux1-dev-bf16) | neural-model | 24 GB | 32 GB class | nvidia | Apache-2.0 (base model non-commercial) | active |
| [FLUX.1 Kontext dev](#flux1-kontext-dev) | neural-model | 12 GB | ≤16 GB | nvidia, apple | FLUX.1-dev non-commercial licence, gated | maintained |
| [FLUX.2 klein 4B](#flux2-klein-4b) | neural-model | 13 GB | ≤16 GB | nvidia, apple | Apache-2.0 (4B); the 9B model uses a FLUX non-commercial licence | active |
| [FLUX.2 klein 9B Consistency LoRA](#flux2-klein-9b-consistency-lora) | neural-model | 12 GB | ≤16 GB | nvidia | Apache-2.0 for the LoRA; the FLUX.2 klein 9B base uses the FLUX Non-Commercial License | active |
| [OminiControl](#ominicontrol) | neural-model | ? | ? | nvidia | Apache-2.0 | maintained |
| [OmniGen2](#omnigen2) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [Qwen-Image-Edit 2509 / 2511](#qwen-image-edit-2509--2511) | neural-model | 14 GB | ≤16 GB | nvidia, apple | Apache-2.0 | active |
| [DreamO](#dreamo) | neural-model | 7 GB | ≤16 GB | nvidia | Apache-2.0 code; FLUX.1-dev base licence applies | stale |
| [InstantID](#instantid) | neural-model | 10 GB | ≤16 GB | nvidia, apple | Apache-2.0; needs InsightFace antelopev2 models which are non-commercial research only | stale |
| [PuLID (SDXL and FLUX)](#pulid-sdxl-and-flux) | neural-model | ? | ? | nvidia | Apache-2.0 code; InsightFace models are non-commercial | stale |
| [UNO](#uno) | neural-model | 16 GB | ≤16 GB | nvidia | Apache-2.0 code; FLUX.1-dev base licence applies | stale |
| [USO](#uso) | neural-model | 16 GB | ≤16 GB | nvidia | Apache-2.0 code; FLUX.1-dev base licence applies | stale |

## Entries

### DreamO (on FLUX.1-dev bf16)

**neural-model** · by ByteDance · 12B base params · needs about 24 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 (base model non-commercial) · released 2025-05 · active

- **What it does:** Unified identity, subject, style and try-on customization framework on FLUX.1-dev; footprint is the bf16 base estimate, not a measured figure.
- **Good at:** Combining several reference conditions in one image.
- **Weak at:** Inherits FLUX.1-dev licence limits and memory.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/ByteDance/DreamO)
- **Popularity:** 103 Hugging Face likes · licence on record: apache-2.0

### FLUX.1 Kontext dev

**neural-model** · by Black Forest Labs · 11.9B params · needs about 12 GB of memory (estimate) · runs on nvidia, apple · licence: FLUX.1-dev non-commercial licence, gated · released 2025-05 · maintained

- **What it does:** In-context image editing with FLUX.1: give an image and an instruction, or stitch several references into one input.
- **Good at:** Character and object consistency across edits; many GGUF and Nunchaku quants make it fit 12 GB.
- **Weak at:** Non-commercial licence; needs careful prompting for multi-reference input.
- **Research note (no link, unverified):** The most-liked open editing model of mid-2025 (about 3k likes); it spawned many LoRAs including relighting and face-related ones.
- **Links:** [Hugging Face](https://huggingface.co/black-forest-labs/FLUX.1-Kontext-dev)
- **Family** (as declared on Hugging Face): others here built on it: [FLUX.1 Kontext relighting LoRAs](../generation-image-3d-animation/image-relighting-ic-light-and-relighting-models.md#flux1-kontext-relighting-loras)
- **Popularity:** 2,962 Hugging Face likes · 139,677 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44507671) · [2](https://news.ycombinator.com/item?id=44388441)

### FLUX.2 klein 4B

**neural-model** · by Black Forest Labs · 3.9B params · needs about 13 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 (4B); the 9B model uses a FLUX non-commercial licence · released 2026-01 · active

- **What it does:** A compact FLUX.2 model that does text-to-image, instruction editing and multi-reference editing in one checkpoint, running in about 4 steps.
- **Good at:** Fast multi-reference edits on a single consumer GPU (card says about 13 GB VRAM); permissive licence for the 4B size.
- **Weak at:** Smaller model than FLUX.2 dev, so fine detail and complex scenes are limited.
- **What people say:** Very high download counts (millions across repacks and GGUFs); many identity and face-swap LoRAs now target it.
- **Links:** [Hugging Face](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B)
- **Family** (as declared on Hugging Face): others here built on it: [Pixel Art Sprite LoRA for FLUX.2-klein-4B (Limbicnation)](../generation-image-3d-animation/pixel-art-and-sprites.md#pixel-art-sprite-lora-for-flux2-klein-4b-limbicnation), [FLUX.2 klein 4B 2x2 Sprite Sheet LoRA](../generation-image-3d-animation/sprite-animation.md#flux2-klein-4b-2x2-sprite-sheet-lora)
- **Discussion:** [1](https://huggingface.co/Alissonerdx/BFS-Best-Face-Swap/discussions)
- **Popularity:** 1,166 Hugging Face likes · 484,870 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “FLUX.2 \[klein\] 4B is a 4 billion parameter rectified flow transformer capable of generating images from text descriptions and supports multi-reference editing capabilities.” [source](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Built for applications that require real-time image generation without sacrificing quality, and runs on consumer hardware, with as little as 13GB VRAM.” [source](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “While the model can output text, text rendered may be inaccurate or subject to distortion.” [source](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46689032)

### FLUX.2 klein 9B Consistency LoRA

**neural-model** · by dx8152 · LoRA on the 9B FLUX.2 klein base (about 0.33 GB file) params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 for the LoRA; the FLUX.2 klein 9B base uses the FLUX Non-Commercial License · released 2026-03 · active

- **What it does:** A LoRA for FLUX.2 klein 9B that improves consistency of a subject's appearance across generations and edits, without extra trigger words.
- **Good at:** Keeping a subject consistent in edit and generation workflows without prompt cue words.
- **Weak at:** The maker's notes list earlier issues with colour cast and oversaturation that a later version addressed. Check the base model licence before commercial use.
- **What people say:** One thread asks whether the LoRA works with the -kv variant; the author says it is incompatible, though another user reports it works for them. Users ask for a 4B version or the dataset and settings, and one reports that text and labels on product packaging are not preserved, which a reply attributes to the model encoding text as an image.
- **Links:** [Hugging Face](https://huggingface.co/dx8152/Flux2-Klein-9B-Consistency)
- **Discussion:** [1](https://huggingface.co/dx8152/Flux2-Klein-9B-Consistency/discussions/3) · [2](https://huggingface.co/dx8152/Flux2-Klein-9B-Consistency/discussions/10) · [3](https://huggingface.co/dx8152/Flux2-Klein-9B-Consistency/discussions/11)

### OminiControl

**neural-model** · by Yuanshi9815 (NUS) · small LoRA on FLUX.1 params · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2024-11 · maintained

- **What it does:** A minimal framework that gives FLUX subject-driven and spatial control (edges, depth) using the model's own attention and a tiny set of extra parameters.
- **Good at:** Lightweight approach that works for both subject and spatial conditions; repo still receiving commits in 2026.
- **Weak at:** Quality on faces and fine detail is below newer editing models.
- **Research note (no link, unverified):** Referenced as the ancestor of several later in-context customisation methods.
- **Links:** [Repo](https://github.com/Yuanshi9815/OminiControl)
- **Popularity:** 1,960 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “OminiControl is a minimal yet powerful universal control framework for Diffusion Transformer models like FLUX.” [source](https://github.com/Yuanshi9815/OminiControl)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42757781) · [2](https://github.com/Yuanshi9815/OminiControl/issues/117) · [3](https://github.com/Yuanshi9815/OminiControl/issues/124)

### OmniGen2

**neural-model** · by VectorSpaceLab (BAAI) · multimodal LLM plus DiT (about 7B total) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-06 · maintained

- **What it does:** A unified multimodal model for text-to-image, instruction editing and in-context generation from several reference images.
- **Good at:** One model for editing and multi-image composition; the README documents CPU offload modes that cut VRAM roughly in half (or below 3 GB with sequential offload, but slow).
- **Weak at:** Natively wants about 17 GB; quality trails larger editors.
- **What people say:** Users report that instruction editing often changes the subject's identity, including with multi-image editing, and that it is very slow on an RTX 3060 with CPU offload. Setup has hit missing Triton and model download problems.
- **Links:** [Repo](https://github.com/VectorSpaceLab/OmniGen2) · [Paper](https://arxiv.org/abs/2506.18871)
- **Discussion:** [1](https://github.com/VectorSpaceLab/OmniGen2/issues/47) · [2](https://github.com/VectorSpaceLab/OmniGen2/issues/30) · [3](https://github.com/VectorSpaceLab/OmniGen2/issues/81) · [4](https://github.com/VectorSpaceLab/OmniGen2/issues/26)
- **Popularity:** 4,121 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46655718) · [2](https://news.ycombinator.com/item?id=45217118)

### Qwen-Image-Edit 2509 / 2511

**neural-model** · by Qwen (Alibaba) · 20.4B params · needs about 14 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2025-12 · active

- **What it does:** A 20B instruction-edit model that takes multiple input images and keeps person, product and text consistent; 2509 added multi-image input and 2511 improved consistency.
- **Good at:** Multi-image composition and edits with readable text; Apache-2.0; community GGUF quants plus Lightning LoRAs make it practical.
- **Weak at:** Big: Q4-class GGUF is still around 12 GB plus a text encoder, so 16 GB cards need offload.
- **Research note (no link, unverified):** Over a million downloads of the Unsloth GGUF; most face, head and relight LoRAs target this model.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen-Image-Edit-2511)
- **Family** (as declared on Hugging Face): others here built on it: [Qwen-Image-Edit multiple-angles / relight / texture-apply LoRAs](../generation-image-3d-animation/image-editing-and-inpainting.md#qwen-image-edit-multiple-angles--relight--texture-apply-loras), [Marigold V2 roughness adapter (test)](../generation-image-3d-animation/pbr-texture-and-material-generation.md#marigold-v2-roughness-adapter-test), [Qwen-Image-Edit-2511 Lightning (4-step)](../generation-image-3d-animation/image-editing-and-inpainting.md#qwen-image-edit-2511-lightning-4-step), [Character turnaround-sheet LoRAs (Qwen-Image-Edit and FLUX Kontext)](../generation-image-3d-animation/multi-view-and-turnaround-image-generation-for-3d-pipelines.md#character-turnaround-sheet-loras-qwen-image-edit-and-flux-kontext), [Style-transfer LoRA for Qwen-Image-Edit-2511 (zooeyy)](../generation-image-3d-animation/neural-style-transfer.md#style-transfer-lora-for-qwen-image-edit-2511-zooeyy)
- **Popularity:** 1,574 Hugging Face likes · 247,029 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “The model can perform imaginative edits based on an input portrait while preserving the identity and visual characteristics of the subject.” [source](https://huggingface.co/Qwen/Qwen-Image-Edit-2511)

### DreamO

**neural-model** · by ByteDance · adapters on FLUX.1 dev (12B) params · needs about 7 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 code; FLUX.1-dev base licence applies · released 2025-04 · stale

- **What it does:** A unified customization framework that handles identity, subject, style and try-on references in one model, with a Nunchaku plus offload mode.
- **Good at:** Most flexible of the ByteDance trio; the README says Nunchaku plus offload cuts the original 24 GB need to about 6.5 GB.
- **Weak at:** Depends on specific diffusers versions; installs failed for several users.
- **What people say:** Issues are dominated by ComfyUI requests (later supported), a failed install on Windows with an RTX 3090 and diffusers version errors; a pull request reports around 20 seconds per 1024px image on a 3080.
- **Links:** [Repo](https://github.com/bytedance/DreamO)
- **Discussion:** [1](https://github.com/bytedance/DreamO/issues/15) · [2](https://github.com/bytedance/DreamO/issues/20) · [3](https://github.com/bytedance/DreamO/issues/35)
- **Popularity:** 1,648 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/bytedance/DreamO/issues/12) · [2](https://github.com/bytedance/DreamO/pull/97)

### InstantID

**neural-model** · by InstantX · IdentityNet plus adapter on SDXL params · needs about 10 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0; needs InsightFace antelopev2 models which are non-commercial research only · released 2024-01 · stale

- **What it does:** Zero-shot identity-preserving generation: one face photo drives an IdentityNet controlnet plus an image adapter on SDXL.
- **Good at:** Stronger likeness than IP-Adapter-FaceID in many demos; works with a single reference photo.
- **Weak at:** SDXL only, InsightFace licence limits commercial use, and the repo has been quiet since mid-2024.
- **Research note (no link, unverified):** One of the most starred repos in the category and widely supported in ComfyUI; the licence dependency is the main complaint.
- **Links:** [Hugging Face](https://huggingface.co/InstantX/InstantID) · [Repo](https://github.com/instantX-research/InstantID)
- **Popularity:** 11,992 GitHub stars · 893 Hugging Face likes · 90,317 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/instantX-research/InstantID/issues/42) · [2](https://news.ycombinator.com/item?id=43807878)

### PuLID (SDXL and FLUX)

**neural-model** · by ByteDance / Tsinghua (ToTheBeginning) · ID adapter params · memory need unknown · runs on nvidia · licence: Apache-2.0 code; InsightFace models are non-commercial · released 2024-04 · stale

- **What it does:** Tuning-free ID customization with a contrastive alignment loss so identity is injected without wrecking the base model's style or prompt following.
- **Good at:** Identity transfer that still follows the prompt, on both SDXL and FLUX.
- **Weak at:** FLUX variant is heavy; InsightFace licence.
- **Research note (no link, unverified):** Commonly used through ComfyUI node packs; fewer direct user threads found.
- **Links:** [Repo](https://github.com/ToTheBeginning/PuLID)
- **Popularity:** 3,560 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/ToTheBeginning/PuLID/issues/65) · [2](https://news.ycombinator.com/item?id=42378337)

### UNO

**neural-model** · by ByteDance · LoRA-style adapters on FLUX.1 dev (12B) params · needs about 16 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 code; FLUX.1-dev base licence applies · released 2025-04 · stale

- **What it does:** Universal customization for single and multi-subject images using in-context generation with a progressive data pipeline; the repo's fp8 plus offload mode brings peak memory to about 16 GB.
- **Good at:** Multi-subject consistency without per-subject training.
- **Weak at:** Slow on consumer cards (a user reported 30 minutes on a 24 GB 3090 before the fp8 mode) and awkward installs with Blackwell GPUs.
- **What people say:** Issues show install problems on RTX 50-series, meta-device errors, and a user video tutorial for WSL2 deployment.
- **Links:** [Hugging Face](https://huggingface.co/bytedance-research/UNO) · [Repo](https://github.com/bytedance/UNO)
- **Family** (as declared on Hugging Face): fine-tuned from [FLUX.1-dev (bf16 transformer)](../generation-image-3d-animation/text-to-image-general.md#flux1-dev-bf16-transformer)
- **Discussion:** [1](https://github.com/bytedance/UNO/issues/19) · [2](https://github.com/bytedance/UNO/issues/42) · [3](https://github.com/bytedance/UNO/issues/30)
- **Popularity:** 1,364 GitHub stars · 182 Hugging Face likes · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/bytedance/UNO/issues/48)

### USO

**neural-model** · by ByteDance · adapters on FLUX.1 dev (12B) params · needs about 16 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 code; FLUX.1-dev base licence applies · released 2025-08 · stale

- **What it does:** Unified style- and subject-driven generation that disentangles content from style so you can use style references, subject references or both.
- **Good at:** Style transfer plus subject reference in one model; fp8 plus offload mode peaks around 16 GB for one reference and about 18 GB for several.
- **Weak at:** Identity fidelity can be disappointing; multi-reference mode exceeds 16 GB.
- **What people say:** Users asked for ComfyUI support, quantized checkpoints, and reported that likeness from a selfie looked unrecognisable to family; another said a character does not blend naturally into a reference scene.
- **Links:** [Hugging Face](https://huggingface.co/bytedance-research/USO) · [Repo](https://github.com/bytedance/USO)
- **Family** (as declared on Hugging Face): fine-tuned from [FLUX.1-dev (bf16 transformer)](../generation-image-3d-animation/text-to-image-general.md#flux1-dev-bf16-transformer)
- **Discussion:** [1](https://github.com/bytedance/USO/issues/14) · [2](https://github.com/bytedance/USO/issues/13) · [3](https://github.com/bytedance/USO/issues/9)
- **Popularity:** 1,241 GitHub stars · 190 Hugging Face likes · 228 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/bytedance/USO/issues/26) · [2](https://github.com/bytedance/USO/issues/5)

## Where to watch

- github.com/bytedance
- huggingface.co/black-forest-labs
- huggingface.co/Qwen
- huggingface.co/bytedance-research
- r/StableDiffusion
- r/comfyui
- UNO and USO (also FLUX-based, Apache-2.0 adapters) follow the same memory profile.
