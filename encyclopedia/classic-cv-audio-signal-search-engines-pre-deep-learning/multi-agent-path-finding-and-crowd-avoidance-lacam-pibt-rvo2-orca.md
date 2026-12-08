# Multi-agent path finding and crowd avoidance (LaCAM, PIBT, RVO2/ORCA)

*Family: [Classic CV, audio signal & search engines (pre-deep-learning)](README.md) · 13 entries · maturity: moving-fast · researched 2026-12-02*

Plan collision-free paths for many agents at once, either offline on grids (MAPF) or live as agents steer around each other in a crowd.

**Uses:** Warehouse and fleet robot planning; Game and film crowd simulation; Navigation meshes and local avoidance in game engines; Research benchmarks for multi-robot coordination

## State of play

For grid MAPF, the LaCAM family (LaCAM, LaCAM2, LaCAM3 from Keisuke Okumura, all MIT-licensed C++) and PIBT are the current open state of the art for large instance counts, with the author's lacam3 targeting more than a thousand agents. CBS-family solvers like EECBS and LNS-based MAPF-LNS2 are widely used but carry a USC research licence. A new neural line, MAPF-GPT (2M to 85M parameters, MIT), imitates expert solvers and runs decentralised. For live crowd steering, RVO2/ORCA and Recast/Detour's DetourCrowd are the long-standing tools. Open problems are lifelong (continuous) MAPF, partial observability and real-robot dynamics.

## What's still missing

Most strong MAPF code is research-licensed (USC) or lives in research repos; few packaged, pip-installable open planners; lifelong MAPF tooling is thin. No Reddit threads were read in this pass.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [EECBS](#eecbs) | library | 2 GB | ≤16 GB | cpu, apple | USC Research License (not an OSI licence) | maintained |
| [LaCAM3 (Engineering LaCAM*)](#lacam3-engineering-lacam) | library | 1 GB | ≤16 GB | cpu, apple | MIT | maintained |
| [MAPF-GPT / MAPF-GPT-DDG](#mapf-gpt--mapf-gpt-ddg) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [MAPF-LNS2](#mapf-lns2) | library | 2 GB | ≤16 GB | cpu, apple | USC Research License (not an OSI licence) | maintained |
| [mapf-visualizer](#mapf-visualizer) | tool-app | 0.2 GB | ≤16 GB | cpu | MIT | maintained |
| [PIBT / PIBT2](#pibt--pibt2) | library | 0.5 GB | ≤16 GB | cpu, apple | MIT | maintained |
| [POGEMA](#pogema) | library | 0.5 GB | ≤16 GB | cpu | see LICENSE in repo (not confirmed) | active |
| [Recast and Detour (DetourCrowd)](#recast-and-detour-detourcrowd) | library | 0.1 GB | ≤16 GB | cpu, phone, mcu | Zlib | active |
| [RVO2 (ORCA)](#rvo2-orca) | library | 50 MB | ≤16 GB | cpu, mcu | Apache-2.0 | maintained |
| [LaCAM (original)](#lacam-original) | library | 1 GB | ≤16 GB | cpu | MIT | superseded |
| [LaCAM2](#lacam2) | library | 1 GB | ≤16 GB | cpu | MIT | superseded |
| [Menge](#menge) | library | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | stale |
| [Python-RVO2](#python-rvo2) | library | 50 MB | ≤16 GB | cpu | Apache-2.0 | stale |

## Entries

### EECBS

**library** · by Jiaoyang Li et al. (USC) · needs about 2 GB of memory (estimate) · runs on cpu, apple · licence: USC Research License (not an OSI licence) · released 2021 · maintained

- **What it does:** Bounded-suboptimal MAPF solver built on CBS with Explicit Estimation Search, bypassing and symmetry reasoning.
- **Good at:** Solutions guaranteed within a chosen factor of optimal.
- **Weak at:** Research licence; slower than LaCAM on very large instances.
- **What people say:** Users running the bundled driver program ask how to get the success rate printed from its runs.
- **Links:** [Repo](https://github.com/Jiaoyang-Li/EECBS)
- **Discussion:** [1](https://github.com/Jiaoyang-Li/EECBS/issues/2)
- **Popularity:** 142 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Explicit Estimation Conflict-Based Search (EECBS) is an efficient bounded-suboptimal algorithm for solving Multi-Agent Path Finding (MAPF).” [source](https://github.com/Jiaoyang-Li/EECBS)
- **Discussions that name it:** [1](https://github.com/Jiaoyang-Li/EECBS/issues/11) · [2](https://github.com/Jiaoyang-Li/EECBS/pull/10) · [3](https://github.com/Jiaoyang-Li/EECBS/issues/3)

### LaCAM3 (Engineering LaCAM*)

**library** · by Keisuke Okumura · needs about 1 GB of memory (estimate) · runs on cpu, apple · licence: MIT · released 2024 · maintained

- **What it does:** C++17 implementation of LaCAM*, a search-based MAPF planner aimed at large instances with more than 1,000 agents. A Python interface lives on a separate pybind branch (March 2025).
- **Good at:** Fast, scalable grid MAPF, improving solutions as time allows.
- **Weak at:** Small repo (12 commits on main), experiments scripted in Julia.
- **What people say:** Open issues ask for C++17 support, mention an extension to 3D and request result visualisation.
- **Links:** [Repo](https://github.com/Kei18/lacam3)
- **Discussion:** [1](https://github.com/Kei18/lacam3/issues)
- **Popularity:** 139 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “LaCAM(*) is a search-based algorithm for MAPF that can address large instances, e.g., with more than 1k agents.” [source](https://github.com/Kei18/lacam3)
- **Discussions that name it:** [1](https://github.com/Kei18/lacam3/issues/3) · [2](https://github.com/Kei18/lacam3/issues/1) · [3](https://github.com/Kei18/lacam3/issues/5) · [4](https://github.com/Kei18/lacam3/issues/8) · [5](https://github.com/Kei18/lacam3/issues/13)

### MAPF-GPT / MAPF-GPT-DDG

**neural-model** · by AIRI Institute / Cognitive AI Systems · 2M, 6M, 85M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2024-08 · active

- **What it does:** GPT-style decentralised MAPF policy trained by imitation learning from expert solutions; the DDG follow-on adds a data-generation step that finds and corrects failure cases. Smaller models run on CPU; Apple GPUs via mps.
- **Good at:** A learned planner that agents run independently with only local observations.
- **Weak at:** Not optimal; GPU recommended for the largest model; young project.
- **What people say:** One user reports the repository works well after setup. Others ask how big the dataset is (around 258 GB) and how to fine-tune the model on a custom Pogema environment.
- **Links:** [Hugging Face](https://huggingface.co/aandreychuk/MAPF-GPT) · [Repo](https://github.com/Cognitive-AI-Systems/MAPF-GPT)
- **Discussion:** [1](https://github.com/Cognitive-AI-Systems/MAPF-GPT-DDG/issues/1) · [2](https://github.com/Cognitive-AI-Systems/MAPF-GPT-DDG/issues/3)
- **Popularity:** 68 GitHub stars · 2 Hugging Face likes · licence on record: mit

### MAPF-LNS2

**library** · by Jiaoyang Li et al. (USC) · needs about 2 GB of memory (estimate) · runs on cpu, apple · licence: USC Research License (not an OSI licence) · released 2022 · maintained

- **What it does:** Large neighbourhood search that quickly repairs colliding paths; also includes the anytime MAPF-LNS method.
- **Good at:** Getting a feasible solution fast and improving it.
- **Weak at:** Research licence.
- **What people say:** Users reading the code ask what soft obstacles mean in the implementation, and how the reservation table tells vertex conflicts from edge conflicts.
- **Links:** [Repo](https://github.com/Jiaoyang-Li/MAPF-LNS2)
- **Discussion:** [1](https://github.com/Jiaoyang-Li/MAPF-LNS2/issues/1) · [2](https://github.com/Jiaoyang-Li/MAPF-LNS2/issues/4)
- **Popularity:** 128 GitHub stars

### mapf-visualizer

**tool-app** · by Keisuke Okumura · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · maintained

- **What it does:** openFrameworks visualiser for MAPF solutions, used with the LaCAM and PIBT planners.
- **Good at:** Watching and debugging solutions.
- **Weak at:** Visualiser only.
- **Links:** [Repo](https://github.com/Kei18/mapf-visualizer)
- **Popularity:** 100 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/Kei18/mapf-visualizer/issues/15) · [2](https://github.com/Kei18/mapf-visualizer/issues/8) · [3](https://github.com/Kei18/mapf-visualizer/pull/18)

### PIBT / PIBT2

**library** · by Keisuke Okumura · needs about 0.5 GB of memory (estimate) · runs on cpu, apple · licence: MIT · released 2022 · maintained

- **What it does:** Priority Inheritance with Backtracking: a one-step-at-a-time MAPF planner, bundled with HCA*, Push and Swap and TP for comparison, covering MAPF and pickup-and-delivery (MAPD). Includes a Python minimal version (pypibt) and an openFrameworks visualiser.
- **Good at:** Very fast, scalable planning for lifelong and many-agent problems; basis of other solvers.
- **Weak at:** Solution quality is not optimal.
- **What people say:** Recent issues ask whether PIBT works in decentralised fleets with limited communication, report a MAPD visualisation showing no agents and ask for a build option on Apple M1.
- **Links:** [Repo](https://github.com/Kei18/pibt2)
- **Discussion:** [1](https://github.com/Kei18/pibt2/issues)
- **Popularity:** 123 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/Kei18/pibt2/issues/13) · [2](https://github.com/Kei18/pibt2/issues/10) · [3](https://github.com/Kei18/pibt2/issues/11)

### POGEMA

**library** · by AIRI Institute · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: see LICENSE in repo (not confirmed) · released 2024 · active

- **What it does:** Grid environment for multi-agent pathfinding under partial observability, with PettingZoo, Gymnasium and other integrations and a separate benchmark repository.
- **Good at:** Training and benchmarking learned MAPF agents.
- **Weak at:** Small community.
- **Links:** [Repo](https://github.com/AIRI-Institute/pogema)
- **Popularity:** 40 GitHub stars · licence on record: MIT

### Recast and Detour (DetourCrowd)

**library** · by community (Mikko Mononen and contributors) · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, mcu · licence: Zlib · released unknown · active

- **What it does:** Navmesh generation (Recast), runtime pathfinding (Detour) and agent movement, collision avoidance and crowd simulation (DetourCrowd), used in many game engines.
- **Good at:** Game-ready crowds on navigation meshes.
- **Weak at:** 100 open issues; crowd steering is simple compared with research methods.
- **What people say:** Commenters call Recast and Detour terrific and robust, and one says it turns raw triangles into a high quality navigation mesh very quickly. One commenter notes it is used in a number of AAA game titles. A contributor reported that pre-sorting input triangles speeds up rasterization.
- **Links:** [Repo](https://github.com/recastnavigation/recastnavigation)
- **Discussion:** [1](https://news.ycombinator.com/item?id=9087615) · [2](https://news.ycombinator.com/item?id=9087785) · [3](https://news.ycombinator.com/item?id=2899269) · [4](https://github.com/recastnavigation/recastnavigation/issues/332)
- **Popularity:** 8,404 GitHub stars · licence on record: Zlib
- **Discussions that name it:** [1](https://github.com/recastnavigation/recastnavigation/issues/232)

### RVO2 (ORCA)

**library** · by UNC Chapel Hill (Jur van den Berg et al.; maintained by Jamie Snape) · needs about 50 MB of memory (estimate) · runs on cpu, mcu · licence: Apache-2.0 · released 2008 · maintained

- **What it does:** C++98 library for 2D collision avoidance: each agent solves a small linear program per step to pick a collision-free velocity, without communicating. Uses OpenMP.
- **Good at:** Smooth local avoidance for hundreds of agents.
- **Weak at:** 2D; local avoidance only, no global path planning.
- **What people say:** Repo has about 1,000 stars and no open issues shown in the issue list read.
- **Links:** [Repo](https://github.com/snape/RVO2)
- **Discussion:** [1](https://github.com/snape/RVO2/issues)
- **Popularity:** 990 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44080911) · [2](https://news.ycombinator.com/item?id=16038159)

### LaCAM (original)

**library** · by Keisuke Okumura · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2022 · superseded

- **What it does:** Original search-based MAPF algorithm (AAAI-23) in C++17.
- **Good at:** Quick MAPF solutions.
- **Weak at:** Superseded by LaCAM2, lacam3 and lacam0.
- **Research note (no link, unverified):** README recommends lacam0.
- **Links:** [Repo](https://github.com/Kei18/lacam)
- **Popularity:** 83 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/Kei18/lacam/issues/13) · [2](https://github.com/Kei18/lacam/issues/17)

### LaCAM2

**library** · by Keisuke Okumura · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2023 · superseded

- **What it does:** C++ LaCAM* planner that optimises makespan or sum-of-loss and reports bounds; the IJCAI-23 version. The README points users to a newer refactored version.
- **Good at:** Scalable, eventually optimal grid planning.
- **Weak at:** Superseded by lacam3 and lacam0; tests described as not comprehensive.
- **Research note (no link, unverified):** README recommends the newer lacam0 over this repo.
- **Links:** [Repo](https://github.com/Kei18/lacam2)
- **Popularity:** 42 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/Kei18/lacam2/issues/14) · [2](https://github.com/Kei18/lacam2/issues/11) · [3](https://github.com/Kei18/lacam2/issues/10) · [4](https://github.com/Kei18/lacam2/issues/9) · [5](https://github.com/Kei18/lacam2/issues/12)

### Menge

**library** · by UNC GAMMA / community · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released unknown · stale

- **What it does:** Crowd simulation framework where different pedestrian models (including ORCA) can be plugged in and compared.
- **Good at:** Comparing crowd models for research.
- **Weak at:** 68 open issues; the page shows no dates or releases.
- **Links:** [Repo](https://github.com/MengeCrowdSim/Menge)
- **Popularity:** 156 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/MengeCrowdSim/Menge/issues/28) · [2](https://github.com/MengeCrowdSim/Menge/pull/92)

### Python-RVO2

**library** · by community (Sybren Stuvel) · needs about 50 MB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released unknown · stale

- **What it does:** Python bindings for RVO2 built with CMake and Cython.
- **Good at:** Using ORCA from Python.
- **Weak at:** README says it was tested only on Python 2.7, 3.4 and 3.6.
- **Research note (no link, unverified):** 12 open issues; no forum thread read.
- **Links:** [Repo](https://github.com/sybrenstuvel/Python-RVO2)
- **Popularity:** 242 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/sybrenstuvel/Python-RVO2/issues/8) · [2](https://github.com/sybrenstuvel/Python-RVO2/issues/22) · [3](https://github.com/sybrenstuvel/Python-RVO2/issues/6) · [4](https://github.com/sybrenstuvel/Python-RVO2/issues/1) · [5](https://github.com/sybrenstuvel/Python-RVO2/issues/29)

## Where to watch

- github.com/Kei18
- github.com/AIRI-Institute
- MAPF benchmark site (movingai) and AAMAS/ICAPS/SoCS papers
- r/robotics
- r/gamedev
