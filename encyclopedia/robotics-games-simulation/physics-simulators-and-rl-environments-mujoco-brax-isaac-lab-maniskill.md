# Physics simulators and RL environments (MuJoCo, Brax, Isaac Lab, ManiSkill, Gymnasium, Pgx, JaxMARL)

*Family: [Robotics, games & simulation](README.md) · 15 entries · maturity: moving-fast · researched 2026-12-02*

Software that simulates physics or games so reinforcement-learning and robot-learning agents can train on huge numbers of parallel environments.

**Uses:** Training legged and humanoid locomotion policies; Manipulation benchmarks and imitation-learning data generation; Fast board-game and multi-agent RL research on a GPU; Standard APIs for RL experiments

## State of play

The center of gravity has moved to GPU-parallel simulators: MuJoCo XLA/Warp, MuJoCo Playground, Brax, Genesis, Newton, ManiSkill and Isaac Lab let one consumer GPU train locomotion policies in minutes. MuJoCo remains the open default CPU simulator, Gymnasium the common RL API and PettingZoo its multi-agent sibling. JAX libraries (Pgx, JaxMARL, Jumanji, Craftax, Kinetix) keep both environment and learner on the accelerator. Isaac Sim and Isaac Lab are the heaviest option and need an RTX GPU, while MuJoCo-based stacks run on far less.

## What's still missing

Pgx and OpenSpiel overlap with the game-playing category; kept here as RL environments.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Brax](#brax) | library | 4 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [dm_control, Jumanji, Craftax, Kinetix and PettingZoo](#dm_control-jumanji-craftax-kinetix-and-pettingzoo) | library | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 (dm_control, Jumanji); MIT (Craftax, Kinetix, PettingZoo) | active |
| [Genesis](#genesis) | library | 6 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 | active |
| [Gymnasium and Gymnasium-Robotics](#gymnasium-and-gymnasium-robotics) | library | 0.2 GB | ≤16 GB | cpu, browser | MIT | active |
| [Isaac Lab](#isaac-lab) | library | 12 GB | ≤16 GB | nvidia | BSD-3-Clause (core); see repo for extensions | active |
| [Isaac Sim](#isaac-sim) | tool-app | 16 GB | ≤16 GB | nvidia | Source Apache-2.0; binaries carry NVIDIA Omniverse terms (free to use) | active |
| [JaxMARL](#jaxmarl) | library | 4 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [ManiSkill 3](#maniskill-3) | library | 6 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [MuJoCo](#mujoco) | library | 0.5 GB | ≤16 GB | cpu, browser | Apache-2.0 | active |
| [MuJoCo Playground](#mujoco-playground) | library | 4 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [MuJoCo Warp (MJWarp)](#mujoco-warp-mjwarp) | library | ? | ? | nvidia | Apache-2.0 | active |
| [Newton](#newton) | library | ? | ? | nvidia | Apache-2.0 | active |
| [Pgx](#pgx) | library | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [PyBullet (Bullet Physics)](#pybullet-bullet-physics) | library | 0.5 GB | ≤16 GB | cpu | Zlib (Bullet) | maintained |
| [robosuite, RoboCasa, LIBERO and Meta-World benchmark suites](#robosuite-robocasa-libero-and-meta-world-benchmark-suites) | library | 4 GB | ≤16 GB | nvidia, cpu | MIT (LIBERO, Meta-World); see repos (robosuite, RoboCasa) | active |

## Entries

### Brax

**library** · by Google · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2021-06 · maintained

- **What it does:** A differentiable, JAX-based physics engine with ready environments and fast PPO/SAC training that run entirely on an accelerator.
- **Good at:** Training simple continuous-control tasks in minutes on one GPU or TPU.
- **Weak at:** Less accurate contact than MuJoCo; the maintainers now point to MJX and MuJoCo Playground for robotics.
- **What people say:** The longest GitHub thread is a request to replace Gym's MuJoCo environments with Brax versions.
- **Links:** [Repo](https://github.com/google/brax)
- **Discussion:** [1](https://github.com/google/brax/issues/49)
- **Popularity:** 3,271 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/google/brax/pull/560)

### dm_control, Jumanji, Craftax, Kinetix and PettingZoo

**library** · by Google DeepMind; InstaDeep; Oxford FLAIR; Farama · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 (dm_control, Jumanji); MIT (Craftax, Kinetix, PettingZoo) · released 2017-12 · active

- **What it does:** More environment collections: dm_control continuous control tasks, JAX combinatorial-optimisation environments (Jumanji), a JAX Crafter plus NetHack (Craftax), a JAX 2D physics suite (Kinetix) and the multi-agent API PettingZoo.
- **Good at:** Specialised RL benchmarks, many of which run on a single GPU.
- **Weak at:** Mostly research benchmarks rather than production tools.
- **Research note (no link, unverified):** Users pair these JAX environments with PureJaxRL style end-to-end training.
- **Links:** [Repo](https://github.com/google-deepmind/dm_control) · [Home](https://github.com/instadeepai/jumanji)
- **Popularity:** 4,736 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/google-deepmind/dm_control/issues/283) · [2](https://github.com/google-deepmind/dm_control/issues/370) · [3](https://github.com/google-deepmind/dm_control/issues/223) · [4](https://github.com/google-deepmind/dm_control/pull/399)

### Genesis

**library** · by Genesis Embodied AI (academic consortium) · needs about 6 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 · released 2023-10 · active

- **What it does:** A GPU-parallel physics platform for robotics covering rigid bodies, soft bodies and fluids with a Python API and rendering.
- **Good at:** Broad physics (rigid, soft, fluid) and cross-vendor GPU backends in one Python library.
- **Weak at:** Younger than MuJoCo or Isaac; features are still being added (USD import, new collision algorithms).
- **What people say:** Hugely starred and active; open pull requests add USD import and sensor recorders, and some ASAP users tried it as a backend.
- **Links:** [Repo](https://github.com/Genesis-Embodied-AI/genesis-world) · [Home](https://genesis-embodied-ai.github.io/)
- **Discussion:** [1](https://github.com/Genesis-Embodied-AI/genesis-world/pull/2067)
- **Popularity:** 30,349 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/Genesis-Embodied-AI/genesis-world/pull/1213) · [2](https://github.com/Genesis-Embodied-AI/genesis-world/pull/1375)

### Gymnasium and Gymnasium-Robotics

**library** · by Farama Foundation · needs about 0.2 GB of memory (estimate) · runs on cpu, browser · licence: MIT · released 2022-09 · active

- **What it does:** The standard single-agent RL API and reference environments (successor to OpenAI Gym), with a robotics extension that holds Fetch, Shadow Hand, Maze and Kitchen tasks.
- **Good at:** A common interface so any RL algorithm can run on any environment.
- **Weak at:** An API plus small environments, not a full simulator.
- **What people say:** Development discussion centers on array-API conversion wrappers and MuJoCo v5 environments, showing users care about GPU and framework interoperability.
- **Links:** [Repo](https://github.com/Farama-Foundation/Gymnasium) · [Home](https://gymnasium.farama.org/)
- **Discussion:** [1](https://github.com/Farama-Foundation/Gymnasium/pull/1333) · [2](https://github.com/Farama-Foundation/Gymnasium/pull/572)
- **Popularity:** 12,877 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Gymnasium is an open source Python library for developing and comparing reinforcement learning algorithms by providing a standard API to communicate between learning algorithms and environments, as well as a standard set of environments compliant with that API.” [source](https://github.com/Farama-Foundation/Gymnasium)
- **Discussions that name it:** [1](https://github.com/Farama-Foundation/Gymnasium/pull/199) · [2](https://github.com/Farama-Foundation/Gymnasium/pull/889)

### Isaac Lab

**library** · by NVIDIA · needs about 12 GB of memory (estimate) · runs on nvidia · licence: BSD-3-Clause (core); see repo for extensions · released 2022-11 · active

- **What it does:** A GPU robot-learning framework on Isaac Sim with locomotion, manipulation and navigation tasks, sensors, teleoperation and RL libraries; the main reference training stack for humanoid and arm policies.
- **Good at:** The richest feature set: realistic sensors, many robots, data generation and many open policies trained with it.
- **Weak at:** Heavy: needs an RTX GPU and a large install; the Isaac Sim docs list 16 GB VRAM and 32 GB of system RAM as the minimum.
- **What people say:** Most active threads are pull requests for kitless (lighter) operation, SO101 teleoperation and a new backend with selectable physics engines, reflecting demand to run without Omniverse.
- **Links:** [Repo](https://github.com/isaac-sim/IsaacLab) · [Home](https://isaac-sim.github.io/IsaacLab/)
- **Discussion:** [1](https://github.com/isaac-sim/IsaacLab/pull/8788) · [2](https://github.com/isaac-sim/IsaacLab/pull/9074)
- **Popularity:** 8,780 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50214153) · [2](https://news.ycombinator.com/item?id=45586069)

### Isaac Sim

**tool-app** · by NVIDIA · needs about 16 GB of memory (estimate) · runs on nvidia · licence: Source Apache-2.0; binaries carry NVIDIA Omniverse terms (free to use) · released 2025-05 · active

- **What it does:** NVIDIA's Omniverse-based robotics simulator with ray-traced rendering, PhysX physics, synthetic data tools and ROS 2 bridges.
- **Good at:** Photorealistic sensor simulation and large robot asset libraries.
- **Weak at:** Heaviest option here: official minimum is 16 GB VRAM and 32 GB RAM and it only runs on RTX GPUs.
- **Research note (no link, unverified):** Lighter alternatives (mjlab, MuJoCo Playground, Genesis) exist partly because of Isaac Sim's hardware needs.
- **Links:** [Repo](https://github.com/isaac-sim/IsaacSim) · [Home](https://docs.isaacsim.omniverse.nvidia.com/)
- **Popularity:** 4,574 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “NVIDIA Isaac Sim™ is a simulation platform built on NVIDIA Omniverse, designed to develop, test, train, and deploy AI-powered robots in realistic virtual environments.” [source](https://github.com/isaac-sim/IsaacSim)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48624556) · [2](https://github.com/isaac-sim/IsaacSim/issues/46) · [3](https://github.com/isaac-sim/IsaacSim/issues/90) · [4](https://github.com/isaac-sim/IsaacSim/issues/509) · [5](https://github.com/isaac-sim/IsaacSim/issues/742)

### JaxMARL

**library** · by FLAIR (Oxford) and collaborators · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2023-03 · active

- **What it does:** A JAX library of multi-agent RL environments (SMAX, Overcooked, Hanabi, MPE and others) with fast baselines that run fully on the GPU.
- **Good at:** Orders-of-magnitude faster multi-agent RL experiments.
- **Weak at:** Environment set is research focused.
- **What people say:** Recent activity is contributors adding Hanabi layouts and navigation environments.
- **Links:** [Repo](https://github.com/bold-lab-ai/JaxMARL) · [Paper](https://arxiv.org/abs/2311.10090)
- **Discussion:** [1](https://github.com/bold-lab-ai/JaxMARL/pull/190)
- **Popularity:** 884 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/bold-lab-ai/JaxMARL/issues/83)

### ManiSkill 3

**library** · by Hao Su Lab (UCSD) and Hillbot · needs about 6 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2022-08 · active

- **What it does:** A GPU-parallelised manipulation simulator and benchmark (SAPIEN based) with many tasks, fast rendering and demonstration data for imitation and RL.
- **Good at:** Very high frame rates for vision-based manipulation training on one GPU.
- **Weak at:** Dexterous-hand tasks can show NaN positions and small errors.
- **What people say:** A long-running issue reports InspireHand simulation giving NaN positions or small errors; older threads cover task errors.
- **Links:** [Repo](https://github.com/haosulab/ManiSkill) · [Home](https://www.maniskill.ai/)
- **Discussion:** [1](https://github.com/mani-skill/ManiSkill/issues/925) · [2](https://github.com/mani-skill/ManiSkill/issues/79)
- **Popularity:** 3,565 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “ManiSkill is an open-source framework for robot simulation and training powered by SAPIEN, with a strong focus on manipulation skills.” [source](https://github.com/haosulab/ManiSkill)
- **Discussions that name it:** [1](https://github.com/mani-skill/ManiSkill/issues/93)

### MuJoCo

**library** · by Google DeepMind · needs about 0.5 GB of memory (estimate) · runs on cpu, browser · licence: Apache-2.0 · released 2021-08 · active

- **What it does:** A general-purpose physics engine for articulated bodies with contact, widely used in robotics and RL research, with C, Python and WebAssembly bindings and the MJX (JAX) accelerated variant.
- **Good at:** Accurate, fast contact dynamics on a CPU; the common ground between many robotics frameworks.
- **Weak at:** Rendering is basic; large parallel training needs the MJX or Warp variants.
- **Research note (no link, unverified):** Frequently the first simulator people try for locomotion, and the one most newer GPU frameworks build on.
- **Links:** [Repo](https://github.com/google-deepmind/mujoco) · [Home](https://mujoco.org/)
- **Popularity:** 18,676 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50551886) · [2](https://github.com/google-deepmind/mujoco/issues/2275)

### MuJoCo Playground

**library** · by Google DeepMind · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2024-12 · active

- **What it does:** A curated set of locomotion, manipulation and dexterous-hand environments on MJX/Warp with training recipes and real-robot sim-to-real demos.
- **Good at:** Quickly trainable sim-to-real examples for Go1, Berkeley Humanoid, Booster and Aloha.
- **Weak at:** Research-oriented; tasks are curated rather than a general platform.
- **What people say:** The Open Duck Mini project trains its walking policy with it.
- **Links:** [Repo](https://github.com/google-deepmind/mujoco_playground) · [Home](https://playground.mujoco.org/)
- **Discussion:** [1](https://github.com/google-deepmind/mujoco_playground/pull/76)
- **Popularity:** 2,360 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47862989) · [2](https://github.com/google-deepmind/mujoco_playground/pull/223) · [3](https://github.com/google-deepmind/mujoco_playground/issues/11) · [4](https://github.com/google-deepmind/mujoco_playground/pull/110)

### MuJoCo Warp (MJWarp)

**library** · by Google DeepMind and NVIDIA · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2025-03 · active

- **What it does:** A GPU-optimised MuJoCo implementation built on NVIDIA Warp for massively parallel simulation; the engine under mjlab and newer MuJoCo Playground versions.
- **Good at:** Many thousands of parallel environments with MuJoCo's contact model.
- **Weak at:** NVIDIA only; features and collision types still catching up to CPU MuJoCo.
- **What people say:** mjlab users hit related warnings such as ccd_iterations needing to be raised and contact overflow errors on rough terrain.
- **Links:** [Repo](https://github.com/google-deepmind/mujoco_warp)
- **Discussion:** [1](https://github.com/mujocolab/mjlab/issues/783) · [2](https://github.com/mujocolab/mjlab/issues/414)
- **Popularity:** 1,675 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “MJWarp is a GPU-accelerated version of the MuJoCo physics simulator, designed for NVIDIA hardware.” [source](https://github.com/google-deepmind/mujoco_warp)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49471725) · [2](https://news.ycombinator.com/item?id=45478214)

### Newton

**library** · by NVIDIA, Google DeepMind and Disney Research (Linux Foundation project) · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2025-04 · active

- **What it does:** An open GPU-accelerated physics engine on NVIDIA Warp designed for robotics, with solver back ends including MuJoCo Warp.
- **Good at:** An open, vendor-neutral engine meant to unify Isaac Lab and MuJoCo workflows.
- **Weak at:** New and fast-changing; APIs still settling.
- **What people say:** Active pull requests cover USD parsing, SDF hydroelastic contacts and an experimental solver.
- **Links:** [Repo](https://github.com/newton-physics/newton)
- **Discussion:** [1](https://github.com/newton-physics/newton/pull/1248)
- **Popularity:** 6,033 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Newton is a GPU-accelerated physics simulation engine built upon NVIDIA Warp, specifically targeting roboticists and simulation researchers.” “Newton emphasizes GPU-based computation, OpenUSD support, differentiability, and user-defined extensibility, facilitating rapid iteration and scalable robotics simulation.” [source](https://github.com/newton-physics/newton)

### Pgx

**library** · by Sotetsu Koyamada et al. · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2022-08 · maintained

- **What it does:** Vectorised board and card game environments (chess, Go, shogi, backgammon, bridge and more) written in JAX so thousands of games run in parallel on one GPU.
- **Good at:** Fast self-play RL for classic games.
- **Weak at:** Last updated 2025-03; some games are less polished.
- **What people say:** Its pull requests show active community porting of games such as backgammon and bridge to JAX.
- **Links:** [Repo](https://github.com/sotetsuk/pgx) · [Paper](https://arxiv.org/abs/2303.17503)
- **Discussion:** [1](https://github.com/sotetsuk/pgx/pull/135) · [2](https://github.com/sotetsuk/pgx/pull/203)
- **Popularity:** 663 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/sotetsuk/pgx/pull/384)

### PyBullet (Bullet Physics)

**library** · by Erwin Coumans and contributors · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Zlib (Bullet) · released 2011-04 · maintained

- **What it does:** A CPU physics engine with Python bindings used by many older robot-learning projects.
- **Good at:** Easy to install and run anywhere; many legacy environments.
- **Weak at:** Not GPU-parallel; new projects prefer MuJoCo variants.
- **Research note (no link, unverified):** Still found in many older benchmarks and tutorials.
- **Links:** [Repo](https://github.com/bulletphysics/bullet3) · [Home](https://pybullet.org/)
- **Popularity:** 14,934 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46162737) · [2](https://news.ycombinator.com/item?id=44815213) · [3](https://news.ycombinator.com/item?id=44767198) · [4](https://github.com/bulletphysics/bullet3/issues/3073)

### robosuite, RoboCasa, LIBERO and Meta-World benchmark suites

**library** · by Stanford SVL / UT Austin / Farama · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT (LIBERO, Meta-World); see repos (robosuite, RoboCasa) · released 2018-10 · active

- **What it does:** Standard simulated manipulation task suites used to train and evaluate imitation-learning and vision-language-action policies.
- **Good at:** Shared tasks and datasets so results are comparable.
- **Weak at:** Simulation-only; reproducing published numbers is difficult.
- **What people say:** LeRobot issue threads show many users trying to reproduce LIBERO and MetaWorld results for SmolVLA and pi0.
- **Links:** [Repo](https://github.com/ARISE-Initiative/robosuite) · [Home](https://github.com/Lifelong-Robot-Learning/LIBERO)
- **Discussion:** [1](https://github.com/huggingface/lerobot/issues/1316) · [2](https://github.com/huggingface/lerobot/issues/952)
- **Popularity:** 2,728 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/ARISE-Initiative/robosuite/pull/63) · [2](https://github.com/ARISE-Initiative/robosuite/pull/90) · [3](https://github.com/ARISE-Initiative/robosuite/pull/146)

## Where to watch

- google-deepmind/mujoco_playground and mujoco_warp
- isaac-sim/IsaacLab
- newton-physics
- Farama Foundation
- r/reinforcementlearning, r/robotics
