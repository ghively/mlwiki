# Neural rendering for games on mobile (Arm Neural Super Sampling, neural frame-rate upscaling)

*Family: [Generation: image, 3D & animation](README.md) · 12 entries · maturity: early · researched 2026-12-02*

Uses small neural networks or hand-tuned temporal shaders on a phone GPU to render fewer pixels or fewer frames and reconstruct the rest in real time.

**Uses:** Rendering a mobile game at 540p and upscaling to 1080p to save GPU time; Generating in-between frames to hold high refresh rates at lower power; Real-time anime and video upscaling on laptops and PCs; Experimenting with neural rendering before the hardware ships, through emulation layers

## State of play

Non-neural temporal upscalers are what ships on phones today: AMD's FSR 2 (MIT), Arm ASR (derived from FSR 2.2) and Qualcomm's Snapdragon Game Super Resolution 1 and 2 (BSD-3) are all open source and run as plain shaders. The neural step is arriving with new silicon: Arm published Neural Super Sampling and Neural Frame Rate Upscaling as open-licence models plus the Model Gym training toolkit, but they need the Vulkan ML extensions and Arm GPUs with a neural accelerator, which Arm said would ship in devices in late 2026; until then they run in a software emulation layer. Qualcomm announced the Adreno Neural Fusion SDK (super resolution and frame generation) in 2026-09, with public headers and a precompiled binary and support limited to Snapdragon 8 Elite Gen 6 and above. On desktops, the practical neural tools are RIFE (including the Vulkan ncnn build), Anime4K, and paid or wrapper tools such as Lossless Scaling and OptiScaler. Independent community discussion of the Arm and Qualcomm neural models is thin because real hardware is only just appearing.

## What's still missing

No open neural game upscaler yet that has been tested on shipping phones, as NSS and NFRU need the new Vulkan ML extensions and neural-accelerator GPUs; independent quality and power measurements are absent. Qualcomm ANF's models are not published as open weights. Open neural frame generation that uses engine motion vectors (as opposed to RIFE-style video interpolation) exists only through Arm NFRU.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Adreno Neural Fusion (ANF) SDK](#adreno-neural-fusion-anf-sdk) | library | ? | ? | phone, npu | BSD-3-Clause public headers; precompiled libanf.so under the QTI No-Login Binary License (closed binary, free to download) | active |
| [AMD FidelityFX SDK (FSR 2, FSR 3, FSR 4 / Redstone)](#amd-fidelityfx-sdk-fsr-2-fsr-3-fsr-4--redstone) | library | ? | ? | amd, nvidia | MIT for the samples; SDK binary and ML model terms not stated on the page. FSR 2.2.1 repo is permissive (MIT-like) | active |
| [Anime4K](#anime4k) | neural-model | 0.5 GB | ≤16 GB | nvidia, amd, apple, browser | MIT | maintained |
| [Arm Accuracy Super Resolution (ASR)](#arm-accuracy-super-resolution-asr) | classical-method | 0.5 GB | ≤16 GB | phone | MIT | maintained |
| [Arm Neural Frame Rate Upscaling (NFRU)](#arm-neural-frame-rate-upscaling-nfru) | neural-model | ? | ? | phone, npu, nvidia, amd | Arm AI Model Community License v1.0; source code Apache-2.0 | active |
| [Arm Neural Graphics Model Gym](#arm-neural-graphics-model-gym) | library | ? | ? | nvidia | Apache-2.0 | active |
| [Arm Neural Super Sampling (NSS)](#arm-neural-super-sampling-nss) | neural-model | ? | ? | phone, npu, nvidia, amd | Arm AI Model Community License v1.0 (permits retraining on your own content); source code Apache-2.0 | active |
| [Lossless Scaling](#lossless-scaling) | tool-app | ? | ? | nvidia, amd | paid proprietary app, US$6.99 on Steam; closed source | active |
| [OptiScaler and Magpie](#optiscaler-and-magpie) | tool-app | ? | ? | nvidia, amd | GPL-3.0 (both) | active |
| [Qualcomm AI Hub super-resolution models (QuickSRNet, SESR-M5, XLSR)](#qualcomm-ai-hub-super-resolution-models-quicksrnet-sesr-m5-xlsr) | neural-model | 0.1 GB | ≤16 GB | phone, npu, cpu | BSD-3-Clause (QuickSRNetSmall card) | maintained |
| [RIFE (rife-ncnn-vulkan and Practical-RIFE)](#rife-rife-ncnn-vulkan-and-practical-rife) | neural-model | 2 GB | ≤16 GB | nvidia, amd, apple, cpu | MIT (both repos) | maintained |
| [Snapdragon Game Super Resolution (SGSR 1 and 2)](#snapdragon-game-super-resolution-sgsr-1-and-2) | classical-method | 0.5 GB | ≤16 GB | phone | BSD-3-Clause | maintained |

## Entries

### Adreno Neural Fusion (ANF) SDK

**library** · by Qualcomm · n/a (no weights listed in the repo) params · memory need unknown · runs on phone, npu · licence: BSD-3-Clause public headers; precompiled libanf.so under the QTI No-Login Binary License (closed binary, free to download) · released 2026-09 · active

- **What it does:** Android SDK providing neural super resolution (temporal upscaler) and frame generation (one interpolated frame between rendered frames) for Vulkan games. Devices with Adreno matrix cores run inference on the GPU; others may route through the NPU.
- **Good at:** The Snapdragon counterpart to Arm's neural tools, with a public repo of headers, docs and a Vulkan sample.
- **Weak at:** Closed runtime binary with no model weights published; supported hardware is Snapdragon 8 Elite Gen 6 and above at launch; the repo has three commits.
- **Links:** [Repo](https://github.com/SnapdragonGameStudios/adreno-neural-fusion) · [Home](https://www.qualcomm.com/developer/blog/2026/09/introducing-adreno-neural-fusion-sdk-for-snapdragon-mobile-platforms)
- **Popularity:** 44 GitHub stars
- **Discussions that name it:** [1](https://github.com/SnapdragonGameStudios/adreno-neural-fusion/issues/1)

### AMD FidelityFX SDK (FSR 2, FSR 3, FSR 4 / Redstone)

**library** · by AMD · FSR 2 and FSR 3 have no network; FSR 4 ML upscaler and ML frame generation are neural params · memory need unknown · runs on amd, nvidia · licence: MIT for the samples; SDK binary and ML model terms not stated on the page. FSR 2.2.1 repo is permissive (MIT-like) · released 2022-06 · active

- **What it does:** Open upscaler and frame-generation SDK for DirectX 12 and Vulkan. The 2.4.0 'Redstone' SDK lists FSR Upscaler 3.1.6, ML-Upscaler (FSR 4) 4.1.2, Frame Generation 3.1.6 and an ML Frame Generation 4.0.2 component. FSR 4 per OptiScaler's README is officially RDNA3 or RDNA4 desktop GPUs only.
- **Good at:** The widely used open baseline for game upscaling; FSR 2.2 is the ancestor of Arm ASR.
- **Weak at:** Not a mobile SDK (Android is not mentioned); the ML parts' openness is unclear from the page; desktop-GPU oriented.
- **Research note (no link, unverified):** Listed here because Arm ASR and OptiScaler are built on it.
- **Links:** [Repo](https://github.com/GPUOpen-LibrariesAndSDKs/FidelityFX-SDK)
- **Popularity:** 1,912 GitHub stars
- **Discussions that name it:** [1](https://github.com/GPUOpen-LibrariesAndSDKs/FidelityFX-SDK/issues/65) · [2](https://github.com/GPUOpen-LibrariesAndSDKs/FidelityFX-SDK/issues/164) · [3](https://github.com/GPUOpen-LibrariesAndSDKs/FidelityFX-SDK/issues/124) · [4](https://github.com/GPUOpen-LibrariesAndSDKs/FidelityFX-SDK/issues/137) · [5](https://github.com/GPUOpen-LibrariesAndSDKs/FidelityFX-SDK/issues/73)

### Anime4K

**neural-model** · by bloc97 (community) · tiny shader CNNs (sizes not stated) params · needs about 0.5 GB of memory (estimate) · runs on nvidia, amd, apple, browser · licence: MIT · released 2019 · maintained

- **What it does:** Real-time anime upscaling and denoising as GLSL shaders (v3 adds line-art CNN upscalers), with setup guides for mpv, Plex and IINA and community ports to WebGPU, Metal, Rust, C++ and PyTorch.
- **Good at:** Runs in real time on modest GPUs inside video players and in the browser; very small.
- **Weak at:** Aimed at anime video, not 3D game frames; mobile is not covered on the page.
- **What people say:** mpv users often struggle to get the GLSL shaders running, such as a black screen in fullscreen, and one shared an mpv config that made them work. An mpv-android user hit a blue screen that was fixed by rewriting the max and min calls as vec4 versions, and another finds denoise artifacts in some areas.
- **Links:** [Repo](https://github.com/bloc97/Anime4K)
- **Discussion:** [1](https://github.com/bloc97/Anime4K/issues/62) · [2](https://github.com/bloc97/Anime4K/issues/66) · [3](https://github.com/bloc97/Anime4K/issues/99) · [4](https://github.com/bloc97/Anime4K/issues/104)
- **Popularity:** 21,714 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Anime4K is a set of open-source, high-quality real-time anime upscaling/denoising algorithms that can be implemented in any programming language.” “Anime4K is optimized for native 1080p anime encoded with h.264, h.265 or VC-1.” [source](https://github.com/bloc97/Anime4K)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50676568) · [2](https://news.ycombinator.com/item?id=40038535) · [3](https://news.ycombinator.com/item?id=41766579)

### Arm Accuracy Super Resolution (ASR)

**classical-method** · by Arm · n/a (no neural network) params · needs about 0.5 GB of memory (estimate) · runs on phone · licence: MIT · released 2024-03 · maintained

- **What it does:** Mobile-tuned temporal upscaler derived from AMD FSR 2 v2.2.2; ships as an Unreal Engine plugin and a generic library for custom engines. Arm's NSS paper compares against it.
- **Good at:** Open, MIT, works on current Mali and other mobile GPUs today with no neural hardware.
- **Weak at:** Hand-tuned heuristics, so more ghosting than neural methods; Arm's speed claims are vendor numbers only; the repo has four commits and no tagged releases.
- **What people say:** One user asked whether a Unity plugin exists, since the project ships as an Unreal Engine plugin and a generic library.
- **Links:** [Repo](https://github.com/arm/accuracy-super-resolution) · [Home](https://developer.arm.com/community/arm-community-blogs/b/mobile-graphics-and-gaming-blog/posts/introducing-arm-accuracy-super-resolution)
- **Discussion:** [1](https://github.com/arm/accuracy-super-resolution/issues/1)
- **Popularity:** 117 GitHub stars

### Arm Neural Frame Rate Upscaling (NFRU)

**neural-model** · by Arm · n/a (not stated) params · memory need unknown · runs on phone, npu, nvidia, amd · licence: Arm AI Model Community License v1.0; source code Apache-2.0 · released 2026 · active

- **What it does:** Generates the frame between two rendered frames to raise frame rate up to 2x. Internally optical flow estimation, frame generation and frame pacing; shadows and particles without motion vectors use a Vulkan optical-flow extension. Combined with NSS at 2x, Arm says only one eighth of pixels need rendering.
- **Good at:** Open weights plus an Unreal plugin and a Learning Path that uses Arm's Project Moku sample for evaluating visual quality and frame pacing.
- **Weak at:** Assumes linear motion between the two frames; not suited to retraining on non-deterministic scenes because training needs two aligned render passes; under active development, and Arm lists it in an early-access programme.
- **Research note (no link, unverified):** Arm describes quality as improving as the training dataset grows.
- **Links:** [Hugging Face](https://huggingface.co/Arm/neural-frame-rate-upscaling) · [Home](https://developer.arm.com/mobile-graphics-and-gaming/neural-graphics)
- **Popularity:** 8 Hugging Face likes · 408 recent downloads · licence on record: other

### Arm Neural Graphics Model Gym

**library** · by Arm · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2025-08 · active

- **What it does:** Python toolkit to train, fine-tune, evaluate and quantise neural graphics models (NSS, NFRU or your own) and export them to the VGF format used by Vulkan ML extensions, with fp32, QAT int8 and PTQ int8 options.
- **Good at:** The route to retrain NSS on your own game content; open licence.
- **Weak at:** Labelled beta; needs Ubuntu 22.04 or later, Python 3.11 to 3.13, an NVIDIA GPU and CUDA 13.1.1 or newer; hardware requirements for training are well above the 16 GB inference target.
- **Research note (no link, unverified):** Small project (96 stars, 242 commits).
- **Links:** [Repo](https://github.com/arm/neural-graphics-model-gym)
- **Popularity:** 96 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Neural Graphics Model Gym is a Python® toolkit for developing real-time Neural Graphics machine learning models.” [source](https://github.com/arm/neural-graphics-model-gym)
- **Discussions that name it:** [1](https://github.com/arm/neural-graphics-model-gym/issues/122)

### Arm Neural Super Sampling (NSS)

**neural-model** · by Arm · n/a (not stated; three quality modes: high, mid, low) params · memory need unknown · runs on phone, npu, nvidia, amd · licence: Arm AI Model Community License v1.0 (permits retraining on your own content); source code Apache-2.0 · released 2025-08 · active

- **What it does:** A temporal upscaler: takes low-resolution colour, motion vectors and frame history and outputs a higher-resolution frame; Arm says 540p can become 1080p with up to 50% GPU time saved. Pretrained weights and a compiled VGF model are on Hugging Face, with Unreal Engine integration.
- **Good at:** Open weights you may retrain on your own game's frames; designed to run on a mobile GPU's neural accelerator; v1 added a new architecture with three cost settings.
- **Weak at:** Needs accurate motion vectors, struggles below about 10 FPS with fast camera movement; the low setting shows flicker and motion artefacts; real silicon with the Vulkan ML extensions is only starting to ship, so most people run it in emulation; model size not stated.
- **What people say:** Arm's own post says the Unreal plugin uses software emulation so its speed does not reflect real hardware.
- **Links:** [Hugging Face](https://huggingface.co/Arm/neural-super-sampling) · [Repo](https://github.com/arm/neural-graphics-model-gym) · [Home](https://developer.arm.com/mobile-graphics-and-gaming/neural-graphics)
- **Discussion:** [1](https://huggingface.co/Arm/neural-super-sampling/discussions)
- **Popularity:** 96 GitHub stars · 46 Hugging Face likes · 507 recent downloads · licence on record: other
- **When to use it, from the project's page** (picked by a model, not rewritten): “NSS is particularly suited for mobile gaming, XR, and other power-constrained graphics use cases.” [source](https://huggingface.co/Arm/neural-super-sampling)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44915138) · [2](https://github.com/arm/neural-graphics-model-gym/issues/122)

### Lossless Scaling

**tool-app** · by THS (Steam) · n/a (proprietary LSFG model) params · memory need unknown · runs on nvidia, amd · licence: paid proprietary app, US$6.99 on Steam; closed source · released 2019 · active

- **What it does:** A Windows utility (community port on Linux) that applies frame generation (LSFG 3, a proprietary ML model, fixed or adaptive multiplier) and upscaling (LS1, FSR, NIS, Anime4K, integer scaling) to any windowed or borderless game, with an option to offload to a second GPU.
- **Good at:** Works on any game without engine support; low-power-GPU mode; very popular on Steam handhelds and older cards.
- **Weak at:** Closed source and paid; windowed and borderless only; no motion vectors, so artefacts on HUD and fast motion; Windows-only officially.
- **What people say:** Steam page shows 'Very Positive' with 93% of 17,157 English reviews positive.
- **Links:** [Home](https://store.steampowered.com/app/993090/Lossless_Scaling/)
- **Discussion:** [1](https://store.steampowered.com/app/993090/Lossless_Scaling/)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50597119) · [2](https://news.ycombinator.com/item?id=49833873) · [3](https://news.ycombinator.com/item?id=46441779) · [4](https://news.ycombinator.com/item?id=44469636)

### OptiScaler and Magpie

**tool-app** · by community (cdozdil / OptiScaler; Blinue / Magpie) · n/a (wrappers around upscalers) params · memory need unknown · runs on nvidia, amd · licence: GPL-3.0 (both) · released unknown · active

- **What it does:** OptiScaler sits between a game and its DLSS, FSR or XeSS integration so you can swap in FSR 2.x to 4.x or XeSS and add frame generation (FSR-FG, XeFG) with an overlay; it has Windows and Linux setup scripts. Magpie is a Windows window upscaler offering Anime4K, FSR and CRT shaders.
- **Good at:** Free, open source, extends upscaling to cards and games the vendor tools skip.
- **Weak at:** OptiScaler warns against use in online games because of anti-cheat risk; neither targets phones.
- **Research note (no link, unverified):** OptiScaler has 13.2k stars; Magpie has about 3k commits and 114 open issues.
- **Links:** [Repo](https://github.com/optiscaler/OptiScaler) · [Home](https://github.com/Blinue/Magpie)
- **Popularity:** 13,252 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/optiscaler/OptiScaler/issues/248) · [2](https://github.com/optiscaler/OptiScaler/issues/781) · [3](https://github.com/optiscaler/OptiScaler/issues/9)

### Qualcomm AI Hub super-resolution models (QuickSRNet, SESR-M5, XLSR)

**neural-model** · by Qualcomm · very small (QuickSRNet Small is designed to sharpen in real time on phones; sizes not stated on card) params · needs about 0.1 GB of memory (estimate) · runs on phone, npu, cpu · licence: BSD-3-Clause (QuickSRNetSmall card) · released unknown · maintained

- **What it does:** Tiny single-image upscalers exported for Qualcomm devices as ONNX, TFLite and QNN with float and w8a8 variants. These are image super-resolution nets, not temporal game upscalers, but are the open small networks closest to real-time use on a phone NPU.
- **Good at:** Ready-made quantised TFLite and ONNX files, regular releases (the cards were updated 2026-12-02).
- **Weak at:** No motion vectors or temporal reuse, so not a game upscaler; spatial only.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/qualcomm/QuickSRNetSmall)
- **Family** (as declared on Hugging Face): others here built on it: [QuickSRNetSmall int8 for Arm Ethos-U (ExecuTorch)](../tiny-tinyml-on-device/tiny-super-resolution.md#quicksrnetsmall-int8-for-arm-ethos-u-executorch)
- **Popularity:** 3 Hugging Face likes · 308 recent downloads · licence on record: bsd-3-clause
- **How it works, from the project's page** (picked by a model, not rewritten): “QuickSRNet Small is designed for upscaling images on mobile platforms to sharpen in real-time.” [source](https://huggingface.co/qualcomm/QuickSRNetSmall)

### RIFE (rife-ncnn-vulkan and Practical-RIFE)

**neural-model** · by hzwer (RIFE, Practical-RIFE); nihui (ncnn-Vulkan port) · small (a few million parameters per model; exact size not read) params · needs about 2 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: MIT (both repos) · released 2020-11 · maintained

- **What it does:** Real-time intermediate flow estimation: given two frames, produces the middle frame. rife-ncnn-vulkan gives portable executables on Windows, Linux and macOS using Intel, AMD or NVIDIA via Vulkan with no CUDA; Practical-RIFE offers newer PyTorch models (4.25 recommended default, 4.26 from 2024-09) and lite variants.
- **Good at:** The practical open frame-interpolation engine; most video frame-doubling tools wrap it; Vulkan build needs no PyTorch.
- **Weak at:** Works on video offline or near-real-time, not inside a game engine; no motion-vector input, so artefacts on HUD and fast particles; Android is not mentioned in the ncnn repo.
- **What people say:** Users report the PyTorch/CUDA version of RIFE runs much faster than the ncnn/Vulkan build on NVIDIA cards when compared in Flowframes. Others ask for newer model versions, ensemble mode in the ncnn tool, and a VapourSynth or Avisynth filter.
- **Links:** [Repo](https://github.com/nihui/rife-ncnn-vulkan) · [Home](https://github.com/hzwer/Practical-RIFE)
- **Discussion:** [1](https://github.com/nihui/rife-ncnn-vulkan/issues/22) · [2](https://github.com/nihui/rife-ncnn-vulkan/issues/56) · [3](https://github.com/nihui/rife-ncnn-vulkan/issues/66) · [4](https://github.com/nihui/rife-ncnn-vulkan/issues/11) · [5](https://github.com/nihui/rife-ncnn-vulkan/issues/67)
- **Popularity:** 1,147 GitHub stars · licence on record: MIT

### Snapdragon Game Super Resolution (SGSR 1 and 2)

**classical-method** · by Qualcomm · n/a (no neural network) params · needs about 0.5 GB of memory (estimate) · runs on phone · licence: BSD-3-Clause · released 2023-06 · maintained

- **What it does:** SGSR 1 is a single-pass spatial upscaler and sharpener; SGSR 2 (2024-10) is a temporal upscaler using depth, colour and motion vectors with Lanczos upscaling. Variants include 2-pass and 3-pass compute and fragment-shader versions tuned for Adreno. GLSL, HLSL, an Unreal plugin and Vulkan and OpenGL ES samples are in the repo.
- **Good at:** Open and drop-in for Android games, designed around Adreno's tile-based renderer; Qualcomm's figure is about 1 to 2 ms per frame on a Snapdragon 8 Gen 3 (vendor claim).
- **Weak at:** Non-ML, so quality is limited by heuristics; tuned for Adreno; 13 commits and 7 open issues, last release 2.0.0 in 2024-10.
- **What people say:** One user reports that the mobile fragment shader made their upscaled image darker when run on a Pico4 headset under OpenGL ES 3.0, going from 1080p to 4K.
- **Links:** [Repo](https://github.com/SnapdragonStudios/snapdragon-gsr) · [Home](https://www.qualcomm.com/developer/blog/2024/10/introducing-snapdragon-game-super-resolution-2)
- **Discussion:** [1](https://github.com/SnapdragonGameStudios/snapdragon-gsr/issues/1)
- **Popularity:** 427 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Snapdragon™ Game Studios developed Snapdragon™ Game Super Resolution 1 (Snapdragon™ GSR 1 or SGSR1), which integrates upscaling and sharpening in one single GPU shader pass.” [source](https://github.com/SnapdragonStudios/snapdragon-gsr)

## Where to watch

- developer.arm.com neural-graphics pages, github.com/arm and huggingface.co/Arm
- github.com/SnapdragonStudios and SnapdragonGameStudios for SGSR and Adreno Neural Fusion
- Khronos ML extensions for Vulkan (VK_ARM_tensors, VK_ARM_data_graph) as they stabilise
- r/hardware, r/emulation and Android gaming forums for first real-device reports (not read)
