# Prompt enhancers and text-encoder LLMs for image and video generators

*Family: [Generation: image, 3D & animation](README.md) · 11 entries · maturity: moving-fast · researched 2026-12-02*

Small language models that rewrite short prompts into detailed ones, and the encoder models (T5, Qwen, SmolLM, Gemma-class LLMs) that turn prompts into the conditioning a generator reads.

**Uses:** Expand a short idea into a detailed prompt; Convert prompts to a model's structured format (JSON, tags); Run the heavy text encoder in 4-bit so a big model fits in 16 GB; Caption an image back into a prompt

## State of play

Newer image models use LLMs as the text encoder (Qwen3 and Qwen-VL class, SmolLM3 for FIBO, Mistral-class for FLUX.2 dev), which is why quantized text-encoder GGUFs and 'text-encoder only' repos are common. Prompt enhancers moved from tiny GPT-2 models (Promptist, MagicPrompt) to model-specific rewriters: Hunyuan PromptEnhancer (7B and 32B), the ERNIE-Image Ministral 3B enhancer and TIPO for anime tag and natural-language expansion. Most people simply use any local chat model with a system prompt. Open problems: enhancers tuned for one generator transfer poorly, uncensored variants are community-made and uneven, and text encoders cost more memory than the image model in some stacks.

## What's still missing

No single open prompt enhancer is validated across image generators; most enhancers are tied to one model family, and there is no standard format for JSON or structured prompts.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ERNIE-Image Prompt Enhancer (Ministral 3B)](#ernie-image-prompt-enhancer-ministral-3b) | neural-model | 4 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Florence-2 and JoyCaption (image-to-prompt)](#florence-2-and-joycaption-image-to-prompt) | neural-model | 2 GB | ≤16 GB | nvidia, amd, apple, cpu, browser | MIT (Florence-2), Apache-2.0 code for JoyCaption | active |
| [Hunyuan PromptEnhancer (7B)](#hunyuan-promptenhancer-7b) | neural-model | 8 GB | ≤16 GB | nvidia, apple | Tencent Hunyuan community licence (GitHub reports non-standard) | maintained |
| [LLM text encoders for new image models (Qwen3-4B / Qwen3-VL, SmolLM3-3B)](#llm-text-encoders-for-new-image-models-qwen3-4b--qwen3-vl-smollm3-3b) | neural-model | 3 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 (Qwen3, SmolLM3) | active |
| [Qwen3-30B-A3B-Instruct-2507 (Q4_K_M)](#qwen3-30b-a3b-instruct-2507-q4_k_m) | neural-model | 20 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [T5-XXL and umT5-XXL encoder GGUFs](#t5-xxl-and-umt5-xxl-encoder-ggufs) | neural-model | 5 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 | maintained |
| [TIPO (text presampling for prompts)](#tipo-text-presampling-for-prompts) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | Kohaku licence on the 500M model; Apache-2.0 for the KGen library | active |
| [ELLA](#ella) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 | stale |
| [Long-CLIP](#long-clip) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | stale |
| [MagicPrompt (Stable Diffusion)](#magicprompt-stable-diffusion) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, browser | MIT | superseded |
| [Promptist](#promptist) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | not stated on the card (MIT for the LMOps repo, now archived) | superseded |

## Entries

### ERNIE-Image Prompt Enhancer (Ministral 3B)

**neural-model** · by Baidu (GGUF by Green-Sky) · about 3.8B params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** A Ministral 3B fine-tune that rewrites a short prompt (or a JSON request with width and height) into a rich description for ERNIE-Image, packaged as a llama.cpp GGUF.
- **Good at:** Small enough to run beside the image model with llama.cpp; JSON in/out.
- **Weak at:** Tuned for ERNIE-Image; community conversion, not an official release.
- **Research note (no link, unverified):** A small but visible set of GGUF downloads; the card shows a one-line llama-cli invocation.
- **Links:** [Hugging Face](https://huggingface.co/Green-Sky/Ernie-Image-Prompt-Enhancer-Ministral-3B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [baidu/ERNIE-Image](https://huggingface.co/baidu/ERNIE-Image)
- **Popularity:** 2 Hugging Face likes · 390 recent downloads · licence on record: apache-2.0

### Florence-2 and JoyCaption (image-to-prompt)

**neural-model** · by Microsoft / fancyfeast · 0.23B-0.77B (Florence-2) and 8.5B (JoyCaption beta one) params · needs about 2 GB of memory (estimate) · runs on nvidia, amd, apple, cpu, browser · licence: MIT (Florence-2), Apache-2.0 code for JoyCaption · released 2024-06 · active

- **What it does:** Captioners that turn an image into a prompt or tags, which then drives a generator or a training set; Florence-2 is small and runs in a browser, JoyCaption makes long, detailed captions.
- **Good at:** Building prompts from reference images and captioning LoRA datasets; Florence-2-large has over 260k monthly downloads.
- **Weak at:** Florence captions are terse; JoyCaption needs a quantized build to fit smaller GPUs.
- **What people say:** Users run JoyCaption for detailed captions but say it sometimes skips features they want described, and 4-bit bitsandbytes loading has failed for some. Others have asked for a Gradio UI and hit errors serving it with vLLM.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/Florence-2-large) · [Repo](https://github.com/fpgaminer/joycaption)
- **Family** (as declared on Hugging Face): others here built on it: [X-VLA](../robotics-games-simulation/robot-vision-language-action-policies.md#x-vla)
- **Discussion:** [1](https://github.com/fpgaminer/joycaption/issues/3) · [2](https://github.com/fpgaminer/joycaption/issues/13) · [3](https://github.com/fpgaminer/joycaption/issues/35) · [4](https://github.com/fpgaminer/joycaption/issues/28)
- **Popularity:** 1,309 GitHub stars · 1,863 Hugging Face likes · 258,946 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “Florence-2 is an advanced vision foundation model that uses a prompt-based approach to handle a wide range of vision and vision-language tasks.” [source](https://huggingface.co/microsoft/Florence-2-large)
- **Discussions that name it:** [1](https://github.com/fpgaminer/joycaption/issues/51)

### Hunyuan PromptEnhancer (7B)

**neural-model** · by Tencent Hunyuan · 7B (32B variant also released) params · needs about 8 GB of memory (estimate) · runs on nvidia, apple · licence: Tencent Hunyuan community licence (GitHub reports non-standard) · released 2025-09 · maintained

- **What it does:** A prompt-rewriting model (Qwen2.5-VL based) that turns prompts into clearer, structured ones; the README recommends the 7B (13 GB bf16, 8 GB+) and lists GGUF builds; an image-editing variant also exists.
- **Good at:** Detailed Chinese and English prompt rewriting for Hunyuan and other generators.
- **Weak at:** The 32B needs 20 GB even at Q4_K_M, so it is out of scope for 16 GB; no Gradio UI in the repo at first.
- **What people say:** Issues ask for a Gradio UI, whether the 32B accepts image input, and for the evaluator code.
- **Links:** [Repo](https://github.com/Hunyuan-PromptEnhancer/PromptEnhancer)
- **Discussion:** [1](https://github.com/Hunyuan-PromptEnhancer/PromptEnhancer/issues/5) · [2](https://github.com/Hunyuan-PromptEnhancer/PromptEnhancer/issues/8)
- **Popularity:** 3,812 GitHub stars
- **Discussions that name it:** [1](https://github.com/Hunyuan-PromptEnhancer/PromptEnhancer/issues/1) · [2](https://github.com/Hunyuan-PromptEnhancer/PromptEnhancer/issues/19)

### LLM text encoders for new image models (Qwen3-4B / Qwen3-VL, SmolLM3-3B)

**neural-model** · by Alibaba / Hugging Face (used by Z-Image, FLUX.2 klein, FIBO, Krea 2 and others) · 3B to 8B params · needs about 3 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 (Qwen3, SmolLM3) · released 2025-07 · active

- **What it does:** General LLMs used as the prompt encoder: FIBO's pipeline uses SmolLM3 as its text encoder, and community repos for FLUX.2 klein and Krea 2 name Qwen3-4B and Qwen3-VL-4B encoders in quantized forms.
- **Good at:** Much better prompt understanding than CLIP or T5; 4-bit versions of the encoder are only 2-3 GB.
- **Weak at:** Encoders are big relative to small image models; quantizing them can hurt prompt following.
- **Research note (no link, unverified):** The Hub has many text-encoder-only GGUF, NVFP4 and OpenVINO repos, showing people quantize the encoder separately to save memory.
- **Links:** [Hugging Face](https://huggingface.co/HuggingFaceTB/SmolLM3-3B) · [Home](https://huggingface.co/docs/diffusers/en/api/pipelines/bria_fibo)
- **Family** (as declared on Hugging Face): fine-tuned from [HuggingFaceTB/SmolLM3-3B-Base](https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base)
- **Popularity:** 1,086 Hugging Face likes · 142,179 recent downloads · licence on record: apache-2.0

### Qwen3-30B-A3B-Instruct-2507 (Q4_K_M)

**neural-model** · by Alibaba Qwen · 30B (3B active) params · needs about 20 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-07 · active

- **What it does:** MoE chat model; Unsloth Q4_K_M GGUF is 18.6 GB. Usable as a prompt rewriter in front of an image generator.
- **Good at:** Fast (3B active) prompt expansion.
- **Weak at:** Cannot co-reside with a 20B image model on 32 GB.
- **What people say:** Commenters report it runs fast on consumer hardware, including a 24 GB GPU and a 16 GB mini PC at reduced quantisation. Quality reports are mixed: one found the Q4 quant not great for coding, while another says it is fast enough for coding work and a third finds a Q3 quant surprisingly sharp.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Qwen3-30B-A3B-Instruct-2507-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen3-30B-A3B-Instruct-2507 (Q4_K_M)](../mid-size-single-job-llms/small-coding-agents.md#qwen3-30b-a3b-instruct-2507-q4_k_m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48566516) · [2](https://news.ycombinator.com/item?id=47370701) · [3](https://news.ycombinator.com/item?id=46537097) · [4](https://news.ycombinator.com/item?id=46526698) · [5](https://news.ycombinator.com/item?id=46522661)
- **Popularity:** 327 Hugging Face likes · 250,136 recent downloads · licence on record: apache-2.0

### T5-XXL and umT5-XXL encoder GGUFs

**neural-model** · by city96 (ComfyUI-GGUF) · about 4.7B encoder params · needs about 5 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 · released 2025-03 · maintained

- **What it does:** GGUF-quantized T5 v1.1 XXL (for FLUX.1 and SD3) and umT5-XXL (for Wan video) text encoders used through the ComfyUI-GGUF node pack.
- **Good at:** Cuts the encoder from about 9 GB (fp16) to roughly 5 GB at Q5; the umT5 GGUF has over a million downloads.
- **Weak at:** Non-imatrix quants so Q5_K_M or larger is recommended; quality drops below that.
- **What people say:** Users load these GGUF text encoders through the ComfyUI-GGUF nodes, and one contributor found Q4_K_M results comparable to NF4 with LoRA support. Reported problems include a slow AMD ROCm setup and a Qwen Image Edit CLIP loader error.
- **Links:** [Hugging Face](https://huggingface.co/city96/t5-v1_1-xxl-encoder-gguf) · [Repo](https://github.com/city96/ComfyUI-GGUF)
- **Family** (as declared on Hugging Face): quantized from [google/t5-v1_1-xxl](https://huggingface.co/google/t5-v1_1-xxl)
- **Discussion:** [1](https://github.com/city96/ComfyUI-GGUF/pull/63) · [2](https://github.com/city96/ComfyUI-GGUF/issues/48) · [3](https://github.com/city96/ComfyUI-GGUF/issues/317) · [4](https://github.com/city96/ComfyUI-GGUF/pull/402)
- **Popularity:** 4,308 GitHub stars · 557 Hugging Face likes · 219,336 recent downloads · licence on record: apache-2.0

### TIPO (text presampling for prompts)

**neural-model** · by KohakuBlueleaf · 100M to 1B (v2.1: 991M total, about 200M active) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Kohaku licence on the 500M model; Apache-2.0 for the KGen library · released 2024-09 · active

- **What it does:** A tiny language model that expands a short prompt into a detailed one in the tag and natural-language mix anime models like; usable from the KGen library or ComfyUI.
- **Good at:** Runs on CPU or a phone-class GPU; fits anime and booru-tag models.
- **Weak at:** Not for photoreal long-prose models; tool integration issues (llama.dll errors, nondeterministic outputs).
- **What people say:** Issues report nondeterministic outputs between the tipo runner and the same GGUF run directly, always getting tags from local examples compared with the demo page, and llama.dll errors in ComfyUI.
- **Links:** [Hugging Face](https://huggingface.co/KBlueLeaf/TIPO-v2.1-1B-A200M) · [Repo](https://github.com/KohakuBlueleaf/KGen)
- **Discussion:** [1](https://github.com/KohakuBlueleaf/KGen/issues/8) · [2](https://github.com/KohakuBlueleaf/KGen/issues/12) · [3](https://github.com/KohakuBlueleaf/KGen/issues/14)
- **Popularity:** 102 GitHub stars · 37 Hugging Face likes · 62,335 recent downloads · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/KohakuBlueleaf/KGen/issues/13)

### ELLA

**neural-model** · by Tencent (TencentQQGYLab) · adapter bridging an LLM to SD params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-03 · stale

- **What it does:** A lightweight adapter that connects a decoder LLM text encoder to a frozen SD model for better long-prompt and attribute binding.
- **Good at:** Dense prompts on older SD bases.
- **Weak at:** Superseded by models that use LLM encoders natively.
- **Research note (no link, unverified):** Referenced in ComfyUI node packs; low recent activity.
- **Links:** [Repo](https://github.com/TencentQQGYLab/ELLA)
- **Popularity:** 1,290 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/TencentQQGYLab/ELLA/issues/20)

### Long-CLIP

**neural-model** · by Beijing / Shanghai research team · CLIP-L sized params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2024-03 · stale

- **What it does:** Extends CLIP's text input beyond 77 tokens so SD and SDXL can use longer prompts; community fine-tunes (LongCLIP-GmP) are popular.
- **Good at:** Longer prompts with CLIP-based generators.
- **Weak at:** Only helps CLIP-based models.
- **Research note (no link, unverified):** Mostly used through zer0int's fine-tunes in ComfyUI.
- **Links:** [Hugging Face](https://huggingface.co/zer0int/LongCLIP-GmP-ViT-L-14) · [Repo](https://github.com/beichenzbc/Long-CLIP)
- **Family** (as declared on Hugging Face): fine-tuned from [BeichenZhang/LongCLIP-L](https://huggingface.co/BeichenZhang/LongCLIP-L)
- **Popularity:** 902 GitHub stars · 80 Hugging Face likes · 1,182 recent downloads · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/beichenzbc/Long-CLIP/issues/76) · [2](https://github.com/beichenzbc/Long-CLIP/issues/71) · [3](https://github.com/beichenzbc/Long-CLIP/issues/57) · [4](https://github.com/beichenzbc/Long-CLIP/issues/104) · [5](https://github.com/beichenzbc/Long-CLIP/issues/75)

### MagicPrompt (Stable Diffusion)

**neural-model** · by Gustavosta · 0.14B (GPT-2) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: MIT · released 2022-09 · superseded

- **What it does:** A GPT-2 model fine-tuned on Lexica prompts to continue a short prompt in Stable Diffusion style.
- **Good at:** Instant, tiny prompt continuation on CPU.
- **Weak at:** Produces keyword-pile prompts that newer models do not need.
- **Research note (no link, unverified):** Still downloaded thousands of times a month (about 6.9k) and has GGUF conversions.
- **Links:** [Hugging Face](https://huggingface.co/Gustavosta/MagicPrompt-Stable-Diffusion)
- **Popularity:** 739 Hugging Face likes · 6,536 recent downloads · licence on record: mit

### Promptist

**neural-model** · by Microsoft · GPT-2 sized params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: not stated on the card (MIT for the LMOps repo, now archived) · released 2022-12 · superseded

- **What it does:** A language model trained with reinforcement learning to rewrite prompts into ones that Stable Diffusion v1.4 prefers.
- **Good at:** Historical baseline for automatic prompt optimisation.
- **Weak at:** Tied to SD 1.4 style; the repo is archived.
- **Research note (no link, unverified):** Superseded by general chat models; people mention it mainly as an origin of prompt-enhancer ideas.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/Promptist) · [Repo](https://github.com/microsoft/LMOps)
- **Popularity:** 4,481 GitHub stars · 77 Hugging Face likes · 950 recent downloads · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=37215703)

## Where to watch

- huggingface.co/Hunyuan-PromptEnhancer
- huggingface.co/KBlueLeaf
- github.com/city96/ComfyUI-GGUF
- huggingface.co/unsloth
- r/LocalLLaMA
- r/StableDiffusion
