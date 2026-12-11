# Video-to-video and video upscaling

*Family: [Generation: video, music & sound](README.md) · 15 entries · maturity: moving-fast · researched 2026-12-10*

Restores, upscales or re-renders existing video: super-resolution, denoising, style or object editing, camera-path changes.

**Uses:** upscaling AI-generated clips to 1080p/4K; restoring old or compressed footage; anime remastering; video editing (inpaint, replace, retarget camera)

## State of play

One-step diffusion restorers (SeedVR2, FlashVSR, Kandinsky VSR 2.0) have taken over high-quality upscaling from Real-ESRGAN-style GANs, while Real-ESRGAN, Video2X and Anime4K remain the cheap, fast, any-GPU baselines. For editing, Wan2.1 VACE and Bernini-R cover mask/instruction edits and ReCamMaster re-cameras footage. Memory (system RAM on long videos), flicker and licences (Waifu2x GUI personal-use-only, Video2X AGPL) are the daily pain points. Upscale-A-Video (OOM on 48 GB cards reported) and VEnhancer are not practical on 16 GB.

## What's still missing

No open model yet restores very long footage without large system RAM or flicker; no clearly better open alternative to paid local apps such as Topaz Video AI (Adobe announced a purchase of Topaz Labs in June 2026) for broadcast restoration; live-action video super-resolution that is both fast and temporally stable at 16 GB is still an engineering problem.. Netflix VOID (object removal with physics, Apache-2.0, 5B) needs 40 GB+ and JoyAI-Video-Edit is 16B, so both are left out.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Anime4K](#anime4k) | library | 1 GB | ≤16 GB | nvidia, amd, apple, phone, cpu | MIT | maintained |
| [Bernini-R](#bernini-r) | neural-model | 12 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [FlashVSR v1.1](#flashvsr-v11) | neural-model | 12 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [Kandinsky 6.0 VSR 2.0 (distilled 2-step)](#kandinsky-60-vsr-20-distilled-2-step) | neural-model | 8 GB | ≤16 GB | nvidia | MIT | active |
| [Lanczos / bicubic resampling (FFmpeg scale, libplacebo)](#lanczos--bicubic-resampling-ffmpeg-scale-libplacebo) | classical-method | 1 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | LGPL/GPL (FFmpeg); LGPL (libplacebo) | maintained |
| [Lucy Edit Dev](#lucy-edit-dev) | neural-model | 24 GB | 32 GB class | nvidia | Lucy Edit Dev non-commercial licence | maintained |
| [Minimax H3 Latent Upscaler (2D and 3D conv variants)](#minimax-h3-latent-upscaler-2d-and-3d-conv-variants) | neural-model | 0.8 GB | ≤16 GB |  | Apache-2.0 | active |
| [Open-H3-Regenerate-2K](#open-h3-regenerate-2k) | neural-model | ? | ? | nvidia | Mixed: MiniMax H3 Community License for refiner, VAE and base; other parts under their own licences | active |
| [Real-ESRGAN (video via ffmpeg / ncnn)](#real-esrgan-video-via-ffmpeg--ncnn) | neural-model | 2 GB | ≤16 GB | nvidia, amd, apple, cpu, phone | BSD-3-Clause | maintained |
| [ReCamMaster](#recammaster) | neural-model | 12 GB | ≤16 GB | nvidia | MIT (code) / Apache-2.0 (Hub model) | maintained |
| [RelayVSR (streaming 2x and 4x video super-resolution)](#relayvsr-streaming-2x-and-4x-video-super-resolution) | neural-model | 6.2 GB | ≤16 GB |  | Apache-2.0 | active |
| [SeedVR2 (3B and 7B)](#seedvr2-3b-and-7b) | neural-model | 10 GB | ≤16 GB | nvidia, apple | Apache-2.0 | active |
| [Video2X](#video2x) | tool-app | 2 GB | ≤16 GB | nvidia, amd, cpu | AGPL-3.0 | maintained |
| [Waifu2x-Extension-GUI](#waifu2x-extension-gui) | tool-app | 2 GB | ≤16 GB | nvidia, amd, cpu | Free for personal use only (custom licence; not open source) | active |
| [Wan2.1 VACE (1.3B and 14B)](#wan21-vace-13b-and-14b) | neural-model | 8 GB | ≤16 GB | nvidia, amd | Apache-2.0 | maintained |

## Entries

### Anime4K

**library** · by bloc97 · tiny CNN GLSL shaders params · needs about 1 GB of memory (estimate) · runs on nvidia, amd, apple, phone, cpu · licence: MIT · released 2019-08 · maintained

- **What it does:** Real-time GLSL shader upscalers and denoisers for anime that run inside mpv, PotPlayer and similar players with no preprocessing.
- **Good at:** Real-time on integrated GPUs, no files to re-encode, tuned presets for line art and denoise.
- **Weak at:** Anime and cartoon only (it can smear live action); shader chains are hand-tuned; CNN training scripts are messy.
- **What people say:** The 2019 Hacker News thread explained it as an edge-preserving upscaler that avoids both pixelation and blur, with debates on live-action failure; GitHub users still tune denoise chains in mpv.
- **Links:** [Repo](https://github.com/bloc97/Anime4K)
- **Discussion:** [1](https://news.ycombinator.com/item?id=20698721) · [2](https://github.com/bloc97/Anime4K/issues/104)
- **Popularity:** 21,714 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Anime4K is a set of open-source, high-quality real-time anime upscaling/denoising algorithms that can be implemented in any programming language.” “Anime4K is optimized for native 1080p anime encoded with h.264, h.265 or VC-1.” [source](https://github.com/bloc97/Anime4K)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40038535) · [2](https://news.ycombinator.com/item?id=50676568)

### Bernini-R

**neural-model** · by ByteDance · 1.3B (Wan2.1) and 14B-class (Wan2.2 high/low-noise) params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2026-06 · active

- **What it does:** A reasoning-guided video editing model with Wan2.1-1.3B and Wan2.2 high-noise/low-noise checkpoints packaged for ComfyUI in fp8, int8 and mxfp8.
- **Good at:** Instruction-style video editing with ComfyUI templates and permissive licence.
- **Weak at:** New and lightly documented; 14B-class checkpoints require offload on 16 GB.
- **Research note (no link, unverified):** Downloads are in the tens of thousands.
- **Links:** [Hugging Face](https://huggingface.co/Comfy-Org/Bernini-R)
- **Family** (as declared on Hugging Face): fine-tuned from [ByteDance/Bernini-R](https://huggingface.co/ByteDance/Bernini-R)
- **Popularity:** 83 Hugging Face likes · 89,292 recent downloads · licence on record: apache-2.0

### FlashVSR v1.1

**neural-model** · by OpenImagingLab (Shanghai AI Lab) / Junhao Zhuang · about 1.3B (Wan2.1-based streaming one-step VSR) params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-10 · active

- **What it does:** A streaming one-step diffusion super-resolution model that upscales long video chunk by chunk with a sparse attention path; v1.1 and 'Plus' variants and several ComfyUI ports are available.
- **Good at:** Fast, designed for streaming long clips and for AI-generated videos; small 5.7 GB main checkpoint.
- **Weak at:** Needs custom block-sparse attention kernels (or a Sage-attention fork) that are hard to build, stripes and noise reported in high-frequency regions; CUDA only.
- **What people say:** In the repo a community fork replaced the sparse-attention kernel to avoid compilation and the author warned it was not trained that way; users also report striping and speed questions.
- **Links:** [Hugging Face](https://huggingface.co/JunhaoZhuang/FlashVSR-v1.1) · [Repo](https://github.com/OpenImagingLab/FlashVSR)
- **Discussion:** [1](https://github.com/OpenImagingLab/FlashVSR/issues/26)
- **Popularity:** 1,988 GitHub stars · 188 Hugging Face likes · 8,791 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50709410) · [2](https://github.com/OpenImagingLab/FlashVSR/issues/28) · [3](https://github.com/OpenImagingLab/FlashVSR/issues/12) · [4](https://github.com/OpenImagingLab/FlashVSR/issues/51)

### Kandinsky 6.0 VSR 2.0 (distilled 2-step)

**neural-model** · by Kandinsky Lab (Sber) · 1.4B params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2026-11 · active

- **What it does:** A 1.4B video super-resolution DiT distilled to two evaluations per tile, with tiled diffusion in KVAE latent space; upscales x2, x2.25 or x4 and is the plug-in upsampler for Kandinsky 6.0 outputs.
- **Good at:** Small, MIT-licensed, fast two-step tiled upscaling for long clips.
- **Weak at:** Diffusers pipeline is video-only (re-mux the audio); few third-party reports.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers)
- **Family** (as declared on Hugging Face): fine-tuned from [kandinskylab/Kandinsky-6.0-VSR-5s-Diffusers](https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-5s-Diffusers)
- **Popularity:** 50 Hugging Face likes · 2,070 recent downloads · licence on record: mit

### Lanczos / bicubic resampling (FFmpeg scale, libplacebo)

**classical-method** · by FFmpeg / libplacebo community · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: LGPL/GPL (FFmpeg); LGPL (libplacebo) · released 1990 · maintained

- **What it does:** Classical convolution resampling (bicubic, Lanczos, spline) and GPU variants like libplacebo and FSR, still the zero-risk upscale for clean sources and the pre-step before AI restoration.
- **Good at:** Predictable, no hallucination, essentially free in CPU/GPU cost, stable for batch pipelines.
- **Weak at:** Cannot recover detail; looks soft at 2x or more and shows ringing on sharp edges.
- **What people say:** In the Anime4K Hacker News thread commenters compare every neural upscaler against plain bilinear or pixel-doubling, which is why Lanczos/bicubic stays the control baseline.
- **Links:** [Home](https://ffmpeg.org/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=20698721)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43225542) · [2](https://news.ycombinator.com/item?id=14715096)

### Lucy Edit Dev

**neural-model** · by Decart AI · 5B (Wan2.2 5B base) params · needs about 24 GB of memory (estimate) · runs on nvidia · licence: Lucy Edit Dev non-commercial licence · released 2025-09 · maintained

- **What it does:** Instruction-guided video editor: give it a clip and a text prompt and it changes outfits, accessories, objects or style while keeping the original motion and composition; 81 frames at 480x832.
- **Good at:** Clothing and accessory swaps; keeps motion and framing; small 5B backbone so it should fit 16 GB with offload.
- **Weak at:** Non-commercial; colour changes and object additions are less reliable; global scene changes can alter the subject identity; VRAM not stated.
- **Research note (no link, unverified):** Card read directly: the authors say prompts of 20-30 descriptive words with trigger words like Change, Add, Replace work best.
- **Links:** [Hugging Face](https://huggingface.co/decart-ai/Lucy-Edit-Dev)
- **Popularity:** 371 Hugging Face likes · 186 recent downloads · licence on record: other

### Minimax H3 Latent Upscaler (2D and 3D conv variants)

**neural-model** · by LBH-123-AI (community) · 0.18B (2D v1) and 0.35B (3D v1) params · needs about 0.8 GB of memory (estimate) · licence: Apache-2.0 · released 2026-08 · active

- **What it does:** Upscales video in the MiniMax-H3 latent space, so it works on H3 latents rather than on decoded pixels. The 2D variant offers six selectable sharpness tiers, and a 3D variant is also released.
- **Good at:** Very small footprint and a choice of sharpness tiers in the 2D variant.
- **Weak at:** It only acts on MiniMax-H3 latents, so it does nothing alone. It is a community release, and the companion ComfyUI node is the documented way to run it.
- **What people say:** Users ask for a sample ComfyUI workflow, and the author shares one that needs custom nodes. One user reports faster and sharper results than an 8-step native run, while another reports a VRAM spike that nearly halts generation for a 15-second video. Others report shape mismatch errors when a reference image is added, and one commenter says the face looks less clear than the original.
- **Links:** [Hugging Face](https://huggingface.co/LBH-123-AI/Minimax_h3_latent_Upscaler)
- **Discussion:** [1](https://huggingface.co/LBH-123-AI/Minimax_h3_latent_Upscaler/discussions/4) · [2](https://huggingface.co/LBH-123-AI/Minimax_h3_latent_Upscaler/discussions/8) · [3](https://huggingface.co/LBH-123-AI/Minimax_h3_latent_Upscaler/discussions/6) · [4](https://huggingface.co/LBH-123-AI/Minimax_h3_latent_Upscaler/discussions/3)

### Open-H3-Regenerate-2K

**neural-model** · by Efficient-Large-Model (NVlabs/Sana team) · LoRA rank 576 on MiniMax-H3 plus a 1.62B fast VAE decoder params · memory need unknown · runs on nvidia · licence: Mixed: MiniMax H3 Community License for refiner, VAE and base; other parts under their own licences · released 2026-10 · active

- **What it does:** Open replacement for the closed 2K regenerate stage of MiniMax-H3: a three-step refiner that takes a 768p draft (1344x768, 121 frames) and regenerates it at 2560x1440.
- **Good at:** Fills the gap that the open H3 release lacked a 2K stage; very high download count on the Hub; three Euler steps.
- **Weak at:** Needs the base H3 transformer, so it is only practical on quantised or offloaded setups; the card only reports B200 timings; the bundle is not under one licence.
- **Research note (no link, unverified):** Card read directly: it is a merged-LoRA add-on, not a standalone model. VRAM floor on 16 GB is unverified.
- **Links:** [Hugging Face](https://huggingface.co/Efficient-Large-Model/Open-H3-Regenerate-2K)
- **Family** (as declared on Hugging Face): adapter on [MiniMax-H3 (pruned, quantised)](../generation-video-music-sound/text-to-video.md#minimax-h3-pruned-quantised)
- **Popularity:** 244 Hugging Face likes · 3,277,377 recent downloads · licence on record: other

### Real-ESRGAN (video via ffmpeg / ncnn)

**neural-model** · by Tencent ARC (Xintao Wang) · about 17M (x4plus); compact video models are smaller params · needs about 2 GB of memory (estimate) · runs on nvidia, amd, apple, cpu, phone · licence: BSD-3-Clause · released 2021-07 · maintained

- **What it does:** A tiny GAN-based blind restoration upscaler whose compact 'animevideov3' model is the workhorse for anime and general video upscaling on any GPU via ncnn-Vulkan or ONNX.
- **Good at:** Runs on anything with Vulkan, frame-by-frame speed, huge installed base (Video2X, Waifu2x-Extension-GUI, Topaz-alikes); still the baseline for older footage.
- **Weak at:** Frame-by-frame so it can flicker; invents texture ('plastic skin'); last code release in 2024.
- **What people say:** Users report using Real-ESRGAN-ncnn-vulkan to extract frames from an old anime film, upscale them, and reassemble the result as 4K video, and also for blowing up a small still photo into a crisp poster. A contributor sped up the video inference script with batching and GPU-side processing. Some commenters question whether upscalers like Real-ESRGAN, Topaz, and RIFE are a good idea for video at all, and GitHub issues show practical pain points such as a vkQueueSubmit failure producing black output on an old GPU, CUDA out-of-memory during fine-tuning, and a missing-module install error.
- **Links:** [Repo](https://github.com/xinntao/Real-ESRGAN) · [Home](https://huggingface.co/Comfy-Org/Real-ESRGAN)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44987329) · [2](https://news.ycombinator.com/item?id=43178104) · [3](https://github.com/xinntao/Real-ESRGAN/pull/650) · [4](https://news.ycombinator.com/item?id=46469173) · [5](https://news.ycombinator.com/item?id=46466134) · [6](https://github.com/xinntao/Real-ESRGAN/issues/106)
- **Popularity:** 37,881 GitHub stars · 34 Hugging Face likes · 66,216 recent downloads · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/xinntao/Real-ESRGAN/issues/233) · [2](https://github.com/xinntao/Real-ESRGAN/issues/275) · [3](https://github.com/xinntao/Real-ESRGAN/issues/403)

### ReCamMaster

**neural-model** · by Kling Team (Kuaishou) / ZJU · Wan2.1-based params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: MIT (code) / Apache-2.0 (Hub model) · released 2025-04 · maintained

- **What it does:** Re-renders an existing video along a new camera trajectory (arc, push-in, pan) with a Wan2.1-based generative renderer; ICCV 2025 best-paper finalist.
- **Good at:** Novel camera moves on existing footage with consistent scene content.
- **Weak at:** Short clips; trained on synthetic multi-camera data; fewer community integrations.
- **What people say:** The GitHub issues show people interested in training and adapting ReCamMaster, but they mostly ask for missing pieces rather than report results. Users ask for the training metadata.csv, the training cost and hardware needs (one reproduction attempt cites 8 H800 GPUs for about 3 days), how to define custom camera trajectories, and how to run image-to-video. One user notes the open-source Wan2.1 code seems to lack the Frame Dimension Conditioning described in the paper, which they say performed noticeably better.
- **Links:** [Hugging Face](https://huggingface.co/KlingTeam/ReCamMaster-Wan2.1) · [Repo](https://github.com/KlingAIResearch/ReCamMaster)
- **Discussion:** [1](https://github.com/KlingAIResearch/ReCamMaster/issues/11) · [2](https://github.com/KlingAIResearch/ReCamMaster/issues/23) · [3](https://github.com/KlingAIResearch/ReCamMaster/issues/42) · [4](https://github.com/KlingAIResearch/ReCamMaster/issues/26) · [5](https://github.com/KlingAIResearch/ReCamMaster/issues/48) · [6](https://github.com/KlingAIResearch/ReCamMaster/issues/25)
- **Popularity:** 1,911 GitHub stars · 23 Hugging Face likes · licence on record: apache-2.0

### RelayVSR (streaming 2x and 4x video super-resolution)

**neural-model** · by kopper (community author); ComfyUI files repackaged by Comfy-Org · about 5B reference generator (adapted from Wan2.2 TI2V 5B) plus a light VSR network params · needs about 6.2 GB of memory (estimate) · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** Streaming video super-resolution that uses a large generative model to produce sparse reference frames and a lightweight network to upscale the rest of the video. The ComfyUI repackage ships int8 files for a 4x model and a 2x variant.
- **Good at:** Streaming operation, because the heavy generator only runs on sparse reference frames rather than on every frame.
- **Weak at:** The reference generator is a 5B model, so a full run needs more than the quantized file alone. Hardware support is not listed on the model card.
- **What people say:** One user asks for a workflow to run the model, and a reply points to a ComfyUI pull request.
- **Links:** [Hugging Face](https://huggingface.co/kopper/RelayVSR)
- **Discussion:** [1](https://huggingface.co/kopper/RelayVSR/discussions/2)

### SeedVR2 (3B and 7B)

**neural-model** · by ByteDance Seed · 3B and 7B params · needs about 10 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2025-06 · active

- **What it does:** A one-step diffusion-transformer video restorer that upscales and cleans real-world or AI-generated footage to 1080p-4K without a separate degradation estimator. Community GGUF builds (3B Q4_K_M is 2.0 GB, 7B Q4_K_M 4.8 GB) and the numz ComfyUI node with tiling and block-swap make it run on 8-16 GB cards.
- **Good at:** Best-looking restoration of faces, text and AI-video artefacts among open models; one-step speed; tiled VAE and offload options; GGUF/fp8/int8 builds.
- **Weak at:** Very hungry for system RAM on long videos (batches of frames), 7B can show sharpening artifacts at scene transitions, hair flicker reported, VAE decode memory spikes on Apple MPS.
- **What people say:** ComfyUI node users report out-of-memory errors on hour-length videos even with 64 GB RAM, and an issue says the 7B v2.5 sharp variant creates sharpening artifacts at transitions while the 3B does not.
- **Links:** [Hugging Face](https://huggingface.co/ByteDance-Seed/SeedVR2-3B) · [Repo](https://github.com/ByteDance-Seed/SeedVR) · [Home](https://github.com/numz/ComfyUI-SeedVR2_VideoUpscaler)
- **Family** (as declared on Hugging Face): others here built on it: [SeedVR2-7B (fp16)](../vision/photo-and-footage-restoration-and-colourisation.md#seedvr2-7b-fp16)
- **Discussion:** [1](https://github.com/numz/ComfyUI-SeedVR2_VideoUpscaler/issues/130) · [2](https://github.com/numz/ComfyUI-SeedVR2_VideoUpscaler/issues/249)
- **Popularity:** 1,478 GitHub stars · 153 Hugging Face likes · 55,948 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50707596) · [2](https://news.ycombinator.com/item?id=48155014) · [3](https://news.ycombinator.com/item?id=47298099) · [4](https://news.ycombinator.com/item?id=46451377) · [5](https://github.com/ByteDance-Seed/SeedVR/issues/13) · [6](https://github.com/ByteDance-Seed/SeedVR/issues/7)

### Video2X

**tool-app** · by K4YT3X (community) · n/a (wraps Real-ESRGAN, Real-CUGAN, RIFE, Anime4K) params · needs about 2 GB of memory (estimate) · runs on nvidia, amd, cpu · licence: AGPL-3.0 · released 2018-08 · maintained

- **What it does:** A cross-platform CLI/GUI/Docker upscaling and interpolation framework built on ffmpeg and ncnn/Vulkan that runs Real-ESRGAN, Real-CUGAN, Anime4K v4 and RIFE on any Vulkan GPU.
- **Good at:** One tool for batch upscaling and frame-rate boost, runs on AMD/Intel/NVIDIA, Docker image.
- **Weak at:** AGPL licence; version 6 rewrite left old documentation outdated; frequent 'output video is black' and driver issues.
- **What people say:** Users say it is easy to install and good enough for upscaling old low-quality anime DVD rips, and it embeds ffmpeg so the usual encoding options still work. Complaints include that its bundled models are tuned toward anime, and one Windows user reported output videos that stayed black to the end while the audio played.
- **Links:** [Repo](https://github.com/k4yt3x/video2x)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44988392) · [2](https://news.ycombinator.com/item?id=39893877) · [3](https://github.com/k4yt3x/video2x/issues/77)
- **Popularity:** 22,979 GitHub stars · licence on record: AGPL-3.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The precompiled binaries require CPUs with AVX2 support.” [source](https://github.com/k4yt3x/video2x)
- **Discussions that name it:** [1](https://github.com/k4yt3x/video2x/issues/628) · [2](https://github.com/k4yt3x/video2x/issues/255)

### Waifu2x-Extension-GUI

**tool-app** · by Aaron Feng · needs about 2 GB of memory (estimate) · runs on nvidia, amd, cpu · licence: Free for personal use only (custom licence; not open source) · released 2019-04 · active

- **What it does:** A Windows GUI that bundles waifu2x, Real-ESRGAN, Real-CUGAN, SRMD, RIFE, CAIN and DAIN for upscaling and frame interpolation of video, images and GIFs.
- **Good at:** One-click GUI for non-technical users, many engines, active updates (17k+ GitHub stars).
- **Weak at:** Windows-centric; licence forbids commercial use; heavy bundled engines.
- **What people say:** Users use it to upscale anime and photos and to batch-process video or GIFs by exporting frames, upscaling them and joining them back. Reported problems include copy-stream settings being ignored, the sleep-when-done option failing in a later version, skipped or doubled frames when upscaling GIFs, and one user finding v0.461 softer than v0.37.
- **Links:** [Repo](https://github.com/AaronFeng753/Waifu2x-Extension-GUI)
- **Discussion:** [1](https://news.ycombinator.com/item?id=26458376) · [2](https://github.com/AaronFeng753/Waifu2x-Extension-GUI/issues/228) · [3](https://github.com/AaronFeng753/Waifu2x-Extension-GUI/issues/286) · [4](https://github.com/AaronFeng753/Waifu2x-Extension-GUI/issues/5) · [5](https://github.com/AaronFeng753/Waifu2x-Extension-GUI/issues/32)
- **Popularity:** 17,290 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Image & GIF & Video Super-Resolution and Video Frame Interpolation using Deep Convolutional Neural Networks.” [source](https://github.com/AaronFeng753/Waifu2x-Extension-GUI)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=26458398) · [2](https://github.com/AaronFeng753/Waifu2x-Extension-GUI/issues/279)

### Wan2.1 VACE (1.3B and 14B)

**neural-model** · by Alibaba Tongyi (ali-vilab) · 1.3B and 14B params · needs about 8 GB of memory (estimate) · runs on nvidia, amd · licence: Apache-2.0 · released 2025-05 · maintained

- **What it does:** An all-in-one video creation and editing model on top of Wan2.1: reference-to-video, video-to-video, masked editing, outpainting and subject swap in one framework; the 1.3B runs on about 8 GB and 14B has GGUF builds.
- **Good at:** Controllable editing (inpaint, outpaint, replace, pose/depth control) with a permissive licence and an A14B 'Fun' successor.
- **Weak at:** 14B is heavy; results depend on good masks and control videos; Wan2.2 VACE-Fun builds are community-led.
- **What people say:** Users on the GitHub tracker call VACE "really great" for its all-in-one editing, but report limits: temporal extension shows a visible color shift where the extension begins, and face or image reference consistency degrades past about 81 frames. Others ask about longer-video support, a Wan2.2 version, how to use the Gradio demo with scribble or reference inputs, and how to fine-tune it for niche scenarios.
- **Links:** [Hugging Face](https://huggingface.co/Wan-AI/Wan2.1-VACE-1.3B) · [Repo](https://github.com/ali-vilab/VACE) · [Home](https://huggingface.co/QuantStack/Wan2.1_14B_VACE-GGUF)
- **Discussion:** [1](https://github.com/ali-vilab/VACE/issues/44) · [2](https://github.com/ali-vilab/VACE/issues/99) · [3](https://github.com/ali-vilab/VACE/issues/113) · [4](https://github.com/ali-vilab/VACE/issues/21) · [5](https://github.com/ali-vilab/VACE/issues/84)
- **Popularity:** 4,084 GitHub stars · 163 Hugging Face likes · 53,937 recent downloads · licence on record: apache-2.0

## Where to watch

- github.com/numz/ComfyUI-SeedVR2_VideoUpscaler
- github.com/OpenImagingLab/FlashVSR
- github.com/k4yt3x/video2x
- r/StableDiffusion upscale threads
- r/DataHoarder AI upscaling threads
- huggingface.co/ByteDance-Seed, kandinskylab
