# Local prompt-to-game-asset studios

*Family: [Generation: image, 3D & animation](README.md) · 8 entries · maturity: early · researched 2026-12-02*

Bundles local image, 3D, rigging and animation models into one desktop or ComfyUI app that turns a sentence or picture into usable game assets (sprites, tilesets, rigged characters).

**Uses:** Generating sprite sheets and tilesets for a 2D game offline; Turning a prompt into a textured, rigged 3D character; Making item packs and walk cycles without per-image fees; Prototyping assets with licence provenance recorded

## State of play

A small set of free studios appeared in late 2026: AssetFurnace for rigged 3D characters, Dotsmith and SpriteKiln for pixel art, all wrapping other open models (FLUX.2 klein, Qwen-Image, TRELLIS.2, Hunyuan3D, SkinTokens). Hosted competitors (Retro Diffusion, PixelLab, Scenario) are excluded here; several open-source studios such as OhMyGame, Wombo and Texel Studio lean on cloud models or LLM agents and were not counted. Classic non-ML generators (Universal LPC character generator, Kenney Asset Forge) remain useful comparators. These tools are days to months old, so installation friction and platform gaps (Windows-only, Mac untested) are the main reported problems.

## What's still missing

No local studio yet produces rigged, animated, game-ready 3D characters within 16 GB with every stage on open weights; AssetFurnace needs its reduced 'Light' mode, and the 2D studios are Windows- or Mac-specific.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AssetFurnace (image-to-3dlab)](#assetfurnace-image-to-3dlab) | tool-app | 5 GB | ≤16 GB | apple, nvidia, amd | Apache-2.0 (app); records licences of every bundled asset | active |
| [ComfyUI-3D-Pack](#comfyui-3d-pack) | tool-app | 8 GB | ≤16 GB | nvidia | MIT (nodes; wrapped models keep their own licences) | maintained |
| [Dotsmith](#dotsmith) | tool-app | ? | ? | nvidia | MIT (free Windows desktop app; own Rust + CUDA engine) | active |
| [Kenney Asset Forge](#kenney-asset-forge) | tool-app | 0.5 GB | ≤16 GB | cpu | free/paid downloadable app (see the Kenney page for terms); assets CC0-style per Kenney | maintained |
| [Laigter](#laigter) | tool-app | 0.2 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [photo-to-mesh](#photo-to-mesh) | tool-app | 6 GB | ≤16 GB | nvidia | MIT (app; Hunyuan3D weights keep Tencent's licence) | maintained |
| [SpriteKiln](#spritekiln) | tool-app | ? | ? | apple, nvidia | GPL-3.0 | active |
| [Universal LPC Spritesheet Character Generator](#universal-lpc-spritesheet-character-generator) | tool-app | 0.1 GB | ≤16 GB | browser | GPL-3.0 (code); artwork licences per layer (CC-BY-SA and others) | active |

## Entries

### AssetFurnace (image-to-3dlab)

**tool-app** · by Bingeljell (community) · n/a (wraps Pixal3D, TRELLIS.2, Hunyuan3D, FLUX.2 klein, SkinTokens) params · needs about 5 GB of memory (estimate) · runs on apple, nvidia, amd · licence: Apache-2.0 (app); records licences of every bundled asset · released 2026-08 · active

- **What it does:** A local studio that turns a sentence or picture into a textured, rigged, animated game character: it draws the picture with FLUX.2 klein, picks a 3D engine, rigs with SkinTokens and exports to Unity, Roblox and others.
- **Good at:** Prompt-to-rigged-character in one app with licence provenance; a 'klein Light' mode drops the image stage to about 5 GB.
- **Weak at:** Windows installer failures and a Trellis.2 freeze on Mac appear among the most-commented issues.
- **What people say:** Over 1,300 stars within months; the tracker shows users hitting Windows installer failures and Mac freezes.
- **Links:** [Repo](https://github.com/Bingeljell/image-to-3dlab) · [Home](https://assetfurnace.com)
- **Discussion:** [1](https://github.com/Bingeljell/image-to-3dlab/issues/154) · [2](https://github.com/Bingeljell/image-to-3dlab/issues/192)
- **Popularity:** 1,343 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/Bingeljell/image-to-3dlab/issues/237) · [2](https://github.com/Bingeljell/image-to-3dlab/issues/36) · [3](https://github.com/Bingeljell/image-to-3dlab/issues/228)

### ComfyUI-3D-Pack

**tool-app** · by MrForExample (community) · n/a (node suite wrapping many 3D models) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: MIT (nodes; wrapped models keep their own licences) · released 2024-01 · maintained

- **What it does:** An extensive ComfyUI node suite for 3D: image-to-3D, multi-view, Gaussian splatting, mesh and UV-texture processing, wiring several open models into graphs.
- **Good at:** A visual way to chain 3D generation and mesh handling for game assets.
- **Weak at:** Last push December 2025; dependency drift with newer ComfyUI and CUDA.
- **What people say:** Users mostly report installation trouble, especially pytorch3d failing to install or import against newer torch versions and DLL load errors on Windows. One user says the meshes it generates are not the cleanest and suggests a cleanup pass in MeshLab.
- **Links:** [Repo](https://github.com/MrForExample/ComfyUI-3D-Pack)
- **Discussion:** [1](https://github.com/MrForExample/ComfyUI-3D-Pack/issues/487) · [2](https://github.com/MrForExample/ComfyUI-3D-Pack/issues/547) · [3](https://github.com/MrForExample/ComfyUI-3D-Pack/issues/151) · [4](https://github.com/MrForExample/ComfyUI-3D-Pack/issues/306) · [5](https://news.ycombinator.com/item?id=41880867)
- **Popularity:** 3,933 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41871202) · [2](https://github.com/MrForExample/ComfyUI-3D-Pack/issues/61) · [3](https://github.com/MrForExample/ComfyUI-3D-Pack/issues/502)

### Dotsmith

**tool-app** · by michyaraque (community) · n/a (bundles Qwen-Image 2.1, Krea 2, LiliPixel, RD Flow) params · memory need unknown · runs on nvidia · licence: MIT (free Windows desktop app; own Rust + CUDA engine) · released 2026-11 · active

- **What it does:** A native desktop pixel-art studio that makes sprites (16-192 px, transparent), item packs, wall sets, 8-frame walk cycles in 1 or 4 directions, variants, angle changes and region repaints, all locally.
- **Good at:** One app that fronts several local models and exports GIFs; no account or per-image cost.
- **Weak at:** Windows and NVIDIA only; days old with a handful of stars.
- **Research note (no link, unverified):** Only dependency-bump PRs on the tracker.
- **Links:** [Repo](https://github.com/michyaraque/dotsmith)
- **Popularity:** 6 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Dotsmith is a desktop app for making game-ready pixel art.” [source](https://github.com/michyaraque/dotsmith)

### Kenney Asset Forge

**tool-app** · by Kenney · n/a (non-neural kit-bashing) params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: free/paid downloadable app (see the Kenney page for terms); assets CC0-style per Kenney · released 2020 · maintained

- **What it does:** An offline tool for building 3D models and 2D sprites for games by kit-bashing pre-made blocks, with no internet needed after download.
- **Good at:** Fast stylised 3D props and sprites from a consistent asset kit.
- **Weak at:** Not generative; limited to the provided kits.
- **What people say:** Users describe it as a fun kitbashing tool for combining Kenney's models into bigger models and as a simpler, offline alternative to Blender for kids and prototypers. One user says the author used it to make many of the free assets.
- **Links:** [Home](https://kenney.nl/tools/asset-forge)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39039425) · [2](https://news.ycombinator.com/item?id=42676947)

### Laigter

**tool-app** · by azagaya (community) · n/a (classical image processing) params · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2018 · active

- **What it does:** An open-source tool that automatically generates normal, specular, occlusion and parallax maps for 2D sprites so they can be lit in game engines.
- **Good at:** Adds dynamic lighting to pixel-art sprites with no GPU.
- **Weak at:** Edge-based heuristics; results need hand tuning.
- **What people say:** One user recommends it as a free, quick way to generate normal and bump maps for sprites, listed alongside SpriteIlluminator and TextureLab.
- **Links:** [Repo](https://github.com/azagaya/laigter)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40181674)
- **Popularity:** 1,419 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/azagaya/laigter/issues/60)

### photo-to-mesh

**tool-app** · by Hasasasaki (community) · n/a (Hunyuan3D single and multi-view) params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: MIT (app; Hunyuan3D weights keep Tencent's licence) · released 2026-06 · maintained

- **What it does:** An interactive GUI that turns photos of an object into a clean, scaled 3D mesh on top of Hunyuan3D (single and multi-view).
- **Good at:** A small, focused photo-to-scaled-mesh tool.
- **Weak at:** Tiny project (about 16 stars) with no reported community.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/Hasasasaki/photo-to-mesh)
- **Popularity:** 16 GitHub stars · licence on record: MIT

### SpriteKiln

**tool-app** · by brunocpf (community) · n/a (ComfyUI pack; Z-Image Turbo, FLUX.2 klein, Qwen-Image-Edit) params · memory need unknown · runs on apple, nvidia · licence: GPL-3.0 · released 2026-10 · active

- **What it does:** A ComfyUI node pack with 41 nodes and 30 workflows for local text-to-pixel-art, image-to-pixel-art, rotations, spritesheets, tilesets, equipment layers, cutout-rig parts and normal maps, modelled on hosted tools like Retro Diffusion and PixelLab.
- **Good at:** The most complete open local equivalent of hosted pixel-art services; Apple Silicon tested.
- **Weak at:** About 73 GB of models for the full install; developed on a 48 GB M5 Pro and NVIDIA is untested per the README.
- **Research note (no link, unverified):** Quick traction (about 40 stars in its first weeks).
- **Links:** [Repo](https://github.com/brunocpf/spritekiln)
- **Popularity:** 43 GitHub stars · licence on record: GPL-3.0

### Universal LPC Spritesheet Character Generator

**tool-app** · by Liberated Pixel Cup community · n/a (non-neural layered sprites) params · needs about 0.1 GB of memory (estimate) · runs on browser · licence: GPL-3.0 (code); artwork licences per layer (CC-BY-SA and others) · released 2013 · active

- **What it does:** A browser character generator that composites hand-drawn LPC layers (bodies, hair, clothing) into 2D spritesheets with standard walk and attack animations.
- **Good at:** Reliable, consistent, licence-tracked sprite characters with no AI at all.
- **Weak at:** A fixed art style and layer set; attribution rules per layer.
- **What people say:** People without drawing skills praise it as an easy route to top-down spritesheets with standard walk and attack animations. Contributors are actively extending it with recolors, skin tone support and asset aliasing.
- **Links:** [Repo](https://github.com/LiberatedPixelCup/Universal-LPC-Spritesheet-Character-Generator)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47639894) · [2](https://news.ycombinator.com/item?id=46006056) · [3](https://github.com/LiberatedPixelCup/Universal-LPC-Spritesheet-Character-Generator/pull/313)
- **Popularity:** 2,225 GitHub stars · licence on record: GPL-3.0

## Where to watch

- github.com/Bingeljell/image-to-3dlab
- github.com/brunocpf/spritekiln
- itch.io asset-generator tool tag
- r/StableDiffusion and r/gamedev (local asset tools)
- ComfyUI custom-node registry
