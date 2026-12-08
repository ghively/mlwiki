# Scene texturing / projection

*Family: [Generation: image, 3D & animation](README.md) · 8 entries · maturity: moving-fast · researched 2026-12-02*

Paints textures onto an existing 3D mesh or whole scene by rendering depth/normal views, generating images with a diffusion model and projecting them back onto UVs.

**Uses:** Texturing meshes and scenes in Blender; AI-generated game props with PBR; Retexturing or restyling environments; Multi-view consistent textures for generated meshes

## State of play

StableGen (GPL-3.0 Blender add-on, ~1.8k stars) is now the practical open tool: it renders guidance from scene cameras, sends them to a ComfyUI server (local or LAN), projects results with inpaint-based Masked Edit, and bakes PBR through Marigold or StableDelight; it textures with SDXL (about 8 GB) or Qwen Image (16 GB+), and flags Qwen 2.1, Bria FIBO 2.0 and TRELLIS.2's DINOv3 as non-commercial. A user requested FLUX.2 klein support as 'the best for texture projection' and the maintainer worried about FLUX licensing; Dream Textures (8.3k stars, SD-based) is the older Blender route with a known multi-view blending weakness. Academic multi-view methods (UltraTex on FLUX.2 klein 9B, MV-Adapter on SD2.1 or SDXL) are available but gated or limited, while the strongest mesh-texturing models (Hunyuan3D-Paint 2.1, about 21 GB; TRELLIS.2, 24 GB) exceed 16 GB and Hunyuan's licence excludes the EU, UK and South Korea. Seams between views, lighting baked into albedo and back-face coverage are the recurring failures.

## What's still missing

The best mesh-texturing models (Hunyuan3D-Paint 2.1 ~21 GB, TRELLIS.2 24 GB) do not fit 16 GB even quantised in the sources read, and Hunyuan's licence excludes EU/UK/South Korea; there is no permissively licensed, small, multi-view PBR texturer.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Apply Texture LoRA (Qwen-Image-Edit 2509)](#apply-texture-lora-qwen-image-edit-2509) | neural-model | 12 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [ComfyUI-3D-Pack](#comfyui-3d-pack) | tool-app | 8 GB | ≤16 GB | nvidia | MIT | maintained |
| [Dream Textures](#dream-textures) | tool-app | 6 GB | ≤16 GB | nvidia, apple | GPL-3.0 | maintained |
| [Manual camera-projection texturing (Blender / Substance-style)](#manual-camera-projection-texturing-blender--substance-style) | classical-method | <1 MB | ≤16 GB | cpu, nvidia, amd, apple | n/a | maintained |
| [MV-Adapter](#mv-adapter) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [StableGen](#stablegen) | tool-app | 8 GB | ≤16 GB | nvidia, apple | GPL-3.0 (add-on); models keep their licences | active |
| [UltraTex (FLUX.2 klein 9B LoRAs)](#ultratex-flux2-klein-9b-loras) | neural-model | 12 GB | ≤16 GB | nvidia | FLUX Non-Commercial License | active |
| [TEXTure / Text2Tex](#texture--text2tex) | neural-model | 6 GB | ≤16 GB | nvidia | MIT (TEXTure); research (Text2Tex) | stale |

## Entries

### Apply Texture LoRA (Qwen-Image-Edit 2509)

**neural-model** · by tarn59 · LoRA params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-11 · maintained

- **What it does:** LoRA that applies a described texture to an object, building or sprite in an image ('Apply wood siding texture to building walls').
- **Good at:** Cheap material swaps on 2D views before projection.
- **Weak at:** Fixed prompt format.
- **Research note (no link, unverified):** ~86 likes.
- **Links:** [Hugging Face](https://huggingface.co/tarn59/apply_texture_qwen_image_edit_2509)
- **Family** (as declared on Hugging Face): adapter on [Qwen-Image-Edit-2509 (Q8_0 GGUF)](../generation-image-3d-animation/image-editing-and-inpainting.md#qwen-image-edit-2509-q8_0-gguf)
- **Popularity:** 86 Hugging Face likes · 1,082 recent downloads · licence on record: apache-2.0

### ComfyUI-3D-Pack

**tool-app** · by MrForExample · needs about 8 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2024 · maintained

- **What it does:** ComfyUI node suite for 3D inputs (meshes and UV textures) with multi-view and texture projection nodes.
- **Good at:** Glue for texture workflows inside ComfyUI.
- **Weak at:** Dependency fragility.
- **What people say:** Installs are the recurring complaint: users hit pytorch3d build and version mismatches (including with torch 2.9.1), DLL load failures, embedded Python environment errors, and breakage after an update to torch 2.4. One practitioner noted the meshes it generates are not very clean and suggested cleaning them up in MeshLab.
- **Links:** [Repo](https://github.com/MrForExample/ComfyUI-3D-Pack)
- **Discussion:** [1](https://github.com/MrForExample/ComfyUI-3D-Pack/issues/487) · [2](https://github.com/MrForExample/ComfyUI-3D-Pack/issues/547) · [3](https://github.com/MrForExample/ComfyUI-3D-Pack/issues/151) · [4](https://github.com/MrForExample/ComfyUI-3D-Pack/issues/61) · [5](https://github.com/MrForExample/ComfyUI-3D-Pack/issues/502) · [6](https://github.com/MrForExample/ComfyUI-3D-Pack/issues/306)
- **Popularity:** 3,933 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41880867) · [2](https://news.ycombinator.com/item?id=41871202)

### Dream Textures

**tool-app** · by Carson Katri · SD-based params · needs about 6 GB of memory (estimate) · runs on nvidia, apple · licence: GPL-3.0 · released 2022 · maintained

- **What it does:** Blender add-on with depth-to-image texture projection onto models and scenes, inpainting, outpainting and 4x upscale on local Stable Diffusion.
- **Good at:** Simple projection, no ComfyUI needed.
- **Weak at:** Projection does not continue well across several viewing angles; SD-era models.
- **What people say:** Feature thread: 'great for assets that will only be seen from one angle, and kinda bad for assets that will be seen from many angles'.
- **Links:** [Repo](https://github.com/carson-katri/dream-textures)
- **Discussion:** [1](https://github.com/carson-katri/dream-textures/issues/446)
- **Popularity:** 8,284 GitHub stars · licence on record: GPL-3.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Outpaint to increase the size of an image by extending it in any direction.” [source](https://github.com/carson-katri/dream-textures)
- **Discussions that name it:** [1](https://github.com/carson-katri/dream-textures/issues/34) · [2](https://github.com/carson-katri/dream-textures/issues/422) · [3](https://github.com/carson-katri/dream-textures/issues/126) · [4](https://news.ycombinator.com/item?id=35002250)

### Manual camera-projection texturing (Blender / Substance-style)

**classical-method** · by n/a · needs about <1 MB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: n/a · released unknown · maintained

- **What it does:** Classic artist workflow: project a photo or painted image through a camera onto UVs, fix seams with clone/inpaint; the baseline AI tools try to automate.
- **Good at:** Predictable and controllable.
- **Weak at:** Slow manual work.
- **What people say:** Dream Textures users describe projection as a good start and ask for triplanar blending.
- **Discussion:** [1](https://github.com/carson-katri/dream-textures/issues/446)

### MV-Adapter

**neural-model** · by VAST-AI Research · SDXL or SD2.1 adapter params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-12 · maintained

- **What it does:** Multi-view consistent image generation adapter with a full text/image-to-texture pipeline; the SD2.1 geometry variant needs under 10 GB.
- **Good at:** Apache multi-view texturing with geometry guidance.
- **Weak at:** SDXL variant needs more memory; 768 px.
- **What people say:** One user reports very good results training the adapter on SDXL, though another found convergence slow when porting the training code to SD2.1. Users also hit practical snags: the Textured GLB output in the Gradio demo failed, with no released code for converting multi-view images to a texture map. Others reported a stall in the UV atlas step, a ComfyUI node that ignored manually downloaded model files, and a limitation to horizontal views with no top view. One user also asked about stacking multiple LoRAs as in SDXL pipelines.
- **Links:** [Repo](https://github.com/huanngzh/MV-Adapter)
- **Discussion:** [1](https://github.com/huanngzh/MV-Adapter/issues/36) · [2](https://github.com/huanngzh/MV-Adapter/issues/33) · [3](https://github.com/huanngzh/MV-Adapter/issues/40) · [4](https://github.com/huanngzh/MV-Adapter/issues/49) · [5](https://github.com/huanngzh/MV-Adapter/issues/68) · [6](https://github.com/huanngzh/MV-Adapter/issues/43)
- **Popularity:** 1,304 GitHub stars · licence on record: Apache-2.0

### StableGen

**tool-app** · by sakalond · n/a (uses SDXL / Qwen Image / klein via ComfyUI) params · needs about 8 GB of memory (estimate) · runs on nvidia, apple · licence: GPL-3.0 (add-on); models keep their licences · released 2025 · active

- **What it does:** Blender 4.2-4.5/5.1+ add-on that textures meshes and whole scenes from a prompt via ComfyUI, with Masked Edit repaint, Marigold/StableDelight PBR, TRELLIS.2 mesh generation, SkinTokens rigging and glTF/FBX/3MF export.
- **Good at:** Whole-scene projection with seam inpaint, PBR toggle, 8 GB SDXL path, Blender-native workflow.
- **Weak at:** NVIDIA preferred, Blender 5.0 unsupported, FLUX.2 klein not (yet) supported, Qwen 2.1 non-commercial, install friction in WSL.
- **What people say:** A user wants klein support because 'I think it's the best for texture projection'; the maintainer is 'not too fond of FLUX because of their proprietary licensing'. The most-commented issue is a WSL networking error to ComfyUI.
- **Links:** [Repo](https://github.com/sakalond/StableGen)
- **Discussion:** [1](https://github.com/sakalond/StableGen/issues/79)
- **Popularity:** 1,797 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “StableGen is a Blender add-on that textures meshes and whole scenes with diffusion models, and generates new meshes from a prompt or an image.” [source](https://github.com/sakalond/StableGen)
- **Discussions that name it:** [1](https://github.com/sakalond/StableGen/issues/2) · [2](https://github.com/sakalond/StableGen/issues/105) · [3](https://github.com/sakalond/StableGen/issues/30) · [4](https://github.com/sakalond/StableGen/issues/42)

### UltraTex (FLUX.2 klein 9B LoRAs)

**neural-model** · by Yibo Zhang et al. · klein 9B + LoRAs params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: FLUX Non-Commercial License · released 2026-11 · active

- **What it does:** Cascaded multi-view method that textures a mesh from one reference image, predicting albedo and shading normals first, then metallic-roughness with a VLM adapter; Comfy-Org repack has albedo and MR LoRAs.
- **Good at:** Physically-aware PBR channels per view.
- **Weak at:** Non-commercial; metallic-roughness is the hard part; normals not exposed in the Comfy pack.
- **Research note (no link, unverified):** Comfy-Org repack passed 100k downloads quickly; no first-hand threads read.
- **Links:** [Hugging Face](https://huggingface.co/Comfy-Org/UltraTex) · [Paper](https://arxiv.org/abs/2611.24941)
- **Family** (as declared on Hugging Face): fine-tuned from [FLUX.2 klein 9B](../generation-image-3d-animation/text-to-image-general.md#flux2-klein-9b)
- **Popularity:** 29 Hugging Face likes · 110,130 recent downloads · licence on record: other

### TEXTure / Text2Tex

**neural-model** · by TEXTurePaper; Daveredrum · SD1.x depth params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: MIT (TEXTure); research (Text2Tex) · released 2023 · stale

- **What it does:** Early text-guided mesh texturing by painting from views with depth-conditioned SD; the ancestors of today's tools.
- **Good at:** Reference implementation.
- **Weak at:** Seams, old models, unmaintained since 2023-24.
- **Research note (no link, unverified):** Cited as the baseline in newer papers.
- **Links:** [Repo](https://github.com/TEXTurePaper/TEXTurePaper)
- **Popularity:** 801 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/TEXTurePaper/TEXTurePaper/issues/8) · [2](https://github.com/TEXTurePaper/TEXTurePaper/issues/34) · [3](https://github.com/TEXTurePaper/TEXTurePaper/issues/33) · [4](https://github.com/TEXTurePaper/TEXTurePaper/issues/42)

## Where to watch

- sakalond/StableGen releases and Discord
- carson-katri/dream-textures
- VAST-AI-Research
- Comfy-Org UltraTex and texture repacks
- r/blender and r/StableDiffusion
- arXiv cs.GR texture papers
