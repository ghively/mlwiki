# Puzzle solvers

*Family: [Classic CV, audio signal & search engines (pre-deep-learning)](README.md) · 15 entries · maturity: mature · researched 2026-12-02*

Solve logic and combinatorial puzzles (Sudoku, Rubik's Cube, nonograms, crosswords, constraint puzzles) exactly with constraint solvers, SAT, dedicated search algorithms or, rarely, small learned models.

**Uses:** Solving, rating and generating Sudoku and similar grid puzzles; Rubik's Cube and other twisty-puzzle solving; Crossword solving with retrieval models; Describing a puzzle as constraints and letting a solver find all solutions; Teaching search, SAT and constraint programming

## State of play

For anything that can be written as constraints, an exact solver beats a neural net: OR-Tools CP-SAT, Z3, clingo (answer-set programming) and python-constraint2 solve Sudoku, zebra puzzles and scheduling puzzles instantly, and tdoku is a specialised C++ Sudoku solver that claims to be among the fastest. Rubik's Cube is dominated by Kociemba's two-phase algorithm (ports in Python, Java and C) and, for optimal solving, specialised research solvers. Rating Sudoku difficulty and explaining solutions by technique is the job of Sudoku Explainer-style tools. Neural approaches exist mainly as research: DeepCubeA learns a heuristic for A* on twisty and sliding puzzles, the Berkeley Crossword Solver uses a retriever plus belief propagation (needs a GPU), and tiny recursive models such as HRM and TRM (27M and 7M parameters) are reported on Sudoku-Extreme and mazes but take hours of GPU training and the TRM repo is now archived; the catalog has a separate 'Tiny recursive puzzle solvers' category for those. Open problems: cryptic crosswords, fully general puzzle benchmarks, and keeping research code usable.

## What's still missing

Maze/Sokoban/Minesweeper/Wordle solvers and jigsaw solvers were not surveyed because the web-search quota ran out; the existing separate 'Constraint, SAT and optimisation solvers' category covers Kissat, CaDiCaL, MiniZinc and Gecode in more depth. Cryptic crosswords remain unsolved as an open model. HRM and TRM (27M, 7M) are only mentioned here, since the catalog has a separate tiny-recursive category.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Choco-solver](#choco-solver) | library | 0.3 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [clingo (Answer Set Programming)](#clingo-answer-set-programming) | library | 0.1 GB | ≤16 GB | cpu, apple, browser | MIT | active |
| [Kociemba two-phase solver (RubikTwoPhase, kociemba, min2phase)](#kociemba-two-phase-solver-rubiktwophase-kociemba-min2phase) | classical-method | 0.1 GB | ≤16 GB | cpu, phone, browser | GPL-3.0 (hkociemba Python), GPL-2.0 (muodov port), GPL and MIT text in min2phase (unclear which applies where) | maintained |
| [Norvig's Sudoku solver (pytudes)](#norvigs-sudoku-solver-pytudes) | classical-method | 50 MB | ≤16 GB | cpu, browser | MIT | maintained |
| [OR-Tools (CP-SAT)](#or-tools-cp-sat) | library | 0.2 GB | ≤16 GB | cpu, apple | Apache-2.0 | active |
| [python-constraint2](#python-constraint2) | library | 50 MB | ≤16 GB | cpu | BSD-2-Clause | active |
| [rubiks-cube-NxNxN-solver and cube20src](#rubiks-cube-nxnxn-solver-and-cube20src) | classical-method | 2 GB | ≤16 GB | cpu | MIT; GPL-3.0 | maintained |
| [Simon Tatham's Portable Puzzle Collection](#simon-tathams-portable-puzzle-collection) | tool-app | 50 MB | ≤16 GB | cpu, phone, browser | MIT (from prior knowledge; the project page could not be opened) | active |
| [SWI-Prolog (CLP(FD))](#swi-prolog-clpfd) | library | 0.1 GB | ≤16 GB | cpu, browser | BSD-2-Clause | active |
| [Z3](#z3) | library | 0.1 GB | ≤16 GB | cpu, apple, browser | MIT (PyPI; GitHub shows no SPDX id) | active |
| [Berkeley Crossword Solver](#berkeley-crossword-solver) | neural-model | ? | ? | nvidia | MIT | stale |
| [DeepCubeA](#deepcubea) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | MIT | stale |
| [pynogram](#pynogram) | library | 50 MB | ≤16 GB | cpu | Apache-2.0 | stale |
| [Sudoku Explainer (Sukaku Explainer fork)](#sudoku-explainer-sukaku-explainer-fork) | tool-app | 0.2 GB | ≤16 GB | cpu | LGPL-2.1 | stale |
| [tdoku](#tdoku) | library | 50 MB | ≤16 GB | cpu | BSD-2-Clause | stale |

## Entries

### Choco-solver

**library** · by Choco team · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2011-11 · active

- **What it does:** Java constraint-programming library with many global constraints.
- **Good at:** Rich constraint set, JVM integration.
- **Weak at:** Smaller community than OR-Tools.
- **What people say:** Contributors add research-grade propagators, such as literature filtering algorithms for the cumulative constraint and a bimodal AllDifferent explanation tied to a 2025 paper, and the cumulative implementation was replaced with a newer timetabling and overload-checking version. A beginner asked whether QuickXplain is already available in it.
- **Links:** [Repo](https://github.com/chocoteam/choco-solver)
- **Discussion:** [1](https://github.com/chocoteam/choco-solver/pull/631) · [2](https://github.com/chocoteam/choco-solver/pull/1173) · [3](https://github.com/chocoteam/choco-solver/issues/509) · [4](https://github.com/chocoteam/choco-solver/pull/1165)
- **Popularity:** 781 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “Choco-solver is an open-source Java library for Constraint Programming.” [source](https://github.com/chocoteam/choco-solver)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=35596513) · [2](https://news.ycombinator.com/item?id=6473193)

### clingo (Answer Set Programming)

**library** · by Potassco (University of Potsdam) · needs about 0.1 GB of memory (estimate) · runs on cpu, apple, browser · licence: MIT · released 2008 · active

- **What it does:** Grounder and conflict-driven solver for logic programs; you write declarative rules and clingo returns answer sets, which suits puzzles like Sudoku, planning and configuration. The repo contains the C++ library plus Python and Lua bindings.
- **Good at:** Declarative puzzle encodings, optimisation and explaining all solutions; very compact programs.
- **Weak at:** Grounding can blow up on large instances; modelling style differs from imperative code.
- **What people say:** Users building propagators asked about multithreaded use, where thread-specific literals caused trouble, and about grounding a base program separately so it can be reused across runs.
- **Links:** [Repo](https://github.com/potassco/clingo)
- **Discussion:** [1](https://github.com/potassco/clingo/issues/166) · [2](https://github.com/potassco/clingo/issues/613)
- **Popularity:** 869 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=8611171) · [2](https://news.ycombinator.com/item?id=7302015)

### Kociemba two-phase solver (RubikTwoPhase, kociemba, min2phase)

**classical-method** · by Herbert Kociemba; community ports · n/a (80 MB of lookup tables for the Python version) params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser · licence: GPL-3.0 (hkociemba Python), GPL-2.0 (muodov port), GPL and MIT text in min2phase (unclear which applies where) · released 1992 · maintained

- **What it does:** Two-phase algorithm that solves any 3x3 Rubik's Cube in a few seconds in near-optimal length. Kociemba's Python version builds about 80 MB of tables on first run (half an hour or more) and says it works even on a Raspberry Pi 3; min2phase is the optimised Java version with ~200 ms init; the muodov ports give pure Python and C.
- **Good at:** Practical Rubik's Cube solving on tiny hardware; webcam facelet detection extras in the Python repo.
- **Weak at:** Copyleft licences; not guaranteed optimal; table-building time.
- **What people say:** People embed it in their own apps and robots, but report problems: a CUBOTino robot user got a sub-optimal or incorrect solution, one scrambled state returned an empty solution, and table loading failed with an EOFError on a deployed server. Others asked for the table files to be moved into a subfolder and for a webcam front end.
- **Links:** [Repo](https://github.com/hkociemba/RubiksCube-TwophaseSolver)
- **Discussion:** [1](https://github.com/hkociemba/RubiksCube-TwophaseSolver/issues/15) · [2](https://github.com/hkociemba/RubiksCube-TwophaseSolver/issues/14) · [3](https://github.com/hkociemba/RubiksCube-TwophaseSolver/issues/11) · [4](https://github.com/hkociemba/RubiksCube-TwophaseSolver/issues/7) · [5](https://github.com/hkociemba/RubiksCube-TwophaseSolver/issues/4) · [6](https://github.com/hkociemba/RubiksCube-TwophaseSolver/issues/1)
- **Popularity:** 766 GitHub stars · licence on record: GPL-3.0

### Norvig's Sudoku solver (pytudes)

**classical-method** · by Peter Norvig · needs about 50 MB of memory (estimate) · runs on cpu, browser · licence: MIT · released 2006 · maintained

- **What it does:** The well-known short Python essay and code that solves any Sudoku with constraint propagation plus search; lives in the pytudes collection.
- **Good at:** Teaching constraint propagation; a dozen lines to copy.
- **Weak at:** Slower than specialised solvers; educational rather than production.
- **Research note (no link, unverified):** pytudes has about 24k stars and is still updated; the essay is the usual reference answer to 'how do I write a Sudoku solver'.
- **Links:** [Repo](https://github.com/norvig/pytudes)
- **Popularity:** 24,442 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9901412) · [2](https://news.ycombinator.com/item?id=41726541)

### OR-Tools (CP-SAT)

**library** · by Google · needs about 0.2 GB of memory (estimate) · runs on cpu, apple · licence: Apache-2.0 · released 2010 · active

- **What it does:** Optimisation suite whose CP-SAT constraint solver handles Sudoku, scheduling, packing and routing puzzles via a Python API (pip install ortools).
- **Good at:** Exact answers, proofs of infeasibility, enumerating solutions, and multi-core search; very active project.
- **Weak at:** Can return UNKNOWN on hard large models; no browser build yet (a request for an emscripten version is open).
- **What people say:** Discussion titles show users asking for better unsat reports, enumerating all solutions on a subset of variables, scheduling interval granularity, whether a high-core server is worth it and how to model 3D bin packing; none is about Sudoku.
- **Links:** [Repo](https://github.com/google/or-tools) · [Home](https://developers.google.com/optimization/)
- **Discussion:** [1](https://github.com/google/or-tools/discussions)
- **Popularity:** 14,492 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/google/or-tools/issues/1223) · [2](https://github.com/google/or-tools/pull/668) · [3](https://github.com/google/or-tools/issues/3328) · [4](https://github.com/google/or-tools/issues/1862) · [5](https://github.com/google/or-tools/issues/1421)

### python-constraint2

**library** · by Floris-Jan Willemsen (successor to Sebastien Celles) · needs about 50 MB of memory (estimate) · runs on cpu · licence: BSD-2-Clause · released unknown · active

- **What it does:** Pure-Python library for constraint satisfaction over finite domains with optimised backtracking, min-conflicts and parallel solvers, constraints writable as strings; install the python-constraint2 package (the original is no longer updated).
- **Good at:** Small puzzles, magic squares and eight-rooks style problems in a few lines.
- **Weak at:** Slower than CP-SAT or SAT on hard instances; string constraints are in beta.
- **What people say:** A Kernel Tuner developer says it works well for enumerating all solutions but wanted it faster, and a pull request speeds it up and modernizes the code. Other reports cover MinConflicts returning no solution for a 4x4 magic square within 1000 steps, and a Python 3 incompatibility with dict keys.
- **Links:** [Repo](https://github.com/python-constraint/python-constraint)
- **Discussion:** [1](https://github.com/python-constraint/python-constraint/pull/76) · [2](https://github.com/python-constraint/python-constraint/issues/43) · [3](https://github.com/python-constraint/python-constraint/issues/34)
- **Popularity:** 521 GitHub stars · licence on record: BSD-2-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=32807814)

### rubiks-cube-NxNxN-solver and cube20src

**classical-method** · by dwalton76; Tomas Rokicki and collaborators · needs about 2 GB of memory (estimate) · runs on cpu · licence: MIT; GPL-3.0 · released unknown · maintained

- **What it does:** A generic solver for NxNxN cubes (any size) and the research code used to establish the maximum number of moves needed for a 3x3 cube.
- **Good at:** Bigger cubes and reproducing God's-number style computations.
- **Weak at:** The NxNxN solver is a hobby project with large precomputed tables; cube20src is research code.
- **What people say:** One user says they have found no other open-source tool with similar capability for very large cubes. Users report problems, though: the prebuilt lookup tables on S3 stopped being available, the Kociemba stage broke for one user, and the code does not run on Windows because it imports the Unix-only resource module.
- **Links:** [Repo](https://github.com/dwalton76/rubiks-cube-NxNxN-solver)
- **Discussion:** [1](https://github.com/dwalton76/rubiks-cube-NxNxN-solver/issues/74) · [2](https://github.com/dwalton76/rubiks-cube-NxNxN-solver/issues/91) · [3](https://github.com/dwalton76/rubiks-cube-NxNxN-solver/issues/92) · [4](https://github.com/dwalton76/rubiks-cube-NxNxN-solver/issues/73)
- **Popularity:** 109 GitHub stars · licence on record: MIT

### Simon Tatham's Portable Puzzle Collection

**tool-app** · by Simon Tatham · needs about 50 MB of memory (estimate) · runs on cpu, phone, browser · licence: MIT (from prior knowledge; the project page could not be opened) · released 2004 · active

- **What it does:** A collection of small single-player puzzle games with built-in solvers and generators for each puzzle, in C with ports to desktop, Android and the web. Listed from prior knowledge.
- **Good at:** Reference implementations of puzzle generators and solvers in compact C code.
- **Weak at:** Not verified; not a general-purpose solver.
- **What people say:** Commenters praise it as a fantastic set of logic games, ported to nearly every platform and containing a large number of puzzles, though one notes its interface is less polished than some alternatives. One points out that its mines game is always solvable, unlike Windows Minesweeper.
- **Links:** [Home](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44920288) · [2](https://news.ycombinator.com/item?id=9041257) · [3](https://news.ycombinator.com/item?id=50032063)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=8033310) · [2](https://news.ycombinator.com/item?id=7459729) · [3](https://news.ycombinator.com/item?id=44729235)

### SWI-Prolog (CLP(FD))

**library** · by SWI-Prolog community · needs about 0.1 GB of memory (estimate) · runs on cpu, browser · licence: BSD-2-Clause · released 1987 · active

- **What it does:** Prolog system with a finite-domain constraint library, the classic route to solving logic and number puzzles in a few lines.
- **Good at:** Sudoku, N-queens and scheduling puzzles in declarative code.
- **Weak at:** Slower than CP-SAT on big problems.
- **What people say:** Users point to its clpfd library as the route to solving logic and number puzzles, and one built a rules-based poker agent on it and found constraint satisfaction helpful. People also note its bidirectional C interface and the useful libraries available for it, while a bug report says clpfd's put_attr inside verify_attributes can give wrong results.
- **Links:** [Repo](https://github.com/SWI-Prolog/swipl-devel) · [Home](https://www.swi-prolog.org/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=9247875) · [2](https://news.ycombinator.com/item?id=9248743) · [3](https://news.ycombinator.com/item?id=9248404) · [4](https://news.ycombinator.com/item?id=9250868) · [5](https://github.com/SWI-Prolog/swipl-devel/issues/108)
- **Popularity:** 1,323 GitHub stars

### Z3

**library** · by Microsoft Research · needs about 0.1 GB of memory (estimate) · runs on cpu, apple, browser · licence: MIT (PyPI; GitHub shows no SPDX id) · released 2008 · active

- **What it does:** SMT solver with Python bindings (pip install z3-solver) used to solve puzzles and configuration problems by stating logical constraints.
- **Good at:** Quick to model puzzles with mixed arithmetic and logic; strong for verification.
- **Weak at:** Not tuned for big scheduling problems (use CP-SAT).
- **What people say:** The discussion board is mostly bot-generated reports and questions about quantifier handling and interpolation, with a user showcase of a proof checker; the project is very busy.
- **Links:** [Repo](https://github.com/Z3Prover/z3)
- **Discussion:** [1](https://github.com/Z3Prover/z3/discussions)
- **Popularity:** 13,038 GitHub stars

### Berkeley Crossword Solver

**neural-model** · by Berkeley NLP (Albert Xu and colleagues) · BERT-based DPR retriever; sizes not stated params · memory need unknown · runs on nvidia · licence: MIT · released 2022 · stale

- **What it does:** Automated crossword solver from the ACL 2022 paper: a dense retriever suggests answers for clues, then belief propagation fits them into the grid. Training code, pretrained models, FAISS embeddings and a clue-answer dataset are included.
- **Good at:** American-style crosswords with a retrieval approach; open dataset (CrosswordQA) for training.
- **Weak at:** Needs a GPU; dependency conflicts (two Transformers versions); the segmenter and local-search models are marked 'coming soon'; not for cryptics; the original Dr.Fill solver is retired.
- **Research note (no link, unverified):** About 129 stars and four open issues; the README warns the environment is fragile.
- **Links:** [Repo](https://github.com/albertkx/Berkeley-Crossword-Solver)
- **Popularity:** 129 GitHub stars · licence on record: MIT

### DeepCubeA

**neural-model** · by Forest Agostinelli · not stated in the README params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2019 · stale

- **What it does:** Deep reinforcement learning that learns a cost-to-go heuristic by approximate value iteration and uses it in weighted A* to solve Rubik's Cube, the 15, 24, 35 and 48 puzzles, Lights Out and Sokoban; pretrained models included.
- **Good at:** A neural heuristic search for sliding and twisty puzzles; adding a new puzzle means implementing an environment class.
- **Weak at:** Training used 1-4 GPUs and 20-30 CPUs; tested on Python 3.7; a newer successor project (deepxube) learns domain-independent heuristics for pathfinding problems.
- **Research note (no link, unverified):** About 217 stars, one open issue.
- **Links:** [Repo](https://github.com/forestagostinelli/DeepCubeA)
- **Popularity:** 217 GitHub stars · licence on record: MIT

### pynogram

**library** · by Ivan Ivanov (tsionyx) · needs about 50 MB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2017 · stale

- **What it does:** Python nonogram (picross) solver for black-and-white and colour puzzles that shows the board updating live in the terminal; reads local files, webpbn.com IDs and nonograms.org IDs.
- **Good at:** Solving and visualising nonograms of any size from public sources.
- **Weak at:** README still references Python 2.7 and Travis CI; last push July 2024; algorithm not described in README.
- **Research note (no link, unverified):** About 32 stars; small niche tool.
- **Links:** [Repo](https://github.com/tsionyx/pynogram)
- **Popularity:** 32 GitHub stars · licence on record: Apache-2.0

### Sudoku Explainer (Sukaku Explainer fork)

**tool-app** · by Nicolas Juillerat; SudokuMonster fork · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: LGPL-2.1 · released 2007 · stale

- **What it does:** Java solver and rater that solves Sudoku with logical techniques, rates difficulty (the fork adds explainer, pearl and diamond ratings and Sukaku pencilmark puzzles), with a GUI and command-line mode.
- **Good at:** Explaining and rating puzzles by the human techniques needed.
- **Weak at:** Java app; last pushed 2021; 19 open issues.
- **Research note (no link, unverified):** About 110 stars; popular among puzzle designers for difficulty ratings.
- **Links:** [Repo](https://github.com/SudokuMonster/SukakuExplainer)
- **Popularity:** 110 GitHub stars · licence on record: LGPL-2.1
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=25627522) · [2](https://github.com/SudokuMonster/SukakuExplainer/issues/18) · [3](https://github.com/SudokuMonster/SukakuExplainer/issues/46) · [4](https://github.com/SudokuMonster/SukakuExplainer/pull/63) · [5](https://github.com/SudokuMonster/SukakuExplainer/issues/17) · [6](https://github.com/SudokuMonster/SukakuExplainer/issues/97)

### tdoku

**library** · by Tom Dillon · needs about 50 MB of memory (estimate) · runs on cpu · licence: BSD-2-Clause · released 2019 · stale

- **What it does:** C/C++ Sudoku solver and generator with a benchmark suite for comparing many solvers. The main solver is DPLL-based with heavy SIMD use (up to AVX-512); also solves pencilmark (Sukaku) puzzles.
- **Good at:** The author describes it as the fastest known solver on hard puzzles; good reference benchmarks against minisat approaches and other solvers.
- **Weak at:** Speed depends on recent Intel SIMD; last pushed July 2024 with few commits.
- **Research note (no link, unverified):** The repo's value is the benchmark harness comparing solvers; about 286 stars.
- **Links:** [Repo](https://github.com/t-dillon/tdoku)
- **Popularity:** 286 GitHub stars · licence on record: BSD-2-Clause
- **When to use it, from the project's page** (picked by a model, not rewritten): “Tdoku includes a program for generating both conventional and pencilmark Sudoku.” [source](https://github.com/t-dillon/tdoku)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=30320210) · [2](https://news.ycombinator.com/item?id=20885055) · [3](https://news.ycombinator.com/item?id=20881247) · [4](https://github.com/t-dillon/tdoku/issues/6) · [5](https://github.com/t-dillon/tdoku/issues/7) · [6](https://github.com/t-dillon/tdoku/pull/1)

## Where to watch

- github.com/Z3Prover/z3, github.com/google/or-tools, github.com/potassco
- The MiniZinc Challenge results and the SAT Competition
- ARC Prize and the HRM/TRM follow-up papers (for the neural side)
- r/sudoku and the Sudoku Programmers forum
- speedsolving.com for twisty puzzle solvers
