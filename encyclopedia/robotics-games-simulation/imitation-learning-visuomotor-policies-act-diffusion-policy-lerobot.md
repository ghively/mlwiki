# Imitation-learning visuomotor policies (ACT, Diffusion Policy, LeRobot)

*Family: [Robotics, games & simulation](README.md) · 10 entries · maturity: mature · researched 2026-12-02*

Small neural policies that learn to control a robot arm directly from camera images and joint states by copying human demonstrations.

**Uses:** Teaching a low-cost arm (SO-101, ALOHA) pick-and-place from teleoperated demos; Contact-rich assembly and insertion; Research baselines for new manipulation datasets; Collecting and replaying data in the LeRobot format

## State of play

ACT and Diffusion Policy are the two workhorse imitation-learning architectures, both under 300M parameters and trainable and runnable on a single consumer GPU, which is why hobby and lab arms use them for single tasks. Hugging Face LeRobot has become the common framework, packaging them with VQ-BeT, SmolVLA and pi0 variants, datasets, hardware drivers (SO-100/SO-101) and a model hub. Original research repos (ACT, Diffusion Policy) are no longer updated, so newcomers use LeRobot. The weak spots are generalisation beyond the demo setup and repeated reports of results that do not reproduce.

## What's still missing

Overlaps with the existing VLA category for ACT and Diffusion Policy; kept here with a focus on small single-task policies. Good public evidence that these generalise across robots is still missing.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [3D Diffusion Policy (DP3)](#3d-diffusion-policy-dp3) | neural-model | 3 GB | ≤16 GB | nvidia | MIT | maintained |
| [ACT (Action Chunking with Transformers)](#act-action-chunking-with-transformers) | neural-model | 2 GB | ≤16 GB | nvidia, apple, cpu | MIT (code); Apache-2.0 (LeRobot checkpoints) | maintained |
| [Diffusion Policy](#diffusion-policy) | neural-model | 4 GB | ≤16 GB | nvidia, apple, cpu | MIT (code); Apache-2.0 (LeRobot checkpoints) | maintained |
| [LeRobot](#lerobot) | library | 4 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [MimicGen](#mimicgen) | library | 4 GB | ≤16 GB | nvidia, cpu | NVIDIA Source Code License (check repo; non-commercial for the research code) | maintained |
| [robomimic](#robomimic) | library | 4 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [SO-ARM100 / SO-101 low-cost arms](#so-arm100--so-101-low-cost-arms) | tool-app | ? | ? | cpu | Apache-2.0 (open hardware designs) | active |
| [UMI (Universal Manipulation Interface)](#umi-universal-manipulation-interface) | library | 4 GB | ≤16 GB | nvidia | MIT | maintained |
| [BAKU](#baku) | neural-model | 3 GB | ≤16 GB | nvidia | MIT | stale |
| [VQ-BeT and Behavior Transformers](#vq-bet-and-behavior-transformers) | neural-model | 2 GB | ≤16 GB | nvidia, apple, cpu | MIT | stale |

## Entries

### 3D Diffusion Policy (DP3)

**neural-model** · by Tsinghua / Shanghai Qi Zhi (Yanjie Ze et al.) · small point-cloud encoder plus diffusion head params · needs about 3 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2024-03 · maintained

- **What it does:** Diffusion policy that conditions on a sparse point cloud instead of RGB images, giving better 3D generalisation from few demonstrations.
- **Good at:** Generalising across viewpoints and object positions with only a handful of demonstrations.
- **Weak at:** Needs depth or point-cloud sensing and calibrated cameras.
- **What people say:** Users hit setup and run errors, including an AttributeError on 'point_cloud' during evaluation and a Hydra error that could not locate the Adroit runner. One asked whether a simulator exists for the realdex_drill dataset.
- **Links:** [Repo](https://github.com/YanjieZe/3D-Diffusion-Policy) · [Home](https://3d-diffusion-policy.github.io/)
- **Discussion:** [1](https://github.com/YanjieZe/3D-Diffusion-Policy/issues/5) · [2](https://github.com/YanjieZe/3D-Diffusion-Policy/issues/57) · [3](https://github.com/YanjieZe/3D-Diffusion-Policy/issues/32)
- **Popularity:** 1,475 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/YanjieZe/3D-Diffusion-Policy/issues/90) · [2](https://github.com/YanjieZe/3D-Diffusion-Policy/issues/17)

### ACT (Action Chunking with Transformers)

**neural-model** · by Stanford (Tony Zhao et al.) · about 52M (LeRobot sim checkpoint) params · needs about 2 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT (code); Apache-2.0 (LeRobot checkpoints) · released 2023-02 · maintained

- **What it does:** A transformer conditional VAE policy that predicts a chunk of future actions at once from camera images, giving smooth bimanual control; the policy behind ALOHA and most SO-100/SO-101 tutorials.
- **Good at:** Reliable single-task manipulation from tens of demonstrations; small and fast enough for real-time control on a laptop GPU.
- **Weak at:** Task-specific: little generalisation to new scenes or objects; original repo not updated since 2024-07.
- **What people say:** Original-repo issues show people struggling to reproduce the published simulation success rates, with one user getting far lower numbers even after updating MuJoCo packages as the author suggested, and others asking how to adapt it to a single-arm single-camera setup.
- **Links:** [Hugging Face](https://huggingface.co/lerobot/act_aloha_sim_transfer_cube_human) · [Repo](https://github.com/tonyzhaozh/act) · [Paper](https://arxiv.org/abs/2304.13705)
- **Discussion:** [1](https://github.com/tonyzhaozh/act/issues/18) · [2](https://github.com/tonyzhaozh/act/issues/55)
- **Popularity:** 2,357 GitHub stars · 40 Hugging Face likes · 5,046 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/tonyzhaozh/act/issues/15)

### Diffusion Policy

**neural-model** · by Columbia / Toyota Research / MIT (Cheng Chi et al.) · about 263M (LeRobot PushT checkpoint) params · needs about 4 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT (code); Apache-2.0 (LeRobot checkpoints) · released 2023-03 · maintained

- **What it does:** Represents the visuomotor policy as a denoising diffusion process over action sequences, handling multi-modal demonstrations and giving stable training.
- **Good at:** Contact-rich and multi-modal tasks where the demonstrations differ in how they reach the goal.
- **Weak at:** Slower inference than ACT because of iterative denoising; the research repo is no longer updated (2024-12).
- **What people say:** Issues are mostly about configuration and dataset padding, and one user visualising predicted waypoints in rviz found a fixed offset in the rotation part of the action.
- **Links:** [Hugging Face](https://huggingface.co/lerobot/diffusion_pusht) · [Repo](https://github.com/real-stanford/diffusion_policy) · [Home](https://diffusion-policy.cs.columbia.edu/)
- **Discussion:** [1](https://github.com/real-stanford/diffusion_policy/issues/65) · [2](https://github.com/real-stanford/diffusion_policy/issues/30)
- **Popularity:** 4,756 GitHub stars · 67 Hugging Face likes · 4,633 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48608359) · [2](https://news.ycombinator.com/item?id=48595597)

### LeRobot

**library** · by Hugging Face · n/a (hosts policies from 39M upward) params · needs about 4 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2024-01 · active

- **What it does:** An end-to-end robotics library: datasets, hardware drivers for low-cost arms, training and evaluation of imitation policies (ACT, Diffusion Policy, VQ-BeT, SmolVLA, pi0), plus a model hub and asynchronous inference.
- **Good at:** The easiest way from a teleoperated recording session to a trained policy on cheap hardware; one API across many policies.
- **Weak at:** Fast-moving, so versions break (policy key mismatches after transformers upgrades are a recurring issue); large VLAs inside it need far more memory than ACT.
- **What people say:** Busy tracker threads include questions on reproducing LIBERO and MetaWorld numbers for SmolVLA, pi0 evaluation scores that users found far below the paper, and a weight/key mismatch with newer transformers versions.
- **Links:** [Repo](https://github.com/huggingface/lerobot) · [Home](https://huggingface.co/lerobot)
- **Discussion:** [1](https://github.com/huggingface/lerobot/issues/1316) · [2](https://github.com/huggingface/lerobot/issues/1406) · [3](https://github.com/huggingface/lerobot/issues/952)
- **Popularity:** 29,215 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “LeRobot aims to provide models, datasets, and tools for real-world robotics in PyTorch.” “LeRobot provides a unified Robot class interface that decouples control logic from hardware specifics.” [source](https://github.com/huggingface/lerobot)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49117697) · [2](https://news.ycombinator.com/item?id=49709379)

### MimicGen

**library** · by NVIDIA · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: NVIDIA Source Code License (check repo; non-commercial for the research code) · released 2023-09 · maintained

- **What it does:** Generates large synthetic demonstration datasets in simulation from a few human demos by re-targeting sub-tasks to new object poses.
- **Good at:** Multiplying a handful of demonstrations into thousands for training imitation policies.
- **Weak at:** Simulation-first; licence is not fully permissive.
- **What people say:** Users report that data generation is slow and success rates can be low, with one run reaching 40 successes out of 158 trials. Other issues are a robosuite version error and unclear steps for using it with Isaac Sim.
- **Links:** [Repo](https://github.com/NVlabs/mimicgen) · [Home](https://mimicgen.github.io/)
- **Discussion:** [1](https://github.com/NVlabs/mimicgen/issues/44) · [2](https://github.com/NVlabs/mimicgen/issues/4) · [3](https://github.com/NVlabs/mimicgen/issues/25)
- **Popularity:** 677 GitHub stars
- **Discussions that name it:** [1](https://github.com/NVlabs/mimicgen/issues/41) · [2](https://github.com/NVlabs/mimicgen/issues/23)

### robomimic

**library** · by Stanford SVL / NVIDIA (ARISE Initiative) · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2021-08 · maintained

- **What it does:** A modular framework and datasets for learning from demonstration, with reference implementations of BC, BC-RNN, BCQ and IRIS and robosuite integration.
- **Good at:** Reproducible offline imitation-learning baselines and the standard human-demonstration datasets.
- **Weak at:** Older algorithm set; diffusion and chunking methods live in newer libraries.
- **What people say:** Frequently pulled in as a dependency of ACT and Diffusion Policy code, which is where many users first run into it.
- **Links:** [Repo](https://github.com/ARISE-Initiative/robomimic) · [Home](https://robomimic.github.io/)
- **Discussion:** [1](https://github.com/tonyzhaozh/act/issues/15)
- **Popularity:** 1,615 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/ARISE-Initiative/robomimic/issues/178) · [2](https://github.com/ARISE-Initiative/robomimic/issues/207)

### SO-ARM100 / SO-101 low-cost arms

**tool-app** · by The Robot Studio with Hugging Face · n/a (hardware) params · memory need unknown · runs on cpu · licence: Apache-2.0 (open hardware designs) · released 2024-05 · active

- **What it does:** Open 3D-printable 6-DoF leader and follower arms that are the default hardware for LeRobot tutorials; many ACT, Diffusion Policy and SmolVLA checkpoints on the Hub are trained on them.
- **Good at:** A very low barrier to real imitation-learning experiments.
- **Weak at:** Low precision and backlash; policies trained on one build do not transfer to another without recalibration.
- **Research note (no link, unverified):** The Hugging Face Hub has hundreds of user-uploaded SO-100/SO-101 ACT and SmolVLA checkpoints, showing the arms are the community default.
- **Links:** [Repo](https://github.com/TheRobotStudio/SO-ARM100)
- **Popularity:** 8,302 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/TheRobotStudio/SO-ARM100/pull/87) · [2](https://github.com/TheRobotStudio/SO-ARM100/issues/63) · [3](https://github.com/TheRobotStudio/SO-ARM100/issues/68)

### UMI (Universal Manipulation Interface)

**library** · by Stanford / Columbia / TRI · n/a (trains Diffusion Policy models) params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2024-02 · maintained

- **What it does:** A handheld gripper and data-collection pipeline that records demonstrations with a wrist camera and trains a hardware-agnostic diffusion policy, so demos are collected without a robot.
- **Good at:** Cheap in-the-wild data collection that transfers to different arms.
- **Weak at:** Needs the specific 3D-printed gripper, GoPro and calibration setup.
- **What people say:** A GitHub user reports that the arm moved erratically in all directions when running the cup-arranging task with the pre-trained checkpoint.
- **Links:** [Repo](https://github.com/real-stanford/universal_manipulation_interface) · [Home](https://umi-gripper.github.io/)
- **Discussion:** [1](https://github.com/real-stanford/universal_manipulation_interface/issues/24)
- **Popularity:** 1,649 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/real-stanford/universal_manipulation_interface/issues/73)

### BAKU

**neural-model** · by NYU (Siddhant Haldar et al.) · small multi-task transformer params · needs about 3 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2024-06 · stale

- **What it does:** An efficient transformer for multi-task policy learning with multi-sensory observation tokens and an action head.
- **Good at:** Efficient multi-task training with few demonstrations per task.
- **Weak at:** Last updated 2025-03; limited ecosystem.
- **Research note (no link, unverified):** No community threads found.
- **Links:** [Repo](https://github.com/siddhanthaldar/BAKU)
- **Popularity:** 135 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/siddhanthaldar/BAKU/issues/12) · [2](https://github.com/siddhanthaldar/BAKU/issues/11) · [3](https://github.com/siddhanthaldar/BAKU/issues/10)

### VQ-BeT and Behavior Transformers

**neural-model** · by NYU (Seungjae Lee, Lerrel Pinto et al.) · about 40M (LeRobot PushT checkpoint) params · needs about 2 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT · released 2022-06 · stale

- **What it does:** Behaviour-cloning transformers that discretise actions with vector quantization to represent many behaviour modes, with a LeRobot port.
- **Good at:** Small, fast multi-modal behaviour cloning.
- **Weak at:** Original repos untouched since 2023-2024; the LeRobot version is the practical way to use it.
- **What people say:** Mostly discussed in the LeRobot pull request adding it; little independent commentary.
- **Links:** [Hugging Face](https://huggingface.co/lerobot/vqbet_pusht) · [Repo](https://github.com/jayLEE0301/vq_bet_official)
- **Discussion:** [1](https://github.com/huggingface/lerobot/pull/166)
- **Popularity:** 221 GitHub stars · 5 Hugging Face likes · 418 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/jayLEE0301/vq_bet_official/issues/5) · [2](https://github.com/jayLEE0301/vq_bet_official/issues/4) · [3](https://github.com/jayLEE0301/vq_bet_official/issues/11) · [4](https://github.com/jayLEE0301/vq_bet_official/issues/8) · [5](https://github.com/jayLEE0301/vq_bet_official/issues/6)

## Where to watch

- huggingface/lerobot
- Hugging Face models tagged lerobot and robotics
- ARISE-Initiative
- r/robotics
- LeRobot Discord
