# Surface normals and intrinsic image decomposition

*Family: [Vision](README.md) · 7 entries · maturity: moving-fast · researched 2026-12-02*

Predicts per-pixel surface orientation, and separates an image into albedo, shading, roughness or metallic layers, from a single photo.

**Uses:** Relighting and material extraction for 3D artists; Geometry cues for reconstruction and splat regularisation; Normal maps for games from reference photos; Robot and AR scene understanding

## State of play

Diffusion models fine-tuned from Stable Diffusion dominate: Marigold (normals and two IID checkpoints), StableNormal, Lotus and GeoWizard all give crisp output, mostly at 1-50 diffusion steps. Discriminative alternatives such as DSINE are far faster and small. For intrinsic decomposition, Marigold IID (appearance and lighting) and RGB-X are the open options, and both focus on interior-style scenes. Licences are mixed (Apache code but OpenRAIL++ or non-commercial weights), and diffusion variance, orientation conventions and VRAM are the practical gotchas.

## What's still missing

No small (under ~100M) permissively licensed intrinsic-decomposition model for real-world scenes; most decomposition models target interiors and are trained on synthetic data. Real-time normals on phones and in the browser are mostly missing.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Lotus (depth and normal)](#lotus-depth-and-normal) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [Marigold IID (appearance and lighting)](#marigold-iid-appearance-and-lighting) | neural-model | 6 GB | ≤16 GB | nvidia, apple, cpu | Code Apache-2.0; weights OpenRAIL++ | maintained |
| [Marigold Normals v1.1](#marigold-normals-v11) | neural-model | 6 GB | ≤16 GB | nvidia, apple, cpu | Code Apache-2.0; weights OpenRAIL++ (RAIL++-M) | maintained |
| [RGB-X (RGB to X, X to RGB)](#rgb-x-rgb-to-x-x-to-rgb) | neural-model | 12 GB | ≤16 GB | nvidia | custom (GitHub shows NOASSERTION; read LICENSE) | maintained |
| [StableNormal (and StableNormal-turbo)](#stablenormal-and-stablenormal-turbo) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [DSINE](#dsine) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | custom (GitHub shows NOASSERTION; read LICENSE) | stale |
| [GeoWizard](#geowizard) | neural-model | 8 GB | ≤16 GB | nvidia | no licence file on GitHub (check before use) | stale |

## Entries

### Lotus (depth and normal)

**neural-model** · by EnVision Research (HKUST) · SD-based (~1B class) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-09 · maintained

- **What it does:** Diffusion-based dense predictor with generative and direct-regression ('g' and 'd') variants for both depth and normals; a successor Lotus-2 is announced. A community ComfyUI node exists.
- **Good at:** Single-step 'd' variants are fast; permissive licence; works in ComfyUI via community nodes.
- **Weak at:** README gives no VRAM numbers; tested on a very large GPU only.
- **What people say:** A Hugging Face team member asked the authors to publish the model on Hugging Face so the paper page can link to it.
- **Links:** [Hugging Face](https://huggingface.co/Comfy-Org/lotus) · [Repo](https://github.com/EnVision-Research/Lotus)
- **Family** (as declared on Hugging Face): fine-tuned from [jingheya/lotus-depth-d-v1-1](https://huggingface.co/jingheya/lotus-depth-d-v1-1)
- **Discussion:** [1](https://github.com/EnVision-Research/Lotus/issues/4)
- **Popularity:** 840 GitHub stars · 8 Hugging Face likes · 21,011 recent downloads · licence on record: apache-2.0

### Marigold IID (appearance and lighting)

**neural-model** · by ETH Zurich PRS (prs-eth) · ~0.87B params · needs about 6 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Code Apache-2.0; weights OpenRAIL++ · released 2025 · maintained

- **What it does:** Two intrinsic-decomposition checkpoints: 'appearance' predicts albedo, roughness and metallicity; 'lighting' predicts albedo, diffuse shading and a non-diffuse residual.
- **Good at:** Open, diffusers-compatible albedo/shading separation on general scenes; relatively few steps needed.
- **Weak at:** Trained on synthetic data; material predictions are approximate on real photos.
- **Research note (no link, unverified):** The appearance checkpoint is by far the more downloaded one on the Hub; a Marigold-based albedo model for 3D asset pipelines also appears in HF listings.
- **Links:** [Hugging Face](https://huggingface.co/prs-eth/marigold-iid-appearance-v1-1) · [Repo](https://github.com/prs-eth/Marigold)
- **Popularity:** 3,268 GitHub stars · 3 Hugging Face likes · 49,403 recent downloads · licence on record: openrail++

### Marigold Normals v1.1

**neural-model** · by ETH Zurich PRS (prs-eth) · ~0.87B (Stable Diffusion-based; HF safetensors count 866M) params · needs about 6 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Code Apache-2.0; weights OpenRAIL++ (RAIL++-M) · released 2024-10 · maintained

- **What it does:** Latent-diffusion model repurposed to predict surface normals from one RGB image; available as a diffusers pipeline; paper settings use 4 steps for normals.
- **Good at:** Sharp, detailed normals on arbitrary photos; easy to run through diffusers.
- **Weak at:** Slower than discriminative models; stochastic unless ensembled; fp16 can reduce quality slightly.
- **What people say:** The most-used repository thread themes are training code release and out-of-memory on training, plus requests for ONNX; inference is generally described as straightforward through diffusers.
- **Links:** [Hugging Face](https://huggingface.co/prs-eth/marigold-normals-v1-1) · [Repo](https://github.com/prs-eth/Marigold)
- **Discussion:** [1](https://github.com/prs-eth/Marigold/issues/26) · [2](https://github.com/prs-eth/Marigold/issues/38)
- **Popularity:** 3,268 GitHub stars · 11 Hugging Face likes · 12,029 recent downloads · licence on record: openrail++
- **When to use it, from the project's page** (picked by a model, not rewritten): “Model Description: This model can be used to generate an estimated surface normals map of an input image.” [source](https://huggingface.co/prs-eth/marigold-normals-v1-1)

### RGB-X (RGB to X, X to RGB)

**neural-model** · by Zheng Zeng et al. (Adobe / UCSB etc.) · SD-based (~1B class) params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: custom (GitHub shows NOASSERTION; read LICENSE) · released 2024-09 · maintained

- **What it does:** RGB-to-X decomposes an indoor image into albedo, roughness, metallicity and lighting; X-to-RGB re-synthesises realistic images from full or partial intrinsic channels, so you can change materials or lighting.
- **Good at:** Material and lighting decomposition plus controllable re-rendering of interior scenes.
- **Weak at:** NVIDIA only; README recommends at least 12 GB; focus on interiors; authors say the paper checkpoint was lost so the demo's metallicity differs.
- **What people say:** A user asked when the training code will be released.
- **Links:** [Hugging Face](https://huggingface.co/zheng95z/rgb-to-x) · [Repo](https://github.com/zheng95z/rgbx)
- **Discussion:** [1](https://github.com/zheng95z/rgbx/issues/1)
- **Popularity:** 533 GitHub stars · 12 Hugging Face likes · 5,919 recent downloads

### StableNormal (and StableNormal-turbo)

**neural-model** · by Stable-X / Hugging Face community authors (SIGGRAPH Asia 2024) · diffusion-scale (~1B class) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-06 · maintained

- **What it does:** Reduces the randomness of diffusion-based normal estimation to give stable, sharp normals; the turbo variant is advertised as about 10x faster.
- **Good at:** Stable and sharp output without needing big ensembles; permissive licence.
- **Weak at:** Resource needs not documented; repo quiet since 2025-08.
- **What people say:** A user asked how to download the weights locally, since the tool reaches Hugging Face on every run and starts slowly.
- **Links:** [Hugging Face](https://huggingface.co/Stable-X/stable-normal-v0-1) · [Repo](https://github.com/Stable-X/StableNormal)
- **Discussion:** [1](https://github.com/Stable-X/StableNormal/issues/14)
- **Popularity:** 791 GitHub stars · 8 Hugging Face likes · 1,253 recent downloads · licence on record: apache-2.0

### DSINE

**neural-model** · by Gwangbin Bae and Andrew Davison (Imperial) · small CNN/transformer hybrid (count not stated) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: custom (GitHub shows NOASSERTION; read LICENSE) · released 2024-02 · stale

- **What it does:** Discriminative normal estimator that uses per-pixel ray directions and the relative rotation between neighbouring normals as inductive bias; produces crisp, piecewise-smooth normals in one pass.
- **Good at:** Fast, lightweight, handles arbitrary resolution and aspect ratio; can use known camera intrinsics.
- **Weak at:** Public training split is only 795 NYUv2 images (full 400 GB set not released); assumes a 60 degree FoV when intrinsics are missing; last repo activity mid-2024.
- **Research note (no link, unverified):** Frequently picked when diffusion normals are too slow, e.g. in per-frame pipelines.
- **Links:** [Hugging Face](https://huggingface.co/dylanebert/DSINE) · [Repo](https://github.com/baegwangbin/DSINE)
- **Popularity:** 934 GitHub stars · 7 Hugging Face likes
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45535158)

### GeoWizard

**neural-model** · by Fu et al. (HKUST / collaborators), ECCV 2024 · SD-based (~1B class) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: no licence file on GitHub (check before use) · released 2024-03 · stale

- **What it does:** Joint depth and normal estimation from one diffusion model, with a scene-type switch (indoor, outdoor, object).
- **Good at:** Depth and normals that agree with each other; a fine-tuned e2e variant exists on the Hub.
- **Weak at:** No stated licence; repo quiet since late 2024.
- **Research note (no link, unverified):** Mentioned mainly as an earlier diffusion baseline now overtaken by Marigold, Lotus and StableNormal.
- **Links:** [Hugging Face](https://huggingface.co/lemonaddie/Geowizard) · [Repo](https://github.com/fuxiao0719/GeoWizard)
- **Popularity:** 943 GitHub stars · 12 Hugging Face likes · 245 recent downloads

## Where to watch

- prs-eth
- EnVision-Research
- Stable-X
- Comfy-Org and kijai ComfyUI nodes
- r/StableDiffusion and r/comfyui
- diffusers release notes
