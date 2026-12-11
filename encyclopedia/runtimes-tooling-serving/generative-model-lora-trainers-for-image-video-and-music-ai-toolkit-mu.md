# Generative-model LoRA trainers for image, video and music (ai-toolkit, musubi-tuner, diffusion-pipe, stable-audio-tools)

*Family: [Runtimes, tooling & serving](README.md) · 13 entries · maturity: moving-fast · researched 2026-12-02*

Fine-tune a small adapter (LoRA) on a few images, clips or songs so an open image, video or music model learns a style, character or voice.

**Uses:** Style or character LoRAs for FLUX, Qwen-Image, Z-Image and SDXL; Video LoRAs for Wan, HunyuanVideo, LTX and FramePack; Music LoRAs for ACE-Step; Fine-tuning Stable Audio Open on a private sound library

## State of play

A handful of community trainers carry the field: ostris ai-toolkit (web UI, widest model list), kohya's musubi-tuner (video and newer image models, stated 12 GB for images and 24 GB for video) and sd-scripts (SD, SDXL, FLUX, Lumina), tdrussell's diffusion-pipe (pipeline-parallel for models too big for one card), OneTrainer, SimpleTuner and Hugging Face finetrainers. Block swapping, FP8 or int8 quantization and cached latents are what make 12 to 24 GB cards workable. Audio is thinner: stable-audio-tools is the Stability reference but shows signs of age, while ACE-Step 1.5 and DiffSynth-Studio ship their own LoRA paths for music. Common complaints are RAM spikes while caching text embeddings, installs breaking on new Python versions, and new model support arriving before it is stable.

## What's still missing

Honest per-model VRAM tables are rare; most trainers say 'enough VRAM' or give figures only in changelogs. Open music and sound LoRA tooling is thin compared with image and video.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ACE-Step 1.5 (music model with LoRA training)](#ace-step-15-music-model-with-lora-training) | neural-model | 4 GB | ≤16 GB | nvidia, amd, apple | MIT | active |
| [ai-toolkit](#ai-toolkit) | library | 24 GB | 32 GB class | nvidia | MIT | active |
| [ai-toolkit FLUX.1-dev LoRA training (24 GB)](#ai-toolkit-flux1-dev-lora-training-24-gb) | tool-app | 24 GB | 32 GB class | nvidia | MIT | active |
| [DiffSynth-Studio](#diffsynth-studio) | library | ? | ? | nvidia | Apache-2.0 | active |
| [diffusion-pipe](#diffusion-pipe) | library | ? | ? | nvidia | GPL-3.0 | active |
| [finetrainers](#finetrainers) | library | 5 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [musubi-tuner](#musubi-tuner) | library | 12 GB | ≤16 GB | nvidia | Apache-2.0 (code under hunyuan_model follows upstream licences) | active |
| [musubi-tuner Wan2.2 14B LoRA (block swap)](#musubi-tuner-wan22-14b-lora-block-swap) | tool-app | 24 GB | 32 GB class | nvidia | Apache-2.0 | active |
| [OneTrainer](#onetrainer) | tool-app | ? | ? | nvidia | AGPL-3.0 | maintained |
| [sd-scripts](#sd-scripts) | library | 6.5 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [SimpleTuner](#simpletuner) | library | 12 GB | ≤16 GB | nvidia, amd, apple | AGPL-3.0 (model licences vary; some non-commercial) | active |
| [stable-audio-tools](#stable-audio-tools) | library | ? | ? | nvidia, cpu | MIT | maintained |
| [LTX-Video-Trainer](#ltx-video-trainer) | library | ? | ? | nvidia | Apache-2.0 | superseded |

## Entries

### ACE-Step 1.5 (music model with LoRA training)

**neural-model** · by ACE-Step · 2B turbo DiT to 4B XL DiT params · needs about 4 GB of memory (estimate) · runs on nvidia, amd, apple · licence: MIT · released 2026-04 · active

- **What it does:** A local text-to-music model with covers, repainting and stem separation, and a Gradio one-click annotate-and-train LoRA flow; the README cites 8 songs in about an hour on a 3090 with 12 GB of VRAM.
- **Good at:** Runs under 4 GB with offload and quantization; trainable by hobbyists on a single card.
- **Weak at:** XL (4B) models want at least 12 GB with offload and quantization, or 20 GB without.
- **What people say:** Praised as easy to run locally because it has only about 1.5B parameters. One user found the repaint feature hard to control, while another recommends separating tags from lyrics in the prompt. A pull request reports the 5Hz language-model stage was too heavy for an older Quadro P1000 and was offloaded to an external model.
- **Links:** [Repo](https://github.com/ace-step/ACE-Step-1.5)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50641138) · [2](https://news.ycombinator.com/item?id=47051106) · [3](https://news.ycombinator.com/item?id=46948484) · [4](https://github.com/ACE-Music/ACE-Step-1.5/pull/808)
- **Popularity:** 15,425 GitHub stars · licence on record: MIT

### ai-toolkit

**library** · by Ostris · needs about 24 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2024 · active

- **What it does:** LoRA and fine-tune trainer for a very wide model list (FLUX, Qwen-Image, SDXL, Z-Image, Chroma, Wan, LTX, ACE-Step, YuE2) with a web UI at port 8675 and CLI configs.
- **Good at:** One tool for image, edit, video and audio models with a job-monitoring UI; adds new models quickly.
- **Weak at:** No VRAM figures in the README (the example config is named for 24 GB); pinned requirements have failed on Python 3.13; some model and optimizer paths are rough.
- **What people say:** Open issues include an out-of-memory and RAM spike while caching text embeddings for Wan 2.1 14B on a 16 GB GPU, a clean install failing on newer Python, and the web UI rejecting SD 1.5.
- **Links:** [Repo](https://github.com/ostris/ai-toolkit)
- **Discussion:** [1](https://github.com/ostris/ai-toolkit/issues/1106) · [2](https://github.com/ostris/ai-toolkit/issues/1087) · [3](https://github.com/ostris/ai-toolkit/issues/1092)
- **Popularity:** 12,762 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “AI Toolkit is an easy to use all in one training suite for diffusion models.” [source](https://github.com/ostris/ai-toolkit)
- **Discussions that name it:** [1](https://github.com/ostris/ai-toolkit/issues/701) · [2](https://github.com/ostris/ai-toolkit/issues/953) · [3](https://github.com/ostris/ai-toolkit/issues/73) · [4](https://github.com/ostris/ai-toolkit/issues/108) · [5](https://github.com/ostris/ai-toolkit/issues/612)

### ai-toolkit FLUX.1-dev LoRA training (24 GB)

**tool-app** · by ostris · 12B base params · needs about 24 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2024-08 · active

- **What it does:** Trainer for LoRAs on FLUX.1-dev with quantised base; commonly run on a single 24 GB GPU. Figure from general knowledge, not verified here.
- **Good at:** Character and style LoRAs for FLUX on a consumer card.
- **Weak at:** Nvidia only; 24 GB is near the floor.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/ostris/ai-toolkit) · [Home](https://replicate.com/ostris/flux-dev-lora-trainer/readme)
- **Popularity:** 12,762 GitHub stars · licence on record: MIT

### DiffSynth-Studio

**library** · by ModelScope · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2023 · active

- **What it does:** A diffusion engine with inference and training for FLUX, Qwen-Image, Z-Image, Wan, LTX-2, ACE-Step and YuE2, with disk, CPU and VRAM offload scheduling plus NF4 and INT8 quantization.
- **Good at:** Running and training big models on consumer cards through layer-level offload; covers music models as well as image and video.
- **Weak at:** Very large issue backlog; documentation is spread over many model pages.
- **Links:** [Repo](https://github.com/modelscope/DiffSynth-Studio)
- **Popularity:** 13,461 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “VRAM Management: Dynamically schedules model parameters across disk, memory, and VRAM, allowing consumer-grade GPUs with low VRAM to run inference with large models.” [source](https://github.com/modelscope/DiffSynth-Studio)
- **Discussions that name it:** [1](https://github.com/modelscope/DiffSynth-Studio/issues/333) · [2](https://github.com/modelscope/DiffSynth-Studio/issues/1557)

### diffusion-pipe

**library** · by community (tdrussell) · memory need unknown · runs on nvidia · licence: GPL-3.0 · released 2024 · active

- **What it does:** DeepSpeed-based trainer with pipeline parallelism so models too big for one GPU can be split across several; supports SDXL, Flux, LTX, HunyuanVideo, Wan 2.1/2.2, Cosmos, Qwen-Image, Z-Image and others.
- **Good at:** Multi-GPU and mixed data plus pipeline parallel runs; a wan_14b_min_vram example turns on block swapping, 8-bit AdamW and unsloth activation checkpointing.
- **Weak at:** Native Windows is poorly supported (WSL 2 recommended); text-encoder LoRA is not supported; RTX 4000-series needs NCCL P2P disabled.
- **Research note (no link, unverified):** The README itself warns that native Windows training is difficult or impossible.
- **Links:** [Repo](https://github.com/tdrussell/diffusion-pipe)
- **Popularity:** 2,044 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/tdrussell/diffusion-pipe/issues/533) · [2](https://github.com/tdrussell/diffusion-pipe/issues/235) · [3](https://github.com/tdrussell/diffusion-pipe/issues/383) · [4](https://github.com/tdrussell/diffusion-pipe/issues/332) · [5](https://github.com/tdrussell/diffusion-pipe/issues/503)

### finetrainers

**library** · by Hugging Face · needs about 5 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025 · maintained

- **What it does:** Memory-optimized diffusion trainer built on diffusers; supports LTX-Video, HunyuanVideo, CogVideoX, Wan, CogView4 and Flux.
- **Good at:** Published minimum figures: LTX-Video LoRA at about 5 GB and CogVideoX-5b at about 18 GB (v0.0.1 branch, FP8 weights, 49x512x768, rank 128).
- **Weak at:** Described as work in progress; main is unstable, so use release tags; Wan figures were still TODO.
- **Links:** [Repo](https://github.com/huggingface/finetrainers)
- **Popularity:** 1,366 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42771598) · [2](https://github.com/huggingface/finetrainers/pull/129) · [3](https://github.com/huggingface/finetrainers/pull/139) · [4](https://github.com/huggingface/finetrainers/pull/192) · [5](https://github.com/huggingface/finetrainers/pull/90) · [6](https://github.com/huggingface/finetrainers/pull/150)

### musubi-tuner

**library** · by community (kohya-ss) · needs about 12 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 (code under hunyuan_model follows upstream licences) · released 2025 · active

- **What it does:** LoRA training for HunyuanVideo, Wan 2.1/2.2, FramePack, FLUX.1 Kontext and FLUX.2, Qwen-Image, Z-Image and more, with block swapping and FP8 options.
- **Good at:** Low-VRAM video LoRA training: 12 GB+ suggested for images (960x544 or lower with --blocks_to_swap) and 24 GB+ for video, with 64 GB of main memory recommended.
- **Weak at:** Described as experimental and not for production; APIs may change; cached text-encoder outputs sometimes need re-caching after dependency bumps; multi-GPU docs are still to come.
- **What people say:** Discussions cover learning-rate and flow-shift settings, validation loss and a block-swap guide for 20 GB and 48 GB cards; users also report errors caching text-encoder outputs in the new GUI (titles only, bodies not read).
- **Links:** [Repo](https://github.com/kohya-ss/musubi-tuner)
- **Discussion:** [1](https://github.com/kohya-ss/musubi-tuner/discussions/1061) · [2](https://github.com/kohya-ss/musubi-tuner/discussions/282) · [3](https://github.com/kohya-ss/musubi-tuner/discussions/819)
- **Popularity:** 2,154 GitHub stars
- **Discussions that name it:** [1](https://github.com/kohya-ss/musubi-tuner/pull/722) · [2](https://github.com/kohya-ss/musubi-tuner/pull/399)

### musubi-tuner Wan2.2 14B LoRA (block swap)

**tool-app** · by kohya-ss · 14B base params · needs about 24 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-03 · active

- **What it does:** LoRA trainer for Wan and HunyuanVideo with block swapping to fit 14B video models in about 24 GB. Figure from general knowledge, not verified here.
- **Good at:** Video LoRA training on a 24 GB GPU.
- **Weak at:** Slow; needs lots of system RAM.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/kohya-ss/musubi-tuner/releases) · [Home](https://civitai.com/articles/17740)
- **Popularity:** 2,154 GitHub stars

### OneTrainer

**tool-app** · by community (Nerogar) · memory need unknown · runs on nvidia · licence: AGPL-3.0 · released 2023 · maintained

- **What it does:** GUI and CLI trainer for full fine-tune, LoRA and embeddings on Flux, Qwen Image, Z-Image, Chroma, SD 1.5 to 3.5, SDXL, PixArt, Sana and HunyuanVideo.
- **Good at:** A single desktop app covering many image models.
- **Weak at:** The README gives no VRAM figures; AGPL licence matters if you build services on it.
- **What people say:** One commenter says it used to be the industry standard for a solid local LoRA trainer, though many people now use CivitAI's online training tools. Another calls it an easy option.
- **Links:** [Repo](https://github.com/Nerogar/OneTrainer)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48358079) · [2](https://news.ycombinator.com/item?id=44137806)
- **Popularity:** 3,281 GitHub stars · licence on record: AGPL-3.0

### sd-scripts

**library** · by community (kohya-ss) · needs about 6.5 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2022 · active

- **What it does:** The long-running kohya trainer for LoRA, fine-tuning and textual inversion on SD 1.x/2.x, SDXL, SD3.5, FLUX.1, Lumina, HunyuanImage-2.1, Anima and MOSS-Image, plus LoRA merging and tagging utilities.
- **Good at:** Detailed low-VRAM knobs; the changelog quotes about 6.5 GB to 19.9 GB for Anima LoRA depending on gradient-checkpointing skips.
- **Weak at:** Large open-issue backlog; command-line heavy; no video models (those live in musubi-tuner).
- **Research note (no link, unverified):** Many GUIs (kohya_ss and others) wrap it.
- **Links:** [Repo](https://github.com/kohya-ss/sd-scripts)
- **Popularity:** 7,283 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44753918) · [2](https://news.ycombinator.com/item?id=41339826)

### SimpleTuner

**library** · by community (bghira) · needs about 12 GB of memory (estimate) · runs on nvidia, amd, apple · licence: AGPL-3.0 (model licences vary; some non-commercial) · released 2023 · active

- **What it does:** Fine-tuning kit for image, video and audio diffusion models (LTX Video, Wan, Hunyuan Video, Sana Video, ACE-Step, Flux, Qwen Image and about 40 more) with a web UI, LoRA, LyCORIS and DeepSpeed or FSDP2.
- **Good at:** States VRAM tiers: under 2B models need 12 GB+, 2B to 8B LoRA 16 GB+, 12B+ LoRA 24 GB+; also verified on AMD 7900 XTX and Apple M3 Max.
- **Weak at:** Several supported models carry non-commercial or conditional licences.
- **What people say:** Setup reports are mixed. One says it depends on DeepSpeed, which does not work on Windows, so another toolkit is the better choice there. Another found it easy enough to train a LoRA without learning the underlying Python libraries.
- **Links:** [Repo](https://github.com/bghira/SimpleTuner)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44130971) · [2](https://news.ycombinator.com/item?id=44129221)
- **Popularity:** 2,965 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://github.com/bghira/SimpleTuner/issues/656) · [2](https://github.com/bghira/SimpleTuner/issues/1776)

### stable-audio-tools

**library** · by Stability AI · memory need unknown · runs on nvidia, cpu · licence: MIT · released 2023 · maintained

- **What it does:** Training and inference code for conditional audio generation: autoencoders, diffusion models, inpainting and language-model types, with JSON configs, a Gradio demo and fine-tuning from unwrapped checkpoints such as stable-audio-open-1.0.
- **Good at:** The reference path for fine-tuning Stable Audio Open on your own audio folders or WebDataset archives.
- **Weak at:** No minimum VRAM stated; logging expects a Weights and Biases account; install trouble on newer GPUs and Apple Silicon.
- **What people say:** Issues include a fine-tuned model producing odd noises, a Python packaging error on install, and questions about installing for Nvidia 50-series GPUs (titles only).
- **Links:** [Repo](https://github.com/Stability-AI/stable-audio-tools)
- **Discussion:** [1](https://github.com/Stability-AI/stable-audio-tools/issues/247) · [2](https://github.com/Stability-AI/stable-audio-tools/issues/185) · [3](https://github.com/Stability-AI/stable-audio-tools/issues/208)
- **Popularity:** 3,923 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/Stability-AI/stable-audio-tools/issues/65) · [2](https://github.com/Stability-AI/stable-audio-tools/issues/26) · [3](https://news.ycombinator.com/item?id=39355967) · [4](https://news.ycombinator.com/item?id=39974487)

### LTX-Video-Trainer

**library** · by Lightricks / community · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2025 · superseded

- **What it does:** Community trainer for LoRA, full fine-tune and IC-LoRA control adapters (depth, pose, canny) on LTX-Video; the README now directs users to a separate LTX-2 trainer.
- **Good at:** Control-adapter LoRAs for LTX video.
- **Weak at:** VRAM not stated on the page; superseded by the LTX-2 trainer for new work.
- **Links:** [Repo](https://github.com/Lightricks/LTX-Video-Trainer)
- **Popularity:** 475 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/Lightricks/LTX-Video-Trainer/issues/16) · [2](https://github.com/Lightricks/LTX-Video-Trainer/issues/3) · [3](https://github.com/Lightricks/LTX-Video-Trainer/issues/33)

## Where to watch

- ostris/ai-toolkit
- kohya-ss/musubi-tuner discussions
- tdrussell/diffusion-pipe
- ModelScope DiffSynth-Studio
- r/StableDiffusion
- r/comfyui
