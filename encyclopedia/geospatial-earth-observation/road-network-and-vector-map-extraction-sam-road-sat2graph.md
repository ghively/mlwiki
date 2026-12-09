# Road network and vector map extraction (SAM-Road, Sat2Graph)

*Family: [Geospatial & earth observation](README.md) · 9 entries · maturity: moving-fast · researched 2026-12-02*

Turns aerial or satellite images into road centrelines or a connected graph of intersections and segments, rather than just a pixel mask of road surface.

**Uses:** Updating OpenStreetMap and national road layers from new imagery; Building routable graphs for disaster response where maps are missing; Estimating travel times and connectivity from imagery; Autonomous driving map pre-annotation; Infrastructure inventories

## State of play

Road extraction has moved from pixel segmentation (D-LinkNet, RoboSat) plus skeletonisation to methods that output graphs directly. Sat2Graph (graph-tensor encoding) and RNGDet++ (transformer with iterative graph building) are the reference graph methods; SAM-Road adapts Segment Anything with a light graph head for large-scale, fast vectorised extraction, and SAM-Road++ adds a global-scale dataset and refinements. CRESI is the SpaceNet-5 pipeline that adds travel-time estimates. Most code is research-grade: training is expected, checkpoints are only for benchmark cities, and using your own imagery needs ground-truth graphs or preprocessing, a recurring complaint. Ready-made vector roads (Microsoft Road Detections, Overture) are alternatives to running models, but the Microsoft repository is archived. Topology errors, thin rural roads and occlusion under trees are open problems.

## What's still missing

No open model is maintained to take arbitrary new imagery to an OSM-ready routable graph without ground-truth graphs for retraining; checkpoints are for benchmark cities only, and the Microsoft Road Detections repository was archived.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [RNGDet++](#rngdet) | neural-model | 8 GB | ≤16 GB | nvidia | GPL-3.0 | maintained |
| [Skeletonize-and-trace (scikit-image, sknw, OSMnx)](#skeletonize-and-trace-scikit-image-sknw-osmnx) | classical-method | 1 GB | ≤16 GB | cpu | BSD-3-Clause (scikit-image) | active |
| [CoANet](#coanet) | neural-model | 4 GB | ≤16 GB | nvidia | GPL-3.0 | stale |
| [CRESI (City-scale Road Extraction from Satellite Imagery)](#cresi-city-scale-road-extraction-from-satellite-imagery) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 | stale |
| [D-LinkNet](#d-linknet) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | MIT | stale |
| [RoadTracer](#roadtracer) | neural-model | 4 GB | ≤16 GB | nvidia | MIT | stale |
| [RoboSat (Mapbox)](#robosat-mapbox) | library | 4 GB | ≤16 GB | nvidia, cpu | MIT | stale |
| [SAM-Road](#sam-road) | neural-model | 6 GB | ≤16 GB | nvidia | MIT | stale |
| [Sat2Graph](#sat2graph) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | MIT | stale |

## Entries

### RNGDet++

**neural-model** · by Zhenhua Xu et al. (HKUST) · transformer with instance segmentation params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: GPL-3.0 · released 2022-09 · maintained

- **What it does:** A transformer that iteratively walks along roads to build the graph, improved with instance segmentation and multi-scale feature enhancement; published in RA-L 2023.
- **Good at:** Graph quality on the City-scale and SpaceNet benchmarks, with training code.
- **Weak at:** Iterative tracing is slower than direct methods; GPL-3.0 licence.
- **What people say:** Users trying to train or fine-tune RNGDet++ on their own data ask how to convert segmentation road maps into graph labels, and one reports that fine-tuned weights fail at inference. A Go APLS metric script also failed to build against the current rtreego API.
- **Links:** [Repo](https://github.com/TonyXuQAQ/RNGDetPlusPlus) · [Home](https://tonyxuqaq.github.io/projects/RNGDetPlusPlus/)
- **Discussion:** [1](https://github.com/TonyXuQAQ/RNGDetPlusPlus/issues/18) · [2](https://github.com/TonyXuQAQ/RNGDetPlusPlus/issues/23) · [3](https://github.com/TonyXuQAQ/RNGDetPlusPlus/issues/19) · [4](https://github.com/TonyXuQAQ/RNGDetPlusPlus/issues/3)
- **Popularity:** 113 GitHub stars · licence on record: GPL-3.0

### Skeletonize-and-trace (scikit-image, sknw, OSMnx)

**classical-method** · by community (classical computer vision) · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause (scikit-image) · released unknown · active

- **What it does:** A non-neural post-processing recipe: threshold a road-probability map, skeletonise it, and convert the skeleton to a graph, then use graph libraries to clean topology.
- **Good at:** Gets a first routable graph out of any segmentation model with a few lines of code.
- **Weak at:** Spurs, gaps and false junctions need manual cleanup; no learning of topology.
- **Research note (no link, unverified):** Standard final stage in CRESI-style pipelines.

### CoANet

**neural-model** · by Jie Mei et al. (Nankai University) · connectivity attention network params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: GPL-3.0 · released 2022-11 · stale

- **What it does:** A road extraction network that adds strip convolution and connectivity attention to better preserve road connectivity in the predicted mask.
- **Good at:** Connected road predictions in segmentation form.
- **Weak at:** GPL-3.0 and mask-only output.
- **Links:** [Repo](https://github.com/mj129/CoANet)
- **Popularity:** 144 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “We develop a strip convolution module (SCM) that leverages four strip convolutions to capture long-range context information from different directions and avoid interference from irrelevant regions.” [source](https://github.com/mj129/CoANet)
- **Discussions that name it:** [1](https://github.com/mj129/CoANet/issues/9) · [2](https://github.com/mj129/CoANet/issues/7) · [3](https://github.com/mj129/CoANet/issues/4) · [4](https://github.com/mj129/CoANet/issues/1)

### CRESI (City-scale Road Extraction from Satellite Imagery)

**neural-model** · by CosmiQ Works / In-Q-Tel (Adam Van Etten) · multi-class segmentation (U-Net/ResNet family) plus graph post-processing params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2019-07 · stale

- **What it does:** The SpaceNet 5 baseline: segments roads with speed classes, skeletonises them, and builds a graph with travel-time estimates.
- **Good at:** Routable graphs with speed and travel time, useful for emergency routing.
- **Weak at:** Tied to SpaceNet data formats and a docker environment; archived-feeling since 2022.
- **What people say:** Issues say graph generation fails on imagery that does not come from SpaceNet and report skeleton-to-graph key errors.
- **Links:** [Repo](https://github.com/avanetten/cresi)
- **Discussion:** [1](https://github.com/avanetten/cresi/issues/15) · [2](https://github.com/avanetten/cresi/issues/18)
- **Popularity:** 205 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9978557)

### D-LinkNet

**neural-model** · by Zhou et al. (Beijing University of Posts and Telecommunications) · LinkNet with pretrained encoder and dilated convolutions (tens of millions) params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2018 · stale

- **What it does:** The DeepGlobe road-extraction challenge winner: a LinkNet with a pretrained encoder and dilated centre block that predicts a road-surface mask.
- **Good at:** A classic, easy segmentation baseline that runs on one consumer GPU.
- **Weak at:** Mask output only; needs skeleton and graph post-processing.
- **Research note (no link, unverified):** Still the baseline in new road-extraction papers.
- **Links:** [Repo](https://github.com/zlckanata/DeepGlobe-Road-Extraction-Challenge)
- **Popularity:** 680 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/zlckanata/DeepGlobe-Road-Extraction-Challenge/issues/1) · [2](https://github.com/zlckanata/DeepGlobe-Road-Extraction-Challenge/issues/2) · [3](https://github.com/zlckanata/DeepGlobe-Road-Extraction-Challenge/issues/4) · [4](https://github.com/zlckanata/DeepGlobe-Road-Extraction-Challenge/issues/8) · [5](https://github.com/zlckanata/DeepGlobe-Road-Extraction-Challenge/issues/6)

### RoadTracer

**neural-model** · by MIT CSAIL · CNN with iterative graph construction params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2018-04 · stale

- **What it does:** The earlier iterative approach to road graph extraction: a CNN decides where to extend the road from the current end, building the graph step by step.
- **Good at:** A conceptual predecessor to Sat2Graph and RNGDet.
- **Weak at:** Slow; last updated in 2019.
- **Links:** [Repo](https://github.com/mitroadmaps/roadtracer)
- **Popularity:** 259 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/mitroadmaps/roadtracer/issues/11) · [2](https://github.com/mitroadmaps/roadtracer/issues/43) · [3](https://github.com/mitroadmaps/roadtracer/issues/39) · [4](https://github.com/mitroadmaps/roadtracer/issues/37) · [5](https://github.com/mitroadmaps/roadtracer/issues/26)

### RoboSat (Mapbox)

**library** · by Mapbox · U-Net segmentation pipeline params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2018-06 · stale

- **What it does:** An end-to-end pipeline for semantic segmentation of aerial imagery in slippy-map tile format, extracting roads, buildings and parking lots, with tools to download OSM masks and train.
- **Good at:** A full tile-based workflow from OSM labels to predicted features.
- **Weak at:** Aging dependencies and a tile-centric workflow.
- **What people say:** A long issue thread asks how to run it offline on a local GeoTIFF and how to convert to slippy tiles, which hints at its tile-centric design.
- **Links:** [Repo](https://github.com/mapbox/robosat)
- **Discussion:** [1](https://github.com/mapbox/robosat/issues/200)
- **Popularity:** 2,067 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “RoboSat is an end-to-end pipeline written in Python 3 for feature extraction from aerial and satellite imagery.” [source](https://github.com/mapbox/robosat)
- **Discussions that name it:** [1](https://github.com/mapbox/robosat/pull/118) · [2](https://github.com/mapbox/robosat/pull/138)

### SAM-Road

**neural-model** · by Congrui Hetang, Yihui He et al. (Carnegie Mellon University) · SAM ViT-B backbone (~100M) with light graph head params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2024-02 · stale

- **What it does:** Adapts the Segment Anything Model to predict road and intersection keypoint masks and then vectorises them into a graph with a small head, designed to scale to large images fast.
- **Good at:** Fast, large-scale vector road graph extraction from aerial images.
- **Weak at:** Needs an NVIDIA GPU and the SAM ViT-B checkpoint; training on your own area requires ground-truth graphs; not updated since 2024.
- **What people say:** The busiest issues are people asking how to run it on their own 512 by 512 or other imagery (the author answers that ground-truth graphs are needed to generate keypoint masks), missing requirements files and import errors.
- **Links:** [Repo](https://github.com/htcr/sam_road)
- **Discussion:** [1](https://github.com/htcr/sam_road/issues/32) · [2](https://github.com/htcr/sam_road/issues/33) · [3](https://github.com/htcr/sam_road/issues/37)
- **Popularity:** 303 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/htcr/sam_road/issues/42) · [2](https://github.com/htcr/sam_road/issues/31)

### Sat2Graph

**neural-model** · by MIT CSAIL (Songtao He et al.) · encoder-decoder producing graph-tensor encoding params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2020-07 · stale

- **What it does:** Extracts road graphs from satellite imagery by encoding the graph as a tensor that a standard segmentation-style network can predict, then decoding it back to vertices and edges. Comes with a Docker inference server and an iD editor demo.
- **Good at:** Directly connected road graphs rather than disjoint segments; docker server for use inside OSM editors.
- **Weak at:** Old stack (Go dependency for decoding); dataset download scripts broke.
- **What people say:** Issues include a broken data-download script and a user whose iD editor integration did nothing, where the author asked for browser console logs.
- **Links:** [Repo](https://github.com/songtaohe/Sat2Graph) · [Paper](https://arxiv.org/pdf/2007.09547.pdf)
- **Discussion:** [1](https://github.com/songtaohe/Sat2Graph/issues/4) · [2](https://github.com/songtaohe/Sat2Graph/issues/6)
- **Popularity:** 220 GitHub stars · licence on record: MIT
- **When not to use it, from the project's page** (picked by a model, not rewritten): “This is an experimental model and it performs poorly at places where high resolution satellite imagery is not available.” [source](https://github.com/songtaohe/Sat2Graph)
- **Discussions that name it:** [1](https://github.com/songtaohe/Sat2Graph/issues/18) · [2](https://github.com/songtaohe/Sat2Graph/issues/15) · [3](https://github.com/songtaohe/Sat2Graph/issues/9)

## Where to watch

- SpaceNet and the DeepGlobe/IEEE GRSS challenges
- Authors of Sat2Graph and SAM-Road at MIT and CMU
- OpenStreetMap AI communities (HOT, Meta road detection, Overture)
- opengeos/geoai for packaged road extraction
- Hugging Face tag for road segmentation
