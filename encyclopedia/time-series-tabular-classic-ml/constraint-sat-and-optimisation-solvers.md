# Constraint, SAT and optimisation solvers

*Family: [Time series, tabular & classic ML](README.md) · 24 entries · maturity: mature · researched 2026-12-02*

Find a provably valid or optimal answer to a precisely stated problem (schedules, routes, packings, logic puzzles, program properties) using exact or heuristic search rather than learned weights.

**Uses:** employee rostering and timetabling; vehicle routing and logistics; linear, integer and convex optimisation; program and hardware verification (SAT/SMT); puzzles, configuration and planning; checking LLM-generated constraints deterministically

## State of play

This is the field where open tools are genuinely at the frontier: SAT solvers CaDiCaL and Kissat, the CP-SAT engine inside Google OR-Tools, HiGHS for linear and mixed-integer programs, SCIP (now under Apache-2.0) and Z3/cvc5 for SMT all match or beat many commercial products on typical problems, and all run in well under 16 GB. Modelling layers (PuLP, Pyomo, JuMP, cvxpy, CPMpy, MiniZinc) let you switch solvers. The trend lines are GPU-accelerated first-order LP and routing (NVIDIA cuOpt, now open source but needing an NVIDIA GPU), routing specialists (PyVRP, VROOM) and the Timefold fork of OptaPlanner for scheduling, while Pumpkin brings a lazy-clause-generation CP solver written in Rust. Practitioner pain concentrates on version regressions and presolve bugs (OR-Tools performance changes between 9.7 and 9.11, HiGHS MIP presolve reports) and on packaging for Python and Apple silicon. Commercial solvers such as Gurobi and CPLEX are closed and are left out; LLMs paired with these solvers (writing the model, letting the solver prove it) are an active research topic.

## What's still missing

No open GPU solver matches the best commercial MIP engines on hard integer problems, and cuOpt's MIP solver is beta.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [CaDiCaL and Kissat](#cadical-and-kissat) | library | 0.5 GB | ≤16 GB | cpu, apple | MIT | active |
| [CasADi](#casadi) | library | 0.5 GB | ≤16 GB | cpu | LGPL-3.0 | active |
| [Choco, CPMpy and Pumpkin (constraint programming)](#choco-cpmpy-and-pumpkin-constraint-programming) | library | 0.3 GB | ≤16 GB | cpu | Choco: BSD-3-Clause; CPMpy: Apache-2.0; Pumpkin: Apache-2.0 | active |
| [clingo / clasp (answer set programming)](#clingo--clasp-answer-set-programming) | library | 0.3 GB | ≤16 GB | cpu, apple | MIT | active |
| [COIN-OR CBC and Ipopt](#coin-or-cbc-and-ipopt) | library | 0.3 GB | ≤16 GB | cpu, apple | EPL-2.0 | maintained |
| [CryptoMiniSat and PySAT](#cryptominisat-and-pysat) | library | 0.3 GB | ≤16 GB | cpu, apple | CryptoMiniSat: MIT with listed exceptions; PySAT: MIT | active |
| [cvc5, Bitwuzla and Yices 2 (SMT solvers)](#cvc5-bitwuzla-and-yices-2-smt-solvers) | library | 0.5 GB | ≤16 GB | cpu, apple | cvc5: BSD-3-Clause (some options pull in GPL parts); Bitwuzla: MIT; Yices 2: BSD-3-Clause | active |
| [CVXOPT](#cvxopt) | library | 0.2 GB | ≤16 GB | cpu | GPL-3.0 | maintained |
| [CVXPY](#cvxpy) | library | 0.3 GB | ≤16 GB | cpu, apple | Apache-2.0 | active |
| [Gecode](#gecode) | library | 0.2 GB | ≤16 GB | cpu | MIT-style Gecode licence | active |
| [GEKKO](#gekko) | library | 0.3 GB | ≤16 GB | cpu | MIT | active |
| [Google OR-Tools (CP-SAT, routing, linear solver)](#google-or-tools-cp-sat-routing-linear-solver) | library | 0.5 GB | ≤16 GB | cpu, apple | Apache-2.0 | active |
| [HGS-CVRP](#hgs-cvrp) | library | 0.1 GB | ≤16 GB | cpu | MIT | maintained |
| [HiGHS](#highs) | library | 0.3 GB | ≤16 GB | cpu, apple | MIT | active |
| [MiniZinc (with Gecode and Chuffed)](#minizinc-with-gecode-and-chuffed) | library | 0.5 GB | ≤16 GB | cpu, apple | MPL-2.0 (compiler and IDE); Gecode: MIT-style; Chuffed: MIT | active |
| [NVIDIA cuOpt](#nvidia-cuopt) | library | ? | ? | nvidia | Apache-2.0 | active |
| [OSQP, Clarabel and SCS (convex solvers)](#osqp-clarabel-and-scs-convex-solvers) | library | 0.1 GB | ≤16 GB | cpu, apple, mcu | Apache-2.0 (OSQP, Clarabel); MIT (SCS) | active |
| [Pyomo, PuLP, python-mip and JuMP (modelling layers)](#pyomo-pulp-python-mip-and-jump-modelling-layers) | library | 0.3 GB | ≤16 GB | cpu, apple | Pyomo: BSD-3-Clause; PuLP: MIT; python-mip: EPL-2.0; JuMP: MPL-2.0 | active |
| [PyVRP and VROOM](#pyvrp-and-vroom) | library | 0.5 GB | ≤16 GB | cpu, apple | PyVRP: MIT; VROOM: BSD-2-Clause | active |
| [SCIP Optimization Suite](#scip-optimization-suite) | library | 1 GB | ≤16 GB | cpu, apple | Apache-2.0 | active |
| [Timefold Solver](#timefold-solver) | library | 1 GB | ≤16 GB | cpu, apple | Apache-2.0 (community edition); commercial enterprise edition | active |
| [Z3](#z3) | library | 0.2 GB | ≤16 GB | cpu, apple, browser | MIT | active |
| [ECOS](#ecos) | library | 50 MB | ≤16 GB | cpu | GPL-3.0 | stale |
| [OptaPlanner](#optaplanner) | library | 1 GB | ≤16 GB | cpu | Apache-2.0 | superseded |

## Entries

### CaDiCaL and Kissat

**library** · by Armin Biere's group (Johannes Kepler University) · needs about 0.5 GB of memory (estimate) · runs on cpu, apple · licence: MIT · released 2016-08 · active

- **What it does:** State-of-the-art conflict-driven SAT solvers: CaDiCaL is a clean embeddable C++ solver and Kissat a tuned C solver for hard combinatorial instances.
- **Good at:** Boolean satisfiability for verification, planning and cryptanalysis-style problems.
- **Weak at:** Pure SAT: you encode problems yourself or use a modelling layer.
- **Research note (no link, unverified):** Both had releases in late 2025 and 2026.
- **Links:** [Repo](https://github.com/arminbiere/cadical) · [Home](https://github.com/arminbiere/kissat)
- **Popularity:** 650 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=36084490) · [2](https://github.com/arminbiere/cadical/issues/41) · [3](https://github.com/arminbiere/cadical/issues/56)

### CasADi

**library** · by Joel Andersson, Joris Gillis and contributors · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: LGPL-3.0 · released 2012-10 · active

- **What it does:** Symbolic framework with automatic differentiation for nonlinear optimisation and optimal control, interfacing IPOPT and other solvers.
- **Good at:** Model-predictive control and trajectory optimisation prototyping to embedded code.
- **Weak at:** Steep learning curve.
- **What people say:** Long threads concern using it from Julia, tidying the API and a Homebrew package.
- **Links:** [Repo](https://github.com/casadi/casadi)
- **Discussion:** [1](https://github.com/casadi/casadi/issues/1105) · [2](https://github.com/casadi/casadi/issues/983) · [3](https://github.com/casadi/casadi/issues/875)
- **Popularity:** 2,338 GitHub stars · licence on record: LGPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47033375) · [2](https://news.ycombinator.com/item?id=45940331) · [3](https://news.ycombinator.com/item?id=45104299)

### Choco, CPMpy and Pumpkin (constraint programming)

**library** · by Choco team; KU Leuven; TU Delft ConSol Lab · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: Choco: BSD-3-Clause; CPMpy: Apache-2.0; Pumpkin: Apache-2.0 · released 2011-11 · active

- **What it does:** Choco is a Java CP library, CPMpy is a numpy-style Python CP modelling layer over several solvers and Pumpkin is a Rust lazy-clause-generation CP solver that can produce proofs.
- **Good at:** Python-friendly constraint models (CPMpy) and a modern Rust CP engine.
- **Weak at:** Smaller communities than OR-Tools.
- **What people say:** One commenter who has not used Choco personally says they have seen it used successfully in hybrid optimisation studies.
- **Links:** [Repo](https://github.com/CPMpy/cpmpy) · [Home](https://github.com/ConSol-Lab/Pumpkin)
- **Discussion:** [1](https://news.ycombinator.com/item?id=22632844)
- **Popularity:** 380 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/CPMpy/cpmpy/pull/413) · [2](https://github.com/CPMpy/cpmpy/pull/220)

### clingo / clasp (answer set programming)

**library** · by Potassco (University of Potsdam) · needs about 0.3 GB of memory (estimate) · runs on cpu, apple · licence: MIT · released 2016-05 · active

- **What it does:** Grounder and solver for answer set programming: you describe a combinatorial problem as a logic program and clingo enumerates or optimises answer sets.
- **Good at:** Declarative planning, configuration and knowledge-heavy search with a concise language.
- **Weak at:** Grounding can blow up on large domains; a different mindset from MIP.
- **What people say:** One commenter calls clingo one of the best open-source answer set programming implementations, citing strong performance from its conflict-driven learning.
- **Links:** [Repo](https://github.com/potassco/clingo) · [Home](https://github.com/potassco/clasp)
- **Discussion:** [1](https://news.ycombinator.com/item?id=35889349)
- **Popularity:** 869 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42040703) · [2](https://news.ycombinator.com/item?id=36090614) · [3](https://news.ycombinator.com/item?id=36118253)

### COIN-OR CBC and Ipopt

**library** · by COIN-OR Foundation · needs about 0.3 GB of memory (estimate) · runs on cpu, apple · licence: EPL-2.0 · released 2019-03 (GitHub) · maintained

- **What it does:** CBC is a long-standing open branch-and-cut MIP solver (PuLP's default); Ipopt is the standard open interior-point solver for smooth nonlinear programs.
- **Good at:** Free MIP and NLP solving wired into PuLP, Pyomo and Python-MIP.
- **Weak at:** CBC is usually slower than HiGHS on modern problems.
- **What people say:** Most-commented GitHub issues: "multithreading windows 10" (26 comments); "CBC crashing when writing the solution file" (25 comments); "Compile with MKL and intel's compiler" (24 comments).
- **Links:** [Repo](https://github.com/coin-or/Cbc) · [Home](https://github.com/coin-or/Ipopt)
- **Discussion:** [1](https://github.com/coin-or/Cbc/issues/264) · [2](https://github.com/coin-or/Cbc/issues/233)
- **Popularity:** 1,030 GitHub stars · licence on record: EPL-2.0
- **Discussions that name it:** [1](https://github.com/coin-or/Cbc/issues/591) · [2](https://github.com/coin-or/Cbc/issues/270)

### CryptoMiniSat and PySAT

**library** · by Mate Soos; PySAT authors · needs about 0.3 GB of memory (estimate) · runs on cpu, apple · licence: CryptoMiniSat: MIT with listed exceptions; PySAT: MIT · released 2012-03 · active

- **What it does:** CryptoMiniSat adds native XOR handling for crypto problems; PySAT is a Python toolkit that wraps many SAT solvers and cardinality encodings for prototyping.
- **Good at:** XOR-heavy instances and quick SAT experiments from Python.
- **Weak at:** Specialist tools.
- **Links:** [Repo](https://github.com/msoos/cryptominisat) · [Home](https://github.com/pysathq/pysat)
- **Popularity:** 949 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/msoos/cryptominisat/pull/579) · [2](https://github.com/msoos/cryptominisat/issues/445)

### cvc5, Bitwuzla and Yices 2 (SMT solvers)

**library** · by Stanford/Iowa; Stanford; SRI · needs about 0.5 GB of memory (estimate) · runs on cpu, apple · licence: cvc5: BSD-3-Clause (some options pull in GPL parts); Bitwuzla: MIT; Yices 2: BSD-3-Clause · released 2012-12 · active

- **What it does:** Alternative SMT solvers: cvc5 is general purpose with proof production and string/quantifier theories, Bitwuzla specialises in bit-vectors and floating point, Yices 2 is a fast, compact solver.
- **Good at:** Cross-checking Z3 and specialised theory reasoning.
- **Weak at:** Smaller ecosystems and fewer tutorials than Z3.
- **What people say:** Commenters are split on these SMT solvers. One says CVC5 or Bitwuzla do much better than Z3 on complex problems, while a software verification practitioner reports Z3 is consistently but only noticeably better than CVC5 on their generated problems.
- **Links:** [Repo](https://github.com/cvc5/cvc5) · [Home](https://github.com/bitwuzla/bitwuzla)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47815522) · [2](https://news.ycombinator.com/item?id=47816313)
- **Popularity:** 1,415 GitHub stars
- **Discussions that name it:** [1](https://github.com/cvc5/cvc5/pull/1697) · [2](https://github.com/cvc5/cvc5/pull/3299) · [3](https://github.com/cvc5/cvc5/pull/1204)

### CVXOPT

**library** · by M. Andersen and L. Vandenberghe · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2013-02 (GitHub) · maintained

- **What it does:** Python convex optimisation package with its own dense and sparse matrix types and conic, QP and LP solvers.
- **Good at:** Compact self-contained convex solving in Python.
- **Weak at:** GPL; mostly replaced by CVXPY with newer solvers.
- **What people say:** Users ask how to silence the solver's iteration log. One thread asks for a QP solver that needs only NumPy or SciPy so students avoid installing CVXOPT. Another reports a TypeError about the dimensions of the equality constraint matrix in an SVM dual problem.
- **Links:** [Repo](https://github.com/cvxopt/cvxopt)
- **Discussion:** [1](https://stackoverflow.com/questions/17009774) · [2](https://stackoverflow.com/questions/26416626) · [3](https://stackoverflow.com/questions/36510859)
- **Popularity:** 1,043 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=8648416) · [2](https://news.ycombinator.com/item?id=7181839) · [3](https://news.ycombinator.com/item?id=5613593) · [4](https://github.com/cvxopt/cvxopt/issues/230) · [5](https://github.com/cvxopt/cvxopt/issues/127) · [6](https://github.com/cvxopt/cvxopt/issues/117)

### CVXPY

**library** · by Stanford CVXGRP and community · needs about 0.3 GB of memory (estimate) · runs on cpu, apple · licence: Apache-2.0 · released 2013-07 · active

- **What it does:** Python-embedded modelling language for convex optimisation that checks convexity (disciplined convex programming) and calls solvers like OSQP, SCS, Clarabel, ECOS and HiGHS.
- **Good at:** Writing convex problems almost like the maths.
- **Weak at:** Only convex problems; model-building overhead for tiny problems.
- **What people say:** Commenters recommend CVXPY over hand-built constraint code, saying its API is much nicer, it accepts numpy arrays directly, and it can be wrapped as a TensorFlow layer through cvxlayers.
- **Links:** [Repo](https://github.com/cvxpy/cvxpy)
- **Discussion:** [1](https://news.ycombinator.com/item?id=31293249) · [2](https://news.ycombinator.com/item?id=31292769)
- **Popularity:** 6,414 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “CVXPY is a Python-embedded modeling language for convex optimization problems.” “It allows you to express your problem in a natural way that follows the math, rather than in the restrictive standard form required by solvers.” [source](https://github.com/cvxpy/cvxpy)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9679631) · [2](https://news.ycombinator.com/item?id=45624074)

### Gecode

**library** · by Gecode team · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT-style Gecode licence · released 2005 (GitHub mirror 2015) · active

- **What it does:** C++ constraint-programming toolkit with propagators and search; the usual backend for MiniZinc.
- **Good at:** Fast finite-domain constraint solving.
- **Weak at:** C++ build issues.
- **What people say:** Issues cover a deprecated hash_map header warning and Visual Studio errors.
- **Links:** [Repo](https://github.com/Gecode/gecode)
- **Discussion:** [1](https://github.com/Gecode/gecode/issues/53) · [2](https://github.com/Gecode/gecode/issues/10) · [3](https://github.com/Gecode/gecode/issues/11)
- **Popularity:** 342 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9848709) · [2](https://news.ycombinator.com/item?id=9282650) · [3](https://news.ycombinator.com/item?id=7864240)

### GEKKO

**library** · by Brigham Young University PRISM · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: MIT · released 2018-01 · active

- **What it does:** Python modelling and optimisation suite for dynamic optimisation, control and machine learning that links to IPOPT and APOPT.
- **Good at:** Dynamic optimisation and MPC prototypes.
- **Weak at:** Needs a local or remote solver binary.
- **What people say:** Issues cover using local IPOPT, availability on Conda and a missing libquadmath.
- **Links:** [Repo](https://github.com/BYU-PRISM/GEKKO)
- **Discussion:** [1](https://github.com/BYU-PRISM/GEKKO/issues/50) · [2](https://github.com/BYU-PRISM/GEKKO/issues/144) · [3](https://github.com/BYU-PRISM/GEKKO/issues/102)
- **Popularity:** 719 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “GEKKO is a Python package for machine learning and optimization, specializing in time series and differential algebraic equations (DAE) systems.” “GEKKO provides a user-friendly interface to the APMonitor optimization suite.” [source](https://github.com/BYU-PRISM/GEKKO)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Modes of operation include parameter regression, dynamic data reconciliation, real-time optimization, dynamic simulation, and nonlinear predictive control.” “GEKKO is optimization software for machine learning and optimization of mixed-integer and differential algebraic equations.” [source](https://github.com/BYU-PRISM/GEKKO)

### Google OR-Tools (CP-SAT, routing, linear solver)

**library** · by Google · needs about 0.5 GB of memory (estimate) · runs on cpu, apple · licence: Apache-2.0 · released 2015-02 (GitHub) · active

- **What it does:** Suite whose flagship CP-SAT solver handles integer constraint models (scheduling, assignment, packing) alongside vehicle routing and LP/MIP wrappers, with Python, C++, Java and C# APIs.
- **Good at:** Scheduling and combinatorial problems that fit a CP-SAT model; excellent docs and examples.
- **Weak at:** Performance changed between versions (users reported regressions from v9.7 to v9.11); install paths vary by platform.
- **What people say:** Top issues include a 100-comment thread on splitting tasks in a job-shop problem, M1 Mac install via CMake, a performance regression from 9.7 to 9.11, how to find infeasible constraints in CP-SAT and requests for Maven, Go and HiGHS support.
- **Links:** [Repo](https://github.com/google/or-tools)
- **Discussion:** [1](https://github.com/google/or-tools/issues?q=is%3Aissue+sort%3Acomments-desc)
- **Popularity:** 14,492 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9514841) · [2](https://news.ycombinator.com/item?id=9273288) · [3](https://news.ycombinator.com/item?id=6391073) · [4](https://github.com/google/or-tools/issues/1223) · [5](https://github.com/google/or-tools/issues/1862) · [6](https://github.com/google/or-tools/issues/1421)

### HGS-CVRP

**library** · by Thibaut Vidal · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2020-11 · maintained

- **What it does:** Hybrid genetic search for capacitated vehicle routing, the base for PyVRP.
- **Good at:** Strong CVRP solutions quickly.
- **Weak at:** Plain CVRP only.
- **What people say:** Issues: Windows CI failures and questions on fitness updates and depot returns.
- **Links:** [Repo](https://github.com/vidalt/HGS-CVRP)
- **Discussion:** [1](https://github.com/vidalt/HGS-CVRP/issues/33) · [2](https://github.com/vidalt/HGS-CVRP/issues/21) · [3](https://github.com/vidalt/HGS-CVRP/issues/5)
- **Popularity:** 458 GitHub stars · licence on record: MIT
- **When to use it, from the project's page** (picked by a model, not rewritten): “This code has been designed to solve the "canonical" Capacitated Vehicle Routing Problem (CVRP).” “This code version has been designed and calibrated for medium-scale instances with up to 1,000 customers.” [source](https://github.com/vidalt/HGS-CVRP)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “It is not designed in its current form to run very-large scale instances (e.g., with over 5,000 customers), as this requires additional solution strategies (e.g., decompositions and additional neighborhood limitations).” [source](https://github.com/vidalt/HGS-CVRP)
- **Discussions that name it:** [1](https://github.com/vidalt/HGS-CVRP/pull/32)

### HiGHS

**library** · by University of Edinburgh (ERGO-Code) · needs about 0.3 GB of memory (estimate) · runs on cpu, apple · licence: MIT · released 2018-03 · active

- **What it does:** Open linear, quadratic and mixed-integer programming solver with simplex, interior-point and first-order methods, available through highspy, JuMP, PuLP and R.
- **Good at:** The strongest permissively licensed LP/MIP solver, embedded in SciPy and many modelling tools.
- **Weak at:** MIP presolve and premature termination bugs appear in recent versions; highspy packaging had a long history of install issues.
- **What people say:** Top issues are access from PuLP, highspy hangs and ImportErrors, requests to be installable via PyPI, crashes on MIP problems in recent versions and presolve preventing feasible incumbents from being reconstructed.
- **Links:** [Repo](https://github.com/ERGO-Code/HiGHS)
- **Discussion:** [1](https://github.com/ERGO-Code/HiGHS/issues?q=is%3Aissue+sort%3Acomments-desc)
- **Popularity:** 1,968 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Thus HiGHS can solve linear programming (LP) problems, convex quadratic programming (QP) problems, and mixed integer programming (MIP) problems.” [source](https://github.com/ERGO-Code/HiGHS)
- **Discussions that name it:** [1](https://github.com/ERGO-Code/HiGHS/issues/527)

### MiniZinc (with Gecode and Chuffed)

**library** · by MiniZinc team (Monash University and Data61) · needs about 0.5 GB of memory (estimate) · runs on cpu, apple · licence: MPL-2.0 (compiler and IDE); Gecode: MIT-style; Chuffed: MIT · released 2015-01 (GitHub) · active

- **What it does:** Solver-independent constraint modelling language with an IDE and a compiler that targets many solvers (Gecode, Chuffed, OR-Tools CP-SAT, HiGHS and others).
- **Good at:** Trying several solvers on one declarative model; popular in teaching and competitions.
- **Weak at:** A modelling language to learn; solver performance depends on the target.
- **What people say:** One commenter says they prefer MiniZinc for modelling combinatorial optimisation problems. A former early contributor notes that it has come a long way since its early versions.
- **Links:** [Repo](https://github.com/MiniZinc/libminizinc) · [Home](https://github.com/Gecode/gecode)
- **Discussion:** [1](https://news.ycombinator.com/item?id=9609542) · [2](https://news.ycombinator.com/item?id=8433847)
- **Popularity:** 709 GitHub stars
- **Discussions that name it:** [1](https://github.com/MiniZinc/libminizinc/issues/266) · [2](https://github.com/MiniZinc/libminizinc/issues/994)

### NVIDIA cuOpt

**library** · by NVIDIA · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2025-04 · active

- **What it does:** GPU-accelerated optimisation engine for linear and quadratic programs and vehicle routing, with beta support for mixed-integer, cone and quadratically constrained problems.
- **Good at:** Large LPs and routing problems when an NVIDIA GPU (Volta or newer) is available.
- **Weak at:** Needs an NVIDIA GPU, recent CUDA and Linux (Windows only via WSL2); the MIP solver is beta and better at good feasible solutions than proofs; GPU memory needs are not stated.
- **What people say:** One commenter describes NVIDIA cuOpt as ridiculously fast for combinatorial optimisation.
- **Links:** [Repo](https://github.com/NVIDIA/cuopt)
- **Discussion:** [1](https://news.ycombinator.com/item?id=33271144)
- **Popularity:** 1,139 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43779511) · [2](https://news.ycombinator.com/item?id=31112527) · [3](https://news.ycombinator.com/item?id=31112377)

### OSQP, Clarabel and SCS (convex solvers)

**library** · by Oxford / Stanford groups · needs about 0.1 GB of memory (estimate) · runs on cpu, apple, mcu · licence: Apache-2.0 (OSQP, Clarabel); MIT (SCS) · released 2013-11 · active

- **What it does:** Open solvers for quadratic programs (OSQP, which can generate embedded code), conic programs (Clarabel interior point in Rust) and large conic problems (SCS).
- **Good at:** Embedded and real-time model predictive control, plus default solvers inside CVXPY.
- **Weak at:** Accuracy trade-offs of first-order methods; OSQP's last release was in 2025.
- **What people say:** One commenter calls OSQP the most impressive open-source solver of its type seen in recent years.
- **Links:** [Repo](https://github.com/osqp/osqp) · [Home](https://github.com/oxfordcontrol/Clarabel.rs)
- **Discussion:** [1](https://news.ycombinator.com/item?id=31214766)
- **Popularity:** 2,241 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/osqp/osqp/pull/352) · [2](https://github.com/osqp/osqp/pull/349) · [3](https://github.com/osqp/osqp/pull/482)

### Pyomo, PuLP, python-mip and JuMP (modelling layers)

**library** · by Sandia; COIN-OR; JuMP-dev · needs about 0.3 GB of memory (estimate) · runs on cpu, apple · licence: Pyomo: BSD-3-Clause; PuLP: MIT; python-mip: EPL-2.0; JuMP: MPL-2.0 · released 2012-10 · active

- **What it does:** Algebraic modelling languages in Python and Julia that write LP, MIP and nonlinear models once and send them to HiGHS, CBC, SCIP, Ipopt and others.
- **Good at:** Solver-neutral models and rapid prototyping.
- **Weak at:** Not solvers themselves; interface bugs can hide in the wrapper (a HiGHS thread discusses PuLP access).
- **What people say:** The most-commented HiGHS issue is about access from PuLP, and a JuMP wrapper request is also among the top threads.
- **Links:** [Repo](https://github.com/Pyomo/pyomo) · [Home](https://github.com/coin-or/pulp)
- **Discussion:** [1](https://github.com/ERGO-Code/HiGHS/issues?q=is%3Aissue+sort%3Acomments-desc)
- **Popularity:** 2,575 GitHub stars
- **Discussions that name it:** [1](https://github.com/Pyomo/pyomo/pull/2294) · [2](https://github.com/Pyomo/pyomo/pull/2794) · [3](https://github.com/Pyomo/pyomo/pull/2984) · [4](https://github.com/Pyomo/pyomo/pull/3535) · [5](https://github.com/Pyomo/pyomo/pull/2654)

### PyVRP and VROOM

**library** · by Applied Routing; VROOM project · needs about 0.5 GB of memory (estimate) · runs on cpu, apple · licence: PyVRP: MIT; VROOM: BSD-2-Clause · released 2015-09 · active

- **What it does:** Dedicated vehicle-routing solvers: PyVRP handles time windows, multiple depots, heterogeneous fleets and prize collecting with an iterated local search; VROOM is a fast C++ routing engine for real-world road data.
- **Good at:** Routing problems with specialised heuristics that beat generic MIP at scale.
- **Weak at:** Single-purpose; PyVRP's paid Enterprise tier adds break planning and fairness constraints.
- **Links:** [Repo](https://github.com/PyVRP/PyVRP) · [Home](https://github.com/VROOM-Project/vroom)
- **Popularity:** 741 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/PyVRP/PyVRP/pull/245) · [2](https://github.com/PyVRP/PyVRP/pull/1052) · [3](https://github.com/PyVRP/PyVRP/pull/203) · [4](https://github.com/PyVRP/PyVRP/pull/1046) · [5](https://github.com/PyVRP/PyVRP/pull/838)

### SCIP Optimization Suite

**library** · by Zuse Institute Berlin and partners · needs about 1 GB of memory (estimate) · runs on cpu, apple · licence: Apache-2.0 · released 2021-02 (GitHub) · active

- **What it does:** One of the fastest academically developed solvers for mixed-integer linear and nonlinear programs, constraint integer programs and branch-cut-and-price, with an exact-arithmetic mode and PySCIPOpt bindings.
- **Good at:** MINLP and custom branch-and-cut work with open source code.
- **Weak at:** Slower than the best commercial MIP engines on large linear problems; build is heavy.
- **What people say:** Most-commented GitHub issues: "ELEAVE56 ERROR! Tried to put a fixed column variable into the basis" (38 comments); "Potential bug: Objective value mismatch between SCIP and CPLEX on exported…" (18 comments); "use-of-uninitialized-value in SCIPparamGetChar" (16 comments).
- **Links:** [Repo](https://github.com/scipopt/scip) · [Home](https://github.com/scipopt/PySCIPOpt)
- **Discussion:** [1](https://github.com/scipopt/scip/issues/23) · [2](https://github.com/scipopt/scip/issues/133)
- **Popularity:** 687 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/scipopt/scip/issues/173) · [2](https://github.com/scipopt/scip/issues/68) · [3](https://github.com/scipopt/scip/issues/80)

### Timefold Solver

**library** · by Timefold (original OptaPlanner team) · needs about 1 GB of memory (estimate) · runs on cpu, apple · licence: Apache-2.0 (community edition); commercial enterprise edition · released 2023-03 · active

- **What it does:** Java and Kotlin constraint solver for employee rostering, vehicle routing and scheduling, forked from OptaPlanner by its original team on 20 April 2023.
- **Good at:** Business scheduling problems with soft and hard constraints in JVM stacks.
- **Weak at:** Needs JDK 21 or newer; some features are enterprise-only.
- **Research note (no link, unverified):** The repo is active with about 100 open issues.
- **Links:** [Repo](https://github.com/TimefoldAI/timefold-solver)
- **Popularity:** 1,887 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46854233) · [2](https://news.ycombinator.com/item?id=44297949) · [3](https://news.ycombinator.com/item?id=48124505)

### Z3

**library** · by Microsoft Research · needs about 0.2 GB of memory (estimate) · runs on cpu, apple, browser · licence: MIT · released 2015-03 (open-source repo) · active

- **What it does:** SMT solver and theorem prover with Python, C++, .NET, Java and OCaml APIs for bit-vectors, arithmetic, arrays, strings and quantified formulas.
- **Good at:** Verifying properties, symbolic execution, constraint puzzles and checking LLM-produced logic.
- **Weak at:** Performance can regress on innocuous-looking queries and quantifier reasoning is heuristic.
- **What people say:** The busiest threads are consolidated bug lists about arithmetic soundness, invalid models and crashes, an unexpected performance regression on a simple query, double-free reports and requests for a first-class CMake build.
- **Links:** [Repo](https://github.com/Z3Prover/z3)
- **Discussion:** [1](https://github.com/Z3Prover/z3/issues?q=is%3Aissue+sort%3Acomments-desc)
- **Popularity:** 13,038 GitHub stars

### ECOS

**library** · by Embotech · needs about 50 MB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2013-02 · stale

- **What it does:** Lightweight interior-point conic solver (SOCP); mostly superseded by Clarabel in CVXPY.
- **Good at:** Tiny embedded conic solves.
- **Weak at:** GPL-3.0; hangs on some problems; no code since 2024.
- **What people say:** Issues report ECOS hanging when other solvers succeed and Windows crashes.
- **Links:** [Repo](https://github.com/embotech/ecos)
- **Discussion:** [1](https://github.com/embotech/ecos/issues/38) · [2](https://github.com/embotech/ecos/issues/68) · [3](https://github.com/embotech/ecos/issues/49)
- **Popularity:** 553 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/embotech/ecos/pull/56) · [2](https://github.com/embotech/ecos/pull/88)

### OptaPlanner

**library** · by Red Hat and Apache KIE · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2011 · superseded

- **What it does:** The earlier JVM planning solver; its original authors moved to Timefold, and the repository now sits as a midstream fork inside the Apache KIE family.
- **Good at:** Existing projects already built on it.
- **Weak at:** New work has largely moved to Timefold.
- **What people say:** Commenters call OptaPlanner an incredibly useful and underrated framework, and one reports using its TSP solver configuration. Another points to it as a fit for cloud-balancing problems.
- **Links:** [Repo](https://github.com/kiegroup/optaplanner)
- **Discussion:** [1](https://news.ycombinator.com/item?id=9260550) · [2](https://news.ycombinator.com/item?id=9288843) · [3](https://news.ycombinator.com/item?id=9855237)
- **Popularity:** 501 GitHub stars · licence on record: Apache-2.0

## Where to watch

- SAT Competition and MiniZinc Challenge results
- github.com/google/or-tools releases
- github.com/ERGO-Code/HiGHS
- r/optimization and r/OperationsResearch
- OR-Tools discussion group
- arXiv cs.AI and math.OC
