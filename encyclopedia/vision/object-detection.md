# Object detection

*Family: [Vision](README.md) · 28 entries · maturity: mature · researched 2026-12-02*

Find and box every instance of a fixed set of object classes (people, cars, your custom classes) in an image or video frame.

**Uses:** Security cameras and NVR person/car alerts; Retail, sport and traffic video analytics; Robotics and drone perception; Wildlife and industrial inspection after fine-tuning; Edge devices and phones running real-time detection

## State of play

Real-time detection has split into two families. Ultralytics YOLO (YOLOv8, YOLO11, YOLO26) is the most used and best tooled but is AGPL-3.0 (commercial use needs a paid enterprise licence), and YOLO27 is announced with no models yet. The permissive alternative is the DETR family: RF-DETR (Apache-2.0 Nano to Large, DINOv2 backbone), D-FINE, RT-DETRv2/v4 and LW-DETR, with newer DINOv3-based DEIMv2 under a non-commercial licence. Practitioners report that newer YOLO versions are not clearly better on their own data (one HN user running YOLO since v5 on soccer video found v26 worse than v9 and v11), and that closed-set YOLO sees only its 80 COCO classes. For Frigate and edge boxes YOLOv9 via OpenVINO, Hailo or Coral remains the recommended path, while Coral is no longer recommended for new installs. Open-vocabulary detectors and SAM 3 are increasingly used as teachers to auto-label data that then trains a tiny closed-set model. Open problems: small objects (tile with SAHI), licence confusion, and benchmark claims that are mostly vendor-run. Second-pass note: YOLOv6 and DAMO-YOLO are effectively frozen since 2023, YOLOv13 is the newest active academic YOLO fork, and Qualcomm AI Hub Models plus the (now maintenance-mode) OpenVINO Open Model Zoo are the vendor catalogs to check for NPU-ready weights.

## What's still missing

A permissively licensed nano-size (under 3M parameters) transformer or CNN detector that matches YOLO nano quality; independent, non-vendor accuracy comparisons; YOLO27 not yet released.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [D-FINE (N, S, M, L, X) and D-FINE-seg](#d-fine-n-s-m-l-x-and-d-fine-seg) | neural-model | 0.3 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 | maintained |
| [Darknet / YOLO (Hank.ai fork)](#darknet--yolo-hankai-fork) | library | 0.2 GB | ≤16 GB | cpu, nvidia, amd | Apache-2.0 | active |
| [DEIM and DEIMv2 (with DINOv3)](#deim-and-deimv2-with-dinov3) | neural-model | 0.3 GB | ≤16 GB | nvidia, cpu | DEIM: Apache-2.0; DEIMv2: custom DEIMv2 License allowing non-commercial use only (commercial use needs a separate licence) | active |
| [Detectron2](#detectron2) | library | 1 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [Edge Impulse FOMO](#edge-impulse-fomo) | tool-app | 1 MB | ≤16 GB | mcu, cpu, phone, npu | Proprietary platform with a free developer tier; exported models usable on-device (check plan) | maintained |
| [EfficientDet-Lite and SSD MobileNet (MediaPipe Object Detector)](#efficientdet-lite-and-ssd-mobilenet-mediapipe-object-detector) | neural-model | 50 MB | ≤16 GB | cpu, phone, browser, npu | Apache-2.0 | maintained |
| [Frigate NVR](#frigate-nvr) | tool-app | 2 GB | ≤16 GB | cpu, nvidia, amd, npu | MIT (Frigate+ models are a paid subscription) | active |
| [LibreYOLO](#libreyolo) | library | 0.2 GB | ≤16 GB | cpu, nvidia, apple | MIT (wrapper code); pretrained weights keep their original licences | active |
| [PaddleDetection (PP-YOLOE, PicoDet, RT-DETR)](#paddledetection-pp-yoloe-picodet-rt-detr) | library | 0.2 GB | ≤16 GB | cpu, nvidia, phone, npu | Apache-2.0 | maintained |
| [Qualcomm AI Hub Models](#qualcomm-ai-hub-models) | library | 0.1 GB | ≤16 GB | phone, npu, cpu | BSD-3-Clause (code); individual model licences vary | active |
| [RF-DETR (Nano to 2XL, Seg and Keypoint)](#rf-detr-nano-to-2xl-seg-and-keypoint) | neural-model | 0.5 GB | ≤16 GB | nvidia, cpu, apple, npu | Apache-2.0 for Nano, Small, Medium, Large and all Seg sizes and Keypoint; PML-1.0 (Platform Model License) for Atto, Femto, Pico, XL and 2XL | active |
| [RT-DETR, RT-DETRv2 and RT-DETRv4](#rt-detr-rt-detrv2-and-rt-detrv4) | neural-model | 0.4 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 | active |
| [SAHI (sliced inference) and Roboflow supervision](#sahi-sliced-inference-and-roboflow-supervision) | library | 0.2 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [torchvision detection models (Faster R-CNN, RetinaNet, SSDlite)](#torchvision-detection-models-faster-r-cnn-retinanet-ssdlite) | library | 0.2 GB | ≤16 GB | cpu, nvidia, apple | BSD-3-Clause | maintained |
| [Ultralytics YOLO26, YOLO11, YOLOv8 (and YOLOv5)](#ultralytics-yolo26-yolo11-yolov8-and-yolov5) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser, npu | AGPL-3.0 (open source copyleft); commercial use needs an Ultralytics Enterprise License | active |
| [YOLOv10 and YOLOv12 (academic forks)](#yolov10-and-yolov12-academic-forks) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, apple | AGPL-3.0 | maintained |
| [YOLOv13](#yolov13) | neural-model | 0.2 GB | ≤16 GB | nvidia, cpu | AGPL-3.0 | maintained |
| [YOLOX (nano, tiny, S, M, L, X)](#yolox-nano-tiny-s-m-l-x) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, phone, npu | Apache-2.0 | maintained |
| [DAMO-YOLO](#damo-yolo) | neural-model | 0.1 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | stale |
| [DETR, Deformable DETR and YOLOS (transformers)](#detr-deformable-detr-and-yolos-transformers) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, browser | Apache-2.0 | stale |
| [Haar cascades (OpenCV) and HOG + SVM detectors (dlib)](#haar-cascades-opencv-and-hog--svm-detectors-dlib) | classical-method | 50 MB | ≤16 GB | cpu, mcu, phone, browser | Apache-2.0 (OpenCV); Boost Software Licence (dlib) | stale |
| [LW-DETR](#lw-detr) | neural-model | 0.3 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | stale |
| [MMDetection and RTMDet](#mmdetection-and-rtmdet) | library | 0.2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 (mmdetection); GPL-3.0 (mmyolo) | stale |
| [NanoDet-Plus](#nanodet-plus) | neural-model | 20 MB | ≤16 GB | cpu, phone, npu | Apache-2.0 | stale |
| [OpenVINO Open Model Zoo](#openvino-open-model-zoo) | library | 0.1 GB | ≤16 GB | cpu, nvidia, npu | Apache-2.0 | stale |
| [YOLO-NAS](#yolo-nas) | neural-model | 0.2 GB | ≤16 GB | nvidia, cpu | Training code Apache-2.0 (super-gradients); pretrained weights under a separate restrictive Deci licence (no resale or managed services) | stale |
| [YOLOv6 (and YOLOv6Lite)](#yolov6-and-yolov6lite) | neural-model | 0.1 GB | ≤16 GB | nvidia, cpu, phone | GPL-3.0 | stale |
| [YOLOv9 (and YOLOv7)](#yolov9-and-yolov7) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, npu, apple | GPL-3.0 | stale |

## Entries

### D-FINE (N, S, M, L, X) and D-FINE-seg

**neural-model** · by USTC and Intellindust (Peterande); D-FINE-seg by ArgoHA · 3.8M (N) to 62M (X) params · needs about 0.3 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 · released 2024-10 · maintained

- **What it does:** DETR variant that refines box edges as probability distributions (fine-grained distribution refinement), with Hugging Face transformers support; D-FINE-seg adds instance and semantic segmentation heads.
- **Good at:** Box precision and a permissive licence; roughly 10M parameters at the Small size; TensorRT export.
- **Weak at:** Repository last pushed October 2026 with slower activity than Ultralytics or Roboflow; fewer ready edge deployment guides.
- **What people say:** Frigate supports it through ONNX with its own setup section; a Show HN for D-FINE-seg says one config flag switches between detection, instance and semantic segmentation.
- **Links:** [Hugging Face](https://huggingface.co/ustc-community/dfine-small-coco) · [Repo](https://github.com/Peterande/D-FINE) · [Paper](https://arxiv.org/abs/2410.13842)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48984984) · [2](https://docs.frigate.video/configuration/object_detectors)
- **Popularity:** 3,439 GitHub stars · 12 Hugging Face likes · 11,577 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “D-FINE, a powerful real-time object detector that achieves outstanding localization precision by redefining the bounding box regression task in DETR models.” [source](https://huggingface.co/ustc-community/dfine-small-coco)
- **When to use it, from the project's page** (picked by a model, not rewritten): “D-FINE is ideal for real-time object detection in diverse applications such as autonomous driving, surveillance systems, robotics, and retail analytics.” [source](https://huggingface.co/ustc-community/dfine-small-coco)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48984985)

### Darknet / YOLO (Hank.ai fork)

**library** · by Hank.ai · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, amd · licence: Apache-2.0 · released 2023-05 · active

- **What it does:** Actively maintained C/C++ Darknet with the Darknet/YOLO and DarkHelp tooling, continuing the Alexey Bochkovskiy line.
- **Good at:** Permissive C++ framework with no Python dependency; last pushed November 2026.
- **Weak at:** Smaller ecosystem than Ultralytics.
- **Research note (no link, unverified):** Popular with C++ and embedded users who want to avoid AGPL.
- **Links:** [Repo](https://github.com/hank-ai/darknet)
- **Popularity:** 865 GitHub stars · licence on record: Apache-2.0

### DEIM and DEIMv2 (with DINOv3)

**neural-model** · by Intellindust AI Lab · ultra-light to X params · needs about 0.3 GB of memory (estimate) · runs on nvidia, cpu · licence: DEIM: Apache-2.0; DEIMv2: custom DEIMv2 License allowing non-commercial use only (commercial use needs a separate licence) · released 2025-09 · active

- **What it does:** DETR with improved matching for fast convergence; DEIMv2 adds DINOv3 features and sizes from ultra-light to X, now extended in the same lab's EdgeCrafter project.
- **Good at:** Top-tier accuracy per latency in research tables; ONNX/C++ community ports exist.
- **Weak at:** DEIMv2 forbids commercial use without a deal; gated DINOv3 dependency.
- **What people say:** Users report trouble training DEIMv2 on custom datasets, including NCCL timeouts at a smaller input size. Others hit ONNX export errors, and TensorRT conversion of the larger variant produced no detections while the smallest variant worked.
- **Links:** [Repo](https://github.com/Intellindust-AI-Lab/DEIMv2) · [Paper](https://arxiv.org/abs/2509.20787)
- **Discussion:** [1](https://github.com/Intellindust-AI-Lab/DEIMv2/issues/47) · [2](https://github.com/Intellindust-AI-Lab/DEIMv2/issues/17) · [3](https://github.com/Intellindust-AI-Lab/DEIMv2/issues/53) · [4](https://github.com/Intellindust-AI-Lab/DEIMv2/issues/84) · [5](https://github.com/Intellindust-AI-Lab/DEIMv2/issues/64)
- **Popularity:** 2,122 GitHub stars

### Detectron2

**library** · by Meta AI · varies params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2019-10 · maintained

- **What it does:** PyTorch platform for detection, instance and panoptic segmentation, DensePose, rotated boxes and ViTDet; includes a model zoo.
- **Good at:** Best-known framework for instance segmentation research and custom heads; export to TorchScript.
- **Weak at:** Heavy to install; no tagged releases listed; slower to iterate than Ultralytics.
- **Research note (no link, unverified):** 476 open issues and 123 open PRs on the repo, so usable but slow to merge fixes.
- **Links:** [Repo](https://github.com/facebookresearch/detectron2)
- **Popularity:** 35,016 GitHub stars · licence on record: Apache-2.0

### Edge Impulse FOMO

**tool-app** · by Edge Impulse · <100K params · needs about 1 MB of memory (estimate) · runs on mcu, cpu, phone, npu · licence: Proprietary platform with a free developer tier; exported models usable on-device (check plan) · released 2022 · maintained

- **What it does:** Centroid-based object detection that runs on microcontrollers in under 100 KB of RAM, trained in the Edge Impulse web studio.
- **Good at:** Counting and locating objects on Cortex-M class chips.
- **Weak at:** Gives positions rather than precise boxes; vendor platform lock-in.
- **Research note (no link, unverified):** FOMO is aimed at the same tiny regime as sub-100K-parameter detectors such as One Ware's, which an HN post claimed beat YOLO26n on small objects.
- **Links:** [Home](https://edgeimpulse.com)

### EfficientDet-Lite and SSD MobileNet (MediaPipe Object Detector)

**neural-model** · by Google · 3M-7M params · needs about 50 MB of memory (estimate) · runs on cpu, phone, browser, npu · licence: Apache-2.0 · released 2020 · maintained

- **What it does:** The detectors shipped with MediaPipe, TFLite Model Maker and Coral for 90-class COCO detection on phones and edge accelerators.
- **Good at:** Tiny, runs on a Coral Edge TPU or any phone with very low latency.
- **Weak at:** Community tests show SSD MobileNet well below YOLOv9 in accuracy; the Coral is no longer recommended for new Frigate installs.
- **What people say:** A community benchmark cited in Frigate discussions shows YOLOv9-s on Coral is slower but much more accurate than the default SSD/MobileNet.
- **Links:** [Hugging Face](https://huggingface.co/litert-community/MediaPipe-ObjectDetector-EfficientDet-Lite0) · [Repo](https://github.com/google-ai-edge/mediapipe)
- **Discussion:** [1](https://docs.frigate.video/configuration/object_detectors)
- **Popularity:** 37,998 GitHub stars · 5,849 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “EfficientDet-Lite0 combines an EfficientNet-Lite0 backbone with a BiFPN feature network and shared box/class predictor heads.” [source](https://huggingface.co/litert-community/MediaPipe-ObjectDetector-EfficientDet-Lite0)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Not intended for safety-critical perception (autonomous driving, medical imaging, surveillance) without domain-specific fine-tuning and evaluation.” [source](https://huggingface.co/litert-community/MediaPipe-ObjectDetector-EfficientDet-Lite0)

### Frigate NVR

**tool-app** · by Blake Blackshear (community) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, npu · licence: MIT (Frigate+ models are a paid subscription) · released 2019-01 · active

- **What it does:** Self-hosted NVR doing real-time local object detection on IP camera streams, with pluggable detectors (OpenVINO, TensorRT, Hailo, Coral, ONNX with YOLOv9, RF-DETR, D-FINE).
- **Good at:** The de facto home-lab consumer of small detectors; clear hardware recommendations.
- **Weak at:** Model export and config errors for custom detectors; Coral no longer recommended.
- **What people say:** Frigate's docs recommend YOLOv9 on OpenVINO for Intel, Hailo-8/8L for Pi-class boxes, and say the CPU detector is not recommended for real use.
- **Links:** [Repo](https://github.com/blakeblackshear/frigate) · [Home](https://docs.frigate.video)
- **Discussion:** [1](https://docs.frigate.video/configuration/object_detectors) · [2](https://github.com/blakeblackshear/frigate/discussions/19970)
- **Popularity:** 38,170 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “A complete and local NVR designed for Home Assistant with AI object detection.” [source](https://github.com/blakeblackshear/frigate)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47621084) · [2](https://news.ycombinator.com/item?id=48357319)

### LibreYOLO

**library** · by community · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT (wrapper code); pretrained weights keep their original licences · released 2025-11 · active

- **What it does:** MIT-licensed unified library over YOLOv9, YOLOX, YOLO-NAS, RF-DETR and D-FINE aimed at users who want to avoid Ultralytics' AGPL.
- **Good at:** Single API over permissively licensed detectors; fine-tunes appear on the Hub.
- **Weak at:** Weights are not automatically MIT (YOLOv9 is GPL).
- **What people say:** Roboflow's alternatives article and PyPI page present it as the permissive wrapper; the main caveat people repeat is checking each checkpoint's licence.
- **Links:** [Hugging Face](https://huggingface.co/LibreYOLO/LibreYOLO9t) · [Repo](https://github.com/Libre-YOLO/libreyolo)
- **Discussion:** [1](https://pypi.org/project/libreyolo/) · [2](https://roboflow.com/blog/rf-detr-vs-alternatives)
- **Popularity:** 1,077 GitHub stars · 1 Hugging Face likes · 21,929 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48641898)

### PaddleDetection (PP-YOLOE, PicoDet, RT-DETR)

**library** · by Baidu PaddlePaddle · 1M-200M params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, phone, npu · licence: Apache-2.0 · released 2019-10 · maintained

- **What it does:** Toolkit with PP-YOLOE, PicoDet (tiny CPU detectors) and RT-DETR plus tracking and segmentation, and Paddle Lite for phones.
- **Good at:** Strong tiny CPU detectors (PicoDet) and Asian-language community; Apache-2.0.
- **Weak at:** Requires the Paddle stack; commits slowed through 2026.
- **Research note (no link, unverified):** Mostly used where PaddleOCR and Paddle Lite are already in use.
- **Links:** [Repo](https://github.com/PaddlePaddle/PaddleDetection)
- **Popularity:** 14,503 GitHub stars · licence on record: Apache-2.0

### Qualcomm AI Hub Models

**library** · by Qualcomm · varies params · needs about 0.1 GB of memory (estimate) · runs on phone, npu, cpu · licence: BSD-3-Clause (code); individual model licences vary · released 2023 · active

- **What it does:** Catalog of prebuilt, device-optimised vision models (YOLO, RF-DETR, D-FINE, OWLv2, SAM 2/3, Mask2Former) compiled for Snapdragon phones, PCs and IoT NPUs.
- **Good at:** Ready-compiled models for Snapdragon NPUs; covers classification, detection, segmentation, pose and depth.
- **Weak at:** Only useful on Qualcomm silicon; model licences are the original ones.
- **Research note (no link, unverified):** Repo lists Samsung Galaxy S21-S25, Xiaomi and Snapdragon X Elite targets.
- **Links:** [Repo](https://github.com/qualcomm/ai-hub-models)
- **Popularity:** 1,280 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=39539393)

### RF-DETR (Nano to 2XL, Seg and Keypoint)

**neural-model** · by Roboflow · 30M (N) to 127M (2XL); 8M for Atto/Femto/Pico params · needs about 0.5 GB of memory (estimate) · runs on nvidia, cpu, apple, npu · licence: Apache-2.0 for Nano, Small, Medium, Large and all Seg sizes and Keypoint; PML-1.0 (Platform Model License) for Atto, Femto, Pico, XL and 2XL · released 2025-03 · active

- **What it does:** Real-time detection transformer on a DINOv2 backbone (PE-Core-T for the tiniest sizes) with instance segmentation and keypoint preview, architectures found by neural architecture search.
- **Good at:** Fine-tuning on a custom dataset with permissive Apache-2.0 licensing; strong accuracy per latency on GPU; exports to ONNX, TensorRT, CoreML.
- **Weak at:** Transformer backbone needs more memory than a tiny CNN, so it is poorly suited to CPU-only boxes; Frigate recommends it only for discrete Arc GPUs; the largest and the tiniest sizes carry a restrictive licence.
- **What people say:** An HN commenter called RF-DETR still the SOTA during the YOLO26 launch, and others asked why a YOLO paper chose a single old DETR for its headline chart. Frigate's docs say RF-DETR is only recommended on discrete Arc GPUs because of model size and complexity.
- **Links:** [Repo](https://github.com/roboflow/rf-detr) · [Paper](https://arxiv.org/abs/2511.09554) · [Home](https://roboflow.com/blog/rf-detr)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48639434) · [2](https://docs.frigate.video/configuration/object_detectors)
- **Popularity:** 10,223 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48644088) · [2](https://news.ycombinator.com/item?id=48643402) · [3](https://news.ycombinator.com/item?id=48643825)

### RT-DETR, RT-DETRv2 and RT-DETRv4

**neural-model** · by Baidu / Peking University · 20M-76M params · needs about 0.4 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 · released 2023-05 · active

- **What it does:** End-to-end real-time DETR that removed NMS; v4 distils vision-foundation-model features into small student detectors (ECCV 2026).
- **Good at:** Strong transformer alternative to YOLO with Hugging Face transformers support (rtdetr_v2_r18vd has 180K monthly downloads).
- **Weak at:** Heavier than YOLO nano models; fewer deployment recipes.
- **What people say:** HN discussion at launch framed 'DETRs beat YOLOs on real-time object detection'; Roboflow and Frigate users treat it as a conservative Apache-2.0 fallback.
- **Links:** [Hugging Face](https://huggingface.co/PekingU/rtdetr_v2_r18vd) · [Repo](https://github.com/lyuwenyu/RT-DETR) · [Paper](https://arxiv.org/abs/2304.08069)
- **Family** (as declared on Hugging Face): others here built on it: [RT-DETRv2 floor-plan doors](../vision/floor-plan-raster-parsing.md#rt-detrv2-floor-plan-doors)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40854623)
- **Popularity:** 5,701 GitHub stars · 9 Hugging Face likes · 179,542 recent downloads · licence on record: apache-2.0

### SAHI (sliced inference) and Roboflow supervision

**library** · by obss; Roboflow · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2021-01 · active

- **What it does:** Framework-agnostic tiled inference for small objects (SAHI) and a toolkit of detection utilities, trackers, annotators and metrics (supervision).
- **Good at:** Drones and aerial imagery where objects are tiny; works with any detector above.
- **Weak at:** Multiplies inference cost by the number of tiles.
- **Research note (no link, unverified):** A standard add-on in aerial and surveillance threads; both repositories were committed to in November and December 2026.
- **Links:** [Repo](https://github.com/obss/sahi) · [Home](https://github.com/roboflow/supervision)
- **Popularity:** 5,627 GitHub stars · licence on record: MIT

### torchvision detection models (Faster R-CNN, RetinaNet, SSDlite)

**library** · by PyTorch · 3M-45M params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: BSD-3-Clause · released 2018 · maintained

- **What it does:** Built-in PyTorch detectors with pretrained COCO weights and simple fine-tuning APIs.
- **Good at:** No extra dependencies, permissive licence, SSDlite for mobile.
- **Weak at:** Not state of the art.
- **Research note (no link, unverified):** Used for teaching and as a minimal-dependency baseline.
- **Links:** [Repo](https://github.com/pytorch/vision)
- **Popularity:** 18,049 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=36172508)

### Ultralytics YOLO26, YOLO11, YOLOv8 (and YOLOv5)

**neural-model** · by Ultralytics · 2.4M (26n) to 56M (26x) params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser, npu · licence: AGPL-3.0 (open source copyleft); commercial use needs an Ultralytics Enterprise License · released 2026-01 · active

- **What it does:** The most used detection toolkit: one CLI and Python API for detection, segmentation, pose, OBB, classification, tracking and export to ONNX, TensorRT, CoreML, OpenVINO, LiteRT and NCNN; YOLO26 is the current generation and YOLO27 is announced without models.
- **Good at:** Best documentation, community and export tooling; nano models run in real time on CPU and phones; daily releases.
- **Weak at:** AGPL forces open-sourcing network-served products or a paid licence; version numbering is marketing-driven and newer is not always better; the closed COCO 80 classes only unless you fine-tune.
- **What people say:** An HN user running YOLO on soccer video since v5 found v26 scoring worse than v9 and v11 on their data; another said the biggest limitation of YOLO26 is its 80 COCO classes, using SAM2 as the on-device workhorse instead. Several commenters asked whether the licence is AGPL.
- **Links:** [Hugging Face](https://huggingface.co/Ultralytics/YOLO26) · [Repo](https://github.com/ultralytics/ultralytics) · [Home](https://docs.ultralytics.com)
- **Family** (as declared on Hugging Face): others here built on it: [Traffic sign detectors on YOLO (European, UK and regional fine-tunes)](../robotics-games-simulation/lane-and-road-scene-perception-lane-detection-traffic-sign-recognition.md#traffic-sign-detectors-on-yolo-european-uk-and-regional-fine-tunes)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48639165) · [2](https://news.ycombinator.com/item?id=48639434)
- **Popularity:** 63,976 GitHub stars · 284 Hugging Face likes · 29,060 recent downloads · licence on record: agpl-3.0
- **Discussions that name it:** [1](https://github.com/ultralytics/ultralytics/issues/1429) · [2](https://github.com/ultralytics/ultralytics/issues/3432)

### YOLOv10 and YOLOv12 (academic forks)

**neural-model** · by Tsinghua (THU-MIG); University at Buffalo (sunsmarterjie) · 2M-60M params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: AGPL-3.0 · released 2024-05 · maintained

- **What it does:** NMS-free (v10) and attention-centric (v12) YOLO variants published at NeurIPS and distributed as Ultralytics forks.
- **Good at:** Research baselines with Ultralytics-style tooling.
- **Weak at:** AGPL; each has a thin independent track record on real data.
- **What people say:** Users of the YOLOv12 fork ask where to download its pretrained weights for tasks beyond plain detection, such as pose estimation and segmentation.
- **Links:** [Repo](https://github.com/sunsmarterjie/yolov12)
- **Discussion:** [1](https://github.com/sunsmarterjie/yolov12/issues/29)
- **Popularity:** 2,972 GitHub stars · licence on record: AGPL-3.0

### YOLOv13

**neural-model** · by iMoonLab (Tsinghua) · 2.5M-64M params · needs about 0.2 GB of memory (estimate) · runs on nvidia, cpu · licence: AGPL-3.0 · released 2025-06 · maintained

- **What it does:** Ultralytics-based YOLO variant using hypergraph-enhanced attention; sizes N, S, L, X.
- **Good at:** Drop-in for the Ultralytics workflow with a different backbone.
- **Weak at:** Academic fork; install pins old CUDA and torch versions per its README.
- **What people say:** A user of the YOLOv13 repo reports poor training results on a custom brain tumour dataset and had to lower the batch size to fit a limited GPU.
- **Links:** [Repo](https://github.com/iMoonLab/yolov13)
- **Discussion:** [1](https://github.com/iMoonLab/yolov13/issues/23)
- **Popularity:** 1,717 GitHub stars · licence on record: AGPL-3.0

### YOLOX (nano, tiny, S, M, L, X)

**neural-model** · by Megvii · 0.9M-99M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, phone, npu · licence: Apache-2.0 · released 2021-07 · maintained

- **What it does:** Anchor-free YOLO with MegEngine, ONNX, TensorRT, NCNN and OpenVINO export, Apache-2.0 so it is the classic permissive YOLO.
- **Good at:** Tiny models and permissive licence; LiteRT and OpenVINO builds updated in 2026.
- **Weak at:** Repository last pushed June 2025; behind the DETR family on accuracy.
- **What people say:** Roboflow's model guide calls it Apache-2.0 but with less deployment polish than Ultralytics.
- **Links:** [Hugging Face](https://huggingface.co/litert-community/yolox-nano-litert) · [Repo](https://github.com/Megvii-BaseDetection/YOLOX) · [Paper](https://arxiv.org/abs/2107.08430)
- **Discussion:** [1](https://roboflow.com/blog/best-object-detection-models)
- **Popularity:** 10,733 GitHub stars · 2 Hugging Face likes · 2,854 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50309703) · [2](https://news.ycombinator.com/item?id=43694225)

### DAMO-YOLO

**neural-model** · by Alibaba DAMO (tinyvision) · 1.4M-42M params · needs about 0.1 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2022-11 · stale

- **What it does:** Detector found by neural architecture search, with Ns, Nm, Nl light models and T to L general models.
- **Good at:** Permissive licence and tiny light variants.
- **Weak at:** Last dated update April 2023; releases page is empty.
- **Research note (no link, unverified):** Apache-2.0 is the main reason people choose it over Ultralytics in licence threads; development has stopped.
- **Links:** [Repo](https://github.com/tinyvision/DAMO-YOLO)
- **Popularity:** 3,195 GitHub stars · licence on record: Apache-2.0

### DETR, Deformable DETR and YOLOS (transformers)

**neural-model** · by Meta; SenseTime; HUST · 6M-60M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: Apache-2.0 · released 2020-05 · stale

- **What it does:** The first transformer detectors, shipped in the Hugging Face object-detection pipeline.
- **Good at:** Easy no-NMS baselines and Transformers.js demos; YOLOS-small has 755K monthly downloads.
- **Weak at:** Slow to converge and weaker than RT-DETR or RF-DETR.
- **Research note (no link, unverified):** Still the default 'hello world' detector in tutorials.
- **Links:** [Hugging Face](https://huggingface.co/facebook/detr-resnet-50) · [Paper](https://arxiv.org/abs/2005.12872)
- **Popularity:** 985 Hugging Face likes · 159,663 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The DETR model is an encoder-decoder transformer with a convolutional backbone.” [source](https://huggingface.co/facebook/detr-resnet-50)
- **When to use it, from the project's page** (picked by a model, not rewritten): “You can use the raw model for object detection.” [source](https://huggingface.co/facebook/detr-resnet-50)

### Haar cascades (OpenCV) and HOG + SVM detectors (dlib)

**classical-method** · by classical (Viola-Jones; Dalal-Triggs) · needs about 50 MB of memory (estimate) · runs on cpu, mcu, phone, browser · licence: Apache-2.0 (OpenCV); Boost Software Licence (dlib) · released 2001 · stale

- **What it does:** Sliding-window detectors using hand-crafted features: Haar cascades for frontal faces and a few objects, HOG+SVM for pedestrians and faces.
- **Good at:** Run in milliseconds on any CPU with no model download; adequate for frontal faces in fixed, well-lit scenes.
- **Weak at:** Fail with clutter, lighting and pose changes; replaced by YOLO or SSD-class detectors for everything else.
- **What people say:** An OpenCV forum reply ranks dlib's HOG above Haar and OpenCV's DNN detector above both; a comparative vehicle-detection study found Haar and contour methods faster and smaller but not robust in complex scenes.
- **Links:** [Repo](https://github.com/opencv/opencv)
- **Discussion:** [1](https://forum.opencv.org/t/opencv-or-dlib-for-face-detection/17304/2)
- **Popularity:** 91,819 GitHub stars · licence on record: Apache-2.0

### LW-DETR

**neural-model** · by Baidu / HUST (Atten4Vis) · 12M-118M params · needs about 0.3 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2024-05 · stale

- **What it does:** Light-weight DETR transformer replacement for YOLO, the base on which RF-DETR was developed and benchmarked.
- **Good at:** Apache-2.0 baseline in the RF-DETR comparison tables; HF-format checkpoints exist.
- **Weak at:** Official repo last pushed February 2025.
- **Research note (no link, unverified):** Appears mainly in Roboflow's comparison tables and in OCR/doctr ports.
- **Links:** [Repo](https://github.com/Atten4Vis/LW-DETR) · [Paper](https://arxiv.org/abs/2406.03459)
- **Popularity:** 518 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The architecture is a simple stack of a ViT encoder, a projector, and a shallow DETR decoder.” [source](https://github.com/Atten4Vis/LW-DETR)

### MMDetection and RTMDet

**library** · by OpenMMLab · 5M-100M params · needs about 0.2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 (mmdetection); GPL-3.0 (mmyolo) · released 2018-08 · stale

- **What it does:** Large research toolbox for dozens of detectors and the RTMDet real-time family.
- **Good at:** Reference implementations; OpenVINO int8 conversions of RTMDet exist.
- **Weak at:** Repository last pushed August 2024; mmyolo is GPL.
- **Research note (no link, unverified):** Used for reproducing papers; many users have moved to Ultralytics or RF-DETR for deployment.
- **Links:** [Repo](https://github.com/open-mmlab/mmdetection)
- **Popularity:** 33,062 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “MMDetection is an open source object detection toolbox based on PyTorch.” [source](https://github.com/open-mmlab/mmdetection)
- **When to use it, from the project's page** (picked by a model, not rewritten): “The toolbox directly supports multiple detection tasks such as object detection, instance segmentation, panoptic segmentation, and semi-supervised object detection.” [source](https://github.com/open-mmlab/mmdetection)

### NanoDet-Plus

**neural-model** · by RangiLyu · 1.2M-2.4M (0.98 MB int8) params · needs about 20 MB of memory (estimate) · runs on cpu, phone, npu · licence: Apache-2.0 · released 2020-10 · stale

- **What it does:** Ultra-light anchor-free detector, under a megabyte quantized, for mobile and Raspberry Pi class CPUs.
- **Good at:** Very small and fast on ARM CPUs.
- **Weak at:** Last push August 2024 and surpassed by YOLO nano and RT-DETR small models.
- **Research note (no link, unverified):** Still cited in embedded projects for its size.
- **Links:** [Repo](https://github.com/RangiLyu/nanodet)
- **Popularity:** 6,286 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “In NanoDet-Plus, we propose a novel label assignment strategy with a simple assign guidance module (AGM) and a dynamic soft label assigner (DSLA) to solve the optimal label assignment problem in lightweight model training.” [source](https://github.com/RangiLyu/nanodet)

### OpenVINO Open Model Zoo

**library** · by Intel · varies params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, npu · licence: Apache-2.0 · released 2018 · stale

- **What it does:** Intel's repository of pre-trained models, a downloader, demos and an accuracy checker.
- **Good at:** Good reference demos for OpenVINO.
- **Weak at:** The repo states it is in maintenance mode as a source of models; the OpenVINO notebooks are the replacement.
- **Research note (no link, unverified):** Repo notice sends users to the OpenVINO notebooks for current model recipes.
- **Links:** [Repo](https://github.com/openvinotoolkit/open_model_zoo)
- **Popularity:** 4,446 GitHub stars · licence on record: Apache-2.0

### YOLO-NAS

**neural-model** · by Deci AI (NVIDIA) · 19M-67M params · needs about 0.2 GB of memory (estimate) · runs on nvidia, cpu · licence: Training code Apache-2.0 (super-gradients); pretrained weights under a separate restrictive Deci licence (no resale or managed services) · released 2023-05 · stale

- **What it does:** NAS-found YOLO with quantization-friendly blocks; the super-gradients training library still receives occasional commits.
- **Good at:** Quantization-aware INT8 results at release.
- **Weak at:** Restrictive weight licence and little new development.
- **What people say:** LibreYOLO lists it among supported architectures but warns weights inherit their original terms.
- **Links:** [Repo](https://github.com/Deci-AI/super-gradients)
- **Discussion:** [1](https://pypi.org/project/libreyolo/)
- **Popularity:** 5,078 GitHub stars · licence on record: Apache-2.0

### YOLOv6 (and YOLOv6Lite)

**neural-model** · by Meituan · 0.55M-140M params · needs about 0.1 GB of memory (estimate) · runs on nvidia, cpu, phone · licence: GPL-3.0 · released 2022-06 · stale

- **What it does:** Industrial-focused single-stage detector with N-L sizes plus very small YOLOv6Lite mobile variants; segmentation added in 2023.
- **Good at:** Quantization-friendly; mobile Lite models are tiny.
- **Weak at:** No dated update since September 2023; GPL-3.0 copyleft.
- **Research note (no link, unverified):** Repo has 5.9k stars but 256 open issues, which suggests it is no longer actively triaged.
- **Links:** [Repo](https://github.com/meituan/YOLOv6)
- **Popularity:** 5,895 GitHub stars · licence on record: GPL-3.0

### YOLOv9 (and YOLOv7)

**neural-model** · by WongKinYiu (Academia Sinica) · 2M-58M params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, npu, apple · licence: GPL-3.0 · released 2024-02 · stale

- **What it does:** Programmable-gradient-information YOLO; the model Frigate's docs recommend for Coral, Hailo and OpenVINO detectors.
- **Good at:** Widely supported in Frigate hardware paths; GPL rather than AGPL; Frigate+ YOLOv9 models are a paid subscription.
- **Weak at:** Repository last pushed August 2024; Frigate setup errors with wrong input size or output shape are common.
- **What people say:** A Frigate discussion shows users hitting SSD-output-mismatch errors when mixing YOLOv9 with SSD-style 300x300 settings; maintainers say to copy the full model config from the docs.
- **Links:** [Repo](https://github.com/WongKinYiu/yolov9) · [Paper](https://arxiv.org/abs/2402.13616)
- **Discussion:** [1](https://github.com/blakeblackshear/frigate/discussions/19970) · [2](https://docs.frigate.video/configuration/object_detectors)
- **Popularity:** 9,573 GitHub stars · licence on record: GPL-3.0

## Where to watch

- github.com/roboflow/rf-detr and github.com/ultralytics/ultralytics releases
- Frigate object-detector docs and discussions
- huggingface.co/models?pipeline_tag=object-detection&sort=trending
- r/computervision and r/selfhosted detector threads
- OpenCV, Hailo, Rockchip and Intel OpenVINO model zoos
- arXiv cs.CV real-time detection (DETR/RT-DETR/DEIM lines)
