# Background removal and matting

*Family: [Vision](README.md) · 28 entries · maturity: moving-fast · researched 2026-12-02*

Separates a subject from its background in a single image and outputs a mask or a soft alpha matte with fine edges such as hair.

**Uses:** Product photos and stickers; Portrait cut-outs and ID photos; Masks for inpainting and 3D generation pipelines; Browser-side cut-out tools

## State of play

BiRefNet (MIT) is the practical default: Cloudflare picked it for their image service and it is the engine inside many ComfyUI nodes, with lite, high-resolution, portrait and matting variants. Bria's RMBG line is widely used but its weights are non-commercial, and RMBG-3.0 (Nov 2026) switched to a four-step diffusion transformer that outputs true soft alpha at the cost of a much larger download (about 4-15 GB depending on quantisation). BEN2 and BEN3 give MIT base models while the best versions sit behind a paid API, and FeyNoBg (Jul 2026) fine-tunes a BiRefNet-style network. Trimap-based matting is moving to generative backbones: PixelMatte (Nov 2026) uses a 7-8B pixel-space diffusion transformer, which is borderline for 16 GB. Older U2-Net/IS-Net models inside rembg remain the lightest option for CPU and browsers. Classical alpha-matting libraries (PyMatting, GrabCut) are still shipped inside rembg for edge refinement. Fine-tunes keep appearing on top of BiRefNet: Lucida (MIT, July 2026) targets glass, logos and illustrations, and anime-seg remains the standard for cartoons. Always check each Hub card: Bria cards are gated and non-commercial.

## What's still missing

No permissively licensed small model matches the soft-alpha quality of RMBG-3.0-style diffusion matting; the diffusion matting models are 4-16 GB. Independent, licence-aware comparisons are rare (most benchmarks come from vendors).

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [anime-segmentation (anime-seg)](#anime-segmentation-anime-seg) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, browser | Apache-2.0 | maintained |
| [BEN2 (Background Erase Network 2)](#ben2-background-erase-network-2) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu | MIT (open base model; the stronger commercial model is API-only) | maintained |
| [BEN3](#ben3) | neural-model | 0.6 GB | ≤16 GB | nvidia | MIT on the open multi-hypothesis generator; full fusion model is commercial/API | active |
| [BiRefNet](#birefnet) | neural-model | 3 GB | ≤16 GB | nvidia, cpu, apple, browser | MIT | active |
| [BiRefNet lite and matting variants](#birefnet-lite-and-matting-variants) | neural-model | 1 GB | ≤16 GB | nvidia, cpu, apple, browser | MIT | active |
| [ComfyUI-RMBG](#comfyui-rmbg) | tool-app | 4 GB | ≤16 GB | nvidia, apple | GPL-3.0 (node code); each bundled model keeps its own licence, often non-commercial | active |
| [FeyNoBg and nobg library](#feynobg-and-nobg-library) | neural-model | 3 GB | ≤16 GB | nvidia, cpu | Apache-2.0 per the Hugging Face card (a launch-thread commenter said the weights were first announced as cc-by-nc-4.0, so check the current licence file) | active |
| [imgly background-removal-js](#imgly-background-removal-js) | library | 0.3 GB | ≤16 GB | browser | AGPL-3.0 (commercial licence from the vendor) | maintained |
| [InSPyReNet / transparent-background](#inspyrenet--transparent-background) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu, apple | MIT | maintained |
| [Lucida](#lucida) | neural-model | 3 GB | ≤16 GB | nvidia, cpu, apple | MIT | active |
| [PixelMatte](#pixelmatte) | neural-model | 16 GB | ≤16 GB | nvidia | Apache-2.0 (weights), derived from MIT/Apache base models | active |
| [PyMatting](#pymatting) | library | 0.5 GB | ≤16 GB | cpu | MIT | maintained |
| [rembg](#rembg) | library | 1 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [RMBG-2.0](#rmbg-20) | neural-model | 3 GB | ≤16 GB | nvidia, cpu, apple, browser | Bria RMBG licence (CC-BY-NC 4.0, non-commercial; commercial deal sold separately); gated download | maintained |
| [RMBG-3.0](#rmbg-30) | neural-model | 12 GB | ≤16 GB | nvidia | Bria FIBO / CC-BY-NC 4.0 (non-commercial); gated | active |
| [Sapiens2 human matting (1B)](#sapiens2-human-matting-1b) | neural-model | 4 GB | ≤16 GB | nvidia, apple | Sapiens2 licence (custom, read before commercial use) | active |
| [Transformers.js background-removal pipeline (BiRefNet-lite, MODNet, RMBG)](#transformersjs-background-removal-pipeline-birefnet-lite-modnet-rmbg) | library | 0.5 GB | ≤16 GB | browser, cpu, nvidia | Apache-2.0 (library); each model has its own licence | active |
| [VRMBG-3.0](#vrmbg-30) | neural-model | 3 GB | ≤16 GB | nvidia | Bria licence (card says other); gated; treat as non-commercial | active |
| [withoutBG open weights](#withoutbg-open-weights) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 SDK; check the weights licence on the project site | active |
| [Background Matting V2](#background-matting-v2) | neural-model | 1 GB | ≤16 GB | nvidia | MIT | stale |
| [BEN (v1, Background Erase Network)](#ben-v1-background-erase-network) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | superseded |
| [IS-Net / DIS](#is-net--dis) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, browser | Apache-2.0 | superseded |
| [Matting Anything (MAM)](#matting-anything-mam) | neural-model | 3 GB | ≤16 GB | nvidia | MIT | stale |
| [MODNet](#modnet) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, browser, phone | Apache-2.0 | stale |
| [ormbg (Open Remove Background Model)](#ormbg-open-remove-background-model) | neural-model | 0.5 GB | ≤16 GB | cpu, browser, nvidia | Apache-2.0 | stale |
| [RMBG-1.4](#rmbg-14) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, browser, apple | Bria RMBG 1.4 licence (non-commercial) | superseded |
| [U2-Net and U2-Netp](#u2-net-and-u2-netp) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, browser, phone | Apache-2.0 | superseded |
| [ViTMatte](#vitmatte) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | MIT | stale |

## Entries

### anime-segmentation (anime-seg)

**neural-model** · by community (SkyTNT) · 51M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: Apache-2.0 · released 2022-08 · maintained

- **What it does:** ISNet/U2-Net trained for cut-outs of anime characters; the standard open choice for illustrations.
- **Good at:** Handles flat-colour characters that photo-trained models butcher; ONNX exports in common use.
- **Weak at:** Anime only; repo last pushed May 2025.
- **What people say:** A user reported local results worse than the hosted demo; the author found he had forgotten model.eval() and fixed it, a reminder to check eval mode when results look soft.
- **Links:** [Hugging Face](https://huggingface.co/skytnt/anime-seg) · [Repo](https://github.com/SkyTNT/anime-segmentation)
- **Discussion:** [1](https://github.com/SkyTNT/anime-segmentation/issues/12)
- **Popularity:** 865 GitHub stars · 60 Hugging Face likes · 444 recent downloads · licence on record: apache-2.0

### BEN2 (Background Erase Network 2)

**neural-model** · by Prama LLC (BackgroundErase) · 95M params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT (open base model; the stronger commercial model is API-only) · released 2025-01 · maintained

- **What it does:** Confidence-guided matting: a base segmenter plus a refiner that re-processes pixels the base model is unsure about.
- **Good at:** Small, MIT, strong hair edges for its size; image and video scripts included.
- **Weak at:** The open model is explicitly the 'base' of a commercial product; training data partly proprietary.
- **What people say:** A GitHub user has asked for ONNX support for BEN2.
- **Links:** [Hugging Face](https://huggingface.co/PramaLLC/BEN2) · [Repo](https://github.com/PramaLLC/BEN2) · [Paper](https://arxiv.org/abs/2501.06230)
- **Discussion:** [1](https://github.com/PramaLLC/BEN2/issues/4)
- **Popularity:** 305 GitHub stars · 254 Hugging Face likes · 133,735 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/PramaLLC/BEN2/issues/10) · [2](https://github.com/PramaLLC/BEN2/issues/6) · [3](https://github.com/PramaLLC/BEN2/issues/8)

### BEN3

**neural-model** · by Prama LLC (BackgroundErase) · unknown (DINOv3 encoder based) params · needs about 0.6 GB of memory (estimate) · runs on nvidia · licence: MIT on the open multi-hypothesis generator; full fusion model is commercial/API · released 2026-12 · active

- **What it does:** Next-generation open generator for image and video background removal built on multi-hypothesis segmentation with a DINOv3 encoder, with transparent-video output.
- **Good at:** Supports single images, batches and transparent video in one package; MIT-licensed open part.
- **Weak at:** Just released (the research date is the release week); the better fusion network is not open; footprint not documented.
- **Research note (no link, unverified):** It is already trending on the Hub and ComfyUI conversions are appearing.
- **Links:** [Hugging Face](https://huggingface.co/PramaLLC/BEN3) · [Repo](https://github.com/PramaLLC/BEN3) · [Paper](https://arxiv.org/abs/2611.38399)
- **Popularity:** 102 GitHub stars · 152 Hugging Face likes · 736 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “Built on multi-hypothesis segmentation and a DINOv3 visual encoder, BEN3 is designed for high-quality foreground segmentation, fine-detail preservation, and efficient image and video processing.” “Unlike conventional segmentation models that produce a single foreground mask, BEN3 generates multiple candidate masks using a DINOv3 ViT-B/16 encoder and a DPT-style decoder.” [source](https://huggingface.co/PramaLLC/BEN3)
- **When to use it, from the project's page** (picked by a model, not rewritten): “BEN3 is designed for high-quality image and video background removal, foreground extraction, compositing, e-commerce imagery, creative applications, and related computer vision workflows.” [source](https://huggingface.co/PramaLLC/BEN3)

### BiRefNet

**neural-model** · by Nankai / Aalto / Shanghai AI Lab (ZhengPeng7) · 221M (standard and HR) params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu, apple, browser · licence: MIT · released 2024-01 · active

- **What it does:** Bilateral-reference network for dichotomous image segmentation that outputs sharp masks for salient objects, camouflaged objects and background removal; many variants (general, HR, portrait, dynamic-resolution, matting).
- **Good at:** Best fine-edge masks among MIT-licensed models; high-resolution variant; used in rembg, ComfyUI nodes, Transformers.js ONNX builds and Cloudflare's service.
- **Weak at:** Heaviest of the commonly used open models (slow on small GPUs); video use gives per-frame flicker and a white outline unless foreground colour estimation is applied; very low-contrast hair still fails.
- **What people say:** Cloudflare chose it over U2-Net, IS-Net and SAM for accuracy and noted it is the heaviest and slowest. Users of ComfyUI video workflows report a halo outline on portraits and the maintainer points them to the fast-foreground-estimation option; others report the refine step running slowly on server CPUs.
- **Links:** [Hugging Face](https://huggingface.co/ZhengPeng7/BiRefNet) · [Repo](https://github.com/ZhengPeng7/BiRefNet) · [Paper](https://arxiv.org/abs/2401.03407) · [Home](https://www.birefnet.top)
- **Discussion:** [1](https://blog.cloudflare.com/background-removal/) · [2](https://github.com/ZhengPeng7/BiRefNet/issues/264) · [3](https://github.com/ZhengPeng7/BiRefNet/issues/226)
- **Popularity:** 4,478 GitHub stars · 692 Hugging Face likes · 951,017 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49427056) · [2](https://news.ycombinator.com/item?id=47766646) · [3](https://news.ycombinator.com/item?id=45989592)

### BiRefNet lite and matting variants

**neural-model** · by Nankai / Aalto / Shanghai AI Lab (ZhengPeng7) · 44M (lite); 221M (HR-matting, portrait, dynamic) params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu, apple, browser · licence: MIT · released 2024-2026 · active

- **What it does:** A 44M 'lite' backbone for speed and memory, plus matting-trained checkpoints (HR-matting, matting, dynamic-matting, portrait) that output soft alpha instead of hard masks.
- **Good at:** Lite runs in the browser through ONNX and Transformers.js; the matting checkpoints give soft hair edges without a trimap.
- **Weak at:** Lite loses fine detail; matting variants have fewer downloads and less community tuning.
- **What people say:** Hub counts show lite at over a million downloads and matting checkpoints in the tens of thousands, so people use both. The maintainer published ONNX exports of all weights after a contributor offered a Core ML port, and the contributor warned that ONNX on iOS may only use the CPU.
- **Links:** [Hugging Face](https://huggingface.co/ZhengPeng7/BiRefNet_lite) · [Repo](https://github.com/ZhengPeng7/BiRefNet)
- **Discussion:** [1](https://github.com/ZhengPeng7/BiRefNet/issues/45)
- **Popularity:** 4,478 GitHub stars · 26 Hugging Face likes · 32,697 recent downloads · licence on record: mit

### ComfyUI-RMBG

**tool-app** · by community (1038lab) · bundle of many models params · needs about 4 GB of memory (estimate) · runs on nvidia, apple · licence: GPL-3.0 (node code); each bundled model keeps its own licence, often non-commercial · released 2025 · active

- **What it does:** ComfyUI node pack that wraps RMBG-1.4/2.0/3.0, BEN, BiRefNet, SAM and segmentation models for background removal and masking.
- **Good at:** Single place to compare many cut-out models inside ComfyUI workflows; ships quantised RMBG-3.0.
- **Weak at:** Licences differ per model and are easy to miss.
- **Research note (no link, unverified):** Repo has over two thousand stars and daily commits.
- **Links:** [Repo](https://github.com/1038lab/ComfyUI-RMBG)
- **Popularity:** 2,265 GitHub stars · licence on record: GPL-3.0

### FeyNoBg and nobg library

**neural-model** · by Feyn · 263M params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 per the Hugging Face card (a launch-thread commenter said the weights were first announced as cc-by-nc-4.0, so check the current licence file) · released 2026-07 · active

- **What it does:** BiRefNet-derived background removal and matting model plus an Apache-2.0 library (nobg) that can also drive SAM3 and BiRefNet.
- **Good at:** Soft edges and high-resolution input; library makes training and swapping models easy.
- **Weak at:** Young project with limited independent testing; licence history unclear.
- **What people say:** On the Show HN thread a user confirmed it processed a 1920x2880 photo cleanly; another asked why BiRefNet's MIT weights were extended under a non-commercial licence, which the card now lists as Apache-2.0.
- **Links:** [Hugging Face](https://huggingface.co/feyninc/FeyNoBg) · [Repo](https://github.com/feyninc/nobg) · [Home](https://usefeyn.com/blog/feynobg/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49072462)
- **Popularity:** 178 GitHub stars · 57 Hugging Face likes · 7,641 recent downloads · licence on record: apache-2.0

### imgly background-removal-js

**library** · by IMG.LY · ISNet-based params · needs about 0.3 GB of memory (estimate) · runs on browser · licence: AGPL-3.0 (commercial licence from the vendor) · released 2023 · maintained

- **What it does:** Browser and Node package that removes backgrounds locally with bundled ISNet models.
- **Good at:** Drop-in npm package for web apps; private by design.
- **Weak at:** AGPL licence is a trap for closed-source products; last push mid-2025.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/imgly/background-removal-js)
- **Popularity:** 7,382 GitHub stars · licence on record: AGPL-3.0

### InSPyReNet / transparent-background

**neural-model** · by community (plemeri) · about 70M params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: MIT · released 2022-09 · maintained

- **What it does:** Image-pyramid salient-object model packaged as a CLI and library with video support and a 'fast' mode.
- **Good at:** Good edge quality at modest size; MIT; handles video.
- **Weak at:** Less tuned for hair than BiRefNet; mostly one maintainer.
- **What people say:** One HN user says InSPyReNet has been the most successful background remover they tried and rarely fails compared with remove-bg-style tools. Users report the checkpoint download hitting Google Drive quota limits, a server that barely handled two concurrent requests, and a broadcast error on RGBA images.
- **Links:** [Repo](https://github.com/plemeri/transparent-background)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41367875) · [2](https://github.com/plemeri/transparent-background/issues/19) · [3](https://github.com/plemeri/transparent-background/issues/4) · [4](https://github.com/plemeri/transparent-background/issues/3)
- **Popularity:** 1,307 GitHub stars · licence on record: MIT

### Lucida

**neural-model** · by community (egeorcun) · 221M params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: MIT · released 2026-07 · active

- **What it does:** BiRefNet_HR fine-tune aimed at camouflaged objects, glass, text and logos, glows and illustrations, shipped with its own benchmark and a changelog of reverted builds.
- **Good at:** MIT-licensed soft-alpha model for the cases general models fail on (illustrations, stickers, text).
- **Weak at:** Author-run benchmark only; solid parts of mixed transparent objects and frame-cropped subjects were known failures; a v13 build was reverted after real-world layered artwork regressed.
- **What people say:** Issues show the author quickly publishing fixes (v6 raised mean alpha on solid parts of a transparent test object) while users report failures on halftone and print-design images; v14 was still awaited.
- **Links:** [Hugging Face](https://huggingface.co/egeorcun/lucida) · [Repo](https://github.com/egeorcun/lucida)
- **Family** (as declared on Hugging Face): fine-tuned from [ZhengPeng7/BiRefNet_HR](https://huggingface.co/ZhengPeng7/BiRefNet_HR)
- **Discussion:** [1](https://github.com/egeorcun/lucida/issues/1) · [2](https://github.com/egeorcun/lucida/issues/2)
- **Popularity:** 178 GitHub stars · 58 Hugging Face likes · 13,614 recent downloads · licence on record: mit

### PixelMatte

**neural-model** · by academic (White-YC et al.) · 7B (PRX) and 8B (HiDream) pixel-space diffusion transformers params · needs about 16 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 (weights), derived from MIT/Apache base models · released 2026-11 · active

- **What it does:** Trimap-conditioned matting by a pixel-space diffusion transformer in a single network pass with no VAE and no text encoder; inputs up to 2048 short side for the 8B model.
- **Good at:** High-fidelity alpha for hard cases when you can supply a trimap.
- **Weak at:** BF16 weights are about 14-16 GB so it only fits 16 GB barely and needs a quantised build (none published yet); needs a trimap.
- **Research note (no link, unverified):** The repo has over a hundred stars within a week of release.
- **Links:** [Hugging Face](https://huggingface.co/WhiteYC/PixelMatte) · [Repo](https://github.com/White-YC/pixelmatte) · [Paper](https://arxiv.org/abs/2611.34929)
- **Family** (as declared on Hugging Face): fine-tuned from [HiDream-O1-Image](../generation-image-3d-animation/text-to-image-general.md#hidream-o1-image)
- **Popularity:** 139 GitHub stars · 22 Hugging Face likes · licence on record: apache-2.0

### PyMatting

**library** · by community (Germer et al.) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released 2019 · maintained

- **What it does:** Classical alpha-matting solvers (closed-form, KNN, large-kernel, random walk) that turn a trimap into an alpha matte and estimate foreground colour.
- **Good at:** No GPU, deterministic, and is the edge-refinement step inside rembg.
- **Weak at:** Needs a trimap; installation can break on new Python versions because of the numba dependency.
- **What people say:** The rembg issue tracker has threads where installing on Python 3.12 failed because pymatting pulled in a numba version that did not support it.
- **Links:** [Repo](https://github.com/pymatting/pymatting)
- **Discussion:** [1](https://github.com/danielgatis/rembg/issues/771)
- **Popularity:** 1,925 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “We introduce the PyMatting package for Python, which implements various methods to solve the alpha matting problem.” [source](https://github.com/pymatting/pymatting)

### rembg

**library** · by community (danielgatis) · wraps U2-Net, IS-Net, BiRefNet, SAM and others params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2020 · active

- **What it does:** pip-installable CLI, library and HTTP server that bundles several background-removal models and optional alpha matting.
- **Good at:** One-line install and batch jobs on CPU; the de facto script tool; many third-party GUIs wrap it.
- **Weak at:** Default models struggle with hair and transparent objects; GPU install is a frequent pain point (onnxruntime-gpu versions, CUDA mismatches).
- **What people say:** A production write-up says it is fine for a one-off script but painful at scale, and edge quality is its ceiling. The issue tracker's most-discussed threads are GPU installs that silently fall back to the CPU.
- **Links:** [Repo](https://github.com/danielgatis/rembg)
- **Discussion:** [1](https://github.com/danielgatis/rembg/issues/707) · [2](https://dev.to/om_prakash_3311f8a4576605/birefnet-vs-rembg-vs-u2net-which-background-removal-model-actually-works-in-production-d2f)
- **Popularity:** 25,909 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Rembg is a tool to remove image backgrounds.” [source](https://github.com/danielgatis/rembg)

### RMBG-2.0

**neural-model** · by Bria AI · 221M params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu, apple, browser · licence: Bria RMBG licence (CC-BY-NC 4.0, non-commercial; commercial deal sold separately); gated download · released 2024-10 · maintained

- **What it does:** BiRefNet-architecture model trained by Bria on its own licensed data, aimed at general background removal.
- **Good at:** Strong on many product and people images; easy transformers and Transformers.js support.
- **Weak at:** Non-commercial licence; weaker than BiRefNet in some tests on 2D anime art; leaves shadows or drops patches between limbs in some cases.
- **What people say:** In the model's discussion thread one user said it started from BiRefNet, Bria replied it was trained from random weights with the same architecture, and testers say it beats BiRefNet in some areas but not on anime characters. Others note BiRefNet is MIT while this one is not.
- **Links:** [Hugging Face](https://huggingface.co/briaai/RMBG-2.0)
- **Discussion:** [1](https://huggingface.co/briaai/RMBG-2.0/discussions/9)
- **Popularity:** 1,687 Hugging Face likes · 373,810 recent downloads · licence on record: other

### RMBG-3.0

**neural-model** · by Bria AI · diffusion transformer (Fibo 2.0 Edit Turbo, 4 steps); file sizes 4.3 GB (NVFP4), 7.6 GB (FP8), 15.1 GB (BF16) params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: Bria FIBO / CC-BY-NC 4.0 (non-commercial); gated · released 2026-11 · active

- **What it does:** Diffusion-based matting model that outputs a continuous 8-bit alpha matte rather than a hard mask; runs in ComfyUI with a Qwen3-VL 4B text encoder and FLUX.2 VAE alongside.
- **Good at:** Per the quantiser's notes, much stronger on fine hair or fur, glass, mesh fences and motion blur than RMBG-2.0.
- **Weak at:** Several GB to download and a multi-component pipeline; footprint of roughly 12 GB with FP8 weights plus encoder and VAE; non-commercial; NVFP4 build targets RTX 50-series.
- **What people say:** Users of the ComfyUI-RMBG node pack report the node hanging with no log output, a 'get_text_config' error, mask dimension errors when feeding inpainting crops, and ComfyUI failing to open on RTX 50-series cards.
- **Links:** [Hugging Face](https://huggingface.co/briaai/RMBG-3.0) · [Repo](https://github.com/1038lab/ComfyUI-RMBG)
- **Family** (as declared on Hugging Face): fine-tuned from [Bria FIBO 2.0](../generation-image-3d-animation/text-to-image-general.md#bria-fibo-20)
- **Discussion:** [1](https://github.com/1038lab/ComfyUI-RMBG/issues/108) · [2](https://github.com/1038lab/ComfyUI-RMBG/issues/34) · [3](https://github.com/1038lab/ComfyUI-RMBG/issues/58) · [4](https://github.com/1038lab/ComfyUI-RMBG/issues/140)
- **Popularity:** 2,265 GitHub stars · 228 Hugging Face likes · 763 recent downloads · licence on record: other

### Sapiens2 human matting (1B)

**neural-model** · by Meta · 1.54B total (1.46B backbone); safetensors metadata params · needs about 4 GB of memory (estimate) · runs on nvidia, apple · licence: Sapiens2 licence (custom, read before commercial use) · released 2026-05 · active

- **What it does:** Per-pixel human matting from the Sapiens2 family that outputs a soft alpha and pre-multiplied foreground colour at 1024x768.
- **Good at:** Human-specific matting with foreground colour, an MLX conversion exists for Apple silicon.
- **Weak at:** Humans only; needs the Sapiens2 repo install; licence is not OSI.
- **Research note (no link, unverified):** Community conversions (MLX bf16, ComfyUI packs) appeared quickly.
- **Links:** [Hugging Face](https://huggingface.co/facebook/sapiens2-matting-1b) · [Repo](https://github.com/facebookresearch/sapiens2) · [Paper](https://arxiv.org/abs/2604.21681)
- **Family** (as declared on Hugging Face): fine-tuned from [facebook/sapiens2-pretrain-1b](https://huggingface.co/facebook/sapiens2-pretrain-1b)
- **Popularity:** 1,051 GitHub stars · 7 Hugging Face likes · 8,626 recent downloads · licence on record: other

### Transformers.js background-removal pipeline (BiRefNet-lite, MODNet, RMBG)

**library** · by Hugging Face · needs about 0.5 GB of memory (estimate) · runs on browser, cpu, nvidia · licence: Apache-2.0 (library); each model has its own licence · released 2024 · active

- **What it does:** JavaScript library that runs ONNX background-removal models directly in the browser through WebGPU or WASM with no upload.
- **Good at:** Privacy-preserving, zero-install cut-out tools; examples repo includes remove-background demos.
- **Weak at:** Large models are slow in the browser; first-load downloads are tens to hundreds of MB.
- **What people say:** A Show HN commenter noted browser-based remove-background tools as the privacy-friendly alternative to hosted APIs; the examples repo is widely forked.
- **Links:** [Repo](https://github.com/huggingface/transformers.js-examples)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49072462)
- **Popularity:** 2,122 GitHub stars · licence on record: Apache-2.0

### VRMBG-3.0

**neural-model** · by Bria AI · 221M (safetensors metadata) params · needs about 3 GB of memory (estimate) · runs on nvidia · licence: Bria licence (card says other); gated; treat as non-commercial · released 2026-05 · active

- **What it does:** Bria video-oriented background-removal build of the RMBG-3.0 line; the card is behind a manual access gate so details could not be read.
- **Good at:** Same size class as RMBG-2.0 so it fits in 16 GB easily.
- **Weak at:** Gated; capability claims not verified here.
- **Research note (no link, unverified):** The card is gated.
- **Links:** [Hugging Face](https://huggingface.co/briaai/VRMBG-3.0)
- **Popularity:** 48 Hugging Face likes · 214 recent downloads · licence on record: other

### withoutBG open weights

**neural-model** · by withoutBG · unknown (plus a 2.5 MB stroke-edit network) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 SDK; check the weights licence on the project site · released 2025 · active

- **What it does:** Python SDK that runs open weights locally and an optional cloud model; version 1.4 adds a smart brush where two strokes repair a cut-out.
- **Good at:** Interactive repair of bad cut-outs; same API local or cloud.
- **Weak at:** Cloud model is paid and described by the vendor as sharper on hair; open weights lighter.
- **What people say:** A GitHub user praises the withoutBG Python SDK and asks for an official Docker image.
- **Links:** [Repo](https://github.com/withoutbg/withoutbg)
- **Discussion:** [1](https://github.com/withoutbg/withoutbg-python/issues/1)
- **Popularity:** 1,316 GitHub stars

### Background Matting V2

**neural-model** · by University of Washington (Lin et al.) · about 9M-20M params · needs about 1 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2020-12 · stale

- **What it does:** Real-time high-resolution matting that needs a second photo of the empty background.
- **Good at:** Excellent edges when you can take a clean-plate photo; real-time at 4K.
- **Weak at:** The clean plate requirement rules out most casual use.
- **What people say:** One commenter notes that a fixed background is an easier problem and points to this 2020 project as capable of high-resolution real-time matting.
- **Links:** [Repo](https://github.com/PeterL1n/BackgroundMattingV2)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50256768)
- **Popularity:** 7,219 GitHub stars · licence on record: MIT

### BEN (v1, Background Erase Network)

**neural-model** · by Prama LLC · unknown (card gives no count) params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2024-11 · superseded

- **What it does:** First open Confidence Guided Matting release, kept as the permissive ancestor of BEN2 and BEN3.
- **Good at:** Apache-2.0 weights from the same group.
- **Weak at:** Superseded by BEN2 and BEN3.
- **Research note (no link, unverified):** The Hub shows it with under a hundred downloads, so almost everyone moved to BEN2.
- **Links:** [Hugging Face](https://huggingface.co/PramaLLC/BEN) · [Paper](https://arxiv.org/abs/2501.06230)
- **Popularity:** 97 Hugging Face likes · 62 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “BEN (Background Erase Network) introduces a novel approach to foreground segmentation through its innovative Confidence Guided Matting (CGM) pipeline.” [source](https://huggingface.co/PramaLLC/BEN)

### IS-Net / DIS

**neural-model** · by academic (Qin et al.) · about 44M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: Apache-2.0 · released 2022-03 · superseded

- **What it does:** Dichotomous image segmentation model and dataset that gave the field its fine-detail benchmark; its weights power several rembg models.
- **Good at:** Cleaner boundaries than U2-Net on cluttered backgrounds at small size.
- **Weak at:** Misses thin parts such as bicycle spokes; repo static since 2024.
- **What people say:** Cloudflare's testing says it gives cleaner boundaries than U2-Net on cluttered scenes but still missed fine details.
- **Links:** [Repo](https://github.com/xuebinqin/DIS)
- **Discussion:** [1](https://blog.cloudflare.com/background-removal/)
- **Popularity:** 2,597 GitHub stars · licence on record: Apache-2.0

### Matting Anything (MAM)

**neural-model** · by SHI Labs · SAM-sized params · needs about 3 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2023-06 · stale

- **What it does:** Adds a matting head to SAM so you can click or box an instance and get an alpha matte.
- **Good at:** Instance-level promptable alpha.
- **Weak at:** Based on the first SAM; superseded by SAM 2/3 pipelines and by matting-specific models.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/SHI-Labs/Matting-Anything)
- **Popularity:** 722 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “In this paper, we propose the Matting Anything Model (MAM), an efficient and versatile framework for estimating the alpha matte of any instance in an image with flexible and interactive visual or linguistic user prompt guidance.” [source](https://github.com/SHI-Labs/Matting-Anything)

### MODNet

**neural-model** · by academic (Ke et al.) · about 7M params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, browser, phone · licence: Apache-2.0 · released 2020-11 · stale

- **What it does:** Trimap-free real-time portrait matting from a single RGB image.
- **Good at:** Tiny and fast; runs in the browser through Transformers.js.
- **Weak at:** Portraits only; edges softer than modern models; repo inactive since 2024.
- **Research note (no link, unverified):** Xenova's browser build is still downloaded over a hundred thousand times.
- **Links:** [Hugging Face](https://huggingface.co/Xenova/modnet) · [Repo](https://github.com/ZHKKKe/MODNet)
- **Popularity:** 4,393 GitHub stars · 88 Hugging Face likes · 122,527 recent downloads · licence on record: apache-2.0

### ormbg (Open Remove Background Model)

**neural-model** · by community (schirrmacher) · about 44M (ISNet based) params · needs about 0.5 GB of memory (estimate) · runs on cpu, browser, nvidia · licence: Apache-2.0 · released 2024-05 · stale

- **What it does:** ISNet-style model trained to be a permissively licensed alternative to RMBG-1.4, with an ONNX build for Transformers.js.
- **Good at:** Commercial-friendly licence and browser support.
- **Weak at:** Repo untouched since mid 2024; quality trails BiRefNet.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/onnx-community/ormbg-ONNX) · [Repo](https://github.com/schirrmacher/ormbg)
- **Family** (as declared on Hugging Face): quantized from [schirrmacher/ormbg](https://huggingface.co/schirrmacher/ormbg)
- **Popularity:** 17 GitHub stars · 13 Hugging Face likes · 47,646 recent downloads · licence on record: apache-2.0

### RMBG-1.4

**neural-model** · by Bria AI · 44M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, browser, apple · licence: Bria RMBG 1.4 licence (non-commercial) · released 2024-01 · superseded

- **What it does:** Earlier small Bria background-removal model, an IS-Net derivative with Transformers.js and ONNX support.
- **Good at:** Small enough for in-browser use; huge install base.
- **Weak at:** Superseded by 2.0; non-commercial licence.
- **Research note (no link, unverified):** The Hub shows it at tens of millions of downloads, driven by browser demos and ComfyUI nodes.
- **Links:** [Hugging Face](https://huggingface.co/briaai/RMBG-1.4)
- **Popularity:** 2,054 Hugging Face likes · 196,887 recent downloads · licence on record: other

### U2-Net and U2-Netp

**neural-model** · by academic (Qin et al.) · 176M (full); 4.7M (U2-Netp) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, browser, phone · licence: Apache-2.0 · released 2020-05 · superseded

- **What it does:** Nested U-structure salient-object segmentation; the tiny U2-Netp is the model behind many lightweight cut-out tools.
- **Good at:** Very fast and small; runs in a phone or browser.
- **Weak at:** Coarse edges, trained on salient objects rather than product or people photos; misses parts of garments in complex scenes.
- **What people say:** Cloudflare's evaluation found it lightweight and fast but it captured only a logo on a T-shirt in one test; a vendor blog describes it as fast, low-VRAM and acceptable for general use.
- **Links:** [Repo](https://github.com/xuebinqin/U-2-Net)
- **Discussion:** [1](https://blog.cloudflare.com/background-removal/)
- **Popularity:** 9,905 GitHub stars · licence on record: Apache-2.0

### ViTMatte

**neural-model** · by HUST Vision Lab · about 25M (S) to 100M (B) params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2023-05 · stale

- **What it does:** Trimap-based image matting using a plain pre-trained Vision Transformer.
- **Good at:** Clean alpha when a decent trimap exists; small model.
- **Weak at:** Requires a trimap from another tool; research code.
- **What people say:** Issue 10 reports running ViTMatte-B on Distinctions-646 out of memory even on an A100 80 GB; the maintainer says the paper uses a grid-sample trick that lives in the Matte-Anything repo, and notes results depend heavily on the trimap you feed it.
- **Links:** [Repo](https://github.com/hustvl/ViTMatte)
- **Discussion:** [1](https://github.com/hustvl/ViTMatte/issues/10)
- **Popularity:** 575 GitHub stars · licence on record: MIT

## Where to watch

- ZhengPeng7/BiRefNet
- briaai and PramaLLC on Hugging Face
- danielgatis/rembg
- 1038lab/ComfyUI-RMBG
- Hacker News Show HN posts for background removal
- r/comfyui and r/StableDiffusion
- huggingface.co/egeorcun
- SkyTNT/anime-segmentation
