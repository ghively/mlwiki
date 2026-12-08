# 3D point-cloud encoders

*Family: [Retrieval & embeddings](README.md) · 23 entries · maturity: research-only · researched 2026-12-02*

Turn 3D scans (points from lidar, depth cameras or photogrammetry) into features for classification, segmentation, detection and retrieval.

**Uses:** Semantic segmentation of indoor scans and outdoor lidar; Robotics perception and mapping; Shape retrieval and open-vocabulary 3D search; Pretrained backbones for 3D downstream tasks

## State of play

The frontier is the Pointcept family: Point Transformer V3, then self-supervised pretrained encoders Sonata (CVPR 2025), Concerto (NeurIPS 2025) and Utonia (ICML 2026, one encoder for indoor, outdoor, remote sensing and object clouds). Code is permissive but the pretrained weights of Sonata, Concerto and Utonia are CC-BY-NC because of dataset licences, and the PTv3 GitHub repo itself carries a CC-BY-NC LICENSE file even though the Hub card says MIT. They all want CUDA, spconv and FlashAttention, which is why a new third-party zoo, torch-pointcloud (2026), re-publishes them with one API. Older pillars (PointNet, PointNet++, DGCNN, KPConv, PointNeXt, Point-MAE, Point-BERT) are smaller and permissive. For classic geometry and registration, Open3D, PCL and KISS-ICP remain the standard non-neural tools.

## What's still missing

No permissively licensed pretrained foundation encoder: the best (Sonata, Concerto, Utonia) are CC-BY-NC. No CPU, ONNX or TensorRT-ready PTv3-class model (confirmed as an open request on GitHub). No small distilled Utonia released yet.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [CloudCompare](#cloudcompare) | tool-app | 1 GB | ≤16 GB | cpu, nvidia | GPL-3.0 | active |
| [Concerto](#concerto) | neural-model | 1 GB | ≤16 GB | nvidia | CC-BY-NC-4.0 weights; code Apache-2.0 | maintained |
| [DGCNN / 3DETR / FCAF3D checkpoints (torch-pointcloud)](#dgcnn--3detr--fcaf3d-checkpoints-torch-pointcloud) | neural-model | 0.3 GB | ≤16 GB | nvidia, cpu | per checkpoint (mirrors upstream) | active |
| [KISS-ICP](#kiss-icp) | classical-method | 0.5 GB | ≤16 GB | cpu | MIT | active |
| [KPConv-PyTorch](#kpconv-pytorch) | neural-model | 1 GB | ≤16 GB | nvidia | MIT | maintained |
| [Open3D](#open3d) | library | 0.5 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [OpenPCDet and mmdetection3d](#openpcdet-and-mmdetection3d) | library | 2 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [PDAL](#pdal) | library | 0.5 GB | ≤16 GB | cpu | BSD-style (see LICENSE.txt in repo) | active |
| [Point Cloud Library (PCL)](#point-cloud-library-pcl) | library | 0.5 GB | ≤16 GB | cpu | BSD | active |
| [Point Transformer V3 (PTv3)](#point-transformer-v3-ptv3) | neural-model | 2 GB | ≤16 GB | nvidia | Hub card says MIT; GitHub LICENSE file is CC-BY-NC-4.0 (conflict, check before use) | maintained |
| [Point-MAE and Point-BERT](#point-mae-and-point-bert) | neural-model | 0.3 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [Pointcept (training codebase)](#pointcept-training-codebase) | library | ? | ? | nvidia | MIT | active |
| [PointLLM](#pointllm) | neural-model | ? | ? | nvidia | not stated in the repository metadata I saw | maintained |
| [PointNeXt / OpenPoints](#pointnext--openpoints) | neural-model | 0.5 GB | ≤16 GB | nvidia | MIT | maintained |
| [small_gicp](#small_gicp) | library | 0.3 GB | ≤16 GB | cpu, apple | MIT | active |
| [Sonata](#sonata) | neural-model | 1.5 GB | ≤16 GB | nvidia | weights CC-BY-NC-4.0 (Hub card of Pointcept/Sonata says MIT; conflicting); code Apache-2.0 | maintained |
| [spconv](#spconv) | library | 1 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [torch-pointcloud (model zoo)](#torch-pointcloud-model-zoo) | library | ? | ? | nvidia | per checkpoint (mirrors upstream licences; Sonata, Concerto, Utonia are CC-BY-NC) | active |
| [Uni3D](#uni3d) | neural-model | 0.5 GB | ≤16 GB | nvidia | MIT (code); weight card has no licence tag | maintained |
| [Utonia](#utonia) | neural-model | 2 GB | ≤16 GB | nvidia | weights CC-BY-NC-4.0; code Apache-2.0 | active |
| [OpenShape / ULIP](#openshape--ulip) | neural-model | 1 GB | ≤16 GB | nvidia | Apache-2.0 (OpenShape code); BSD-3-Clause (ULIP, archived) | stale |
| [Point Transformer (v1)](#point-transformer-v1) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | MIT (PyTorch port) | superseded |
| [PointNet and PointNet++](#pointnet-and-pointnet) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, apple | MIT (PyTorch port); original repo has a custom licence | stale |

## Entries

### CloudCompare

**tool-app** · by Daniel Girardeau-Montaut and contributors · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: GPL-3.0 · released 2004 · active

- **What it does:** Free desktop application for viewing, editing, filtering, registering and measuring 3D point clouds and meshes.
- **Good at:** Interactive cleanup and inspection of lidar and photogrammetry scans; plugins for many formats.
- **Weak at:** GPL; manual workflow; not a deep-learning tool by itself.
- **Research note (no link, unverified):** Very large user base (4.9k stars, active tracker); the standard free viewer people mention.
- **Links:** [Repo](https://github.com/CloudCompare/CloudCompare)
- **Popularity:** 4,910 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “CloudCompare is a 3D point cloud (and triangular mesh) processing software.” [source](https://github.com/CloudCompare/CloudCompare)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9255163) · [2](https://news.ycombinator.com/item?id=49951623) · [3](https://github.com/CloudCompare/CloudCompare/issues/268)

### Concerto

**neural-model** · by Pointcept · 38.6M (small); tiny, base, large exist params · needs about 1 GB of memory (estimate) · runs on nvidia · licence: CC-BY-NC-4.0 weights; code Apache-2.0 · released 2025-10 · maintained

- **What it does:** Joint 2D-3D self-supervised encoder that learns spatial features from images and point clouds together.
- **Good at:** Small checkpoint sizes (tiny to large).
- **Weak at:** Non-commercial; GPU-only kernels.
- **What people say:** A user who fine-tuned a segmentation head on KITTI over the concerto_large_outdoor model found the outdoor semantic segmentation results poor.
- **Links:** [Hugging Face](https://huggingface.co/Pointcept/Concerto) · [Repo](https://github.com/Pointcept/Concerto) · [Paper](https://arxiv.org/abs/2510.23607)
- **Discussion:** [1](https://github.com/Pointcept/Concerto/issues/3)
- **Popularity:** 544 GitHub stars · 24 Hugging Face likes · licence on record: cc-by-nc-4.0

### DGCNN / 3DETR / FCAF3D checkpoints (torch-pointcloud)

**neural-model** · by torch-pointcloud · small (1-30M) params · needs about 0.3 GB of memory (estimate) · runs on nvidia, cpu · licence: per checkpoint (mirrors upstream) · released 2026-08 · active

- **What it does:** The torch-pointcloud Hub org mirrors classic point-cloud models (DGCNN, 3DETR, FCAF3D, PointNet++, PointNeXt) with uniform loading.
- **Good at:** One place to fetch older backbones and 3D detectors for classification and indoor detection.
- **Weak at:** Mirrors upstream licences per checkpoint; some need spconv or mmdet3d.
- **Research note (no link, unverified):** Download counts in the low thousands per checkpoint, 2026-08 upload wave.
- **Links:** [Hugging Face](https://huggingface.co/torch-pointcloud/dgcnn.modelnet40-1024.an-tao)
- **Popularity:** 1,175 recent downloads · licence on record: mit

### KISS-ICP

**classical-method** · by Photogrammetry and Robotics Lab, Bonn · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released 2023 · active

- **What it does:** A lidar odometry pipeline that registers consecutive scans with point-to-point ICP and adaptive thresholds, no learning.
- **Good at:** Works across lidar types with minimal tuning.
- **Weak at:** Odometry only; not an encoder.
- **Research note (no link, unverified):** Described by its authors as a pipeline that just works.
- **Links:** [Repo](https://github.com/PRBonn/kiss-icp)
- **Popularity:** 2,397 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/PRBonn/kiss-icp/pull/252) · [2](https://github.com/PRBonn/kiss-icp/pull/318) · [3](https://news.ycombinator.com/item?id=47969299)

### KPConv-PyTorch

**neural-model** · by Hugues Thomas · ~15M params · needs about 1 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2019 · maintained

- **What it does:** Kernel point convolution: continuous convolution kernels over local point neighbourhoods.
- **Good at:** Good local geometry features; deformable variant.
- **Weak at:** Older; slower than sparse-voxel methods.
- **What people say:** Users hit data-preparation problems when training on their own point-cloud data, such as a calibration convergence error on Toronto3D and an 'only empty input spheres' error. One also could not reproduce the documented S3DIS results with the pretrained model.
- **Links:** [Repo](https://github.com/HuguesTHOMAS/KPConv-PyTorch)
- **Discussion:** [1](https://github.com/HuguesTHOMAS/KPConv-PyTorch/issues/156) · [2](https://github.com/HuguesTHOMAS/KPConv-PyTorch/issues/169) · [3](https://github.com/HuguesTHOMAS/KPConv-PyTorch/issues/141)
- **Popularity:** 898 GitHub stars · licence on record: MIT

### Open3D

**library** · by Intel ISL / community · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2018 · active

- **What it does:** Library for point clouds and meshes: filtering, normals, registration (ICP, RANSAC), features (FPFH), visualisation, plus an ML extension.
- **Good at:** Classical pipeline in Python and C++ with no model downloads.
- **Weak at:** Open3D-ML lags behind current research.
- **Research note (no link, unverified):** Default choice for non-neural point-cloud processing.
- **Links:** [Repo](https://github.com/isl-org/Open3D)
- **Popularity:** 14,278 GitHub stars
- **Discussions that name it:** [1](https://github.com/isl-org/Open3D/pull/60)

### OpenPCDet and mmdetection3d

**library** · by OpenMMLab · needs about 2 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2020 · maintained

- **What it does:** Toolboxes for lidar 3D object detection (PointPillars, CenterPoint, PV-RCNN and others).
- **Good at:** Standard way to train and run lidar detectors; Autoware ships ONNX CenterPoint models.
- **Weak at:** mmdetection3d has been idle since mid-2024.
- **Research note (no link, unverified):** Standard in autonomous driving research.
- **Links:** [Repo](https://github.com/open-mmlab/OpenPCDet)
- **Popularity:** 5,781 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “OpenPCDet is a clear, simple, self-contained open source project for LiDAR-based 3D object detection.” “OpenPCDet is a general PyTorch-based codebase for 3D object detection from point cloud.” [source](https://github.com/open-mmlab/OpenPCDet)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49703194) · [2](https://github.com/open-mmlab/OpenPCDet/issues/370) · [3](https://github.com/open-mmlab/OpenPCDet/issues/176)

### PDAL

**library** · by PDAL community · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: BSD-style (see LICENSE.txt in repo) · released 2011 · active

- **What it does:** Library and CLI for reading, converting and filtering point-cloud data, described as 'GDAL for point cloud data'.
- **Good at:** Pipelines for LAS/LAZ and EPT data; ground classification and tiling on a laptop.
- **Weak at:** Data-wrangling, not learning; steep pipeline-JSON learning curve.
- **Research note (no link, unverified):** Mature project with a long commit history and CI on all major platforms.
- **Links:** [Repo](https://github.com/PDAL/PDAL) · [Home](https://pdal.io)
- **Popularity:** 1,445 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47446115) · [2](https://news.ycombinator.com/item?id=47413016) · [3](https://github.com/PDAL/PDAL/pull/2391) · [4](https://github.com/PDAL/PDAL/pull/3337)

### Point Cloud Library (PCL)

**library** · by Open Perception · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: BSD · released 2011 · active

- **What it does:** C++ library of classical point-cloud algorithms: filtering, segmentation, registration, feature descriptors, surface reconstruction.
- **Good at:** Mature and ROS-friendly.
- **Weak at:** C++-heavy; no learned encoders.
- **Research note (no link, unverified):** Still the standard in robotics stacks.
- **Links:** [Repo](https://github.com/PointCloudLibrary/pcl)
- **Popularity:** 11,242 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “The Point Cloud Library (PCL) is a standalone, large scale, open project for 2D/3D image and point cloud processing.” [source](https://github.com/PointCloudLibrary/pcl)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=5430880)

### Point Transformer V3 (PTv3)

**neural-model** · by Pointcept · 46.2M (base) params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: Hub card says MIT; GitHub LICENSE file is CC-BY-NC-4.0 (conflict, check before use) · released 2024-02 · maintained

- **What it does:** A serialised-attention point transformer that became the default backbone for 3D semantic segmentation.
- **Good at:** Fast and accurate segmentation; used inside Sonata, Concerto and Utonia.
- **Weak at:** Memory hungry at default settings and unfriendly to deployment (cannot be exported to ONNX/TensorRT easily).
- **What people say:** GitHub issues: out-of-memory on a single GPU until FlashAttention is enabled or patch size is cut to 128 or 256; RAM crashes on large outdoor scenes fixed by switching transforms; someone measured 50 s inference instead of the paper's 40 ms on an A100.
- **Links:** [Hugging Face](https://huggingface.co/Pointcept/PointTransformerV3) · [Repo](https://github.com/Pointcept/PointTransformerV3) · [Paper](https://arxiv.org/abs/2312.10035)
- **Discussion:** [1](https://github.com/Pointcept/PointTransformerV3/issues/20) · [2](https://github.com/Pointcept/PointTransformerV3/issues/9) · [3](https://github.com/Pointcept/PointTransformerV3/issues/92)
- **Popularity:** 2,024 GitHub stars · 32 Hugging Face likes · licence on record: mit
- **Discussions that name it:** [1](https://github.com/Pointcept/PointTransformerV3/issues/32) · [2](https://github.com/Pointcept/PointTransformerV3/issues/91)

### Point-MAE and Point-BERT

**neural-model** · by Pang et al.; Yu et al. · ~29M params · needs about 0.3 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2022 · maintained

- **What it does:** Self-supervised pretraining of object-level point clouds by masking and reconstructing patches or tokens; Hub mirrors exist via torch-pointcloud.
- **Good at:** Small, easy pretrained backbones for ShapeNet/ModelNet-scale objects.
- **Weak at:** Object-level only, not scenes.
- **What people say:** Users mostly report setup and reproduction friction: a missing pointnet2_ops module for part segmentation, a chamfer extension that would not import, a corrupted modelnet40_8k pretrain file, and an attempt to reproduce the ModelNet40 results that did not match.
- **Links:** [Hugging Face](https://huggingface.co/torch-pointcloud/point-mae-base.pretrain.yatian-pang) · [Repo](https://github.com/Pang-Yatian/Point-MAE)
- **Discussion:** [1](https://github.com/Pang-Yatian/Point-MAE/issues/3) · [2](https://github.com/Pang-Yatian/Point-MAE/issues/17) · [3](https://github.com/Pang-Yatian/Point-MAE/issues/7) · [4](https://github.com/Pang-Yatian/Point-MAE/issues/5)
- **Popularity:** 651 GitHub stars · 1,403 recent downloads · licence on record: mit

### Pointcept (training codebase)

**library** · by Pointcept · memory need unknown · runs on nvidia · licence: MIT · released 2022 · active

- **What it does:** The research codebase behind PTv3, Sonata, Concerto and Utonia, with configs for ScanNet, S3DIS, nuScenes, Waymo and more.
- **Good at:** One place for most state-of-the-art point-cloud perception models.
- **Weak at:** Research code: custom-dataset recipes and memory tuning are the top GitHub questions.
- **What people say:** Top issues: how to add a custom dataset, running out of GPU memory on large validation clouds (maintainer: split the cloud or increase grid size), multi-GPU testing.
- **Links:** [Repo](https://github.com/Pointcept/Pointcept)
- **Discussion:** [1](https://github.com/Pointcept/Pointcept/issues/108) · [2](https://github.com/Pointcept/Pointcept/issues/91)
- **Popularity:** 3,324 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/Pointcept/Pointcept/issues/8) · [2](https://github.com/Pointcept/Pointcept/issues/190)

### PointLLM

**neural-model** · by PointLLM authors · 7B or 13B LLM plus point encoder params · memory need unknown · runs on nvidia · licence: not stated in the repository metadata I saw · released 2023-08 · maintained

- **What it does:** A language model that reads point clouds and answers questions or captions them.
- **Good at:** 3D captioning and question answering in research settings.
- **Weak at:** Needs a 7B LLM (4-bit would be required for 16 GB); licence unclear.
- **Research note (no link, unverified):** Cited widely, little hands-on feedback found.
- **Links:** [Repo](https://github.com/Sage-PhysicalAI/PointLLM)
- **Popularity:** 1,065 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “We introduce PointLLM, a multi-modal large language model capable of understanding colored point clouds of objects.” [source](https://github.com/Sage-PhysicalAI/PointLLM)

### PointNeXt / OpenPoints

**neural-model** · by Guocheng Qian et al. · 1M to 40M+ params · needs about 0.5 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2022 · maintained

- **What it does:** PointNet++ with better training recipes and scaling; the OpenPoints library reproduces many point-based methods.
- **Good at:** Strong convolution-free point backbone, permissive licence.
- **Weak at:** Overtaken by PTv3 on large benchmarks.
- **What people say:** Users report trouble adapting PointNeXt: one found it performed very poorly as a Point-RCNN backbone compared with PointNet++, and another found the ShapeNetPart config omits the random rotation the paper describes.
- **Links:** [Repo](https://github.com/guochengqian/PointNeXt)
- **Discussion:** [1](https://github.com/guochengqian/PointNeXt/issues/78) · [2](https://github.com/guochengqian/PointNeXt/issues/59)
- **Popularity:** 1,096 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/guochengqian/PointNeXt/issues/16)

### small_gicp

**library** · by Kenji Koide · needs about 0.3 GB of memory (estimate) · runs on cpu, apple · licence: MIT · released 2024 · active

- **What it does:** Header-only C++ (with Python bindings) point-cloud registration: ICP, point-to-plane, GICP and VGICP with parallel downsampling and kd-tree building via OpenMP or TBB.
- **Good at:** Fast CPU-only scan matching and odometry; runs on Linux, macOS and Windows; optional PCL bindings.
- **Weak at:** No GPU path; performance numbers are author-reported.
- **Research note (no link, unverified):** Author reports it is faster than PCL's GICP; I could not read independent threads.
- **Links:** [Repo](https://github.com/koide3/small_gicp)
- **Popularity:** 1,088 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/koide3/small_gicp/issues/33) · [2](https://github.com/koide3/small_gicp/issues/53)

### Sonata

**neural-model** · by Pointcept / Meta · 108.5M params · needs about 1.5 GB of memory (estimate) · runs on nvidia · licence: weights CC-BY-NC-4.0 (Hub card of Pointcept/Sonata says MIT; conflicting); code Apache-2.0 · released 2025-03 · maintained

- **What it does:** Self-supervised pretraining of point representations by self-distillation, giving frozen features that linear probing can use.
- **Good at:** Reliable frozen features for indoor/outdoor segmentation; FlashAttention optional.
- **Weak at:** Licence conflict between Hub card and upstream mirror; GPU-only.
- **What people say:** A GitHub user asked whether pretrained weights or training code for the outdoor segmentation model would be released.
- **Links:** [Hugging Face](https://huggingface.co/Pointcept/Sonata) · [Repo](https://github.com/facebookresearch/sonata) · [Paper](https://arxiv.org/abs/2503.16429)
- **Discussion:** [1](https://github.com/facebookresearch/sonata/issues/10)
- **Popularity:** 822 GitHub stars · 8 Hugging Face likes · licence on record: mit

### spconv

**library** · by Yan Yan (community) · needs about 1 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2019 · maintained

- **What it does:** Sparse convolution library with tensor-core support that underlies many point-cloud and voxel detectors (OpenPCDet, mmdetection3d).
- **Good at:** Fast sparse 3D convolutions on CUDA; prebuilt wheels per CUDA version.
- **Weak at:** Needs CUDA 11+; the CPU wheel is debug-only; many 3D backbones depend on it, which blocks CPU deployment.
- **Research note (no link, unverified):** Frequent practical blocker in 3D-detection install threads; 186 open issues at the time of reading.
- **Links:** [Repo](https://github.com/traveller59/spconv)
- **Popularity:** 2,305 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/traveller59/spconv/issues/33) · [2](https://github.com/traveller59/spconv/issues/399) · [3](https://github.com/traveller59/spconv/issues/340) · [4](https://github.com/traveller59/spconv/issues/53) · [5](https://github.com/traveller59/spconv/issues/563)

### torch-pointcloud (model zoo)

**library** · by Arthur Dujardin (community) · mirrors checkpoints of many models params · memory need unknown · runs on nvidia · licence: per checkpoint (mirrors upstream licences; Sonata, Concerto, Utonia are CC-BY-NC) · released 2026-10 · active

- **What it does:** A pip-installable library and Hub organisation re-publishing PTv3, Sonata, Concerto, Utonia, Point-MAE, Point-BERT, PointNet++, DGCNN, KPConv, 3DETR, CenterPoint and PointPillars checkpoints with a single create_model call.
- **Good at:** Cleaner entry point than juggling each research repo.
- **Weak at:** Brand new, low download counts; kernels still need spconv and FlashAttention for big models.
- **Research note (no link, unverified):** No threads yet; each model card states the upstream licence prominently.
- **Links:** [Hugging Face](https://huggingface.co/torch-pointcloud/ptv3-base.scannet20.pointcept) · [Repo](https://github.com/arthurdjn/pytorch-pointcloud)
- **Popularity:** 36 GitHub stars · 1,132 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/arthurdjn/pytorch-pointcloud/issues/73)

### Uni3D

**neural-model** · by BAAI · tiny to giant (largest about 1B) params · needs about 0.5 GB of memory (estimate) · runs on nvidia · licence: MIT (code); weight card has no licence tag · released 2023-10 · maintained

- **What it does:** Aligns point clouds with images and text using a plain ViT initialised from vision models, giving open-vocabulary 3D recognition.
- **Good at:** Text-to-shape retrieval; scales from small to giant.
- **Weak at:** Giant is too big for 16 GB without care; shape-level not scene-level.
- **What people say:** A GitHub user asked how the Sketchfab-sourced point-cloud dataset was built, specifically what transformation limited it to about 10,000 points.
- **Links:** [Hugging Face](https://huggingface.co/BAAI/Uni3D) · [Repo](https://github.com/baaivision/Uni3D)
- **Discussion:** [1](https://github.com/baaivision/Uni3D/issues/24)
- **Popularity:** 690 GitHub stars · 13 Hugging Face likes · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “We present Uni3D, a unified and scalable 3D pretraining framework for large-scale 3D representation learning, and explore its limits at the scale of one billion parameters.” “Uni3D uses a 2D initialized ViT end-to-end pretrained to align the 3D point cloud features with the image-text aligned features.” [source](https://github.com/baaivision/Uni3D)

### Utonia

**neural-model** · by Pointcept · 137M (small and tiny configs defined but not released) params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: weights CC-BY-NC-4.0; code Apache-2.0 · released 2026-03 · active

- **What it does:** A single self-supervised point-transformer encoder trained across remote sensing, outdoor lidar, indoor RGB-D, object CAD and video-lifted clouds.
- **Good at:** One checkpoint for many sensor types; frozen features feed robot policies and vision-language models.
- **Weak at:** Non-commercial weights; needs spconv and FlashAttention (can disable); card says build tiny/small versions by distilling yourself.
- **What people say:** On GitHub users ask for smaller models and one is trying to deploy PTv3-style models on Jetson Orin where ONNX/TensorRT export fails; the authors said channel counts follow from RoPE needing divisibility by six and that distilled versions may come.
- **Links:** [Hugging Face](https://huggingface.co/Pointcept/Utonia) · [Repo](https://github.com/Pointcept/Utonia) · [Paper](https://arxiv.org/abs/2603.03283)
- **Discussion:** [1](https://github.com/Pointcept/Utonia/issues/12)
- **Popularity:** 796 GitHub stars · 32 Hugging Face likes · licence on record: cc-by-nc-4.0
- **Discussions that name it:** [1](https://github.com/Pointcept/Utonia/issues/7) · [2](https://github.com/Pointcept/Utonia/issues/20) · [3](https://github.com/Pointcept/Utonia/issues/13) · [4](https://github.com/Pointcept/Utonia/issues/14)

### OpenShape / ULIP

**neural-model** · by OpenShape authors; Salesforce (ULIP) · PointBERT backbones aligned to CLIP params · needs about 1 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 (OpenShape code); BSD-3-Clause (ULIP, archived) · released 2023 · stale

- **What it does:** Align 3D shapes with CLIP text and image embeddings for zero-shot 3D classification and text-to-3D retrieval.
- **Good at:** Open-vocabulary 3D search with small PointBERT backbones.
- **Weak at:** Older; ULIP repo archived.
- **Research note (no link, unverified):** Superseded by Uni3D in most comparisons.
- **Links:** [Hugging Face](https://huggingface.co/OpenShape/openshape-pointbert-vitl14-rgb) · [Repo](https://github.com/Colin97/OpenShape_code)
- **Popularity:** 328 GitHub stars · licence on record: Apache-2.0

### Point Transformer (v1)

**neural-model** · by Zhao et al.; qq456cvb port · ~4M to 10M params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT (PyTorch port) · released 2021 · superseded

- **What it does:** Vector self-attention on local point neighbourhoods; the first widely used point transformer.
- **Good at:** Small, permissive, easy to read.
- **Weak at:** Superseded by PTv3 on accuracy and speed.
- **Research note (no link, unverified):** The existing catalogue card for 'Point Transformer' refers to this MIT code, not PTv3.
- **Links:** [Repo](https://github.com/qq456cvb/Point-Transformers)
- **Popularity:** 728 GitHub stars · licence on record: MIT

### PointNet and PointNet++

**neural-model** · by Charles Qi et al. (Stanford); yanx27 PyTorch port · ~1.6M to 3.5M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT (PyTorch port); original repo has a custom licence · released 2017 · stale

- **What it does:** The foundational point-set networks: shared MLPs with max pooling, then hierarchical local grouping.
- **Good at:** Tiny, trains on CPU, useful teaching and baseline models; pretrained checkpoints are mirrored on the Hub.
- **Weak at:** Far behind modern transformers on large scenes.
- **Research note (no link, unverified):** Still the first thing people run on ModelNet40 or S3DIS.
- **Links:** [Repo](https://github.com/yanx27/Pointnet_Pointnet2_pytorch)
- **Popularity:** 4,979 GitHub stars · licence on record: MIT

## Where to watch

- huggingface.co/Pointcept and torch-pointcloud
- github.com/Pointcept
- CVPR/ICCV 3D vision tracks
- r/computervision and r/robotics (Reddit not reachable from this session)
- Autoware Foundation model zoo on the Hub
