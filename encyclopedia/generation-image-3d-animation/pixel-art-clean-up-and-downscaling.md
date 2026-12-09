# Pixel-art clean-up and downscaling

*Family: [Generation: image, 3D & animation](README.md) · 10 entries · maturity: moving-fast · researched 2026-12-02*

Detects the true pixel grid in blurry or AI-generated pixel art and snaps it to clean pixels and a limited palette, or converts photos and renders into pixel art.

**Uses:** Fixing diffusion-model pixel art so it is real pixel art; Downscaling photos or 3D renders to sprites; Restoring resized pixel art screenshots; Preparing assets for game engines

## State of play

A wave of free tools appeared once diffusion models started producing 'fake' pixel art with misaligned grids and noisy colours: proper-pixel-art, unfake.js/unfake.py, Pixel Snapper, PixelOE and ComfyUI nodes. They work by detecting the grid, snapping, and quantising a palette, all on CPU in seconds. The recurring complaint is palette quantisation shifting or crushing colours, which every tool exposes as a colour-count option. Older classical tools (pyxelate, pixelit, Astropulse's pixeldetector) are still used for photo-to-pixel-art. A Hacker News commenter summed up the minimum for AI images as palette reduction plus square grid alignment.

## What's still missing

No tool reliably recovers the intended palette and detail from heavily blurred AI art without losing colours; this is where cleanup quality still depends on manual tuning.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [BetterPixelArtDownscale](#betterpixelartdownscale) | library | 0.1 GB | ≤16 GB | cpu | not stated | maintained |
| [ComfyUI-PixelArt-Unfaker](#comfyui-pixelart-unfaker) | tool-app | 0.1 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [Pixel Snapper (Sprite Fusion)](#pixel-snapper-sprite-fusion) | tool-app | 0.1 GB | ≤16 GB | browser, cpu | MIT | active |
| [pixeldetector (Astropulse) and ComfyUI-PixelArt-Detector](#pixeldetector-astropulse-and-comfyui-pixelart-detector) | library | 0.1 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [pixelit](#pixelit) | classical-method | 0.1 GB | ≤16 GB | browser | MIT | active |
| [PixelOE](#pixeloe) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [proper-pixel-art](#proper-pixel-art) | library | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [pyxelate](#pyxelate) | classical-method | 0.1 GB | ≤16 GB | cpu | MIT | maintained |
| [unfake.js / unfake.py](#unfakejs--unfakepy) | library | 0.1 GB | ≤16 GB | browser, cpu | MIT | active |
| [fixelart](#fixelart) | library | 0.1 GB | ≤16 GB | cpu | not checked | stale |

## Entries

### BetterPixelArtDownscale

**library** · by MidFord (community) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: not stated · released 2023-12 · maintained

- **What it does:** Python scripts for downscaling pixel art while keeping edges and fine detail sharp.
- **Good at:** A drop-in script for batch downscaling.
- **Weak at:** No licence; small project.
- **Research note (no link, unverified):** About 20 stars.
- **Links:** [Repo](https://github.com/MidFord/BetterPixelArtDownscale)
- **Popularity:** 20 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “A deterministic, silhouette-first pixel-art downscaler with matching Python and JavaScript implementations.” [source](https://github.com/MidFord/BetterPixelArtDownscale)

### ComfyUI-PixelArt-Unfaker

**tool-app** · by CalaKuad1 (community) · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2026-04 · active

- **What it does:** A ComfyUI custom node based on the unfake.js algorithm that turns blurry AI pixel art into true pixel art.
- **Good at:** Puts unfake-style grid detection inside a ComfyUI workflow.
- **Weak at:** Small project (about 20 stars).
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/CalaKuad1/ComfyUI-PixelArt-Unfaker)
- **Popularity:** 19 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “A custom node for ComfyUI that transforms "fake" or blurry AI-generated pixel art into true, crisp pixel art: one pixel per art pixel, aligned to the grid, with a limited palette and a transparent background.” [source](https://github.com/CalaKuad1/ComfyUI-PixelArt-Unfaker)

### Pixel Snapper (Sprite Fusion)

**tool-app** · by Hugo Duprez (Sprite Fusion) · needs about 0.1 GB of memory (estimate) · runs on browser, cpu · licence: MIT · released 2025-11 · active

- **What it does:** A free web tool and CLI that snaps blurry or inconsistently resized pixel art to a perfect grid with an adjustable number of colours.
- **Good at:** One-click grid snapping; MIT code with a CLI; fast growth (about 3,600 stars in a year).
- **Weak at:** Default palette reduction to 16 colours can be too aggressive; one report says a GPT-image input came out unrecognisable.
- **What people say:** A user found it 'wonderful' but the default colour reduction too aggressive; the author pointed to the colour-count slider and CLI parameter. On Hacker News a commenter recommended Spritefusion for testing AI tiles.
- **Links:** [Repo](https://github.com/Hugo-Dz/spritefusion-pixel-snapper) · [Home](https://www.spritefusion.com/pixel-snapper)
- **Discussion:** [1](https://github.com/Hugo-Dz/spritefusion-pixel-snapper/issues/3) · [2](https://news.ycombinator.com/item?id=50488244)
- **Popularity:** 3,630 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50488050) · [2](https://news.ycombinator.com/item?id=50232339) · [3](https://news.ycombinator.com/item?id=48535160) · [4](https://news.ycombinator.com/item?id=46537744) · [5](https://github.com/Hugo-Dz/spritefusion-pixel-snapper/issues/1)

### pixeldetector (Astropulse) and ComfyUI-PixelArt-Detector

**library** · by Astropulse / dimtoneff (community) · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023-05 · maintained

- **What it does:** Downscale and restore resized or corrupted pixel art; the ComfyUI nodes built on it add re-palette and downscale steps to SDXL pipelines.
- **Good at:** Drop-in clean-up inside a ComfyUI graph.
- **Weak at:** Core repo idle since April 2024; ComfyUI node breaks on upstream changes.
- **What people say:** Users report repeated import and dependency failures after ComfyUI updates, and the maintainer points to older ComfyUI commits as a workaround.
- **Links:** [Repo](https://github.com/Astropulse/pixeldetector)
- **Discussion:** [1](https://github.com/dimtoneff/ComfyUI-PixelArt-Detector/issues/8)
- **Popularity:** 371 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/Astropulse/pixeldetector/issues/1)

### pixelit

**classical-method** · by giventofly (community) · needs about 0.1 GB of memory (estimate) · runs on browser · licence: MIT · released 2019 · active

- **What it does:** A JavaScript browser library and web app that converts an image into pixel art with palette and scale controls.
- **Good at:** Instant, no-install pixelation in a web page.
- **Weak at:** Simple resample and palette mapping; no grid detection for fixing AI art.
- **What people say:** One user reported that a custom palette was not applied, so the output kept the source image colors.
- **Links:** [Repo](https://github.com/giventofly/pixelit) · [Home](https://giventofly.github.io/pixelit/)
- **Discussion:** [1](https://github.com/giventofly/pixelit/issues/7)
- **Popularity:** 1,791 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Javascript library to create pixel art from an image.” [source](https://github.com/giventofly/pixelit)
- **Discussions that name it:** [1](https://github.com/giventofly/pixelit/issues/15) · [2](https://github.com/giventofly/pixelit/issues/20) · [3](https://github.com/giventofly/pixelit/issues/42) · [4](https://github.com/giventofly/pixelit/issues/35)

### PixelOE

**library** · by KohakuBlueleaf · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2024-03 · maintained

- **What it does:** Detail-oriented pixelisation by contrast-aware outline expansion: converts any image to a chosen pixel size while keeping outlines and small features.
- **Good at:** Keeps small details visible when shrinking photos or renders to pixel art.
- **Weak at:** Install friction on newer Python versions.
- **What people say:** About 600 stars; ComfyUI wrappers, a browser port and a GLSL shader exist, suggesting wide reuse.
- **Links:** [Repo](https://github.com/KohakuBlueleaf/PixelOE)
- **Discussion:** [1](https://github.com/KohakuBlueleaf/PixelOE/issues/2)
- **Popularity:** 614 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “PixelOE is a Python library that generates high-quality pixel art from standard images using a novel, contrast-aware approach.” [source](https://github.com/KohakuBlueleaf/PixelOE)
- **Discussions that name it:** [1](https://github.com/KohakuBlueleaf/PixelOE/issues/17) · [2](https://github.com/KohakuBlueleaf/PixelOE/issues/9) · [3](https://github.com/KohakuBlueleaf/PixelOE/issues/7) · [4](https://github.com/KohakuBlueleaf/PixelOE/issues/3)

### proper-pixel-art

**library** · by Kenneth J. Allen (community) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2024-09 · active

- **What it does:** A Python tool (CLI and web upload) that detects the real pixel grid in blurry AI pixel art, images or video and snaps it to true pixels.
- **Good at:** Fixing fake-pixel output from diffusion models with no GPU; pushed the day of this check.
- **Weak at:** Palette quantisation can shift colours; a documented case shows colour drift even with a high colour count.
- **What people say:** One user found colours shifted and the author explained the trade-off between quantizer methods (fast octree versus k-means).
- **Links:** [Repo](https://github.com/KennethJAllen/proper-pixel-art) · [Home](https://pypi.org/project/proper-pixel-art/)
- **Discussion:** [1](https://github.com/KennethJAllen/proper-pixel-art/issues/12)
- **Popularity:** 617 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/KennethJAllen/proper-pixel-art/issues/69)

### pyxelate

**classical-method** · by sedthh (community) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2020 · maintained

- **What it does:** A Python class that downsamples a photo to pixel art using histogram-of-gradients patching and Bayesian Gaussian-mixture palette fitting.
- **Good at:** No neural net, predictable output, works offline on any CPU; about 1,700 stars.
- **Weak at:** Aimed at photos rather than repairing AI output; slower than newer tools; hard to set up for non-Python users.
- **What people say:** Beginner issue threads show non-Python users struggling with installation.
- **Links:** [Repo](https://github.com/sedthh/pyxelate)
- **Discussion:** [1](https://github.com/sedthh/pyxelate/issues/23)
- **Popularity:** 1,720 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Super Pyxelate converts images to 8-bit pixel art.” “Pyxelate downsamples images by (iteratively) dividing it to 3x3 tiles and calculating the orientation of edges inside them.” [source](https://github.com/sedthh/pyxelate)
- **Discussions that name it:** [1](https://github.com/sedthh/pyxelate/issues/19)

### unfake.js / unfake.py

**library** · by Eugeniy Smirnov (jenissimo) / Benjamin Paine · needs about 0.1 GB of memory (estimate) · runs on browser, cpu · licence: MIT · released 2025-07 · active

- **What it does:** Browser (unfake.js) and Python (unfake.py, partly Rust-accelerated) tools that detect scale, downscale and re-palette fake or blurry AI pixel art and vector images into pixel-perfect art; also wrapped as ComfyUI nodes.
- **Good at:** Runs fully in the browser; several downscale methods (dominant, median, mode, mean, content-adaptive); maintainer ships requested options quickly.
- **Weak at:** Quality depends on picking the right downscale method per image.
- **What people say:** Over 1,000 stars; a GIGAZINE article and several DEV posts describe it as the go-to fixer; the maintainer raised the colour cap to 1024 within a day of a request.
- **Links:** [Repo](https://github.com/jenissimo/unfake.js) · [Home](https://jenissimo.itch.io/unfaker)
- **Discussion:** [1](https://github.com/jenissimo/unfake.js/issues/2) · [2](https://dev.to/jenissimo/how-to-tame-your-ai-pixel-art-3pk5)
- **Popularity:** 1,004 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/jenissimo/unfake.js/pull/1)

### fixelart

**library** · by golota60 (community) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: not checked · released 2023 · stale

- **What it does:** A small library the author wrote to clean up Midjourney pixel art by splitting the image into blocks and applying one of several block strategies (average, majority, threshold).
- **Good at:** User-selectable block strategies per art style.
- **Weak at:** The research did not find a repo link in the sources checked.
- **What people say:** The author notes that for each style a different algorithm shines and that other pixel-art libraries did not allow customising behaviour.
- **Links:** [Home](https://dev.to/golota60/fixing-ai-generated-pixelart-32mg)
- **Discussion:** [1](https://dev.to/golota60/fixing-ai-generated-pixelart-32mg)

## Where to watch

- github.com/jenissimo and KennethJAllen
- r/PixelArt and r/StableDiffusion
- itch.io pixel-art tool tags
- dev.to pixel-art posts
