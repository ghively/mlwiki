# 3D Gaussian head and body avatars

*Family: [Generation: image, 3D & animation](README.md) · 10 entries · maturity: moving-fast · researched 2026-12-02*

Builds animatable 3D Gaussian-splat avatars of a person's head or full body from video or a single image, rendered in real time and driven by expression or pose parameters.

**Uses:** Telepresence and virtual-assistant faces; Game and VR character avatars from phone video; One-shot avatars from a single photo; Mobile and web-rendered digital humans

## State of play

Two groups: per-subject trained avatars from monocular or multi-view video (GaussianAvatars, Gaussian Head Avatar, ExAvatar, 3DGS-Avatar, HRAvatar) and feed-forward one-shot models (GAGAvatar, LAM, LHM) that need only a photo. Alibaba's LAM and LHM are the most practical: Apache-2.0, ComfyUI-friendly, with memory-saving variants that fit 16 GB. Many per-subject methods depend on FLAME or SMPL-X licences that are non-commercial, and several repos list no clear licence. Rendering is real-time on a consumer GPU, but fitting FLAME/SMPL-X to custom input is the most common blocker.

## What's still missing

Per-subject avatars still mostly depend on non-commercial FLAME/SMPL-X models and multi-view capture; no small permissive body-avatar model with high-quality hands from a phone video.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ELITE](#elite) | neural-model | ? | ? | nvidia | Apache-2.0 | active |
| [ExAvatar (Expressive Whole-Body 3D Gaussian Avatar)](#exavatar-expressive-whole-body-3d-gaussian-avatar) | neural-model | ? | ? | nvidia | MIT | maintained |
| [GAGAvatar](#gagavatar) | neural-model | 0.9 GB | ≤16 GB | nvidia | MIT | maintained |
| [gaussian-vrm](#gaussian-vrm) | library | 1 GB | ≤16 GB | browser, phone, nvidia | MIT | active |
| [GaussianAvatars](#gaussianavatars) | neural-model | ? | ? | nvidia | NOASSERTION (custom; check, FLAME is non-commercial) | maintained |
| [HRAvatar](#hravatar) | neural-model | ? | ? | nvidia | Apache-2.0 | maintained |
| [LAM (Large Avatar Model)](#lam-large-avatar-model) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [LHM and LHM++ (Large Animatable Human Model)](#lhm-and-lhm-large-animatable-human-model) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [3DGS-Avatar](#3dgs-avatar) | neural-model | ? | ? | nvidia | MIT | stale |
| [Gaussian Head Avatar](#gaussian-head-avatar) | neural-model | ? | ? | nvidia | NOASSERTION (check) | stale |

## Entries

### ELITE

**neural-model** · by KAIST AMI Lab · unknown params · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** Efficient Gaussian head avatar from a monocular video (CVPR 2026) with faster training than earlier per-subject approaches.
- **Good at:** Apache-2.0 code with efficiency as the headline.
- **Weak at:** Very new; small audience.
- **Research note (no link, unverified):** About 64 stars.
- **Links:** [Repo](https://github.com/kaist-ami/ELITE) · [Home](https://kim-youwang.github.io/elite)
- **Popularity:** 64 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “ELITE is an efficient system for synthesizing high-fidelity, animatable Gaussian avatars from a short monocular video.” “ELITE leverages a mutually reinforcing synergy of 2D & 3D face priors (generative & data priors) to tackle the longstanding challenge in monocular synthesis of animatable, photorealistic 3D face avatar — Balancing between in-the-wild generalization and efficient synthesis.” “ELITE is an end-to-end pipeline to create and render a personalized avatar from a monocular video.” [source](https://github.com/kaist-ami/ELITE)

### ExAvatar (Expressive Whole-Body 3D Gaussian Avatar)

**neural-model** · by Gyeongsik Moon et al. · per-subject params · memory need unknown · runs on nvidia · licence: MIT · released 2024-09 · maintained

- **What it does:** A whole-body (body, face and hands) animatable 3D Gaussian avatar from a short monocular video, built on SMPL-X (ECCV 2024).
- **Good at:** Expressive faces and hands, not just the body; MIT licence.
- **Weak at:** Many setup and camera issues; real-time rate depends on caching triplane features.
- **What people say:** A user measured about 14 fps on an RTX 3090 against the paper's 26 fps on a V100; the author said the paper's figure uses cached triplane features. A 52-comment thread covers face-fitting problems.
- **Links:** [Repo](https://github.com/mks0601/ExAvatar_RELEASE)
- **Discussion:** [1](https://github.com/mks0601/ExAvatar_RELEASE/issues/43) · [2](https://github.com/mks0601/ExAvatar_RELEASE/issues/13)
- **Popularity:** 679 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/mks0601/ExAvatar_RELEASE/issues/48) · [2](https://github.com/mks0601/ExAvatar_RELEASE/issues/82) · [3](https://github.com/mks0601/ExAvatar_RELEASE/issues/41)

### GAGAvatar

**neural-model** · by Xuangeng Chu (Univ. of Tokyo) · unknown params · needs about 0.9 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2024-09 · maintained

- **What it does:** Generalizable one-shot Gaussian head avatar reconstruction with real-time reenactment from a driving video (NeurIPS 2024).
- **Good at:** One-shot reenactment at real-time rates with an MIT licence.
- **Weak at:** Retraining questions (black outputs) and missing evaluation code.
- **What people say:** About 630 stars, still pushed November 2026; issues cover HDTF retraining failures and missing evaluation code.
- **Links:** [Repo](https://github.com/xg-chu/GAGAvatar)
- **Discussion:** [1](https://github.com/xg-chu/GAGAvatar/issues/29) · [2](https://github.com/xg-chu/GAGAvatar/issues/43)
- **Popularity:** 630 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “GAGAvatar reconstructs controllable 3D head avatars from single images.” [source](https://github.com/xg-chu/GAGAvatar)
- **Discussions that name it:** [1](https://github.com/xg-chu/GAGAvatar/issues/42) · [2](https://github.com/xg-chu/GAGAvatar/issues/51) · [3](https://github.com/xg-chu/GAGAvatar/issues/36)

### gaussian-vrm

**library** · by naruya (community) · needs about 1 GB of memory (estimate) · runs on browser, phone, nvidia · licence: MIT · released 2025-10 · active

- **What it does:** Instant skinned Gaussian avatars for web, mobile and VR: converts a Gaussian-splat character into a skinned, animatable VRM-style avatar.
- **Good at:** Puts splat avatars into browsers and VR without a heavy training step.
- **Weak at:** Depends on the splat you feed it; young project.
- **Research note (no link, unverified):** About 430 stars and pushed November 2026.
- **Links:** [Repo](https://github.com/naruya/gaussian-vrm) · [Home](https://gaussian-vrm.github.io/)
- **Popularity:** 433 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Gaussian-VRM (GVRM) is a three.js implementation of Instant Skinned Gaussian Avatars.” [source](https://github.com/naruya/gaussian-vrm)

### GaussianAvatars

**neural-model** · by Shenhan Qian et al. (TU Munich) · per-subject params · memory need unknown · runs on nvidia · licence: NOASSERTION (custom; check, FLAME is non-commercial) · released 2023-12 · maintained

- **What it does:** Photorealistic head avatars as 3D Gaussians rigged to a FLAME mesh, trained per subject from multi-view video.
- **Good at:** High-fidelity animatable heads with expression control.
- **Weak at:** Needs multi-view capture and FLAME fitting; dataset download needed verification codes.
- **What people say:** Issues are about obtaining FLAME parameters for custom input (17 comments), FLAME fitting, and preprocess code.
- **Links:** [Repo](https://github.com/ShenhanQian/GaussianAvatars) · [Home](https://shenhanqian.github.io/gaussian-avatars)
- **Discussion:** [1](https://github.com/ShenhanQian/GaussianAvatars/issues/16) · [2](https://github.com/ShenhanQian/GaussianAvatars/issues/54)
- **Popularity:** 1,083 GitHub stars
- **Discussions that name it:** [1](https://github.com/ShenhanQian/GaussianAvatars/issues/3) · [2](https://github.com/ShenhanQian/GaussianAvatars/issues/36) · [3](https://github.com/ShenhanQian/GaussianAvatars/issues/75)

### HRAvatar

**neural-model** · by Pixel-Talk (academic) · per-subject params · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2025-05 · maintained

- **What it does:** High-quality, relightable Gaussian head avatars from monocular video with learned reflectance.
- **Good at:** Relighting a reconstructed head under new lighting; Apache-2.0.
- **Weak at:** Per-subject training; last push July 2025.
- **Research note (no link, unverified):** About 120 stars.
- **Links:** [Repo](https://github.com/Pixel-Talk/HRAvatar)
- **Popularity:** 120 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “HRAvatar, a 3DGS-based method that reconstructs high-fidelity, relightable 3D head avatars, achieves real-time rendering and realistic visual effects under varying lighting conditions.” [source](https://github.com/Pixel-Talk/HRAvatar)
- **Discussions that name it:** [1](https://github.com/Pixel-Talk/HRAvatar/issues/16) · [2](https://github.com/Pixel-Talk/HRAvatar/issues/10) · [3](https://github.com/Pixel-Talk/HRAvatar/issues/6)

### LAM (Large Avatar Model)

**neural-model** · by Alibaba (aigc3d / Tongyi Lab) · about 0.6B (LAM-20K weights 589M) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-04 · maintained

- **What it does:** One-shot animatable Gaussian head avatar from a single image in seconds, exportable as a package for real-time web rendering and OpenAvatarChat.
- **Good at:** Fast single-photo to rendered avatar with web/mobile export and permissive licence.
- **Weak at:** Export needs an FBX SDK wheel; some users report odd failures and shape bias (e.g. facial feature complaints after training).
- **What people say:** An export failure for a missing FBX SDK is the most-commented open issue; the maintainer posted a prebuilt wheel. Another user complained that trained avatars shared a hooked nose.
- **Links:** [Hugging Face](https://huggingface.co/3DAIGC/LAM-20K) · [Repo](https://github.com/aigc3d/LAM) · [Home](https://aigc3d.github.io/projects/LAM/)
- **Discussion:** [1](https://github.com/aigc3d/LAM/issues/34) · [2](https://github.com/aigc3d/LAM/issues/35)
- **Popularity:** 1,109 GitHub stars · 7 Hugging Face likes · 2,043 recent downloads · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/aigc3d/LAM/issues/45) · [2](https://github.com/aigc3d/LAM/issues/2)

### LHM and LHM++ (Large Animatable Human Model)

**neural-model** · by Alibaba (aigc3d) · 500M / 1B / mini params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-03 · maintained

- **What it does:** Reconstructs an animatable full-body 3D Gaussian human from one image in seconds; LHM-Mini runs on 16 GB, a memory-saving version on 14 GB, and LHM++ takes 8-view input on 8 GB.
- **Good at:** Full-body avatar from one photo with explicit small-GPU variants; Apache-2.0.
- **Weak at:** Gradio app with motion input wants 24 GB for the pose estimator; pytorch3d install and Windows setup are painful.
- **What people say:** The most-commented issues are pytorch3d build errors (22 comments) and Windows installation (16); many Chinese-language threads ask about model matching failures.
- **Links:** [Hugging Face](https://huggingface.co/3DAIGC/LHM-500M) · [Repo](https://github.com/aigc3d/LHM) · [Home](https://aigc3d.github.io/projects/LHM/)
- **Discussion:** [1](https://github.com/aigc3d/LHM/issues/23) · [2](https://github.com/aigc3d/LHM/issues/13)
- **Popularity:** 2,711 GitHub stars · 4 Hugging Face likes · 59 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “LHM is a feed-forward model for animatable 3D human reconstruction from a single image in seconds.” [source](https://huggingface.co/3DAIGC/LHM-500M)
- **Discussions that name it:** [1](https://github.com/aigc3d/LHM/issues/150) · [2](https://github.com/aigc3d/LHM/issues/91)

### 3DGS-Avatar

**neural-model** · by Zhiyin Qian et al. (ETH) · per-subject params · memory need unknown · runs on nvidia · licence: MIT · released 2023-12 · stale

- **What it does:** Animatable human avatars from monocular video using deformable 3D Gaussian splatting with a pose-dependent non-rigid model.
- **Good at:** Minutes of training; real-time rendering.
- **Weak at:** No updates since September 2024.
- **Research note (no link, unverified):** About 450 stars; used as a baseline in newer work.
- **Links:** [Repo](https://github.com/mikeqzy/3dgs-avatar-release)
- **Popularity:** 447 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/mikeqzy/3dgs-avatar-release/issues/11) · [2](https://github.com/mikeqzy/3dgs-avatar-release/issues/16) · [3](https://github.com/mikeqzy/3dgs-avatar-release/issues/31) · [4](https://github.com/mikeqzy/3dgs-avatar-release/issues/24) · [5](https://github.com/mikeqzy/3dgs-avatar-release/issues/27)

### Gaussian Head Avatar

**neural-model** · by Yuelang Xu et al. (Tsinghua) · per-subject params · memory need unknown · runs on nvidia · licence: NOASSERTION (check) · released 2023-11 · stale

- **What it does:** Ultra high-fidelity head avatar via dynamic Gaussians with a coarse-to-fine neural representation (CVPR 2024).
- **Good at:** Crisp 2K head renders from multi-view video.
- **Weak at:** No code updates since July 2024.
- **Research note (no link, unverified):** About 875 stars; superseded in practice by one-shot models.
- **Links:** [Repo](https://github.com/YuelangX/Gaussian-Head-Avatar)
- **Popularity:** 875 GitHub stars
- **Discussions that name it:** [1](https://github.com/YuelangX/Gaussian-Head-Avatar/issues/8) · [2](https://github.com/YuelangX/Gaussian-Head-Avatar/issues/22) · [3](https://github.com/YuelangX/Gaussian-Head-Avatar/issues/18) · [4](https://github.com/YuelangX/Gaussian-Head-Avatar/issues/30) · [5](https://github.com/YuelangX/Gaussian-Head-Avatar/issues/23)

## Where to watch

- github.com/aigc3d (LAM, LHM, AniGS)
- github.com/ShenhanQian
- HF Papers (avatars)
- r/StableDiffusion and r/GaussianSplatting
