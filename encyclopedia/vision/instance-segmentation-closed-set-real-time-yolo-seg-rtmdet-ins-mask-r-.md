# Instance segmentation (closed-set, real-time: YOLO-seg, RTMDet-Ins, Mask R-CNN class)

*Family: [Vision](README.md) · 11 entries · maturity: mature · researched 2026-12-02*

Detects each object of a fixed set of classes and outlines it with its own mask, so touching objects of the same class stay separate.

**Uses:** Measuring or cutting out individual parts on a conveyor; Robot grasp planning; Counting and sizing fruit, cells or boxes; Per-object masks for video editing; Training-data masks for downstream models

## State of play

For a fixed class list you train your own small model, and the default choice is Ultralytics YOLO-seg (v8, 11, 26) because the tooling is easy; the catch is its AGPL-3.0 licence unless you buy an enterprise licence. Permissive alternatives are RF-DETR's segmentation heads (Roboflow, Apache-2.0 for most sizes), Detectron2 Mask R-CNN and OpenMMLab's RTMDet-Ins. OpenMMLab and AdelaiDet repos have gone quiet since 2024, so they are mostly useful as recipes. A new twist is YOLOE, which keeps the YOLO-seg speed but accepts text or visual prompts or runs prompt-free. Mask quality at the edges and small instances remain the weak spots.

## What's still missing

Permissively licensed real-time instance segmenters that match YOLO's tooling are few (RF-DETR is the main one); OpenMMLab and AdelaiDet projects have stalled.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [EoMT (Encoder-only Mask Transformer)](#eomt-encoder-only-mask-transformer) | neural-model | 2 GB | ≤16 GB | nvidia | MIT | active |
| [Mask R-CNN (Detectron2 / torchvision)](#mask-r-cnn-detectron2--torchvision) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu, amd | Apache-2.0 | maintained |
| [RF-DETR Segmentation (nano to xlarge)](#rf-detr-segmentation-nano-to-xlarge) | neural-model | 1 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 for the code and most sizes (check each size card) | active |
| [Ultralytics YOLO-seg (YOLOv8 / YOLO11 / YOLO26)](#ultralytics-yolo-seg-yolov8--yolo11--yolo26) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, npu, browser | AGPL-3.0 (enterprise licence sold separately) | active |
| [YOLOE (segmentation variants)](#yoloe-segmentation-variants) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | AGPL-3.0 | maintained |
| [YOLOv5-seg](#yolov5-seg) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, phone | AGPL-3.0 | maintained |
| [Mask DINO](#mask-dino) | neural-model | 2.5 GB | ≤16 GB | nvidia | Apache-2.0 | stale |
| [RTMDet-Ins](#rtmdet-ins) | neural-model | 0.8 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | stale |
| [SOLOv2 / CondInst (AdelaiDet)](#solov2--condinst-adelaidet) | neural-model | 1.5 GB | ≤16 GB | nvidia | Academic-use licence (repo licence shown as non-standard; check before commercial use) | stale |
| [SparseInst](#sparseinst) | neural-model | 1 GB | ≤16 GB | nvidia | MIT | stale |
| [YOLACT / YOLACT++](#yolact--yolact) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | MIT | superseded |

## Entries

### EoMT (Encoder-only Mask Transformer)

**neural-model** · by TU Eindhoven · ViT-S to ViT-L params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2024-12 · active

- **What it does:** Drops the pixel decoder and runs mask classification directly in a plain ViT, supporting panoptic, instance and semantic.
- **Good at:** A simple, fast universal-segmentation model in a permissive licence.
- **Weak at:** Larger than YOLO-seg; needs a GPU.
- **What people say:** One user suggests EoMT as a segmentation model to fine-tune on DINOv2 and swap in a DINOv3 backbone. Another struggled to load Lightning-saved checkpoints with torch.load.
- **Links:** [Repo](https://github.com/tue-mps/eomt)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44913209) · [2](https://github.com/tue-mps/eomt/issues/62)
- **Popularity:** 661 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “We present the Encoder-only Mask Transformer (EoMT), a minimalist image segmentation model that repurposes a plain Vision Transformer (ViT) to jointly encode image patches and segmentation queries as tokens.” [source](https://github.com/tue-mps/eomt)

### Mask R-CNN (Detectron2 / torchvision)

**neural-model** · by Meta AI (FAIR) · 44M (R50-FPN) params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu, amd · licence: Apache-2.0 · released 2017 · maintained

- **What it does:** The classic two-stage instance segmenter, available in Detectron2 and torchvision with pretrained weights.
- **Good at:** Permissively licensed, well understood, accurate masks.
- **Weak at:** Slow compared with one-stage models; not edge friendly.
- **What people say:** Users recall Mask R-CNN as the instance segmenter they shipped with before YOLO, and one says YOLO now dominates that segment. Others place it among older options next to U-Net and SAM, and a Detectron2 PR fixes ONNX-only export.
- **Links:** [Repo](https://github.com/facebookresearch/detectron2)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45704393) · [2](https://news.ycombinator.com/item?id=38966482) · [3](https://news.ycombinator.com/item?id=48472627) · [4](https://github.com/facebookresearch/detectron2/pull/4120)
- **Popularity:** 35,016 GitHub stars · licence on record: Apache-2.0

### RF-DETR Segmentation (nano to xlarge)

**neural-model** · by Roboflow · ~30M and up params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 for the code and most sizes (check each size card) · released 2025 · active

- **What it does:** DINOv2-backed real-time DETR that adds a segmentation head, with six sizes from nano to xlarge.
- **Good at:** Permissive licence and fine-tunes well on small custom datasets.
- **Weak at:** Newer, so fewer deployment recipes than YOLO; segmentation was a long-promised feature on the tracker.
- **What people say:** The maintainers answered a rotated-box request by saying segmentation was planned and no oriented-box support was scheduled.
- **Links:** [Hugging Face](https://huggingface.co/Roboflow/rf-detr-seg-nano) · [Repo](https://github.com/roboflow/rf-detr)
- **Discussion:** [1](https://github.com/roboflow/rf-detr/issues/56)
- **Popularity:** 10,223 GitHub stars · 2 Hugging Face likes · 474 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “RF-DETR is an end-to-end instance segmentation model that combines ideas from LW-DETR and Deformable DETR: a DINOv2-with-registers style ViT backbone (with an RF-DETR windowing pattern for efficient attention), a multi-scale projector between encoder and decoder, and a multi-scale deformable DETR decoder extended with an instance-segmentation head.” [source](https://huggingface.co/Roboflow/rf-detr-seg-nano)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45988930) · [2](https://news.ycombinator.com/item?id=48984985)

### Ultralytics YOLO-seg (YOLOv8 / YOLO11 / YOLO26)

**neural-model** · by Ultralytics · ~3M to ~60M by size params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, npu, browser · licence: AGPL-3.0 (enterprise licence sold separately) · released 2023-01 · active

- **What it does:** Real-time one-stage instance segmentation heads on the YOLO family with training, export (ONNX, TensorRT, OpenVINO, CoreML, TFLite) and tracking in one package.
- **Good at:** Easiest train-to-deploy path, many sizes, runs on tiny devices.
- **Weak at:** AGPL licence makes closed products awkward; fine boundaries are coarse.
- **What people say:** Users ask how to adapt YOLOv8 to four-channel RGB-D input. A fix PR addresses TFLite static int8 models that detected nothing, and a PR adds ROCm and MIGraphX export for AMD GPUs. The AGPL-3.0 license is a recurring point of discussion.
- **Links:** [Hugging Face](https://huggingface.co/Ultralytics/YOLO26) · [Repo](https://github.com/ultralytics/ultralytics) · [Home](https://docs.ultralytics.com)
- **Family** (as declared on Hugging Face): others here built on it: [Traffic sign detectors on YOLO (European, UK and regional fine-tunes)](../robotics-games-simulation/lane-and-road-scene-perception-lane-detection-traffic-sign-recognition.md#traffic-sign-detectors-on-yolo-european-uk-and-regional-fine-tunes)
- **Discussion:** [1](https://github.com/ultralytics/ultralytics/issues/3432) · [2](https://github.com/ultralytics/ultralytics/pull/1695) · [3](https://github.com/ultralytics/ultralytics/pull/24137) · [4](https://news.ycombinator.com/item?id=46015130) · [5](https://news.ycombinator.com/item?id=46014866)
- **Popularity:** 63,976 GitHub stars · 284 Hugging Face likes · 29,060 recent downloads · licence on record: agpl-3.0

### YOLOE (segmentation variants)

**neural-model** · by Tsinghua MIG · n/a (several sizes) params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: AGPL-3.0 · released 2025-03 · maintained

- **What it does:** YOLO-speed model that segments by text prompt, visual prompt or with no prompt at all (a built-in vocabulary).
- **Good at:** Open-vocabulary segmentation at real-time speed.
- **Weak at:** AGPL; precision under free-text prompts is below a purpose-trained closed-set model.
- **What people say:** One user reported a shape error at inference with specified classes after fine-tuning YOLOE11-seg on a custom class set, while the official pretrained model did not show the error.
- **Links:** [Hugging Face](https://huggingface.co/jameslahm/yoloe) · [Repo](https://github.com/THU-MIG/yoloe)
- **Discussion:** [1](https://github.com/THU-MIG/yoloe/issues/128)
- **Popularity:** 2,348 GitHub stars · 45 Hugging Face likes · 21,644 recent downloads · licence on record: agpl-3.0

### YOLOv5-seg

**neural-model** · by Ultralytics · 2M-88M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: AGPL-3.0 · released 2022-11 · maintained

- **What it does:** Segmentation branch of the older YOLOv5 codebase, still widely deployed.
- **Good at:** Stable, many tutorials, many existing deployments.
- **Weak at:** Superseded by newer Ultralytics models; same AGPL licence.
- **What people say:** Users praise YOLOv5's small weights for embedded deployment and its export paths to TFLite, ONNX and TensorFlow. One user suggests YOLOv8 now handles this kind of segmentation extremely well.
- **Links:** [Repo](https://github.com/ultralytics/yolov5)
- **Discussion:** [1](https://news.ycombinator.com/item?id=23482277) · [2](https://news.ycombinator.com/item?id=38334416) · [3](https://github.com/ultralytics/yolov5/pull/1127) · [4](https://github.com/ultralytics/yolov5/pull/9052)
- **Popularity:** 58,351 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=23485102)

### Mask DINO

**neural-model** · by IDEA-Research · ~50M-200M params · needs about 2.5 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2022-06 · stale

- **What it does:** Unified detection and segmentation DETR with strong accuracy.
- **Good at:** Accuracy when you can afford the GPU.
- **Weak at:** Not real-time on small cards, last update 2023.
- **Research note (no link, unverified):** The GitHub tracker is the main public discussion.
- **Links:** [Repo](https://github.com/IDEA-Research/MaskDINO)
- **Popularity:** 1,574 GitHub stars · licence on record: Apache-2.0

### RTMDet-Ins

**neural-model** · by OpenMMLab · 5M-100M params · needs about 0.8 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2022-12 · stale

- **What it does:** Real-time instance segmentation from MMDetection with tiny to extra-large sizes; OpenVINO conversions exist.
- **Good at:** Fast, permissive licence, MMDetection tooling.
- **Weak at:** MMDetection hasn't had a push since 2024-08, so expect dependency friction.
- **Research note (no link, unverified):** OpenVINO published tiny fp16/int8 builds on HF in 2026.
- **Links:** [Hugging Face](https://huggingface.co/OpenVINO/rtmdet_inst_tiny-int8-ov) · [Repo](https://github.com/open-mmlab/mmdetection)
- **Popularity:** 33,062 GitHub stars · 48 recent downloads · licence on record: apache-2.0

### SOLOv2 / CondInst (AdelaiDet)

**neural-model** · by University of Adelaide · needs about 1.5 GB of memory (estimate) · runs on nvidia · licence: Academic-use licence (repo licence shown as non-standard; check before commercial use) · released 2020-03 · stale

- **What it does:** Box-free and conditional-convolution instance segmentation methods.
- **Good at:** Boundary quality and historical significance.
- **Weak at:** Licence and maintenance.
- **Research note (no link, unverified):** The GitHub tracker is the main public discussion.
- **Links:** [Repo](https://github.com/aim-uofa/AdelaiDet)
- **Popularity:** 3,482 GitHub stars

### SparseInst

**neural-model** · by HUST (hustvl) · ~30M params · needs about 1 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2022-03 · stale

- **What it does:** Fast query-based instance segmentation in Detectron2.
- **Good at:** Speed-accuracy balance for its time; permissive.
- **Weak at:** Last update 2023.
- **Research note (no link, unverified):** The GitHub tracker is the main public discussion.
- **Links:** [Repo](https://github.com/hustvl/SparseInst)
- **Popularity:** 622 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “SparseInst presents a new object representation method, *i.e.*, Instance Activation Maps (IAM), to adaptively highlight informative regions of objects for recognition.” “SparseInst is a conceptually novel, efficient, and fully convolutional framework for real-time instance segmentation.” “In contrast to region boxes or anchors (centers), SparseInst adopts a sparse set of instance activation maps as object representation, to highlight informative regions for each foreground objects.” [source](https://github.com/hustvl/SparseInst)

### YOLACT / YOLACT++

**neural-model** · by UC Davis (dbolya) · 35M params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2019-04 · superseded

- **What it does:** First widely used real-time instance segmenter based on prototype masks.
- **Good at:** MIT licence, simple to read and hack.
- **Weak at:** Older accuracy and no active development.
- **Research note (no link, unverified):** The GitHub tracker is the main public discussion.
- **Links:** [Repo](https://github.com/dbolya/yolact)
- **Popularity:** 5,252 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “A simple, fully convolutional model for real-time instance segmentation.” [source](https://github.com/dbolya/yolact)

## Where to watch

- github.com/ultralytics
- github.com/roboflow/rf-detr
- huggingface.co/Roboflow
- r/computervision
- r/MachineLearning
