# Lane and road-scene perception (lane detection, traffic sign recognition)

*Family: [Robotics, games & simulation](README.md) · 11 entries · maturity: mature · researched 2026-12-02*

Finds lane markings, drivable area, vehicles and traffic signs in dash-camera images, using small neural networks or classic computer vision.

**Uses:** Lane-keeping and driver-assistance prototypes; Dashcam analysis and mapping; Hobby and student self-driving projects on embedded boards; Traffic sign inventory and speed-limit recognition

## State of play

Lane detection grew from classic edge detection plus Hough transforms to row-wise classification (Ultra-Fast Lane Detection), anchor and cross-layer-refinement networks (LaneATT, CLRNet) and multi-task panoptic driving networks (YOLOP, HybridNets, TwinLiteNet). Most open models are research code on TuSimple and CULane datasets, which are small and highway-biased, so they generalise poorly to other roads. Traffic sign recognition is mostly YOLO-family detectors fine-tuned per region plus simple classifiers on GTSRB; many are under the AGPL licence because they use Ultralytics. For small devices, LiteRT and ONNX conversions of lane and segmentation networks have appeared, and the only model proven on real cars at scale is openpilot's.

## What's still missing

No maintained, permissively licensed, general traffic-sign detector covering multiple countries; the lane models are trained on small highway datasets and generalise poorly.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Classical lane and sign pipelines (Canny, Hough transform, sliding windows, HOG+SVM)](#classical-lane-and-sign-pipelines-canny-hough-transform-sliding-windows-hogsvm) | classical-method | 0.1 GB | ≤16 GB | cpu, phone, browser, mcu | Apache-2.0 (OpenCV) | active |
| [CLRNet and CLRerNet](#clrnet-and-clrernet) | neural-model | 2 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [GTSRB-style traffic sign classifiers](#gtsrb-style-traffic-sign-classifiers) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, phone, browser | mostly Apache-2.0 / MIT (check each card) | maintained |
| [LaneSegNet and MapTR (online map building)](#lanesegnet-and-maptr-online-map-building) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 (LaneSegNet); MIT (MapTR) | maintained |
| [Traffic sign detectors on YOLO (European, UK and regional fine-tunes)](#traffic-sign-detectors-on-yolo-european-uk-and-regional-fine-tunes) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, phone | AGPL-3.0 (Ultralytics derived) | active |
| [TwinLiteNet and TwinLiteNetPlus](#twinlitenet-and-twinlitenetplus) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, phone, mcu | MIT | maintained |
| [HybridNets](#hybridnets) | neural-model | 2 GB | ≤16 GB | nvidia | MIT | stale |
| [LaneATT](#laneatt) | neural-model | 2 GB | ≤16 GB | nvidia | MIT | stale |
| [LaneNet (TensorFlow implementation)](#lanenet-tensorflow-implementation) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | stale |
| [Ultra-Fast-Lane-Detection (v1 and v2)](#ultra-fast-lane-detection-v1-and-v2) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, phone, browser | MIT | stale |
| [YOLOP and YOLOPv2](#yolop-and-yolopv2) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | MIT | stale |

## Entries

### Classical lane and sign pipelines (Canny, Hough transform, sliding windows, HOG+SVM)

**classical-method** · by community (OpenCV) · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser, mcu · licence: Apache-2.0 (OpenCV) · released 2012 · active

- **What it does:** Edge detection and Hough line fitting or sliding-window curve fits for lane lines; colour thresholding and HOG+SVM or template matching for signs.
- **Good at:** Needs no training data and runs on tiny hardware; good for controlled roads and classroom projects.
- **Weak at:** Brittle under shadows, wear, rain and night; needs per-camera tuning.
- **Research note (no link, unverified):** Typical first step in self-driving courses; most people move to neural models when real roads break the heuristics.
- **Links:** [Repo](https://github.com/opencv/opencv) · [Home](https://docs.opencv.org/)
- **Popularity:** 91,819 GitHub stars · licence on record: Apache-2.0

### CLRNet and CLRerNet

**neural-model** · by Zheng et al. (CLRNet); hirotomusiker (CLRerNet, community) · ResNet/DLA backbones (tens of millions) params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2022-03 · maintained

- **What it does:** Anchor-based lane detectors refining lane lines across feature levels; CLRerNet adds a LaneIoU loss for better confidence calibration and is more actively maintained.
- **Good at:** High-quality lane lines on CULane and CurveLanes style data; CLRerNet updated through 2026.
- **Weak at:** Training on TuSimple alone does not generalise; builds depend on mmcv and custom NMS ops.
- **What people say:** A thread on CLRNet 'generalization problem' got a maintainer answer that TuSimple has only about 3,000 images and highway scenes so models underfit other roads; CLRerNet users report trouble reproducing with newer mmcv.
- **Links:** [Repo](https://github.com/Turoad/CLRNet) · [Home](https://github.com/hirotomusiker/CLRerNet)
- **Discussion:** [1](https://github.com/Turoad/CLRNet/issues/17) · [2](https://github.com/hirotomusiker/CLRerNet/issues/87)
- **Popularity:** 601 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/Turoad/CLRNet/issues/46) · [2](https://github.com/Turoad/CLRNet/issues/19) · [3](https://github.com/Turoad/CLRNet/issues/15)

### GTSRB-style traffic sign classifiers

**neural-model** · by community (many) · from about 1M (small CNN) to 86M (ViT-B) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, phone, browser · licence: mostly Apache-2.0 / MIT (check each card) · released 2022 · maintained

- **What it does:** Image classifiers for the German Traffic Sign Recognition Benchmark's 43 classes, from tiny CNNs to ViT and ConvNeXt fine-tunes and CLIP heads on Hugging Face.
- **Good at:** A classic starter task; works on a CPU; useful as the second stage after a sign detector.
- **Weak at:** German signs only; assumes the sign is already cropped.
- **Research note (no link, unverified):** A standard teaching and model-compression benchmark task.
- **Links:** [Hugging Face](https://huggingface.co/kelvinandreas/vit-traffic-sign-GTSRB)
- **Family** (as declared on Hugging Face): fine-tuned from [google/vit-base-patch16-224-in21k](https://huggingface.co/google/vit-base-patch16-224-in21k)
- **Popularity:** 2 Hugging Face likes · 166 recent downloads · licence on record: mit
- **When to use it, from the project's page** (picked by a model, not rewritten): “It provides a robust solution for image classification tasks, specifically aimed at recognizing traffic signs across 43 different classes.” [source](https://huggingface.co/kelvinandreas/vit-traffic-sign-GTSRB)

### LaneSegNet and MapTR (online map building)

**neural-model** · by OpenDriveLab; HUST · tens of millions params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 (LaneSegNet); MIT (MapTR) · released 2022-07 · maintained

- **What it does:** Multi-camera networks that build a vectorised lane and road map around the car in real time (lane segments with topology).
- **Good at:** Lane-level map building from camera images without a prior HD map.
- **Weak at:** Need nuScenes/OpenLane-style data and multi-camera rigs.
- **What people say:** Users report crashes and import errors when running test.sh, including a segmentation fault on an openlanev2 import. Official checkpoint scores on AP_ped came out well below the logged results, and the visualization path was not implemented.
- **Links:** [Repo](https://github.com/OpenDriveLab/LaneSegNet) · [Home](https://github.com/hustvl/MapTR)
- **Discussion:** [1](https://github.com/OpenDriveLab/LaneSegNet/issues/17) · [2](https://github.com/OpenDriveLab/LaneSegNet/issues/7) · [3](https://github.com/OpenDriveLab/LaneSegNet/issues/10) · [4](https://github.com/OpenDriveLab/LaneSegNet/issues/5)
- **Popularity:** 385 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/OpenDriveLab/LaneSegNet/issues/24) · [2](https://github.com/OpenDriveLab/LaneSegNet/issues/2)

### Traffic sign detectors on YOLO (European, UK and regional fine-tunes)

**neural-model** · by community (HF users dsilbermann, pgodlews and others) · YOLO11/YOLO26 small to medium (about 10-25M) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: AGPL-3.0 (Ultralytics derived) · released 2026-11 · active

- **What it does:** Region-specific traffic sign detectors fine-tuned from Ultralytics YOLO11 or YOLO26; the European model covers a collection of over 20,000 images, and the UK one targets dashcam footage with TensorRT and Jetson exports.
- **Good at:** Drop-in sign detection per region with edge export options.
- **Weak at:** AGPL licence is strong copyleft; coverage differs strongly by country and sign style.
- **Research note (no link, unverified):** The two newest models have thousands of downloads within days of release, so demand is high; they carry the AGPL licence from Ultralytics.
- **Links:** [Hugging Face](https://huggingface.co/dsilbermann/traffic_sign_detection_europe) · [Home](https://huggingface.co/pgodlews/uk-traffic-signs-yolo11)
- **Family** (as declared on Hugging Face): fine-tuned from [Ultralytics YOLO-seg (YOLOv8 / YOLO11 / YOLO26)](../vision/instance-segmentation-closed-set-real-time-yolo-seg-rtmdet-ins-mask-r-.md#ultralytics-yolo-seg-yolov8--yolo11--yolo26)
- **Popularity:** 1 Hugging Face likes · 3,937 recent downloads · licence on record: agpl-3.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Do not use it in safety-critical applications, such as autonomous driving or driver assistance systems.” [source](https://huggingface.co/dsilbermann/traffic_sign_detection_europe)

### TwinLiteNet and TwinLiteNetPlus

**neural-model** · by Quang Huy Che et al. · about 0.4M (TwinLiteNet) up to a few million (Plus) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, phone, mcu · licence: MIT · released 2023-04 · maintained

- **What it does:** A tiny network for drivable-area and lane segmentation designed for embedded hardware; LiteRT and ExecuTorch conversions are published for phones.
- **Good at:** Extremely small and fast, running on a Jetson Nano or Raspberry Pi class boards.
- **Weak at:** Segmentation only (no detection); trained on BDD100K.
- **What people say:** Users report export problems, including a NameError in export.py and a state_dict mismatch when exporting to ONNX. Inference on an Intel i9 CPU was too slow for real-time use, and several asked how to run it on CPU-only machines.
- **Links:** [Hugging Face](https://huggingface.co/litert-community/TwinLiteNet-LiteRT) · [Repo](https://github.com/chequanghuy/TwinLiteNet) · [Home](https://github.com/chequanghuy/TwinLiteNetPlus)
- **Discussion:** [1](https://github.com/chequanghuy/TwinLiteNet/issues/17) · [2](https://github.com/chequanghuy/TwinLiteNet/issues/11) · [3](https://github.com/chequanghuy/TwinLiteNet/issues/9) · [4](https://github.com/chequanghuy/TwinLiteNet/issues/24)
- **Popularity:** 197 GitHub stars · 174 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/chequanghuy/TwinLiteNet/issues/16)

### HybridNets

**neural-model** · by Dat Vu et al. · about 12M params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2021-12 · stale

- **What it does:** An end-to-end perception network combining object detection with lane and drivable-area segmentation using an EfficientNet backbone.
- **Good at:** Multi-task road scene perception with good lane segmentation.
- **Weak at:** Training the segmentation head alone has convergence issues; unmaintained since 2023.
- **What people say:** Issues ask to add traffic-sign, traffic-light and pedestrian classes and report loss not converging.
- **Links:** [Repo](https://github.com/datvuthanh/HybridNets)
- **Discussion:** [1](https://github.com/datvuthanh/HybridNets/issues/16) · [2](https://github.com/datvuthanh/HybridNets/issues/54)
- **Popularity:** 694 GitHub stars · licence on record: MIT

### LaneATT

**neural-model** · by Lucas Tabelini et al. · ResNet-18 to 122 backbones params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2020-10 · stale

- **What it does:** Anchor-based real-time lane detection with an attention module that aggregates global context.
- **Good at:** Real-time speed with decent accuracy and ONNX/TorchScript export requests.
- **Weak at:** NMS extension builds fail often; not updated since 2022.
- **What people say:** Issues are dominated by 'failed to build NMS code', model export to ONNX and import errors.
- **Links:** [Repo](https://github.com/lucastabelini/LaneATT) · [Paper](https://arxiv.org/abs/2010.12035)
- **Discussion:** [1](https://github.com/lucastabelini/LaneATT/issues/55) · [2](https://github.com/lucastabelini/LaneATT/issues/77)
- **Popularity:** 700 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/lucastabelini/LaneATT/issues/25) · [2](https://github.com/lucastabelini/LaneATT/issues/33) · [3](https://github.com/lucastabelini/LaneATT/issues/3)

### LaneNet (TensorFlow implementation)

**neural-model** · by community (MaybeShewill-CV) · ENet/VGG based params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2018-05 · stale

- **What it does:** An instance-segmentation approach to lane detection with a binary lane segmentation branch and a discriminative embedding branch, implemented in TensorFlow.
- **Good at:** An easy-to-read, widely forked implementation for teaching.
- **Weak at:** Old TensorFlow code, training NaN problems and not updated since 2023.
- **What people say:** Threads with 60+ comments cover the embedding branch, retraining on a new dataset and NaN losses.
- **Links:** [Repo](https://github.com/MaybeShewill-CV/lanenet-lane-detection)
- **Discussion:** [1](https://github.com/MaybeShewill-CV/lanenet-lane-detection/issues/67) · [2](https://github.com/MaybeShewill-CV/lanenet-lane-detection/issues/116)
- **Popularity:** 2,570 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/MaybeShewill-CV/lanenet-lane-detection/issues/33) · [2](https://github.com/MaybeShewill-CV/lanenet-lane-detection/issues/343)

### Ultra-Fast-Lane-Detection (v1 and v2)

**neural-model** · by Zequn Qin (cfzd) · ResNet-18/34 backbone (about 11-21M) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, phone, browser · licence: MIT · released 2020-05 · stale

- **What it does:** Treats lane detection as row-wise classification over grid cells instead of per-pixel segmentation, which makes it very fast; v2 uses hybrid anchors.
- **Good at:** Speed on embedded boards; small enough for phones and a Raspberry Pi. A LiteRT build for Android exists on Hugging Face.
- **Weak at:** Weaker on curved or unusual lanes; the original repo has not been updated since 2022.
- **What people say:** Active issues are about evaluating on the CULane dataset, training problems and compiling the evaluation tool on Windows; the Hugging Face LiteRT release suggests people still deploy it on devices.
- **Links:** [Hugging Face](https://huggingface.co/litert-community/Ultra-Fast-Lane-Detection-LiteRT) · [Repo](https://github.com/cfzd/Ultra-Fast-Lane-Detection) · [Home](https://github.com/cfzd/Ultra-Fast-Lane-Detection-v2)
- **Discussion:** [1](https://github.com/cfzd/Ultra-Fast-Lane-Detection/issues/283) · [2](https://github.com/cfzd/Ultra-Fast-Lane-Detection/issues/215)
- **Popularity:** 2,073 GitHub stars · 1 Hugging Face likes · 247 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/cfzd/Ultra-Fast-Lane-Detection/issues/60) · [2](https://github.com/cfzd/Ultra-Fast-Lane-Detection/issues/260) · [3](https://github.com/cfzd/Ultra-Fast-Lane-Detection/issues/130)

### YOLOP and YOLOPv2

**neural-model** · by HUST (hustvl); CAIC-AD · about 7M (YOLOP) params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2021-08 · stale

- **What it does:** A panoptic driving perception network that does vehicle detection, drivable-area segmentation and lane-line segmentation with a shared encoder in one pass.
- **Good at:** One small network for three tasks; TensorRT export recipes exist.
- **Weak at:** Trained on BDD100K only; detection classes are limited and the repos are no longer maintained.
- **What people say:** Issue threads cover training on custom datasets, changing the number of detection classes and generating TensorRT files.
- **Links:** [Repo](https://github.com/hustvl/YOLOP) · [Home](https://github.com/CAIC-AD/YOLOPv2)
- **Discussion:** [1](https://github.com/hustvl/YOLOP/issues/70) · [2](https://github.com/hustvl/YOLOP/issues/12)
- **Popularity:** 2,259 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/hustvl/YOLOP/issues/113) · [2](https://github.com/hustvl/YOLOP/issues/111) · [3](https://github.com/hustvl/YOLOP/issues/170)

## Where to watch

- commaai/openpilot
- OpenDriveLab
- litert-community on Hugging Face (edge conversions)
- r/computervision, r/SelfDrivingCars
- autowarefoundation
