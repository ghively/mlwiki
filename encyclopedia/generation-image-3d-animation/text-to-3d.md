# Text-to-3D

*Family: [Generation: image, 3D & animation](README.md) · 22 entries · maturity: moving-fast · researched 2026-12-02*

Creates a 3D asset (mesh, point cloud or Gaussian splat) from a text prompt, either directly or by chaining a small image model into an image-to-3D model.

**Uses:** Game props and placeholder assets; Concept 3D from a sentence; Prompt-driven geometry with constraints; Robotics and AR scene objects

## State of play

The most productive local recipe is a two-step pipeline: draw the object with a small image model (FLUX.2 klein, Z-Image Turbo), cut out the background, then run an image-to-3D model such as TRELLIS.2, Pixal3D or Hunyuan3D; AssetFurnace, AstraForge and similar studios package exactly that. Direct text-conditioned 3D models still exist (TRELLIS text, LGM, Roblox Cube 3D, Arbor, LLaMA-Mesh) but are smaller and more limited. Recent change: constraint-controlled generation (Arbor) and mesh-as-text language models (LLaMA-Mesh GGUF) fit in 14-16 GB. Open problems: topology quality, watertightness, texture sharpness, and licences (several leading models carry regional or revenue limits). Two other routes now sit beside mesh generators: tiny code-writing models (a 4B Qwen3.5 fine-tune that writes Three.js scenes, 1.7B GLB exporters, a 0.5B Blender planner) that return editable programs rather than triangles, and fast 1-2B single-image models (Stable Fast 3D, SPAR3D) that fit about 6-7 GB. Larger 3D-native models were left out: Step1X-3D needs about 27 GB for geometry plus texture and MIDI-3D about 30 GB for textured scenes.

## What's still missing

No small model reliably makes clean-topology, watertight, well-textured meshes from text in one step; every strong result still goes through an image model and a 4B-class image-to-3D model that approaches or exceeds 16 GB unless quantized.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Arbor](#arbor) | neural-model | 14 GB | ≤16 GB | nvidia | Stability AI Community licence (free under US $1M annual revenue; enterprise licence above that) | active |
| [AssetFurnace (image-to-3dlab)](#assetfurnace-image-to-3dlab) | tool-app | ? | ? | apple, nvidia, amd | Apache-2.0 (app); records licences of every bundled asset | active |
| [AstraForge](#astraforge) | tool-app | 8 GB | ≤16 GB | nvidia, amd, apple | MIT for the archived 0.3.0 source; newer builds free for personal use, commercial licence US $9.49/month or $99/year | maintained |
| [Cube 3D v0.5](#cube-3d-v05) | neural-model | 16 GB | ≤16 GB | nvidia, apple | OpenRAIL | maintained |
| [DiffSplat](#diffsplat) | neural-model | 11.9 GB | ≤16 GB | nvidia | MIT | maintained |
| [Hunyuan3D-2 mini (text via image)](#hunyuan3d-2-mini-text-via-image) | neural-model | 6 GB | ≤16 GB | nvidia, apple, amd | Tencent Hunyuan Community Licence (custom; does not apply in the EU, UK and South Korea) | maintained |
| [Hunyuan3D-2.1 (shape stage)](#hunyuan3d-21-shape-stage) | neural-model | 10 GB | ≤16 GB | nvidia | Tencent Hunyuan 3D 2.1 Community Licence (custom; expressly does not apply in the EU, UK and South Korea; the licence text also treats distilled or synthetic-data derivatives as Model Derivatives) | maintained |
| [Inkling 2 Mini-3D-Coder](#inkling-2-mini-3d-coder) | neural-model | 15 GB | ≤16 GB | nvidia, apple, cpu | apache-2.0 | active |
| [Maris3D SLM Blender 0.5B](#maris3d-slm-blender-05b) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 (code and weights); files that import bpy are GPL-3.0-or-later | active |
| [Qwen3.5-4B-3D-Coder (CCORE)](#qwen35-4b-3d-coder-ccore) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, amd, apple, browser | Apache-2.0 | active |
| [Qwen3.5-4B-GLB-3D-Coder and Qwen3-1.7B-GLB-3D-Coder (CCORE)](#qwen35-4b-glb-3d-coder-and-qwen3-17b-glb-3d-coder-ccore) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Stable Fast 3D (SF3D)](#stable-fast-3d-sf3d) | neural-model | 6 GB | ≤16 GB | cpu, nvidia, apple | Stability AI Community Licence (free for research and for use under US $1M annual revenue; enterprise licence above that; HF repo is gated) | maintained |
| [Stable Point-Aware 3D (SPAR3D)](#stable-point-aware-3d-spar3d) | neural-model | 7 GB | ≤16 GB | cpu, nvidia, apple | Stability AI Community Licence (same revenue terms as SF3D; HF repo is gated) | maintained |
| [TRELLIS text (base / large / xlarge)](#trellis-text-base--large--xlarge) | neural-model | 16 GB | ≤16 GB | nvidia | MIT | maintained |
| [TRELLIS.2-4B](#trellis2-4b) | neural-model | 24 GB | 32 GB class | nvidia | MIT | active |
| [3DTopia-XL](#3dtopia-xl) | neural-model | 2.3 GB | ≤16 GB | nvidia | Apache-2.0 | stale |
| [GaussianDreamer and Kiss3DGen](#gaussiandreamer-and-kiss3dgen) | neural-model | ? | ? | nvidia | Apache-2.0 (GaussianDreamer) / MIT (Kiss3DGen) | stale |
| [ldm3d-4c](#ldm3d-4c) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | CreativeML OpenRAIL-M | stale |
| [LGM (Large Multi-View Gaussian Model)](#lgm-large-multi-view-gaussian-model) | neural-model | 10 GB | ≤16 GB | nvidia | MIT | stale |
| [LLaMA-Mesh (GGUF builds)](#llama-mesh-gguf-builds) | neural-model | 6 GB | ≤16 GB | cpu, nvidia, apple, amd | Llama 3.1 Community Licence | stale |
| [Shap-E](#shap-e) | neural-model | 4 GB | ≤16 GB | nvidia, cpu, apple | MIT | superseded |
| [threestudio](#threestudio) | library | ? | ? | nvidia | Apache-2.0 | stale |

## Entries

### Arbor

**neural-model** · by Stability AI · adapters on frozen TRELLIS text xlarge (about 4 GB weights) params · needs about 14 GB of memory (estimate) · runs on nvidia · licence: Stability AI Community licence (free under US $1M annual revenue; enterprise licence above that) · released 2026-05 · active

- **What it does:** Text-to-3D that also accepts constraint meshes (hull, avoidance and touch regions with optional part labels) so the object fits given geometry; ships a Blender add-on.
- **Good at:** Controllable props that must fit a volume, avoid regions or touch targets; peaks at about 14 GB.
- **Weak at:** Needs a CUDA GPU with at least 16 GB; revenue-based licence; 25-55 s per object on an H200.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/StabilityLabs/arbor) · [Repo](https://github.com/Stability-AI/arbor) · [Home](https://arbor.jdihlmann.com/)
- **Family** (as declared on Hugging Face): fine-tuned from [TRELLIS text (base / large / xlarge)](../generation-image-3d-animation/text-to-3d.md#trellis-text-base--large--xlarge)
- **Popularity:** 113 GitHub stars · 38 Hugging Face likes · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “Arbor generates a 3D object from a text prompt and constraint meshes placed in 3D.” [source](https://huggingface.co/StabilityLabs/arbor)

### AssetFurnace (image-to-3dlab)

**tool-app** · by Bingeljell (community) · n/a (wraps Pixal3D, TRELLIS.2, Hunyuan3D, FLUX.2 klein, SkinTokens) params · memory need unknown · runs on apple, nvidia, amd · licence: Apache-2.0 (app); records licences of every bundled asset · released 2026-08 · active

- **What it does:** A local studio that turns a sentence or picture into a textured, rigged, animated game character: it draws the picture with FLUX.2 klein, picks a 3D engine, rigs with SkinTokens and exports to Unity, Roblox and others.
- **Good at:** Prompt-to-rigged-character in one app with licence provenance for every file; a 'klein Light' mode drops the image stage to about 5 GB.
- **Weak at:** Install problems on Windows and a Trellis.2 freeze on Mac appear among the most-commented issues.
- **What people say:** Over 1,300 stars within months; the issue tracker shows users hitting Windows installer failures and Mac freezes.
- **Links:** [Repo](https://github.com/Bingeljell/image-to-3dlab) · [Home](https://assetfurnace.com)
- **Discussion:** [1](https://github.com/Bingeljell/image-to-3dlab/issues/154) · [2](https://github.com/Bingeljell/image-to-3dlab/issues/192)
- **Popularity:** 1,343 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/Bingeljell/image-to-3dlab/issues/237) · [2](https://github.com/Bingeljell/image-to-3dlab/issues/36) · [3](https://github.com/Bingeljell/image-to-3dlab/issues/228)

### AstraForge

**tool-app** · by Snodrod (community) · needs about 8 GB of memory (estimate) · runs on nvidia, amd, apple · licence: MIT for the archived 0.3.0 source; newer builds free for personal use, commercial licence US $9.49/month or $99/year · released 2026-10 · maintained

- **What it does:** A local 3D asset studio: concept image or text prompt to game-ready geometry, rig, animation, effects, and Godot/Unity/Unreal/Bevy packages, with isometric sprite-sheet export.
- **Good at:** End-to-end game-asset workflow on an 8 GB NVIDIA or AMD card.
- **Weak at:** The repo is an archive; current versions are closed and licensed from the vendor site.
- **What people say:** Only one external PR (AMD ROCm support) so far.
- **Links:** [Repo](https://github.com/Snodrod/AstraForge)
- **Discussion:** [1](https://github.com/Snodrod/AstraForge/pull/1)
- **Popularity:** 69 GitHub stars · licence on record: MIT

### Cube 3D v0.5

**neural-model** · by Roblox · autoregressive shape tokenizer plus text-to-shape model (size not stated on the card) params · needs about 16 GB of memory (estimate) · runs on nvidia, apple · licence: OpenRAIL · released 2025-07 · maintained

- **What it does:** An autoregressive text-to-shape model with a shape tokenizer; v0.5 adds better multi-concept composition and bounding-box conditioning.
- **Good at:** Text-faithful geometry with box control; community ONNX and TensorRT exports appeared in 2026.
- **Weak at:** Recommends 16 GB (24 GB for fast inference); geometry only; the open code for box control was asked about in an issue.
- **What people say:** Active repo (1,300+ stars) with community PRs for MPS support and sampling options.
- **Links:** [Hugging Face](https://huggingface.co/Roblox/cube3d-v0.5) · [Repo](https://github.com/Roblox/cube) · [Paper](https://arxiv.org/abs/2503.15475)
- **Discussion:** [1](https://github.com/Roblox/cube/issues/60)
- **Popularity:** 1,357 GitHub stars · 28 Hugging Face likes · licence on record: openrail

### DiffSplat

**neural-model** · by chenguolin (research) · unknown (repurposes a 2D image diffusion model) params · needs about 11.9 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2025 · maintained

- **What it does:** Generates 3D Gaussian splats directly from text or images by repurposing an image diffusion model (ICLR 2025).
- **Good at:** Text-to-splat in one pass using a standard 2D diffusion backbone.
- **Weak at:** Research code; no packaged app.
- **Links:** [Repo](https://github.com/chenguolin/DiffSplat)
- **Popularity:** 556 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “DiffSplat is a generative framework to synthesize 3D Gaussian Splats from text prompts & single-view images in 1~2 seconds.” [source](https://github.com/chenguolin/DiffSplat)
- **Discussions that name it:** [1](https://github.com/chenguolin/DiffSplat/issues/8) · [2](https://github.com/chenguolin/DiffSplat/issues/6) · [3](https://github.com/chenguolin/DiffSplat/issues/14)

### Hunyuan3D-2 mini (text via image)

**neural-model** · by Tencent · shape DiT 3.8 GB fp16 (Tencent calls it the small model) params · needs about 6 GB of memory (estimate) · runs on nvidia, apple, amd · licence: Tencent Hunyuan Community Licence (custom; does not apply in the EU, UK and South Korea) · released 2025-03 · maintained

- **What it does:** A small, fast shape generator in the Hunyuan3D-2 family; text prompts go through a text-to-image step first, and a Turbo/FlashVDM variant makes shapes in about a second on a 4090.
- **Good at:** Fast, high-detail geometry in about 6 GB for shape-only; large ComfyUI/GGUF/MLX/ONNX ecosystem.
- **Weak at:** Texture generation needs much more memory (16 GB or more with texturing); licence restricts territories; meshes are very dense and hard to retopologize.
- **What people say:** A Hacker News commenter said Hunyuan3D v2 meshes are very face-rich and do not reduce well in current tools, while a skilled Blender user can make better meshes with far fewer vertices; an early GitHub issue complained released texture quality was far below the demo. Sibling checkpoints on the Hub include Hunyuan3D-2mv (multi-view input) and Hunyuan3D-Omni (control inputs such as pose or point cloud); Comfy-Org hosts repacked weights used by ComfyUI, which is where most local users meet it.
- **Links:** [Hugging Face](https://huggingface.co/tencent/Hunyuan3D-2mini) · [Repo](https://github.com/Tencent-Hunyuan/Hunyuan3D-2)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43419237) · [2](https://github.com/Tencent-Hunyuan/Hunyuan3D-2/issues/42)
- **Popularity:** 15,647 GitHub stars · 161 Hugging Face likes · 76,594 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://github.com/Tencent-Hunyuan/Hunyuan3D-2/issues/52) · [2](https://github.com/Tencent-Hunyuan/Hunyuan3D-2/issues/151) · [3](https://github.com/Tencent-Hunyuan/Hunyuan3D-2/issues/71)

### Hunyuan3D-2.1 (shape stage)

**neural-model** · by Tencent · DiT 7.4 GB fp16 params · needs about 10 GB of memory (estimate) · runs on nvidia · licence: Tencent Hunyuan 3D 2.1 Community Licence (custom; expressly does not apply in the EU, UK and South Korea; the licence text also treats distilled or synthetic-data derivatives as Model Derivatives) · released 2025-06 · maintained

- **What it does:** Image-to-3D with PBR textures; the shape stage needs about 10 GB, texture 21 GB, and 29 GB for both.
- **Good at:** Production-style PBR assets; shape-only mode fits a 12-16 GB card.
- **Weak at:** Full textured pipeline does not fit 16 GB; custom licence.
- **What people say:** Widely re-hosted (many mirrors) and wrapped in ComfyUI nodes; see the HN thread on the 2.0 release for general reception.
- **Links:** [Hugging Face](https://huggingface.co/tencent/Hunyuan3D-2.1) · [Repo](https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1)
- **Family** (as declared on Hugging Face): others here built on it: [Hunyuan3D-Part (P3-SAM and X-Part)](../generation-image-3d-animation/part-aware-and-artist-style-meshes.md#hunyuan3d-part-p3-sam-and-x-part)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43419237)
- **Popularity:** 4,617 GitHub stars · 1,422 Hugging Face likes · 146,235 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1/issues/12) · [2](https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1/issues/84)

### Inkling 2 Mini-3D-Coder

**neural-model** · by ccore · About 26B (LoRA fine-tune of Inkling 2 params · needs about 15 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: apache-2.0 · released 2026-11-29 · active

- **What it does:** Turns a text scene description into a standalone Three.js HTML file that can be opened in a browser and explored.
- **Good at:** Writing interactive Three.js scenes in one HTML file, often using fewer output tokens than the base model in the author's tests.
- **Weak at:** Early preview with a small set of tested scenes; the author reports some scenes still fail the browser check, and the model is large for a small-model encyclopedia.
- **What people say:** Users ask for a smaller quant for 12 GiB cards and for the LoRA adapter without the merge, and the author uploads both. One user asks about the training method for a similar Blender model and gets a reply asking how much RAM they have.
- **Links:** [Hugging Face](https://huggingface.co/ccore/Inkling-2-Mini-3D-Coder)
- **Discussion:** [1](https://huggingface.co/ccore/Inkling-2-Mini-3D-Coder/discussions/3) · [2](https://huggingface.co/ccore/Inkling-2-Mini-3D-Coder/discussions/4) · [3](https://huggingface.co/ccore/Inkling-2-Mini-3D-Coder/discussions/6)

### Maris3D SLM Blender 0.5B

**neural-model** · by slm4apps (community) · 0.5B (531 MB GGUF plus 23 MB adapter) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 (code and weights); files that import bpy are GPL-3.0-or-later · released 2026-11 · active

- **What it does:** A 0.5B model plus a Blender add-on that turns a plain sentence into an object plan (names, counts, materials, relations) which ordinary code turns into Blender tool calls; the model never writes coordinates.
- **Good at:** Furniture, buildings, vehicles and plants assembled offline in Blender from a sentence; also has an MCP server and Ollama/llama-server options.
- **Weak at:** Early: by its own numbers only about a quarter of 180 benchmark requests fully passed though most were usable; edits and geometry nodes are weakest; no lights or cameras from plain requests.
- **Research note (no link, unverified):** Notable for the design choice of keeping numbers out of the model, which makes a 0.5B model viable.
- **Links:** [Hugging Face](https://huggingface.co/slm4apps/Maris3D-Blender) · [Repo](https://github.com/slm4apps/maris3d)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-Coder-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct)
- **Popularity:** 1 GitHub stars · 11 Hugging Face likes · 2,034 recent downloads · licence on record: apache-2.0

### Qwen3.5-4B-3D-Coder (CCORE)

**neural-model** · by CCORE (independent; not an official Qwen release) · 4.5B (Q4_K_M about 2.7 GB) params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, browser · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** A 4B coding fine-tune of Qwen3.5 that writes a self-contained Three.js HTML page for a text scene description; GGUF builds can take a reference image with the original Qwen3.5 vision projector. It makes scene code, not meshes.
- **Good at:** Browser-viewable procedural scenes, low-poly props and voxel-style worlds that you can open and edit as code; runs in a few GB with llama.cpp, Ollama or LM Studio, and even a LiteRT build.
- **Weak at:** Scenes are procedural primitives, not sculpted assets; long LoRA runs on the 4B base reportedly distorted proportions; the card calls it an early preview and says to pin the Three.js 0.160 core module.
- **Research note (no link, unverified):** One of the most-liked small 3D-themed models on the Hub (about 1,000 likes and 680k downloads at check time) with GGUF, MTP, LiteRT and Ollama re-uploads; coverage is mostly news posts and the author notes that quality is judged by eye.
- **Links:** [Hugging Face](https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder) · [Home](https://ollama.com/maternion/qwen3.5-3d-coder:4b)
- **Family** (as declared on Hugging Face): fine-tuned from [Small instruct LLM with constrained decoding (Qwen3.5, Gemma 4 E2B/E4B)](../documents-text/zero-shot-and-few-shot-text-classification.md#small-instruct-llm-with-constrained-decoding-qwen35-gemma-4-e2be4b)
- **Popularity:** 1,063 Hugging Face likes · 669,454 recent downloads · licence on record: apache-2.0

### Qwen3.5-4B-GLB-3D-Coder and Qwen3-1.7B-GLB-3D-Coder (CCORE)

**neural-model** · by CCORE · 4B and 1.7B (1.7B Q8_0 about 1.8 GB) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** Sibling coders trained on 3,918 validated examples that write a Three.js page with an Export GLB button, so the asset can go straight into Godot or any GLB-capable editor.
- **Good at:** Low-poly game props and characters with an actual exportable GLB; the 1.7B Q8_0 file is a usable CPU or low-VRAM starting point.
- **Weak at:** Hand-built primitive geometry, not organic or high-detail shapes; the 1.7B author says Q4_K_M quality dropped substantially versus F16 and Q8_0.
- **Research note (no link, unverified):** The card advises deleting pre-5-November downloads because GGUF filenames were reused with updated weights, a practical trap for anyone with cached copies; a playable browser arena was built from its output as a showcase.
- **Links:** [Hugging Face](https://huggingface.co/ccore/Qwen3.5-4B-GLB-3D-Coder) · [Home](https://huggingface.co/datasets/ccore/ThreeJS-3D-GLB-Assets)
- **Family** (as declared on Hugging Face): fine-tuned from [Small instruct LLM with constrained decoding (Qwen3.5, Gemma 4 E2B/E4B)](../documents-text/zero-shot-and-few-shot-text-classification.md#small-instruct-llm-with-constrained-decoding-qwen35-gemma-4-e2be4b)
- **Popularity:** 345 Hugging Face likes · 85,737 recent downloads · licence on record: apache-2.0

### Stable Fast 3D (SF3D)

**neural-model** · by Stability AI · 1.0B params · needs about 6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Stability AI Community Licence (free for research and for use under US $1M annual revenue; enterprise licence above that; HF repo is gated) · released 2024-08 · maintained

- **What it does:** A single-image to UV-unwrapped, textured low-poly mesh model that predicts roughness and metallic maps and removes baked-in lighting; the usual text route is a text-to-image model first.
- **Good at:** Very fast, game-ready low-poly assets with delighted textures; about 6 GB VRAM by the repo, with experimental CPU and Apple MPS paths.
- **Weak at:** Geometry is simpler than the newer 3D-native models; MPS uses more memory than CUDA and the repo advises CPU below 32 GB unified memory; revenue-gated licence.
- **What people say:** Practitioners note that SF3D's main selling point is speed rather than peak quality, and the Hugging Face demo made it easy to try. Results are mixed: good on simple objects like a pancake, an iPhone or pool balls, but poor on real cats, a rocket, Ikea chairs and a Donald Duck image. On the GitHub side, many users hit setup problems, including texture baker/CUDA build errors, a pynim wheel failure, Windows errors, and ComfyUI nodes not appearing, and one asked about exporting quad-remeshed textured meshes.
- **Links:** [Hugging Face](https://huggingface.co/stabilityai/stable-fast-3d) · [Repo](https://github.com/Stability-AI/stable-fast-3d) · [Paper](https://arxiv.org/abs/2408.00653)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41209048) · [2](https://news.ycombinator.com/item?id=41132813) · [3](https://news.ycombinator.com/item?id=41131460) · [4](https://news.ycombinator.com/item?id=41130660) · [5](https://github.com/Stability-AI/stable-fast-3d/issues/39) · [6](https://github.com/Stability-AI/stable-fast-3d/issues/1)
- **Popularity:** 1,971 GitHub stars · 1,682 Hugging Face likes · 115,805 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41205940)

### Stable Point-Aware 3D (SPAR3D)

**neural-model** · by Stability AI · 2.0B params · needs about 7 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Stability AI Community Licence (same revenue terms as SF3D; HF repo is gated) · released 2025-01 · maintained

- **What it does:** Builds on SF3D by first predicting an editable point cloud, then meshing it, so you can fix the unseen back of an object before the mesh is made.
- **Good at:** Better back-of-object geometry and an editable intermediate step; about 10.5 GB by default or about 7 GB in low-VRAM mode.
- **Weak at:** Slower in low-VRAM mode; Windows and Mac paths are experimental; the same revenue-gated licence.
- **What people say:** One user found the Windows 10 install painless (unlike Trellis) and generation fast on a 4090, but judged results fine only as a rough starting point and short of Trellis. Another early commenter called the output quality possibly the best so far, while noting the demo's default background remover is weak. Others hit setup snags, such as a missing uv_unwrapper and a failing ComfyUI example workflow, and a pull request adds Mac MPS support.
- **Links:** [Hugging Face](https://huggingface.co/stabilityai/stable-point-aware-3d) · [Repo](https://github.com/Stability-AI/stable-point-aware-3d) · [Paper](https://arxiv.org/abs/2501.04689)
- **Discussion:** [1](https://github.com/Stability-AI/stable-point-aware-3d/issues/8) · [2](https://github.com/Stability-AI/stable-point-aware-3d/issues/4) · [3](https://github.com/Stability-AI/stable-point-aware-3d/issues/20) · [4](https://github.com/Stability-AI/stable-point-aware-3d/issues/31) · [5](https://github.com/Stability-AI/stable-point-aware-3d/pull/7)
- **Popularity:** 1,096 GitHub stars · 478 Hugging Face likes · 3,976 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://github.com/Stability-AI/stable-point-aware-3d/issues/21)

### TRELLIS text (base / large / xlarge)

**neural-model** · by Microsoft · xlarge repo 4.1 GB fp16 params · needs about 16 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2025-03 · maintained

- **What it does:** The text-conditioned member of the original TRELLIS family: structured 3D latents that decode to Gaussians, radiance fields or meshes from a prompt.
- **Good at:** A permissively licensed direct text-to-3D baseline; also the frozen backbone of Stability's Arbor.
- **Weak at:** Upstream says an NVIDIA GPU with at least 16 GB is needed; output needs remeshing for printing; superseded for quality by image-conditioned TRELLIS.2 pipelines.
- **What people say:** On the original TRELLIS repo, a Hacker News commenter called TRELLIS 1 hugely influential because it is fully open (data, training, inference), which let follow-up research exist.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/TRELLIS-text-xlarge) · [Repo](https://github.com/microsoft/TRELLIS) · [Home](https://trellis3d.github.io/)
- **Family** (as declared on Hugging Face): others here built on it: [Arbor](../generation-image-3d-animation/text-to-3d.md#arbor)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46295295)
- **Popularity:** 14,445 GitHub stars · 88 Hugging Face likes · 11,188 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42376484) · [2](https://news.ycombinator.com/item?id=42402412) · [3](https://github.com/microsoft/TRELLIS/issues/3) · [4](https://github.com/microsoft/TRELLIS/issues/31) · [5](https://github.com/microsoft/TRELLIS/issues/58)

### TRELLIS.2-4B

**neural-model** · by Microsoft · 4B params · needs about 24 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2025-12 · active

- **What it does:** Image-to-3D flow-matching transformer on sparse O-Voxel latents producing PBR textured meshes up to 1536^3; README requires an NVIDIA GPU with at least 24 GB, Linux only.
- **Good at:** Arbitrary topology and PBR materials with transparency.
- **Weak at:** CUDA/Linux only; small holes in raw meshes.
- **What people say:** Users report ComfyUI errors about an invalid repo id, and one thread traces it to mixing a community TRELLIS.2 build with the Microsoft release, which was resolved. Some threads mention partial downloads that were fixed by downloading the files manually. One thread reports internal parallel faces in the generated GLB meshes, and the poster says they found a solution.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/TRELLIS.2-4B) · [Repo](https://github.com/microsoft/TRELLIS.2) · [Paper](https://arxiv.org/abs/2512.14692) · [Home](https://microsoft.github.io/TRELLIS.2)
- **Discussion:** [1](https://huggingface.co/microsoft/TRELLIS.2-4B/discussions/11) · [2](https://huggingface.co/microsoft/TRELLIS.2-4B/discussions/12)
- **Popularity:** 13,379 GitHub stars · 1,572 Hugging Face likes · 2,403,400 recent downloads · licence on record: mit
- **When to use it, from the project's page** (picked by a model, not rewritten): “For applications requiring strictly watertight geometry (e.g., 3D printing), we provide accompanying mesh post-processing scripts, such as hole-filling algorithms.” [source](https://huggingface.co/microsoft/TRELLIS.2-4B)
- **Discussions that name it:** [1](https://github.com/microsoft/TRELLIS.2/issues/4) · [2](https://github.com/microsoft/TRELLIS.2/issues/74) · [3](https://github.com/microsoft/TRELLIS.2/issues/22) · [4](https://github.com/microsoft/TRELLIS.2/issues/21) · [5](https://github.com/microsoft/TRELLIS.2/issues/19)

### 3DTopia-XL

**neural-model** · by 3DTopia · DiT 1.8 GB fp16 params · needs about 2.3 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-08 · stale

- **What it does:** A primitive-diffusion model that generates PBR 3D assets from images (and, per its card, text).
- **Good at:** Permissive licence and a compact checkpoint.
- **Weak at:** Dormant since mid-2025; overtaken by TRELLIS/Hunyuan3D.
- **Research note (no link, unverified):** Research baseline (about 1,000 GitHub stars).
- **Links:** [Hugging Face](https://huggingface.co/3DTopia/3DTopia-XL) · [Repo](https://github.com/3DTopia/3DTopia-XL)
- **Popularity:** 1,050 GitHub stars · 49 Hugging Face likes · 94 recent downloads · licence on record: apache-2.0

### GaussianDreamer and Kiss3DGen

**neural-model** · by HUST / EnVision research · unknown params · memory need unknown · runs on nvidia · licence: Apache-2.0 (GaussianDreamer) / MIT (Kiss3DGen) · released 2023-2025 · stale

- **What it does:** Research pipelines that bridge 2D and 3D diffusion to make Gaussians (GaussianDreamer) or full 3D assets (Kiss3DGen) from text.
- **Good at:** Historical baselines for text-to-3D with permissive licences.
- **Weak at:** Not updated since 2025; superseded by feed-forward models.
- **Research note (no link, unverified):** Mentioned mostly in survey papers.
- **Links:** [Repo](https://github.com/hustvl/GaussianDreamer)
- **Popularity:** 833 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “A fast 3D object generation framework, named as GaussianDreamer, is proposed, where the 3D diffusion model provides priors for initialization and the 2D diffusion model enriches the geometry and appearance.” [source](https://github.com/hustvl/GaussianDreamer)

### ldm3d-4c

**neural-model** · by Intel · 0.86B params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: CreativeML OpenRAIL-M · released 2023-06 · stale

- **What it does:** A latent diffusion model that outputs an RGB image and aligned depth map from text, usable for 2.5D scenes and panoramas (not a full mesh).
- **Good at:** Depth-aware backgrounds and parallax scenes on small GPUs.
- **Weak at:** RGB-D only, no real 3D geometry.
- **Research note (no link, unverified):** Low usage (tens of downloads); mostly cited as a depth-from-text curiosity.
- **Links:** [Hugging Face](https://huggingface.co/Intel/ldm3d-4c)
- **Popularity:** 48 Hugging Face likes · 76 recent downloads · licence on record: creativeml-openrail-m
- **How it works, from the project's page** (picked by a model, not rewritten): “This research paper proposes a Latent Diffusion Model for 3D (LDM3D) that generates both image and depth map data from a given text prompt, allowing users to generate RGBD images from text prompts.” [source](https://huggingface.co/Intel/ldm3d-4c)

### LGM (Large Multi-View Gaussian Model)

**neural-model** · by Tang et al. (3DTopia) · 415M params · needs about 10 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2024-02 · stale

- **What it does:** Builds a Gaussian-splat 3D object from text or an image in about 5 seconds by running a multi-view diffusion model (MVDream/ImageDream) and then a U-Net that predicts Gaussians.
- **Good at:** Very fast and small final network; MIT licence.
- **Weak at:** Needs about 10 GB because it loads the multi-view diffusion models too; output is a splat that needs conversion for meshes; training-issue threads dominate and the repo is dormant since 2024.
- **What people say:** Issue activity is mostly about reproducing training (camera poses in Gobjaverse, convergence), showing it is mainly used as a research baseline.
- **Links:** [Hugging Face](https://huggingface.co/ashawkey/LGM) · [Repo](https://github.com/3DTopia/LGM) · [Home](https://me.kiui.moe/lgm/)
- **Discussion:** [1](https://github.com/3DTopia/LGM/issues/19)
- **Popularity:** 2,125 GitHub stars · 167 Hugging Face likes · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “LGM can generate 3D objects from image or text within 5 seconds at high-resolution based on Gaussian Splatting.” [source](https://huggingface.co/ashawkey/LGM)
- **When to use it, from the project's page** (picked by a model, not rewritten): “LGM can generate 3D objects from image or text within 5 seconds at high-resolution based on Gaussian Splatting.” [source](https://huggingface.co/ashawkey/LGM)

### LLaMA-Mesh (GGUF builds)

**neural-model** · by NVIDIA / Tsinghua (Zhengyi Wang et al.) · 8B params · needs about 6 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: Llama 3.1 Community Licence · released 2024-11 · stale

- **What it does:** Fine-tunes Llama 3.1 8B to read and write OBJ mesh text, so a language model emits vertices and faces directly; GGUF quantizations let it run in llama.cpp-style tools.
- **Good at:** Runs wherever LLMs run; mesh output is plain text, easy to edit in a chat.
- **Weak at:** Low-poly, small meshes only; geometry quality is basic compared with diffusion-based 3D models.
- **Research note (no link, unverified):** Popular as a curiosity (about 190 likes and several GGUF re-uploads), but little production use.
- **Links:** [Hugging Face](https://huggingface.co/Zhengyi/LLaMA-Mesh) · [Repo](https://github.com/nv-tlabs/LLaMA-Mesh) · [Paper](https://arxiv.org/abs/2411.09595)
- **Popularity:** 1,178 GitHub stars · 192 Hugging Face likes · 119 recent downloads · licence on record: llama3.1

### Shap-E

**neural-model** · by OpenAI · fp16 weights about 1.3 GB params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: MIT · released 2023-07 · superseded

- **What it does:** Generates implicit 3D functions (meshes and radiance fields) from text or an image in seconds; the original small open text-to-3D model.
- **Good at:** Runs on modest hardware and in diffusers; easy to understand.
- **Weak at:** Low fidelity compared with 2025-26 models; repo dormant since June 2024.
- **What people say:** Issue threads are dominated by install failures (Colab, PyTorch3D missing, stuck at 0%), a sign that few people still run it.
- **Links:** [Hugging Face](https://huggingface.co/openai/shap-e) · [Repo](https://github.com/openai/shap-e) · [Paper](https://arxiv.org/abs/2305.02463)
- **Discussion:** [1](https://github.com/openai/shap-e/issues/38) · [2](https://github.com/openai/shap-e/issues/27)
- **Popularity:** 12,267 GitHub stars · 290 Hugging Face likes · 5,100 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “Shap-E introduces a diffusion process that can generate a 3D image from a text prompt.” [source](https://huggingface.co/openai/shap-e)

### threestudio

**library** · by threestudio-project · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2023 · stale

- **What it does:** A unified framework implementing optimization-based text-to-3D methods (DreamFusion-style) so they can be compared in one codebase.
- **Good at:** Reproducing classic score-distillation methods.
- **Weak at:** Slow (minutes to hours per object) and quality below current feed-forward models.
- **Research note (no link, unverified):** Still the reference framework for older optimization methods (about 7,000 stars) but no commits since December 2024.
- **Links:** [Repo](https://github.com/threestudio-project/threestudio)
- **Popularity:** 7,076 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/threestudio-project/threestudio/issues/108) · [2](https://news.ycombinator.com/item?id=37950842) · [3](https://news.ycombinator.com/item?id=39767601)

## Where to watch

- huggingface.co/tencent and microsoft (TRELLIS)
- github.com/VAST-AI-Research
- github.com/Roblox/cube
- r/StableDiffusion and r/3Dprinting for local 3D threads
- ComfyUI 3D custom nodes
- Hacker News posts tagged TRELLIS/Hunyuan3D
- huggingface.co/ccore (small Three.js/GLB coders)
- huggingface.co/stabilityai (SF3D, SPAR3D)
- Hub tags text-to-3d and image-to-3d sorted by recent
- Hunyuan3D-2.1 (tencent/Hunyuan3D-2.1) is reported near the top of the band or above for shape plus texture; footprint not verified.
