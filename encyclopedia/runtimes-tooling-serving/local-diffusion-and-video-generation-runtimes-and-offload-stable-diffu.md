# Local diffusion and video-generation runtimes and offload (stable-diffusion.cpp, mflux, Nunchaku, Wan2GP, ComfyUI offload)

*Family: [Runtimes, tooling & serving](README.md) · 15 entries · maturity: moving-fast · researched 2026-12-02*

Run image and video diffusion models on consumer GPUs or Macs by quantising, offloading or streaming weights so models bigger than VRAM still work.

**Uses:** generate images with 12-20B models on 8-16 GB GPUs; run video models such as Wan and LTX on low VRAM; Apple-silicon native image generation; C++ or Vulkan diffusion without Python

## State of play

ComfyUI is the common host: it manages VRAM and RAM automatically and streams weights, with GGUF and 4-bit SVDQuant (Nunchaku) loaders as add-ons. WanGP aims at video generation for the 'GPU poor', stable-diffusion.cpp offers a dependency-free C++ stack on CUDA, Vulkan, Metal and CPU, and mflux does MLX-native generation on Macs. Diffusers provides the library-level offload ladder from model offload to group offload to disk, and DiffSynth-Studio moves parameters between disk, RAM and VRAM. Open problems are crashes and memory spikes after updates, LoRA slowdowns, 4-bit checkpoints lagging behind each new base model, and a split of effort between GGUF and native quantised formats.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ComfyUI (memory management and offload)](#comfyui-memory-management-and-offload) | tool-app | 4 GB | ≤16 GB | nvidia, amd, apple, cpu, npu | GPL-3.0 | active |
| [ComfyUI-GGUF](#comfyui-gguf) | library | 6 GB | ≤16 GB | nvidia, amd, apple | Apache-2.0 | maintained |
| [DiffSynth-Studio](#diffsynth-studio) | library | 4 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [Diffusers offload and quantisation tools](#diffusers-offload-and-quantisation-tools) | library | 8 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 | active |
| [Draw Things](#draw-things) | tool-app | 6 GB | ≤16 GB | apple, phone | freeware app; page does not say whether it is open source; optional paid cloud tier | active |
| [FLUX.2-dev (Q4_K_M GGUF)](#flux2-dev-q4_k_m-gguf) | neural-model | 24 GB | 32 GB class | nvidia, apple, amd | FLUX non-commercial | active |
| [LTX-2.3 22B (UD-Q4_K_M GGUF)](#ltx-23-22b-ud-q4_k_m-gguf) | neural-model | 24 GB | 32 GB class | nvidia, apple | LTX community licence | active |
| [mflux](#mflux) | library | 8 GB | ≤16 GB | apple | MIT (model weights keep their own terms; one listed model is non-commercial) | active |
| [Nunchaku (SVDQuant 4-bit)](#nunchaku-svdquant-4-bit) | library | 4 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [Qwen-Image 20B (Q8_0 GGUF)](#qwen-image-20b-q8_0-gguf) | neural-model | 24 GB | 32 GB class | nvidia, apple, amd | Apache-2.0 | active |
| [stable-diffusion.cpp](#stable-diffusioncpp) | library | 4 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | active |
| [Wan2.2 T2V/I2V A14B (Q8_0 GGUF, two experts)](#wan22-t2vi2v-a14b-q8_0-gguf-two-experts) | neural-model | 22 GB | 32 GB class | nvidia, apple | Apache-2.0 | active |
| [WanGP (Wan2GP)](#wangp-wan2gp) | tool-app | 8 GB | ≤16 GB | nvidia, amd | free to use locally; GitHub reports the licence as unrecognised, see the repo LICENSE | active |
| [FramePack](#framepack) | tool-app | 6 GB | ≤16 GB | nvidia | Apache-2.0 | stale |
| [Stable Diffusion WebUI Forge](#stable-diffusion-webui-forge) | tool-app | 4 GB | ≤16 GB | nvidia | AGPL-3.0 | stale |

## Entries

### ComfyUI (memory management and offload)

**tool-app** · by Comfy Org · needs about 4 GB of memory (estimate) · runs on nvidia, amd, apple, cpu, npu · licence: GPL-3.0 · released 2023-01 · active

- **What it does:** Node-graph diffusion app with automatic VRAM and RAM management, model offloading and asynchronous weight streaming; its README claims large models can run on about 4 GB VRAM plus 8 GB RAM.
- **Good at:** Widest model and hardware support (NVIDIA, AMD ROCm, Intel Arc, Apple silicon, Ascend); huge custom-node ecosystem.
- **Weak at:** Custom nodes frequently cause breakage; the README advises removing performance flags if things get worse; GGUF is recommended against in favour of native quantised formats.
- **What people say:** The README itself pushes native int8 and similar formats over GGUF for speed; GGUF node users on AMD have reported very slow per-step speeds.
- **Links:** [Repo](https://github.com/Comfy-Org/ComfyUI)
- **Discussion:** [1](https://github.com/city96/ComfyUI-GGUF/issues/48)
- **Popularity:** 149,701 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50712262)

### ComfyUI-GGUF

**library** · by community (city96) · needs about 6 GB of memory (estimate) · runs on nvidia, amd, apple · licence: Apache-2.0 · released 2024-08 · maintained

- **What it does:** Custom nodes that load GGUF-quantised Flux, SD3.5 and T5 text-encoder files into native ComfyUI workflows so large transformer models fit smaller GPUs.
- **Good at:** Low-bit variable-rate quants of DiT models on low-end GPUs.
- **Weak at:** Described as WIP with experimental LoRA support; cannot quantise conv-heavy UNets; last pushed January 2026; some users see slow speeds on AMD.
- **What people say:** Issue threads cover slow steps on AMD, text-encoder loader errors for Qwen Image Edit and requests to support newer LTX and Gemma text encoders.
- **Links:** [Repo](https://github.com/city96/ComfyUI-GGUF)
- **Discussion:** [1](https://github.com/city96/ComfyUI-GGUF/issues/48)
- **Popularity:** 4,308 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49252931) · [2](https://github.com/city96/ComfyUI-GGUF/pull/63)

### DiffSynth-Studio

**library** · by ModelScope community · needs about 4 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2023-12 · active

- **What it does:** Engine for inference and training of image, video and audio diffusion models with a VRAM manager that moves parameters between disk, RAM and VRAM, plus NF4 and INT8 quantisation; covers FLUX, Qwen-Image, Z-Image, Wan, LTX and ACE-Step.
- **Good at:** Layer-level disk offload and training support on low-VRAM cards; fast model coverage.
- **Weak at:** Small core team so issue replies may be slow; models download from ModelScope by default.
- **Research note (no link, unverified):** Project's own examples claim a 3.5-bit image model on about 4 GB VRAM; the research did not verify that or read user threads.
- **Links:** [Repo](https://github.com/modelscope/DiffSynth-Studio)
- **Popularity:** 13,461 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “VRAM Management: Dynamically schedules model parameters across disk, memory, and VRAM, allowing consumer-grade GPUs with low VRAM to run inference with large models.” [source](https://github.com/modelscope/DiffSynth-Studio)
- **Discussions that name it:** [1](https://github.com/modelscope/DiffSynth-Studio/issues/333)

### Diffusers offload and quantisation tools

**library** · by Hugging Face · needs about 8 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 · released 2022-05 · active

- **What it does:** Library-level memory ladder: model CPU offload, sequential CPU offload (very slow), group offload with CUDA streams and optional disk offload, VAE slicing and tiling, layerwise fp8 casting and quantisation backends.
- **Good at:** Reliable, documented building blocks that most other tools reuse.
- **Weak at:** Sequential offload is extremely slow; group offload needs about twice the model size in RAM with streams; some VAEs (Wan) do not support tiling or slicing.
- **Research note (no link, unverified):** The docs themselves call plain CPU offload extremely slow and often impractical, which is why people turn to quantised checkpoints.
- **Links:** [Repo](https://github.com/huggingface/diffusers) · [Home](https://huggingface.co/docs/diffusers/optimization/memory)
- **Popularity:** 35,002 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/huggingface/diffusers/pull/9213)

### Draw Things

**tool-app** · by Draw Things · needs about 6 GB of memory (estimate) · runs on apple, phone · licence: freeware app; page does not say whether it is open source; optional paid cloud tier · released 2023 · active

- **What it does:** Free image and image-to-video generation app for iPhone, iPad and Mac with infinite canvas, style transfer and local LoRA training; listed in the Hugging Face local apps menu.
- **Good at:** Best polished on-device Apple app for image generation.
- **Weak at:** Closed licence status unclear; Apple-only.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://drawthings.ai/)

### FLUX.2-dev (Q4_K_M GGUF)

**neural-model** · by Black Forest Labs · 32B params · needs about 24 GB of memory (estimate) · runs on nvidia, apple, amd · licence: FLUX non-commercial · released 2025-12 · active

- **What it does:** 32B image generation/editing transformer; Q4_K_M GGUF is 20.0 GB, run via ComfyUI-GGUF or stable-diffusion.cpp with the text encoder offloaded.
- **Good at:** Top open image quality that fits 24 GB with offload.
- **Weak at:** Slow; text encoder adds memory; non-commercial licence.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/FLUX.2-dev-GGUF)
- **Family** (as declared on Hugging Face): quantized from [FLUX.2 \[dev\] (Q4_K_M GGUF)](../generation-image-3d-animation/text-to-image-general.md#flux2-dev-q4_k_m-gguf)
- **Popularity:** 96 Hugging Face likes · 106,303 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “FLUX.2 \[dev\] is a 32 billion parameter rectified flow transformer capable of generating, editing and combining images based on text instructions.” [source](https://huggingface.co/unsloth/FLUX.2-dev-GGUF)

### LTX-2.3 22B (UD-Q4_K_M GGUF)

**neural-model** · by Lightricks · 22B params · needs about 24 GB of memory (estimate) · runs on nvidia, apple · licence: LTX community licence · released 2026-03 · active

- **What it does:** Audio-video generation transformer; UD-Q4_K_M GGUF is 16.5 GB, plus text encoder and VAE. The fp8 build is 29 GB and misses this band.
- **Good at:** Joint audio and video clips on 24 GB.
- **Weak at:** Needs quantised build; high-res runs need offload.
- **What people say:** Users ask what changed when the UD GGUF dev builds were re-uploaded, and one thread reports glitch frames and overexposed skin texture in the UD dev output at high frame counts. Others ask whether the GGUF can do image-to-video and share ComfyUI workflows.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/LTX-2.3-GGUF)
- **Family** (as declared on Hugging Face): quantized from [LTX-2.3](../generation-video-music-sound/text-to-video.md#ltx-23)
- **Discussion:** [1](https://huggingface.co/unsloth/LTX-2.3-GGUF/discussions/16) · [2](https://huggingface.co/unsloth/LTX-2.3-GGUF/discussions/7) · [3](https://huggingface.co/unsloth/LTX-2.3-GGUF/discussions/8)
- **Popularity:** 597 Hugging Face likes · 560,555 recent downloads · licence on record: other

### mflux

**library** · by community (Filip Strand; now mflux-community) · 0.4B to 20B image models params · needs about 8 GB of memory (estimate) · runs on apple · licence: MIT (model weights keep their own terms; one listed model is non-commercial) · released 2024-08 · active

- **What it does:** MLX-native generation and editing on Apple silicon for FLUX, Z-Image, Qwen Image, FIBO and many newer image models, with quantisation flags like -q 8, LoRA and ControlNet support.
- **Good at:** Best Mac-native image generation CLI and library with fast support for new models.
- **Weak at:** Mac-focused (NVIDIA only briefly mentioned); some models are inference-only without LoRA training.
- **What people say:** A mid-2026 thread asked if the project was abandoned; the answer was that it was transferred from the author's personal account to a community organisation. Another thread suggests defaulting to pre-quantised models.
- **Links:** [Repo](https://github.com/mflux-community/mflux)
- **Discussion:** [1](https://github.com/mflux-community/mflux/issues/477) · [2](https://github.com/mflux-community/mflux/issues/845)
- **Popularity:** 2,666 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49775991) · [2](https://news.ycombinator.com/item?id=50042756)

### Nunchaku (SVDQuant 4-bit)

**library** · by Nunchaku team (MIT Han Lab alumni) · 12-20B image models params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-11 · active

- **What it does:** 4-bit inference engine for diffusion transformers implementing SVDQuant, with ComfyUI nodes and LoRA support; covers FLUX.1 variants, Qwen-Image and Edit, SANA and Z-Image-Turbo, with NVFP4 on RTX 50-series and INT4 on older cards.
- **Good at:** Fits a 12B-class image model on a 16 GB laptop-class GPU without CPU offload; layer-wise offload lets FLUX run in a few GiB.
- **Weak at:** NVIDIA-only; needs matching wheels and CUDA versions; each new base model waits for a quantised release.
- **What people say:** Recent tracker items include a Windows wheel for CUDA 13, a ComfyUI installer failing on a missing CUDA field, and a request for SVDQuant of the newest Qwen-Image release.
- **Links:** [Repo](https://github.com/nunchux-ai/nunchaku) · [Paper](https://arxiv.org/abs/2411.05007)
- **Discussion:** [1](https://github.com/nunchux-ai/nunchaku/issues/954) · [2](https://github.com/nunchux-ai/nunchaku/issues/953)
- **Popularity:** 3,972 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44795945) · [2](https://github.com/nunchux-ai/nunchaku/issues/583)

### Qwen-Image 20B (Q8_0 GGUF)

**neural-model** · by Qwen · 20B params · needs about 24 GB of memory (estimate) · runs on nvidia, apple, amd · licence: Apache-2.0 · released 2025-12 · active

- **What it does:** 20B image diffusion transformer; Q8_0 GGUF is 22.4 GB (Q4 and Nunchaku SVDQuant fit under 16 GB).
- **Good at:** Accurate in-image text rendering at near-lossless quality.
- **Weak at:** Q8 needs a 24 GB card; smaller quants trade quality.
- **What people say:** One commenter finds this model has much better prompt understanding than a smaller model, but its images look unnaturally smooth, so they prefer that smaller model as a refiner after it.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Qwen-Image-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen-Image (original / 2512)](../generation-image-3d-animation/text-to-image-general.md#qwen-image-original--2512)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46175068)
- **Popularity:** 37 Hugging Face likes · 188,278 recent downloads · licence on record: apache-2.0

### stable-diffusion.cpp

**library** · by community (leejet) · needs about 4 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2023-08 · active

- **What it does:** Pure C/C++ diffusion inference on ggml for SD1.x to SD3.5, SDXL, FLUX.1 and FLUX.2, Qwen Image, Z-Image and video models like Wan2.x, LTX and HunyuanVideo 1.5; CUDA, Vulkan, Metal, OpenCL, SYCL and CPU backends with VAE tiling, flash attention and .gguf weights.
- **Good at:** No Python stack; runs on whatever GPU Vulkan sees; many apps (llama-swap, KoboldCpp, Lemonade) embed it.
- **Weak at:** README warns API and command-line options change often; ROCm is not listed; memory guidance lives in separate docs.
- **What people say:** Its busiest threads ask for Flux support, direct conv2d in ggml and CUDA problems; downstream apps treat it as the standard C++ diffusion backend.
- **Links:** [Repo](https://github.com/leejet/stable-diffusion.cpp)
- **Discussion:** [1](https://github.com/leejet/stable-diffusion.cpp/issues/323)
- **Popularity:** 8,182 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49777445) · [2](https://news.ycombinator.com/item?id=49274143) · [3](https://news.ycombinator.com/item?id=50406493)

### Wan2.2 T2V/I2V A14B (Q8_0 GGUF, two experts)

**neural-model** · by Wan-AI / QuantStack · 14B x2 MoE experts params · needs about 22 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2025-07 · active

- **What it does:** Video model with high-noise and low-noise 14B experts; each Q8_0 GGUF is 15.4 GB, swapped in turn, plus T5 and VAE.
- **Good at:** Open video at high quality on 24 GB via offload (ComfyUI, Wan2GP).
- **Weak at:** Slow; expert swapping needs system RAM.
- **What people say:** Users ask what the high-noise and low-noise expert files do, and replies say the high-noise model sets layout and motion while the low-noise model refines detail, so both are needed. Several beginners report that the GGUF files do not show up in ComfyUI, and replies point to installing the ComfyUI-GGUF node and using its GGUF loader nodes.
- **Links:** [Hugging Face](https://huggingface.co/QuantStack/Wan2.2-T2V-A14B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Wan2.2 A14B (T2V and I2V)](../generation-video-music-sound/text-to-video.md#wan22-a14b-t2v-and-i2v)
- **Discussion:** [1](https://huggingface.co/QuantStack/Wan2.2-T2V-A14B-GGUF/discussions/2) · [2](https://huggingface.co/QuantStack/Wan2.2-T2V-A14B-GGUF/discussions/1) · [3](https://huggingface.co/QuantStack/Wan2.2-T2V-A14B-GGUF/discussions/3)
- **Popularity:** 328 Hugging Face likes · 561,210 recent downloads · licence on record: apache-2.0

### WanGP (Wan2GP)

**tool-app** · by community (DeepBeepMeep) · needs about 8 GB of memory (estimate) · runs on nvidia, amd · licence: free to use locally; GitHub reports the licence as unrecognised, see the repo LICENSE · released 2025-02 · active

- **What it does:** Browser app for video, image, audio, TTS and 3D generation for 'GPU poor' users: Wan 2.1 and 2.2, LTX, Hunyuan, Qwen Image, Flux and many more, with aggressive offload; some models run in about 4 GB VRAM and 8 GB is enough to start.
- **Good at:** Longest practical video generation on 8 GB cards through chunking and sliding windows; very fast support for new models.
- **Weak at:** Some features Windows-only; LoRAs slow generation; some workflows need a whole video in RAM and a few models want tens of GB of RAM.
- **What people say:** A well-known thread describes random Python crashes and 20-40 minute PC freezes with big memory spikes after one update (traced to a UI sound feature); another long thread is a VRAM error after an update.
- **Links:** [Repo](https://github.com/deepbeepmeep/WanGP)
- **Discussion:** [1](https://github.com/deepbeepmeep/WanGP/issues/743) · [2](https://github.com/deepbeepmeep/WanGP/issues/113)
- **Popularity:** 12,500 GitHub stars
- **Discussions that name it:** [1](https://github.com/deepbeepmeep/WanGP/pull/107)

### FramePack

**tool-app** · by lllyasviel · 13B video model params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-04 · stale

- **What it does:** Next-frame-section video diffusion with a compressed constant-length context, so generation memory does not grow with video length; desktop app needing at least 6 GB of GPU memory.
- **Good at:** Long video on laptop-class GPUs.
- **Weak at:** NVIDIA RTX 30/40/50 only; TeaCache and sage attention change results; the newest news item is from July 2025 and 470 issues are open.
- **Research note (no link, unverified):** The author warns that look-alike sites with FramePack-like names are spam or fake; the research read no user threads.
- **Links:** [Repo](https://github.com/lllyasviel/FramePack)
- **Popularity:** 17,413 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “FramePack is a next-frame (next-frame-section) prediction neural network structure that generates videos progressively.” “FramePack compresses input contexts to a constant length so that the generation workload is invariant to video length.” [source](https://github.com/lllyasviel/FramePack)
- **Discussions that name it:** [1](https://github.com/lllyasviel/FramePack/issues/151) · [2](https://news.ycombinator.com/item?id=44018960)

### Stable Diffusion WebUI Forge

**tool-app** · by lllyasviel · needs about 4 GB of memory (estimate) · runs on nvidia · licence: AGPL-3.0 · released 2024-01 · stale

- **What it does:** Optimised fork of the AUTOMATIC1111 web UI that added low-VRAM memory management and early Flux support.
- **Good at:** Was the easy low-VRAM way to run Flux before ComfyUI quantisation matured.
- **Weak at:** Last push in July 2025 per GitHub metadata, so newer models are not supported.
- **Research note (no link, unverified):** The research read no thread; GitHub metadata shows activity stopped mid-2025.
- **Links:** [Repo](https://github.com/lllyasviel/stable-diffusion-webui-forge)
- **Popularity:** 13,169 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42777476) · [2](https://news.ycombinator.com/item?id=39577488) · [3](https://news.ycombinator.com/item?id=42938403) · [4](https://github.com/lllyasviel/stable-diffusion-webui-forge/issues/1712) · [5](https://github.com/lllyasviel/stable-diffusion-webui-forge/issues/2601)

## Where to watch

- Comfy-Org/ComfyUI
- deepbeepmeep/WanGP
- nunchux-ai/nunchaku
- leejet/stable-diffusion.cpp
- mflux-community/mflux
- r/StableDiffusion
- r/comfyui
- r/LocalLLaMA
