# 2D in-betweening (cartoon frame interpolation)

*Family: [Generation: image, 3D & animation](README.md) · 19 entries · maturity: early · researched 2026-12-02*

Generates the missing drawings between two animation keyframes (or smooths and interpolates anime video), keeping line art and flat colours intact.

**Uses:** Assisting 2D animators with in-between drawings; Converting 12 fps anime to 24-60 fps; Colourising sketch sequences from a character sheet; Smoother GIFs and cel loops

## State of play

Practical day-to-day use is still general video frame interpolation: RIFE (and anime-aware wrappers around it like DRBA and GMFSS) is what people run through Flowframes or REAL Video Enhancer, and it works on small GPUs. True animator-style in-betweening that invents new drawings across big pose changes is research: ToonCrafter (Apache-2.0, SIGGRAPH Asia 2024) uses a video diffusion prior but needs about 24 GB officially and 10-12 GB with community fp16 builds, AniDoc (about 14 GB) colourises sketch sequences and can in-between, and AnimeInbet works on vectorised line graphs but is non-commercial and tied to a 2021 PyTorch stack. 2025's strongest model, ToonComposer, sits on Wan2.1 14B and needs about 57 GB, so it is out of scope here. The category is genuinely thin at the small end. Most daily users never touch the research models: the ncnn/Vulkan RIFE builds and the Video2X front-end are what people install, because they run on any GPU with no Python stack.

## What's still missing

No open in-betweening model under 16 GB that matches ToonComposer (about 57 GB on Wan2.1 14B) or SketchKeyAnime (no code). Nothing production-ready for line-art in-betweening with a commercial licence; AnimeInbet is non-commercial and ToonCrafter is capped at 512x320. Wan/LTX first-last-frame video models were not evaluated here.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AniDoc](#anidoc) | neural-model | 14 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [DRBA (Distance Ratio Based Adjuster)](#drba-distance-ratio-based-adjuster) | tool-app | ? | ? | nvidia | MIT | maintained |
| [Flowframes](#flowframes) | tool-app | 2 GB | ≤16 GB | nvidia, amd | GPL-3.0 | maintained |
| [GMFSS (Fortuna / union)](#gmfss-fortuna--union) | neural-model | ? | ? | nvidia | MIT | maintained |
| [Optical-flow interpolation in OpenCV](#optical-flow-interpolation-in-opencv) | classical-method | 0.1 GB | ≤16 GB | cpu, phone, browser | Apache-2.0 | maintained |
| [REAL Video Enhancer](#real-video-enhancer) | tool-app | 4 GB | ≤16 GB | nvidia, amd, apple, cpu | AGPL-3.0 | active |
| [RIFE (Practical-RIFE)](#rife-practical-rife) | neural-model | 2 GB | ≤16 GB | nvidia, cpu, amd, apple | MIT (models stated to be under the same licence) | maintained |
| [rife-ncnn-vulkan](#rife-ncnn-vulkan) | library | 2 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | maintained |
| [VFIMamba](#vfimamba) | neural-model | 0.3 GB | ≤16 GB | nvidia | Apache-2.0 (components RIFE, EMA-VFI, MambaIR, SGM-VFI keep their own) | maintained |
| [Video2X](#video2x) | tool-app | 2 GB | ≤16 GB | cpu, nvidia, amd, apple | AGPL-3.0 | active |
| [AMT (All-Pairs Multi-Field Transforms)](#amt-all-pairs-multi-field-transforms) | neural-model | ? | ? | nvidia, cpu | CC BY-NC 4.0 (non-commercial) | stale |
| [AnimeInbet](#animeinbet) | neural-model | ? | ? | nvidia | Non-commercial code; MixamoLine240 dataset CC BY-NC-SA 4.0 | stale |
| [AnimeInterp](#animeinterp) | neural-model | ? | ? | nvidia | MIT | superseded |
| [EMA-VFI](#ema-vfi) | neural-model | ? | ? | nvidia | Apache-2.0 | stale |
| [FILM (Frame Interpolation for Large Motion)](#film-frame-interpolation-for-large-motion) | neural-model | ? | ? | nvidia, cpu | Apache-2.0 | stale |
| [GIMM-VFI](#gimm-vfi) | neural-model | ? | ? | nvidia | Licence shown as NOASSERTION on GitHub; check repo | stale |
| [Squirrel-RIFE](#squirrel-rife) | tool-app | ? | ? | nvidia | GPL-3.0 | superseded |
| [Thin-plate-spline line inbetweening (tps-inbetween)](#thin-plate-spline-line-inbetweening-tps-inbetween) | neural-model | ? | ? | nvidia | MIT | stale |
| [ToonCrafter](#tooncrafter) | neural-model | 10 GB | ≤16 GB | nvidia | Apache-2.0 code (repo label); no licence stated for the weights on the repo page | stale |

## Entries

### AniDoc

**neural-model** · by Robbyant Research (Ant Group) · SVD-based with ControlNet params · needs about 14 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-12 · maintained

- **What it does:** Colourises a 14-frame sketch sequence to match a reference character sheet, with correspondence from CoTracker2; the paper also targets sparse-sketch in-betweening.
- **Good at:** Tracks identity from a character sheet through large pose changes; Apache-2.0.
- **Weak at:** Sparse-sketch interpolation code and training code were still unreleased per the README; fixed 14-frame clips; about 14 GB inference.
- **What people say:** Users on GitHub call the sketch-colourisation results impressive and accurate, and see it as useful for animators. Common asks are for the sparse-sketch in-betweening code to be released, for long-video colourisation, and for checkpoints (including CoTracker) on Hugging Face. Others report that the inference script needed small fixes, and one user built a Windows version with a Gradio interface that works well.
- **Links:** [Repo](https://github.com/robbyant-research/AniDoc)
- **Discussion:** [1](https://github.com/robbyant-research/AniDoc/issues/6) · [2](https://github.com/robbyant-research/AniDoc/issues/14) · [3](https://github.com/robbyant-research/AniDoc/issues/3) · [4](https://github.com/robbyant-research/AniDoc/issues/4) · [5](https://github.com/robbyant-research/AniDoc/issues/7) · [6](https://github.com/robbyant-research/AniDoc/issues/9)
- **Popularity:** 582 GitHub stars · licence on record: Apache-2.0

### DRBA (Distance Ratio Based Adjuster)

**tool-app** · by routineLife1 · wraps RIFE or GMFSS with GMFlow params · memory need unknown · runs on nvidia · licence: MIT · released 2024-07 · maintained

- **What it does:** Control layer for interpolation networks aimed at anime that computes a distance-ratio map to keep original pacing and avoid distortions on nonlinear regions.
- **Good at:** Anime-specific pacing logic on top of RIFE speed or GMFSS quality; scene-change detection; VapourSynth/TensorRT variant.
- **Weak at:** README does not say how 'ones and twos' duplicate frames are handled; NVIDIA needed for hardware encode.
- **Links:** [Repo](https://github.com/routineLife1/DRBA)
- **Popularity:** 59 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/routineLife1/DRBA/issues/3) · [2](https://github.com/routineLife1/DRBA/issues/7)

### Flowframes

**tool-app** · by n00mkrad · wraps RIFE and DAIN-NCNN params · needs about 2 GB of memory (estimate) · runs on nvidia, amd · licence: GPL-3.0 · released 2020-11 · maintained

- **What it does:** Windows GUI for video interpolation using RIFE (CUDA or NCNN) or DAIN (NCNN).
- **Good at:** Point-and-click interpolation with a long track record in anime-upscaling circles; NCNN builds can use non-NVIDIA GPUs.
- **Weak at:** Windows only; model updates lag upstream (issue asks how to install new RIFE models).
- **What people say:** Users run it to interpolate frames with RIFE, for example to bring restored Super 8 footage up to a smoother frame rate, and describe it as free with extra features on Patreon. One user reported that it would not install because it could not download its required files.
- **Links:** [Repo](https://github.com/n00mkrad/flowframes)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39124067) · [2](https://news.ycombinator.com/item?id=32475014) · [3](https://github.com/n00mkrad/flowframes/issues/392)
- **Popularity:** 2,108 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Flowframes Windows GUI for video interpolation - Supports RIFE (Pytorch & NCNN), DAIN (NCNN), and FLAVR (Pytorch) implementations.” [source](https://github.com/n00mkrad/flowframes)
- **Discussions that name it:** [1](https://github.com/n00mkrad/flowframes/issues/178) · [2](https://github.com/n00mkrad/flowframes/issues/300) · [3](https://github.com/n00mkrad/flowframes/issues/357)

### GMFSS (Fortuna / union)

**neural-model** · by 98mxr · GMFlow-based anime VFI params · memory need unknown · runs on nvidia · licence: MIT · released 2023-04 · maintained

- **What it does:** GMFlow-based video frame interpolation tuned for anime, used as the quality option in DRBA and REAL Video Enhancer.
- **Good at:** Better handling of anime line motion than plain RIFE at higher cost.
- **Weak at:** Slower than RIFE; few docs.
- **Research note (no link, unverified):** Credited in REAL Video Enhancer as a 'GMFlow based Anime VFI' model.
- **Links:** [Repo](https://github.com/98mxr/GMFSS_Fortuna)
- **Popularity:** 87 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/98mxr/GMFSS_Fortuna/pull/11) · [2](https://github.com/98mxr/GMFSS_Fortuna/issues/10) · [3](https://github.com/98mxr/GMFSS_Fortuna/issues/9) · [4](https://github.com/98mxr/GMFSS_Fortuna/issues/8)

### Optical-flow interpolation in OpenCV

**classical-method** · by OpenCV community · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser · licence: Apache-2.0 · released unknown · maintained

- **What it does:** Classical dense optical flow (Farneback, DIS) plus warping and blending to synthesize intermediate frames with no learned model.
- **Good at:** Zero training, CPU only, predictable; a baseline that tells you if a neural model is worth running.
- **Weak at:** Ghosting and smearing on flat-colour cartoons with big motion; cannot invent new drawings.
- **Research note (no link, unverified):** The motivation for AnimeInterp and AnimeInbet is exactly that generic flow fails on animation.
- **Links:** [Repo](https://github.com/opencv/opencv)
- **Popularity:** 91,819 GitHub stars · licence on record: Apache-2.0

### REAL Video Enhancer

**tool-app** · by TNTwise · RIFE 4.6-4.25, GMFSS, IFRNet plus upscalers params · needs about 4 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: AGPL-3.0 · released 2023-02 · active

- **What it does:** Cross-platform GUI for interpolation, upscaling and denoising with TensorRT, PyTorch and NCNN-Vulkan backends and anime upscalers (AnimeJaNai, AniSD, AnimeSR).
- **Good at:** Runs on Windows, Linux and macOS; NCNN backend needs only 4 GB VRAM and any Vulkan 1.3 GPU.
- **Weak at:** TensorRT can fail on cards with limited VRAM; ROCm path flagged buggy; PyInstaller builds may be flagged as malware falsely.
- **What people say:** A user says it runs beautifully and they use it daily, but asks for a way to set a fixed upscaling resolution that keeps the aspect ratio so output is not stretched or padded with black boxes.
- **Links:** [Repo](https://github.com/TNTwise/REAL-Video-Enhancer)
- **Discussion:** [1](https://github.com/TNTwise/REAL-Video-Enhancer/issues/9)
- **Popularity:** 2,462 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://github.com/TNTwise/REAL-Video-Enhancer/issues/229) · [2](https://github.com/TNTwise/REAL-Video-Enhancer/issues/184) · [3](https://github.com/TNTwise/REAL-Video-Enhancer/issues/105) · [4](https://github.com/TNTwise/REAL-Video-Enhancer/issues/165)

### RIFE (Practical-RIFE)

**neural-model** · by hzwer · small flow network, lite variants params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu, amd, apple · licence: MIT (models stated to be under the same licence) · released 2020-11 · maintained

- **What it does:** Real-time intermediate flow estimation for frame interpolation; v4.25 and v4.26 (Sep 2024) are the usual picks and the 4.25 notes say anime scenes were significantly improved.
- **Good at:** Fast, tiny and everywhere: ComfyUI, Flowframes, NCNN-Vulkan builds, TensorRT; runs on 4 GB Vulkan GPUs through NCNN.
- **Weak at:** No dedicated anime model; interpolates held frames badly without dedup logic; the original author says he moved to LLM research and may not continue.
- **What people say:** In an issue, the author said he has largely moved from CV to LLM research and is unsure he will improve RIFE further; users still request a successor.
- **Links:** [Hugging Face](https://huggingface.co/Comfy-Org/Frame-Interpolation) · [Repo](https://github.com/hzwer/Practical-RIFE)
- **Discussion:** [1](https://github.com/hzwer/Practical-RIFE/issues/144)
- **Popularity:** 1,060 GitHub stars · 68 Hugging Face likes · 108,641 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://github.com/hzwer/Practical-RIFE/issues/34) · [2](https://github.com/hzwer/Practical-RIFE/issues/81)

### rife-ncnn-vulkan

**library** · by nihui · RIFE variants (v1.2 to v4.6 and rife-anime) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released unknown · maintained

- **What it does:** Portable RIFE frame interpolation built on ncnn and Vulkan, so it needs no CUDA or PyTorch; ships a rife-anime model plus TTA and UHD modes and an FFmpeg recipe for whole videos.
- **Good at:** Runs on Intel, AMD and NVIDIA GPUs, and on CPU with -g -1; prebuilt binaries for Windows, Linux and macOS; the engine behind several GUI front-ends.
- **Weak at:** Command-line only; sensitive to GPU driver versions; high thread counts raise GPU memory use; no anime-specific pacing logic.
- **What people say:** Users run it where the PyTorch-based DAIN did not work, such as on an M1 Mac. One user benchmarking against the PyTorch CUDA version found the CUDA build clearly faster, with this Vulkan build using much less of the GPU. Requests include newer RIFE 4.7 and 4.8 anime models, a VapourSynth or Avisynth plugin, and working ensemble mode for 4.6.
- **Links:** [Repo](https://github.com/nihui/rife-ncnn-vulkan)
- **Discussion:** [1](https://news.ycombinator.com/item?id=32666598) · [2](https://github.com/nihui/rife-ncnn-vulkan/issues/22) · [3](https://github.com/nihui/rife-ncnn-vulkan/issues/66) · [4](https://github.com/nihui/rife-ncnn-vulkan/issues/11) · [5](https://github.com/nihui/rife-ncnn-vulkan/issues/56)
- **Popularity:** 1,147 GitHub stars · licence on record: MIT

### VFIMamba

**neural-model** · by MCG-NJU (NeurIPS 2024) · VFIMamba-S and VFIMamba params · needs about 0.3 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 (components RIFE, EMA-VFI, MambaIR, SGM-VFI keep their own) · released 2024-07 · maintained

- **What it does:** Frame interpolation built on a state-space (Mamba) backbone, 2x or arbitrary Nx, with an efficient S variant.
- **Good at:** Efficient on high-resolution input (README says scale 0.5 for 2K and 0.25 for 4K).
- **Weak at:** Pinned old CUDA 11.7 / torch 1.13 / mamba_ssm stack; not tuned for cartoons.
- **Links:** [Repo](https://github.com/MCG-NJU/VFIMamba) · [Paper](https://arxiv.org/abs/2407.02315)
- **Popularity:** 159 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/MCG-NJU/VFIMamba/pull/1)

### Video2X

**tool-app** · by k4yt3x and contributors · wraps Real-ESRGAN, Real-CUGAN, Anime4K v4 and RIFE params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: AGPL-3.0 · released 2018 · active

- **What it does:** Video upscaler and frame interpolator with a Windows installer, Linux AppImage and Docker images, running its models through ncnn/Vulkan.
- **Good at:** One tool for anime upscaling and RIFE interpolation; works on any Vulkan GPU; free Colab path.
- **Weak at:** Needs an AVX2 CPU and a Vulkan GPU; AGPL licence matters if you embed it in a service; no new-drawing in-betweening.
- **What people say:** One user upscaled an old low-quality anime DVD rip with it and found the output good enough and easy to install, using its embedded ffmpeg for encoding. Another noted that its bundled models are tuned toward anime. A reported problem is an output video that stays black while the audio plays.
- **Links:** [Repo](https://github.com/k4yt3x/video2x)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44988392) · [2](https://news.ycombinator.com/item?id=39893877) · [3](https://github.com/k4yt3x/video2x/issues/77)
- **Popularity:** 22,979 GitHub stars · licence on record: AGPL-3.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The precompiled binaries require CPUs with AVX2 support.” [source](https://github.com/k4yt3x/video2x)
- **Discussions that name it:** [1](https://github.com/k4yt3x/video2x/issues/628) · [2](https://github.com/k4yt3x/video2x/issues/255)

### AMT (All-Pairs Multi-Field Transforms)

**neural-model** · by MCG-NKU (CVPR 2023) · AMT-S, AMT-L, AMT-G variants params · memory need unknown · runs on nvidia, cpu · licence: CC BY-NC 4.0 (non-commercial) · released 2023-04 · stale

- **What it does:** Lightweight, fast frame interpolation with small, large and giant checkpoints and an arbitrary-timestep GoPro model; takes video or frame folders.
- **Good at:** Small checkpoints; multi-frame input; arbitrary timestep model.
- **Weak at:** Non-commercial; not anime-specific; no hardware figures published.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/MCG-NKU/AMT)
- **Popularity:** 275 GitHub stars
- **When to use it, from the project's page** (picked by a model, not rewritten): “It aims to provide practical solutions for video generation from a few given frames (at least two frames).” [source](https://github.com/MCG-NKU/AMT)

### AnimeInbet

**neural-model** · by Siyao Li et al. · not stated params · memory need unknown · runs on nvidia · licence: Non-commercial code; MixamoLine240 dataset CC BY-NC-SA 4.0 · released 2023-08 · stale

- **What it does:** Converts two line drawings into vertex graphs, matches vertices with a transformer and fuses the graphs to produce intermediate line frames.
- **Good at:** Works on clean line art without colour; produces geometry-aware in-betweens.
- **Weak at:** Black-and-white line input only; pinned to Python 3.8 / PyTorch 1.7 / CUDA 10.1; non-commercial.
- **Research note (no link, unverified):** Later papers use it as a baseline.
- **Links:** [Repo](https://github.com/lisiyao21/AnimeInbet) · [Paper](https://arxiv.org/abs/2309.16643)
- **Popularity:** 373 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “To preserve the precision and detail of the line drawings, we propose a new approach, AnimeInbet, which geometrizes raster line drawings into graphs of endpoints and reframes the inbetweening task as a graph fusion problem with vertex repositioning.” [source](https://github.com/lisiyao21/AnimeInbet)

### AnimeInterp

**neural-model** · by Siyao Li et al. · not stated params · memory need unknown · runs on nvidia · licence: MIT · released 2021 · superseded

- **What it does:** CVPR 2021 animation-specific video interpolation with segment-guided matching, recurrent flow refinement and the ATD-12K triplet dataset (12,000 triplets).
- **Good at:** First model designed for cartoon motion rather than photographic video; dataset is still the common benchmark.
- **Weak at:** README requires PyTorch 0.4 to 1.1; superseded by RIFE-family models in practice.
- **Research note (no link, unverified):** The author points to AnimeInbet as the newer follow-up.
- **Links:** [Repo](https://github.com/lisiyao21/AnimeInterp)
- **Popularity:** 465 GitHub stars

### EMA-VFI

**neural-model** · by MCG-NJU (CVPR 2023) · not stated params · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2023-03 · stale

- **What it does:** Inter-frame attention for efficient video frame interpolation.
- **Good at:** Clean Apache-2.0 reference implementation.
- **Weak at:** No anime tuning; no updates since 2023.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/MCG-NJU/EMA-VFI)
- **Popularity:** 505 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “In this work, we propose to exploit inter-frame attention for extracting motion and appearance information in video frame interpolation.” [source](https://github.com/MCG-NJU/EMA-VFI)

### FILM (Frame Interpolation for Large Motion)

**neural-model** · by Google Research · not stated params · memory need unknown · runs on nvidia, cpu · licence: Apache-2.0 · released 2022-01 · stale

- **What it does:** Single-network frame interpolation designed for large motion between near-duplicate photos; shipped in the ComfyUI frame-interpolation bundle as film_net_fp16.
- **Good at:** Handles larger displacement than early RIFE versions.
- **Weak at:** Photographic training data; last updated 2024.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/google-research/frame-interpolation)
- **Popularity:** 3,157 GitHub stars · licence on record: Apache-2.0

### GIMM-VFI

**neural-model** · by Gong et al. (NeurIPS 2024) · not stated params · memory need unknown · runs on nvidia · licence: Licence shown as NOASSERTION on GitHub; check repo · released 2024-05 · stale

- **What it does:** Generalizable implicit motion modelling for frame interpolation, with arbitrary-timestep interpolation.
- **Good at:** Arbitrary-timestep output, useful for retiming.
- **Weak at:** Heavier than RIFE; not anime-specific.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/GSeanCDAT/GIMM-VFI)
- **Popularity:** 408 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “GIMM-VFI performs generalizable continuous motion modeling and interpolations between two adjacent video frames at arbitrary timesteps.” [source](https://github.com/GSeanCDAT/GIMM-VFI)

### Squirrel-RIFE

**tool-app** · by Justin62628 · RIFE-based params · memory need unknown · runs on nvidia · licence: GPL-3.0 · released 2021-01 · superseded

- **What it does:** Older Chinese-language RIFE interpolation GUI aimed at removing anime stutter, with frame-extraction handling.
- **Good at:** Was the go-to anime interpolation tool in its time.
- **Weak at:** No updates since 2023.
- **Research note (no link, unverified):** Listed for completeness.
- **Links:** [Repo](https://github.com/Justin62628/Squirrel-RIFE)
- **Popularity:** 3,530 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/Justin62628/Squirrel-RIFE/issues/73) · [2](https://github.com/Justin62628/Squirrel-RIFE/issues/323) · [3](https://github.com/Justin62628/Squirrel-RIFE/issues/332) · [4](https://github.com/Justin62628/Squirrel-RIFE/issues/148) · [5](https://github.com/Justin62628/Squirrel-RIFE/issues/149)

### Thin-plate-spline line inbetweening (tps-inbetween)

**neural-model** · by Tian-one et al. · not stated params · memory need unknown · runs on nvidia · licence: MIT · released 2024-08 · stale

- **What it does:** Uses thin-plate spline warping to handle large motion in line-art in-betweening and introduces a weighted Chamfer distance metric.
- **Good at:** Handles large motion in line art with a small research codebase.
- **Weak at:** Small project (about 48 stars) with no GUI.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/Tian-one/tps-inbetween) · [Paper](https://arxiv.org/abs/2408.09131)
- **Popularity:** 48 GitHub stars · licence on record: MIT

### ToonCrafter

**neural-model** · by Tencent AI Lab and CUHK (Doubiiu) · DynamiCrafter-based video diffusion params · needs about 10 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 code (repo label); no licence stated for the weights on the repo page · released 2024-05 · stale

- **What it does:** Interpolates two cartoon frames with an image-to-video diffusion prior, at 512x320 up to 16 frames, with sparse-sketch guidance and reference-based sketch colourisation.
- **Good at:** Handles big motion between keyframes that flow-based interpolators smear; sketch guidance and colourisation modes.
- **Weak at:** Official figure is about 24 GB (users report 24-27 GB); community pruned fp16 builds run around 10-12 GB; output is inconsistent and fixed small resolution; authors warn it is research code.
- **What people say:** Users hit CUDA out-of-memory on an RTX 3090 with the full 16-frame length and asked for quantized or lower-VRAM variants and a sketch-guidance release. One Colab T4 report was closed because it belonged to a third-party fork.
- **Links:** [Hugging Face](https://huggingface.co/Doubiiu/ToonCrafter) · [Repo](https://github.com/Doubiiu/ToonCrafter)
- **Discussion:** [1](https://github.com/Doubiiu/ToonCrafter/issues/71) · [2](https://github.com/Doubiiu/ToonCrafter/issues/74)
- **Popularity:** 6,079 GitHub stars · 210 Hugging Face likes · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “ToonCrafter (512x320) is a video diffusion model that takes in two still images as conditioning images and text prompt describing dynamics, and generates interpolation videos from them.” [source](https://huggingface.co/Doubiiu/ToonCrafter)

## Where to watch

- github.com/TencentARC (ToonComposer)
- github.com/lisiyao21
- TNTwise/REAL-Video-Enhancer and routineLife1 on GitHub
- arXiv cs.CV: 'inbetweening', 'sketch-guided animation'
- ComfyUI frame-interpolation nodes (Fannovel16)
- Awesome-AI4Animation survey list
