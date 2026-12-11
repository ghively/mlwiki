# Lab animal pose and behaviour tracking

*Family: [Science, bio & medical](README.md) · 15 entries · maturity: mature · researched 2026-12-02*

Track body parts of animals in video (markerless pose estimation) and turn the keypoint trajectories into behaviour labels.

**Uses:** mouse and rat gait and reaching analysis; multi-animal tracking in social experiments; 3D pose triangulation from several cameras; unsupervised discovery of behaviour syllables; supervised classifiers for specific behaviours (grooming, attack)

## State of play

DeepLabCut, SLEAP and Lightning Pose form the open core of pose estimation; all train on a few hundred labelled frames and run on a single consumer GPU. DeepLabCut moved to a PyTorch backend (v3) and ships SuperAnimal pretrained models through its Model Zoo; SLEAP is adding a PyTorch rewrite (sleap-nn); Lightning Pose focuses on semi-supervised training and temporal consistency. MMPose and Ultralytics YOLO-pose are general options. On top of keypoints, unsupervised tools (Keypoint-MoSeq, B-SOiD, VAME) and supervised ones (SimBA random forests, DeepEthogram) produce behaviour labels. Open problems are identity switches in multi-animal tracking, cross-lab generalisation and the move from TensorFlow to PyTorch.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Anipose](#anipose) | library | 1 GB | ≤16 GB | cpu | BSD-2-Clause | maintained |
| [DeepEthogram](#deepethogram) | neural-model | 6 GB | ≤16 GB | nvidia | see repo (no SPDX shown) | maintained |
| [DeepLabCut](#deeplabcut) | neural-model | 4 GB | ≤16 GB | nvidia, cpu, apple | LGPL-3.0 | active |
| [DeepLabCut Model Zoo (SuperAnimal)](#deeplabcut-model-zoo-superanimal) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | 'other' on the model cards (check the DLC licence) | maintained |
| [DeepLabCut-live](#deeplabcut-live) | library | 2 GB | ≤16 GB | nvidia, cpu, apple | see repo (no SPDX shown) | maintained |
| [Facemap](#facemap) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | GPL-3.0 | maintained |
| [Keypoint-MoSeq](#keypoint-moseq) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | see repo (no SPDX shown) | active |
| [Lightning Pose](#lightning-pose) | neural-model | 4 GB | ≤16 GB | nvidia | MIT | active |
| [OpenCV background subtraction and centroid tracking](#opencv-background-subtraction-and-centroid-tracking) | classical-method | 0.1 GB | ≤16 GB | cpu, mcu, phone, browser | Apache-2.0 | active |
| [SimBA (Simple Behavioral Analysis)](#simba-simple-behavioral-analysis) | tool-app | 2 GB | ≤16 GB | cpu, nvidia | see repo (no SPDX shown) | active |
| [SLEAP](#sleap) | neural-model | 4 GB | ≤16 GB | nvidia, cpu, apple | BSD-3-Clause-Clear | maintained |
| [sleap-nn](#sleap-nn) | library | 4 GB | ≤16 GB | nvidia, cpu, apple | GPL-3.0 | active |
| [Ultralytics YOLO pose](#ultralytics-yolo-pose) | library | 1 GB | ≤16 GB | nvidia, cpu, apple, phone, npu | AGPL-3.0 (commercial licence sold separately) | active |
| [B-SOiD](#b-soid) | classical-method | 2 GB | ≤16 GB | cpu | GPL-3.0 | stale |
| [MMPose](#mmpose) | library | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | stale |

## Entries

### Anipose

**library** · by Karashchuk, Brunton and collaborators · n/a (geometry, optional filters) params · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-2-Clause · released 2019-01 · maintained

- **What it does:** Calibrates cameras and triangulates 2D keypoints from DLC or SLEAP into robust 3D poses, with filtering and constraints.
- **Good at:** Classical multi-view geometry plus filtering; CPU only.
- **Weak at:** Needs calibration boards and synchronised cameras.
- **What people say:** Lightning Pose users ask for tighter integration with it.
- **Links:** [Repo](https://github.com/lambdaloop/anipose)
- **Discussion:** [1](https://github.com/paninski-lab/lightning-pose/issues/223)
- **Popularity:** 476 GitHub stars · licence on record: BSD-2-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “Anipose is an open-source toolkit for robust, markerless 3D pose estimation of animal behavior from multiple camera views.” “It leverages the machine learning toolbox DeepLabCut to track keypoints in 2D, then triangulates across camera views to estimate 3D pose.” [source](https://github.com/lambdaloop/anipose)
- **Discussions that name it:** [1](https://github.com/lambdaloop/anipose/issues/48) · [2](https://github.com/lambdaloop/anipose/issues/17) · [3](https://github.com/lambdaloop/anipose/issues/111) · [4](https://github.com/lambdaloop/anipose/issues/41) · [5](https://github.com/lambdaloop/anipose/issues/7)

### DeepEthogram

**neural-model** · by Bohnslav et al. · ResNet-based flow and feature extractors params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: see repo (no SPDX shown) · released 2020-08 · maintained

- **What it does:** Classifies behaviours (actions) directly from raw video frames without first extracting keypoints, using optical flow and CNN features.
- **Good at:** Works when pose keypoints are hard to get; GUI for labelling.
- **Weak at:** Needs a decent GPU; less interpretable than keypoint approaches.
- **What people say:** Users report training errors, including image-loading failures during Flow Generator training, an assertion error in feature extractor training, and a GUI that would not open on macOS. Others ask how accurate its predictions are compared with a human coder.
- **Links:** [Repo](https://github.com/jbohnslav/deepethogram)
- **Discussion:** [1](https://github.com/jbohnslav/deepethogram/issues/34) · [2](https://github.com/jbohnslav/deepethogram/issues/31) · [3](https://github.com/jbohnslav/deepethogram/issues/32) · [4](https://github.com/jbohnslav/deepethogram/issues/67) · [5](https://github.com/jbohnslav/deepethogram/issues/45) · [6](https://github.com/jbohnslav/deepethogram/issues/1)
- **Popularity:** 134 GitHub stars

### DeepLabCut

**neural-model** · by Mathis Lab (EPFL) and community · backbone-dependent (ResNet, HRNet, DLCRNet; 10M to 60M) params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: LGPL-3.0 · released 2018-03 · active

- **What it does:** The most widely used markerless pose-estimation toolbox: label frames in a GUI, train a network, then analyse videos; v3 uses PyTorch and includes multi-animal tracking and SuperAnimal pretrained models.
- **Good at:** Large community and documentation; works for any species and body part; GUI workflow for non-programmers.
- **Weak at:** Multi-animal tracklet assembly can be fragile; video inference speed complaints in the new PyTorch backend; GPU setup trouble.
- **What people say:** Long threads cover tracklet assembly returning NaNs, a 3090 not starting training, and a report that DLC 3.0 analysed a 2-hour 60 fps video at only about 7 fps with low GPU utilisation, after which maintainers promised to look into it.
- **Links:** [Repo](https://github.com/DeepLabCut/DeepLabCut) · [Home](https://www.deeplabcut.org)
- **Discussion:** [1](https://github.com/DeepLabCut/DeepLabCut/issues/2639) · [2](https://github.com/DeepLabCut/DeepLabCut/issues/949)
- **Popularity:** 5,855 GitHub stars · licence on record: LGPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=28109760)

### DeepLabCut Model Zoo (SuperAnimal)

**neural-model** · by Mathis Lab (EPFL) · ResNet-50 to HRNet class params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: 'other' on the model cards (check the DLC licence) · released 2022-11 · maintained

- **What it does:** Pretrained pose models for common cases (top-view mouse, primate face, macaque body, horse side view, cheetah, human) that need no labelling or only light fine-tuning.
- **Good at:** Zero-label start on common species and views; Hub hosting.
- **Weak at:** Training data often not released; limited to the covered species and views.
- **What people say:** A Lightning Pose user asked for a pretrained TopViewMouse model because the DLC Model Zoo had one; the Lightning Pose team replied that they offered none and the labelled dataset was not yet public.
- **Links:** [Hugging Face](https://huggingface.co/mwmathis/DeepLabCutModelZoo-primate_face)
- **Discussion:** [1](https://github.com/paninski-lab/lightning-pose/issues/158)
- **Popularity:** 1 Hugging Face likes · licence on record: other

### DeepLabCut-live

**library** · by Mathis Lab (EPFL) · same as DLC models (exported) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: see repo (no SPDX shown) · released 2020-03 · maintained

- **What it does:** SDK for running trained DLC models on a live camera stream for closed-loop experiments.
- **Good at:** Low-latency inference inside experiment control code.
- **Weak at:** Needs exported models; GPU recommended.
- **Links:** [Repo](https://github.com/DeepLabCut/DeepLabCut-live)
- **Popularity:** 242 GitHub stars
- **Discussions that name it:** [1](https://github.com/DeepLabCut/DeepLabCut-live/pull/121) · [2](https://github.com/DeepLabCut/DeepLabCut-live/pull/157) · [3](https://github.com/DeepLabCut/DeepLabCut-live/pull/1) · [4](https://github.com/DeepLabCut/DeepLabCut-live/pull/72)

### Facemap

**neural-model** · by Pachitariu and Stringer labs (HHMI Janelia) · small pose network params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: GPL-3.0 · released 2016-09 · maintained

- **What it does:** Tracks mouse orofacial movements (whiskers, nose, pupil) and relates them to neural activity; includes SVD of face motion and a keypoint tracker.
- **Good at:** Face-specific pretrained tracker plus motion-SVD, a classic method for neuroscience video.
- **Weak at:** Mouse face focus; GPL licence.
- **Links:** [Repo](https://github.com/MouseLand/facemap)
- **Popularity:** 205 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Facemap is a framework for predicting neural activity from mouse orofacial movements.” “Facemap: a framework for modeling neural activity based on orofacial tracking.” [source](https://github.com/MouseLand/facemap)
- **Discussions that name it:** [1](https://github.com/MouseLand/facemap/issues/47) · [2](https://github.com/MouseLand/facemap/issues/127) · [3](https://github.com/MouseLand/facemap/issues/93) · [4](https://github.com/MouseLand/facemap/issues/60) · [5](https://github.com/MouseLand/facemap/issues/46)

### Keypoint-MoSeq

**neural-model** · by Datta Lab (Harvard) · n/a (probabilistic model) params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: see repo (no SPDX shown) · released 2022-11 · active

- **What it does:** Unsupervised segmentation of keypoint trajectories into recurring behaviour syllables using a switching linear dynamical model.
- **Good at:** Finds behaviour structure without labels; works with DLC, SLEAP and other keypoints.
- **Weak at:** Hyperparameters matter; interpretation of syllables is manual.
- **What people say:** Users report errors across the pipeline: downsampling that breaks calibration, plotting functions that fail in group comparisons, and loading DeepLabCut data through load_keypoints or format_data.
- **Links:** [Repo](https://github.com/dattalab/keypoint-moseq)
- **Discussion:** [1](https://github.com/dattalab/keypoint-moseq/issues/153) · [2](https://github.com/dattalab/keypoint-moseq/issues/140) · [3](https://github.com/dattalab/keypoint-moseq/issues/122) · [4](https://github.com/dattalab/keypoint-moseq/issues/128) · [5](https://github.com/dattalab/keypoint-moseq/issues/25)
- **Popularity:** 117 GitHub stars
- **Discussions that name it:** [1](https://github.com/dattalab/keypoint-moseq/issues/149)

### Lightning Pose

**neural-model** · by Paninski Lab (Columbia) and Cunningham Lab · ResNet/ViT backbones (10M to 90M) params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2021-05 · active

- **What it does:** Pose-estimation package that trains with unlabelled video frames (semi-supervised) and temporal and pose-plausibility constraints, with ensembling for uncertainty; built on PyTorch Lightning.
- **Good at:** Fast training; fewer labels needed; stable trajectories.
- **Weak at:** Provides no pretrained models; single-animal focus; Windows support has been a question.
- **What people say:** A user coming from DLC said they were impressed by training speed but found there were no pretrained models; threads also ask about multiple non-fused camera views, Windows compatibility and integration with Anipose.
- **Links:** [Repo](https://github.com/paninski-lab/lightning-pose)
- **Discussion:** [1](https://github.com/paninski-lab/lightning-pose/issues/158) · [2](https://github.com/paninski-lab/lightning-pose/issues/120)
- **Popularity:** 323 GitHub stars · licence on record: MIT

### OpenCV background subtraction and centroid tracking

**classical-method** · by OpenCV community · needs about 0.1 GB of memory (estimate) · runs on cpu, mcu, phone, browser · licence: Apache-2.0 · released 2000 · active

- **What it does:** Classic computer vision: subtract the empty arena, threshold and track the largest blob. Enough for position, speed and time-in-zone in many open-field assays.
- **Good at:** Runs on anything; no training; explainable.
- **Weak at:** No body parts; fails with several touching animals or changing light.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://docs.opencv.org/3.3.1/d1/dc5/tutorial_background_subtraction.html)

### SimBA (Simple Behavioral Analysis)

**tool-app** · by Golden Lab (University of Washington) and community · n/a (random forest classifiers) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: see repo (no SPDX shown) · released 2019-09 · active

- **What it does:** GUI pipeline to build supervised behaviour classifiers (random forests on pose features) for things like attacks or grooming in social mouse videos.
- **Good at:** Non-coder workflow; trains on CPU; transparent classifiers.
- **Weak at:** Needs labelled behaviours for each project; classifier quality depends on pose quality.
- **Links:** [Repo](https://github.com/sgoldenlab/simba)
- **Popularity:** 386 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “SimBA is a toolkit for creating supervised machine-learning classifiers of animal social and non-social behavior from pose-estimation data, without requiring a programming background.” [source](https://github.com/sgoldenlab/simba)
- **Discussions that name it:** [1](https://github.com/sgoldenlab/simba/issues/453) · [2](https://github.com/sgoldenlab/simba/issues/298)

### SLEAP

**neural-model** · by Talmo Lab (Salk Institute) and Princeton · small U-Net and ResNet-based models params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: BSD-3-Clause-Clear · released 2019-03 · maintained

- **What it does:** Multi-animal pose tracking with an interactive GUI that trains top-down or bottom-up models quickly with active-learning style correction.
- **Good at:** Multi-animal tracking and identity; fast iterate-correct-retrain loop; good GUI.
- **Weak at:** TensorFlow-era install pain with new GPUs; project transitioning to a PyTorch backend.
- **What people say:** Popular issues include new RTX 30-series GPUs not working with the old TensorFlow, Colab notebooks breaking, and conflicts when loading new skeletons.
- **Links:** [Repo](https://github.com/talmolab/sleap)
- **Discussion:** [1](https://github.com/talmolab/sleap/issues/454) · [2](https://github.com/talmolab/sleap/issues/2479)
- **Popularity:** 626 GitHub stars · licence on record: BSD-3-Clause-Clear
- **How it works, from the project's page** (picked by a model, not rewritten): “SLEAP is an open-source deep-learning based framework for multi-animal pose tracking (Pereira et al., Nature Methods, 2022).” [source](https://github.com/talmolab/sleap)

### sleap-nn

**library** · by Talmo Lab (Salk Institute) · same model families as SLEAP params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: GPL-3.0 · released 2023-06 · active

- **What it does:** PyTorch neural-network backend for training and inference of SLEAP-style pose models, replacing the TensorFlow stack.
- **Good at:** Modern PyTorch environment; actively developed.
- **Weak at:** Newer and fewer users; GPL-3.0 differs from SLEAP's BSD licence.
- **Links:** [Repo](https://github.com/talmolab/sleap-nn)
- **Popularity:** 22 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Neural network backend for training and inference for animal pose estimation.” “This is the deep learning engine that powers SLEAP (Social LEAP Estimates Animal Poses), providing neural network architectures for multi-instance animal pose estimation and tracking.” “Built on PyTorch, SLEAP-NN offers an end-to-end training workflow, supporting multiple model types (Single Instance, Top-Down, Bottom-Up, Multi-Class), and seamless integration with SLEAP's GUI and command-line tools.” [source](https://github.com/talmolab/sleap-nn)
- **Discussions that name it:** [1](https://github.com/talmolab/sleap-nn/pull/97) · [2](https://github.com/talmolab/sleap-nn/pull/17) · [3](https://github.com/talmolab/sleap-nn/pull/36) · [4](https://github.com/talmolab/sleap-nn/pull/40) · [5](https://github.com/talmolab/sleap-nn/pull/45)

### Ultralytics YOLO pose

**library** · by Ultralytics · from about 3M (nano) up params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu, apple, phone, npu · licence: AGPL-3.0 (commercial licence sold separately) · released 2022-09 · active

- **What it does:** YOLO family with a pose head; labs sometimes train it on custom animal keypoints for fast real-time tracking.
- **Good at:** Very fast training and inference; exports to edge devices; easy CLI.
- **Weak at:** AGPL licence obligations; not built for lab-specific analysis.
- **Links:** [Repo](https://github.com/ultralytics/ultralytics)
- **Popularity:** 63,976 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44462022) · [2](https://news.ycombinator.com/item?id=41655111)

### B-SOiD

**classical-method** · by Yttri Lab (Carnegie Mellon) · n/a (clustering plus random forest) params · needs about 2 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2019-07 · stale

- **What it does:** Open-source pipeline that clusters pose features (UMAP plus clustering) into behaviour groups and trains a classifier to label new data from DeepLabCut output.
- **Good at:** Interpretable clustering; CPU only.
- **Weak at:** Repo not updated since early 2024; a successor project (A-SOiD) is a newer route.
- **Links:** [Repo](https://github.com/YttriLab/B-SOiD)
- **Popularity:** 218 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/YttriLab/B-SOID/issues/70) · [2](https://github.com/YttriLab/B-SOID/issues/19) · [3](https://github.com/YttriLab/B-SOID/issues/2) · [4](https://github.com/YttriLab/B-SOID/issues/42) · [5](https://github.com/YttriLab/B-SOID/issues/11)

### MMPose

**library** · by OpenMMLab · RTMPose and other models, from about 3M up params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2020-07 · stale

- **What it does:** General pose-estimation toolbox with many models including real-time RTMPose; used for animals through animal datasets.
- **Good at:** Fast real-time models; large model catalogue; Apache licence.
- **Weak at:** Last push in 2025-08; not designed around lab workflows; more setup for custom keypoints.
- **What people say:** One commenter shared a demo video produced with MMPose.
- **Links:** [Repo](https://github.com/open-mmlab/mmpose)
- **Discussion:** [1](https://news.ycombinator.com/item?id=24716357)
- **Popularity:** 8,106 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “MMPose is an open-source toolbox for pose estimation based on PyTorch.” [source](https://github.com/open-mmlab/mmpose)
- **When to use it, from the project's page** (picked by a model, not rewritten): “We support a wide spectrum of mainstream pose analysis tasks in current research community, including 2d multi-person human pose estimation, 2d hand pose estimation, 2d face landmark detection, 133 keypoint whole-body human pose estimation, 3d human mesh recovery, fashion landmark detection and animal pose estimation.” [source](https://github.com/open-mmlab/mmpose)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=35226619) · [2](https://news.ycombinator.com/item?id=27518107) · [3](https://news.ycombinator.com/item?id=24684912)

## Where to watch

- github.com/DeepLabCut
- forum.image.sc (deeplabcut, sleap tags)
- github.com/paninski-lab
- github.com/talmolab
- r/neuroscience
