# Robot grasp detection (GraspNet, Contact-GraspNet)

*Family: [Robotics, games & simulation](README.md) · 11 entries · maturity: mature · researched 2026-12-02*

Predicts where and how a robot gripper can pick up objects from a depth image or point cloud, as ranked 6-DoF gripper poses.

**Uses:** Bin picking and clutter clearing with a parallel-jaw gripper; Suction or two-finger grasp planning from a depth camera; Task-oriented grasping from a language instruction; Grasp data generation for training policies

## State of play

The field spans small CNNs on single depth images (GG-CNN, GR-ConvNet), point-cloud networks that propose 6-DoF grasps (6-DoF GraspNet, Contact-GraspNet, GraspNet-baseline, AnyGrasp), and newer diffusion generators (NVIDIA GraspGen). Many are under non-commercial or academic-only licences, which limits product use; AnyGrasp ships as a licensed binary. Most training code is old (Python 3.7 TensorFlow or old PyTorch with custom CUDA ops), so installation is the main complaint. A new thread is language-conditioned grasping with VLMs (GraspMolmo).

## What's still missing

No permissively licensed, maintained 6-DoF grasp network with up-to-date dependencies; the best models are non-commercial or licensed binaries.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AnyGrasp SDK](#anygrasp-sdk) | neural-model | ? | ? | nvidia | Closed binary SDK; free licence by application, tied to machine ID | active |
| [GraspGen](#graspgen) | neural-model | 8 GB | ≤16 GB | nvidia | NVIDIA License (non-commercial research use for the code); dataset CC BY 4.0 | active |
| [GraspMolmo](#graspmolmo) | neural-model | 6 GB | ≤16 GB | nvidia, apple | MIT | maintained |
| [6-DoF GraspNet](#6-dof-graspnet) | neural-model | 4 GB | ≤16 GB | nvidia | MIT | stale |
| [Contact-GraspNet](#contact-graspnet) | neural-model | 8 GB | ≤16 GB | nvidia | NVIDIA research licence (see repo License.pdf); a PyTorch port exists | stale |
| [Dex-Net / GQ-CNN](#dex-net--gq-cnn) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | see repo (Berkeley research licence; non-commercial) | stale |
| [GG-CNN and GR-ConvNet](#gg-cnn-and-gr-convnet) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | BSD-3-Clause (GG-CNN); see repo (GR-ConvNet) | stale |
| [GPD (Grasp Pose Detection)](#gpd-grasp-pose-detection) | classical-method | 1 GB | ≤16 GB | cpu, nvidia | BSD-2-Clause | stale |
| [GraspNet-1Billion baseline](#graspnet-1billion-baseline) | neural-model | 6 GB | ≤16 GB | nvidia | Academic or non-profit non-commercial research use only | stale |
| [M2T2 (Multi-Task Masked Transformer)](#m2t2-multi-task-masked-transformer) | neural-model | 6 GB | ≤16 GB | nvidia | NVIDIA licence (see repo) | stale |
| [VGN (Volumetric Grasping Network)](#vgn-volumetric-grasping-network) | neural-model | 2 GB | ≤16 GB | nvidia | BSD-3-Clause | stale |

## Entries

### AnyGrasp SDK

**neural-model** · by SJTU (Hao-Shu Fang, Cewu Lu group) · not published (binary only) params · memory need unknown · runs on nvidia · licence: Closed binary SDK; free licence by application, tied to machine ID · released 2022-11 · active

- **What it does:** A grasp detection library that gives temporally consistent grasps for static and moving objects; released as a licensed binary (the baseline GSNet code is open).
- **Good at:** Real-time grasp detection with tracking of moving objects.
- **Weak at:** Not open weights: you must apply for a machine-locked licence, which breaks Docker workflows.
- **What people say:** Issues complain about not receiving the licence email, the machine ID changing inside Docker and import errors; the authors reply they distribute licences within a couple of days.
- **Links:** [Repo](https://github.com/graspnet/anygrasp_sdk)
- **Discussion:** [1](https://github.com/graspnet/anygrasp_sdk/issues/101) · [2](https://github.com/graspnet/anygrasp_sdk/issues/87)
- **Popularity:** 1,073 GitHub stars
- **Discussions that name it:** [1](https://github.com/graspnet/anygrasp_sdk/issues/60) · [2](https://github.com/graspnet/anygrasp_sdk/issues/23) · [3](https://github.com/graspnet/anygrasp_sdk/issues/19)

### GraspGen

**neural-model** · by NVIDIA · diffusion generator plus discriminator (size not stated) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: NVIDIA License (non-commercial research use for the code); dataset CC BY 4.0 · released 2025-07 · active

- **What it does:** A modular diffusion-based 6-DoF grasp generator that works across gripper types (parallel jaw, suction), partial or full point clouds, single objects and clutter, with a learned grasp discriminator that ranks proposals.
- **Good at:** Multiple gripper embodiments and real-time rates; GraspGenX models and a large public grasp dataset.
- **Weak at:** Non-commercial code licence; new gripper types require URDF and setup work.
- **What people say:** Issues ask how to generate grasps for new objects, how to add a Robotiq 2F-140 gripper description and why proposals prefer the more complete part of an object.
- **Links:** [Hugging Face](https://huggingface.co/adithyamurali/GraspGenModels) · [Repo](https://github.com/NVlabs/GraspGen) · [Home](https://graspgen.github.io/)
- **Discussion:** [1](https://github.com/NVlabs/GraspGen/issues/7) · [2](https://github.com/NVlabs/GraspGen/issues/10) · [3](https://github.com/NVlabs/GraspGen/issues/34)
- **Popularity:** 639 GitHub stars · 7 Hugging Face likes
- **How it works, from the project's page** (picked by a model, not rewritten): “Our proposed framework - GraspGen - consists of a Diffusion-Transformer architecture that enhances grasp generation, paired with an efficient discriminator to score and filter sampled grasps.” [source](https://huggingface.co/adithyamurali/GraspGenModels)
- **Discussions that name it:** [1](https://github.com/NVlabs/GraspGen/issues/35) · [2](https://github.com/NVlabs/GraspGen/issues/16)

### GraspMolmo

**neural-model** · by Allen AI (AI2) · 8B (Molmo-7B-D base) params · needs about 6 GB of memory (estimate) · runs on nvidia, apple · licence: MIT · released 2025-06 · maintained

- **What it does:** A language-conditioned, task-oriented grasping model: given an image and a task such as 'pour me some tea', it points to the right grasp location, which is then matched to the nearest stable grasp.
- **Good at:** Open-vocabulary grasp selection by task, with an open dataset (PRISM).
- **Weak at:** Gives a grasp point, not a full pose; needs a separate grasp generator.
- **Research note (no link, unverified):** No discussion threads found; it is used in research pipelines.
- **Links:** [Hugging Face](https://huggingface.co/allenai/GraspMolmo) · [Paper](https://arxiv.org/abs/2505.13441) · [Home](https://abhaybd.github.io/GraspMolmo/)
- **Family** (as declared on Hugging Face): fine-tuned from [Molmo 7B-D](../vision/small-vision-language-models-image-chat.md#molmo-7b-d)
- **Popularity:** 12 Hugging Face likes · 2,831 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “GraspMolmo is a generalizable open-vocabulary task-oriented grasping (TOG) model for robotic manipulation.” [source](https://huggingface.co/allenai/GraspMolmo)

### 6-DoF GraspNet

**neural-model** · by NVIDIA (Mousavian et al.) · VAE plus evaluator networks (size not stated) params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2020-01 · stale

- **What it does:** Generates 6-DoF grasps for unknown objects from a point cloud using a variational auto-encoder followed by a grasp evaluator and refiner.
- **Good at:** The original learned 6-DoF grasp generator and an MIT-licensed one.
- **Weak at:** Python 2.7 era TensorFlow code, last updated 2024-12; superseded by Contact-GraspNet and GraspGen.
- **Research note (no link, unverified):** Cited mainly as a baseline; no active community threads.
- **Links:** [Repo](https://github.com/NVlabs/6dof-graspnet) · [Paper](https://arxiv.org/abs/1905.10520)
- **Popularity:** 284 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/NVlabs/6dof-graspnet/issues/11) · [2](https://github.com/NVlabs/6dof-graspnet/issues/4) · [3](https://github.com/NVlabs/6dof-graspnet/issues/10) · [4](https://github.com/NVlabs/6dof-graspnet/issues/2) · [5](https://github.com/NVlabs/6dof-graspnet/issues/29)

### Contact-GraspNet

**neural-model** · by NVIDIA (Sundermeyer et al.) · PointNet++ based (size not stated) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: NVIDIA research licence (see repo License.pdf); a PyTorch port exists · released 2021-03 · stale

- **What it does:** Predicts 6-DoF parallel-jaw grasps from a depth point cloud in clutter by regressing grasp contact points and orientations.
- **Good at:** Fast single-pass grasp proposals from one depth view in cluttered scenes; an actively used PyTorch port exists.
- **Weak at:** Original code is Python 3.7 and TensorFlow 2.2; the repo has not been updated since 2024-11; inference wants a GPU with at least 8 GB.
- **What people say:** Issues are about dependency conflicts in the environment, adapting gripper control points and using your own data, and a thread about getting no grasps for some inputs.
- **Links:** [Repo](https://github.com/NVlabs/contact_graspnet) · [Paper](https://arxiv.org/abs/2103.14127) · [Home](https://github.com/elchun/contact_graspnet_pytorch)
- **Discussion:** [1](https://github.com/NVlabs/contact_graspnet/issues/19) · [2](https://github.com/NVlabs/contact_graspnet/issues/22)
- **Popularity:** 556 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Contact-GraspNet can directly predict a 6-DoF grasp distribution from a raw scene point cloud.” [source](https://github.com/NVlabs/contact_graspnet)
- **Discussions that name it:** [1](https://github.com/NVlabs/contact_graspnet/issues/8) · [2](https://github.com/NVlabs/contact_graspnet/issues/31) · [3](https://github.com/NVlabs/contact_graspnet/issues/9)

### Dex-Net / GQ-CNN

**neural-model** · by UC Berkeley AUTOLAB · small CNN params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: see repo (Berkeley research licence; non-commercial) · released 2017-04 · stale

- **What it does:** Grasp Quality CNNs trained on synthetic Dex-Net data to score candidate grasps from depth images; includes ROS integration.
- **Good at:** The historic synthetic-data grasp learning baseline and dataset.
- **Weak at:** Largely unmaintained; superseded by point-cloud and 6-DoF methods.
- **Research note (no link, unverified):** Mostly historical; users move to newer libraries.
- **Links:** [Repo](https://github.com/BerkeleyAutomation/gqcnn)
- **Popularity:** 342 GitHub stars
- **Discussions that name it:** [1](https://github.com/BerkeleyAutomation/gqcnn/issues/85) · [2](https://github.com/BerkeleyAutomation/gqcnn/issues/78) · [3](https://github.com/BerkeleyAutomation/gqcnn/issues/13) · [4](https://github.com/BerkeleyAutomation/gqcnn/issues/55)

### GG-CNN and GR-ConvNet

**neural-model** · by Queensland University of Technology (GG-CNN); Skumra and Kumra (GR-ConvNet) · about 60K (GG-CNN) to about 1.9M (GR-ConvNet) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-3-Clause (GG-CNN); see repo (GR-ConvNet) · released 2018-05 · stale

- **What it does:** Tiny fully-convolutional networks that predict a per-pixel grasp quality, angle and width map from a single depth image for top-down parallel-jaw grasps.
- **Good at:** Real-time grasping on modest hardware and CPU-class budgets for top-down 4-DoF grasps.
- **Weak at:** Only planar, top-down grasps and untouched since 2020-2021.
- **Research note (no link, unverified):** Still used in teaching and low-cost arm projects because they are small and easy to retrain.
- **Links:** [Repo](https://github.com/dougsm/ggcnn) · [Home](https://github.com/skumra/robotic-grasping)
- **Popularity:** 636 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “The GG-CNN is a lightweight, fully-convolutional network which predicts the quality and pose of antipodal grasps at every pixel in an input depth image.” [source](https://github.com/dougsm/ggcnn)
- **Discussions that name it:** [1](https://github.com/dougsm/ggcnn/issues/12) · [2](https://github.com/dougsm/ggcnn/issues/25) · [3](https://github.com/dougsm/ggcnn/issues/8) · [4](https://github.com/dougsm/ggcnn/issues/59) · [5](https://github.com/dougsm/ggcnn/issues/28)

### GPD (Grasp Pose Detection)

**classical-method** · by Northeastern University (Andreas ten Pas) · n/a (sampling plus small classifier) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-2-Clause · released 2017-05 · stale

- **What it does:** Samples many geometric grasp candidates from a point cloud and ranks them with a small CNN classifier.
- **Good at:** Permissively licensed, runs on CPU, widely used with ROS arms.
- **Weak at:** Slower than single-pass networks; last updated 2022.
- **Research note (no link, unverified):** A common starting point when a project needs a BSD-licensed grasp detector.
- **Links:** [Repo](https://github.com/atenpas/gpd)
- **Popularity:** 769 GitHub stars · licence on record: BSD-2-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “GPD consists of two main steps: sampling a large number of grasp candidates, and classifying these candidates as viable grasps or not.” [source](https://github.com/atenpas/gpd)
- **Discussions that name it:** [1](https://github.com/atenpas/gpd/issues/88) · [2](https://github.com/atenpas/gpd/issues/33)

### GraspNet-1Billion baseline

**neural-model** · by SJTU (Hao-Shu Fang, Cewu Lu group) · PointNet++ based (size not stated) params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: Academic or non-profit non-commercial research use only · released 2020-12 · stale

- **What it does:** The baseline network and toolbox for the GraspNet-1Billion dataset: predicts grasp poses from an RGB-D scene point cloud.
- **Good at:** The reference dataset, toolbox and starting code for dense 6-DoF grasp learning.
- **Weak at:** Non-commercial licence, custom CUDA operators and an old PyTorch version.
- **What people say:** The most active threads are about annotating your own dataset and generating the missing meta, grasp labels and dex model files.
- **Links:** [Repo](https://github.com/graspnet/graspnet-baseline) · [Home](https://graspnet.net/)
- **Discussion:** [1](https://github.com/graspnet/graspnet-baseline/issues/33) · [2](https://github.com/graspnet/graspnet-baseline/issues/5)
- **Popularity:** 1,055 GitHub stars
- **Discussions that name it:** [1](https://github.com/graspnet/graspnet-baseline/issues/37) · [2](https://github.com/graspnet/graspnet-baseline/issues/84) · [3](https://github.com/graspnet/graspnet-baseline/issues/64)

### M2T2 (Multi-Task Masked Transformer)

**neural-model** · by NVIDIA · not stated params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: NVIDIA licence (see repo) · released 2023-11 · stale

- **What it does:** A single transformer that predicts 6-DoF grasps and placement poses for objects in a scene from a point cloud.
- **Good at:** One model for picking and placing.
- **Weak at:** Last updated 2024-10.
- **Research note (no link, unverified):** No community threads found.
- **Links:** [Repo](https://github.com/NVlabs/M2T2)
- **Popularity:** 92 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “M2T2 pairs a transformer with a 3D point cloud encoder-decoder to predict contact points and gripper targets for pick and place primitives in complex, cluttered environments.” [source](https://github.com/NVlabs/M2T2)

### VGN (Volumetric Grasping Network)

**neural-model** · by ETH Zurich ASL · small 3D CNN params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: BSD-3-Clause · released 2019-06 · stale

- **What it does:** A 3D convolutional network that predicts grasp quality, orientation and width over a voxel (TSDF) volume for real-time 6-DoF grasp detection in clutter.
- **Good at:** Fast, low-memory grasping with a TSDF fused from a depth camera.
- **Weak at:** Not updated since 2023.
- **Research note (no link, unverified):** Used mainly as a baseline in research.
- **Links:** [Repo](https://github.com/ethz-asl/vgn)
- **Popularity:** 312 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “VGN is a 3D convolutional neural network for real-time 6 DOF grasp pose detection.” “The network accepts a Truncated Signed Distance Function (TSDF) representation of the scene and outputs a volume of the same spatial resolution, where each cell contains the predicted quality, orientation, and width of a grasp executed at the center of the voxel.” [source](https://github.com/ethz-asl/vgn)
- **Discussions that name it:** [1](https://github.com/ethz-asl/vgn/issues/1) · [2](https://github.com/ethz-asl/vgn/issues/34)

## Where to watch

- NVlabs/GraspGen and GraspGenX
- graspnet org
- allenai robotics
- r/robotics
