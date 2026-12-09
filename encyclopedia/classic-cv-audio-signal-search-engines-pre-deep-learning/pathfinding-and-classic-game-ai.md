# Pathfinding and classic game AI

*Family: [Classic CV, audio signal & search engines (pre-deep-learning)](README.md) · 24 entries · maturity: mature · researched 2026-12-02*

Move characters and make game decisions with classic algorithms: A* and jump-point search on grids, navigation meshes, steering and collision avoidance, behaviour trees, planners and multi-agent path planning.

**Uses:** NPC movement through levels (grid and navmesh pathfinding); Crowd and collision avoidance for many agents; Behaviour trees for NPC and robot decisions; Multi-agent path finding in warehouses and strategy games; Robot navigation stacks and classical planning

## State of play

This is the most settled category: Recast and Detour are the industry-standard navmesh generator and path query library behind Unity, Unreal, Godot and O3DE navigation, while grid pathfinding libraries (PathFinding.js, EasyStar.js, the Rust pathfinding crate and Godot's built-in AStarGrid2D) cover simpler games. Behaviour trees have become the default decision structure, with BehaviorTree.CPP (used widely in ROS 2 robotics), py_trees and Beehave for Godot. Local collision avoidance (RVO2/ORCA) and multi-agent path finding (PIBT, LaCAM) handle crowds and fleets, and Fast Downward is the standard classical planner for goal-driven AI. Everything runs on a CPU in kilobytes to megabytes. The main concerns are maintenance and edge cases: Recast's top issues are crashes and hangs in Detour path queries and a past call for new maintainers, PathFinding.js has an old CI setup, and some research code (LaCAM2) points users to refactored successors. Learned game AI (ML-Agents, Godot RL Agents) exists but is a separate story.

## What's still missing

A Unity GOAP library (crashkonijn/GOAP) and Godot behaviour trees (LimboAI) were added in pass two; no verified open utility-AI library and no HTN library were found. Road-routing engines were added here as large-graph pathfinding.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [A* Pathfinding Project](#a-pathfinding-project) | tool-app | 0.1 GB | ≤16 GB | cpu, phone | Proprietary Unity asset: free edition plus a paid Pro edition on the Unity Asset Store; exact terms were not on the page opened | active |
| [Beehave](#beehave) | library | 50 MB | ≤16 GB | cpu, phone, browser | MIT | active |
| [BehaviorTree.CPP](#behaviortreecpp) | library | 50 MB | ≤16 GB | cpu, mcu | MIT | active |
| [EasyStar.js](#easystarjs) | library | 10 MB | ≤16 GB | cpu, browser, phone | MIT | maintained |
| [Fast Downward](#fast-downward) | library | 1 GB | ≤16 GB | cpu | GPL-3.0-or-later | active |
| [GOAP (crashkonijn)](#goap-crashkonijn) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Godot AStarGrid2D and NavigationServer](#godot-astargrid2d-and-navigationserver) | library | 50 MB | ≤16 GB | cpu, phone, browser | MIT (Godot engine; from prior knowledge, the docs page did not state it) | active |
| [GraphHopper](#graphhopper) | library | 2 GB | ≤16 GB | cpu, phone | Apache-2.0 | active |
| [HOG2 and the Moving AI benchmarks](#hog2-and-the-moving-ai-benchmarks) | library | 0.5 GB | ≤16 GB | cpu | MIT (code); Open Data Commons Attribution License (benchmark data) | maintained |
| [LimboAI](#limboai) | library | 0.1 GB | ≤16 GB | cpu, mcu | MIT | active |
| [Nav2](#nav2) | library | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 (from prior knowledge; the page opened did not name it) | active |
| [OMPL (Open Motion Planning Library)](#ompl-open-motion-planning-library) | library | 0.5 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [OSRM](#osrm) | library | 4 GB | ≤16 GB | cpu | BSD-2-Clause | active |
| [pathfinding (Rust crate)](#pathfinding-rust-crate) | library | 10 MB | ≤16 GB | cpu, browser, mcu | Apache-2.0 or MIT | active |
| [py_trees](#py_trees) | library | 50 MB | ≤16 GB | cpu | BSD-style (the page opened did not state the licence; check the repo) | active |
| [Pyperplan](#pyperplan) | library | 0.1 GB | ≤16 GB | cpu | GPL-3.0 | maintained |
| [PythonRobotics](#pythonrobotics) | library | 0.2 GB | ≤16 GB | cpu | MIT | active |
| [Recast Navigation (Recast and Detour)](#recast-navigation-recast-and-detour) | library | 50 MB | ≤16 GB | cpu, phone | Zlib | active |
| [RVO2 (ORCA collision avoidance)](#rvo2-orca-collision-avoidance) | library | 50 MB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [Unified Planning](#unified-planning) | library | 0.2 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Valhalla](#valhalla) | library | 2 GB | ≤16 GB | cpu | MIT | active |
| [gdx-ai](#gdx-ai) | library | 0.1 GB | ≤16 GB | cpu, phone, browser | Apache-2.0 | stale |
| [LaCAM2 and PIBT2 (multi-agent path finding)](#lacam2-and-pibt2-multi-agent-path-finding) | library | 0.1 GB | ≤16 GB | cpu | MIT | stale |
| [PathFinding.js](#pathfindingjs) | library | 10 MB | ≤16 GB | cpu, browser, phone | MIT | stale |

## Entries

### A* Pathfinding Project

**tool-app** · by Aron Granberg · needs about 0.1 GB of memory (estimate) · runs on cpu, phone · licence: Proprietary Unity asset: free edition plus a paid Pro edition on the Unity Asset Store; exact terms were not on the page opened · released 2010 · active

- **What it does:** Pathfinding package for Unity with grid and recast navmesh graphs, navmesh cutting for dynamic obstacles and local avoidance (some features are Pro only).
- **Good at:** A fast, popular alternative to Unity's built-in navigation.
- **Weak at:** Unity only; paid for the full feature set.
- **Research note (no link, unverified):** Reviews call the full version pretty expensive and mention it for navmesh cutting and recast graphs.
- **Links:** [Home](https://arongranberg.com/astar/)

### Beehave

**library** · by bitbrain · needs about 50 MB of memory (estimate) · runs on cpu, phone, browser · licence: MIT · released 2021 · active

- **What it does:** Godot behaviour-tree addon where trees are nodes in the scene tree, with a runtime debug view and performance monitors; branches for Godot 3.x, 4.0, 4.1 and 4.5+.
- **Good at:** NPC and boss AI inside Godot.
- **Weak at:** Tied to Godot version branches.
- **What people say:** One user says they have been enjoying it for creating AI, but found it messy to reuse its nodes for player controls and asked for a parallel composite. Others asked for a random composite and reported a parse error on first load in Godot 4.2.1.
- **Links:** [Repo](https://github.com/bitbrain/beehave)
- **Discussion:** [1](https://github.com/bitbrain/beehave/issues/58) · [2](https://github.com/bitbrain/beehave/issues/74) · [3](https://github.com/bitbrain/beehave/issues/270) · [4](https://github.com/bitbrain/beehave/pull/134)
- **Popularity:** 3,338 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Beehave is a powerful addon for Godot Engine that enables you to create robust AI systems using behavior trees.” [source](https://github.com/bitbrain/beehave)
- **When to use it, from the project's page** (picked by a model, not rewritten): “With Beehave, you can easily design complex NPC behaviors, build challenging boss battles, and create other advanced setups with ease.” [source](https://github.com/bitbrain/beehave)

### BehaviorTree.CPP

**library** · by Davide Faconti and contributors · needs about 50 MB of memory (estimate) · runs on cpu, mcu · licence: MIT · released 2018 · active

- **What it does:** C++17 behaviour-tree framework mainly for robotics and games: XML-defined trees loaded at runtime, asynchronous and concurrent nodes, typed dataflow and logging; Groot2 is the visual editor; version 4.9 current with a 3.8 branch for fixes only.
- **Good at:** Robot and game decision logic with ROS 2 build support and tooling.
- **Weak at:** Commercial support is through the primary author; learning curve for XML and ports.
- **What people say:** Robotics users migrating from ROS SMACH ask how preemption and master-action semantics map onto it, and a v3.8 user hit port remapping errors inside nested subtrees. Contributors have proposed a delay decorator and a rework of how ports work with abstract blackboards.
- **Links:** [Repo](https://github.com/BehaviorTree/BehaviorTree.CPP) · [Home](https://www.behaviortree.dev)
- **Discussion:** [1](https://github.com/BehaviorTree/BehaviorTree.CPP/issues/563) · [2](https://github.com/BehaviorTree/BehaviorTree.CPP/issues/106) · [3](https://github.com/BehaviorTree/BehaviorTree.CPP/issues/41) · [4](https://github.com/BehaviorTree/BehaviorTree.CPP/pull/182)
- **Popularity:** 4,325 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=33314949)

### EasyStar.js

**library** · by Bryce Neal · needs about 10 MB of memory (estimate) · runs on cpu, browser, phone · licence: MIT · released 2012 · maintained

- **What it does:** Asynchronous A* pathfinding for JavaScript, about 7 KB, with diagonals, tile and point costs, directional conditions and path cancellation; has a Phaser plugin.
- **Good at:** Keeping the game loop smooth by spreading path search across frames (setIterationsPerCalculation).
- **Weak at:** Grid-only; findPath only queues a request and you must call calculate() yourself.
- **What people say:** Contributors have added features games need, such as directional tile conditions, cancelling a path request when an actor dies or changes destination, and TypeScript typings. A benchmark suite covers maze-like and open-field searches.
- **Links:** [Repo](https://github.com/prettymuchbryce/easystarjs)
- **Discussion:** [1](https://github.com/prettymuchbryce/easystarjs/pull/39) · [2](https://github.com/prettymuchbryce/easystarjs/pull/47) · [3](https://github.com/prettymuchbryce/easystarjs/pull/38) · [4](https://github.com/prettymuchbryce/easystarjs/pull/48)
- **Popularity:** 1,935 GitHub stars · licence on record: MIT

### Fast Downward

**library** · by AIBasel / Malte Helmert and contributors · needs about 1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0-or-later · released 2003 · active

- **What it does:** Domain-independent classical planner (used for goal-oriented NPC planning ideas and research): you describe actions and goals and it searches for an action sequence; C++ with Python driver.
- **Good at:** Goal-driven planning research and as the reference for GOAP-like ideas.
- **Weak at:** Not made for real-time games; GPL; academic input format.
- **Research note (no link, unverified):** Maintainers advise using the latest release rather than main; copyright notices run through 2026.
- **Links:** [Repo](https://github.com/aibasel/downward)
- **Popularity:** 412 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Fast Downward is a domain-independent classical planning system.” [source](https://github.com/aibasel/downward)

### GOAP (crashkonijn)

**library** · by Kees (crashkonijn) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2017-09 · active

- **What it does:** Multi-threaded goal-oriented action planning (GOAP) system for Unity, which fills the GOAP gap noted by the first pass.
- **Good at:** Planner with sensors, goals and actions; multi-threaded.
- **Weak at:** Unity only; GC-allocation and heuristics questions recur.
- **What people say:** Issues cover GC pressure, heuristics changes and sensor bugs, which suggests production use.
- **Links:** [Repo](https://github.com/crashkonijn/GOAP)
- **Discussion:** [1](https://github.com/crashkonijn/GOAP/issues/152) · [2](https://github.com/crashkonijn/GOAP/issues/170)
- **Popularity:** 1,783 GitHub stars · licence on record: Apache-2.0

### Godot AStarGrid2D and NavigationServer

**library** · by Godot Engine · needs about 50 MB of memory (estimate) · runs on cpu, phone, browser · licence: MIT (Godot engine; from prior knowledge, the docs page did not state it) · released 2023 · active

- **What it does:** Godot's built-in grid A* (AStarGrid2D with Euclidean, Manhattan, Octile and Chebyshev heuristics and four diagonal modes) and NavigationServer2D/3D with navmeshes (NavigationRegion, NavigationLink) plus agent avoidance via NavigationAgent and NavigationObstacle.
- **Good at:** Zero-dependency navigation inside Godot for tile maps or navmeshes.
- **Weak at:** Only inside Godot; links need custom movement scripts; obstacles influence avoidance, not pathfinding.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://docs.godotengine.org/en/stable/classes/class_astargrid2d.html)

### GraphHopper

**library** · by GraphHopper GmbH · needs about 2 GB of memory (estimate) · runs on cpu, phone · licence: Apache-2.0 · released 2012-02 · active

- **What it does:** Java routing engine for OpenStreetMap with flexible and speed modes, also usable on Android.
- **Good at:** Easy to embed; good docs.
- **Weak at:** Planet-scale needs more than 16 GB.
- **What people say:** Users of this routing engine have written custom weighting profiles, first through YAML configuration and later through Janino scripting. The move to Janino came with a breaking change to the profile format, which was also the case when the format changed in version 3.0.
- **Links:** [Repo](https://github.com/graphhopper/graphhopper)
- **Discussion:** [1](https://github.com/graphhopper/graphhopper/pull/1841) · [2](https://github.com/graphhopper/graphhopper/pull/2209)
- **Popularity:** 6,844 GitHub stars · licence on record: Apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Use isochrones to calculate and visualize the reachable area for a certain travel mode.” [source](https://github.com/graphhopper/graphhopper)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9062445) · [2](https://news.ycombinator.com/item?id=9672065)

### HOG2 and the Moving AI benchmarks

**library** · by Nathan Sturtevant (Moving AI Lab) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT (code); Open Data Commons Attribution License (benchmark data) · released 2010 · maintained

- **What it does:** HOG2 is a pathfinding and search testbed and visualisation suite with a tile-based simulator for RTS-like environments; the Moving AI site distributes standard grid, 3D voxel and multi-agent benchmark maps.
- **Good at:** Comparing and visualising pathfinding algorithms on shared maps.
- **Weak at:** Docs are partly outdated and Windows build instructions are a TODO.
- **What people say:** Users have hit Windows problems from asterisks in build file names and asked whether A* stopping silently after 10M expansions in TemplateAStar was intended. Most maps were removed from the repo, with a proposal to fetch them by script instead.
- **Links:** [Repo](https://github.com/nathansttt/hog2) · [Home](https://movingai.com/benchmarks/)
- **Discussion:** [1](https://github.com/MovingAILab/hog2/issues/83) · [2](https://github.com/MovingAILab/hog2/issues/62) · [3](https://github.com/MovingAILab/hog2/issues/119)
- **Popularity:** 129 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/MovingAILab/hog2/pull/80) · [2](https://github.com/MovingAILab/hog2/issues/57)

### LimboAI

**library** · by limbonaut · needs about 0.1 GB of memory (estimate) · runs on cpu, mcu · licence: MIT · released 2023-07 · active

- **What it does:** Godot 4 module and GDExtension adding behaviour trees and hierarchical state machines with a visual editor.
- **Good at:** Visual tree editor, blackboard, tight Godot integration.
- **Weak at:** Godot-only; GDExtension binaries missing on some Linux setups.
- **What people say:** Issues show it is actively used; typical problems are missing .so on Linux and editor features.
- **Links:** [Repo](https://github.com/limbonaut/limboai)
- **Discussion:** [1](https://github.com/limbonaut/limboai/issues/119)
- **Popularity:** 3,162 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43982646)

### Nav2

**library** · by Open Navigation LLC and ROS community · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 (from prior knowledge; the page opened did not name it) · released 2019 · active

- **What it does:** ROS 2 navigation framework with NavFn, Smac and Theta* planners plus behaviour-tree packages (nav2_behavior_tree, nav2_bt_navigator).
- **Good at:** Full robot navigation stack with behaviour-tree orchestration.
- **Weak at:** Needs ROS 2; heavy for pure games.
- **What people say:** Contributors have added a collision monitor node, costmap filters for keep-out zones and speed limits, a noise filtering layer, a 3D point cloud map server and a lazy Theta* planner.
- **Links:** [Repo](https://github.com/ros-navigation/navigation2) · [Home](https://nav2.org)
- **Discussion:** [1](https://github.com/ros-navigation/navigation2/pull/2982) · [2](https://github.com/ros-navigation/navigation2/pull/1882) · [3](https://github.com/ros-navigation/navigation2/pull/2567) · [4](https://github.com/ros-navigation/navigation2/pull/1839)
- **Popularity:** 5,138 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48094133) · [2](https://news.ycombinator.com/item?id=47340962)

### OMPL (Open Motion Planning Library)

**library** · by Rice University / Kavraki Lab · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2010 · active

- **What it does:** Sampling-based motion planning library (RRT, PRM and variants) used under MoveIt.
- **Good at:** Large algorithm collection with Python bindings.
- **Weak at:** Needs a collision checker supplied by the user.
- **What people say:** Contributors have added informed RRT* and informed sampling, multilevel planning, and Python bindings that cover most of the C++ API.
- **Links:** [Repo](https://github.com/ompl/ompl) · [Home](https://ompl.kavrakilab.org/)
- **Discussion:** [1](https://github.com/ompl/ompl/pull/56) · [2](https://github.com/ompl/ompl/pull/49) · [3](https://github.com/ompl/ompl/pull/791) · [4](https://github.com/ompl/ompl/pull/1442)
- **Popularity:** 2,216 GitHub stars
- **Discussions that name it:** [1](https://github.com/ompl/ompl/pull/40)

### OSRM

**library** · by Project OSRM · needs about 4 GB of memory (estimate) · runs on cpu · licence: BSD-2-Clause · released 2011-09 · active

- **What it does:** Fast C++ road-routing engine using contraction hierarchies on OpenStreetMap data.
- **Good at:** Very fast queries once data is preprocessed.
- **Weak at:** Preprocessing a large region is memory-hungry; planet-scale does not fit 16 GB.
- **What people say:** Contributors have added Windows compatibility patches, distance output for the table service, and travel-mode handling so instructions can say when to push a bike or take a ferry.
- **Links:** [Repo](https://github.com/Project-OSRM/osrm-backend)
- **Discussion:** [1](https://github.com/Project-OSRM/osrm-backend/pull/998) · [2](https://github.com/Project-OSRM/osrm-backend/pull/2764) · [3](https://github.com/Project-OSRM/osrm-backend/pull/1154) · [4](https://github.com/Project-OSRM/osrm-backend/pull/3211)
- **Popularity:** 8,263 GitHub stars · licence on record: BSD-2-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “High performance routing engine written in C++ designed to run on OpenStreetMap data.” [source](https://github.com/Project-OSRM/osrm-backend)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9664513) · [2](https://news.ycombinator.com/item?id=9661800)

### pathfinding (Rust crate)

**library** · by Samuel Tardieu and contributors · needs about 10 MB of memory (estimate) · runs on cpu, browser, mcu · licence: Apache-2.0 or MIT · released 2016 · active

- **What it does:** Rust crate with A*, Dijkstra, BFS, DFS, Edmonds-Karp max-flow and Kuhn-Munkres assignment, generic over node types.
- **Good at:** Embedding generic graph search in Rust games and tools.
- **Weak at:** No navmesh or 3D support; general graph algorithms rather than game-specific ones.
- **What people say:** Contributors have added bidirectional BFS, a Kruskal algorithm and IDDFS, and one said they wrote bidirectional BFS for a side project because the crate lacked it. A change made compilation faster by building ndarray only when Edmonds-Karp is used.
- **Links:** [Repo](https://github.com/evenfurther/pathfinding)
- **Discussion:** [1](https://github.com/evenfurther/pathfinding/pull/641) · [2](https://github.com/evenfurther/pathfinding/pull/176) · [3](https://github.com/evenfurther/pathfinding/pull/19) · [4](https://github.com/evenfurther/pathfinding/pull/133)
- **Popularity:** 1,089 GitHub stars
- **Discussions that name it:** [1](https://github.com/evenfurther/pathfinding/pull/706)

### py_trees

**library** · by Splintered Reality (Daniel Stonier) · needs about 50 MB of memory (estimate) · runs on cpu · licence: BSD-style (the page opened did not state the licence; check the repo) · released 2014 · active

- **What it does:** Python behaviour trees with sequences, selectors, parallels, decorators, blackboards, a ports API with XML parsing and ASCII or dot rendering; ROS 2 integration is in the separate py_trees_ros.
- **Good at:** Medium-sized decision engines for robots and simulations in Python.
- **Weak at:** Linux and Mac tested; Windows 'YMMV'.
- **What people say:** Contributors added typed input and output ports with an experimental XML parser meant to read BehaviorTree.CPP-compatible files, plus new parallel policies and a ForEach decorator. One PR reworked decorators to stop running children on success or failure, which changes earlier behaviour.
- **Links:** [Repo](https://github.com/splintered-reality/py_trees)
- **Discussion:** [1](https://github.com/splintered-reality/py_trees/pull/487) · [2](https://github.com/splintered-reality/py_trees/pull/125) · [3](https://github.com/splintered-reality/py_trees/pull/498) · [4](https://github.com/splintered-reality/py_trees/pull/476)
- **Popularity:** 656 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “PyTrees is a Python implementation of behaviour trees designed to facilitate the rapid development of medium sized decision making engines for use in fields like robotics.” [source](https://github.com/splintered-reality/py_trees)
- **When to use it, from the project's page** (picked by a model, not rewritten): “PyTrees is a Python implementation of behaviour trees designed to facilitate the rapid development of medium sized decision making engines for use in fields like robotics.” [source](https://github.com/splintered-reality/py_trees)

### Pyperplan

**library** · by Albert-Ludwigs-Universitat Freiburg (aibasel) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2020-02 · maintained

- **What it does:** Lightweight PDDL planner written in pure Python for teaching and experiments.
- **Good at:** Readable code; supports several heuristics.
- **Weak at:** Slow compared to Fast Downward.
- **What people say:** Users note it lacks a setup.py for installation, negative preconditions and the :equality keyword. One report says enforced hill-climbing with hadd returns unsolvable on an airport task where other configurations find a solution.
- **Links:** [Repo](https://github.com/aibasel/pyperplan)
- **Discussion:** [1](https://github.com/aibasel/pyperplan/issues/4) · [2](https://github.com/aibasel/pyperplan/issues/3) · [3](https://github.com/aibasel/pyperplan/issues/13) · [4](https://github.com/aibasel/pyperplan/issues/8)
- **Popularity:** 130 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Pyperplan is a lightweight STRIPS planner written in Python.” [source](https://github.com/aibasel/pyperplan)
- **Discussions that name it:** [1](https://github.com/aibasel/pyperplan/issues/21) · [2](https://github.com/aibasel/pyperplan/issues/18)

### PythonRobotics

**library** · by Atsushi Sakai · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2016 · active

- **What it does:** Python sample code and textbook for robotics algorithms, including grid search (Dijkstra, A*, D*, D* Lite), PRM, RRT variants, state lattice, potential fields and trajectory planning.
- **Good at:** Readable reference implementations of path-planning algorithms.
- **Weak at:** Teaching code, not a production library; requires a recent Python and cvxpy.
- **What people say:** Contributors have added algorithms such as particle swarm path planning, dynamic movement primitives, a cubature Kalman filter and ICP for 3D point clouds, and fixed an RRT* bug.
- **Links:** [Repo](https://github.com/AtsushiSakai/PythonRobotics)
- **Discussion:** [1](https://github.com/AtsushiSakai/PythonRobotics/pull/1279) · [2](https://github.com/AtsushiSakai/PythonRobotics/pull/526) · [3](https://github.com/AtsushiSakai/PythonRobotics/pull/410) · [4](https://github.com/AtsushiSakai/PythonRobotics/pull/401) · [5](https://github.com/AtsushiSakai/PythonRobotics/pull/465)
- **Popularity:** 31,020 GitHub stars
- **Discussions that name it:** [1](https://github.com/AtsushiSakai/PythonRobotics/pull/596)

### Recast Navigation (Recast and Detour)

**library** · by Mikko Mononen and community · needs about 50 MB of memory (estimate) · runs on cpu, phone · licence: Zlib · released 2009 · active

- **What it does:** Industry-standard navigation-mesh toolset in C++: Recast builds navmeshes from level geometry, Detour does pathfinding and queries, DetourTileCache handles streaming and DetourCrowd moves agents.
- **Good at:** Runtime navigation for 3D games and simulation; tiled navmeshes for large or dynamic worlds; powers AI navigation in Unity, Unreal, Godot and O3DE according to its README.
- **Weak at:** Single meshes suit only simple static cases; tiles are more complex to use; known bug classes include crashes and infinite loops in path queries and triangle-order sensitivity in rasterisation.
- **What people say:** The most-commented issues are rasterization speed and determinism depending on triangle order, crashes in findPath and closestPointOnDetailEdges, an infinite loop in find path, and a closed thread asking for new maintainers.
- **Links:** [Repo](https://github.com/recastnavigation/recastnavigation)
- **Discussion:** [1](https://github.com/recastnavigation/recastnavigation/issues?q=is%3Aissue+sort%3Acomments-desc)
- **Popularity:** 8,404 GitHub stars · licence on record: Zlib
- **How it works, from the project's page** (picked by a model, not rewritten): “Recast constructs a navmesh through a multi-step mesh rasterization process.” [source](https://github.com/recastnavigation/recastnavigation)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9087615) · [2](https://news.ycombinator.com/item?id=5930753) · [3](https://github.com/recastnavigation/recastnavigation/pull/17)

### RVO2 (ORCA collision avoidance)

**library** · by Jur van den Berg, Jamie Snape and others (UNC) · needs about 50 MB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2011 · maintained

- **What it does:** C++98 library implementing Optimal Reciprocal Collision Avoidance in 2D so many agents avoid each other without communicating; OpenMP parallelism and Bazel, CMake and Meson builds.
- **Good at:** Smooth crowd movement for dozens to thousands of agents; the algorithm used in many game engines.
- **Weak at:** 2D only; no global pathfinding on its own; the page opened did not show a release date.
- **What people say:** Contributors mostly maintain its build and CI, adding Bazel, CMake and Meson builds across many Linux, macOS and Windows targets and generating its export header from a template.
- **Links:** [Repo](https://github.com/snape/RVO2)
- **Discussion:** [1](https://github.com/snape/RVO2/pull/51) · [2](https://github.com/snape/RVO2/pull/91) · [3](https://github.com/snape/RVO2/pull/84)
- **Popularity:** 990 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44080911) · [2](https://news.ycombinator.com/item?id=16038159)

### Unified Planning

**library** · by AIPlan4EU · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2021-03 · active

- **What it does:** Python library offering one modelling API over many planning engines (Fast Downward, ENHSP, Tamer and others).
- **Good at:** Writes a problem once and swaps solvers.
- **Weak at:** Engines carry their own licences.
- **What people say:** Contributors have added PDDL3 trajectory constraints, a multi-agent problem model, quantifier removal and a result object that reports solver progress.
- **Links:** [Repo](https://github.com/aiplan4eu/unified-planning)
- **Discussion:** [1](https://github.com/aiplan4eu/unified-planning/pull/209) · [2](https://github.com/aiplan4eu/unified-planning/pull/207) · [3](https://github.com/aiplan4eu/unified-planning/pull/36) · [4](https://github.com/aiplan4eu/unified-planning/pull/94)
- **Popularity:** 331 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The unified_planning library makes it easy to formulate planning problems and to invoke automated planners.” [source](https://github.com/aiplan4eu/unified-planning)

### Valhalla

**library** · by Valhalla project · needs about 2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2016-01 · active

- **What it does:** Open-source routing engine with tiled graph data that runs from disk, supporting many travel modes.
- **Good at:** Low RAM use thanks to tiles; multimodal, isochrones.
- **Weak at:** Setup is more involved than OSRM.
- **What people say:** Contributors have added full Windows support, on-demand elevation tile fetching, a Dijkstra expansion view for debugging routes, and Node.js bindings for embedding it in Node applications.
- **Links:** [Repo](https://github.com/valhalla/valhalla)
- **Discussion:** [1](https://github.com/valhalla/valhalla/pull/6105) · [2](https://github.com/valhalla/valhalla/pull/3391) · [3](https://github.com/valhalla/valhalla/pull/3206) · [4](https://github.com/valhalla/valhalla/pull/5621)
- **Popularity:** 6,511 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9672105)

### gdx-ai

**library** · by libGDX community · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser · licence: Apache-2.0 · released 2014-09 · stale

- **What it does:** Java game-AI library: A*, steering behaviours, behaviour trees, state machines and formation movement for libGDX.
- **Good at:** One package of several classic game-AI building blocks.
- **Weak at:** Last push October 2024.
- **Research note (no link, unverified):** Long-standing Java default for game AI.
- **Links:** [Repo](https://github.com/libgdx/gdx-ai)
- **Popularity:** 1,303 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “An artificial intelligence framework, entirely written in Java, for game development with libGDX.” [source](https://github.com/libgdx/gdx-ai)
- **Discussions that name it:** [1](https://github.com/libgdx/gdx-ai/issues/12) · [2](https://github.com/libgdx/gdx-ai/issues/7) · [3](https://github.com/libgdx/gdx-ai/issues/25) · [4](https://github.com/libgdx/gdx-ai/issues/95)

### LaCAM2 and PIBT2 (multi-agent path finding)

**library** · by Keisuke Okumura · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2023 · stale

- **What it does:** C++17 MAPF solvers on grids: LaCAM2 (eventually optimal scalable MAPF from the IJCAI-23 paper) and PIBT2 (Priority Inheritance with Backtracking, with HCA*, Push and Swap and TP). Its demo plans 400 agents on a 32x32 grid.
- **Good at:** Planning for hundreds of agents, with a minimal Python port (pypibt) available.
- **Weak at:** LaCAM2's README recommends the refactored lacam0 instead; PIBT2's latest dated updates are from 2023; tests are not comprehensive.
- **Research note (no link, unverified):** About 123 stars for PIBT2; these are research codes used by MAPF benchmark papers.
- **Links:** [Repo](https://github.com/Kei18/lacam2)
- **Popularity:** 42 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/Kei18/lacam2/issues/14) · [2](https://github.com/Kei18/lacam2/issues/11) · [3](https://github.com/Kei18/lacam2/issues/10) · [4](https://github.com/Kei18/lacam2/issues/9) · [5](https://github.com/Kei18/lacam2/issues/12)

### PathFinding.js

**library** · by Xueqiao Xu · needs about 10 MB of memory (estimate) · runs on cpu, browser, phone · licence: MIT · released 2011 · stale

- **What it does:** Grid-pathfinding library for JavaScript with A*, Dijkstra, Breadth-First, IDA*, Jump Point, Orthogonal Jump Point and Best-First, plus bidirectional variants and several heuristics.
- **Good at:** Quick grid pathfinding on the web with a choice of algorithms, including jump point search for speed.
- **Weak at:** findPath modifies the grid so you must clone it; Travis-era CI badge; many open issues and PRs; no recent releases.
- **Research note (no link, unverified):** About 8.7k stars; the README notes its demo is deliberately slowed so it is not a speed indicator.
- **Links:** [Repo](https://github.com/qiao/PathFinding.js)
- **Popularity:** 8,733 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9384047) · [2](https://news.ycombinator.com/item?id=8686903) · [3](https://news.ycombinator.com/item?id=8446420) · [4](https://news.ycombinator.com/item?id=8349276) · [5](https://news.ycombinator.com/item?id=8349237) · [6](https://github.com/qiao/PathFinding.js/issues/35)

## Where to watch

- github.com/recastnavigation/recastnavigation
- godotengine/godot release notes (navigation changes)
- github.com/Kei18 and the MAPF benchmark at movingai.com
- behaviortree.dev and ROS Discourse
- r/gamedev, r/godot, r/roguelikedev
- github.com/limbonaut/limboai
- github.com/crashkonijn/GOAP
- github.com/aiplan4eu
- github.com/valhalla/valhalla and Project-OSRM
