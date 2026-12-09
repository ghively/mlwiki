# Identity-preserving portraits

*Family: [Generation: image, 3D & animation](README.md) · 17 entries · maturity: moving-fast · researched 2026-12-02*

Generates new images of a specific person (or edits their photo) from one or a few reference photos so the face stays recognisably the same, without training a new model per person.

**Uses:** Personal avatars and profile pictures; Photo recrafting in new styles and scenes; Consistent characters across a series of images; Concept art with a model's face; Game and story characters from a reference

## State of play

The 2024 generation of tuning-free adapters (IP-Adapter-FaceID, InstantID, PhotoMaker, PuLID, ConsistentID, Arc2Face) is built on SDXL or SD1.5 and fits comfortably in 8-12 GB; they depend on InsightFace face embeddings, whose licence is non-commercial and is the main legal trap. FLUX-era versions (PuLID-FLUX, InfiniteYou) need about 12-16 GB with quantization and offload and InfiniteYou's weights are non-commercial. By late 2025 the centre of gravity moved to general reference-editing models that preserve identity through in-context image input: FLUX.1 Kontext dev (12B, non-commercial), FLUX.2 klein 4B (Apache-2.0, about 13 GB), Qwen-Image-Edit-2511 (20B, Apache-2.0, GGUF Q4 about 12.8 GB) and OmniGen2 (Apache-2.0, 4B). Users now also ask for PuLID and InfiniteYou on Z-Image, Qwen-Image and Krea, which do not exist yet, and per-person LoRA training on a 6B model like Z-Image is cheap. Open problems: group photos, non-Western faces, gender drift, licence-clean face encoders.

## What's still missing

No licence-clean, small open face encoder: nearly every strong adapter depends on InsightFace non-commercial weights. No ID adapter for Z-Image, Qwen-Image or Krea yet; group-photo identity (5-10 people) is research-only; and the newest open reference-edit models rarely publish identity-specific guidance.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Arc2Face](#arc2face) | neural-model | ? | ? | nvidia | Code MIT; weights licence not stated; depends on InsightFace antelopev2 and an ArcFace model | maintained |
| [ConsistentID](#consistentid) | neural-model | ? | ? | nvidia | MIT per the repo sidebar (README badge says Apache-2.0) | maintained |
| [DreamO](#dreamo) | neural-model | 6.5 GB | ≤16 GB | nvidia, apple | Apache-2.0 | maintained |
| [FLUX.1 Kontext dev](#flux1-kontext-dev) | neural-model | ? | ? | nvidia | FLUX.1 \[dev\] Non-Commercial License (model page says outputs can be used commercially; check the licence) | maintained |
| [FLUX.2 klein 4B](#flux2-klein-4b) | neural-model | 13 GB | ≤16 GB | nvidia | Apache-2.0 (the 9B variant is under a different licence) | active |
| [OmniGen2](#omnigen2) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [Per-identity LoRA training (ai-toolkit, kohya sd-scripts, OneTrainer)](#per-identity-lora-training-ai-toolkit-kohya-sd-scripts-onetrainer) | library | ? | ? | nvidia, amd, apple | ai-toolkit MIT; sd-scripts Apache-2.0; OneTrainer AGPL-3.0 | active |
| [PuLID (SDXL v1.1 and FLUX v0.9.1)](#pulid-sdxl-v11-and-flux-v091) | neural-model | 12 GB | ≤16 GB | nvidia, apple | Apache-2.0 repo; weights follow base models and InsightFace terms | maintained |
| [Qwen-Image-Edit-2511](#qwen-image-edit-2511) | neural-model | 13 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [UniPortrait](#uniportrait) | neural-model | ? | ? | nvidia | Apache-2.0 | maintained |
| [UNO](#uno) | neural-model | 16 GB | ≤16 GB | nvidia, amd, apple | Apache-2.0 code; base FLUX.1-dev terms apply | maintained |
| [USO](#uso) | neural-model | 16 GB | ≤16 GB | nvidia | Apache-2.0 code; base FLUX.1-dev terms apply; weights need an HF token | maintained |
| [Z-Image-Turbo (plus per-person LoRA)](#z-image-turbo-plus-per-person-lora) | neural-model | 16 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [InfiniteYou (FLUX)](#infiniteyou-flux) | neural-model | 16 GB | ≤16 GB | nvidia | Code Apache-2.0; weights CC BY-NC 4.0 (academic research only) | stale |
| [InstantID](#instantid) | neural-model | ? | ? | nvidia | Code Apache-2.0; checkpoints research use only; InsightFace models non-commercial research only | stale |
| [IP-Adapter-FaceID (Plus / PlusV2 / Portrait)](#ip-adapter-faceid-plus--plusv2--portrait) | neural-model | ? | ? | nvidia | Research only; depends on InsightFace non-commercial models | stale |
| [PhotoMaker V2](#photomaker-v2) | neural-model | 11 GB | ≤16 GB | nvidia, apple | Licence section present in repo (terms not read); HF cards list Apache-2.0 | stale |

## Entries

### Arc2Face

**neural-model** · by Foivos Paraperas Papantoniou et al. · SD1.5 with ArcFace-embedding conditioning params · memory need unknown · runs on nvidia · licence: Code MIT; weights licence not stated; depends on InsightFace antelopev2 and an ArcFace model · released 2024-03 · maintained

- **What it does:** ECCV 2024 Oral: generates face images from only an ArcFace identity vector, with ControlNet pose control and an Expression Adapter (Oct 2025) using FLAME blendshapes.
- **Good at:** Pure identity-to-face model, useful for synthetic datasets (SynthFaces extends it); permissive code.
- **Weak at:** Faces only (no scenes or text prompting); ControlNet setup is the trickiest part; only the largest face is used.
- **Research note (no link, unverified):** A 2026 arXiv paper (SynthFaces) built a balanced identity dataset on it, so researchers actively use it.
- **Links:** [Hugging Face](https://huggingface.co/FoivosPar/Arc2Face) · [Repo](https://github.com/foivospar/Arc2Face)
- **Popularity:** 809 GitHub stars · 31 Hugging Face likes · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “Originally, Arc2Face is an ID-conditioned face model designed to generate diverse, ID-consistent photos of a person given only its ArcFace ID-embedding.” [source](https://huggingface.co/FoivosPar/Arc2Face)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The model may reflect the biases of the training data or the ID encoder.” [source](https://huggingface.co/FoivosPar/Arc2Face)
- **Discussions that name it:** [1](https://github.com/foivospar/Arc2Face/issues/8) · [2](https://github.com/foivospar/Arc2Face/issues/1) · [3](https://github.com/foivospar/Arc2Face/issues/34) · [4](https://github.com/foivospar/Arc2Face/issues/3) · [5](https://github.com/foivospar/Arc2Face/issues/24)

### ConsistentID

**neural-model** · by JackAILab · adapter on SD1.5 and SDXL params · memory need unknown · runs on nvidia · licence: MIT per the repo sidebar (README badge says Apache-2.0) · released 2024-04 · maintained

- **What it does:** Adds facial parsing and ID embeddings for fine-grained identity-preserving portrait generation, customization in seconds with no LoRA training, accepted to TPAMI in Dec 2025.
- **Good at:** MIT-licensed option; supports gender, age changes and identity mixing; LoRA compatible.
- **Weak at:** Licence labels conflict; extended SDXL model and data were still to-do.
- **Research note (no link, unverified):** No community reports read.
- **Links:** [Hugging Face](https://huggingface.co/JackAILab/ConsistentID) · [Repo](https://github.com/JackAILab/ConsistentID)
- **Popularity:** 1,027 GitHub stars · 9 Hugging Face likes · 527 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/JackAILab/ConsistentID/issues/41) · [2](https://github.com/JackAILab/ConsistentID/issues/11) · [3](https://github.com/JackAILab/ConsistentID/issues/24)

### DreamO

**neural-model** · by ByteDance (SIGGRAPH Asia 2025) · FLUX-based, LoRA-style modules params · needs about 6.5 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2025-05 · maintained

- **What it does:** Unified customization framework covering identity, object/character (IP), virtual try-on and style, and combinations of them, in one FLUX-based model.
- **Good at:** Official nunchaku-quantized mode with offload cuts the 24 GB need to about 6.5 GB (about 20 s per 1024 px image on an RTX 3080); runs on Apple MPS; Turbo LoRA drops steps to 12.
- **Weak at:** README admits face contamination worse than PuLID, glossy faces, over-saturation, limb or text artifacts, and style consistency that is not stable; v1.1 with nunchaku needs diffusers 0.33.1.
- **What people say:** The GitHub issues show people want ComfyUI support, and a Nunchaku PR aimed at faster inference with under ~7GB of VRAM. Reported problems include setup failures on Windows with an RTX 3090, incompatibility with newer diffusers versions, and 'plastic'-looking faces in the Hugging Face demo regardless of step count.
- **Links:** [Repo](https://github.com/bytedance/DreamO) · [Paper](https://arxiv.org/abs/2504.16915)
- **Discussion:** [1](https://github.com/bytedance/DreamO/issues/12) · [2](https://github.com/bytedance/DreamO/issues/35) · [3](https://github.com/bytedance/DreamO/pull/97) · [4](https://github.com/bytedance/DreamO/issues/15) · [5](https://github.com/bytedance/DreamO/issues/20) · [6](https://github.com/bytedance/DreamO/issues/9)
- **Popularity:** 1,648 GitHub stars · licence on record: Apache-2.0

### FLUX.1 Kontext dev

**neural-model** · by Black Forest Labs · 12B params · memory need unknown · runs on nvidia · licence: FLUX.1 \[dev\] Non-Commercial License (model page says outputs can be used commercially; check the licence) · released 2025-06 · maintained

- **What it does:** In-context image editing that keeps a character, style or object across successive edits without fine-tuning; GGUF and Nunchaku quantizations make 12B workable on consumer cards.
- **Good at:** Strong at keeping a subject consistent through multi-step edits; huge community quantization ecosystem.
- **Weak at:** Non-commercial licence; the card makes no specific facial-identity claim; VRAM guidance only via Diffusers docs.
- **Research note (no link, unverified):** Hugging Face shows hundreds of thousands of downloads of GGUF versions from QuantStack, Unsloth and others.
- **Links:** [Hugging Face](https://huggingface.co/black-forest-labs/FLUX.1-Kontext-dev) · [Paper](https://arxiv.org/abs/2506.15742)
- **Family** (as declared on Hugging Face): others here built on it: [FLUX.1 Kontext relighting LoRAs](../generation-image-3d-animation/image-relighting-ic-light-and-relighting-models.md#flux1-kontext-relighting-loras)
- **Popularity:** 2,962 Hugging Face likes · 139,677 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44507671) · [2](https://news.ycombinator.com/item?id=44388441)

### FLUX.2 klein 4B

**neural-model** · by Black Forest Labs · 4B params · needs about 13 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 (the 9B variant is under a different licence) · released unknown · active

- **What it does:** Rectified-flow transformer for text-to-image and multi-reference editing in one model; runs in about 13 GB on RTX 3090/4070-class cards, with fp8 and GGUF builds.
- **Good at:** Commercial-friendly licence; reference images can be supplied for editing so a face can be carried across images.
- **Weak at:** Card makes no identity-preservation claims; rendered text can be distorted.
- **What people say:** Practitioners note the 4B model is small enough to run on phones: one commenter says it runs on iPhone through the Draw Things app with 6- or 8-bit quantization, and that it is faster there than a rival 1-bit model, with a package including text encoder of about 6 GiB. Others praise a pure-C, zero-dependency implementation of it, and one commenter points to the Klein 4B and 9B as examples of models people could serve on spare Apple hardware. Some are skeptical of Black Forest Labs' pitch for 'latency-critical production' use.
- **Links:** [Hugging Face](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B)
- **Family** (as declared on Hugging Face): others here built on it: [Pixel Art Sprite LoRA for FLUX.2-klein-4B (Limbicnation)](../generation-image-3d-animation/pixel-art-and-sprites.md#pixel-art-sprite-lora-for-flux2-klein-4b-limbicnation), [FLUX.2 klein 4B 2x2 Sprite Sheet LoRA](../generation-image-3d-animation/sprite-animation.md#flux2-klein-4b-2x2-sprite-sheet-lora)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48350290) · [2](https://news.ycombinator.com/item?id=48350273) · [3](https://news.ycombinator.com/item?id=46689032) · [4](https://news.ycombinator.com/item?id=47789034) · [5](https://news.ycombinator.com/item?id=46654854)
- **Popularity:** 1,166 Hugging Face likes · 484,870 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “FLUX.2 \[klein\] 4B is a 4 billion parameter rectified flow transformer capable of generating images from text descriptions and supports multi-reference editing capabilities.” [source](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “While the model can output text, text rendered may be inaccurate or subject to distortion.” [source](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B)

### OmniGen2

**neural-model** · by OmniGen2 team · 4B params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-06 · maintained

- **What it does:** Unified multimodal generator with in-context generation from human and object reference images; natively about 17 GB, CPU offload halves it, sequential offload goes under 3 GB (slowly).
- **Good at:** Apache-2.0; GGUF and DF11 builds exist; one model for generation and editing.
- **Weak at:** Small or blurry inputs give poor output; higher image guidance can ignore the prompt; does not market identity preservation.
- **What people say:** Commenters mention OmniGen2 mainly as one of several open models in image-generation and editing comparisons, where smaller local models like it were seen as more constrained and needing extra prompting to get odd subjects right. One user said it tends to change the image globally when editing, though careful prompting can reduce the alterations. Another wished open models with similar functionality, like OmniGen2, got as much attention as the closed Kontext.
- **Links:** [Hugging Face](https://huggingface.co/OmniGen2/OmniGen2)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46655718) · [2](https://news.ycombinator.com/item?id=45217118) · [3](https://news.ycombinator.com/item?id=44561199)
- **Popularity:** 463 Hugging Face likes · 5,639 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Unlike OmniGen v1, OmniGen2 features two distinct decoding pathways for text and image modalities, utilizing unshared parameters and a decoupled image tokenizer.” [source](https://huggingface.co/OmniGen2/OmniGen2)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Text-to-Image Generation: Creates high-fidelity and aesthetically pleasing images from textual prompts.” [source](https://huggingface.co/OmniGen2/OmniGen2)

### Per-identity LoRA training (ai-toolkit, kohya sd-scripts, OneTrainer)

**library** · by ostris / kohya-ss / Nerogar · memory need unknown · runs on nvidia, amd, apple · licence: ai-toolkit MIT; sd-scripts Apache-2.0; OneTrainer AGPL-3.0 · released 2022 · active

- **What it does:** The traditional route to identity: fine-tune a LoRA on 10-30 photos of a person for SDXL, FLUX or Z-Image, then prompt normally.
- **Good at:** Highest likeness and works with any base model; no face-embedding licence problem.
- **Weak at:** Needs a minute-to-hours training run and a photo set per person; VRAM depends on base model (my estimate for 12 GB with quantization).
- **Research note (no link, unverified):** The tools are all actively updated in Nov-Dec 2026 and ai-toolkit alone has over 12,000 stars.
- **Links:** [Repo](https://github.com/ostris/ai-toolkit)
- **Popularity:** 12,762 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/ostris/ai-toolkit/issues/612) · [2](https://github.com/ostris/ai-toolkit/issues/953) · [3](https://github.com/ostris/ai-toolkit/issues/108) · [4](https://github.com/ostris/ai-toolkit/issues/73)

### PuLID (SDXL v1.1 and FLUX v0.9.1)

**neural-model** · by ByteDance (ToTheBeginning) · adapter on SDXL or FLUX.1-dev params · needs about 12 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 repo; weights follow base models and InsightFace terms · released 2024-05 · maintained

- **What it does:** Tuning-free ID customization using contrastive alignment and a Lightning-style loss so the adapter does not disturb the base model's prompt following; FLUX version runs on a 16 GB card and the local demo supports 12 GB with fp8.
- **Good at:** Good prompt-following while keeping identity; FLUX variant is consumer-GPU friendly.
- **Weak at:** v0.9.0 FLUX had weak ID fidelity for some male inputs (v0.9.1 improves); no Qwen-Image, Z-Image or Krea versions despite repeated requests.
- **What people say:** Users asked for PuLID on Z-Image, Qwen-Image, Krea and Wan 2.2, and one contributor got PuLID-FLUX running on an Apple M3 Ultra with MPS patches (about 22 s at 512 px, 98 s at 1024 px).
- **Links:** [Hugging Face](https://huggingface.co/guozinan/PuLID) · [Repo](https://github.com/ToTheBeginning/PuLID)
- **Discussion:** [1](https://github.com/ToTheBeginning/PuLID/issues/220) · [2](https://github.com/ToTheBeginning/PuLID/issues/217)
- **Popularity:** 3,560 GitHub stars · 231 Hugging Face likes · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42378337) · [2](https://github.com/ToTheBeginning/PuLID/issues/65)

### Qwen-Image-Edit-2511

**neural-model** · by Alibaba Qwen · 20B params · needs about 13 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025 · active

- **What it does:** 20B image-editing model whose 2511 update lists reduced drift and better character and identity consistency, including multi-person group photos; Unsloth GGUF quants run from 7.7 GB (Q2) to 40.9 GB, with Q4_K_M at 12.8 GB.
- **Good at:** Apache-2.0 and very strong instruction editing; Lightning (few-step) variants are popular.
- **Weak at:** Q4 file is 12.8 GB before the text encoder, so a 16 GB card needs offload; footprint figure is the diffusion-weights file, not a measured total.
- **What people say:** Commenters call Qwen-Image-Edit-2511 a decent open-weight editor, one of Alibaba's two main image models alongside Z-Image, and some use it as an extra refinement step after Flux.2 Klein or Z-Image outputs. Its Apache 2.0 license was seen as a competitive pressure on Black Forest Labs' FLUX.2 release, though there is worry that Alibaba may not release further open-weight image models.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen-Image-Edit-2511)
- **Family** (as declared on Hugging Face): others here built on it: [Qwen-Image-Edit multiple-angles / relight / texture-apply LoRAs](../generation-image-3d-animation/image-editing-and-inpainting.md#qwen-image-edit-multiple-angles--relight--texture-apply-loras), [Marigold V2 roughness adapter (test)](../generation-image-3d-animation/pbr-texture-and-material-generation.md#marigold-v2-roughness-adapter-test), [Qwen-Image-Edit-2511 Lightning (4-step)](../generation-image-3d-animation/image-editing-and-inpainting.md#qwen-image-edit-2511-lightning-4-step), [Character turnaround-sheet LoRAs (Qwen-Image-Edit and FLUX Kontext)](../generation-image-3d-animation/multi-view-and-turnaround-image-generation-for-3d-pipelines.md#character-turnaround-sheet-loras-qwen-image-edit-and-flux-kontext), [Style-transfer LoRA for Qwen-Image-Edit-2511 (zooeyy)](../generation-image-3d-animation/neural-style-transfer.md#style-transfer-lora-for-qwen-image-edit-2511-zooeyy)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49023998) · [2](https://news.ycombinator.com/item?id=46728858) · [3](https://news.ycombinator.com/item?id=46047753)
- **Popularity:** 1,574 Hugging Face likes · 247,029 recent downloads · licence on record: apache-2.0

### UniPortrait

**neural-model** · by hejunjie9666 · adapter params · memory need unknown · runs on nvidia · licence: Apache-2.0 · released unknown · maintained

- **What it does:** Customizes one or several identities in the same image with a face-aware adapter, targeting multi-person scenes.
- **Good at:** Multi-ID composition that InstantID and PuLID lack.
- **Weak at:** A 2026 study found it can shift the identities of non-target people in two-person scenes.
- **Research note (no link, unverified):** Listed on Hugging Face at a few hundred downloads; arXiv study reports cross-person identity change.
- **Links:** [Hugging Face](https://huggingface.co/hejunjie9666/UniPortrait)
- **Popularity:** 4 Hugging Face likes · 183 recent downloads · licence on record: apache-2.0

### UNO

**neural-model** · by ByteDance (ICCV 2025) · trained from FLUX.1-dev params · needs about 16 GB of memory (estimate) · runs on nvidia, amd, apple · licence: Apache-2.0 code; base FLUX.1-dev terms apply · released 2025-04 · maintained

- **What it does:** One model that takes one or several reference images plus a prompt to generate the same subject(s) in a new scene, single- and multi-subject.
- **Good at:** Multi-subject consistency without per-subject training; fp8 plus offload mode.
- **Weak at:** README peak is about 16 GB in fp8 with offload (40-60 s per image on an RTX 3090); references are downscaled to 512 px (320 px for multi); authors say generalization is limited by data; AMD, RTX 50 and MPS need a manual torch install.
- **What people say:** The GitHub reports are mostly setup trouble: one user on a 3090 with 24GB said generation took about 30 minutes, and others hit device and checkpoint-loading errors, including on a new RTX 50-series card. A community tutorial notes the Flux-based model needs close to 80GB of downloads, and shows it working for placing a logo on a mug or an object under a parasol from up to four reference images. Training users also reported trouble saving the LoRA checkpoint.
- **Links:** [Hugging Face](https://huggingface.co/bytedance-research/UNO) · [Repo](https://github.com/bytedance/UNO) · [Paper](https://arxiv.org/abs/2504.02160)
- **Family** (as declared on Hugging Face): fine-tuned from [FLUX.1-dev (bf16 transformer)](../generation-image-3d-animation/text-to-image-general.md#flux1-dev-bf16-transformer)
- **Discussion:** [1](https://github.com/bytedance/UNO/issues/19) · [2](https://github.com/bytedance/UNO/issues/48) · [3](https://github.com/bytedance/UNO/issues/42) · [4](https://github.com/bytedance/UNO/issues/30) · [5](https://github.com/bytedance/UNO/issues/52)
- **Popularity:** 1,364 GitHub stars · 182 Hugging Face likes · licence on record: apache-2.0

### USO

**neural-model** · by ByteDance · FLUX.1-dev based params · needs about 16 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 code; base FLUX.1-dev terms apply; weights need an HF token · released 2025-08 · maintained

- **What it does:** Unified style- and subject-driven generation: put a subject in a scene, apply one or two style references, or both at once, optionally with ControlNet and LoRA.
- **Good at:** Combines identity and style in a single pass; ComfyUI support.
- **Weak at:** README peak is about 16 GB (single reference) to 18 GB (multiple) with fp8 and offload; framing of the reference must match the prompt; training code not yet released.
- **What people say:** Users on the USO GitHub report that likeness is a weak spot: one tried a selfie on the Hugging Face demo and said even their mother didn't recognize the result, and another found it couldn't blend a referenced woman into a New York street scene. Others ask for ComfyUI support, LoRA training guidance and a quantized checkpoint that fits a 4090, and report setup problems such as a startup error in app.py and noisy output on macOS MPS.
- **Links:** [Hugging Face](https://huggingface.co/bytedance-research/USO) · [Repo](https://github.com/bytedance/USO) · [Paper](https://arxiv.org/abs/2508.18966)
- **Family** (as declared on Hugging Face): fine-tuned from [FLUX.1-dev (bf16 transformer)](../generation-image-3d-animation/text-to-image-general.md#flux1-dev-bf16-transformer)
- **Discussion:** [1](https://github.com/bytedance/USO/issues/13) · [2](https://github.com/bytedance/USO/issues/9) · [3](https://github.com/bytedance/USO/issues/14) · [4](https://github.com/bytedance/USO/issues/5) · [5](https://github.com/bytedance/USO/issues/26) · [6](https://github.com/bytedance/USO/issues/20)
- **Popularity:** 1,241 GitHub stars · 190 Hugging Face likes · 228 recent downloads · licence on record: apache-2.0

### Z-Image-Turbo (plus per-person LoRA)

**neural-model** · by Tongyi-MAI (Alibaba) · 6B params · needs about 16 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-11 · active

- **What it does:** 6B distilled image model that fits comfortably within 16 GB; the README says a LoRA trains in a couple of hours on consumer GPUs, which makes per-person identity LoRAs cheap. Z-Image-Edit was still unreleased.
- **Good at:** Fast, realistic and Apache-2.0; community GGUFs run in as little as 4 GB through stable-diffusion.cpp (README, unverified).
- **Weak at:** No built-in identity feature; ID adapters like PuLID and InfiniteYou do not yet exist for it.
- **What people say:** Users in the PuLID and InfiniteYou trackers are asking for ports to Z-Image because of its speed and training ease.
- **Links:** [Hugging Face](https://huggingface.co/Tongyi-MAI/Z-Image-Turbo) · [Repo](https://github.com/Tongyi-MAI/Z-Image)
- **Family** (as declared on Hugging Face): others here built on it: [NitroFusion2](../generation-image-3d-animation/tiny-trainable-text-to-image.md#nitrofusion2), [Pixel Art Style LoRA for Z-Image Turbo](../generation-image-3d-animation/pixel-art-and-sprites.md#pixel-art-style-lora-for-z-image-turbo)
- **Discussion:** [1](https://github.com/ToTheBeginning/PuLID/issues/217)
- **Popularity:** 12,206 GitHub stars · 5,350 Hugging Face likes · 868,169 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49736651) · [2](https://news.ycombinator.com/item?id=49776977) · [3](https://github.com/Tongyi-MAI/Z-Image/issues/80)

### InfiniteYou (FLUX)

**neural-model** · by ByteDance · adapter on FLUX.1-dev params · needs about 16 GB of memory (estimate) · runs on nvidia · licence: Code Apache-2.0; weights CC BY-NC 4.0 (academic research only) · released 2025-03 · stale

- **What it does:** ICCV 2025 Highlight: FLUX-based photo recrafting that keeps identity (sim_stage1 for similarity, aes_stage2 for aesthetics); full bf16 needs about 43 GB, with CPU offload plus 8-bit about 16 GB peak.
- **Good at:** Strong FLUX-quality identity photos and works with schnell for 4-step runs.
- **Weak at:** Non-commercial weights; needs offload and quantization to hit 16 GB; may mis-gender the subject without prompt hints; users ask for Z-Image and Chroma support.
- **What people say:** Open issues ask for newer base-model support (Z-Image, Chroma), animal support and ControlNet combinations.
- **Links:** [Hugging Face](https://huggingface.co/ByteDance/InfiniteYou) · [Repo](https://github.com/bytedance/InfiniteYou)
- **Family** (as declared on Hugging Face): quantized from [FLUX.1-dev (bf16 transformer)](../generation-image-3d-animation/text-to-image-general.md#flux1-dev-bf16-transformer)
- **Discussion:** [1](https://github.com/bytedance/InfiniteYou/issues/47)
- **Popularity:** 2,692 GitHub stars · 638 Hugging Face likes · 1,717 recent downloads · licence on record: cc-by-nc-4.0

### InstantID

**neural-model** · by InstantX team · SDXL adapter plus IdentityNet ControlNet params · memory need unknown · runs on nvidia · licence: Code Apache-2.0; checkpoints research use only; InsightFace models non-commercial research only · released 2024-01 · stale

- **What it does:** Zero-shot identity-preserving generation from a single face photo using an ArcFace-style embedding adapter plus a face-landmark ControlNet on SDXL; compatible with LoRAs and other ControlNets.
- **Good at:** One photo is enough; strong likeness and the largest community footprint (about 92k downloads of the Hugging Face weights, ComfyUI nodes from cubiq and others).
- **Weak at:** Only the largest face is used (no multi-person); strong settings over-saturate; the research-only weights and InsightFace terms block commercial use.
- **What people say:** The issue tracker is now flooded with spam and unrelated posts, and one open request asks for Z-Image compatibility; the model has not been refreshed since 2024.
- **Links:** [Hugging Face](https://huggingface.co/InstantX/InstantID) · [Repo](https://github.com/instantX-research/InstantID)
- **Discussion:** [1](https://github.com/instantX-research/InstantID/issues/297)
- **Popularity:** 11,992 GitHub stars · 893 Hugging Face likes · 90,317 recent downloads · licence on record: apache-2.0

### IP-Adapter-FaceID (Plus / PlusV2 / Portrait)

**neural-model** · by Tencent AI Lab (h94 hosting) · adapters on SD1.5/SDXL params · memory need unknown · runs on nvidia · licence: Research only; depends on InsightFace non-commercial models · released 2023-12 · stale

- **What it does:** Adapters that condition Stable Diffusion on face-recognition embeddings (plus a CLIP image embedding in Plus/PlusV2); FaceID-Portrait takes several photos with no LoRA or ControlNet; SDXL versions are experimental.
- **Good at:** Lightweight and widely supported in A1111, ComfyUI (cubiq's IPAdapter plus) and Diffusers; about 255k downloads.
- **Weak at:** Not perfectly photoreal or consistent; limited by base model and the recognition model; non-commercial.
- **Research note (no link, unverified):** The model card itself says they do not achieve perfect photorealism or ID consistency.
- **Links:** [Hugging Face](https://huggingface.co/h94/IP-Adapter-FaceID)
- **Popularity:** 1,909 Hugging Face likes · 254,107 recent downloads

### PhotoMaker V2

**neural-model** · by Tencent ARC · SDXL adapter with stacked ID embedding params · needs about 11 GB of memory (estimate) · runs on nvidia, apple · licence: Licence section present in repo (terms not read); HF cards list Apache-2.0 · released 2024-01 · stale

- **What it does:** Training-free SDXL customization that fuses several photos of a person into a stacked ID embedding; V2 (Jul 2024) improves fidelity and adds ControlNet, T2I-Adapter and IP-Adapter scripts.
- **Good at:** Works with any SDXL checkpoint and LoRAs; minimum about 11 GB GPU per the README; stylisation controls.
- **Weak at:** More input photos needed for best likeness; high style strength reduces ID fidelity; sensitive to a torch 2.5.0 regression.
- **What people say:** One user got outputs unrelated to the input in the Gradio demo; the cause was a torch 2.5.0 problem fixed by downgrading.
- **Links:** [Hugging Face](https://huggingface.co/TencentARC/PhotoMaker-V2) · [Repo](https://github.com/TencentARC/PhotoMaker)
- **Discussion:** [1](https://github.com/TencentARC/PhotoMaker/issues/205)
- **Popularity:** 10,080 GitHub stars · 157 Hugging Face likes · 17,435 recent downloads · licence on record: apache-2.0

## Where to watch

- github.com/ToTheBeginning/PuLID issues (porting requests)
- bytedance and instantX-research on GitHub/HF
- Tongyi-MAI and Qwen on Hugging Face
- black-forest-labs
- r/StableDiffusion and r/comfyui for workflow threads
- arXiv cs.CV 'identity-preserving' (about 300 papers in 2026)
