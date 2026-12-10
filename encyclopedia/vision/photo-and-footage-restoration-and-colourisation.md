# Photo and footage restoration and colourisation

*Family: [Vision](README.md) · 24 entries · maturity: mature · researched 2026-12-02*

Cleans up damaged, noisy, blurry, compressed, hazy or black-and-white photos and video so they look closer to the original scene.

**Uses:** Repairing scanned family photos; Removing JPEG blockiness from old web images; Colourising black-and-white photos and film; Cleaning noisy phone or webcam video; Restoring faces in low-quality portraits

## State of play

Most of the models people actually run were published between 2020 and 2023 (SwinIR, Restormer, NAFNet, SCUNet, Real-ESRGAN, GFPGAN, CodeFormer, BasicVSR++) and are still the defaults inside desktop tools such as chaiNNer, Upscayl and Video2X. Several of the original research repos are now archived or untouched (DeOldify archived Oct 2024, Bringing-Old-Photos-Back-to-Life archived Oct 2026), so the practical story is community ports to ONNX, ncnn, LiteRT and GGUF rather than new official releases. Colourisation is the weakest area: DeOldify is frozen and DDColor is the usual newer pick, and both still guess colours rather than recover them. Video restoration models are heavier and fussier to install than image ones, and several have non-commercial licences (VRT, parts of CodeFormer). The open problem is trustworthy restoration: blind models can invent plausible detail, so results need a human eye for archival work.

## What's still missing

No open model reliably restores old photos end to end (scratches, fading, colour and faces) in one pass; no recent official successor to DeOldify with permissive weights and video support.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [chaiNNer](#chainner) | tool-app | 2 GB | ≤16 GB | nvidia, amd, apple, cpu | GPL-3.0 | active |
| [DDColor](#ddcolor) | neural-model | 2 GB | ≤16 GB | nvidia, cpu, phone, npu | Apache-2.0 (code and HF checkpoints) | maintained |
| [FLUX.1 Kontext dev (bf16)](#flux1-kontext-dev-bf16) | neural-model | 25 GB | 32 GB class | nvidia, apple | FLUX.1 non-commercial | active |
| [OpenModelDB](#openmodeldb) | library | ? | ? | nvidia, amd, apple, cpu | site GPL-3.0; each model has its own licence | active |
| [SCUNet](#scunet) | neural-model | 1 GB | ≤16 GB | nvidia, cpu, phone, apple | Apache-2.0 | maintained |
| [SeedVR2-7B (fp16)](#seedvr2-7b-fp16) | neural-model | 20 GB | 32 GB class | nvidia | see model card | active |
| [Upscayl](#upscayl) | tool-app | 2 GB | ≤16 GB | nvidia, amd, apple | AGPL-3.0 (free, open source) | active |
| [Video2X](#video2x) | tool-app | 4 GB | ≤16 GB | nvidia, amd, cpu | AGPL-3.0 | active |
| [BasicVSR++](#basicvsr) | neural-model | 6 GB | ≤16 GB | nvidia | Apache-2.0 | stale |
| [Bringing Old Photos Back to Life](#bringing-old-photos-back-to-life) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | MIT | superseded |
| [CodeFormer](#codeformer) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | NTU S-Lab License 1.0 (check terms before commercial use) | stale |
| [Colorful Image Colorization (eccv16 / siggraph17)](#colorful-image-colorization-eccv16--siggraph17) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | BSD-2-Clause | superseded |
| [DehazeFormer](#dehazeformer) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | MIT | stale |
| [DeOldify](#deoldify) | neural-model | 4 GB | ≤16 GB | nvidia | MIT | superseded |
| [DPIR (DRUNet)](#dpir-drunet) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | MIT | stale |
| [FBCNN](#fbcnn) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | stale |
| [GFPGAN](#gfpgan) | neural-model | 3 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | stale |
| [NAFNet](#nafnet) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | see LICENSE in repo (not stated on the page read) | stale |
| [PromptIR](#promptir) | neural-model | 4 GB | ≤16 GB | nvidia | unclear (LICENSE.md present, type not shown on the page read) | stale |
| [Real-ESRGAN](#real-esrgan) | neural-model | 2 GB | ≤16 GB | nvidia, amd, apple, cpu | BSD-3-Clause | stale |
| [RealBasicVSR](#realbasicvsr) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 | stale |
| [Restormer](#restormer) | neural-model | 4 GB | ≤16 GB | nvidia | MIT | stale |
| [SwinIR](#swinir) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | stale |
| [VRT (Video Restoration Transformer)](#vrt-video-restoration-transformer) | neural-model | 12 GB | ≤16 GB | nvidia | CC-BY-NC (non-commercial) for most of the project | superseded |

## Entries

### chaiNNer

**tool-app** · by chaiNNer community · n/a (loads PyTorch, NCNN, ONNX, TensorRT models) params · needs about 2 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: GPL-3.0 · released 2021 · active

- **What it does:** Node-graph editor for chaining restoration and upscaling models; PyTorch support goes through Spandrel so many architectures load.
- **Good at:** Building repeatable multi-model restoration pipelines such as denoise, then deblock, then upscale.
- **Weak at:** NCNN on some non-Nvidia GPUs can give all-black outputs; node-graph learning curve.
- **What people say:** One commenter calls it super cool, easy and deeply under-appreciated, noting that it predates much of the AI boom and grew out of ESRGAN upscaling communities. Another suggests it for running arbitrary upscaling models.
- **Links:** [Repo](https://github.com/chaiNNer-org/chaiNNer)
- **Discussion:** [1](https://news.ycombinator.com/item?id=36794014) · [2](https://news.ycombinator.com/item?id=46140330)
- **Popularity:** 6,214 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=33492128)

### DDColor

**neural-model** · by DAMO Academy (Alibaba) · tiny and large variants (counts not stated on repo page) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu, phone, npu · licence: Apache-2.0 (code and HF checkpoints) · released 2023-05 · maintained

- **What it does:** Dual-decoder colouriser for black-and-white photos with paper, artistic, ModelScope and tiny checkpoints plus ONNX export; Qualcomm and CoreML/LiteRT ports exist.
- **Good at:** Natural, vivid colours on a wide range of photos; the tiny model is cheap enough for phones.
- **Weak at:** Still guesses colour, so historical accuracy is not guaranteed; repo news stops January 2024.
- **What people say:** Open issues ask for video colourisation commands, Colab and Docker setups, and report a segfault and odd output from the artistic model.
- **Links:** [Hugging Face](https://huggingface.co/piddnad/ddcolor_paper_tiny) · [Repo](https://github.com/piddnad/DDColor) · [Paper](https://huggingface.co/papers/2212.11613)
- **Discussion:** [1](https://github.com/piddnad/DDColor/issues)
- **Popularity:** 1,524 GitHub stars · 1,993 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45149368)

### FLUX.1 Kontext dev (bf16)

**neural-model** · by Black Forest Labs · 12B params · needs about 25 GB of memory (estimate) · runs on nvidia, apple · licence: FLUX.1 non-commercial · released 2025-06 · active

- **What it does:** Instruction-based image editing; transformer is 23.8 GB bf16 (measured), text encoders can be offloaded.
- **Good at:** Prompted restoration, recolouring and retouch.
- **Weak at:** Non-commercial licence; GGUF Q8 fits smaller.
- **What people say:** Users ask how to transfer the style of one image to another and how to pass several input images so that one is the base and the others are added to it. One user reports it does not fit a 4090 at bf16 and used a 4-bit quant instead. One thread reports that the first pipe.to('cuda') call is very slow, while later calls are fast.
- **Links:** [Hugging Face](https://huggingface.co/black-forest-labs/FLUX.1-Kontext-dev)
- **Family** (as declared on Hugging Face): others here built on it: [FLUX.1 Kontext relighting LoRAs](../generation-image-3d-animation/image-relighting-ic-light-and-relighting-models.md#flux1-kontext-relighting-loras)
- **Discussion:** [1](https://huggingface.co/black-forest-labs/FLUX.1-Kontext-dev/discussions/53) · [2](https://huggingface.co/black-forest-labs/FLUX.1-Kontext-dev/discussions/44) · [3](https://huggingface.co/black-forest-labs/FLUX.1-Kontext-dev/discussions/52) · [4](https://huggingface.co/black-forest-labs/FLUX.1-Kontext-dev/discussions/60)
- **Popularity:** 2,962 Hugging Face likes · 139,677 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44507671) · [2](https://news.ycombinator.com/item?id=44388441)

### OpenModelDB

**library** · by community · n/a (672 listed models) params · memory need unknown · runs on nvidia, amd, apple, cpu · licence: site GPL-3.0; each model has its own licence · released 2023 · active

- **What it does:** Community catalogue of upscaling and restoration models filterable by purpose (JPEG, denoise, debanding, deblur, dehalo, colourisation) and architecture (ESRGAN, HAT, SPAN, RealPLKSR).
- **Good at:** Finding a purpose-trained model for a specific kind of damage, such as film grain or anime compression.
- **Weak at:** Quality and licences vary per model; many are hobbyist trained.
- **Research note (no link, unverified):** It states that models carry their own licences.
- **Links:** [Home](https://openmodeldb.info/)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46140330) · [2](https://news.ycombinator.com/item?id=41801030) · [3](https://news.ycombinator.com/item?id=38742302)

### SCUNet

**neural-model** · by Kai Zhang et al. (ETH / Nanjing Univ.) · 18M params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu, phone, apple · licence: Apache-2.0 · released 2022-03 · maintained

- **What it does:** Blind denoiser for real camera noise that mixes a Swin-transformer branch and a convolution branch in a UNet. Trained purely on synthetic degradations (Gaussian, Poisson, JPEG, sensor noise, resizing), so it works on unknown noise.
- **Good at:** General real-photo denoising without needing a noise level; a PSNR variant for clean results and a GAN variant for more texture.
- **Weak at:** Fine skin or low-contrast texture can be smoothed away with the noise; no official training code released.
- **What people say:** Issue titles show users asking for ONNX and TensorRT export (the most discussed thread), for the training code, and complaining that skin texture is indistinguishable from noise. There is also an open question about the licence of the pretrained weights.
- **Links:** [Hugging Face](https://huggingface.co/Binjia/scunet-color-real-psnr-litert) · [Repo](https://github.com/cszn/SCUNet) · [Paper](https://arxiv.org/abs/2203.13278)
- **Discussion:** [1](https://github.com/cszn/SCUNet/issues)
- **Popularity:** 839 GitHub stars · 815 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43576101)

### SeedVR2-7B (fp16)

**neural-model** · by ByteDance Seed · 7B params · needs about 20 GB of memory (estimate) · runs on nvidia · licence: see model card · released 2025-07 · active

- **What it does:** One-step diffusion-transformer restorer for images and video. fp16 weights 16.5 GB plus 0.5 GB VAE (numz repo, measured); fp8 is 8.2 GB and Q4 GGUF 4.8 GB, below the band.
- **Good at:** Sharp one-pass restoration of degraded photos and video.
- **Weak at:** Hallucinates texture; tiled VAE needed for large frames.
- **What people say:** Users report that the ComfyUI SeedVR2 nodes stopped working after a ComfyUI update, and a maintainer points to the native ComfyUI implementation. One thread reports the DiT loader re-downloads a model file that is already present, and another reports misaligned enlargements on certain images.
- **Links:** [Hugging Face](https://huggingface.co/numz/SeedVR2_comfyUI)
- **Family** (as declared on Hugging Face): fine-tuned from [SeedVR2 (3B and 7B)](../generation-video-music-sound/video-to-video-and-video-upscaling.md#seedvr2-3b-and-7b)
- **Discussion:** [1](https://huggingface.co/numz/SeedVR2_comfyUI/discussions/6) · [2](https://huggingface.co/numz/SeedVR2_comfyUI/discussions/3) · [3](https://huggingface.co/numz/SeedVR2_comfyUI/discussions/2)
- **Popularity:** 340 Hugging Face likes · 700,313 recent downloads · licence on record: apache-2.0

### Upscayl

**tool-app** · by Upscayl community · n/a (bundles Real-ESRGAN-family models) params · needs about 2 GB of memory (estimate) · runs on nvidia, amd, apple · licence: AGPL-3.0 (free, open source) · released 2022 · active

- **What it does:** Free desktop GUI for AI image upscaling for Windows, macOS and Linux using a Vulkan ncnn backend and custom community models.
- **Good at:** Click-through batch upscaling with no Python setup.
- **Weak at:** Needs a Vulkan-capable GPU; cannot fix blur or out-of-focus images.
- **Research note (no link, unverified):** The README itself warns that many integrated GPUs fail and points to a workaround issue.
- **Links:** [Repo](https://github.com/upscayl/upscayl)
- **Popularity:** 53,627 GitHub stars · licence on record: AGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Upscayl lets you enlarge and enhance low-resolution images using advanced AI algorithms.” [source](https://github.com/upscayl/upscayl)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Upscayl can enhance low resolution images and images that are pixelated but it cannot de-blur or do focus adjustment on your image.” “If your image is out-of-focus or totally blurred, Upscayl is not the right tool for it.” [source](https://github.com/upscayl/upscayl)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46133856) · [2](https://news.ycombinator.com/item?id=45719093)

### Video2X

**tool-app** · by K4YT3X · n/a (Real-ESRGAN, Real-CUGAN, Anime4K, RIFE) params · needs about 4 GB of memory (estimate) · runs on nvidia, amd, cpu · licence: AGPL-3.0 · released 2018 · active

- **What it does:** Video upscaling and frame interpolation framework rewritten in C/C++ in v6, with Windows installer, AppImage and containers.
- **Good at:** End-to-end upscaling of whole video files without scripting.
- **Weak at:** Needs AVX2 CPU and Vulkan GPU; models are upscalers rather than true restoration.
- **What people say:** One commenter used it to upscale an old, low-quality DVD anime and found it good enough for the job.
- **Links:** [Repo](https://github.com/k4yt3x/video2x)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44988392)
- **Popularity:** 22,979 GitHub stars · licence on record: AGPL-3.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The precompiled binaries require CPUs with AVX2 support.” [source](https://github.com/k4yt3x/video2x)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=39893877)

### BasicVSR++

**neural-model** · by Kelvin Chan et al. (NTU) · unknown params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2021 · stale

- **What it does:** Recurrent video super-resolution network that propagates features across frames; also has deblur, denoise and compressed-video checkpoints via MMEditing.
- **Good at:** Clean video upscaling and compression-artefact cleaning with temporal consistency.
- **Weak at:** Needs mmcv/OpenMIM install; README lists data preprocessing as to-be-added; 38 open issues.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/ckkelvinchan/BasicVSR_PlusPlus)
- **Popularity:** 840 GitHub stars · licence on record: Apache-2.0

### Bringing Old Photos Back to Life

**neural-model** · by Microsoft Research Asia · unknown params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2020 · superseded

- **What it does:** Three-stage old-photo pipeline: detects scratches, restores the whole image with a triplet domain translation network, then refines faces.
- **Good at:** Scratched and torn scans, which most denoisers ignore.
- **Weak at:** Trained on 256 px images; research-grade code; scratch-label dataset was not released.
- **Research note (no link, unverified):** The repo was archived by its owner in October 2026, so it is read-only.
- **Links:** [Repo](https://github.com/microsoft/Bringing-Old-Photos-Back-to-Life)
- **Popularity:** 15,687 GitHub stars · licence on record: MIT

### CodeFormer

**neural-model** · by Shangchen Zhou et al. (NTU S-Lab) · unknown params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: NTU S-Lab License 1.0 (check terms before commercial use) · released 2022 · stale

- **What it does:** Blind face restoration using a learned codebook, with a fidelity dial between pretty and faithful. Also does face colourisation and inpainting, and pairs with Real-ESRGAN for backgrounds.
- **Good at:** Rescuing badly degraded faces in old photos while staying more identity-faithful than GAN-prior methods at higher fidelity settings.
- **Weak at:** Whole-image mode can damage hair texture at the face/background seam; needs aligned crops for best results.
- **Research note (no link, unverified):** Repo lists 264 open issues and the authors note many listed apps are unofficial deployments.
- **Links:** [Repo](https://github.com/sczhou/CodeFormer)
- **Popularity:** 18,276 GitHub stars

### Colorful Image Colorization (eccv16 / siggraph17)

**neural-model** · by Richard Zhang et al. · unknown params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-2-Clause · released 2016 · superseded

- **What it does:** Classic automatic colouriser, with the SIGGRAPH 2017 variant that also accepts user colour hints.
- **Good at:** Light CPU-capable colourisation and interactive hints; easy to embed.
- **Weak at:** Muted colours versus newer models; PyTorch port is test-time only.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/richzhang/colorization)
- **Popularity:** 3,476 GitHub stars · licence on record: BSD-2-Clause

### DehazeFormer

**neural-model** · by Yuda Song et al. · small and large variants (small is about 25% of FFA-Net's parameters) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2022 · stale

- **What it does:** Swin-based single-image haze removal, released together with the RS-Haze remote-sensing dataset.
- **Good at:** Removing fog and haze from outdoor and aerial photos.
- **Weak at:** Synthetic training haze means real-world hazy photos can look off; old pinned environment (PyTorch 1.10).
- **Research note (no link, unverified):** The authors themselves warn that synthetic training data is not realistic enough for some real scenes.
- **Links:** [Repo](https://github.com/IDKiro/DehazeFormer)
- **Popularity:** 595 GitHub stars · licence on record: MIT

### DeOldify

**neural-model** · by Jason Antic (community) · unknown (resnet34 artistic, resnet101 stable/video backbones) params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2019 · superseded

- **What it does:** GAN colouriser with artistic, stable and video models; the tool that made photo colourisation popular.
- **Good at:** Vivid results from the artistic model and flicker-reduced video colourisation.
- **Weak at:** Linux-only support, needs render-factor tuning, stable model is dull, and the project is archived.
- **What people say:** The owner archived the repo on 2024-10-19 citing lack of time. The one open issue is about conflicting requirements.txt dependencies.
- **Links:** [Repo](https://github.com/jantic/DeOldify)
- **Discussion:** [1](https://github.com/jantic/DeOldify/issues)
- **Popularity:** 18,443 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=36991762) · [2](https://news.ycombinator.com/item?id=30448349)

### DPIR (DRUNet)

**neural-model** · by Kai Zhang et al. · unknown params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2021 · stale

- **What it does:** A noise-level-aware denoiser plugged into an iterative solver so one network can also do deblurring, super-resolution and demosaicing.
- **Good at:** Controllable denoising and non-blind deblurring when you know the blur kernel; OpenModelDB community workflows pair it at low strength with other restoration models.
- **Weak at:** Needs a noise level or kernel estimate; not a one-click blind fixer.
- **Research note (no link, unverified):** OpenModelDB model notes recommend it at low strength as a clean-up pass.
- **Links:** [Repo](https://github.com/cszn/DPIR) · [Home](https://openmodeldb.info/)
- **Popularity:** 783 GitHub stars · licence on record: MIT

### FBCNN

**neural-model** · by Jiaxi Jiang et al. · unknown params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2021 · stale

- **What it does:** Blind JPEG artefact remover that predicts the image's compression quality and lets you slide that setting to trade smoothing against detail.
- **Good at:** Removing blocking and ringing from old web JPEGs, including recompressed ones, with a user-controllable strength.
- **Weak at:** Struggles on badly misaligned double-JPEG images unless you set the quality manually; research-style scripts rather than an app.
- **Research note (no link, unverified):** The repo shows only a handful of open issues.
- **Links:** [Repo](https://github.com/jiaxi-jiang/FBCNN)
- **Popularity:** 542 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “We propose a flexible blind convolutional neural network (FBCNN) that predicts the quality factor of a JPEG image and embed it into the decoder to guide image restoration.” [source](https://github.com/jiaxi-jiang/FBCNN)

### GFPGAN

**neural-model** · by Tencent ARC · unknown params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2021 · stale

- **What it does:** Face restoration using a pretrained StyleGAN2 face prior, with optional Real-ESRGAN background enhancement.
- **Good at:** Fast, one-pass face clean-up in old and low-resolution portraits; v1.4 keeps identity a bit better than v1.3.
- **Weak at:** v1.3 is not very sharp and can subtly change facial identity; the paper model needs CUDA extensions.
- **Research note (no link, unverified):** Very widely used (37k stars) but the tracker holds 377 open issues, so support is thin.
- **Links:** [Repo](https://github.com/TencentARC/GFPGAN)
- **Popularity:** 37,732 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “GFPGAN aims at developing a Practical Algorithm for Real-world Face Restoration.” “It leverages rich and diverse priors encapsulated in a pretrained face GAN (*e.g.*, StyleGAN2) for blind face restoration.” [source](https://github.com/TencentARC/GFPGAN)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40675986) · [2](https://news.ycombinator.com/item?id=45149368) · [3](https://news.ycombinator.com/item?id=39156418)

### NAFNet

**neural-model** · by Megvii Research · width32 and width64 variants (counts not stated on repo page) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: see LICENSE in repo (not stated on the page read) · released 2022 · stale

- **What it does:** Simple activation-free CNN for single-image deblurring and denoising. The SIDD-trained denoise weights are used inside darktable's neural restore.
- **Good at:** Motion deblurring and real-noise denoising with low compute for its class.
- **Weak at:** Old environment pins (Python 3.9, PyTorch 1.11); trained on specific datasets so it can fail off-distribution.
- **Research note (no link, unverified):** 130 open issues are listed. It is trusted enough that darktable and RawRefinery both build on it.
- **Links:** [Repo](https://github.com/megvii-research/NAFNet)
- **Popularity:** 3,240 GitHub stars

### PromptIR

**neural-model** · by Vaishnav Potlapalli et al. · unknown params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: unclear (LICENSE.md present, type not shown on the page read) · released 2023-06 · stale

- **What it does:** One all-in-one network guided by learned prompts that handles denoising, deraining and dehazing without being told which one applies.
- **Good at:** Mixed-degradation batches where you do not know what is wrong with each image.
- **Weak at:** Only the default three degradations are covered; tile mode needed for large images.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/va1shn9v/PromptIR) · [Paper](https://arxiv.org/abs/2306.13090)
- **Popularity:** 551 GitHub stars

### Real-ESRGAN

**neural-model** · by Xintao Wang et al. (Tencent ARC) · unknown (x4plus is the RRDB 'plus' model; general-x4v3 is a small model) params · needs about 2 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: BSD-3-Clause · released 2021 · stale

- **What it does:** Blind real-world upscaler and cleaner trained on synthetic degradations. Ships ncnn portable executables so no CUDA or PyTorch is needed, plus small anime and video models.
- **Good at:** Turning small compressed images into cleaner 2x or 4x versions with minimal setup; the baseline for most GUI upscalers.
- **Weak at:** Can over-smooth textures or hallucinate; ncnn tiling can leave visible seams; latest ncnn binaries date from 2022.
- **What people say:** Open issues are dominated by whether the pretrained weights (realesr-general-x4v3) may be used commercially, beginner usage confusion, and all-black output bugs. The tracker has about 588 open issues.
- **Links:** [Repo](https://github.com/xinntao/Real-ESRGAN)
- **Discussion:** [1](https://github.com/xinntao/Real-ESRGAN/issues)
- **Popularity:** 37,881 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44987329) · [2](https://github.com/xinntao/Real-ESRGAN/pull/650) · [3](https://github.com/xinntao/Real-ESRGAN/issues/403)

### RealBasicVSR

**neural-model** · by Kelvin Chan et al. · unknown params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2021 · stale

- **What it does:** Real-world video super-resolution built on BasicVSR++ with a degradation pre-clean stage, for compressed and noisy source video.
- **Good at:** Old low-quality web video that classic upscalers handle poorly.
- **Weak at:** Old pinned environment (PyTorch 1.7), author says replies are slow.
- **Research note (no link, unverified):** The author notes demo clips look worse than real output because of video compression.
- **Links:** [Repo](https://github.com/ckkelvinchan/RealBasicVSR)
- **Popularity:** 1,130 GitHub stars · licence on record: Apache-2.0

### Restormer

**neural-model** · by Syed Waqas Zamir et al. · unknown params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2021-11 · stale

- **What it does:** Efficient transformer for deraining, motion and defocus deblurring and real image denoising.
- **Good at:** High-quality deblur and denoise on single images with pretrained weights for several tasks.
- **Weak at:** Memory use rises with image size, so large images need tiling; no new development.
- **Research note (no link, unverified):** It is the base code for PromptIR and CycleISP-era follow-ups.
- **Links:** [Repo](https://github.com/swz30/Restormer)
- **Popularity:** 2,690 GitHub stars · licence on record: MIT
- **When to use it, from the project's page** (picked by a model, not rewritten): “Experiments are performed for different image processing tasks including, image deraining, single-image motion deblurring, defocus deblurring (both on single image and dual pixel data), and image denoising (both on Gaussian and real data).” [source](https://github.com/swz30/Restormer)

### SwinIR

**neural-model** · by Jingyun Liang et al. (ETH Zurich) · 11.9M (classical SR model); S/M/L variants params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2021-08 · stale

- **What it does:** Swin-transformer image restoration covering super-resolution, grey and colour denoising and JPEG artefact removal with one family of checkpoints.
- **Good at:** Clean, predictable JPEG artefact removal and denoising at known quality levels; widely supported as an upscaler architecture in other tools.
- **Weak at:** Slower and more memory-hungry than CNN rivals; real-world SR may need tiling; latest repo news dates from 2022.
- **Research note (no link, unverified):** Mostly cited as a solid baseline and as an architecture that tools like chaiNNer load. The repo shows 73 open issues.
- **Links:** [Repo](https://github.com/JingyunLiang/SwinIR)
- **Popularity:** 5,643 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “In this paper, we propose a strong baseline model SwinIR for image restoration based on the Swin Transformer.” “SwinIR consists of three parts: shallow feature extraction, deep feature extraction and high-quality image reconstruction.” [source](https://github.com/JingyunLiang/SwinIR)
- **When to use it, from the project's page** (picked by a model, not rewritten): “We conduct experiments on three representative tasks: image super-resolution (including classical, lightweight and real-world image super-resolution), image denoising (including grayscale and color image denoising) and JPEG compression artifact reduction.” [source](https://github.com/JingyunLiang/SwinIR)

### VRT (Video Restoration Transformer)

**neural-model** · by Jingyun Liang et al. · unknown params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: CC-BY-NC (non-commercial) for most of the project · released 2022-01 · superseded

- **What it does:** Transformer for video super-resolution, deblurring, denoising and interpolation; superseded by the authors' own RVRT which is lighter.
- **Good at:** Strong video deblur and denoise when you have the VRAM.
- **Weak at:** Heavy memory use; tiling lowers quality; non-commercial licence; old environment pins.
- **Research note (no link, unverified):** The repo itself points users to RVRT as the more balanced successor.
- **Links:** [Repo](https://github.com/JingyunLiang/VRT)
- **Popularity:** 1,562 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “In this paper, we propose a Video Restoration Transformer (VRT) with parallel frame prediction and long-range temporal dependency modelling abilities.” [source](https://github.com/JingyunLiang/VRT)

## Where to watch

- github.com/XPixelGroup
- github.com/xinntao
- openmodeldb.info
- chaiNNer and Spandrel repos
- r/StableDiffusion and r/upscaling
- Qualcomm AI Hub and litert-community on Hugging Face (ports of these models)
