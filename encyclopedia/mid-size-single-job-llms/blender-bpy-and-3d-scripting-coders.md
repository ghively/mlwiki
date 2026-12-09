# Blender / bpy and 3D scripting coders

*Family: [Mid-size single-job LLMs](README.md) · 12 entries · maturity: early · researched 2026-12-02*

Models that write Blender Python (bpy), CAD scripts or 3D scene code from a description, ideally checked by running Blender.

**Uses:** Procedural modelling from text; Scene edits and animation scripts; Parametric CAD parts for 3D printing

## State of play

For two years BlenderLLM (7.6B, Dec 2024) was the only dedicated open model and users find it knows the parts but fumbles geometry and placement. In November 2026 several new small models appeared within weeks: Maris3D (0.5B planner plus a tool-calling add-on), Spark-X2.6-4B-Blender (trained on scripts that were executed in headless Blender), WVY-Blender-5m (5M parameters) and a browser SmolLM2 model. Adjacent work covers Three.js scenes (CCORE) and parametric CAD (CadQuery, OpenSCAD). In practice most people run a general coder with an MCP server (blender-mcp, with its token-heavy tool list) rather than a dedicated model. Benchmarks and datasets such as BlendNet, BlenderBench and Qwen's BlenderWorld exist, but the newest ones target frontier models.

## What's still missing

No general open bpy coder under 16 GB that is both current for Blender 4.x/5.x APIs and checked by real renders at scale; no small open model for geometry nodes or shader-node graphs; the 26B CCORE Inkling 3D coder is too big for this catalog.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Blender Lab MCP distributions (bpy-dev)](#blender-lab-mcp-distributions-bpy-dev) | tool-app | ? | ? | cpu, nvidia, amd, apple | GPL-3.0 | active |
| [blender-mcp (ahujasid)](#blender-mcp-ahujasid) | tool-app | ? | ? | cpu, nvidia, amd, apple | GPL-3.0 | active |
| [fake-bpy-module](#fake-bpy-module) | classical-method | ? | ? | cpu | MIT | active |
| [Maris3D SLM Blender 0.5B](#maris3d-slm-blender-05b) | neural-model | 1 GB | ≤16 GB | cpu, apple, nvidia, amd | Apache-2.0 | active |
| [OpenSCAD-Code Qwen3.5 Preview](#openscad-code-qwen35-preview) | neural-model | 7 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Qwen2.5-Coder-7B CadQuery](#qwen25-coder-7b-cadquery) | neural-model | 5 GB | ≤16 GB | apple, nvidia, cpu | cc-by-nc-sa-4.0 (non-commercial) | active |
| [Qwen3.5-4B 3D-Coder and GLB-3D-Coder](#qwen35-4b-3d-coder-and-glb-3d-coder) | neural-model | 4 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | Apache-2.0 | active |
| [RS Blender Quick build (SmolLM2-360M)](#rs-blender-quick-build-smollm2-360m) | neural-model | 0.5 GB | ≤16 GB | browser, cpu, apple, nvidia | Apache-2.0 | active |
| [Spark-X2.6-4B-Blender](#spark-x26-4b-blender) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [VIGA (Vision-as-Inverse-Graphics Agent)](#viga-vision-as-inverse-graphics-agent) | library | ? | ? | nvidia, cpu | MIT | active |
| [WVY-Blender-5m](#wvy-blender-5m) | neural-model | 0.1 GB | ≤16 GB | cpu, apple, nvidia | no licence stated on card | active |
| [BlenderLLM](#blenderllm) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | stale |

## Entries

### Blender Lab MCP distributions (bpy-dev)

**tool-app** · by community · memory need unknown · runs on cpu, nvidia, amd, apple · licence: GPL-3.0 · released 2026 · active

- **What it does:** Independent distribution of Blender Lab MCP with standalone bpy, runtime API documentation lookup and benchmarks, plus similar servers such as blenderwright (MIT, hundreds of tools).
- **Good at:** API-doc lookup helps small models avoid outdated bpy calls.
- **Weak at:** Fast-moving and fragmented; check which Blender version each supports.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/bpy-dev/blender-mcp)
- **Popularity:** 102 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “It keeps the upstream live Blender add-on/server model and adds saved-file/headless execution, selectable command-line backends, runtime Blender Python API lookup, subprocess/capture hardening, and benchmark tooling.” [source](https://github.com/bpy-dev/blender-mcp)

### blender-mcp (ahujasid)

**tool-app** · by community · memory need unknown · runs on cpu, nvidia, amd, apple · licence: GPL-3.0 · released 2025-03 · active

- **What it does:** Community plugin connecting Blender to any LLM through MCP so the model can create objects, set materials and run Python; the dominant way people drive Blender with models, local ones included.
- **Good at:** Works with any OpenAI-compatible or MCP-capable client; huge adoption (about 37k stars).
- **Weak at:** Many tools means large tool-schema context, which is hard on small local models.
- **Research note (no link, unverified):** A leaner alternative, frugal-blender-mcp, advertises 4 tools instead of 31 and a few hundred tokens of fixed context, which targets exactly this problem.
- **Links:** [Repo](https://github.com/ahujasid/blender-mcp)
- **Popularity:** 36,872 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Prompt-assisted 3D modeling, scene creation, and manipulation, driven by AI.” [source](https://github.com/ahujasid/blender-mcp)
- **Discussions that name it:** [1](https://github.com/ahujasid/mcp-for-blender/issues/2)

### fake-bpy-module

**classical-method** · by community (nutti) · memory need unknown · runs on cpu · licence: MIT · released 2017-10 · active

- **What it does:** Type stubs for the Blender Python API so editors and linters can complete and check bpy code without Blender installed.
- **Good at:** Free correctness check for generated scripts: catches renamed or removed bpy functions.
- **Weak at:** Stubs lag new Blender builds slightly.
- **Links:** [Repo](https://github.com/nutti/fake-bpy-module)
- **Popularity:** 1,836 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/nutti/fake-bpy-module/pull/221) · [2](https://github.com/nutti/fake-bpy-module/pull/47) · [3](https://github.com/nutti/fake-bpy-module/issues/243) · [4](https://github.com/nutti/fake-bpy-module/pull/389) · [5](https://github.com/nutti/fake-bpy-module/pull/33)

### Maris3D SLM Blender 0.5B

**neural-model** · by slm4apps · 0.5B (+23 MB adapter) params · needs about 1 GB of memory (estimate) · runs on cpu, apple, nvidia, amd · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** Qwen2.5-Coder-0.5B based planner for a Blender add-on. The model only answers in words (which things, how many, materials, positions); the app turns that into exact Blender tool calls, builds the scene, reads it back and checks it, so the model never writes numbers. Preview 0.02B model trained from scratch also published.
- **Good at:** Runs offline on a 4-core laptop CPU in under 1 GB; supports follow-up edits such as recolour or move; one-command installer.
- **Weak at:** Not a general bpy coder: limited to what the app's tools can do; full-scene success is modest per its own card; the card says the fine-tune leaves no refusal behaviour.
- **Research note (no link, unverified):** Brand-new (November 2026) with no HF threads yet, and only a handful of GitHub stars.
- **Links:** [Hugging Face](https://huggingface.co/slm4apps/Maris3D-Blender) · [Repo](https://github.com/slm4apps/maris3d)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-Coder-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct)
- **Popularity:** 1 GitHub stars · 11 Hugging Face likes · 2,034 recent downloads · licence on record: apache-2.0

### OpenSCAD-Code Qwen3.5 Preview

**neural-model** · by community (prithivMLmods) · 9.7B params · needs about 7 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** Qwen3.5-9B experimental fine-tune for turning ideas into OpenSCAD code, trained on a 50K code-to-3D set; GGUF and NVFP4 builds.
- **Good at:** Text-to-parametric-3D with a mainstream base.
- **Weak at:** Preview quality; no engine check stated.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/prithivMLmods/OpenSCAD-Code-Qwen3.5-Preview)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3.5 small family (0.8B, 2B, 4B, 9B) and Qwen3-4B-Instruct-2507](../agents-safety/tool-function-calling-small-llms.md#qwen35-small-family-08b-2b-4b-9b-and-qwen3-4b-instruct-2507)
- **Popularity:** 1 Hugging Face likes · 31 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The model is designed for text-to-OpenSCAD (.scad) code generation, translating natural language descriptions and instructions into parametric 3D modeling source code.” “Text-to-OpenSCAD Generation: Designed to convert natural language instructions into OpenSCAD (.scad) source code.” “Parametric 3D Modeling: Generates OpenSCAD code using geometric primitives, transformations, dimensions, and Boolean operations.” [source](https://huggingface.co/prithivMLmods/OpenSCAD-Code-Qwen3.5-Preview)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It supports generating geometric shapes, mechanical components, functional objects, structural designs, and other 3D models using OpenSCAD.” “Mechanical Design Prototyping: Creating initial OpenSCAD code for mechanical components and functional parts.” [source](https://huggingface.co/prithivMLmods/OpenSCAD-Code-Qwen3.5-Preview)

### Qwen2.5-Coder-7B CadQuery

**neural-model** · by community (yuvit-batra) · 7.6B params · needs about 5 GB of memory (estimate) · runs on apple, nvidia, cpu · licence: cc-by-nc-sa-4.0 (non-commercial) · released 2026-07 · active

- **What it does:** Qwen2.5-Coder-7B LoRA tuned on an Apple M4 Max to turn part descriptions into executable CadQuery scripts that build valid solids for STEP/STL export; MLX 4-bit and GGUF builds.
- **Good at:** Parametric CAD output that opens in standard CAD tools; strict prompt contract.
- **Weak at:** Non-commercial licence; mechanical parts, not artistic Blender scenes.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/yuvit-batra/qwen2.5-coder-7b-cadquery-gguf)
- **Family** (as declared on Hugging Face): quantized from [Qwen2.5-Coder-7B-Instruct](../documents-text/table-question-answering-legacy.md#qwen25-coder-7b-instruct)
- **Popularity:** 5 Hugging Face likes · 1,475 recent downloads · licence on record: cc-by-nc-sa-4.0

### Qwen3.5-4B 3D-Coder and GLB-3D-Coder

**neural-model** · by CCORE · 4.5B params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** Two 4B fine-tunes of Qwen3.5-4B for Three.js scene generation. The GLB version writes a page with an Export GLB button for importing into Godot or Blender. This is adjacent to bpy, not bpy itself.
- **Good at:** Fast small 3D-scene coder with vision input (via the Qwen vision projector) and a published dataset of tested examples.
- **Weak at:** Writes JavaScript, not Blender Python; users report loops, runtime errors and token-heavy outputs.
- **What people say:** HF threads: Q8 GGUF falling into loops (maker suggests raising temperature to 0.6-0.9); an AK-47 prompt gave runtime errors and animation problems; requests for Gemma 4 and C# or C++ variants.
- **Links:** [Hugging Face](https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder)
- **Family** (as declared on Hugging Face): fine-tuned from [Small instruct LLM with constrained decoding (Qwen3.5, Gemma 4 E2B/E4B)](../documents-text/zero-shot-and-few-shot-text-classification.md#small-instruct-llm-with-constrained-decoding-qwen35-gemma-4-e2be4b)
- **Discussion:** [1](https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder/discussions/21) · [2](https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder/discussions/19) · [3](https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder/discussions/23)
- **Popularity:** 1,063 Hugging Face likes · 669,454 recent downloads · licence on record: apache-2.0

### RS Blender Quick build (SmolLM2-360M)

**neural-model** · by Reasoning School (researchase) · 0.36B params · needs about 0.5 GB of memory (estimate) · runs on browser, cpu, apple, nvidia · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** SmolLM2-360M fine-tune that runs in the browser (transformers.js) and writes a short build description which the course's Violet add-on compiles into Blender Python and runs as one undo step.
- **Good at:** Private, in-browser model for simple scene building from a sentence.
- **Weak at:** Built for one course's compiler; not a general bpy generator.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/researchase/rs-blender-build-smollm2-360m)
- **Family** (as declared on Hugging Face): quantized from [SmolLM2 135M / 360M / 1.7B Instruct (as distillation bases)](../tiny-tinyml-on-device/task-distilled-specialist-small-lms-teacher-to-student-single-task-270.md#smollm2-135m--360m--17b-instruct-as-distillation-bases)
- **Popularity:** 745 recent downloads · licence on record: apache-2.0

### Spark-X2.6-4B-Blender

**neural-model** · by community (IIAJIbICH) · 4.1B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** Full fine-tune of a 4B base that writes Blender 5.x Python scripts for clean quad-dominant meshes: hard-surface props, furniture, products and organic base meshes. Training scripts were executed headless in Blender and kept only if they ran and produced geometry, and RL reward mixes run success, topology and fidelity.
- **Good at:** Engine-verified training (real Blender runs) and attention to mesh quality, not just runnable scripts; GGUF available.
- **Weak at:** Author-run evaluation only; weaker on prompts unlike its training distribution (the card shows a much lower success rate on one outside test set).
- **Research note (no link, unverified):** A few GGUF downloads in the first weeks.
- **Links:** [Hugging Face](https://huggingface.co/IIAJIbICH/Spark-X2.6-4B-Blender)
- **Family** (as declared on Hugging Face): fine-tuned from [XHToken/Spark-X2.6-4B-Base](https://huggingface.co/XHToken/Spark-X2.6-4B-Base)
- **Popularity:** 254 recent downloads · licence on record: apache-2.0

### VIGA (Vision-as-Inverse-Graphics Agent)

**library** · by Fugtemypt123 (academic) · memory need unknown · runs on nvidia, cpu · licence: MIT · released 2025-06 · active

- **What it does:** Research agent that writes Blender Python, renders, looks at the image and fixes scripts in a loop; ships the 27-task BlenderBench of scene-editing tasks.
- **Good at:** Shows the render-and-compare loop that small models need.
- **Weak at:** Designed around strong vision-language models; heavy for 16 GB.
- **Links:** [Repo](https://github.com/Fugtemypt123/VIGA)
- **Popularity:** 1,351 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/Fugtemypt123/VIGA/issues/24) · [2](https://github.com/Fugtemypt123/VIGA/issues/20)

### WVY-Blender-5m

**neural-model** · by Starpower Technology · 5.25M params · needs about 0.1 GB of memory (estimate) · runs on cpu, apple, nvidia · licence: no licence stated on card · released 2026-11 · active

- **What it does:** A 5-million-parameter language model trained from scratch that predicts scene instructions from a plain description; a bundled builder script turns them into editable animated Blender scenes with geometry, materials, keyframes, lighting and camera. 21 MB checkpoint.
- **Good at:** Extremely small and fast; supports follow-up edits to an existing scene; demo renders are real Blender output.
- **Weak at:** Fixed vocabulary of scene instructions, not free-form bpy; no licence stated.
- **Research note (no link, unverified):** Gathered over 50 likes in its first weeks.
- **Links:** [Hugging Face](https://huggingface.co/StarpowerTechnology/WVY-Blender-5m)
- **Popularity:** 57 Hugging Face likes · 2,062 recent downloads

### BlenderLLM

**neural-model** · by FreedomIntelligence (CUHK Shenzhen) · 7.6B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2024-12 · stale

- **What it does:** Qwen2.5-Coder-7B-Instruct fine-tuned on the BlendNet dataset and then self-improved, so it writes CAD-style bpy scripts that build objects from text.
- **Good at:** The original open Blender script model; community GGUFs (including a 3-bit one) run it on 8 GB cards.
- **Weak at:** Per a user test, it knows what parts a thing should have but is weak at modelling parts and placing, rotating and materialling them correctly; repo inactive since December 2024.
- **What people say:** On HF a user tried a three-legged stool, Roman column, pyramid of cubes, scissors and a bicycle on Blender 5.2.2: parts were right but geometry, positions and rotations were not. GitHub issues ask about generation quality and outdated benchmarks.
- **Links:** [Hugging Face](https://huggingface.co/FreedomIntelligence/BlenderLLM) · [Repo](https://github.com/FreedomIntelligence/BlenderLLM) · [Paper](https://arxiv.org/abs/2412.14203)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct)
- **Discussion:** [1](https://huggingface.co/FreedomIntelligence/BlenderLLM/discussions/2) · [2](https://github.com/FreedomIntelligence/BlenderLLM/issues/2)
- **Popularity:** 328 GitHub stars · 61 Hugging Face likes · 206 recent downloads · licence on record: apache-2.0

## Where to watch

- slm4apps/maris3d, Starpower, researchase and IIAJIbICH on Hugging Face
- FreedomIntelligence BlenderLLM and BlendNet
- agmmnn/awesome-blender (AI/MCP list)
- blender-mcp and Blender Lab MCP repos
- r/blender and r/LocalLLaMA
