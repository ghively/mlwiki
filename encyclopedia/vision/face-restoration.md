# Face restoration

*Family: [Vision](README.md) · 10 entries · maturity: mature · researched 2026-12-02*

Repairs blurry, noisy or damaged faces in photos and video frames, usually by borrowing a learned prior of what faces look like, then pastes the result back into the image.

**Uses:** Old family photos and scans; Low-resolution CCTV or phone stills; Fixing faces in AI-generated images; Last step of an upscaling chain

## State of play

Face restoration is a 2021-2023 generation of small models that still dominates because nothing has clearly replaced them: GFPGAN (Apache-2.0), CodeFormer (non-commercial), RestoreFormer++ and GPEN. Almost every tool (Real-ESRGAN's face_enhance option, AUTOMATIC1111, ComfyUI, FaceFusion, chaiNNer) wraps one of them via the facexlib alignment library. They work at 512 pixels on aligned crops, so large faces must be shrunk first and results can look over-smooth or 'beautified'. The newer research direction is diffusion-based, one-step restoration (DiffBIR, PMRF, OSDFace, general restorers like SeedVR2), which can give sharper results but invents identity details; usable open weights are still few. Licences are a trap: CodeFormer is non-commercial, GPEN's biggest model was withdrawn for 'commercial issues', and many research repos declare nothing. Most upstream repos have been quiet since 2022-2024.

## What's still missing

No actively maintained, permissively licensed face restorer that beats CodeFormer on very low-quality inputs; one-step diffusion face restorers (OSDFace, HonestFace) were not confirmed to have released weights; almost no video-consistent face restorer is available as a simple tool.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ADetailer](#adetailer) | tool-app | ? | ? | nvidia, apple, amd | AGPL-3.0 | active |
| [CodeFormer](#codeformer) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple, amd | S-Lab License 1.0 (non-commercial) | maintained |
| [DiffBIR](#diffbir) | neural-model | ? | ? | nvidia | Apache-2.0 | maintained |
| [GFPGAN](#gfpgan) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 (with listed third-party components) | maintained |
| [GPEN](#gpen) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | unclear (no LICENSE file; README says one 2048 px model was taken down for commercial reasons) | maintained |
| [PMRF (Posterior-Mean Rectified Flow)](#pmrf-posterior-mean-rectified-flow) | neural-model | ? | ? | nvidia, cpu | MIT | maintained |
| [scikit-image Wiener / Richardson-Lucy deconvolution](#scikit-image-wiener--richardson-lucy-deconvolution) | classical-method | 50 MB | ≤16 GB | cpu | BSD-3-Clause | maintained |
| [facexlib](#facexlib) | library | 0.5 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [RestoreFormer / RestoreFormer++](#restoreformer--restoreformer) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | stale |
| [VQFR](#vqfr) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | see repo (no machine-readable licence) | stale |

## Entries

### ADetailer

**tool-app** · by Bing-su (community) · YOLO face/hand detectors plus your SD checkpoint params · memory need unknown · runs on nvidia, apple, amd · licence: AGPL-3.0 · released 2023-04 · active

- **What it does:** Extension for Stable Diffusion UIs that detects faces or hands in a generated image with a small YOLO model, masks them and re-inpaints at higher detail.
- **Good at:** The common way to repair faces in AI art; works at the full resolution of the inpaint patch rather than 512 px.
- **Weak at:** Re-generates rather than restores, so it only suits AI-generated images; AGPL; needs a diffusion checkpoint loaded.
- **Research note (no link, unverified):** Active as of November 2026 and installed by default in many SD UI recipes.
- **Links:** [Repo](https://github.com/Bing-su/adetailer)
- **Popularity:** 4,801 GitHub stars · licence on record: AGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “ADetailer is an extension for the stable diffusion webui that does automatic masking and inpainting.” [source](https://github.com/Bing-su/adetailer)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=37205410) · [2](https://news.ycombinator.com/item?id=37101615) · [3](https://news.ycombinator.com/item?id=37078453) · [4](https://news.ycombinator.com/item?id=41014011)

### CodeFormer

**neural-model** · by S-Lab, NTU (Shangchen Zhou et al.) · about 94M params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: S-Lab License 1.0 (non-commercial) · released 2022-06 · maintained

- **What it does:** Codebook-lookup transformer that restores faces robustly, with a fidelity weight 'w' that trades faithfulness to the input against cleanliness; also handles face colorisation and inpainting.
- **Good at:** More robust than GFPGAN on very low-quality inputs; the fidelity slider is a practical control; very widely used in diffusion UIs.
- **Weak at:** Non-commercial licence; output is capped at 512 px per face and can look smoothed or lose texture; benchmarks in later papers say it can leave degradation behind or over-smooth.
- **What people say:** A long-running issue (#25) shows users finding the restored face softer than the rest of a high-resolution image, and the author replying that most face models fix 512-pixel input and output, so downscale first; another asks for tiled background enhancement like GFPGAN has. Issues also ask for AMD (ONNX) and Apple M1 support.
- **Links:** [Repo](https://github.com/sczhou/CodeFormer) · [Paper](https://arxiv.org/pdf/2206.11253) · [Home](https://shangchenzhou.com/projects/CodeFormer/)
- **Discussion:** [1](https://github.com/sczhou/CodeFormer/issues/25) · [2](https://github.com/sczhou/CodeFormer/issues/6) · [3](https://github.com/sczhou/CodeFormer/issues/252)
- **Popularity:** 18,276 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=36418925) · [2](https://news.ycombinator.com/item?id=33435608)

### DiffBIR

**neural-model** · by XPixelGroup / Xinqi Lin et al. · SD 2.1-sized UNet plus restoration modules params · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2023-08 · maintained

- **What it does:** Two-stage blind image and face restoration: a cleaner removes degradations, then a Stable Diffusion prior regenerates detail; includes a dedicated face-restoration mode.
- **Good at:** Strong results on heavily degraded faces and whole images; tiled inference keeps memory moderate.
- **Weak at:** Slow multi-step sampling and generative hallucination of identity.
- **Research note (no link, unverified):** Frequently cited as the diffusion baseline in NTIRE-style face restoration comparisons.
- **Links:** [Hugging Face](https://huggingface.co/lxq007/DiffBIR) · [Repo](https://github.com/XPixelGroup/DiffBIR)
- **Popularity:** 4,123 GitHub stars · 9 Hugging Face likes · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “DiffBIR is now a general restoration pipeline that could handle different blind image restoration tasks with a unified generation module.” [source](https://github.com/XPixelGroup/DiffBIR)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41916957)

### GFPGAN

**neural-model** · by Tencent ARC · tens of millions (v1.3/1.4 'clean' variant) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 (with listed third-party components) · released 2021-03 · maintained

- **What it does:** Uses a pretrained StyleGAN2 face prior to restore degraded faces in one forward pass; v1.4 is the usual download. LiteRT, TFLite and CoreML ports exist for phones.
- **Good at:** Fast, natural-looking restoration with permissive licence; integrated in the Real-ESRGAN 'face_enhance' flag and most WebUIs.
- **Weak at:** Occasional artefacts around eyes and mouth and invented details such as glasses; 512 px face crops; colorises by default; hard to export (ONNX/TensorRT threads are among the most commented issues).
- **What people say:** Over 37k GitHub stars; a PetaPixel article headlined it as a free fix for old photos. Issues show users asking for a non-colourising variant, ONNX/TensorRT export and faster inference, and CUDA extension build trouble is a recurring complaint.
- **Links:** [Hugging Face](https://huggingface.co/litert-community/GFPGAN-v1.4-LiteRT) · [Repo](https://github.com/TencentARC/GFPGAN)
- **Family** (as declared on Hugging Face): quantized from [TencentARC/GFPGANv1](https://huggingface.co/TencentARC/GFPGANv1)
- **Discussion:** [1](https://github.com/TencentARC/GFPGAN/issues/11) · [2](https://github.com/TencentARC/GFPGAN/issues/334) · [3](https://news.ycombinator.com/item?id=32265430)
- **Popularity:** 37,732 GitHub stars · 2 Hugging Face likes · 248 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40675986) · [2](https://news.ycombinator.com/item?id=39156418)

### GPEN

**neural-model** · by Alibaba DAMO Academy (Yang Tao et al.) · tens to hundreds of millions (256 to 2048 px variants) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: unclear (no LICENSE file; README says one 2048 px model was taken down for commercial reasons) · released 2021-04 · maintained

- **What it does:** GAN-prior-embedded network with variants that restore faces at 256, 512, 1024 and 2048 pixels, plus colorisation and inpainting.
- **Good at:** Higher-resolution face models (1024/2048 via ModelScope) and the bundled sharp 'selfie' model; can run on CPU.
- **Weak at:** Unclear licensing; the author withdrew GPEN-BFR-2048 'due to commercial issues' then re-released variants through ModelScope.
- **What people say:** A GitHub user says a Windows-edited copy of GPEN runs slower than the Linux version, and shares a standalone Windows package that needs only the NVIDIA driver and no Python, MSVC or CUDA install.
- **Links:** [Repo](https://github.com/yangxy/GPEN) · [Paper](https://arxiv.org/abs/2105.06070)
- **Discussion:** [1](https://github.com/yangxy/GPEN/issues/74)
- **Popularity:** 2,613 GitHub stars

### PMRF (Posterior-Mean Rectified Flow)

**neural-model** · by Guy Ohayon et al. · unknown params · memory need unknown · runs on nvidia, cpu · licence: MIT · released 2024-09 · maintained

- **What it does:** ICLR 2025 blind face restoration that predicts the posterior mean and then applies a rectified-flow step to reach realistic output with few steps.
- **Good at:** Research-grade realism with an MIT licence; weights on the Hub.
- **Weak at:** Small user base; no one-click tool; memory need not documented in what was read.
- **Research note (no link, unverified):** Low download counts so far; mostly appears in recent benchmark comparisons.
- **Links:** [Hugging Face](https://huggingface.co/ohayonguy/PMRF_blind_face_image_restoration) · [Repo](https://github.com/ohayonguy/PMRF)
- **Popularity:** 758 GitHub stars · 23 Hugging Face likes · 558 recent downloads · licence on record: mit

### scikit-image Wiener / Richardson-Lucy deconvolution

**classical-method** · by scikit-image · needs about 50 MB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released unknown · maintained

- **What it does:** Classical deblurring that reverses a known blur kernel (Wiener filter, Richardson-Lucy) without any learned face prior.
- **Good at:** Truthful and deterministic when the blur kernel is known (focus or motion blur); no hallucination.
- **Weak at:** Needs the kernel; amplifies noise; cannot invent missing facial detail.
- **Research note (no link, unverified):** Used as a first pass before neural restoration or when authenticity matters.
- **Links:** [Repo](https://github.com/scikit-image/scikit-image)
- **Popularity:** 6,645 GitHub stars

### facexlib

**library** · by xinntao · n/a (detection, parsing, alignment) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2021-03 · stale

- **What it does:** Face detection, alignment and parsing helpers used by GFPGAN, CodeFormer and Real-ESRGAN to find faces and paste restored crops back seamlessly.
- **Good at:** Gives the restoration models their crop-and-paste pipeline; MIT.
- **Weak at:** Last pushed early 2024; pulls older dependencies.
- **Research note (no link, unverified):** Infrastructure: appears in the install errors people report for GFPGAN/CodeFormer rather than in praise.
- **Links:** [Repo](https://github.com/xinntao/facexlib)
- **Popularity:** 984 GitHub stars · licence on record: MIT

### RestoreFormer / RestoreFormer++

**neural-model** · by Wenzhe Zhou et al. · tens of millions params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2022-03 · stale

- **What it does:** Transformer that uses cross-attention between degraded features and a learned face dictionary; ++ adds a multi-scale dictionary. MLX, OpenVINO, CoreML and web ports exist.
- **Good at:** Permissive licence and strong in its own evaluation; ports to Apple and Intel runtimes.
- **Weak at:** Later comparison papers note it can introduce obvious artefacts under heavy degradation; repos untouched since 2024.
- **Research note (no link, unverified):** Offered as an alternative face model in FaceFusion/ComfyUI chains; no substantial forum threads found.
- **Links:** [Repo](https://github.com/wzhouxiff/RestoreFormerPlusPlus) · [Paper](https://arxiv.org/pdf/2201.06374)
- **Popularity:** 293 GitHub stars · licence on record: Apache-2.0

### VQFR

**neural-model** · by Tencent ARC · tens of millions params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: see repo (no machine-readable licence) · released 2022-05 · stale

- **What it does:** Vector-quantised dictionary face restorer (ECCV 2022 oral) that keeps more high-frequency detail than GFPGAN.
- **Good at:** Sharper detail than earlier GAN-prior models on mild degradation.
- **Weak at:** Artefacts under heavy degradation per later comparisons; not updated since December 2022.
- **Research note (no link, unverified):** No substantial community threads found.
- **Links:** [Repo](https://github.com/TencentARC/VQFR)
- **Popularity:** 355 GitHub stars

## Where to watch

- sczhou/CodeFormer and TencentARC/GFPGAN issues for forks and ports
- NTIRE real-world face restoration challenge reports and their code repos
- OSDFace and HonestFace (one-step diffusion; check whether weights have been released)
- Hugging Face image-to-image models tagged face-restoration
- ComfyUI face-restore nodes (facerestore_cf, ReActor)
