# Scene-level image-to-3D (multi-object)

*Family: [Generation: image, 3D & animation](README.md) · 11 entries · maturity: early · researched 2026-12-10*

Reconstructs a whole scene or several objects (with layout and pose) from one image, rather than a single isolated object.

**Uses:** Turning a room photo into separate placeable 3D assets; Game-level blockouts from concept art; Composing multi-object scenes for virtual staging; Robotics and simulation scene creation

## State of play

Two families exist: multi-instance diffusion (MIDI-3D, SceneGen) that generates all objects together with attention between them, and Meta's SAM 3D Objects, which reconstructs masked objects with texture and layout and is now being trimmed by the community into GGUF/ggml, MLX and ComfyUI variants. Official requirements are high (SAM 3D Objects says about 32 GB; MIDI-3D's README says about 30 GB), but user reports show both can run in about 15-16 GB with patience or quantisation. Licences differ: MIDI and SceneGen are permissive, SAM 3D is under the custom SAM Licence. The common complaint is scene scale, pose and speed (minutes per scene) rather than quality of single assets.

## What's still missing

No scene-level model that is both well under 16 GB at full quality and fast; layout, scale and pose accuracy of placed objects are still weak, and Tencent's HunyuanWorld-style world generators were not verified to fit 16 GB.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ComfyUI-SAM3DObjects](#comfyui-sam3dobjects) | tool-app | 12 GB | ≤16 GB | nvidia | other (wrapper; weights keep the SAM Licence) | active |
| [Fast-SAM3D](#fast-sam3d) | neural-model | ? | ? | nvidia | MIT (code) | active |
| [HY-WorldMirror 2.0 (HY-World 2.0 reconstruction stage)](#hy-worldmirror-20-hy-world-20-reconstruction-stage) | neural-model | 6.1 GB | ≤16 GB | nvidia | Tencent HY-World 2.0 community licence (not valid in the EU, UK and South Korea) | active |
| [LingBot-Map](#lingbot-map) | neural-model | 5.6 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [MIDI-3D](#midi-3d) | neural-model | 15 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [PartCrafter (multi-part / multi-object generation)](#partcrafter-multi-part--multi-object-generation) | neural-model | 8 GB | ≤16 GB | nvidia | MIT | maintained |
| [SAM 3D Objects](#sam-3d-objects) | neural-model | 16 GB | ≤16 GB | nvidia | SAM Licence (custom; gated on HF) | active |
| [SAM 3D Objects for Apple silicon (MLX bf16)](#sam-3d-objects-for-apple-silicon-mlx-bf16) | neural-model | 9.4 GB | ≤16 GB | apple | SAM Licence | active |
| [SAM 3D Objects GGUF (sam-3d-objects-ggml)](#sam-3d-objects-gguf-sam-3d-objects-ggml) | neural-model | 5.4 GB | ≤16 GB | cpu, nvidia, amd | inherits the SAM Licence for weights | active |
| [sam3d.cpp](#sam3dcpp) | library | ? | ? | cpu, amd, nvidia | Apache-2.0 for the code; weights not relicensed (SAM Licence) | active |
| [SceneGen](#scenegen) | neural-model | 16 GB | ≤16 GB | nvidia | MIT | maintained |

## Entries

### ComfyUI-SAM3DObjects

**tool-app** · by PozzettiAndrea (community) · wrapper around SAM 3D Objects params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: other (wrapper; weights keep the SAM Licence) · released 2025-12 · active

- **What it does:** ComfyUI nodes that split SAM 3D Objects into depth-estimate, per-object and scene-generation stages so models load and unload stage by stage.
- **Good at:** Scene generation inside ComfyUI with lower peak VRAM than the original script.
- **Weak at:** Install failures and CUDA kernel mismatches on new GPUs; an 8 GB user still hit OOM until a later update.
- **What people say:** A user asked for stage-wise load/unload to cut VRAM; the maintainer added it and asked an 8 GB user to retest. Other issues are virtualenv failures and 'no kernel image' errors on new cards.
- **Links:** [Repo](https://github.com/PozzettiAndrea/ComfyUI-SAM3DObjects)
- **Discussion:** [1](https://github.com/PozzettiAndrea/ComfyUI-SAM3DObjects/issues/12) · [2](https://github.com/PozzettiAndrea/ComfyUI-SAM3DObjects/issues/13)
- **Popularity:** 194 GitHub stars
- **Discussions that name it:** [1](https://github.com/PozzettiAndrea/ComfyUI-SAM3DObjects/issues/20) · [2](https://github.com/PozzettiAndrea/ComfyUI-SAM3DObjects/issues/22) · [3](https://github.com/PozzettiAndrea/ComfyUI-SAM3DObjects/issues/25)

### Fast-SAM3D

**neural-model** · by wlfeng0509 (academic) · acceleration of SAM 3D Objects params · memory need unknown · runs on nvidia · licence: MIT (code) · released 2026-07 · active

- **What it does:** An ICML 2026 speed-up of SAM 3D Objects that takes an image plus one or more masks and reconstructs objects faster.
- **Good at:** Reduces the multi-minute SAM 3D latency.
- **Weak at:** Needs the SAM 3D weights and licence; memory benefit not documented in the sources checked.
- **Research note (no link, unverified):** About 200 stars.
- **Links:** [Repo](https://github.com/wlfeng0509/Fast-SAM3D)
- **Popularity:** 206 GitHub stars
- **Discussions that name it:** [1](https://github.com/wlfeng0509/Fast-SAM3D/issues/13) · [2](https://github.com/wlfeng0509/Fast-SAM3D/issues/7) · [3](https://github.com/wlfeng0509/Fast-SAM3D/issues/6) · [4](https://github.com/wlfeng0509/Fast-SAM3D/issues/8) · [5](https://github.com/wlfeng0509/Fast-SAM3D/issues/3)

### HY-WorldMirror 2.0 (HY-World 2.0 reconstruction stage)

**neural-model** · by Tencent Hunyuan · about 1.2B params · needs about 6.1 GB of memory (estimate) · runs on nvidia · licence: Tencent HY-World 2.0 community licence (not valid in the EU, UK and South Korea) · released 2026-04 · active

- **What it does:** Feed-forward reconstruction model that takes multi-view images or a casual video and predicts depth, normals, camera parameters, point clouds and 3D Gaussian splat attributes in one pass. It is the reconstruction stage of the HY-World 2.0 world-model release, which also covers panorama and world generation stages.
- **Good at:** Turning a set of photos or a video into a 3D scene in one forward pass, with several output types together. The model card says it supports a range of input resolutions.
- **Weak at:** The licence excludes the EU, UK and South Korea. The maker recommends CUDA 12.8 and Python 3.11 or newer, so it is a CUDA-first install.
- **What people say:** Users ask how the model is so small and for a runnable demo; a reply attributes the small size to long training runs. A broken link to the model folder returned a 404 page until the maintainers fixed it.
- **Links:** [Hugging Face](https://huggingface.co/tencent/HY-World-2.0) · [Paper](https://arxiv.org/abs/2604.14268)
- **Discussion:** [1](https://huggingface.co/tencent/HY-World-2.0/discussions/3) · [2](https://huggingface.co/tencent/HY-World-2.0/discussions/1) · [3](https://huggingface.co/tencent/HY-World-2.0/discussions/7)

### LingBot-Map

**neural-model** · by Robbyant Team · unknown params · needs about 5.6 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** Feed-forward geometric transformer for streaming 3D reconstruction. It builds a 3D model of a scene from a live or long video sequence, using a paged key-value cache so inference stays steady over long sequences.
- **Good at:** Streaming reconstruction of long video sequences in one pass, with an Apache-2.0 licence. The model card describes a streaming design with a trajectory memory.
- **Weak at:** It reconstructs the geometry of a space rather than generating new objects. The model card gives its speed only for a fixed low input resolution, so higher-resolution use will be slower.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/robbyant/lingbot-map) · [Paper](https://arxiv.org/abs/2604.14141)
- **Popularity:** 374 Hugging Face likes · 29,541 recent downloads · licence on record: apache-2.0

### MIDI-3D

**neural-model** · by VAST AI Research / Beihang / Tsinghua · about 1.7B (safetensors total) params · needs about 15 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-03 · maintained

- **What it does:** Extends a pretrained image-to-3D object model with multi-instance attention to generate several 3D objects of a scene at once from one image plus a segmentation map, optionally textured with MV-Adapter.
- **Good at:** Whole scenes with consistent relative placement in about 40 seconds on a big GPU; permissive licence and a Gradio demo.
- **Weak at:** README warns about 30 GB VRAM although a user measured a peak of 14.7 GB on a 3090; needs a segmentation step; textures need the extra MV-Adapter stage.
- **What people say:** One user reported 14.7 GB peak VRAM and about 140 seconds on an RTX 3090 for a cartoon scene (60 s of that loading the pipeline). Open issues include an unrecognised configuration class error and questions about the quantitative comparisons.
- **Links:** [Hugging Face](https://huggingface.co/VAST-AI/MIDI-3D) · [Repo](https://github.com/VAST-AI-Research/MIDI-3D) · [Paper](https://arxiv.org/abs/2412.03558) · [Home](https://huanngzh.github.io/MIDI-Page)
- **Discussion:** [1](https://github.com/VAST-AI-Research/MIDI-3D/issues/3) · [2](https://github.com/VAST-AI-Research/MIDI-3D/issues/23)
- **Popularity:** 963 GitHub stars · 57 Hugging Face likes · 238 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/VAST-AI-Research/MIDI-3D/issues/25) · [2](https://github.com/VAST-AI-Research/MIDI-3D/issues/2) · [3](https://github.com/VAST-AI-Research/MIDI-3D/issues/34) · [4](https://github.com/VAST-AI-Research/MIDI-3D/issues/24)

### PartCrafter (multi-part / multi-object generation)

**neural-model** · by wgsxm (academic) · compositional DiT params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2025-06 · maintained

- **What it does:** Generates a set of separate part or object meshes from a single image in one pass, a lighter relative of scene generators.
- **Good at:** Permissive licence and modest memory for multi-part assets.
- **Weak at:** Object-sized assemblies rather than room-scale scenes.
- **What people say:** Installs have failed on Windows with a missing src/diso module and a metadata error during dependency setup. A Mac user reported that the MPS port ran without errors but produced empty GLB files, and a training run hit CUDA out-of-memory errors.
- **Links:** [Hugging Face](https://huggingface.co/wgsxm/PartCrafter) · [Repo](https://github.com/wgsxm/PartCrafter) · [Paper](https://arxiv.org/abs/2506.05573)
- **Discussion:** [1](https://github.com/wgsxm/PartCrafter/issues/19) · [2](https://github.com/wgsxm/PartCrafter/issues/20) · [3](https://github.com/wgsxm/PartCrafter/issues/25) · [4](https://github.com/wgsxm/PartCrafter/issues/40)
- **Popularity:** 2,537 GitHub stars · 36 Hugging Face likes · 1,527 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “PartCrafter is a structured 3D generative model that jointly generates multiple parts and objects from a single RGB image in one shot.” [source](https://huggingface.co/wgsxm/PartCrafter)
- **Discussions that name it:** [1](https://github.com/wgsxm/PartCrafter/issues/31) · [2](https://github.com/wgsxm/PartCrafter/issues/2)

### SAM 3D Objects

**neural-model** · by Meta · multi-stage; not stated as one figure params · needs about 16 GB of memory (estimate) · runs on nvidia · licence: SAM Licence (custom; gated on HF) · released 2025-11 · active

- **What it does:** A foundation model that reconstructs geometry, texture and layout of masked objects from a single image, producing Gaussian splats and meshes, and handling occlusion and clutter.
- **Good at:** Strong real-world, cluttered-scene object reconstruction with scene layout.
- **Weak at:** Official minimum is about 32 GB (V100); slow stages; scene transforms sometimes wrong; custom licence.
- **What people say:** A maintainer said the smallest GPU they reliably ran was a V100 (32 GB), but one user ran the demo on a 16 GB RTX 4080 (slowly) while another got out-of-memory on the same card; an RTX 5090 user saw 150 seconds per iteration with CFG on. A Windows build is the most-requested feature.
- **Links:** [Hugging Face](https://huggingface.co/facebook/sam-3d-objects) · [Repo](https://github.com/facebookresearch/sam-3d-objects) · [Paper](https://arxiv.org/abs/2511.16624) · [Home](https://ai.meta.com/blog/sam-3d/)
- **Discussion:** [1](https://github.com/facebookresearch/sam-3d-objects/issues/6) · [2](https://github.com/facebookresearch/sam-3d-objects/issues/30) · [3](https://github.com/facebookresearch/sam-3d-objects/issues/19)
- **Popularity:** 7,791 GitHub stars · 726 Hugging Face likes · 9,205 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “SAM 3D Objects is a foundation model that reconstructs full 3D shape geometry, texture, and layout from a single image, excelling in real-world scenarios with occlusion and clutter by using progressive training and a data engine with human feedback.” [source](https://github.com/facebookresearch/sam-3d-objects)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47015920) · [2](https://github.com/facebookresearch/sam-3d-objects/issues/15)

### SAM 3D Objects for Apple silicon (MLX bf16)

**neural-model** · by mlx-community · bf16 MLX conversion params · needs about 9.4 GB of memory (estimate) · runs on apple · licence: SAM Licence · released 2026-09 · active

- **What it does:** An MLX bf16 conversion of SAM 3D Objects so it can run on Apple-silicon Macs with unified memory.
- **Good at:** Gives Mac users a route without CUDA.
- **Weak at:** Small download count; memory requirement not stated on the card.
- **Research note (no link, unverified):** A couple of hundred downloads.
- **Links:** [Hugging Face](https://huggingface.co/mlx-community/sam-3d-objects-bf16)
- **Family** (as declared on Hugging Face): fine-tuned from [MoGe-3](../vision/metric-depth-estimation.md#moge-3)
- **Popularity:** 2 Hugging Face likes · 162 recent downloads · licence on record: other

### SAM 3D Objects GGUF (sam-3d-objects-ggml)

**neural-model** · by Asher-1 (community) · SAM 3D Objects stages in GGUF f16 / q8_0 / q4_k params · needs about 5.4 GB of memory (estimate) · runs on cpu, nvidia, amd · licence: inherits the SAM Licence for weights · released 2026-09 · active

- **What it does:** A ggml/GGUF conversion of SAM 3D Objects with quantised stage files (for example the structure generator shrinks from about 3.0 GB at f16 to about 0.9 GB at q4_k) and Vulkan or CPU inference, with a CUDA PBR step.
- **Good at:** Trims memory so SAM 3D can run on smaller or non-CUDA GPUs; exports Gaussian PLY and textured GLB.
- **Weak at:** Third-party, young, quality loss at q4_k not independently documented; weights keep the SAM Licence.
- **Research note (no link, unverified):** The HF repo has a few thousand downloads.
- **Links:** [Hugging Face](https://huggingface.co/Asher-1/SAM_3D_OBJECTS_GGUF) · [Repo](https://github.com/Asher-1/sam-3d-objects-ggml)
- **Popularity:** 2 GitHub stars · 1 Hugging Face likes · 4,095 recent downloads

### sam3d.cpp

**library** · by LocalAI (community) · ggml port of SAM 3D params · memory need unknown · runs on cpu, amd, nvidia · licence: Apache-2.0 for the code; weights not relicensed (SAM Licence) · released 2026-10 · active

- **What it does:** A C++/ggml conversion of Meta's SAM 3D that runs natively on CPU or Vulkan with no Python, PyTorch or CUDA, aimed at tracking and extracting 3D objects.
- **Good at:** Dependency-free local runtime.
- **Weak at:** Some CPU geometry checks are still open per the README; conversions are not low-bit quants yet.
- **Research note (no link, unverified):** About 50 stars.
- **Links:** [Repo](https://github.com/localai-org/sam3d.cpp)
- **Popularity:** 54 GitHub stars · licence on record: Apache-2.0

### SceneGen

**neural-model** · by Mengmouxu (academic) · TRELLIS-based params · needs about 16 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2025-08 · maintained

- **What it does:** Single-image multi-object 3D scene generation in one feed-forward pass, building on TRELLIS flow checkpoints and trained on 3D-FUTURE (3DV 2026).
- **Good at:** Fast one-pass multi-object scenes with an MIT licence.
- **Weak at:** README asks for a 16 GB GPU (tested on A100 and 3090); custom-data preprocessing is poorly explained.
- **What people say:** Open issues ask for working requirements, report CFG batch mismatches and ask about condition-image resolution.
- **Links:** [Repo](https://github.com/Mengmouxu/SceneGen) · [Home](https://mengmouxu.github.io/SceneGen)
- **Discussion:** [1](https://github.com/Mengmouxu/SceneGen/issues/27) · [2](https://github.com/Mengmouxu/SceneGen/issues/11)
- **Popularity:** 524 GitHub stars · licence on record: MIT

## Where to watch

- github.com/facebookresearch/sam-3d-objects issues
- github.com/VAST-AI-Research
- HF mlx-community and GGUF conversions of SAM 3D
- r/StableDiffusion and r/comfyui for scene nodes
