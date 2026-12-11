# Sprite animation

*Family: [Generation: image, 3D & animation](README.md) · 11 entries · maturity: early · researched 2026-12-02*

Turns a still sprite or character description into walk cycles, attack frames or multi-direction sheets, using small autoregressive models, image/video LoRAs, or deterministic rig-and-warp tools.

**Uses:** Walk/run/attack cycles from one sprite; Four- or eight-direction character sheets; Ambient loops (fire, glow) on props; Unity or Godot sprite import

## State of play

There is no single mature open sprite-animation model. The practical options are (1) tiny autoregressive models that redraw a sprite turned or posed (pixelsprite AnimGPT), (2) FLUX.2 klein LoRAs that paint an entire 4x4 walk sheet in one image, (3) Wan 2.2 video LoRAs that animate a pixel image, and (4) deterministic rig-and-warp pipelines that move the original pixels so the palette never changes (AI Sprite Animation for Unity). Studios such as SpriteKiln and Dotsmith stitch these together. Pixel editors (Aseprite, Pixelorama, LibreSprite) remain where final frames are fixed by hand. Open problems are frame-to-frame palette consistency and commercial-safe training data.

## What's still missing

No open model produces consistent, commercially licensed multi-frame pixel animation with a locked palette. The best tools are either non-commercial (pixelsprite) or large video-model LoRAs that need clean-up.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AI Sprite Animation (Unity package)](#ai-sprite-animation-unity-package) | tool-app | 0.1 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [Aseprite](#aseprite) | tool-app | 0.2 GB | ≤16 GB | cpu | source-available EULA (paid binary; build from source for personal use) | active |
| [FLUX.2 klein 4B 2x2 Sprite Sheet LoRA](#flux2-klein-4b-2x2-sprite-sheet-lora) | neural-model | 8 GB | ≤16 GB | nvidia, apple | Apache-2.0 | active |
| [LibreSprite](#libresprite) | tool-app | 0.2 GB | ≤16 GB | cpu | GPL-2.0 | maintained |
| [pixel_spritesheet_4walk LoRAs (small and combat)](#pixel_spritesheet_4walk-loras-small-and-combat) | neural-model | 8 GB | ≤16 GB | nvidia, apple | Apache-2.0 | active |
| [Pixelorama](#pixelorama) | tool-app | 0.2 GB | ≤16 GB | cpu, browser | MIT | active |
| [pixelsprite AnimGPT v3](#pixelsprite-animgpt-v3) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, browser | CC-BY-NC-4.0 (non-commercial; trained on Qwen-Image outputs) | active |
| [spritehatch](#spritehatch) | tool-app | 12 GB | ≤16 GB | nvidia | MIT | active |
| [Wan Video Attack Sprite Animation LoRA](#wan-video-attack-sprite-animation-lora) | neural-model | ? | ? | nvidia | Apache-2.0 | maintained |
| [Wan2.2 Pixel Animate adapter](#wan22-pixel-animate-adapter) | neural-model | ? | ? | nvidia | Apache-2.0 | maintained |
| [Sprite-Sheet-Diffusion](#sprite-sheet-diffusion) | neural-model | 8.3 GB | ≤16 GB | nvidia | MIT (community re-host) | stale |

## Entries

### AI Sprite Animation (Unity package)

**tool-app** · by JatCool (community) · n/a (default method has no model) params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2026-10 · active

- **What it does:** A Unity editor package that animates a pixel sprite from one image using a bone rig that moves the original pixels (idle, walk, run, attack, jump), with optional AnimateDiff/ComfyUI methods; no pixel is redrawn by default.
- **Good at:** Keeps the sprite's own palette and hard edges; deterministic default method needs no GPU.
- **Weak at:** Unity only; AI methods need a local ComfyUI.
- **What people say:** One practitioner called the procedural approach very cool and planned to try it for background and tile creation in their own asset pipeline, asking whether it would also work for sprite animation.
- **Links:** [Repo](https://github.com/JatCool/AI-Sprite-Animation)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50218793)
- **Popularity:** 10 GitHub stars · licence on record: MIT

### Aseprite

**tool-app** · by Igara Studio (David Capello) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: source-available EULA (paid binary; build from source for personal use) · released 2014 · active

- **What it does:** The standard animated-sprite and pixel-art editor: frame timeline, onion skin, tilemaps and a Lua scripting API that AI plugins and MCP servers attach to.
- **Good at:** Hand-finishing frames; a large ecosystem of AI extensions (local diffusion in ComfyUI, MCP bridges).
- **Weak at:** Not a generator itself and not free or open source in the strict sense.
- **What people say:** Very widely used (41,000 GitHub stars); the open issue/PR threads concern a revamped scripting-permissions system and a standalone Lua engine, which matters for AI extensions.
- **Links:** [Repo](https://github.com/aseprite/aseprite) · [Home](https://www.aseprite.org)
- **Discussion:** [1](https://github.com/aseprite/aseprite/pull/5965)
- **Popularity:** 41,312 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Aseprite is a program to create animated sprites.” [source](https://github.com/aseprite/aseprite)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49449595) · [2](https://news.ycombinator.com/item?id=49429497) · [3](https://news.ycombinator.com/item?id=6294820)

### FLUX.2 klein 4B 2x2 Sprite Sheet LoRA

**neural-model** · by fal · LoRA on FLUX.2 klein 4B params · needs about 8 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** An image-to-image LoRA that turns a single object image into a consistent 2x2 multi-view sprite sheet (isometric, top-down, side views).
- **Good at:** Turnaround views of vehicles and props for 2D games or as multi-view input to 3D tools.
- **Weak at:** Views, not animation frames.
- **Research note (no link, unverified):** Over 100 likes; community re-trains already exist (e.g. a klein 9B-based tile LoRA).
- **Links:** [Hugging Face](https://huggingface.co/fal/flux-2-klein-4b-spritesheet-lora)
- **Family** (as declared on Hugging Face): adapter on [FLUX.2 klein 4B](../generation-image-3d-animation/text-to-image-general.md#flux2-klein-4b)
- **Popularity:** 112 Hugging Face likes · licence on record: apache-2.0

### LibreSprite

**tool-app** · by community · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: GPL-2.0 · released 2016 · maintained

- **What it does:** A free fork of the last GPLv2 Aseprite commit; animated sprite editor and pixel-art tool.
- **Good at:** Fully free software for sprite animation and pixel editing.
- **Weak at:** Lags behind current Aseprite features (no new scripting engine).
- **What people say:** The founding threads (purpose of the fork, wanting maintainers) have the most comments, reflecting an ongoing community effort to keep it alive.
- **Links:** [Repo](https://github.com/LibreSprite/LibreSprite)
- **Discussion:** [1](https://github.com/LibreSprite/LibreSprite/issues/1)
- **Popularity:** 8,917 GitHub stars · licence on record: GPL-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “LibreSprite is a free and open source program for creating and animating your sprites.” [source](https://github.com/LibreSprite/LibreSprite)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47275105) · [2](https://news.ycombinator.com/item?id=47282412)

### pixel_spritesheet_4walk LoRAs (small and combat)

**neural-model** · by svntax-dev (community) · LoRA (0.19 GB) on FLUX.2 klein base 4B params · needs about 8 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** LoRAs that paint a 4x4 spritesheet in one image: three walk frames each facing down, left, right and up plus a pose frame per row, for 32x32 characters; a sibling targets 32x48 combat sprites.
- **Good at:** Fast four-direction RPG character sheets from a text description; several community retrains exist (v2 appeared 2026-11).
- **Weak at:** Grid layout is fixed (4x4) and each frame still needs clean-up and palette snapping.
- **Research note (no link, unverified):** Among the most-downloaded sprite-sheet LoRAs (about 2,400 downloads) with multiple user re-uploads, which suggests people are actually using it.
- **Links:** [Hugging Face](https://huggingface.co/svntax-dev/pixel_spritesheet_4walk_small_lora_v1)
- **Family** (as declared on Hugging Face): adapter on [black-forest-labs/FLUX.2-klein-base-4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B)
- **Popularity:** 48 Hugging Face likes · 2,393 recent downloads · licence on record: apache-2.0

### Pixelorama

**tool-app** · by Orama Interactive · needs about 0.2 GB of memory (estimate) · runs on cpu, browser · licence: MIT · released 2019 · active

- **What it does:** An MIT-licensed pixel-art multitool built in Godot with animation timeline, tilemaps and extensions, including a Voxelorama extension that turns 2D pixel art into 3D voxel art.
- **Good at:** Free, scriptable and extensible; runs in a browser and on desktop.
- **Weak at:** Some performance complaints (high CPU use, GIF/APNG playback speed).
- **What people say:** About 11,000 stars; long-running issues include High CPU usage and a request for a Snap package.
- **Links:** [Repo](https://github.com/Orama-Interactive/Pixelorama)
- **Discussion:** [1](https://github.com/Orama-Interactive/Pixelorama/issues/85)
- **Popularity:** 11,283 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47273971) · [2](https://github.com/Orama-Interactive/Pixelorama/pull/723)

### pixelsprite AnimGPT v3

**neural-model** · by ihor-umanets (community) · 39M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: CC-BY-NC-4.0 (non-commercial; trained on Qwen-Image outputs) · released 2026-11 · active

- **What it does:** An autoregressive transformer that takes one 16/24/32 px sprite and draws it turned to another direction and doing an action (walk, run, punch, fly) frame by frame.
- **Good at:** Direction changes and short action strips from a single sprite with a tiny model that runs on CPU.
- **Weak at:** Tiny sprite sizes only and non-commercial licence.
- **Research note (no link, unverified):** Pairs with canvas v3 as an author-designed text-to-sprite-to-animation chain.
- **Links:** [Hugging Face](https://huggingface.co/ihor-umanets/pixelsprite-animgpt-v3)
- **Popularity:** 4 Hugging Face likes · 135 recent downloads · licence on record: cc-by-nc-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “A small autoregressive transformer (39.2M parameters) that takes one pixel-art character sprite and draws it turned to another direction and performing an action (walk, run, punch, fly, ...), frame by frame.” [source](https://huggingface.co/ihor-umanets/pixelsprite-animgpt-v3)

### spritehatch

**tool-app** · by ymc-crow (community) · n/a (Z-Image-Turbo on a 768x320 canvas) params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2026-11 · active

- **What it does:** Generates one pixel-art character in every direction with the same look by painting all views on one canvas with a pose lock, mirroring one side view, and downscaling to a 48 px sprite with palette voting.
- **Good at:** Direction consistency, which plain text-to-image fails at.
- **Weak at:** Single-frame turnarounds rather than animation; brand-new project.
- **Research note (no link, unverified):** The README explains why per-direction generation produces different characters, a complaint common in sprite workflows.
- **Links:** [Repo](https://github.com/ymc-crow/spritehatch)
- **Popularity:** licence on record: MIT

### Wan Video Attack Sprite Animation LoRA

**neural-model** · by Teluv (community) · LoRA on Wan2.2 TI2V-5B and I2V-A14B params · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2025-08 · maintained

- **What it does:** A LoRA that makes Wan 2.2 produce attack-style sprite animations from a reference image and a prompt, tested on both the 5B and 14B bases.
- **Good at:** Works with the lighter 5B text-image-to-video base, which is easier to fit on a consumer GPU.
- **Weak at:** Attack animations only; example set small.
- **Research note (no link, unverified):** Moderate uptake (about 600 downloads); card shows on/off comparisons rather than threads.
- **Links:** [Hugging Face](https://huggingface.co/Teluv/Wan_Video_Attack_Sprite_Animation)
- **Family** (as declared on Hugging Face): adapter on [Wan-AI/Wan2.2-I2V-A14B](https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B)
- **Popularity:** 21 Hugging Face likes · 597 recent downloads · licence on record: apache-2.0

### Wan2.2 Pixel Animate adapter

**neural-model** · by styly-agents (community) · LoRA rank 256 (2.3 GB) on Wan2.2 I2V A14B params · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2025-12 · maintained

- **What it does:** A LoRA for Wan 2.2 image-to-video trained on 226 pixel-art sprite animation clips (characters, spell VFX, attack cycles, idles) at 600x370, up to 2 seconds.
- **Good at:** Attack, idle and walk loops and VFX from a static pixel image in ComfyUI.
- **Weak at:** 14B base is heavy for 16 GB (needs offload or GGUF); output is video frames that need grid clean-up.
- **Research note (no link, unverified):** About 11,000 downloads; the practical path for people who want sprite motion without hand animating.
- **Links:** [Hugging Face](https://huggingface.co/styly-agents/Wan2-2-pixel-animate)
- **Popularity:** 24 Hugging Face likes · 10,484 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “A LoRA adapter for Wan 2.2 I2V (Image-to-Video) model, fine-tuned specifically for generating pixel art sprite animations from static images.” [source](https://huggingface.co/styly-agents/Wan2-2-pixel-animate)
- **When to use it, from the project's page** (picked by a model, not rewritten): “This LoRA is designed for Image-to-Video generation - transforming static pixel art characters into animated sprite sequences.” [source](https://huggingface.co/styly-agents/Wan2-2-pixel-animate)

### Sprite-Sheet-Diffusion

**neural-model** · by Hsieh, Zhang, Yan (research) · SD 1.5-family UNets (AnimateAnyone style) params · needs about 8.3 GB of memory (estimate) · runs on nvidia · licence: MIT (community re-host) · released 2024-12 · stale

- **What it does:** AnimateAnyone-style weights fine-tuned on game sprite data that animate a character from a pose sequence (arXiv 2412.03685).
- **Good at:** Pose-guided game-character animation on SD 1.5 hardware.
- **Weak at:** The pose guider was never released and the upstream issue is unanswered; a community member had to rescue the weights from a stale Drive link.
- **Research note (no link, unverified):** The re-host notes the authors only released files on Google Drive with dead README links, and that the pose guider issue (#3) is open and unanswered.
- **Links:** [Hugging Face](https://huggingface.co/fszontagh/sprite-sheet-diffusion) · [Repo](https://github.com/chenganhsieh/Sprite-Sheet-Diffusion) · [Paper](https://arxiv.org/abs/2412.03685)
- **Popularity:** 52 GitHub stars · 1 Hugging Face likes · licence on record: mit

## Where to watch

- huggingface.co/svntax-dev
- ComfyUI Wan 2.2 LoRA channels
- r/PixelArt and r/gamedev
- Aseprite scripting extensions
- github.com/topics/sprite-animation
