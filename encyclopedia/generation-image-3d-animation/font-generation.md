# Font generation

*Family: [Generation: image, 3D & animation](README.md) · 14 entries · maturity: early · researched 2026-12-02*

Creates new typefaces or completes missing glyphs from a few reference characters, a handwriting sheet or a text description, and packages them as installable fonts.

**Uses:** Turning handwriting into a real font; Completing CJK fonts that miss thousands of characters; Style-transfer from a few sample glyphs; Generating variable-font axes; Quick brand or game fonts

## State of play

Neural font generation is dominated by few-shot Chinese/Korean research: you give a handful of style glyphs and the model draws the other thousands (MX-Font, LF-Font, DG-Font, VQ-Font, CF-Font, DA-Font, FontDiffuser, ALD-Font, HanziGen). Almost all output bitmaps; turning them into vector outlines still goes through Potrace and FontForge. True vector-font models (DeepVecFont-v2, VecFusion, FlowVecFont, VecGlypher) exist but the newest are either unreleased or too big (VecGlypher is 27B). The tools people actually use for handwriting-to-font are classical: photo, threshold, Potrace, FontForge/fontTools (draw-your-font, handwrite). Most research weights are non-commercial or trained per font. A healthy Nov 2026 sign: many 2026 papers now release code (ActiveRef-FontGen, NIV, InkDiffuser).

## What's still missing

No open general-purpose vector-font model that runs in 16 GB (VecGlypher is 27B; FlowVecFont, VecFontLLM and FontCrafter have no code in my read). No packaged tool that goes from a few glyphs to a complete, kerned, installable font with a permissive licence; most weights are non-commercial or per-font.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ALD-Font](#ald-font) | neural-model | ? | ? | nvidia | No licence shown | active |
| [DA-Font](#da-font) | neural-model | ? | ? | nvidia | Apache-2.0 | maintained |
| [draw-your-font](#draw-your-font) | tool-app | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [FontForge](#fontforge) | tool-app | 0.2 GB | ≤16 GB | cpu, apple | GPL-3.0 | active |
| [fontTools](#fonttools) | library | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [handwrite](#handwrite) | tool-app | 0.1 GB | ≤16 GB | cpu | MIT | maintained |
| [HanziGen](#hanzigen) | neural-model | 4 GB | ≤16 GB | nvidia | Apache-2.0 (bundled resources such as the jf7000 character set may be CC BY-SA 4.0) | active |
| [InkDiffuser](#inkdiffuser) | neural-model | ? | ? | nvidia | No licence shown | active |
| [NIV (Neural Axis Variations)](#niv-neural-axis-variations) | neural-model | ? | ? | nvidia | NOASSERTION on GitHub; check repo | active |
| [clovaai few-shot font generation (MX-Font, LF-Font, DM-Font, FUNIT)](#clovaai-few-shot-font-generation-mx-font-lf-font-dm-font-funit) | neural-model | ? | ? | nvidia | MIT (FUNIT directory adapted from NVlabs) | stale |
| [DeepVecFont-v2](#deepvecfont-v2) | neural-model | ? | ? | nvidia | MIT | stale |
| [FontDiffuser](#fontdiffuser) | neural-model | ? | ? | nvidia | Non-commercial research only (contact the group for commercial use) | stale |
| [MX-Font++](#mx-font) | neural-model | ? | ? | nvidia | MIT | stale |
| [VQ-Font](#vq-font) | neural-model | ? | ? | nvidia | MIT (ICCV 2023 version) | stale |

## Entries

### ALD-Font

**neural-model** · by JayLee1002 · diffusion transformer on Stable Diffusion 2.1 weights params · memory need unknown · runs on nvidia · licence: No licence shown · released 2026-11 · active

- **What it does:** Architecture-level disentangled diffusion for few-shot Chinese font generation, no fine-tune needed (optional PEFT), published in Neural Networks.
- **Good at:** Newest few-shot diffusion approach with code.
- **Weak at:** You must train it yourself (no weights), four-GPU example command and a multi-stage pipeline; reference images must be named by character.
- **Research note (no link, unverified):** Tiny repo with a few stars; no reports.
- **Links:** [Repo](https://github.com/JayLee1002/ALD-Font) · [Paper](https://arxiv.org/abs/2602.18874)
- **Popularity:** 3 GitHub stars

### DA-Font

**neural-model** · by wrchen2001 · not stated params · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2025-07 · maintained

- **What it does:** ACM MM 2025 few-shot font generator with a dual-attention hybrid module for stroke accuracy and texture; sibling GC-Font (BMVC 2025) is also Apache-2.0.
- **Good at:** Recent, permissively licensed few-shot Chinese font research code.
- **Weak at:** Research code; footprint unknown.
- **Research note (no link, unverified):** No community reports read.
- **Links:** [Repo](https://github.com/wrchen2001/DA-Font) · [Paper](https://arxiv.org/abs/2509.16632)
- **Popularity:** 59 GitHub stars · licence on record: Apache-2.0

### draw-your-font

**tool-app** · by danilo-znamerovszkij · n/a (classical image processing; a vision LLM only labels letters) params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2026 · active

- **What it does:** Turns a photo of your handwriting into a TTF/WOFF/WOFF2 using adaptive thresholding, blob detection and Potrace; runs as a local Node CLI and the README says AI never draws the letters.
- **Good at:** No GPU, no uploads, MIT, you own the resulting font.
- **Weak at:** No kerning, ligatures or letter randomisation yet; single-variant font; unlabeled photos need labeling; examples are Latin only.
- **Research note (no link, unverified):** Nearly 900 stars; no independent reviews read in this pass.
- **Links:** [Repo](https://github.com/danilo-znamerovszkij/draw-your-font)
- **Popularity:** 896 GitHub stars · licence on record: MIT

### FontForge

**tool-app** · by FontForge project · needs about 0.2 GB of memory (estimate) · runs on cpu, apple · licence: GPL-3.0 · released unknown · active

- **What it does:** Free font editor that creates and converts OpenType, TrueType and UFO fonts; the usual last step after tracing or generating glyphs.
- **Good at:** Mature, scriptable, supports many formats; active development with thousands of commits.
- **Weak at:** Dated UI; about 1,000 open issues.
- **What people say:** Users use it to convert old Mac font files and to build and edit fonts, and it is available in most Linux repositories. It is described as the most evolved, feature-heavy free font editor, once clunky on macOS though one user says that has changed. One user used it to export smaller subsets of a large Chinese font.
- **Links:** [Repo](https://github.com/fontforge/fontforge)
- **Discussion:** [1](https://news.ycombinator.com/item?id=9709670) · [2](https://news.ycombinator.com/item?id=9314886) · [3](https://news.ycombinator.com/item?id=9314852) · [4](https://news.ycombinator.com/item?id=8025362)
- **Popularity:** 8,117 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “FontForge is a free (libre) font editor for Windows, Mac OS X and GNU+Linux.” [source](https://github.com/fontforge/fontforge)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Use it to create, edit and convert fonts in OpenType, TrueType, UFO, CID-keyed, Multiple Master, and many other formats.” [source](https://github.com/fontforge/fontforge)

### fontTools

**library** · by fontTools community · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · active

- **What it does:** Python library to read, edit and write font files; used to build and subset the fonts that generators produce.
- **Good at:** Foundation of Python font tooling; also used by clovaai font models to read fonts.
- **Weak at:** Low-level; no generation.
- **What people say:** People use fontTools to subset fonts, for example with pyftsubset to keep only the glyphs they need, and one reader found it works pretty well as a Python alternative to FontForge bindings. Another used it to composite a glyph at the font level rather than swapping characters in source. Its build speed has been a topic in the fontmake project.
- **Links:** [Repo](https://github.com/fonttools/fonttools)
- **Discussion:** [1](https://news.ycombinator.com/item?id=7810112) · [2](https://news.ycombinator.com/item?id=47285528) · [3](https://github.com/fonttools/fonttools/issues/1095)
- **Popularity:** 5,349 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49214426) · [2](https://news.ycombinator.com/item?id=45255082)

### handwrite

**tool-app** · by yashlamba · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · maintained

- **What it does:** Python tool that builds a font from a filled-in handwriting template using Potrace and FontForge (with an SVG-to-TTF converter).
- **Good at:** Simple, offline, accessible (README mentions dysgraphia).
- **Weak at:** Output quality and language coverage not stated; single style.
- **Links:** [Repo](https://github.com/yashlamba/handwrite)
- **Popularity:** 557 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/yashlamba/handwrite/issues/85) · [2](https://github.com/yashlamba/handwrite/pull/62)

### HanziGen

**neural-model** · by wangwenho · latent diffusion with VQ-VAE (trained per font) params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 (bundled resources such as the jf7000 character set may be CC BY-SA 4.0) · released 2026-07 · active

- **What it does:** Analyses which Han characters a font lacks, trains a small latent diffusion model on that font's glyphs plus a reference font, generates the missing glyphs and converts them to SVG for FontForge.
- **Good at:** Real practical workflow with only 4 GB VRAM; font completion rather than style transfer.
- **Weak at:** Not a general model: each target font needs its own training; no weights provided; complex characters may show broken strokes.
- **What people say:** Users on GitHub say it works better than expected for many characters, and they want other reference fonts such as Source Han Sans and Plangothic, though one hit an error after swapping the reference font under WSL. Reported problems include broken structure on complex, many-stroke characters (one asks whether higher resolution would help), and a Pillow text-shaping issue that renders some glyphs as the wrong character in the dataset, which switching to the basic layout engine avoids. Someone training on calligraphy glyphs on a 6GB laptop GPU saw rising validation loss, overfitting and collapsed character structure, and is now asking whether a bigger dataset or a different reference font would help.
- **Links:** [Repo](https://github.com/wangwenho/HanziGen)
- **Discussion:** [1](https://github.com/wangwenho/HanziGen/issues/2) · [2](https://github.com/wangwenho/HanziGen/issues/3) · [3](https://github.com/wangwenho/HanziGen/issues/7) · [4](https://github.com/wangwenho/HanziGen/issues/8) · [5](https://github.com/wangwenho/HanziGen/issues/11) · [6](https://github.com/wangwenho/HanziGen/issues/14)
- **Popularity:** 173 GitHub stars · licence on record: Apache-2.0

### InkDiffuser

**neural-model** · by JingVIPLab · not stated params · memory need unknown · runs on nvidia · licence: No licence shown · released 2026-05 · active

- **What it does:** One-shot Chinese calligraphy generator with a differentiable morphological loss for ink-stroke realism.
- **Good at:** Aims at brush calligraphy, which FontDiffuser-style models handle poorly.
- **Weak at:** Early; tiny repo.
- **Research note (no link, unverified):** No community reports read.
- **Links:** [Repo](https://github.com/JingVIPLab/Inkdiffuser) · [Paper](https://arxiv.org/abs/2605.05865)
- **Popularity:** 3 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Inkdiffuser is a PyTorch-based font generation and diffusion project focused on ink spread, stroke structure, and image quality evaluation.” [source](https://github.com/JingVIPLab/Inkdiffuser)
- **Discussions that name it:** [1](https://github.com/JingVIPLab/Inkdiffuser/issues/1)

### NIV (Neural Axis Variations)

**neural-model** · by ndvbd · not stated params · memory need unknown · runs on nvidia · licence: NOASSERTION on GitHub; check repo · released 2026-03 · active

- **What it does:** Turns a static font into a variable font by predicting per-point displacements along design axes.
- **Good at:** Fills a niche nobody else covers: variable-font axes from a static font.
- **Weak at:** Research code; no outside reports.
- **Research note (no link, unverified):** No community reports read.
- **Links:** [Repo](https://github.com/ndvbd/NIV) · [Paper](https://arxiv.org/abs/2606.05261)
- **Popularity:** 22 GitHub stars

### clovaai few-shot font generation (MX-Font, LF-Font, DM-Font, FUNIT)

**neural-model** · by NAVER CLOVA · not stated params · memory need unknown · runs on nvidia · licence: MIT (FUNIT directory adapted from NVlabs) · released 2021 · stale

- **What it does:** Unified repo of few-shot font GANs: DM-Font for compositional scripts like Korean, LF-Font and MX-Font for Chinese-style components.
- **Good at:** Reference implementations that most later papers compare against.
- **Weak at:** No datasets or pretrained weights mentioned in the README; you collect your own fonts; Chinese needs code changes for DM-Font.
- **Research note (no link, unverified):** Still the starting point for newer work such as MX-Font++ (MIT).
- **Links:** [Repo](https://github.com/clovaai/fewshot-font-generation)
- **Popularity:** 275 GitHub stars
- **Discussions that name it:** [1](https://github.com/clovaai/fewshot-font-generation/issues/5) · [2](https://github.com/clovaai/fewshot-font-generation/issues/3) · [3](https://github.com/clovaai/fewshot-font-generation/issues/4) · [4](https://github.com/clovaai/fewshot-font-generation/issues/23)

### DeepVecFont-v2

**neural-model** · by Yizhi Wang et al. · not stated params · memory need unknown · runs on nvidia · licence: MIT · released 2023-03 · stale

- **What it does:** Transformer-based vector font synthesiser that produces Bezier outlines directly from a few reference glyphs, with a refinement stage.
- **Good at:** True vector output with control points instead of bitmaps.
- **Weak at:** Latin-style fonts only in the original; no updates since Dec 2023.
- **Research note (no link, unverified):** No community reports read.
- **Links:** [Repo](https://github.com/yizhiwang96/deepvecfont-v2)
- **Popularity:** 119 GitHub stars · licence on record: MIT

### FontDiffuser

**neural-model** · by SCUT / Lianwen Jin's group (yeungchenwa) · not stated params · memory need unknown · runs on nvidia · licence: Non-commercial research only (contact the group for commercial use) · released 2023-12 · stale

- **What it does:** One-shot font generation by diffusion: given one style reference image and a content glyph it renders unseen characters, with multi-scale content aggregation and a style contrastive module; shows Chinese-to-Korean transfer.
- **Good at:** One reference glyph is enough; handles complex characters and strong style changes better than GAN baselines.
- **Weak at:** Non-commercial; weights distributed through Google Drive and Baidu; pinned PyTorch 1.13 / CUDA 11.7; outputs bitmaps.
- **Research note (no link, unverified):** Spawned many small forks (handwriting-font pipelines, an MLX port and calligraphy variants), which suggests people use it for personal handwriting fonts.
- **Links:** [Repo](https://github.com/yeungchenwa/FontDiffuser) · [Paper](https://arxiv.org/abs/2312.12142)
- **Popularity:** 591 GitHub stars
- **Discussions that name it:** [1](https://github.com/yeungchenwa/FontDiffuser/issues/40) · [2](https://github.com/yeungchenwa/FontDiffuser/issues/67) · [3](https://github.com/yeungchenwa/FontDiffuser/issues/26) · [4](https://github.com/yeungchenwa/FontDiffuser/issues/62) · [5](https://github.com/yeungchenwa/FontDiffuser/issues/25)

### MX-Font++

**neural-model** · by stephensun11 · not stated params · memory need unknown · runs on nvidia · licence: MIT · released 2025-03 · stale

- **What it does:** Mixture of heterogeneous aggregation experts that improves content/style separation for unseen low-resource characters.
- **Good at:** Fixes MX-Font weaknesses on rare characters.
- **Weak at:** Small repo; no weights mentioned in my read.
- **Research note (no link, unverified):** No community reports read.
- **Links:** [Repo](https://github.com/stephensun11/MXFontpp) · [Paper](https://arxiv.org/abs/2503.02799)
- **Popularity:** 25 GitHub stars · licence on record: MIT

### VQ-Font

**neural-model** · by awei669 / Yaomingshuai · not stated params · memory need unknown · runs on nvidia · licence: MIT (ICCV 2023 version) · released 2023 · stale

- **What it does:** Few-shot font generation with structure-aware enhancement and quantization-based local similarity transfer.
- **Good at:** Keeps fine stroke details via a learned codebook.
- **Weak at:** Two separate repos (ICCV 2023 and AAAI 2024) with different maintainers; licence only checked on the first.
- **Research note (no link, unverified):** No community reports read.
- **Links:** [Repo](https://github.com/awei669/VQ-Font)
- **Popularity:** 158 GitHub stars · licence on record: MIT

## Where to watch

- arXiv cs.CV 'font generation' and ICDAR/ICCV tracks
- github.com/clovaai
- fontforge/fontforge and fonttools issues
- yeungchenwa (FontDiffuser) forks
- MFEK on GitHub for open glyph tooling
