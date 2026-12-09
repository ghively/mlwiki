# Small-object, tiled and oriented-box detection (aerial, drone, SAHI tiling, rotated DETRs)

*Family: [Vision](README.md) · 11 entries · maturity: mature · researched 2026-12-02*

Finds tiny objects in very large images by slicing them into overlapping tiles, or finds objects at arbitrary angles by predicting rotated rather than axis-aligned boxes.

**Uses:** Vehicle and ship detection in satellite or drone imagery; Pedestrians in wide-angle security video; Buildings, tanks and silos in remote sensing; Text lines and parts at angles; Detecting people far from a high-resolution camera

## State of play

Tiling is a solved wrapper: SAHI (slice, detect, merge) and Roboflow's supervision InferenceSlicer sit around any detector, trading speed for small-object recall. Oriented boxes are well served by Ultralytics YOLO-OBB and by the OpenMMLab family (MMRotate: Oriented R-CNN, RTMDet-R, ReDet), but MMRotate hasn't been updated since 2024-09 and users report trouble reproducing its published numbers. Rotated DETR-style detectors are mostly paper code. RF-DETR's maintainers said in a thread that oriented boxes are not planned. Many people simply train on DOTA-style data with YOLO-OBB and tile at inference.

## What's still missing

No actively maintained open rotated-DETR with a pip-install experience; oriented support is concentrated in Ultralytics (AGPL) and an OpenMMLab that has stopped moving.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [LSKNet](#lsknet) | neural-model | 1.5 GB | ≤16 GB | nvidia | Non-standard (check repo) | maintained |
| [OpenCV minAreaRect from masks](#opencv-minarearect-from-masks) | classical-method | 0.1 GB | ≤16 GB | cpu, mcu, browser, phone | Apache-2.0 | active |
| [RT-DETR / D-FINE / DEIM (real-time DETR family)](#rt-detr--d-fine--deim-real-time-detr-family) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | Apache-2.0 (RT-DETR, D-FINE); DEIM licence not stated by GitHub | active |
| [SAHI (Slicing Aided Hyper Inference)](#sahi-slicing-aided-hyper-inference) | library | 0.1 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | active |
| [supervision InferenceSlicer](#supervision-inferenceslicer) | library | 0.1 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [Ultralytics YOLO-OBB](#ultralytics-yolo-obb) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, phone, npu | AGPL-3.0 (enterprise licence available) | active |
| [DOTA devkit (image splitting utilities)](#dota-devkit-image-splitting-utilities) | library | 0.1 GB | ≤16 GB | cpu | No licence stated | stale |
| [MMRotate (Oriented R-CNN, RTMDet-R, RoI-Transformer family)](#mmrotate-oriented-r-cnn-rtmdet-r-roi-transformer-family) | library | 2 GB | ≤16 GB | nvidia | Apache-2.0 | stale |
| [MMYOLO (RTMDet-Rotated)](#mmyolo-rtmdet-rotated) | library | 1.5 GB | ≤16 GB | nvidia | GPL-3.0 | stale |
| [OBBDetection](#obbdetection) | library | 2 GB | ≤16 GB | nvidia | Apache-2.0 | stale |
| [ReDet](#redet) | neural-model | 2 GB | ≤16 GB | nvidia | Apache-2.0 | stale |

## Entries

### LSKNet

**neural-model** · by Nankai University · ~4M-30M backbone params · needs about 1.5 GB of memory (estimate) · runs on nvidia · licence: Non-standard (check repo) · released 2023-03 · maintained

- **What it does:** Lightweight remote-sensing backbone with large selective kernels, used inside oriented detectors.
- **Good at:** Strong small backbone for aerial scenes.
- **Weak at:** Research licence ambiguity; MMRotate ecosystem.
- **What people say:** One user asked how to convert the FAIR1M 1.0 dataset into DOTA format for use with LSKNet.
- **Links:** [Repo](https://github.com/zcablii/LSKNet)
- **Discussion:** [1](https://github.com/zcablii/LSKNet/issues/88)
- **Popularity:** 706 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “LSKNet can dynamically adjust its large spatial receptive field to better model the ranging context of various objects in remote sensing scenarios.” [source](https://github.com/zcablii/LSKNet)

### OpenCV minAreaRect from masks

**classical-method** · by OpenCV community · needs about 0.1 GB of memory (estimate) · runs on cpu, mcu, browser, phone · licence: Apache-2.0 · released 2000 · active

- **What it does:** Fit a rotated rectangle around a segmentation mask or contour; a cheap way to get oriented boxes from any instance segmenter.
- **Good at:** No oriented training data needed.
- **Weak at:** Only as good as the mask; overlapping objects merge.
- **Research note (no link, unverified):** The GitHub tracker is the main public discussion.
- **Links:** [Repo](https://github.com/opencv/opencv)
- **Popularity:** 91,819 GitHub stars · licence on record: Apache-2.0

### RT-DETR / D-FINE / DEIM (real-time DETR family)

**neural-model** · by Baidu / USTC / Intellindust · ~10M-70M params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 (RT-DETR, D-FINE); DEIM licence not stated by GitHub · released 2023-05 · active

- **What it does:** Real-time end-to-end DETR detectors, commonly fine-tuned on small-object datasets and run with tiling.
- **Good at:** NMS-free, strong with small objects when trained at higher resolution.
- **Weak at:** No oriented-box heads in the main releases.
- **What people say:** Users report multi-GPU training hangs with NCCL timeouts, FP16 TensorRT engines missing many detections, and a segfault when converting ONNX to TensorRT. Others ask about keeping image aspect ratio and about fine-tuning results on VisDrone.
- **Links:** [Repo](https://github.com/Peterande/D-FINE)
- **Discussion:** [1](https://github.com/Peterande/D-FINE/issues/39) · [2](https://github.com/Peterande/D-FINE/issues/44) · [3](https://github.com/Peterande/D-FINE/issues/84) · [4](https://github.com/Peterande/D-FINE/issues/139) · [5](https://github.com/Peterande/D-FINE/issues/37)
- **Popularity:** 3,439 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48643825)

### SAHI (Slicing Aided Hyper Inference)

**library** · by OBSS · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2021-01 · active

- **What it does:** Wraps Ultralytics, MMDetection, Detectron2, torchvision, Hugging Face and others to slice an image, run the detector per tile and merge boxes or masks.
- **Good at:** Detecting small objects in 4K-plus images with a standard detector, no retraining.
- **Weak at:** Multiplies inference time; duplicate merging needs tuning.
- **What people say:** Ultralytics threads about satellite images and 8K cameras repeatedly end with 'use sliding-window or train at higher resolution'; SAHI and similar patch libraries are the community answer.
- **Links:** [Repo](https://github.com/obss/sahi)
- **Discussion:** [1](https://github.com/ultralytics/ultralytics/issues/772)
- **Popularity:** 5,627 GitHub stars · licence on record: MIT

### supervision InferenceSlicer

**library** · by Roboflow · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2022-11 · active

- **What it does:** Tile-and-merge helper in the supervision library that works with any detector's output.
- **Good at:** Drop-in with supervision's annotators, trackers and zones.
- **Weak at:** Same tiling cost trade-off as SAHI.
- **Research note (no link, unverified):** Listed in the supervision library next to the zone and annotator tools.
- **Links:** [Repo](https://github.com/roboflow/supervision)
- **Popularity:** 51,787 GitHub stars · licence on record: MIT

### Ultralytics YOLO-OBB

**neural-model** · by Ultralytics · ~3M to ~60M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, phone, npu · licence: AGPL-3.0 (enterprise licence available) · released 2024-01 · active

- **What it does:** YOLO variants that predict rotated boxes, pretrained on the DOTA aerial dataset; export to ONNX, TensorRT, OpenVINO and mobile runtimes.
- **Good at:** Simplest path to rotated boxes; community fine-tunes for aircraft, cards, ships.
- **Weak at:** AGPL; angle regression at the 90 degree boundary can wobble on elongated objects.
- **Research note (no link, unverified):** Hub search turns up many hobby and domain OBB models (collectible cards, aircraft, assembly parts).
- **Links:** [Hugging Face](https://huggingface.co/openvision/yolo26-n-obb) · [Repo](https://github.com/ultralytics/ultralytics)
- **Popularity:** 63,976 GitHub stars · 1 Hugging Face likes · 37 recent downloads · licence on record: agpl-3.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “This is the Oriented Bounding Box (OBB) variant optimized for detecting rotated objects in aerial and satellite imagery.” [source](https://huggingface.co/openvision/yolo26-n-obb)

### DOTA devkit (image splitting utilities)

**library** · by Wuhan University · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: No licence stated · released 2018-03 · stale

- **What it does:** Scripts to split huge DOTA images into overlapping patches and merge rotated detections back.
- **Good at:** The standard way aerial datasets were tiled for training.
- **Weak at:** Python 2-era code, no licence.
- **Research note (no link, unverified):** The GitHub tracker is the main public discussion.
- **Links:** [Repo](https://github.com/CAPTAIN-WHU/DOTA_devkit)
- **Popularity:** 678 GitHub stars

### MMRotate (Oriented R-CNN, RTMDet-R, RoI-Transformer family)

**library** · by OpenMMLab · varies params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2022-02 · stale

- **What it does:** Benchmark toolbox of rotated detectors with DOTA and HRSC2016 recipes.
- **Good at:** A wide range of published rotated detectors under a permissive licence.
- **Weak at:** No push since 2024-09; reproduction issues are common.
- **What people say:** The most-commented issue reports reproduced accuracy well below the official numbers for RTMDet, Oriented R-CNN and RetinaNet.
- **Links:** [Repo](https://github.com/open-mmlab/mmrotate)
- **Discussion:** [1](https://github.com/open-mmlab/mmrotate/issues/1036)
- **Popularity:** 2,183 GitHub stars · licence on record: Apache-2.0

### MMYOLO (RTMDet-Rotated)

**library** · by OpenMMLab · varies params · needs about 1.5 GB of memory (estimate) · runs on nvidia · licence: GPL-3.0 · released 2022-09 · stale

- **What it does:** YOLO-family toolbox with the rotated RTMDet.
- **Good at:** Real-time rotated detection recipes.
- **Weak at:** GPL and abandoned since 2024.
- **Research note (no link, unverified):** The GitHub tracker is the main public discussion.
- **Links:** [Repo](https://github.com/open-mmlab/mmyolo)
- **Popularity:** 3,492 GitHub stars · licence on record: GPL-3.0

### OBBDetection

**library** · by jbwang1997 · varies params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2021-04 · stale

- **What it does:** Oriented object detection library on MMDetection with Gliding Vertex, Oriented R-CNN.
- **Good at:** Convenient before MMRotate existed.
- **Weak at:** Superseded by MMRotate.
- **Research note (no link, unverified):** The GitHub tracker is the main public discussion.
- **Links:** [Repo](https://github.com/jbwang1997/OBBDetection)
- **Popularity:** 612 GitHub stars · licence on record: Apache-2.0

### ReDet

**neural-model** · by Wuhan University · ~30M params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2021-01 · stale

- **What it does:** Rotation-equivariant detector for aerial objects (CVPR 2021).
- **Good at:** Reference method for rotated detection.
- **Weak at:** Old and unmaintained.
- **Research note (no link, unverified):** The GitHub tracker is the main public discussion.
- **Links:** [Repo](https://github.com/csuhan/ReDet)
- **Popularity:** 428 GitHub stars · licence on record: Apache-2.0

## Where to watch

- github.com/obss/sahi
- github.com/ultralytics/ultralytics
- github.com/roboflow/supervision
- DOTA / DIOR / VisDrone dataset pages
- r/computervision
