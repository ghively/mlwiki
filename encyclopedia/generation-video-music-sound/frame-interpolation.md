# Frame interpolation

*Family: [Generation: video, music & sound](README.md) · 13 entries · maturity: mature · researched 2026-12-02*

Synthesises extra frames between existing ones to raise frame rate, make slow motion or smooth AI-generated clips.

**Uses:** smoothing 16-24 fps AI video to 30/60 fps; slow motion; anime and game footage; bridging keyframes

## State of play

RIFE (Practical-RIFE 4.25/4.26) is the de-facto standard with ports for ncnn, MLX, LiteRT and TensorRT, and it ships inside ComfyUI, Video2X, Flowframes and SVP. FILM (archived), GIMM-VFI and VFIMamba are quality or arbitrary-timestep alternatives, while ffmpeg minterpolate and OpenCV optical flow remain the classical baselines. Generative interpolation (ToonCrafter, LTX-2.3's latent temporal upscaler) handles large motion and cartoon in-betweening. Remaining issues are ghosting on occlusion, scene-cut handling and animation timing (twos/threes).

## What's still missing

No open model handles animation timing (holds, ones/twos) or fast occluding motion without visible ghosting; open generative interpolators are heavy and rarely fit 16 GB at HD.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [FFmpeg minterpolate (motion-compensated interpolation)](#ffmpeg-minterpolate-motion-compensated-interpolation) | classical-method | 1 GB | ≤16 GB | cpu | LGPL/GPL | maintained |
| [Flowframes](#flowframes) | tool-app | 4 GB | ≤16 GB | nvidia, amd | GPL-3.0 | maintained |
| [GIMM-VFI](#gimm-vfi) | neural-model | 4 GB | ≤16 GB | nvidia | unknown (card has no licence; repo 'NOASSERTION') | maintained |
| [LTX-2.3 temporal upscaler x2](#ltx-23-temporal-upscaler-x2) | neural-model | 12 GB | ≤16 GB | nvidia, apple | LTX-2 Community License | active |
| [Optical-flow warping (OpenCV Farneback / DIS)](#optical-flow-warping-opencv-farneback--dis) | classical-method | 1 GB | ≤16 GB | cpu, nvidia, phone | Apache-2.0 | maintained |
| [RIFE / Practical-RIFE (v4.x)](#rife--practical-rife-v4x) | neural-model | 2 GB | ≤16 GB | nvidia, amd, apple, cpu, phone | MIT | maintained |
| [SmoothVideo Project (SVP)](#smoothvideo-project-svp) | tool-app | 4 GB | ≤16 GB | nvidia, amd, cpu | Proprietary freeware with paid Pro tier | active |
| [Video2X](#video2x) | tool-app | 2 GB | ≤16 GB | nvidia, amd, cpu | AGPL-3.0 | maintained |
| [Waifu2x-Extension-GUI](#waifu2x-extension-gui) | tool-app | 2 GB | ≤16 GB | nvidia, amd, cpu | Free for personal use only (custom licence; not open source) | active |
| [FILM (Frame Interpolation for Large Motion)](#film-frame-interpolation-for-large-motion) | neural-model | 4 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | stale |
| [rife-ncnn-vulkan](#rife-ncnn-vulkan) | library | 2 GB | ≤16 GB | nvidia, amd, apple, cpu, phone | MIT | stale |
| [ToonCrafter](#tooncrafter) | neural-model | 16 GB | ≤16 GB | nvidia | Apache-2.0 | stale |
| [VFIMamba and EMA-VFI](#vfimamba-and-ema-vfi) | neural-model | 4 GB | ≤16 GB | nvidia | Apache-2.0 | stale |

## Entries

### FFmpeg minterpolate (motion-compensated interpolation)

**classical-method** · by FFmpeg project · needs about 1 GB of memory (estimate) · runs on cpu · licence: LGPL/GPL · released 2015 · maintained

- **What it does:** A built-in block-matching motion-compensated interpolation filter (mci/obmc) that raises frame rate with no neural network.
- **Good at:** Available everywhere ffmpeg runs, no GPU needed, scriptable, deterministic.
- **Weak at:** Visible warping and blocking; slow on CPU; never as clean as RIFE.
- **What people say:** A Hacker News commenter raised Mad Max 2 from 24 to 100 fps with it and could see exactly which frames were synthesised when stepping through, a good summary of its limits.
- **Links:** [Home](https://ffmpeg.org/ffmpeg-filters.html#minterpolate)
- **Discussion:** [1](https://news.ycombinator.com/item?id=34059744)

### Flowframes

**tool-app** · by n00mkrad · n/a (RIFE / DAIN / GMFSS wrappers) params · needs about 4 GB of memory (estimate) · runs on nvidia, amd · licence: GPL-3.0 · released 2020-11 · maintained

- **What it does:** A Windows GUI that interpolates video frame rate with RIFE (CUDA or ncnn) or DAIN, with scene-change detection and loop/GIF handling.
- **Good at:** Easy to use for anime and gameplay smoothing, supports AMD via ncnn.
- **Weak at:** Windows only; subject to the artefacts of the underlying models.
- **What people say:** One restorer used Flowframes with RIFE to interpolate Super 8 footage to 60 fps after fixing its speed, and found the added frames brought out a lot of detail. Commenters call it a free option for frame interpolation with some features behind a Patreon, and one user reported it would not install because it could not download its required files.
- **Links:** [Repo](https://github.com/n00mkrad/flowframes)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39124067) · [2](https://news.ycombinator.com/item?id=32475014) · [3](https://github.com/n00mkrad/flowframes/issues/392)
- **Popularity:** 2,108 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Flowframes Windows GUI for video interpolation - Supports RIFE (Pytorch & NCNN), DAIN (NCNN), and FLAVR (Pytorch) implementations.” [source](https://github.com/n00mkrad/flowframes)
- **Discussions that name it:** [1](https://github.com/n00mkrad/flowframes/issues/300) · [2](https://github.com/n00mkrad/flowframes/issues/357)

### GIMM-VFI

**neural-model** · by NTU S-Lab / Nanyang (Zujin Guo et al.), NeurIPS 2024 · tens of millions (RAFT and FlowFormer variants) params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: unknown (card has no licence; repo 'NOASSERTION') · released 2024-11 · maintained

- **What it does:** Interpolation with implicit motion modelling so any intermediate timestamp (not only the midpoint) can be sampled, enabling smooth 8x or arbitrary-fps conversion.
- **Good at:** Arbitrary-timestep output and high quality at large multiples, Kijai ComfyUI conversion.
- **Weak at:** Slower than RIFE, CuPy dependency headaches, out-of-memory on T4 reported, unclear licence.
- **What people say:** Users on GitHub call it likely the best interpolation tool available and are impressed by its results, but report friction: an 80+ package requirements list that one user says needs a cleanup, unclear instructions on whether input should be frames or an mp4, CuPy/CUDA setup errors, and out-of-memory crashes on a T4 GPU. One person trying to reproduce training saw blur and ghosting in moving regions.
- **Links:** [Hugging Face](https://huggingface.co/Kijai/GIMM-VFI_safetensors) · [Repo](https://github.com/GSeanCDAT/GIMM-VFI)
- **Discussion:** [1](https://github.com/GSeanCDAT/GIMM-VFI/issues/3) · [2](https://github.com/GSeanCDAT/GIMM-VFI/issues/7) · [3](https://github.com/GSeanCDAT/GIMM-VFI/issues/15) · [4](https://github.com/GSeanCDAT/GIMM-VFI/issues/6) · [5](https://github.com/GSeanCDAT/GIMM-VFI/issues/14)
- **Popularity:** 408 GitHub stars · 11 Hugging Face likes · licence on record: other
- **Discussions that name it:** [1](https://github.com/GSeanCDAT/GIMM-VFI/issues/13)

### LTX-2.3 temporal upscaler x2

**neural-model** · by Lightricks · 0.26 GB latent network params · needs about 12 GB of memory (estimate) · runs on nvidia, apple · licence: LTX-2 Community License · released 2026-03 · active

- **What it does:** A latent-space frame-rate doubling network shipped with LTX-2.3 for multi-stage pipelines that generates at half the fps and doubles it before decoding.
- **Good at:** Cheaper than separate pixel-space interpolation, integrated with the LTX pipeline and audio.
- **Weak at:** Only usable with LTX latents, not arbitrary video.
- **Research note (no link, unverified):** Mentioned in the model-card checkpoint table; few external opinions.
- **Links:** [Hugging Face](https://huggingface.co/Lightricks/LTX-2.3)
- **Family** (as declared on Hugging Face): others here built on it: [Sulphur-2 (community LTX-2.3 fine-tune)](../generation-video-music-sound/text-to-video.md#sulphur-2-community-ltx-23-fine-tune), [LTX-2.3 22B (UD-Q4_K_M GGUF)](../runtimes-tooling-serving/local-diffusion-and-video-generation-runtimes-and-offload-stable-diffu.md#ltx-23-22b-ud-q4_k_m-gguf)
- **Popularity:** 2,038 Hugging Face likes · 962,451 recent downloads · licence on record: other

### Optical-flow warping (OpenCV Farneback / DIS)

**classical-method** · by OpenCV community · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: Apache-2.0 · released 2003 · maintained

- **What it does:** Dense optical flow (Farneback, DIS, TV-L1) plus forward/backward warp and blend to synthesise in-between frames; the building block behind many classic slow-mo and morph tools.
- **Good at:** Runs on CPU, tiny and explainable, good for stabilising pipelines and for baselines.
- **Weak at:** Breaks on occlusions and large motion; needs hand tuning.
- **What people say:** Seen in the FILM thread as the baseline against which learned interpolators are compared; NVIDIA's optical flow SDK is the hardware-accelerated cousin.
- **Discussion:** [1](https://news.ycombinator.com/item?id=34059744)

### RIFE / Practical-RIFE (v4.x)

**neural-model** · by hzwer (Zhewei Huang) and community · about 10M (4.25 lite smaller; heavy variants larger) params · needs about 2 GB of memory (estimate) · runs on nvidia, amd, apple, cpu, phone · licence: MIT · released 2020-11 · maintained

- **What it does:** Real-time Intermediate Flow Estimation: a tiny optical-flow-plus-warp network that synthesises in-between frames; the Practical-RIFE 4.x series (4.25, 4.26, lite and heavy) is the de-facto default for local interpolation and for smoothing AI-generated video.
- **Good at:** Fast on any GPU, tiny weights, ports to ncnn-Vulkan, MLX, LiteRT and TensorRT, used inside ComfyUI, Video2X, Flowframes, SVP and ffmpeg pipelines.
- **Weak at:** Ghosting and warped limbs on fast, occluded or repeated motion; artefacts at scene changes; no animation timing awareness; newer 4.2x releases sometimes look less smooth at high multiples.
- **What people say:** Practical-RIFE issues compare versions (users say 4.7 had fewer artefacts than 4.6 inside SVP, others say 4.20 is less smooth at high multiples) and the author recommends 4.25 for most scenes; ComfyUI ports report no GPU use or MPS errors on Mac.
- **Links:** [Repo](https://github.com/hzwer/Practical-RIFE) · [Home](https://github.com/hzwer/ECCV2022-RIFE)
- **Discussion:** [1](https://github.com/hzwer/Practical-RIFE/issues/34) · [2](https://github.com/Fannovel16/ComfyUI-Frame-Interpolation/issues/47)
- **Popularity:** 1,060 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/hzwer/Practical-RIFE/issues/81) · [2](https://github.com/hzwer/Practical-RIFE/issues/41) · [3](https://github.com/hzwer/Practical-RIFE/issues/9)

### SmoothVideo Project (SVP)

**tool-app** · by SVP Team · n/a (RIFE/TensorRT or flow-based 'SVP' engines) params · needs about 4 GB of memory (estimate) · runs on nvidia, amd, cpu · licence: Proprietary freeware with paid Pro tier · released 2010 · active

- **What it does:** A Windows (and Linux) real-time frame-rate converter that sits between mpv/VLC/MPC and the display, using either optical-flow SVP engines or RIFE via TensorRT.
- **Good at:** Real-time playback at 60+ fps with a choice of engines.
- **Weak at:** Interpolation artefacts at scene changes and with overlays; commercial Pro tier.
- **What people say:** A Practical-RIFE thread shows SVP users testing RIFE versions in the player and noting that artefacts remain on tricky shots.
- **Links:** [Home](https://svp-team.com/)
- **Discussion:** [1](https://github.com/hzwer/Practical-RIFE/issues/34)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=4955712)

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
- **Discussions that name it:** [1](https://github.com/k4yt3x/video2x/issues/628) · [2](https://github.com/k4yt3x/video2x/issues/74) · [3](https://github.com/k4yt3x/video2x/issues/255) · [4](https://github.com/k4yt3x/video2x/pull/147)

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

### FILM (Frame Interpolation for Large Motion)

**neural-model** · by Google Research · tens of millions params · needs about 4 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2022-05 · stale

- **What it does:** A single-network interpolator trained on regular frames that handles large motion between two images and is much used for 'photo to video' morphs and bridging gaps in AI-generated clips; the research repo is archived.
- **Good at:** Large-motion and near-duplicate photo interpolation without separate flow or depth networks, TensorFlow and PyTorch ports, ComfyUI nodes.
- **Weak at:** Slower than RIFE; teeth and faces can appear ghosted; archived upstream (August 2024); fails on Mac in ComfyUI.
- **What people say:** The 2022 Hacker News thread debated the soap-opera effect for animation and noted a user pushing ffmpeg minterpolate for comparison; people in ComfyUI report TorchScript/MPS errors on Mac.
- **Links:** [Repo](https://github.com/google-research/frame-interpolation) · [Home](https://huggingface.co/Comfy-Org/Frame-Interpolation)
- **Discussion:** [1](https://news.ycombinator.com/item?id=34059744) · [2](https://github.com/Fannovel16/ComfyUI-Frame-Interpolation/issues/47)
- **Popularity:** 3,157 GitHub stars · 68 Hugging Face likes · 108,641 recent downloads · licence on record: Apache-2.0

### rife-ncnn-vulkan

**library** · by nihui · RIFE weights via ncnn params · needs about 2 GB of memory (estimate) · runs on nvidia, amd, apple, cpu, phone · licence: MIT · released 2021-01 · stale

- **What it does:** A portable ncnn/Vulkan command-line build of RIFE that needs no Python or CUDA and runs on AMD, Intel, NVIDIA and Apple GPUs.
- **Good at:** Dependency-free, works on any Vulkan GPU including phones and iGPUs, packaged in Video2X and GUI tools.
- **Weak at:** Bundles older RIFE versions; no commits since January 2024.
- **Research note (no link, unverified):** Still the quickest way to try RIFE on non-NVIDIA cards, cited by Video2X as the interpolation engine.
- **Links:** [Repo](https://github.com/nihui/rife-ncnn-vulkan)
- **Popularity:** 1,147 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=32666598) · [2](https://github.com/nihui/rife-ncnn-vulkan/issues/22)

### ToonCrafter

**neural-model** · by Tencent ARC / CUHK (Doubiiu) · about 10 GB checkpoint (DynamiCrafter-based) params · needs about 16 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-05 · stale

- **What it does:** A generative cartoon interpolation model that fills in the motion between two keyframes (with optional sketch guidance) for 2D animation workflows.
- **Good at:** Hand-drawn style in-betweening that classic flow interpolation cannot do (big motion, occlusion).
- **Weak at:** 512x320-class output, memory-hungry (users report 24-27 GB at first), slow, no updates since March 2025.
- **What people say:** A GitHub thread asked about VRAM: replies said it required 27 GB at release, one user ran it on 24 GB with crashes, another needed 12 minutes on a 4060 Ti 16 GB through a Windows fork.
- **Links:** [Hugging Face](https://huggingface.co/Doubiiu/ToonCrafter) · [Repo](https://github.com/Doubiiu/ToonCrafter)
- **Discussion:** [1](https://github.com/Doubiiu/ToonCrafter/issues/2) · [2](https://github.com/Doubiiu/ToonCrafter/issues/28)
- **Popularity:** 6,079 GitHub stars · 210 Hugging Face likes · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “ToonCrafter (512x320) is a video diffusion model that takes in two still images as conditioning images and text prompt describing dynamics, and generates interpolation videos from them.” [source](https://huggingface.co/Doubiiu/ToonCrafter)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The autoencoding part of the model is lossy, resulting in slight flickering artifacts.” [source](https://huggingface.co/Doubiiu/ToonCrafter)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40568731) · [2](https://github.com/Doubiiu/ToonCrafter/issues/41) · [3](https://github.com/Doubiiu/ToonCrafter/issues/3)

### VFIMamba and EMA-VFI

**neural-model** · by Nanjing University MCG-NJU · small (tens of millions) params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2023-03 · stale

- **What it does:** Academic interpolation backbones: EMA-VFI (CVPR 2023, inter-frame attention) and VFIMamba (NeurIPS 2024, state space blocks), both with small and large checkpoints.
- **Good at:** Strong quality for their size and a good starting point for research or fine-tuning.
- **Weak at:** No ecosystem integration compared with RIFE; last updates in 2023/2024.
- **Research note (no link, unverified):** Used mainly for experiments rather than production.
- **Links:** [Hugging Face](https://huggingface.co/MCG-NJU/VFIMamba) · [Repo](https://github.com/MCG-NJU/VFIMamba)
- **Popularity:** 159 GitHub stars · 3 Hugging Face likes · 192 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “VFIMamba is the first approach to adapt the SSM model to the video frame interpolation task.” [source](https://huggingface.co/MCG-NJU/VFIMamba)

## Where to watch

- github.com/hzwer/Practical-RIFE
- github.com/Fannovel16/ComfyUI-Frame-Interpolation
- github.com/n00mkrad/flowframes
- r/StableDiffusion
- r/anime upscaling and interpolation threads
- SVP forum
