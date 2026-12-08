# Floor-plan raster parsing

*Family: [Vision](README.md) · 7 entries · maturity: early · researched 2026-12-02*

Reads a floor-plan image and extracts walls, doors, windows and rooms as masks or vector shapes that can be turned into editable CAD or 3D models.

**Uses:** Converting scanned plans to vector walls; 3D walkthroughs from a floor plan image; Real-estate listing automation; Room area and layout extraction; Training data for layout generation

## State of play

The standard open dataset is CubiCasa5K (5,000 annotated plans, CC BY-NC 4.0), and most open models either descend from the 2017 Raster-to-Vector pipeline or are simple U-Net and YOLO fine-tunes on CubiCasa. RoomFormer handles point-cloud density maps rather than raster plans. Since 2025, people fine-tune small vision-language models (Qwen2.5-VL-3B, Gemma) to output structured JSON of rooms and walls, though these adapters are non-commercial because of the data licence. Classic OpenCV pipelines like FloorplanToBlender3d still work for clean, small plans. Open problems are generalising beyond Nordic residential CAD style, hand-drawn sketches, and permissive-licence training data.

## What's still missing

No permissively licensed, general raster floor-plan to vector walls model; most open weights inherit the CubiCasa non-commercial licence and fail on hand-drawn or non-Nordic styles.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [floorplan-to-3d-walls](#floorplan-to-3d-walls) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, browser | MIT | active |
| [Qwen2.5-VL-3B floor plan adapters (SFT and GRPO)](#qwen25-vl-3b-floor-plan-adapters-sft-and-grpo) | neural-model | 8 GB | ≤16 GB | nvidia, apple | apache-2.0 tag, but intended for non-commercial research use because of CubiCasa5K CC BY-NC data and the Qwen licence | active |
| [CubiCasa5K model and dataset](#cubicasa5k-model-and-dataset) | neural-model | 4 GB | ≤16 GB | nvidia | CC BY-NC 4.0 (non-commercial) per the dataset licence quoted on community cards | stale |
| [FloorplanToBlender3d](#floorplantoblender3d) | classical-method | 1 GB | ≤16 GB | cpu | GPL-3.0 | stale |
| [Raster-to-Vector (FloorplanTransformation)](#raster-to-vector-floorplantransformation) | neural-model | 4 GB | ≤16 GB | nvidia | MIT | superseded |
| [RoomFormer](#roomformer) | neural-model | 6 GB | ≤16 GB | nvidia | MIT | stale |
| [RT-DETRv2 floor-plan doors](#rt-detrv2-floor-plan-doors) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | stale |

## Entries

### floorplan-to-3d-walls

**neural-model** · by Yytsi (community) · UNet with ResNet-34 encoder (weights about 98 MB) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: MIT · released 2026-05 · active

- **What it does:** Segments a floor plan into floor, wall, door and window classes at 512 px and feeds a FastAPI server and Three.js viewer for 3D extrusion.
- **Good at:** A ready small model plus full pipeline for CubiCasa-style plans.
- **Weak at:** May miss elements on hand sketches or commercial blueprints; furniture and text are treated as floor.
- **Research note (no link, unverified):** The model card itself warns CubiCasa5K is Nordic-dominated.
- **Links:** [Hugging Face](https://huggingface.co/Yytsi/floorplan-to-3d-walls) · [Repo](https://github.com/Yytsi/floorplan-to-3d)
- **Popularity:** 45 GitHub stars · 6 Hugging Face likes · 560 recent downloads · licence on record: mit

### Qwen2.5-VL-3B floor plan adapters (SFT and GRPO)

**neural-model** · by mudasir13cs (community) · 3B base with LoRA adapter params · needs about 8 GB of memory (estimate) · runs on nvidia, apple · licence: apache-2.0 tag, but intended for non-commercial research use because of CubiCasa5K CC BY-NC data and the Qwen licence · released 2026-08 · active

- **What it does:** Vision-language model adapters that read a plan and output structured JSON of rooms and walls, trained with supervised fine-tuning then GRPO with geometric rewards (method called FloorplanVLM).
- **Good at:** Direct raster to structured output without a hand-built post-processing chain.
- **Weak at:** Non-commercial data origin; needs an 8 GB class GPU; small community.
- **Research note (no link, unverified):** Not checked beyond the Hub card (16 likes).
- **Links:** [Hugging Face](https://huggingface.co/mudasir13cs/qwen25-vl-3b-floorplan-grpo) · [Paper](https://arxiv.org/abs/2602.06507)
- **Family** (as declared on Hugging Face): adapter on [Qwen2.5-VL-3B](../vision/video-question-answering-small-video-llms.md#qwen25-vl-3b)
- **Popularity:** 16 Hugging Face likes · 295 recent downloads · licence on record: apache-2.0

### CubiCasa5K model and dataset

**neural-model** · by CubiCasa · multi-task network based on Raster-to-Vector params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: CC BY-NC 4.0 (non-commercial) per the dataset licence quoted on community cards · released 2019 · stale

- **What it does:** Dataset of 5,000 annotated floor plans plus a multi-task segmentation and heatmap model that detects rooms, icons and wall junctions.
- **Good at:** The common training set and baseline for open floor-plan parsing.
- **Weak at:** Python 3.6 and PyTorch 1.0 era code; the LMDB is about 105 GB; non-commercial terms.
- **Research note (no link, unverified):** Hub fine-tunes frequently note the data is dominated by Nordic residential plans.
- **Links:** [Repo](https://github.com/CubiCasa/CubiCasa5k) · [Paper](https://arxiv.org/abs/1904.01920) · [Home](https://doi.org/10.5281/zenodo.2613548)
- **Popularity:** 638 GitHub stars

### FloorplanToBlender3d

**classical-method** · by grebtsew · n/a (OpenCV-based) params · needs about 1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2021 · stale

- **What it does:** Image-processing library and server that turns a floor-plan image into a Blender 3D model with walls and rooms; no machine learning.
- **Good at:** Runs on low-end hardware, easy 3D output for clean plans.
- **Weak at:** Floor-plan images must be fairly small; tied to Blender 2.93 and Python 3.8.
- **Research note (no link, unverified):** Not checked; about 648 stars.
- **Links:** [Repo](https://github.com/grebtsew/FloorplanToBlender3d)
- **Popularity:** 648 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42193029)

### Raster-to-Vector (FloorplanTransformation)

**neural-model** · by Chen Liu et al. (WashU) · fine-tuned from a pose-estimation network params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2017 · superseded

- **What it does:** ICCV 2017 pipeline that detects junctions and icons with a network, then uses an integer-programming step to assemble a clean vector floor plan and 3D model.
- **Good at:** The classic approach that produces consistent vector output; PyTorch version uses a free solver.
- **Weak at:** Python 2.7, CUDA 8 era; the original needs Gurobi; training images were not released.
- **Research note (no link, unverified):** Not checked; 28 open issues.
- **Links:** [Repo](https://github.com/art-programmer/FloorplanTransformation)
- **Popularity:** 691 GitHub stars · licence on record: MIT

### RoomFormer

**neural-model** · by ETH Zurich (Yuanwen Yue et al.) · unknown params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2023 · stale

- **What it does:** Single-stage transformer that outputs room polygons from top-down density maps projected from 3D scans (Structured3D, SceneCAD), with an extension for room types, doors and windows.
- **Good at:** Room polygons from scan data in one pass.
- **Weak at:** Not a raster-plan parser; compiled deformable attention; Python 3.8 and torch 1.9.
- **Research note (no link, unverified):** Not checked.
- **Links:** [Repo](https://github.com/ywyue/RoomFormer)
- **Popularity:** 346 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “This repository provides code, data and pretrained models for RoomFormer, a Transformer model for single-stage floorplan reconstruction.” [source](https://github.com/ywyue/RoomFormer)
- **When to use it, from the project's page** (picked by a model, not rewritten): “We address 2D floorplan reconstruction from 3D scans.” [source](https://github.com/ywyue/RoomFormer)

### RT-DETRv2 floor-plan doors

**neural-model** · by joshlyman (community) · RT-DETRv2 r18 base params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2026-04 · stale

- **What it does:** Detector fine-tuned on floor plan CAD to find doors.
- **Good at:** A tiny example of symbol spotting on CAD-style plans.
- **Weak at:** Auto-generated model card with no stated dataset or metrics.
- **Research note (no link, unverified):** Not checked.
- **Links:** [Hugging Face](https://huggingface.co/joshlyman/rtdetrv2-floorplancad-doors)
- **Family** (as declared on Hugging Face): fine-tuned from [RT-DETR, RT-DETRv2 and RT-DETRv4](../vision/object-detection.md#rt-detr-rt-detrv2-and-rt-detrv4)
- **Popularity:** 173 recent downloads · licence on record: apache-2.0

## Where to watch

- huggingface.co tag 'floor-plan'
- CubiCasa5K and FloorPlanCAD dataset pages
- arXiv FloorplanVLM follow-ups
- r/computervision and architecture-tech forums
