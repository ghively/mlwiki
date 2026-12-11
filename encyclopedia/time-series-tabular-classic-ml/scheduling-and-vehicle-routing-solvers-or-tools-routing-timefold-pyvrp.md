# Scheduling and vehicle routing solvers (OR-Tools routing, Timefold, PyVRP, VROOM)

*Family: [Time series, tabular & classic ML](README.md) · 12 entries · maturity: mature · researched 2026-12-02*

Search for good plans when many jobs, vehicles, people or machines must be assigned and ordered under rules such as time windows, capacities and skills.

**Uses:** delivery and field-service route planning; employee rostering and shift scheduling; job-shop and machine scheduling; school and exam timetabling; pickup-and-delivery and ride-sharing dispatch

## State of play

This is a classical-solver space: nearly everything runs on a CPU in well under 1 GB of RAM, and the work is in modelling the problem rather than in model weights. Google OR-Tools is the general toolbox (CP-SAT plus a dedicated routing library), PyVRP and HGS-CVRP are modern hybrid genetic search codes aimed at routing, VROOM is a fast C++ engine behind many self-hosted route planners, and Timefold (the OptaPlanner fork) is the main Java/Kotlin constraint-modelling framework. NVIDIA cuOpt (GPU routing and LP) and RL4CO (neural construction heuristics) are the newer entries, but classical metaheuristics are still what people reach for first. The Python-first story for Timefold stalled when its beta Python solver was halted, so Python users mostly pick OR-Tools or PyVRP. Open problems are richer variants (time-dependent, electric, load-dependent routing), which several projects list as waiting for funding or a use case.

## What's still missing

No open neural model reliably beats tuned classical metaheuristics for production routing; time-dependent, electric and load-dependent routing remain open requests in the open-source solvers.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ALNS (Python library)](#alns-python-library) | library | 0.2 GB | ≤16 GB | cpu | MIT | active |
| [Google OR-Tools](#google-or-tools) | library | 0.3 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [HGS-CVRP](#hgs-cvrp) | library | 0.1 GB | ≤16 GB | cpu | MIT | maintained |
| [HiGHS](#highs) | library | 0.3 GB | ≤16 GB | cpu | MIT | active |
| [jsprit](#jsprit) | library | 0.3 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [MiniZinc](#minizinc) | tool-app | 0.3 GB | ≤16 GB | cpu | MPL-2.0 | active |
| [NVIDIA cuOpt](#nvidia-cuopt) | library | ? | ? | nvidia | Apache-2.0 | active |
| [PyVRP](#pyvrp) | library | 0.2 GB | ≤16 GB | cpu, browser | MIT | active |
| [RL4CO](#rl4co) | neural-model | ? | ? | nvidia, cpu | MIT | active |
| [Timefold Solver](#timefold-solver) | library | 0.5 GB | ≤16 GB | cpu | Apache-2.0 (Community Edition); a separate Enterprise Edition needs a commercial Timefold licence | active |
| [VROOM](#vroom) | tool-app | 0.2 GB | ≤16 GB | cpu | BSD-2-Clause | active |
| [Timefold Solver for Python (beta)](#timefold-solver-for-python-beta) | library | 1 GB | ≤16 GB | cpu | Apache-2.0 | stale |

## Entries

### ALNS (Python library)

**library** · by community (N. Wouda and contributors) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · active

- **What it does:** A general adaptive large neighbourhood search framework in Python: you write the destroy and repair operators, it supplies the loop, acceptance and operator-selection logic.
- **Good at:** Quick prototyping of custom heuristics for routing, flow-shop, cutting-stock and project scheduling, with example notebooks for each.
- **Weak at:** You have to write the problem-specific operators; slower than compiled solvers.
- **Research note (no link, unverified):** Documented in a JOSS paper and used as a teaching and prototyping tool.
- **Links:** [Repo](https://github.com/N-Wouda/ALNS)
- **Popularity:** 670 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/N-Wouda/ALNS/pull/153) · [2](https://github.com/N-Wouda/ALNS/pull/156) · [3](https://github.com/N-Wouda/ALNS/pull/76) · [4](https://github.com/N-Wouda/ALNS/pull/64) · [5](https://github.com/N-Wouda/ALNS/pull/82)

### Google OR-Tools

**library** · by Google · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released unknown · active

- **What it does:** A suite of combinatorial optimisation solvers: the CP-SAT constraint solver, a vehicle routing and TSP library, linear programming (Glop, PDLP), plus graph and packing algorithms. Wrappers exist for Python, C++, C# and Java.
- **Good at:** General scheduling (shifts, job shops, timetabling) through CP-SAT, and routing with capacities, time windows and pickups. Large community, many worked examples.
- **Weak at:** Modelling takes effort and the routing library has its own idioms; tuning for large routing instances is on the user. Python and solver-integration changes between releases have broken users now and then.
- **What people say:** The discussion board is mostly users asking for modelling help with CP-SAT and routing constraints (soft same-vehicle rules, multi-vehicle pickup, UNKNOWN results on production scheduling models). Release threads show occasional breakage, such as a Gurobi integration problem in one release.
- **Links:** [Repo](https://github.com/google/or-tools)
- **Discussion:** [1](https://github.com/google/or-tools/discussions)
- **Popularity:** 14,492 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9514841) · [2](https://news.ycombinator.com/item?id=9273288) · [3](https://news.ycombinator.com/item?id=6391073) · [4](https://github.com/google/or-tools/issues/1862) · [5](https://github.com/google/or-tools/issues/1421)

### HGS-CVRP

**library** · by Thibaut Vidal (academic) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2020 · maintained

- **What it does:** A compact implementation of Hybrid Genetic Search for the capacitated vehicle routing problem, with the SWAP* neighbourhood. Python (PyHygese) and Julia wrappers exist.
- **Good at:** Strong solution quality on standard capacitated routing for instances up to around a thousand customers.
- **Weak at:** Only the canonical CVRP (with distance/duration extras); not built for very large instances or rich side constraints.
- **Research note (no link, unverified):** The README itself says it is calibrated for medium-scale instances and not meant for very large ones; PyVRP builds on the same family of ideas for richer variants.
- **Links:** [Repo](https://github.com/vidalt/HGS-CVRP)
- **Popularity:** 458 GitHub stars · licence on record: MIT
- **When to use it, from the project's page** (picked by a model, not rewritten): “This code has been designed to solve the "canonical" Capacitated Vehicle Routing Problem (CVRP).” “This code version has been designed and calibrated for medium-scale instances with up to 1,000 customers.” [source](https://github.com/vidalt/HGS-CVRP)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “It is not designed in its current form to run very-large scale instances (e.g., with over 5,000 customers), as this requires additional solution strategies (e.g., decompositions and additional neighborhood limitations).” [source](https://github.com/vidalt/HGS-CVRP)
- **Discussions that name it:** [1](https://github.com/vidalt/HGS-CVRP/pull/32) · [2](https://github.com/vidalt/HGS-CVRP/issues/33)

### HiGHS

**library** · by ERGO-Code · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · active

- **What it does:** An open linear, quadratic and mixed-integer programming solver with no third-party dependencies. Python bindings via highspy; also plugged into OR-Tools and many modelling tools.
- **Good at:** Scheduling and assignment problems formulated as MIP where a free solver with permissive licence is needed.
- **Weak at:** A general MIP solver, not a routing specialist; large hard MIPs are slower than commercial solvers.
- **What people say:** Mentioned in OR-Tools discussion threads as a supported solver (for example, solution hints).
- **Links:** [Repo](https://github.com/ERGO-Code/HiGHS)
- **Discussion:** [1](https://github.com/google/or-tools/discussions/4921)
- **Popularity:** 1,968 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Thus HiGHS can solve linear programming (LP) problems, convex quadratic programming (QP) problems, and mixed integer programming (MIP) problems.” [source](https://github.com/ERGO-Code/HiGHS)
- **Discussions that name it:** [1](https://github.com/ERGO-Code/HiGHS/issues/527)

### jsprit

**library** · by GraphHopper · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released unknown · maintained

- **What it does:** A Java toolkit for rich vehicle routing problems using a single modular ruin-and-recreate metaheuristic: time windows, multiple depots, backhauls, pickups and deliveries, heterogeneous fleets, dial-a-ride.
- **Good at:** Easy to embed in a JVM service; a long-standing, extensible code base (2.0 needs Java 21).
- **Weak at:** One metaheuristic only, so less raw power than newer hybrid genetic search codes on hard instances.
- **Research note (no link, unverified):** The repository shows a changelog and a migration guide for 1.x users and very few open issues.
- **Links:** [Repo](https://github.com/jsprit/jsprit)
- **Popularity:** 1,843 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=31106472) · [2](https://news.ycombinator.com/item?id=28587429) · [3](https://news.ycombinator.com/item?id=44418811)

### MiniZinc

**tool-app** · by Monash University and OPTIMA · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: MPL-2.0 · released unknown · active

- **What it does:** A solver-independent constraint modelling language that compiles to FlatZinc so that many solvers (Gecode, Chuffed, CBC and others) can be tried on the same model.
- **Good at:** Trying several solvers on scheduling and rostering models without rewriting; good for teaching and prototyping.
- **Weak at:** Not a routing engine; performance depends on the chosen back-end solver.
- **What people say:** Commenters are generally positive. One long-time user says it has come a long way since the 0.6 era, and another says they prefer it for combinatorial problems, illustrating with a small puzzle model. A commenter also describes it as popular among optimisation researchers.
- **Links:** [Repo](https://github.com/MiniZinc/libminizinc)
- **Discussion:** [1](https://news.ycombinator.com/item?id=8433847) · [2](https://news.ycombinator.com/item?id=9609542) · [3](https://news.ycombinator.com/item?id=9679700)
- **Popularity:** 709 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “MiniZinc is a free and open-source constraint modeling language.” [source](https://github.com/MiniZinc/libminizinc)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9848515) · [2](https://github.com/MiniZinc/libminizinc/issues/994) · [3](https://github.com/MiniZinc/libminizinc/issues/266)

### NVIDIA cuOpt

**library** · by NVIDIA · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2025 · active

- **What it does:** GPU-accelerated optimisation engine for linear and quadratic programming and for vehicle routing (TSP, VRP, pickup-and-delivery), with mixed-integer support in beta. Needs a Volta-or-newer NVIDIA GPU.
- **Good at:** Quickly finding good feasible solutions using GPU heuristics, especially for large routing and LP problems.
- **Weak at:** NVIDIA-only; its mixed-integer side is beta and proving optimality is still under development. Memory needs are documented separately and were not confirmed here.
- **What people say:** An OR-Tools discussion thread asks about integrating cuOpt as an open-source backend, showing interest from existing OR-Tools users.
- **Links:** [Repo](https://github.com/NVIDIA/cuopt)
- **Discussion:** [1](https://github.com/google/or-tools/discussions/5050)
- **Popularity:** 1,139 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=33271144) · [2](https://news.ycombinator.com/item?id=43779511) · [3](https://news.ycombinator.com/item?id=31112527) · [4](https://news.ycombinator.com/item?id=31112377)

### PyVRP

**library** · by community (Applied Routing / RoutingLab) · needs about 0.2 GB of memory (estimate) · runs on cpu, browser · licence: MIT · released 2022 · active

- **What it does:** An open-source vehicle routing solver using hybrid genetic search with a C++ core and a Python API. Handles time windows, multiple depots, heterogeneous fleets, multi-trip reloading, pickups and deliveries, and optional clients with prizes.
- **Good at:** Modern, readable Python interface over a fast core; earlier versions did very well in public routing competitions. Good tutorials as notebooks.
- **Weak at:** Some variants are not free: break planning, fairness and similar features are in a paid Enterprise tier, and several variants (time-dependent, electric, periodic) are open requests waiting for funding.
- **What people say:** The open issue list is mostly requests for more variants and for faster solving on both small and large instances. One issue reports that the granular neighbourhood can leave an easy client unserved.
- **Links:** [Repo](https://github.com/PyVRP/PyVRP) · [Paper](https://arxiv.org/html/2403.13795v2) · [Home](https://pyvrp.org)
- **Discussion:** [1](https://github.com/PyVRP/PyVRP/issues)
- **Popularity:** 741 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46756015)

### RL4CO

**neural-model** · by AI4CO community · varies (small attention models) params · memory need unknown · runs on nvidia, cpu · licence: MIT · released 2023 · active

- **What it does:** A PyTorch library and benchmark for training reinforcement-learning solvers for combinatorial problems such as TSP and capacitated VRP, with Attention Model and POMO-style policies.
- **Good at:** Research and experimentation with neural construction and improvement heuristics, with a unified training framework.
- **Weak at:** Neural solvers are generally trained per problem family and are not a drop-in replacement for tuned classical solvers on production instances; GPU is the intended training setup.
- **Research note (no link, unverified):** Appears in the KDD 2025 literature as a benchmark.
- **Links:** [Repo](https://github.com/ai4co/rl4co)
- **Popularity:** 928 GitHub stars · licence on record: MIT

### Timefold Solver

**library** · by Timefold · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 (Community Edition); a separate Enterprise Edition needs a commercial Timefold licence · released 2023-04 · active

- **What it does:** A Java and Kotlin constraint solver for planning problems such as vehicle routing, employee rostering and maintenance scheduling. Forked from OptaPlanner in April 2023 by the original OptaPlanner team.
- **Good at:** Expressing rich business rules as constraints with score explanations; good fit for JVM shops.
- **Weak at:** Open core: some capabilities are Enterprise-only. Needs a recent JDK. The Python beta was halted, so non-JVM users are poorly served.
- **What people say:** Discussion threads are mostly modelling questions (flexible job shop, multi-trip VRP, shadow variables) and solver-behaviour bugs with custom moves. An announcement thread says active development of the Python solver beta was halted.
- **Links:** [Repo](https://github.com/TimefoldAI/timefold-solver)
- **Discussion:** [1](https://github.com/TimefoldAI/timefold-solver/discussions)
- **Popularity:** 1,887 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46854233) · [2](https://news.ycombinator.com/item?id=48124505)

### VROOM

**tool-app** · by Verso (VROOM-Project) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: BSD-2-Clause · released unknown · active

- **What it does:** A C++20 route optimisation engine that solves TSP, capacitated VRP, time-window VRP, multi-depot heterogeneous fleets and pickup-and-delivery. It talks to OSRM, Openrouteservice or Valhalla for travel times, or takes a custom cost matrix.
- **Good at:** Fast answers over a JSON API, skills and priorities, driver breaks and open trips. A common building block for self-hosted delivery planning.
- **Weak at:** Less flexible than a general constraint solver: users keep asking for new constraint types (minimum utilisation, soft skills, per-vehicle capacity profiles).
- **What people say:** The issue tracker shows recurring reports on feasibility corner cases (breaks, forced steps, infeasible-route errors when reusing a response) and requests for new constraints. There is also a reproducibility report about non-deterministic results.
- **Links:** [Repo](https://github.com/VROOM-Project/vroom)
- **Discussion:** [1](https://github.com/VROOM-Project/vroom/issues)
- **Popularity:** 1,932 GitHub stars · licence on record: BSD-2-Clause

### Timefold Solver for Python (beta)

**library** · by Timefold · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2024-06 · stale

- **What it does:** A Python binding to the Timefold solver, descended from OptaPy. Development of the beta was halted according to a project announcement.
- **Good at:** Was a way to use constraint-style planning from Python.
- **Weak at:** No longer actively developed; not recommended for new work.
- **What people say:** The only direct Python signal in the discussion board is the announcement that active development of the beta stopped.
- **Links:** [Repo](https://github.com/TimefoldAI/timefold-solver)
- **Discussion:** [1](https://github.com/TimefoldAI/timefold-solver/discussions/1698)
- **Popularity:** 1,887 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40880022)

## Where to watch

- github.com/PyVRP
- github.com/google/or-tools discussions
- github.com/TimefoldAI
- github.com/VROOM-Project
- github.com/ai4co
- r/OperationsResearch
