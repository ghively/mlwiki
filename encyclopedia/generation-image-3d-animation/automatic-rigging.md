# Automatic rigging

*Family: [Generation: image, 3D & animation](README.md) · 12 entries · maturity: moving-fast · researched 2026-12-02*

Predicts a skeleton and skinning weights for a 3D character or object mesh so it can be posed and animated.

**Uses:** Rigging AI-generated characters; Game and AR avatars; Animating creatures and props; Mixamo-style retargeting

## State of play

Learned rigging has moved from RigNet (2020) to autoregressive skeleton-plus-skin models: UniRig, MagicArticulate, Puppeteer, RigAnything and SkinTokens (which also ships GGUF, ONNX, MLX and WebGPU ports that run on CPU/Vulkan/browser). Make-It-Animatable is the practical humanoid-specific option. Classical tools (Blender's automatic weights, Rigify, geodesic-weight rigs in a browser) remain the reliable baseline. Common pain points are bone naming (mapping to Mixamo/Unity names), mesh pose and scale errors, and licence caveats such as a GPL sub-folder inside an MIT repo. Open problem: robust rigging of quadrupeds and non-humanoids and faithful hand/face bones.

## What's still missing

No open model rigs quadrupeds, creatures with unusual anatomy and hands/faces with production-quality weights and consistent bone naming; Make-It-Animatable is humanoid-only and the generic riggers need manual clean-up.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AccuRig](#accurig) | tool-app | ? | ? | cpu, nvidia | free download, closed source; terms not stated on the product page | active |
| [Blender automatic weights and Rigify](#blender-automatic-weights-and-rigify) | classical-method | 1 GB | ≤16 GB | cpu, nvidia, amd, apple | GPL (Blender) | active |
| [MagicArticulate](#magicarticulate) | neural-model | ? | ? | nvidia | Apache-2.0 | maintained |
| [Make-It-Animatable](#make-it-animatable) | neural-model | 10.3 GB | ≤16 GB | nvidia | MIT (code), Apache-2.0 (HF weights) | active |
| [Puppeteer](#puppeteer) | neural-model | 22.6 GB | 32 GB class | nvidia | Apache-2.0 | maintained |
| [QtMeshEditor](#qtmesheditor) | tool-app | 2 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [Rig-Tool (browser geodesic rigging)](#rig-tool-browser-geodesic-rigging) | classical-method | 0.2 GB | ≤16 GB | browser, cpu | MIT | maintained |
| [RigAnything](#riganything) | neural-model | 2.8 GB | ≤16 GB | nvidia | NOASSERTION (not stated on HF card) | maintained |
| [riggen (UniRig ONNX models)](#riggen-unirig-onnx-models) | tool-app | 6 GB | ≤16 GB | cpu, nvidia | MIT (UniRig licence carried over) | active |
| [SkinTokens (TokenRig)](#skintokens-tokenrig) | neural-model | 2 GB | ≤16 GB | nvidia, cpu, apple, amd, browser | MIT (a Michelangelo sub-folder is GPL per the maintainers) | active |
| [UniRig](#unirig) | neural-model | 8 GB | ≤16 GB | nvidia | MIT | maintained |
| [RigNet](#rignet) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | GPL-3.0 | superseded |

## Entries

### AccuRig

**tool-app** · by Reallusion · memory need unknown · runs on cpu, nvidia · licence: free download, closed source; terms not stated on the product page · released 2022 · active

- **What it does:** A free desktop rigging tool that auto-rigs humanoids, cartoon figures, avatars and some non-human figures (e.g. birds, minotaurs) and exports FBX or USD for Unreal, Unity, Blender and Maya.
- **Good at:** No model setup for common character types; exports to engines.
- **Weak at:** Closed; usage terms for generated rigs not stated on the page; platform details not confirmed.
- **Research note (no link, unverified):** Included because it is the common free non-ML option next to open rigging models.
- **Links:** [Home](https://www.reallusion.com/auto-rig/accurig/)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=34300594) · [2](https://news.ycombinator.com/item?id=34304415)

### Blender automatic weights and Rigify

**classical-method** · by Blender Foundation · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: GPL (Blender) · released 2010 · active

- **What it does:** Blender's built-in rig-generation add-on (Rigify, from meta-rig templates) and 'parent with automatic weights' skinning, the non-ML baseline for character rigging.
- **Good at:** Predictable results for humanoid and well-prepared meshes with no model downloads.
- **Weak at:** Needs clean meshes and manual setup; not automatic for arbitrary creatures.
- **Research note (no link, unverified):** Referenced in UniRig and Make-It-Animatable workflows, which use Blender (bpy) for rig export and post-processing.
- **Links:** [Home](https://docs.blender.org/manual/en/latest/addons/index.html)

### MagicArticulate

**neural-model** · by ByteDance Seed3D · unknown params · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2025-02 · maintained

- **What it does:** Makes 3D models articulation-ready by predicting skeletons and skinning weights with an autoregressive model trained on the Articulation-XL dataset (CVPR 2025).
- **Good at:** Skeleton prediction for varied models; Blender import was a top question.
- **Weak at:** Evaluation scripts break easily and there are questions about root joint position and weights that do not sum to one.
- **What people say:** Issue threads cover Blender import, root-joint placement and non-normalized skinning data.
- **Links:** [Hugging Face](https://huggingface.co/Seed3D/MagicArticulate) · [Repo](https://github.com/Seed3D/MagicArticulate)
- **Discussion:** [1](https://github.com/Seed3D/MagicArticulate/issues/17)
- **Popularity:** 418 GitHub stars · 7 Hugging Face likes · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/Seed3D/MagicArticulate/issues/20) · [2](https://github.com/Seed3D/MagicArticulate/issues/22) · [3](https://github.com/Seed3D/MagicArticulate/issues/18) · [4](https://github.com/Seed3D/MagicArticulate/issues/11)

### Make-It-Animatable

**neural-model** · by jasongzy and co-authors (CVPR 2025) · unknown params · needs about 10.3 GB of memory (estimate) · runs on nvidia · licence: MIT (code), Apache-2.0 (HF weights) · released 2024-12 · active

- **What it does:** A fast framework that makes humanoid 3D characters (meshes or 3D Gaussian splats) animation-ready, trained with Mixamo-style data and Blender-based motion pairing (CVPR 2025 Highlight).
- **Good at:** Humanoid characters of any shape, including splats; updated in November 2026 with better skin-weight post-processing and Blender integration.
- **Weak at:** Humanoids only; the author said quadruped animals are not supported because there is no consistent-topology training data.
- **What people say:** Users asked about quadrupeds; the maintainer said that is a data problem, not a framework limit.
- **Links:** [Hugging Face](https://huggingface.co/jasongzy/Make-It-Animatable) · [Repo](https://github.com/jasongzy/Make-It-Animatable)
- **Discussion:** [1](https://github.com/jasongzy/Make-It-Animatable/issues/2)
- **Popularity:** 491 GitHub stars · 10 Hugging Face likes · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/jasongzy/Make-It-Animatable/issues/10) · [2](https://github.com/jasongzy/Make-It-Animatable/issues/9) · [3](https://github.com/jasongzy/Make-It-Animatable/issues/3) · [4](https://github.com/jasongzy/Make-It-Animatable/issues/1)

### Puppeteer

**neural-model** · by ByteDance Seed3D · unknown params · needs about 22.6 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-08 · maintained

- **What it does:** A pipeline that rigs a mesh (skeleton and skinning) and then animates it using video-guided optimization (NeurIPS 2025 Spotlight).
- **Good at:** Rig plus animation in one open framework with an Apache-2.0 licence.
- **Weak at:** Heavy repo (about 19 GB) and build errors for the optical-flow dependency (alt_cuda_corr); exported FBX bones can look misaligned until the export convention is understood.
- **What people say:** Users report FBX bone misalignment (the author explained leaf joints are saved as separate tail bones) and compile errors for alt_cuda_corr.
- **Links:** [Hugging Face](https://huggingface.co/Seed3D/Puppeteer) · [Repo](https://github.com/Seed3D/Puppeteer) · [Home](https://chaoyuesong.github.io/Puppeteer/)
- **Discussion:** [1](https://github.com/Seed3D/Puppeteer/issues/17) · [2](https://github.com/Seed3D/Puppeteer/issues/11)
- **Popularity:** 466 GitHub stars · 16 Hugging Face likes · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/Seed3D/Puppeteer/issues/3)

### QtMeshEditor

**tool-app** · by fernandotonon (community) · bundles a ~350M UniRig skeleton model via ONNX params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024 · active

- **What it does:** A free desktop and CLI 3D asset tool for indie developers that validates, converts and fixes models and offers AI rigging (UniRig skeleton stage via ONNX Runtime with a template-rig fallback), 52 ARKit blendshapes and local audio-to-face.
- **Good at:** Rigging inside a GUI, CLI or CI pipeline without Python or CUDA; also exposes an MCP tool for agents.
- **Weak at:** Skin weights are a distance-based heuristic, not ML (UniRig skin head is not exported to ONNX); a separate SkinTokens ONNX repo exists for ML weights.
- **What people say:** Recent pull requests extend it with Audio2Face lip-sync, a rigged character generator with a Hair Studio, bone display and layer options, and mesh-buffer quality rules for scanning.
- **Links:** [Hugging Face](https://huggingface.co/fernandotonon/QtMeshEditor-unirig-onnx) · [Repo](https://github.com/fernandotonon/QtMeshEditor)
- **Discussion:** [1](https://github.com/fernandotonon/QtMeshEditor/pull/1067) · [2](https://github.com/fernandotonon/QtMeshEditor/pull/1121) · [3](https://github.com/fernandotonon/QtMeshEditor/pull/1153) · [4](https://github.com/fernandotonon/QtMeshEditor/pull/1159) · [5](https://github.com/fernandotonon/QtMeshEditor/pull/1183) · [6](https://github.com/fernandotonon/QtMeshEditor/pull/1142)
- **Popularity:** 73 GitHub stars · 1 Hugging Face likes · licence on record: mit

### Rig-Tool (browser geodesic rigging)

**classical-method** · by TanerTalas (community) · needs about 0.2 GB of memory (estimate) · runs on browser, cpu · licence: MIT · released 2026-09 · maintained

- **What it does:** A browser tool where you place joint landmarks on a GLB, build a skeleton and compute geodesic skin weights; no neural network.
- **Good at:** Predictable, fully local rigging for simple characters.
- **Weak at:** Manual landmark placement.
- **Research note (no link, unverified):** Hobby project; shows demand for non-ML rigging.
- **Links:** [Repo](https://github.com/TanerTalas/Rig-Tool)
- **Popularity:** 1 GitHub stars · licence on record: MIT

### RigAnything

**neural-model** · by Isabella Liu et al. (SIGGRAPH TOG 2025) · unknown params · needs about 2.8 GB of memory (estimate) · runs on nvidia · licence: NOASSERTION (not stated on HF card) · released 2025-10 · maintained

- **What it does:** Template-free autoregressive rigging that predicts skeleton and skinning for diverse assets and exports a rigged GLB via Blender's bpy.
- **Good at:** No fixed skeleton template; inference scripts included.
- **Weak at:** Users report weak results on the provided examples, for example condensed legs and poor weights across disconnected parts.
- **What people say:** A user tested the examples and got poor results; another confirmed a leg collapsed into the wrong position and weight painting failed across separate pieces.
- **Links:** [Hugging Face](https://huggingface.co/Isabellaliu/RigAnything) · [Repo](https://github.com/Isabella98Liu/RigAnything) · [Paper](https://arxiv.org/abs/2502.09615)
- **Discussion:** [1](https://github.com/Isabella98Liu/RigAnything/issues/3)
- **Popularity:** 177 GitHub stars · 8 Hugging Face likes · 84 recent downloads
- **How it works, from the project's page** (picked by a model, not rewritten): “RigAnything predicts skeletons and skinning for diverse 3D assets without a fixed template.” [source](https://huggingface.co/Isabellaliu/RigAnything)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45696267)

### riggen (UniRig ONNX models)

**tool-app** · by baker76 (community) · UniRig skeleton and skin models exported to ONNX (about 3 GB) params · needs about 6 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT (UniRig licence carried over) · released 2026-11 · active

- **What it does:** ONNX exports of UniRig's skeleton and skin-weight networks used by a C++ command-line tool (riggen) that adds a skeleton and skin weights to a 3D model with no Python.
- **Good at:** Python-free, GPU-optional deployment of a UniRig-class rigger.
- **Weak at:** Third-party export; model files total several GB.
- **Research note (no link, unverified):** Example of the ecosystem building ports; the repo states nothing was retrained.
- **Links:** [Hugging Face](https://huggingface.co/baker76/riggen-models)
- **Family** (as declared on Hugging Face): quantized from [UniRig](../generation-image-3d-animation/automatic-rigging.md#unirig)
- **Popularity:** licence on record: mit

### SkinTokens (TokenRig)

**neural-model** · by VAST-AI · about 0.6B (Qwen3-0.6B architecture; GGUF F16 about 1.25 GB for tokenrig, skin VAE and mesh encoder) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu, apple, amd, browser · licence: MIT (a Michelangelo sub-folder is GPL per the maintainers) · released 2026-04 · active

- **What it does:** Unifies skeleton and skin-weight prediction into one autoregressive sequence via learned discrete skin tokens; the official demo needs an NVIDIA GPU with 14 GB but GGUF/ONNX/MLX ports run on CPU, Vulkan, Apple GPUs and browsers.
- **Good at:** The most portable learned rigger: used inside AssetFurnace and in browser/phone demos.
- **Weak at:** Slow progress bars on some setups; a licence clarification thread shows commercial users unsure about the GPL Michelangelo portion.
- **What people say:** A maintainer answered a commercial developer that only the michelangelo subfolder is GPL; another user on a 24 GB 4090 asked why generation is slow. A Hub thread shows someone putting SkinTokens-rigged TRELLIS.2 goblins into a Unity AR scene on a phone.
- **Links:** [Hugging Face](https://huggingface.co/VAST-AI/SkinTokens) · [Repo](https://github.com/VAST-AI-Research/SkinTokens) · [Home](https://huggingface.co/LocalAI-io/SkinTokens-GGUF)
- **Discussion:** [1](https://github.com/VAST-AI-Research/SkinTokens/issues/9) · [2](https://github.com/VAST-AI-Research/SkinTokens/issues/3) · [3](https://huggingface.co/microsoft/TRELLIS.2-4B/discussions/21)
- **Popularity:** 739 GitHub stars · 50 Hugging Face likes · 2,876 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/VAST-AI-Research/SkinTokens/issues/2) · [2](https://github.com/VAST-AI-Research/SkinTokens/issues/5)

### UniRig

**neural-model** · by VAST-AI / Tsinghua · unknown (HF repo about 11.5 GB) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2025-04 · maintained

- **What it does:** Autoregressive skeleton prediction plus a skinning model for diverse meshes; the public HF checkpoint covers only the skeleton and skinning component trained on Articulation-XL2.0.
- **Good at:** Rigging varied characters and creatures with a CUDA GPU of 8 GB or more; large ecosystem of ports (ONNX, WebGPU, MLX).
- **Weak at:** Bones come out numbered (bone_0...) and need mapping to Mixamo or Unity names; some users report the merged mesh placed wrongly; the full paper-scale checkpoints were not released.
- **What people say:** Users ask how to map generated bones to Mixamo format (answers: use the repo's mixamo.yaml mapping or a pelvis-based heuristic); another thread reports wrong merged-mesh position; a Hub thread asks about the full checkpoints. The skeleton stage has since been re-exported to ONNX for desktop tools (QtMeshEditor, a browser/WebGPU build and an MLX port exist on the Hub); the ONNX re-export notes that UniRig's skin-weight head depends on spconv/PTv3 and has no ONNX lowering, so ported versions predict the skeleton only.
- **Links:** [Hugging Face](https://huggingface.co/VAST-AI/UniRig) · [Repo](https://github.com/VAST-AI-Research/UniRig) · [Paper](https://zjp-shadow.github.io/works/UniRig/static/supp/UniRig.pdf)
- **Family** (as declared on Hugging Face): others here built on it: [riggen (UniRig ONNX models)](../generation-image-3d-animation/automatic-rigging.md#riggen-unirig-onnx-models)
- **Discussion:** [1](https://github.com/VAST-AI-Research/UniRig/issues/34) · [2](https://github.com/VAST-AI-Research/UniRig/issues/44)
- **Popularity:** 2,463 GitHub stars · 109 Hugging Face likes · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “UniRig is a unified framework for automatic skeletal rigging of 3D models, developed by Tsinghua University and by Tripo (VAST AI Research).” “Its purpose is to automatically generate a topologically valid skeleton hierarchy for a given 3D input mesh.” [source](https://huggingface.co/VAST-AI/UniRig)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It addresses the significant bottleneck of rigging in 3D animation pipelines by providing a powerful model capable of generating high-quality skeleton hierarchies and skinning weights for a diverse range of input meshes, including humans, animals, fictional characters, and even inorganic structures.” [source](https://huggingface.co/VAST-AI/UniRig)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46568037) · [2](https://github.com/VAST-AI-Research/UniRig/issues/30)

### RigNet

**neural-model** · by Zhan Xu et al. (UMass / Adobe) · small GNNs params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: GPL-3.0 · released 2020 · superseded

- **What it does:** The SIGGRAPH 2020 neural rigging method that predicts skeleton joints and skinning for articulated characters; a Blender add-on (brignet) wraps it.
- **Good at:** Historical baseline; runs on older GPUs.
- **Weak at:** Obsolete preprocessing and path issues dominate its issue tracker (Open3D read errors, preprocessing); GPL.
- **What people say:** Its most-discussed issues are file-read and data preprocessing failures; users report disappointing results on their own OBJ files.
- **Links:** [Repo](https://github.com/zhan-xu/RigNet)
- **Discussion:** [1](https://github.com/zhan-xu/RigNet/issues/9)
- **Popularity:** 1,529 GitHub stars · licence on record: GPL-3.0

## Where to watch

- github.com/VAST-AI-Research (UniRig, SkinTokens)
- github.com/Seed3D (Puppeteer, MagicArticulate)
- huggingface.co/LocalAI-io (GGUF rigging ports)
- r/blender and r/gamedev rigging threads
- SIGGRAPH rigging papers
- huggingface.co/fernandotonon (ONNX rigging exports)
- Hub search "unirig" (ONNX, WebGPU and MLX ports)
