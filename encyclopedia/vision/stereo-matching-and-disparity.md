# Stereo matching and disparity

*Family: [Vision](README.md) · 10 entries · maturity: moving-fast · researched 2026-12-02*

Turns a rectified left/right camera pair into a per-pixel disparity (and so metric depth) map by matching points between the two views.

**Uses:** Robot and drone depth from a stereo rig; Depth for RealSense/ZED-style IR or RGB stereo pairs; Dense depth for 3D scanning and mapping; Driver-assist and AMR obstacle sensing on Jetson-class boards

## State of play

Classical semi-global matching (OpenCV StereoSGBM, libSGM on CUDA) is still the default on cheap hardware because it is fast, predictable and needs no weights. Learned iterative matchers (RAFT-Stereo, IGEV, CREStereo) took over accuracy a few years ago, and NVIDIA's FoundationStereo (2025) is the current open zero-shot reference, with a smaller ViT-small checkpoint and a TensorRT path. NVIDIA ESS ships inside Isaac ROS as the production-oriented learned option for Jetson and desktop GPUs. Deployment, not accuracy, is the pain point: ONNX/TensorRT export, flash-attention dependencies and memory at high resolution come up constantly in issue trackers. Licences are mixed, with several of the strongest checkpoints non-commercial or under NVIDIA custom terms.

## What's still missing

No small, permissively licensed, fully open learned stereo model matches FoundationStereo; the best checkpoints are non-commercial or under NVIDIA custom terms. Good ONNX/CoreML/browser builds of modern stereo models are mostly community ports. StereoCrafter-type tools generate stereo video from mono and are a different task.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [C-FoundationStereo (small, commercial-use checkpoint)](#c-foundationstereo-small-commercial-use-checkpoint) | neural-model | 1.1 GB | ≤16 GB | nvidia | other (NVIDIA model licence; HF tag 'other') - published as the commercial-use option | active |
| [FoundationStereo](#foundationstereo) | neural-model | ? | ? | nvidia | NVIDIA custom source-code licence (GitHub shows NOASSERTION; read LICENSE) - research use; a separate NVIDIA-TAO checkpoint is offered for commercial use | active |
| [IGEV-Stereo / IGEV++](#igev-stereo--igev) | neural-model | 2 GB | ≤16 GB | nvidia | MIT | maintained |
| [libSGM](#libsgm) | library | 1 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [NVIDIA ESS (isaac_ros_dnn_stereo_depth)](#nvidia-ess-isaac_ros_dnn_stereo_depth) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 for the ROS packages; ESS model weights come under NVIDIA's own model terms (not stated on the README) | active |
| [OpenCV StereoBM / StereoSGBM](#opencv-stereobm--stereosgbm) | classical-method | 1 GB | ≤16 GB | cpu, phone, browser | Apache-2.0 | active |
| [RAFT-Stereo](#raft-stereo) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [Stereo Anywhere](#stereo-anywhere) | neural-model | ? | ? | nvidia | other (see repo LICENSE) | active |
| [UniMatch (flow + stereo + depth)](#unimatch-flow--stereo--depth) | neural-model | ? | ? | nvidia | MIT | maintained |
| [CREStereo](#crestereo) | neural-model | ? | ? | nvidia, cpu | Apache-2.0 | stale |

## Entries

### C-FoundationStereo (small, commercial-use checkpoint)

**neural-model** · by NVIDIA · small (derived from the ViT-small model) params · needs about 1.1 GB of memory (estimate) · runs on nvidia · licence: other (NVIDIA model licence; HF tag 'other') - published as the commercial-use option · released 2026-09 · active

- **What it does:** A TensorRT-packaged FoundationStereo variant NVIDIA positions for commercial deployment, adapted from the ViT-small model.
- **Good at:** A lighter, deployable FoundationStereo path with TensorRT packaging.
- **Weak at:** Smaller capacity than the ViT-large checkpoint; custom licence needs reading before shipping.
- **Research note (no link, unverified):** Little community discussion yet; third-party ONNX/Axera ports of C-Fast-FoundationStereo exist on the Hub, which suggests interest in edge deployment.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/c-foundationstereo-s) · [Repo](https://github.com/NVlabs/FoundationStereo)
- **Popularity:** 3,016 GitHub stars · 10 Hugging Face likes · 1,568 recent downloads · licence on record: other

### FoundationStereo

**neural-model** · by NVIDIA (NVlabs) · ViT-large and ViT-small checkpoints (counts not stated in README) params · memory need unknown · runs on nvidia · licence: NVIDIA custom source-code licence (GitHub shows NOASSERTION; read LICENSE) - research use; a separate NVIDIA-TAO checkpoint is offered for commercial use · released 2025 · active

- **What it does:** Zero-shot stereo matching foundation model trained on a large synthetic set; outputs dense disparity from a rectified pair and works on monochrome and IR pairs such as RealSense D4xx.
- **Good at:** Generalising to scenes it was not trained on, thin structures and textureless regions where older matchers break, IR/mono pairs.
- **Weak at:** Needs properly rectified input; memory-hungry at high resolution (users hit CUDA OOM, README suggests scaling down or hierarchical mode); flash-attn must be installed separately; ONNX/TensorRT export is fiddly.
- **What people say:** Issue titles show most friction is deployment: TensorRT output turning to NaN, ONNX export being very slow or failing on flash_attn, GPUs without flash attention, and people asking for smaller models. Camera-intrinsics questions are the most-discussed thread.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/c-foundationstereo-s) · [Repo](https://github.com/NVlabs/FoundationStereo)
- **Discussion:** [1](https://github.com/NVlabs/FoundationStereo/issues/49) · [2](https://github.com/NVlabs/FoundationStereo/issues/58) · [3](https://github.com/NVlabs/FoundationStereo/issues/69) · [4](https://github.com/NVlabs/FoundationStereo/issues/26)
- **Popularity:** 3,016 GitHub stars · 10 Hugging Face likes · 1,568 recent downloads · licence on record: other

### IGEV-Stereo / IGEV++

**neural-model** · by Gangwei Xu et al. (HUST) · not stated params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2023 · maintained

- **What it does:** Iterative Geometry Encoding Volume: combines a cost volume with GRU refinement. README reports lower memory and faster runtime than RAFT-Stereo on the same GPU; IGEV++ (TPAMI 2025) is the extended version.
- **Good at:** Accuracy per unit of memory and time among open learned stereo models.
- **Weak at:** Training can hit NaNs with fp16; checkpoints are on Google Drive; dataset paths must be edited by hand.
- **What people say:** Users report NaN loss around 8K iterations when training on their own data, and ask how long training takes on a 3090 and how to export to ONNX. Others hit a timm model-loading error and a KITTI training error, and one found the released checkpoint's Middlebury and ETH3D results differ from the paper.
- **Links:** [Repo](https://github.com/gangweiX/IGEV)
- **Discussion:** [1](https://github.com/gangweix/IGEV/issues/36) · [2](https://github.com/gangweix/IGEV/issues/80) · [3](https://github.com/gangweix/IGEV/issues/65) · [4](https://github.com/gangweix/IGEV/issues/43) · [5](https://github.com/gangweix/IGEV/issues/11) · [6](https://github.com/gangweix/IGEV/issues/1)
- **Popularity:** 698 GitHub stars · licence on record: MIT

### libSGM

**library** · by Fixstars / adaskit team · needs about 1 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2016 · maintained

- **What it does:** CUDA implementation of semi-global matching with an OpenCV wrapper; README benchmarks show hundreds of frames per second at 1024x440 on desktop GPUs and roughly 35-110 fps on Jetson TX2/Xavier.
- **Good at:** Very high frame rates with no learned weights; easy to drop into CUDA pipelines.
- **Weak at:** Same weaknesses as any SGM on hard surfaces; NVIDIA-only; last commits mid-2024.
- **Research note (no link, unverified):** The usual pick when a robot needs hundreds of fps SGM on an NVIDIA board.
- **Links:** [Repo](https://github.com/fixstars/libSGM)
- **Popularity:** 687 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “A CUDA implementation performing Semi-Global Matching.” [source](https://github.com/fixstars/libSGM)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=2131985)

### NVIDIA ESS (isaac_ros_dnn_stereo_depth)

**neural-model** · by NVIDIA (Isaac ROS) · not stated (Full 576p graph and Light 288p graph) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 for the ROS packages; ESS model weights come under NVIDIA's own model terms (not stated on the README) · released 2022 · active

- **What it does:** ESS (Efficient Semi-supervised Stereo) is a learned stereo model packaged as a ROS 2 / TensorRT graph that outputs dense disparity in real time, alongside an isaac_ros_foundationstereo package for the heavier model.
- **Good at:** Real-time learned disparity on Jetson (benchmarked down to an 8 GB Orin Nano Super) and desktop RTX cards; smoother than SGM.
- **Weak at:** Tied to the NVIDIA/ROS 2/TensorRT stack; lower input resolution (576p full, 288p light); weights licence not spelled out.
- **What people say:** A build report shows rosdep failing to resolve keys for isaac_ros_ess and its gxf dependencies when building the stereo depth packages.
- **Links:** [Repo](https://github.com/NVIDIA-ISAAC-ROS/isaac_ros_dnn_stereo_depth)
- **Discussion:** [1](https://github.com/NVIDIA-ISAAC-ROS/isaac_ros_dnn_stereo_depth/issues/25)
- **Popularity:** 160 GitHub stars · licence on record: Apache-2.0

### OpenCV StereoBM / StereoSGBM

**classical-method** · by OpenCV · needs about 1 GB of memory (estimate) · runs on cpu, phone, browser · licence: Apache-2.0 · released 2012 · active

- **What it does:** Block matching and a modified Hirschmuller semi-global matching running on CPU; the standard first thing to try on a calibrated pair. Pair with cv2.stereoRectify for calibration.
- **Good at:** No GPU, no weights, runs on phones and Raspberry Pi class boards, easy to tune and explain.
- **Weak at:** Noisy on textureless, reflective or repetitive areas; many parameters to tune; CPU speed limits resolution.
- **Research note (no link, unverified):** Still what most tutorials and robotics teams reach for first; learned models are used when SGBM output is not good enough.
- **Links:** [Repo](https://github.com/opencv/opencv)
- **Popularity:** 91,819 GitHub stars · licence on record: Apache-2.0

### RAFT-Stereo

**neural-model** · by Princeton Vision & Learning Lab · small (single-digit millions, from memory; not on README) params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2021 · maintained

- **What it does:** Applies RAFT's recurrent all-pairs-correlation idea to stereo; refines disparity iteratively. Ships Middlebury, ETH3D, Realtime and Robust Vision Challenge checkpoints.
- **Good at:** Strong cross-dataset generalisation for its size, a genuinely fast 'realtime' preset, simple codebase many other stereo papers build on.
- **Weak at:** Surpassed by newer matchers on hard scenes; high-resolution inference needs the slower 'alt' correlation mode to fit memory.
- **What people say:** Users ask how the EPE and Bad 1.0 metrics are defined, why point clouds made from the disparity show trails at object edges, how to train on a custom dataset, and which training schedule and learning rate were used.
- **Links:** [Hugging Face](https://huggingface.co/AXERA-TECH/RAFT-stereo) · [Repo](https://github.com/princeton-vl/RAFT-Stereo)
- **Discussion:** [1](https://github.com/princeton-vl/RAFT-Stereo/issues/39) · [2](https://github.com/princeton-vl/RAFT-Stereo/issues/26) · [3](https://github.com/princeton-vl/RAFT-Stereo/issues/14) · [4](https://github.com/princeton-vl/RAFT-Stereo/issues/62) · [5](https://github.com/princeton-vl/RAFT-Stereo/issues/35) · [6](https://github.com/princeton-vl/RAFT-Stereo/issues/7)
- **Popularity:** 1,150 GitHub stars · 43 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The model generates a dense disparity map representing the depth of the scene.” [source](https://huggingface.co/AXERA-TECH/RAFT-stereo)

### Stereo Anywhere

**neural-model** · by Bartolomei et al. (University of Bologna) · not stated params · memory need unknown · runs on nvidia · licence: other (see repo LICENSE) · released 2025 · active

- **What it does:** Combines a stereo cost volume with monocular depth priors so it still works where either stereo or mono alone fails (reflective, transparent, textureless surfaces).
- **Good at:** Robustness on tricky materials such as glass and mirrors where classical matching has no signal.
- **Weak at:** Heavier pipeline since it runs a monocular model alongside stereo.
- **Research note (no link, unverified):** Small but growing; CVPR 2025 paper with released code.
- **Links:** [Repo](https://github.com/bartn8/stereoanywhere)
- **Popularity:** 295 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “We introduce Stereo Anywhere, a novel stereo-matching framework that combines geometric constraints with robust priors from monocular depth Vision Foundation Models (VFMs).” [source](https://github.com/bartn8/stereoanywhere)

### UniMatch (flow + stereo + depth)

**neural-model** · by Haofei Xu et al. (autonomousvision) · not stated params · memory need unknown · runs on nvidia · licence: MIT · released 2022 · maintained

- **What it does:** One transformer-based architecture that does optical flow, stereo disparity and multi-view depth by cross-attention matching, with a refinement step.
- **Good at:** A single codebase and weights family for three matching tasks; efficient without a full cost volume.
- **Weak at:** Not the accuracy leader on any single task any more.
- **Research note (no link, unverified):** Used as a flexible baseline and as a building block in later flow and stereo work.
- **Links:** [Repo](https://github.com/autonomousvision/unimatch)
- **Popularity:** 1,390 GitHub stars · licence on record: MIT

### CREStereo

**neural-model** · by Megvii Research · not stated params · memory need unknown · runs on nvidia, cpu · licence: Apache-2.0 · released 2022 · stale

- **What it does:** Cascaded recurrent network with adaptive group correlation, designed for high-resolution stereo with practical speed.
- **Good at:** Was a favourite for hobby ONNX/OpenVINO/TensorRT ports because it exports cleanly.
- **Weak at:** Official implementation is MegEngine (not PyTorch) and has not been updated since early 2023; outclassed by newer models.
- **Research note (no link, unverified):** Mostly encountered through community PyTorch/ONNX ports rather than the official MegEngine code.
- **Links:** [Repo](https://github.com/megvii-research/CREStereo)
- **Popularity:** 643 GitHub stars · licence on record: Apache-2.0

## Where to watch

- NVlabs and NVIDIA-ISAAC-ROS on GitHub
- princeton-vl (RAFT family)
- Middlebury and ETH3D stereo leaderboards (for new model names only)
- r/computervision and r/robotics
- OpenCV releases
