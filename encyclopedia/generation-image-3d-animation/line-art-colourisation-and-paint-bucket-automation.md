# Line-art colourisation and paint-bucket automation

*Family: [Generation: image, 3D & animation](README.md) · 9 entries · maturity: moving-fast · researched 2026-12-02*

Fills line art with colour automatically, either by matching regions to a reference character sheet or by propagating colours from keyframes across animation frames.

**Uses:** Automatic paint-bucket for 2D animation frames; Colouring manga or sketches from a reference image; Reference-based colouring of line-art video; Speeding up in-between colouring for indie animators

## State of play

BasicPBC (inclusion matching between line-art regions) is the dedicated paint-bucket model, while diffusion-based reference colourisers (Cobra, AniDoc, ColorizeDiffusion, LVCD) handle sketches and video. Several are non-commercial (BasicPBC's S-Lab licence, ColorizeDiffusion CC-BY-NC-SA). Older GAN-based tools (style2paints, AlacGAN, PaintsTorch) are unmaintained but still referenced. Classical segmentation (trapped-ball flood fill) and Krita's Colorize Mask remain the practical, controllable route. Memory ranges from a 16 GB-friendly lightweight BasicPBC to about 14 GB for AniDoc.

## What's still missing

No permissively licensed paint-bucket model equivalent to BasicPBC; reference-diffusion colourisers need about 14 GB and fixed clip lengths, and most are research code.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AniDoc](#anidoc) | neural-model | 14 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [BasicPBC](#basicpbc) | neural-model | 8 GB | ≤16 GB | nvidia | S-Lab License 1.0 (non-commercial) | maintained |
| [Cobra](#cobra) | neural-model | ? | ? | nvidia | Apache-2.0 | active |
| [ColorizeDiffusion](#colorizediffusion) | neural-model | ? | ? | nvidia | CC-BY-NC-SA 4.0 (non-commercial) | maintained |
| [Krita Colorize Mask and trapped-ball fill](#krita-colorize-mask-and-trapped-ball-fill) | classical-method | 1 GB | ≤16 GB | cpu, nvidia, amd, apple | GPL-3.0 (Krita); trapped-ball fill implemented in several repos | active |
| [manga-colorization-v2](#manga-colorization-v2) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | not stated | maintained |
| [AlacGAN](#alacgan) | neural-model | 4 GB | ≤16 GB | nvidia | MIT | stale |
| [LVCD](#lvcd) | neural-model | ? | ? | nvidia | not stated | stale |
| [style2paints](#style2paints) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | superseded |

## Entries

### AniDoc

**neural-model** · by Robbyant Research (Ant Group) / HKUST · SVD-based with ControlNet params · needs about 14 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-12 · maintained

- **What it does:** Colourises a 14-frame sketch sequence to match a reference character sheet, using CoTracker2 correspondence; the paper also targets sparse-sketch in-betweening.
- **Good at:** Keeps identity from a character sheet through large pose changes; Apache-2.0.
- **Weak at:** Sparse-sketch interpolation and training code still unreleased; fixed 14-frame clips; about 14 GB inference.
- **What people say:** Users asked for HF checkpoints and for the sparse-sketch interpolation code, and about long-video colourisation; the repo has not been pushed since April 2025.
- **Links:** [Repo](https://github.com/robbyant-research/AniDoc) · [Paper](https://arxiv.org/abs/2412.14173) · [Home](https://yihao-meng.github.io/AniDoc_demo)
- **Discussion:** [1](https://github.com/robbyant-research/AniDoc/issues/14) · [2](https://github.com/robbyant-research/AniDoc/issues/3)
- **Popularity:** 582 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/robbyant-research/AniDoc/issues/7) · [2](https://github.com/robbyant-research/AniDoc/issues/9)

### BasicPBC

**neural-model** · by Yuekun Dai et al. (NTU S-Lab) · matching network params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: S-Lab License 1.0 (non-commercial) · released 2024-03 · maintained

- **What it does:** Learning inclusion matching for animation paint-bucket colourisation: it segments line-art frames into regions and matches them to a colour-designed keyframe so colours are propagated automatically.
- **Good at:** Region-level colour propagation that preserves clean line art; a lightweight version handles 2K images on a 16 GB GPU; Colab demo available.
- **Weak at:** Non-commercial; line-art style or segmentation failures produce jagged output on some user clips.
- **What people say:** One user complained that output lines altered the style of his own animation and looked jagged; others ask how to prepare their own line drawings and what to do with the trapped-ball segmentation option.
- **Links:** [Hugging Face](https://huggingface.co/Kijai/BasicPBC_safetensors) · [Repo](https://github.com/ykdai/BasicPBC)
- **Discussion:** [1](https://github.com/ykdai/BasicPBC/issues/19) · [2](https://github.com/ykdai/BasicPBC/issues/12)
- **Popularity:** 311 GitHub stars

### Cobra

**neural-model** · by Zhuang et al. · diffusion transformer with causal sparse attention params · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2025-04 · active

- **What it does:** Efficient line-art colourisation with broader references (SIGGRAPH 2025): colours a sketch using many reference images with efficient causal sparse attention.
- **Good at:** Handles many reference pictures at once; Apache-2.0; Gradio interface.
- **Weak at:** VRAM not documented; early issues report import errors and a broken HF demo.
- **What people say:** Open issues include a feature request for a ComfyUI node and a note that the HF demo was broken.
- **Links:** [Repo](https://github.com/zhuang2002/Cobra) · [Paper](https://arxiv.org/abs/2504.12240) · [Home](https://zhuang2002.github.io/Cobra/)
- **Discussion:** [1](https://github.com/zhuang2002/Cobra/issues/3) · [2](https://github.com/zhuang2002/Cobra/issues/2)
- **Popularity:** 255 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Central to Cobra is a Causal Sparse DiT architecture, which leverages specially designed positional encodings, causal sparse attention, and Key-Value Cache to effectively manage long-context references and ensure color identity consistency.” [source](https://github.com/zhuang2002/Cobra)
- **Discussions that name it:** [1](https://github.com/zhuang2002/Cobra/issues/5)

### ColorizeDiffusion

**neural-model** · by tellurion-kanata · SD-based params · memory need unknown · runs on nvidia · licence: CC-BY-NC-SA 4.0 (non-commercial) · released 2023-01 · maintained

- **What it does:** Reference-based sketch colourisation with a diffusion model conditioned on an image prompt.
- **Good at:** Colours a sketch to match a reference picture's palette and style.
- **Weak at:** Non-commercial licence.
- **Research note (no link, unverified):** Small project (about 100 stars) updated March 2026.
- **Links:** [Repo](https://github.com/tellurion-kanata/colorizeDiffusion)
- **Popularity:** 99 GitHub stars
- **Discussions that name it:** [1](https://github.com/tellurion-kanata/colorizeDiffusion/issues/4) · [2](https://github.com/tellurion-kanata/colorizeDiffusion/issues/8) · [3](https://github.com/tellurion-kanata/colorizeDiffusion/issues/3) · [4](https://github.com/tellurion-kanata/colorizeDiffusion/issues/2)

### Krita Colorize Mask and trapped-ball fill

**classical-method** · by Krita team / classical CV · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: GPL-3.0 (Krita); trapped-ball fill implemented in several repos · released 2018 · active

- **What it does:** Krita's Colorize Mask uses scribbles and an edge-aware flood-fill to colour line art cleanly, and trapped-ball segmentation (as an option in BasicPBC) closes small gaps so paint-bucket fills do not leak.
- **Good at:** Predictable, controllable colouring with no model weights and no GPU.
- **Weak at:** Manual hints required; gaps in line art cause leaks.
- **What people say:** BasicPBC offers trapped-ball as a segmentation option and users hit errors when selecting it; the Krita tool is the standard no-AI approach.
- **Discussion:** [1](https://github.com/ykdai/BasicPBC/issues/12)

### manga-colorization-v2

**neural-model** · by qweasdd (community) · GAN-based, small params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: not stated · released 2022-06 · maintained

- **What it does:** Colourises black-and-white manga pages automatically with a GAN, optionally with colour hints.
- **Good at:** Runs fast on small GPUs or CPU for page-level colourisation.
- **Weak at:** No licence file; colours are muted and sometimes wrong.
- **What people say:** Users find it useful for colorizing manga pages but report odd colours when images are not 576 pixels wide, poor text legibility on large files, and a lack of usage docs. A macOS user hit an error from .DS_Store files in the input folder.
- **Links:** [Repo](https://github.com/qweasdd/manga-colorization-v2)
- **Discussion:** [1](https://github.com/qweasdd/manga-colorization-v2/issues/17) · [2](https://github.com/qweasdd/manga-colorization-v2/issues/21) · [3](https://github.com/qweasdd/manga-colorization-v2/issues/4) · [4](https://github.com/qweasdd/manga-colorization-v2/issues/10)
- **Popularity:** 278 GitHub stars
- **Discussions that name it:** [1](https://github.com/qweasdd/manga-colorization-v2/issues/25)

### AlacGAN

**neural-model** · by orashi · GAN-based params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2018 · stale

- **What it does:** User-guided deep anime line-art colourisation with conditional GANs and colour hint strokes.
- **Good at:** A compact reference implementation with hint support.
- **Weak at:** Unmaintained since 2018; low resolution.
- **Research note (no link, unverified):** About 90 stars; mainly historical.
- **Links:** [Repo](https://github.com/orashi/AlacGAN)
- **Popularity:** 90 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/orashi/AlacGAN/issues/2)

### LVCD

**neural-model** · by luckyhzt (academic) · video diffusion params · memory need unknown · runs on nvidia · licence: not stated · released 2024-09 · stale

- **What it does:** Reference-based line-art video colourisation with a video diffusion model that keeps colours temporally consistent.
- **Good at:** Consistent colours across frames from one coloured reference.
- **Weak at:** No licence; last push January 2025.
- **Research note (no link, unverified):** About 200 stars.
- **Links:** [Repo](https://github.com/luckyhzt/LVCD)
- **Popularity:** 202 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “We propose the first video diffusion framework for reference-based lineart video colorization.” “Unlike previous works that rely solely on image generative models to colorize lineart frame by frame, our approach leverages a large-scale pretrained video diffusion model to generate colorized animation videos.” “Firstly, we introduce Sketch-guided ControlNet which provides additional control to finetune an image-to-video diffusion model for controllable video synthesis, enabling the generation of animation videos conditioned on lineart.” [source](https://github.com/luckyhzt/LVCD)
- **Discussions that name it:** [1](https://github.com/luckyhzt/LVCD/issues/2) · [2](https://github.com/luckyhzt/LVCD/issues/7) · [3](https://github.com/luckyhzt/LVCD/issues/3) · [4](https://github.com/luckyhzt/LVCD/issues/11) · [5](https://github.com/luckyhzt/LVCD/issues/10)

### style2paints

**neural-model** · by lllyasviel · GAN-based params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2017 · superseded

- **What it does:** The well-known sketch-plus-style-to-paint GAN tool (V4 added user colour hints and shading).
- **Good at:** Historic quality for hinted sketch colouring; huge influence (about 18,000 stars).
- **Weak at:** No commits since August 2023; quality surpassed by diffusion methods.
- **Research note (no link, unverified):** Still the most-starred entry in the category, widely cited as the ancestor of ControlNet-style line-art colourisation.
- **Links:** [Repo](https://github.com/lllyasviel/style2paints)
- **Popularity:** 18,142 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Style2paints V4 is an AI driven lineart colorization tool.” [source](https://github.com/lllyasviel/style2paints)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=15373755) · [2](https://news.ycombinator.com/item?id=19081764)

## Where to watch

- github.com/ykdai
- github.com/robbyant-research
- HF Papers (line art colourisation)
- r/animation and r/StableDiffusion
- Krita Artists forum
