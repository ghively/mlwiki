# Part-aware and artist-style meshes

*Family: [Generation: image, 3D & animation](README.md) · 15 entries · maturity: moving-fast · researched 2026-12-02*

Generates or converts 3D shapes into separated, semantically meaningful parts or into clean, low-poly 'artist-like' meshes with sensible topology.

**Uses:** Multi-colour or multi-part 3D printing; Editable game assets split into parts; Retopology of AI-generated or scanned meshes; Rigging-ready parts (hands, wheels, doors)

## State of play

Part-aware generation has become a crowded research area with several open options (PartCrafter, PartPacker, OmniPart, HoloPart, Hunyuan3D-Part, Roblox CubePart), most of them in 8-12 GB. Artist-style mesh generators (MeshAnything V1/V2, BPT, SATO, MeshAxiom) predict triangles token by token and mostly accept point clouds or meshes as input. Classical retopology (Instant Meshes, QuadriFlow, commercial Quad Remesher) remains the dependable path for clean quads. Licences are a trap: PartPacker is NVIDIA non-commercial, MeshCoder CC-BY-NC-SA, and MeshAxiom's weights have no separate public licence. Open problem: clean topology that survives rigging for arbitrary shapes.

## What's still missing

No open artist-quality mesh generator handles full-complexity assets (face counts in the tens of thousands) with consistent quad topology and rig-friendly edge loops; commercial retopology still wins.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [CubePart](#cubepart) | neural-model | 11.9 GB | ≤16 GB | nvidia | OpenRAIL | active |
| [HoloPart](#holopart) | neural-model | 3.9 GB | ≤16 GB | nvidia | MIT | maintained |
| [Hunyuan3D-Part (P3-SAM and X-Part)](#hunyuan3d-part-p3-sam-and-x-part) | neural-model | 11.4 GB | ≤16 GB | nvidia | not stated on the HF card (repo licence listed as other) | maintained |
| [MeshAxiom-Base](#meshaxiom-base) | neural-model | 25.3 GB | 32 GB class | nvidia, amd | code Apache-2.0; no separate public licence for the weights; DINOv3 tensors under Meta's licence | active |
| [MeshCoder](#meshcoder) | neural-model | 7.9 GB | ≤16 GB | nvidia | CC-BY-NC-SA-4.0 (HF card); repo lists MIT | maintained |
| [OmniPart](#omnipart) | neural-model | 3.6 GB | ≤16 GB | nvidia | MIT | maintained |
| [PartCrafter](#partcrafter) | neural-model | 8 GB | ≤16 GB | nvidia | MIT | maintained |
| [PartField](#partfield) | neural-model | 1.5 GB | ≤16 GB | nvidia | see repo (listed as other) | maintained |
| [PartPacker](#partpacker) | neural-model | 12 GB | ≤16 GB | nvidia | NVIDIA Non-Commercial licence | maintained |
| [SATO (Strips as Tokens)](#sato-strips-as-tokens) | neural-model | ? | ? | nvidia | GPL-3.0 (code) | active |
| [BPT (Blocked and Patchified Tokenization)](#bpt-blocked-and-patchified-tokenization) | neural-model | 2 GB | ≤16 GB | nvidia | MIT (HF weights card); repo licence unspecified | stale |
| [Instant Meshes](#instant-meshes) | classical-method | 1 GB | ≤16 GB | cpu | BSD-style (GitHub lists NOASSERTION) | stale |
| [MeshAnything (V1)](#meshanything-v1) | neural-model | 8 GB | ≤16 GB | nvidia | unspecified on card (repo NOASSERTION) | superseded |
| [MeshAnything V2](#meshanything-v2) | neural-model | 8 GB | ≤16 GB | nvidia | MIT (HF card; GitHub licence field is unspecified) | stale |
| [QuadriFlow](#quadriflow) | classical-method | 1 GB | ≤16 GB | cpu | NOASSERTION (custom text) | stale |

## Entries

### CubePart

**neural-model** · by Roblox · multi-part DiT plus VAE (size not stated) params · needs about 11.9 GB of memory (estimate) · runs on nvidia · licence: OpenRAIL · released 2026-05 · active

- **What it does:** Open-vocabulary, part-controllable text-to-3D: from a global prompt and a user-defined parts schema it generates meshes that assemble into one object while respecting the schema.
- **Good at:** Text-driven generation where you decide which parts exist.
- **Weak at:** Very new; hardware needs not stated.
- **Research note (no link, unverified):** Sits beside Roblox's Cube 3D release.
- **Links:** [Hugging Face](https://huggingface.co/Roblox/cubepart) · [Repo](https://github.com/Roblox/cube/tree/main/cubepart) · [Paper](https://huggingface.co/papers/2605.28763)
- **Popularity:** 1,357 GitHub stars · 26 Hugging Face likes · licence on record: openrail
- **How it works, from the project's page** (picked by a model, not rewritten): “This repository contains the checkpoints for CubePart, a generative framework for open-vocabulary, part-controllable 3D mesh generation.” “Given a global text prompt and a user-defined parts schema, CubePart generates a set of meshes that assemble into a coherent object while respecting the specified semantic structure.” [source](https://huggingface.co/Roblox/cubepart)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Given a global text prompt and a user-defined parts schema, CubePart generates a set of meshes that assemble into a coherent object while respecting the specified semantic structure.” [source](https://huggingface.co/Roblox/cubepart)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48316974) · [2](https://github.com/Roblox/cube/issues/60)

### HoloPart

**neural-model** · by VAST-AI Research · 1.6B params · needs about 3.9 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2025-04 · maintained

- **What it does:** Generative 3D part amodal segmentation: given a mesh and a face mask, it completes each segmented part into a full closed part including hidden interior surfaces.
- **Good at:** Decomposing an existing shape into complete, editable parts.
- **Weak at:** Needs a segmentation step first (SAMesh or similar); a user reported problems with thin surfaces.
- **What people say:** Users asked for an easier install (Pinokio, ComfyUI) and reported that the Hugging Face demo was not working at one point.
- **Links:** [Hugging Face](https://huggingface.co/VAST-AI/HoloPart) · [Repo](https://github.com/VAST-AI-Research/HoloPart)
- **Discussion:** [1](https://github.com/VAST-AI-Research/HoloPart/issues/11) · [2](https://github.com/VAST-AI-Research/HoloPart/issues/2)
- **Popularity:** 679 GitHub stars · 25 Hugging Face likes · 520 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/VAST-AI-Research/HoloPart/issues/4) · [2](https://github.com/VAST-AI-Research/HoloPart/issues/7)

### Hunyuan3D-Part (P3-SAM and X-Part)

**neural-model** · by Tencent · X-Part model 6.6 GB; P3-SAM 0.45 GB params · needs about 11.4 GB of memory (estimate) · runs on nvidia · licence: not stated on the HF card (repo licence listed as other) · released 2025-09 · maintained

- **What it does:** A two-step pipeline: P3-SAM segments any mesh into semantic parts and bounding boxes, then a light version of X-Part generates complete, structure-coherent parts.
- **Good at:** Part segmentation that handles any input mesh; best input for X-Part is a scanned or AI-generated mesh.
- **Weak at:** Only a light X-Part is released; users hit out-of-memory errors even on large GPUs until they reduce the batch size.
- **What people say:** A user reported OOM on a 95 GB GPU for X-Part; another found setting a smaller batch size (32) fixed it. A thread asks whether the 'full-blood' version will be open.
- **Links:** [Hugging Face](https://huggingface.co/tencent/Hunyuan3D-Part) · [Repo](https://github.com/Tencent-Hunyuan/Hunyuan3D-Part)
- **Family** (as declared on Hugging Face): fine-tuned from [Hunyuan3D-2.1 (shape stage)](../generation-image-3d-animation/text-to-3d.md#hunyuan3d-21-shape-stage)
- **Discussion:** [1](https://github.com/Tencent-Hunyuan/Hunyuan3D-Part/issues/9) · [2](https://github.com/Tencent-Hunyuan/Hunyuan3D-Part/issues/1)
- **Popularity:** 569 GitHub stars · 203 Hugging Face likes · 5,867 recent downloads
- **Discussions that name it:** [1](https://github.com/Tencent-Hunyuan/Hunyuan3D-Part/issues/14) · [2](https://github.com/Tencent-Hunyuan/Hunyuan3D-Part/issues/16)

### MeshAxiom-Base

**neural-model** · by AlayaLab · unknown (vertex and topology diffusion checkpoints) params · needs about 25.3 GB of memory (estimate) · runs on nvidia, amd · licence: code Apache-2.0; no separate public licence for the weights; DINOv3 tensors under Meta's licence · released 2026-10 · active

- **What it does:** Generates a triangle mesh from one image and a target face count by placing vertices on a sparse octree and predicting which vertices form each triangle; records a manifest with face counts and boundary-edge reports.
- **Good at:** Controllable face budgets (for example 4K to 8K triangles) and geometry reports; has a sequential low-VRAM mode for ROCm.
- **Weak at:** Linux with CUDA PyTorch 2.7; unclear weight licence; the authors say the 2026-11-30 update's chamfer improvement interval includes zero.
- **Research note (no link, unverified):** Fresh release (updated the day of this check); authors are cautious about claims in the model card.
- **Links:** [Hugging Face](https://huggingface.co/AlayaLab/MeshAxiom-Base) · [Repo](https://github.com/AlayaLab/MeshAxiom) · [Home](https://alaya-lab.github.io/MeshAxiom/)
- **Popularity:** 81 GitHub stars · 18 Hugging Face likes · 248 recent downloads · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “MeshAxiom-Base generates a triangle mesh from one image and a target face count.” [source](https://huggingface.co/AlayaLab/MeshAxiom-Base)

### MeshCoder

**neural-model** · by InternRobotics · LLM-based (size not verified) params · needs about 7.9 GB of memory (estimate) · runs on nvidia · licence: CC-BY-NC-SA-4.0 (HF card); repo lists MIT · released 2025-11 · maintained

- **What it does:** Generates structured, editable Blender-style code from a point cloud so an object is returned as parts with parameters; a 2026 follow-up (MegaParts) scales this to part-aware objects with up to 300 parts.
- **Good at:** Editable, structured part code rather than frozen triangles.
- **Weak at:** Licence conflict between repo and HF card; needs point-cloud input.
- **What people say:** One commenter who works on CAD AI reports that MeshCoder seems to work mainly on shapes close to its training data, and that the current projects lack enough training to handle arbitrary models.
- **Links:** [Hugging Face](https://huggingface.co/InternRobotics/MeshCoder) · [Repo](https://github.com/InternRobotics/MeshCoder)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48177431)
- **Popularity:** 551 GitHub stars · 17 Hugging Face likes · 53 recent downloads · licence on record: cc-by-nc-sa-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “MeshCoder is a framework that converts 3D point clouds into editable Blender Python scripts, enabling programmatic reconstruction and editing of complex human-made objects.” [source](https://github.com/InternRobotics/MeshCoder)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “However, the model is unable to faithfully reconstruct some samples when the point cloud distribution is markedly deviant from that of its training data.” [source](https://github.com/InternRobotics/MeshCoder)
- **Discussions that name it:** [1](https://github.com/Sage-PhysicalAI/MeshCoder/issues/4) · [2](https://github.com/Sage-PhysicalAI/MeshCoder/issues/6) · [3](https://github.com/Sage-PhysicalAI/MeshCoder/issues/3) · [4](https://github.com/Sage-PhysicalAI/MeshCoder/issues/2)

### OmniPart

**neural-model** · by HKU MMLab · unknown params · needs about 3.6 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2025-07 · maintained

- **What it does:** Part-aware 3D generation that decouples semantic planning from structural cohesion, with an interactive demo and released training code (SIGGRAPH Asia 2025).
- **Good at:** MIT licence and training code and data pipeline release.
- **Weak at:** Early-access issues such as a floating point exception in command-line inference.
- **What people say:** Issue threads cover crashes in CLI inference and questions about Blender versions and training.
- **Links:** [Hugging Face](https://huggingface.co/omnipart/OmniPart) · [Repo](https://github.com/HKU-MMLab/OmniPart)
- **Discussion:** [1](https://github.com/HKU-MMLab/OmniPart/issues/5)
- **Popularity:** 242 GitHub stars · 11 Hugging Face likes · licence on record: mit
- **Discussions that name it:** [1](https://github.com/HKU-MMLab/OmniPart/issues/11) · [2](https://github.com/HKU-MMLab/OmniPart/issues/10) · [3](https://github.com/HKU-MMLab/OmniPart/issues/1)

### PartCrafter

**neural-model** · by Lin et al. (Peking Univ., ByteDance, CMU) · 1.44B params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2025-07 · maintained

- **What it does:** A compositional latent diffusion transformer (fine-tuned from TripoSG) that generates a 3D mesh already split into separate parts from one RGB image in one pass; a scene variant handles multi-object layouts.
- **Good at:** Separate parts in one shot; needs only about 8 GB (reduce parts or tokens to save memory).
- **Weak at:** Install problems (missing diso module, metadata errors) and a report that Apple MPS runs but outputs nonsense.
- **What people say:** The most-commented issues are install failures (missing src/diso, build errors) and one user whose MPS run produced nonsense output, so CUDA is the practical path.
- **Links:** [Hugging Face](https://huggingface.co/wgsxm/PartCrafter) · [Repo](https://github.com/wgsxm/PartCrafter) · [Home](https://wgsxm.github.io/projects/partcrafter/)
- **Discussion:** [1](https://github.com/wgsxm/PartCrafter/issues/19) · [2](https://github.com/wgsxm/PartCrafter/issues/25)
- **Popularity:** 2,537 GitHub stars · 36 Hugging Face likes · 1,527 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “PartCrafter is a structured 3D generative model that jointly generates multiple parts and objects from a single RGB image in one shot.” [source](https://huggingface.co/wgsxm/PartCrafter)
- **Discussions that name it:** [1](https://github.com/wgsxm/PartCrafter/issues/20)

### PartField

**neural-model** · by NVIDIA / Toronto · unknown params · needs about 1.5 GB of memory (estimate) · runs on nvidia · licence: see repo (listed as other) · released 2025 · maintained

- **What it does:** A feed-forward model that predicts a part-based feature field for any 3D shape; clustering the features gives a quality part decomposition quickly.
- **Good at:** Fast part segmentation of meshes and point clouds.
- **Weak at:** Segmentation only, not generation; licence terms need checking.
- **Research note (no link, unverified):** Frequently used as the segmentation front end in 2026 part-generation pipelines.
- **Links:** [Hugging Face](https://huggingface.co/cad-weights/PartField) · [Repo](https://github.com/nv-tlabs/PartField)
- **Popularity:** 481 GitHub stars · licence on record: mit
- **Discussions that name it:** [1](https://github.com/nv-tlabs/PartField/issues/6) · [2](https://github.com/nv-tlabs/PartField/issues/4) · [3](https://github.com/nv-tlabs/PartField/issues/10) · [4](https://github.com/nv-tlabs/PartField/issues/9) · [5](https://github.com/nv-tlabs/PartField/issues/8)

### PartPacker

**neural-model** · by NVIDIA Research · unknown params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: NVIDIA Non-Commercial licence · released 2025-05 · maintained

- **What it does:** Generates part-level 3D objects from a single image by packing all parts into two complementary volumes so each part stays complete and interleaved.
- **Good at:** Arbitrary numbers of complete parts; under 12 GB in fp16 per the maintainer (tested on 3090 and 4090).
- **Weak at:** Non-commercial; results vary by seed and a bad background removal can produce a blob.
- **What people say:** A maintainer said inference should take under 12 GB at float16 and that part results can vary a lot across random seeds; a user traced one bad result to rembg defaults leaving a black area.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/PartPacker) · [Repo](https://github.com/NVlabs/PartPacker) · [Paper](https://arxiv.org/abs/2506.09980)
- **Discussion:** [1](https://github.com/NVlabs/PartPacker/issues/3) · [2](https://github.com/NVlabs/PartPacker/issues/4)
- **Popularity:** 825 GitHub stars · 57 Hugging Face likes · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “PartPacker is a three-dimensional (3D) generation model that is able to generate part-level 3D objects from single-view images.” [source](https://huggingface.co/nvidia/PartPacker)
- **Discussions that name it:** [1](https://github.com/NVlabs/PartPacker/issues/5) · [2](https://github.com/NVlabs/PartPacker/issues/2) · [3](https://github.com/NVlabs/PartPacker/pull/7)

### SATO (Strips as Tokens)

**neural-model** · by Xu et al. · unknown params · memory need unknown · runs on nvidia · licence: GPL-3.0 (code) · released 2026 · active

- **What it does:** Artist-style mesh generation that tokenizes triangle strips and gives native UV-segmentation (SIGGRAPH 2026, ACM TOG).
- **Good at:** Meshes that come with usable UV islands.
- **Weak at:** GPL code; very new.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/Xrvitd/SATO)
- **Popularity:** 195 GitHub stars · licence on record: GPL-3.0

### BPT (Blocked and Patchified Tokenization)

**neural-model** · by Tencent Hunyuan · unknown params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: MIT (HF weights card); repo licence unspecified · released 2024-11 · stale

- **What it does:** Compressive mesh tokenization that lets an autoregressive model emit much denser artist-style meshes (CVPR 2025).
- **Good at:** Higher-density point-cloud-conditioned meshes than earlier tokenizers.
- **Weak at:** Image-conditioned inference and training code not released at check time.
- **Research note (no link, unverified):** Mentioned as the tokenizer lineage behind later artist-mesh work.
- **Links:** [Hugging Face](https://huggingface.co/whaohan/bpt) · [Repo](https://github.com/Tencent-Hunyuan/bpt)
- **Popularity:** 312 GitHub stars · 9 Hugging Face likes · licence on record: mit

### Instant Meshes

**classical-method** · by Jakob et al. · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-style (GitHub lists NOASSERTION) · released 2015 · stale

- **What it does:** Field-aligned quad remeshing with an interactive GUI; computes a direction field and extracts clean quad topology.
- **Good at:** Dependable quad retopology for organic meshes; no GPU needed.
- **Weak at:** No upstream commits since early 2022; needs a watertight-ish input and some manual guidance.
- **What people say:** A Hacker News thread about Hunyuan3D noted that remeshing tools struggle with dense AI meshes; commercial Quad Remesher was recommended but was reported to destroy fidelity on Hunyuan3D v2 output.
- **Links:** [Repo](https://github.com/wjakob/instant-meshes)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43419237)
- **Popularity:** 6,326 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40734345) · [2](https://news.ycombinator.com/item?id=40734248) · [3](https://news.ycombinator.com/item?id=40667005) · [4](https://github.com/wjakob/instant-meshes/issues/163) · [5](https://github.com/wjakob/instant-meshes/issues/7) · [6](https://github.com/wjakob/instant-meshes/issues/168)

### MeshAnything (V1)

**neural-model** · by Chen et al. · unknown params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: unspecified on card (repo NOASSERTION) · released 2024-06 · superseded

- **What it does:** The first MeshAnything: artist-created mesh generation from point clouds with a shape-conditioned autoregressive transformer.
- **Good at:** Reference baseline; some users prefer it over V2 on certain inputs.
- **Weak at:** Lower face budget and older tokenization than V2.
- **What people say:** A V2 issue thread asks whether V2 is better than V1, so both are still in circulation.
- **Links:** [Hugging Face](https://huggingface.co/Yiwen-ntu/MeshAnything) · [Repo](https://github.com/buaacyw/MeshAnything)
- **Discussion:** [1](https://github.com/buaacyw/MeshAnythingV2/issues/5)
- **Popularity:** 2,332 GitHub stars · 14 Hugging Face likes · 151 recent downloads

### MeshAnything V2

**neural-model** · by Chen et al. (NTU / Shanghai AI Lab) · 0.5B params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: MIT (HF card; GitHub licence field is unspecified) · released 2024-08 · stale

- **What it does:** Autoregressive transformer that converts a dense mesh or point cloud into a compact artist-style low-poly mesh with hand-made-looking topology, using adjacent-mesh tokenization.
- **Good at:** Turning dense scans or AI meshes into game-ready low-poly shapes (about 8 GB and 45 s per mesh on an A6000).
- **Weak at:** Limited face count; fails on very complex shapes; training code not released.
- **What people say:** A user testing it on AI-generated meshes found the result unsatisfactory and asked if it is worse than V1; another with a scanned OBJ hit a vertex-colour error. The author said a 4090 works on Linux but was unsure about Windows.
- **Links:** [Hugging Face](https://huggingface.co/Yiwen-ntu/MeshAnythingV2) · [Repo](https://github.com/buaacyw/MeshAnythingV2) · [Home](https://buaacyw.github.io/meshanything-v2/)
- **Discussion:** [1](https://github.com/buaacyw/MeshAnythingV2/issues/5) · [2](https://github.com/buaacyw/MeshAnythingV2/issues/2)
- **Popularity:** 1,059 GitHub stars · 27 Hugging Face likes · 2,157 recent downloads · licence on record: mit

### QuadriFlow

**classical-method** · by Huang et al. · needs about 1 GB of memory (estimate) · runs on cpu · licence: NOASSERTION (custom text) · released 2018 · stale

- **What it does:** A scalable quadrangulation method using network flow; the algorithm behind Blender's Quadriflow remesh.
- **Good at:** Robust, watertight quad meshes with controllable face count.
- **Weak at:** Not updated since 2019; no semantic awareness.
- **Research note (no link, unverified):** Used mostly inside Blender.
- **Links:** [Repo](https://github.com/hjwdzh/QuadriFlow)
- **Popularity:** 893 GitHub stars
- **Discussions that name it:** [1](https://github.com/hjwdzh/QuadriFlow/issues/22) · [2](https://github.com/hjwdzh/QuadriFlow/issues/26) · [3](https://github.com/hjwdzh/QuadriFlow/issues/37)

## Where to watch

- github.com/VAST-AI-Research
- github.com/NVlabs and nv-tlabs
- github.com/Tencent-Hunyuan
- github.com/Roblox/cube
- r/blender and r/3Dprinting for retopology complaints
- SIGGRAPH and SIGGRAPH Asia paper code releases
