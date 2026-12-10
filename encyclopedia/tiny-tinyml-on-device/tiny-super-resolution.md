# Tiny super-resolution

*Family: [Tiny, TinyML & on-device](README.md) · 30 entries · maturity: mature · researched 2026-12-02*

Upscales images or video with very small models or classical filters that run in real time on a phone, microcontroller-class NPU, browser or video player.

**Uses:** real-time video upscaling in mpv and games; on-phone photo enlargement; embedded camera previews; mobile gaming upscaling and low-power graphics

## State of play

At the tiny end, vendor models are only tens of thousands of parameters: Qualcomm's XLSR (28K), QuickSRNet Small (33K) and SESR-M5 (343K) come with ONNX and int8 exports, and Arm has an int8 ExecuTorch build of QuickSRNet Small for an Ethos-U85 NPU board. Arm's Neural Super Sampling is a new mobile-GPU temporal upscaler for games under a custom permissive community licence. On the desktop, the long-standing practical answers are Real-ESRGAN's compact models (general-x4v3 and the anime video model), Anime4K and mpv shaders for real-time video, waifu2x and Real-CUGAN for anime art, and the ncnn Vulkan binaries that run on any GPU. Research small-SR networks (SPAN, RLFN, SAFMN) win efficiency challenges but are used less in apps. The community debates sharpening versus invented detail, and licence mixes (AGPL apps, non-commercial community models) are the usual trap. Heavier restorers now fit 16 GB too: SwinIR and Swin2SR at about 12M, AuraSR at 618M and SeedVR2-3B for video.

## What's still missing

No standard open benchmark for real-time perceptual quality on small models; many community upscalers are non-commercial. Few tiny SR models target audio-visual codecs or text-heavy screenshots.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AMD FidelityFX SDK (FSR upscalers, MIT)](#amd-fidelityfx-sdk-fsr-upscalers-mit) | library | 0.1 GB | ≤16 GB | nvidia, amd, cpu | MIT | active |
| [Anime4K](#anime4k) | classical-method | 0.1 GB | ≤16 GB | nvidia, amd, apple, phone, browser, cpu | MIT | maintained |
| [AnimeJaNai (mpv 2x anime upscaler)](#animejanai-mpv-2x-anime-upscaler) | tool-app | 4 GB | ≤16 GB | nvidia, amd | CC BY-NC-SA 4.0 (non-commercial) | active |
| [Arm Neural Super Sampling (NSS) v1](#arm-neural-super-sampling-nss-v1) | neural-model | 50 MB | ≤16 GB | phone, npu | Arm AI Model Community License (permissive, custom; shown as 'other') | active |
| [AuraSR v2](#aurasr-v2) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [OpenCV dnn_superres (EDSR, ESPCN, FSRCNN, LapSRN)](#opencv-dnn_superres-edsr-espcn-fsrcnn-lapsrn) | library | 0.2 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [OpenModelDB, Spandrel and chaiNNer (model registry and runners)](#openmodeldb-spandrel-and-chainner-model-registry-and-runners) | tool-app | 2 GB | ≤16 GB | nvidia, amd, apple, cpu | GPL-3.0 (OpenModelDB, chaiNNer) and MIT (Spandrel) | active |
| [QuickSRNet Small / Medium / Large (Qualcomm AI Hub)](#quicksrnet-small--medium--large-qualcomm-ai-hub) | neural-model | 0 MB | ≤16 GB | phone, npu, cpu | BSD-3-Clause | active |
| [QuickSRNetSmall int8 for Arm Ethos-U (ExecuTorch)](#quicksrnetsmall-int8-for-arm-ethos-u-executorch) | neural-model | 0 MB | ≤16 GB | npu, mcu, phone | BSD-3-Clause | active |
| [Real-ESRGAN compact models (realesr-general-x4v3, realesr-animevideov3)](#real-esrgan-compact-models-realesr-general-x4v3-realesr-animevideov3) | neural-model | 0.5 GB | ≤16 GB | nvidia, amd, apple, cpu, phone, browser | BSD-3-Clause | maintained |
| [Real-ESRGAN x4plus](#real-esrgan-x4plus) | neural-model | 1 GB | ≤16 GB | nvidia, amd, apple, cpu, browser | BSD-3-Clause | maintained |
| [SAFMN (spatially-adaptive feature modulation)](#safmn-spatially-adaptive-feature-modulation) | neural-model | 0.1 GB | ≤16 GB | nvidia, cpu | no licence file detected | maintained |
| [SeedVR2-3B](#seedvr2-3b) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [SESR-M5 (Qualcomm AI Hub)](#sesr-m5-qualcomm-ai-hub) | neural-model | 1 MB | ≤16 GB | phone, npu, cpu | BSD-3-Clause | active |
| [SPAN (Swift Parameter-free Attention Network)](#span-swift-parameter-free-attention-network) | neural-model | 0.1 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [super-image (EDSR, MSRN and other small SR models)](#super-image-edsr-msrn-and-other-small-sr-models) | library | 0.3 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [Swin2SR (Transformers port)](#swin2sr-transformers-port) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [Upscayl](#upscayl) | tool-app | 2 GB | ≤16 GB | nvidia, amd, apple, cpu | AGPL-3.0 (free open-source desktop app) | active |
| [Video2X](#video2x) | tool-app | 2 GB | ≤16 GB | nvidia, amd, cpu | AGPL-3.0 | maintained |
| [waifu2x (ncnn Vulkan and nunif)](#waifu2x-ncnn-vulkan-and-nunif) | neural-model | 0.5 GB | ≤16 GB | nvidia, amd, apple, cpu | MIT | maintained |
| [XLSR (Qualcomm AI Hub)](#xlsr-qualcomm-ai-hub) | neural-model | 0 MB | ≤16 GB | phone, npu, cpu | BSD-3-Clause | active |
| [AMD FSR 1.0 and NVIDIA Image Scaling (spatial upscalers)](#amd-fsr-10-and-nvidia-image-scaling-spatial-upscalers) | classical-method | 0.1 GB | ≤16 GB | nvidia, amd, cpu | MIT-style permissive (both) | stale |
| [BasicSR (training toolbox)](#basicsr-training-toolbox) | library | 4 GB | ≤16 GB | nvidia | Apache-2.0 | stale |
| [FSRCNN (and FSRCNNX shaders)](#fsrcnn-and-fsrcnnx-shaders) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia | GPL-3.0 (TensorFlow port) | superseded |
| [mpv-prescalers (RAVU, NNEDI3-style shaders)](#mpv-prescalers-ravu-nnedi3-style-shaders) | classical-method | 0.1 GB | ≤16 GB | nvidia, amd, apple, cpu | LGPL | stale |
| [Real-CUGAN](#real-cugan) | neural-model | 1 GB | ≤16 GB | nvidia, amd, cpu | MIT | stale |
| [Real-ESRGAN ncnn Vulkan (portable executables)](#real-esrgan-ncnn-vulkan-portable-executables) | tool-app | 1 GB | ≤16 GB | nvidia, amd, apple, cpu | MIT | stale |
| [realsr-ncnn-vulkan](#realsr-ncnn-vulkan) | tool-app | 1 GB | ≤16 GB | nvidia, amd, apple, cpu | MIT | stale |
| [RLFN (Residual Local Feature Network)](#rlfn-residual-local-feature-network) | neural-model | 0.1 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | stale |
| [SwinIR](#swinir) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |

## Entries

### AMD FidelityFX SDK (FSR upscalers, MIT)

**library** · by AMD · n/a (FSR 4 upscaler is a small ML model) params · needs about 0.1 GB of memory (estimate) · runs on nvidia, amd, cpu · licence: MIT · released 2024 · active

- **What it does:** AMD's open FSR samples and SDK include temporal FSR upscalers (versions 2.3.x and 3.1.x) and an ML upscaler (4.x), for game engines rather than still photos.
- **Good at:** Real-time game upscaling; temporal versions run on any recent GPU.
- **Weak at:** Needs engine integration (motion vectors, depth); not a drop-in photo upscaler.
- **Research note (no link, unverified):** Repo shows about 1.9k stars and 140 open issues; first-pass entry covers the older FSR 1.0 spatial version.
- **Links:** [Repo](https://github.com/GPUOpen-LibrariesAndSDKs/FidelityFX-SDK)
- **Popularity:** 1,912 GitHub stars

### Anime4K

**classical-method** · by bloc97 and community · needs about 0.1 GB of memory (estimate) · runs on nvidia, amd, apple, phone, browser, cpu · licence: MIT · released 2019 · maintained

- **What it does:** A set of simple real-time GLSL shaders (including small CNN variants) for upscaling and denoising anime in mpv, browsers and some TV boxes.
- **Good at:** Real-time on modest GPUs, no install beyond a shader file.
- **Weak at:** Sharp lines can look unnatural; mpv-android shader compile problems; not for photos.
- **What people say:** HN readers said edges and lines can look unnatural and asked why 1080p to 4K is impressive. GitHub issues show people tuning denoise presets and fixing Android shader compile errors.
- **Links:** [Repo](https://github.com/bloc97/Anime4K)
- **Discussion:** [1](https://news.ycombinator.com/item?id=20698721) · [2](https://github.com/bloc97/Anime4K/issues/104) · [3](https://github.com/bloc97/Anime4K/issues/99)
- **Popularity:** 21,714 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Anime4K is a set of open-source, high-quality real-time anime upscaling/denoising algorithms that can be implemented in any programming language.” “Anime4K is optimized for native 1080p anime encoded with h.264, h.265 or VC-1.” [source](https://github.com/bloc97/Anime4K)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=39252264) · [2](https://news.ycombinator.com/item?id=40038535) · [3](https://news.ycombinator.com/item?id=41766579) · [4](https://news.ycombinator.com/item?id=50676568)

### AnimeJaNai (mpv 2x anime upscaler)

**tool-app** · by the-database · needs about 4 GB of memory (estimate) · runs on nvidia, amd · licence: CC BY-NC-SA 4.0 (non-commercial) · released 2023 · active

- **What it does:** ONNX 2x upscaling models plus a custom mpv build that upscales 1080p anime to 4K in real time with TensorRT or DirectML.
- **Good at:** High-quality real-time anime upscaling for personal viewing.
- **Weak at:** Non-commercial licence and a GPU requirement.
- **Research note (no link, unverified):** Active community around a Discord server for pre-release models.
- **Links:** [Repo](https://github.com/the-database/mpv-upscale-2x_animejanai)
- **Popularity:** 818 GitHub stars

### Arm Neural Super Sampling (NSS) v1

**neural-model** · by Arm · needs about 50 MB of memory (estimate) · runs on phone, npu · licence: Arm AI Model Community License (permissive, custom; shown as 'other') · released 2025-08 · active

- **What it does:** A temporal super-sampling network for mobile games: renders low resolution and reconstructs a higher-resolution frame using depth and motion, with high, mid and low quality modes. A retraining toolkit (Neural Graphics Model Gym) lets studios retrain on their own art.
- **Good at:** Designed for mobile GPUs with neural accelerators; retrainable.
- **Weak at:** Needs engine integration and motion vectors; not a drop-in image upscaler.
- **What people say:** Hacker News posts about it drew almost no comments so far.
- **Links:** [Hugging Face](https://huggingface.co/Arm/neural-super-sampling) · [Repo](https://github.com/arm/neural-graphics-model-gym)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45141036)
- **Popularity:** 96 GitHub stars · 46 Hugging Face likes · 507 recent downloads · licence on record: other
- **When to use it, from the project's page** (picked by a model, not rewritten): “NSS is particularly suited for mobile gaming, XR, and other power-constrained graphics use cases.” [source](https://huggingface.co/Arm/neural-super-sampling)

### AuraSR v2

**neural-model** · by fal · 618M params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2024-08 · maintained

- **What it does:** A GAN-based 4x upscaler tuned to clean up AI-generated images.
- **Good at:** Sharp upscaling of generated images in a single pass.
- **Weak at:** Aimed at generated art; no video pipeline of its own.
- **Research note (no link, unverified):** 350 likes and use inside several community Spaces suggest steady hobbyist use.
- **Links:** [Hugging Face](https://hf.co/fal/AuraSR-v2)

### OpenCV dnn_superres (EDSR, ESPCN, FSRCNN, LapSRN)

**library** · by OpenCV community · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2018 · maintained

- **What it does:** A module in opencv_contrib that runs several classic small super-resolution networks through OpenCV's DNN engine with a few lines of code.
- **Good at:** No deep-learning framework needed, easy to ship in C++ or Python.
- **Weak at:** Dated models; ships separately in the contrib repository.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/opencv/opencv_contrib)
- **Popularity:** 10,247 GitHub stars · licence on record: Apache-2.0

### OpenModelDB, Spandrel and chaiNNer (model registry and runners)

**tool-app** · by chaiNNer organisation and community · needs about 2 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: GPL-3.0 (OpenModelDB, chaiNNer) and MIT (Spandrel) · released 2021 · active

- **What it does:** OpenModelDB catalogues 600+ community upscaling models with metadata and samples; Spandrel loads most of those architectures in one library; chaiNNer is the node-based GUI to chain them.
- **Good at:** The practical place to find a specialised small upscaler for a given content type.
- **Weak at:** Each listed model carries its own licence, often non-commercial.
- **Research note (no link, unverified):** The registry itself is the community signal.
- **Links:** [Repo](https://github.com/OpenModelDB/open-model-database) · [Home](https://github.com/chaiNNer-org/spandrel)
- **Popularity:** 569 GitHub stars · licence on record: GPL-3.0

### QuickSRNet Small / Medium / Large (Qualcomm AI Hub)

**neural-model** · by Qualcomm · 33K (Small), 436K (Large) params · needs about 0 MB of memory (estimate) · runs on phone, npu, cpu · licence: BSD-3-Clause · released 2024-02 · active

- **What it does:** Mobile-oriented real-time image sharpening and upscaling networks with float and int8 exports for several runtimes.
- **Good at:** Three size steps from tens of KB to under 2 MB, ready-exported.
- **Weak at:** Distortion-oriented upscaling rather than hallucinating fine texture.
- **Research note (no link, unverified):** Mostly consumed through Qualcomm's hub.
- **Links:** [Hugging Face](https://huggingface.co/qualcomm/QuickSRNetSmall) · [Repo](https://github.com/qualcomm/ai-hub-models)
- **Family** (as declared on Hugging Face): others here built on it: [QuickSRNetSmall int8 for Arm Ethos-U (ExecuTorch)](../tiny-tinyml-on-device/tiny-super-resolution.md#quicksrnetsmall-int8-for-arm-ethos-u-executorch)
- **Popularity:** 1,280 GitHub stars · 3 Hugging Face likes · 308 recent downloads · licence on record: bsd-3-clause
- **When to use it, from the project's page** (picked by a model, not rewritten): “QuickSRNet Small is designed for upscaling images on mobile platforms to sharpen in real-time.” [source](https://huggingface.co/qualcomm/QuickSRNetSmall)

### QuickSRNetSmall int8 for Arm Ethos-U (ExecuTorch)

**neural-model** · by Arm · 33K params · needs about 0 MB of memory (estimate) · runs on npu, mcu, phone · licence: BSD-3-Clause · released 2026-10 · active

- **What it does:** Qualcomm's QuickSRNetSmall quantised to int8 and exported as an ExecuTorch .pte for the Ethos-U85 NPU on an Alif Ensemble E8 (Cortex-M55) board; sibling builds target Raspberry Pi 5 and phones.
- **Good at:** A rare example of image super-resolution running on a microcontroller-class NPU with an open recipe.
- **Weak at:** Small tiles and modest scale; latency on the E8 board is still hundreds of milliseconds.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/Arm/qai-quicksrnetsmall-int8-ethos-u-executorch-alif-dk-e8)
- **Family** (as declared on Hugging Face): quantized from [Qualcomm AI Hub super-resolution models (QuickSRNet, SESR-M5, XLSR)](../generation-image-3d-animation/neural-rendering-for-games-on-mobile-arm-neural-super-sampling-neural-.md#qualcomm-ai-hub-super-resolution-models-quicksrnet-sesr-m5-xlsr)
- **Popularity:** 90 recent downloads · licence on record: bsd-3-clause

### Real-ESRGAN compact models (realesr-general-x4v3, realesr-animevideov3)

**neural-model** · by Xintao Wang (Tencent ARC) and community · 1.21M (general-x4v3) params · needs about 0.5 GB of memory (estimate) · runs on nvidia, amd, apple, cpu, phone, browser · licence: BSD-3-Clause · released 2021 · maintained

- **What it does:** The small variants of Real-ESRGAN: a compact VGG-style network for general photos and an extra-small anime-video model that also does x1 to x3. Exports exist for ONNX, LiteRT (Android), ncnn and GGUF.
- **Good at:** The sweet spot of speed and quality for phones, video frames and CPU fallbacks; many ports.
- **Weak at:** Can look over-sharpened or smooth faces and text; last upstream commit April 2024.
- **What people say:** Hacker News readers repeatedly point out Upscayl is a wrapper around Real-ESRGAN and that the output is sharper but loses some detail compared to commercial tools.
- **Links:** [Hugging Face](https://huggingface.co/litert-community/real-esrgan-x4v3-litert) · [Repo](https://github.com/xinntao/Real-ESRGAN) · [Home](https://huggingface.co/qualcomm/Real-ESRGAN-General-x4v3)
- **Discussion:** [1](https://news.ycombinator.com/item?id=32628761) · [2](https://news.ycombinator.com/item?id=39887931)
- **Popularity:** 37,881 GitHub stars · 2 Hugging Face likes · 1,126 recent downloads · licence on record: bsd-3-clause

### Real-ESRGAN x4plus

**neural-model** · by Xintao Wang (Tencent ARC) · 16.7M params · needs about 1 GB of memory (estimate) · runs on nvidia, amd, apple, cpu, browser · licence: BSD-3-Clause · released 2021 · maintained

- **What it does:** The full-size Real-ESRGAN generator for restoring real-world photos at 4x scale (64 MB float, about 17 MB w8a8 in Qualcomm's export).
- **Good at:** The default photo upscaler many tools bundle; plenty of weights and ports.
- **Weak at:** Slow on CPUs; invents texture; tiling needed for big images.
- **What people say:** A top Hacker News comment says the Upscayl app is 'just relabeled Real-ESRGAN', which is still 'a very good solution'.
- **Links:** [Hugging Face](https://huggingface.co/qualcomm/Real-ESRGAN-x4plus) · [Repo](https://github.com/xinntao/Real-ESRGAN)
- **Discussion:** [1](https://news.ycombinator.com/item?id=32628761)
- **Popularity:** 37,881 GitHub stars · 141 Hugging Face likes · 448 recent downloads · licence on record: bsd-3-clause
- **Discussions that name it:** [1](https://github.com/xinntao/Real-ESRGAN/issues/233) · [2](https://github.com/xinntao/Real-ESRGAN/issues/403)

### SAFMN (spatially-adaptive feature modulation)

**neural-model** · by Nanjing University of Science and Technology · needs about 0.1 GB of memory (estimate) · runs on nvidia, cpu · licence: no licence file detected · released 2023 · maintained

- **What it does:** ICCV 2023 efficient super-resolution network with demos on Hugging Face Spaces and a weights repo.
- **Good at:** A compact SR design that is easy to try in a hosted demo.
- **Weak at:** No licence file found in the repo.
- **What people say:** A GitHub user asked how the SAFM module was validated in the ablation study, whether removing it meant dropping it or swapping in another module, and how the feature-map visualizations were made.
- **Links:** [Repo](https://github.com/sunny2109/SAFMN)
- **Discussion:** [1](https://github.com/sunny2109/SAFMN/issues/3)
- **Popularity:** 399 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “SAFMN first transforms the input LR image into the feature space using a convolutional layer, performs feature extraction using a series of feature mixing modules (FMMs), and then reconstructs these extracted features by an upsampler module.” [source](https://github.com/sunny2109/SAFMN)

### SeedVR2-3B

**neural-model** · by ByteDance Seed · 3B params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-06 · active

- **What it does:** A one-step diffusion-transformer restorer for video and images; the 3B variant is the one that fits consumer cards.
- **Good at:** Restores detail on degraded video and stills without a long diffusion loop.
- **Weak at:** Needs a real GPU and plenty of VRAM; quantised community builds exist but the research did not verify them.
- **Research note (no link, unverified):** About 315K downloads, 150+ likes and dozens of community Spaces show strong hobbyist interest.
- **Links:** [Hugging Face](https://hf.co/ByteDance-Seed/SeedVR2-3B) · [Paper](https://arxiv.org/abs/2506.05301)
- **Family** (as declared on Hugging Face): others here built on it: [SeedVR2-7B (fp16)](../vision/photo-and-footage-restoration-and-colourisation.md#seedvr2-7b-fp16)

### SESR-M5 (Qualcomm AI Hub)

**neural-model** · by Qualcomm (from Arm Research SESR) · 343K params · needs about 1 MB of memory (estimate) · runs on phone, npu, cpu · licence: BSD-3-Clause · released 2024-02 · active

- **What it does:** A collapsible-linear-block super-resolution network that trains with wide blocks and collapses to a thin, fast inference network.
- **Good at:** Good efficiency for its size; int8 exports available.
- **Weak at:** Small networks smooth fine texture.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/qualcomm/SESR-M5)
- **Popularity:** 1 Hugging Face likes · 179 recent downloads · licence on record: bsd-3-clause
- **How it works, from the project's page** (picked by a model, not rewritten): “SESR M5 performs efficient on-device upscaling of images.” [source](https://huggingface.co/qualcomm/SESR-M5)

### SPAN (Swift Parameter-free Attention Network)

**neural-model** · by NTIRE efficient-SR challenge team · needs about 0.1 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2023-11 · maintained

- **What it does:** A lightweight super-resolution network that won an efficient-SR challenge in 2024 (a lighter SPAN-F variant placed in 2025), built on BasicSR.
- **Good at:** Among the most efficient accurate SR networks and widely adopted in community models.
- **Weak at:** Research code; checkpoints distributed via Google Drive.
- **What people say:** A user of the BasicSR port praised its speed and low memory use, but flagged that the default img_range of 255 is wrong for BasicSR's \[0,1\] input normalisation.
- **Links:** [Repo](https://github.com/hongyuanyu/SPAN) · [Paper](https://arxiv.org/abs/2311.12770)
- **Discussion:** [1](https://github.com/hongyuanyu/SPAN/issues/6)
- **Popularity:** 287 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “SPAN employs a novel parameter-free attention mechanism, which leverages symmetric activation functions and residual connections to enhance high-contribution information and suppress redundant information.” [source](https://github.com/hongyuanyu/SPAN)

### super-image (EDSR, MSRN and other small SR models)

**library** · by community (eugenesiow) · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2021 · maintained

- **What it does:** PyTorch package and Hugging Face models giving easy 2x, 3x and 4x upscaling with a set of lightweight pretrained networks.
- **Good at:** pip-install, two lines to upscale.
- **Weak at:** Models are classic benchmark-style networks, not real-world GAN quality.
- **Research note (no link, unverified):** The EDSR-base model is among the more-downloaded SR checkpoints on Hugging Face.
- **Links:** [Hugging Face](https://huggingface.co/eugenesiow/edsr-base) · [Repo](https://github.com/eugenesiow/super-image)
- **Popularity:** 196 GitHub stars · 15 Hugging Face likes · 45,119 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “You can use the pre-trained models for upscaling your images 2x, 3x and 4x.” [source](https://huggingface.co/eugenesiow/edsr-base)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=35136641)

### Swin2SR (Transformers port)

**neural-model** · by Conde et al. / community · 12.2M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2022-09 · maintained

- **What it does:** A SwinIR successor available directly in Hugging Face Transformers for x2 and x4 upscaling.
- **Good at:** Easy to load with a few lines of Transformers code.
- **Weak at:** Not fast on CPU; modest quality versus current GAN and diffusion options on real photos.
- **Research note (no link, unverified):** About 120K downloads and several community upscaler Spaces use it.
- **Links:** [Hugging Face](https://hf.co/caidas/swin2SR-classical-sr-x4-64) · [Paper](https://arxiv.org/abs/2209.11345)

### Upscayl

**tool-app** · by Upscayl community · needs about 2 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: AGPL-3.0 (free open-source desktop app) · released 2022-08 · active

- **What it does:** A free cross-platform GUI for AI image upscaling built on Real-ESRGAN ncnn models with custom model loading.
- **Good at:** The easiest way for non-technical users to upscale images locally.
- **Weak at:** A wrapper over existing models; no video; an HN user noticed it contacted a GitHub CDN every 45 seconds.
- **What people say:** HN threads call it a thin Real-ESRGAN wrapper but defend the value of a good UI; one says quality trails the commercial state of the art and another that it sharpens but loses detail.
- **Links:** [Repo](https://github.com/upscayl/upscayl) · [Home](https://upscayl.org)
- **Discussion:** [1](https://news.ycombinator.com/item?id=32628761) · [2](https://news.ycombinator.com/item?id=39887931)
- **Popularity:** 53,627 GitHub stars · licence on record: AGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Upscayl lets you enlarge and enhance low-resolution images using advanced AI algorithms.” [source](https://github.com/upscayl/upscayl)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Upscayl can enhance low resolution images and images that are pixelated but it cannot de-blur or do focus adjustment on your image.” [source](https://github.com/upscayl/upscayl)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “If your image is out-of-focus or totally blurred, Upscayl is not the right tool for it.” [source](https://github.com/upscayl/upscayl)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45719093) · [2](https://news.ycombinator.com/item?id=46133856)

### Video2X

**tool-app** · by k4yt3x · needs about 2 GB of memory (estimate) · runs on nvidia, amd, cpu · licence: AGPL-3.0 · released 2018 · maintained

- **What it does:** A C/C++ video upscaling and frame-interpolation pipeline (version 6 rewrite) wrapping Real-ESRGAN, Real-CUGAN and similar models for Windows and Linux.
- **Good at:** Offline batch video upscaling with a GUI.
- **Weak at:** AGPL; heavy compute per video.
- **What people say:** On the Upscayl HN threads, users asked for video support and were pointed to tools like this.
- **Links:** [Repo](https://github.com/k4yt3x/video2x)
- **Discussion:** [1](https://news.ycombinator.com/item?id=32628761)
- **Popularity:** 22,979 GitHub stars · licence on record: AGPL-3.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The precompiled binaries require CPUs with AVX2 support.” [source](https://github.com/k4yt3x/video2x)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44988392) · [2](https://news.ycombinator.com/item?id=39893877)

### waifu2x (ncnn Vulkan and nunif)

**neural-model** · by nagadomi, nihui · needs about 0.5 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: MIT · released 2015 · maintained

- **What it does:** The original CNN upscaler and denoiser for anime-style art, now continued as a PyTorch project (nunif); the ncnn Vulkan build runs on Intel, AMD, NVIDIA and Apple silicon.
- **Good at:** Clean line art and noise removal; the baseline everyone compares to.
- **Weak at:** Older architecture; less natural on photos.
- **What people say:** A Hacker News commenter says waifu2x is still much nicer for art, though another quoted a paper claiming it did poorly on anime video.
- **Links:** [Repo](https://github.com/nihui/waifu2x-ncnn-vulkan) · [Home](https://github.com/nagadomi/waifu2x)
- **Discussion:** [1](https://news.ycombinator.com/item?id=20698721)
- **Popularity:** 3,525 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9580466) · [2](https://news.ycombinator.com/item?id=9580906) · [3](https://news.ycombinator.com/item?id=9581281) · [4](https://news.ycombinator.com/item?id=9581519)

### XLSR (Qualcomm AI Hub)

**neural-model** · by Qualcomm · 28K params · needs about 0 MB of memory (estimate) · runs on phone, npu, cpu · licence: BSD-3-Clause · released 2024-02 · active

- **What it does:** A very small extra-light super-resolution network designed for real-time upscaling on phones; exports for ONNX and Qualcomm runtimes at 128 by 128 input tiles.
- **Good at:** Extremely small (115 KB float, about 46 KB w8a8); runs on NPUs and CPUs.
- **Weak at:** Quality is limited to what 28K parameters can do; Qualcomm export workflow is chip-oriented.
- **What people say:** A Hugging Face discussion shows a developer hitting a C++ runtime error on a Windows ARM64 Snapdragon laptop; little other community chatter.
- **Links:** [Hugging Face](https://huggingface.co/qualcomm/XLSR) · [Repo](https://github.com/qualcomm/ai-hub-models)
- **Discussion:** [1](https://huggingface.co/qualcomm/XLSR/discussions/1)
- **Popularity:** 1,280 GitHub stars · 16 Hugging Face likes · 427 recent downloads · licence on record: bsd-3-clause

### AMD FSR 1.0 and NVIDIA Image Scaling (spatial upscalers)

**classical-method** · by AMD; NVIDIA · needs about 0.1 GB of memory (estimate) · runs on nvidia, amd, cpu · licence: MIT-style permissive (both) · released 2021 · stale

- **What it does:** Non-ML spatial upscaling plus sharpening shaders that games and tools embed; they run on nearly any GPU.
- **Good at:** Near-zero cost and trivial integration with permissive code.
- **Weak at:** No learned detail; both repos last updated 2021 to 2022.
- **Research note (no link, unverified):** Used as the zero-cost comparison point for neural upscalers.
- **Links:** [Repo](https://github.com/GPUOpen-Effects/FidelityFX-FSR) · [Home](https://github.com/NVIDIAGameWorks/NVIDIAImageScaling)
- **Popularity:** 2,198 GitHub stars · licence on record: MIT

### BasicSR (training toolbox)

**library** · by XPixelGroup / xinntao · needs about 4 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2018 · stale

- **What it does:** The open-source PyTorch toolbox on which SPAN, ESRGAN, EDSR and many community upscalers are trained.
- **Good at:** The common training base for small SR networks.
- **Weak at:** Last commit May 2024.
- **What people say:** One commenter reports that installing BasicSR with pip on Windows under Anaconda failed with a metadata-generation error.
- **Links:** [Repo](https://github.com/XPixelGroup/BasicSR)
- **Discussion:** [1](https://news.ycombinator.com/item?id=33732634)
- **Popularity:** 8,432 GitHub stars · licence on record: Apache-2.0

### FSRCNN (and FSRCNNX shaders)

**neural-model** · by CUHK; TensorFlow port by igv · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia · licence: GPL-3.0 (TensorFlow port) · released 2016 · superseded

- **What it does:** Fast Super-Resolution CNN, the small three-stage network that popularised real-time learned upscaling; its trained weights were also converted to mpv shaders.
- **Good at:** Tiny and historically important baseline.
- **Weak at:** Superseded by newer light networks; repo last updated 2021.
- **Research note (no link, unverified):** Still shows up as the lightest learned option in video-player setups.
- **Links:** [Repo](https://github.com/igv/FSRCNN-TensorFlow)
- **Popularity:** 512 GitHub stars · licence on record: GPL-3.0

### mpv-prescalers (RAVU, NNEDI3-style shaders)

**classical-method** · by community (bjin) · needs about 0.1 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: LGPL · released 2018 · stale

- **What it does:** User shaders for mpv that prescale video using trained predictors (non-deep), with faster gather and compute variants.
- **Good at:** Light GPU cost and good edge handling for real-time video.
- **Weak at:** Last update January 2024; no learned texture.
- **Research note (no link, unverified):** Recommended in mpv setups as a cheaper alternative to heavy neural upscalers.
- **Links:** [Repo](https://github.com/bjin/mpv-prescalers)
- **Popularity:** 456 GitHub stars · licence on record: LGPL-3.0

### Real-CUGAN

**neural-model** · by Bilibili AI Lab · needs about 1 GB of memory (estimate) · runs on nvidia, amd, cpu · licence: MIT · released 2022 · stale

- **What it does:** Cascaded U-Net upscaler for anime images and video with several denoise strengths and 2x, 3x and 4x scales.
- **Good at:** Fast anime upscaling with tunable denoise.
- **Weak at:** Aimed at anime only; repo quiet since August 2023.
- **What people say:** One commenter, who used the anime upscalers in a video tool, says realcugan-ncnn-vulkan has given them pretty great results.
- **Links:** [Repo](https://github.com/bilibili/ailab)
- **Discussion:** [1](https://news.ycombinator.com/item?id=32633251)
- **Popularity:** 5,881 GitHub stars

### Real-ESRGAN ncnn Vulkan (portable executables)

**tool-app** · by community (xinntao, nihui) · needs about 1 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: MIT · released 2021 · stale

- **What it does:** Self-contained command-line builds of Real-ESRGAN on the ncnn engine using Vulkan, so no CUDA or Python is needed on Intel, AMD, NVIDIA or Apple GPUs.
- **Good at:** Runs anywhere with a Vulkan driver, easy to script with ffmpeg.
- **Weak at:** Last updated April 2022.
- **What people say:** A user on the Upscayl HN thread asked what Upscayl's ncnn fork changes from the original and found 'nothing substantial'.
- **Links:** [Repo](https://github.com/xinntao/Real-ESRGAN-ncnn-vulkan)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39887931)
- **Popularity:** 2,323 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44987329) · [2](https://news.ycombinator.com/item?id=39890030) · [3](https://news.ycombinator.com/item?id=32642713)

### realsr-ncnn-vulkan

**tool-app** · by nihui · needs about 1 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: MIT · released 2020 · stale

- **What it does:** ncnn Vulkan port of RealSR (kernel estimation and noise injection) for real-world photos.
- **Good at:** No CUDA or Python needed.
- **Weak at:** Last update July 2022; superseded by Real-ESRGAN for most uses.
- **Research note (no link, unverified):** Cited as the ancestor of the Real-ESRGAN ncnn builds.
- **Links:** [Repo](https://github.com/nihui/realsr-ncnn-vulkan)
- **Popularity:** 1,221 GitHub stars · licence on record: MIT

### RLFN (Residual Local Feature Network)

**neural-model** · by ByteDance (ByteESR) · 0.32M params · needs about 0.1 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2022-07 · stale

- **What it does:** An efficient SR network that took first place in the runtime track of the NTIRE 2022 challenge.
- **Good at:** Very small and fast for a learned upscaler.
- **Weak at:** Repo untouched since 2022.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/bytedance/RLFN)
- **Popularity:** 176 GitHub stars · licence on record: Apache-2.0

### SwinIR

**neural-model** · by Jingyun Liang et al. · 11.9M (classical x4) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2021-08 · stale

- **What it does:** A Swin-transformer restoration network for classical, lightweight and real-world super-resolution, plus denoising and JPEG artefact removal.
- **Good at:** High-quality upscaling at small size and one model family for several restoration jobs.
- **Weak at:** Slower than CNN compact models; repo last news is 2022.
- **Research note (no link, unverified):** A long-standing baseline that many newer tools still load; the repo has about 5.6k stars.
- **Links:** [Repo](https://github.com/JingyunLiang/SwinIR)
- **Popularity:** 5,643 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “In this paper, we propose a strong baseline model SwinIR for image restoration based on the Swin Transformer.” “SwinIR consists of three parts: shallow feature extraction, deep feature extraction and high-quality image reconstruction.” [source](https://github.com/JingyunLiang/SwinIR)
- **When to use it, from the project's page** (picked by a model, not rewritten): “We conduct experiments on three representative tasks: image super-resolution (including classical, lightweight and real-world image super-resolution), image denoising (including grayscale and color image denoising) and JPEG compression artifact reduction.” [source](https://github.com/JingyunLiang/SwinIR)

## Where to watch

- OpenModelDB
- NTIRE efficient super-resolution challenge reports (CVPR workshops)
- Qualcomm AI Hub and Arm Neural Graphics Model Gym
- mpv and Anime4K community threads
- r/ZZZ/r/StableDiffusion upscaler threads
- Hugging Face litert-community and Arm orgs
