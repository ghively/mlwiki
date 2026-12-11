# Image editing and inpainting

*Family: [Generation: image, 3D & animation](README.md) · 32 entries · maturity: moving-fast · researched 2026-12-02*

Changes an existing picture from a text instruction, reference images or a painted mask: swap an object, restyle, fill or remove a region, extend the canvas, or move the camera.

**Uses:** Object removal and background clean-up; Instruction edits ('make the jacket red'); Reference-based compositing and character consistency; Outpainting and canvas extension; Face or head swap workflows (with consent); Retouching inside Krita, Blender or Photoshop-style tools

## State of play

Instruction editing is now built into the main generation families: Qwen-Image-Edit-2511 (20B, Apache, 12.8 GB at Q4 plus a 4-step Lightning LoRA), FLUX.2 klein and FLUX 3 Image Klein (multi-reference, up to 10 images), Mage-Flow-Edit, Boogu-Image-0.1-Edit (10B), LongCat-Image-Edit, JoyAI-Image-Edit (spatial move/rotate/camera) and Qwen-Image 2.1 edit modes. Community opinion is split: Qwen 2511 is praised by some as the best open editor while klein is faster but accused of changing lighting and faces; 2511 users report a text-quality regression versus 2509 and multi-reference artefacts. LoRAs are the long tail (BFS head/face swap, multi-angle, relight, texture apply, outpaint). Classic inpainting still has real users: LaMa through IOPaint (the project is now archived), SD/SDXL inpaint checkpoints, BrushNet/PowerPaint and Krita's AI plugin, and non-neural OpenCV or PatchMatch fills remain fine for small holes. The big open-weights editors (Qwen Edit 20B, JoyAI 16B, FLUX.1 Kontext/Fill 12B) need Q4-Q8 GGUFs and offload to fit 16 GB. Community all-in-one merges such as Phr00t's Qwen-Image-Edit Rapid AIO (fp8, 4 steps, about 2.6K likes) were popular but the author announced in 2026 that he is winding down updates because newer editors arrived; the fp8 file is about 20 GB, so it needs offloading and is not listed.

## What's still missing

No open ≤16 GB editor reliably preserves identity, lighting and text at once; JoyAI/Boogu/Step1X are large; consistent video-length edits and mask-guided non-diffusion fixes remain open.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [BAGEL-7B-MoT (bf16/quantised)](#bagel-7b-mot-bf16quantised) | neural-model | 28 GB | 32 GB class | nvidia | Apache-2.0 | active |
| [BFS Best Face/Head Swap LoRAs](#bfs-best-facehead-swap-loras) | neural-model | 8 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | active |
| [Boogu-Image-0.1-Edit (+Turbo)](#boogu-image-01-edit-turbo) | neural-model | 12 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Bria FIBO 2.0 Edit](#bria-fibo-20-edit) | neural-model | 9 GB | ≤16 GB | cpu, nvidia, amd, apple | CC BY-NC 4.0 (commercial needs Bria agreement) | active |
| [FLUX 3 Image Klein (edit)](#flux-3-image-klein-edit) | neural-model | 8 GB | ≤16 GB | cpu, nvidia, amd, apple | FLUX Kommunity License v1.0 | active |
| [FLUX.1-Fill-dev (bf16)](#flux1-fill-dev-bf16) | neural-model | 24 GB | 32 GB class | nvidia, apple | FLUX.1 \[dev\] non-commercial | active |
| [FLUX.1-Kontext-dev (bf16)](#flux1-kontext-dev-bf16) | neural-model | 24 GB | 32 GB class | nvidia, apple | FLUX.1 \[dev\] non-commercial | active |
| [FLUX.2 klein 4B / 9B (edit)](#flux2-klein-4b--9b-edit) | neural-model | 6 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 (4B); FLUX Non-Commercial (9B) | active |
| [Fooocus inpaint](#fooocus-inpaint) | tool-app | 6 GB | ≤16 GB | nvidia | GPL-3.0 | maintained |
| [HiDream-E1.1 (Q8-class)](#hidream-e11-q8-class) | neural-model | 20 GB | 32 GB class | nvidia | MIT | active |
| [Inpaint-Anything / BrushNet / PowerPaint / MagicQuill](#inpaint-anything--brushnet--powerpaint--magicquill) | neural-model | 6 GB | ≤16 GB | nvidia | Apache-2.0 (Inpaint-Anything); MIT (PowerPaint); others see repos | maintained |
| [InstantX Qwen-Image ControlNet Inpainting](#instantx-qwen-image-controlnet-inpainting) | neural-model | 10 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [JoyAI-Image-Edit](#joyai-image-edit) | neural-model | 12 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [Kandinsky ImageSR 2.0 (and Prune-2.7B)](#kandinsky-imagesr-20-and-prune-27b) | neural-model | 7 GB | ≤16 GB | nvidia | MIT | active |
| [Krita AI Diffusion](#krita-ai-diffusion) | tool-app | 6 GB | ≤16 GB | cpu, nvidia, amd, apple | GPL-3.0 | active |
| [LaMa (Large Mask Inpainting) / IOPaint](#lama-large-mask-inpainting--iopaint) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | maintained |
| [LongCat-Image-Edit](#longcat-image-edit) | neural-model | 10 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | maintained |
| [Mage-Flow-Edit](#mage-flow-edit) | neural-model | 6 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | active |
| [MOSS-Image edit LoRAs (chinoll, HQ)](#moss-image-edit-loras-chinoll-hq) | neural-model | 6 GB | ≤16 GB | cpu, nvidia, amd, apple | see repos (base Apache-2.0) | active |
| [Open Vision Banana](#open-vision-banana) | neural-model | 10 GB | ≤16 GB | nvidia | FLUX Non-Commercial License | active |
| [OpenCV inpaint (Telea / Navier-Stokes) and PatchMatch / Resynthesizer](#opencv-inpaint-telea--navier-stokes-and-patchmatch--resynthesizer) | classical-method | 0.1 GB | ≤16 GB | cpu, nvidia, amd, apple, browser, phone, mcu | Apache-2.0 (OpenCV); GPL-3.0 (Resynthesizer) | maintained |
| [Qwen-Image 2.1 (edit modes)](#qwen-image-21-edit-modes) | neural-model | 8 GB | ≤16 GB | cpu, nvidia, amd, apple | Qwen Research License (non-commercial / research) | active |
| [Qwen-Image-Edit multiple-angles / relight / texture-apply LoRAs](#qwen-image-edit-multiple-angles--relight--texture-apply-loras) | neural-model | 12 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 / see repos | maintained |
| [Qwen-Image-Edit-2509 (Q8_0 GGUF)](#qwen-image-edit-2509-q8_0-gguf) | neural-model | 22 GB | 32 GB class | nvidia, apple, amd | Apache-2.0 | active |
| [Qwen-Image-Edit-2511](#qwen-image-edit-2511) | neural-model | 14 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Qwen-Image-Edit-2511 (Q8 equivalent)](#qwen-image-edit-2511-q8-equivalent) | neural-model | 22 GB | 32 GB class | nvidia, apple, amd | Apache-2.0 | active |
| [Qwen-Image-Edit-2511 Lightning (4-step)](#qwen-image-edit-2511-lightning-4-step) | neural-model | 12 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [SDXL / SD1.5 inpainting checkpoints (+ControlNet inpaint)](#sdxl--sd15-inpainting-checkpoints-controlnet-inpaint) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | CreativeML OpenRAIL(-M/++) | maintained |
| [WindowSeat reflection removal](#windowseat-reflection-removal) | neural-model | 12 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [FLUX.1 Fill dev](#flux1-fill-dev) | neural-model | 10 GB | ≤16 GB | cpu, nvidia, amd, apple | FLUX.1 \[dev\] Non-Commercial License | superseded |
| [FLUX.1 Kontext dev](#flux1-kontext-dev) | neural-model | 10 GB | ≤16 GB | cpu, nvidia, amd, apple | FLUX.1 \[dev\] Non-Commercial License | superseded |
| [Step1X-Edit](#step1x-edit) | neural-model | 14 GB | ≤16 GB | nvidia | Apache-2.0 | stale |

## Entries

### BAGEL-7B-MoT (bf16/quantised)

**neural-model** · by ByteDance Seed · 14B (7B active) params · needs about 28 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-05 · active

- **What it does:** Unified multimodal model that understands, generates and edits images; 14.7B total params means ~29 GB at bf16, so use an 8-bit or compressed build to land under 28 GB (not verified here).
- **Good at:** One model for chat, generation and editing.
- **Weak at:** bf16 just exceeds the band; quantised builds not verified.
- **What people say:** Users ask for a smaller 1.5B variant for development, and maintainers say it is not planned because it was not well optimized. Several threads ask for a GGUF version and a hosted demo, and one user says the official hosted demo lacked features. One thread claims the model is malware with no supporting evidence, and commenters ask for proof.
- **Links:** [Hugging Face](https://huggingface.co/ByteDance-Seed/BAGEL-7B-MoT)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct)
- **Discussion:** [1](https://huggingface.co/ByteDance-Seed/BAGEL-7B-MoT/discussions/1) · [2](https://huggingface.co/ByteDance-Seed/BAGEL-7B-MoT/discussions/21) · [3](https://huggingface.co/ByteDance-Seed/BAGEL-7B-MoT/discussions/5) · [4](https://huggingface.co/ByteDance-Seed/BAGEL-7B-MoT/discussions/3)
- **Popularity:** 1,225 Hugging Face likes · 10,014 recent downloads · licence on record: apache-2.0

### BFS Best Face/Head Swap LoRAs

**neural-model** · by Alissonerdx · LoRAs params · needs about 8 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2026-11 · active

- **What it does:** LoRA family for face, head and body replacement on Qwen-Image 2.1, Qwen Edit 2509/2511, FLUX.2 klein (4B/9B) and Krea 2.
- **Good at:** Very popular head-swap workflow, MIT.
- **Weak at:** Must match base/encoder/VAE family; misuse on non-consenting people.
- **Research note (no link, unverified):** ~1.6k likes and ~246k monthly downloads; failures are usually mismatched components.
- **Links:** [Hugging Face](https://huggingface.co/Alissonerdx/BFS-Best-Face-Swap)
- **Family** (as declared on Hugging Face): adapter on [Qwen-Image 2.1](../generation-image-3d-animation/text-to-image-general.md#qwen-image-21)
- **Popularity:** 1,572 Hugging Face likes · 246,887 recent downloads · licence on record: mit

### Boogu-Image-0.1-Edit (+Turbo)

**neural-model** · by Boogu team · 10B params · needs about 12 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-07 · active

- **What it does:** 10B editor for object insertion/removal, material and style change and Chinese/English text edits; Turbo is 4 steps; card says 12-16 GB cards need CPU offload and FP8.
- **Good at:** Apache, text edits, 4-step Turbo.
- **Weak at:** One reference image only, weak world knowledge, unstable consistency; the card calls it a research project.
- **Research note (no link, unverified):** ~190 likes.
- **Links:** [Hugging Face](https://huggingface.co/Boogu/Boogu-Image-0.1-Edit)
- **Popularity:** 190 Hugging Face likes · 231 recent downloads · licence on record: apache-2.0

### Bria FIBO 2.0 Edit

**neural-model** · by Bria AI · 8B params · needs about 9 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: CC BY-NC 4.0 (commercial needs Bria agreement) · released 2026-10 · active

- **What it does:** Structured-JSON editing and masked edits with up to 4 references and five style modes; Edit Turbo is the few-step variant.
- **Good at:** Attribute-wise control, licensed training data.
- **Weak at:** Non-commercial, prompt builder needs a Gemini key, multi-turn editing 'coming soon'.
- **Research note (no link, unverified):** Listed as experimental in StableGen.
- **Links:** [Hugging Face](https://huggingface.co/briaai/Fibo-2.0-dev)
- **Family** (as declared on Hugging Face): others here built on it: [RMBG-3.0](../vision/background-removal-and-matting.md#rmbg-30)
- **Popularity:** 233 Hugging Face likes · 1,203 recent downloads · licence on record: other

### FLUX 3 Image Klein (edit)

**neural-model** · by Black Forest Labs · 5.6B params · needs about 8 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: FLUX Kommunity License v1.0 · released 2026-10 · active

- **What it does:** Edits with up to 10 references plus bounding-box placement on a 0-1000 grid; GGUF/FP8 builds exist.
- **Good at:** Box-guided placement, multi-reference.
- **Weak at:** Edits can leak outside the target; needs a large prompt upsampler for best results.
- **What people say:** Commenters say Flux 3 Klein is smaller than Flux 2 Klein and is mainly an editing model, and the bounding-box source and target placement looks like a nice fine-grained control. Many who tested text-to-image report poor results, such as half-melted faces and malformed hands and fingers, worse than Flux 2 Klein 9B. One suggests it needs the official prompt upsampler to work well, though its own example image reportedly shows a man with six fingers.
- **Links:** [Hugging Face](https://huggingface.co/black-forest-labs/flux-3-image-klein)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50105565) · [2](https://news.ycombinator.com/item?id=50125288) · [3](https://news.ycombinator.com/item?id=50124336) · [4](https://news.ycombinator.com/item?id=50124372) · [5](https://news.ycombinator.com/item?id=50128928) · [6](https://news.ycombinator.com/item?id=50120144)
- **Popularity:** 1,177 Hugging Face likes · 119,244 recent downloads · licence on record: other

### FLUX.1-Fill-dev (bf16)

**neural-model** · by Black Forest Labs · 12B params · needs about 24 GB of memory (estimate) · runs on nvidia, apple · licence: FLUX.1 \[dev\] non-commercial · released 2024-11 · active

- **What it does:** Inpainting and outpainting model on the 12B FLUX transformer.
- **Good at:** Clean mask inpainting and outpainting.
- **Weak at:** Non-commercial; single-task.
- **What people say:** Users ask how to train LoRAs or fine-tune the fill model, and one reply reports a community trainer working on a consumer GPU, while another reports blurrier inpainting from a home-made training script. Requests for LoRA extracts and GGUF quants recur. One thread reports a state_dict loading error that was fixed by updating ComfyUI.
- **Links:** [Hugging Face](https://huggingface.co/black-forest-labs/FLUX.1-Fill-dev)
- **Family** (as declared on Hugging Face): others here built on it: [CatVTON-FLUX](../generation-image-3d-animation/virtual-try-on-catvton-idm-vton-class.md#catvton-flux)
- **Discussion:** [1](https://huggingface.co/black-forest-labs/FLUX.1-Fill-dev/discussions/26) · [2](https://huggingface.co/black-forest-labs/FLUX.1-Fill-dev/discussions/31) · [3](https://huggingface.co/black-forest-labs/FLUX.1-Fill-dev/discussions/2) · [4](https://huggingface.co/black-forest-labs/FLUX.1-Fill-dev/discussions/1)
- **Popularity:** 1,410 Hugging Face likes · 52,482 recent downloads · licence on record: other

### FLUX.1-Kontext-dev (bf16)

**neural-model** · by Black Forest Labs · 12B params · needs about 24 GB of memory (estimate) · runs on nvidia, apple · licence: FLUX.1 \[dev\] non-commercial · released 2025-05 · active

- **What it does:** In-context instruction image editing on the 12B FLUX transformer, bf16 ~24 GB.
- **Good at:** Consistent character and object edits by text instruction.
- **Weak at:** Non-commercial; Q8 halves memory.
- **What people say:** One commenter describes it as gaining traction quickly and inspiring many derivatives on Hugging Face. Another points to its non-commercial licence as a drawback.
- **Links:** [Hugging Face](https://huggingface.co/black-forest-labs/FLUX.1-Kontext-dev)
- **Family** (as declared on Hugging Face): others here built on it: [FLUX.1 Kontext relighting LoRAs](../generation-image-3d-animation/image-relighting-ic-light-and-relighting-models.md#flux1-kontext-relighting-loras)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44507671) · [2](https://news.ycombinator.com/item?id=44388441)
- **Popularity:** 2,962 Hugging Face likes · 139,677 recent downloads · licence on record: other

### FLUX.2 klein 4B / 9B (edit)

**neural-model** · by Black Forest Labs · 4B / 9B params · needs about 6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 (4B); FLUX Non-Commercial (9B) · released 2026-01 · active

- **What it does:** Same checkpoint generates and edits, including multi-reference edits in 4 steps; a webcam low-latency pipeline and head-swap LoRAs exist.
- **Good at:** Speed, reference compositing, LoRA breadth.
- **Weak at:** A Reddit poster says it 'changes the lighting, distorts faces, and gives weird anatomy' compared with Qwen Edit.
- **What people say:** GT123 on Hub: 'Flux Klein edit is better than Qwen'; the Reddit poster disagrees, so opinion is split.
- **Links:** [Hugging Face](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B)
- **Family** (as declared on Hugging Face): others here built on it: [Pixel Art Sprite LoRA for FLUX.2-klein-4B (Limbicnation)](../generation-image-3d-animation/pixel-art-and-sprites.md#pixel-art-sprite-lora-for-flux2-klein-4b-limbicnation), [FLUX.2 klein 4B 2x2 Sprite Sheet LoRA](../generation-image-3d-animation/sprite-animation.md#flux2-klein-4b-2x2-sprite-sheet-lora)
- **Discussion:** [1](https://t.me/s/rStableDiffusion/62961) · [2](https://huggingface.co/Tongyi-MAI/Z-Image-Turbo/discussions/135) · [3](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B/discussions)
- **Popularity:** 1,166 Hugging Face likes · 484,870 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “FLUX.2 \[klein\] 4B is a 4 billion parameter rectified flow transformer capable of generating images from text descriptions and supports multi-reference editing capabilities.” [source](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “While the model can output text, text rendered may be inaccurate or subject to distortion.” [source](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47789034)

### Fooocus inpaint

**tool-app** · by lllyasviel · needs about 6 GB of memory (estimate) · runs on nvidia · licence: GPL-3.0 · released 2023 · maintained

- **What it does:** SDXL front-end with its own inpaint and outpaint models; the repo is now bug-fix-only.
- **Good at:** One-click inpaint on 8 GB.
- **Weak at:** SDXL only; no new architectures planned.
- **What people say:** A contributor's PR adds macOS install steps, saying the Linux steps work on an M1 Mac once PyTorch is installed and that the first run was error-free.
- **Links:** [Repo](https://github.com/lllyasviel/Fooocus)
- **Discussion:** [1](https://github.com/lllyasviel/Fooocus/pull/129)
- **Popularity:** 54,020 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45356651) · [2](https://github.com/lllyasviel/Fooocus/issues/3862) · [3](https://github.com/lllyasviel/Fooocus/issues/690)

### HiDream-E1.1 (Q8-class)

**neural-model** · by HiDream.ai · 17B params · needs about 20 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2025-07 · active

- **What it does:** Instruction editing built on HiDream-I1; 17.1B params, Q8 footprint inferred from the I1 GGUF.
- **Good at:** MIT-licensed instruction editing.
- **Weak at:** Less community tooling than Kontext or Qwen edit.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/HiDream-ai/HiDream-E1-1)
- **Family** (as declared on Hugging Face): fine-tuned from [HiDream-I1 (Full / Dev / Fast)](../generation-image-3d-animation/text-to-image-general.md#hidream-i1-full--dev--fast)
- **Popularity:** 217 Hugging Face likes · 158 recent downloads · licence on record: mit

### Inpaint-Anything / BrushNet / PowerPaint / MagicQuill

**neural-model** · by assorted research labs · SD-based params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 (Inpaint-Anything); MIT (PowerPaint); others see repos · released 2023 · maintained

- **What it does:** Research inpaint stacks: SAM-plus-inpaint pipelines, plug-and-play BrushNet branch, task-aware PowerPaint and the interactive MagicQuill.
- **Good at:** Click-to-remove or brush-guided edits.
- **Weak at:** Built on SD1.5/SDXL; slow-moving.
- **What people say:** The comments are all GitHub issues on Inpaint-Anything, and they are mostly about getting it to run. People hit dependency and version problems (a missing Detectron, a torchtext.legacy import error on Colab, a Hydra dataclass error on Python 3.12), an import error launching the local web UI, errors running the video removal script, and confusion over passing multiple point coordinates to the SAM-plus-LaMa remove pipeline. Setup friction is the main theme; the comments say little about output quality.
- **Links:** [Repo](https://github.com/geekyutao/Inpaint-Anything)
- **Discussion:** [1](https://github.com/geekyutao/Inpaint-Anything/issues/26) · [2](https://github.com/geekyutao/Inpaint-Anything/issues/15) · [3](https://github.com/geekyutao/Inpaint-Anything/issues/60) · [4](https://github.com/geekyutao/Inpaint-Anything/issues/35) · [5](https://github.com/geekyutao/Inpaint-Anything/issues/107) · [6](https://github.com/geekyutao/Inpaint-Anything/issues/154)
- **Popularity:** 7,739 GitHub stars · licence on record: Apache-2.0

### InstantX Qwen-Image ControlNet Inpainting

**neural-model** · by InstantX · 2B params · needs about 10 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-09 · maintained

- **What it does:** Mask inpaint and outpaint ControlNet for Qwen-Image (six copied blocks, trained 65k steps on 10M images).
- **Good at:** Mask-driven fills on Qwen-Image.
- **Weak at:** Prompt-sensitive; want full-image descriptions.
- **What people say:** Krita users keep asking for Qwen support (request has 28 comments).
- **Links:** [Hugging Face](https://huggingface.co/InstantX/Qwen-Image-ControlNet-Inpainting)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen-Image (original / 2512)](../generation-image-3d-animation/text-to-image-general.md#qwen-image-original--2512)
- **Discussion:** [1](https://github.com/Acly/krita-ai-diffusion/issues/1939)
- **Popularity:** 122 Hugging Face likes · 6,078 recent downloads · licence on record: apache-2.0

### JoyAI-Image-Edit

**neural-model** · by JD.com Open Source · 16B params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2026-05 · active

- **What it does:** Spatial editing: move an object into a red box, rotate it to a canonical view or change camera yaw and pitch; needs diffusers from source.
- **Good at:** Object rotation, camera moves.
- **Weak at:** Template-bound prompts, 16B BF16.
- **Research note (no link, unverified):** Has over 100k downloads of the Diffusers repo.
- **Links:** [Hugging Face](https://huggingface.co/jdopensource/JoyAI-Image-Edit-Diffusers)
- **Popularity:** 23 Hugging Face likes · 117,600 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “JoyAI-Image-Edit is a multimodal foundation model specialized in instruction-guided image editing.” “It enables precise and controllable edits by leveraging strong spatial understanding, including scene parsing, relational grounding, and instruction decomposition, allowing complex modifications to be applied accurately to specified regions.” [source](https://huggingface.co/jdopensource/JoyAI-Image-Edit-Diffusers)
- **When to use it, from the project's page** (picked by a model, not rewritten): “JoyAI-Image supports three spatial editing prompt patterns: Object Move, Object Rotation, and Camera Control.” [source](https://huggingface.co/jdopensource/JoyAI-Image-Edit-Diffusers)

### Kandinsky ImageSR 2.0 (and Prune-2.7B)

**neural-model** · by Kandinsky Lab · 4.0B (community prune 2.7B) params · needs about 7 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2026-11 · active

- **What it does:** Diffusion image super-resolution and enhancement model with x1 (same-size clean-up), x2 and x4 modes; official GGUF Q8_0, INT8 and W4A8 builds and a ComfyUI node.
- **Good at:** Detail-adding restoration with permissive licence and small quantised builds.
- **Weak at:** Diffusion-based so it can invent detail; heavier than ESRGAN-class upscalers.
- **What people say:** About 554 likes within weeks and a community pruned 2.7B variant, so it is in many upscaling workflows already.
- **Links:** [Hugging Face](https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0) · [Repo](https://github.com/kandinskylab/kandinsky-image-sr)
- **Family** (as declared on Hugging Face): others here built on it: [Kandinsky-ImageSR-2.0-Prune-2.7B](../vision/image-upscaling-super-resolution.md#kandinsky-imagesr-20-prune-27b)
- **Discussion:** [1](https://huggingface.co/lvladikov/Kandinsky-ImageSR-2.0-Prune-2.7B)
- **Popularity:** 270 GitHub stars · 652 Hugging Face likes · 7,870 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/kandinskylab/kandinsky-image-sr/issues/1)

### Krita AI Diffusion

**tool-app** · by Acly · needs about 6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: GPL-3.0 · released 2023 · active

- **What it does:** Krita plugin for inpaint, outpaint, live painting and upscaling with a ComfyUI server (local or remote); the most-used GUI for selection-based generative fill.
- **Good at:** Real painting workflow, local models.
- **Weak at:** New models arrive only after the author adds them; many install-related issues.
- **What people say:** The Qwen-Image feature request has 28 comments, top issues are missing-node errors and Windows DLL problems.
- **Links:** [Repo](https://github.com/Acly/krita-ai-diffusion)
- **Discussion:** [1](https://github.com/Acly/krita-ai-diffusion/issues/1939)
- **Popularity:** 10,986 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46579560) · [2](https://news.ycombinator.com/item?id=44886958)

### LaMa (Large Mask Inpainting) / IOPaint

**neural-model** · by Samsung AI; Sanster · ~50M params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2021 · maintained

- **What it does:** Fourier-convolution inpainting network that erases people, watermarks and objects without a prompt; IOPaint wraps it (and SD inpaint, PowerPaint) in a web UI, but the IOPaint repo is archived.
- **Good at:** Fast object removal on CPU or GPU, batch CLI.
- **Weak at:** Fills with texture, not new content; high-resolution needs cropping.
- **What people say:** An old IOPaint thread: 'We can crop the image, use lama and paste back'; the project's open issues are mostly install and server problems.
- **Links:** [Repo](https://github.com/advimman/lama) · [Home](https://github.com/Sanster/IOPaint)
- **Discussion:** [1](https://github.com/Sanster/IOPaint/issues/18)
- **Popularity:** 10,430 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48634992) · [2](https://news.ycombinator.com/item?id=44147264) · [3](https://news.ycombinator.com/item?id=46805140)

### LongCat-Image-Edit

**neural-model** · by Meituan LongCat · ~6B (not on card) params · needs about 10 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-12 · maintained

- **What it does:** Bilingual instruction editor that keeps layout, texture, tone and identity in untouched areas across multi-turn edits; 18 GB with CPU offload per the card.
- **Good at:** Consistency over multi-turn edits.
- **Weak at:** Target text must be in quotation marks.
- **Research note (no link, unverified):** ~190 likes.
- **Links:** [Hugging Face](https://huggingface.co/meituan-longcat/LongCat-Image-Edit)
- **Popularity:** 187 Hugging Face likes · 20,213 recent downloads · licence on record: apache-2.0

### Mage-Flow-Edit

**neural-model** · by Microsoft · 4B params · needs about 6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2026-07 · active

- **What it does:** Edit and Edit-Turbo variants of the 4B Mage-Flow with a Qwen3-VL encoder.
- **Good at:** Small and MIT.
- **Weak at:** Little community validation.
- **What people say:** Early reports are mostly disappointing: testers say human figures come out with distorted faces and limb errors, and one ComfyUI implementer found the editing merely passable with no clear edge over other open-source models. They also say the Turbo variant does poorly because negative prompts don't work at CFG 1, and multi-reference ability is nearly absent. Another user noted the weights have disappeared from Hugging Face.
- **Links:** [Hugging Face](https://huggingface.co/Comfy-Org/Mage-Flow) · [Repo](https://github.com/microsoft/Mage)
- **Family** (as declared on Hugging Face): fine-tuned from [microsoft/Mage-Flow](https://huggingface.co/microsoft/Mage-Flow)
- **Discussion:** [1](https://github.com/microsoft/Mage/issues/12) · [2](https://github.com/microsoft/Mage/issues/16) · [3](https://github.com/microsoft/Mage/issues/17) · [4](https://github.com/microsoft/Mage/issues/26)
- **Popularity:** 1,805 GitHub stars · 132 Hugging Face likes · 84,025 recent downloads · licence on record: mit

### MOSS-Image edit LoRAs (chinoll, HQ)

**neural-model** · by community on MOSS-Image · LoRA on 5B params · needs about 6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: see repos (base Apache-2.0) · released 2026-10 · active

- **What it does:** Community LoRAs that turn MOSS-Image SFT/Base into an editor, supported by sd.cpp with a Qwen3.5 vision projector.
- **Good at:** Apache base, cheap to run.
- **Weak at:** Unofficial and unevenly documented.
- **Research note (no link, unverified):** chinoll's repo has ~160 likes within weeks of release.
- **Links:** [Hugging Face](https://huggingface.co/chinoll/Moss-Image-Edit)
- **Family** (as declared on Hugging Face): adapter on [MOSS-Image](../ecosystems-hubs-catalogs/civitai.md#moss-image)
- **Popularity:** 161 Hugging Face likes

### Open Vision Banana

**neural-model** · by FunAILab · 9B (FLUX.2 klein base fine-tune) params · needs about 10 GB of memory (estimate) · runs on nvidia · licence: FLUX Non-Commercial License · released 2026-11 · active

- **What it does:** Fine-tune of FLUX.2 klein base 9B that turns the image editor into a generalist visual perception model: semantic, instance and referring segmentation, depth and surface-normal estimation by generating the answer as an image.
- **Good at:** One generative model for many perception tasks, open recipe.
- **Weak at:** Non-commercial, much slower than purpose-built segmenters and depth models.
- **Research note (no link, unverified):** New in November 2026 with 58 likes; the paper and a demo Space are the only discussion so far.
- **Links:** [Hugging Face](https://huggingface.co/FunAILab/Open-Vision-Banana) · [Repo](https://github.com/OpenVisionBanana/OpenVisionBanana) · [Paper](https://arxiv.org/abs/2611.15844)
- **Family** (as declared on Hugging Face): fine-tuned from [black-forest-labs/FLUX.2-klein-base-9B](https://huggingface.co/black-forest-labs/FLUX.2-klein-base-9B)
- **Popularity:** 191 GitHub stars · 58 Hugging Face likes · licence on record: other

### OpenCV inpaint (Telea / Navier-Stokes) and PatchMatch / Resynthesizer

**classical-method** · by OpenCV; bootchk (GIMP) · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, browser, phone, mcu · licence: Apache-2.0 (OpenCV); GPL-3.0 (Resynthesizer) · released 2004 · maintained

- **What it does:** Non-neural fills: fast-marching/PDE inpainting in OpenCV and patch-based texture synthesis in GIMP's Resynthesizer; no GPU, no weights.
- **Good at:** Scratches, small holes and repeating textures; instant on a CPU.
- **Weak at:** Smears or repeats on large semantic gaps.
- **What people say:** Users praise Resynthesizer as an amazing tool, but report that heal selection sometimes fills only part of the selected area. A GIMP flatpak user hit a 'procedure not found' error on Linux, and a library user found its output differed from the GIMP plugin.
- **Links:** [Repo](https://github.com/bootchk/resynthesizer)
- **Discussion:** [1](https://github.com/bootchk/resynthesizer/issues/63) · [2](https://github.com/bootchk/resynthesizer/issues/55) · [3](https://github.com/bootchk/resynthesizer/issues/30)
- **Popularity:** 1,894 GitHub stars · licence on record: GPL-3.0

### Qwen-Image 2.1 (edit modes)

**neural-model** · by Alibaba Qwen · 7B params · needs about 8 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Qwen Research License (non-commercial / research) · released 2026-09 · active

- **What it does:** The 2.1 base itself accepts up to 10 reference images and mask or annotation edits in the same checkpoint. Non-commercial.
- **Good at:** Smaller than 2511 with similar editing tools.
- **Weak at:** Distorted reference results reported; non-commercial.
- **What people say:** Threads report 'Editing issue - getting distorted reference as a result'.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen-Image-2.1)
- **Family** (as declared on Hugging Face): others here built on it: [BFS Best Face/Head Swap LoRAs](../generation-image-3d-animation/image-editing-and-inpainting.md#bfs-best-facehead-swap-loras), [Qwen-Image 2.1 Turbo](../generation-image-3d-animation/text-to-image-general.md#qwen-image-21-turbo), [Texture-fix VAE for Qwen-Image 2.1](../generation-image-3d-animation/fast-preview-decoders.md#texture-fix-vae-for-qwen-image-21)
- **Discussion:** [1](https://huggingface.co/Qwen/Qwen-Image-2.1/discussions)
- **Popularity:** 3,714 Hugging Face likes · 286,228 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50730270) · [2](https://news.ycombinator.com/item?id=50378847)

### Qwen-Image-Edit multiple-angles / relight / texture-apply LoRAs

**neural-model** · by fal; dx8152; tarn59 · LoRAs params · needs about 12 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 / see repos · released 2025-11 · maintained

- **What it does:** Add-on LoRAs for Qwen Edit: new camera angles, relighting, upscale/unblur and 'Apply wood siding texture to building walls' style material edits.
- **Good at:** Specific one-trick edits.
- **Weak at:** Fixed prompt formats, tied to one base version.
- **Research note (no link, unverified):** The multiple-angles LoRA has ~1.6k likes.
- **Links:** [Hugging Face](https://huggingface.co/fal/Qwen-Image-Edit-2511-Multiple-Angles-LoRA)
- **Family** (as declared on Hugging Face): adapter on [Qwen-Image-Edit 2509 / 2511](../generation-image-3d-animation/subject-driven-and-multi-reference-image-generation-uno-uso-dreamo.md#qwen-image-edit-2509--2511)
- **Popularity:** 1,608 Hugging Face likes · 94,895 recent downloads · licence on record: apache-2.0

### Qwen-Image-Edit-2509 (Q8_0 GGUF)

**neural-model** · by Alibaba Qwen · 20B params · needs about 22 GB of memory (estimate) · runs on nvidia, apple, amd · licence: Apache-2.0 · released 2025-09 · active

- **What it does:** 20B editing model with multi-image input; Q8_0 GGUF 21.8 GB (Q4_K_M 13.1 GB).
- **Good at:** Text-preserving edits and multi-image composition.
- **Weak at:** Large; needs text encoder offload on 24 GB.
- **What people say:** One commenter uses this model to restore old film photographs and is very pleased with the results.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen-Image-Edit-2509) · [Repo](https://huggingface.co/QuantStack/Qwen-Image-Edit-2509-GGUF)
- **Family** (as declared on Hugging Face): others here built on it: [Qwen-Image-Edit relight LoRA](../generation-image-3d-animation/image-relighting-ic-light-and-relighting-models.md#qwen-image-edit-relight-lora), [Marigold V2 (depth / normals / albedo)](../generation-image-3d-animation/pbr-texture-and-material-generation.md#marigold-v2-depth--normals--albedo), [WindowSeat reflection removal](../generation-image-3d-animation/image-editing-and-inpainting.md#windowseat-reflection-removal), [Apply Texture LoRA (Qwen-Image-Edit 2509)](../generation-image-3d-animation/scene-texturing-projection.md#apply-texture-lora-qwen-image-edit-2509)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50235546)
- **Popularity:** 1,267 Hugging Face likes · 489,056 recent downloads · licence on record: apache-2.0

### Qwen-Image-Edit-2511

**neural-model** · by Alibaba Qwen · 20B params · needs about 14 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-12 · active

- **What it does:** 20B instruction editor with built-in popular LoRAs (lighting, new viewpoint), better identity consistency in group photos and geometric reasoning; Q4_K_M GGUF is 12.8 GB with the Qwen2.5-VL encoder offloaded.
- **Good at:** Locking pose and details, group-photo consistency, text edits, the Apache licence for commercial work.
- **Weak at:** Heavy for 16 GB cards, some users saw worse text than 2509, multi-reference artefacts at true CFG, OpenPose control from 2509 no longer works.
- **What people say:** A Chinese-language Hub thread calls it the best open-source image model 'without exception', yet others report 'The quality of text generation has dropped significantly compared to 2509v' and multi-image artefacts; a 16 GB local reviewer finds it keeps characters fairly consistent but is large, can misread instructions and sometimes mismatches edited and unedited areas.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen-Image-Edit-2511)
- **Family** (as declared on Hugging Face): others here built on it: [Qwen-Image-Edit multiple-angles / relight / texture-apply LoRAs](../generation-image-3d-animation/image-editing-and-inpainting.md#qwen-image-edit-multiple-angles--relight--texture-apply-loras), [Marigold V2 roughness adapter (test)](../generation-image-3d-animation/pbr-texture-and-material-generation.md#marigold-v2-roughness-adapter-test), [Qwen-Image-Edit-2511 Lightning (4-step)](../generation-image-3d-animation/image-editing-and-inpainting.md#qwen-image-edit-2511-lightning-4-step), [Character turnaround-sheet LoRAs (Qwen-Image-Edit and FLUX Kontext)](../generation-image-3d-animation/multi-view-and-turnaround-image-generation-for-3d-pipelines.md#character-turnaround-sheet-loras-qwen-image-edit-and-flux-kontext), [Style-transfer LoRA for Qwen-Image-Edit-2511 (zooeyy)](../generation-image-3d-animation/neural-style-transfer.md#style-transfer-lora-for-qwen-image-edit-2511-zooeyy)
- **Discussion:** [1](https://huggingface.co/Qwen/Qwen-Image-Edit-2511/discussions) · [2](https://diffusiondoodles.substack.com/p/open-source-diffusion-model-summary)
- **Popularity:** 1,574 Hugging Face likes · 247,029 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49023998) · [2](https://news.ycombinator.com/item?id=46047753)

### Qwen-Image-Edit-2511 (Q8 equivalent)

**neural-model** · by Alibaba Qwen · 20B params · needs about 22 GB of memory (estimate) · runs on nvidia, apple, amd · licence: Apache-2.0 · released 2025-12 · active

- **What it does:** Later 20B Qwen edit release, same architecture as 2509; Q8 footprint inferred from identical parameter count (no GGUF repo checked).
- **Good at:** Improved consistency over 2509.
- **Weak at:** GGUF availability not verified here.
- **What people say:** One commenter describes it as a decent image model with a different niche from Z-Image. Another uses it as a refinement pass after other image models.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen-Image-Edit-2511)
- **Family** (as declared on Hugging Face): others here built on it: [Qwen-Image-Edit multiple-angles / relight / texture-apply LoRAs](../generation-image-3d-animation/image-editing-and-inpainting.md#qwen-image-edit-multiple-angles--relight--texture-apply-loras), [Marigold V2 roughness adapter (test)](../generation-image-3d-animation/pbr-texture-and-material-generation.md#marigold-v2-roughness-adapter-test), [Qwen-Image-Edit-2511 Lightning (4-step)](../generation-image-3d-animation/image-editing-and-inpainting.md#qwen-image-edit-2511-lightning-4-step), [Character turnaround-sheet LoRAs (Qwen-Image-Edit and FLUX Kontext)](../generation-image-3d-animation/multi-view-and-turnaround-image-generation-for-3d-pipelines.md#character-turnaround-sheet-loras-qwen-image-edit-and-flux-kontext), [Style-transfer LoRA for Qwen-Image-Edit-2511 (zooeyy)](../generation-image-3d-animation/neural-style-transfer.md#style-transfer-lora-for-qwen-image-edit-2511-zooeyy)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49023998) · [2](https://news.ycombinator.com/item?id=46728858)
- **Popularity:** 1,574 Hugging Face likes · 247,029 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46047753)

### Qwen-Image-Edit-2511 Lightning (4-step)

**neural-model** · by lightx2v · LoRA / FP8 fuse params · needs about 12 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** Step-distilled LoRA and an FP8 fused model that cuts 40-step editing to 4 steps (roughly 10x faster per the card) and halves FP8 memory.
- **Good at:** Makes 20B editing usable on a 16 GB card.
- **Weak at:** Depends on the Lightning/LightX2V stack; true-CFG multi-reference edits behave differently.
- **What people say:** About 930k downloads, the most-used 2511 add-on on the Hub; a thread notes 'artifacts at true CFG, fine on Lightning' for multi-reference edits.
- **Links:** [Hugging Face](https://huggingface.co/lightx2v/Qwen-Image-Edit-2511-Lightning)
- **Family** (as declared on Hugging Face): adapter on [Qwen-Image-Edit 2509 / 2511](../generation-image-3d-animation/subject-driven-and-multi-reference-image-generation-uno-uso-dreamo.md#qwen-image-edit-2509--2511)
- **Discussion:** [1](https://huggingface.co/Qwen/Qwen-Image-Edit-2511/discussions)
- **Popularity:** 545 Hugging Face likes · 938,141 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Qwen-Image-Edit-2511-Lightning is a collection of optimized models tailored for image editing tasks, leveraging step distillation and quantization techniques to deliver high-efficiency inference performance.” [source](https://huggingface.co/lightx2v/Qwen-Image-Edit-2511-Lightning)

### SDXL / SD1.5 inpainting checkpoints (+ControlNet inpaint)

**neural-model** · by diffusers; RunwayML; lllyasviel · 0.9B-3.5B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: CreativeML OpenRAIL(-M/++) · released 2023 · maintained

- **What it does:** Dedicated 9-channel inpaint UNets and ControlNet-inpaint for the SD1.5/SDXL ecosystem; the basis of Fooocus, Krita and countless fine-tuned inpaint models.
- **Good at:** Tiny memory, works with any SD LoRA, mature masks.
- **Weak at:** Weak prompt adherence, resolution limits.
- **Research note (no link, unverified):** SD1.5 inpaint remains a six-figure monthly download.
- **Links:** [Hugging Face](https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-inpainting)
- **Popularity:** 125 Hugging Face likes · 257,434 recent downloads · licence on record: creativeml-openrail-m

### WindowSeat reflection removal

**neural-model** · by Huawei Bayer Lab · LoRA on Qwen-Image-Edit-2509 params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2026-09 · active

- **What it does:** Single-step latent-diffusion LoRA that removes window reflections from one photo.
- **Good at:** A narrow edit done in one step.
- **Weak at:** No limitations listed on the card.
- **Research note (no link, unverified):** ~47 likes.
- **Links:** [Hugging Face](https://huggingface.co/huawei-bayerlab/windowseat-reflection-removal-v1-0)
- **Family** (as declared on Hugging Face): adapter on [Qwen-Image-Edit-2509 (Q8_0 GGUF)](../generation-image-3d-animation/image-editing-and-inpainting.md#qwen-image-edit-2509-q8_0-gguf)
- **Popularity:** 47 Hugging Face likes · licence on record: apache-2.0

### FLUX.1 Fill dev

**neural-model** · by Black Forest Labs · 12B params · needs about 10 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: FLUX.1 \[dev\] Non-Commercial License · released 2024-11 · superseded

- **What it does:** Mask-based inpainting and outpainting for FLUX.1; slight colour shifts and seam lines on complex textures.
- **Good at:** Clean mask inpaint in the FLUX family.
- **Weak at:** Non-commercial, colour shift in unfilled areas.
- **Research note (no link, unverified):** Largely replaced by klein-based edit workflows.
- **Links:** [Hugging Face](https://huggingface.co/black-forest-labs/FLUX.1-Fill-dev)
- **Family** (as declared on Hugging Face): others here built on it: [CatVTON-FLUX](../generation-image-3d-animation/virtual-try-on-catvton-idm-vton-class.md#catvton-flux)
- **Popularity:** 1,410 Hugging Face likes · 52,482 recent downloads · licence on record: other

### FLUX.1 Kontext dev

**neural-model** · by Black Forest Labs · 12B params · needs about 10 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: FLUX.1 \[dev\] Non-Commercial License · released 2025-06 · superseded

- **What it does:** The first widely used open instruction editor, strong on character consistency and partial edits.
- **Good at:** Character consistency, still a fallback if you cannot run Qwen Edit.
- **Weak at:** Older, non-commercial, 12B.
- **What people say:** A 16 GB reviewer still values it 'for character consistency and partial edits' while newer models beat it on prompt following.
- **Links:** [Hugging Face](https://huggingface.co/black-forest-labs/FLUX.1-Kontext-dev)
- **Family** (as declared on Hugging Face): others here built on it: [FLUX.1 Kontext relighting LoRAs](../generation-image-3d-animation/image-relighting-ic-light-and-relighting-models.md#flux1-kontext-relighting-loras)
- **Discussion:** [1](https://diffusiondoodles.substack.com/p/open-source-diffusion-model-summary)
- **Popularity:** 2,962 Hugging Face likes · 139,677 recent downloads · licence on record: other

### Step1X-Edit

**neural-model** · by StepFun · unknown (not on card) params · needs about 14 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-04 · stale

- **What it does:** Uses an MLLM to read the instruction and a DiT to decode edit tokens; FP8 community builds exist.
- **Good at:** Early strong open editor.
- **Weak at:** Large; overtaken by Qwen 2509/2511.
- **Research note (no link, unverified):** Quiet in 2026.
- **Links:** [Hugging Face](https://huggingface.co/stepfun-ai/Step1X-Edit)
- **Popularity:** 336 Hugging Face likes · 311 recent downloads · licence on record: apache-2.0

## Where to watch

- Hugging Face image-to-image and image-text-to-image trending
- r/StableDiffusion edit threads
- Comfy-Org repacks
- lightx2v
- Acly (Krita)
- stable-diffusion.cpp edit-model list
