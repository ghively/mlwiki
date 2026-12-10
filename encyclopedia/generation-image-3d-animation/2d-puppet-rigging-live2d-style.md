# 2D puppet rigging (Live2D-style)

*Family: [Generation: image, 3D & animation](README.md) · 17 entries · maturity: moving-fast · researched 2026-12-02*

Turns flat 2D character art into a layered, mesh-deformable puppet that can blink, turn its head, lip-sync and be driven by a webcam or an animation.

**Uses:** VTubing avatars; 2.5D game characters; Desktop pets and chat companions; Animating illustrations without redrawing; Web and OBS overlays

## State of play

The classic bottleneck was layer separation and hand rigging in Live2D Cubism. In 2026 that chain became partly automatic: See-through (SIGGRAPH 2026, Apache-2.0 code) splits a single anime illustration into up to 23 inpainted layers with depth, and psd2live, Anime2.5DRig, Stretchy Studio and iki turn those layers into rigs with generated meshes, blink, gaze, lip-sync and hair physics. Several of these are mostly procedural, not neural, and run in a browser. On the neural side, Talking Head Anime (THA3/THA4) animates a single image with a learned model and powers EasyVtuber. Inochi2D and nijigenerate are the open-source answer to Live2D's proprietary runtime. Open problems: occluded art (a closed eye or an open mouth must be drawn or invented), non-anime styles, the Live2D licence for exported moc3 files, and the 8-24 GB VRAM needed for layer splitting, though NF4/GGUF builds bring it to roughly 6-8 GB.

## What's still missing

No open model that invents the missing art (closed eyes, open mouth, teeth, back hair) with consistent style, so every auto-rig inherits the one drawn expression. No open decomposition model for non-anime art, and no fully open path to .moc3 without trusting Live2D's proprietary runtime for validation.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Anime2.5DRig](#anime25drig) | tool-app | 1 GB | ≤16 GB | browser, cpu | MIT (bundled ag-psd MIT, MediaPipe FaceMesh Apache-2.0) | active |
| [ComfyUI-See-through](#comfyui-see-through) | tool-app | 8 GB | ≤16 GB | nvidia | No licence shown on repo; upstream model terms apply | maintained |
| [EasyVtuber](#easyvtuber) | tool-app | ? | ? | nvidia | MIT | maintained |
| [iki](#iki) | tool-app | 1 GB | ≤16 GB | browser | MIT | active |
| [Inochi2D](#inochi2d) | library | 1 MB | ≤16 GB | cpu, browser | BSD-2-Clause | active |
| [jpg-to-live2d workflow (See-through + psd2live)](#jpg-to-live2d-workflow-see-through--psd2live) | tool-app | 8 GB | ≤16 GB | nvidia | MIT workflow code; models and psd2live keep their own terms | active |
| [Live2D Cubism Editor and SDK](#live2d-cubism-editor-and-sdk) | tool-app | ? | ? | cpu | Proprietary; editor has free and paid tiers and the Cubism runtime/SDK has its own licence (not read) | active |
| [nijigenerate / nijilive](#nijigenerate--nijilive) | tool-app | 0.5 GB | ≤16 GB | cpu | BSD-2-Clause | active |
| [OpenSeeFace](#openseeface) | library | 0.2 GB | ≤16 GB | cpu | BSD-2-Clause | maintained |
| [PSD2Live](#psd2live) | tool-app | 1 GB | ≤16 GB | cpu, apple, nvidia, amd | App and Cubism/PSD export targets GPL-3.0; IR format, evaluator and Rust runtime MIT. Does not include or distribute Live2D's proprietary Cubism SDK | active |
| [See-through](#see-through) | neural-model | 8 GB | ≤16 GB | nvidia | Code Apache-2.0; weights carry the licences of their bases (Animagine XL 4.0 / LayerDiffuse Open RAIL licences for LayerDiff 3D) after cards were updated | active |
| [SeeThrough-GGUF-Win](#seethrough-gguf-win) | tool-app | 6 GB | ≤16 GB | nvidia | Apache-2.0 code; model weights are not shipped and descend from CreativeML OpenRAIL++-M sources | active |
| [Stretchy Studio](#stretchy-studio) | tool-app | 2 GB | ≤16 GB | browser | MIT | active |
| [VTube Studio](#vtube-studio) | tool-app | ? | ? | cpu, nvidia, amd, apple, phone | Closed-source app; the linked repo is its MIT-licensed plugin API | active |
| [Animated Drawings](#animated-drawings) | neural-model | ? | ? | cpu, nvidia, apple | MIT for code, weights and the Amateur Drawings Dataset; ChildlikeSHAPES CC BY 4.0 | stale |
| [Talking Head Anime 3 (THA3)](#talking-head-anime-3-tha3) | neural-model | 4 GB | ≤16 GB | nvidia | Code MIT; model files CC BY 4.0 (credit the author if you redistribute them) | stale |
| [Talking Head Anime 4 (THA4)](#talking-head-anime-4-tha4) | neural-model | ? | ? | nvidia | Code MIT; THA4 models and sample images CC BY-NC 4.0 (non-commercial) | stale |

## Entries

### Anime2.5DRig

**tool-app** · by 852wa · n/a (procedural; MediaPipe FaceMesh for tracking) params · needs about 1 GB of memory (estimate) · runs on browser, cpu · licence: MIT (bundled ag-psd MIT, MediaPipe FaceMesh Apache-2.0) · released 2026 · active

- **What it does:** Browser tool that auto-rigs a parts-separated PSD into an animated 2.5D avatar with idle, blink, lip-sync, hair physics, webcam tracking and OBS browser-source output; everything runs client-side.
- **Good at:** No install; runs entirely in the browser; transparent WebM export and OBS output.
- **Weak at:** Needs parts-separated layers (recommends See-through for splitting); mouth just switches open/closed images; Safari cannot export transparent WebM.
- **Research note (no link, unverified):** Used downstream in several small community avatar and desktop-pet projects.
- **Links:** [Repo](https://github.com/852wa/Anime2.5DRig)
- **Popularity:** 429 GitHub stars · licence on record: MIT

### ComfyUI-See-through

**tool-app** · by community (jtydhr88) · needs about 8 GB of memory (estimate) · runs on nvidia · licence: No licence shown on repo; upstream model terms apply · released 2026-03 · maintained

- **What it does:** ComfyUI plugin wrapping See-through for single-image layer decomposition inside node graphs.
- **Good at:** Lets See-through run in a familiar workflow tool.
- **Weak at:** Inherits See-through's VRAM and style limits.
- **What people say:** Users report the See-through layer generation node running out of VRAM even at reduced resolution, and a macOS run aborting ComfyUI. Output PSD files have been reported as corrupted and unopenable in Photoshop, and fetches failing after several minutes. Requests include higher resolution, more model choices, and speed-up LoRA support because it is slow on mid and low-end GPUs.
- **Links:** [Repo](https://github.com/jtydhr88/ComfyUI-See-through)
- **Discussion:** [1](https://github.com/jtydhr88/ComfyUI-See-through/issues/32) · [2](https://github.com/jtydhr88/ComfyUI-See-through/issues/31) · [3](https://github.com/jtydhr88/ComfyUI-See-through/issues/29) · [4](https://github.com/jtydhr88/ComfyUI-See-through/issues/7) · [5](https://github.com/jtydhr88/ComfyUI-See-through/issues/14) · [6](https://github.com/jtydhr88/ComfyUI-See-through/issues/12)
- **Popularity:** 969 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “A ComfyUI plugin that wraps See-through — an AI system that decomposes a single anime illustration into manipulatable 2.5D layer-decomposed models with depth ordering, ready for Live2D workflows.” [source](https://github.com/jtydhr88/ComfyUI-See-through)

### EasyVtuber

**tool-app** · by yuyuyzl · uses THA3 params · memory need unknown · runs on nvidia · licence: MIT · released 2022-04 · maintained

- **What it does:** Windows VTuber app on Talking Head Anime 3 that works like VTube Studio, driven by iFacialMocap or a webcam.
- **Good at:** VTubing from a single static image.
- **Weak at:** Issues are disabled, so support is by README only; requires NVIDIA GPU and phone or webcam tracking.
- **Research note (no link, unverified):** Star count is high (over 3,000).
- **Links:** [Repo](https://github.com/yuyuyzl/EasyVtuber)
- **Popularity:** 3,076 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/yuyuyzl/EasyVtuber/pull/2)

### iki

**tool-app** · by zeikar · n/a (geometry measured from layer pixels, no model) params · needs about 1 GB of memory (estimate) · runs on browser · licence: MIT · released 2026 · active

- **What it does:** Open 2D puppet engine for the web ('Live2D alternative that rigs itself'); its .iki JSON format and WebGL2 runtime play characters with blink, gaze, lip-sync, nod and hair physics. Rigging is pixel geometry; AI only drives the workflow through Claude Code or Codex plugins.
- **Good at:** Free for commercial use; plays in a browser, Electron or OBS; clean typed format.
- **Weak at:** 0.x, format may change; no face tracking; cannot load .moc3; drawing parts through the Codex image tool is a paid cloud call; front-facing busts only.
- **Research note (no link, unverified):** A new project.
- **Links:** [Repo](https://github.com/zeikar/iki)
- **Popularity:** 62 GitHub stars · licence on record: MIT

### Inochi2D

**library** · by Inochi2D project · needs about 1 MB of memory (estimate) · runs on cpu, browser · licence: BSD-2-Clause · released 2020 · active

- **What it does:** Open reference implementation of a real-time 2D puppet standard, with Inochi Creator for riggers and Inochi Session for VTubers; bindings for Unity, Godot, C/C++/Rust and WebAssembly.
- **Good at:** A fully open Live2D-class runtime; needs only 1 GB RAM and SSE4/NEON CPUs.
- **Weak at:** Rigging is manual; Creator releases have had macOS and Krita-import bugs; 'still in development' per its README.
- **What people say:** Creator issues are mostly macOS startup crashes and Krita/PSD import quirks; the project is a staple of Linux VTubing lists.
- **Links:** [Repo](https://github.com/Inochi2D/inochi2d)
- **Discussion:** [1](https://github.com/Inochi2D/inochi-creator/issues/522)
- **Popularity:** 1,894 GitHub stars · licence on record: BSD-2-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “Inochi2D is a library for realtime 2D puppet animation and the reference implementation of the Inochi2D Puppet standard.” “Inochi2D works by deforming 2D meshes created from layered art at runtime based on parameters, this deformation tricks the viewer in to seeing 3D depth and movement in the 2D art.” [source](https://github.com/Inochi2D/inochi2d)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=35015594) · [2](https://news.ycombinator.com/item?id=35014537) · [3](https://news.ycombinator.com/item?id=35014579)

### jpg-to-live2d workflow (See-through + psd2live)

**tool-app** · by community (flowingduskpro) · See-through NF4 weights params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: MIT workflow code; models and psd2live keep their own terms · released 2026-09 · active

- **What it does:** Glue pipeline from one JPG through See-through NF4 layers, psd2live auto-rig to moc3 and VTube Studio, with measured results on an 8 GB RTX 4060 laptop.
- **Good at:** Concrete 8 GB numbers: about 6 minutes at 768 px with 5.4 GB peak; 1024 px runs at the edge of 8 GB.
- **Weak at:** At 768 px output the face layer is only about 100x127 px; upscaling with anime ESRGAN models invented detail; 512 px yields an empty head layer; no closed-eye or mouth-open art.
- **Research note (no link, unverified):** The author reports that desktop GPU load swings the same run from about 6 minutes to over an hour and that sharpness metrics mislead when upscalers add artificial detail.
- **Links:** [Repo](https://github.com/flowingduskpro/jpg-to-live2d-workflow)
- **Popularity:** 8 GitHub stars · licence on record: MIT

### Live2D Cubism Editor and SDK

**tool-app** · by Live2D Inc. · memory need unknown · runs on cpu · licence: Proprietary; editor has free and paid tiers and the Cubism runtime/SDK has its own licence (not read) · released 2014 · active

- **What it does:** The commercial reference for 2D puppet rigging whose .moc3/.cmo3 formats the open tools above try to target.
- **Good at:** Industry standard with a large model and tutorial ecosystem.
- **Weak at:** Proprietary format and SDK terms; PSD2Live's README stresses it is not affiliated and tells users to check Live2D terms before commercial release.
- **What people say:** Auto-rig projects explicitly route around the editor but still depend on it to validate output.
- **Links:** [Home](https://www.live2d.com/en/cubism/)
- **Discussion:** [1](https://github.com/tsunehimatoi/psd2live)

### nijigenerate / nijilive

**tool-app** · by nijigenerate community · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: BSD-2-Clause · released 2024 · active

- **What it does:** Open-source editor and runtime for the nijilive puppet format derived from Inochi2D v0.8.
- **Good at:** Actively developed fork-style continuation with an editor and runtime.
- **Weak at:** Smaller ecosystem than Inochi2D; the research did not verify format compatibility beyond the repo description.
- **What people say:** Recent pull requests add depth-map import and editing from PSD, PNG and DepthDraw sources, an anime AutoRig workflow for front-view standing artwork, and fixes for PSD clipping import and welding. Other changes cover folder-structure preservation on import and computer-use drag support for deformation tools.
- **Links:** [Repo](https://github.com/nijigenerate/nijigenerate)
- **Discussion:** [1](https://github.com/nijigenerate/nijigenerate/pull/194) · [2](https://github.com/nijigenerate/nijigenerate/pull/195) · [3](https://github.com/nijigenerate/nijigenerate/pull/196) · [4](https://github.com/nijigenerate/nijigenerate/pull/203) · [5](https://github.com/nijigenerate/nijigenerate/pull/19)
- **Popularity:** 345 GitHub stars · licence on record: BSD-2-Clause

### OpenSeeFace

**library** · by emilianavt · small ONNX landmark models params · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: BSD-2-Clause · released 2020-01 · maintained

- **What it does:** Robust real-time face and landmark tracking that runs on CPU with Unity integration; the usual free tracker feeding VTuber puppets.
- **Good at:** Runs without a GPU, so tracking and the puppet do not fight for VRAM.
- **Weak at:** Tracking only; no avatar included.
- **What people say:** Users find it hard to install, citing outdated dependencies and no clear guide for Arch Linux, and one reported trouble running it alongside VSeeFace on Bazzite. Others ask for training code, a rescaled network for small face crops, VMC protocol output, and support for OAK-D depth cameras.
- **Links:** [Repo](https://github.com/emilianavt/OpenSeeFace)
- **Discussion:** [1](https://github.com/emilianavt/OpenSeeFace/issues/39) · [2](https://github.com/emilianavt/OpenSeeFace/issues/99) · [3](https://github.com/emilianavt/OpenSeeFace/issues/1) · [4](https://github.com/emilianavt/OpenSeeFace/issues/9) · [5](https://github.com/emilianavt/OpenSeeFace/issues/38) · [6](https://github.com/emilianavt/OpenSeeFace/issues/32)
- **Popularity:** 2,118 GitHub stars · licence on record: BSD-2-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “This project implements a facial landmark detection model based on MobileNetV3.” [source](https://github.com/emilianavt/OpenSeeFace)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Note: This is a tracking library, not a stand-alone avatar puppeteering program.” [source](https://github.com/emilianavt/OpenSeeFace)

### PSD2Live

**tool-app** · by tsunehimatoi · n/a (largely algorithmic) params · needs about 1 GB of memory (estimate) · runs on cpu, apple, nvidia, amd · licence: App and Cubism/PSD export targets GPL-3.0; IR format, evaluator and Rust runtime MIT. Does not include or distribute Live2D's proprietary Cubism SDK · released 2026 · active

- **What it does:** Turns a layered PSD into an editable rigged model: adaptive meshes, deformer chains, face parameters, idle/blink/nod motion, hair and cloth physics, with real .moc3/.cmo3 export (Cubism 3.0-5.3) and exports for VTube Studio, a Rust runtime, web and video.
- **Good at:** One-click auto-rig that outputs real Cubism files; MCP interface for agents; runs on Windows, macOS and Linux with a bundled Java runtime.
- **Weak at:** Results depend on PSD layer quality (separate eyes, mouth, front/back hair); features Cubism lacks are baked or lost on export; check Live2D terms yourself before commercial release.
- **What people say:** The author says PSD2Live was originally based on See-through but declined to bundle it because of heavy environments and large weights. Issues are mostly PSD-import edge cases (ears split into several layers, missing iris layers).
- **Links:** [Repo](https://github.com/tsunehimatoi/psd2live)
- **Discussion:** [1](https://github.com/tsunehimatoi/psd2live/issues/99) · [2](https://github.com/tsunehimatoi/psd2live/issues/75)
- **Popularity:** 1,247 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/tsunehimatoi/psd2live/issues/14) · [2](https://github.com/tsunehimatoi/psd2live/issues/51) · [3](https://github.com/tsunehimatoi/psd2live/issues/32) · [4](https://github.com/tsunehimatoi/psd2live/issues/16) · [5](https://github.com/tsunehimatoi/psd2live/issues/13)

### See-through

**neural-model** · by Shitagaki Lab · SDXL-based LayerDiff 3D plus Marigold depth and SAM body parsing params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Code Apache-2.0; weights carry the licences of their bases (Animagine XL 4.0 / LayerDiffuse Open RAIL licences for LayerDiff 3D) after cards were updated · released 2026-02 · active

- **What it does:** Splits one anime character illustration into up to 23 fully inpainted semantic layers (hair, face, eyes, clothing) with drawing order and depth, exported as a layered PSD. SIGGRAPH 2026 paper; V3 added 23-part body tagging in Apr 2026.
- **Good at:** Makes a rig-ready PSD from a flat image; NF4 and block-swap paths run about 8 GB at 1280 px; works with psd2live, Stretchy Studio and ComfyUI.
- **Weak at:** Anime and VTuber style only; no rigging or physics; does not draw closed eyes or teeth, so a mouth drawn closed cannot open; slow under heavy offload; 12 GB GPU on Windows spills into system RAM.
- **What people say:** A developer asked about commercial use and the authors updated all five Hugging Face cards to spell out inherited Open RAIL terms. A Windows 12 GB user (reported with Claude Code's help) found the README's group-offload setting spilled into system RAM and ran about 10x slower.
- **Links:** [Repo](https://github.com/shitagaki-lab/see-through) · [Paper](https://arxiv.org/abs/2602.03749)
- **Discussion:** [1](https://github.com/shitagaki-lab/see-through/issues/43) · [2](https://github.com/shitagaki-lab/see-through/issues/52)
- **Popularity:** 6,040 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/shitagaki-lab/see-through/issues/8) · [2](https://github.com/shitagaki-lab/see-through/pull/4) · [3](https://github.com/shitagaki-lab/see-through/issues/1) · [4](https://github.com/shitagaki-lab/see-through/pull/33) · [5](https://github.com/shitagaki-lab/see-through/issues/25)

### SeeThrough-GGUF-Win

**tool-app** · by community (Mingri196) · GGUF Q5_1 layer model plus Q8_0 depth model params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 code; model weights are not shipped and descend from CreativeML OpenRAIL++-M sources · released 2026-11 · active

- **What it does:** Windows web UI over a GGUF-quantized See-through runtime that outputs layered PSD, depth maps and RTMPose-guided bone parts.
- **Good at:** Reference card is a 6 GB GPU; quantized weights stay in VRAM; five memory profiles trade speed for memory.
- **Weak at:** Windows 10/11 and NVIDIA CUDA 12.8 only; about 26 GB disk; one job at a time; on a 6 GB card about 300 s per step at 1024 px versus about 37 s per step at 768 px.
- **Research note (no link, unverified):** Project notes it is slow without quantized loading and says to confirm licence permission with the model authors before redistributing weights.
- **Links:** [Repo](https://github.com/Mingri196/SeeThrough-GGUF-Win)
- **Popularity:** licence on record: Apache-2.0

### Stretchy Studio

**tool-app** · by community (MangoLion) · uses DWPose for pose detection params · needs about 2 GB of memory (estimate) · runs on browser · licence: MIT · released 2026 · active

- **What it does:** Free browser editor that turns layered illustrations (especially See-through PSDs) into mesh-deformable characters with timeline animation, auto skeleton from DWPose and vertex skinning, exporting Spine 4.0 JSON.
- **Good at:** Timeline-first workflow rather than bone rigging; Spine export feeds game engines.
- **Weak at:** Anime-trained decomposition only; occluded areas need manual joint and mesh work; page does not say whether AI features run locally.
- **What people say:** One user tested it for several hours and said they were very satisfied, calling it an incredible project. Requested improvements include quick navigation and Ctrl/Cmd+Z undo, which the user could not find.
- **Links:** [Repo](https://github.com/MangoLion/stretchystudio)
- **Discussion:** [1](https://github.com/MangoLion/stretchystudio/issues/2)
- **Popularity:** 542 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Stretchy Studio is a high-performance 2D animation tool designed to turn static layers into expressive, mesh-deformed animations.” “Unlike traditional bone-based systems, Stretchy Studio combines AI-powered auto-rigging with a timeline-first, direct-deformation workflow.” “Use AI-powered pose detection (DWPose) to automatically generate a skeleton for your character, or use our instant "heuristic" method to get moving in seconds.” [source](https://github.com/MangoLion/stretchystudio)

### VTube Studio

**tool-app** · by DenchiSoft · memory need unknown · runs on cpu, nvidia, amd, apple, phone · licence: Closed-source app; the linked repo is its MIT-licensed plugin API · released 2019 · active

- **What it does:** Widely used VTuber app that plays Live2D models with webcam or phone tracking and a plugin API; psd2live and others export to its format.
- **Good at:** Mature tracking and plugin ecosystem.
- **Weak at:** Proprietary; the research did not read its pricing or licence terms.
- **What people say:** Commenters describe VTube Studio as the standard for face-tracked 2D avatars, often paired with an iPhone for motion capture, though 2D avatars usually need commissioned art. One says it does not support 3D avatars, and another notes that its API asks the user to approve the first connection before commands run.
- **Links:** [Repo](https://github.com/DenchiSoft/VTubeStudio)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42415908) · [2](https://news.ycombinator.com/item?id=31989949)
- **Popularity:** 1,343 GitHub stars · licence on record: MIT

### Animated Drawings

**neural-model** · by Meta AI · detector and pose estimator via OpenMMLab params · memory need unknown · runs on cpu, nvidia, apple · licence: MIT for code, weights and the Amateur Drawings Dataset; ChildlikeSHAPES CC BY 4.0 · released 2022-11 · stale

- **What it does:** Detects and segments a child's drawing of a human figure, predicts joints, and animates it with BVH motion using as-rigid-as-possible deformation.
- **Good at:** Fun, forgiving and open; browser-based joint-fixing step; the only open end-to-end drawing-to-animation pipeline read here.
- **Weak at:** Humanoid with two arms and two legs only; archived read-only in Sep 2025; needs Docker/TorchServe for the automatic pipeline; masks and joints often need fixing.
- **Research note (no link, unverified):** The owner archived the repository and said they can no longer maintain it.
- **Links:** [Repo](https://github.com/facebookresearch/AnimatedDrawings)
- **Popularity:** 12,813 GitHub stars · licence on record: MIT

### Talking Head Anime 3 (THA3)

**neural-model** · by Pramook Khungurn · not stated params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: Code MIT; model files CC BY 4.0 (credit the author if you redistribute them) · released 2023-08 · stale

- **What it does:** Animates a single 512x512 upright anime character image (face and now body) from pose parameters, with webcam and iFacialMocap drivers. Basis of the EasyVtuber app.
- **Good at:** No rigging at all: supply one PNG and drive it live.
- **Weak at:** Needs a strong NVIDIA GPU; one upright forward-facing humanoid only; iFacialMocap needs an iPhone.
- **What people say:** A GitHub issue notes it works only conditionally on Python 3.10, and users ask how to fine-tune or improve the model. Still widely used because it needs no rig. The README says it needs a recent, powerful NVIDIA GPU (author ran it on a Titan RTX).
- **Links:** [Repo](https://github.com/pkhungurn/talking-head-anime-3-demo)
- **Discussion:** [1](https://github.com/pkhungurn/talking-head-anime-3-demo/issues/21)
- **Popularity:** 1,050 GitHub stars · licence on record: MIT

### Talking Head Anime 4 (THA4)

**neural-model** · by Pramook Khungurn · student models under 2 MB each params · memory need unknown · runs on nvidia · licence: Code MIT; THA4 models and sample images CC BY-NC 4.0 (non-commercial) · released 2024-03 · stale

- **What it does:** Improved full model plus a distillation pipeline that trains a tiny per-character 'student' model that animates in real time from a GUI, iFacialMocap or MediaPipe webcam.
- **Good at:** Small fast students; better image quality than THA3.
- **Weak at:** Each character needs about 30 hours of distillation on an RTX A6000; full model is not real-time; students are PyTorch only.
- **Research note (no link, unverified):** The author says it needs a recent powerful NVIDIA GPU (anything newer than an RTX 2080) and that THA3 is easier to use.
- **Links:** [Repo](https://github.com/pkhungurn/talking-head-anime-4-demo)
- **Popularity:** 361 GitHub stars · licence on record: MIT

## Where to watch

- github.com/shitagaki-lab (See-through)
- tsunehimatoi/psd2live and its examples repo
- github.com/Inochi2D and nijigenerate
- pkhungurn on GitHub (Talking Head Anime)
- VTubing-on-Linux awesome list
- SIGGRAPH 2026 layer-decomposition follow-ups
