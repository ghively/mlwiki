# Class-agnostic and exemplar-based object counting (including crowd density counting)

*Family: [Vision](README.md) · 12 entries · maturity: moving-fast · researched 2026-12-02*

Counts how many of something are in an image, given a few example crops or a text description (class-agnostic), or estimates people density in crowds.

**Uses:** Inventory and stock counts from a photo; Counting cells, seeds, birds or cars; Crowd size estimates at events; Counting items that have no trained detector

## State of play

Class-agnostic counting grew from FamNet (2021) through exemplar-attention and detection-based methods to CountGD and CountGD++, which take text plus visual exemplars on top of a Grounding DINO backbone. Crowd counting is a separate older line (CSRNet, DM-Count, P2PNet) that predicts density maps or head points and is still used for dense crowds. In practice many people now count by running a detector plus a tracker, or by asking a pointing VLM (Molmo, MolmoPoint) to mark every instance. Training on a custom class is still awkward: repos expect specific annotation formats and the maintainers' fine-tuning guides arrive late.

## What's still missing

No maintained, small, easily fine-tuned class-agnostic counter packaged for ONNX or edge devices. Crowd-counting repos are mostly unmaintained research code.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [CountGD / CountGD++](#countgd--countgd) | neural-model | 3 GB | ≤16 GB | nvidia, cpu | MIT | active |
| [Counting by pointing (Molmo / MolmoPoint)](#counting-by-pointing-molmo--molmopoint) | neural-model | 6 GB | ≤16 GB | nvidia, apple | Apache-2.0 | active |
| [GeCo2](#geco2) | neural-model | 2 GB | ≤16 GB | nvidia | Check repo (not stated by GitHub) | active |
| [Intel object-counting (DL Streamer + OpenVINO)](#intel-object-counting-dl-streamer--openvino) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [OpenCV blob and connected-component counting](#opencv-blob-and-connected-component-counting) | classical-method | 0.1 GB | ≤16 GB | cpu, mcu, browser, phone | Apache-2.0 | active |
| [Supervision line and polygon zones](#supervision-line-and-polygon-zones) | library | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [CLIP-EBC](#clip-ebc) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | MIT | stale |
| [CSRNet](#csrnet) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | No licence stated | superseded |
| [DAVE](#dave) | neural-model | 2 GB | ≤16 GB | nvidia | MIT | stale |
| [DM-Count](#dm-count) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [FamNet (Learning To Count Everything)](#famnet-learning-to-count-everything) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | MIT | superseded |
| [P2PNet](#p2pnet) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Non-standard (check repo) | stale |

## Entries

### CountGD / CountGD++

**neural-model** · by University of Oxford (VGG) · 234M params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2024-07 · active

- **What it does:** Open-world counting built on Grounding DINO that accepts text, visual exemplars or both; ++ adds negative and mixed prompts.
- **Good at:** Counting arbitrary things from a phrase and a few boxes, dense scenes.
- **Weak at:** Training on a custom dataset needs the odvg annotation format; repo is GPU-oriented.
- **What people say:** Issues show users asking for custom-dataset fine-tuning instructions and the author promising a guide; one HF user shared a litter-counting variant.
- **Links:** [Hugging Face](https://huggingface.co/nikigoli/CountGDPlusPlus) · [Repo](https://github.com/niki-amini-naieni/CountGD) · [Paper](https://arxiv.org/abs/2512.23351)
- **Discussion:** [1](https://github.com/niki-amini-naieni/CountGD/issues/40)
- **Popularity:** 338 GitHub stars · 2 Hugging Face likes · 456 recent downloads · licence on record: mit

### Counting by pointing (Molmo / MolmoPoint)

**neural-model** · by Ai2 · 8B params · needs about 6 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2024-09 · active

- **What it does:** Ask the VLM to point to every instance of a thing; the number of points is the count.
- **Good at:** Open-ended objects with no setup; you can also see which items were counted.
- **Weak at:** Misses or double-counts in very dense scenes; 8B means heavy hardware.
- **Research note (no link, unverified):** Pointing-based counting is an advertised capability of the Molmo family; see the grounding category. Accuracy in very dense scenes is the open question.
- **Links:** [Hugging Face](https://huggingface.co/allenai/MolmoPoint-8B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-8B](../general-purpose-local-llms/general-purpose-small-chat-and-reasoning-llms-1-14b.md#qwen3-8b)
- **Popularity:** 32 Hugging Face likes · 4,621 recent downloads · licence on record: apache-2.0

### GeCo2

**neural-model** · by University of Ljubljana (jerpelhan) · needs about 2 GB of memory (estimate) · runs on nvidia · licence: Check repo (not stated by GitHub) · released 2025-10 · active

- **What it does:** Generalized-scale few-shot counter using gradual query aggregation, aimed at objects that vary a lot in size.
- **Good at:** Objects at very different scales in one image.
- **Weak at:** Research code.
- **What people say:** One user asked whether GeCo2 supports batch inference or cross-image prompts.
- **Links:** [Hugging Face](https://huggingface.co/jerpelhan/geco2fscd147) · [Repo](https://github.com/jerpelhan/GECO2)
- **Discussion:** [1](https://github.com/jerpelhan/GECO2/issues/2)
- **Popularity:** 188 GitHub stars · 1 Hugging Face likes · licence on record: mit

### Intel object-counting (DL Streamer + OpenVINO)

**neural-model** · by Intel · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2026-08 · active

- **What it does:** OpenVINO packaging of a YOLO26/DETR detector for object counting inside Intel's DL Streamer pipelines.
- **Good at:** Counting with Intel CPU/iGPU/NPU video pipelines.
- **Weak at:** Closed-set COCO classes only.
- **Research note (no link, unverified):** The GitHub tracker is the main public discussion.
- **Links:** [Hugging Face](https://huggingface.co/Intel/object-counting)
- **Popularity:** 1 Hugging Face likes · 131 recent downloads · licence on record: mit

### OpenCV blob and connected-component counting

**classical-method** · by OpenCV community · needs about 0.1 GB of memory (estimate) · runs on cpu, mcu, browser, phone · licence: Apache-2.0 · released 2000 · active

- **What it does:** Thresholding, morphology, distance-transform watershed or Hough circles to count uniform items such as colonies, grains or coins.
- **Good at:** Controlled backgrounds, uniform objects, zero training data, runs anywhere.
- **Weak at:** Falls apart with clutter, touching items or varied appearance.
- **Research note (no link, unverified):** This is long-established classic practice for controlled backgrounds.
- **Links:** [Repo](https://github.com/opencv/opencv)
- **Popularity:** 91,819 GitHub stars · licence on record: Apache-2.0

### Supervision line and polygon zones

**library** · by Roboflow · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2022-11 · active

- **What it does:** Python helpers (LineZone, PolygonZone) that turn tracked detections into entry/exit and in-zone counts.
- **Good at:** Counting passes across a line or objects in a region from any detector plus a tracker.
- **Weak at:** Counts detections, so it is only as good as the detector.
- **Research note (no link, unverified):** Roboflow documents these zone tools alongside its trackers; the library has over 50k GitHub stars.
- **Links:** [Repo](https://github.com/roboflow/supervision)
- **Popularity:** 51,787 GitHub stars · licence on record: MIT

### CLIP-EBC

**neural-model** · by Yiming-M (community) · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2024-03 · stale

- **What it does:** Crowd counting that classifies density bins with CLIP text prompts instead of regressing counts.
- **Good at:** Dense crowd scenes.
- **Weak at:** Repository is archived.
- **Research note (no link, unverified):** The GitHub tracker is the main public discussion.
- **Links:** [Hugging Face](https://huggingface.co/Yiming-M/CLIP-EBC) · [Repo](https://github.com/Yiming-M/CLIP-EBC)
- **Popularity:** 100 GitHub stars · 1 recent downloads · licence on record: mit

### CSRNet

**neural-model** · by community (leeyeehoo PyTorch port) · 16M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: No licence stated · released 2018-02 · superseded

- **What it does:** Dilated-convolution density-map regressor for congested scenes.
- **Good at:** Tiny and trivial to run; a common teaching and baseline model.
- **Weak at:** Blurry density maps, no exemplar prompts.
- **Research note (no link, unverified):** The GitHub tracker is the main public discussion.
- **Links:** [Repo](https://github.com/leeyeehoo/CSRNet-pytorch)
- **Popularity:** 736 GitHub stars

### DAVE

**neural-model** · by University of Ljubljana (jerpelhan) · needs about 2 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2024-03 · stale

- **What it does:** Low-shot counter that first detects candidates then verifies them against the exemplars.
- **Good at:** Reducing false counts of look-alike objects.
- **Weak at:** Superseded by GeCo2 from the same group.
- **Research note (no link, unverified):** The GitHub tracker is the main public discussion.
- **Links:** [Repo](https://github.com/jerpelhan/DAVE)
- **Popularity:** 83 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Low-shot counters estimate the number of objects corresponding to a selected category, based on only few or no exemplars annotated in the image.” “We propose DAVE, a low-shot counter based on a detect-and-verify paradigm, that avoids the aforementioned issues by first generating a high-recall detection set and then verifying the detections to identify and remove the outliers.” [source](https://github.com/jerpelhan/DAVE)

### DM-Count

**neural-model** · by Stony Brook (cvlab) · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2020-09 · stale

- **What it does:** Crowd counting with optimal-transport loss on density maps.
- **Good at:** A solid classic crowd-density baseline.
- **Weak at:** Domain-specific; people only, no exemplars.
- **Research note (no link, unverified):** The GitHub tracker is the main public discussion.
- **Links:** [Repo](https://github.com/cvlab-stonybrook/DM-Count)
- **Popularity:** 248 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “In DM-Count, we use Optimal Transport (OT) to measure the similarity between the normalized predicted density map and the normalized ground truth density map.” [source](https://github.com/cvlab-stonybrook/DM-Count)

### FamNet (Learning To Count Everything)

**neural-model** · by Stony Brook (cvlab) · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2021-04 · superseded

- **What it does:** The paper that introduced the few-shot class-agnostic counting task and its FSC-147 dataset; predicts a density map from a few exemplar boxes.
- **Good at:** Historic baseline.
- **Weak at:** Weaker than attention-based successors.
- **Research note (no link, unverified):** The GitHub tracker is the main public discussion.
- **Links:** [Repo](https://github.com/cvlab-stonybrook/LearningToCountEverything)
- **Popularity:** 449 GitHub stars · licence on record: MIT

### P2PNet

**neural-model** · by Tencent Youtu · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Non-standard (check repo) · released 2021-08 · stale

- **What it does:** Predicts a point per head directly, so it both counts and localises people in a crowd.
- **Good at:** Counting plus localisation of individuals.
- **Weak at:** Not maintained; licence unclear.
- **Research note (no link, unverified):** The GitHub tracker is the main public discussion.
- **Links:** [Repo](https://github.com/TencentYoutuResearch/CrowdCounting-P2PNet)
- **Popularity:** 565 GitHub stars

## Where to watch

- github.com/niki-amini-naieni
- github.com/jerpelhan
- huggingface.co/nikigoli
- r/computervision
