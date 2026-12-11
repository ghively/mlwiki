# Layer decomposition and transparent RGBA generation (LayerDiffuse, Qwen-Image RGBA, See-through image-to-PSD)

*Family: [Generation: image, 3D & animation](README.md) · 7 entries · maturity: early · researched 2026-12-02*

Models that produce images with a real alpha channel, or split a flat image into editable transparent layers (foreground, background, parts) for Photoshop-style editing.

**Uses:** Generate stickers, game assets and icons on transparent backgrounds; Split a flat illustration into editable PSD-like layers; Separate an anime character into body-part layers for Live2D-style rigging; Decompose graphic designs into text and shape layers

## State of play

LayerDiffuse (2024) established transparent generation on SDXL/SD1.5 through a latent transparency encoding and remains the reference, though its Forge extension is stale. Qwen-Image-Layered (2025-12) decomposes an image into variable RGBA layers with a 20B model that fits 16 GB only with 4-bit quantization and offload. See-through (2026) is a smaller SDXL-based pipeline that splits anime characters into body-part layers. Community RGBA VAE plus LoRA kits are appearing for newer base models (Anima-RGBA). Open problems: layer ordering and consistency, speed, memory, and hair or semi-transparent edges.

## What's still missing

No small, permissively licensed text-to-RGBA model for FLUX-class or Z-Image-class bases; a Qwen-Image-2.1 RGBA port exists only as a 25 GB+ Apple Core AI bundle (non-commercial).

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Anima-RGBA (RGBA VAE plus LoRA)](#anima-rgba-rgba-vae-plus-lora) | neural-model | ? | ? | nvidia | Apache-2.0 for these files; the Anima base model is under a non-commercial licence | active |
| [diffuser_layerdiffuse (diffusers port)](#diffuser_layerdiffuse-diffusers-port) | library | 8 GB | ≤16 GB | nvidia | MIT (port; weights follow the original licence) | maintained |
| [Qwen-Image-Layered](#qwen-image-layered) | neural-model | 14 GB | ≤16 GB | nvidia, apple | Apache-2.0 | maintained |
| [Qwen-Image-Layered (Q8-class)](#qwen-image-layered-q8-class) | neural-model | 22 GB | 32 GB class | nvidia, apple | Apache-2.0 | active |
| [See-through (LayerDiff 3D + Marigold depth)](#see-through-layerdiff-3d--marigold-depth) | neural-model | 6 GB | ≤16 GB | nvidia | Apache-2.0 code; weights Apache-2.0 for the authors' parts but inherit OpenRAIL++ / OpenRAIL-M restrictions | active |
| [LayerD](#layerd) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | stale |
| [LayerDiffuse](#layerdiffuse) | neural-model | 8 GB | ≤16 GB | nvidia, amd, apple | Apache-2.0 code; CreativeML OpenRAIL weights | stale |

## Entries

### Anima-RGBA (RGBA VAE plus LoRA)

**neural-model** · by localai0301 (community) · 508 MB VAE plus 184 MB LoRA params · memory need unknown · runs on nvidia · licence: Apache-2.0 for these files; the Anima base model is under a non-commercial licence · released 2026-11 · active

- **What it does:** A four-channel version of the Qwen-Image VAE plus a LoRA that makes the Anima anime model decode transparent images, used in ComfyUI with no custom nodes.
- **Good at:** Drop-in alpha output for an existing Anima workflow.
- **Weak at:** Only for Anima; stray semi-transparent pixels at high LoRA strength.
- **Research note (no link, unverified):** Thousands of downloads in its first weeks, showing demand for RGBA on newer bases.
- **Links:** [Hugging Face](https://huggingface.co/localai0301/Anima-RGBA)
- **Family** (as declared on Hugging Face): adapter on [Anima (CircleStone Labs x Comfy Org)](../ecosystems-hubs-catalogs/civitai.md#anima-circlestone-labs-x-comfy-org)
- **Popularity:** 72 Hugging Face likes · 6,014 recent downloads · licence on record: apache-2.0

### diffuser_layerdiffuse (diffusers port)

**library** · by rootonchair · same weights as LayerDiffuse params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: MIT (port; weights follow the original licence) · released 2024-05 · maintained

- **What it does:** A port of LayerDiffuse to the Hugging Face diffusers pipeline so it can be used from Python scripts without WebUI code.
- **Good at:** Scriptable transparent generation.
- **Weak at:** Small community project; limited maintenance and docs.
- **Research note (no link, unverified):** Used by ComfyUI nodes and tutorials.
- **Links:** [Hugging Face](https://huggingface.co/rootonchair/diffuser_layerdiffuse)
- **Popularity:** 6 Hugging Face likes · 781 recent downloads · licence on record: mit

### Qwen-Image-Layered

**neural-model** · by Qwen (Alibaba) · 20.4B params · needs about 14 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2025-12 · maintained

- **What it does:** Decomposes a single image into a stack of RGBA layers with a diffusion transformer, so each layer can be edited, moved or recoloured independently.
- **Good at:** Variable number of layers for general images, including posters and product shots.
- **Weak at:** Large and slow: Q4_0 GGUF is 11.9 GB before the text encoder; users report out-of-memory on 16 GB cards and backgrounds not separating from products.
- **What people say:** On the model page one user ran NF4 on a 24 GB card and found it slow, while another reported sageattention plus triton letting bf16 run on about 10 GB VRAM with 64 GB RAM at several seconds per step. Issues ask for MLX support, training scripts and how to recombine layers.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen-Image-Layered) · [Repo](https://github.com/QwenLM/Qwen-Image-Layered)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen-Image (original / 2512)](../generation-image-3d-animation/text-to-image-general.md#qwen-image-original--2512)
- **Discussion:** [1](https://huggingface.co/Qwen/Qwen-Image-Layered/discussions/8) · [2](https://github.com/QwenLM/Qwen-Image-Layered/issues/8) · [3](https://github.com/QwenLM/Qwen-Image-Layered/issues/29)
- **Popularity:** 2,219 GitHub stars · 1,185 Hugging Face likes · 122,358 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “We are excited to introduce Qwen-Image-Layered, a model capable of decomposing an image into multiple RGBA layers.” [source](https://huggingface.co/Qwen/Qwen-Image-Layered)
- **Discussions that name it:** [1](https://github.com/QwenLM/Qwen-Image-Layered/issues/7) · [2](https://news.ycombinator.com/item?id=46367440)

### Qwen-Image-Layered (Q8-class)

**neural-model** · by Alibaba Qwen · 20B params · needs about 22 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2025-12 · active

- **What it does:** Decomposes an image into multiple RGBA layers for layer-wise editing; 20.4B params, Q8 footprint inferred from Qwen-Image GGUF sizes.
- **Good at:** Layered, independently editable outputs.
- **Weak at:** Large; GGUF builds not verified here.
- **What people say:** Commenters mainly describe it as a tool for splitting one image into transparent RGBA layers for editing. One comment links a product built on it.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen-Image-Layered)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen-Image (original / 2512)](../generation-image-3d-animation/text-to-image-general.md#qwen-image-original--2512)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47177583) · [2](https://news.ycombinator.com/item?id=46367440)
- **Popularity:** 1,185 Hugging Face likes · 122,358 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49786869)

### See-through (LayerDiff 3D + Marigold depth)

**neural-model** · by shitagaki-lab (layerdifforg) · 4.1B (LayerDiff 3D) plus a depth model params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 code; weights Apache-2.0 for the authors' parts but inherit OpenRAIL++ / OpenRAIL-M restrictions · released 2026-03 · active

- **What it does:** Single-image layer decomposition for anime characters: generates transparent body-part layers (hair, face, clothes) and a depth ordering that can be assembled into a layered PSD for Live2D-style work.
- **Good at:** Character illustrations to rig-ready layers; NF4 versions total about 3.8 GB plus 1.9 GB for depth, and a ComfyUI port exists.
- **Weak at:** Anime characters only; depth-based layer ordering can break (a NaN-depth sorting bug was reported); built on SDXL-era models.
- **What people say:** Over 6,000 GitHub stars for a young repo. Users ask for an image-to-Live2D flow on newer bases like Flux 2 and Z-Image and have already built a ComfyUI integration.
- **Links:** [Hugging Face](https://huggingface.co/layerdifforg/seethroughv0.0.2_layerdiff3d) · [Repo](https://github.com/shitagaki-lab/see-through)
- **Family** (as declared on Hugging Face): fine-tuned from [cagliostrolab/animagine-xl-4.0](https://huggingface.co/cagliostrolab/animagine-xl-4.0)
- **Discussion:** [1](https://github.com/shitagaki-lab/see-through/issues/8) · [2](https://github.com/shitagaki-lab/see-through/issues/1) · [3](https://github.com/shitagaki-lab/see-through/issues/25)
- **Popularity:** 6,040 GitHub stars · 36 Hugging Face likes · 40,430 recent downloads · licence on record: openrail++
- **Discussions that name it:** [1](https://github.com/shitagaki-lab/see-through/pull/4) · [2](https://github.com/shitagaki-lab/see-through/pull/33)

### LayerD

**neural-model** · by CyberAgent AI Lab · 0.22B matting module (BiRefNet-based) plus pipeline params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2025-09 · stale

- **What it does:** Decomposes raster graphic designs (posters, banners) into layers by repeatedly peeling off the top layer with matting and inpainting.
- **Good at:** Flat graphic designs with text and shapes; light enough for modest GPUs.
- **Weak at:** Not for photos; repo archived in 2026.
- **Research note (no link, unverified):** Appeared at ICCV 2025; there is little community discussion beyond the paper.
- **Links:** [Hugging Face](https://huggingface.co/cyberagent/layerd-birefnet) · [Repo](https://github.com/CyberAgentAILab/LayerD) · [Paper](https://arxiv.org/abs/2509.25134)
- **Popularity:** 146 GitHub stars · 8 Hugging Face likes · 4,165 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40563726) · [2](https://news.ycombinator.com/item?id=42001207)

### LayerDiffuse

**neural-model** · by Lvmin Zhang (lllyasviel) · LoRA plus transparent VAE on SDXL/SD1.5 params · needs about 8 GB of memory (estimate) · runs on nvidia, amd, apple · licence: Apache-2.0 code; CreativeML OpenRAIL weights · released 2024-02 · stale

- **What it does:** Latent transparency: adds an alpha-aware encoding so SDXL or SD1.5 can generate a transparent foreground, a background for a foreground, or a foreground for a background.
- **Good at:** Clean transparent PNGs including semi-transparent glass and hair on SDXL.
- **Weak at:** No FLUX or newer base support; Forge extension needs old WebUI code and had install issues.
- **What people say:** Issues show users asking for SD1.5 support, hitting 'ldm_patched' import errors in A1111, and getting only a grey-background result instead of the transparent one.
- **Links:** [Hugging Face](https://huggingface.co/lllyasviel/LayerDiffuse_Diffusers) · [Repo](https://github.com/lllyasviel/LayerDiffuse)
- **Discussion:** [1](https://github.com/lllyasviel/sd-forge-layerdiffuse/issues/18) · [2](https://github.com/lllyasviel/sd-forge-layerdiffuse/issues/5) · [3](https://github.com/lllyasviel/sd-forge-layerdiffuse/issues/45)
- **Popularity:** 2,224 GitHub stars · 22 Hugging Face likes · licence on record: openrail
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=39602768) · [2](https://github.com/lllyasviel/LayerDiffuse/issues/12) · [3](https://github.com/lllyasviel/LayerDiffuse/issues/32) · [4](https://github.com/lllyasviel/LayerDiffuse/issues/27)

## Where to watch

- github.com/QwenLM/Qwen-Image-Layered
- github.com/shitagaki-lab/see-through
- huggingface.co/lllyasviel
- r/StableDiffusion
- r/comfyui
