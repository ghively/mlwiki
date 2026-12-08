# Panoramic (360) depth and geometry

*Family: [Vision](README.md) · 5 entries · maturity: moving-fast · researched 2026-12-02*

Estimates depth, normals and sometimes 3D layout from a single equirectangular 360 image, dealing with the distortion and wrap-around seams of that projection.

**Uses:** Indoor 360 capture to 3D rooms and tours; Robot or drone omnidirectional perception; VR scene reconstruction from one panorama; Real estate floor-plan and layout estimation

## State of play

Models either adapt a perspective foundation model to panoramas (DA360 on Depth Anything V2, PaGeR on a Depth Anything 3-derived ViT-Giant, Depth Any Panoramas) or use a universal-camera model that treats the pano as a spherical camera (UniK3D). Older dedicated methods such as HoHoNet (2021) are small and fast but indoor only. Many new models appeared in 2025-2026 and licences vary from MIT to non-commercial. Seams at the panorama edge and distortion near the poles are the known weak spots.

## What's still missing

Few open models for panoramic video depth (PVDepth code announced, not released); permissively licensed metric panoramic models are rare; ONNX and mobile builds are absent.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [DA360 (Depth Anything in 360)](#da360-depth-anything-in-360) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | MIT | active |
| [Depth Any Panoramas (DAP)](#depth-any-panoramas-dap) | neural-model | ? | ? | nvidia | see repo LICENSE (type not confirmed) | active |
| [PaGeR](#pager) | neural-model | 12 GB | ≤16 GB | nvidia | Code Apache-2.0; weights CC BY-NC 4.0 (non-commercial) | active |
| [UniK3D](#unik3d) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | CC BY-NC 4.0 (non-commercial) | maintained |
| [HoHoNet](#hohonet) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | MIT | stale |

## Entries

### DA360 (Depth Anything in 360)

**neural-model** · by Insta360 Research Team · small, base, large checkpoints (Depth Anything V2 sized: roughly 25M / 97M / 335M) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2025-12 · active

- **What it does:** Adapts Depth Anything V2 to panoramas: predicts a shift that makes disparity scale-invariant for direct 3D reconstruction, and uses circular padding in the decoder to avoid seams.
- **Good at:** Permissive MIT licence, three sizes, seam-free output, Gradio demo and EXR/point-cloud export.
- **Weak at:** Expects 2:1 equirectangular input; VRAM numbers not published; full training-data prep is heavy.
- **What people say:** A GitHub question asks whether the depth output is in meters or millimeters, since indoor panoramas produced values above 100 and the unit was unclear.
- **Links:** [Hugging Face](https://huggingface.co/hljiang/DA360) · [Repo](https://github.com/Insta360-Research-Team/DA360)
- **Discussion:** [1](https://github.com/antigravity-tech/DA360/issues/7)
- **Popularity:** 127 GitHub stars · licence on record: apache-2.0

### Depth Any Panoramas (DAP)

**neural-model** · by Insta360 Research Team · not stated params · memory need unknown · runs on nvidia · licence: see repo LICENSE (type not confirmed) · released 2025-12 · active

- **What it does:** Foundation model for panoramic depth (CVPR 2026) with inference scripts plus helpers for depth-to-normal, depth-to-point-cloud and ERP-to-cubemap.
- **Good at:** Presented as a general panoramic depth model with weights, demo and partially released training data.
- **Weak at:** Architecture and size not documented on the README; training dataset only partly uploaded.
- **Research note (no link, unverified):** No independent discussion found yet.
- **Links:** [Hugging Face](https://huggingface.co/Insta360-Research/DAP-weights) · [Repo](https://github.com/Insta360-Research-Team/DAP)
- **Popularity:** 380 GitHub stars · 18 Hugging Face likes

### PaGeR

**neural-model** · by ETH Zurich PRS (prs-eth) · ViT-Giant class (derived from Depth Anything 3) params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: Code Apache-2.0; weights CC BY-NC 4.0 (non-commercial) · released 2026 · active

- **What it does:** From one equirectangular panorama returns scale-invariant depth, metric depth (indoor/outdoor scale heads chosen by a CLIP router), world-frame surface normals and a sky mask. Input is projected to a fixed 6x504x504 cubemap so cost does not grow with panorama size.
- **Good at:** One model gives depth, metric scale, normals and sky; fixed memory regardless of input size.
- **Weak at:** About 11.5 GiB at fp16 (9.8 GiB for single-task checkpoints), so needs a 12 GB-class GPU; weights non-commercial.
- **Research note (no link, unverified):** Too new for much forum discussion; ships a Hugging Face demo Space and three checkpoints.
- **Links:** [Hugging Face](https://huggingface.co/prs-eth/PaGeR) · [Repo](https://github.com/prs-eth/PaGeR) · [Home](https://pager360.github.io/)
- **Popularity:** 163 GitHub stars · 7 Hugging Face likes · 534 recent downloads · licence on record: cc-by-nc-4.0

### UniK3D

**neural-model** · by ETH Zurich (Luigi Piccinelli et al.) · ViT-S, ViT-B, ViT-L (35M-359M per HF safetensors counts for S and L) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: CC BY-NC 4.0 (non-commercial) · released 2025-03 · maintained

- **What it does:** Predicts metric 3D point maps and camera rays from one image for any camera model including spherical/panoramic, fisheye and pinhole.
- **Good at:** Handles wide-FoV and panoramic inputs that perspective-only models cannot; three sizes; can take known intrinsics.
- **Weak at:** Non-commercial licence; users report distortion near the image centre and missing depth at panorama edges on equirectangular input; fisheye is not benchmarked; no ONNX yet.
- **What people say:** Issue titles show the most-discussed pain points: equirectangular distortion near the camera centre, missing depth at panorama edges, scale errors ('Scale went less than 1'), CPU inference, and requests for ONNX export.
- **Links:** [Hugging Face](https://huggingface.co/lpiccinelli/unik3d-vitl) · [Repo](https://github.com/lpiccinelli-eth/UniK3D)
- **Discussion:** [1](https://github.com/lpiccinelli-eth/UniK3D/issues/15) · [2](https://github.com/lpiccinelli-eth/UniK3D/issues/10) · [3](https://github.com/lpiccinelli-eth/UniK3D/issues/16) · [4](https://github.com/lpiccinelli-eth/UniK3D/issues/12)
- **Popularity:** 773 GitHub stars · 4 Hugging Face likes · 5,637 recent downloads
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44980927) · [2](https://news.ycombinator.com/item?id=43724659)

### HoHoNet

**neural-model** · by Cheng Sun et al. (NTHU) · small (HarDNet / ResNet34 backbones) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2021 · stale

- **What it does:** Compresses a 360 image into latent horizontal features to predict depth, room layout and semantics for indoor panoramas, with a fast HarDNet variant.
- **Good at:** Small, fast, MIT, and gives room layout as well as depth.
- **Weak at:** Indoor only; trained on Matterport3D and Stanford2D3D; repo last updated early 2023.
- **Research note (no link, unverified):** Still cited as the practical lightweight baseline for indoor 360 depth and layout.
- **Links:** [Repo](https://github.com/sunset1995/HoHoNet)
- **Popularity:** 130 GitHub stars · licence on record: MIT

## Where to watch

- Insta360-Research-Team and prs-eth GitHub orgs
- Hugging Face Papers search for panorama depth
- r/computervision and r/VR
- CVPR/ICCV 360 workshops
