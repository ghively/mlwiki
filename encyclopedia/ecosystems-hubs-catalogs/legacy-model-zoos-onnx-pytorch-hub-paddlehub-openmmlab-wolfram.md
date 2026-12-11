# Legacy model zoos (ONNX, PyTorch Hub, PaddleHub, OpenMMLab, Wolfram)

*Family: [Ecosystems, hubs & catalogs](README.md) · 20 entries · maturity: mature · researched 2026-12-02*

First-generation collections of pretrained vision, language and speech models that were the default way to fetch weights before Hugging Face, now mostly frozen or archived.

**Uses:** Finding an old, well-documented baseline (ResNet, SSD, UNet-style nets) in a specific framework; Running a small detector or pose model through MMDetection, MMPose or PaddleDetection configs; Reproducing a paper from its original zoo checkpoint; Pulling pre-converted ONNX, TFLite or OpenVINO variants for edge runtimes

## State of play

The ONNX Model Zoo repo is kept for history only: its Git LFS downloads ended on 2025-07-01 and people are pointed to the onnxmodelzoo organisation on Hugging Face, which lists 2,326 converted models last touched in late 2025. TensorFlow Hub moved to Kaggle Models in November 2023 and still redirects old URLs. PyTorch Hub still takes pull requests and CI bumps but does not host weights, PaddleHub has had no new models since 2022 and a user issue in 2025 asks the maintainers to say plainly that it is abandoned, and OpenMMLab's main toolboxes stopped releasing in 2024 (MMDetection 3.3.0 in January 2024), with a community fork called OneDL now carrying compatibility fixes. Intel's Open Model Zoo is in maintenance mode, with notebooks as the replacement. The models that still matter from these zoos are small: RTMDet, RTMPose, the PaddleOCR line (now covered elsewhere) and PINTO's converted models. For new work most people take weights from Hugging Face, torchvision, timm or vendor hubs instead.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Detectron2 model zoo](#detectron2-model-zoo) | library | ? | ? | cpu, nvidia | Apache-2.0 | maintained |
| [OneDL (community forks of OpenMMLab)](#onedl-community-forks-of-openmmlab) | library | ? | ? | cpu, nvidia | Apache-2.0 | active |
| [OpenVINO Open Model Zoo](#openvino-open-model-zoo) | library | ? | ? | cpu, npu | Apache-2.0 | maintained |
| [PaddleX](#paddlex) | tool-app | ? | ? | cpu, nvidia, npu | Apache-2.0 | active |
| [PINTO_model_zoo](#pinto_model_zoo) | library | ? | ? | cpu, nvidia, phone, browser, npu, mcu | MIT for conversion scripts; each folder's LICENSE follows the source model | active |
| [RTMDet (tiny and small)](#rtmdet-tiny-and-small) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, phone | Apache-2.0 | maintained |
| [RTMPose (MMPose)](#rtmpose-mmpose) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, phone | Apache-2.0 | maintained |
| [TensorFlow Model Garden](#tensorflow-model-garden) | library | ? | ? | cpu, nvidia, phone | Apache-2.0 (repo licence reported as unasserted by the API) | maintained |
| [TensorFlow.js models](#tensorflowjs-models) | library | ? | ? | browser | Apache-2.0 | maintained |
| [Wolfram Neural Net Repository](#wolfram-neural-net-repository) | tool-app | 70 MB | ≤16 GB | cpu, nvidia | proprietary platform; models are fetched with NetModel in Wolfram Language, licence is in each resource's Rights metadata, not stated on the pages read | maintained |
| [Coral test_data (Edge TPU models)](#coral-test_data-edge-tpu-models) | library | ? | ? | npu | Apache-2.0 | superseded |
| [GluonCV model zoo](#gluoncv-model-zoo) | library | ? | ? | cpu, nvidia | Apache-2.0 | stale |
| [MMDetection (OpenMMLab)](#mmdetection-openmmlab) | library | ? | ? | cpu, nvidia | Apache-2.0 | stale |
| [MMYOLO](#mmyolo) | library | ? | ? | cpu, nvidia | GPL-3.0 | stale |
| [ONNX Model Zoo](#onnx-model-zoo) | library | ? | ? | cpu, nvidia, amd, apple, phone, browser | Apache-2.0 for the repo; each model keeps its upstream licence | superseded |
| [onnxmodelzoo on Hugging Face](#onnxmodelzoo-on-hugging-face) | library | ? | ? | cpu, nvidia, amd, apple, phone, browser | per model; check each card | stale |
| [Other OpenMMLab toolboxes (MMPretrain, MMSegmentation, MMOCR, MMRotate, MMAction2, MMDeploy)](#other-openmmlab-toolboxes-mmpretrain-mmsegmentation-mmocr-mmrotate-mmaction2-mmdeploy) | library | ? | ? | cpu, nvidia | Apache-2.0 | stale |
| [PaddleHub](#paddlehub) | library | ? | ? | cpu, nvidia | Apache-2.0 | stale |
| [PyTorch Hub](#pytorch-hub) | library | ? | ? | cpu, nvidia, amd, apple | repo has no licence file; each hubconf repo and model has its own | stale |
| [TensorFlow Hub (tfhub.dev)](#tensorflow-hub-tfhubdev) | library | ? | ? | cpu, nvidia, phone, browser, mcu | Apache-2.0 for the library; per model for weights | superseded |

## Entries

### Detectron2 model zoo

**library** · by Meta FAIR · varies params · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 · released 2019 · maintained

- **What it does:** Detection and segmentation platform with a checkpoint zoo; still receives occasional pushes (October 2026).
- **Good at:** Research baselines and instance segmentation recipes.
- **Weak at:** Models are mostly large; slow release cadence.
- **What people say:** One thread reports that a model trained from a custom single-class COCO-format dataset did not detect objects.
- **Links:** [Repo](https://github.com/facebookresearch/detectron2)
- **Discussion:** [1](https://stackoverflow.com/questions/69074036)
- **Popularity:** 35,016 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=37320305) · [2](https://github.com/facebookresearch/detectron2/issues/9) · [3](https://github.com/facebookresearch/detectron2/issues/21)

### OneDL (community forks of OpenMMLab)

**library** · by VBTI development · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 · released 2026 · active

- **What it does:** Forks of MMDetection, MMPretrain, mmcv and others updated to current PyTorch, with a prebuilt wheel index; the maintainers say they will keep the repos maintained.
- **Good at:** Getting OpenMMLab code to run on a modern PyTorch and Python.
- **Weak at:** Small project (dozens of stars); wheels not available for every PyTorch and Python combination; Python 3.12 problems were reported in the thread.
- **What people say:** In the MMDetection maintenance thread, users who tried it hit install errors on Colab until pointed at the right package names and wheel index.
- **Links:** [Repo](https://github.com/VBTI-development/onedl-mmdetection)
- **Discussion:** [1](https://github.com/open-mmlab/mmdetection/issues/12405)
- **Popularity:** 81 GitHub stars · licence on record: Apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “The toolbox directly supports multiple detection tasks such as object detection, instance segmentation, panoptic segmentation, and semi-supervised object detection.” [source](https://github.com/VBTI-development/onedl-mmdetection)
- **Discussions that name it:** [1](https://github.com/VBTI-development/onedl-mmdetection/issues/11) · [2](https://github.com/VBTI-development/onedl-mmdetection/issues/12)

### OpenVINO Open Model Zoo

**library** · by Intel · varies params · memory need unknown · runs on cpu, npu · licence: Apache-2.0 · released 2018 · maintained

- **What it does:** Intel and public pretrained models with demos, downloader and accuracy checker. The README says it is in maintenance mode as a source of models and points to OpenVINO notebooks.
- **Good at:** Reference demos for face, pose, text and speech models on Intel CPUs and iGPUs.
- **Weak at:** No new models; recent commits are tooling fixes (accuracy checker and ASR support).
- **Research note (no link, unverified):** Maintenance-mode notice in the README is the main signal.
- **Links:** [Repo](https://github.com/openvinotoolkit/open_model_zoo)
- **Popularity:** 4,446 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/openvinotoolkit/open_model_zoo/pull/1639) · [2](https://github.com/openvinotoolkit/open_model_zoo/pull/639)

### PaddleX

**tool-app** · by PaddlePaddle (Baidu) · varies params · memory need unknown · runs on cpu, nvidia, npu · licence: Apache-2.0 · released 2020 · active

- **What it does:** All-in-one development tool for the Paddle ecosystem; the active successor path for PaddleHub-style pretrained pipelines, alongside PaddleOCR, PaddleDetection and PaddleClas.
- **Good at:** End-to-end train, export and deploy flow for Paddle vision and OCR models.
- **Weak at:** Paddle ecosystem lock-in; documentation is stronger in Chinese.
- **Research note (no link, unverified):** Repository was still receiving commits in December 2026 while PaddleHub was not.
- **Links:** [Repo](https://github.com/PaddlePaddle/PaddleX)
- **Popularity:** 6,309 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/PaddlePaddle/PaddleX/issues/3514)

### PINTO_model_zoo

**library** · by community (Katsuya Hyodo) · varies params · memory need unknown · runs on cpu, nvidia, phone, browser, npu, mcu · licence: MIT for conversion scripts; each folder's LICENSE follows the source model · released 2020 · active

- **What it does:** Hobbyist-maintained store of models inter-converted between TensorFlow, PyTorch, ONNX, OpenVINO, TFJS, TF-TRT, TFLite (fp32, fp16, int8), Edge TPU and Core ML, covering many small vision and pose models.
- **Good at:** Pre-quantised edge-ready versions of popular small models for Coral, OpenVINO and mobile.
- **Weak at:** No sample code for many models; licences vary and must be checked per folder.
- **What people say:** The most commented issues are about conversion failures and operator support (MoveNet on OpenVINO, NCHW to NHWC), which shows the value is the conversion work itself.
- **Links:** [Repo](https://github.com/PINTO0309/PINTO_model_zoo)
- **Discussion:** [1](https://github.com/PINTO0309/PINTO_model_zoo/issues/15)
- **Popularity:** 4,652 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/PINTO0309/PINTO_model_zoo/issues/100) · [2](https://github.com/PINTO0309/PINTO_model_zoo/issues/8) · [3](https://github.com/PINTO0309/PINTO_model_zoo/issues/143) · [4](https://github.com/PINTO0309/PINTO_model_zoo/issues/5)

### RTMDet (tiny and small)

**neural-model** · by OpenMMLab · 4.8M (tiny), 8.9M (s) params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: Apache-2.0 · released 2022-12 · maintained

- **What it does:** Real-time single-stage detector family built on large-kernel depthwise convolutions, with detection, instance segmentation and rotated-box variants; the small sizes are the practical ones for edge boards.
- **Good at:** Compact, fast detection with permissively licensed weights, an alternative to AGPL YOLO models.
- **Weak at:** Tied to the MMDetection stack unless exported; project is no longer actively released.
- **What people say:** Mostly recommended in discussions about escaping AGPL YOLO licences; its home toolbox's slowdown is the main worry.
- **Links:** [Repo](https://github.com/open-mmlab/mmdetection) · [Paper](https://arxiv.org/abs/2212.07784)
- **Discussion:** [1](https://github.com/open-mmlab/mmdetection/issues/12405)
- **Popularity:** 33,062 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=37320305)

### RTMPose (MMPose)

**neural-model** · by OpenMMLab · tiny to large; small variants run on phones params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: Apache-2.0 · released 2023-03 · maintained

- **What it does:** Real-time multi-person pose estimator with MMDeploy export to ONNX Runtime, TensorRT and ncnn; the authors report a small variant running on a Snapdragon 865 phone.
- **Good at:** Body and hand keypoints on CPU or phone with an Apache licence.
- **Weak at:** MMPose last released v1.3.2 in July 2024; needs MMDeploy for non-PyTorch runtimes.
- **Links:** [Repo](https://github.com/open-mmlab/mmpose) · [Paper](https://arxiv.org/abs/2303.07399)
- **Popularity:** 8,106 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “MMPose is an open-source toolbox for pose estimation based on PyTorch.” [source](https://github.com/open-mmlab/mmpose)
- **Discussions that name it:** [1](https://github.com/open-mmlab/mmpose/issues/1172) · [2](https://github.com/open-mmlab/mmpose/issues/1357)

### TensorFlow Model Garden

**library** · by Google / TensorFlow · varies params · memory need unknown · runs on cpu, nvidia, phone · licence: Apache-2.0 (repo licence reported as unasserted by the API) · released 2018 · maintained

- **What it does:** Reference implementations of official, research and community TensorFlow 2 models with an Orbit training loop.
- **Good at:** Reading and reusing reference training code for MobileNet-class and detection models.
- **Weak at:** TensorFlow-only and slow-moving relative to PyTorch ecosystems.
- **What people say:** One thread reports protobuf version conflicts when importing the package on Windows. Another question says it is unclear how to use the official models, such as a TensorFlow version of YOLOv7.
- **Links:** [Repo](https://github.com/tensorflow/models)
- **Discussion:** [1](https://stackoverflow.com/questions/72485953) · [2](https://stackoverflow.com/questions/76295686)
- **Popularity:** 77,630 GitHub stars
- **Discussions that name it:** [1](https://github.com/tensorflow/models/issues/9033) · [2](https://github.com/tensorflow/models/issues/8892)

### TensorFlow.js models

**library** · by Google · varies params · memory need unknown · runs on browser · licence: Apache-2.0 · released 2018 · maintained

- **What it does:** Pretrained models packaged for TensorFlow.js (pose, face, object detection, speech commands); some weights were hosted on tfhub.dev.
- **Good at:** In-browser demos with no server.
- **Weak at:** Model URLs that depended on tfhub.dev have had 403 and CORS failures.
- **What people say:** See the tfhub 403 issue.
- **Links:** [Repo](https://github.com/tensorflow/tfjs-models)
- **Discussion:** [1](https://github.com/tensorflow/hub/issues/889)
- **Popularity:** 14,816 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “This package provides a utility for creating a classifier using the K-Nearest Neighbors algorithm.” [source](https://github.com/tensorflow/tfjs-models)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Real-time hand pose detection in the browser using TensorFlow.js.” “An API for real-time human pose detection in the browser.” [source](https://github.com/tensorflow/tfjs-models)
- **Discussions that name it:** [1](https://github.com/tensorflow/tfjs-models/pull/229) · [2](https://news.ycombinator.com/item?id=38487671)

### Wolfram Neural Net Repository

**tool-app** · by Wolfram Research · varies (ImageIdentify net is about 14.7M) params · needs about 70 MB of memory (estimate) · runs on cpu, nvidia · licence: proprietary platform; models are fetched with NetModel in Wolfram Language, licence is in each resource's Rights metadata, not stated on the pages read · released 2017 · maintained

- **What it does:** Curated trained and untrained nets in 14 task types across audio, image, numeric, text and video, loaded with NetModel; the ImageIdentify net is 65 MB and can be exported to MXNet format.
- **Good at:** Ready-to-compute nets with transfer-learning and feature-extraction examples inside the Wolfram environment.
- **Weak at:** Requires Wolfram Language; licence terms are unclear on the public pages; training data for some nets is not public.
- **What people say:** One commenter called Wolfram's Neural Net Repository worth checking out for its Caffe and Keras net examples, though it was unreleased at the time.
- **Links:** [Repo](https://reference.wolfram.com/language/ref/NetModel.html) · [Home](https://resources.wolframcloud.com/NeuralNetRepository/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=16373206)

### Coral test_data (Edge TPU models)

**library** · by Google Coral · varies params · memory need unknown · runs on npu · licence: Apache-2.0 · released 2019 · superseded

- **What it does:** Archived repo of trained and compiled Edge TPU TFLite models and test data; the MobileDet COCO model that Frigate uses by default is still downloaded from it.
- **Good at:** The default small detector for Coral accelerators.
- **Weak at:** Archived since 2021; the Coral line itself is stagnant.
- **What people say:** Frigate users compare the default MobileDet with newer YOLOv9 builds for Coral in discussions.
- **Links:** [Repo](https://github.com/google-coral/test_data)
- **Discussion:** [1](https://github.com/blakeblackshear/frigate/discussions/24865)
- **Popularity:** 57 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/google-coral/test_data/issues/1) · [2](https://github.com/google-coral/test_data/pull/3) · [3](https://github.com/google-coral/test_data/issues/4)

### GluonCV model zoo

**library** · by DMLC / Amazon · varies params · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 · released 2018 · stale

- **What it does:** MXNet-based toolkit with pretrained vision models; last push November 2024.
- **Good at:** Historical MXNet baselines.
- **Weak at:** MXNet is effectively gone from active use.
- **Links:** [Repo](https://github.com/dmlc/gluon-cv)
- **Popularity:** 5,913 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=20089825) · [2](https://github.com/dmlc/gluon-cv/issues/1100)

### MMDetection (OpenMMLab)

**library** · by OpenMMLab (Shanghai AI Laboratory) · varies (RTMDet-tiny 4.8M and up) params · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 · released 2018 · stale

- **What it does:** The largest open detection and instance-segmentation toolbox, with a zoo of configs and checkpoints; v3.3.0 (January 2024) added MM-Grounding-DINO.
- **Good at:** Reproducing many detector families from one config system; strong tiny and small RTMDet models.
- **Weak at:** No release since January 2024; heavy dependency on specific PyTorch, mmcv and Python versions.
- **What people say:** A 2025 issue asks outright whether the library is still maintained, citing unresolved issues, expired certificates and missing support for newer libraries; a community member replies pointing to the OneDL fork.
- **Links:** [Repo](https://github.com/open-mmlab/mmdetection)
- **Discussion:** [1](https://github.com/open-mmlab/mmdetection/issues/12405)
- **Popularity:** 33,062 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “MMDetection is an open source object detection toolbox based on PyTorch.” [source](https://github.com/open-mmlab/mmdetection)
- **When to use it, from the project's page** (picked by a model, not rewritten): “The toolbox directly supports multiple detection tasks such as object detection, instance segmentation, panoptic segmentation, and semi-supervised object detection.” [source](https://github.com/open-mmlab/mmdetection)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44894479) · [2](https://news.ycombinator.com/item?id=34222751) · [3](https://news.ycombinator.com/item?id=33128285)

### MMYOLO

**library** · by OpenMMLab · varies params · memory need unknown · runs on cpu, nvidia · licence: GPL-3.0 · released 2022 · stale

- **What it does:** YOLO-series toolbox implementing RTMDet, YOLOv5, YOLOv6, YOLOv7 and YOLOv8 on the MM stack.
- **Good at:** Comparing YOLO variants under one training recipe.
- **Weak at:** GPL-3.0, unlike the rest of OpenMMLab; no pushes since July 2024.
- **Links:** [Repo](https://github.com/open-mmlab/mmyolo)
- **Popularity:** 3,492 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “MMYOLO is an open source toolbox for YOLO series algorithms based on PyTorch and MMDetection.” “MMYOLO unifies the implementation of modules in various YOLO algorithms and provides a unified benchmark.” “MMYOLO decomposes the framework into different components where users can easily customize a model by combining different modules with various training and testing strategies.” [source](https://github.com/open-mmlab/mmyolo)
- **Discussions that name it:** [1](https://github.com/open-mmlab/mmyolo/pull/513) · [2](https://github.com/open-mmlab/mmyolo/pull/161)

### ONNX Model Zoo

**library** · by ONNX / Linux Foundation community · varies (hundreds of models) params · memory need unknown · runs on cpu, nvidia, amd, apple, phone, browser · licence: Apache-2.0 for the repo; each model keeps its upstream licence · released 2018 · superseded

- **What it does:** Curated pretrained models in ONNX format (classification, detection, segmentation, face and pose, translation, language modelling). The repo now carries a deprecation notice and is preserved for historical purposes.
- **Good at:** A known-good ONNX file for classic architectures, usable with ONNX Runtime on almost any hardware.
- **Weak at:** Frozen; LFS downloads ended 2025-07-01; many models target old opsets and old preprocessing.
- **What people say:** Older issues are about broken links and models that fail in ONNX Runtime; a 2023 request to move storage off Git LFS shows how awkward browsing and downloading had become.
- **Links:** [Hugging Face](https://huggingface.co/onnxmodelzoo) · [Repo](https://github.com/onnx/models)
- **Discussion:** [1](https://github.com/onnx/models/issues/632)
- **Popularity:** 9,869 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=39493707) · [2](https://github.com/onnx/models/issues/91)

### onnxmodelzoo on Hugging Face

**library** · by ONNX community · varies (2,326 models listed) params · memory need unknown · runs on cpu, nvidia, amd, apple, phone, browser · licence: per model; check each card · released 2025 · stale

- **What it does:** The place the ONNX Model Zoo's models were moved to, exported from timm, torchvision, torch hub and transformers with the TurnkeyML toolchain across several opsets.
- **Good at:** Many pre-converted vision backbones in ONNX at several opset versions.
- **Weak at:** Latest updates are from late 2025; model cards are thin.
- **Research note (no link, unverified):** The main reference is the deprecation notice in the old repo.
- **Links:** [Hugging Face](https://huggingface.co/onnxmodelzoo)

### Other OpenMMLab toolboxes (MMPretrain, MMSegmentation, MMOCR, MMRotate, MMAction2, MMDeploy)

**library** · by OpenMMLab · varies params · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 · released 2018 · stale

- **What it does:** The rest of the family covering classification, segmentation, text, rotated boxes, video and deployment; most had final releases or pushes in 2023 to 2025 (MMAction2 pushed 2026-03, mmcv 2026-09 for compatibility).
- **Good at:** Consistent configs across tasks and a large set of older checkpoints.
- **Weak at:** Mostly unmaintained; version pinning pain.
- **What people say:** See the MMDetection maintenance thread; users reproduce results by moving to the OneDL forks.
- **Links:** [Repo](https://github.com/open-mmlab/mmpretrain)
- **Discussion:** [1](https://github.com/open-mmlab/mmdetection/issues/12405)
- **Popularity:** 3,864 GitHub stars · licence on record: Apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Support zero-shot classification based on CLIP.” [source](https://github.com/open-mmlab/mmpretrain)
- **Discussions that name it:** [1](https://github.com/open-mmlab/mmpretrain/pull/414) · [2](https://github.com/open-mmlab/mmpretrain/pull/1253) · [3](https://github.com/open-mmlab/mmpretrain/pull/1238)

### PaddleHub

**library** · by PaddlePaddle (Baidu) · varies (400+ modules) params · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 · released 2019 · stale

- **What it does:** Pip package and module index offering 400+ pretrained Paddle models in vision, NLP, speech, video and text-to-image behind three-line calls.
- **Good at:** Older Chinese-language NLP and vision modules that were easy to call.
- **Weak at:** Last feature release was in 2022 (v2.3.0 added ERNIE-ViLG and Stable Diffusion); newer PaddlePaddle versions are not compatible.
- **What people say:** A 2025 GitHub issue (in Chinese) says many old modules were useful, the library is hard to find, newer PaddlePaddle breaks it, and asks the README to say it is abandoned and ship a pinned requirements file.
- **Links:** [Repo](https://github.com/PaddlePaddle/PaddleHub)
- **Discussion:** [1](https://github.com/PaddlePaddle/PaddleHub/issues/13)
- **Popularity:** 84 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/PaddlePaddle/PaddleHub/issues/9) · [2](https://github.com/PaddlePaddle/PaddleHub/issues/8) · [3](https://github.com/PaddlePaddle/PaddleHub/issues/6)

### PyTorch Hub

**library** · by PyTorch (Meta) · varies params · memory need unknown · runs on cpu, nvidia, amd, apple · licence: repo has no licence file; each hubconf repo and model has its own · released 2019 · stale

- **What it does:** A submission index plus torch.hub.load convention: repos publish a hubconf.py and a page on pytorch.org/hub; weights are hosted by the model's authors.
- **Good at:** One-line loading of a model straight from its GitHub repo.
- **Weak at:** Does not host weights; the index has had no meaningful new models for years; loading runs code from third-party repos.
- **Research note (no link, unverified):** The README states pretrained weights are not hosted, and recent commits are CI runner bumps only.
- **Links:** [Repo](https://github.com/pytorch/hub) · [Home](https://pytorch.org/hub)
- **Popularity:** 1,444 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=22831370) · [2](https://github.com/pytorch/hub/pull/293) · [3](https://github.com/pytorch/hub/pull/230) · [4](https://news.ycombinator.com/item?id=24740926)

### TensorFlow Hub (tfhub.dev)

**library** · by Google · varies params · memory need unknown · runs on cpu, nvidia, phone, browser, mcu · licence: Apache-2.0 for the library; per model for weights · released 2018 · superseded

- **What it does:** The old TensorFlow model hub; since 2023-11-15 tfhub.dev links redirect to Kaggle Models and the tensorflow_hub package still downloads models originally uploaded there.
- **Good at:** Still serves older TFLite, TF.js and SavedModel files used by many tutorials and apps (Recognize, for one, cites EfficientNetV2 and MoViNet collections from it).
- **Weak at:** Redirect-based, so old URLs can break; the ecosystem moved to Kaggle and Hugging Face.
- **What people say:** GitHub issues from 2023 and 2024 report sudden 403 and CORS errors on tfjs model URLs.
- **Links:** [Repo](https://github.com/tensorflow/hub) · [Home](https://kaggle.com/models)
- **Discussion:** [1](https://github.com/tensorflow/hub/issues/889)
- **Popularity:** 3,530 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=23458914) · [2](https://news.ycombinator.com/item?id=36334277) · [3](https://news.ycombinator.com/item?id=27769282) · [4](https://github.com/tensorflow/hub/pull/781)

## Where to watch

- github.com/onnx/models and huggingface.co/onnxmodelzoo
- github.com/open-mmlab and github.com/VBTI-development (OneDL forks)
- github.com/PINTO0309/PINTO_model_zoo
- github.com/PaddlePaddle/PaddleX release feed
- github.com/openvinotoolkit/openvino_notebooks
