# Text-to-image (general)

*Family: [Generation: image, 3D & animation](README.md) · 55 entries · maturity: moving-fast · researched 2026-12-10*

Turns a text prompt (and sometimes a layout or reference) into a picture; the open field is now mostly 4-12B diffusion transformers with an LLM text encoder.

**Uses:** Concept art, posters and marketing images made on a home GPU; Game and app asset drafts; Base model for LoRA and style fine-tunes; Text-in-image work such as signs, packaging and UI mock-ups; Local, private image generation without an API

## State of play

The local field in December 2026 is DiT-based and led by a handful of labs: Tongyi's Z-Image Turbo (6B, Apache), Black Forest Labs' FLUX.2 klein 4B/9B and the newer FLUX 3 Image Klein (5.6B), Alibaba's Qwen-Image 2.1 (7B, research licence), OpenMOSS's MOSS-Image (5B, Apache) and Krea 2 (12B, community licence). Memory is now driven as much by the LLM text encoder (Qwen3, Qwen3.5-9B, Qwen3-VL, even GPT-OSS-20B for Lens) as by the DiT, so 'fits in 16 GB' depends on offloading and GGUF/FP8 builds; stable-diffusion.cpp and ComfyUI announce day-0 support for most releases. Licence is the sharpest practical split: Qwen-Image 2.1 drew the most-reacted complaint threads on its Hub page, klein 9B and Ideogram 4 are non-commercial, Anima restricts the model but not its images. Several 2026 releases are unified or pixel-space (HiDream-O1, Iris-3B, SenseNova-U1.6) and layout-controlled (JSON or bounding-box prompts in MOSS, Ideogram 4, Fibo). MiniMax-H3-Image (33B, 16-megapixel output, GGUF builds from about 7 to 14 GB for the DiT plus a 32B text encoder) is borderline and is now listed; FLUX.2 dev, Nemotron-Labs-Image-30B-A3B (NVIDIA licence, autoregressive 32.6B) and WeGen2 (61B total) stay out of scope for 16 GB, and the old SDXL/Illustrious/NoobAI line is still the anime and LoRA workhorse. By Hub likes in November 2026 the MiniMax-H3 family, Qwen-Image 2.1 and its quantised repacks, Z-Image Turbo and Krea 2 dominate, with many near-duplicate uncensored or quantised repacks that are best ignored in favour of the originals.

## What's still missing

No open ≤16 GB model reliably matches closed leaders on world knowledge and long text; distilled models lack seed diversity; no ControlNet/edit variants yet for Krea 2 or MOSS beyond community LoRAs; independent, reproducible side-by-side comparisons are mostly missing.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Anima](#anima) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, amd, apple | CircleStone Non-Commercial License (model); generated images may be sold | active |
| [Bria FIBO 2.0](#bria-fibo-20) | neural-model | 9 GB | ≤16 GB | cpu, nvidia, amd, apple | CC BY-NC 4.0 (commercial needs a Bria agreement) | active |
| [Chroma1-HD](#chroma1-hd) | neural-model | 8 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | maintained |
| [CogView4-6B](#cogview4-6b) | neural-model | 10 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [ComfyUI](#comfyui) | tool-app | 4 GB | ≤16 GB | cpu, nvidia, amd, apple | GPL-3.0 | active |
| [dflow 2B](#dflow-2b) | neural-model | 8 GB | ≤16 GB | nvidia, apple | MG-BY-NC-2.0 (non-commercial); ComfyUI nodes GPL-3.0 | active |
| [ERNIE-Image / Turbo](#ernie-image--turbo) | neural-model | 6 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [FLUX 3 Image Klein](#flux-3-image-klein) | neural-model | 8 GB | ≤16 GB | cpu, nvidia, amd, apple | FLUX Kommunity License v1.0 (non-commercial; commercial output allowed under US$5M revenue) | active |
| [FLUX.1 Krea \[dev\]](#flux1-krea-dev) | neural-model | 10 GB | ≤16 GB | nvidia, amd, apple | FLUX.1-dev Non-Commercial License (gated) | maintained |
| [FLUX.1-dev (bf16 transformer)](#flux1-dev-bf16-transformer) | neural-model | 24 GB | 32 GB class | nvidia, apple | FLUX.1 \[dev\] non-commercial | active |
| [FLUX.1-Krea-dev (bf16)](#flux1-krea-dev-bf16) | neural-model | 24 GB | 32 GB class | nvidia, apple | FLUX.1 \[dev\] non-commercial | active |
| [FLUX.2 \[dev\] (Q4_K_M GGUF)](#flux2-dev-q4_k_m-gguf) | neural-model | 22 GB | 32 GB class | nvidia, apple | FLUX \[dev\] non-commercial | active |
| [FLUX.2 klein 4B](#flux2-klein-4b) | neural-model | 6 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [FLUX.2 klein 9B](#flux2-klein-9b) | neural-model | 12 GB | ≤16 GB | cpu, nvidia, amd, apple | FLUX Non-Commercial License | active |
| [GLM-Image](#glm-image) | neural-model | 16.6 GB | 32 GB class | nvidia | MIT | active |
| [HiDream-I1 (Full / Dev / Fast)](#hidream-i1-full--dev--fast) | neural-model | 12 GB | ≤16 GB | nvidia, amd | MIT | maintained |
| [HiDream-I1-Full (Q8_0 GGUF)](#hidream-i1-full-q8_0-gguf) | neural-model | 20 GB | 32 GB class | nvidia, apple | MIT | active |
| [HiDream-O1-Image](#hidream-o1-image) | neural-model | 10 GB | ≤16 GB | nvidia | MIT | active |
| [Ideogram 4 (open fp8)](#ideogram-4-open-fp8) | neural-model | 14 GB | ≤16 GB | nvidia | Ideogram 4 Non-Commercial (gated) | active |
| [InvokeAI / SD.Next / Fooocus](#invokeai--sdnext--fooocus) | tool-app | 4 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 (InvokeAI, SD.Next); GPL-3.0 (Fooocus) | maintained |
| [Iris-3B](#iris-3b) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [Jeveration](#jeveration) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [Kandinsky 5.0 Image Lite](#kandinsky-50-image-lite) | neural-model | 10 GB | ≤16 GB | nvidia | MIT | maintained |
| [Krea 2 (Turbo / Raw)](#krea-2-turbo--raw) | neural-model | 10 GB | ≤16 GB | cpu, nvidia, amd, apple | Krea 2 Community License (gated) | active |
| [Kromoss (MOSS-Image full fine-tune)](#kromoss-moss-image-full-fine-tune) | neural-model | 7 GB | ≤16 GB | nvidia, amd, apple | Apache-2.0 | active |
| [LLaDA-Image](#llada-image) | neural-model | 8 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [LongCat-Image](#longcat-image) | neural-model | 10 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 (Edit card) | maintained |
| [Lumina-Image 2.0](#lumina-image-20) | neural-model | 6 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | maintained |
| [Mage-Flow](#mage-flow) | neural-model | 6 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | active |
| [mflux / Draw Things / Local Dream](#mflux--draw-things--local-dream) | tool-app | 6 GB | ≤16 GB | apple, phone, npu | MIT (mflux); Local Dream: see repo (no SPDX identified) | active |
| [Ming-Image-0.2-Design](#ming-image-02-design) | neural-model | 8 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | active |
| [MiniMax-H3-Image](#minimax-h3-image) | neural-model | 12 GB | ≤16 GB | nvidia | MiniMax-H3-Image Community License (not an OSI licence; read before commercial use) | active |
| [MOSS-Image (Base / SFT)](#moss-image-base--sft) | neural-model | 4 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Nemotron-Labs-Image-30B-A3B](#nemotron-labs-image-30b-a3b) | neural-model | 22.9 GB | 32 GB class | nvidia | NVIDIA open model licence (license_name nvidia-license on the model card) | active |
| [Nucleus-Image](#nucleus-image) | neural-model | 14 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [OmniGen2](#omnigen2) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [Ovis-Image-7B](#ovis-image-7b) | neural-model | 8 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | maintained |
| [Qwen-Image (Q8_0 GGUF)](#qwen-image-q8_0-gguf) | neural-model | 22 GB | 32 GB class | nvidia, apple, amd | Apache-2.0 | active |
| [Qwen-Image 2.1](#qwen-image-21) | neural-model | 8 GB | ≤16 GB | cpu, nvidia, amd, apple | Qwen Research License (non-commercial / research) | active |
| [Qwen-Image 2.1 Turbo](#qwen-image-21-turbo) | neural-model | 7 GB | ≤16 GB | cpu, nvidia, amd, apple | Qwen Research License (non-commercial / research) | active |
| [SeFi-Image (1B / 2B / 5B)](#sefi-image-1b--2b--5b) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, amd, apple | CC BY-NC 4.0 (gated) | active |
| [SenseNova-U1.6 8B MoT](#sensenova-u16-8b-mot) | neural-model | 8 GB | ≤16 GB | nvidia, apple | Apache-2.0 | active |
| [Stable Diffusion XL 1.0 + Illustrious / NoobAI-XL](#stable-diffusion-xl-10--illustrious--noobai-xl) | neural-model | 6 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | CreativeML OpenRAIL++-M (SDXL); Fair AI Public License 1.0-SD (Illustrious, NoobAI) | maintained |
| [stable-diffusion.cpp](#stable-diffusioncpp) | library | 2 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | MIT | active |
| [SVDQuant / Nunchaku (4-bit FLUX and Qwen-Image builds)](#svdquant--nunchaku-4-bit-flux-and-qwen-image-builds) | library | 7 GB | ≤16 GB | nvidia | Weights follow the base model licence (FLUX.1-dev non-commercial); check repo for code licence | active |
| [Z-Image (base)](#z-image-base) | neural-model | 8 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Z-Image Turbo](#z-image-turbo) | neural-model | 8 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [FLUX.1 schnell / dev](#flux1-schnell--dev) | neural-model | 8 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 (schnell); FLUX.1 \[dev\] Non-Commercial License (dev) | superseded |
| [Janus-Pro-7B](#janus-pro-7b) | neural-model | 14 GB | ≤16 GB | nvidia | MIT | stale |
| [Kolors](#kolors) | neural-model | 8 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | stale |
| [Playground v2.5](#playground-v25) | neural-model | 6 GB | ≤16 GB | nvidia, amd, apple | Playground v2.5 Community License (non-OSI, see card) | superseded |
| [Qwen-Image (original / 2512)](#qwen-image-original--2512) | neural-model | 14 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 (Qwen-Image repo) | superseded |
| [Stable Cascade](#stable-cascade) | neural-model | 8 GB | ≤16 GB | nvidia | Stability AI non-commercial research licence (Hub tag: other) | superseded |
| [Stable Diffusion 1.5](#stable-diffusion-15) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser | CreativeML OpenRAIL-M | superseded |
| [Stable Diffusion 3.5 Medium](#stable-diffusion-35-medium) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, amd, apple | Stability Community License (free under US$1M revenue) | stale |

## Entries

### Anima

**neural-model** · by CircleStone Labs · 2B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: CircleStone Non-Commercial License (model); generated images may be sold · released 2026 · active

- **What it does:** 2B anime and illustration model derived from NVIDIA Cosmos-Predict2-2B with a small Qwen3-0.6B encoder; cheap to run and train.
- **Good at:** Anime and illustration, LoRA training on small cards, very low footprint.
- **Weak at:** Weak at realism by design, short vague prompts misbehave, only short text, model licence is non-commercial.
- **What people say:** Krea 2 finetune threads treat Anima as the reference small anime model; one commenter notes the lab 'was already running low on funds'. LoRA trainers still use it as the baseline.
- **Links:** [Hugging Face](https://huggingface.co/circlestone-labs/Anima)
- **Family** (as declared on Hugging Face): fine-tuned from [nvidia/Cosmos-Predict2-2B-Text2Image](https://huggingface.co/nvidia/Cosmos-Predict2-2B-Text2Image); others here built on it: [Anima-RGBA (RGBA VAE plus LoRA)](../generation-image-3d-animation/layer-decomposition-and-transparent-rgba-generation-layerdiffuse-qwen-.md#anima-rgba-rgba-vae-plus-lora)
- **Discussion:** [1](https://huggingface.co/circlestone-labs/Anima/discussions/209) · [2](https://lilting.ch/en/articles/moss-image-kana-lora-evo-x2-rocm)
- **Popularity:** 2,690 Hugging Face likes · 2,026,743 recent downloads · licence on record: other

### Bria FIBO 2.0

**neural-model** · by Bria AI · 8B params · needs about 9 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: CC BY-NC 4.0 (commercial needs a Bria agreement) · released 2026-10 · active

- **What it does:** Licensed-data-only model driven by structured JSON captions so lighting, camera and attributes can be edited independently; one model for generation and editing.
- **Good at:** Controllable attributes, clean data provenance, editing.
- **Weak at:** Non-commercial, 50 steps for base, prompt tool needs a Gemini key.
- **Research note (no link, unverified):** StableGen lists it as experimental.
- **Links:** [Hugging Face](https://huggingface.co/briaai/Fibo-2.0-dev)
- **Family** (as declared on Hugging Face): others here built on it: [RMBG-3.0](../vision/background-removal-and-matting.md#rmbg-30)
- **Popularity:** 233 Hugging Face likes · 1,203 recent downloads · licence on record: other

### Chroma1-HD

**neural-model** · by lodestones · 8.9B params · needs about 8 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025 · maintained

- **What it does:** De-distilled, 250M-FFN-trimmed FLUX.1-schnell derivative trained as an unaligned, neutral base for fine-tuning (no safety filter); successor 'Radiance' pixel-space variant is in sd.cpp.
- **Good at:** Open fine-tuning base, wide content range, Apache licence.
- **Weak at:** Slow without low-step LoRAs, no inpaint/ControlNet from the author, an unfinished tech report.
- **What people say:** Hub threads ask for ControlNets, inpainting, regional prompting and 'Chroma2', and one asks 'Is this project really apache or not?'.
- **Links:** [Hugging Face](https://huggingface.co/lodestones/Chroma1-HD)
- **Discussion:** [1](https://huggingface.co/lodestones/Chroma1-HD/discussions)
- **Popularity:** 481 Hugging Face likes · 106,015 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Chroma1-HD is an 8.9B parameter text-to-image foundational model based on FLUX.1-schnell.” [source](https://huggingface.co/lodestones/Chroma1-HD)

### CogView4-6B

**neural-model** · by Zhipu AI / Tsinghua (THUDM) · 6.4B (GLM-4-9B text encoder) params · needs about 10 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-03 · maintained

- **What it does:** Bilingual (Chinese and English) text-to-image DiT using a GLM-4 text encoder; good at Chinese text rendering and arbitrary resolutions.
- **Good at:** Chinese prompts and in-image Chinese text, Apache licence, diffusers support.
- **Weak at:** Heavier encoder than DiT, less community tooling than Flux or Qwen-Image.
- **Research note (no link, unverified):** About 1.8M Hub downloads show steady use, mostly through diffusers pipelines rather than ComfyUI.
- **Links:** [Hugging Face](https://huggingface.co/zai-org/CogView4-6B) · [Paper](https://arxiv.org/abs/2403.05121)
- **Family** (as declared on Hugging Face): fine-tuned from [zai-org/glm-4-9b](https://huggingface.co/zai-org/glm-4-9b)
- **Popularity:** 257 Hugging Face likes · 3,209 recent downloads · licence on record: apache-2.0

### ComfyUI

**tool-app** · by Comfy Org · needs about 4 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: GPL-3.0 · released 2023-01 · active

- **What it does:** Node-graph front-end and backend that gets day-0 support for nearly every model above and is the target for Comfy-Org repacks, TAESD previews and Krita/Blender add-ons. Free to run locally.
- **Good at:** Every new model, quantised loaders, workflows, offload.
- **Weak at:** Steep learning curve, breaking updates.
- **What people say:** Users run ComfyUI locally for image and video work, and one says most new workflows they see include a prompt-improvement stage. A common complaint is that the default Load Video node decodes every frame into VRAM, which exhausts memory on longer clips. Another user recommends the SeedVR2 upscaler inside ComfyUI.
- **Links:** [Repo](https://github.com/Comfy-Org/ComfyUI)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50729384) · [2](https://news.ycombinator.com/item?id=50712262) · [3](https://news.ycombinator.com/item?id=50707596)
- **Popularity:** 149,701 GitHub stars · licence on record: GPL-3.0

### dflow 2B

**neural-model** · by data-archetype · 2B params · needs about 8 GB of memory (estimate) · runs on nvidia, apple · licence: MG-BY-NC-2.0 (non-commercial); ComfyUI nodes GPL-3.0 · released 2026-11 · active

- **What it does:** A 2B text-to-image denoiser trained from scratch on one GPU, reading plain captions or JSON layout captions with exact quoted text; Gemma text encoder.
- **Good at:** Photography and classical-art looks, letter-accurate quoted text, 8 GB cards.
- **Weak at:** Preview-stage: hands, anatomy, small text and >1 MP are unreliable; non-commercial.
- **Research note (no link, unverified):** New release; only likes and quantisations seen.
- **Links:** [Hugging Face](https://huggingface.co/data-archetype/dflow_2b)
- **Family** (as declared on Hugging Face): fine-tuned from [google/t5gemma-2-270m-270m](https://huggingface.co/google/t5gemma-2-270m-270m)
- **Popularity:** 38 Hugging Face likes · 535 recent downloads · licence on record: other

### ERNIE-Image / Turbo

**neural-model** · by Baidu · 8B (Ministral-3B encoder) params · needs about 6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** 8B DiT with an 8-step Turbo variant; strong on dense and long-form text, posters and comics. stable-diffusion.cpp says it runs on 4 GB VRAM; Q4_K_M GGUF is 5.0 GB.
- **Good at:** Long text rendering, structured layouts, bilingual Chinese-English.
- **Weak at:** Weaker on counting, position and attribute binding than single-object prompts; low diversity.
- **Research note (no link, unverified):** Mostly seen as repacks and GGUFs on the Hub.
- **Links:** [Hugging Face](https://huggingface.co/baidu/ERNIE-Image-Turbo)
- **Popularity:** 340 Hugging Face likes · 2,596 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “In particular, ERNIE-Image-Turbo remains strong on complex instruction following, text rendering, and structured image generation, making it well suited for posters, comics, multi-panel layouts, and other content creation tasks that require both visual quality and efficiency.” [source](https://huggingface.co/baidu/ERNIE-Image-Turbo)

### FLUX 3 Image Klein

**neural-model** · by Black Forest Labs · 5.6B (+Qwen3-VL-4B encoder) params · needs about 8 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: FLUX Kommunity License v1.0 (non-commercial; commercial output allowed under US$5M revenue) · released 2026-10 · active

- **What it does:** Successor klein that handles text-to-image, instruction editing and up to 10 reference images, and accepts bounding boxes on a 0-1000 grid to place elements. Q4_K_M GGUF is 3.7 GB.
- **Good at:** Layout-box placement, multi-reference compositing, small GGUF footprint.
- **Weak at:** Edits can spill outside the requested area, short prompts need the (separate, large) prompt upsampler, boxes are guidance not hard masks.
- **What people say:** Early testers are largely disappointed with text-to-image: they report half-melted faces, wrong finger proportions and anatomy that looks like early SD 1.5, even with the stock ComfyUI template, and some say it is worse than Flux 2 Klein 9B. Others note Klein is mainly an editing model and say the bounding-box placement control looks appealing, and one commenter says the model needs the official prompt upsampler to work well.
- **Links:** [Hugging Face](https://huggingface.co/black-forest-labs/flux-3-image-klein)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50125288) · [2](https://news.ycombinator.com/item?id=50124336) · [3](https://news.ycombinator.com/item?id=50120144) · [4](https://news.ycombinator.com/item?id=50105565) · [5](https://news.ycombinator.com/item?id=50124372)
- **Popularity:** 1,177 Hugging Face likes · 119,244 recent downloads · licence on record: other

### FLUX.1 Krea \[dev\]

**neural-model** · by Black Forest Labs with Krea · 11.9B (+T5-XXL, CLIP) params · needs about 10 GB of memory (estimate) · runs on nvidia, amd, apple · licence: FLUX.1-dev Non-Commercial License (gated) · released 2025-07 · maintained

- **What it does:** Opinionated aesthetic fine-tune of FLUX.1 dev aimed at less plastic, more photographic images; same architecture and ecosystem as FLUX.1 dev.
- **Good at:** Less over-smoothed look than FLUX.1 dev, works with FLUX LoRAs, GGUF and Nunchaku builds.
- **Weak at:** Non-commercial licence, gated, 12B is large without quantisation.
- **What people say:** The makers describe it as an opinionated model that aims for realistic, diverse images without oversaturated textures. It was distilled so that existing FLUX.1 dev finetuning code and workflows can be reused. Reception in the comments is mixed: one user hit gated-repo access errors when setting it up, and another reported that it scored worse than stock FLUX.1 dev in their own comparison. Someone from the team suggested a 4-8 bit SVDQuant version would make it friendlier to consumer hardware.
- **Links:** [Hugging Face](https://huggingface.co/black-forest-labs/FLUX.1-Krea-dev)
- **Family** (as declared on Hugging Face): fine-tuned from [FLUX.1-dev (bf16 transformer)](../generation-image-3d-animation/text-to-image-general.md#flux1-dev-bf16-transformer)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44748454) · [2](https://news.ycombinator.com/item?id=44750403) · [3](https://news.ycombinator.com/item?id=44758552) · [4](https://news.ycombinator.com/item?id=48127133) · [5](https://news.ycombinator.com/item?id=44750448)
- **Popularity:** 971 Hugging Face likes · 21,668 recent downloads · licence on record: other

### FLUX.1-dev (bf16 transformer)

**neural-model** · by Black Forest Labs · 12B params · needs about 24 GB of memory (estimate) · runs on nvidia, apple · licence: FLUX.1 \[dev\] non-commercial · released 2024-08 · active

- **What it does:** 12B rectified-flow text-to-image transformer, full bf16 weights (23.8 GB GGUF F16 equivalent). Footprint is the diffusion transformer only; text encoder and VAE add several GB, so offload the encoder after prompt encoding on a 24 GB card.
- **Good at:** Prompt adherence, anatomy and the largest LoRA/ControlNet ecosystem of any open image model.
- **Weak at:** Non-commercial licence; Q8 (12.7 GB) is nearly as good if memory is tight.
- **What people say:** Commenters praise its prompt adherence, saying it still beats some newer local models on that point and gives striking results. One describes using it as the base generator in a multi-stage headshot pipeline with a custom LoRA, while another reports that in their own side-by-side comparison the stock model scored poorly.
- **Links:** [Hugging Face](https://huggingface.co/black-forest-labs/FLUX.1-dev) · [Repo](https://huggingface.co/city96/FLUX.1-dev-gguf)
- **Family** (as declared on Hugging Face): others here built on it: [Hyper-SD](../generation-image-3d-animation/step-distillation-loras-and-few-step-samplers-lightning-hyper-sd-dmd2-.md#hyper-sd), [InfiniteYou (FLUX)](../generation-image-3d-animation/identity-preserving-portraits.md#infiniteyou-flux), [FLUX.1 IP-Adapters (InstantX, XLabs)](../generation-image-3d-animation/conditioning-adapters-controlnet-ip-adapter-t2i-adapter-pose-and-depth.md#flux1-ip-adapters-instantx-xlabs), [FLUX.1 ControlNet Union Pro 2.0 (and InstantX Union)](../generation-image-3d-animation/conditioning-adapters-controlnet-ip-adapter-t2i-adapter-pose-and-depth.md#flux1-controlnet-union-pro-20-and-instantx-union), [FLUX.1 Turbo-Alpha](../generation-image-3d-animation/step-distillation-loras-and-few-step-samplers-lightning-hyper-sd-dmd2-.md#flux1-turbo-alpha), [FLUX.1 Krea \[dev\]](../generation-image-3d-animation/text-to-image-general.md#flux1-krea-dev) and 4 more
- **Discussion:** [1](https://news.ycombinator.com/item?id=46960973) · [2](https://news.ycombinator.com/item?id=46178934) · [3](https://news.ycombinator.com/item?id=45713847) · [4](https://news.ycombinator.com/item?id=47021167) · [5](https://news.ycombinator.com/item?id=48127133)
- **Popularity:** 16,099 Hugging Face likes · 360,872 recent downloads · licence on record: other

### FLUX.1-Krea-dev (bf16)

**neural-model** · by Black Forest Labs / Krea · 12B params · needs about 24 GB of memory (estimate) · runs on nvidia, apple · licence: FLUX.1 \[dev\] non-commercial · released 2025-07 · active

- **What it does:** Opinionated FLUX.1-dev variant tuned for a less glossy, more photographic look; same 12B size and bf16 footprint.
- **Good at:** Photographic realism with less over-polished look.
- **Weak at:** Same non-commercial licence; same memory as FLUX.1-dev.
- **What people say:** One commenter reports hitting a gated-repository access error when trying to download this model and needing to authenticate before it would load.
- **Links:** [Hugging Face](https://huggingface.co/black-forest-labs/FLUX.1-Krea-dev)
- **Family** (as declared on Hugging Face): fine-tuned from [FLUX.1-dev (bf16 transformer)](../generation-image-3d-animation/text-to-image-general.md#flux1-dev-bf16-transformer)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44758552)
- **Popularity:** 971 Hugging Face likes · 21,668 recent downloads · licence on record: other

### FLUX.2 \[dev\] (Q4_K_M GGUF)

**neural-model** · by Black Forest Labs · 32B params · needs about 22 GB of memory (estimate) · runs on nvidia, apple · licence: FLUX \[dev\] non-commercial · released 2025-11 · active

- **What it does:** 32B transformer with a large Mistral text encoder; Unsloth Q4_K_M transformer is 20.0 GB (Q5_K_M 23.9 GB, Q6_K 27.4 GB, bf16 64 GB). Encoder must be quantised or offloaded.
- **Good at:** Highest-fidelity open FLUX with built-in multi-reference editing.
- **Weak at:** Barely fits 32 GB with the encoder; non-commercial licence.
- **What people say:** One commenter who runs an image-model comparison site says it trails proprietary models on prompt adherence. Others say it needed a lot of GPU memory and ran slowly at launch, that its licence was a common complaint, and that it was overshadowed by Z-Image Turbo. Some report it runs on a 16 GB MacBook through Draw Things with little effort.
- **Links:** [Hugging Face](https://huggingface.co/black-forest-labs/FLUX.2-dev) · [Repo](https://huggingface.co/unsloth/FLUX.2-dev-GGUF)
- **Family** (as declared on Hugging Face): others here built on it: [FLUX.2 Tiny AutoEncoder](../generation-image-3d-animation/fast-preview-decoders.md#flux2-tiny-autoencoder), [FLUX.2-dev (Q4_K_M GGUF)](../runtimes-tooling-serving/local-diffusion-and-video-generation-runtimes-and-offload-stable-diffu.md#flux2-dev-q4_k_m-gguf)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49038190) · [2](https://news.ycombinator.com/item?id=49038315) · [3](https://news.ycombinator.com/item?id=48998203) · [4](https://news.ycombinator.com/item?id=48350304) · [5](https://news.ycombinator.com/item?id=46371297)
- **Popularity:** 2,635 Hugging Face likes · 295,200 recent downloads · licence on record: other

### FLUX.2 klein 4B

**neural-model** · by Black Forest Labs · 4B params · needs about 6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** Step-distilled rectified-flow transformer that does text-to-image, single and multi-reference editing in one model in 4 steps; official figure is about 13 GB, Q4_K_M DiT is 2.6 GB. Only Apache-licensed klein size.
- **Good at:** Speed, one model for generate plus edit, runs on a 3090/4070 or smaller with GGUF, small-footprint VAE and TAE options.
- **Weak at:** Thin world knowledge and anatomy on odd prompts, text can be distorted, short prompts give generic results.
- **What people say:** HN: it is 'basically a response to Z-Image Turbo' and small models 'have very little knowledge compared to their big brothers' (one could not get a pogo stick on its own). A Reddit poster found its edits fast but changed lighting and faces; Hub threads ask for Mac, CPU and <4 GB builds.
- **Links:** [Hugging Face](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B) · [Repo](https://github.com/black-forest-labs/flux2) · [Home](https://bfl.ai/blog/flux2-klein-towards-interactive-visual-intelligence)
- **Family** (as declared on Hugging Face): others here built on it: [Pixel Art Sprite LoRA for FLUX.2-klein-4B (Limbicnation)](../generation-image-3d-animation/pixel-art-and-sprites.md#pixel-art-sprite-lora-for-flux2-klein-4b-limbicnation), [FLUX.2 klein 4B 2x2 Sprite Sheet LoRA](../generation-image-3d-animation/sprite-animation.md#flux2-klein-4b-2x2-sprite-sheet-lora)
- **Discussion:** [1](https://hn.svelte.dev/item/46653721) · [2](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B/discussions) · [3](https://t.me/s/rStableDiffusion/62961)
- **Popularity:** 2,915 GitHub stars · 1,166 Hugging Face likes · 484,870 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “FLUX.2 \[klein\] 4B is a 4 billion parameter rectified flow transformer capable of generating images from text descriptions and supports multi-reference editing capabilities.” [source](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Built for applications that require real-time image generation without sacrificing quality, and runs on consumer hardware, with as little as 13GB VRAM.” [source](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “While the model can output text, text rendered may be inaccurate or subject to distortion.” [source](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B)
- **Discussions that name it:** [1](https://github.com/black-forest-labs/flux2/issues/11) · [2](https://github.com/black-forest-labs/flux2/issues/7) · [3](https://github.com/black-forest-labs/flux2/issues/18) · [4](https://news.ycombinator.com/item?id=46689032)

### FLUX.2 klein 9B

**neural-model** · by Black Forest Labs · 9B (+8B Qwen3 encoder) params · needs about 12 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: FLUX Non-Commercial License · released 2026-01 · active

- **What it does:** The larger klein: 4-step generation and multi-reference editing; card says about 29 GB in bf16, Q4_K_M GGUF is 5.7 GB plus the Qwen3-8B encoder.
- **Good at:** Better prompt following and style range than Z-Image Turbo per one reviewer; strong reference editing; hot-swappable with klein LoRAs.
- **Weak at:** Non-commercial licence, weaker anime composition, anatomy complaints in forum threads.
- **What people say:** One 16 GB reviewer puts it near Z-Image Turbo speed with a wider style range; a Hub commenter says 'Flux2K has no understanding of anatomy' while another says its edit beats Qwen's.
- **Links:** [Hugging Face](https://huggingface.co/black-forest-labs/FLUX.2-klein-9B)
- **Family** (as declared on Hugging Face): others here built on it: [UltraTex (FLUX.2 klein 9B LoRAs)](../generation-image-3d-animation/scene-texturing-projection.md#ultratex-flux2-klein-9b-loras)
- **Discussion:** [1](https://diffusiondoodles.substack.com/p/open-source-diffusion-model-summary) · [2](https://huggingface.co/Tongyi-MAI/Z-Image-Turbo/discussions/135)
- **Popularity:** 1,917 Hugging Face likes · 77,503 recent downloads · licence on record: other

### GLM-Image

**neural-model** · by Z.ai (zai-org) · 6.9B params · needs about 16.6 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2026-01 · active

- **What it does:** Text-to-image model that pairs an autoregressive stage with a diffusion decoder. It loads through the diffusers library and is published with a text-to-image pipeline.
- **Good at:** Text rendering inside images and prompts that need a lot of specific factual content, according to the maker's model card.
- **Weak at:** The maker says inference optimisations for this architecture are still limited, so runtime is high. The card suggests CPU offload on smaller GPUs, which runs slower.
- **What people say:** Users complain that output quality is weaker than some other image models and that generation is slow. Several ask for ComfyUI support; a reply says the model is served through sglang with an OpenAI-compatible API, and a commenter says that path does not work on macOS. One thread on Ascend NPUs reports a delay of about two minutes before every generation, and a warmup run was suggested.
- **Links:** [Hugging Face](https://huggingface.co/zai-org/GLM-Image) · [Home](https://z.ai/blog/glm-image)
- **Discussion:** [1](https://huggingface.co/zai-org/GLM-Image/discussions/1) · [2](https://huggingface.co/zai-org/GLM-Image/discussions/14) · [3](https://huggingface.co/zai-org/GLM-Image/discussions/8) · [4](https://huggingface.co/zai-org/GLM-Image/discussions/7)

### HiDream-I1 (Full / Dev / Fast)

**neural-model** · by HiDream.ai · 17B (+Llama-3.1-8B and CLIP/T5 encoders) params · needs about 12 GB of memory (estimate) · runs on nvidia, amd · licence: MIT · released 2025-04 · maintained

- **What it does:** Sparse-DiT text-to-image family from 2025 that used four text encoders; fits 16 GB only through GGUF or NF4 builds with encoder offloading.
- **Good at:** MIT licence, strong prompt adherence for its era, large LoRA and GGUF ecosystem.
- **Weak at:** Four-encoder stack is memory hungry, slow, largely overtaken by Z-Image, Qwen-Image 2.1 and klein.
- **What people say:** Commenters describe HiDream-I1 as strong on prompt adherence, with one tester finding it comparable to Flux and another saying it gives even better results than a competing model they name. Users run it on consumer hardware (one used the Dev variant for comparison images) and one reports getting better results from their own implementation in Draw Things. It is also discussed in the context of image-to-image workflows, where one user still wants better multi-image guidance than it offers.
- **Links:** [Hugging Face](https://huggingface.co/HiDream-ai/HiDream-I1-Full) · [Paper](https://arxiv.org/abs/2505.22705)
- **Family** (as declared on Hugging Face): others here built on it: [HiDream-E1.1 (Q8-class)](../generation-image-3d-animation/image-editing-and-inpainting.md#hidream-e11-q8-class)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43689015) · [2](https://news.ycombinator.com/item?id=43620781) · [3](https://news.ycombinator.com/item?id=43923070) · [4](https://news.ycombinator.com/item?id=43922383) · [5](https://news.ycombinator.com/item?id=43687779)
- **Popularity:** 1,005 Hugging Face likes · 860 recent downloads · licence on record: mit

### HiDream-I1-Full (Q8_0 GGUF)

**neural-model** · by HiDream.ai · 17B params · needs about 20 GB of memory (estimate) · runs on nvidia, apple · licence: MIT · released 2025-04 · active

- **What it does:** 17B sparse-MoE diffusion transformer; Q8_0 GGUF is 18.7 GB (bf16 34 GB). Uses several text encoders including a Llama, which add memory.
- **Good at:** MIT-licensed, strong prompt following and style range.
- **Weak at:** Many large text encoders; slower than FLUX.1-dev at equal size.
- **What people say:** Users ask whether the model is censored, and maintainers say the training data was filtered and that users must follow the license terms. Some ask for a version without the Llama 3.1 text encoder under a permissive license, and maintainers say there is no short-term plan to replace it. Speed complaints about the hosted demo get a reply that queue time and low-end hardware explain much of the delay.
- **Links:** [Hugging Face](https://huggingface.co/HiDream-ai/HiDream-I1-Full) · [Repo](https://huggingface.co/city96/HiDream-I1-Full-gguf)
- **Family** (as declared on Hugging Face): others here built on it: [HiDream-E1.1 (Q8-class)](../generation-image-3d-animation/image-editing-and-inpainting.md#hidream-e11-q8-class)
- **Discussion:** [1](https://huggingface.co/HiDream-ai/HiDream-I1-Full/discussions/2) · [2](https://huggingface.co/HiDream-ai/HiDream-I1-Full/discussions/7) · [3](https://huggingface.co/HiDream-ai/HiDream-I1-Full/discussions/8) · [4](https://huggingface.co/HiDream-ai/HiDream-I1-Full/discussions/21)
- **Popularity:** 1,005 Hugging Face likes · 860 recent downloads · licence on record: mit

### HiDream-O1-Image

**neural-model** · by HiDream.ai · 8B params · needs about 10 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2026-05 · active

- **What it does:** Pixel-level unified transformer with no external VAE or text encoder, usable for editing; nine community quantisations exist.
- **Good at:** Unified generate/edit, MIT, sd.cpp support.
- **Weak at:** Reference code needs CUDA and flash-attn tweaks; the optional prompt agent needs Gemma weights.
- **Research note (no link, unverified):** Moderate Hub download numbers.
- **Links:** [Hugging Face](https://huggingface.co/HiDream-ai/HiDream-O1-Image)
- **Family** (as declared on Hugging Face): others here built on it: [PixelMatte](../vision/background-removal-and-matting.md#pixelmatte)
- **Popularity:** 559 Hugging Face likes · 57,127 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “HiDream-O1-Image is a natively unified image generative foundation model built on a Pixel-level Unified Transformer (UiT) without external VAEs or disjoint text encoders, which natively encodes raw pixels, text, and task-specific conditions in a single shared token space — supporting text-to-image, image editing, and subject-driven personalization at up to 2,048 × 2,048.” [source](https://huggingface.co/HiDream-ai/HiDream-O1-Image)

### Ideogram 4 (open fp8)

**neural-model** · by Ideogram · ~9.3B (+Qwen3-VL-8B) params · needs about 14 GB of memory (estimate) · runs on nvidia · licence: Ideogram 4 Non-Commercial (gated) · released 2026-06 · active

- **What it does:** Ideogram's first open-weight model: JSON-caption flow-matching DiT with bounding-box layout and hex palettes; FP8 weights run directly in sd.cpp.
- **Good at:** Design layouts, palette control, text.
- **Weak at:** Non-commercial, plain prompts perform worse than JSON, extras need API keys.
- **What people say:** Commenters highlight Ideogram 4's layout control, since you can specify where each entity goes via bounding boxes in the JSON schema, and count it among June's strong open-weight releases that are narrowing the gap with proprietary models. One benchmark runner found its prompt adherence comparable to Krea 2 and Boogu Image 0.1, while others complain that it ships under a bespoke non-commercial license.
- **Links:** [Hugging Face](https://huggingface.co/ideogram-ai/ideogram-4-fp8)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50725451) · [2](https://news.ycombinator.com/item?id=50222117) · [3](https://news.ycombinator.com/item?id=50127184)
- **Popularity:** 882 Hugging Face likes · 71,001 recent downloads · licence on record: other

### InvokeAI / SD.Next / Fooocus

**tool-app** · by Invoke; Vlad Mandic; Illyasviel · needs about 4 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 (InvokeAI, SD.Next); GPL-3.0 (Fooocus) · released 2022 · maintained

- **What it does:** Friendlier front-ends: InvokeAI (canvas editing), SD.Next (all-in-one with video), Fooocus (SDXL only, now in bug-fix long-term-support mode).
- **Good at:** Approachable UIs and inpaint canvases.
- **Weak at:** Fooocus will not add new architectures; fewer day-0 models than ComfyUI.
- **What people say:** Early InvokeAI issues show users getting Stable Diffusion running on Apple MPS, and one M1 user reported textual inversion training working on a work-in-progress branch.
- **Links:** [Repo](https://github.com/invoke-ai/InvokeAI)
- **Discussion:** [1](https://github.com/invoke-ai/InvokeAI/issues/431) · [2](https://github.com/invoke-ai/InvokeAI/issues/517)
- **Popularity:** 29,217 GitHub stars · licence on record: Apache-2.0

### Iris-3B

**neural-model** · by speridlabs · 3B (+Qwen3-VL-4B) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** Pixel-space generator with no VAE; a 4-step Turbo exists and the same backbone is fine-tuned for depth and restoration. A LiteRT on-device build exists.
- **Good at:** No VAE artefacts, Apache, small.
- **Weak at:** Base needs 100 steps; text and counting unreliable; CUDA only in the reference code.
- **Research note (no link, unverified):** Hub listing shows over 300 likes; sd.cpp added support.
- **Links:** [Hugging Face](https://huggingface.co/speridlabs/iris-3b)
- **Popularity:** 325 Hugging Face likes · 413 recent downloads · licence on record: apache-2.0

### Jeveration

**neural-model** · by linlinlinlinsdada · LoRA on Qwen3.5-4B (~4 GB + 1.2 GB decoder) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** Frozen VLM with LoRA that emits a whole 512x512 image in a single forward pass, also doing image-to-image and dense prediction.
- **Good at:** One-pass generation, multi-task.
- **Weak at:** 512 px, English only, dense heads trained on indoor scenes.
- **Research note (no link, unverified):** Well liked on the Hub for a one-person release (≈100 likes); GGUF and MLX conversions appeared within days.
- **Links:** [Hugging Face](https://huggingface.co/linlinlinlinsdada/Jeveration)
- **Family** (as declared on Hugging Face): adapter on [Small instruct LLM with constrained decoding (Qwen3.5, Gemma 4 E2B/E4B)](../documents-text/zero-shot-and-few-shot-text-classification.md#small-instruct-llm-with-constrained-decoding-qwen35-gemma-4-e2be4b)
- **Popularity:** 100 Hugging Face likes · 979 recent downloads · licence on record: apache-2.0

### Kandinsky 5.0 Image Lite

**neural-model** · by Kandinsky Lab (Sber) · 6B params · needs about 10 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2025-11 · maintained

- **What it does:** Russian-built 6B text-to-image DiT at about 1K resolution with strong text writing and Russian-culture concepts.
- **Good at:** MIT licence, Russian and English prompts, text in images.
- **Weak at:** Needs 100 sampling steps in the SFT release, smaller community than Flux or Qwen.
- **What people say:** The comments are mostly GitHub issues about setup and ecosystem support rather than image quality. Users report ComfyUI trouble (custom nodes not showing up, a hard FlashAttention2 requirement with no SDPA fallback) and ask for a core ComfyUI integration, T2I/I2I workflows, and example LoRA training code so community trainers can support it.
- **Links:** [Hugging Face](https://huggingface.co/kandinskylab/Kandinsky-5.0-T2I-Lite) · [Repo](https://github.com/kandinskylab/kandinsky-5) · [Paper](https://arxiv.org/abs/2511.14993)
- **Discussion:** [1](https://github.com/kandinskylab/kandinsky-5/issues/112) · [2](https://github.com/kandinskylab/kandinsky-5/issues/18) · [3](https://github.com/kandinskylab/kandinsky-5/issues/56) · [4](https://github.com/kandinskylab/kandinsky-5/issues/69) · [5](https://github.com/kandinskylab/kandinsky-5/issues/12)
- **Popularity:** 851 GitHub stars · 30 Hugging Face likes · licence on record: mit

### Krea 2 (Turbo / Raw)

**neural-model** · by Krea · 12B params · needs about 10 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Krea 2 Community License (gated) · released 2026-06 · active

- **What it does:** 12B DiT; Turbo is the 8-step, CFG-free distilled model and Raw is the base for fine-tuning; known for a gritty, less 'AI-glossy' look.
- **Good at:** Creative, textured aesthetics, an active LoRA scene (it is the base for pixel-art and albedo LoRAs), runs through sd.cpp and ComfyUI.
- **Weak at:** Gated licence, weak on anime and Chinese text per Hub threads, 'no expressions' and symmetry complaints, no ControlNets yet.
- **What people say:** Hub thread titles include 'Krea 2 is really bad with anime', 'bad image when rendering Chinese text' and requests for <4 GB VRAM; a finetuning thread says a full finetune would need about 48 GB.
- **Links:** [Hugging Face](https://huggingface.co/krea/Krea-2-Turbo) · [Repo](https://github.com/krea-ai/krea-2)
- **Family** (as declared on Hugging Face): fine-tuned from [krea/Krea-2-Raw](https://huggingface.co/krea/Krea-2-Raw); others here built on it: [Sint Albedo Tileable Textures LoRA](../generation-image-3d-animation/seamless-texture-tiling.md#sint-albedo-tileable-textures-lora)
- **Discussion:** [1](https://huggingface.co/krea/Krea-2-Turbo/discussions) · [2](https://huggingface.co/circlestone-labs/Anima/discussions/209)
- **Popularity:** 1,026 GitHub stars · 2,128 Hugging Face likes · 87,918 recent downloads · licence on record: other
- **When to use it, from the project's page** (picked by a model, not rewritten): “Krea 2 Turbo is an 8-step distilled checkpoint built for fast, high-quality text-to-image.” [source](https://github.com/krea-ai/krea-2)

### Kromoss (MOSS-Image full fine-tune)

**neural-model** · by lodestones (community) · 5.1B (+Qwen3.5-9B encoder) params · needs about 7 GB of memory (estimate) · runs on nvidia, amd, apple · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** Full 1024 px fine-tune of OpenMOSS MOSS-Image-Base, drop-in for MOSS-Image-SFT, shipped with two 8-step CFG-1 turbo LoRAs (DMD and DMD2) and an INT8 build of 5.4 GB.
- **Good at:** Open licence, 8-step turbo path, small DiT, native in current ComfyUI.
- **Weak at:** Still needs the 9B text encoder, a single community author, no independent comparison to MOSS-Image-SFT.
- **Research note (no link, unverified):** About 442 likes and 100K downloads on the Hub within weeks; the card itself says it is a drop-in replacement for MOSS-Image-SFT.
- **Links:** [Hugging Face](https://huggingface.co/lodestones/Kromoss)
- **Family** (as declared on Hugging Face): fine-tuned from [MOSS-Image (text placement via JSON)](../generation-image-3d-animation/typography-and-visual-text-rendering-in-images-anytext-glyph-byt5.md#moss-image-text-placement-via-json)
- **Popularity:** 446 Hugging Face likes · 56,644 recent downloads · licence on record: apache-2.0

### LLaDA-Image

**neural-model** · by inclusionAI · 6B params · needs about 8 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-09 · active

- **What it does:** Text-to-image and editing model whose text encoder is a diffusion language model (LLaDA2); Base is 50 steps, Turbo 4 steps.
- **Good at:** Unusual diffusion-LM conditioning, Apache, edit in the same checkpoint.
- **Weak at:** Four files per checkpoint that must not be mixed; training code not yet out.
- **What people say:** One user runs LLaDA-Image locally alongside FLUX.2 klein and dev, Ideogram and SenseNova, in podman containers set up by a coding agent, and says it works great. That is the only comment about the model itself, so there are no further details on quality or speed.
- **Links:** [Hugging Face](https://huggingface.co/inclusionAI/LLaDA-Image)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49778587)
- **Popularity:** 95 Hugging Face likes · 12,397 recent downloads · licence on record: apache-2.0

### LongCat-Image

**neural-model** · by Meituan LongCat · ~6B (not on card) params · needs about 10 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 (Edit card) · released 2025-12 · maintained

- **What it does:** Bilingual image generator with a matching edit model; sd.cpp supports both and GGUF builds exist. Edit card says about 18 GB with CPU offload.
- **Good at:** Chinese-English prompts, consistency in multi-turn edits.
- **Weak at:** Text must be quoted to render well.
- **Research note (no link, unverified):** Steady but small interest.
- **Links:** [Hugging Face](https://huggingface.co/meituan-longcat/LongCat-Image)
- **Popularity:** 252 Hugging Face likes · 13,845 recent downloads · licence on record: apache-2.0

### Lumina-Image 2.0

**neural-model** · by Alpha-VLLM (Shanghai AI Lab) · 2B/2.6B params · needs about 6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-03 · maintained

- **What it does:** Flow-based DiT with a Gemma encoder; NetaYume Lumina is a widely used anime fine-tune.
- **Good at:** Anime fine-tunes, Apache.
- **Weak at:** Smaller ecosystem than SDXL or Flux.
- **Research note (no link, unverified):** Mostly encountered via the Neta/NetaYume anime fine-tunes.
- **Links:** [Hugging Face](https://huggingface.co/Alpha-VLLM/Lumina-Image-2.0)
- **Popularity:** 376 Hugging Face likes · 1,337 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Lumina-Image-2.0 is a 2 billion parameter flow-based diffusion transformer capable of generating images from text descriptions.” [source](https://huggingface.co/Alpha-VLLM/Lumina-Image-2.0)

### Mage-Flow

**neural-model** · by Microsoft · 4B (+Qwen3-VL-4B) params · needs about 6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2026-07 · active

- **What it does:** 4B native-resolution multimodal DiT with Turbo and Edit variants, part of the Mage family aimed at being easy to train and deploy.
- **Good at:** Research-friendly, MIT, small, text-to-image and editing in one family.
- **Weak at:** 128-channel VAE and custom encoder; little community mileage yet.
- **What people say:** Early testers on GitHub are mostly underwhelmed: they report distorted human figures, with limb errors, blurry details and messy faces. One person who added ComfyUI support found the Turbo variant weak because it can't use negative prompts at CFG 1, multi-reference ability almost absent, and editing merely passable with no clear edge over other open models. Hugging Face built a free demo Space, but one user also asked why the weights disappeared from the Hub.
- **Links:** [Hugging Face](https://huggingface.co/Comfy-Org/Mage-Flow) · [Repo](https://github.com/microsoft/Mage)
- **Family** (as declared on Hugging Face): fine-tuned from [microsoft/Mage-Flow](https://huggingface.co/microsoft/Mage-Flow)
- **Discussion:** [1](https://github.com/microsoft/Mage/issues/12) · [2](https://github.com/microsoft/Mage/issues/16) · [3](https://github.com/microsoft/Mage/issues/17) · [4](https://github.com/microsoft/Mage/issues/11) · [5](https://github.com/microsoft/Mage/issues/26)
- **Popularity:** 1,805 GitHub stars · 132 Hugging Face likes · 84,025 recent downloads · licence on record: mit

### mflux / Draw Things / Local Dream

**tool-app** · by community · needs about 6 GB of memory (estimate) · runs on apple, phone, npu · licence: MIT (mflux); Local Dream: see repo (no SPDX identified) · released 2024 · active

- **What it does:** Native Mac (MLX) and Android (Snapdragon NPU via QNN/MNN) runtimes for local image generation; Local Dream targets SD1.5 and SDXL on Hexagon NPUs.
- **Good at:** Phones and Apple Silicon without Python.
- **Weak at:** Phone support is SD1.5/SDXL-class only; Mac engines track a subset of models.
- **What people say:** Hub threads for Z-Image, klein and Krea 2 repeatedly feature Metal/Swift and ncnn-Vulkan runtimes for Macs and phones.
- **Links:** [Repo](https://github.com/mflux-community/mflux) · [Home](https://github.com/xororz/local-dream)
- **Discussion:** [1](https://huggingface.co/Tongyi-MAI/Z-Image-Turbo/discussions) · [2](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B/discussions)
- **Popularity:** 2,666 GitHub stars · licence on record: MIT

### Ming-Image-0.2-Design

**neural-model** · by inclusionAI (Ant Group) · 6B DiT params · needs about 8 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2026-11 · active

- **What it does:** Graphic-design oriented model for e-commerce hero images, UI drafts, lighting and in-image text; ships with a sibling that decomposes designs into transparent RGBA layers.
- **Good at:** Posters, UI mock-ups, text-heavy layouts, layer decomposition for editing.
- **Weak at:** New; GGUF and ComfyUI quants are community-made.
- **Research note (no link, unverified):** Only community GGUF/Comfy repacks and HF likes seen.
- **Links:** [Hugging Face](https://huggingface.co/inclusionAI/Ming-Image-0.2-Design)
- **Popularity:** 368 Hugging Face likes · 2,443 recent downloads · licence on record: mit

### MiniMax-H3-Image

**neural-model** · by MiniMax · 33.1B DiT (+Qwen3-VL-32B text encoder) params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: MiniMax-H3-Image Community License (not an OSI licence; read before commercial use) · released 2026-11 · active

- **What it does:** Single-checkpoint text-to-image and multi-reference editing that makes about 16-megapixel images (up to 4096x4096) in 6 distilled steps with no CFG. Borderline for 16 GB: community GGUF builds of the pruned DiT run 6.9 GB (Q2_K) to 14.1 GB (Q5_K_M), but the Qwen3-VL-32B text encoder and a 24-channel VAE are separate downloads that must be quantised or offloaded.
- **Good at:** Very high resolution straight from the model, instruction following, one checkpoint for generate and edit, native ComfyUI-GGUF loading.
- **Weak at:** Heavy companion encoder, short English-only card, custom (non-standard) licence, quantised quality below Q4 is untested by anyone independent.
- **What people say:** The Hub shows it as the most-liked 2026 image release (about 1,575 likes on the official repo, millions of downloads of the Comfy-Org repack and a GGUF repack with several hundred thousand), so people are clearly running it locally on 12-16 GB cards; the GGUF card recommends Q4_K_M for 16 GB.
- **Links:** [Hugging Face](https://huggingface.co/MiniMaxAI/MiniMax-H3-Image) · [Repo](https://github.com/MiniMax-AI/MiniMax-H3-Image)
- **Family** (as declared on Hugging Face): fine-tuned from [MiniMax-H3 (pruned, quantised)](../generation-video-music-sound/text-to-video.md#minimax-h3-pruned-quantised); others here built on it: [Steppe H3 to FLUX.2 latent translator](../generation-image-3d-animation/fast-preview-decoders.md#steppe-h3-to-flux2-latent-translator), [Ostris H3 Image VAE](../generation-image-3d-animation/fast-preview-decoders.md#ostris-h3-image-vae)
- **Discussion:** [1](https://huggingface.co/Abiray/MiniMax-H3-Image-GGUF) · [2](https://huggingface.co/Comfy-Org/MiniMax-H3-Image)
- **Popularity:** 492 GitHub stars · 1,579 Hugging Face likes · 1,270,578 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50740237)

### MOSS-Image (Base / SFT)

**neural-model** · by OpenMOSS · 5B DiT (+Qwen3.5-9B encoder) params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** 5B DiT that takes natural language, tags or JSON layouts with boxes and exact text strings; official low-memory mode peaks at 3.65 GiB of GPU but needs about 14 GiB of system RAM. Comfy int8 build is 5.4 GB.
- **Good at:** Text rendering and layout, Apache licence, fast-growing LoRA ecosystem (it leads LoRA counts on Civitai), 8-step community DMD LoRAs.
- **Weak at:** Anime feels less lively than Anima to LoRA authors, large Qwen3.5-9B encoder, 1024 training on ROCm iGPUs is very slow.
- **What people say:** A ROCm (gfx1151) trainer reports about 34 s per training step at 1024 px and 50-60 s per image with a 4-step LoRA, and could not say whether Anima tag habits transfer. Civitai authors say MOSS SFT gives less lively anime than Anima.
- **Links:** [Hugging Face](https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT) · [Repo](https://github.com/OpenMOSS/MOSS-Image)
- **Family** (as declared on Hugging Face): fine-tuned from [MOSS-Image (text placement via JSON)](../generation-image-3d-animation/typography-and-visual-text-rendering-in-images-anytext-glyph-byt5.md#moss-image-text-placement-via-json); others here built on it: [MOSS-Image edit LoRAs (chinoll, HQ)](../generation-image-3d-animation/image-editing-and-inpainting.md#moss-image-edit-loras-chinoll-hq), [MOSS-Image DMD LoRAs (8-step and 4-step)](../generation-image-3d-animation/step-distillation-loras-and-few-step-samplers-lightning-hyper-sd-dmd2-.md#moss-image-dmd-loras-8-step-and-4-step)
- **Discussion:** [1](https://lilting.ch/en/articles/moss-image-kana-lora-evo-x2-rocm)
- **Popularity:** 3,157 GitHub stars · 986 Hugging Face likes · 13,561 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50728671) · [2](https://news.ycombinator.com/item?id=50636865) · [3](https://github.com/OpenMOSS/MOSS-Image/issues/16) · [4](https://github.com/OpenMOSS/MOSS-Image/issues/9)

### Nemotron-Labs-Image-30B-A3B

**neural-model** · by NVIDIA · 30B-A3B (mixture of experts, about 3B active) params · needs about 22.9 GB of memory (estimate) · runs on nvidia · licence: NVIDIA open model licence (license_name nvidia-license on the model card) · released 2026-09 · active

- **What it does:** Text-to-image model from NVIDIA, documented in the model card as Nemotron-Labs-VisualCreation. The official weights are roughly 65 GB in bf16, so local use depends on a community GGUF quantization; the footprint figure is the IQ4_XS GGUF file size (19.07 GB) times 1.2.
- **Good at:** Agentic visual creation and generation with a language-model backbone, according to the model card.
- **Weak at:** Too large to run unquantized on consumer hardware. Local use relies on community GGUF builds, whose llama.cpp support was not tested here.
- **What people say:** Users ask whether the model supports editing with reference images, and a reply says this release has no edit path, with the editing harness planned as a separate release. A demo Space thread reports an error when requesting a 2400-second GPU duration, which is above the maximum allowed.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/Nemotron-Labs-Image-30B-A3B) · [Home](https://huggingface.co/mradermacher/Nemotron-Labs-Image-30B-A3B-GGUF)
- **Discussion:** [1](https://huggingface.co/nvidia/Nemotron-Labs-Image-30B-A3B/discussions/2) · [2](https://huggingface.co/nvidia/Nemotron-Labs-Image-30B-A3B/discussions/1)

### Nucleus-Image

**neural-model** · by NucleusAI · 17B total / ~2B active (MoE) params · needs about 14 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** Sparse mixture-of-experts DiT with 64 routed experts; released as a pretraining-only base with no preference tuning. Q5_1 DiT is 12.7 GB plus a Qwen3-VL-8B Q4 encoder.
- **Good at:** Large capacity at 2B-class compute per step.
- **Weak at:** Base only (no RL/DPO), still needs ~13 GB of weights.
- **Research note (no link, unverified):** Seen as a sd.cpp community conversion.
- **Links:** [Hugging Face](https://huggingface.co/NucleusAI/Nucleus-Image)
- **Popularity:** 261 Hugging Face likes · 205 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Nucleus-Image is a text-to-image generation model built on a sparse mixture-of-experts (MoE) diffusion transformer architecture.” [source](https://huggingface.co/NucleusAI/Nucleus-Image)

### OmniGen2

**neural-model** · by VectorSpaceLab (BAAI) · ~4B params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-06 · maintained

- **What it does:** Unified multimodal generator: text-to-image, instruction editing and in-context generation with several reference images from one model.
- **Good at:** Multi-image subject-driven generation without per-subject training, Apache licence.
- **Weak at:** Quality now trails the 2026 klein and Qwen-Image releases, slower than distilled models.
- **What people say:** Practitioners mention OmniGen2 mostly as one of the open options in model comparisons. It was among the local models that came reasonably close on a hard prompt involving an unusual object, though smaller models like it need extra prompting to describe the object physically. It's also listed among the edit models in a comparison, where careful prompting can limit its tendency to alter the image globally, and one commenter wishes open models like it got as much attention as Flux Kontext.
- **Links:** [Hugging Face](https://huggingface.co/OmniGen2/OmniGen2) · [Paper](https://arxiv.org/abs/2506.18871)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46655718) · [2](https://news.ycombinator.com/item?id=45217118) · [3](https://news.ycombinator.com/item?id=44561199)
- **Popularity:** 463 Hugging Face likes · 5,639 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Unlike OmniGen v1, OmniGen2 features two distinct decoding pathways for text and image modalities, utilizing unshared parameters and a decoupled image tokenizer.” [source](https://huggingface.co/OmniGen2/OmniGen2)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Text-to-Image Generation: Creates high-fidelity and aesthetically pleasing images from textual prompts.” [source](https://huggingface.co/OmniGen2/OmniGen2)

### Ovis-Image-7B

**neural-model** · by AIDC-AI (Alibaba) · 7B (+2B Ovis encoder) params · needs about 8 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-12 · maintained

- **What it does:** Text-rendering-focused generator built from Ovis-U1; card claims text quality near 20B models.
- **Good at:** Posters and text-in-image.
- **Weak at:** Lower scores than Qwen-Image on counting and position; older now.
- **Research note (no link, unverified):** Small steady interest; GGUF by the sd.cpp author.
- **Links:** [Hugging Face](https://huggingface.co/ATH-MaaS/Ovis-Image-7B)
- **Family** (as declared on Hugging Face): fine-tuned from [ATH-MaaS/Ovis2.5-2B](https://huggingface.co/ATH-MaaS/Ovis2.5-2B)
- **Popularity:** 209 Hugging Face likes · 2,244 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “High fidelity on text-heavy, layout-sensitive prompts: The model excels on prompts that demand tight alignment between linguistic content and rendered typography (e.g., posters, banners, logos, UI mockups, infographics), producing legible, correctly spelled, and semantically consistent text across diverse fonts, sizes, and aspect ratios without compromising overall visual quality.” [source](https://huggingface.co/ATH-MaaS/Ovis-Image-7B)

### Qwen-Image (Q8_0 GGUF)

**neural-model** · by Alibaba Qwen · 20B params · needs about 22 GB of memory (estimate) · runs on nvidia, apple, amd · licence: Apache-2.0 · released 2025-08 · active

- **What it does:** 20.4B MMDiT image model with Qwen2.5-VL text encoder; Q8_0 GGUF transformer is 21.8 GB (Q6_K 16.8 GB, Q4_K_M 13.1 GB). Text encoder adds more unless offloaded.
- **Good at:** Complex prompts and accurate in-image text, Chinese and English.
- **Weak at:** Heavy: bf16 is ~41 GB; Q8 plus encoder needs offloading on 24 GB.
- **What people say:** One commenter argues that for image generation the gap between open models such as Qwen-Image and proprietary ones is small, and that fine-tuning and careful prompting can bring results close to proprietary image models.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen-Image) · [Repo](https://huggingface.co/QuantStack/Qwen-Image-GGUF)
- **Family** (as declared on Hugging Face): others here built on it: [InstantX Qwen-Image ControlNet Inpainting](../generation-image-3d-animation/image-editing-and-inpainting.md#instantx-qwen-image-controlnet-inpainting), [Qwen-Image-Layered](../generation-image-3d-animation/layer-decomposition-and-transparent-rgba-generation-layerdiffuse-qwen-.md#qwen-image-layered), [Qwen-Image-Lightning (and Edit / 2512 / 2.1 variants)](../generation-image-3d-animation/step-distillation-loras-and-few-step-samplers-lightning-hyper-sd-dmd2-.md#qwen-image-lightning-and-edit--2512--21-variants), [Qwen-Image 20B (Q8_0 GGUF)](../runtimes-tooling-serving/local-diffusion-and-video-generation-runtimes-and-offload-stable-diffu.md#qwen-image-20b-q8_0-gguf)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50754224)
- **Popularity:** 2,685 Hugging Face likes · 403,087 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50730270)

### Qwen-Image 2.1

**neural-model** · by Alibaba Qwen · 7B visual generator params · needs about 8 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Qwen Research License (non-commercial / research) · released 2026-09 · active

- **What it does:** Compact successor to the 20B Qwen-Image: native RGBA output, up to 10 reference images, mask or annotation edits and better typography, with prefix-KV reuse. It is the most-downloaded text-to-image repack on the Hub.
- **Good at:** Typography and layout text, editing with references, transparent output, runs in 4-8 GB through quantisation or ncnn/Vulkan.
- **Weak at:** Licence blocks commercial use, muddy textures and checkerboard/grid VAE artefacts reported, hands and feet still wrong.
- **What people say:** The Hub page's most-reacted thread is 'License renders this model useless'; others ask Alibaba to restore Apache-2.0. Positive threads report full BF16 in 2 GB VRAM via ncnn and a 4060 Ti 16 GB 'faster than I thought'; quality threads call output 'noisy and muddy'.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen-Image-2.1)
- **Family** (as declared on Hugging Face): others here built on it: [BFS Best Face/Head Swap LoRAs](../generation-image-3d-animation/image-editing-and-inpainting.md#bfs-best-facehead-swap-loras), [Qwen-Image 2.1 Turbo](../generation-image-3d-animation/text-to-image-general.md#qwen-image-21-turbo), [Texture-fix VAE for Qwen-Image 2.1](../generation-image-3d-animation/fast-preview-decoders.md#texture-fix-vae-for-qwen-image-21)
- **Discussion:** [1](https://huggingface.co/Qwen/Qwen-Image-2.1/discussions)
- **Popularity:** 3,714 Hugging Face likes · 286,228 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50730270) · [2](https://news.ycombinator.com/item?id=50378847)

### Qwen-Image 2.1 Turbo

**neural-model** · by Alibaba Qwen · 7B params · needs about 7 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Qwen Research License (non-commercial / research) · released 2026-10 · active

- **What it does:** Accelerated 8-step checkpoint of Qwen-Image 2.1 with CFG 1 and a baked schedule; Q4_K_M GGUF is 4.2 GB.
- **Good at:** Four-fold faster than the base, same text and edit abilities.
- **Weak at:** Needs Diffusers from source and a very recent transformers; same non-commercial licence.
- **What people say:** Its GGUF repack is one of the top downloads on the Hub; community interest is mostly in running it on small GPUs.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen-Image 2.1](../generation-image-3d-animation/text-to-image-general.md#qwen-image-21); others here built on it: [Spellcast3D Marigold albedo (Qwen-Image 2.1)](../generation-image-3d-animation/pbr-texture-and-material-generation.md#spellcast3d-marigold-albedo-qwen-image-21)
- **Discussion:** [1](https://huggingface.co/Qwen/Qwen-Image-2.1/discussions)
- **Popularity:** 1,102 Hugging Face likes · 29,812 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “Qwen-Image-2.1-Turbo is an accelerated checkpoint of Qwen-Image-2.1 for text-to-image generation and image editing with 8 denoising steps.” [source](https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo)

### SeFi-Image (1B / 2B / 5B)

**neural-model** · by SeFi-Image org · 1B, 2B, 5B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: CC BY-NC 4.0 (gated) · released 2026-06 · active

- **What it does:** Semantic-first diffusion family with Base, RL and 4-step Turbo variants paired to Qwen3-VL 2B/4B encoders and the FLUX.2 VAE.
- **Good at:** Small sizes that still use a modern LLM encoder, quick Turbo.
- **Weak at:** Non-commercial and gated; tiny community.
- **Research note (no link, unverified):** Few likes.
- **Links:** [Hugging Face](https://huggingface.co/SeFi-Image/SeFi-Image-5B-turbo)
- **Popularity:** 59 Hugging Face likes · licence on record: cc-by-nc-4.0

### SenseNova-U1.6 8B MoT

**neural-model** · by SenseTime (OpenSenseNova) · 8B params · needs about 8 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** Native multimodal model that understands, generates and edits images and interleaves text with pictures, with a VAE-free visual path; U1.6 targets aesthetics and self-correction.
- **Good at:** Posters, portraits and illustrations, one model for chat plus image, GGUF available.
- **Weak at:** New and unproven in forums; larger than single-purpose generators.
- **What people say:** The one report available is a deployment problem: following the Docker deployment guide, a user could chat with the model through text but text-to-image calls failed with a "'NoneType' object has no attribute 'get_conv_template'" error.
- **Links:** [Hugging Face](https://huggingface.co/sensenova/SenseNova-U1.6-8B-MoT) · [Repo](https://github.com/OpenSenseNova/SenseNova-U1)
- **Discussion:** [1](https://github.com/OpenSenseNova/SenseNova-U1/issues/170)
- **Popularity:** 7,129 GitHub stars · 93 Hugging Face likes · 1,554 recent downloads · licence on record: apache-2.0

### Stable Diffusion XL 1.0 + Illustrious / NoobAI-XL

**neural-model** · by Stability AI; Onoma AI; Laxhar Dream Lab · 3.5B params · needs about 6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: CreativeML OpenRAIL++-M (SDXL); Fair AI Public License 1.0-SD (Illustrious, NoobAI) · released 2023-07 · maintained

- **What it does:** The UNet generation that still anchors the ecosystem: SDXL base is still a top-five download, and the anime fine-tune family (Illustrious XL, NoobAI-XL 1.1, Pony V6, Animagine XL 4) plus Juggernaut XL v9 carry most LoRAs.
- **Good at:** Huge model and LoRA library, 6-8 GB VRAM, ControlNet/IP-Adapter support, seamless tiling and inpainting tools all assume it.
- **Weak at:** Weak prompt following and text vs 2026 DiTs; fine-tune licences carry usage clauses.
- **What people say:** StableGen still recommends SDXL for 8 GB cards and a reviewer on a 16 GB card still calls Flux.1/SDXL-class models fine on modest hardware.
- **Links:** [Hugging Face](https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0) · [Home](https://huggingface.co/Laxhar/noobai-XL-1.1)
- **Family** (as declared on Hugging Face): others here built on it: [T2I-Adapter](../generation-image-3d-animation/conditioning-adapters-controlnet-ip-adapter-t2i-adapter-pose-and-depth.md#t2i-adapter), [Pixel Art Redmond (SD 1.5 / SDXL / FLUX.2 klein 9B LoRAs)](../generation-image-3d-animation/pixel-art-and-sprites.md#pixel-art-redmond-sd-15--sdxl--flux2-klein-9b-loras), [LBM relighting (Latent Bridge Matching)](../generation-image-3d-animation/image-relighting-ic-light-and-relighting-models.md#lbm-relighting-latent-bridge-matching), [Pixel Art XL (LoRA)](../generation-image-3d-animation/pixel-art-and-sprites.md#pixel-art-xl-lora)
- **Discussion:** [1](https://diffusiondoodles.substack.com/p/open-source-diffusion-model-summary) · [2](https://github.com/leejet/stable-diffusion.cpp/issues/761)
- **Popularity:** 8,420 Hugging Face likes · 4,679,801 recent downloads · licence on record: openrail++

### stable-diffusion.cpp

**library** · by leejet / community · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: MIT · released 2023-08 · active

- **What it does:** Plain C/C++ ggml runtime for SD, SDXL, FLUX, Qwen-Image, Z-Image, MOSS, Krea 2, Chroma, PixArt and more, with GGUF, Vulkan/CUDA/Metal/OpenCL/SYCL backends, a built-in web UI, TAESD and VAE tiling. Day-0 support follows major releases.
- **Good at:** Low-VRAM and CPU use (even 4 GB for ERNIE-Image), single binary, quantised models.
- **Weak at:** Fast-moving CLI, VAE allocations can fail on Vulkan, no training.
- **What people say:** Vulkan users on 8 GB AMD cards hit large single VAE allocations; maintainers advise --vae-tiling. Early issues show people squeezing 128x128 nano-SD onto laptop CPUs.
- **Links:** [Repo](https://github.com/leejet/stable-diffusion.cpp)
- **Discussion:** [1](https://github.com/leejet/stable-diffusion.cpp/issues/28) · [2](https://github.com/leejet/stable-diffusion.cpp/issues/761)
- **Popularity:** 8,182 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50406493) · [2](https://news.ycombinator.com/item?id=49777445) · [3](https://news.ycombinator.com/item?id=49777490) · [4](https://news.ycombinator.com/item?id=49776907) · [5](https://news.ycombinator.com/item?id=49274143)

### SVDQuant / Nunchaku (4-bit FLUX and Qwen-Image builds)

**library** · by MIT Han Lab / Nunchaku team · 4-bit builds of 12B-20B DiTs params · needs about 7 GB of memory (estimate) · runs on nvidia · licence: Weights follow the base model licence (FLUX.1-dev non-commercial); check repo for code licence · released 2025 · active

- **What it does:** SVDQuant 4-bit inference engine and prequantised checkpoints that cut DiT memory by several times and speed up RTX-class cards.
- **Good at:** Makes FLUX-class and 20B models practical on 8-12 GB, fast on recent NVIDIA GPUs.
- **Weak at:** NVIDIA-only, tied to supported model list, ComfyUI node must be kept in sync.
- **What people say:** Users got the 4-bit SVDQuant FLUX checkpoints loading, though early attempts were only 'almost working' and logged warnings. Defenders argue the method goes beyond routine compression, and the authors claim better image quality than INT4 on NVFP4 Blackwell GPUs.
- **Links:** [Hugging Face](https://huggingface.co/nunchaku-ai/nunchaku-flux.1-dev) · [Paper](https://arxiv.org/abs/2411.05007)
- **Family** (as declared on Hugging Face): quantized from [FLUX.1-dev (bf16 transformer)](../generation-image-3d-animation/text-to-image-general.md#flux1-dev-bf16-transformer)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42095628) · [2](https://news.ycombinator.com/item?id=42095276) · [3](https://news.ycombinator.com/item?id=43134908)
- **Popularity:** 51 Hugging Face likes · 13,277 recent downloads · licence on record: other

### Z-Image (base)

**neural-model** · by Tongyi-MAI (Alibaba) · 6B params · needs about 8 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** The non-distilled Z-Image checkpoint that needs 25-35 steps; meant as the fine-tuning and LoRA base behind Turbo.
- **Good at:** Fine-tuning, LoRA training, more diverse outputs than Turbo.
- **Weak at:** Slower than Turbo and, per one reviewer, weaker for photorealism; the team went quiet for long stretches.
- **What people say:** Hub users repeatedly asked when base and Edit would ship ('All this waiting is just annoying'); one thread argued klein could become 'the next SDXL' meanwhile.
- **Links:** [Hugging Face](https://huggingface.co/Tongyi-MAI/Z-Image) · [Repo](https://github.com/Tongyi-MAI/Z-Image)
- **Family** (as declared on Hugging Face): others here built on it: [PiD (Pixel Diffusion Decoder)](../generation-image-3d-animation/fast-preview-decoders.md#pid-pixel-diffusion-decoder)
- **Discussion:** [1](https://huggingface.co/Tongyi-MAI/Z-Image-Turbo/discussions/135) · [2](https://diffusiondoodles.substack.com/p/open-source-diffusion-model-summary)
- **Popularity:** 12,206 GitHub stars · 1,292 Hugging Face likes · 58,726 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50722400) · [2](https://github.com/Tongyi-MAI/Z-Image/issues/126) · [3](https://github.com/Tongyi-MAI/Z-Image/issues/80)

### Z-Image Turbo

**neural-model** · by Tongyi-MAI (Alibaba) · 6B params · needs about 8 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-11 · active

- **What it does:** Distilled single-stream DiT that makes an image in 8 forward passes with no CFG; uses a Qwen3 text encoder and the FLUX.1 VAE. Card says it fits 16 GB consumer GPUs; Q4_K_M GGUF is about 3.9 GB.
- **Good at:** Photorealism, fast turnaround, English and Chinese text rendering, a large LoRA and GGUF ecosystem, runs on 8 GB cards with quantisation.
- **Weak at:** Low seed-to-seed diversity (the card admits it), weaker on non-photo styles and complex prompts; base and Edit releases were long awaited.
- **What people say:** One reviewer on a 16 GB 4060 Ti calls it excellent at photorealism but weaker elsewhere. Hub threads mostly ask for the base/edit models, sub-4 GB and Mac runtimes; others worry it will drift toward a 'Flux look'.
- **Links:** [Hugging Face](https://huggingface.co/Tongyi-MAI/Z-Image-Turbo) · [Repo](https://github.com/Tongyi-MAI/Z-Image)
- **Family** (as declared on Hugging Face): others here built on it: [NitroFusion2](../generation-image-3d-animation/tiny-trainable-text-to-image.md#nitrofusion2), [Pixel Art Style LoRA for Z-Image Turbo](../generation-image-3d-animation/pixel-art-and-sprites.md#pixel-art-style-lora-for-z-image-turbo)
- **Discussion:** [1](https://huggingface.co/Tongyi-MAI/Z-Image-Turbo/discussions) · [2](https://huggingface.co/Tongyi-MAI/Z-Image-Turbo/discussions/135) · [3](https://diffusiondoodles.substack.com/p/open-source-diffusion-model-summary)
- **Popularity:** 12,206 GitHub stars · 5,350 Hugging Face likes · 868,169 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49736651) · [2](https://news.ycombinator.com/item?id=49776977) · [3](https://news.ycombinator.com/item?id=50722400) · [4](https://github.com/Tongyi-MAI/Z-Image/issues/80)

### FLUX.1 schnell / dev

**neural-model** · by Black Forest Labs · 12B params · needs about 8 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 (schnell); FLUX.1 \[dev\] Non-Commercial License (dev) · released 2024-08 · superseded

- **What it does:** Previous-generation 12B flow transformer; schnell is the Apache 4-step version, dev the higher-quality non-commercial one with the biggest LoRA library.
- **Good at:** Large community catalogue, GGUF everywhere, still a good fit for 12 GB cards.
- **Weak at:** Plastic skin and the 'Flux chin', slower than klein.
- **What people say:** A 16 GB reviewer still considers it 'good on lower-spec hardware' with 'many LoRAs and finetunes'.
- **Links:** [Hugging Face](https://huggingface.co/black-forest-labs/FLUX.1-schnell)
- **Discussion:** [1](https://diffusiondoodles.substack.com/p/open-source-diffusion-model-summary)
- **Popularity:** 6,961 Hugging Face likes · 294,128 recent downloads · licence on record: apache-2.0

### Janus-Pro-7B

**neural-model** · by DeepSeek · 7B params · needs about 14 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2025-01 · stale

- **What it does:** Unified autoregressive multimodal model that both understands images and generates them, with separate vision encoders for each task.
- **Good at:** One 7B model for captioning and generation, MIT-licensed code.
- **Weak at:** Image generation is low resolution and far behind diffusion models; no longer a quality option.
- **Research note (no link, unverified):** It still has 3.6K likes and 2M downloads from the January 2025 launch, but most image-generation use has moved to diffusion DiTs.
- **Links:** [Hugging Face](https://huggingface.co/deepseek-ai/Janus-Pro-7B) · [Paper](https://arxiv.org/abs/2501.17811)
- **Popularity:** 3,624 Hugging Face likes · 13,955 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “Janus-Pro is a novel autoregressive framework that unifies multimodal understanding and generation.” “It addresses the limitations of previous approaches by decoupling visual encoding into separate pathways, while still utilizing a single, unified transformer architecture for processing.” [source](https://huggingface.co/deepseek-ai/Janus-Pro-7B)

### Kolors

**neural-model** · by Kuaishou · ~2.6B UNet + ChatGLM3 params · needs about 8 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2024-07 · stale

- **What it does:** Bilingual SDXL-style UNet with a ChatGLM3-6B encoder.
- **Good at:** Chinese prompts, photorealism.
- **Weak at:** Overtaken by DiTs.
- **Research note (no link, unverified):** Rarely discussed in 2026.
- **Links:** [Hugging Face](https://huggingface.co/Kwai-Kolors/Kolors)
- **Popularity:** 865 Hugging Face likes · 812 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Kolors is a large-scale text-to-image generation model based on latent diffusion, developed by the Kuaishou Kolors team.” [source](https://huggingface.co/Kwai-Kolors/Kolors)

### Playground v2.5

**neural-model** · by Playground · 2.6B (SDXL architecture) params · needs about 6 GB of memory (estimate) · runs on nvidia, amd, apple · licence: Playground v2.5 Community License (non-OSI, see card) · released 2024-02 · superseded

- **What it does:** SDXL-architecture model trained for more vivid, aesthetic images; loads as a normal StableDiffusionXL pipeline.
- **Good at:** Drop-in for SDXL tooling, vivid colour and contrast.
- **Weak at:** Dated prompt understanding, fixed to SDXL-class text handling.
- **Research note (no link, unverified):** Still about 9.4M downloads on the Hub, mostly pipeline defaults and Spaces rather than new work.
- **Links:** [Hugging Face](https://huggingface.co/playgroundai/playground-v2.5-1024px-aesthetic)
- **Popularity:** 772 Hugging Face likes · 15,078 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “Playground v2.5 is a diffusion-based text-to-image generative model, and a successor to Playground v2.” [source](https://huggingface.co/playgroundai/playground-v2.5-1024px-aesthetic)

### Qwen-Image (original / 2512)

**neural-model** · by Alibaba Qwen · 20B params · needs about 14 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 (Qwen-Image repo) · released 2025-08 · superseded

- **What it does:** The 20B first-generation Qwen-Image and its December 2025 '2512' refresh; still the last Apache-licensed Qwen image model and the base for many LoRAs, ControlNets and edit models.
- **Good at:** Prompt following, many styles, text rendering; Q8 GGUF is a common 16 GB choice.
- **Weak at:** Large and slow; realism not its strength.
- **What people say:** A 16 GB 4060 Ti user runs 2512 as Q8 GGUF and calls it a strong all-rounder but slow.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen-Image) · [Repo](https://github.com/QwenLM/Qwen-Image)
- **Family** (as declared on Hugging Face): others here built on it: [InstantX Qwen-Image ControlNet Inpainting](../generation-image-3d-animation/image-editing-and-inpainting.md#instantx-qwen-image-controlnet-inpainting), [Qwen-Image-Layered](../generation-image-3d-animation/layer-decomposition-and-transparent-rgba-generation-layerdiffuse-qwen-.md#qwen-image-layered), [Qwen-Image-Lightning (and Edit / 2512 / 2.1 variants)](../generation-image-3d-animation/step-distillation-loras-and-few-step-samplers-lightning-hyper-sd-dmd2-.md#qwen-image-lightning-and-edit--2512--21-variants), [Qwen-Image 20B (Q8_0 GGUF)](../runtimes-tooling-serving/local-diffusion-and-video-generation-runtimes-and-offload-stable-diffu.md#qwen-image-20b-q8_0-gguf)
- **Discussion:** [1](https://diffusiondoodles.substack.com/p/open-source-diffusion-model-summary)
- **Popularity:** 8,513 GitHub stars · 2,685 Hugging Face likes · 403,087 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Beyond text, Qwen-Image excels at general image generation with support for a wide range of artistic styles.” “It enables advanced operations such as style transfer, object insertion or removal, detail enhancement, text editing within images, and even human pose manipulation—all with intuitive input and coherent output.” [source](https://huggingface.co/Qwen/Qwen-Image)

### Stable Cascade

**neural-model** · by Stability AI · ~1B stage C + stage B/A params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Stability AI non-commercial research licence (Hub tag: other) · released 2024-02 · superseded

- **What it does:** Three-stage Wuerstchen-style pipeline that works in a very compressed latent space so training and fine-tuning are cheap.
- **Good at:** Cheap fine-tuning, fast decoding for its quality.
- **Weak at:** Non-commercial licence, abandoned by Stability in favour of SD3.
- **Research note (no link, unverified):** Still 1.5M downloads and 1.3K likes but no new releases since early 2024.
- **Links:** [Hugging Face](https://huggingface.co/stabilityai/stable-cascade)
- **Popularity:** 1,329 Hugging Face likes · 15,709 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “Stable Cascade is a diffusion model trained to generate images given a text prompt.” [source](https://huggingface.co/stabilityai/stable-cascade)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The autoencoding part of the model is lossy.” [source](https://huggingface.co/stabilityai/stable-cascade)

### Stable Diffusion 1.5

**neural-model** · by RunwayML / Stability (mirror) · 0.86B params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser · licence: CreativeML OpenRAIL-M · released 2022-10 · superseded

- **What it does:** The original latent-diffusion workhorse; runs in 2-4 GB and on phones and NPUs through Core ML, MNN and QNN builds.
- **Good at:** Tiny footprint, enormous LoRA/ControlNet/embedding catalogue, phone and NPU ports (Local Dream, Qualcomm AI Hub).
- **Weak at:** Poor text, hands and prompt adherence by 2026 standards.
- **Research note (no link, unverified):** Still the model local-on-phone apps target first.
- **Links:** [Hugging Face](https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5)
- **Popularity:** 1,386 Hugging Face likes · 1,413,477 recent downloads · licence on record: creativeml-openrail-m
- **How it works, from the project's page** (picked by a model, not rewritten): “Stable Diffusion is a latent text-to-image diffusion model capable of generating photo-realistic images given any text input.” “Stable Diffusion v1-5 is a latent diffusion model which combines an autoencoder with a diffusion model that is trained in the latent space of the autoencoder.” [source](https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5)

### Stable Diffusion 3.5 Medium

**neural-model** · by Stability AI · 2B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Stability Community License (free under US$1M revenue) · released 2024-10 · stale

- **What it does:** 2B MMDiT with T5 text encoder; card suggests NF4 and CPU offload to cut VRAM.
- **Good at:** Lower VRAM than SD3.5 Large, broad style.
- **Weak at:** Edge artefacts past 256 T5 tokens; ecosystem moved to newer DiTs.
- **Research note (no link, unverified):** Mostly seen as an older option now.
- **Links:** [Hugging Face](https://huggingface.co/stabilityai/stable-diffusion-3.5-medium)
- **Popularity:** 1,366 Hugging Face likes · 118,767 recent downloads · licence on record: other

## Where to watch

- Hugging Face text-to-image trending
- Comfy-Org repacks on the Hub
- leejet/stable-diffusion.cpp release notes
- unsloth GGUF repos
- r/StableDiffusion and r/comfyui
- Civitai base-model tally
- BFL, Tongyi-MAI, OpenMOSS, Krea, inclusionAI, Baidu ERNIE
- Comfy-Org repack pages (fastest day-0 ComfyUI files)
- lodestones, Kohaku and ostris on Hugging Face
- Hugging Face text-to-image sorted by likes30d
- HunyuanImage-3.0 (80B MoE, 83B params) needs far more than 28 GB even quantised.
