# Evolutionary and black-box optimisation

*Family: [Time series, tabular & classic ML](README.md) · 34 entries · maturity: mature · researched 2026-12-02*

Search for good settings of a function you can only evaluate (no gradients) using evolution strategies, genetic algorithms, Bayesian optimisation and similar methods.

**Uses:** hyperparameter tuning for ML models; multi-objective design trade-offs; tuning simulators, controllers and game agents; quality-diversity search for varied solutions; program or prompt evolution with a local LLM as mutator; merging model weights by evolutionary search

## State of play

Optuna is the everyday tool for hyperparameter search and its tracker shows what practitioners fight with: duplicate suggestions, over-aggressive pruning on noisy objectives, storage slowdowns and distributed runs. For pure evolution strategies the reference CMA-ES implementation is pycma with the lighter cmaes alongside, Nevergrad bundles many gradient-free optimisers, pymoo covers multi-objective evolutionary algorithms, and JAX libraries (evosax, QDax) run populations on a GPU. DEAP is still widely used but its tracker is full of packaging and Python-version problems, and scikit-optimize and GPyOpt were archived. The newest wave is LLM-driven evolution (OpenEvolve, ShinkaEvolve, LLaMEA) where a language model proposes code edits and an evaluator scores them; these frameworks default to hosted models but accept any OpenAI-compatible endpoint, so a local small model can drive them at the cost of weaker mutations. Everything classical here runs on a CPU; only the LLM mutators or GPU-parallel populations need a graphics card.

## What's still missing

No agreed benchmark for small local models as LLM mutators in OpenEvolve/ShinkaEvolve-style systems; most guidance assumes hosted frontier models. Outside-the-repo community threads were not reachable in this pass.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [BayesianOptimization](#bayesianoptimization) | library | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [BoTorch and Ax](#botorch-and-ax) | library | 2 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [cmaes (CyberAgent)](#cmaes-cyberagent) | library | 50 MB | ≤16 GB | cpu | MIT | active |
| [COCO (Comparing Continuous Optimisers)](#coco-comparing-continuous-optimisers) | library | 0.2 GB | ≤16 GB | cpu | BSD-3-Clause (with documented exceptions) | active |
| [DEAP](#deap) | library | 0.2 GB | ≤16 GB | cpu | LGPL-3.0 | maintained |
| [Evolutionary model merging (Sakana) and mergekit](#evolutionary-model-merging-sakana-and-mergekit) | tool-app | 16 GB | ≤16 GB | cpu, nvidia | Apache-2.0 (Sakana); LGPL-3.0 (mergekit) | maintained |
| [evosax](#evosax) | library | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [EvoTorch](#evotorch) | library | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [FLAML](#flaml) | library | 1 GB | ≤16 GB | cpu | MIT | active |
| [GEPA](#gepa) | library | ? | ? | cpu | MIT | active |
| [Google Vizier (OSS)](#google-vizier-oss) | library | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [HEBO](#hebo) | library | 0.5 GB | ≤16 GB | cpu, nvidia | unclear: no top-level licence file; see the repo's licence-clarification issue | active |
| [Hyperopt](#hyperopt) | library | 0.2 GB | ≤16 GB | cpu | BSD-3-Clause | maintained |
| [inspyred](#inspyred) | library | 0.1 GB | ≤16 GB | cpu | MIT | maintained |
| [Jenetics](#jenetics) | library | 0.2 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [LLaMEA and OpenELM](#llamea-and-openelm) | library | 8 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [MEALPY](#mealpy) | library | 0.2 GB | ≤16 GB | cpu | MIT | active |
| [Nevergrad](#nevergrad) | library | 0.2 GB | ≤16 GB | cpu, apple | MIT | maintained |
| [NiaPy](#niapy) | library | 0.2 GB | ≤16 GB | cpu | MIT | active |
| [NLopt](#nlopt) | library | 50 MB | ≤16 GB | cpu, phone | mixed free licences (MIT, LGPL and others per algorithm; see COPYING) | active |
| [OpenEvolve](#openevolve) | tool-app | 8 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Optuna](#optuna) | library | 0.2 GB | ≤16 GB | cpu, apple, nvidia, amd | MIT | active |
| [pagmo2 / pygmo](#pagmo2--pygmo) | library | 0.5 GB | ≤16 GB | cpu | GPL-3.0-or-later or LGPL-3.0-or-later (dual) | active |
| [Platypus and jMetal / jMetalPy](#platypus-and-jmetal--jmetalpy) | library | 0.3 GB | ≤16 GB | cpu | Platypus: GPL-3.0; jMetal: MIT | active |
| [pycma (CMA-ES)](#pycma-cma-es) | library | 0.1 GB | ≤16 GB | cpu, apple | BSD-3-Clause (verify in the repo LICENSE; the page did not show it) | active |
| [PyGAD](#pygad) | library | 0.1 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [pymoo](#pymoo) | library | 0.3 GB | ≤16 GB | cpu, apple | Apache-2.0 | active |
| [QDax and pyribs (quality-diversity)](#qdax-and-pyribs-quality-diversity) | library | 2 GB | ≤16 GB | nvidia, cpu | MIT | active |
| [scikit-opt](#scikit-opt) | library | 0.1 GB | ≤16 GB | cpu | MIT | maintained |
| [SciPy optimize (differential_evolution, dual_annealing, shgo, basinhopping)](#scipy-optimize-differential_evolution-dual_annealing-shgo-basinhopping) | library | 0.1 GB | ≤16 GB | cpu, apple, nvidia, amd | BSD-3-Clause | active |
| [ShinkaEvolve](#shinkaevolve) | tool-app | 8 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [SMAC3](#smac3) | library | 1 GB | ≤16 GB | cpu | BSD-3-Clause-style 'SMAC License' | active |
| [Syne Tune](#syne-tune) | library | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [EvoJAX, scikit-optimize, GPyOpt and PySwarms](#evojax-scikit-optimize-gpyopt-and-pyswarms) | library | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 (EvoJAX); BSD-3-Clause (scikit-optimize, GPyOpt); MIT (PySwarms) | superseded |

## Entries

### BayesianOptimization

**library** · by Fernando Nogueira and community · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2014-06 · active

- **What it does:** Minimal Gaussian-process Bayesian optimiser for low-dimensional continuous problems.
- **Good at:** A five-line way to tune a few parameters.
- **Weak at:** Limited to small continuous spaces.
- **What people say:** Most-commented GitHub issues (read this pass): "`StopIteration: Queue is empty` error in optimizer.maximize()" (19 comments); "Error with scipy 1.8.0" (18 comments); "Proper parallel optimisation" (17 comments).
- **Links:** [Repo](https://github.com/bayesian-optimization/BayesianOptimization)
- **Discussion:** [1](https://github.com/bayesian-optimization/BayesianOptimization/issues/270) · [2](https://github.com/bayesian-optimization/BayesianOptimization/issues/300)
- **Popularity:** 8,739 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Bayesian optimization works by constructing a posterior distribution of functions (gaussian process) that best describes the function you want to optimize.” [source](https://github.com/bayesian-optimization/BayesianOptimization)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Therefore Bayesian Optimization is most adequate for situations where sampling the function to be optimized is a very expensive endeavor.” [source](https://github.com/bayesian-optimization/BayesianOptimization)
- **Discussions that name it:** [1](https://github.com/bayesian-optimization/BayesianOptimization/pull/441) · [2](https://github.com/bayesian-optimization/BayesianOptimization/pull/549)

### BoTorch and Ax

**library** · by Meta (PyTorch) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2018-07 · active

- **What it does:** Bayesian optimisation in PyTorch (BoTorch) and an adaptive-experimentation platform (Ax) with multi-objective and constrained support.
- **Good at:** Sample-efficient tuning of expensive evaluations.
- **Weak at:** Heavier than Optuna for simple searches; Gaussian-process cost grows with trials.
- **What people say:** Most-commented GitHub issues (read this pass): "Modifying Knowledge Gradient for time-dependent kernels" (37 comments); "Numerical issue with cholesky decomposition (even with normalization)" (36 comments); "\[Feature Request\] Implement most likely heteroskedastic GP and write a tut…" (35 comments).
- **Links:** [Repo](https://github.com/meta-pytorch/botorch) · [Home](https://github.com/meta/Ax)
- **Discussion:** [1](https://github.com/meta-pytorch/botorch/issues/578) · [2](https://github.com/meta-pytorch/botorch/issues/179)
- **Popularity:** 3,664 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “BoTorch is a library for Bayesian Optimization built on PyTorch.” [source](https://github.com/meta-pytorch/botorch)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=37349667)

### cmaes (CyberAgent)

**library** · by CyberAgent AI Lab · needs about 50 MB of memory (estimate) · runs on cpu · licence: MIT · released 2020-01 · active

- **What it does:** Lightweight NumPy CMA-ES with CMA-ES-with-Margin for integer variables and other variants; used as Optuna's CMA sampler.
- **Good at:** Small dependency footprint and clean ask-tell API.
- **Weak at:** Fewer features than pycma.
- **What people say:** Most-commented GitHub issues (read this pass): "why is the Optuna CMA-ES sampler better than my custom cmaes code?" (12 comments); "\[Bug\] Negative eigenvalue" (9 comments); "question about _xnes" (8 comments).
- **Links:** [Repo](https://github.com/CyberAgentAILab/cmaes)
- **Discussion:** [1](https://github.com/CyberAgentAILab/cmaes/issues/163) · [2](https://github.com/CyberAgentAILab/cmaes/issues/36)
- **Popularity:** 518 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “CatCMA employs the joint probability distribution of multivariate Gaussian and categorical distributions as the search distribution.” [source](https://github.com/CyberAgentAILab/cmaes)
- **Discussions that name it:** [1](https://github.com/CyberAgentAILab/cmaes/pull/34)

### COCO (Comparing Continuous Optimisers)

**library** · by NumBBO team (Inria and others) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause (with documented exceptions) · released 2015-08 · active

- **What it does:** Benchmarking platform for black-box optimisers with standard function suites and a post-processing tool.
- **Good at:** Fairly benchmarking your own optimiser.
- **Weak at:** Benchmarking only.
- **What people say:** Threads discuss independent restarts, loggers using recommendations and CI setup fixes.
- **Links:** [Repo](https://github.com/numbbo/coco)
- **Discussion:** [1](https://github.com/numbbo/coco/issues/395) · [2](https://github.com/numbbo/coco/issues/169) · [3](https://github.com/numbbo/coco/issues/1481)
- **Popularity:** 302 GitHub stars

### DEAP

**library** · by DEAP project (Université Laval and community) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: LGPL-3.0 · released 2014-05 (GitHub) · maintained

- **What it does:** Evolutionary computation framework for genetic algorithms, genetic programming (including strongly typed GP), evolution strategies and multi-objective algorithms.
- **Good at:** Flexible custom GA/GP experiments with many toolbox operators.
- **Weak at:** Packaging and Python-version friction, SCOOP removal, fitness-weight confusion.
- **What people say:** The most-commented threads ask for a new release and hypervolume compile fixes, removing SCOOP, Python 3.10+ support and breaking old-Python compatibility for DEAP 2.0; users also hit multiprocessing pickling errors and puzzles over fitness weights.
- **Links:** [Repo](https://github.com/DEAP/deap)
- **Discussion:** [1](https://github.com/DEAP/deap/issues?q=is%3Aissue+sort%3Acomments-desc)
- **Popularity:** 6,464 GitHub stars · licence on record: LGPL-3.0
- **Discussions that name it:** [1](https://github.com/DEAP/deap/issues/240) · [2](https://news.ycombinator.com/item?id=8856472)

### Evolutionary model merging (Sakana) and mergekit

**tool-app** · by Sakana AI; Arcee AI · works on 7B-class models params · needs about 16 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 (Sakana); LGPL-3.0 (mergekit) · released 2024-03 · maintained

- **What it does:** Search for model-merging recipes with evolution (CMA-ES over merge weights), implemented on top of mergekit's merge methods.
- **Good at:** Combining small fine-tuned models without GPU-heavy retraining; merging can run on CPU with enough RAM.
- **Weak at:** Needs the full weights in memory during the merge; evaluation of candidates costs inference time.
- **What people say:** Most-commented GitHub issues (read this pass): "This is literally garbage. you made garbage" (5 comments); "Can this use to merge stable diffusion model?" (5 comments).
- **Links:** [Repo](https://github.com/SakanaAI/evolutionary-model-merge) · [Home](https://github.com/arcee-ai/mergekit)
- **Discussion:** [1](https://github.com/SakanaAI/evolutionary-model-merge/issues/2) · [2](https://github.com/SakanaAI/evolutionary-model-merge/issues/1)
- **Popularity:** 1,440 GitHub stars · licence on record: Apache-2.0

### evosax

**library** · by Robert T. Lange · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2020-12 · active

- **What it does:** JAX library of 30+ evolution strategies (CMA-ES, Sep-CMA-ES, xNES, OpenAI-ES, PGPE, ARS, DE, PSO) with a shared ask-eval-tell API that compiles onto CPU, GPU or TPU.
- **Good at:** Fast vectorised ES on accelerators and for neuroevolution.
- **Weak at:** Requires a working JAX install; version 0.3.x API is still evolving.
- **What people say:** Most-commented GitHub issues (read this pass): "Strategy Save/Load Example" (8 comments); "A GNN-based Meta-Learning Method for Sparse Portfolio Optimization" (6 comments); "\[Feature request\] Integration with optax" (6 comments).
- **Links:** [Repo](https://github.com/RobertTLange/evosax) · [Home](https://roberttlange.github.io/evosax)
- **Discussion:** [1](https://github.com/RobertTLange/evosax/issues/28) · [2](https://github.com/RobertTLange/evosax/issues/37)
- **Popularity:** 810 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Do you want to leverage massive vectorization and high-throughput accelerators for Evolution Strategies? evosax provides a comprehensive, high-performance library that implements Evolution Strategies (ES) in JAX.” “By leveraging XLA compilation and JAX's transformation primitives, evosax enables researchers and practitioners to efficiently scale evolutionary algorithms to modern hardware accelerators without the traditional overhead of distributed implementations.” [source](https://github.com/RobertTLange/evosax)
- **Discussions that name it:** [1](https://github.com/RobertTLange/evosax/issues/51)

### EvoTorch

**library** · by NNAISENSE · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2022-08 · active

- **What it does:** PyTorch evolutionary computation library with distributed evolution strategies and GA operators that can evaluate whole populations on a GPU and neuroevolve policies.
- **Good at:** Population-parallel search and neuroevolution on a single GPU.
- **Weak at:** Smaller ecosystem than Nevergrad or Optuna.
- **What people say:** Most-commented GitHub issues (read this pass): "`num_actors` Fails" (8 comments); "Custom RL Environment Issue with GymNE" (7 comments); "GNN-based Meta-Learning for Sparse Portfolio Optimization" (5 comments).
- **Links:** [Repo](https://github.com/nnaisense/evotorch)
- **Discussion:** [1](https://github.com/nnaisense/evotorch/issues/4) · [2](https://github.com/nnaisense/evotorch/issues/47)
- **Popularity:** 1,154 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “EvoTorch is an open source evolutionary computation library developed at NNAISENSE, built on top of PyTorch.” [source](https://github.com/nnaisense/evotorch)
- **Discussions that name it:** [1](https://github.com/nnaisense/evotorch/pull/3) · [2](https://github.com/nnaisense/evotorch/pull/20)

### FLAML

**library** · by Microsoft · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2020-08 · active

- **What it does:** Fast lightweight AutoML and cost-aware hyperparameter tuning library.
- **Good at:** Cheap tuning of boosted trees and sklearn models.
- **Weak at:** Install and retrain-on-full-data are repeated questions.
- **What people say:** Busiest issues are installing via conda, retraining the best model on full data and a segmentation fault on an example.
- **Links:** [Repo](https://github.com/microsoft/FLAML)
- **Discussion:** [1](https://github.com/microsoft/FLAML/issues/194) · [2](https://github.com/microsoft/FLAML/issues/712) · [3](https://github.com/microsoft/FLAML/issues/223)
- **Popularity:** 4,425 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “FLAML enables economical automation and tuning for ML/AI workflows, including model selection and hyperparameter optimization under resource constraints.” [source](https://github.com/microsoft/FLAML)
- **When to use it, from the project's page** (picked by a model, not rewritten): “For common machine learning tasks like classification and regression, it quickly finds quality models for user-provided data with low computational resources.” [source](https://github.com/microsoft/FLAML)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=32864807) · [2](https://news.ycombinator.com/item?id=35736687) · [3](https://github.com/microsoft/FLAML/pull/846)

### GEPA

**library** · by gepa-ai · memory need unknown · runs on cpu · licence: MIT · released 2025-08 · active

- **What it does:** Reflective evolutionary optimiser for prompts, code and other text artefacts using an LLM to propose and Pareto-select mutations.
- **Good at:** Sample-efficient prompt and code optimisation with a local model.
- **Weak at:** Needs an LLM endpoint.
- **What people say:** Open issues ask for async versus multithreaded parallelism and report MLflow logging and API-base settings problems.
- **Links:** [Repo](https://github.com/gepa-ai/gepa)
- **Discussion:** [1](https://github.com/gepa-ai/gepa/issues/61) · [2](https://github.com/gepa-ai/gepa/issues/137) · [3](https://github.com/gepa-ai/gepa/issues/45)
- **Popularity:** 7,680 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Optimize any text parameter — prompts, code, agent architectures, configurations — using LLM-based reflection and Pareto-efficient evolutionary search.” “GEPA (Genetic-Pareto) is a framework for optimizing any system with textual parameters against any evaluation metric.” “Unlike RL or gradient-based methods that collapse execution traces into a single scalar reward, GEPA uses LLMs to *read* full execution traces — error messages, profiling data, reasoning logs — to diagnose *why* a candidate failed and propose targeted fixes.” [source](https://github.com/gepa-ai/gepa)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50721601) · [2](https://news.ycombinator.com/item?id=50279544)

### Google Vizier (OSS)

**library** · by Google · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2022-02 · active

- **What it does:** Open-source Python interface and service for black-box and hyperparameter optimisation with Gaussian-process bandit and evolutionary algorithms.
- **Good at:** Study-based client-server tuning across many workers.
- **Weak at:** More infrastructure than a local library.
- **What people say:** Most-commented GitHub issues (read this pass): "Issue running notebook" (18 comments); "PyGlove interface errors with google-vizier 0.1.13" (11 comments); "pip install google-vizier\[jax\] failed" (9 comments).
- **Links:** [Repo](https://github.com/google/vizier)
- **Discussion:** [1](https://github.com/google/vizier/issues/162) · [2](https://github.com/google/vizier/issues/1044)
- **Popularity:** 1,684 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “OSS Vizier is a Python-based service for black-box optimization and research, based on Google Vizier, one of the first hyperparameter tuning services designed to work at scale.” [source](https://github.com/google/vizier)
- **When to use it, from the project's page** (picked by a model, not rewritten): “OSS Vizier is a Python-based service for black-box optimization and research, based on Google Vizier, one of the first hyperparameter tuning services designed to work at scale.” [source](https://github.com/google/vizier)
- **Discussions that name it:** [1](https://github.com/google/vizier/issues/519) · [2](https://news.ycombinator.com/item?id=23023843) · [3](https://news.ycombinator.com/item?id=19020568)

### HEBO

**library** · by Huawei Noah's Ark Lab · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: unclear: no top-level licence file; see the repo's licence-clarification issue · released 2021-09 · active

- **What it does:** Heteroscedastic evolutionary Bayesian optimisation library with input warping and mixed-variable support, from a hyperparameter-tuning challenge win.
- **Good at:** Strong black-box tuning for expensive objectives.
- **Weak at:** Licence is unclear at repo root.
- **What people say:** The licence-clarification issue is among its busiest, alongside value-support errors and a pymoo operator removal.
- **Links:** [Repo](https://github.com/huawei-noah/HEBO)
- **Discussion:** [1](https://github.com/huawei-noah/HEBO/issues/101) · [2](https://github.com/huawei-noah/HEBO/issues/2) · [3](https://github.com/huawei-noah/HEBO/issues/19)
- **Popularity:** 2,825 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Optimisation framework enabling efficient in silico design of the CDRH3 region.” [source](https://github.com/huawei-noah/HEBO)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=39953315)

### Hyperopt

**library** · by James Bergstra and community · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2011-09 · maintained

- **What it does:** Original Python TPE and random-search library with Spark and MongoDB distribution.
- **Good at:** Established TPE implementation used in many older projects.
- **Weak at:** Largely overtaken by Optuna in features and ergonomics.
- **What people say:** Most-commented GitHub issues (read this pass): "Documentation for saving and reloading evaluations with Trials" (51 comments); "Hyperopt :IndexError: list index out of range" (39 comments); "hp.quniform giving float values for integer range." (24 comments).
- **Links:** [Repo](https://github.com/hyperopt/hyperopt)
- **Discussion:** [1](https://github.com/hyperopt/hyperopt/issues/267) · [2](https://github.com/hyperopt/hyperopt/issues/565)
- **Popularity:** 7,601 GitHub stars

### inspyred

**library** · by Aaron Garrett · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2012-03 · maintained

- **What it does:** Python framework for bio-inspired algorithms (GA, ES, NSGA-II, PSO).
- **Good at:** Readable classic evolutionary computation.
- **Weak at:** Little recent change.
- **What people say:** Issues about pip install on Python 3 and teaching NSGA-II with earlier data.
- **Links:** [Repo](https://github.com/aarongarrett/inspyred)
- **Discussion:** [1](https://github.com/aarongarrett/inspyred/issues/2) · [2](https://github.com/aarongarrett/inspyred/issues/18) · [3](https://github.com/aarongarrett/inspyred/issues/23)
- **Popularity:** 202 GitHub stars · licence on record: MIT

### Jenetics

**library** · by Franz Wilhelmstötter · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2013-12 · active

- **What it does:** Java library for genetic algorithms, genetic programming and multi-objective evolution with a stream-based API.
- **Good at:** Evolutionary search in JVM projects.
- **Weak at:** Java only.
- **What people say:** Busiest issues: gene constraints, grammar-based evolution and customising fitness evaluation.
- **Links:** [Repo](https://github.com/jenetics/jenetics)
- **Discussion:** [1](https://github.com/jenetics/jenetics/issues/287) · [2](https://github.com/jenetics/jenetics/issues/767) · [3](https://github.com/jenetics/jenetics/issues/325)
- **Popularity:** 912 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Jenetics is a Genetic Algorithm, Evolutionary Algorithm, Grammatical Evolution, Genetic Programming, and Multi-objective Optimization library, written in modern day Java.” [source](https://github.com/jenetics/jenetics)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It also contains classes for solving multi-objective problems (MOEA) and doing Grammatical Evolution (GE).” [source](https://github.com/jenetics/jenetics)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=26687866) · [2](https://github.com/jenetics/jenetics/issues/330)

### LLaMEA and OpenELM

**library** · by XAI-liacs (Leiden); CarperAI · depends on the LLM params · needs about 8 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023-11 · maintained

- **What it does:** LLaMEA asks an LLM to write and evolve metaheuristic optimisers themselves; OpenELM implements evolution through large models with MAP-Elites.
- **Good at:** Research into automatically designing optimisation algorithms.
- **Weak at:** OpenELM has been idle since late 2023; both need an LLM endpoint.
- **What people say:** Most-commented GitHub issues (read this pass): "Integrate LLM history feature (openai, gemini)" (5 comments).
- **Links:** [Repo](https://github.com/XAI-liacs/LLaMEA) · [Home](https://github.com/CarperAI/OpenELM)
- **Discussion:** [1](https://github.com/XAI-liacs/LLaMEA/issues/67)
- **Popularity:** 137 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/XAI-liacs/LLaMEA/pull/93)

### MEALPY

**library** · by Nguyen Van Thieu · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2020-03 · active

- **What it does:** Python collection of many metaheuristic algorithms (swarm, evolutionary, physics-inspired) with a common API.
- **Good at:** Trying many nature-inspired optimisers.
- **Weak at:** Large zoo, quality varies.
- **What people say:** Top issues ask about neural-network tuning, multiple stopping criteria and control of randomness.
- **Links:** [Repo](https://github.com/thieu1995/mealpy)
- **Discussion:** [1](https://github.com/thieu1995/mealpy/issues/32) · [2](https://github.com/thieu1995/mealpy/issues/97) · [3](https://github.com/thieu1995/mealpy/issues/61)
- **Popularity:** 1,297 GitHub stars · licence on record: MIT
- **When to use it, from the project's page** (picked by a model, not rewritten): “Analyse rate of convergence of algorithms.” [source](https://github.com/thieu1995/mealpy)
- **Discussions that name it:** [1](https://github.com/thieu1995/mealpy/issues/167)

### Nevergrad

**library** · by Meta AI Research · needs about 0.2 GB of memory (estimate) · runs on cpu, apple · licence: MIT · released 2018-11 · maintained

- **What it does:** Toolbox of gradient-free optimisers (differential evolution, CMA, particle swarm, Bayesian-style and the NGOpt meta-optimiser) behind one interface with parametrisation helpers.
- **Good at:** Trying many derivative-free optimisers on one problem quickly.
- **Weak at:** Documentation described as a work in progress; last tagged release April 2025.
- **What people say:** Most-commented GitHub issues (read this pass): "What are the best practices for circular parameters?" (19 comments); "How to handle randomness in optimizer" (18 comments); "Ability to tune the underlying bayes_opt params" (15 comments).
- **Links:** [Repo](https://github.com/facebookresearch/nevergrad)
- **Discussion:** [1](https://github.com/facebookresearch/nevergrad/issues/759) · [2](https://github.com/facebookresearch/nevergrad/issues/4)
- **Popularity:** 4,236 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=37884149) · [2](https://news.ycombinator.com/item?id=31105852) · [3](https://news.ycombinator.com/item?id=26293652) · [4](https://news.ycombinator.com/item?id=23793847)

### NiaPy

**library** · by NiaOrg · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2018-02 · active

- **What it does:** Python microframework of nature-inspired algorithms.
- **Good at:** Teaching and trying swarm algorithms.
- **Weak at:** Small community.
- **What people say:** Users ask about manually initialising the population and deprecation warnings.
- **Links:** [Repo](https://github.com/NiaOrg/NiaPy)
- **Discussion:** [1](https://github.com/NiaOrg/NiaPy/issues/179) · [2](https://github.com/NiaOrg/NiaPy/issues/297) · [3](https://github.com/NiaOrg/NiaPy/issues/282)
- **Popularity:** 282 GitHub stars · licence on record: MIT

### NLopt

**library** · by Steven G. Johnson and contributors · needs about 50 MB of memory (estimate) · runs on cpu, phone · licence: mixed free licences (MIT, LGPL and others per algorithm; see COPYING) · released 2013-08 (GitHub) · active

- **What it does:** C library wrapping many global and local derivative-free and gradient-based optimisers behind one interface, with bindings for Python, Julia, R and more.
- **Good at:** Trying many algorithms in compiled code with bound and nonlinear constraints.
- **Weak at:** Licences differ per algorithm.
- **What people say:** Most-commented GitHub issues (read this pass): "nlopt compilation failed at "make" step on AIX7.2" (29 comments); "need support for soft feasibility constraints" (18 comments); "Parallel Optimization" (16 comments).
- **Links:** [Repo](https://github.com/stevengj/nlopt)
- **Discussion:** [1](https://github.com/stevengj/nlopt/issues/335) · [2](https://github.com/stevengj/nlopt/issues/30)
- **Popularity:** 2,292 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=7970347) · [2](https://news.ycombinator.com/item?id=4147624) · [3](https://github.com/stevengj/nlopt/pull/569)

### OpenEvolve

**tool-app** · by Algorithmic Superintelligence community (codelion) · depends on the LLM backend params · needs about 8 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-05 · active

- **What it does:** Open implementation of the AlphaEvolve idea: an LLM mutates programs while MAP-Elites and island populations select by your scoring function.
- **Good at:** Optimising any code you can score automatically, with any OpenAI-compatible endpoint (including a local server) as the mutator.
- **Weak at:** The Quick Start defaults to a hosted Gemini model and the README gives no guidance for small local models; results depend on the LLM.
- **What people say:** Most-commented GitHub issues (read this pass): "Not respecting the EVOLVE-BLOCK-START / END markers" (22 comments); "\[feature\] Implement ideas from the Darwin-Godel Machine paper to evolve th…" (20 comments); "Seems a new circle packing result (2.635977) when reproducing your example…" (18 comments).
- **Links:** [Repo](https://github.com/algorithmicsuperintelligence/openevolve) · [Paper](https://huggingface.co/papers/2511.20987)
- **Discussion:** [1](https://huggingface.co/papers/2511.20987) · [2](https://github.com/algorithmicsuperintelligence/openevolve/issues/106) · [3](https://github.com/algorithmicsuperintelligence/openevolve/issues/53)
- **Popularity:** 7,924 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “It uses LLMs to mutate programs and evolves them with MAP-Elites and island populations, so you can point it at any problem you can score.” [source](https://github.com/algorithmicsuperintelligence/openevolve)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Good fits are performance optimization, algorithm discovery, scientific computing, competitive programming and multi-objective problems.” [source](https://github.com/algorithmicsuperintelligence/openevolve)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48958865) · [2](https://news.ycombinator.com/item?id=48464442)

### Optuna

**library** · by Preferred Networks and community · needs about 0.2 GB of memory (estimate) · runs on cpu, apple, nvidia, amd · licence: MIT · released 2018-02 · active

- **What it does:** Hyperparameter optimisation framework with TPE, CMA-ES, GP and NSGA samplers, pruning of bad trials, a dashboard and many ML-library integrations; OptunaHub hosts community samplers.
- **Good at:** Define-by-run search spaces, pruning, and parallel studies over a shared database.
- **Weak at:** Sampler details bite: duplicate trial suggestions, pruning of noisy curves and slow database storage.
- **What people say:** The most-commented issues are about the sampler suggesting duplicate parameter values wasting budget, pruning too aggressively when the objective is jittery, time-based pruning, a Dask integration and storage slowing execution. Another thread reports JSON decode errors in JournalStorage.
- **Links:** [Repo](https://github.com/optuna/optuna) · [Home](https://github.com/optuna/optunahub-registry)
- **Discussion:** [1](https://github.com/optuna/optuna/issues?q=is%3Aissue+sort%3Acomments-desc)
- **Popularity:** 15,129 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49660371) · [2](https://news.ycombinator.com/item?id=49596718) · [3](https://news.ycombinator.com/item?id=49169157)

### pagmo2 / pygmo

**library** · by European Space Agency · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: GPL-3.0-or-later or LGPL-3.0-or-later (dual) · released 2017-01 · active

- **What it does:** C++ library with Python bindings for massively parallel optimisation using an archipelago of islands with many algorithms (DE, PSO, CMA-ES, NSGA-II, SADE).
- **Good at:** Parallel island-model optimisation of expensive functions.
- **Weak at:** Copyleft licence; API takes effort.
- **What people say:** Most-commented GitHub issues (read this pass): "Tutorials/examples for multi-objective custom UDPs" (17 comments); "Segfault during evolution with MHACO" (17 comments); "Pagmo Installation Package" (16 comments).
- **Links:** [Repo](https://github.com/esa/pagmo2)
- **Discussion:** [1](https://github.com/esa/pagmo2/issues/149) · [2](https://github.com/esa/pagmo2/issues/382)
- **Popularity:** 943 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41102765)

### Platypus and jMetal / jMetalPy

**library** · by Project-Platypus; jMetal team (University of Malaga) · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: Platypus: GPL-3.0; jMetal: MIT · released 2014-05 · active

- **What it does:** Multi-objective optimisation frameworks (Python and Java) with NSGA-II, MOEA/D, SPEA2 and quality indicators.
- **Good at:** Reference multi-objective algorithms and indicators.
- **Weak at:** Platypus's GPL licence; slower than pymoo for large runs.
- **What people say:** Most-commented GitHub issues (read this pass): "Experimenter using own problem" (12 comments); "Is it possible to run 'hyp.calculate' on individual instances of 'algorith…" (11 comments); "How to change the population size, max number of generations, crossover an…" (11 comments).
- **Links:** [Repo](https://github.com/Project-Platypus/Platypus) · [Home](https://github.com/jMetal/jMetal)
- **Discussion:** [1](https://github.com/Project-Platypus/Platypus/issues/145) · [2](https://github.com/Project-Platypus/Platypus/issues/15)
- **Popularity:** 654 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/Project-Platypus/Platypus/issues/79) · [2](https://github.com/Project-Platypus/Platypus/issues/68) · [3](https://github.com/Project-Platypus/Platypus/issues/62) · [4](https://github.com/Project-Platypus/Platypus/issues/27)

### pycma (CMA-ES)

**library** · by Nikolaus Hansen and contributors · needs about 0.1 GB of memory (estimate) · runs on cpu, apple · licence: BSD-3-Clause (verify in the repo LICENSE; the page did not show it) · released 2016-09 · active

- **What it does:** Official Python implementation of the CMA-ES algorithm for hard continuous and mixed-integer problems, with bound and nonlinear-constraint handling, noise handling and ask-and-tell use.
- **Good at:** Difficult non-convex continuous problems up to a few hundred dimensions.
- **Weak at:** Some documentation (FAQs, HowTos) is still marked under development; the repo carries about 100 open issues.
- **What people say:** Most-commented GitHub issues (read this pass): "A function where covariance matrix is needed/decisive?" (44 comments); "How to choose a proper popsize？" (14 comments); "useless ask()" (13 comments).
- **Links:** [Repo](https://github.com/CMA-ES/pycma)
- **Discussion:** [1](https://github.com/CMA-ES/pycma/issues/356) · [2](https://github.com/CMA-ES/pycma/issues/140)
- **Popularity:** 1,369 GitHub stars
- **Discussions that name it:** [1](https://github.com/CMA-ES/pycma/pull/336) · [2](https://github.com/CMA-ES/pycma/pull/178) · [3](https://news.ycombinator.com/item?id=48462734)

### PyGAD

**library** · by Ahmed Fawzy Gad · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2018-12 · active

- **What it does:** Easy genetic algorithm library that can also train Keras or PyTorch networks with a GA.
- **Good at:** Learning GAs with a short API and examples.
- **Weak at:** Less rigorous and less featureful than DEAP or pymoo for research.
- **What people say:** Most-commented GitHub issues (read this pass): "How to avoid calculating the fitness multiple times?" (21 comments); "Inconsistency between codes in tutorial and the codes in github" (13 comments); "Issue with pygad.load()" (11 comments).
- **Links:** [Repo](https://github.com/ahmedfgad/GeneticAlgorithmPython)
- **Discussion:** [1](https://github.com/ahmedfgad/GeneticAlgorithmPython/issues/160) · [2](https://github.com/ahmedfgad/GeneticAlgorithmPython/issues/7)
- **Popularity:** 2,236 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/ahmedfgad/GeneticAlgorithmPython/issues/88)

### pymoo

**library** · by Julian Blank (repo now under the-dual-space) · needs about 0.3 GB of memory (estimate) · runs on cpu, apple · licence: Apache-2.0 · released 2017-09 · active

- **What it does:** Single- and multi-objective evolutionary algorithms (GA, DE, CMA-ES, PSO, NSGA-II, NSGA-III, R-NSGA-III, MOEA/D) with visualisation and decision-making tools.
- **Good at:** Pareto-front problems with constraints and good plotting.
- **Weak at:** Pure-Python speed limits for expensive populations.
- **What people say:** The repository now sits under the-dual-space organisation after originally being published as anyoptimization/pymoo, and the README still points to PyPI for the official release. Most-commented GitHub issues (read this pass): "How to continue the calculation based on the results of the previous gener…" (24 comments); "Setting a starting solution in Pymoo does not work" (23 comments); "about MultiObjectiveSpaceToleranceTermination" (22 comments).
- **Links:** [Repo](https://github.com/the-dual-space/pymoo)
- **Discussion:** [1](https://github.com/the-dual-space/pymoo/issues/373) · [2](https://github.com/the-dual-space/pymoo/issues/429)
- **Popularity:** 3,010 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=37536780) · [2](https://news.ycombinator.com/item?id=37014684) · [3](https://news.ycombinator.com/item?id=23675820)

### QDax and pyribs (quality-diversity)

**library** · by Adaptive & Intelligent Robotics Lab (Imperial); ICAROS lab (USC) · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2020-09 · active

- **What it does:** Libraries for MAP-Elites and related quality-diversity methods that return a whole archive of high-performing but different solutions; QDax runs them in JAX on accelerators.
- **Good at:** Producing varied solution repertoires for robots, games and design.
- **Weak at:** Research-oriented APIs.
- **What people say:** Most-commented GitHub issues (read this pass): "\[BUG\] std::__1::system_error: condition_variable wait failed: Invalid argu…" (10 comments); "\[FEATURE REQUEST\] Adjustments to use negative objectives (cost)?" (10 comments); "\[BUG\] GradientArboresenceEmitter bounds leads to internal indexing issue" (10 comments).
- **Links:** [Repo](https://github.com/icaros-usc/pyribs) · [Home](https://github.com/adaptive-intelligent-robotics/QDax)
- **Discussion:** [1](https://github.com/icaros-usc/pyribs/issues/175) · [2](https://github.com/icaros-usc/pyribs/issues/283)
- **Popularity:** 272 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/icaros-usc/pyribs/pull/36) · [2](https://github.com/icaros-usc/pyribs/pull/92)

### scikit-opt

**library** · by Guo Fei · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2017-12 · maintained

- **What it does:** Small Python package of genetic algorithm, particle swarm, simulated annealing, ant colony and other heuristics with a simple API and Chinese-language community.
- **Good at:** Quick heuristics for small combinatorial or numeric problems.
- **Weak at:** Limited constraint handling.
- **What people say:** Top threads (some in Chinese) are about dimension-1 GA, constraints not taking effect and capacitated VRP with time windows.
- **Links:** [Repo](https://github.com/guofei9987/scikit-opt)
- **Discussion:** [1](https://github.com/guofei9987/scikit-opt/issues/74) · [2](https://github.com/guofei9987/scikit-opt/issues/52) · [3](https://github.com/guofei9987/scikit-opt/issues/26)
- **Popularity:** 6,734 GitHub stars · licence on record: MIT

### SciPy optimize (differential_evolution, dual_annealing, shgo, basinhopping)

**library** · by SciPy developers · needs about 0.1 GB of memory (estimate) · runs on cpu, apple, nvidia, amd · licence: BSD-3-Clause · released 2011-03 (GitHub repo) · active

- **What it does:** Standard-library-grade global optimisers in Python plus local solvers such as Nelder-Mead and L-BFGS-B.
- **Good at:** Dependency-free first attempt at a black-box problem with workers for parallel evaluation.
- **Weak at:** Fewer modern evolutionary variants and no multi-objective support.
- **What people say:** Most-commented GitHub issues (read this pass): "ENH: The Fortran 77 implementation of COBYLA is buggy and challenging to m…" (130 comments); "Memory Allocation Fault in LU factorization" (110 comments); "trouble installing on apple silicon M1" (107 comments).
- **Links:** [Repo](https://github.com/scipy/scipy)
- **Discussion:** [1](https://github.com/scipy/scipy/issues/18118) · [2](https://github.com/scipy/scipy/issues/7131)
- **Popularity:** 15,280 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9727605) · [2](https://news.ycombinator.com/item?id=47614656)

### ShinkaEvolve

**tool-app** · by Sakana AI · depends on the LLM backend params · needs about 8 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-09 · active

- **What it does:** LLM-plus-evolution framework for scientific code with an ensemble of LLMs as mutation operators, a cross-island archive, budget caps and optional local OpenAI-compatible servers for embeddings.
- **Good at:** Tasks with a verifier and a numeric metric, with parallel evaluation on one machine or Slurm.
- **Weak at:** Defaults to hosted frontier models; budget cap is explicitly not a hard limit.
- **What people say:** Most-commented GitHub issues (read this pass): "dynamic_sampling.py - RuntimeWarning: invalid value encountered in add" (12 comments).
- **Links:** [Repo](https://github.com/SakanaAI/ShinkaEvolve)
- **Discussion:** [1](https://github.com/SakanaAI/ShinkaEvolve/issues/38)
- **Popularity:** 1,567 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “By leveraging the creative capabilities of LLMs and the optimization power of evolutionary search, shinka enables automated exploration and improvement of scientific code.” “The system is inspired by the AI Scientist, AlphaEvolve and the Darwin Goedel Machine: It maintains a population of programs that evolve over generations, with an ensemble of LLMs acting as intelligent mutation operators that suggest code improvements.” [source](https://github.com/SakanaAI/ShinkaEvolve)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It maintains an archive of successful solutions, enabling knowledge transfer between different evolutionary islands. shinka is particularly well-suited for scientific tasks where there is a verifier available and the goal is to optimize performance metrics while maintaining code correctness and readability.” [source](https://github.com/SakanaAI/ShinkaEvolve)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48416916) · [2](https://news.ycombinator.com/item?id=46212868)

### SMAC3

**library** · by AutoML.org (Freiburg and Hannover) · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause-style 'SMAC License' · released 2016-08 · active

- **What it does:** Bayesian optimisation with random-forest surrogates and Hyperband for algorithm configuration and hyperparameter tuning, including mixed and conditional spaces.
- **Good at:** Conditional and categorical search spaces and algorithm configuration.
- **Weak at:** Needs SWIG/pyrfr style dependencies; smaller community than Optuna.
- **What people say:** Most-commented GitHub issues (read this pass): "Unexpected keyword argument 'rng' in smac and pyrfr==0.7.2" (27 comments); "Avoid workers waiting for training of surrogate model to finish" (20 comments); "Default parameter value is ignored for initial design" (17 comments).
- **Links:** [Repo](https://github.com/automl/SMAC3)
- **Discussion:** [1](https://github.com/automl/SMAC3/issues/365) · [2](https://github.com/automl/SMAC3/issues/1170)
- **Popularity:** 1,275 GitHub stars
- **Discussions that name it:** [1](https://github.com/automl/SMAC3/pull/663) · [2](https://github.com/automl/SMAC3/pull/515) · [3](https://github.com/automl/SMAC3/pull/486) · [4](https://github.com/automl/SMAC3/pull/551) · [5](https://github.com/automl/SMAC3/pull/228)

### Syne Tune

**library** · by AWS Labs · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2021-10 · active

- **What it does:** Library for asynchronous hyperparameter and architecture search with ASHA, Bayesian, multi-fidelity and multi-objective schedulers.
- **Good at:** Large parallel tuning runs.
- **Weak at:** Designed for many workers.
- **What people say:** Issues cover trials versus search-space size, simulated runs on discrete spaces and rung settings.
- **Links:** [Repo](https://github.com/syne-tune/syne-tune)
- **Discussion:** [1](https://github.com/syne-tune/syne-tune/issues/415) · [2](https://github.com/syne-tune/syne-tune/issues/505) · [3](https://github.com/syne-tune/syne-tune/issues/777)
- **Popularity:** 427 GitHub stars · licence on record: Apache-2.0

### EvoJAX, scikit-optimize, GPyOpt and PySwarms

**library** · by Google; scikit-optimize team; Sheffield ML; ljvmiranda921 · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 (EvoJAX); BSD-3-Clause (scikit-optimize, GPyOpt); MIT (PySwarms) · released 2014-08 · superseded

- **What it does:** Older black-box tools: EvoJAX hardware-accelerated neuroevolution, scikit-optimize GP/forest Bayesian optimisation, GPyOpt GP optimisation and PySwarms particle swarms.
- **Good at:** Reading old tutorials and reproducing older papers.
- **Weak at:** EvoJAX, scikit-optimize and GPyOpt repositories are archived; PySwarms has had no activity since 2024.
- **What people say:** Most-commented GitHub issues (read this pass): "Picking initial points with latin hypercubes" (40 comments); "0.1 release" (32 comments); "scikit-optimize logo" (28 comments).
- **Links:** [Repo](https://github.com/scikit-optimize/scikit-optimize) · [Home](https://github.com/google/evojax)
- **Discussion:** [1](https://github.com/scikit-optimize/scikit-optimize/issues/433) · [2](https://github.com/scikit-optimize/scikit-optimize/issues/79)
- **Popularity:** 2,830 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/scikit-optimize/scikit-optimize/pull/343) · [2](https://github.com/scikit-optimize/scikit-optimize/pull/262) · [3](https://github.com/scikit-optimize/scikit-optimize/pull/317) · [4](https://github.com/scikit-optimize/scikit-optimize/pull/234) · [5](https://github.com/scikit-optimize/scikit-optimize/pull/145)

## Where to watch

- github.com/optuna/optuna and OptunaHub
- github.com/CMA-ES/pycma
- GECCO and EvoStar proceedings
- r/MachineLearning and r/optimization
- github.com/algorithmicsuperintelligence/openevolve
- Hugging Face papers search 'evolutionary search'
