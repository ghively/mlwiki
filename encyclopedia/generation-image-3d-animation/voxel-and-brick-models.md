# Voxel and brick models

*Family: [Generation: image, 3D & animation](README.md) · 8 entries · maturity: early · researched 2026-12-02*

Generates or builds from voxel grids and toy-brick assemblies (LEGO, Minecraft-style) from text or images, sometimes with physical stability or buildability constraints.

**Uses:** Buildable LEGO designs from a prompt; Minecraft builds and structure completion; Voxel art assets; Toy and novelty printables

## State of play

The field is small but has a clear leader: BrickGPT (ICCV 2025 best paper), a fine-tuned 1B Llama that places bricks token by token with a stability check, plus VAST's LegoACE (text or multi-view conditioning). Minecraft is covered by transformer structure-completion models, and tiny voxel diffusion models (VoxelModel-v1) show 32^3 generation in 40M parameters. Most practical voxel workflows are still classical: voxelizers, editors (Goxel, vengi) and pixel-to-voxel extensions. Setup friction is common (gated Llama access, a Gurobi licence for stability checks, an LDraw parts library). Open problem: higher resolution and coloured voxels from text with a small model.

## What's still missing

No small open model makes coloured, high-resolution voxel models from text, and none targets MagicaVoxel-style scenes; brick models are limited to small grids and need an external solver for stability checks.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [BrickGPT](#brickgpt) | neural-model | 3 GB | ≤16 GB | nvidia, cpu, apple | MIT (repo and card); base Llama 3.2 Community Licence also applies | active |
| [Goxel](#goxel) | tool-app | 0.2 GB | ≤16 GB | cpu, phone | GPL-3.0 | maintained |
| [LegoACE](#legoace) | neural-model | 2.3 GB | ≤16 GB | nvidia | MIT | active |
| [Minecraft Structure Generator](#minecraft-structure-generator) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [vengi (voxedit)](#vengi-voxedit) | tool-app | 0.5 GB | ≤16 GB | cpu | NOASSERTION (mixed, see repo) | active |
| [Voxel-art style adapters (Fictiverse Voxel Art, Qwen-Image Voxel Style)](#voxel-art-style-adapters-fictiverse-voxel-art-qwen-image-voxel-style) | neural-model | 4 GB | ≤16 GB | nvidia, apple, amd | CreativeML OpenRAIL-M (Fictiverse); other (Qwen-Image LoRA) | maintained |
| [VoxelModel-v1](#voxelmodel-v1) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | MIT | active |
| [Voxelorama (Pixelorama extension)](#voxelorama-pixelorama-extension) | tool-app | 0.2 GB | ≤16 GB | cpu | MIT | maintained |

## Entries

### BrickGPT

**neural-model** · by Pun et al. (CMU) · 1B (Llama-3.2-1B-Instruct fine-tune) params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: MIT (repo and card); base Llama 3.2 Community Licence also applies · released 2025-05 · active

- **What it does:** Generates physically stable, buildable toy-brick structures from text on a 20x20x20 grid, checking stability with an integer-programming solver and rolling back unstable bricks.
- **Good at:** Designs that can actually be built from real bricks; very small model.
- **Weak at:** Grid is limited to 20x20x20 of 1-unit-tall bricks; needs gated Llama access and (recommended) a Gurobi licence; LDraw parts library required for rendering.
- **What people say:** GitHub threads show new users stuck on the gated Llama 401 error, the Gurobi licence step and missing LDraw parts files; the author answered each and updated the README. The top of the Hacker News launch thread was mostly about page behaviour on iPhone and robots assembling bricks rather than model quality.
- **Links:** [Hugging Face](https://huggingface.co/AvaLovelace/BrickGPT) · [Repo](https://github.com/AvaLovelace1/BrickGPT) · [Home](https://avalovelace1.github.io/LegoGPT/)
- **Family** (as declared on Hugging Face): fine-tuned from [Llama 3.2 1B Instruct](../how-people-use-them-app-level-categories/background-task-models-for-chat-apps.md#llama-32-1b-instruct)
- **Discussion:** [1](https://github.com/AvaLovelace1/BrickGPT/issues/3) · [2](https://github.com/AvaLovelace1/BrickGPT/issues/19) · [3](https://news.ycombinator.com/item?id=43933891)
- **Popularity:** 1,738 GitHub stars · 15 Hugging Face likes · 2,997 recent downloads · licence on record: mit
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The model is restricted to creating structures made of 1-unit-tall cuboid bricks on a 20x20x20 grid.” [source](https://huggingface.co/AvaLovelace/BrickGPT)
- **Discussions that name it:** [1](https://github.com/AvaLovelace1/BrickGPT/issues/13) · [2](https://github.com/AvaLovelace1/BrickGPT/issues/20)

### Goxel

**tool-app** · by Guillaume Chereau · needs about 0.2 GB of memory (estimate) · runs on cpu, phone · licence: GPL-3.0 · released 2015 · maintained

- **What it does:** A free open-source 3D voxel editor for Linux, Windows, macOS and mobile with export to common voxel and mesh formats.
- **Good at:** Simple, light voxel modelling and format conversion.
- **Weak at:** Not generative; long-running feature requests for more file formats.
- **What people say:** The most-discussed issues are export format requests (.kvx) and a marching-cubes bug, showing it is used as an interchange tool.
- **Links:** [Repo](https://github.com/guillaumechereau/goxel)
- **Discussion:** [1](https://github.com/guillaumechereau/goxel/issues/57)
- **Popularity:** 3,252 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “You can use goxel to create voxel graphics (3D images formed of cubes).” [source](https://github.com/guillaumechereau/goxel)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48539514) · [2](https://news.ycombinator.com/item?id=46292054) · [3](https://github.com/guillaumechereau/goxel/issues/113)

### LegoACE

**neural-model** · by VAST-AI Research · 32-layer Llama-style transformer, hidden 768, about 16K vocabulary (text and 4-view variants) params · needs about 2.3 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2026-05 · active

- **What it does:** An autoregressive transformer that generates LEGO assemblies as sequences of placed bricks, conditioned on four multi-view images (DINOv2) or text (CLIP), with Blender LDR-to-GLB export (SIGGRAPH Asia 2025).
- **Good at:** More expressive assemblies than BrickGPT, with image-conditioned and text-conditioned checkpoints.
- **Weak at:** Sample data was missing at release (issue thread) and the pipeline needs Blender and several dependencies.
- **What people say:** The top issue is that users could not run inference because the sample dataset was missing, indicating early-adopter friction.
- **Links:** [Hugging Face](https://huggingface.co/VAST-AI/LegoACE) · [Repo](https://github.com/VAST-AI-Research/LegoACE)
- **Discussion:** [1](https://github.com/VAST-AI-Research/LegoACE/issues/1)
- **Popularity:** 19 GitHub stars · 11 Hugging Face likes · licence on record: mit

### Minecraft Structure Generator

**neural-model** · by mmmfrieddough (community) · 79M (6-layer decoder-only transformer, about 20,000 block types, several size variants) params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2023-11 · maintained

- **What it does:** A transformer that completes partially built Minecraft structures by predicting missing blocks; backbone of the Craftpilot in-game assistant.
- **Good at:** Structure completion that respects the style of the existing build.
- **Weak at:** Completes rather than creates from text; a user could not run the CUDA build in one issue.
- **What people say:** Small hobby project (about 24 stars); one open request suggested moving to a custom tokenizer with a Llama architecture.
- **Links:** [Hugging Face](https://huggingface.co/mmmfrieddough/minecraft-schematic-generator) · [Repo](https://github.com/mmmfrieddough/minecraft-schematic-generator)
- **Discussion:** [1](https://github.com/mmmfrieddough/minecraft-schematic-generator/issues/5)
- **Popularity:** 24 GitHub stars · 5 Hugging Face likes · 8 recent downloads · licence on record: mit

### vengi (voxedit)

**tool-app** · by vengi-voxel (community) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: NOASSERTION (mixed, see repo) · released 2015 · active

- **What it does:** Free and open-source voxel art tools: an editor (voxedit), thumbnailer and a format converter between many voxel and mesh formats.
- **Good at:** Converting between voxel formats and exporting to glTF for engines.
- **Weak at:** Engine-import issues (UE5 vertex colours) were among the most-discussed threads.
- **What people say:** Active (commits on the day of this check); issue threads concern exporting glTF with vertex colours to Unreal Engine 5.
- **Links:** [Repo](https://github.com/vengi-voxel/vengi)
- **Discussion:** [1](https://github.com/vengi-voxel/vengi/issues/294)
- **Popularity:** 1,459 GitHub stars
- **Discussions that name it:** [1](https://github.com/vengi-voxel/vengi/issues/295)

### Voxel-art style adapters (Fictiverse Voxel Art, Qwen-Image Voxel Style)

**neural-model** · by Fictiverse / prithivMLmods · SD 1.x checkpoint and SDXL LoRA; LoRA on Qwen-Image 2.1 params · needs about 4 GB of memory (estimate) · runs on nvidia, apple, amd · licence: CreativeML OpenRAIL-M (Fictiverse); other (Qwen-Image LoRA) · released 2022-2026 · maintained

- **What it does:** Image models steered to draw voxel-art looking pictures; they do not make real voxel data.
- **Good at:** Voxel-look concept art that can be traced in a voxel editor.
- **Weak at:** 2D images only, not editable voxels.
- **Research note (no link, unverified):** The Fictiverse model has the most Hub likes among voxel models (about 160) but is aging.
- **Links:** [Hugging Face](https://huggingface.co/Fictiverse/Stable_Diffusion_VoxelArt_Model)
- **Popularity:** 158 Hugging Face likes · 178 recent downloads · licence on record: creativeml-openrail-m

### VoxelModel-v1

**neural-model** · by bench-labs · 40M params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2026-07 · active

- **What it does:** A tiny text-to-3D diffusion model that outputs a 32x32x32 occupancy grid (Minecraft-style voxels), trained in under ten hours on a single A100.
- **Good at:** Quick Minecraft-style props and as a small-model teaching example.
- **Weak at:** 32^3 grid only, no colour; custom-code repo.
- **Research note (no link, unverified):** Very few downloads (about 200).
- **Links:** [Hugging Face](https://huggingface.co/bench-labs/VoxelModel-v1)
- **Popularity:** 23 Hugging Face likes · 130 recent downloads · licence on record: mit

### Voxelorama (Pixelorama extension)

**tool-app** · by Orama Interactive · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2021 · maintained

- **What it does:** An extension for the Pixelorama editor that generates 3D voxel art out of 2D pixel art using Bresenham-based shapes and fills.
- **Good at:** Deterministic 2D-to-voxel creation without a neural network.
- **Weak at:** Not text- or image-generative.
- **Research note (no link, unverified):** Small but active (PRs for undo/redo, fill and line tools in 2026).
- **Links:** [Repo](https://github.com/Orama-Interactive/VoxeloramaExtension)
- **Popularity:** 119 GitHub stars · licence on record: MIT

## Where to watch

- github.com/AvaLovelace1/BrickGPT
- github.com/VAST-AI-Research (LegoACE)
- r/lego and r/Minecraft for build-generation tools
- huggingface.co/datasets/AvaLovelace/StableText2Brick
- Craftpilot and Minecraft modding communities
