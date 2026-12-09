# Reinforcement learning (agents that learn by trial and error)

*Family: [Time series, tabular & classic ML](README.md) · 39 entries · maturity: moving-fast · researched 2026-12-02*

Train an agent by letting it act in an environment and rewarding good outcomes, producing small policies for games, control, robotics, bandits and decision problems.

**Uses:** game and puzzle playing agents; robot and locomotion control in simulation; adaptive tuning and contextual bandits (what to show or try next); chess and Go engines; scheduling and resource control; post-training small language models with reward signals

## State of play

The standard toolchain is Gymnasium for environments (the maintained successor to the archived OpenAI Gym) with Stable-Baselines3, CleanRL, Tianshou or TorchRL for algorithms; they run on a laptop for classic control and Atari-scale work. The real speed story is GPU-parallel simulation: MuJoCo/MJX/Playground, Brax and JAX-native environments train many agents at once, while PufferLib and EnvPool push environment throughput on CPUs. Model-based methods (DreamerV3, TD-MPC2) have open code and, for TD-MPC2, hundreds of released checkpoints, and game engines such as KataGo, Lc0 and Stockfish's NNUE are the best-known deployed RL-trained models and run on modest hardware. Environment details and dependency breakage (MuJoCo versions, rendering, Box2D installs) generate more issue traffic than the algorithms themselves, and RL from human or verifiable rewards on language models is a separate trend that mostly needs more than 16 GB unless the model is tiny. Anything built on huge multi-GPU clusters, or on robotics simulators that need datacentre cards, falls outside this catalog.

## What's still missing

No clear small open recipe for training robot policies on a 16 GB GPU with realistic rendering; Isaac Lab was not assessed because its simulator needs a workstation GPU. Outside-the-repo community threads were not reachable in this pass.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Arcade Learning Environment](#arcade-learning-environment) | library | 0.3 GB | ≤16 GB | cpu | GPL-2.0 | active |
| [Brax](#brax) | library | 4 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [CleanRL](#cleanrl) | library | 2 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [Craftax](#craftax) | library | 2 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [d3rlpy](#d3rlpy) | library | 2 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [Decision Transformer (Hugging Face checkpoints)](#decision-transformer-hugging-face-checkpoints) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | not stated on the model cards | maintained |
| [DI-engine](#di-engine) | library | 4 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [dm_control](#dm_control) | library | 2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Dopamine](#dopamine) | library | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [DreamerV3](#dreamerv3) | neural-model | 8 GB | ≤16 GB | nvidia, cpu, apple | MIT | maintained |
| [Genesis](#genesis) | library | 4 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [Gymnasium](#gymnasium) | library | 0.1 GB | ≤16 GB | cpu, apple, nvidia, amd | MIT | active |
| [Gymnax and PureJaxRL](#gymnax-and-purejaxrl) | library | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [JaxMARL](#jaxmarl) | library | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [KataGo](#katago) | neural-model | 2 GB | ≤16 GB | nvidia, amd, apple, cpu, npu | MIT (third-party libraries carry their own licences) | active |
| [Leela Chess Zero (Lc0)](#leela-chess-zero-lc0) | neural-model | 2 GB | ≤16 GB | nvidia, amd, apple, cpu | GPL-3.0 with an extra permission for NVIDIA CUDA libraries | active |
| [LightZero](#lightzero) | library | 4 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [ManiSkill](#maniskill) | library | 4 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [Mava](#mava) | library | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [MuJoCo and MuJoCo Playground (MJX)](#mujoco-and-mujoco-playground-mjx) | library | 4 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [OpenSpiel](#openspiel) | library | 2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [PettingZoo, Minigrid and Minari](#pettingzoo-minigrid-and-minari) | library | 0.2 GB | ≤16 GB | cpu, apple | MIT (Minari: MIT with some third-party Apache-2.0 code) | active |
| [Pgx](#pgx) | library | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [PufferLib](#pufferlib) | library | 2 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [Ray RLlib](#ray-rllib) | library | 4 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [RL Baselines3 Zoo](#rl-baselines3-zoo) | library | 2 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [rl_games](#rl_games) | library | 2 GB | ≤16 GB | nvidia | MIT | active |
| [Sample Factory and EnvPool](#sample-factory-and-envpool) | library | 4 GB | ≤16 GB | cpu, nvidia | MIT (Sample Factory); Apache-2.0 (EnvPool) | active |
| [skrl](#skrl) | library | 2 GB | ≤16 GB | nvidia, cpu | MIT | active |
| [Stable-Baselines3 (with SB3-Contrib)](#stable-baselines3-with-sb3-contrib) | library | 2 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [Stockfish (NNUE)](#stockfish-nnue) | classical-method | 0.1 GB | ≤16 GB | cpu, phone, browser | GPL-3.0 | active |
| [TD-MPC2](#td-mpc2) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [Tianshou](#tianshou) | library | 2 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [TorchRL](#torchrl) | library | 2 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [TRL (GRPO and PPO for language models)](#trl-grpo-and-ppo-for-language-models) | library | 12 GB | ≤16 GB | nvidia, apple | Apache-2.0 | active |
| [Unity ML-Agents](#unity-ml-agents) | library | 4 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [Vowpal Wabbit (contextual bandits)](#vowpal-wabbit-contextual-bandits) | library | 0.1 GB | ≤16 GB | cpu, browser | BSD-3-Clause | active |
| [NetHack Learning Environment (NLE)](#nethack-learning-environment-nle) | library | 0.5 GB | ≤16 GB | cpu | NetHack General Public License | stale |
| [OpenAI Gym, Baselines and Stable-Baselines (v2)](#openai-gym-baselines-and-stable-baselines-v2) | library | 1 GB | ≤16 GB | cpu | MIT (Gym: custom permissive) | superseded |

## Entries

### Arcade Learning Environment

**library** · by Farama Foundation / University of Alberta · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: GPL-2.0 · released 2012-09 · active

- **What it does:** Atari 2600 emulator framework that is the standard RL benchmark environment set.
- **Good at:** Atari environments for RL research.
- **Weak at:** GPL-2.0; ROM licensing and build issues.
- **What people say:** Busiest issues are assertion failures on non-strictly supported ROMs, what the v5 defaults are and SDL target problems.
- **Links:** [Repo](https://github.com/Farama-Foundation/Arcade-Learning-Environment)
- **Discussion:** [1](https://github.com/Farama-Foundation/Arcade-Learning-Environment/issues/195) · [2](https://github.com/Farama-Foundation/Arcade-Learning-Environment/issues/435) · [3](https://github.com/Farama-Foundation/Arcade-Learning-Environment/issues/430)
- **Popularity:** 2,462 GitHub stars · licence on record: GPL-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The Arcade Learning Environment (ALE) is a simple framework that allows researchers and hobbyists to develop AI agents for Atari 2600 games.” “Object-oriented framework with support to add agents and games.” [source](https://github.com/Farama-Foundation/Arcade-Learning-Environment)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9110812) · [2](https://news.ycombinator.com/item?id=18864223)

### Brax

**library** · by Google · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2021-06 · maintained

- **What it does:** Massively parallel rigid-body physics and RL training in JAX on accelerators.
- **Good at:** Running thousands of environments in parallel on one GPU.
- **Weak at:** Simpler physics than MuJoCo; slow release cadence (last tag March 2026).
- **What people say:** Most-commented GitHub issues (read this pass): "Replacing gym's Mujoco envs with brax envs" (70 comments); "Impulse vs XPBD; and assorted thoughts" (34 comments); "Are Contact Forces supported?" (19 comments).
- **Links:** [Repo](https://github.com/google/brax)
- **Discussion:** [1](https://github.com/google/brax/issues/49) · [2](https://github.com/google/brax/issues/10)
- **Popularity:** 3,271 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/google/brax/pull/560) · [2](https://github.com/google/brax/pull/23)

### CleanRL

**library** · by Costa Huang (vwxyzjn) and contributors · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2019-06 · maintained

- **What it does:** Single-file implementations of PPO, DQN, C51, SAC, DDPG, TD3, PPG, RND and Qdagger, with JAX variants and Weights and Biases tracking.
- **Good at:** Reading and hacking an algorithm end to end in one file.
- **Weak at:** Copy-and-edit style rather than a library API; last tagged release 2022.
- **What people say:** Most-commented GitHub issues (read this pass): "Reproduction of Muesli" (23 comments); "Why is there no design evaluation and save model module?" (22 comments); "ppo_continuous_action doesn't work on Pendulum-v1?" (22 comments).
- **Links:** [Repo](https://github.com/vwxyzjn/cleanrl)
- **Discussion:** [1](https://github.com/vwxyzjn/cleanrl/issues/350) · [2](https://github.com/vwxyzjn/cleanrl/issues/310)
- **Popularity:** 10,751 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “CleanRL is a Deep Reinforcement Learning library that provides high-quality single-file implementation with research-friendly features.” [source](https://github.com/vwxyzjn/cleanrl)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46930850) · [2](https://github.com/vwxyzjn/cleanrl/pull/234) · [3](https://github.com/vwxyzjn/cleanrl/pull/331) · [4](https://github.com/vwxyzjn/cleanrl/pull/270) · [5](https://github.com/vwxyzjn/cleanrl/pull/292) · [6](https://github.com/vwxyzjn/cleanrl/pull/300)

### Craftax

**library** · by Michael Matthews (Oxford FLAIR) · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2024-02 · maintained

- **What it does:** JAX reimplementation of Crafter and NetHack-style environments that run quickly on GPU.
- **Good at:** Open-ended RL research with cheap experiments.
- **Weak at:** Research code.
- **What people say:** Issues ask how to build task-specific environments, render the entire map and produce natural-language state descriptions.
- **Links:** [Repo](https://github.com/MichaelTMatthews/Craftax)
- **Discussion:** [1](https://github.com/MichaelTMatthews/Craftax/issues/37) · [2](https://github.com/MichaelTMatthews/Craftax/issues/33) · [3](https://github.com/MichaelTMatthews/Craftax/issues/13)
- **Popularity:** 483 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/MichaelTMatthews/Craftax/issues/35) · [2](https://github.com/MichaelTMatthews/Craftax/issues/27)

### d3rlpy

**library** · by Takuma Seno · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2020-05 · maintained

- **What it does:** Offline (batch) deep RL library with many algorithms (CQL, IQL, TD3+BC and others) and a scikit-learn-like API.
- **Good at:** Learning policies from fixed logged datasets.
- **Weak at:** Last push September 2025; datasets must fit memory.
- **What people say:** Top issues: loading trained models, datasets that do not fit in memory and accessing reward, action and state during training.
- **Links:** [Repo](https://github.com/takuseno/d3rlpy)
- **Discussion:** [1](https://github.com/takuseno/d3rlpy/issues/17) · [2](https://github.com/takuseno/d3rlpy/issues/140) · [3](https://github.com/takuseno/d3rlpy/issues/306)
- **Popularity:** 1,687 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/takuseno/d3rlpy/pull/50)

### Decision Transformer (Hugging Face checkpoints)

**neural-model** · by Chen et al.; Hugging Face (edbeeching) · small (order of a million parameters, not checked) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: not stated on the model cards · released 2022-06 · maintained

- **What it does:** Treats RL as sequence modelling: a small transformer predicts actions from past states, actions and a target return; checkpoints for Hopper and Walker2d exist in the transformers library.
- **Good at:** Offline RL from logged data with a familiar transformer toolchain.
- **Weak at:** Only a few Gym-continuous-control checkpoints, not updated since 2022.
- **What people say:** One user says offline Decision Transformers tend to do well on long-horizon tasks. Others argue that they bypass credit assignment only in a limited way, and that many RL researchers do not count them as true RL.
- **Links:** [Hugging Face](https://huggingface.co/edbeeching/decision-transformer-gym-hopper-medium) · [Paper](https://arxiv.org/abs/2106.01345)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44282807) · [2](https://news.ycombinator.com/item?id=44283447)
- **Popularity:** 7 Hugging Face likes · 1,103 recent downloads

### DI-engine

**library** · by OpenDILab · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2021-07 · maintained

- **What it does:** Broad RL framework covering model-free, model-based, offline and multi-agent algorithms with config-driven training.
- **Good at:** One engine for many algorithm families.
- **Weak at:** Large, config-heavy codebase.
- **What people say:** Issues include GTrXL questions, a TypeError running R2D2 on CUDA and a missing stocks environment.
- **Links:** [Repo](https://github.com/opendilab/DI-engine)
- **Discussion:** [1](https://github.com/opendilab/DI-engine/issues/319) · [2](https://github.com/opendilab/DI-engine/issues/561) · [3](https://github.com/opendilab/DI-engine/issues/710)
- **Popularity:** 3,646 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “DI-engine is a generalized decision intelligence engine for PyTorch and JAX.” “It provides python-first and asynchronous-native task and middleware abstractions, and modularly integrates several of the most important decision-making concepts: Env, Policy and Model.” [source](https://github.com/opendilab/DI-engine)

### dm_control

**library** · by Google DeepMind · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2017-12 · active

- **What it does:** MuJoCo-based control suite and tools for physics-based RL benchmarks (the DeepMind Control Suite).
- **Good at:** Continuous-control benchmarks used by most model-based RL papers.
- **Weak at:** Research suite; needs MuJoCo and rendering setup.
- **What people say:** Most-commented GitHub issues (read this pass): "mujoco.FatalError: gladLoadGL error" (35 comments); "mujoco.FatalError: Offscreen framebuffer is not complete, error 0x8cdd" (34 comments); "Running dm_control via Conda on macOS" (23 comments).
- **Links:** [Repo](https://github.com/google-deepmind/dm_control)
- **Discussion:** [1](https://github.com/google-deepmind/dm_control/issues/283) · [2](https://github.com/google-deepmind/dm_control/issues/370)
- **Popularity:** 4,736 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/google-deepmind/dm_control/issues/223) · [2](https://github.com/google-deepmind/dm_control/pull/399)

### Dopamine

**library** · by Google · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2018-07 · maintained

- **What it does:** Compact research framework for value-based agents (DQN, C51, Rainbow, IQN) on Atari with colab tutorials.
- **Good at:** Reproducible Atari baselines.
- **Weak at:** Dated focus on Atari and value-based methods.
- **What people say:** The most-discussed issues are reproducing reported IQN scores, a colab where DQN seemed to beat C51 and failed atari-py wheel builds.
- **Links:** [Repo](https://github.com/google/dopamine)
- **Discussion:** [1](https://github.com/google/dopamine/issues/37) · [2](https://github.com/google/dopamine/issues/148) · [3](https://github.com/google/dopamine/issues/11)
- **Popularity:** 10,937 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/google/dopamine/issues/123) · [2](https://github.com/google/dopamine/issues/63)

### DreamerV3

**neural-model** · by Danijar Hafner · configurable (tens of millions) params · needs about 8 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: MIT · released 2023-01 · maintained

- **What it does:** World-model RL agent that learns a latent model from experience and trains its policy on imagined rollouts with one fixed hyperparameter set across domains.
- **Good at:** Sample-efficient learning across very different environments without retuning.
- **Weak at:** Needs JAX with GPU setup; CUDA errors are often out-of-memory; no maintenance statement.
- **What people say:** Most-commented GitHub issues (read this pass): "Training on Gym Pendulum" (13 comments); "Load trained weights into agent and get predicted actions" (12 comments); "Settings for Pong" (12 comments).
- **Links:** [Repo](https://github.com/danijar/dreamerv3)
- **Discussion:** [1](https://github.com/danijar/dreamerv3/issues/17) · [2](https://github.com/danijar/dreamerv3/issues/2)
- **Popularity:** 4,046 GitHub stars · licence on record: MIT

### Genesis

**library** · by Genesis-Embodied-AI · needs about 4 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2023-10 · active

- **What it does:** Python physics platform for robotics and embodied AI that simulates rigid bodies, soft bodies and fluids on GPU or CPU.
- **Good at:** Fast generalist simulation with a Python-first API.
- **Weak at:** Younger and less battle-tested than MuJoCo.
- **Links:** [Repo](https://github.com/Genesis-Embodied-AI/Genesis)
- **Popularity:** 30,349 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/Genesis-Embodied-AI/genesis-world/pull/1213) · [2](https://github.com/Genesis-Embodied-AI/genesis-world/pull/2067) · [3](https://github.com/Genesis-Embodied-AI/genesis-world/pull/1375)

### Gymnasium

**library** · by Farama Foundation · needs about 0.1 GB of memory (estimate) · runs on cpu, apple, nvidia, amd · licence: MIT · released 2022-09 · active

- **What it does:** Standard Python API and set of reference environments (classic control, Box2D, toy text, MuJoCo, Atari) for single-agent RL; the maintained fork of OpenAI Gym.
- **Good at:** The common language between environments and algorithm libraries.
- **Weak at:** Environment quirks: rendering, MuJoCo version drift and optional dependency installs.
- **What people say:** Most of the busiest issues are MuJoCo-related (Pusher collisions, Ant torques, nondeterministic rendering, incompatibility with MuJoCo 3.0) plus seeding assertion errors, Box2D install failures and a proposal to port Box2D to pymunk.
- **Links:** [Repo](https://github.com/Farama-Foundation/Gymnasium)
- **Discussion:** [1](https://github.com/Farama-Foundation/Gymnasium/issues?q=is%3Aissue+sort%3Acomments-desc)
- **Popularity:** 12,877 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Gymnasium is an open source Python library for developing and comparing reinforcement learning algorithms by providing a standard API to communicate between learning algorithms and environments, as well as a standard set of environments compliant with that API.” [source](https://github.com/Farama-Foundation/Gymnasium)

### Gymnax and PureJaxRL

**library** · by Robert Lange; Chris Lu · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2020-12 · maintained

- **What it does:** JAX-native environments and end-to-end JIT-compiled RL implementations that run entire training on the accelerator.
- **Good at:** Very fast experiments and hyperparameter sweeps on one GPU.
- **Weak at:** PureJaxRL has not been updated since 2024; environments must be written in JAX.
- **What people say:** Most-commented GitHub issues (read this pass): "Differentiate step function ?" (8 comments); "Gymnax 0.0.6 requires gym>=0.26, but Visualizer asserts gym==0.19.0" (6 comments).
- **Links:** [Repo](https://github.com/RobertTLange/gymnax) · [Home](https://github.com/luchris429/purejaxrl)
- **Discussion:** [1](https://github.com/RobertTLange/gymnax/issues/26) · [2](https://github.com/RobertTLange/gymnax/issues/57)
- **Popularity:** 945 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/RobertTLange/gymnax/pull/36) · [2](https://github.com/RobertTLange/gymnax/pull/35) · [3](https://github.com/RobertTLange/gymnax/pull/84) · [4](https://github.com/RobertTLange/gymnax/pull/114)

### JaxMARL

**library** · by FLAIR (Oxford) · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2023-03 · maintained

- **What it does:** JAX library of multi-agent RL algorithms and environments (SMAX, MPE, Overcooked and others) that train fully on GPU.
- **Good at:** Fast multi-agent experiments.
- **Weak at:** JAX-only; research code.
- **Links:** [Repo](https://github.com/FLAIROx/JaxMARL)
- **Popularity:** 884 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/bold-lab-ai/JaxMARL/issues/83) · [2](https://github.com/bold-lab-ai/JaxMARL/pull/190)

### KataGo

**neural-model** · by David Wu (lightvector) · b10c128 up to b18c384 and larger nets params · needs about 2 GB of memory (estimate) · runs on nvidia, amd, apple, cpu, npu · licence: MIT (third-party libraries carry their own licences) · released 2019-02 · active

- **What it does:** Self-play-trained Go engine that estimates territory and score as well as win rate, supports many board sizes and rules and can imitate human play at a chosen rank.
- **Good at:** Strong Go analysis on a single consumer GPU or even CPU with smaller nets.
- **Weak at:** No built-in GUI; strongest nets want a decent GPU.
- **What people say:** The README calls it one of the strongest open-source Go bots as of 2026 and lists community GUIs (KaTrain, Lizzie, Sabaki) built around it. Most-commented GitHub issues (read this pass): "Android binary" (79 comments); "Strong 10b KataGo net" (71 comments); "compiling on Windows" (51 comments).
- **Links:** [Repo](https://github.com/lightvector/KataGo)
- **Discussion:** [1](https://github.com/lightvector/KataGo/issues/321) · [2](https://github.com/lightvector/KataGo/issues/88)
- **Popularity:** 5,326 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “KataGo was trained using an AlphaZero-like process with many enhancements and improvements, and is capable of reaching top levels rapidly and entirely from scratch with no outside data, improving only via self-play.” “KataGo has a fully working implementation of Monte-Carlo Graph Search, extending MCTS to operate on graphs instead of just trees!” [source](https://github.com/lightvector/KataGo)

### Leela Chess Zero (Lc0)

**neural-model** · by LeelaChessZero community · tens of millions for common nets params · needs about 2 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: GPL-3.0 with an extra permission for NVIDIA CUDA libraries · released 2018-05 · active

- **What it does:** Neural-network chess engine trained by community self-play with backends for CUDA, Metal, ROCm, ONNX and CPU BLAS.
- **Good at:** Positional, human-like chess analysis on a consumer GPU.
- **Weak at:** Network files are downloaded separately; weaker on CPU alone.
- **What people say:** Most-commented GitHub issues (read this pass): "Why is LC0 so slow on Apple MacBook Pro M1 MAX 32 GPU cores 64 GB RAM?" (40 comments); "With amd gpus v0.19.0-rc3 is crashing after some time" (37 comments); "Using MLH for an auxiliary utility" (34 comments).
- **Links:** [Repo](https://github.com/LeelaChessZero/lc0) · [Home](https://lczero.org)
- **Discussion:** [1](https://github.com/LeelaChessZero/lc0/issues/1795) · [2](https://github.com/LeelaChessZero/lc0/issues/500)
- **Popularity:** 3,305 GitHub stars · licence on record: GPL-3.0

### LightZero

**library** · by OpenDILab · needs about 4 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2022-10 · active

- **What it does:** Benchmark framework for MCTS-plus-RL agents such as AlphaZero, MuZero, EfficientZero and Gumbel MuZero.
- **Good at:** Trying MuZero-family algorithms on small tasks.
- **Weak at:** Multi-GPU configuration is a frequent question; long Atari runs can degrade.
- **What people say:** Issues ask how to configure multi-GPU training and report poor long-run performance on MsPacman and SpaceInvaders.
- **Links:** [Repo](https://github.com/opendilab/LightZero)
- **Discussion:** [1](https://github.com/opendilab/LightZero/issues/196) · [2](https://github.com/opendilab/LightZero/issues/233) · [3](https://github.com/opendilab/LightZero/issues/439)
- **Popularity:** 1,666 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “LightZero is an open-source algorithm toolkit that combines Monte Carlo Tree Search (MCTS) and Reinforcement Learning (RL) for PyTorch.” “LightZero integrates multiple MCTS algorithm families behind shared training and evaluation components.” [source](https://github.com/opendilab/LightZero)

### ManiSkill

**library** · by Hillbot / UCSD Su lab (haosulab) · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2022-08 · maintained

- **What it does:** GPU-parallelised manipulation simulation and benchmark suite for robot learning with RL and imitation baselines.
- **Good at:** Thousands of parallel manipulation environments on one consumer GPU.
- **Weak at:** Needs a recent NVIDIA GPU for the fast mode.
- **Links:** [Repo](https://github.com/haosulab/ManiSkill)
- **Popularity:** 3,565 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “ManiSkill is an open-source framework for robot simulation and training powered by SAPIEN, with a strong focus on manipulation skills.” [source](https://github.com/haosulab/ManiSkill)
- **Discussions that name it:** [1](https://github.com/mani-skill/ManiSkill/issues/925) · [2](https://github.com/mani-skill/ManiSkill/issues/79) · [3](https://github.com/mani-skill/ManiSkill/issues/93)

### Mava

**library** · by InstaDeep · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2021-03 · maintained

- **What it does:** Research codebase for fast multi-agent RL in JAX with single-file implementations.
- **Good at:** Quick MARL baselines.
- **Weak at:** Smaller community.
- **What people say:** Users ask about evaluating after training, note redundancy in SMAC API support and ask how to add an edge-computing scheduling environment.
- **Links:** [Repo](https://github.com/instadeepai/Mava)
- **Discussion:** [1](https://github.com/instadeepai/Mava/issues/289) · [2](https://github.com/instadeepai/Mava/issues/297) · [3](https://github.com/instadeepai/Mava/issues/1181)
- **Popularity:** 941 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/instadeepai/Mava/pull/1061) · [2](https://github.com/instadeepai/Mava/pull/253)

### MuJoCo and MuJoCo Playground (MJX)

**library** · by Google DeepMind · needs about 4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2021-08 (open-source repo) · active

- **What it does:** MuJoCo is the standard open physics simulator for robot RL; Playground adds ready robot tasks and GPU-parallel training with real-robot deployment demos (SO-101 arm pick-and-place).
- **Good at:** Fast, accurate contact physics and many ready control tasks.
- **Weak at:** GPU-parallel training needs an NVIDIA card; the JAX/MJX benchmark environments are no longer on PyPI after 0.2.0 per the README.
- **What people say:** Most-commented GitHub issues (read this pass): "use the python version of mujoco3.2.6 under win11, an OSError: \[WinError 1…" (39 comments); "AMD GPU: GUI is rendered incorrectly all over the window" (38 comments); "MuJoCo Unity Plugin" (29 comments).
- **Links:** [Repo](https://github.com/google-deepmind/mujoco) · [Home](https://github.com/google-deepmind/mujoco_playground)
- **Discussion:** [1](https://github.com/google-deepmind/mujoco/issues/2275) · [2](https://github.com/google-deepmind/mujoco/issues/639)
- **Popularity:** 18,676 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47862989)

### OpenSpiel

**library** · by Google DeepMind · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2019-07 · active

- **What it does:** Collection of game environments (perfect and imperfect information, cooperative and zero-sum) and search/planning and RL algorithms such as CFR and REINFORCE, with C++ core and Python bindings.
- **Good at:** Game-theoretic and multi-agent research on card and board games.
- **Weak at:** Bazel build and a research focus.
- **What people say:** Most-commented GitHub issues (read this pass): "Call for New Games" (81 comments); "Openspiel+Bazel+Tensorflow build failure" (78 comments); "CMake error" (52 comments).
- **Links:** [Repo](https://github.com/google-deepmind/open_spiel)
- **Discussion:** [1](https://github.com/google-deepmind/open_spiel/issues/843) · [2](https://github.com/google-deepmind/open_spiel/issues/172)
- **Popularity:** 5,635 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “OpenSpiel: A Framework for Reinforcement Learning in Games.” [source](https://github.com/google-deepmind/open_spiel)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=38710475) · [2](https://news.ycombinator.com/item?id=34804408) · [3](https://news.ycombinator.com/item?id=33826141) · [4](https://news.ycombinator.com/item?id=33826092) · [5](https://news.ycombinator.com/item?id=33823753)

### PettingZoo, Minigrid and Minari

**library** · by Farama Foundation · needs about 0.2 GB of memory (estimate) · runs on cpu, apple · licence: MIT (Minari: MIT with some third-party Apache-2.0 code) · released 2020-01 · active

- **What it does:** PettingZoo is the multi-agent environment API, Minigrid supplies simple grid-world tasks and Minari is a standard format for offline-RL datasets.
- **Good at:** Multi-agent experiments, quick toy tasks and shareable offline datasets.
- **Weak at:** Environment suites for research rather than applications.
- **What people say:** Most-commented GitHub issues (read this pass): "\[Proposal\] A unified multi-agent environment API" (31 comments); "Error with Tiger-Deer Env: Selecting Invalid Agent." (20 comments); "Migration to pettingzoo.wrappers" (18 comments).
- **Links:** [Repo](https://github.com/Farama-Foundation/PettingZoo) · [Home](https://github.com/Farama-Foundation/Minari)
- **Discussion:** [1](https://github.com/Farama-Foundation/PettingZoo/issues/803) · [2](https://github.com/Farama-Foundation/PettingZoo/issues/209)
- **Popularity:** 3,561 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “PettingZoo is a Python library for conducting research in multi-agent reinforcement learning, akin to a multi-agent version of Gymnasium.” [source](https://github.com/Farama-Foundation/PettingZoo)
- **Discussions that name it:** [1](https://github.com/Farama-Foundation/PettingZoo/pull/964) · [2](https://github.com/Farama-Foundation/PettingZoo/pull/1071) · [3](https://github.com/Farama-Foundation/PettingZoo/pull/800) · [4](https://github.com/Farama-Foundation/PettingZoo/pull/737)

### Pgx

**library** · by Sotetsu Koyamada · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2022-08 · maintained

- **What it does:** Vectorised board-game environments (Go, chess, shogi, bridge and others) written in JAX for fast self-play training.
- **Good at:** Running huge numbers of game simulations per second.
- **Weak at:** No commits since early 2025.
- **What people say:** Issues are bridge-bidding to-do lists, a Python 3.11 import error and reward accuracy for bridge.
- **Links:** [Repo](https://github.com/sotetsuk/pgx)
- **Discussion:** [1](https://github.com/sotetsuk/pgx/issues/714) · [2](https://github.com/sotetsuk/pgx/issues/996) · [3](https://github.com/sotetsuk/pgx/issues/192)
- **Popularity:** 663 GitHub stars · licence on record: Apache-2.0

### PufferLib

**library** · by PufferAI (Joseph Suarez) · tiny policies params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2022-09 · active

- **What it does:** Fast RL library and environment suite that aims to train small policies on games in seconds to minutes on one machine, with its own tuning and simulation methods.
- **Good at:** Throughput on a single workstation; active development (version 5 branch).
- **Weak at:** The README asks users to join Discord before filing issues; the authors also sell environment-building services.
- **What people say:** The README itself describes the library as able to train tiny super-human models in seconds, which is a project claim, not a verified one. Most-commented GitHub issues (read this pass): "world model prototyping" (11 comments); "pip install error" (6 comments); "Can't install with env with Linux Mint 22.1" (6 comments).
- **Links:** [Repo](https://github.com/PufferAI/PufferLib)
- **Discussion:** [1](https://github.com/PufferAI/PufferLib/issues/409) · [2](https://github.com/PufferAI/PufferLib/issues/39)
- **Popularity:** 7,035 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46449163) · [2](https://news.ycombinator.com/item?id=45483144)

### Ray RLlib

**library** · by Anyscale / Ray project · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2016-10 (Ray) · active

- **What it does:** Distributed RL library within Ray with many algorithms, multi-agent support and scaling from a laptop to a cluster.
- **Good at:** Scaling training across processes and machines.
- **Weak at:** Heavy and complex for single-machine work; its tracker is dominated by automatic CI-flake reports.
- **What people say:** The most-commented RLlib issues are auto-generated reports that learning tests are flaky or failing, rather than user complaints.
- **Links:** [Repo](https://github.com/ray-project/ray)
- **Discussion:** [1](https://github.com/ray-project/ray/issues?q=is%3Aissue+label%3Arllib+sort%3Acomments-desc)
- **Popularity:** 44,441 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=36946534) · [2](https://news.ycombinator.com/item?id=26473079) · [3](https://news.ycombinator.com/item?id=16244872)

### RL Baselines3 Zoo

**library** · by DLR-RM · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2020-05 · active

- **What it does:** Training framework around SB3 with tuned hyperparameters, Optuna tuning, video recording and a hub of pretrained agents.
- **Good at:** Starting from known-good hyperparameters per environment.
- **Weak at:** Tied to SB3 conventions.
- **What people say:** Pretrained sb3 agents on the Hugging Face Hub (CartPole, LunarLander, Atari) are the most-visible artefacts, with only a few hundred downloads each. Most-commented GitHub issues (read this pass): "Cleanup code" (28 comments); "\[Question\] Inconsistent training of Panda manipulation tasks" (19 comments); "\[question\] Cannot enjoy the trained agents." (17 comments).
- **Links:** [Hugging Face](https://huggingface.co/sb3/ppo-CartPole-v1) · [Repo](https://github.com/DLR-RM/rl-baselines3-zoo)
- **Discussion:** [1](https://github.com/DLR-RM/rl-baselines3-zoo/issues/5) · [2](https://github.com/DLR-RM/rl-baselines3-zoo/issues/322)
- **Popularity:** 2,918 GitHub stars · 365 recent downloads · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/DLR-RM/rl-baselines3-zoo/pull/213) · [2](https://github.com/DLR-RM/rl-baselines3-zoo/pull/71) · [3](https://github.com/DLR-RM/rl-baselines3-zoo/pull/7) · [4](https://github.com/DLR-RM/rl-baselines3-zoo/pull/9)

### rl_games

**library** · by Denys Makoviichuk · needs about 2 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2019-01 · active

- **What it does:** PyTorch RL library tuned for GPU-vectorised simulators (PPO, SAC) used with Isaac Gym style training.
- **Good at:** High-throughput PPO with thousands of simulated robots.
- **Weak at:** Docs are thin; tied to simulator workflows.
- **What people say:** Top threads question the SAC implementation, ask about exporting a policy to ONNX and about value normalisation.
- **Links:** [Repo](https://github.com/Denys88/rl_games)
- **Discussion:** [1](https://github.com/Denys88/rl_games/issues/341) · [2](https://github.com/Denys88/rl_games/issues/226) · [3](https://github.com/Denys88/rl_games/issues/182)
- **Popularity:** 1,412 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “High-performance reinforcement learning for GPU-vectorized simulation.” “PPO and SAC in PyTorch, thousands of environments per GPU, multi-GPU training, asymmetric actor-critic, ONNX export.” [source](https://github.com/Denys88/rl_games)
- **Discussions that name it:** [1](https://github.com/Denys88/rl_games/pull/396)

### Sample Factory and EnvPool

**library** · by Aleksei Petrenko; Sea AI Lab · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT (Sample Factory); Apache-2.0 (EnvPool) · released 2019-06 · active

- **What it does:** Sample Factory is a high-throughput asynchronous PPO trainer for single machines; EnvPool is a C++ vectorised environment engine for Atari and MuJoCo.
- **Good at:** Squeezing more experience per second from one desktop.
- **Weak at:** Less beginner-friendly than SB3.
- **What people say:** Most-commented GitHub issues (read this pass): "Cannot reproduce scores on dmlab-30" (28 comments); "Adding an aysnc Rainbow-style DQN to the algorithms default" (23 comments); "\[question\] OpenAI Gym Env?" (17 comments).
- **Links:** [Repo](https://github.com/alex-petrenko/sample-factory) · [Home](https://github.com/sail-sg/envpool)
- **Discussion:** [1](https://github.com/alex-petrenko/sample-factory/issues/109) · [2](https://github.com/alex-petrenko/sample-factory/issues/47)
- **Popularity:** 1,032 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/alex-petrenko/sample-factory/pull/305)

### skrl

**library** · by Toni Gonzalez (Toni-SM) · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2021-10 · active

- **What it does:** Modular RL library for PyTorch and JAX that works with Gymnasium, Isaac Lab, ManiSkill and others.
- **Good at:** Clean modular agents across simulators.
- **Weak at:** Smaller community.
- **What people say:** Issues are about Isaac Gym setup, multi-input observations and evaluating on a real-world setup.
- **Links:** [Repo](https://github.com/Toni-SM/skrl)
- **Discussion:** [1](https://github.com/Toni-SM/skrl/issues/227) · [2](https://github.com/Toni-SM/skrl/issues/39) · [3](https://github.com/Toni-SM/skrl/issues/9)
- **Popularity:** 1,106 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/Toni-SM/skrl/pull/382)

### Stable-Baselines3 (with SB3-Contrib)

**library** · by DLR-RM (German Aerospace Center) and community · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2020-05 · active

- **What it does:** Reliable PyTorch implementations of PPO, A2C, DQN, SAC, TD3, DDPG and HER with a uniform API, plus contrib algorithms such as TRPO, QR-DQN and recurrent PPO.
- **Good at:** Getting a baseline agent training on a custom Gymnasium environment with sane defaults and good docs.
- **Weak at:** Not a speed engine; vectorised custom environments and reset semantics trip people up.
- **What people say:** The busiest issues are about VecEnv with custom environments, SubprocVecEnv not calling reset as expected, PPO failing on an Apple M1, stuck model.learn calls and the Atari wrapper not using recommended defaults. Another thread flagged unsafe torch.load usage when loading saved models.
- **Links:** [Repo](https://github.com/DLR-RM/stable-baselines3)
- **Discussion:** [1](https://github.com/DLR-RM/stable-baselines3/issues?q=is%3Aissue+sort%3Acomments-desc)
- **Popularity:** 14,098 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Stable Baselines3 (SB3) is a set of reliable implementations of reinforcement learning algorithms in PyTorch.” [source](https://github.com/DLR-RM/stable-baselines3)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=35094056) · [2](https://news.ycombinator.com/item?id=42350247)

### Stockfish (NNUE)

**classical-method** · by Stockfish developers · small NNUE network embedded in the binary params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser · licence: GPL-3.0 · released 2014-06 (repo) · active

- **What it does:** Alpha-beta chess search with an efficiently updatable neural-network evaluation (NNUE) that runs on CPUs, trained on data from Leela games.
- **Good at:** Top-strength chess on any CPU with a tiny memory footprint.
- **Weak at:** GPL-3.0; distributions must carry the source or a pointer to it.
- **What people say:** Most-commented GitHub issues (read this pass): "Stockfish hang in TCEC S16 Division P Game 51" (234 comments); "SF NNUE" (183 comments); "New discussion regarding testing bounds, testing book, etc." (178 comments).
- **Links:** [Repo](https://github.com/official-stockfish/Stockfish)
- **Discussion:** [1](https://github.com/official-stockfish/Stockfish/issues/2291) · [2](https://github.com/official-stockfish/Stockfish/issues/2728)
- **Popularity:** 17,589 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9060372)

### TD-MPC2

**neural-model** · by Nicklas Hansen, Hao Su, Xiaolong Wang (UC San Diego) · 1M to 317M (5M for single-task checkpoints) params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2023-10 · maintained

- **What it does:** Scalable model-based RL for continuous control with one hyperparameter set across 104 tasks and over 300 released checkpoints.
- **Good at:** Running released single-task agents on an 8 GB GPU and training new ones in a few hours.
- **Weak at:** Multi-task offline training needs 128 GB of RAM and the 317M model needs a 24 GB GPU, so only the smaller checkpoints fit this catalog.
- **What people say:** Most-commented GitHub issues (read this pass): "Log prob computation in TDMPC2" (34 comments); "Problem trying to run evaluate with downloaded checkpoint" (15 comments); "Error during training" (13 comments).
- **Links:** [Hugging Face](https://huggingface.co/nicklashansen/tdmpc2) · [Repo](https://github.com/nicklashansen/tdmpc2) · [Paper](https://huggingface.co/papers/2310.16828)
- **Discussion:** [1](https://github.com/nicklashansen/tdmpc2/issues/44) · [2](https://github.com/nicklashansen/tdmpc2/issues/52)
- **Popularity:** 1,011 GitHub stars · 16 Hugging Face likes · licence on record: mit
- **When not to use it, from the project's page** (picked by a model, not rewritten): “We do not expect our model checkpoints to generalize to new (unseen) tasks as is.” [source](https://huggingface.co/nicklashansen/tdmpc2)

### Tianshou

**library** · by Tsinghua University (thu-ml) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2018-04 · active

- **What it does:** PyTorch and Gymnasium RL library with value-based, policy-gradient, continuous-control, imitation and offline algorithms, vectorised environments and a high-level declarative API after a non-backward-compatible v2 rewrite.
- **Good at:** Broad algorithm coverage including offline RL, with fast vectorised rollouts.
- **Weak at:** v2 breaks older code; the PyPI release lags master per the README.
- **What people say:** Most-commented GitHub issues (read this pass): "RNN support" (55 comments); "assignment with heterogeneous batches" (44 comments); "How to support multi-agent reinforcement learning" (34 comments).
- **Links:** [Repo](https://github.com/thu-ml/tianshou)
- **Discussion:** [1](https://github.com/thu-ml/tianshou/issues/19) · [2](https://github.com/thu-ml/tianshou/issues/163)
- **Popularity:** 11,061 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Tianshou (天授) is a reinforcement learning (RL) library based on pure PyTorch and Gymnasium.” [source](https://github.com/thu-ml/tianshou)
- **Discussions that name it:** [1](https://github.com/thu-ml/tianshou/pull/912) · [2](https://github.com/thu-ml/tianshou/pull/970) · [3](https://github.com/thu-ml/tianshou/pull/122) · [4](https://github.com/thu-ml/tianshou/pull/915) · [5](https://github.com/thu-ml/tianshou/pull/261)

### TorchRL

**library** · by Meta / PyTorch · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2022-02 · active

- **What it does:** Modular PyTorch RL primitives on TensorDict (collectors, replay buffers, losses) with PPO, SAC, DQN, TD3, IQL, CQL, Decision Transformer, Dreamer, TD-MPC2 and GRPO and wrappers for Gymnasium, Brax, PettingZoo and OpenSpiel.
- **Good at:** Building custom RL pipelines in native PyTorch with swappable parts.
- **Weak at:** Released as a PyTorch beta feature so breaking changes can occur; steeper than SB3.
- **What people say:** Most-commented GitHub issues (read this pass): "\[Feature Request\] Examples Suggestion" (35 comments); "\[BUG\] Incorrect reset handling in collectors" (33 comments); "\[BUG\] Throughput vs Gym AsyncVectorEnv" (32 comments).
- **Links:** [Repo](https://github.com/pytorch/rl)
- **Discussion:** [1](https://github.com/pytorch/rl/issues/861) · [2](https://github.com/pytorch/rl/issues/937)
- **Popularity:** 3,645 GitHub stars · licence on record: MIT

### TRL (GRPO and PPO for language models)

**library** · by Hugging Face · set by the base model params · needs about 12 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2020-03 · active

- **What it does:** Library that trains transformer language models with reinforcement learning (PPO, GRPO and related methods) plus supervised and preference training.
- **Good at:** Reward-based post-training of small models on one consumer GPU with LoRA or quantised bases.
- **Weak at:** Only sub-2B models with adapters fit comfortably in 16 GB; generation during training is memory-hungry.
- **What people say:** Most-commented GitHub issues (read this pass): "DPO models generate multiple / corrupted responses" (58 comments); "Compute metrics for generation tasks in SFTTrainer" (51 comments); "example for "Fine-tuning 20B LLMs with RLHF on a 24GB consumer GPU"" (37 comments).
- **Links:** [Repo](https://github.com/huggingface/trl)
- **Discussion:** [1](https://github.com/huggingface/trl/issues/1025) · [2](https://github.com/huggingface/trl/issues/862)
- **Popularity:** 19,893 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “TRL is a cutting-edge library designed for post-training foundation models using advanced techniques like Supervised Fine-Tuning (SFT), Group Relative Policy Optimization (GRPO), and Direct Preference Optimization (DPO).” [source](https://github.com/huggingface/trl)

### Unity ML-Agents

**library** · by Unity Technologies · needs about 4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2017-09 · maintained

- **What it does:** Toolkit to use Unity games and simulations as RL and imitation-learning environments, with a Python trainer package.
- **Good at:** Training agents inside custom 3D game scenes.
- **Weak at:** Requires the Unity editor and version-matched Python packages.
- **What people say:** Most-commented GitHub issues (read this pass): "Editor crashes every time I try to play using an Internal brain type" (58 comments); "CoreBrainInternal.cs does not find namespace TensorFlow" (38 comments); "Tensorflow 1.8 & 1.9 suppport" (38 comments).
- **Links:** [Repo](https://github.com/Unity-Technologies/ml-agents)
- **Discussion:** [1](https://github.com/Unity-Technologies/ml-agents/issues/918) · [2](https://github.com/Unity-Technologies/ml-agents/issues/552)
- **Popularity:** 19,925 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46774273) · [2](https://news.ycombinator.com/item?id=43467571) · [3](https://news.ycombinator.com/item?id=28643070)

### Vowpal Wabbit (contextual bandits)

**library** · by VowpalWabbit community (originally Yahoo and Microsoft Research) · needs about 0.1 GB of memory (estimate) · runs on cpu, browser · licence: BSD-3-Clause · released 2009-07 · active

- **What it does:** C++ online-learning system with several contextual bandit algorithms and bindings for Python, Java, R, C# and WebAssembly; memory is bounded regardless of data size.
- **Good at:** Exploration policies for recommendation and personalisation with tiny memory.
- **Weak at:** Cryptic command-line style and feature hashing take learning.
- **What people say:** Most-commented GitHub issues (read this pass): "VWRegressor provides very different performance for loss_function = 'quant…" (56 comments); "JNI Layer throws Exceptions when close method is called in parallel ON DIF…" (50 comments); "Test don't pass on Mac OS 10.10" (43 comments).
- **Links:** [Repo](https://github.com/VowpalWabbit/vowpal_wabbit)
- **Discussion:** [1](https://github.com/VowpalWabbit/vowpal_wabbit/issues/3488) · [2](https://github.com/VowpalWabbit/vowpal_wabbit/issues/1300)
- **Popularity:** 8,750 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9834565) · [2](https://news.ycombinator.com/item?id=9351940) · [3](https://news.ycombinator.com/item?id=9351927)

### NetHack Learning Environment (NLE)

**library** · by Meta AI · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: NetHack General Public License · released 2020-03 · stale

- **What it does:** Gym environment wrapping NetHack, a notoriously hard roguelike, as an RL and language-agent benchmark; the repo is archived.
- **Good at:** Long-horizon, sparse-reward testing.
- **Weak at:** Archived since 2024; NetHack licence terms.
- **What people say:** Issues cover converting integer ids to words, building with Docker and the data folder name.
- **Links:** [Repo](https://github.com/facebookresearch/nle)
- **Discussion:** [1](https://github.com/facebookresearch/nle/issues/102) · [2](https://github.com/facebookresearch/nle/issues/208) · [3](https://github.com/facebookresearch/nle/issues/44)
- **Popularity:** 984 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44111501) · [2](https://news.ycombinator.com/item?id=33574756)

### OpenAI Gym, Baselines and Stable-Baselines (v2)

**library** · by OpenAI; Hill et al. · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT (Gym: custom permissive) · released 2016-04 · superseded

- **What it does:** The original RL environment API and reference algorithms; Gym was archived and Stable-Baselines (TensorFlow 1) stopped in 2022.
- **Good at:** Reading old tutorials and papers.
- **Weak at:** Archived or unmaintained; replaced by Gymnasium and Stable-Baselines3.
- **Research note (no link, unverified):** Gymnasium's README states it is the place where future maintenance will occur after OpenAI handed Gym over to an outside team.
- **Links:** [Repo](https://github.com/openai/gym) · [Home](https://github.com/Farama-Foundation/Gymnasium)
- **Popularity:** 37,230 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Gym is an open source Python library for developing and comparing reinforcement learning algorithms by providing a standard API to communicate between learning algorithms and environments, as well as a standard set of environments compliant with that API.” [source](https://github.com/openai/gym)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=35094056) · [2](https://news.ycombinator.com/item?id=35093314) · [3](https://github.com/openai/gym/pull/2727) · [4](https://github.com/openai/gym/issues/11) · [5](https://github.com/openai/gym/pull/2773) · [6](https://github.com/openai/gym/pull/2752)

## Where to watch

- github.com/Farama-Foundation
- github.com/DLR-RM/stable-baselines3
- r/reinforcementlearning
- RLC and NeurIPS proceedings
- Hugging Face Deep RL course
- github.com/PufferAI/PufferLib
