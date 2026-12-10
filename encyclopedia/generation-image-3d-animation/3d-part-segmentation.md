# 3D part segmentation

*Family: [Generation: image, 3D & animation](README.md) · 10 entries · maturity: moving-fast · researched 2026-12-02*

Splits a 3D mesh or point cloud into meaningful parts (arms, wheels, drawers) so they can be edited, rigged, textured or regenerated separately.

**Uses:** Preparing AI-generated meshes for part-based rigging; Feeding part-aware generators such as X-Part; Selecting parts for texturing or material assignment; Open-vocabulary 'find the handle' queries on point clouds

## State of play

The field moved from 2D-lifting (SAMPart3D, PartSLIP-style) to native 3D promptable models (Point-SAM, P3-SAM, PartSAM) and to feature-field methods like PartField that cluster into any number of parts. Most releases are research code with a downloaded checkpoint and a Gradio demo; licences are mixed and sometimes inconsistent, so they need checking before commercial use. The newest wave (GeoSAM2, PartLLM, PartAgent) adds SAM2 priors or language models. Memory use is rarely documented: Tencent's X-Part stage is the notable out-of-memory case, while the segmentation front ends are small.

## What's still missing

Few segmenters document VRAM or run quantised; no mature mesh-native segmenter with a clean permissive licence and weights that is trivially pip-installable.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ComfyUI-PartField and ComfyUI-SegviGen](#comfyui-partfield-and-comfyui-segvigen) | tool-app | ? | ? | nvidia | follows upstream (PartField: NVIDIA licence); SegviGen wrapper licence not stated | maintained |
| [Find3D](#find3d) | neural-model | ? | ? | nvidia | MIT | maintained |
| [GeoSAM2](#geosam2) | neural-model | 0.7 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [P3-SAM (Hunyuan3D-Part)](#p3-sam-hunyuan3d-part) | neural-model | 11.4 GB | ≤16 GB | nvidia | custom Tencent licence in the HF repo (GitHub lists NOASSERTION); check territory limits | maintained |
| [PartField](#partfield) | neural-model | 1.5 GB | ≤16 GB | nvidia | NVIDIA licence (GitHub lists NOASSERTION); some HF mirrors label it MIT | maintained |
| [PartLLM](#partllm) | neural-model | 11.8 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [PartSAM](#partsam) | neural-model | 1.1 GB | ≤16 GB | nvidia | MIT for original code; PartField-derived files remain under the NVIDIA licence | active |
| [Point-SAM](#point-sam) | neural-model | ? | ? | nvidia | MIT | maintained |
| [SAMPart3D](#sampart3d) | neural-model | ? | ? | nvidia | MIT | maintained |
| [SAM3D (Segment Anything in 3D Scenes)](#sam3d-segment-anything-in-3d-scenes) | neural-model | ? | ? | nvidia | MIT | superseded |

## Entries

### ComfyUI-PartField and ComfyUI-SegviGen

**tool-app** · by 3dmindscapper / Aero-Ex (community) · memory need unknown · runs on nvidia · licence: follows upstream (PartField: NVIDIA licence); SegviGen wrapper licence not stated · released 2025-05 · maintained

- **What it does:** ComfyUI node wrappers that run NVIDIA PartField and the SegviGen 3D part-segmentation model inside a graph, so segmentation can feed mesh-generation workflows.
- **Good at:** Lets non-programmers chain segmentation with other ComfyUI 3D nodes.
- **Weak at:** Dependent on upstream weights and on ComfyUI updates.
- **Research note (no link, unverified):** Small projects (about 30 and 50 stars); useful mostly as proof that part segmentation is slotting into ComfyUI 3D workflows.
- **Links:** [Repo](https://github.com/3dmindscapper/ComfyUI-PartField)
- **Popularity:** 33 GitHub stars

### Find3D

**neural-model** · by Ziqi Ma et al. (Caltech) · unknown params · memory need unknown · runs on nvidia · licence: MIT · released 2024-11 · maintained

- **What it does:** Open-world part segmentation of point clouds from a text query: ask for 'wheel' or 'handle' and it highlights matching points.
- **Good at:** Text-queried part finding on new object categories.
- **Weak at:** Language-grounded masks are coarse compared with prompt-point models.
- **Research note (no link, unverified):** About 130 stars; no recent activity since mid-2025.
- **Links:** [Repo](https://github.com/ziqi-ma/Find3D)
- **Popularity:** 129 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/ziqi-ma/Find3D/issues/3) · [2](https://github.com/ziqi-ma/Find3D/issues/2) · [3](https://github.com/ziqi-ma/Find3D/issues/1)

### GeoSAM2

**neural-model** · by VAST AI Research · unknown params · needs about 0.7 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** Adapts SAM2 to 3D part segmentation by prompting on rendered geometry views and fusing the results back onto the mesh (CVPR 2026).
- **Good at:** Permissively licensed part segmentation that builds on a strong 2D prior.
- **Weak at:** Very new; little independent feedback.
- **Research note (no link, unverified):** The repo is about a month old with a few dozen stars.
- **Links:** [Hugging Face](https://huggingface.co/VAST-AI/GeoSAM2) · [Repo](https://github.com/VAST-AI-Research/GeoSAM2) · [Home](https://detailgen3d.github.io/GeoSAM2/)
- **Family** (as declared on Hugging Face): fine-tuned from [facebook/sam2.1-hiera-base-plus](https://huggingface.co/facebook/sam2.1-hiera-base-plus)
- **Popularity:** 78 GitHub stars · 3 Hugging Face likes · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/VAST-AI-Research/GeoSAM2/issues/4) · [2](https://github.com/VAST-AI-Research/GeoSAM2/issues/2)

### P3-SAM (Hunyuan3D-Part)

**neural-model** · by Tencent Hunyuan · 0.45 GB weights (p3sam.safetensors) params · needs about 11.4 GB of memory (estimate) · runs on nvidia · licence: custom Tencent licence in the HF repo (GitHub lists NOASSERTION); check territory limits · released 2025-09 · maintained

- **What it does:** A native 3D point-promptable segmenter: it takes a mesh, predicts masks at several granularities and an IoU score, and merges them into semantic parts with bounding boxes.
- **Good at:** Segments any input mesh (scans, AI-generated, stylised) without rendering views; designed as the front end of the X-Part generator.
- **Weak at:** The paired X-Part generator runs out of memory even on 95 GB GPUs until batch size is cut; only a light X-Part was released.
- **What people say:** One user hit OOM on a 95 GB GPU and an H100 with X-Part; a maintainer-adjacent reply suggested reducing batch size. Others ask whether the 'full-blood' version will be released and where the xpart checkpoint is.
- **Links:** [Hugging Face](https://huggingface.co/tencent/Hunyuan3D-Part) · [Repo](https://github.com/Tencent-Hunyuan/Hunyuan3D-Part) · [Paper](https://arxiv.org/abs/2509.06784) · [Home](https://murcherful.github.io/P3-SAM)
- **Family** (as declared on Hugging Face): fine-tuned from [Hunyuan3D-2.1 (shape stage)](../generation-image-3d-animation/text-to-3d.md#hunyuan3d-21-shape-stage)
- **Discussion:** [1](https://github.com/Tencent-Hunyuan/Hunyuan3D-Part/issues/9) · [2](https://github.com/Tencent-Hunyuan/Hunyuan3D-Part/issues/1)
- **Popularity:** 569 GitHub stars · 203 Hugging Face likes · 5,867 recent downloads
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45478177) · [2](https://github.com/Tencent-Hunyuan/Hunyuan3D-Part/issues/14) · [3](https://github.com/Tencent-Hunyuan/Hunyuan3D-Part/issues/16)

### PartField

**neural-model** · by NVIDIA / University of Toronto · unknown params · needs about 1.5 GB of memory (estimate) · runs on nvidia · licence: NVIDIA licence (GitHub lists NOASSERTION); some HF mirrors label it MIT · released 2025-03 · maintained

- **What it does:** A feed-forward model that predicts a continuous part-based feature field for any 3D shape; clustering the features yields hierarchical part decompositions of meshes, point clouds or Gaussian splats.
- **Good at:** Fast, scalable part decomposition at a chosen granularity; often used as the segmentation front end in part-generation pipelines.
- **Weak at:** No training code; the best Objaverse checkpoint has licensing restrictions; segmentation only.
- **What people say:** A maintainer said there is no clear plan to release training code because of limited bandwidth and data-access issues. A downstream project (PartSAM) had to clarify that PartField-derived files stay under the NVIDIA licence.
- **Links:** [Hugging Face](https://huggingface.co/cad-weights/PartField) · [Repo](https://github.com/nv-tlabs/PartField) · [Home](https://research.nvidia.com/labs/toronto-ai/partfield-release/)
- **Discussion:** [1](https://github.com/nv-tlabs/PartField/issues/4) · [2](https://github.com/czvvd/PartSAM/issues/6)
- **Popularity:** 481 GitHub stars · licence on record: mit
- **Discussions that name it:** [1](https://github.com/nv-tlabs/PartField/issues/6) · [2](https://github.com/nv-tlabs/PartField/issues/10) · [3](https://github.com/nv-tlabs/PartField/issues/9) · [4](https://github.com/nv-tlabs/PartField/issues/8)

### PartLLM

**neural-model** · by czvvd (academic) · unknown params · needs about 11.8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2026-09 · active

- **What it does:** A unified multimodal foundation for 3D part segmentation (SIGGRAPH Asia 2026) that combines a language model with 3D encoders for promptable and instruction-driven segmentation.
- **Good at:** Instruction-style part queries with an Apache-2.0 licence.
- **Weak at:** Size and VRAM not documented in the sources checked; very new.
- **Research note (no link, unverified):** About 170 stars within three months.
- **Links:** [Repo](https://github.com/czvvd/PartLLM)
- **Popularity:** 166 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “PartLLM supports full-shape segmentation with controllable granularity, text-guided part segmentation from part names, and interactive segmentation from 3D point prompts within a single model.” [source](https://github.com/czvvd/PartLLM)
- **When to use it, from the project's page** (picked by a model, not rewritten): “PartLLM supports full-shape segmentation with controllable granularity, text-guided part segmentation from part names, and interactive segmentation from 3D point prompts within a single model.” [source](https://github.com/czvvd/PartLLM)

### PartSAM

**neural-model** · by czvvd (community / academic) · unknown params · needs about 1.1 GB of memory (estimate) · runs on nvidia · licence: MIT for original code; PartField-derived files remain under the NVIDIA licence · released 2025-09 · active

- **What it does:** A promptable part-segmentation model trained on native 3D data (ICLR 2026), built on the PartField encoder, that segments parts from clicks or boxes on a point cloud.
- **Good at:** Interactive SAM-style prompting directly in 3D without multi-view rendering.
- **Weak at:** Mixed licensing: an audit issue found NVIDIA-proprietary files inside an MIT repo, so it is unclear for commercial use.
- **What people say:** A licence-audit issue was filed by a team evaluating it for a commercial product; the author responded by clarifying the split licensing.
- **Links:** [Hugging Face](https://huggingface.co/Czvvd/PartSAM) · [Repo](https://github.com/czvvd/PartSAM) · [Paper](https://arxiv.org/abs/2509.21965) · [Home](https://czvvd.github.io/PartSAMPage)
- **Discussion:** [1](https://github.com/czvvd/PartSAM/issues/6)
- **Popularity:** 146 GitHub stars · 2 Hugging Face likes

### Point-SAM

**neural-model** · by UCSD / Hillbot (Yuchen Zhou et al.) · unknown params · memory need unknown · runs on nvidia · licence: MIT · released 2024-05 · maintained

- **What it does:** A promptable 3D segmentation model for point clouds: click a point and it predicts the part or object mask, like SAM but native 3D.
- **Good at:** Interactive part or object picking on raw point clouds with an MIT licence.
- **Weak at:** Setup errors (missing module, missing demo function) top the issue list.
- **What people say:** About 480 stars; open issues report 'No module named point_sam' and a missing function in the demo app, so first-time setup is rough.
- **Links:** [Repo](https://github.com/zyc00/Point-SAM)
- **Discussion:** [1](https://github.com/zyc00/Point-SAM/issues/12) · [2](https://github.com/zyc00/Point-SAM/issues/27)
- **Popularity:** 482 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/zyc00/Point-SAM/issues/9) · [2](https://github.com/zyc00/Point-SAM/issues/2) · [3](https://github.com/zyc00/Point-SAM/issues/17)

### SAMPart3D

**neural-model** · by Pointcept / HKU · unknown params · memory need unknown · runs on nvidia · licence: MIT · released 2024-11 · maintained

- **What it does:** Segments any object into parts at multiple scales with no preset label set by distilling DINOv2 features from rendered views into a point-cloud backbone.
- **Good at:** Open-world, multi-granularity part segmentation with text-prompt labelling.
- **Weak at:** Needs a Blender rendering step and per-object fitting; custom point-cloud input is poorly documented; no commits since May 2025.
- **What people say:** Issues ask how to run inference on custom point clouds and report floating-point crashes and failures on specific Objaverse files; the maintainers answer by pointing at replacing the sampled coordinates and normals.
- **Links:** [Hugging Face](https://huggingface.co/yhyang-myron/SAMPart3D) · [Repo](https://github.com/Pointcept/SAMPart3D)
- **Discussion:** [1](https://github.com/Pointcept/SAMPart3D/issues/10) · [2](https://github.com/Pointcept/SAMPart3D/issues/18)
- **Popularity:** 584 GitHub stars · 12 Hugging Face likes · licence on record: mit
- **Discussions that name it:** [1](https://github.com/Pointcept/SAMPart3D/issues/22) · [2](https://github.com/Pointcept/SAMPart3D/issues/16) · [3](https://github.com/Pointcept/SAMPart3D/issues/2)

### SAM3D (Segment Anything in 3D Scenes)

**neural-model** · by Pointcept (Yunhan Yang et al.) · n/a (uses SAM) params · memory need unknown · runs on nvidia · licence: MIT · released 2023 · superseded

- **What it does:** Lifts 2D SAM masks from RGB-D frames into a 3D scene segmentation by merging them across views; an early training-free approach.
- **Good at:** Zero-shot instance masks on indoor scans.
- **Weak at:** Instance-level, not part-level; superseded by native 3D models; unrelated to Meta's SAM 3D despite the name.
- **Research note (no link, unverified):** About 1,400 stars, no commits since April 2024.
- **Links:** [Repo](https://github.com/Pointcept/SegmentAnything3D)
- **Popularity:** 1,392 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49265585) · [2](https://github.com/Pointcept/SegmentAnything3D/issues/4)

## Where to watch

- github.com/Tencent-Hunyuan
- github.com/nv-tlabs
- github.com/Pointcept
- github.com/VAST-AI-Research
- arXiv cs.GR and cs.CV (3D part)
- r/StableDiffusion and r/3Dmodeling for ComfyUI 3D nodes
