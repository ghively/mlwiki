# Image-to-video

*Family: [Generation: video, music & sound](README.md) · 14 entries · maturity: moving-fast · researched 2026-12-02*

Animates a still image into a short clip, optionally steered by a prompt, audio or a driving video.

**Uses:** bringing artwork or product photos to life; previz and animatics; social clips; character animation from a reference

## State of play

Image-to-video is now a mode of the main text-to-video families (Wan2.2, LTX-2.x, HunyuanVideo-1.5, MiniMax-H3 first/last-frame) rather than a separate model type, and the small-GPU path is GGUF plus offload. FramePack showed 6 GB can make minute-long clips; Wan-Animate and SCAIL-2 do reference-character animation from a driving video. Open issues are frozen or static first frames (LTX), identity drift on long clips and speed on 12-16 GB cards.

## What's still missing

No small open I2V model matches the identity consistency of closed services; no good phone-class I2V; audio-conditioned I2V at 16 GB mostly depends on LTX-2.x and H3 offload.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [FramePack](#framepack) | neural-model | 6 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [HunyuanVideo I2V 13B (fp8)](#hunyuanvideo-i2v-13b-fp8) | neural-model | 22 GB | 32 GB class | nvidia, amd | Tencent Hunyuan community licence | maintained |
| [HunyuanVideo-1.5 I2V (480p step-distilled)](#hunyuanvideo-15-i2v-480p-step-distilled) | neural-model | 8 GB | ≤16 GB | nvidia, amd | Tencent Hunyuan Community License (not valid in the EU, UK and South Korea) | active |
| [Kandinsky 6.0 Video Lite](#kandinsky-60-video-lite) | neural-model | 8 GB | ≤16 GB | nvidia | MIT | active |
| [LTX-2.5](#ltx-25) | neural-model | 14 GB | ≤16 GB | nvidia, apple | LTX-2 Community License (gated on Hugging Face; free below USD 10M revenue) | active |
| [LTX-Video 13B I2V (fp8)](#ltx-video-13b-i2v-fp8) | neural-model | 24 GB | 32 GB class | nvidia, amd | LTX Video licence | maintained |
| [MiniMax-H3 (pruned, quantised)](#minimax-h3-pruned-quantised) | neural-model | 11.4 GB | ≤16 GB | nvidia, apple, amd | MiniMax H3 Community License (royalty-free; not authorised in the US, EU, UK and South Korea; permission needed above USD 20M revenue) | active |
| [SCAIL-2](#scail-2) | neural-model | 12 GB | ≤16 GB | nvidia | MIT | active |
| [Wan 2.1 I2V 14B 480P/720P (fp8)](#wan-21-i2v-14b-480p720p-fp8) | neural-model | 22 GB | 32 GB class | nvidia, apple, amd | Apache-2.0 | maintained |
| [Wan 2.2 I2V A14B (GGUF Q4_K_M-Q8)](#wan-22-i2v-a14b-gguf-q4_k_m-q8) | neural-model | 22 GB | 32 GB class | nvidia, apple, amd | Apache-2.0 | active |
| [Wan2.2 A14B (T2V and I2V)](#wan22-a14b-t2v-and-i2v) | neural-model | 12 GB | ≤16 GB | nvidia, apple, amd | Apache-2.0 | active |
| [Wan2.2 TI2V-5B](#wan22-ti2v-5b) | neural-model | 8 GB | ≤16 GB | nvidia, apple, amd, browser | Apache-2.0 | active |
| [Wan2.2-Animate 14B](#wan22-animate-14b) | neural-model | 12 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [Stable Video Diffusion XT](#stable-video-diffusion-xt) | neural-model | 12 GB | ≤16 GB | nvidia, apple | Stability AI Community Licence (card: other; commercial use needs a Stability licence above a revenue limit) | superseded |

## Entries

### FramePack

**neural-model** · by lllyasviel (Lvmin Zhang) · 13B (HunyuanVideo-based) params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-04 · maintained

- **What it does:** A next-frame-prediction setup that compresses the history so a 13B HunyuanVideo-based model can generate a 60-second 30 fps clip in 6 GB of VRAM; ships as a one-click Windows package.
- **Good at:** Extremely low VRAM, long clips, simple GUI, sample-by-sample preview as the clip grows.
- **Weak at:** Slow on small laptops (users report 40+ minutes per second on a 4060 laptop), mostly image-to-video, drift on long clips, development has slowed since late 2025.
- **What people say:** A heavily commented GitHub thread says a 4060 laptop took over 40 minutes for one second and 'people's 3060s are faster'; replies blame the home-made memory manager and suggest lowering reserved VRAM.
- **Links:** [Repo](https://github.com/lllyasviel/FramePack)
- **Discussion:** [1](https://github.com/lllyasviel/FramePack/issues/151)
- **Popularity:** 17,413 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “FramePack is a next-frame (next-frame-section) prediction neural network structure that generates videos progressively.” “FramePack compresses input contexts to a constant length so that the generation workload is invariant to video length.” [source](https://github.com/lllyasviel/FramePack)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44018960)

### HunyuanVideo I2V 13B (fp8)

**neural-model** · by Tencent · 13B params · needs about 22 GB of memory (estimate) · runs on nvidia, amd · licence: Tencent Hunyuan community licence · released 2025-03 · maintained

- **What it does:** Image-to-video variant of HunyuanVideo.
- **Good at:** Good style retention.
- **Weak at:** Heavy; regional licence limits.
- **What people say:** One thread asks whether the image-to-video script accepts several reference images so that characters stay consistent across scenes, and no answer is recorded. Another asks when a Diffusers-format release will arrive, and the reply points to a community-hosted version.
- **Links:** [Hugging Face](https://huggingface.co/tencent/HunyuanVideo-I2V)
- **Discussion:** [1](https://huggingface.co/tencent/HunyuanVideo-I2V/discussions/7) · [2](https://huggingface.co/tencent/HunyuanVideo-I2V/discussions/5)
- **Popularity:** 361 Hugging Face likes · 2,041 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43954561)

### HunyuanVideo-1.5 I2V (480p step-distilled)

**neural-model** · by Tencent · 8.3B params · needs about 8 GB of memory (estimate) · runs on nvidia, amd · licence: Tencent Hunyuan Community License (not valid in the EU, UK and South Korea) · released 2025-12 · active

- **What it does:** The image-to-video variant of HunyuanVideo-1.5 with a 480p step-distilled build that makes a clip in 8-12 steps (Tencent says a single 4090 finishes a clip in about a minute) and community GGUF at 480p and 720p.
- **Good at:** Fast distilled I2V on one consumer GPU and strong subject consistency; good ComfyUI templates.
- **Weak at:** No audio, licence excludes the EU, UK and South Korea; 720p needs tiled VAE.
- **What people say:** In the repo's GPU-requirements thread users run it on everything from old AMD Instinct cards to 12-24 GB NVIDIA cards, trading hours for minutes with ComfyUI and Sage attention.
- **Links:** [Hugging Face](https://huggingface.co/tencent/HunyuanVideo-1.5) · [Repo](https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5) · [Home](https://huggingface.co/jayn7/HunyuanVideo-1.5_I2V_480p-GGUF)
- **Discussion:** [1](https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5/issues/12)
- **Popularity:** 4,629 GitHub stars · 671 Hugging Face likes · 2,160 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5/issues/33)

### Kandinsky 6.0 Video Lite

**neural-model** · by Kandinsky Lab (Sber) · 3B (Pro is 29B and does not fit) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2026-09 · active

- **What it does:** A 3B diffusion model that generates 5-second clips with synchronized 44 kHz audio (including lip-sync) from text or an image, with a 10-step distilled checkpoint and a plug-in 1.4B super-resolution model to reach Full HD.
- **Good at:** Small enough for 8-12 GB with diffusers CPU offload; MIT licence; audio and video in one go; matching S2V avatar and VSR models from the same lab.
- **Weak at:** Only 5-second clips; Lite quality sits below the 29B Pro; very new with few community reports.
- **Research note (no link, unverified):** The Diffusers model card advertises enable_model_cpu_offload at 480x864 and 10 steps as the default path.
- **Links:** [Hugging Face](https://huggingface.co/kandinskylab/Kandinsky-6.0-Lite-distill-5s-Diffusers) · [Home](https://huggingface.co/kandinskylab/Kandinsky-6.0-Lite-5s-Diffusers)
- **Popularity:** 34 Hugging Face likes · 2,162 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “Both models generate 5-second video clips with synchronized 44 kHz audio, including lip-sync, in text-to-audio-video (T2AV) and image-to-audio-video (TI2AV) modes; a plug-in super-resolution model raises the output resolution to Full-HD (1920×1080).” [source](https://huggingface.co/kandinskylab/Kandinsky-6.0-Lite-distill-5s-Diffusers)

### LTX-2.5

**neural-model** · by Lightricks · 22B (dev, distilled; Gemma-4-12B text encoder) params · needs about 14 GB of memory (estimate) · runs on nvidia, apple · licence: LTX-2 Community License (gated on Hugging Face; free below USD 10M revenue) · released 2026-07 · active

- **What it does:** The current LTX audio-video model: text, image and audio-conditioned video with synchronized sound, 22B transformer in bf16, int8 and NVFP4 builds, distilled LoRA, spatial/temporal latent upscalers and a duration head. Unsloth and other GGUF builds exist.
- **Good at:** Image-to-video with matching sound and speech, 4K-class output through the upscaler path, workable on 16 GB with int8/NVFP4 or GGUF plus text-encoder offload; huge download counts and community LoRAs.
- **Weak at:** The weights are gated; the 22B bf16 file is about 45 GB so quantised builds are required; NVFP4 needs Blackwell GPUs for speed; sources disagree on the true VRAM floor (16 GB quantised versus 32 GB).
- **What people say:** Guides say 16 GB is the quantised floor with Blackwell-only NVFP4 speedups, and NVIDIA's own quick-start recommends 540p 4-second clips for 8-16 GB cards. LTX-2 repo issues note frozen-image I2V failures that prompts can fix. Hub threads report banding in saturated areas from the bf16 VAE decode and, after an early upload, a text-encoder checkpoint that did not match the video model and gave odd prompt following.
- **Links:** [Hugging Face](https://huggingface.co/Lightricks/LTX-2.5) · [Repo](https://github.com/Lightricks/LTX-2) · [Paper](https://arxiv.org/abs/2601.03233) · [Home](https://huggingface.co/unsloth/LTX-2.5-GGUF)
- **Discussion:** [1](https://github.com/Lightricks/LTX-2/issues/11) · [2](https://huggingface.co/Lightricks/LTX-2.5/discussions/89) · [3](https://huggingface.co/Lightricks/LTX-2.5/discussions/62)
- **Popularity:** 10,494 GitHub stars · 13,853 Hugging Face likes · 3,030,400 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50666159)

### LTX-Video 13B I2V (fp8)

**neural-model** · by Lightricks · 13B params · needs about 24 GB of memory (estimate) · runs on nvidia, amd · licence: LTX Video licence · released 2025-07 · maintained

- **What it does:** Same checkpoints handle image conditioning.
- **Good at:** Speed.
- **Weak at:** Drift on long clips.
- **What people say:** Several threads report that diffusers fails to load the 0.9.7 checkpoints with a tensor shape mismatch, and users say the GGUF and fp8 variants hit the same error. A tokenizer loading error is fixed by installing sentencepiece, and ComfyUI users report missing LTX nodes that appear only after following the custom node's install instructions. One thread reports running the smaller 2B model on a small laptop GPU.
- **Links:** [Hugging Face](https://huggingface.co/Lightricks/LTX-Video)
- **Discussion:** [1](https://huggingface.co/Lightricks/LTX-Video/discussions/82) · [2](https://huggingface.co/Lightricks/LTX-Video/discussions/112) · [3](https://huggingface.co/Lightricks/LTX-Video/discussions/96) · [4](https://huggingface.co/Lightricks/LTX-Video/discussions/98)
- **Popularity:** 2,427 Hugging Face likes · 1,559,453 recent downloads · licence on record: other
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The model works on resolutions that are divisible by 32 and number of frames that are divisible by 8 + 1 (e.g. 257).” [source](https://huggingface.co/Lightricks/LTX-Video)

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

### SCAIL-2

**neural-model** · by Zhipu AI (zai-org) · n/a (Wan-based; Q4_K_M GGUF is 10.9 GB) params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2026-06 · active

- **What it does:** End-to-end controlled character animation: moves a reference character with a driving video and supports character replacement and multi-character scenes without intermediate pose skeletons; GGUF Q4_K_M is 10.9 GB.
- **Good at:** Handles complex motion and multiple characters, permissive MIT licence, GGUF and ComfyUI packaging.
- **Weak at:** Large base model and text encoder (umt5-xxl 11 GB), slow, new.
- **Research note (no link, unverified):** Community GGUF conversions rapidly appeared (several repos), a sign of local interest; first-hand quality reports were not found.
- **Links:** [Hugging Face](https://huggingface.co/zai-org/SCAIL-2) · [Home](https://huggingface.co/realrebelai/SCAIL-2_GGUF)
- **Popularity:** 362 Hugging Face likes · 11,795 recent downloads · licence on record: mit

### Wan 2.1 I2V 14B 480P/720P (fp8)

**neural-model** · by Alibaba Wan-AI · 14B params · needs about 22 GB of memory (estimate) · runs on nvidia, apple, amd · licence: Apache-2.0 · released 2025-02 · maintained

- **What it does:** fp8 about 16 GB plus UMT5 and CLIP vision.
- **Good at:** Mature LoRA support.
- **Weak at:** Superseded by 2.2.
- **What people say:** Users ask for image-to-video support on macOS through MLX, and replies point to a third-party macOS app and a community port. Some ask for the minimum hardware requirements, and one reports the model working on low VRAM. A thread notes that the repository is missing a requirements file.
- **Links:** [Hugging Face](https://huggingface.co/Wan-AI/Wan2.1-I2V-14B-480P)
- **Family** (as declared on Hugging Face): others here built on it: [SteadyDancer](../generation-video-music-sound/character-and-pose-driven-animation.md#steadydancer)
- **Discussion:** [1](https://huggingface.co/Wan-AI/Wan2.1-I2V-14B-480P/discussions/2) · [2](https://huggingface.co/Wan-AI/Wan2.1-I2V-14B-480P/discussions/5) · [3](https://huggingface.co/Wan-AI/Wan2.1-I2V-14B-480P/discussions/4)
- **Popularity:** 246 Hugging Face likes · 149,103 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Wan2.1 is designed using the Flow Matching framework within the paradigm of mainstream Diffusion Transformers.” [source](https://huggingface.co/Wan-AI/Wan2.1-I2V-14B-480P)

### Wan 2.2 I2V A14B (GGUF Q4_K_M-Q8)

**neural-model** · by Alibaba Wan-AI · 27B MoE (14B active) params · needs about 22 GB of memory (estimate) · runs on nvidia, apple, amd · licence: Apache-2.0 · released 2025-07 · active

- **What it does:** Image-conditioned two-expert Wan 2.2.
- **Good at:** Best open image fidelity and camera motion at 720p.
- **Weak at:** Slow; two experts.
- **What people say:** Users ask how to call the GGUF files programmatically rather than through ComfyUI, and one reply says the ComfyUI plugin is the main route. Beginners ask where the workflow is, what the Q-level names mean and how to choose one, and a reply says Q8_0 is effectively indistinguishable from higher-precision weights. One thread reports a LowNoise file that would not download from the browser link, which was fixed by using the download arrow in the Files tab.
- **Links:** [Hugging Face](https://huggingface.co/QuantStack/Wan2.2-I2V-A14B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Wan-AI/Wan2.2-I2V-A14B](https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B)
- **Discussion:** [1](https://huggingface.co/QuantStack/Wan2.2-I2V-A14B-GGUF/discussions/5) · [2](https://huggingface.co/QuantStack/Wan2.2-I2V-A14B-GGUF/discussions/6) · [3](https://huggingface.co/QuantStack/Wan2.2-I2V-A14B-GGUF/discussions/12) · [4](https://huggingface.co/QuantStack/Wan2.2-I2V-A14B-GGUF/discussions/10)
- **Popularity:** 480 Hugging Face likes · 1,312,444 recent downloads · licence on record: apache-2.0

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
- **Discussions that name it:** [1](https://github.com/Wan-Video/Wan2.2/issues/69) · [2](https://news.ycombinator.com/item?id=46119614)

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
- **When to use it, from the project's page** (picked by a model, not rewritten): “This model supports both text-to-video and image-to-video generation at 720P resolution with 24fps and can also run on consumer-grade graphics cards like 4090.” “This model supports both text-to-video and image-to-video generation at 720P resolution with 24fps and can runs on single consumer-grade GPU such as the 4090.” “This repository supports the Wan2.2-TI2V-5B Text-Image-to-Video model and can support video generation at 720P resolutions.” [source](https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44731318)

### Wan2.2-Animate 14B

**neural-model** · by Alibaba (Wan-AI) · 14B (17B with extras) params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-09 · maintained

- **What it does:** Animates a reference character image using the motion of a driving video, or swaps a character into an existing clip; GGUF builds by QuantStack and Wan-Animate-2 conversions by Comfy-Org make it reachable on 12-16 GB.
- **Good at:** Character animation and replacement with faithful expressions and body motion, strong ComfyUI/Wan2GP support.
- **Weak at:** Needs good driving video and offload; long clips drift; large downloads (about 17B parameters).
- **What people say:** One user testing Wan Animate in the official ComfyUI workflow says the features basically work but character consistency falls a bit short, and asks for official best practices on reference image size, CLIP vision size, mask drawing and prompts. Another thread documents a crash in the Animate pipeline (a NoneType error in prepare_source) along with its fix.
- **Links:** [Hugging Face](https://huggingface.co/Wan-AI/Wan2.2-Animate-14B) · [Repo](https://github.com/Wan-Video/Wan2.2) · [Home](https://huggingface.co/QuantStack/Wan2.2-Animate-14B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Wan-AI/Wan2.2-I2V-A14B](https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B); others here built on it: [ChronoEdit 14B (fp8)](../generation-video-music-sound/video-editing-inpainting-and-camera-re-direction.md#chronoedit-14b-fp8)
- **Discussion:** [1](https://github.com/Wan-Video/Wan2.2/issues/161) · [2](https://github.com/Wan-Video/Wan2.2/issues/243)
- **Popularity:** 19,133 GitHub stars · 1,314 Hugging Face likes · 229,121 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/Wan-Video/Wan2.2/issues/111)

### Stable Video Diffusion XT

**neural-model** · by Stability AI · 1.5B params · needs about 12 GB of memory (estimate) · runs on nvidia, apple · licence: Stability AI Community Licence (card: other; commercial use needs a Stability licence above a revenue limit) · released 2023-11 · superseded

- **What it does:** A 1.5B latent video diffusion model that animates a 576x1024 still into 25 frames; the first widely adopted open image-to-video model.
- **Good at:** Fits in 12 GB, large number of community adaptors (AnimateLCM-SVD, StereoCrafter uses it), easy to run in ComfyUI.
- **Weak at:** Short, no text control, limited motion; displaced by Wan, LTX and HunyuanVideo-1.5.
- **Research note (no link, unverified):** Still used as a component in stereo conversion (StereoCrafter) and as a lightweight baseline for 12 GB machines.
- **Links:** [Hugging Face](https://huggingface.co/stabilityai/stable-video-diffusion-img2vid-xt)
- **Popularity:** 3,409 Hugging Face likes · 299,376 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “Stable Video Diffusion (SVD) Image-to-Video is a diffusion model that takes in a still image as a conditioning frame, and generates a video from it.” [source](https://huggingface.co/stabilityai/stable-video-diffusion-img2vid-xt)

## Where to watch

- r/StableDiffusion
- r/comfyui
- github.com/kijai/ComfyUI-WanVideoWrapper
- lightx2v distill LoRA releases
- QuantStack and unsloth GGUF repos
