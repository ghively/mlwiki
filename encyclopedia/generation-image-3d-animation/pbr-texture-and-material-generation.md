# PBR texture and material generation

*Family: [Generation: image, 3D & animation](README.md) · 16 entries · maturity: moving-fast · researched 2026-12-02*

Produces physically based rendering maps (albedo, normal, height, roughness, metalness) from text, a photo or a flat colour texture.

**Uses:** Game and 3D-print texture authoring; De-lighting photos into albedo; Normal and height maps for sprites and surfaces; Per-view PBR channels for AI-textured meshes; Material libraries for Blender, Unity and Godot

## State of play

Two routes coexist. The classic route estimates normals/height from a colour image (DeepBump, Materialize, Laigter, AwesomeBump), and the neural route uses diffusion priors: Marigold V2 (September 2026, Apache) now rides on Qwen-Image-Edit-2509 for depth, normals and albedo but needs about 17 GB at 1024 px unquantised, while the older SD2-based Marigold IID v1.1 predicts albedo, roughness and metallicity under a RAIL++-M licence. Ubisoft's CHORD is the current texture-to-PBR research model (gated, research-only copyleft) and says metalness is the weak point; StableMaterials (0.9B) and MatFuse (0.4B) generate tileable maps from text or sketches. Specialists appear weekly as LoRAs, such as Spellcast3D's albedo LoRA and an experimental Marigold roughness adapter, while per-object and in-scene PBR (StableGen, UltraTex) lives in the scene-texturing category. Roughness and metal are still hit-and-miss and artists call neural output 'not production-ready'; procedural tools (Material Maker) remain the reliable path. NVIDIA's DiffusionRenderer needs over 22 GB and is out of scope.

## What's still missing

No open ≤16 GB model produces production-quality roughness and metalness; most 'full PBR' stacks are research-only (CHORD) or exceed 16 GB (DiffusionRenderer, TRELLIS.2's native material); no Apache text-to-PBR model newer than 2024.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [CHORD (Ubisoft Generative Base Material)](#chord-ubisoft-generative-base-material) | neural-model | 3.3 GB | ≤16 GB | nvidia | Ubisoft Machine Learning License (research-only, copyleft; gated) | active |
| [DeepBump](#deepbump) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple | GPL-3.0 (Blender add-on) | maintained |
| [Laigter](#laigter) | classical-method | 0.3 GB | ≤16 GB | cpu, nvidia, amd, apple | GPL-3.0 | maintained |
| [Lotus (depth and normal)](#lotus-depth-and-normal) | neural-model | 5 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [Marigold IID (Appearance v1.1 / Lighting v1.1)](#marigold-iid-appearance-v11--lighting-v11) | neural-model | 5 GB | ≤16 GB | nvidia | RAIL++-M (models); Apache-2.0 (code) | maintained |
| [Marigold V2 (depth / normals / albedo)](#marigold-v2-depth--normals--albedo) | neural-model | 12 GB | ≤16 GB | nvidia | Apache-2.0 (base keeps Qwen's licence) | active |
| [Marigold V2 roughness adapter (test)](#marigold-v2-roughness-adapter-test) | neural-model | 12 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [Material Maker](#material-maker) | tool-app | 1 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT (free on itch.io and Steam) | active |
| [PBR-aware upscalers (e.g. 4x-PBRify)](#pbr-aware-upscalers-eg-4x-pbrify) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple | varies per model | maintained |
| [Spellcast3D Marigold albedo (Qwen-Image 2.1)](#spellcast3d-marigold-albedo-qwen-image-21) | neural-model | 9 GB | ≤16 GB | nvidia | Qwen Research License (non-commercial) | active |
| [AwesomeBump](#awesomebump) | classical-method | 0.5 GB | ≤16 GB | cpu, nvidia, amd | GPL-3.0 | stale |
| [Materialize](#materialize) | classical-method | 0.5 GB | ≤16 GB | cpu, nvidia, amd | GPL-3.0 | stale |
| [MatFuse](#matfuse) | neural-model | 3 GB | ≤16 GB | nvidia | MIT | stale |
| [RGB<->X (rgb-to-x)](#rgb-x-rgb-to-x) | neural-model | 5 GB | ≤16 GB | nvidia | see GitHub (no SPDX identified) | stale |
| [StableMaterials](#stablematerials) | neural-model | 4 GB | ≤16 GB | nvidia | OpenRAIL | stale |
| [StableNormal](#stablenormal) | neural-model | 5 GB | ≤16 GB | nvidia | Apache-2.0 | stale |

## Entries

### CHORD (Ubisoft Generative Base Material)

**neural-model** · by Ubisoft La Forge · unknown params · needs about 3.3 GB of memory (estimate) · runs on nvidia · licence: Ubisoft Machine Learning License (research-only, copyleft; gated) · released 2025-12 · active

- **What it does:** Predicts base colour, normal, height, roughness and metalness from a generated texture image in a chain (colour, then normal/height, then roughness/metal); ComfyUI nodes exist; optimised for 1024 px.
- **Good at:** Complete five-map output; trained on MatSynth.
- **Weak at:** Metals and strong speculars are weak; artists call it 'not production-ready'; research-only licence.
- **Research note (no link, unverified):** Ubisoft's own post says it is a first step; a Minecraft-PBR demo Space exists.
- **Links:** [Hugging Face](https://huggingface.co/Ubisoft/ubisoft-laforge-chord) · [Repo](https://github.com/ubisoft/ubisoft-laforge-chord)
- **Popularity:** 244 GitHub stars · 167 Hugging Face likes · licence on record: other

### DeepBump

**neural-model** · by Hugo Tini · tiny ONNX (not stated) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: GPL-3.0 (Blender add-on) · released unknown · maintained

- **What it does:** Blender add-on with ONNX models that generate normal maps from a colour image, height from normals, curvature and 256 px-tile upscaling.
- **Good at:** Instant, CPU-friendly normal and height maps for any photo.
- **Weak at:** Training code not released; Windows dependency installs fail often.
- **What people say:** Its top issues are 'can't install dependencies' on Blender 3.4 with the pip step failing; workaround is to run the command by hand.
- **Links:** [Repo](https://github.com/HugoTini/DeepBump)
- **Discussion:** [1](https://github.com/HugoTini/DeepBump/issues/6)
- **Popularity:** 1,441 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “DeepBump is a machine-learning driven tool to generate normal & height maps from single pictures.” [source](https://github.com/HugoTini/DeepBump)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40470141) · [2](https://github.com/HugoTini/DeepBump/issues/46) · [3](https://github.com/HugoTini/DeepBump/issues/54) · [4](https://github.com/HugoTini/DeepBump/issues/32)

### Laigter

**classical-method** · by Azagaya · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: GPL-3.0 · released unknown · maintained

- **What it does:** Sprite-oriented generator of normal, specular, parallax and occlusion maps with live lighting preview and a CLI batch mode.
- **Good at:** 2D game sprites and pixel art, batch exports.
- **Weak at:** Not for photo materials.
- **What people say:** One commenter says Laigter is pretty good for quick normal and bump map creation, and it is free.
- **Links:** [Repo](https://github.com/azagaya/laigter)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40181674)
- **Popularity:** 1,419 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/azagaya/laigter/issues/60)

### Lotus (depth and normal)

**neural-model** · by EnVision Research · SD-based params · needs about 5 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-09 · maintained

- **What it does:** One-step diffusion dense predictor for depth and normals.
- **Good at:** Single-step speed.
- **Weak at:** No materials.
- **What people say:** Users of the GitHub repo call the dense-prediction results very impressive and appreciate the released training code, while asking for training scripts, Hugging Face hosting, and why it uses a U-Net rather than a DiT backbone like SD3 or Flux. Practical reports include a CUDA out-of-memory error despite free GPU memory and a question about getting more than a single view.
- **Links:** [Repo](https://github.com/EnVision-Research/Lotus)
- **Discussion:** [1](https://github.com/EnVision-Research/Lotus/issues/42) · [2](https://github.com/EnVision-Research/Lotus/issues/33) · [3](https://github.com/EnVision-Research/Lotus/issues/4) · [4](https://github.com/EnVision-Research/Lotus/issues/10) · [5](https://github.com/EnVision-Research/Lotus/issues/19)
- **Popularity:** 840 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “We present Lotus, a diffusion-based visual foundation model for dense geometry prediction.” [source](https://github.com/EnVision-Research/Lotus)

### Marigold IID (Appearance v1.1 / Lighting v1.1)

**neural-model** · by ETH Zurich PRS lab · SD2-based (~1B) params · needs about 5 GB of memory (estimate) · runs on nvidia · licence: RAIL++-M (models); Apache-2.0 (code) · released 2025-05 · maintained

- **What it does:** Intrinsic image decomposition: Appearance predicts albedo, roughness and metallicity; Lighting predicts albedo, diffuse shading and non-diffusing residual; 4 steps by default.
- **Good at:** Small, includes roughness and metallic, fast.
- **Weak at:** RAIL++-M use restrictions; estimates are ambiguous under unknown lighting.
- **What people say:** Appearance v1.1 has ~50k downloads; used under StableGen's PBR toggle.
- **Links:** [Hugging Face](https://huggingface.co/prs-eth/marigold-iid-appearance-v1-1) · [Repo](https://github.com/prs-eth/Marigold)
- **Discussion:** [1](https://github.com/sakalond/StableGen/issues/79)
- **Popularity:** 3,268 GitHub stars · 3 Hugging Face likes · 49,403 recent downloads · licence on record: openrail++

### Marigold V2 (depth / normals / albedo)

**neural-model** · by Huawei Bayer Lab · built on Qwen-Image-Edit-2509 (20B class) params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 (base keeps Qwen's licence) · released 2026-09 · active

- **What it does:** Diffusion-transformer 'Marigold' that predicts depth, camera-space normals and linear albedo (not roughness/metal) from a single image; official needs about 17 GB at 1024², community NF4 and Comfy repacks exist.
- **Good at:** Clean albedo and normals, ComfyUI workflow templates, Apache weights.
- **Weak at:** Heavy; no roughness/metal; depth is affine-invariant.
- **What people say:** StableGen uses Marigold for PBR; the Comfy-Org repack has ~70k monthly downloads.
- **Links:** [Hugging Face](https://huggingface.co/huawei-bayerlab/marigold-v2-0) · [Home](https://huggingface.co/Comfy-Org/marigold-v2-0)
- **Family** (as declared on Hugging Face): adapter on [Qwen-Image-Edit-2509 (Q8_0 GGUF)](../generation-image-3d-animation/image-editing-and-inpainting.md#qwen-image-edit-2509-q8_0-gguf)
- **Discussion:** [1](https://github.com/sakalond/StableGen/issues/79)
- **Popularity:** 133 Hugging Face likes · 70,063 recent downloads · licence on record: apache-2.0

### Marigold V2 roughness adapter (test)

**neural-model** · by lefze · LoRA r128 on Qwen-Image-Edit-2511 params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** Experimental roughness head for Marigold V2 trained 10.5k steps at 512 px; used in a Substance Designer plugin.
- **Good at:** Fills the roughness gap in Marigold V2.
- **Weak at:** Test checkpoint, no benchmarks, needs Marigold inference code.
- **Research note (no link, unverified):** ~40 downloads.
- **Links:** [Hugging Face](https://huggingface.co/lefze/Marigold-V2-roughness-test)
- **Family** (as declared on Hugging Face): adapter on [Qwen-Image-Edit 2509 / 2511](../generation-image-3d-animation/subject-driven-and-multi-reference-image-generation-uno-uso-dreamo.md#qwen-image-edit-2509--2511)
- **Popularity:** 43 recent downloads · licence on record: apache-2.0

### Material Maker

**tool-app** · by Rodolphe Suescun (RodZill4) · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT (free on itch.io and Steam) · released unknown · active

- **What it does:** Godot-based node-graph procedural material authoring and 3D painting with exports of PBR maps; no AI but fully tileable and deterministic.
- **Good at:** Production-ready, tileable, resolution-independent PBR.
- **Weak at:** Authoring effort; no photo input.
- **What people say:** Practitioners call Material Maker the standout free PBR material tool and say it is easier to use than Substance Designer. Its limits are the lack of Substance Painter integration and a full painting app. One user reported the font is too small on 4K screens.
- **Links:** [Repo](https://github.com/RodZill4/material-maker)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44663316) · [2](https://news.ycombinator.com/item?id=36614669) · [3](https://news.ycombinator.com/item?id=35958907) · [4](https://github.com/RodZill4/material-maker/issues/82)
- **Popularity:** 6,369 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=36626185)

### PBR-aware upscalers (e.g. 4x-PBRify)

**neural-model** · by community on Real-ESRGAN-style nets · <100M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: varies per model · released 2023 · maintained

- **What it does:** ESRGAN-family models trained to upscale game textures and normal maps; CHORD's own pipeline ends with a 2-4x map upscaler.
- **Good at:** Lifts 1024 px AI materials to 2K-4K.
- **Weak at:** Can accumulate errors across maps (per Ubisoft).
- **Research note (no link, unverified):** A few tiny GGUF/PTH repos are on the Hub.
- **Links:** [Hugging Face](https://huggingface.co/f13d/4x-pbrify-rplksrd-v3-fp16.gguf)
- **Popularity:** 71 recent downloads · licence on record: cc0-1.0

### Spellcast3D Marigold albedo (Qwen-Image 2.1)

**neural-model** · by IgorAherne · LoRA 684 MB + VAE 518 MB params · needs about 9 GB of memory (estimate) · runs on nvidia · licence: Qwen Research License (non-commercial) · released 2026-11 · active

- **What it does:** Albedo/de-lighting LoRA on Qwen-Image 2.1 Turbo for AI-painted views of 3D props.
- **Good at:** Cleaner albedo than Marigold V2 by its own tests.
- **Weak at:** Dark glossy metals come out too light, needs masks, non-commercial.
- **Research note (no link, unverified):** ~3.5k downloads.
- **Links:** [Hugging Face](https://huggingface.co/IgorAherne/spellcast3d-marigold-albedo-qwen-image-2.1)
- **Family** (as declared on Hugging Face): adapter on [Qwen-Image 2.1 Turbo](../generation-image-3d-animation/text-to-image-general.md#qwen-image-21-turbo)
- **Popularity:** 1 Hugging Face likes · 4,165 recent downloads · licence on record: other

### AwesomeBump

**classical-method** · by Krzysztof Kolasinski · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd · licence: GPL-3.0 · released unknown · stale

- **What it does:** Qt/OpenGL texture-to-normal/AO/height tool.
- **Good at:** Offline material prep.
- **Weak at:** Last push 2023.
- **Research note (no link, unverified):** Older reference tool.
- **Links:** [Repo](https://github.com/kmkolasinski/AwesomeBump)
- **Popularity:** 1,785 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “AwesomeBump is a free and open source program written using Qt library designed to generate normal, height, specular or ambient occlusion, metallic, roughness textures from a single image.” [source](https://github.com/kmkolasinski/AwesomeBump)
- **Discussions that name it:** [1](https://github.com/kmkolasinski/AwesomeBump/issues/28) · [2](https://github.com/kmkolasinski/AwesomeBump/issues/75) · [3](https://github.com/kmkolasinski/AwesomeBump/issues/131) · [4](https://github.com/kmkolasinski/AwesomeBump/issues/57)

### Materialize

**classical-method** · by Bounding Box Software · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd · licence: GPL-3.0 · released unknown · stale

- **What it does:** Unity-built free tool that converts photos into height, normal, metallic, smoothness and AO maps using image-processing filters.
- **Good at:** Free, artist-friendly, offline.
- **Weak at:** Last repo push 2024; heuristic maps.
- **Research note (no link, unverified):** ~1.8k stars; still recommended for quick maps.
- **Links:** [Repo](https://github.com/BoundingBoxSoftware/Materialize)
- **Popularity:** 1,842 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/BoundingBoxSoftware/Materialize/issues/7) · [2](https://github.com/BoundingBoxSoftware/Materialize/issues/23)

### MatFuse

**neural-model** · by Giuseppe Vecchio (gvecchio) · 0.4B params · needs about 3 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2024-06 · stale

- **What it does:** Diffusion model for tileable svBRDFs that takes any mix of text, reference image, sketch and colour palette to output diffuse, normal, roughness and specular.
- **Good at:** Multi-modal control, MIT.
- **Weak at:** Specular rather than metallic workflow; old.
- **Research note (no link, unverified):** Small following.
- **Links:** [Hugging Face](https://huggingface.co/gvecchio/MatFuse)
- **Popularity:** 8 Hugging Face likes · 78 recent downloads · licence on record: mit

### RGB<->X (rgb-to-x)

**neural-model** · by Zheng Zeng et al. · 0.9B params · needs about 5 GB of memory (estimate) · runs on nvidia · licence: see GitHub (no SPDX identified) · released 2024-10 · stale

- **What it does:** Diffusion model that decomposes a photo into albedo, normal, roughness, metallic and irradiance and can render back; the Hub card is empty.
- **Good at:** Early all-in-one inverse rendering.
- **Weak at:** Documentation is missing on the Hub.
- **Research note (no link, unverified):** ~6k monthly downloads.
- **Links:** [Hugging Face](https://huggingface.co/zheng95z/rgb-to-x) · [Repo](https://github.com/zheng95z/rgbx)
- **Popularity:** 533 GitHub stars · 12 Hugging Face likes · 5,919 recent downloads

### StableMaterials

**neural-model** · by Giuseppe Vecchio (gvecchio) · 0.9B params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: OpenRAIL · released 2024-06 · stale

- **What it does:** Text- or image-conditioned diffusion model that outputs 512 px tileable basecolor, normal, height, roughness and metallic; 4-step LCM variant.
- **Good at:** Tileable PBR sets straight from text.
- **Weak at:** 512 px, refiner not released, incorrect reflectance on some materials.
- **Research note (no link, unverified):** ~37 likes; modest downloads.
- **Links:** [Hugging Face](https://huggingface.co/gvecchio/StableMaterials)
- **Popularity:** 37 Hugging Face likes · 922 recent downloads · licence on record: openrail
- **How it works, from the project's page** (picked by a model, not rewritten): “StableMaterials is a diffusion-based model designed for generating photorealistic physical-based rendering (PBR) materials.” “This model integrates semi-supervised learning with Latent Diffusion Models (LDMs) to produce high-resolution, tileable material maps from text or image prompts.” “The base model generates low-resolution (512x512) material maps using a compression VAE (Variational Autoencoder) followed by a latent diffusion process.” [source](https://huggingface.co/gvecchio/StableMaterials)
- **When to use it, from the project's page** (picked by a model, not rewritten): “StableMaterials is designed for generating high-quality, realistic PBR materials for applications in computer graphics, such as video game development, architectural visualization, and digital content creation.” [source](https://huggingface.co/gvecchio/StableMaterials)

### StableNormal

**neural-model** · by Stable-X / CUHK · SD-based params · needs about 5 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-06 · stale

- **What it does:** Diffusion normal estimator tuned for sharp, low-variance single-step-style normals.
- **Good at:** Sharper normals than Marigold v1.
- **Weak at:** Hub card is empty; stale.
- **Research note (no link, unverified):** ~1.3k downloads.
- **Links:** [Hugging Face](https://huggingface.co/Stable-X/stable-normal-v0-1) · [Repo](https://github.com/Stable-X/StableNormal)
- **Popularity:** 791 GitHub stars · 8 Hugging Face likes · 1,253 recent downloads · licence on record: apache-2.0

## Where to watch

- prs-eth/Marigold and huawei-bayerlab
- Ubisoft La Forge
- gvecchio (MatSynth, StableMaterials, MatFuse)
- StableGen releases
- Comfy-Org repacks
- Substance-style plugins on GitHub
