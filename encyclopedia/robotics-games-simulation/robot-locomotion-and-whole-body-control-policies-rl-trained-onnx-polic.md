# Robot locomotion and whole-body control policies (RL-trained ONNX policies, GEAR-SONIC)

*Family: [Robotics, games & simulation](README.md) · 15 entries · maturity: moving-fast · researched 2026-12-10*

Small neural controllers, trained with reinforcement learning in simulation, that turn robot joint state and a command into motor targets so a legged robot or humanoid can walk, balance or track a whole-body motion.

**Uses:** Walking and balancing a Unitree G1/H1 humanoid or Go2 quadruped; Whole-body VR teleoperation to collect demonstration data; Tracking retargeted human motion capture clips on a humanoid; Sim-to-real research on a hobby biped

## State of play

The runtime artifact is tiny: a policy is usually an MLP or small transformer exported to ONNX or TorchScript and run at 50 Hz on a CPU, a Jetson or the robot's own computer, so size is never the problem. The hard part is training, which needs a GPU simulator (Isaac Lab, MuJoCo Warp, Genesis) and careful domain randomisation. The big 2025-26 shift is from per-skill policies to motion-tracking foundation controllers (NVIDIA GEAR-SONIC, BeyondMimic and its successors) that track any reference motion, with training moving from Isaac Gym to Isaac Lab and to mjlab (MuJoCo Warp). Most public recipes target Unitree hardware. Sim-to-real transfer is still the main pain point, visible in issue trackers as hardware-specific tuning, motor overheating and sim2sim mismatch.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ASAP (Aligning Simulation and Real-World Physics)](#asap-aligning-simulation-and-real-world-physics) | library | 2 GB | ≤16 GB | nvidia | MIT | maintained |
| [Classical model-based locomotion control (centroidal MPC, whole-body QP; OCS2, Crocoddyl)](#classical-model-based-locomotion-control-centroidal-mpc-whole-body-qp-ocs2-crocoddyl) | classical-method | 0.5 GB | ≤16 GB | cpu | BSD-3-Clause (OCS2 and Crocoddyl) | active |
| [GEAR-SONIC](#gear-sonic) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Code Apache-2.0; weights NVIDIA Open Model License | active |
| [holosoma](#holosoma) | library | ? | ? | nvidia | Apache-2.0 | active |
| [HOVER](#hover) | neural-model | 2 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [legged_gym and rsl_rl](#legged_gym-and-rsl_rl) | library | 2 GB | ≤16 GB | nvidia | BSD-3-Clause | maintained |
| [microduck policy set (pollen-robotics/microduck-policies)](#microduck-policy-set-pollen-roboticsmicroduck-policies) | neural-model | 20 MB | ≤16 GB | cpu | Apache-2.0 | active |
| [mjlab](#mjlab) | library | ? | ? | nvidia | Apache-2.0 | active |
| [Open Duck Mini](#open-duck-mini) | library | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [ProtoMotions](#protomotions) | library | ? | ? | nvidia | Apache-2.0 | active |
| [TWIST (Teleoperated Whole-Body Imitation System)](#twist-teleoperated-whole-body-imitation-system) | library | 2 GB | ≤16 GB | nvidia | MIT | maintained |
| [Unitree RL Gym, unitree_rl_lab and unitree_rl_mjlab](#unitree-rl-gym-unitree_rl_lab-and-unitree_rl_mjlab) | library | 2 GB | ≤16 GB | cpu, nvidia | BSD-3-Clause (RL Gym); Apache-2.0 (rl_lab, rl_mjlab) | active |
| [unitree-g1-29dof-velocity-mjlab (shared ONNX policy)](#unitree-g1-29dof-velocity-mjlab-shared-onnx-policy) | neural-model | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [BeyondMimic (whole_body_tracking)](#beyondmimic-whole_body_tracking) | library | 1 GB | ≤16 GB | cpu, nvidia | MIT | superseded |
| [walk-these-ways](#walk-these-ways) | library | 2 GB | ≤16 GB | nvidia | see repo LICENSE (not verified) | stale |

## Entries

### ASAP (Aligning Simulation and Real-World Physics)

**library** · by LeCAR Lab (CMU) and NVIDIA collaborators · needs about 2 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2025-01 · maintained

- **What it does:** A two-stage pipeline that pre-trains humanoid motion-tracking policies in simulation, then learns a delta-action model from real-world rollouts to close the sim-to-real gap; demonstrated on agile moves such as soccer and basketball motions on a Unitree G1.
- **Good at:** A reference for sim-to-real dynamics correction and for tracking cleaned human motion data.
- **Weak at:** Older stack (Isaac Gym, HumanoidVerse); users find sim2sim hard to reproduce.
- **What people say:** The most active threads are 'cannot stand steadily when sim2sim', 'G1 shakes really hard' on the real robot, and requests to share sim2sim and sim2real fixes.
- **Links:** [Repo](https://github.com/LeCAR-Lab/ASAP) · [Home](https://agile.human2humanoid.com/)
- **Discussion:** [1](https://github.com/LeCAR-Lab/ASAP/issues/44) · [2](https://github.com/LeCAR-Lab/ASAP/issues/51) · [3](https://github.com/LeCAR-Lab/ASAP/issues/23)
- **Popularity:** 2,149 GitHub stars · licence on record: MIT

### Classical model-based locomotion control (centroidal MPC, whole-body QP; OCS2, Crocoddyl)

**classical-method** · by ETH Zurich RSL, LAAS/INRIA and others · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause (OCS2 and Crocoddyl) · released 2019 · active

- **What it does:** Optimisation-based controllers (model predictive control over a centroidal or full rigid-body model, whole-body quadratic programs) that compute contact forces and joint targets without any learned policy.
- **Good at:** Predictable, explainable behaviour and no sim-to-real training loop; still the backbone of many industrial legged robots.
- **Weak at:** Needs an accurate robot model, careful tuning and a real-time solver; less naturally agile than the best RL motion-tracking policies.
- **What people say:** Users report build failures under ROS Noetic, including a missing convex_plane_decomposition package, and a training script that stalls waiting for data. One reports that planned-path execution became extremely slow after a 2022 package upgrade.
- **Links:** [Repo](https://github.com/leggedrobotics/ocs2) · [Home](https://github.com/loco-3d/crocoddyl)
- **Discussion:** [1](https://github.com/leggedrobotics/ocs2/issues/87) · [2](https://github.com/leggedrobotics/ocs2/issues/58) · [3](https://github.com/leggedrobotics/ocs2/issues/68) · [4](https://github.com/leggedrobotics/ocs2/issues/52)
- **Popularity:** 1,547 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/leggedrobotics/ocs2/issues/95)

### GEAR-SONIC

**neural-model** · by NVIDIA (GEAR lab) · not stated (ONNX encoder about 46 MB, decoder about 150 MB) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Code Apache-2.0; weights NVIDIA Open Model License · released 2026-02 · active

- **What it does:** A humanoid behaviour foundation model: one policy trained on large human motion data by motion tracking, then driven by VR teleoperation, keyboard/gamepad or a kinematic planner with styles like crawling, kneeling and boxing. Ships a C++ real-time inference stack and ONNX encoder/decoder files.
- **Good at:** One policy covering walking, running, crawling, jumping and two-handed manipulation; real-time whole-body teleoperation from a VR headset; usable as the low-level controller under a vision-language-action model.
- **Weak at:** Aimed mainly at the newer Unitree G1 hardware revision; real-robot setup is fiddly and the model card tells you to test in simulation first; the full training data bundle is very large.
- **What people say:** On the GitHub tracker users report the policy runs fine in simulation but the real G1 sometimes will not move until the hands, dev mode and activation key are set up exactly right, and a thread on ankle-roll motors reaching 90 C within minutes while standing, which NVIDIA staff partly attribute to awkward standing poses and to older grey-pelvis G1 units the policy was not built for. A Japanese blog writeup reports a working PICO VR teleop session on a real G1.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/GEAR-SONIC) · [Repo](https://github.com/NVlabs/GR00T-WholeBodyControl) · [Paper](https://arxiv.org/abs/2511.07820) · [Home](https://nvlabs.github.io/GR00T-WholeBodyControl/)
- **Discussion:** [1](https://github.com/NVlabs/GR00T-WholeBodyControl/issues/174) · [2](https://github.com/NVlabs/GR00T-WholeBodyControl/issues/21) · [3](https://dev.classmethod.jp/articles/nvidia-gear-sonic-g1-teleope/)
- **Popularity:** 3,979 GitHub stars · 88 Hugging Face likes · 2,547 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “SONIC (Supersizing Motion Tracking) is a humanoid behavior foundation model developed by NVIDIA that gives robots a core set of motor skills learned from large-scale human motion data.” “Rather than building separate controllers for predefined motions, SONIC uses motion tracking as a scalable training task, enabling a single unified policy to produce natural, whole-body movement and support a wide range of behaviors.” “SONIC includes a kinematic planner for real-time locomotion generation — choose a movement style, steer with keyboard/gamepad, and adjust speed and height on the fly.” [source](https://huggingface.co/nvidia/GEAR-SONIC)
- **Discussions that name it:** [1](https://github.com/NVlabs/GR00T-WholeBodyControl/issues/61)

### holosoma

**library** · by Amazon FAR (Frontier AI and Robotics) · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2025-11 · active

- **What it does:** A humanoid training and deployment framework with locomotion and motion-tracking tasks, switchable between Isaac Sim, MuJoCo and MuJoCo Warp backends.
- **Good at:** Keeping the same task definitions across several simulators.
- **Weak at:** New and fast-changing; mostly pull requests and no deep user discussion yet.
- **What people say:** Development is led by maintainers adding Isaac Lab 3 and MuJoCo Warp backends; there is little independent user commentary yet.
- **Links:** [Repo](https://github.com/amazon-far/holosoma)
- **Discussion:** [1](https://github.com/amazon-far/holosoma/pull/299)
- **Popularity:** 1,762 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Holosoma (Greek: "whole-body") is a comprehensive humanoid robotics framework for training and deploying reinforcement learning policies on humanoid robots, as well as motion retargeting.” “Supports locomotion (velocity tracking) and whole-body tracking tasks across multiple simulators (IsaacSim, MJWarp, MuJoCo) with algorithms like PPO and FastSAC.” [source](https://github.com/amazon-far/holosoma)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Supports locomotion (velocity tracking) and whole-body tracking tasks across multiple simulators (IsaacSim, MJWarp, MuJoCo) with algorithms like PPO and FastSAC.” [source](https://github.com/amazon-far/holosoma)

### HOVER

**neural-model** · by NVIDIA (GEAR lab) · small policy (size not verified) params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-12 · maintained

- **What it does:** A single multi-mode humanoid policy distilled from a motion-tracking teacher so one network can switch between command modes (head, hands, root, joints) for different control interfaces.
- **Good at:** Unifying kinematic, joint-angle and end-effector command interfaces in one controller.
- **Weak at:** Predecessor of GEAR-SONIC; last pushed 2025-07, so newer work has moved on.
- **What people say:** A contributor opened a pull request to move HOVER onto the upstream RSL-RL library and enable multi-GPU training, which removes the need for a custom RSL-RL version.
- **Links:** [Repo](https://github.com/NVlabs/HOVER) · [Home](https://hover-versatile-humanoid.github.io/)
- **Discussion:** [1](https://github.com/NVlabs/HOVER/pull/31)
- **Popularity:** 770 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/NVlabs/HOVER/issues/16) · [2](https://github.com/NVlabs/HOVER/issues/8)

### legged_gym and rsl_rl

**library** · by ETH Zurich Robotic Systems Lab and NVIDIA · n/a (small MLP policies) params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: BSD-3-Clause · released 2021-10 · maintained

- **What it does:** legged_gym is the long-standing Isaac Gym environment pack for training quadruped and biped walking; rsl_rl is the compact PPO implementation almost every legged-robot repo uses underneath.
- **Good at:** Fast PPO training on one consumer GPU; the baseline most Unitree, ANYmal and humanoid projects fork.
- **Weak at:** legged_gym depends on the deprecated Isaac Gym Preview and has not been updated since 2025-05; new work goes to Isaac Lab or mjlab. rsl_rl is still actively updated.
- **What people say:** Open issues are mostly CUDA architecture/nvrtc build errors, NaN and INF during training and API mismatches between legged_gym and newer rsl_rl versions.
- **Links:** [Repo](https://github.com/leggedrobotics/legged_gym) · [Home](https://github.com/leggedrobotics/rsl_rl)
- **Discussion:** [1](https://github.com/leggedrobotics/legged_gym/issues/75) · [2](https://github.com/leggedrobotics/legged_gym/issues/57) · [3](https://github.com/leggedrobotics/legged_gym/issues/59)
- **Popularity:** 3,211 GitHub stars
- **Discussions that name it:** [1](https://github.com/leggedrobotics/legged_gym/pull/54) · [2](https://github.com/leggedrobotics/legged_gym/issues/16)

### microduck policy set (pollen-robotics/microduck-policies)

**neural-model** · by Pollen Robotics · n/a (small ONNX policy files) params · needs about 20 MB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2026-08 · active

- **What it does:** A set of ONNX control policies for the microduck small legged robot, covering walking, standing, a ground pick, kicks and roller motions. A manifest in the repository records each policy's control rate, observation length and training provenance.
- **Good at:** Running pre-trained walking and standing gaits on the matching hardware with no training step.
- **Weak at:** Tied to the microduck robot and its servo setup; not a general locomotion framework.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/pollen-robotics/microduck-policies)

### mjlab

**library** · by mujocolab (MuJoCo Warp community) · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2025-06 · active

- **What it does:** An Isaac Lab style manager API (tasks, rewards, domain randomisation) built on MuJoCo Warp so RL locomotion and motion-tracking policies train on a GPU without Omniverse; exports ONNX policies with metadata.
- **Good at:** Lightweight install compared with Isaac Sim; Unitree G1 and Go1 velocity and motion-tracking tasks out of the box; ONNX export for deployment.
- **Weak at:** Younger than Isaac Lab, so less feature parity (sensors, vision); an NVIDIA GPU is needed.
- **What people say:** The issue tracker shows recurring training crashes from NaN or negative standard deviations with many parallel environments, contact-sensor quirks and CUDA errors, alongside an open thread asking for feature parity with Isaac Lab. Users still treat it as the easiest Isaac Lab alternative.
- **Links:** [Repo](https://github.com/mujocolab/mjlab)
- **Discussion:** [1](https://github.com/mujocolab/mjlab/issues/224) · [2](https://github.com/mujocolab/mjlab/issues/100) · [3](https://github.com/mujocolab/mjlab/issues/414)
- **Popularity:** 3,497 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49471725) · [2](https://github.com/mujocolab/mjlab/issues/475)

### Open Duck Mini

**library** · by community (Antoine Pirrone and contributors) · n/a (small RL walking policy exported to ONNX) params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2024-05 · maintained

- **What it does:** An open, 3D-printable mini bipedal robot inspired by the Disney BDX droid, with RL training in MuJoCo Playground and a policy that runs on a Raspberry Pi class computer.
- **Good at:** A hobbyist-affordable way to run a real RL walking policy; full hardware, firmware and training code is public.
- **Weak at:** Documentation is thin in places; hardware assembly and servo issues are common.
- **What people say:** Issues are mostly about 3D-print parts, missing documentation and a TODO list, reflecting a hardware-first community project.
- **Links:** [Repo](https://github.com/apirrone/Open_Duck_Mini)
- **Discussion:** [1](https://github.com/apirrone/Open_Duck_Mini/issues/19) · [2](https://github.com/apirrone/Open_Duck_Mini/issues/17)
- **Popularity:** 4,827 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49474727) · [2](https://news.ycombinator.com/item?id=49469755) · [3](https://github.com/apirrone/Open_Duck_Mini/issues/48)

### ProtoMotions

**library** · by NVIDIA · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2024-09 · active

- **What it does:** A GPU-accelerated framework for training physics-simulated humanoid and character controllers from motion data (motion imitation, adversarial priors, masked motion models), with several backends.
- **Good at:** Training avatar and humanoid motion controllers at scale; supplies motion-tracking data pipelines used by other projects such as ASAP.
- **Weak at:** Research-grade and heavy to set up; more oriented to animation than a ready-to-run robot recipe.
- **What people say:** ASAP users ask how to convert TRAM and other motion files to the ProtoMotions SMPL format, showing it is part of the common data pipeline.
- **Links:** [Repo](https://github.com/NVlabs/ProtoMotions)
- **Discussion:** [1](https://github.com/LeCAR-Lab/ASAP/issues/57)
- **Popularity:** 2,528 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Metatron is our generative whole-body policy for the Unitree G1: one network that handles motion tracking, steering, path following, reaching for sparse body goals, scene interaction and getting back up after a fall.” “ProtoMotions3 is a GPU-accelerated simulation and learning framework for training physically simulated digital humans and humanoid robots.” [source](https://github.com/NVlabs/ProtoMotions)
- **Discussions that name it:** [1](https://github.com/NVlabs/ProtoMotions/issues/33) · [2](https://github.com/NVlabs/ProtoMotions/issues/260) · [3](https://github.com/NVlabs/ProtoMotions/issues/24) · [4](https://github.com/NVlabs/ProtoMotions/issues/15) · [5](https://github.com/NVlabs/ProtoMotions/issues/37)

### TWIST (Teleoperated Whole-Body Imitation System)

**library** · by Stanford (Yanjie Ze et al.) · needs about 2 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2025-04 · maintained

- **What it does:** Motion-capture teleoperation of a humanoid through a retargeted whole-body tracking policy, producing demonstration data for imitation learning.
- **Good at:** Collecting whole-body demonstrations with a mocap suit rather than VR.
- **Weak at:** Needs mocap hardware; less actively updated since 2025-11.
- **What people say:** A GitHub user reports trouble using a new retargeted motion file from GMR's gvhmr_to_robot.py, hitting a 'No module named numpy._core' error while loading motions.
- **Links:** [Repo](https://github.com/YanjieZe/TWIST) · [Home](https://humanoid-teleop.github.io/)
- **Discussion:** [1](https://github.com/YanjieZe/TWIST/issues/10)
- **Popularity:** 827 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/YanjieZe/TWIST/issues/20)

### Unitree RL Gym, unitree_rl_lab and unitree_rl_mjlab

**library** · by Unitree Robotics · n/a (small MLP policies) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-3-Clause (RL Gym); Apache-2.0 (rl_lab, rl_mjlab) · released 2023-10 · active

- **What it does:** The vendor's own RL training and deployment recipes for Go2, H1 and G1: the original Isaac Gym repo, an Isaac Lab port and a MuJoCo (mjlab) port, each with sim-to-sim and on-robot deploy scripts.
- **Good at:** The shortest path from nothing to a walking Unitree robot; policy export and sim2sim check in MuJoCo are included.
- **Weak at:** The Isaac Gym repo is stale (last push 2025-07); recipes cover walking, not general whole-body skills.
- **What people say:** Issues ask how to deploy to a real Go2, how to train behaviours beyond walking, how to handle 23-DoF vs 29-DoF G1 variants, and report poor real-world performance of the stock policy.
- **Links:** [Repo](https://github.com/unitreerobotics/unitree_rl_gym) · [Home](https://github.com/unitreerobotics/unitree_rl_mjlab)
- **Discussion:** [1](https://github.com/unitreerobotics/unitree_rl_gym/issues/13) · [2](https://github.com/unitreerobotics/unitree_rl_gym/issues/26) · [3](https://github.com/unitreerobotics/unitree_rl_gym/issues/54)
- **Popularity:** 3,695 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/unitreerobotics/unitree_rl_gym/issues/76)

### unitree-g1-29dof-velocity-mjlab (shared ONNX policy)

**neural-model** · by community (HF user kramp) · small MLP (size not stated) params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** A trained Unitree G1 29-DoF flat-terrain velocity policy exported to ONNX at 50 Hz with metadata describing joint order and gains, an example of the shareable-checkpoint style that the mjlab/Unitree toolchain now supports.
- **Good at:** Dropping into a sim2sim or deployment pipeline to test deployment code without training anything.
- **Weak at:** A single community checkpoint for flat ground; not a general controller.
- **Research note (no link, unverified):** It is a model card only.
- **Links:** [Hugging Face](https://huggingface.co/kramp/unitree-g1-29dof-velocity-mjlab)
- **Popularity:** 90 recent downloads · licence on record: apache-2.0

### BeyondMimic (whole_body_tracking)

**library** · by Hybrid Robotics (UC Berkeley / Stanford collaborators) · n/a (small MLP policies) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2025-08 · superseded

- **What it does:** Training code for tracking dynamic human motions (LAFAN1 clips) on a humanoid with one shared recipe, plus guided-diffusion test-time control. The Isaac Lab repo is now retired and its tracking task lives on in mjlab.
- **Good at:** Training sim-to-real-ready tracking policies for many motion clips without per-clip tuning; a widely copied reference recipe for motion tracking.
- **Weak at:** The original repo is archived and pinned to old Isaac Sim 4.5 / Isaac Lab 2.1; deployment lives in a separate repo.
- **What people say:** The largest threads are a Chinese-language user group and setup errors (RSL-RL key errors, CSV to npz conversion, wandb uploads). The maintainers' own notice points users to mjlab.
- **Links:** [Repo](https://github.com/HybridRobotics/whole_body_tracking) · [Paper](https://arxiv.org/abs/2508.08241) · [Home](https://beyondmimic.github.io/)
- **Discussion:** [1](https://github.com/HybridRobotics/whole_body_tracking/issues/51) · [2](https://github.com/HybridRobotics/whole_body_tracking/issues/42)
- **Popularity:** 2,442 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/HybridRobotics/whole_body_tracking/issues/10) · [2](https://github.com/HybridRobotics/whole_body_tracking/issues/43) · [3](https://github.com/HybridRobotics/whole_body_tracking/issues/34)

### walk-these-ways

**library** · by Improbable AI Lab (MIT) · n/a (small MLP policy) params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: see repo LICENSE (not verified) · released 2022-11 · stale

- **What it does:** Sim-to-real training and deployment of a Unitree Go1 quadruped policy that can be steered across many gaits (bounding, pacing, trotting) with behaviour parameters at run time.
- **Good at:** Gait diversity from one policy and a clear deploy path for the Go1.
- **Weak at:** Last pushed 2024-06; tied to an older Isaac Gym stack and the discontinued-for-most-people Go1.
- **Research note (no link, unverified):** Still cited as an influential reference for 'one policy, many gaits' but most new work has moved to Isaac Lab.
- **Links:** [Repo](https://github.com/Improbable-AI/walk-these-ways)
- **Popularity:** 1,476 GitHub stars
- **Discussions that name it:** [1](https://github.com/Improbable-AI/walk-these-ways/issues/45) · [2](https://github.com/Improbable-AI/walk-these-ways/issues/1) · [3](https://github.com/Improbable-AI/walk-these-ways/issues/39) · [4](https://github.com/Improbable-AI/walk-these-ways/issues/41)

## Where to watch

- NVlabs/GR00T-WholeBodyControl
- mujocolab/mjlab
- unitreerobotics GitHub org
- LeCAR-Lab
- Hugging Face models tagged whole-body-control and robotics
- r/robotics
