# Classical AI planning (PDDL planners: Fast Downward)

*Family: [Classic CV, audio signal & search engines (pre-deep-learning)](README.md) · 14 entries · maturity: mature · researched 2026-12-02*

Take a symbolic description of a problem (actions, preconditions, effects, goals in PDDL) and search for a sequence of actions that reaches the goal.

**Uses:** Robot task planning; Logistics and scheduling research; Automated game and workflow agents; Checking LLM-generated plans against a formal model; Teaching AI planning

## State of play

Fast Downward (GPL-3.0) is the reference open planner, with release 26.6 out in September, and it carries the LAMA configuration that many people run by default. Around it there are forks (SymK for optimal and top-k planning), a teaching planner (pyperplan), the VAL validator, planutils for installing planners, the Unified Planning library for a Python interface to many engines, and Java and Lisp options (PDDL4J, SHOP3 for hierarchical planning). ROS users usually go through PlanSys2 (ROS 2) or the older ROSPlan. Numeric and temporal planning is served by ENHSP, POPF and OPTIC. A recurring modern pattern is LLM plus planner: the model writes PDDL and a classical planner solves it. Open issues are mostly parsing edge cases, temporal and multi-agent engine limits, and installation.

## What's still missing

No Fast Downward issue discussion could be read in this pass. Neural planners (for example learned heuristics) have no easily installed open release in this sweep; LLM-plus-planner code such as LLM+P depends on a closed API and is left out.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ENHSP](#enhsp) | library | 1 GB | ≤16 GB | cpu | GPL-3.0-or-later | maintained |
| [Fast Downward](#fast-downward) | library | 1 GB | ≤16 GB | cpu, apple | GPL-3.0-or-later | active |
| [LAMA (in Fast Downward)](#lama-in-fast-downward) | classical-method | 1 GB | ≤16 GB | cpu, apple | GPL-3.0-or-later (part of Fast Downward) | active |
| [PDDL4J](#pddl4j) | library | 0.5 GB | ≤16 GB | cpu | LGPL-3.0 | maintained |
| [PlanBench](#planbench) | tool-app | 0.1 GB | ≤16 GB | cpu | MIT | maintained |
| [PlanSys2](#plansys2) | library | 1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [planutils](#planutils) | tool-app | 1 GB | ≤16 GB | cpu | MIT | maintained |
| [pyperplan](#pyperplan) | library | 0.2 GB | ≤16 GB | cpu | GPL-3.0 | maintained |
| [SHOP3](#shop3) | library | 0.5 GB | ≤16 GB | cpu | MPL-1.1 (repo also carries GPL-2.0 and LGPL-2.1 files) | active |
| [SymK](#symk) | library | 2 GB | ≤16 GB | cpu, apple | GPL-3.0 | active |
| [Unified Planning (AIPlan4EU)](#unified-planning-aiplan4eu) | library | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [VAL (plan validator)](#val-plan-validator) | tool-app | 0.1 GB | ≤16 GB | cpu, apple | BSD-3-Clause | maintained |
| [vscode-pddl](#vscode-pddl) | tool-app | 0.3 GB | ≤16 GB | cpu | MIT | maintained |
| [ROSPlan](#rosplan) | library | 1 GB | ≤16 GB | cpu | BSD-2-Clause | stale |

## Entries

### ENHSP

**library** · by Enrico Scala et al. · needs about 1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0-or-later · released 2018 · maintained

- **What it does:** Expressive Numeric Heuristic Search Planner for classical, linear and non-linear numeric planning from PDDL.
- **Good at:** Planning with numeric variables such as fuel, battery or money.
- **Weak at:** Continuous-time behaviour fails in some Unified Planning reports.
- **What people say:** A Unified Planning issue notes ENHSP failing on continuous time.
- **Links:** [Repo](https://gitlab.com/enricos83/ENHSP-Public)
- **Discussion:** [1](https://github.com/aiplan4eu/unified-planning/issues)

### Fast Downward

**library** · by University of Basel and contributors (AIBasel) · needs about 1 GB of memory (estimate) · runs on cpu, apple · licence: GPL-3.0-or-later · released 2004 · active

- **What it does:** Domain-independent classical planning system that reads PDDL and runs heuristic search with many configurations. Tested on Ubuntu, macOS and Windows; LP-based heuristics need CPLEX or SoPlex. Release 26.6 was tagged on 10 September.
- **Good at:** The reference open planner; huge range of search algorithms and heuristics; also the base for other planners.
- **Weak at:** Windows lacks time and memory limits and portfolios; GPL licence for embedding; classical (non-numeric, non-temporal) PDDL only.
- **Research note (no link, unverified):** I could not read the issue list (the page loaded empty), so there is no first-hand community note here.
- **Links:** [Repo](https://github.com/aibasel/downward) · [Home](https://www.fast-downward.org/latest/)
- **Popularity:** 412 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Fast Downward is a domain-independent classical planning system.” [source](https://github.com/aibasel/downward)

### LAMA (in Fast Downward)

**classical-method** · by Silvia Richter, Matthias Westphal et al. · needs about 1 GB of memory (estimate) · runs on cpu, apple · licence: GPL-3.0-or-later (part of Fast Downward) · released 2008 · active

- **What it does:** A satisficing planner configuration built on Fast Downward that combines landmark heuristics with the FF heuristic and iteratively improves plan quality. The Fast Downward README says the current codebase merges the original planner, LAMA and FD-Tech.
- **Good at:** Fast first plans and then better ones; the default choice when you just want a plan.
- **Weak at:** Not optimal; classical PDDL only.
- **Links:** [Repo](https://github.com/aibasel/downward)
- **Popularity:** 412 GitHub stars · licence on record: GPL-3.0

### PDDL4J

**library** · by Damien Pellier et al. · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: LGPL-3.0 · released unknown · maintained

- **What it does:** Java library for building planning tools: PDDL 3.1 and HDDL 1.0 parsers, grounding, classical heuristics and example planners such as FastForward.
- **Good at:** Embedding PDDL parsing and planning in Java applications.
- **Weak at:** Java 8+ and Gradle; 30 open issues.
- **What people say:** GitHub issues describe a planner returning a plan for an unsatisfiable goal, object-fluent parsing failures, and negative effects being grounded as positive. Users also ask for action-cost support.
- **Links:** [Repo](https://github.com/pellierd/pddl4j)
- **Discussion:** [1](https://github.com/pellierd/pddl4j/issues/42) · [2](https://github.com/pellierd/pddl4j/issues/9) · [3](https://github.com/pellierd/pddl4j/issues/119) · [4](https://github.com/pellierd/pddl4j/issues/11)
- **Popularity:** 167 GitHub stars · licence on record: LGPL-3.0
- **Discussions that name it:** [1](https://github.com/pellierd/pddl4j/issues/106)

### PlanBench

**tool-app** · by Karthik Valmeekam et al. · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2023 · maintained

- **What it does:** An evaluation suite for testing how well language models plan, built on Blocksworld-style PDDL problems. Included here because it is the usual way people compare LLM planning against classical planners; it reports no scores in this catalog.
- **Good at:** Giving a fixed set of planning problems for LLM tests.
- **Weak at:** Not a planner.
- **What people say:** Researchers running PlanBench on o1 reportedly asked for higher API rate limits, and one commenter says o1 did much better on it than other providers' models. A GitHub user reports that VAL returns empty responses when evaluating PlanBench instances.
- **Links:** [Repo](https://github.com/karthikv792/LLMs-Planning)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41691409) · [2](https://news.ycombinator.com/item?id=41702101) · [3](https://github.com/karthikv792/LLMs-Planning/issues/21)
- **Popularity:** 478 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/karthikv792/LLMs-Planning/issues/5) · [2](https://github.com/karthikv792/LLMs-Planning/issues/6)

### PlanSys2

**library** · by community (ROS 2 Planning System) · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released unknown · active

- **What it does:** PDDL-based task planning framework for ROS 2, with a terminal interface and packages for plan solvers including POPF. Has CI branches for several ROS 2 distributions.
- **Good at:** Connecting a PDDL planner to a ROS 2 robot's actions.
- **Weak at:** ROS 2 only; needs a PDDL model of every robot action.
- **Research note (no link, unverified):** Derived from the ROSPlan project; only 2 open issues on the repo page.
- **Links:** [Repo](https://github.com/PlanSys2/ros2_planning_system)
- **Popularity:** 495 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “ROS2 Planning System (plansys2 in short) is a project whose objective is to provide Robotics developers with a reliable, simple, and efficient PDDL-based planning system.” [source](https://github.com/PlanSys2/ros2_planning_system)
- **Discussions that name it:** [1](https://github.com/PlanSys2/ros2_planning_system/pull/92) · [2](https://github.com/PlanSys2/ros2_planning_system/issues/21) · [3](https://github.com/PlanSys2/ros2_planning_system/pull/178) · [4](https://github.com/PlanSys2/ros2_planning_system/pull/139) · [5](https://github.com/PlanSys2/ros2_planning_system/pull/118)

### planutils

**tool-app** · by AI-Planning community · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2022 · maintained

- **What it does:** Package manager for planners: planutils install fetches tools such as VAL, POPF, OPTIC, Fast Downward, LAMA and planning.domains. A Docker image is published.
- **Good at:** Getting several planners installed with one command.
- **Weak at:** 29 open issues; some documented features are marked upcoming.
- **Research note (no link, unverified):** Presented as an ICAPS 2022 system demonstration.
- **Links:** [Repo](https://github.com/AI-Planning/planutils)
- **Popularity:** 140 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/AI-Planning/planutils/issues/86) · [2](https://github.com/AI-Planning/planutils/issues/13)

### pyperplan

**library** · by AIBasel · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released unknown · maintained

- **What it does:** Lightweight STRIPS planner in Python that favours clean code over speed, for teaching and prototyping. Installable from PyPI.
- **Good at:** Readable code for learning how planners work.
- **Weak at:** Slow compared with Fast Downward.
- **What people say:** A user with a cleaned-up parser (type annotations) and a branch adding action-cost support asks whether the maintainers plan to improve the library and whether pull requests would be accepted.
- **Links:** [Repo](https://github.com/aibasel/pyperplan)
- **Discussion:** [1](https://github.com/aibasel/pyperplan/issues/21)
- **Popularity:** 130 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Pyperplan is a lightweight STRIPS planner written in Python.” [source](https://github.com/aibasel/pyperplan)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It is designed to be used as a teaching or prototyping tool.” [source](https://github.com/aibasel/pyperplan)
- **Discussions that name it:** [1](https://github.com/aibasel/pyperplan/issues/8) · [2](https://github.com/aibasel/pyperplan/issues/4) · [3](https://github.com/aibasel/pyperplan/issues/3) · [4](https://github.com/aibasel/pyperplan/issues/18)

### SHOP3

**library** · by SIFT / community · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MPL-1.1 (repo also carries GPL-2.0 and LGPL-2.1 files) · released 2026-03 · active

- **What it does:** Hierarchical Task Network planner in Common Lisp that can also translate PDDL domains. Version 4.2 (31 March 2026) added PDDL axioms and fixed numeric fluents without initial values.
- **Good at:** Domain-specific hierarchical planning where you encode expert task decompositions.
- **Weak at:** Needs a Common Lisp environment; 31 open issues.
- **Links:** [Repo](https://github.com/shop-planner/shop3)
- **Popularity:** 172 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “This repository contains the open source version of the SHOP3 Hierarchical Task Network (HTN) AI planner.” [source](https://github.com/shop-planner/shop3)
- **Discussions that name it:** [1](https://github.com/shop-planner/shop3/issues/3) · [2](https://github.com/shop-planner/shop3/issues/76)

### SymK

**library** · by David Speck et al. · needs about 2 GB of memory (estimate) · runs on cpu, apple · licence: GPL-3.0 · released unknown · active

- **What it does:** Fast Downward extension for optimal and top-k planning with symbolic search: find one optimal plan, the k best plans, or count plans. Available as the up-symk Python package and an Apptainer image.
- **Good at:** Optimal planning and generating several good alternative plans.
- **Weak at:** Mainly tested on Linux; state-dependent action costs and oversubscription planning are no longer supported in the current code.
- **What people say:** A GitHub user reports that the default q value is misleading: the config symq-bd(plan_selection=top_k(num_plans=1000)) returns only optimal plans and stops once they are found, not the first 1000 plans. The reporter suggests the default should be infinity.
- **Links:** [Repo](https://github.com/speckdavid/symk)
- **Discussion:** [1](https://github.com/speckdavid/symk/issues/2)
- **Popularity:** 49 GitHub stars · licence on record: GPL-3.0

### Unified Planning (AIPlan4EU)

**library** · by AIPlan4EU · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released unknown · active

- **What it does:** Python library to model planning problems once and solve them with native solvers or any PDDL planner, with a PDDL reader and writer and problem-compilation helpers.
- **Good at:** A single Python API over many planners.
- **Weak at:** PDDL parsing edge cases, temporal planning and multi-agent engines are rough in the open issues.
- **What people say:** Open issues cover HDDL and PDDL reader bugs, compilers that drop conditional assignments, ENHSP failing on continuous time and FMAP not finding plans; installation problems on Windows and Manjaro are also reported.
- **Links:** [Repo](https://github.com/aiplan4eu/unified-planning)
- **Discussion:** [1](https://github.com/aiplan4eu/unified-planning/issues)
- **Popularity:** 331 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The unified_planning library makes it easy to formulate planning problems and to invoke automated planners.” [source](https://github.com/aiplan4eu/unified-planning)

### VAL (plan validator)

**tool-app** · by KCL Planning group · needs about 0.1 GB of memory (estimate) · runs on cpu, apple · licence: BSD-3-Clause · released unknown · maintained

- **What it does:** Tools to validate plans and planning models, with a PDDL 2.2 parser, support for continuous effects, derived predicates and timed initial literals. Prebuilt binaries for Linux, Windows and macOS from CI.
- **Good at:** Checking that a plan (for example one written by an LLM) really works under the domain.
- **Weak at:** 24 open issues; no formal releases.
- **What people say:** A GitHub issue reports that the VAL release has no prebuilt binary for Apple Silicon Macs, so the VS Code PDDL extension cannot find a matching build to configure.
- **Links:** [Repo](https://github.com/KCL-Planning/VAL)
- **Discussion:** [1](https://github.com/KCL-Planning/VAL/issues/56)
- **Popularity:** 167 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/KCL-Planning/VAL/issues/34)

### vscode-pddl

**tool-app** · by community (Jan Dolejsi) · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · maintained

- **What it does:** VS Code extension for editing PDDL, running planners and validating plans.
- **Good at:** A friendly editing environment for PDDL models.
- **Weak at:** VS Code only.
- **What people say:** Users report that the extension hangs on Discovering packages when pointed at a self-hosted planning-as-a-service server, fails with a spawn ENOENT error on macOS when the VAL parser is missing, and segfaults when the default planner runs. Another user reports that durative-action autocomplete produces a wrong template.
- **Links:** [Repo](https://github.com/jan-dolejsi/vscode-pddl)
- **Discussion:** [1](https://github.com/jan-dolejsi/vscode-pddl/issues/191) · [2](https://github.com/jan-dolejsi/vscode-pddl/issues/57) · [3](https://github.com/jan-dolejsi/vscode-pddl/issues/115) · [4](https://github.com/jan-dolejsi/vscode-pddl/issues/71)
- **Popularity:** 107 GitHub stars · licence on record: MIT

### ROSPlan

**library** · by KCL Planning group · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-2-Clause · released unknown · stale

- **What it does:** Task-planning and dispatch framework for ROS 1 (Kinetic and Melodic on Ubuntu 16.04/18.04).
- **Good at:** Historic reference for robot PDDL planning.
- **Weak at:** ROS 1 only; PlanSys2 is its ROS 2 successor.
- **Research note (no link, unverified):** 52 open issues on the repo page; no forum thread read.
- **Links:** [Repo](https://github.com/KCL-Planning/ROSPlan)
- **Popularity:** 391 GitHub stars · licence on record: BSD-2-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “The ROSPlan framework provides a generic method for task planning in a ROS system.” “ROSPlan encapsulates both planning and dispatch.” [source](https://github.com/KCL-Planning/ROSPlan)
- **Discussions that name it:** [1](https://github.com/KCL-Planning/ROSPlan/pull/185) · [2](https://github.com/KCL-Planning/ROSPlan/pull/200)

## Where to watch

- github.com/aibasel/downward
- github.com/AI-Planning
- github.com/aiplan4eu
- ICAPS and IPC competition pages
- planning.domains
