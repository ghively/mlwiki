# Autonomous-driving VLA and driving world models (Alpamayo, Cosmos derivatives)

*Family: [Robotics, games & simulation](README.md) · 12 entries · maturity: moving-fast · researched 2026-12-02*

Models that take camera video (and sometimes route or text) and output driving trajectories plus reasoning, or that predict future driving scenes as a learned simulator.

**Uses:** Research on reasoning-based end-to-end driving; Open-loop trajectory prediction on nuScenes, NAVSIM and nuPlan data; Generating or augmenting driving video for training and testing; Driver-assistance on supported cars (openpilot)

## State of play

NVIDIA's Alpamayo line (1, 1.5, 2 Edge and a 34B Super) made large open reasoning-VLA models real; the 10B versions need roughly 24 GB at stock settings but quantization recipes bring them near 9-11 GB, and a 2B Edge version targets in-vehicle compute. Academic work (ReCogDrive, AutoVLA, OpenDriveVLA, SimLingo) adds smaller VLA models, while classic end-to-end networks (UniAD, SparseDrive, DiffusionDrive, TransFuser) remain the practical small options. The only widely deployed open driving model is openpilot's, which drives real cars on a small device. Driving world models and video generators are mostly too heavy for 16 GB.

## What's still missing

Driving world models that fit 16 GB are rare: Cosmos-Drive-Dreams and large Cosmos Transfer models are too heavy, and Epona (autoregressive diffusion world model, MIT) has no stated footprint. Alpamayo 2 Super (34B) is excluded as too large.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Alpamayo 1.5 (10B)](#alpamayo-15-10b) | neural-model | 11 GB | ≤16 GB | nvidia | Weights OpenMDW-1.1; code Apache-2.0; model card says non-commercial use, commercial licensing on request | active |
| [Alpamayo 2 Edge (2B)](#alpamayo-2-edge-2b) | neural-model | 6 GB | ≤16 GB | nvidia | Weights OpenMDW-1.1; code Apache-2.0 | active |
| [AutoVLA](#autovla) | neural-model | 8 GB | ≤16 GB | nvidia | see repo (not an SPDX licence) | maintained |
| [DiffusionDrive](#diffusiondrive) | neural-model | 2 GB | ≤16 GB | nvidia | MIT | maintained |
| [FlashDrive DFlash draft models for Alpamayo](#flashdrive-dflash-draft-models-for-alpamayo) | neural-model | 1 GB | ≤16 GB | nvidia | see model cards (marked 'other') | active |
| [OpenDriveVLA-0.5B](#opendrivevla-05b) | neural-model | 2 GB | ≤16 GB | nvidia | Apache-2.0 (gated download on Hugging Face) | maintained |
| [openpilot driving models](#openpilot-driving-models) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, npu | MIT | active |
| [ReCogDrive (2B and 8B VLM)](#recogdrive-2b-and-8b-vlm) | neural-model | 5 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [SimLingo (CarLLaVA)](#simlingo-carllava) | neural-model | 4 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [SparseDrive and UniAD](#sparsedrive-and-uniad) | neural-model | 8 GB | ≤16 GB | nvidia | MIT (SparseDrive), Apache-2.0 (UniAD) | maintained |
| [TransFuser and CARLA Garage](#transfuser-and-carla-garage) | neural-model | 6 GB | ≤16 GB | nvidia | MIT | maintained |
| [Alpamayo 1 (10B, formerly Alpamayo-R1)](#alpamayo-1-10b-formerly-alpamayo-r1) | neural-model | 12 GB | ≤16 GB | nvidia | Weights OpenMDW-1.1; code Apache-2.0; non-commercial per model card | superseded |

## Entries

### Alpamayo 1.5 (10B)

**neural-model** · by NVIDIA · 11.1B (Cosmos-Reason2-8B backbone plus diffusion trajectory expert) params · needs about 11 GB of memory (estimate) · runs on nvidia · licence: Weights OpenMDW-1.1; code Apache-2.0; model card says non-commercial use, commercial licensing on request · released 2026-03 · active

- **What it does:** A reasoning vision-language-action model for driving: reads multi-camera video, produces chain-of-causation text and a planned trajectory; adds navigation guidance, flexible camera counts and question answering over Alpamayo 1.
- **Good at:** Interpretable reasoning with trajectories; NVIDIA publishes an FP8 / NVFP4 quantization recipe (about 11 GB FP8 or about 9 GB mixed) and a community speculative-decoding draft model (FlashDrive).
- **Weak at:** Stock inference wants about 24 GB of VRAM; on a Jetson Thor users see tens of seconds per answer; non-commercial terms.
- **What people say:** A user on Jetson Thor reports 20-30 s latency and NVIDIA staff call that in line with expectations while pointing to the quantization recipe. Community questions focus on training scripts, reproducing paper reasoning numbers and AlpaSim.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/Alpamayo-1.5-10B) · [Repo](https://github.com/NVlabs/alpamayo1.5) · [Paper](https://arxiv.org/abs/2511.00088)
- **Family** (as declared on Hugging Face): fine-tuned from [nvidia/Cosmos-Reason2-8B](https://huggingface.co/nvidia/Cosmos-Reason2-8B); superseded by [nvidia/Alpamayo2-Super](https://huggingface.co/nvidia/Alpamayo2-Super)
- **Discussion:** [1](https://github.com/NVlabs/alpamayo1.5/issues/22) · [2](https://github.com/NVlabs/alpamayo1.5/issues/29)
- **Popularity:** 378 GitHub stars · 139 Hugging Face likes · 33,678 recent downloads · licence on record: openmdw-1.1

### Alpamayo 2 Edge (2B)

**neural-model** · by NVIDIA · 2.65B (Cosmos 3 Edge Nemotron-based backbone) params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: Weights OpenMDW-1.1; code Apache-2.0 · released 2026-08 · active

- **What it does:** A compact reasoning VLA that uses adaptive reasoning to generate trajectories and causal explanations, designed for in-vehicle deployment on NVIDIA DRIVE Thor and supports direct fine-tuning.
- **Good at:** Small enough for a single consumer GPU; the first Alpamayo meant to run on the car's own computer.
- **Weak at:** Very recent, little independent testing; the 34B Super sibling is too large for this catalog.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/Alpamayo2-Edge) · [Repo](https://github.com/NVlabs/alpamayo2-edge)
- **Family** (as declared on Hugging Face): fine-tuned from [nvidia/Cosmos3-Edge](https://huggingface.co/nvidia/Cosmos3-Edge)
- **Popularity:** 111 GitHub stars · 134 Hugging Face likes · 5,955 recent downloads · licence on record: openmdw-1.1
- **How it works, from the project's page** (picked by a model, not rewritten): “NVIDIA Alpamayo 2 Edge is a 2B-parameter reasoning vision-language-action model that uses adaptive reasoning to generate driving trajectories and causal explanations.” [source](https://huggingface.co/nvidia/Alpamayo2-Edge)

### AutoVLA

**neural-model** · by UCLA Mobility Lab · about 3B (Qwen2.5-VL based; not verified) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: see repo (not an SPDX licence) · released 2025-06 · maintained

- **What it does:** A VLA that tokenises driving actions and switches between fast action-only and slow reasoning modes, trained with SFT then reinforcement fine-tuning (NeurIPS 2025).
- **Good at:** Adaptive reasoning: skips chain-of-thought on easy scenes.
- **Weak at:** Research code; users fine-tune their own variants on NAVSIM data.
- **What people say:** One user asked whether the nuScenes results came from fine-tuning or from direct testing, a question about generalization.
- **Links:** [Hugging Face](https://huggingface.co/mjf-su/AutoVLA) · [Repo](https://github.com/ucla-mobility/AutoVLA)
- **Discussion:** [1](https://github.com/ucla-mobility/AutoVLA/issues/42)
- **Popularity:** 687 GitHub stars · 13 recent downloads
- **Discussions that name it:** [1](https://github.com/ucla-mobility/AutoVLA/issues/12) · [2](https://github.com/ucla-mobility/AutoVLA/issues/3) · [3](https://github.com/ucla-mobility/AutoVLA/issues/32) · [4](https://github.com/ucla-mobility/AutoVLA/issues/2)

### DiffusionDrive

**neural-model** · by HUST Vision Lab (hustvl) · small ResNet-34 based planner params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2024-11 · maintained

- **What it does:** A truncated diffusion planner for end-to-end driving that denoises from anchored trajectories in only a couple of steps, giving real-time planning from camera and lidar features.
- **Good at:** Fast multi-modal trajectory generation; a popular base for newer driving VLAs such as ReCogDrive.
- **Weak at:** Not a language model; needs the NAVSIM/nuScenes data pipeline.
- **What people say:** Users report trouble reproducing the paper's results on 8 GPUs and with the nuScenes stage2 config. One could not load the provided Hugging Face checkpoint because of a torch.load error, and training on a single 3090 Ti hit errors.
- **Links:** [Hugging Face](https://huggingface.co/hustvl/DiffusionDrive) · [Repo](https://github.com/hustvl/DiffusionDrive)
- **Discussion:** [1](https://github.com/hustvl/DiffusionDrive/issues/57) · [2](https://github.com/hustvl/DiffusionDrive/issues/45) · [3](https://github.com/hustvl/DiffusionDrive/issues/23) · [4](https://github.com/hustvl/DiffusionDrive/issues/54)
- **Popularity:** 1,544 GitHub stars · 7 Hugging Face likes · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Model type: An end-to-end autonomous driving model based on the truncated diffusion policy.” [source](https://huggingface.co/hustvl/DiffusionDrive)
- **When to use it, from the project's page** (picked by a model, not rewritten): “The primary use of DiffusionDrive is for the end-to-end autonomous driving.” [source](https://huggingface.co/hustvl/DiffusionDrive)
- **Discussions that name it:** [1](https://github.com/hustvl/DiffusionDrive/issues/7) · [2](https://github.com/hustvl/DiffusionDrive/issues/3)

### FlashDrive DFlash draft models for Alpamayo

**neural-model** · by z-lab (community research group) · small Qwen3-based draft models params · needs about 1 GB of memory (estimate) · runs on nvidia · licence: see model cards (marked 'other') · released 2026-03 · active

- **What it does:** Block-diffusion speculative-decoding draft models that speed up the chain-of-causation reasoning step of Alpamayo 1 and 1.5; GGUF builds exist for a llama.cpp fork.
- **Good at:** Cutting reasoning latency of the big Alpamayo models without changing outputs.
- **Weak at:** Only useful together with an Alpamayo base model; needs a llama.cpp fork or the FlashDrive code.
- **Research note (no link, unverified):** Interest shows up as community GGUF conversions.
- **Links:** [Hugging Face](https://huggingface.co/z-lab/Alpamayo-1.5-10B-DFlash) · [Repo](https://github.com/z-lab/flashdrive) · [Paper](https://arxiv.org/abs/2602.06036)
- **Family** (as declared on Hugging Face): fine-tuned from [z-lab/Alpamayo-1.5-10B](https://huggingface.co/z-lab/Alpamayo-1.5-10B)
- **Popularity:** 102 GitHub stars · 5 Hugging Face likes · 3,325 recent downloads · licence on record: other

### OpenDriveVLA-0.5B

**neural-model** · by OpenDriveVLA team · 0.73B params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 (gated download on Hugging Face) · released 2025-11 · maintained

- **What it does:** A small end-to-end driving VLA with hierarchical vision-language alignment that outputs trajectories.
- **Good at:** Very small, so it is among the cheapest driving VLAs to run or fine-tune.
- **Weak at:** Gated weights; little documentation of real-world behaviour.
- **What people say:** One thread asks how to request permission to use the model.
- **Links:** [Hugging Face](https://huggingface.co/OpenDriveVLA/OpenDriveVLA-0.5B)
- **Discussion:** [1](https://huggingface.co/OpenDriveVLA/OpenDriveVLA-0.5B/discussions/1)
- **Popularity:** 25 Hugging Face likes · 104 recent downloads · licence on record: apache-2.0

### openpilot driving models

**neural-model** · by comma.ai · small (runs on a phone-class chip) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, npu · licence: MIT · released 2016-11 · active

- **What it does:** The vision-based driving model inside comma.ai's open driver-assistance system, which plans a path, lane lines and lead vehicle from one camera on supported cars; weights are published on Hugging Face under MIT.
- **Good at:** The only open driving network people actually use on real cars every day; designed for a small device.
- **Weak at:** Works only with supported car models and hardware; it is an assistance system, not full autonomy.
- **What people say:** The repository is one of the largest in robotics, with a long history of per-car compatibility threads rather than model-quality debates.
- **Links:** [Hugging Face](https://huggingface.co/commaai/openpilot_driving_models) · [Repo](https://github.com/commaai/openpilot)
- **Discussion:** [1](https://github.com/commaai/openpilot/issues/1)
- **Popularity:** 64,290 GitHub stars · 9 Hugging Face likes · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49818538) · [2](https://news.ycombinator.com/item?id=41601920)

### ReCogDrive (2B and 8B VLM)

**neural-model** · by Xiaomi Research / HUST · 2.1B and 8B params · needs about 5 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-10 · active

- **What it does:** A cognition-then-planning driving system: a driving-specialised VLM produces a latent plan that a diffusion planner turns into trajectories, with RL fine-tuning of the planner.
- **Good at:** A reproducible open recipe at sizes that fit consumer GPUs; actively updated (ICLR 2026).
- **Weak at:** Evaluated on NAVSIM style open-loop data, so real-world behaviour is not established.
- **What people say:** A user could not reproduce the reported Stage2 and Stage3 results, which came out below the paper's numbers, and Stage2 did not improve as expected.
- **Links:** [Hugging Face](https://huggingface.co/owl10/ReCogDrive-VLM-2B) · [Repo](https://github.com/xiaomi-research/recogdrive)
- **Discussion:** [1](https://github.com/xiaomi-research/recogdrive/issues/10)
- **Popularity:** 639 GitHub stars · 475 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/xiaomi-research/recogdrive/issues/23) · [2](https://github.com/xiaomi-research/recogdrive/issues/5) · [3](https://github.com/xiaomi-research/recogdrive/issues/70)

### SimLingo (CarLLaVA)

**neural-model** · by Autonomous Vision Group (Tubingen) and Wayve collaborators · about 1B vision-language backbone (not verified) params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-03 · maintained

- **What it does:** A vision-only closed-loop driving model for CARLA that aligns language and action so it can follow language commands and answer questions while driving.
- **Good at:** Closed-loop simulation driving with language alignment (CVPR 2025 spotlight).
- **Weak at:** Evaluated in CARLA only; last repo push 2025-08.
- **What people say:** A user ran the closed-loop Bench2Drive evaluation with the repo's code after some debugging, but one route would not run.
- **Links:** [Hugging Face](https://huggingface.co/RenzKa/simlingo) · [Repo](https://github.com/RenzKa/simlingo)
- **Discussion:** [1](https://github.com/RenzKa/simlingo/issues/43)
- **Popularity:** 482 GitHub stars · 6 Hugging Face likes · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/RenzKa/simlingo/issues/45)

### SparseDrive and UniAD

**neural-model** · by Horizon Robotics / OpenDriveLab · tens to a hundred million params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: MIT (SparseDrive), Apache-2.0 (UniAD) · released 2022-12 · maintained

- **What it does:** Classic modular-in-one end-to-end driving networks that detect, track, map and plan in one pass; UniAD (CVPR 2023 best paper) is the reference, SparseDrive the faster sparse successor with a TensorRT edge build.
- **Good at:** Interpretable intermediate outputs (agents, map, occupancy) and well-known baselines for nuScenes research.
- **Weak at:** UniAD is heavy and its repo was last updated 2025-10; both need multi-camera training data.
- **What people say:** Users report training instability, including gradient norms that turn NaN, results that differ between runs, and multithreaded evaluation that hangs on a single A100. Others hit a CUDA invalid-configuration error when raising the batch size above 8.
- **Links:** [Repo](https://github.com/swc-17/SparseDrive) · [Paper](https://arxiv.org/abs/2212.10156) · [Home](https://github.com/OpenDriveLab/UniAD)
- **Discussion:** [1](https://github.com/swc-17/SparseDrive/issues/92) · [2](https://github.com/swc-17/SparseDrive/issues/21) · [3](https://github.com/swc-17/SparseDrive/issues/64) · [4](https://github.com/swc-17/SparseDrive/issues/36) · [5](https://github.com/swc-17/SparseDrive/issues/62)
- **Popularity:** 1,032 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “We explore the sparse scene representation for end-to-end autonomous driving and propose a Sparse-Centric paradigm named SparseDrive, which unifies multiple tasks with sparse instance representation.” [source](https://github.com/swc-17/SparseDrive)
- **Discussions that name it:** [1](https://github.com/swc-17/SparseDrive/issues/69)

### TransFuser and CARLA Garage

**neural-model** · by Autonomous Vision Group (University of Tubingen) · tens of millions params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2021-03 · maintained

- **What it does:** Camera and lidar fusion transformers for imitation-learning driving in CARLA, with CARLA Garage as the starter kit for the CARLA Leaderboard 2.0.
- **Good at:** A standard open baseline and starter kit for closed-loop driving research.
- **Weak at:** Simulator-trained; no language or reasoning abilities.
- **What people say:** Users report that the leaderboard evaluation stalls or stops, for example stuck on 'Loading the world' or exiting early from local_evaluation.sh. Results fall short of the paper, and one user saw training loss rise after resuming from a checkpoint.
- **Links:** [Repo](https://github.com/autonomousvision/transfuser) · [Home](https://github.com/autonomousvision/carla_garage)
- **Discussion:** [1](https://github.com/autonomousvision/transfuser/issues/54) · [2](https://github.com/autonomousvision/transfuser/issues/103) · [3](https://github.com/autonomousvision/transfuser/issues/37) · [4](https://github.com/autonomousvision/transfuser/issues/260)
- **Popularity:** 1,616 GitHub stars · licence on record: MIT

### Alpamayo 1 (10B, formerly Alpamayo-R1)

**neural-model** · by NVIDIA · 11.1B params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: Weights OpenMDW-1.1; code Apache-2.0; non-commercial per model card · released 2025-11 · superseded

- **What it does:** The first open Alpamayo release, joining chain-of-causation reasoning with trajectory planning; renamed after CES 2026 and now superseded by 1.5.
- **Good at:** The most scrutinised open reasoning driving VLA; a community GGUF draft model and FlashDrive speed-ups target it.
- **Weak at:** Same hardware demands as 1.5; reasoning can be inconsistent with what the cameras actually show.
- **What people say:** A long thread documents a 312-scene audit finding that the model's perception claims are not always geometrically consistent with the camera views; the top request in the tracker is for training scripts.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/Alpamayo-R1-10B) · [Repo](https://github.com/NVlabs/alpamayo) · [Paper](https://arxiv.org/abs/2511.00088)
- **Family** (as declared on Hugging Face): superseded by [Alpamayo 1.5 (10B)](../robotics-games-simulation/autonomous-driving-vla-and-driving-world-models-alpamayo-cosmos-deriva.md#alpamayo-15-10b)
- **Discussion:** [1](https://github.com/NVlabs/alpamayo/issues/47) · [2](https://github.com/NVlabs/alpamayo/issues/2)
- **Popularity:** 2,082 GitHub stars · 435 Hugging Face likes · 9,174 recent downloads · licence on record: openmdw-1.1
- **How it works, from the project's page** (picked by a model, not rewritten): “Alpamayo 1 integrates Chain-of-Causation reasoning with trajectory planning to enhance decision-making in complex autonomous-driving scenarios.” [source](https://huggingface.co/nvidia/Alpamayo-R1-10B)

## Where to watch

- NVlabs/alpamayo2 and alpamayo-recipes
- z-lab/flashdrive
- xiaomi-research
- OpenDriveLab
- commaai on Hugging Face
- NAVSIM and CARLA leaderboards
- r/SelfDrivingCars
