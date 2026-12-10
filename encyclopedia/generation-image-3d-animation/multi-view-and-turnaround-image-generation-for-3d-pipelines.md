# Multi-view and turnaround image generation for 3D pipelines

*Family: [Generation: image, 3D & animation](README.md) · 11 entries · maturity: moving-fast · researched 2026-12-02*

Generates consistent views of one object or character from several angles (or a turnaround sheet) from a single image or prompt, as the input to 3D reconstruction or texturing.

**Uses:** Feeding multi-view reconstruction models (InstantMesh, CRM, Hunyuan3D multi-view); Texturing meshes from generated views; Character turnaround and model sheets for 3D modelling; Re-posing a product shot from new camera angles

## State of play

The first wave (Zero123++, SyncDreamer, Wonder3D, Era3D, SV3D) used Stable Diffusion-family multi-view diffusion; their licences are a patchwork (Apache, MIT, AGPL, Stability terms). MV-Adapter is the current open Apache-2.0 reference and offers a lower-VRAM SD2.1 variant. A newer practical route skips dedicated 3D models: instruction-edit models with a camera-angle LoRA (Qwen-Image-Edit Multiple-Angles) or turnaround-sheet LoRAs produce views from one picture in ComfyUI. Consistency across views is the persistent weakness, and mesh generators like Hunyuan3D 2mv now accept several views directly.

## What's still missing

No small open model that gives truly geometry-consistent turnarounds at 1K resolution; consistency is still the weak point.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Character turnaround-sheet LoRAs (Qwen-Image-Edit and FLUX Kontext)](#character-turnaround-sheet-loras-qwen-image-edit-and-flux-kontext) | neural-model | 12 GB | ≤16 GB | nvidia | Apache-2.0 (Qwen versions); FLUX Kontext one is 'other' (non-commercial base) | active |
| [Hunyuan3D-2mv (multi-view shape conditioning)](#hunyuan3d-2mv-multi-view-shape-conditioning) | neural-model | 6 GB | ≤16 GB | nvidia | Tencent Hunyuan Community Licence (HF lists 'other'; excludes some regions) | maintained |
| [MV-Adapter](#mv-adapter) | neural-model | 10 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [Qwen-Image-Edit Multiple-Angles LoRA (2511 / 2509 / Qwen-Image 2.1)](#qwen-image-edit-multiple-angles-lora-2511--2509--qwen-image-21) | neural-model | 12 GB | ≤16 GB | nvidia, apple | Apache-2.0 | active |
| [SyncDreamer](#syncdreamer) | neural-model | ? | ? | nvidia | MIT | maintained |
| [CharacterGen](#charactergen) | neural-model | ? | ? | nvidia | Apache-2.0 (HF card) | stale |
| [Era3D](#era3d) | neural-model | 2.3 GB | ≤16 GB | nvidia | AGPL-3.0 (GitHub) / Apache-2.0 (HF cards) | stale |
| [MVDream](#mvdream) | neural-model | ? | ? | nvidia | MIT | superseded |
| [Stable Video 3D (SV3D) and Stable Zero123](#stable-video-3d-sv3d-and-stable-zero123) | neural-model | 11.2 GB | ≤16 GB | nvidia | Stability AI custom terms ('other' on HF); check commercial use | superseded |
| [Wonder3D / Wonder3D++](#wonder3d--wonder3d) | neural-model | 3.1 GB | ≤16 GB | nvidia | MIT (GitHub) but AGPL-3.0 on the HF cards | stale |
| [Zero123++](#zero123) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 (repo); HF card lists no licence | stale |

## Entries

### Character turnaround-sheet LoRAs (Qwen-Image-Edit and FLUX Kontext)

**neural-model** · by tarn59, reverentelusarca, community · LoRA params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 (Qwen versions); FLUX Kontext one is 'other' (non-commercial base) · released 2025-07 · active

- **What it does:** LoRAs that turn one character image into a single-sheet turnaround (front, side, back) for use as a 3D modelling reference.
- **Good at:** Quick model sheets for stylised characters.
- **Weak at:** Small download counts; consistency of fine costume detail varies.
- **Research note (no link, unverified):** Used mostly as workflow pieces; the 2511 sheet LoRA has a few hundred downloads and the Kontext one around two hundred.
- **Links:** [Hugging Face](https://huggingface.co/tarn59/character_turnaround_sheet_qwen_edit_2511)
- **Family** (as declared on Hugging Face): adapter on [Qwen-Image-Edit 2509 / 2511](../generation-image-3d-animation/subject-driven-and-multi-reference-image-generation-uno-uso-dreamo.md#qwen-image-edit-2509--2511)
- **Popularity:** 10 Hugging Face likes · 827 recent downloads · licence on record: apache-2.0

### Hunyuan3D-2mv (multi-view shape conditioning)

**neural-model** · by Tencent Hunyuan · 1.1B shape model with multi-view conditioning params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: Tencent Hunyuan Community Licence (HF lists 'other'; excludes some regions) · released 2025-03 · maintained

- **What it does:** A Hunyuan3D-2 variant that takes up to four views of an object (front, back, left, right) and generates a mesh, so a generated turnaround can go straight into 3D.
- **Good at:** Turns four consistent views into a mesh without a separate reconstruction model; popular weights (about 34,000 downloads).
- **Weak at:** Needs views from an external generator; regional licence limits.
- **What people say:** On the parent Hunyuan3D-2 repo, users say the mesh output looks strong but the texture is weak compared with other free tools. One asked for multi-image input with more views, and others report install problems and missing AMD or macOS support.
- **Links:** [Hugging Face](https://huggingface.co/tencent/Hunyuan3D-2mv) · [Repo](https://github.com/Tencent-Hunyuan/Hunyuan3D-2)
- **Discussion:** [1](https://github.com/Tencent-Hunyuan/Hunyuan3D-2/issues/42) · [2](https://github.com/Tencent-Hunyuan/Hunyuan3D-2/issues/54) · [3](https://github.com/Tencent-Hunyuan/Hunyuan3D-2/issues/52) · [4](https://github.com/Tencent-Hunyuan/Hunyuan3D-2/issues/151)
- **Popularity:** 15,647 GitHub stars · 342 Hugging Face likes · 34,692 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://github.com/Tencent-Hunyuan/Hunyuan3D-2/issues/71)

### MV-Adapter

**neural-model** · by VAST AI Research · adapter on SDXL or SD2.1 params · needs about 10 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-12 · maintained

- **What it does:** A plug-in adapter that makes existing text-to-image models (SDXL, SD2.1) produce multi-view consistent images from text, image or geometry, with a texturing pipeline; it is also the texturer of MIDI-3D scenes.
- **Good at:** Apache-licensed multi-view generation; SD2.1 geometry variant runs under 10 GB; ComfyUI support.
- **Weak at:** Image-to-multiview needs about 14 GB; SDXL variant needs more memory and time; no commits since mid-2025.
- **What people say:** Issues are about combining LoRAs, converting multi-view output to a textured 3D mesh and a UV-atlas call that hangs; the weights are the most downloaded in this category.
- **Links:** [Hugging Face](https://huggingface.co/huanngzh/mv-adapter) · [Repo](https://github.com/huanngzh/MV-Adapter) · [Paper](https://arxiv.org/abs/2412.03632) · [Home](https://huanngzh.github.io/MV-Adapter-Page/)
- **Discussion:** [1](https://github.com/huanngzh/MV-Adapter/issues/33) · [2](https://github.com/huanngzh/MV-Adapter/issues/43) · [3](https://github.com/huanngzh/MV-Adapter/issues/40)
- **Popularity:** 1,304 GitHub stars · 65 Hugging Face likes · 43,393 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/huanngzh/MV-Adapter/issues/68)

### Qwen-Image-Edit Multiple-Angles LoRA (2511 / 2509 / Qwen-Image 2.1)

**neural-model** · by fal, dx8152 and community · LoRA on Qwen-Image-Edit (20B base) params · needs about 12 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2025-10 · active

- **What it does:** A camera-control LoRA that makes Qwen-Image-Edit render the same subject from a requested new angle, giving turnaround views without a dedicated 3D model; a GGUF build also exists.
- **Good at:** Turning one picture into front, side and back views for 3D pipelines in ComfyUI; the fal LoRA has about 90,000 downloads.
- **Weak at:** The 20B base needs a quantised build to fit 12-16 GB; views are not geometrically exact and drift in fine details.
- **Research note (no link, unverified):** The most downloaded multi-angle adapters on HF (fal about 90,000, dx8152 about 64,000 downloads), with a flurry of re-trained copies.
- **Links:** [Hugging Face](https://huggingface.co/fal/Qwen-Image-Edit-2511-Multiple-Angles-LoRA)
- **Family** (as declared on Hugging Face): adapter on [Qwen-Image-Edit 2509 / 2511](../generation-image-3d-animation/subject-driven-and-multi-reference-image-generation-uno-uso-dreamo.md#qwen-image-edit-2509--2511)
- **Popularity:** 1,608 Hugging Face likes · 94,895 recent downloads · licence on record: apache-2.0

### SyncDreamer

**neural-model** · by Yuan Liu et al. · SD-based params · memory need unknown · runs on nvidia · licence: MIT · released 2023-09 · maintained

- **What it does:** Synchronised multiview diffusion that produces 16 consistent views at fixed elevation from a single image.
- **Good at:** Strong geometric consistency across its fixed views.
- **Weak at:** Low resolution (256 px) and slow versus newer methods.
- **Research note (no link, unverified):** ICLR 2024 spotlight with about 1,000 stars; still pushed in late 2025 but rarely recommended over newer adapters.
- **Links:** [Hugging Face](https://huggingface.co/camenduru/SyncDreamer) · [Repo](https://github.com/liuyuan-pal/SyncDreamer)
- **Popularity:** 1,046 GitHub stars · 1 Hugging Face likes · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/liuyuan-pal/SyncDreamer/issues/18) · [2](https://github.com/liuyuan-pal/SyncDreamer/issues/9) · [3](https://github.com/liuyuan-pal/SyncDreamer/issues/21) · [4](https://github.com/liuyuan-pal/SyncDreamer/issues/35) · [5](https://github.com/liuyuan-pal/SyncDreamer/issues/38)

### CharacterGen

**neural-model** · by zjp-shadow (Tsinghua / VAST) · multi-view diffusion + reconstruction params · memory need unknown · runs on nvidia · licence: Apache-2.0 (HF card) · released 2024-05 · stale

- **What it does:** Generates a posed-canonicalised A-pose character in several views from one image, then reconstructs a 3D character.
- **Good at:** Character-specific multi-view generation that normalises the pose.
- **Weak at:** Stylised-character focus; no maintained updates visible on the HF page.
- **Research note (no link, unverified):** About 25 likes on HF; used as a niche character pipeline.
- **Links:** [Hugging Face](https://huggingface.co/zjpshadow/CharacterGen)
- **Popularity:** 25 Hugging Face likes · licence on record: apache-2.0

### Era3D

**neural-model** · by Peng Li et al. (HKUST) · SD-based, 512 px six views params · needs about 2.3 GB of memory (estimate) · runs on nvidia · licence: AGPL-3.0 (GitHub) / Apache-2.0 (HF cards) · released 2024-05 · stale

- **What it does:** Efficient high-resolution multi-view diffusion using orthographic cameras and row-wise attention, followed by mesh reconstruction.
- **Good at:** Sharper views than 256 px predecessors without perspective distortion.
- **Weak at:** AGPL repo licence; last push December 2024; Blender import and training-data questions remain open.
- **What people say:** Open issues ask how to get extra viewing angles, how the training data was built and report a vertex-colour problem importing the OBJ into Blender.
- **Links:** [Hugging Face](https://huggingface.co/pengHTYX/MacLab-Era3D-512-6view) · [Repo](https://github.com/pengHTYX/Era3D)
- **Discussion:** [1](https://github.com/pengHTYX/Era3D/issues/36) · [2](https://github.com/pengHTYX/Era3D/issues/30)
- **Popularity:** 650 GitHub stars · 19 Hugging Face likes · 151 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/pengHTYX/Era3D/issues/19) · [2](https://github.com/pengHTYX/Era3D/issues/46) · [3](https://github.com/pengHTYX/Era3D/issues/20)

### MVDream

**neural-model** · by ByteDance · SD2.1-based params · memory need unknown · runs on nvidia · licence: MIT · released 2023-10 · superseded

- **What it does:** A text-to-multiview diffusion model (four views) used as the 3D prior in text-to-3D score distillation.
- **Good at:** Text-conditioned multi-view priors that fixed the Janus (two-faced) problem.
- **Weak at:** The repository is archived; superseded by adapter-based approaches.
- **Research note (no link, unverified):** About 1,000 stars; archived October 2023.
- **Links:** [Repo](https://github.com/bytedance/MVDream)
- **Popularity:** 984 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=39752546) · [2](https://news.ycombinator.com/item?id=38649231) · [3](https://github.com/bytedance/MVDream/issues/6)

### Stable Video 3D (SV3D) and Stable Zero123

**neural-model** · by Stability AI · SVD-based (SV3D) / SD-based params · needs about 11.2 GB of memory (estimate) · runs on nvidia · licence: Stability AI custom terms ('other' on HF); check commercial use · released 2023-12 · superseded

- **What it does:** SV3D makes orbital video views of an object from one image; Stable Zero123 generates novel views at chosen camera poses.
- **Good at:** Orbit-style turntables for reconstruction.
- **Weak at:** Custom licence; larger than SD-class models; largely replaced by newer pipelines.
- **Research note (no link, unverified):** Both Stability repos each have roughly 800 likes on HF, but recent threads favour MV-Adapter or edit-model LoRAs.
- **Links:** [Hugging Face](https://huggingface.co/stabilityai/sv3d) · [Repo](https://github.com/Stability-AI/generative-models)
- **Popularity:** 27,351 GitHub stars · 775 Hugging Face likes · licence on record: other
- **Discussions that name it:** [1](https://github.com/Stability-AI/generative-models/issues/140)

### Wonder3D / Wonder3D++

**neural-model** · by Xiaoxiao Long et al. · SD-based params · needs about 3.1 GB of memory (estimate) · runs on nvidia · licence: MIT (GitHub) but AGPL-3.0 on the HF cards · released 2023-10 · stale

- **What it does:** Generates consistent colour images and normal maps from one image with a cross-domain diffusion model and fuses them into a textured mesh.
- **Good at:** Normal maps alongside colour views improve geometry detail.
- **Weak at:** Licensing is inconsistent between code and weights; last commit March 2025.
- **Research note (no link, unverified):** Large star count (about 5,500) but largely reference use; check the AGPL weights card before shipping.
- **Links:** [Hugging Face](https://huggingface.co/flamehaze1115/wonder3d-v1.0) · [Repo](https://github.com/xxlong0/Wonder3D) · [Home](https://www.xxlong.site/Wonder3D/)
- **Popularity:** 5,461 GitHub stars · 13 Hugging Face likes · 1,882 recent downloads · licence on record: agpl-3.0
- **Discussions that name it:** [1](https://github.com/xxlong0/Wonder3D/issues/12) · [2](https://github.com/xxlong0/Wonder3D/issues/146) · [3](https://github.com/xxlong0/Wonder3D/issues/99) · [4](https://github.com/xxlong0/Wonder3D/issues/47) · [5](https://github.com/xxlong0/Wonder3D/issues/30)

### Zero123++

**neural-model** · by SUDO AI · SD2.1-based (about 0.87 B) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 (repo); HF card lists no licence · released 2023-10 · stale

- **What it does:** Generates six fixed-pose consistent views of an object from one image as a tiled sheet; the multi-view front end for InstantMesh and several others.
- **Good at:** Stable, well-known six-view layout with a long tail of downstream tools.
- **Weak at:** Fixed camera poses; breaks on current diffusers versions; no commits since early 2024.
- **What people say:** Issues include incompatibility with newer diffusers, how to complete 3D reconstruction from the views and training hyperparameters.
- **Links:** [Hugging Face](https://huggingface.co/sudo-ai/zero123plus-v1.2) · [Repo](https://github.com/SUDO-AI-3D/zero123plus)
- **Discussion:** [1](https://github.com/SUDO-AI-3D/zero123plus/issues/18) · [2](https://github.com/SUDO-AI-3D/zero123plus/issues/11)
- **Popularity:** 2,105 GitHub stars · 27 Hugging Face likes · 11,643 recent downloads · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=38040902) · [2](https://github.com/SUDO-AI-3D/zero123plus/issues/64)

## Where to watch

- github.com/VAST-AI-Research
- github.com/huanngzh
- HF fal and community Multiple-Angles LoRA listings
- r/StableDiffusion (ComfyUI multi-angle workflows)
- Hugging Face Papers daily (3D/multi-view)
