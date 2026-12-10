# Aerial building and feature segmentation

*Family: [Geospatial & earth observation](README.md) · 25 entries · maturity: moving-fast · researched 2026-12-02*

Finds and outlines buildings, roofs, fields, solar panels and other features in aerial or satellite images, as masks or vector polygons.

**Uses:** Building footprints for maps and humanitarian mapping; Roof outlines for solar and insurance work; Agricultural field boundaries; Solar-panel and infrastructure inventories; Change detection after disasters

## State of play

There are two practical routes. The first is ready-made data: Microsoft's global footprints (CDLA Permissive 2.0), Google Open Buildings v3 (CC-BY-4.0 or ODbL) and Overture's conflated buildings layer (ODbL) already cover most of the world, so many people never run a model at all. The second is promptable or fine-tuned segmentation: Segment Anything in its 1, 2 and 3 forms, driven from Python through samgeo and geoai (both MIT), plus classic U-Net and DETR models trained on public sets such as WHU, SpaceNet and Inria. SAM 3 adds text prompts ('building') but is gated, uses Meta's own licence, and needs a real GPU; MobileSAM and SAM 2.1 tiny are the sizes that fit small hardware. For field boundaries the new open options are Delineate Anything (AGPL) and the Fields of the World baselines (MIT). Practitioners complain mostly about installation (CUDA, GDAL, Windows), polygon shapes that need regularising, and uneven quality in dense urban or low-resolution areas. HOT's fAIr is the self-hostable path for humanitarian mapping with local fine-tuning.

## What's still missing

No open, commercially licensed, small model gives clean vector roof planes (pitch and orientation) for solar design; box and mask models exist but plane-level roofs are mostly proprietary. There is also no maintained quantized SAM 3 for 8 GB cards.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Building-Regulariser](#building-regulariser) | classical-method | 0.5 GB | ≤16 GB | cpu | MIT | active |
| [Delineate Anything (v2)](#delineate-anything-v2) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | AGPL-3.0 | active |
| [Fields of the World (FTW) baselines](#fields-of-the-world-ftw-baselines) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | MIT (code and TorchGeo-hosted weights) | active |
| [geoai (geoai-py)](#geoai-geoai-py) | library | 4 GB | ≤16 GB | nvidia, cpu | MIT | active |
| [GeoAI.js building-footprint model (geobase)](#geoaijs-building-footprint-model-geobase) | neural-model | 0.2 GB | ≤16 GB | browser, cpu | no licence tag on the Hub card | maintained |
| [Google Open Buildings v3](#google-open-buildings-v3) | tool-app | ? | ? | cpu | CC-BY-4.0 or ODbL v1.0 (your choice) | maintained |
| [HOT fAIr](#hot-fair) | tool-app | 8 GB | ≤16 GB | cpu, nvidia | AGPL-3.0 | active |
| [mask2former-satellite](#mask2former-satellite) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | MIT | active |
| [Microsoft GlobalML Building Footprints](#microsoft-globalml-building-footprints) | tool-app | ? | ? | cpu | CDLA Permissive 2.0 (data) | active |
| [MobileSAM](#mobilesam) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 | maintained |
| [Overture Maps buildings](#overture-maps-buildings) | tool-app | ? | ? | cpu | ODbL (because it contains OpenStreetMap data; other sources must be compatible) | active |
| [Raster Vision](#raster-vision) | library | ? | ? | cpu, nvidia | Apache-2.0 | active |
| [RT-DETR roof detector](#rt-detr-roof-detector) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [SAM 2.1](#sam-21) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [SAM 3 (Segment Anything with concepts)](#sam-3-segment-anything-with-concepts) | neural-model | 6 GB | ≤16 GB | nvidia | Gated on the Hub; Meta's own SAM licence (tagged 'other') | active |
| [SAM-Road](#sam-road) | neural-model | ? | ? | nvidia | MIT | maintained |
| [Segment Anything (SAM 1)](#segment-anything-sam-1) | neural-model | 4 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 | maintained |
| [segment-geospatial (samgeo)](#segment-geospatial-samgeo) | library | 8 GB | ≤16 GB | nvidia, cpu | MIT (FastSAM integration is AGPL) | active |
| [segmentation_models_pytorch](#segmentation_models_pytorch) | library | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [WHU UNet++ EfficientNet-B4 building model](#whu-unet-efficientnet-b4-building-model) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [D-LinkNet (DeepGlobe road extraction)](#d-linknet-deepglobe-road-extraction) | neural-model | ? | ? | nvidia, cpu | MIT | stale |
| [EfficientSAM](#efficientsam) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | stale |
| [FastSAM](#fastsam) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | AGPL-3.0 | stale |
| [Solaris and SpaceNet challenge solutions](#solaris-and-spacenet-challenge-solutions) | library | ? | ? | cpu, nvidia | Apache-2.0 (Solaris); mixed for winning solutions | stale |
| [YOLOv8 building and solar-panel segmenters](#yolov8-building-and-solar-panel-segmenters) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, phone | building models: no licence tag; yolov8s-seg-solar-panels: MIT (YOLOv8 tooling itself is AGPL-3.0) | stale |

## Entries

### Building-Regulariser

**classical-method** · by DPIRD-DMA (community) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · active

- **What it does:** Geometry post-processing (not ML): cleans and regularises building polygons by aligning edges to principal directions and fixing overlaps, the usual last step after a segmentation model.
- **Good at:** Turns ragged raster-to-vector outputs into square, usable footprints.
- **Weak at:** Cannot fix missed or merged buildings; assumes mostly rectilinear structures.
- **What people say:** Users find it works well for axis-aligned buildings but leaves artifacts on diagonal ones, and report an AttributeError when simplification yields a MultiPolygon. They also ask for an edge-count constraint and rotation-only alignment.
- **Links:** [Repo](https://github.com/DPIRD-DMA/Building-Regulariser)
- **Discussion:** [1](https://github.com/DPIRD-DMA/Building-Regulariser/issues/5) · [2](https://github.com/DPIRD-DMA/Building-Regulariser/issues/2) · [3](https://github.com/DPIRD-DMA/Building-Regulariser/issues/4) · [4](https://github.com/DPIRD-DMA/Building-Regulariser/issues/6)
- **Popularity:** 258 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “A Python library for regularizing building footprints in geospatial data.” “This library helps clean up and standardize building polygon geometries by aligning edges to principal directions.” [source](https://github.com/DPIRD-DMA/Building-Regulariser)
- **Discussions that name it:** [1](https://github.com/DPIRD-DMA/Building-Regulariser/issues/9)

### Delineate Anything (v2)

**neural-model** · by Lavreniuk et al. (Kyiv / ESA APEX) · S variant 18 MB checkpoint, full 125 MB params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: AGPL-3.0 · released 2025-04 · active

- **What it does:** Resolution-agnostic field-boundary instance segmentation trained on a 73-million-field dataset covering 0.25 to 10 m imagery, built on Ultralytics.
- **Good at:** Field boundaries across sensors and resolutions without retraining; small weights.
- **Weak at:** AGPL; users report over-merging of neighbouring fields on very high-resolution orthophotos.
- **What people say:** A user mapping fields in Turkey reported incorrect segmentation and over-merging on high-resolution orthophotos; other issues asked for the dataset release.
- **Links:** [Hugging Face](https://huggingface.co/MykolaL/DelineateAnything) · [Repo](https://github.com/Lavreniuk/Delineate-Anything) · [Paper](https://arxiv.org/abs/2504.02534)
- **Discussion:** [1](https://github.com/Lavreniuk/Delineate-Anything/issues/42) · [2](https://github.com/Lavreniuk/Delineate-Anything/issues/3)
- **Popularity:** 174 GitHub stars · 11 Hugging Face likes · 26,588 recent downloads · licence on record: agpl-3.0

### Fields of the World (FTW) baselines

**neural-model** · by Taylor Geospatial Engine and partners · small U-Net-style segmenters params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT (code and TorchGeo-hosted weights) · released 2025-04 · active

- **What it does:** Baseline models and a large benchmark for agricultural field-boundary segmentation from Sentinel-2 image pairs, with weights in TorchGeo and a STAC catalogue of global predictions.
- **Good at:** Open MIT weights; designed to run on ordinary hardware; global prediction catalogue.
- **Weak at:** Sentinel-2 resolution (10 m) limits small fields.
- **What people say:** A pull request added inference commands for Delineate Anything models to the ftw-baselines toolkit.
- **Links:** [Hugging Face](https://huggingface.co/torchgeo/ftw) · [Repo](https://github.com/fieldsoftheworld/ftw-baselines)
- **Discussion:** [1](https://github.com/fieldsoftheworld/ftw-baselines/pull/144)
- **Popularity:** 164 GitHub stars · 687 recent downloads · licence on record: mit

### geoai (geoai-py)

**library** · by Qiusheng Wu / opengeos · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2023-08 · active

- **What it does:** Toolkit that downloads imagery over STAC, prepares chips, trains and runs segmentation, detection and classification models (building footprints, land cover, solar panels, water), runs tiled inference, exports ONNX and offers a QGIS plugin and a foundation-model catalogue with LoRA fine-tuning.
- **Good at:** End-to-end workflow in one package; building-footprint extraction recipes; QGIS plugin for non-coders.
- **Weak at:** README gives no hardware floor or accuracy caveats; Windows and RTX 50-series CUDA setups have caused trouble.
- **What people say:** Issues show Windows users struggling with pixi and conda environments and one RTX 50-series user hitting a CUDA kernel-image error when loading a model in the QGIS plugin.
- **Links:** [Repo](https://github.com/opengeos/geoai)
- **Discussion:** [1](https://github.com/opengeos/geoai/issues/414) · [2](https://github.com/opengeos/geoai/issues/445)
- **Popularity:** 3,511 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “GeoAI is a comprehensive Python package designed to bridge artificial intelligence (AI) and geospatial data analysis, providing researchers and practitioners with intuitive tools for applying machine learning techniques to geographic data.” “GeoAI integrates popular AI frameworks including PyTorch, Transformers, PyTorch Segmentation Models, and specialized geospatial libraries like torchange, enabling users to perform complex geospatial analyses with minimal code.” [source](https://github.com/opengeos/geoai)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48830957) · [2](https://news.ycombinator.com/item?id=45226212)

### GeoAI.js building-footprint model (geobase)

**neural-model** · by geobase / decision-labs · small U-Net-style CNN (ONNX 30 MB, quantized 16 MB) params · needs about 0.2 GB of memory (estimate) · runs on browser, cpu · licence: no licence tag on the Hub card · released 2025-05 · maintained

- **What it does:** A quantized U-Net exported to ONNX that runs in the browser or Node through the GeoAI.js library, taking a GeoJSON polygon and returning building footprints as a FeatureCollection.
- **Good at:** Zero-backend: footprints extracted in a web page; tiny download.
- **Weak at:** Single small CNN derived from a community Space; licence unstated; low user numbers.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/geobase/building-footprint-segmentation)
- **Popularity:** 4 Hugging Face likes · 551 recent downloads

### Google Open Buildings v3

**tool-app** · by Google Research · n/a (dataset) params · memory need unknown · runs on cpu · licence: CC-BY-4.0 or ODbL v1.0 (your choice) · released 2023-05 · maintained

- **What it does:** Dataset, not a model: 1.8 billion building detections over Africa, South Asia, South-East Asia and Latin America with footprint, confidence and Plus Code, filtered above 0.65 confidence.
- **Good at:** Dual licence usable for OpenStreetMap; per-tile precision thresholds supplied.
- **Weak at:** Omissions and false detections (rocks, vegetation); stale imagery in places; the publisher advises human review before OSM import.
- **Research note (no link, unverified):** The publisher's own caveats are the main source.
- **Links:** [Home](https://sites.research.google/gr/open-buildings/)

### HOT fAIr

**tool-app** · by Humanitarian OpenStreetMap Team · base models contributed separately (YOLOv8 and RAMP-style models referenced) params · needs about 8 GB of memory (estimate) · runs on cpu, nvidia · licence: AGPL-3.0 · released unknown · active

- **What it does:** AI-assisted mapping tool: pick a model, run it over an area, validate outputs and fine-tune on local examples; results are published as open data layers. Self-hostable with Docker Compose or Helm.
- **Good at:** Closes the loop between model output and human validation for OSM; self-hostable.
- **Weak at:** A fresh install ships no base models and you must register one; AGPL; README requires at least 8 GB RAM and says nothing about GPUs.
- **What people say:** The busiest GitHub threads are about test coverage and interface labels, a sign of a community project still building basics.
- **Links:** [Repo](https://github.com/hotosm/fAIr) · [Home](https://fair.hotosm.org/)
- **Discussion:** [1](https://github.com/hotosm/fAIr/issues/229) · [2](https://github.com/hotosm/fAIr/issues/10)
- **Popularity:** 163 GitHub stars · licence on record: AGPL-3.0

### mask2former-satellite

**neural-model** · by mfaytin (community) · 107M params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2026-01 · active

- **What it does:** A Swin-based Mask2Former fine-tuned on OpenEarthMap to label every pixel as one of nine land-cover classes (bareland, grass, pavement, road, tree, water, cropland, building, background).
- **Good at:** Whole-scene land-cover and building masks from one model in the transformers library.
- **Weak at:** Single-author checkpoint, trained on one dataset; the building class is one of nine so footprints are rough.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/mfaytin/mask2former-satellite)
- **Popularity:** 10 Hugging Face likes · 999 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “This model is a fine-tuned version of Mask2Former for semantic segmentation of satellite/aerial imagery.” [source](https://huggingface.co/mfaytin/mask2former-satellite)
- **When to use it, from the project's page** (picked by a model, not rewritten): “This model is a fine-tuned version of Mask2Former for semantic segmentation of satellite/aerial imagery.” [source](https://huggingface.co/mfaytin/mask2former-satellite)

### Microsoft GlobalML Building Footprints

**tool-app** · by Microsoft · n/a (dataset produced by regional deep networks) params · memory need unknown · runs on cpu · licence: CDLA Permissive 2.0 (data) · released 2023-06 · active

- **What it does:** Dataset, not a model: building polygons detected from Bing aerial imagery across 225 regions, with confidence scores and heights for a subset, partitioned by country and quadkey as line-delimited GeoJSON.
- **Good at:** Free permissive licence; worldwide coverage updated in 2026; saves running any model.
- **Weak at:** Quality varies by region and is lower in dense cities; remote areas have gaps; the README gives inconsistent counts; files can be huge (one country is 19 GB).
- **What people say:** Issue threads show users unable to open the large national files in QGIS, asking how to access the data, and reporting odd polygon shapes.
- **Links:** [Repo](https://github.com/microsoft/GlobalMLBuildingFootprints)
- **Discussion:** [1](https://github.com/microsoft/GlobalMLBuildingFootprints/issues/3) · [2](https://github.com/microsoft/GlobalMLBuildingFootprints/issues/129) · [3](https://github.com/microsoft/GlobalMLBuildingFootprints/issues/2)
- **Popularity:** 2,000 GitHub stars
- **Discussions that name it:** [1](https://github.com/microsoft/GlobalMLBuildingFootprints/issues/94) · [2](https://github.com/microsoft/GlobalMLBuildingFootprints/issues/87)

### MobileSAM

**neural-model** · by Kyung Hee University (ChaoningZhang) · 9.66M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 · released 2023-06 · maintained

- **What it does:** SAM with the heavy image encoder replaced by a 5M-parameter TinyViT, keeping the same prompts and decoder.
- **Good at:** Runs on a laptop CPU in a few seconds per image; drop-in for SAM pipelines.
- **Weak at:** Quality claimed 'on par' only visually by the authors; no formal geospatial evaluation.
- **What people say:** Users report using MobileSAM on CPU for latency-sensitive vision, in a robot arm project, and in an image annotation tool. A GitHub user reported that training was very slow on a single GPU, taking days.
- **Links:** [Repo](https://github.com/ChaoningZhang/MobileSAM)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44147567) · [2](https://news.ycombinator.com/item?id=42454048) · [3](https://news.ycombinator.com/item?id=41173747) · [4](https://github.com/ChaoningZhang/MobileSAM/issues/91)
- **Popularity:** 5,946 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/ChaoningZhang/MobileSAM/issues/141) · [2](https://github.com/ChaoningZhang/MobileSAM/pull/112) · [3](https://github.com/ChaoningZhang/MobileSAM/issues/68) · [4](https://github.com/ChaoningZhang/MobileSAM/issues/24)

### Overture Maps buildings

**tool-app** · by Overture Maps Foundation · n/a (dataset) params · memory need unknown · runs on cpu · licence: ODbL (because it contains OpenStreetMap data; other sources must be compatible) · released 2023-07 · active

- **What it does:** Dataset, not a model: a conflated global buildings layer that prefers OpenStreetMap and fills gaps with Esri Community Maps, national datasets and the Microsoft and Google ML footprints; published as monthly cloud releases.
- **Good at:** One query-able source that already merges the ML datasets; monthly releases.
- **Weak at:** ODbL share-alike obligations; mixed provenance per feature.
- **Links:** [Repo](https://github.com/OvertureMaps/data) · [Home](https://docs.overturemaps.org/guides/buildings/)
- **Popularity:** 1,183 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46220114) · [2](https://news.ycombinator.com/item?id=36881210) · [3](https://news.ycombinator.com/item?id=45108550) · [4](https://github.com/OvertureMaps/data/issues/224)

### Raster Vision

**library** · by Azavea / community · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 · released unknown · active

- **What it does:** Framework for training and deploying chip classification, object detection and segmentation on satellite, aerial and drone imagery with reproducible pipelines.
- **Good at:** Mature pipeline abstractions and cloud batch support.
- **Weak at:** Heavier than a notebook; less fashionable than SAM-based tools.
- **Links:** [Repo](https://github.com/azavea/raster-vision)
- **Popularity:** 2,247 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Raster Vision is an open source Python library and framework for building computer vision models on satellite, aerial, and other large imagery sets (including oblique drone imagery).” “As a library, Raster Vision provides a full suite of utilities for dealing with all aspects of a geospatial deep learning workflow: reading geo-referenced data, training models, making predictions, and writing out predictions in geo-referenced formats.” [source](https://github.com/azavea/raster-vision)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=18265205) · [2](https://github.com/azavea/raster-vision/pull/337) · [3](https://github.com/azavea/raster-vision/pull/1046) · [4](https://github.com/azavea/raster-vision/pull/575) · [5](https://github.com/azavea/raster-vision/pull/671)

### RT-DETR roof detector

**neural-model** · by Yifeng-Liu (community) · 76.6M params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2024-09 · maintained

- **What it does:** RT-DETR (R101) fine-tuned on the keremberke satellite-building set to put boxes around roofs in satellite imagery; one of the most downloaded roof models on the Hub.
- **Good at:** Quick roof detection with a transformers-compatible detector.
- **Weak at:** Boxes only, not roof outlines or planes.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/Yifeng-Liu/rt-detr-finetuned-for-satellite-image-roofs-detection)
- **Family** (as declared on Hugging Face): fine-tuned from [PekingU/rtdetr_r101vd_coco_o365](https://huggingface.co/PekingU/rtdetr_r101vd_coco_o365)
- **Popularity:** 20 Hugging Face likes · 4,564 recent downloads · licence on record: mit

### SAM 2.1

**neural-model** · by Meta · tiny 38.9M, small 46M, base+ 80.8M, large 224.4M params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2024-09 · maintained

- **What it does:** Promptable image and video segmentation with a streaming-memory design; the tiny and small checkpoints are the practical GPU-poor option for aerial tiles.
- **Good at:** Apache-2.0 weights; four sizes; used inside samgeo and CanopyRS as the mask stage after a detector.
- **Weak at:** Needs prompts (points or boxes) or a detector in front; no built-in geospatial handling.
- **What people say:** Users ask how to run SAM 2 on long video within GPU memory limits, such as a two-hour 720p clip on a 4090. One reader found Grounded SAM useful for segmenting novel classes but less accurate than specialized YOLO segmenters, and was excited to try SAM 2.
- **Links:** [Hugging Face](https://huggingface.co/facebook/sam2.1-hiera-tiny) · [Repo](https://github.com/facebookresearch/sam2)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41105030) · [2](https://github.com/facebookresearch/sam2/issues/264)
- **Popularity:** 20,276 GitHub stars · 31 Hugging Face likes · 162,788 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “SAM2's key strength is its ability to track objects across video frames.” [source](https://huggingface.co/facebook/sam2.1-hiera-tiny)
- **Discussions that name it:** [1](https://github.com/facebookresearch/sam2/issues/90) · [2](https://github.com/facebookresearch/sam2/issues/501) · [3](https://github.com/facebookresearch/sam2/issues/186) · [4](https://github.com/facebookresearch/sam2/issues/81)

### SAM 3 (Segment Anything with concepts)

**neural-model** · by Meta · 860M params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: Gated on the Hub; Meta's own SAM licence (tagged 'other') · released 2025-11 · active

- **What it does:** Promptable segmentation that takes a short text phrase or example and returns masks for every matching instance in an image or video, now usable on aerial tiles through samgeo and CanopyRS.
- **Good at:** Text-prompted 'find all buildings or trees' without training; strong open-vocabulary behaviour.
- **Weak at:** 3.4 GB of weights and a real GPU; gated download; no official ONNX or TensorRT export yet.
- **What people say:** The most-discussed issues ask for official ONNX and TensorRT export for edge deployment, how to fine-tune on custom data, and few-shot transfer from one image to another.
- **Links:** [Hugging Face](https://huggingface.co/facebook/sam3) · [Repo](https://github.com/facebookresearch/sam3)
- **Family** (as declared on Hugging Face): others here built on it: [SAM3-CPU and ONNX/MLX/GGUF ports of SAM 3](../vision/promptable-segmentation-cut-out-by-click-or-text.md#sam3-cpu-and-onnxmlxgguf-ports-of-sam-3)
- **Discussion:** [1](https://github.com/facebookresearch/sam3/issues/224) · [2](https://github.com/facebookresearch/sam3/issues/163) · [3](https://github.com/facebookresearch/sam3/issues/317)
- **Popularity:** 12,449 GitHub stars · 7,706 Hugging Face likes · 1,595,408 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://github.com/facebookresearch/sam3/issues/330) · [2](https://github.com/facebookresearch/sam3/issues/408)

### SAM-Road

**neural-model** · by Georgia Tech (htcr) · SAM ViT-B based params · memory need unknown · runs on nvidia · licence: MIT · released 2024-08 · maintained

- **What it does:** Segment Anything adapted to extract large-scale vectorised road networks (a road graph, not just a mask) from satellite imagery.
- **Good at:** Directly outputs a graph of road segments; far lighter than older graph-extraction pipelines.
- **Weak at:** Trained on US and city benchmark datasets; behaviour on other regions and on small roads is untested here.
- **Research note (no link, unverified):** GitHub shows about 300 stars.
- **Links:** [Repo](https://github.com/htcr/sam_road)
- **Popularity:** 303 GitHub stars · licence on record: MIT

### Segment Anything (SAM 1)

**neural-model** · by Meta · ViT-B 91M, ViT-L 308M, ViT-H 636M params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 · released 2023-04 · maintained

- **What it does:** The original promptable segmenter that started the samgeo ecosystem; still the default in many aerial workflows.
- **Good at:** Huge ecosystem of tools, exports and fine-tunes.
- **Weak at:** Superseded by SAM 2.1 and SAM 3; repo untouched since September 2024; heavy encoder.
- **What people say:** Practitioners call Segment Anything an underappreciated open-weights model that is excellent for computer vision, and report using it for masking in a video tool. A GitHub user asked whether fine-tuning scripts would be released.
- **Links:** [Repo](https://github.com/facebookresearch/segment-anything)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50498473) · [2](https://news.ycombinator.com/item?id=50488377) · [3](https://github.com/facebookresearch/segment-anything/issues/5)
- **Popularity:** 55,214 GitHub stars · licence on record: Apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “The Segment Anything Model (SAM) produces high quality object masks from input prompts such as points or boxes, and it can be used to generate masks for all objects in an image.” [source](https://github.com/facebookresearch/segment-anything)
- **Discussions that name it:** [1](https://github.com/facebookresearch/segment-anything/issues/54) · [2](https://github.com/facebookresearch/segment-anything/issues/185) · [3](https://github.com/facebookresearch/segment-anything/issues/169)

### segment-geospatial (samgeo)

**library** · by Qiusheng Wu / opengeos · n/a (wraps SAM, HQ-SAM, SAM 2, SAM 3, FastSAM) params · needs about 8 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT (FastSAM integration is AGPL) · released 2023-04 · active

- **What it does:** Python package that runs Segment Anything on GeoTIFFs and map tiles with point, box or text prompts and exports GeoPackage, Shapefile or GeoJSON; QGIS plugin and REST API included.
- **Good at:** Turns a SAM into georeferenced vector output; text prompts through Grounding DINO for SAM 1 and 2; large user base.
- **Weak at:** README recommends a GPU with at least 8 GB for large datasets; installation is fragile, especially SAM 3 on Windows; basemap tile downloads carry provider terms.
- **What people say:** GitHub issues are mostly install and environment trouble, such as the SAM 3 extra not being found on Windows and LangSAM failing to initialise in ArcGIS conda environments.
- **Links:** [Repo](https://github.com/opengeos/segment-geospatial)
- **Discussion:** [1](https://github.com/opengeos/segment-geospatial/issues/436) · [2](https://github.com/opengeos/segment-geospatial/issues/85)
- **Popularity:** 4,227 GitHub stars · licence on record: MIT

### segmentation_models_pytorch

**library** · by qubvel-org (community) · n/a (500+ backbones) params · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released unknown · active

- **What it does:** The standard PyTorch library for assembling U-Net, UNet++, DeepLab, FPN and SegFormer-style segmenters from hundreds of pretrained backbones.
- **Good at:** Fastest route to a custom aerial segmentation model; underlies many Hub checkpoints.
- **Weak at:** You still need labelled data and a training loop.
- **What people say:** Users ask why pip cannot find the package in Kaggle notebooks, with installs reporting no matching distribution. Others ask about assertion errors when mask and prediction shapes differ, and attribute errors when building a Unet model.
- **Links:** [Repo](https://github.com/qubvel-org/segmentation_models.pytorch)
- **Discussion:** [1](https://stackoverflow.com/questions/67277719) · [2](https://stackoverflow.com/questions/72600354) · [3](https://stackoverflow.com/questions/75842262)
- **Popularity:** 11,822 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/qubvel-org/segmentation_models.pytorch/pull/757) · [2](https://github.com/qubvel-org/segmentation_models.pytorch/pull/1079) · [3](https://github.com/qubvel-org/segmentation_models.pytorch/pull/1095) · [4](https://github.com/qubvel-org/segmentation_models.pytorch/pull/1057) · [5](https://github.com/qubvel-org/segmentation_models.pytorch/pull/1004)

### WHU UNet++ EfficientNet-B4 building model

**neural-model** · by giswqs (community) · UNet++ with EfficientNet-B4 encoder (84 MB) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** A segmentation_models_pytorch UNet++ trained on the WHU building dataset, usable from geoai.
- **Good at:** Small, permissive and plain; a sane CNN baseline for aerial buildings.
- **Weak at:** Trained on one dataset (WHU); expect domain shift on your imagery.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/giswqs/whu-building-unetplusplus-efficientnet-b4)
- **Popularity:** 7 Hugging Face likes · 1,462 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “A semantic segmentation model for building detection in high-resolution aerial imagery, trained on the WHU Building Dataset.” [source](https://huggingface.co/giswqs/whu-building-unetplusplus-efficientnet-b4)

### D-LinkNet (DeepGlobe road extraction)

**neural-model** · by Beijing Univ. of Posts and Telecommunications (zlckanata) · ResNet34-based U-shape params · memory need unknown · runs on nvidia, cpu · licence: MIT · released 2018 · stale

- **What it does:** LinkNet with dilated convolutions and a pretrained encoder, the classic DeepGlobe road-mask winner.
- **Good at:** Small, simple, well understood; still a common baseline for road masks.
- **Weak at:** Mask only (no topology); trained on 2018 DeepGlobe imagery; repo unmaintained since 2020.
- **Research note (no link, unverified):** Repo has about 680 stars and is the standard citation baseline.
- **Links:** [Repo](https://github.com/zlckanata/DeepGlobe-Road-Extraction-Challenge)
- **Popularity:** 680 GitHub stars · licence on record: MIT

### EfficientSAM

**neural-model** · by Meta / academic (yformer) · small and tiny ViT variants params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2023-12 · stale

- **What it does:** A SAM distilled with masked image pretraining to run faster with a lighter encoder.
- **Good at:** Lighter than SAM 1 with the same prompting.
- **Weak at:** Repository untouched since December 2024.
- **What people say:** One commenter shows EfficientSAM combined with YOLO-World in a demo. Another says that, like other SAM variants, it has been slow to get an official TensorFlow Lite or LiteRT port, and suggests ONNX Runtime instead.
- **Links:** [Repo](https://github.com/yformer/EfficientSAM)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44147532) · [2](https://news.ycombinator.com/item?id=44155827)
- **Popularity:** 2,503 GitHub stars · licence on record: Apache-2.0

### FastSAM

**neural-model** · by CASIA · YOLOv8-seg based (small) params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: AGPL-3.0 · released 2023-06 · stale

- **What it does:** Segment-everything model built on a YOLOv8 segmenter; much faster than SAM 1 but AGPL-licensed.
- **Good at:** Speed on modest GPUs; supported as an optional integration in samgeo.
- **Weak at:** AGPL licence; no updates since mid-2024.
- **What people say:** One commenter reports using FastSAM to split UI screenshots into segments before a language model describes each one, and says this works quite well. Another suggests FastSAM or a YOLO model as a simpler alternative to a heavier tool for finding faces.
- **Links:** [Repo](https://github.com/CASIA-LMC-Lab/FastSAM)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40370833) · [2](https://news.ycombinator.com/item?id=40900200)
- **Popularity:** 8,452 GitHub stars · licence on record: AGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The Fast Segment Anything Model(FastSAM) is a CNN Segment Anything Model trained using only 2% of the SA-1B dataset published by SAM authors.” [source](https://github.com/CASIA-LMC-Lab/FastSAM)

### Solaris and SpaceNet challenge solutions

**library** · by CosmiQ Works / SpaceNet community · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 (Solaris); mixed for winning solutions · released unknown · stale

- **What it does:** Toolkit and archived winning solutions from the SpaceNet building-detection challenges that defined the first generation of aerial footprint models.
- **Good at:** Reference implementations and dataset converters.
- **Weak at:** Frozen in the 2017 to 2020 era; newer libraries replace it.
- **Links:** [Repo](https://github.com/CosmiQ/solaris)
- **Popularity:** 442 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/CosmiQ/solaris/pull/331) · [2](https://github.com/CosmiQ/solaris/pull/294) · [3](https://github.com/CosmiQ/solaris/pull/446) · [4](https://github.com/CosmiQ/solaris/issues/332) · [5](https://github.com/CosmiQ/solaris/issues/392)

### YOLOv8 building and solar-panel segmenters

**neural-model** · by keremberke, finloop (community) · YOLOv8 nano/small segmentation (7 MB for the nano building model) params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: building models: no licence tag; yolov8s-seg-solar-panels: MIT (YOLOv8 tooling itself is AGPL-3.0) · released 2023 · stale

- **What it does:** Tiny Ultralytics YOLOv8 instance segmenters for buildings and for solar panels in aerial imagery.
- **Good at:** CPU-friendly; the solar-panel model has tens of thousands of downloads.
- **Weak at:** Trained on one small public satellite-building set (keremberke/satellite-building-segmentation); Ultralytics AGPL applies when you ship it; not updated since 2023.
- **Research note (no link, unverified):** The Hub download counts show the solar-panel model is the one people actually pull.
- **Links:** [Hugging Face](https://huggingface.co/finloop/yolov8s-seg-solar-panels)
- **Popularity:** 8 Hugging Face likes · 25,283 recent downloads · licence on record: mit

## Where to watch

- opengeos (segment-geospatial, geoai) releases
- facebookresearch/sam3 and sam2
- hotosm/fAIr and fAIr-models
- microsoft/GlobalMLBuildingFootprints updates
- OvertureMaps monthly releases
- fieldsoftheworld/ftw-baselines
- r/gis, r/QGIS and r/openstreetmap
- htcr/sam_road
- ESAOpenSR on GitHub
