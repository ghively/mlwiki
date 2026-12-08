# Optical flow and point tracking

*Family: [Vision](README.md) · 10 entries · maturity: mature · researched 2026-12-02*

Estimates per-pixel motion between frames (optical flow) or follows chosen points through a whole video (point tracking).

**Uses:** Video stabilisation and frame interpolation; Motion cues for robotics and driving; Video editing and effects; Tracking points for 3D reconstruction and dynamic-scene analysis

## State of play

RAFT (2020) is still the reference and its descendants (SEA-RAFT, MEMFOF, FlowFormer++, UniMatch) trade accuracy and speed; NeuFlow v2 targets edge boards. Classical OpenCV methods (Farneback, DIS, Lucas-Kanade, TV-L1) remain the CPU default. For point tracking, TAPIR/BootsTAPIR and the newer TAPNext (Apache-2.0, JAX/PyTorch) compete with CoTracker3 (CC BY-NC) and its offline/online modes. Online per-frame tracking, long occlusions and permissive licences are the open areas.

## What's still missing

No permissively licensed point tracker with CoTracker3-level occlusion handling that also runs well on CPU/phone; most online trackers are research code with fragile installs.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [CoTracker3](#cotracker3) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | CC-BY-NC for most of the repo (non-commercial); some included parts MIT/Apache | maintained |
| [MEMFOF](#memfof) | neural-model | 4 GB | ≤16 GB | nvidia | BSD-3-Clause | maintained |
| [OpenCV classical flow (Farneback, DIS, Lucas-Kanade, TV-L1)](#opencv-classical-flow-farneback-dis-lucas-kanade-tv-l1) | classical-method | 1 GB | ≤16 GB | cpu, phone, browser, mcu | Apache-2.0 | active |
| [RAFT](#raft) | neural-model | 2 GB | ≤16 GB | nvidia, cpu, phone | BSD-3-Clause | maintained |
| [SEA-RAFT](#sea-raft) | neural-model | 3 GB | ≤16 GB | nvidia | BSD-3-Clause | maintained |
| [TAPIR / BootsTAPIR](#tapir--bootstapir) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | Apache-2.0 (code and checkpoints) | maintained |
| [TAPNext / TAPNext++](#tapnext--tapnext) | neural-model | 4 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [FlowFormer++](#flowformer) | neural-model | ? | ? | nvidia | no licence file shown on GitHub | stale |
| [NeuFlow v2](#neuflow-v2) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | stale |
| [Perceiver IO optical flow](#perceiver-io-optical-flow) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | stale |

## Entries

### CoTracker3

**neural-model** · by Meta AI · not stated (lightweight transformer) params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: CC-BY-NC for most of the repo (non-commercial); some included parts MIT/Apache · released 2024-10 · maintained

- **What it does:** Tracks any pixel or a grid of points through a video jointly (so occluded points are helped by visible ones); offline and chunked online modes; trained with pseudo-labelling on real video.
- **Good at:** Occlusion-robust tracking of many points at once.
- **Weak at:** Non-commercial; the maintainers' online mode is questioned as not truly online; long-video multi-GPU out-of-memory reports.
- **What people say:** Issue titles: relicensing requests (compare DINOv2), live webcam/stream use, a user arguing it is 'not really an online tracker', and OOM on long videos.
- **Links:** [Hugging Face](https://huggingface.co/facebook/cotracker3) · [Repo](https://github.com/facebookresearch/co-tracker)
- **Discussion:** [1](https://github.com/facebookresearch/co-tracker/issues/31) · [2](https://github.com/facebookresearch/co-tracker/issues/37) · [3](https://github.com/facebookresearch/co-tracker/issues/144) · [4](https://github.com/facebookresearch/co-tracker/issues/51)
- **Popularity:** 5,224 GitHub stars · 32 Hugging Face likes · 35,463 recent downloads · licence on record: cc-by-nc-4.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=37314086)

### MEMFOF

**neural-model** · by Egor Chistov et al. · about 76M params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: BSD-3-Clause · released 2025-06 · maintained

- **What it does:** Memory-efficient optical flow aimed at high resolution; checkpoints on the Hub including KITTI-fine-tuned.
- **Good at:** Full-HD flow within modest VRAM.
- **Weak at:** Sparse documentation outside the model card.
- **Research note (no link, unverified):** Among the most downloaded flow checkpoints on the Hub (about 10k).
- **Links:** [Hugging Face](https://huggingface.co/egorchistov/optical-flow-MEMFOF-Tartan-T-TSKH)
- **Family** (as declared on Hugging Face): fine-tuned from [egorchistov/optical-flow-MEMFOF-Tartan-T](https://huggingface.co/egorchistov/optical-flow-MEMFOF-Tartan-T)
- **Popularity:** 7 Hugging Face likes · 9,748 recent downloads · licence on record: bsd-3-clause

### OpenCV classical flow (Farneback, DIS, Lucas-Kanade, TV-L1)

**classical-method** · by OpenCV · needs about 1 GB of memory (estimate) · runs on cpu, phone, browser, mcu · licence: Apache-2.0 · released 2012 · active

- **What it does:** Dense (Farneback, DIS, TV-L1 in contrib) and sparse (pyramidal Lucas-Kanade) flow with no learned weights.
- **Good at:** Millisecond CPU flow, trivially deployable, deterministic.
- **Weak at:** Large motions, occlusions and textureless regions.
- **Research note (no link, unverified):** Still the default for tracking on embedded systems and in feature trackers.
- **Links:** [Repo](https://github.com/opencv/opencv)
- **Popularity:** 91,819 GitHub stars · licence on record: Apache-2.0

### RAFT

**neural-model** · by Princeton Vision & Learning Lab · about 5M params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu, phone · licence: BSD-3-Clause · released 2020 · maintained

- **What it does:** Recurrent all-pairs field transforms: builds a 4D correlation volume then iteratively refines flow with a GRU; torchvision ships it too.
- **Good at:** The accuracy/size sweet spot; countless ports; available in torchvision.
- **Weak at:** Memory grows quickly with resolution; occluded regions; slower than newer designs.
- **What people say:** Issue titles show recurring themes of GPU memory, minimum input size, high-resolution cost volume, flow at occlusions and training on custom data.
- **Links:** [Repo](https://github.com/princeton-vl/RAFT)
- **Discussion:** [1](https://github.com/princeton-vl/RAFT/issues/57) · [2](https://github.com/princeton-vl/RAFT/issues/181)
- **Popularity:** 4,130 GitHub stars · licence on record: BSD-3-Clause

### SEA-RAFT

**neural-model** · by Princeton Vision & Learning Lab · not stated params · needs about 3 GB of memory (estimate) · runs on nvidia · licence: BSD-3-Clause · released 2024-05 · maintained

- **What it does:** Simpler, faster RAFT: mixture-of-Laplace loss, direct initial flow regression, rigid-motion pre-training (ECCV 2024 oral).
- **Good at:** Claims at least 2.3x faster than prior methods at competitive accuracy; BSD licence; MLX ports on the Hub.
- **Weak at:** Setup pins PyTorch 2.2/CUDA 12.2; weights on Google Drive and HF.
- **What people say:** A GitHub question asks how to read the mixture-of-Laplace loss in Eq. 2, specifically the reparameterization of the mixing weight.
- **Links:** [Hugging Face](https://huggingface.co/mlx-community/SEA-RAFT-Tartan480x640-S-mlx) · [Repo](https://github.com/princeton-vl/SEA-RAFT)
- **Family** (as declared on Hugging Face): fine-tuned from [MemorySlices/Tartan480x640-S](https://huggingface.co/MemorySlices/Tartan480x640-S)
- **Discussion:** [1](https://github.com/princeton-vl/SEA-RAFT/issues/22)
- **Popularity:** 727 GitHub stars · 26 recent downloads · licence on record: bsd-3-clause

### TAPIR / BootsTAPIR

**neural-model** · by Google DeepMind · ResNet18 backbone plus iterative refinement (small) params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 (code and checkpoints) · released 2023 · maintained

- **What it does:** Tracks any point with global matching then local refinement; BootsTAPIR is self-trained on unlabelled video; online causal versions exist and one reaches about 17 fps at 480x480 on an old mobile GPU.
- **Good at:** Permissive licence, JAX and PyTorch weights, online variants.
- **Weak at:** JAX/Haiku version errors and Windows problems; training code not released.
- **What people say:** Issue titles show JAX/Haiku version errors, ONNX export failures on GridSample, running on Windows and PyTorch training requests.
- **Links:** [Repo](https://github.com/google-deepmind/tapnet)
- **Discussion:** [1](https://github.com/google-deepmind/tapnet/issues/49) · [2](https://github.com/google-deepmind/tapnet/issues/90) · [3](https://github.com/google-deepmind/tapnet/issues/80)
- **Popularity:** 2,281 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “TAPIR is a two-stage algorithm which employs two stages: 1) a matching stage, which independently locates a suitable candidate point match for the query point on every other frame, and (2) a refinement stage, which updates both the trajectory and query features based on local correlations.” [source](https://github.com/google-deepmind/tapnet)

### TAPNext / TAPNext++

**neural-model** · by Google DeepMind · TrecViT-B backbone params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025 · active

- **What it does:** Per-frame online point tracker that treats tracking as next-token prediction; TAPNext++ (PyTorch) adds long-term tracking, occlusion handling and re-detection, with 256 and 512 px checkpoints.
- **Good at:** Online causal tracking with permissive licence and PyTorch weights for the ++ version.
- **Weak at:** Training code not released; users report online tracking problems and a 1024-point limit.
- **What people say:** Issue titles: 'TAPNext online tracking problems' (20 comments), a request for training code (18 comments), and the 1024-point limit.
- **Links:** [Repo](https://github.com/google-deepmind/tapnet)
- **Discussion:** [1](https://github.com/google-deepmind/tapnet/issues/143) · [2](https://github.com/google-deepmind/tapnet/issues/141) · [3](https://github.com/google-deepmind/tapnet/issues/147)
- **Popularity:** 2,281 GitHub stars · licence on record: Apache-2.0

### FlowFormer++

**neural-model** · by Xiaoyu Shi et al. · transformer-scale params · memory need unknown · runs on nvidia · licence: no licence file shown on GitHub · released 2023 · stale

- **What it does:** Transformer-based flow with masked cost-volume pre-training.
- **Good at:** Accuracy leader in its time.
- **Weak at:** Heavy; no licence shown; repo quiet.
- **Research note (no link, unverified):** Used as an accuracy reference when comparing against RAFT-class models.
- **Links:** [Repo](https://github.com/XiaoyuShi97/FlowFormerPlusPlus)
- **Popularity:** 205 GitHub stars

### NeuFlow v2

**neural-model** · by Neufield Robotics · small (aimed at edge) params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2024-06 · stale

- **What it does:** Very efficient optical flow network aimed at edge devices (paper: 'Push high-efficiency optical flow to the limit'); mixed, Sintel and Things checkpoints.
- **Good at:** High speed on small GPUs with a permissive licence; ONNX ports on the Hub.
- **Weak at:** Repo last updated late 2024; README gives no parameter or speed numbers.
- **Research note (no link, unverified):** Community ONNX packagings (for example NeuFlowV2-ONNX) exist, showing interest for edge deployment.
- **Links:** [Hugging Face](https://huggingface.co/bukuroo/NeuFlowV2-ONNX) · [Repo](https://github.com/neufieldrobotics/NeuFlow_v2)
- **Popularity:** 224 GitHub stars · licence on record: mit

### Perceiver IO optical flow

**neural-model** · by DeepMind (via Hugging Face transformers) · 41M params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2022 · stale

- **What it does:** General Perceiver IO model applied to flow with no hand-built cost volume; easy to load via transformers.
- **Good at:** Simple Hub-native usage.
- **Weak at:** Slow and less accurate than RAFT-family models.
- **Research note (no link, unverified):** Useful as an API example more than as a production model.
- **Links:** [Hugging Face](https://huggingface.co/deepmind/optical-flow-perceiver)
- **Popularity:** 19 Hugging Face likes · 722 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Given two images of the same scene (e.g. two consecutive frames of a video), the task is to estimate the 2D displacement for each pixel in the first image.” “You can use the raw model for predicting optical flow between a pair of images.” [source](https://huggingface.co/deepmind/optical-flow-perceiver)

## Where to watch

- princeton-vl
- google-deepmind/tapnet
- facebookresearch/co-tracker
- r/computervision
- mlx-community conversions on the Hub
