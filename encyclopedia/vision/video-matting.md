# Video matting

*Family: [Vision](README.md) · 11 entries · maturity: moving-fast · researched 2026-12-02*

Removes or isolates the subject in video frame by frame with soft alpha and temporal stability.

**Uses:** Streaming and virtual backgrounds; VFX rotoscoping and green screen keying; Video editing cut-outs; VR passthrough compositing

## State of play

Video matting split into two styles. Trimap-free recurrent networks such as RobustVideoMatting (2021, GPL-3.0) need no mask and are still the real-time choice. Mask-guided memory models (MatAnyone, MatAnyone 2, VideoMaMa) take a first-frame mask, often from SAM 2, and propagate stable alpha; the MatAnyone family is small (about 35M weights) but non-commercial. VideoMaMa (CVPR 2026) borrows a video-diffusion prior; the original needed about 80 GB but the Sammie-Roto app runs it in 6-16 GB with lower resolution. The biggest community event was Corridor Digital's CorridorKey (March 2026, then 2.0 in autumn), a neural green-screen keyer that unmixes foreground colour and alpha, with fairly tight licence terms. Generative video matting (GVM) needs around 80 GB and is out of scope. Per-frame still-image models (BiRefNet, BEN3) flicker and are usually used only to generate hints.

## What's still missing

No small, permissively licensed, mask-free video matting model has appeared since RVM (GPL, 2021). Generative video matting (GVM) needs around 80 GB and is out of scope. Real-time VTuber/streaming matting beyond RVM and MODNet has little open competition.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ComfyUI-MatAnyone nodes](#comfyui-matanyone-nodes) | tool-app | 4 GB | ≤16 GB | nvidia | MIT (node code); model weights are non-commercial | maintained |
| [CorridorKey 2.0](#corridorkey-20) | neural-model | 4 GB | ≤16 GB | nvidia | Corridor Key Licence 2.0 (free for commercial or personal work except large organisations; an HN commenter cites a revenue limit of USD 20 million) | active |
| [MatAnyone](#matanyone) | neural-model | 3 GB | ≤16 GB | nvidia, apple | S-Lab License 1.0 (non-commercial) | maintained |
| [MatAnyone 2](#matanyone-2) | neural-model | 3 GB | ≤16 GB | nvidia, apple | S-Lab License 1.0 (non-commercial) | active |
| [Matting Anything 2 (MAM2)](#matting-anything-2-mam2) | neural-model | 6 GB | ≤16 GB | nvidia | not stated on the model card | active |
| [mu-Matting (alphaMatte4K)](#mu-matting-alphamatte4k) | neural-model | ? | ? | nvidia | not stated in repo metadata | active |
| [Sammie-Roto 2](#sammie-roto-2) | tool-app | 6 GB | ≤16 GB | nvidia, apple | GPL-3.0 (app); bundled models carry their own, often non-commercial, licences | active |
| [VideoMaMa](#videomama) | neural-model | 6 GB | ≤16 GB | nvidia | Stability AI Community Licence for the weights; code licence unstated | active |
| [Background Matting V2 (video use)](#background-matting-v2-video-use) | neural-model | 1 GB | ≤16 GB | nvidia | MIT | stale |
| [CorridorKey (v1)](#corridorkey-v1) | neural-model | 8 GB | ≤16 GB | nvidia, amd, apple | CC-BY-NC-SA 4.0 with additional terms (Corridor Key Licence 1.0) | superseded |
| [RobustVideoMatting (RVM)](#robustvideomatting-rvm) | neural-model | 0.5 GB | ≤16 GB | nvidia, cpu, apple, browser, phone | GPL-3.0 | stale |

## Entries

### ComfyUI-MatAnyone nodes

**tool-app** · by community (FuouM, KytraScript) · wraps MatAnyone / MatAnyone 2 params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: MIT (node code); model weights are non-commercial · released 2025-03 · maintained

- **What it does:** ComfyUI nodes that run MatAnyone and MatAnyone 2 on a clip given a first-frame mask.
- **Good at:** Fits into existing ComfyUI video workflows alongside SAM 2.
- **Weak at:** Clean seed mask is still on the user; two separate node packs.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/FuouM/ComfyUI-MatAnyone)
- **Popularity:** 108 GitHub stars · licence on record: MIT

### CorridorKey 2.0

**neural-model** · by Corridor Digital (Zachary Harris, Niko Pueringer) · unknown; weights 2.66 GB plus three frozen foundation models (about 5 GB download) params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: Corridor Key Licence 2.0 (free for commercial or personal work except large organisations; an HN commenter cites a revenue limit of USD 20 million) · released 2026-10 · active

- **What it does:** Second-generation green and blue screen keyer; given a clip it predicts a matte and clean foreground for every frame at native resolution, HDR and EXR capable.
- **Good at:** Needs only 4 GB VRAM for up to 1440p and 6 GB for 4K; paid plugin and standalone app exist for editors.
- **Weak at:** RTX 30-series or newer NVIDIA only; large-company licence limits; plugin is a paid one-time purchase.
- **What people say:** On Hacker News people praised the free tier for small users and the one-time price of the plugin, while others wished it were fully open source or ran on weaker GPUs.
- **Links:** [Hugging Face](https://huggingface.co/nikopueringer/CorridorKey2.0) · [Repo](https://github.com/nikopueringer/CorridorKey2.0) · [Home](https://corridorkey.com)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50251127)
- **Popularity:** 2,327 GitHub stars · 49 Hugging Face likes · licence on record: other

### MatAnyone

**neural-model** · by NTU S-Lab / SenseTime (Yang et al.) · about 35M params · needs about 3 GB of memory (estimate) · runs on nvidia, apple · licence: S-Lab License 1.0 (non-commercial) · released 2025-01 · maintained

- **What it does:** Memory-propagation video matting guided by a first-frame mask; gives temporally consistent alpha including fine detail.
- **Good at:** Stable alpha across long clips, handles harmonised or multi-person scenes better than RVM according to its authors, available as ComfyUI nodes and ONNX/CoreML ports.
- **Weak at:** Needs a clean first-frame mask (quality depends on SAM or manual input); non-commercial licence.
- **What people say:** Users praise the matting quality as very impressive but report that it runs out of GPU and system memory on long 1080p videos, over about a minute on an RTX 3090, and ask for chunked processing. Hard-coded .cuda() calls block use on Mac and AMD, and users ask when the training code will be released.
- **Links:** [Hugging Face](https://huggingface.co/PeiqingYang/MatAnyone) · [Repo](https://github.com/pq-yang/MatAnyone) · [Paper](https://arxiv.org/abs/2501.14677)
- **Discussion:** [1](https://github.com/pq-yang/MatAnyone/issues/11) · [2](https://github.com/pq-yang/MatAnyone/issues/20) · [3](https://github.com/pq-yang/MatAnyone/issues/10)
- **Popularity:** 1,652 GitHub stars · 24 Hugging Face likes · 9,475 recent downloads

### MatAnyone 2

**neural-model** · by NTU S-Lab / SenseTime (Yang et al.) · about 35M params · needs about 3 GB of memory (estimate) · runs on nvidia, apple · licence: S-Lab License 1.0 (non-commercial) · released 2026-03 · active

- **What it does:** Successor trained with a learned matte-quality evaluator; keeps the mask-guided memory design of MatAnyone with better detail.
- **Good at:** Best open mask-guided video matting that fits easily in consumer VRAM; integrated in Sammie-Roto, ComfyUI nodes and VR tools.
- **Weak at:** Non-commercial; still needs an initial mask; early issue threads asked for GPU use in the interactive demo.
- **What people say:** Issue tracker threads ask when the code and model release would complete and how to run the interactive demo on GPU; adopters are mostly Sammie-Roto and VR-video users.
- **Links:** [Hugging Face](https://huggingface.co/PeiqingYang/MatAnyone2) · [Repo](https://github.com/pq-yang/MatAnyone2)
- **Discussion:** [1](https://github.com/pq-yang/MatAnyone2/issues/5)
- **Popularity:** 963 GitHub stars · 35 Hugging Face likes · 31,870 recent downloads
- **How it works, from the project's page** (picked by a model, not rewritten): “MatAnyone 2 is a practical human video matting framework that preserves fine details by avoiding segmentation-like boundaries, while also shows enhanced robustness under challenging real-world conditions.” [source](https://huggingface.co/PeiqingYang/MatAnyone2)

### Matting Anything 2 (MAM2)

**neural-model** · by academic (ICLR 2026) · SAM2 Hiera-L plus MEMatte refiner; checkpoint about 1.0 GB plus 117 MB params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: not stated on the model card · released 2026 · active

- **What it does:** Promptable video matting from points, boxes or masks using SAM 2 components and a trimap-to-alpha refiner.
- **Good at:** Click-to-matte without a separate segmentation step; web demo included.
- **Weak at:** Weights labelled experimental; licence and memory not documented.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/Chenyi007/Matting-Anything-2)

### mu-Matting (alphaMatte4K)

**neural-model** · by academic (CVPR 2026) · unknown (Sapiens-style backbone plus sparse refiner) params · memory need unknown · runs on nvidia · licence: not stated in repo metadata · released 2026-08 · active

- **What it does:** Resolution-agnostic two-stage human video matting with a coarse alpha predictor and a sparse-3D-convolution refiner trained on a new 4K dataset.
- **Good at:** Aims at hair and translucent-edge precision in 4K video.
- **Weak at:** Old CUDA 11.8 and spconv 1.2 stack; barely any community.
- **Research note (no link, unverified):** The repo is small (single-digit stars).
- **Links:** [Repo](https://github.com/kadatec/mu-Matting) · [Paper](https://openaccess.thecvf.com/content/CVPR2026/html/Chen_alphaMatte4K__muMatting_Dataset_and_Model_for_Ultra-Micro_Precision_Alpha_CVPR_2026_paper.html)
- **Popularity:** 7 GitHub stars

### Sammie-Roto 2

**tool-app** · by community (Zarxrax) · bundles SAM 2, MatAnyone, MatAnyone 2, VideoMaMa, MiniMax-Remover params · needs about 6 GB of memory (estimate) · runs on nvidia, apple · licence: GPL-3.0 (app); bundled models carry their own, often non-commercial, licences · released 2025 · active

- **What it does:** Cross-platform desktop GUI for AI rotoscoping: click-segment with SAM 2, propagate alpha with MatAnyone or VideoMaMa, optionally remove objects.
- **Good at:** Makes the research models usable by non-programmers and tuned to low VRAM.
- **Weak at:** Model licences must be checked per use; mostly one maintainer.
- **What people say:** The author says it processes 1080p video in 16 GB VRAM and as little as 6 GB at lower resolution, any clip length.
- **Links:** [Repo](https://github.com/Zarxrax/Sammie-Roto-2)
- **Discussion:** [1](https://github.com/cvlab-kaist/VideoMaMa/issues/19)
- **Popularity:** 533 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Sammie-Roto 2 is an easy-to-use, cross-platform desktop application for AI assisted masking of video clips.” [source](https://github.com/Zarxrax/Sammie-Roto-2)

### VideoMaMa

**neural-model** · by KAIST / Adobe Research · 1.5B (Stable Video Diffusion based) params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: Stability AI Community Licence for the weights; code licence unstated · released 2026-01 · active

- **What it does:** Mask-guided video matting that uses a video-diffusion prior to convert rough masks into fine alpha.
- **Good at:** Fine matting quality for hair and motion blur from coarse masks.
- **Weak at:** Originally needed about 80 GB; fits 6-16 GB only through third-party memory tricks and lower resolution; Stability community licence has revenue limits.
- **What people say:** The Sammie-Roto author reports processing full-HD video in 16 GB VRAM and as little as 6 GB at lower resolution; another user asks for a resolution-versus-VRAM table because 4K mattes were not being exported.
- **Links:** [Hugging Face](https://huggingface.co/SammyLim/VideoMaMa) · [Repo](https://github.com/cvlab-kaist/VideoMaMa)
- **Discussion:** [1](https://github.com/cvlab-kaist/VideoMaMa/issues/19) · [2](https://github.com/cvlab-kaist/VideoMaMa/issues/14)
- **Popularity:** 558 GitHub stars · 16 Hugging Face likes · licence on record: other

### Background Matting V2 (video use)

**neural-model** · by University of Washington (Lin et al.) · about 9M-20M params · needs about 1 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2020-12 · stale

- **What it does:** Real-time 4K matting that uses a photo of the empty background as a hint, popular for fixed-camera streams.
- **Good at:** Clean edges for locked-off cameras.
- **Weak at:** Needs a clean plate and a static camera.
- **What people say:** One commenter notes that a fixed background is an easier problem and points to this 2020 project as capable of high-resolution real-time matting.
- **Links:** [Repo](https://github.com/PeterL1n/BackgroundMattingV2)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50256768)
- **Popularity:** 7,219 GitHub stars · licence on record: MIT

### CorridorKey (v1)

**neural-model** · by Corridor Digital (Niko Pueringer) · unknown (native 2048x2048 backbone) params · needs about 8 GB of memory (estimate) · runs on nvidia, amd, apple · licence: CC-BY-NC-SA 4.0 with additional terms (Corridor Key Licence 1.0) · released 2026-03 · superseded

- **What it does:** Neural green and blue screen keyer that unmixes edge pixels into true foreground colour and linear alpha, with EXR output for VFX pipelines.
- **Good at:** Handles motion blur, hair and transparent edges that classic keyers need hours to fix; 16 and 32-bit EXR in and out.
- **Weak at:** Runs best with an alpha hint; optional GVM and VideoMaMa hint generators need huge VRAM; early release had rough installs and quality inconsistencies on Mac.
- **What people say:** On GitHub a Mac user ran it on a 36 GB MacBook at about seven seconds a frame using the MPS device; another reports inconsistent quality on an M5 Pro with 24 GB.
- **Links:** [Repo](https://github.com/nikopueringer/CorridorKey)
- **Discussion:** [1](https://github.com/nikopueringer/CorridorKey/issues/41) · [2](https://github.com/nikopueringer/CorridorKey/issues/184)
- **Popularity:** 15,054 GitHub stars

### RobustVideoMatting (RVM)

**neural-model** · by ByteDance / academic (Lin et al.) · about 4M (MobileNetV3) / 14M (ResNet50) params · needs about 0.5 GB of memory (estimate) · runs on nvidia, cpu, apple, browser, phone · licence: GPL-3.0 · released 2021-08 · stale

- **What it does:** Recurrent real-time human matting with no trimap and no first-frame mask; exports exist for ONNX, CoreML, TensorFlow.js and TensorFlow.
- **Good at:** Real-time on modest GPUs and in the browser; no prompts needed; the standard webcam background tool.
- **Weak at:** Humans only; edges softer than newer models; confused by complex or harmonised frames; repo inactive since April 2024; GPL.
- **Research note (no link, unverified):** ComfyUI and VR-matting projects still ship it as the fast option next to MatAnyone 2, which suggests it remains the default when you need no mask.
- **Links:** [Repo](https://github.com/PeterL1n/RobustVideoMatting)
- **Popularity:** 9,668 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “RVM is specifically designed for robust human video matting.” “Unlike existing neural models that process frames as independent images, RVM uses a recurrent neural network to process videos with temporal memory.” [source](https://github.com/PeterL1n/RobustVideoMatting)

## Where to watch

- pq-yang/MatAnyone2
- cvlab-kaist/VideoMaMa
- nikopueringer/CorridorKey2.0
- Zarxrax/Sammie-Roto-2
- CVPR and NeurIPS video matting papers
- r/comfyui and r/VFX
