# Text-to-CAD

*Family: [Long-tail domains](README.md) · 20 entries · maturity: early · researched 2026-12-02*

Turns a text description (or images or a point cloud) into an editable parametric CAD model, usually as runnable CadQuery, build123d or OpenSCAD code.

**Uses:** Generate a printable bracket or enclosure from a sentence; Turn multi-view renders into editable CadQuery; Let a local coder model plus a render-and-retry loop design simple parts

## State of play

The working approach is no longer a bespoke CAD-sequence network but a small code model that writes CadQuery or OpenSCAD, with an execution step that renders the part and feeds errors back. Dataset-driven fine-tunes exist from 0.5B to 7B (Text-to-CadQuery, CADEvolve, Zero-To-CAD from Autodesk AI Lab), and a long tail of hobbyist OpenSCAD fine-tunes of Qwen3.5-9B appeared in 2026. A new text-to-CAD benchmark paper says models cope with simple shapes and degrade badly with complex topology and advanced features. Weights from the research groups (CAD-Recode, cadrille) are non-commercial. Most polished products (CADAM, Zoo) rely on cloud LLM APIs, so for this catalog the useful pieces are the small fine-tunes plus the CadQuery, build123d and OpenSCAD libraries and agent loops that run locally.

## What's still missing

No open small model that reliably makes complex multi-feature parts from text; no agreed evaluation outside the new Text2CAD-Bench; most research weights are non-commercial; good local-only loop tooling is still hobbyist-grade.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [berkelium-qwen3-32b-cadquery-v1 (merged, Q4_K_M)](#berkelium-qwen3-32b-cadquery-v1-merged-q4_k_m) | neural-model | 21.5 GB | 32 GB class | nvidia, apple, amd, cpu | other (see card) | maintained |
| [build123d](#build123d) | library | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [C3D / C3Dv0 (Gemma 3n CadQuery fine-tune)](#c3d--c3dv0-gemma-3n-cadquery-fine-tune) | neural-model | 10 GB | ≤16 GB | apple, nvidia, cpu | unknown | maintained |
| [CAD-Recode v1.5](#cad-recode-v15) | neural-model | 3.5 GB | ≤16 GB | cpu, nvidia | CC-BY-NC-4.0 (weights, non-commercial) | maintained |
| [CADEvolve-RL1](#cadevolve-rl1) | neural-model | 2.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [CadQuery](#cadquery) | library | 0.5 GB | ≤16 GB | cpu | Apache-2.0 (GitHub detection is ambiguous) | active |
| [cadquery-qwen2.5-7b v5.3 hardened](#cadquery-qwen25-7b-v53-hardened) | neural-model | 5 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [cadrille](#cadrille) | neural-model | 4.5 GB | ≤16 GB | cpu, nvidia | CC-BY-NC-4.0 weights; Apache-2.0 code | maintained |
| [local-ai-cad-agent](#local-ai-cad-agent) | tool-app | ? | ? | cpu, nvidia | MIT | active |
| [OpenSCAD](#openscad) | library | 0.3 GB | ≤16 GB | cpu, browser | GPL-2.0-or-later (GitHub detection is ambiguous) | active |
| [OpenSCAD-Code-Qwen3.5-Preview](#openscad-code-qwen35-preview) | neural-model | 6.5 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [qwen2.5-coder-7b-cadquery](#qwen25-coder-7b-cadquery) | neural-model | 5.5 GB | ≤16 GB | nvidia, apple, cpu | CC-BY-NC-SA-4.0 (non-commercial) | maintained |
| [qwen3-vl-cadquery](#qwen3-vl-cadquery) | neural-model | 6 GB | ≤16 GB | nvidia, apple | Apache-2.0 | active |
| [Qwen3.5-9B-OpenSCAD-Instruct](#qwen35-9b-openscad-instruct) | neural-model | 6.5 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | maintained |
| [scadcoder-qwen3.5-9b](#scadcoder-qwen35-9b) | neural-model | 6.5 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | maintained |
| [text-to-cad agent plugin](#text-to-cad-agent-plugin) | tool-app | ? | ? | cpu | MIT | active |
| [Text-to-CadQuery (0.5B, 1.5B, 3B, 7B)](#text-to-cadquery-05b-15b-3b-7b) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, apple | no licence stated on cards; base Qwen2.5 (3B base uses the Qwen research licence) | active |
| [Zero-To-CAD-Qwen3-VL-2B](#zero-to-cad-qwen3-vl-2b) | neural-model | 2.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [SmolVLM-256M cadquery fine-tune](#smolvlm-256m-cadquery-fine-tune) | neural-model | 0.6 GB | ≤16 GB | cpu, phone, browser | unspecified | stale |
| [Text2CAD](#text2cad) | neural-model | ? | ? | nvidia, cpu | unclear (GitHub detects none; check LICENSE file) | stale |

## Entries

### berkelium-qwen3-32b-cadquery-v1 (merged, Q4_K_M)

**neural-model** · by community (Mhaquehaque) · 32B params · needs about 21.5 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: other (see card) · released 2026-10 · maintained

- **What it does:** Qwen3-32B fine-tuned to write CadQuery scripts from text prompts; community GGUF of the merged weights.
- **Good at:** Generating parametric CadQuery code for simple parts.
- **Weak at:** Single community fine-tune; no peer review; output needs checking by running the script.
- **Links:** [Hugging Face](https://huggingface.co/mradermacher/berkelium-qwen3-32b-cadquery-v1-merged-GGUF)
- **Family** (as declared on Hugging Face): adapter on [Mhaquehaque/berkelium-qwen3-32b-cadquery-v1-merged](https://huggingface.co/Mhaquehaque/berkelium-qwen3-32b-cadquery-v1-merged)
- **Popularity:** 320 recent downloads · licence on record: other

### build123d

**library** · by gumyr · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2022-07 · active

- **What it does:** Python CAD library on OpenCascade with a cleaner modern API than CadQuery; used by the text-to-cad agent plugin.
- **Good at:** Readable code, good for agents; builder mode and algebra mode
- **Weak at:** Smaller fine-tuned model ecosystem than CadQuery; one 32B build123d model exists but is too big for 16 GB
- **What people say:** Practitioners praise build123d's Pythonic math mode and say it is easy to plan a part with. Some pair it with an AI assistant, building the model step by step rather than in one shot, or use it alongside Fusion 360 or Onshape, noting that code-based CAD needs a different way of thinking.
- **Links:** [Repo](https://github.com/gumyr/build123d)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50570075) · [2](https://news.ycombinator.com/item?id=50357153) · [3](https://news.ycombinator.com/item?id=50356781) · [4](https://news.ycombinator.com/item?id=50415199)
- **Popularity:** 3,945 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Built on the \[Open Cascade\] geometric kernel, it provides a clean, fully Pythonic interface for creating precise models suitable for 3D printing, CNC machining, laser cutting, and other manufacturing processes.” “Designed for modern, maintainable CAD-as-code, build123d combines clear architecture with expressive, algebraic modelling.” [source](https://github.com/gumyr/build123d)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Built on the \[Open Cascade\] geometric kernel, it provides a clean, fully Pythonic interface for creating precise models suitable for 3D printing, CNC machining, laser cutting, and other manufacturing processes.” [source](https://github.com/gumyr/build123d)
- **Discussions that name it:** [1](https://github.com/gumyr/build123d/issues/1147)

### C3D / C3Dv0 (Gemma 3n CadQuery fine-tune)

**neural-model** · by Cxmpute (Joshua Okolo) · Gemma 3n params · needs about 10 GB of memory (estimate) · runs on apple, nvidia, cpu · licence: unknown · released 2025 · maintained

- **What it does:** Gemma 3n fine-tuned on about 48,000 text-to-CadQuery examples and published as GGUF and on Ollama, inside a fully local editor with a render server and viewer.
- **Good at:** Documents the end-to-end local loop: generate, execute, render, feed back errors
- **Weak at:** Semantic mismatches (a clamp that comes out as a bracket) only fixed by user iteration; around 10 GB RAM with a large context on Apple silicon
- **What people say:** The author found Replicad (JavaScript) failed with cloud models while Python CadQuery worked far better, and that dumping docs into big models was unreliable.
- **Links:** [Home](https://joshuaokolo.com/c3d)
- **Discussion:** [1](https://joshuaokolo.com/c3d)

### CAD-Recode v1.5

**neural-model** · by filaPro (ICCV 2025) · 1.5B params · needs about 3.5 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-NC-4.0 (weights, non-commercial) · released 2025-03 · maintained

- **What it does:** Reverse-engineers CAD code (CadQuery) from point clouds using a Qwen2-1.5B decoder with a point-cloud projector.
- **Good at:** Strong reference for point-cloud-to-parametric-code reconstruction
- **Weak at:** Non-commercial weights; takes point clouds not text; code licence is unclear on GitHub
- **What people say:** Users find the released demo gives unstable output on their own machines, and ask for the synthetic CadQuery dataset and data pipeline to be published. Requests include support for point clouds with more than 256 samples.
- **Links:** [Hugging Face](https://huggingface.co/filapro/cad-recode-v1.5) · [Repo](https://github.com/filaPro/cad-recode)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2-1.5B](https://huggingface.co/Qwen/Qwen2-1.5B)
- **Discussion:** [1](https://github.com/filaPro/cad-recode/issues/5) · [2](https://github.com/filaPro/cad-recode/issues/2) · [3](https://github.com/filaPro/cad-recode/issues/4)
- **Popularity:** 285 GitHub stars · 10 Hugging Face likes · 1,150 recent downloads · licence on record: cc-by-nc-4.0
- **Discussions that name it:** [1](https://github.com/filaPro/cad-recode/issues/10)

### CADEvolve-RL1

**neural-model** · by kulibinai · 2B params · needs about 2.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-02 · maintained

- **What it does:** Qwen2-VL-2B fine-tune that converts multi-view CAD renders into runnable CadQuery, trained on the CADEvolve dataset.
- **Good at:** Image-to-CadQuery with a permissive licence
- **Weak at:** Card lists no limitations or evaluation details
- **Research note (no link, unverified):** Small following (about 110 downloads); no threads.
- **Links:** [Hugging Face](https://huggingface.co/kulibinai/cadevolve-rl1)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2-VL-2B-Instruct](https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct)
- **Popularity:** 6 Hugging Face likes · 112 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “CADEvolve is a model trained to transform visual CAD inputs (e.g., multi-view renders) into 3D CAD models represented as runnable CadQuery Python code.” [source](https://huggingface.co/kulibinai/cadevolve-rl1)

### CadQuery

**library** · by CadQuery community · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 (GitHub detection is ambiguous) · released 2018-10 · active

- **What it does:** Python parametric CAD framework on OpenCascade; the most common output language for text-to-CAD models because it executes and exports STEP and STL.
- **Good at:** Models handle it far better than JavaScript CAD; true B-rep output
- **Weak at:** API names are easy for small models to get wrong
- **What people say:** Builders consistently report Python/CadQuery beats Replicad for LLM output.
- **Links:** [Repo](https://github.com/CadQuery/cadquery)
- **Discussion:** [1](https://joshuaokolo.com/c3d)
- **Popularity:** 6,204 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “CadQuery is an intuitive, easy-to-use Python module for building parametric 3D CAD models.” “CadQuery was built to be used as a Python library without any GUI.” [source](https://github.com/CadQuery/cadquery)
- **Discussions that name it:** [1](https://github.com/CadQuery/cadquery/issues/153) · [2](https://news.ycombinator.com/item?id=8536199)

### cadquery-qwen2.5-7b v5.3 hardened

**neural-model** · by community (Axilotal) · 7.6B params · needs about 5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-08 · active

- **What it does:** Qwen2.5 7B fine-tune that writes CadQuery scripts from text and has been through several iterations (v5.2, v5.3) aimed at code that actually executes.
- **Good at:** Producing runnable CadQuery for simple parts.
- **Weak at:** Single-developer release with few likes; complex assemblies still need a run-and-retry loop.
- **Research note (no link, unverified):** Small but recent iterating series; shows the pattern of tuning for executable output.
- **Links:** [Hugging Face](https://huggingface.co/Axilotal/cadquery-qwen2.5-7b-v5.3-hardened)
- **Family** (as declared on Hugging Face): fine-tuned from [Axilotal/cadquery-qwen2.5-7b-v5.2-hardened](https://huggingface.co/Axilotal/cadquery-qwen2.5-7b-v5.2-hardened)
- **Popularity:** 1 Hugging Face likes · 15 recent downloads · licence on record: apache-2.0

### cadrille

**neural-model** · by maksimko123 / col14m · 2.2B params · needs about 4.5 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-NC-4.0 weights; Apache-2.0 code · released 2025-05 · maintained

- **What it does:** Multimodal CAD reconstruction from images, point clouds or text with online reinforcement learning on top of a Qwen VL backbone; an RL variant is also published.
- **Good at:** Handles several input types in one model
- **Weak at:** Non-commercial weights; needs a GPU for comfortable speed
- **What people say:** One user finds point-cloud input works well but image input performs noticeably worse in their tests. Others question whether the fixed four-view camera setup generalizes, and the DeepCAD preprocessing code was not released.
- **Links:** [Hugging Face](https://huggingface.co/maksimko123/cadrille) · [Repo](https://github.com/col14m/cadrille)
- **Discussion:** [1](https://github.com/col14m/cadrille/issues/18) · [2](https://github.com/col14m/cadrille/issues/12) · [3](https://github.com/col14m/cadrille/issues/17)
- **Popularity:** 197 GitHub stars · 9 Hugging Face likes · 1,262 recent downloads · licence on record: cc-by-nc-4.0
- **Discussions that name it:** [1](https://github.com/col14m/cadrille/issues/6)

### local-ai-cad-agent

**tool-app** · by neuronaline · n/a (Ollama model of your choice) params · memory need unknown · runs on cpu, nvidia · licence: MIT · released 2026 · active

- **What it does:** Local-first web app that makes OpenSCAD models from prompts in a sandbox (Bubblewrap), with a Three.js viewer and 3MF/STL export. Can run entirely on Ollama or use cloud providers.
- **Good at:** Genuinely offline option with sandboxed builds
- **Weak at:** Linux/WSL2 only, no auth on the local server, tiny project
- **Research note (no link, unverified):** No outside threads; the README example uses a 27B Ollama model, so hardware needs depend on your pick.
- **Links:** [Repo](https://github.com/neuronaline/local-ai-cad-agent)
- **Popularity:** 19 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “A local-first web application for creating and refining parametric 3D CAD models through natural language.” “Chat-Driven Parametric CAD: Authors and edits clean, parametric OpenSCAD (model.scad) from text prompts and reference images, with bundled BOSL2 support for threads, gears, fasteners, joiners, and edge rounding.” [source](https://github.com/neuronaline/local-ai-cad-agent)

### OpenSCAD

**library** · by OpenSCAD developers · needs about 0.3 GB of memory (estimate) · runs on cpu, browser · licence: GPL-2.0-or-later (GitHub detection is ambiguous) · released 2010-11 · active

- **What it does:** Script-based solid modeller whose text language is what several local LLM fine-tunes target; compiles to WebAssembly for in-browser builds.
- **Good at:** Tiny simple language that small models can emit; fast CSG for printable parts
- **Weak at:** Mesh-oriented CSG, not B-rep; weaker for filleted or complex geometry
- **What people say:** Some long-time users design real parts in OpenSCAD, one reporting that two years of work produced a robot base and a 3-axis CNC machine. Others find the language clumsy and painful and prefer GUI CAD for their habits.
- **Links:** [Repo](https://github.com/openscad/openscad)
- **Discussion:** [1](https://news.ycombinator.com/item?id=9624432) · [2](https://news.ycombinator.com/item?id=9623974) · [3](https://news.ycombinator.com/item?id=9626505)
- **Popularity:** 10,800 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “OpenSCAD is a software for creating solid 3D CAD objects.” [source](https://github.com/openscad/openscad)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “OpenSCAD is not an interactive modeler.” [source](https://github.com/openscad/openscad)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9628306)

### OpenSCAD-Code-Qwen3.5-Preview

**neural-model** · by prithivMLmods · 9B params · needs about 6.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** Qwen3.5-9B fine-tune that writes OpenSCAD for brackets, enclosures and similar parts from text. GGUF and NVFP4 builds are published.
- **Good at:** Fresh, popular GGUF (over 2,500 downloads) for local OpenSCAD experiments
- **Weak at:** Card calls it an under-training preview using only about 11k samples; geometric artifacts and syntax errors are expected, so always render and check
- **Research note (no link, unverified):** No outside discussion found yet.
- **Links:** [Hugging Face](https://huggingface.co/prithivMLmods/OpenSCAD-Code-Qwen3.5-Preview)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3.5 small family (0.8B, 2B, 4B, 9B) and Qwen3-4B-Instruct-2507](../agents-safety/tool-function-calling-small-llms.md#qwen35-small-family-08b-2b-4b-9b-and-qwen3-4b-instruct-2507)
- **Popularity:** 1 Hugging Face likes · 31 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The model is designed for text-to-OpenSCAD (.scad) code generation, translating natural language descriptions and instructions into parametric 3D modeling source code.” “Text-to-OpenSCAD Generation: Designed to convert natural language instructions into OpenSCAD (.scad) source code.” “Parametric 3D Modeling: Generates OpenSCAD code using geometric primitives, transformations, dimensions, and Boolean operations.” [source](https://huggingface.co/prithivMLmods/OpenSCAD-Code-Qwen3.5-Preview)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It supports generating geometric shapes, mechanical components, functional objects, structural designs, and other 3D models using OpenSCAD.” “Mechanical Design Prototyping: Creating initial OpenSCAD code for mechanical components and functional parts.” [source](https://huggingface.co/prithivMLmods/OpenSCAD-Code-Qwen3.5-Preview)

### qwen2.5-coder-7b-cadquery

**neural-model** · by yuvit-batra · 7B params · needs about 5.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: CC-BY-NC-SA-4.0 (non-commercial) · released 2026-07 · maintained

- **What it does:** Qwen2.5-Coder-7B fine-tuned for CadQuery, with GGUF and MLX 4-bit builds.
- **Good at:** Ready-made GGUF/MLX for Mac and CPU users
- **Weak at:** Non-commercial licence; no published limits
- **Research note (no link, unverified):** Most-downloaded CadQuery GGUF I found (about 1,500), but no threads.
- **Links:** [Hugging Face](https://huggingface.co/yuvit-batra/qwen2.5-coder-7b-cadquery-gguf)
- **Family** (as declared on Hugging Face): quantized from [Qwen2.5-Coder-7B-Instruct](../documents-text/table-question-answering-legacy.md#qwen25-coder-7b-instruct)
- **Popularity:** 5 Hugging Face likes · 1,475 recent downloads · licence on record: cc-by-nc-sa-4.0

### qwen3-vl-cadquery

**neural-model** · by community (IFMedTechdemo) · 8.8B params · needs about 6 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** Qwen3-VL 8B fine-tuned on the ThomasTheMaker/cadquery dataset to turn an image or text into CadQuery code.
- **Good at:** Image-conditioned CadQuery generation.
- **Weak at:** Little documentation; 8B needs 4-bit to fit small GPUs comfortably.
- **Research note (no link, unverified):** Hundreds of downloads; an early experiment rather than an established model.
- **Links:** [Hugging Face](https://huggingface.co/IFMedTechdemo/qwen3-vl-cadquery)
- **Family** (as declared on Hugging Face): fine-tuned from [unsloth/Qwen3-VL-8B-Instruct-unsloth-bnb-4bit](https://huggingface.co/unsloth/Qwen3-VL-8B-Instruct-unsloth-bnb-4bit)
- **Popularity:** 1 Hugging Face likes · 36 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Generating CadQuery-style Python code from natural-language CAD instructions.” [source](https://huggingface.co/IFMedTechdemo/qwen3-vl-cadquery)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Dimensions/constraints may be inconsistent; validate outputs before using them in production CAD pipelines.” [source](https://huggingface.co/IFMedTechdemo/qwen3-vl-cadquery)

### Qwen3.5-9B-OpenSCAD-Instruct

**neural-model** · by Max2475 · 9B (Q4_K_M ~5.6 GB) params · needs about 6.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-03 · maintained

- **What it does:** Merged-LoRA fine-tune tuned for edits: given an instruction and existing OpenSCAD code it returns the full updated program.
- **Good at:** Edit-style tasks on code similar to its training set
- **Weak at:** Trained on about 139 samples, so it is narrow
- **Research note (no link, unverified):** A few likes only; no threads.
- **Links:** [Hugging Face](https://huggingface.co/Max2475/Qwen3.5-9B-OpenSCAD-Instruct)
- **Family** (as declared on Hugging Face): quantized from [Qwen3.5 small family (0.8B, 2B, 4B, 9B) and Qwen3-4B-Instruct-2507](../agents-safety/tool-function-calling-small-llms.md#qwen35-small-family-08b-2b-4b-9b-and-qwen3-4b-instruct-2507)
- **Popularity:** 8 Hugging Face likes · 454 recent downloads · licence on record: apache-2.0

### scadcoder-qwen3.5-9b

**neural-model** · by ATinyGreenCell · 9B (Q4_K_M 5.9 GB) params · needs about 6.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-10 · maintained

- **What it does:** Qwen3.5-9B fine-tune for OpenSCAD code, quantised by mradermacher (Q2_K about 4 GB up to Q8_0 9.9 GB).
- **Good at:** Many quant choices for 8 GB cards
- **Weak at:** Card gives no training details or limits
- **Research note (no link, unverified):** About 1,000 downloads of the GGUF; no discussion found.
- **Links:** [Hugging Face](https://huggingface.co/ATinyGreenCell/scadcoder-qwen3.5-9b) · [Home](https://huggingface.co/mradermacher/scadcoder-qwen3.5-9b-v11-GGUF)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3.5 small family (0.8B, 2B, 4B, 9B) and Qwen3-4B-Instruct-2507](../agents-safety/tool-function-calling-small-llms.md#qwen35-small-family-08b-2b-4b-9b-and-qwen3-4b-instruct-2507)
- **Popularity:** 1 Hugging Face likes · 19 recent downloads · licence on record: apache-2.0

### text-to-cad agent plugin

**tool-app** · by earthtojake · n/a (uses whichever agent/model you run) params · memory need unknown · runs on cpu · licence: MIT · released 2026 · active

- **What it does:** Skills and a cad tool that let coding agents write build123d, render and check parts, then export STEP, STL, 3MF, DXF, drawings, KiCad and URDF. Works with any agent that supports plugins or skills.
- **Good at:** Broad export and checking tooling (manufacturability, stress analysis) around the model
- **Weak at:** It is a harness: quality depends entirely on the model you plug in; sends anonymous usage stats by default
- **Research note (no link, unverified):** Very popular on GitHub (about 28k stars) but I found no discussion of how small local models fare with it.
- **Links:** [Repo](https://github.com/earthtojake/text-to-cad)
- **Popularity:** 28,025 GitHub stars · licence on record: MIT
- **When to use it, from the project's page** (picked by a model, not rewritten): “Manufacturing checks: Whether a part can be machined, cut and bent, molded or 3D printed, measured against the process's rules, and what to change where it cannot.” [source](https://github.com/earthtojake/text-to-cad)
- **Discussions that name it:** [1](https://github.com/earthtojake/text-to-cad/issues/10) · [2](https://github.com/earthtojake/text-to-cad/pull/92)

### Text-to-CadQuery (0.5B, 1.5B, 3B, 7B)

**neural-model** · by Text-to-CadQuery (Xie and Ju) · 0.5B / 1.5B / 3B / 7B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: no licence stated on cards; base Qwen2.5 (3B base uses the Qwen research licence) · released 2025-05 · active

- **What it does:** Full-parameter fine-tunes of Qwen2.5-Instruct that write CadQuery from text, trained on about 176k text-to-CadQuery pairs converted from Text2CAD data without an LLM annotator. Repo includes training and batch inference scripts.
- **Good at:** Smallest sizes are cheap to run and to fine-tune; paper says the smallest model trains quickly
- **Weak at:** Training data is DeepCAD-style parts, so unusual shapes fall outside; greedy decoding with a 2048-token cap truncates long programs; licence unclear
- **What people say:** The author of a fully local C3D editor reports a small task-specific fine-tune beat prompting a big cloud model with docs, and that the run-and-retry loop mattered as much as the model.
- **Links:** [Hugging Face](https://huggingface.co/ricemonster/Text-to-CadQuery-Qwen2.5-1.5B) · [Repo](https://github.com/Text-to-CadQuery/Text-to-CadQuery) · [Paper](https://arxiv.org/abs/2505.06507)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct)
- **Discussion:** [1](https://joshuaokolo.com/c3d)
- **Popularity:** 128 GitHub stars · 432 recent downloads
- **Discussions that name it:** [1](https://github.com/Text-to-CadQuery/Text-to-CadQuery/issues/2)

### Zero-To-CAD-Qwen3-VL-2B

**neural-model** · by Autodesk AI Lab (ADSKAILab) · 2B params · needs about 2.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** Reads eight rendered views (four front, four rear, 256 by 256) of a shape and writes executable CadQuery that rebuilds it. Trained on one million synthetic samples with no real CAD files.
- **Good at:** Clean multi-view-to-CadQuery reconstruction; GGUF builds exist; one of the most-liked CAD models on the Hub
- **Weak at:** Only tested on clean 8-view renders; photoreal or noisy images and multi-part assemblies are out of range; 4,096-token output limit
- **Research note (no link, unverified):** Highly liked (about 100 likes) and quantised by community uploaders, but I found no practitioner threads.
- **Links:** [Hugging Face](https://huggingface.co/ADSKAILab/Zero-To-CAD-Qwen3-VL-2B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-VL-2B-Instruct](../documents-text/document-question-answering-legacy.md#qwen3-vl-2b-instruct)
- **Popularity:** 100 Hugging Face likes · 760 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “A vision-language model fine-tuned to reconstruct executable CAD programs from multi-view images.” “This model is a fully fine-tuned Qwen3-VL-2B-Instruct that takes 8 rendered views of a 3D shape (4 front, 4 rear at 256×256) and generates executable CadQuery Python code that reproduces the geometry.” [source](https://huggingface.co/ADSKAILab/Zero-To-CAD-Qwen3-VL-2B)

### SmolVLM-256M cadquery fine-tune

**neural-model** · by ThomasTheMaker · 0.26B params · needs about 0.6 GB of memory (estimate) · runs on cpu, phone, browser · licence: unspecified · released 2025-09 · stale

- **What it does:** Experimental image-to-CadQuery fine-tune of the 256M SmolVLM base.
- **Good at:** Shows that even a 256M vision-language model can be pointed at CadQuery
- **Weak at:** Experimental, 5,000-step run, no evaluation
- **Research note (no link, unverified):** No threads; a proof of concept.
- **Links:** [Hugging Face](https://huggingface.co/ThomasTheMaker/SmolVLM-256M-Base-cadquery-5000-merged)
- **Popularity:** 43 recent downloads

### Text2CAD

**neural-model** · by SadilKhan (NeurIPS 2024 Spotlight) · not stated params · memory need unknown · runs on nvidia, cpu · licence: unclear (GitHub detects none; check LICENSE file) · released 2024-09 · stale

- **What it does:** Transformer that generates sequential sketch-and-extrude CAD designs from beginner-to-expert text prompts; checkpoint v1.0 is hosted with the dataset.
- **Good at:** Original dataset and baseline that later CadQuery work builds on
- **Weak at:** DeepCAD-style sequences, not generic code; training and inference code was only partly released; last push May 2025
- **Research note (no link, unverified):** Still the standard data source (Text-to-CadQuery converts it), but the model itself is rarely used directly.
- **Links:** [Repo](https://github.com/SadilKhan/Text2CAD)
- **Popularity:** 501 GitHub stars

## Where to watch

- huggingface.co tags cadquery / openscad
- arxiv Text2CAD-Bench and ProCAD style papers
- github.com/CadQuery/cadquery and gumyr/build123d
- r/LocalLLaMA and r/3Dprinting (not searched this run)
