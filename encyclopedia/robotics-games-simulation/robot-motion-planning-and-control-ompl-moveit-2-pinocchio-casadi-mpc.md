# Robot motion planning and control (OMPL, MoveIt 2, Pinocchio, CasADi MPC)

*Family: [Robotics, games & simulation](README.md) · 14 entries · maturity: mature · researched 2026-12-10*

Classical solvers and libraries that compute collision-free robot motions, inverse kinematics, trajectories and optimal control, with no learned model.

**Uses:** Planning arm motions around obstacles in ROS 2; Inverse kinematics and whole-body control for humanoids; Model predictive control for vehicles and legged robots; Time-optimal trajectory smoothing in real time

## State of play

This category is almost entirely non-neural and mature. MoveIt 2 on top of OMPL is the default planning stack in ROS 2, Pinocchio supplies fast rigid-body kinematics and dynamics, and CasADi with solvers like acados and OSQP is how most people write nonlinear MPC. The recent change is GPU and SIMD acceleration: NVIDIA cuRobo plans in milliseconds on a GPU and VAMP uses SIMD CPU instructions, and Python-friendly differentiable IK libraries (PyRoki, mink) are gaining use alongside learned policies. Everything here fits in 16 GB; only cuRobo needs an NVIDIA GPU.

## What's still missing

Learned planners are research-only and rarely beat classical solvers in practice; no widely adopted open neural motion planner exists.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [acados](#acados) | library | 0.2 GB | ≤16 GB | cpu, mcu | BSD-2-Clause | active |
| [CasADi](#casadi) | library | 0.5 GB | ≤16 GB | cpu | LGPL-3.0 | active |
| [Crocoddyl](#crocoddyl) | library | 0.5 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [cuRobo](#curobo) | library | 4 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [do-mpc and OSQP](#do-mpc-and-osqp) | library | 0.2 GB | ≤16 GB | cpu, mcu | LGPL-3.0 (do-mpc); Apache-2.0 (OSQP) | active |
| [Drake](#drake) | library | 1 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [MoveIt 2](#moveit-2) | library | 1 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [Nav2](#nav2) | library | 1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [OMPL (Open Motion Planning Library)](#ompl-open-motion-planning-library) | library | 0.5 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [Pinocchio](#pinocchio) | library | 0.5 GB | ≤16 GB | cpu | BSD-2-Clause | active |
| [PyRoki and mink](#pyroki-and-mink) | library | 1 GB | ≤16 GB | cpu, nvidia | MIT (PyRoki), Apache-2.0 (mink) | active |
| [RoboPlan](#roboplan) | library | ? | ? | cpu | MIT | active |
| [Ruckig](#ruckig) | library | 0.1 GB | ≤16 GB | cpu, mcu | MIT (community version) | active |
| [VAMP (Vector-Accelerated Motion Planning)](#vamp-vector-accelerated-motion-planning) | library | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | active |

## Entries

### acados

**library** · by University of Freiburg (Moritz Diehl group) and contributors · needs about 0.2 GB of memory (estimate) · runs on cpu, mcu · licence: BSD-2-Clause · released 2016-04 · active

- **What it does:** Fast embedded solvers for nonlinear optimal control and MPC, with a CasADi interface and generated C code for real-time controllers.
- **Good at:** Microsecond-to-millisecond MPC on embedded hardware.
- **Weak at:** Build and modelling complexity; works best with CasADi models.
- **What people say:** A commenter cites acados as the kind of project that solves optimisation problems fast enough for real-time decisions, and says it motivated their own Python-to-C project.
- **Links:** [Repo](https://github.com/acados/acados) · [Home](https://docs.acados.org/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=29258628)
- **Popularity:** 1,541 GitHub stars
- **Discussions that name it:** [1](https://github.com/acados/acados/pull/1622)

### CasADi

**library** · by KU Leuven and contributors · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: LGPL-3.0 · released 2012-10 · active

- **What it does:** A symbolic framework with automatic differentiation for nonlinear optimisation; the standard way to write MPC and trajectory optimisation problems in Python, C++ or MATLAB, calling solvers like IPOPT.
- **Good at:** Concise problem formulation and exact derivatives; code generation for embedded solvers.
- **Weak at:** Learning curve in modelling; embedded deployment usually needs acados or code generation.
- **What people say:** The big discussion threads are about language bindings (a Julia thread is the largest) and API tidying.
- **Links:** [Repo](https://github.com/casadi/casadi) · [Home](https://web.casadi.org/)
- **Discussion:** [1](https://github.com/casadi/casadi/issues/1105)
- **Popularity:** 2,338 GitHub stars · licence on record: LGPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47033375) · [2](https://news.ycombinator.com/item?id=45940331) · [3](https://news.ycombinator.com/item?id=45104299)

### Crocoddyl

**library** · by LAAS-CNRS / INRIA · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2019-06 · active

- **What it does:** Optimal control for robots under contact sequences using differential dynamic programming on top of Pinocchio.
- **Good at:** Contact-rich legged and humanoid trajectory optimisation and MPC.
- **Weak at:** Specialised; needs Pinocchio knowledge.
- **Research note (no link, unverified):** Used by humanoid and legged research groups as the model-based counterpart to RL.
- **Links:** [Repo](https://github.com/loco-3d/crocoddyl)
- **Popularity:** 1,338 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “Crocoddyl is an optimal control library for robot control under contact sequence.” [source](https://github.com/loco-3d/crocoddyl)
- **Discussions that name it:** [1](https://github.com/loco-3d/crocoddyl/pull/960) · [2](https://github.com/loco-3d/crocoddyl/pull/758) · [3](https://github.com/loco-3d/crocoddyl/issues/588) · [4](https://github.com/loco-3d/crocoddyl/pull/695) · [5](https://github.com/loco-3d/crocoddyl/pull/1080)

### cuRobo

**library** · by NVIDIA · needs about 4 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2023-10 · active

- **What it does:** GPU-accelerated inverse kinematics, collision checking, trajectory optimisation and motion generation for manipulators that plans in milliseconds.
- **Good at:** Very fast planning and batched IK on an NVIDIA GPU; used inside Isaac Sim and Isaac ROS (cuMotion).
- **Weak at:** NVIDIA only; CUDA-architecture build errors are common on new GPUs.
- **What people say:** Common issues are Docker with Isaac Sim, nvrtc errors for newer GPU architectures and configuring new robots such as mobile manipulators.
- **Links:** [Repo](https://github.com/NVlabs/curobo) · [Home](https://curobo.org/)
- **Discussion:** [1](https://github.com/NVlabs/curobo/issues/87) · [2](https://github.com/NVlabs/curobo/issues/16)
- **Popularity:** 2,062 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Collision-free motion generation combining IK, geometric planning, and trajectory optimization.” [source](https://github.com/NVlabs/curobo)
- **Discussions that name it:** [1](https://github.com/NVlabs/curobo/issues/119) · [2](https://github.com/NVlabs/curobo/issues/61) · [3](https://github.com/NVlabs/curobo/issues/39)

### do-mpc and OSQP

**library** · by TU Dortmund (do-mpc); Oxford (OSQP) · needs about 0.2 GB of memory (estimate) · runs on cpu, mcu · licence: LGPL-3.0 (do-mpc); Apache-2.0 (OSQP) · released 2015-05 · active

- **What it does:** do-mpc is a Python MPC toolbox on CasADi; OSQP is a fast quadratic-programming solver used by many robot controllers.
- **Good at:** do-mpc: quick prototyping of MPC; OSQP: embedded QP solves.
- **Weak at:** do-mpc is not tuned for hard real time; OSQP handles convex QPs only.
- **Research note (no link, unverified):** OSQP is embedded in many humanoid and legged robot controllers as the QP back end.
- **Links:** [Repo](https://github.com/do-mpc/do-mpc) · [Home](https://github.com/osqp/osqp)
- **Popularity:** 1,485 GitHub stars · licence on record: LGPL-3.0

### Drake

**library** · by Toyota Research Institute · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2014-01 · active

- **What it does:** A model-based design toolbox: multibody dynamics, optimisation-based planning and control, geometry and a simulator with a Python API.
- **Good at:** Rigorous optimisation-based motion planning and control with a consistent model.
- **Weak at:** Steeper learning curve than ROS-centred stacks.
- **Research note (no link, unverified):** Widely used in academic robotics courses for planning and control.
- **Links:** [Repo](https://github.com/RobotLocomotion/drake) · [Home](https://drake.mit.edu/)
- **Popularity:** 4,266 GitHub stars
- **Discussions that name it:** [1](https://github.com/RobotLocomotion/drake/pull/7323) · [2](https://github.com/RobotLocomotion/drake/pull/6038)

### MoveIt 2

**library** · by PickNik / MoveIt community · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2019-02 · active

- **What it does:** The ROS 2 manipulation framework combining planning (OMPL, Pilz, CHOMP), kinematics, collision checking, servoing and grasping pipelines.
- **Good at:** The default integrated stack for industrial and research arms in ROS 2.
- **Weak at:** Large configuration surface and steep setup; Python bindings and servoing have been repeatedly refactored.
- **What people say:** The longest GitHub threads are the servo refactor, a command queue to account for latency and the moveit_py Python bindings, showing where users feel friction.
- **Links:** [Repo](https://github.com/moveit/moveit2) · [Home](https://moveit.ai/)
- **Discussion:** [1](https://github.com/moveit/moveit2/pull/2224) · [2](https://github.com/moveit/moveit2/pull/1546)
- **Popularity:** 2,136 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/moveit/moveit2/pull/2594)

### Nav2

**library** · by Open Navigation / Steve Macenski · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2018-05 · active

- **What it does:** The ROS 2 navigation framework: costmaps, global and local planners, behaviour trees and recovery behaviours for mobile robots.
- **Good at:** Mobile-robot navigation that works with many sensor setups.
- **Weak at:** Large configuration surface; tuning controllers is empirical.
- **Research note (no link, unverified):** The standard answer to 'how do I navigate a wheeled robot in ROS 2'.
- **Links:** [Repo](https://github.com/ros-navigation/navigation2) · [Home](https://nav2.org/)
- **Popularity:** 5,138 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48094133) · [2](https://news.ycombinator.com/item?id=47340962)

### OMPL (Open Motion Planning Library)

**library** · by Rice University (Kavraki Lab) and contributors · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2014-05 · active

- **What it does:** A collection of sampling-based planners (RRT, PRM, RRT* and many variants) that plan in any configuration space you define.
- **Good at:** The standard planner backend; very flexible state spaces and a huge algorithm catalogue.
- **Weak at:** Solutions are not smooth or optimal by default and planning time varies; you must supply collision checking.
- **What people say:** The tracker is mostly algorithm pull requests (informed RRT*, experience-based planning); practitioners treat it as infrastructure rather than something they tune.
- **Links:** [Repo](https://github.com/ompl/ompl) · [Home](https://ompl.kavrakilab.org/)
- **Discussion:** [1](https://github.com/ompl/ompl/pull/56)
- **Popularity:** 2,216 GitHub stars
- **Discussions that name it:** [1](https://github.com/ompl/ompl/pull/40)

### Pinocchio

**library** · by INRIA / LAAS-CNRS (Stack of Tasks) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: BSD-2-Clause · released 2014-10 · active

- **What it does:** A fast C++/Python library for rigid-body kinematics and dynamics with analytical derivatives, used as the model layer under many controllers.
- **Good at:** Speed and derivatives for optimal control and whole-body control; widely used by humanoid and legged robot teams.
- **Weak at:** A library, not a planner; you build planning and control on top of it.
- **What people say:** The development queue is about new joint types (mimic, ellipsoid) and a model graph, indicating an engaged developer base.
- **Links:** [Repo](https://github.com/stack-of-tasks/pinocchio)
- **Discussion:** [1](https://github.com/stack-of-tasks/pinocchio/pull/2441)
- **Popularity:** 3,900 GitHub stars · licence on record: BSD-2-Clause
- **Discussions that name it:** [1](https://github.com/stack-of-tasks/pinocchio/pull/302)

### PyRoki and mink

**library** · by UC Berkeley (PyRoki); Kevin Zakka (mink) · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT (PyRoki), Apache-2.0 (mink) · released 2024-02 · active

- **What it does:** Python inverse-kinematics toolkits: PyRoki is a JAX-based modular robot kinematic optimiser, mink is differential IK built on MuJoCo.
- **Good at:** Simple Python IK for retargeting and teleoperation of humanoids and arms.
- **Weak at:** No built-in global motion planning; singularity handling needs care.
- **What people say:** PyRoki's tracker has a thread on singularity handling; mink is often recommended as the easy IK layer for MuJoCo scripts.
- **Links:** [Repo](https://github.com/chungmin99/pyroki) · [Home](https://github.com/kevinzakka/mink)
- **Discussion:** [1](https://github.com/chungmin99/pyroki/issues/6)
- **Popularity:** 1,828 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “PyRoki is a modular, extensible, and cross-platform toolkit for kinematic optimization, all in Python.” [source](https://github.com/chungmin99/pyroki)
- **Discussions that name it:** [1](https://github.com/chungmin99/pyroki/issues/12) · [2](https://github.com/chungmin99/pyroki/pull/66)

### RoboPlan

**library** · by Open Planning (open-planning project) · memory need unknown · runs on cpu · licence: MIT · released 2026-07 · active

- **What it does:** A robot motion planning library built on Pinocchio, distributed as a Python package and as a ROS package. Its ROS index entry marks it as an experimental repository with breaking changes expected before version 1.0.
- **Good at:** Kinematics-based motion planning on top of the Pinocchio model representation, installable from PyPI.
- **Weak at:** Young project with frequent version changes; little independent use is visible in the sources checked.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://index.ros.org/p/roboplan/)

### Ruckig

**library** · by Lars Berscheid · needs about 0.1 GB of memory (estimate) · runs on cpu, mcu · licence: MIT (community version) · released 2020-12 · active

- **What it does:** Real-time, jerk-limited, time-optimal trajectory generation that turns a target state into a smooth motion each control cycle.
- **Good at:** Online trajectory generation that reacts to target changes instantly.
- **Weak at:** Only generates motion profiles, not collision-free paths.
- **What people say:** One commenter finds its waypoint handling odd and describes it as cloud-based, while another wants jerk-limited planning that respects position constraints. A GitHub user asks for a new ROS release, since the ROS package lags behind recent fixes.
- **Links:** [Repo](https://github.com/pantor/ruckig)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40735906) · [2](https://github.com/pantor/ruckig/issues/137)
- **Popularity:** 1,468 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Ruckig generates trajectories on-the-fly, allowing robots and machines to react instantaneously to sensor input.” “Ruckig calculates a trajectory to a *target* waypoint (with position, velocity, and acceleration) starting from *any* initial state limited by velocity, acceleration, and jerk constraints.” [source](https://github.com/pantor/ruckig)
- **Discussions that name it:** [1](https://github.com/pantor/ruckig/issues/40) · [2](https://github.com/pantor/ruckig/issues/118)

### VAMP (Vector-Accelerated Motion Planning)

**library** · by Rice University (Kavraki Lab) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2024-01 · active

- **What it does:** SIMD-accelerated sampling-based planning that finds arm motions in microseconds to milliseconds on an ordinary CPU.
- **Good at:** Planning speed without a GPU.
- **Weak at:** Smaller ecosystem than OMPL; limited to supported robot models.
- **Research note (no link, unverified):** Mentioned as a CPU alternative to GPU planners such as cuRobo.
- **Links:** [Repo](https://github.com/KavrakiLab/vamp)
- **Popularity:** 511 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/KavrakiLab/vamp/pull/55) · [2](https://github.com/KavrakiLab/vamp/pull/95)

## Where to watch

- moveit/moveit2
- KavrakiLab
- stack-of-tasks / loco-3d
- NVIDIA-ISAAC-ROS cuMotion
- ROS Discourse
- r/ROS
