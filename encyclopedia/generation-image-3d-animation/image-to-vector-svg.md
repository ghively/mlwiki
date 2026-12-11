# Image to vector (SVG)

*Family: [Generation: image, 3D & animation](README.md) · 12 entries · maturity: moving-fast · researched 2026-12-02*

Converts a raster image (logo, icon, illustration, scan) into clean, editable SVG paths, either by tracing pixels or by a model that writes SVG code.

**Uses:** Logo and icon clean-up; Laser cutting, vinyl and CNC from bitmaps; Scaling pixel art and scans; Editable illustrations for design tools; Diagram and chart redraws

## State of play

Two worlds exist side by side. Classical tracers (Potrace, AutoTrace, VTracer) are fast, tiny, run anywhere including the browser, and are what most people actually use. Since 2024 vision-language models that write SVG have appeared: StarVector (1B/8B, Apache-2.0), OmniSVG 1.1 (Qwen-VL based, 4B about 16 GB), and in Dec 2026 Baidu's Unlimited-SVG, a 3B mixture-of-experts model (0.5B active, MIT, built on DeepSeek-OCR) that rewrites images up to 2048 px into structured SVG with outputs over 10,000 tokens. GGUF builds exist for llama.cpp, Ollama and LM Studio. Neural output is more semantic and layered than tracing, but it can hallucinate, loop under greedy decoding on photos and old scans, and be slow. Open problems: photographs, faithful colour gradients, duplicate ids and broken renderers, and tools for comparing fidelity honestly.

## What's still missing

No small open model that handles photographs into clean layered SVG with colour accuracy; neural tools are weak on gradients, text and dense art, and there is no open fidelity checker that renders and compares SVGs across resvg, browsers and Inkscape. Tracing tools remain better for scans and line art.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AutoTrace](#autotrace) | classical-method | 50 MB | ≤16 GB | cpu | GPL-2.0 | maintained |
| [OmniSVG 1.1 (4B)](#omnisvg-11-4b) | neural-model | 16 GB | ≤16 GB | nvidia | Apache-2.0 model; MMSVG dataset is CC BY-NC-SA 4.0 | active |
| [OpenVector](#openvector) | tool-app | 0.1 GB | ≤16 GB | browser, cpu, apple, amd, nvidia | AGPL-3.0 (Qt-derived parts need LGPL review) | active |
| [png2svg](#png2svg) | classical-method | 50 MB | ≤16 GB | cpu | BSD-3-Clause | maintained |
| [Potrace](#potrace) | classical-method | 50 MB | ≤16 GB | cpu, browser | GPL-2.0 (the reason SVGcode and similar tools are GPL) | maintained |
| [SVGcode](#svgcode) | tool-app | 0.1 GB | ≤16 GB | browser | GPL-2.0 | active |
| [SVGFaith-Decomposer](#svgfaith-decomposer) | neural-model | 7 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 | active |
| [Unlimited-SVG](#unlimited-svg) | neural-model | 8 GB | ≤16 GB | nvidia, cpu, apple | MIT | active |
| [VTracer](#vtracer) | classical-method | 0.1 GB | ≤16 GB | cpu, browser, apple, nvidia, amd | MIT | active |
| [DiffVG](#diffvg) | library | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | stale |
| [PyTorch-SVGRender (LIVE, CLIPasso, SVGDreamer and others)](#pytorch-svgrender-live-clipasso-svgdreamer-and-others) | library | ? | ? | nvidia | MPL-2.0 | stale |
| [StarVector (1B and 8B im2svg)](#starvector-1b-and-8b-im2svg) | neural-model | 3 GB | ≤16 GB | nvidia | Apache-2.0 | stale |

## Entries

### AutoTrace

**classical-method** · by autotrace community · needs about 50 MB of memory (estimate) · runs on cpu · licence: GPL-2.0 · released 2002 · maintained

- **What it does:** Bitmap-to-vector converter with colour quantization and centerline tracing options, still updated in Dec 2026.
- **Good at:** Centerline mode traces strokes instead of outlines, useful for line drawings and CNC.
- **Weak at:** Output paths are less polished than Potrace for clean art; GPL.
- **What people say:** Users describe AutoTrace as a long-standing 1999-era tool whose centerline mode can do in one command what an LLM spent many tokens attempting. It is seen as entrenched in its niche alongside Inkscape. A recent patch adds an off-by-default option to trace anti-aliased artwork as hard edges.
- **Links:** [Repo](https://github.com/autotrace/autotrace)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46741209) · [2](https://news.ycombinator.com/item?id=47282256) · [3](https://github.com/autotrace/autotrace/pull/397)
- **Popularity:** 759 GitHub stars · licence on record: GPL-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “AutoTrace is a program for converting bitmap images to vector graphics.” [source](https://github.com/autotrace/autotrace)

### OmniSVG 1.1 (4B)

**neural-model** · by OmniSVG team · 4B (built on Qwen2.5-VL-3B); an 8B variant also exists params · needs about 16 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 model; MMSVG dataset is CC BY-NC-SA 4.0 · released 2025-12 · active

- **What it does:** Unified SVG generator that makes icons through detailed illustrations from text or an image; 4B needs about 16 GB (7.6 GB download), the 8B about 26 GB.
- **Good at:** Handles more complex illustrations than StarVector; GGUF community builds and ComfyUI wrapper exist.
- **Weak at:** 4B sits at the edge of 16 GB; about 83 s for 4096 tokens; needs the Cairo system library and older CUDA/PyTorch pins.
- **What people say:** Reactions in the GitHub issues are mostly enthusiasm about the open-sourcing, plus requests for training code so people can finetune it and questions about how SVG tokenization works. One user reported trouble getting good image-to-SVG results locally, even on the demo's own example images, and another flagged a mislabeled entry in the MMSVG-Illustration dataset.
- **Links:** [Hugging Face](https://huggingface.co/OmniSVG/OmniSVG1.1_4B) · [Repo](https://github.com/OmniSVG/OmniSVG)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen2.5-VL-3B](../vision/video-question-answering-small-video-llms.md#qwen25-vl-3b)
- **Discussion:** [1](https://github.com/OmniSVG/OmniSVG/issues/7) · [2](https://github.com/OmniSVG/OmniSVG/issues/35) · [3](https://github.com/OmniSVG/OmniSVG/issues/9) · [4](https://github.com/OmniSVG/OmniSVG/issues/17) · [5](https://github.com/OmniSVG/OmniSVG/issues/15)
- **Popularity:** 2,681 GitHub stars · 15 Hugging Face likes · 1,042 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “OmniSVG is the first family of end-to-end multimodal SVG generators that leverage pre-trained Vision-Language Models (VLMs), capable of generating complex and detailed SVGs, from simple icons to intricate anime characters.” [source](https://huggingface.co/OmniSVG/OmniSVG1.1_4B)
- **Discussions that name it:** [1](https://github.com/OmniSVG/OmniSVG/issues/14)

### OpenVector

**tool-app** · by Microck · needs about 0.1 GB of memory (estimate) · runs on browser, cpu, apple, amd, nvidia · licence: AGPL-3.0 (Qt-derived parts need LGPL review) · released 2026 · active

- **What it does:** One shared Rust engine behind a web editor, desktop app, CLI and Node library that traces images and exports SVG, PDF, EPS, AI, DXF and EMF with palette control and background removal.
- **Good at:** Local tracing in the browser with batch conversion and many export formats.
- **Weak at:** Does not say which tracing library it uses; AGPL.
- **Research note (no link, unverified):** New project, over 650 stars.
- **Links:** [Repo](https://github.com/Microck/openvector)
- **Popularity:** 673 GitHub stars · licence on record: AGPL-3.0

### png2svg

**classical-method** · by xyproto · needs about 50 MB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released unknown · maintained

- **What it does:** Converts small PNGs to SVG Tiny 1.2 by rectangle and colour-run merging, aimed at pixel art and icons.
- **Good at:** Exact pixel-faithful output for tiny images.
- **Weak at:** Not for photos or smooth art; produces rectangle-based vectors.
- **What people say:** Users report generated SVGs look semi-transparent in some viewers, and ask for a Debian package, Apple Silicon builds, and a user-set colour count, since the colour limit is fixed. One user said they used a web converter instead for that colour control. A contributor praised the tool and added a macOS binary release.
- **Links:** [Repo](https://github.com/xyproto/png2svg)
- **Discussion:** [1](https://github.com/xyproto/png2svg/issues/1) · [2](https://github.com/xyproto/png2svg/issues/4) · [3](https://github.com/xyproto/png2svg/issues/3) · [4](https://github.com/xyproto/png2svg/issues/5) · [5](https://github.com/xyproto/png2svg/pull/7)
- **Popularity:** 362 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “Go module and command line utility for converting small PNG images to SVG Tiny 1.2.” [source](https://github.com/xyproto/png2svg)
- **When to use it, from the project's page** (picked by a model, not rewritten): “The conversion may be useful if you have a small PNG image or icons at sizes around 32x32, and wish to scale them up and print them out without artifacts.” [source](https://github.com/xyproto/png2svg)

### Potrace

**classical-method** · by Peter Selinger · needs about 50 MB of memory (estimate) · runs on cpu, browser · licence: GPL-2.0 (the reason SVGcode and similar tools are GPL) · released 2001 · maintained

- **What it does:** The classic bitmap-to-vector tracer for black-and-white shapes, ported to JS, Python and WebAssembly; the engine inside Inkscape's Trace Bitmap and many font tools.
- **Good at:** Smooth, compact paths from clean line art, scans and silhouettes.
- **Weak at:** Two-colour only by itself; colour needs layering tricks; GPL.
- **What people say:** Referenced in SVGcode's README as the tool it compiled to WebAssembly; multi-colour wrappers like btk/vectorizer are built on it.
- **Links:** [Repo](https://github.com/skyrpex/potrace)
- **Discussion:** [1](https://github.com/tomayac/SVGcode)
- **Popularity:** 372 GitHub stars · licence on record: GPL-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9523534) · [2](https://news.ycombinator.com/item?id=9501901) · [3](https://news.ycombinator.com/item?id=9501057) · [4](https://news.ycombinator.com/item?id=9500687) · [5](https://news.ycombinator.com/item?id=9500442) · [6](https://news.ycombinator.com/item?id=7435553)

### SVGcode

**tool-app** · by Thomas Steiner (tomayac) · needs about 0.1 GB of memory (estimate) · runs on browser · licence: GPL-2.0 · released 2021 · active

- **What it does:** Progressive Web App that converts colour bitmaps to colour SVG in the browser using Potrace compiled to WebAssembly and svgo optimisation.
- **Good at:** No upload, nothing to install; modern file-handling APIs.
- **Weak at:** GPL-2.0 from Potrace; limited controls compared with desktop tools.
- **Research note (no link, unverified):** A widely used no-install option (over 1,100 stars).
- **Links:** [Repo](https://github.com/tomayac/SVGcode)
- **Popularity:** 1,109 GitHub stars · licence on record: GPL-2.0
- **Discussions that name it:** [1](https://github.com/tomayac/SVGcode/pull/72) · [2](https://github.com/tomayac/SVGcode/pull/53) · [3](https://github.com/tomayac/SVGcode/issues/51) · [4](https://github.com/tomayac/SVGcode/pull/67)

### SVGFaith-Decomposer

**neural-model** · by Yukinonooo · 9B (Qwen3.5-9B base) params · needs about 7 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** Fine-tune of Qwen3.5-9B tagged text-to-SVG with a scene-graph/faithfulness focus (arXiv 2611.06048); GGUF quants run from about 4 GB (Q2) to 9.9 GB (Q8), with Q4_K_M at 5.9 GB.
- **Good at:** Small GGUFs for llama.cpp-style runtimes; Apache-2.0.
- **Weak at:** Model card gives little detail; the research did not verify image-to-SVG ability, only the text-to-SVG tags.
- **Research note (no link, unverified):** About 1,000 downloads of the static GGUF quants in the first weeks.
- **Links:** [Hugging Face](https://huggingface.co/mradermacher/SVGFaith-Decomposer-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Yukinonooo/SVGFaith-Decomposer](https://huggingface.co/Yukinonooo/SVGFaith-Decomposer)
- **Popularity:** 1,075 recent downloads · licence on record: apache-2.0

### Unlimited-SVG

**neural-model** · by Baidu · 3B total, about 0.5B active (mixture-of-experts) params · needs about 8 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: MIT · released 2026-12 · active

- **What it does:** Multimodal model built on DeepSeek-OCR that redraws an image (up to 2048x2048, 1024 vision tokens) as structured editable SVG, with greedy decoding for diagrams and charts and higher temperature for photos.
- **Good at:** Long outputs (often over 10,000 tokens), thin strokes and small text kept; community GGUF builds for llama.cpp, Ollama and LM Studio and several ComfyUI nodes appeared within days.
- **Weak at:** Official examples need x86-64 Linux, an NVIDIA BF16 GPU and a vLLM install that patches site-packages (footprint figure is an estimate from the 3B size, not published); greedy decoding loops on old posters and some icons; duplicate ids break some renderers.
- **What people say:** A ComfyUI node author reported greedy repetition loops on scanned 1930s posters and a Tango icon, flat illustrations being fine, and duplicate ids that make resvg drop fills. A user of a community ZeroGPU studio reported notches in a capybara illustration's ears and heavily simplified gradients.
- **Links:** [Hugging Face](https://huggingface.co/baidu/Unlimited-SVG) · [Repo](https://github.com/baidu/Unlimited-SVG)
- **Discussion:** [1](https://github.com/baidu/Unlimited-SVG/issues/8) · [2](https://github.com/baidu/Unlimited-SVG/issues/16)
- **Popularity:** 2,159 GitHub stars · 1,580 Hugging Face likes · 20,060 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50726010)

### VTracer

**classical-method** · by Vision Cortex · needs about 0.1 GB of memory (estimate) · runs on cpu, browser, apple, nvidia, amd · licence: MIT · released unknown · active

- **What it does:** Rust raster-to-SVG converter that handles colour images with a linear-time pipeline (unlike Potrace's black-and-white optimal polygon search); desktop apps, CLI, Python binding and a WebAssembly npm package.
- **Good at:** Fast, colour-aware, permissive licence, and a lot of other tools wrap it.
- **Weak at:** Tracing only: produces many small paths rather than semantic shapes; no docs on quality trade-offs; issues are disabled on GitHub.
- **What people say:** Users pair VTracer with image generators to turn simple graphics, such as line drawings or images with few colours, into SVGs, and find its colour-limit settings help. Practitioners still often clean up the trace by hand in Inkscape, and one says AI tools that just wrap VTracer or Potrace do not give clean control points.
- **Links:** [Repo](https://github.com/visioncortex/vtracer)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49780386) · [2](https://news.ycombinator.com/item?id=48683242) · [3](https://news.ycombinator.com/item?id=46797308) · [4](https://news.ycombinator.com/item?id=43616343) · [5](https://news.ycombinator.com/item?id=50075554)
- **Popularity:** 7,683 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “It can vectorize graphics and photographs and trace the curves to output compact vector files.” [source](https://github.com/visioncortex/vtracer)
- **When to use it, from the project's page** (picked by a model, not rewritten): “VTracer is originally designed for processing high resolution scans of historic blueprints up to gigapixels.” [source](https://github.com/visioncortex/vtracer)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49781651)

### DiffVG

**library** · by Tzu-Mao Li · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2020 · stale

- **What it does:** Differentiable rasterizer for 2D vector graphics, the foundation for optimisation-based vectorisers (LIVE, CLIPasso, VectorFusion): you fit paths to a target image by gradient descent.
- **Good at:** Mathematically faithful vectorisation controlled by path count; the building block behind many papers.
- **Weak at:** Slow per-image optimisation; fiddly build with submodules and old Python 3.7 instructions; 62 open issues.
- **Research note (no link, unverified):** Used as the base layer by PyTorch-SVGRender, which packages LIVE, CLIPasso, VectorFusion and SVGDreamer.
- **Links:** [Repo](https://github.com/BachiLi/diffvg)
- **Popularity:** 1,297 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/BachiLi/diffvg/issues/12) · [2](https://github.com/BachiLi/diffvg/issues/37) · [3](https://github.com/BachiLi/diffvg/issues/3) · [4](https://github.com/BachiLi/diffvg/issues/27) · [5](https://github.com/BachiLi/diffvg/issues/47) · [6](https://news.ycombinator.com/item?id=24959760)

### PyTorch-SVGRender (LIVE, CLIPasso, SVGDreamer and others)

**library** · by ximinng · memory need unknown · runs on nvidia · licence: MPL-2.0 · released 2023-12 · stale

- **What it does:** Collection of differentiable-rendering vectorisers: image vectorisation (DiffVG, LIVE, CLIPasso, CLIPascene) and text-to-SVG (VectorFusion, DiffSketcher, SVGDreamer, Word-As-Image).
- **Good at:** One place to run many research vectorisers.
- **Weak at:** Stable Diffusion based methods need model downloads; xFormers install issues; layout pipeline unfinished.
- **What people say:** One commenter suggests PyTorch-SVGRender as a self-hosted option that can run on your own GPU, though they were not sure runnable weights had been released for the newest follow-up model.
- **Links:** [Repo](https://github.com/ximinng/PyTorch-SVGRender)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43787091)
- **Popularity:** 499 GitHub stars · licence on record: MPL-2.0
- **Discussions that name it:** [1](https://github.com/ximinng/PyTorch-SVGRender/issues/1) · [2](https://github.com/ximinng/PyTorch-SVGRender/issues/12) · [3](https://github.com/ximinng/PyTorch-SVGRender/issues/17) · [4](https://github.com/ximinng/PyTorch-SVGRender/issues/20) · [5](https://github.com/ximinng/PyTorch-SVGRender/issues/23)

### StarVector (1B and 8B im2svg)

**neural-model** · by StarVector authors (joanrod and collaborators) · 1B and 8B params · needs about 3 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2023-12 · stale

- **What it does:** Vision-language model trained on SVG-Stack that generates SVG code from images or text. Not for natural photos or illustrations.
- **Good at:** Good on icons, logos, diagrams and simple vector art; GGUF community builds exist for the 1B and 8B.
- **Weak at:** Model card says it will not work for natural images or illustrations; installation is fragile (strict requirements, flash-attn); footprint figure is an estimate from 1B in fp16.
- **What people say:** GitHub issues describe days of dependency debugging, tensor-size mismatches and white-image outputs; one user said quality was far below the paper's after finally running it.
- **Links:** [Hugging Face](https://huggingface.co/starvector/starvector-1b-im2svg) · [Repo](https://github.com/joanrod/star-vector) · [Paper](https://arxiv.org/abs/2312.11556)
- **Discussion:** [1](https://github.com/joanrod/star-vector/issues/73)
- **Popularity:** 4,659 GitHub stars · 204 Hugging Face likes · 3,151 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The StarVector architecture integrates an image encoder and a Large Language Model (LLM) Adapter to generate SVG code from both image and text inputs.” [source](https://huggingface.co/starvector/starvector-1b-im2svg)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Note: StarVector models will not work for natural images or illustrations, as they have not been trained on those images.” [source](https://huggingface.co/starvector/starvector-1b-im2svg)
- **Discussions that name it:** [1](https://github.com/joanrod/star-vector/issues/19) · [2](https://github.com/joanrod/star-vector/issues/12) · [3](https://github.com/joanrod/star-vector/issues/8)

## Where to watch

- github.com/baidu/Unlimited-SVG and its ComfyUI forks
- github.com/OmniSVG and starvector orgs on Hugging Face
- visioncortex repos
- r/graphic_design and r/svg for tooling threads
- arXiv cs.CV 'SVG generation' listings
- Inkscape tracing issues
