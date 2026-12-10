# Text-to-video

*Family: [Generation: video, music & sound](README.md) · 27 entries · maturity: moving-fast · researched 2026-12-02*

Turns a text prompt into a short video clip (increasingly with matching audio) by running a diffusion transformer in a compressed latent space.

**Uses:** short cinematic clips and b-roll; concept and storyboard previews; game, music and social content; synthetic training video

## State of play

In late 2026 the small-model story is audio-video: LTX-2.3/2.5, MiniMax-H3 and Kandinsky 6.0 produce sound with picture in one model, and community GGUF/int8/NVFP4 builds make 22-33B models workable on 12-16 GB with offload. Wan2.2 (apache-2.0) is still the most widely fine-tuned base, and HunyuanVideo-1.5 and SANA-Video fill the 5-8B efficient niche. Most pre-2025 models (CogVideoX, Mochi, ModelScope) are now historical. Open problems are speed on 16 GB (tens of minutes per clip), long coherent clips, licence limits (revenue caps and region exclusions) and tool churn between ComfyUI, Wan2GP and vendor repos.

## What's still missing

No open model yet gives 15 s 1080p audio-video quality in 16 GB without offload and long waits; MAGI-2 (114B MoE) and Kandinsky 6.0 Pro (29B) are open but out of scope; no good mobile/phone-class text-to-video.. Original HunyuanVideo (13B) and Step-Video-T2V (30B) are not listed: they only fit 16 GB with heavy offload or are too large.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ComfyUI](#comfyui) | tool-app | ? | ? | nvidia, amd, apple, cpu | GPL-3.0 | active |
| [HunyuanVideo 1.5](#hunyuanvideo-15) | neural-model | 8 GB | ≤16 GB | nvidia, amd | Tencent Hunyuan Community License (not valid in the EU, UK and South Korea; use limits) | active |
| [HunyuanVideo 13B (fp8)](#hunyuanvideo-13b-fp8) | neural-model | 22 GB | 32 GB class | nvidia, amd | Tencent Hunyuan community licence | maintained |
| [Kandinsky 5.0 T2V Pro (19B, GGUF Q8)](#kandinsky-50-t2v-pro-19b-gguf-q8) | neural-model | 26 GB | 32 GB class | nvidia, amd | MIT | active |
| [Kandinsky 6.0 Lite (distilled 5s)](#kandinsky-60-lite-distilled-5s) | neural-model | 20 GB | 32 GB class | nvidia, amd | MIT | active |
| [Kandinsky 6.0 Video Lite](#kandinsky-60-video-lite) | neural-model | 8 GB | ≤16 GB | nvidia | MIT | active |
| [LongCat-Video](#longcat-video) | neural-model | ? | ? | nvidia | MIT | active |
| [LongCat-Video 13.6B (quantized)](#longcat-video-136b-quantized) | neural-model | 22 GB | 32 GB class | nvidia, amd | MIT | active |
| [LTX-2.3](#ltx-23) | neural-model | 12 GB | ≤16 GB | nvidia, apple | LTX-2 Community License (free below USD 10M annual revenue, paid licence above; use restrictions apply) | active |
| [LTX-Video 13B 0.9.8 (fp8)](#ltx-video-13b-098-fp8) | neural-model | 24 GB | 32 GB class | nvidia, amd | LTX Video licence (free under revenue cap) | maintained |
| [MiniMax-H3 (pruned, quantised)](#minimax-h3-pruned-quantised) | neural-model | 11.4 GB | ≤16 GB | nvidia, apple, amd | MiniMax H3 Community License (royalty-free; not authorised in the US, EU, UK and South Korea; permission needed above USD 20M revenue) | active |
| [SANA-Video (2B and 2.0 5B)](#sana-video-2b-and-20-5b) | neural-model | 10 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [SANA-Video 2B LiteRT NPU build (phone)](#sana-video-2b-litert-npu-build-phone) | neural-model | ? | ? | phone, npu | Apache-2.0 (VAE decoders from LTX-2 follow the Lightricks licence) | active |
| [SkyReels-V2 Diffusion-Forcing 1.3B (540P)](#skyreels-v2-diffusion-forcing-13b-540p) | neural-model | 14.7 GB | ≤16 GB | nvidia | Skywork licence (not an OSI licence; read the licence file before commercial use) | maintained |
| [Sulphur-2 (community LTX-2.3 fine-tune)](#sulphur-2-community-ltx-23-fine-tune) | neural-model | 12 GB | ≤16 GB | nvidia, apple | LTX-2 Community License (inherits the base; ships its own LICENSE.txt copy) | active |
| [Wan 2.2 T2V A14B (GGUF Q4_K_M-Q8, two experts)](#wan-22-t2v-a14b-gguf-q4_k_m-q8-two-experts) | neural-model | 22 GB | 32 GB class | nvidia, apple, amd | Apache-2.0 | active |
| [Wan2.1 T2V-1.3B](#wan21-t2v-13b) | neural-model | 8 GB | ≤16 GB | nvidia, apple, amd | Apache-2.0 | maintained |
| [Wan2.2 A14B (T2V and I2V)](#wan22-a14b-t2v-and-i2v) | neural-model | 12 GB | ≤16 GB | nvidia, apple, amd | Apache-2.0 | active |
| [Wan2.2 TI2V-5B](#wan22-ti2v-5b) | neural-model | 8 GB | ≤16 GB | nvidia, apple, amd, browser | Apache-2.0 | active |
| [Wan2GP (WanGP)](#wan2gp-wangp) | tool-app | 6 GB | ≤16 GB | nvidia, amd, apple | Free to run locally; source-available custom licence (GitHub shows no SPDX identifier) | active |
| [Allegro](#allegro) | neural-model | 9.3 GB | ≤16 GB | nvidia | Apache-2.0 | superseded |
| [CogVideoX-2B / 5B](#cogvideox-2b--5b) | neural-model | 6 GB | ≤16 GB | nvidia, apple, amd | 2B Apache-2.0; 5B CogVideoX License (free for research, registration needed for commercial use) | superseded |
| [LTX-Video 0.9.x (2B and 13B)](#ltx-video-09x-2b-and-13b) | neural-model | 8 GB | ≤16 GB | nvidia, apple | LTX Video open-weights licences (custom, per-version; see model card) | superseded |
| [Mochi 1 preview](#mochi-1-preview) | neural-model | 12 GB | ≤16 GB | nvidia, apple | Apache-2.0 | superseded |
| [Mochi 1 preview (10B, bf16 with offload)](#mochi-1-preview-10b-bf16-with-offload) | neural-model | 24 GB | 32 GB class | nvidia | Apache-2.0 | stale |
| [ModelScope text-to-video 1.7B and Zeroscope v2](#modelscope-text-to-video-17b-and-zeroscope-v2) | neural-model | 4 GB | ≤16 GB | nvidia, apple, cpu | CC-BY-NC-4.0 (both ModelScope and Zeroscope: non-commercial) | superseded |
| [Pyramid Flow (SD3 and miniFLUX)](#pyramid-flow-sd3-and-miniflux) | neural-model | 25 GB | 32 GB class | nvidia | Stability AI Community licence (card tag stabilityai-ai-community) | superseded |

## Entries

### ComfyUI

**tool-app** · by Comfy-Org / community · memory need unknown · runs on nvidia, amd, apple, cpu · licence: GPL-3.0 · released 2023-01 · active

- **What it does:** The node-graph runtime nearly every open video model ships a workflow for; it handles GGUF/fp8/int8 loaders, dynamic VRAM offloading and day-zero support for Wan, LTX, HunyuanVideo and MiniMax H3.
- **Good at:** Day-zero model support, offloading and tiled VAE fallbacks, huge custom-node ecosystem (KJNodes, GGUF, WanVideoWrapper).
- **Weak at:** Node graphs are fiddly; version drift between custom nodes and models; Mac paths still hit unsupported ops (e.g. int8 mm).
- **What people say:** On Hacker News Comfy's H3 launch thread is full of people running the model on 12 GB cards with offload, and GitHub issues about the new int8 path failing on Apple Silicon.
- **Links:** [Repo](https://github.com/Comfy-Org/ComfyUI) · [Home](https://blog.comfy.org/p/minimax-h3-day-0-support-in-comfyui)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49155629) · [2](https://github.com/MiniMax-AI/MiniMax-H3/issues/85)
- **Popularity:** 149,701 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50729384) · [2](https://news.ycombinator.com/item?id=50712262)

### HunyuanVideo 1.5

**neural-model** · by Tencent · 8.3B params · needs about 8 GB of memory (estimate) · runs on nvidia, amd · licence: Tencent Hunyuan Community License (not valid in the EU, UK and South Korea; use limits) · released 2025-11 · active

- **What it does:** An 8.3B text and image-to-video model at 480p and 720p with 8-12 step distilled builds; GGUF Q4_K_M of the 480p T2V is about 5 GB.
- **Good at:** Smooth, stable motion for its size, official step-distilled and fp8 builds, usable on a 4090 in about a minute with the distilled build, good ComfyUI templates.
- **Weak at:** No audio; the licence excludes several regions; long clips and 720p push VAE memory (tiled decode needed); less community LoRA activity than Wan.
- **What people say:** In the GitHub 'what GPUs are enough' thread one user got it running on two old AMD MI25 cards at hours per clip and called ComfyUI far more convenient (about 11 minutes per clip), while another enforces small VAE tiles to avoid out-of-memory crashes.
- **Links:** [Hugging Face](https://huggingface.co/tencent/HunyuanVideo-1.5) · [Repo](https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5) · [Home](https://huggingface.co/jayn7/HunyuanVideo-1.5_T2V_480p-GGUF)
- **Discussion:** [1](https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5/issues/12)
- **Popularity:** 4,629 GitHub stars · 671 Hugging Face likes · 2,160 recent downloads · licence on record: other

### HunyuanVideo 13B (fp8)

**neural-model** · by Tencent · 13B params · needs about 22 GB of memory (estimate) · runs on nvidia, amd · licence: Tencent Hunyuan community licence · released 2024-12 · maintained

- **What it does:** Dual-stream video DiT with an LLaVA-LLaMA3 text encoder; fp8 transformer 13.2 GB plus fp8 encoder 9.1 GB.
- **Good at:** Cinematic look, good physics and people.
- **Weak at:** Older than Wan 2.2/HunyuanVideo 1.5; licence excludes EU/UK/SK.
- **What people say:** Users ask whether the model runs on Apple hardware, and replies say MPS support is missing, that it is very slow, and that very large memory is needed. Another thread reports a missing EmptyHunyuanLatentVideo node in ComfyUI, which was fixed by updating ComfyUI, and users ask when the image-to-video model will be released. A diffusers load fails with a missing config.json, and a revision workaround is offered.
- **Links:** [Hugging Face](https://huggingface.co/tencent/HunyuanVideo)
- **Discussion:** [1](https://huggingface.co/tencent/HunyuanVideo/discussions/13) · [2](https://huggingface.co/tencent/HunyuanVideo/discussions/24) · [3](https://huggingface.co/tencent/HunyuanVideo/discussions/29) · [4](https://huggingface.co/tencent/HunyuanVideo/discussions/27)
- **Popularity:** 2,365 Hugging Face likes · 61,107 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43954561)

### Kandinsky 5.0 T2V Pro (19B, GGUF Q8)

**neural-model** · by Kandinsky Lab · 19B params · needs about 26 GB of memory (estimate) · runs on nvidia, amd · licence: MIT · released 2026-10 · active

- **What it does:** Largest open Russian video DiT; Q8_0 GGUF is 20.5 GB, plus encoders.
- **Good at:** Strong 5s sft/distilled variants, MIT licence.
- **Weak at:** Needs 24 GB with offload; small community.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/kandinskylab/Kandinsky-5.0-T2V-Pro-sft-5s-Diffusers)
- **Popularity:** 8 Hugging Face likes · 84 recent downloads · licence on record: mit

### Kandinsky 6.0 Lite (distilled 5s)

**neural-model** · by Kandinsky Lab · ~11B params · needs about 20 GB of memory (estimate) · runs on nvidia, amd · licence: MIT · released 2026-10 · active

- **What it does:** Distilled Lite model, 26.6 GB repo in bf16, runs on 24 GB with offload; footprint estimated.
- **Good at:** Fast few-step generation.
- **Weak at:** Params and footprint not verified.
- **What people say:** One detailed thread reports that the Diffusers checkpoint stores a duplicate copy of the vocoder inside the audio VAE, so each load downloads and discards it and prints a long warning. The commenter says the embedded tensors match the separate vocoder files and that the diffusers releases checked do not use them.
- **Links:** [Hugging Face](https://huggingface.co/kandinskylab/Kandinsky-6.0-Lite-distill-5s-Diffusers)
- **Discussion:** [1](https://huggingface.co/kandinskylab/Kandinsky-6.0-Lite-distill-5s-Diffusers/discussions/2)
- **Popularity:** 34 Hugging Face likes · 2,162 recent downloads · licence on record: mit

### Kandinsky 6.0 Video Lite

**neural-model** · by Kandinsky Lab (Sber) · 3B (Pro is 29B and does not fit) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2026-09 · active

- **What it does:** A 3B diffusion model that generates 5-second clips with synchronized 44 kHz audio (including lip-sync) from text or an image, with a 10-step distilled checkpoint and a plug-in 1.4B super-resolution model to reach Full HD.
- **Good at:** Small enough for 8-12 GB with diffusers CPU offload; MIT licence; audio and video in one go; matching S2V avatar and VSR models from the same lab.
- **Weak at:** Only 5-second clips; Lite quality sits below the 29B Pro; very new with few community reports.
- **Research note (no link, unverified):** The Diffusers model card advertises enable_model_cpu_offload at 480x864 and 10 steps as the default path.
- **Links:** [Hugging Face](https://huggingface.co/kandinskylab/Kandinsky-6.0-Lite-distill-5s-Diffusers) · [Home](https://huggingface.co/kandinskylab/Kandinsky-6.0-Lite-5s-Diffusers)
- **Popularity:** 34 Hugging Face likes · 2,162 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “Both models generate 5-second video clips with synchronized 44 kHz audio, including lip-sync, in text-to-audio-video (T2AV) and image-to-audio-video (TI2AV) modes; a plug-in super-resolution model raises the output resolution to Full-HD (1920×1080).” [source](https://huggingface.co/kandinskylab/Kandinsky-6.0-Lite-distill-5s-Diffusers)

### LongCat-Video

**neural-model** · by Meituan · 13.6B params · memory need unknown · runs on nvidia · licence: MIT · released 2025-10 · active

- **What it does:** A 13.6B model that does text-to-video, image-to-video and video continuation in one network and is trained for minutes-long clips without drift; it is also the base of the LongCat-Video-Avatar models.
- **Good at:** Long coherent clips and video continuation, MIT licence, coarse-to-fine 720p/30fps pipeline.
- **Weak at:** No verified quantised build of the base model (13.6B is about 14 GB at fp8 before text encoder and activations), so 16 GB is a stretch; no audio in the base model.
- **Research note (no link, unverified):** Community ComfyUI conversions exist (Kijai) and GGUF builds appear for the Avatar variants, but few first-hand reports on 16 GB cards were found.
- **Links:** [Hugging Face](https://huggingface.co/meituan-longcat/LongCat-Video) · [Repo](https://github.com/meituan-longcat/LongCat-Video)
- **Family** (as declared on Hugging Face): others here built on it: [LongCat-Video-Avatar (quantized)](../generation-video-music-sound/speech-to-video-full-body-avatars.md#longcat-video-avatar-quantized), [LongCat-Video-Avatar 1.5 / 1.6](../generation-video-music-sound/talking-head-video.md#longcat-video-avatar-15--16)
- **Popularity:** 9,841 GitHub stars · 614 Hugging Face likes · 6,609 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “We introduce LongCat-Video, a foundational video generation model with 13.6B parameters, delivering strong performance across *Text-to-Video*, *Image-to-Video*, and *Video-Continuation* generation tasks.” [source](https://huggingface.co/meituan-longcat/LongCat-Video)
- **Discussions that name it:** [1](https://github.com/meituan-longcat/LongCat-Video/issues/79) · [2](https://github.com/meituan-longcat/LongCat-Video/issues/20) · [3](https://github.com/meituan-longcat/LongCat-Video/issues/7) · [4](https://github.com/meituan-longcat/LongCat-Video/issues/120) · [5](https://github.com/meituan-longcat/LongCat-Video/issues/4)

### LongCat-Video 13.6B (quantized)

**neural-model** · by Meituan · 13.6B params · needs about 22 GB of memory (estimate) · runs on nvidia, amd · licence: MIT · released 2025-10 · active

- **What it does:** Unified T2V/I2V/continuation DiT; checkpoint is shipped large (about 54 GB), so run a fp8 or GGUF quant.
- **Good at:** Minutes-long coherent continuation.
- **Weak at:** Official repo is unquantized; footprint is an estimate.
- **What people say:** One thread asks how to run the model on Apple's MPS backend, since the autocast code casts to float32 which MPS does not support, and a reply suggests dropping the fp32 casting with minor impact expected. Another reports that torchrun fails on Windows without libuv, and a workaround disables libuv and runs with python instead. A comment notes that a ComfyUI wrapper branch works.
- **Links:** [Hugging Face](https://huggingface.co/meituan-longcat/LongCat-Video)
- **Family** (as declared on Hugging Face): others here built on it: [LongCat-Video-Avatar (quantized)](../generation-video-music-sound/speech-to-video-full-body-avatars.md#longcat-video-avatar-quantized), [LongCat-Video-Avatar 1.5 / 1.6](../generation-video-music-sound/talking-head-video.md#longcat-video-avatar-15--16)
- **Discussion:** [1](https://huggingface.co/meituan-longcat/LongCat-Video/discussions/5) · [2](https://huggingface.co/meituan-longcat/LongCat-Video/discussions/1)
- **Popularity:** 614 Hugging Face likes · 6,609 recent downloads · licence on record: mit

### LTX-2.3

**neural-model** · by Lightricks · 22B (distilled and LoRA variants) params · needs about 12 GB of memory (estimate) · runs on nvidia, apple · licence: LTX-2 Community License (free below USD 10M annual revenue, paid licence above; use restrictions apply) · released 2026-03 · active

- **What it does:** A 22B diffusion-transformer that generates video and synchronized audio in one pass from text or an image; ships a distilled 8-step build, a distill LoRA and latent upscalers. Community GGUF builds (Q3_K_M about 10.6 GB, Q4_K_M about 14.2 GB) make it reachable on 12-16 GB cards.
- **Good at:** Fast iteration (8-step distilled), clips with sound and speech in one model, long 4K-capable clips with the upscalers, strong ComfyUI and Wan2GP support, many community fine-tunes.
- **Weak at:** Full bf16 checkpoint is 46 GB so 16 GB cards need GGUF/fp8 plus text-encoder offload; image-to-video sometimes returns a nearly frozen image; the licence is not OSI open and has revenue and competing-product limits.
- **What people say:** Users on the repo report text-to-video 'works well' while image-to-video can come back frozen unless the prompt describes a scene; a Hub thread says the latent spatial upscaler can distort faces and the first stage, so some people strip upscaling from their workflows. Community guides recommend GGUF Q4-class files for 12-16 GB and say fp8 looks better when VRAM allows.
- **Links:** [Hugging Face](https://huggingface.co/Lightricks/LTX-2.3) · [Repo](https://github.com/Lightricks/LTX-2) · [Paper](https://arxiv.org/abs/2601.03233) · [Home](https://huggingface.co/unsloth/LTX-2.3-GGUF)
- **Family** (as declared on Hugging Face): others here built on it: [Sulphur-2 (community LTX-2.3 fine-tune)](../generation-video-music-sound/text-to-video.md#sulphur-2-community-ltx-23-fine-tune), [LTX-2.3 22B (UD-Q4_K_M GGUF)](../runtimes-tooling-serving/local-diffusion-and-video-generation-runtimes-and-offload-stable-diffu.md#ltx-23-22b-ud-q4_k_m-gguf)
- **Discussion:** [1](https://github.com/Lightricks/LTX-2/issues/11) · [2](https://huggingface.co/Lightricks/LTX-2.3/discussions/41) · [3](https://news.ycombinator.com/item?id=43944974)
- **Popularity:** 10,494 GitHub stars · 2,038 Hugging Face likes · 962,451 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “LTX-2.3 is a DiT-based audio-video foundation model designed to generate synchronized video and audio within a single model.” [source](https://huggingface.co/Lightricks/LTX-2.3)
- **Discussions that name it:** [1](https://github.com/Lightricks/LTX-2/issues/121)

### LTX-Video 13B 0.9.8 (fp8)

**neural-model** · by Lightricks · 13B params · needs about 24 GB of memory (estimate) · runs on nvidia, amd · licence: LTX Video licence (free under revenue cap) · released 2025-07 · maintained

- **What it does:** Fast latent video DiT, fp8 checkpoint 15.7 GB plus T5-XXL; bf16 is 28.6 GB, over the band.
- **Good at:** Much faster than Wan at similar size; multiscale upsampling.
- **Weak at:** Less coherent on complex motion.
- **What people say:** Several threads report that diffusers fails to load the 0.9.7 checkpoints with a tensor shape mismatch, and users say the GGUF and fp8 variants hit the same error. A tokenizer loading error is fixed by installing sentencepiece, and ComfyUI users report missing LTX nodes that appear only after following the custom node's install instructions. One thread reports running the smaller 2B model on a small laptop GPU.
- **Links:** [Hugging Face](https://huggingface.co/Lightricks/LTX-Video) · [Repo](https://github.com/Lightricks/LTX-Video)
- **Discussion:** [1](https://huggingface.co/Lightricks/LTX-Video/discussions/82) · [2](https://huggingface.co/Lightricks/LTX-Video/discussions/112) · [3](https://huggingface.co/Lightricks/LTX-Video/discussions/96) · [4](https://huggingface.co/Lightricks/LTX-Video/discussions/98)
- **Popularity:** 11,587 GitHub stars · 2,427 Hugging Face likes · 1,559,453 recent downloads · licence on record: other
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The model works on resolutions that are divisible by 32 and number of frames that are divisible by 8 + 1 (e.g. 257).” [source](https://huggingface.co/Lightricks/LTX-Video)
- **Discussions that name it:** [1](https://github.com/Lightricks/LTX-Video/issues/4) · [2](https://github.com/Lightricks/LTX-Video/issues/162) · [3](https://github.com/Lightricks/LTX-Video/issues/173)

### MiniMax-H3 (pruned, quantised)

**neural-model** · by MiniMax · 33B (pruned variants roughly 20B) params · needs about 11.4 GB of memory (estimate) · runs on nvidia, apple, amd · licence: MiniMax H3 Community License (royalty-free; not authorised in the US, EU, UK and South Korea; permission needed above USD 20M revenue) · released 2026-08 · active

- **What it does:** An omni-modal 33B system that makes 4-15 s video with 32 kHz stereo audio at 768p from text, first/last frames or up to 9 image, 3 video and 3 audio references. The pruned checkpoints plus Q4_K_M GGUF (11.4 GB) or Q2_K_M (6.7 GB) are what fit consumer hardware.
- **Good at:** Cinematic output with dialogue in 11 languages and reference-conditioned characters; broad tooling on day one (ComfyUI, Wan2GP, GGUF, Metal, ncnn ports).
- **Weak at:** The full 33B weights are about 42 GB even after pruning, so 12-16 GB cards depend on GGUF plus heavy offload and large system RAM; the official 2K regenerate stage is not in the weights (a separate community/NVlabs Open-H3-Regenerate-2K now exists); slow on laptops.
- **What people say:** On Hacker News people called the samples a leap over earlier open models and argued about the region-limited licence; a MacBook user reports about an hour for a 9 s 480p clip on Q5_K_M. A Hub thread shows one user running it on 8 GB VRAM and 16 GB RAM through ComfyUI offload with a ~34 GiB working set, and users were asking for 2K regenerate weights before Open-H3-Regenerate-2K appeared. A ComfyUI issue says the full int8/bf16 checkpoints flicker while the pruned ones are stable.
- **Links:** [Hugging Face](https://huggingface.co/MiniMaxAI/MiniMax-H3) · [Repo](https://github.com/MiniMax-AI/MiniMax-H3) · [Home](https://huggingface.co/leejet/MiniMax-H3-GGUF)
- **Family** (as declared on Hugging Face): others here built on it: [Open-H3-Regenerate-2K](../generation-video-music-sound/video-to-video-and-video-upscaling.md#open-h3-regenerate-2k), [MiniMax-H3-Tiny (community pruning)](../generation-video-music-sound/joint-video-audio-generation.md#minimax-h3-tiny-community-pruning), [MiniMax-H3-Image](../generation-image-3d-animation/text-to-image-general.md#minimax-h3-image), [MiniMax-H3 Turbo, DMAD and pi-H3 few-step LoRAs](../generation-video-music-sound/stylised-distilled-fast-animation.md#minimax-h3-turbo-dmad-and-pi-h3-few-step-loras)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49155629) · [2](https://news.ycombinator.com/item?id=49252179) · [3](https://github.com/MiniMax-AI/MiniMax-H3/issues/85) · [4](https://huggingface.co/MiniMaxAI/MiniMax-H3/discussions/104) · [5](https://huggingface.co/MiniMaxAI/MiniMax-H3/discussions/92)
- **Popularity:** 12,432 GitHub stars · 6,729 Hugging Face likes · 5,450,856 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://github.com/MiniMax-AI/MiniMax-H3/issues/56) · [2](https://github.com/MiniMax-AI/MiniMax-H3/issues/17)

### SANA-Video (2B and 2.0 5B)

**neural-model** · by NVIDIA / MIT / Efficient-Large-Model · 2B (v1) and 4.5B (2.0) params · needs about 10 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-10 · active

- **What it does:** A linear-attention video diffusion model built for efficiency: 2B at 480p/720p and a 2.0 5B model that reaches 736x1280, 8 s clips; it also has LongSANA self-forcing variants for long and streaming video.
- **Good at:** Cheap per frame and small, Apache licence, long-video variants, LiteRT NPU conversions exist.
- **Weak at:** Smaller community and less polish than Wan or LTX; no audio; text encoder (Gemma 2 2B) adds memory.
- **What people say:** Commenters mostly point to the released 2B weights on Hugging Face, including a roughly 5-second version, and highlight the 720p, 1-minute generation with 6-DoF camera control. One thread discusses licensing: the README says "intended for research use only", but the code is Apache 2.0 and the NVIDIA open model license reportedly allows commercial use and derivative models.
- **Links:** [Hugging Face](https://huggingface.co/Efficient-Large-Model/SANA-Video_2.0_5B_720p) · [Home](https://huggingface.co/Efficient-Large-Model/SANA-Video_2B_480p)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48164684) · [2](https://news.ycombinator.com/item?id=48163869) · [3](https://news.ycombinator.com/item?id=48162346)
- **Popularity:** 16 Hugging Face likes · 3,162 recent downloads · licence on record: apache-2.0

### SANA-Video 2B LiteRT NPU build (phone)

**neural-model** · by community (timmyboy26, port of NVIDIA SANA-Video) · 2B params · memory need unknown · runs on phone, npu · licence: Apache-2.0 (VAE decoders from LTX-2 follow the Lightricks licence) · released 2026-11 · active

- **What it does:** Ahead-of-time compiled LiteRT graphs of SANA-Video 2B that make 832x480 clips (about 1 s or 5 s at 16 fps) on phone NPUs inside the LLM Hub Android app, with a Gemma-2 2B text encoder run through llama.cpp.
- **Good at:** Video generation fully on a phone; supports MediaTek Dimensity 9300/9400/9500 and Google Tensor G5/G6.
- **Weak at:** Slow: a 5 s clip takes roughly 10 to 43 minutes depending on chip; Snapdragon NPUs are unsupported because the graphs lose precision there; Tensor G5/G6 decode on CPU; Tensor G5 needs Android 17.
- **Research note (no link, unverified):** Model card is candid about timings and the Snapdragon limitation; a proof of concept rather than something people use daily.
- **Links:** [Hugging Face](https://huggingface.co/timmyboy26/SANA-Video-LiteRT-NPU)
- **Family** (as declared on Hugging Face): quantized from [Efficient-Large-Model/SANA-Video_2.0_5B_720p_4step](https://huggingface.co/Efficient-Large-Model/SANA-Video_2.0_5B_720p_4step)
- **Popularity:** 2 Hugging Face likes · 3,401 recent downloads · licence on record: apache-2.0

### SkyReels-V2 Diffusion-Forcing 1.3B (540P)

**neural-model** · by Skywork · 1.3B params · needs about 14.7 GB of memory (estimate) · runs on nvidia · licence: Skywork licence (not an OSI licence; read the licence file before commercial use) · released 2025-04 · maintained

- **What it does:** A small diffusion-forcing video model that does T2V and I2V and can extend a clip from the last frames of the previous segment, so very long clips (up to a minute) are possible. Card quotes about 14.7 GB peak at 540P, less with a smaller base frame count.
- **Good at:** The only small open model built for infinite-length extension; also has 1.3B I2V; async mode improves instruction following.
- **Weak at:** Quality below Wan2.2; the 14B siblings need 40-50 GB; the prompt enhancer needs 64 GB+; long clips drift.
- **Research note (no link, unverified):** Model card read directly: it recommends lowering base_num_frames to save VRAM and adding noise conditioning for smoother long clips. The SkyReels V2 14B variants are too large for 16 GB and are left out.
- **Links:** [Hugging Face](https://huggingface.co/Skywork/SkyReels-V2-DF-1.3B-540P) · [Paper](https://arxiv.org/abs/2504.13074)
- **Popularity:** 63 Hugging Face likes · 646 recent downloads · licence on record: other

### Sulphur-2 (community LTX-2.3 fine-tune)

**neural-model** · by SulphurAI (FusionCow, single maintainer) · 22B LTX-2.3 base (marketed as 9B effective); fp8mixed file 29 GB; GGUF builds exist params · needs about 12 GB of memory (estimate) · runs on nvidia, apple · licence: LTX-2 Community License (inherits the base; ships its own LICENSE.txt copy) · released 2026-05 · active

- **What it does:** A community fine-tune of LTX-2.3 trained on 125k+ curated clips that keeps T2V, I2V and the other LTX-2.3 modes and bundles a small GGUF prompt-enhancer LLM; it is marketed as 'uncensored' and became one of the most-liked LTX derivatives.
- **Good at:** Very active community with distill LoRAs, quantised GGUF and many workflows; works anywhere LTX-2.3 does; prompt enhancer runs in LM Studio.
- **Weak at:** Single-maintainer project; official inference code was still 'coming soon' and the enhancer refuses some prompts; full files are 29-46 GB so 16 GB users need GGUF; inherits the LTX revenue-capped licence.
- **What people say:** Hub threads show users stuck on ComfyUI setup, Ollama/Colab errors and a prompt enhancer that still refuses NSFW prompts; one reply says there are 'multiple criticisms' of the bundled workflow and recommends other workflows with Q6/Q8 GGUF.
- **Links:** [Hugging Face](https://huggingface.co/SulphurAI/Sulphur-2-base)
- **Family** (as declared on Hugging Face): quantized from [LTX-2.3](../generation-video-music-sound/text-to-video.md#ltx-23)
- **Discussion:** [1](https://huggingface.co/SulphurAI/Sulphur-2-base/discussions/10)
- **Popularity:** 2,219 Hugging Face likes · 73,015 recent downloads

### Wan 2.2 T2V A14B (GGUF Q4_K_M-Q8, two experts)

**neural-model** · by Alibaba Wan-AI · 27B MoE (14B active) params · needs about 22 GB of memory (estimate) · runs on nvidia, apple, amd · licence: Apache-2.0 · released 2025-07 · active

- **What it does:** Two-expert MoE video DiT (high-noise then low-noise) plus UMT5-XXL encoder; experts load one at a time.
- **Good at:** Strongest open prompt following and motion at 480p-720p; huge LoRA and ComfyUI ecosystem.
- **Weak at:** Slow; needs expert swapping to fit; 5s clips.
- **What people say:** Users ask what the high-noise and low-noise expert files do, and replies say the high-noise model sets layout and motion while the low-noise model refines detail, so both are needed. Several beginners report that the GGUF files do not show up in ComfyUI, and replies point to installing the ComfyUI-GGUF node and using its GGUF loader nodes.
- **Links:** [Hugging Face](https://huggingface.co/QuantStack/Wan2.2-T2V-A14B-GGUF) · [Repo](https://github.com/Wan-Video/Wan2.2)
- **Family** (as declared on Hugging Face): quantized from [Wan2.2 A14B (T2V and I2V)](../generation-video-music-sound/text-to-video.md#wan22-a14b-t2v-and-i2v)
- **Discussion:** [1](https://huggingface.co/QuantStack/Wan2.2-T2V-A14B-GGUF/discussions/2) · [2](https://huggingface.co/QuantStack/Wan2.2-T2V-A14B-GGUF/discussions/3) · [3](https://huggingface.co/QuantStack/Wan2.2-T2V-A14B-GGUF/discussions/1)
- **Popularity:** 19,133 GitHub stars · 328 Hugging Face likes · 561,210 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44717051) · [2](https://github.com/Wan-Video/Wan2.2/issues/69)

### Wan2.1 T2V-1.3B

**neural-model** · by Alibaba (Wan-AI) · 1.3B params · needs about 8 GB of memory (estimate) · runs on nvidia, apple, amd · licence: Apache-2.0 · released 2025-02 · maintained

- **What it does:** The small Wan2.1 model that made local text-to-video practical: 480p clips on about 8 GB of VRAM, plus the base for many distilled and streaming derivatives (Self-Forcing, CausVid, SkyReels-DF).
- **Good at:** Very low VRAM, fast, huge LoRA and accelerator ecosystem, still the base for real-time autoregressive distills.
- **Weak at:** Soft detail and simple motion compared with Wan2.2 and the new audio-video models; 480p; no audio.
- **What people say:** In the Wan2.2 issues some users say the 1.3B still looks better than the 5B in their tests, a sign it remains a practical baseline.
- **Links:** [Hugging Face](https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B) · [Repo](https://github.com/Wan-Video/Wan2.2)
- **Family** (as declared on Hugging Face): others here built on it: [StereoPilot](../generation-video-music-sound/2d-to-stereo-3d-video.md#stereopilot), [CLEAR (mask-free video subtitle removal)](../generation-video-music-sound/video-editing-inpainting-and-camera-re-direction.md#clear-mask-free-video-subtitle-removal)
- **Discussion:** [1](https://github.com/Wan-Video/Wan2.2/issues/32)
- **Popularity:** 19,133 GitHub stars · 697 Hugging Face likes · 88,743 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Wan2.1 is designed using the Flow Matching framework within the paradigm of mainstream Diffusion Transformers.” [source](https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B)
- **When to use it, from the project's page** (picked by a model, not rewritten): “This repository hosts our T2V-1.3B model, a versatile solution for video generation that is compatible with nearly all consumer-grade GPUs.” [source](https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B)
- **Discussions that name it:** [1](https://github.com/Wan-Video/Wan2.2/issues/69)

### Wan2.2 A14B (T2V and I2V)

**neural-model** · by Alibaba (Wan-AI) · 27B total, 14B active (two 14B experts) params · needs about 12 GB of memory (estimate) · runs on nvidia, apple, amd · licence: Apache-2.0 · released 2025-07 · active

- **What it does:** Two 14B experts (high-noise and low-noise) used at different denoising stages; GGUF Q4_K_M is about 9.7 GB per expert and the experts load one after the other, so a 12-16 GB card can run it.
- **Good at:** Best open-weights motion and photoreal look among the pre-audio generation; huge ecosystem (VACE, Animate, S2V, 4-step Lightning and LightX2V LoRAs, GGUF, Wan2GP).
- **Weak at:** Slow (tens of minutes per clip without distill LoRAs on 16 GB); no audio; 480-720p and short clips; 14B at 1280x704 does not fit 24 GB without offload.
- **What people say:** Hacker News praised the open release as an alternative to Veo 3 and pointed to Wan2GP for 6 GB cards; GitHub users report the 14B at 1280x704 does not fit 24 GB VRAM plus 32 GB RAM without offload. LightX2V 4-step LoRAs are the usual fix for speed.
- **Links:** [Hugging Face](https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B) · [Repo](https://github.com/Wan-Video/Wan2.2) · [Paper](https://arxiv.org/abs/2503.20314) · [Home](https://huggingface.co/QuantStack/Wan2.2-T2V-A14B-GGUF)
- **Family** (as declared on Hugging Face): others here built on it: [Wan2.2 T2V/I2V A14B (Q8_0 GGUF, two experts)](../runtimes-tooling-serving/local-diffusion-and-video-generation-runtimes-and-offload-stable-diffu.md#wan22-t2vi2v-a14b-q8_0-gguf-two-experts), [Wan2.2 VACE-Fun A14B](../generation-video-music-sound/video-editing-inpainting-and-camera-re-direction.md#wan22-vace-fun-a14b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44928997) · [2](https://github.com/Wan-Video/Wan2.2/issues/32)
- **Popularity:** 19,133 GitHub stars · 649 Hugging Face likes · 7,537 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Wan2.2 introduces Mixture-of-Experts (MoE) architecture into the video generation diffusion model.” [source](https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B)
- **When to use it, from the project's page** (picked by a model, not rewritten): “This repository contains our T2V-A14B model, which supports generating 5s videos at both 480P and 720P resolutions.” [source](https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B)
- **Discussions that name it:** [1](https://github.com/Wan-Video/Wan2.2/issues/69) · [2](https://github.com/Wan-Video/Wan2.2/issues/111)

### Wan2.2 TI2V-5B

**neural-model** · by Alibaba (Wan-AI) · 5B params · needs about 8 GB of memory (estimate) · runs on nvidia, apple, amd, browser · licence: Apache-2.0 · released 2025-07 · active

- **What it does:** A dense 5B text-and-image-to-video model with a high-compression VAE that makes 720p/24fps clips; one checkpoint does both T2V and I2V. GGUF Q4_K_M is only 3.4 GB.
- **Good at:** Runs on 8 GB-class cards with GGUF, many community accelerators (FastWan, Lightning, Turbo LoRAs), easy to fine-tune; permissive licence.
- **Weak at:** Visibly weaker detail and motion than the 14B A14B pair; the high-compression VAE is memory hungry at 720p.
- **What people say:** A well-known Wan2.2 issue calls the 5B a 'flop' with deformations and slow runs, while replies say it is the best 5B model and about as fast as Wan2.1-1.3B at higher resolution. Most users treat it as the low-VRAM entry point, and a community C#/WebAssembly port runs it entirely in the browser through WebGPU, streaming the weights into GPU buffers.
- **Links:** [Hugging Face](https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B) · [Repo](https://github.com/Wan-Video/Wan2.2) · [Paper](https://arxiv.org/abs/2503.20314) · [Home](https://huggingface.co/QuantStack/Wan2.2-TI2V-5B-GGUF)
- **Family** (as declared on Hugging Face): others here built on it: [Matrix-Game 3.0 / 4.0](../generation-video-music-sound/real-time-streaming-video-generation.md#matrix-game-30--40), [Wan2.2-Fun Control (5B and A14B)](../generation-video-music-sound/character-and-pose-driven-animation.md#wan22-fun-control-5b-and-a14b)
- **Discussion:** [1](https://github.com/Wan-Video/Wan2.2/issues/32) · [2](https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B/discussions/14)
- **Popularity:** 19,133 GitHub stars · 1,099 Hugging Face likes · 19,855 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Wan2.2 introduces Mixture-of-Experts (MoE) architecture into the video generation diffusion model.” “In Wan2.2, the A14B model series adopts a two-expert design tailored to the denoising process of diffusion models: a high-noise expert for the early stages, focusing on overall layout; and a low-noise expert for the later stages, refining video details.” [source](https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B)
- **When to use it, from the project's page** (picked by a model, not rewritten): “This model supports both text-to-video and image-to-video generation at 720P resolution with 24fps and can also run on consumer-grade graphics cards like 4090.” “This model supports both text-to-video and image-to-video generation at 720P resolution with 24fps and can runs on single consumer-grade GPU such as the 4090.” [source](https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44731318)

### Wan2GP (WanGP)

**tool-app** · by deepbeepmeep (community) · needs about 6 GB of memory (estimate) · runs on nvidia, amd, apple · licence: Free to run locally; source-available custom licence (GitHub shows no SPDX identifier) · released 2025-02 · active

- **What it does:** A Gradio app and model manager for 'GPU poor' video generation that wraps Wan 2.x, LTX-2.x, MiniMax H3, HunyuanVideo, LongCat, Kandinsky and more, with aggressive memory profiles (it claims 4-8 GB VRAM for many models).
- **Good at:** One install for dozens of video and audio models, VRAM-saving profiles and chunked decoding, quick support for new releases, LoRA and accelerator presets.
- **Weak at:** Heavy dependence on system RAM for the biggest models; frequent updates can break working setups; custom licence rather than OSI.
- **What people say:** Hacker News calls it the go-to tool for low-VRAM users, and its GitHub issues show regular post-update VRAM regressions that users report together.
- **Links:** [Repo](https://github.com/deepbeepmeep/WanGP)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44928997) · [2](https://github.com/deepbeepmeep/WanGP/issues/113)
- **Popularity:** 12,500 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49255492) · [2](https://news.ycombinator.com/item?id=46391162) · [3](https://news.ycombinator.com/item?id=44931082)

### Allegro

**neural-model** · by Rhymes AI · 2.8B DiT + 175M VAE (about 3B) params · needs about 9.3 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-10 · superseded

- **What it does:** Open text-to-video model that makes 6 s, 15 fps, 720x1280 clips; with sequential CPU offload the card quotes about 9.3 GB in bf16 (about 27.5 GB without offload).
- **Good at:** Apache licence and a small DiT; runs through Diffusers; output can be interpolated to 30 fps with EMA-VFI.
- **Weak at:** Offload makes it very slow; 100 sampling steps by default; overtaken by Wan2.x and LTX in motion quality and ecosystem.
- **Research note (no link, unverified):** Model card notes sequential offload saves memory but significantly increases inference time; Card read directly.
- **Links:** [Hugging Face](https://huggingface.co/rhymes-ai/Allegro)
- **Popularity:** 263 Hugging Face likes · 249 recent downloads · licence on record: apache-2.0

### CogVideoX-2B / 5B

**neural-model** · by Zhipu AI / Tsinghua (THUDM, zai-org) · 2B and 5B params · needs about 6 GB of memory (estimate) · runs on nvidia, apple, amd · licence: 2B Apache-2.0; 5B CogVideoX License (free for research, registration needed for commercial use) · released 2024-08 · superseded

- **What it does:** The first widely run open DiT text-to-video model on consumer GPUs: 6-second 720x480 clips; the 2B runs in a few GB with diffusers offload and the 5B needs 12-20 GB.
- **Good at:** Stable diffusers integration, tiny 2B variant, many fine-tunes and I2V/interpolation add-ons.
- **Weak at:** Short low-resolution clips with muddy motion by today's standards; superseded by Wan, Hunyuan and LTX.
- **What people say:** A GitHub thread shows a 3090 24 GB hitting out-of-memory with the demo until PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True is set (maintainers say the demo needs about 24 GB without offload).
- **Links:** [Hugging Face](https://huggingface.co/zai-org/CogVideoX-5b) · [Repo](https://github.com/zai-org/CogVideo) · [Paper](https://arxiv.org/abs/2408.06072)
- **Family** (as declared on Hugging Face): others here built on it: [ConsisID](../generation-video-music-sound/subject-and-identity-preserving-video-generation.md#consisid)
- **Discussion:** [1](https://github.com/zai-org/CogVideo/issues/92)
- **Popularity:** 13,245 GitHub stars · 709 Hugging Face likes · 6,341 recent downloads · licence on record: other

### LTX-Video 0.9.x (2B and 13B)

**neural-model** · by Lightricks · 2B and 13B params · needs about 8 GB of memory (estimate) · runs on nvidia, apple · licence: LTX Video open-weights licences (custom, per-version; see model card) · released 2024-10 · superseded

- **What it does:** The first real-time-class open video diffusion model: 2B and 13B text and image-to-video with distilled builds that make a 5 s clip in seconds on a 4090.
- **Good at:** Very fast, small 2B model, strong ComfyUI nodes, kept alive by TeaCache-style and FP8 community work.
- **Weak at:** Quality below Wan and LTX-2.x, silent output, superseded by LTX-2.
- **What people say:** At the 13B launch Hacker News users asked if an 8 GB 3070 can run it and were told to try with offload or a quantised build; hardware tolerance was the main talking point.
- **Links:** [Hugging Face](https://huggingface.co/Lightricks/LTX-Video) · [Repo](https://github.com/Lightricks/LTX-Video)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43944974)
- **Popularity:** 11,587 GitHub stars · 2,427 Hugging Face likes · 1,559,453 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “LTX-Video is the first DiT-based video generation model capable of generating high-quality videos in real-time.” [source](https://huggingface.co/Lightricks/LTX-Video)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The model works on resolutions that are divisible by 32 and number of frames that are divisible by 8 + 1 (e.g. 257).” [source](https://huggingface.co/Lightricks/LTX-Video)

### Mochi 1 preview

**neural-model** · by Genmo · 10B params · needs about 12 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2024-10 · superseded

- **What it does:** A 10B asymmetric diffusion transformer for 480p text-to-video with strong prompt following; community fp8 and GGUF builds trim it to roughly 12 GB.
- **Good at:** Good prompt adherence and motion for 2024, Apache licence.
- **Weak at:** Needs a large GPU or aggressive quantisation, 480p only, no image-to-video in the preview, effectively replaced by Wan2.2 and HunyuanVideo-1.5.
- **What people say:** A user asking whether a 48 GB M3 Max MacBook can run it was told no and then hit a wall porting it to Metal, which sums up the hardware gap at release.
- **Links:** [Hugging Face](https://huggingface.co/genmo/mochi-1-preview) · [Repo](https://github.com/genmoai/mochi)
- **Discussion:** [1](https://github.com/genmoai/mochi/issues/71)
- **Popularity:** 3,772 GitHub stars · 1,377 Hugging Face likes · 68,672 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Mochi 1 represents a significant advancement in open-source video generation, featuring a 10 billion parameter diffusion model built on our novel Asymmetric Diffusion Transformer (AsymmDiT) architecture.” “An AsymmDiT efficiently processes user prompts alongside compressed video tokens by streamlining text processing and focusing neural network capacity on visual reasoning.” “AsymmDiT jointly attends to text and visual tokens with multi-modal self-attention and learns separate MLP layers for each modality, similar to Stable Diffusion 3.” [source](https://github.com/genmoai/mochi)

### Mochi 1 preview (10B, bf16 with offload)

**neural-model** · by Genmo · 10B params · needs about 24 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-10 · stale

- **What it does:** Asymmetric DiT; ComfyUI/diffusers run it around 20-24 GB with T5 offload and tiled VAE.
- **Good at:** Fluid motion, permissive licence.
- **Weak at:** 480p only; superseded by Wan and Hunyuan.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/genmo/mochi-1-preview) · [Repo](https://github.com/genmoai/mochi)
- **Popularity:** 3,772 GitHub stars · 1,377 Hugging Face likes · 68,672 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Mochi 1 represents a significant advancement in open-source video generation, featuring a 10 billion parameter diffusion model built on our novel Asymmetric Diffusion Transformer (AsymmDiT) architecture.” [source](https://github.com/genmoai/mochi)

### ModelScope text-to-video 1.7B and Zeroscope v2

**neural-model** · by ModelScope (Alibaba DAMO) / cerspense · 1.7B params · needs about 4 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: CC-BY-NC-4.0 (both ModelScope and Zeroscope: non-commercial) · released 2023-03 · superseded

- **What it does:** The 2023 pioneers of local text-to-video: a 1.7B UNet that makes 2-second 256-576p clips, and the Zeroscope upscale/fine-tune built on it.
- **Good at:** Runs in 4-8 GB, historical baseline, tiny enough for experimentation and teaching.
- **Weak at:** Obviously dated: watermarks in training data, flickery short clips, non-commercial licence on the original.
- **Research note (no link, unverified):** Mentioned today mainly as the historical starting point; practitioners recommend Wan2.1-1.3B or LTX instead.
- **Links:** [Hugging Face](https://huggingface.co/ali-vilab/text-to-video-ms-1.7b)
- **Popularity:** 706 Hugging Face likes · 4,047 recent downloads · licence on record: cc-by-nc-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The diffusion model adopts a UNet3D structure, and implements video generation through the iterative denoising process from the pure Gaussian noise video.” [source](https://huggingface.co/ali-vilab/text-to-video-ms-1.7b)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Currently, it only supports English input.” [source](https://huggingface.co/ali-vilab/text-to-video-ms-1.7b)

### Pyramid Flow (SD3 and miniFLUX)

**neural-model** · by community (Peking University / Kuaishou / Beijing University of Posts and Telecommunications authors) · not stated on card params · needs about 25 GB of memory (estimate) · runs on nvidia · licence: Stability AI Community licence (card tag stabilityai-ai-community) · released 2024-10 · superseded

- **What it does:** Autoregressive flow-matching video generator that does T2V and I2V, up to 10 s at 768p/24 fps (5 s at 384p); a miniFLUX variant gives 1024p images and 384p video.
- **Good at:** Long clips from a training-efficient design; bf16 with VAE tiling and sequential CPU offload keeps memory low.
- **Weak at:** fp16 is not supported; VRAM is not documented; the author moved the backbone from SD3 to mini FLUX to fix human structure problems; superseded by Wan and LTX.
- **Research note (no link, unverified):** Card read directly; it carries a note that the SD3 variant had weak human structure, which is why miniFLUX was added.
- **Links:** [Hugging Face](https://huggingface.co/rain1011/pyramid-flow-sd3)
- **Family** (as declared on Hugging Face): fine-tuned from [stabilityai/stable-diffusion-3-medium](https://huggingface.co/stabilityai/stable-diffusion-3-medium)
- **Popularity:** 838 Hugging Face likes · licence on record: other

## Where to watch

- r/StableDiffusion and r/comfyui
- r/LocalLLaMA
- github.com/deepbeepmeep/WanGP releases
- Comfy-Org blog and workflow_templates
- huggingface.co/Lightricks, Wan-AI, MiniMaxAI, tencent, kandinskylab, QuantStack, unsloth, city96, Kijai
- banodoco Discord knowledge base
- MAGI-1 24B distill fp8 (borderline)
