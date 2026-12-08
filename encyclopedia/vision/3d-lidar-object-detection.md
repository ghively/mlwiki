# 3D lidar object detection

*Family: [Vision](README.md) · 9 entries · maturity: mature · researched 2026-12-02*

Finds and classifies objects such as cars, pedestrians and cyclists as oriented 3D boxes from a LiDAR point cloud.

**Uses:** Autonomous driving perception; Robot and AMR obstacle detection; Roadside and infrastructure monitoring; Research on point-cloud detectors

## State of play

OpenPCDet is the main open toolbox (PointPillars, SECOND, PV-RCNN, CenterPoint, VoxelNeXt, DSVT, TransFusion-L, BEVFusion), with MMDetection3D as the second big framework (largely stalled since mid-2024). PointPillars remains the workhorse for embedded deployment because it needs no 3D sparse convolutions and exports to TensorRT; CenterPoint is the common anchor-free upgrade and runs inside Autoware. The big public pretrained checkpoints are trained on KITTI, nuScenes and Waymo, whose data licences are non-commercial or restricted, so shipping them is hard. Install pain (spconv, CUDA arch mismatch) and custom-dataset training dominate user complaints.

## What's still missing

Open pretrained checkpoints trained on commercially clean data are scarce (nuScenes, KITTI and Waymo are non-commercial or restricted); modern LiDAR foundation models are mostly research code; mobile/embedded paths beyond TensorRT are thin.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Autoware lidar_centerpoint](#autoware-lidar_centerpoint) | library | 4 GB | ≤16 GB | nvidia | Apache-2.0 for Autoware code; nuScenes training data is CC BY-NC-SA 4.0 (non-commercial) | active |
| [NVIDIA Lidar_AI_Solution (CUDA-PointPillars, CUDA-BEVFusion)](#nvidia-lidar_ai_solution-cuda-pointpillars-cuda-bevfusion) | library | 4 GB | ≤16 GB | nvidia | NVIDIA custom (GitHub shows NOASSERTION; read LICENSE) | active |
| [Open3D-ML](#open3d-ml) | library | 4 GB | ≤16 GB | nvidia, cpu | MIT-style (GitHub shows NOASSERTION; read LICENSE) | maintained |
| [OpenPCDet](#openpcdet) | library | 4 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [PointPillars (PyTorch implementations)](#pointpillars-pytorch-implementations) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | MIT (zhulf0804 implementation) | maintained |
| [CenterPoint](#centerpoint) | neural-model | 4 GB | ≤16 GB | nvidia | MIT | stale |
| [MMDetection3D](#mmdetection3d) | library | 4 GB | ≤16 GB | nvidia | Apache-2.0 | stale |
| [SECOND (second.pytorch)](#second-secondpytorch) | neural-model | 2 GB | ≤16 GB | nvidia | MIT | superseded |
| [VoxelNeXt](#voxelnext) | neural-model | 4 GB | ≤16 GB | nvidia | Apache-2.0 | stale |

## Entries

### Autoware lidar_centerpoint

**library** · by Autoware Foundation (TIER IV) · base and tiny variants (ONNX encoder plus backbone/head) params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 for Autoware code; nuScenes training data is CC BY-NC-SA 4.0 (non-commercial) · released 2022 · active

- **What it does:** ROS 2 node that runs CenterPoint (PointPillars-based) through TensorRT on a PointCloud2 stream, with base, tiny, sigma and short-range variants downloaded as ONNX models.
- **Good at:** Production-style TensorRT inference inside a full open self-driving stack.
- **Weak at:** Tied to Autoware/ROS 2; the existence_probability field is a confidence not a probability; model weights trained partly on non-commercial or internal data.
- **Research note (no link, unverified):** The most visible open example of a deployed LiDAR detector in a real autonomy stack; ONNX bundles are pinned to versioned HF tags.
- **Links:** [Hugging Face](https://huggingface.co/AutowareFoundation/lidar_centerpoint) · [Repo](https://github.com/autowarefoundation/autoware_universe)
- **Popularity:** 1,835 GitHub stars · 3 Hugging Face likes · 3,049 recent downloads · licence on record: apache-2.0

### NVIDIA Lidar_AI_Solution (CUDA-PointPillars, CUDA-BEVFusion)

**library** · by NVIDIA AI-IOT · needs about 4 GB of memory (estimate) · runs on nvidia · licence: NVIDIA custom (GitHub shows NOASSERTION; read LICENSE) · released 2023 · active

- **What it does:** Reference TensorRT/CUDA implementations for LiDAR pipelines including PointPillars and BEVFusion for Jetson and desktop GPUs.
- **Good at:** Highly optimised GPU inference code for Orin-class boards.
- **Weak at:** NVIDIA only and custom licence; deployment code more than training.
- **Research note (no link, unverified):** Standard starting point for people who need PointPillars at real-time speed on Jetson.
- **Links:** [Repo](https://github.com/NVIDIA-AI-IOT/Lidar_AI_Solution)
- **Popularity:** 1,921 GitHub stars

### Open3D-ML

**library** · by Intel / Open3D · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT-style (GitHub shows NOASSERTION; read LICENSE) · released 2020 · maintained

- **What it does:** Open3D extension with PyTorch and TensorFlow pipelines for 3D semantic segmentation and object detection (including PointPillars).
- **Good at:** Convenient Open3D integration with viewers and datasets.
- **Weak at:** Fewer detectors and less active than OpenPCDet.
- **Research note (no link, unverified):** Used when people already work in Open3D rather than as the leading detector toolbox.
- **Links:** [Repo](https://github.com/isl-org/Open3D-ML)
- **Popularity:** 2,369 GitHub stars
- **When to use it, from the project's page** (picked by a model, not rewritten): “You can use script for both semantic segmentation and object detection.” [source](https://github.com/isl-org/Open3D-ML)

### OpenPCDet

**library** · by OpenMMLab / OpenPCDet team · n/a (many detectors) params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2020 · maintained

- **What it does:** Toolbox of LiDAR 3D detectors (PointRCNN, Part-A2, PV-RCNN, Voxel R-CNN, PointPillar, SECOND, CenterPoint, VoxelNeXt, DSVT, TransFusion-L, BEVFusion) with KITTI, Waymo, nuScenes, ONCE and Argoverse2 recipes and a custom-dataset tutorial.
- **Good at:** Largest set of detectors in one consistent codebase; spconv 2.x installs by pip.
- **Weak at:** Waymo pretrained models cannot be distributed; custom-data adaptation and CUDA arch errors are common; last changelog mid-2023 with commits into late 2025.
- **What people say:** Issue titles: low accuracy when training on Waymo, endless 'own dataset' threads, 'no kernel image is available' CUDA errors, Windows install failures, ONNX export questions.
- **Links:** [Repo](https://github.com/open-mmlab/OpenPCDet)
- **Discussion:** [1](https://github.com/open-mmlab/OpenPCDet/issues/370) · [2](https://github.com/open-mmlab/OpenPCDet/issues/253) · [3](https://github.com/open-mmlab/OpenPCDet/issues/72) · [4](https://github.com/open-mmlab/OpenPCDet/issues/228)
- **Popularity:** 5,781 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49703194)

### PointPillars (PyTorch implementations)

**neural-model** · by community (for example zhulf0804); original paper by Lang et al. · about 5M params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT (zhulf0804 implementation) · released 2019 · maintained

- **What it does:** Encodes the point cloud as vertical pillars on a 2D grid and runs a 2D CNN detection head, giving fast bird's-eye-view 3D boxes.
- **Good at:** Small and fast; easy to deploy with TensorRT; the usual embedded baseline.
- **Weak at:** Lower accuracy than point/voxel two-stage methods, especially for small or far objects.
- **What people say:** Practitioners report build and import trouble, including a voxel_op DLL load failure on Windows and a missing ops.voxel_op module after setup. One found it easy to confirm the operation and called it great, but measured only about 1.5 fps with time.time, far below the paper's claimed speed.
- **Links:** [Hugging Face](https://huggingface.co/torch-pointcloud/pointpillars.kitti.openpcdet) · [Repo](https://github.com/zhulf0804/PointPillars)
- **Discussion:** [1](https://github.com/zhulf0804/PointPillars/issues/10) · [2](https://github.com/zhulf0804/PointPillars/issues/4) · [3](https://github.com/zhulf0804/PointPillars/issues/19) · [4](https://github.com/zhulf0804/PointPillars/issues/68)
- **Popularity:** 918 GitHub stars · 1,208 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “A PointPillars 3D object detection model (pillar encoder with a 2D backbone).” [source](https://huggingface.co/torch-pointcloud/pointpillars.kitti.openpcdet)

### CenterPoint

**neural-model** · by Tianwei Yin et al. (UT Austin) · about 8-20M depending on backbone params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2020 · stale

- **What it does:** Anchor-free detector that finds object centres in a BEV heatmap and regresses box size and velocity; nuScenes and Waymo tracking friendly.
- **Good at:** Strong accuracy and simple tracking by centre-matching; widely used.
- **Weak at:** Original repo last updated 2024-05; setup is old.
- **Research note (no link, unverified):** Mostly used today through OpenPCDet or Autoware rather than the original repository.
- **Links:** [Repo](https://github.com/tianweiy/CenterPoint)
- **Popularity:** 2,217 GitHub stars · licence on record: MIT

### MMDetection3D

**library** · by OpenMMLab · needs about 4 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2020 · stale

- **What it does:** OpenMMLab's platform for 3D detection including PointPillars, SECOND, CenterPoint, PV-RCNN and multi-modal models, with config-driven training.
- **Good at:** Many models, a plugin ecosystem and the torch-pointcloud checkpoint zoo on the Hub.
- **Weak at:** Last push mid-2024; the mmcv/mmengine dependency stack is brittle.
- **Research note (no link, unverified):** Third-party checkpoints (torch-pointcloud on the Hub) are still downloaded, but new work mostly uses OpenPCDet.
- **Links:** [Hugging Face](https://huggingface.co/torch-pointcloud/pointpillars.kitti.mmdet3d) · [Repo](https://github.com/open-mmlab/mmdetection3d)
- **Popularity:** 6,588 GitHub stars · 918 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “A PointPillars 3D object detection model (pillar encoder with a 2D backbone).” [source](https://huggingface.co/torch-pointcloud/pointpillars.kitti.mmdet3d)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49703194)

### SECOND (second.pytorch)

**neural-model** · by Yan Yan (traveller59) · about 5M params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2018 · superseded

- **What it does:** Sparse-convolution voxel detector that made 3D convolutions fast enough for real use; the origin of spconv.
- **Good at:** Historical baseline, small.
- **Weak at:** Repo last updated 2022; OpenPCDet's reimplementation is more maintained.
- **Research note (no link, unverified):** Cited mostly as history; spconv lives on in newer codebases.
- **Links:** [Repo](https://github.com/traveller59/second.pytorch)
- **Popularity:** 1,777 GitHub stars · licence on record: MIT

### VoxelNeXt

**neural-model** · by JIA-Lab / CUHK · sparse backbone (small) params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2023 · stale

- **What it does:** Fully sparse detector that predicts boxes directly from voxel features, avoiding dense BEV maps and anchors; good for long range.
- **Good at:** Efficient on long-range scans; integrated in OpenPCDet.
- **Weak at:** Requires spconv; repo stagnant since 2023.
- **Research note (no link, unverified):** Usually run via OpenPCDet; the Hub has an OpenPCDet checkpoint for nuScenes.
- **Links:** [Hugging Face](https://huggingface.co/torch-pointcloud/voxelnext.nuscenes.openpcdet) · [Repo](https://github.com/dvlab-research/VoxelNeXt)
- **Popularity:** 884 GitHub stars · 1,069 recent downloads · licence on record: apache-2.0

## Where to watch

- open-mmlab/OpenPCDet
- autowarefoundation
- NVIDIA-AI-IOT
- torch-pointcloud on the Hub
- r/robotics and r/SelfDrivingCars
- nuScenes, Waymo and Argoverse2 leaderboards (new model names only)
