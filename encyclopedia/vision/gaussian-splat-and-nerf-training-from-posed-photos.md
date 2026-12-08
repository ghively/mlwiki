# Gaussian-splat and NeRF training from posed photos

*Family: [Vision](README.md) · 10 entries · maturity: moving-fast · researched 2026-12-02*

Trains a 3D scene representation (3D Gaussian splats or a NeRF) from photos or video with known camera poses, then renders or exports it for novel views.

**Uses:** Photoreal 3D capture of objects, rooms and landscapes; Real estate, heritage and product visualisation; Robot and driving simulation scenes; Game and VFX asset capture

## State of play

Gaussian splatting displaced NeRFs for practical capture. The original 3DGS code is non-commercial and wants about 24 GB for paper quality; open alternatives lowered the bar: gsplat (CUDA library, claims up to 4x less memory), nerfstudio (framework with Splatfacto), Brush (Rust/WebGPU, runs on AMD, NVIDIA, Intel, Mac, Android, browser), OpenSplat (CPU/CUDA/ROCm/Metal) and LichtFeld Studio (NVIDIA-only GPL desktop app). SuperSplat is the free browser editor used after training. Posed input still means running COLMAP/GLOMAP or similar first; pose-free feed-forward methods are emerging. Common pain points are install and CUDA build problems, crashes on COLMAP import and memory limits near 10M splats.

## What's still missing

Pose-free capture (no COLMAP) is mostly research code; no standard, permissively licensed phone-side trainer; Postshot and similar paid apps are widely used but were not reviewed in this pass.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [3D Gaussian Splatting (original reference code)](#3d-gaussian-splatting-original-reference-code) | library | 8 GB | ≤16 GB | nvidia | non-commercial research licence (LICENSE.md in repo) | maintained |
| [Brush](#brush) | tool-app | 8 GB | ≤16 GB | nvidia, amd, apple, phone, browser | Apache-2.0 | active |
| [COLMAP and GLOMAP (pose front-ends)](#colmap-and-glomap-pose-front-ends) | classical-method | 4 GB | ≤16 GB | cpu, nvidia | COLMAP: BSD-style (GitHub shows NOASSERTION; read LICENSE); GLOMAP: BSD-3-Clause, now archived and deprecated (merged into COLMAP) | active |
| [gsplat](#gsplat) | library | 8 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [LichtFeld Studio](#lichtfeld-studio) | tool-app | 8 GB | ≤16 GB | nvidia | GPL-3.0-or-later with an NVIDIA GPU-library exception; prebuilt Windows binaries are sold through the LichtFeld Portal as a pay-what-you-want donation, building from source is free | active |
| [nerfstudio (nerfacto and Splatfacto)](#nerfstudio-nerfacto-and-splatfacto) | library | 8 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [OpenSplat](#opensplat) | tool-app | 4 GB | ≤16 GB | nvidia, amd, apple, cpu | AGPL-3.0 (parts derived from splatfacto are Apache-2.0); pre-built Windows build sold to support the project | active |
| [Spirula Studio](#spirula-studio) | tool-app | ? | ? | nvidia, amd, apple, cpu | GPL-3.0 | active |
| [SuperSplat](#supersplat) | tool-app | 1 GB | ≤16 GB | browser, nvidia, amd, apple | MIT | active |
| [Instant-NGP](#instant-ngp) | tool-app | 6 GB | ≤16 GB | nvidia | NVIDIA source-code licence, non-commercial (GitHub shows NOASSERTION; read LICENSE) | stale |

## Entries

### 3D Gaussian Splatting (original reference code)

**library** · by Inria GraphDeco / MPII · needs about 8 GB of memory (estimate) · runs on nvidia · licence: non-commercial research licence (LICENSE.md in repo) · released 2023 · maintained

- **What it does:** The paper's reference trainer and SIBR viewers; takes COLMAP input and trains a splat scene.
- **Good at:** The yardstick for quality comparisons; SIBR real-time viewers.
- **Weak at:** README asks for 24 GB VRAM for paper quality (authors think about 8 GB is possible but not yet achieved); non-commercial; fragile Windows/CUDA build; authors say maintenance resources are limited.
- **Research note (no link, unverified):** Most open trainers (gsplat, Brush, LichtFeld) exist because people wanted a commercially usable, lower-memory alternative.
- **Links:** [Repo](https://github.com/graphdeco-inria/gaussian-splatting)
- **Popularity:** 24,614 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49710424) · [2](https://news.ycombinator.com/item?id=49707154)

### Brush

**tool-app** · by Arthur Brussee and contributors · needs about 8 GB of memory (estimate) · runs on nvidia, amd, apple, phone, browser · licence: Apache-2.0 · released 2024-02 · active

- **What it does:** Cross-platform Gaussian splat trainer and viewer written in Rust with the Burn framework and WebGPU; reads COLMAP and Nerfstudio data, supports masks, streams PLY and compressed PLY, and runs on Windows, macOS, Linux, Android and Chrome.
- **Good at:** Works on AMD, Intel and Apple GPUs as well as NVIDIA; no CUDA install; README says it is generally faster than gsplat.
- **Weak at:** Crashes reported around 11M splats on Windows (BufferTooBig), COLMAP directory parse errors, iOS not yet supported; browser needs Chrome/Edge 134+; VRAM needs not documented.
- **What people say:** Issue titles: divide-by-zero panics on Windows, 'training doesn't start', Record3D import requests, 360-image pose questions, and a Windows crash at about 11M splats.
- **Links:** [Repo](https://github.com/ArthurBrussee/brush)
- **Discussion:** [1](https://github.com/ArthurBrussee/brush/issues/60) · [2](https://github.com/ArthurBrussee/brush/issues/270) · [3](https://github.com/ArthurBrussee/brush/issues/500) · [4](https://github.com/ArthurBrussee/brush/issues/185)
- **Popularity:** 5,439 GitHub stars · licence on record: Apache-2.0

### COLMAP and GLOMAP (pose front-ends)

**classical-method** · by COLMAP developers (Schoenberger et al.) · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: COLMAP: BSD-style (GitHub shows NOASSERTION; read LICENSE); GLOMAP: BSD-3-Clause, now archived and deprecated (merged into COLMAP) · released 2014 · active

- **What it does:** Structure-from-Motion and multi-view stereo that produces the camera poses and sparse points every splat and NeRF trainer expects.
- **Good at:** The reference SfM pipeline, runs on CPU, GPU speeds up features and matching.
- **Weak at:** Can be slow on large sets and fails on low-texture captures; pose accuracy decides splat quality.
- **Research note (no link, unverified):** Almost every trainer issue tracker has COLMAP-import threads, so pose preparation is the common point of failure.
- **Links:** [Repo](https://github.com/colmap/colmap)
- **Popularity:** 13,354 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41944074)

### gsplat

**library** · by nerfstudio-project · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2023-08 · active

- **What it does:** CUDA rasterisation library with Python bindings and training strategies (default, MCMC, post-processing); project claims up to 4x less GPU memory and about 15% less time than the official 3DGS implementation.
- **Good at:** The common engine other trainers build on; memory-efficient; fully open.
- **Weak at:** Install and CUDA compile errors are the top recurring complaint; PyTorch 2.7+ now required; some inference paths experimental.
- **What people say:** Issue titles: pip install failures, 'Failed building wheel', export-to-PLY questions, MCMC haze on a test scene, scene-scale confusion.
- **Links:** [Repo](https://github.com/nerfstudio-project/gsplat)
- **Discussion:** [1](https://github.com/nerfstudio-project/gsplat/issues/812) · [2](https://github.com/nerfstudio-project/gsplat/issues/225) · [3](https://github.com/nerfstudio-project/gsplat/issues/234) · [4](https://github.com/nerfstudio-project/gsplat/issues/252)
- **Popularity:** 5,994 GitHub stars · licence on record: Apache-2.0

### LichtFeld Studio

**tool-app** · by MrNeRF and contributors · needs about 8 GB of memory (estimate) · runs on nvidia · licence: GPL-3.0-or-later with an NVIDIA GPU-library exception; prebuilt Windows binaries are sold through the LichtFeld Portal as a pay-what-you-want donation, building from source is free · released 2025 · active

- **What it does:** Native desktop app for training, inspecting and editing Gaussian splats: COLMAP input, MCMC optimisation, bilateral-grid appearance, 3DGUT for distorted cameras, sparsification, Python plugins and MCP automation, and exports to PLY, SOG, SPZ, GLB, USD and a standalone HTML viewer.
- **Good at:** Fast NVIDIA-native training with an integrated editor and rich export formats; scriptable.
- **Weak at:** NVIDIA only (GTX 16/RTX 20 or newer, driver 570+), no AMD, Intel or Mac; crashes on COLMAP import and startup in some releases; VRAM needs undocumented.
- **What people say:** Issue titles: app fails to start on 0.5.0, crash importing COLMAP data (works on 0.4.2), GUI choppy during training, CUDA-GL interop failures on Windows, build errors on Ubuntu 24.04.
- **Links:** [Repo](https://github.com/MrNeRF/LichtFeld-Studio)
- **Discussion:** [1](https://github.com/MrNeRF/LichtFeld-Studio/issues/1063) · [2](https://github.com/MrNeRF/LichtFeld-Studio/issues/1072) · [3](https://github.com/MrNeRF/LichtFeld-Studio/issues/293) · [4](https://github.com/MrNeRF/LichtFeld-Studio/issues/275)
- **Popularity:** 4,070 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49063061) · [2](https://news.ycombinator.com/item?id=48192665)

### nerfstudio (nerfacto and Splatfacto)

**library** · by nerfstudio-project (Berkeley and community) · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2022-05 · maintained

- **What it does:** Modular framework for NeRFs and splats with ns-process-data (COLMAP, Polycam, Record3D, KIRI input), a web viewer and exports; nerfacto is the recommended NeRF, Splatfacto the splat method.
- **Good at:** End-to-end pipeline from phone capture to rendering and export; huge ecosystem of methods.
- **Weak at:** NVIDIA/CUDA only; installs are fragile; last code push mid-2025 with 800+ open issues; viewer limited to fast methods.
- **What people say:** Issue titles: 'ns command not working', blank viewer, scene not rendering, Mac install requests, equirectangular and Metashape input questions.
- **Links:** [Repo](https://github.com/nerfstudio-project/nerfstudio)
- **Discussion:** [1](https://github.com/nerfstudio-project/nerfstudio/issues/765) · [2](https://github.com/nerfstudio-project/nerfstudio/issues/837) · [3](https://github.com/nerfstudio-project/nerfstudio/issues/2438) · [4](https://github.com/nerfstudio-project/nerfstudio/issues/1634)
- **Popularity:** 12,296 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49285485) · [2](https://news.ycombinator.com/item?id=46487710)

### OpenSplat

**tool-app** · by WebODM / Piero Toffanin · needs about 4 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: AGPL-3.0 (parts derived from splatfacto are Apache-2.0); pre-built Windows build sold to support the project · released 2024-01 · active

- **What it does:** C++ Gaussian splat trainer for COLMAP, OpenSfM, OpenMVG, ODX and nerfstudio projects with CPU (about 100x slower), CUDA, ROCm and Metal backends; about 2 GB GPU memory per million Gaussians.
- **Good at:** Runs without NVIDIA; fits the WebODM/ODX drone-mapping workflow.
- **Weak at:** Needs sparse points (no random init); AMD support flagged as needing more testing; AGPL licence.
- **Research note (no link, unverified):** The usual answer to 'can I train splats on a Mac or AMD GPU?'.
- **Links:** [Repo](https://github.com/WebODM/OpenSplat)
- **Popularity:** 2,284 GitHub stars · licence on record: AGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “A free and open source implementation of 3D gaussian splatting written in C++, focused on being portable, lean and fast.” “OpenSplat takes camera poses + sparse points in ODX, OpenSfM, COLMAP, OpenMVG or nerfstudio project format and computes a scene file (.ply, .splat, .spz, or .rad) that can be later imported for viewing, editing and rendering in other software.” [source](https://github.com/WebODM/OpenSplat)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48256292) · [2](https://news.ycombinator.com/item?id=46672400) · [3](https://news.ycombinator.com/item?id=43076906)

### Spirula Studio

**tool-app** · by community (harry7557558) · memory need unknown · runs on nvidia, amd, apple, cpu · licence: GPL-3.0 · released 2026 · active

- **What it does:** Cross-vendor 3D Gaussian Splatting trainer aiming at video to splat to mesh in one tool.
- **Good at:** Vendor-neutral GPU training with video input.
- **Weak at:** New; only the repo description was reviewed.
- **Research note (no link, unverified):** Gained thousands of GitHub stars quickly (about 2.7k), signalling demand for non-CUDA trainers.
- **Links:** [Repo](https://github.com/harry7557558/spirula-studio)
- **Popularity:** 2,710 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50443766)

### SuperSplat

**tool-app** · by PlayCanvas · needs about 1 GB of memory (estimate) · runs on browser, nvidia, amd, apple · licence: MIT · released 2023-10 · active

- **What it does:** Free open-source browser editor for inspecting, cleaning, optimising and publishing Gaussian splats (it does not train them).
- **Good at:** Zero-install editing and sharing of splats; widely used after training in other tools.
- **Weak at:** Not a trainer; rendering differs from some other viewers; compression can shift splat positions.
- **What people say:** Issue titles: rendering of Postshot PLY looks different, compression changes splat positions, slow saving of PLY over 2 GB, requests for measurement tools.
- **Links:** [Repo](https://github.com/playcanvas/supersplat) · [Home](https://superspl.at/editor)
- **Discussion:** [1](https://github.com/playcanvas/supersplat/issues/356) · [2](https://github.com/playcanvas/supersplat/issues/396) · [3](https://github.com/playcanvas/supersplat/issues/214)
- **Popularity:** 10,764 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “The SuperSplat Editor is a free and open source tool for inspecting, editing, optimizing and publishing 3D Gaussian Splats.” [source](https://github.com/playcanvas/supersplat)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48192177) · [2](https://news.ycombinator.com/item?id=48194246) · [3](https://news.ycombinator.com/item?id=48195111) · [4](https://news.ycombinator.com/item?id=48197575) · [5](https://news.ycombinator.com/item?id=47481503)

### Instant-NGP

**tool-app** · by NVIDIA (NVlabs) · needs about 6 GB of memory (estimate) · runs on nvidia · licence: NVIDIA source-code licence, non-commercial (GitHub shows NOASSERTION; read LICENSE) · released 2022 · stale

- **What it does:** Hash-grid NeRF trainer that learns a scene in seconds to minutes, with an interactive GUI.
- **Good at:** Fast NeRFs and SDFs; a classic that started the fast-training wave.
- **Weak at:** Largely replaced by splatting for novel-view quality and real-time rendering; non-commercial.
- **Research note (no link, unverified):** Still used for quick NeRF previews; most new capture work has moved to splats.
- **Links:** [Repo](https://github.com/NVlabs/instant-ngp)
- **Popularity:** 17,612 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46560362) · [2](https://news.ycombinator.com/item?id=42792786)

## Where to watch

- MrNeRF (LichtFeld, awesome-3DGS lists)
- ArthurBrussee/brush
- nerfstudio-project
- playcanvas blog
- r/GaussianSplatting
- r/photogrammetry
