# Gaussian processes, Bayesian and hyperparameter optimisation (GPyTorch, BoTorch/Ax, SMAC3, Optuna, Hyperopt)

*Family: [Time series, tabular & classic ML](README.md) · 17 entries · maturity: mature · researched 2026-12-02*

Fits probabilistic surrogate models (Gaussian processes, random forests, tree-structured estimators) to expensive experiments and chooses the next setting to try, for tuning models or any costly black-box function.

**Uses:** tuning hyperparameters of gradient boosting or neural networks; lab and materials experiment design; calibrating simulators; A/B and adaptive experiments; uncertainty-aware regression on small data

## State of play

Optuna is the usual first choice for hyperparameter tuning, with its imperative define-by-run API, pruning and dashboard; it reached v5 in late 2026. Hyperopt is older and its repository shows only a handful of stale open issues, so most new projects pick Optuna. SMAC3 (random-forest surrogate, strong on mixed and conditional spaces) is the AutoML-research choice. For real Bayesian optimisation with Gaussian processes the stack is GPyTorch under BoTorch under Ax (Meta), with GPJax and GPflow as JAX and TensorFlow equivalents. scikit-optimize was archived in February 2024 and people are told to move on. Everything here runs on CPU and a modest GPU; Gaussian processes themselves scale badly past tens of thousands of points without sparse or inducing-point tricks.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Ax (Adaptive Experimentation Platform)](#ax-adaptive-experimentation-platform) | library | 2 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [BayBE](#baybe) | library | 1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [BayesianOptimization](#bayesianoptimization) | library | 0.2 GB | ≤16 GB | cpu | MIT | maintained |
| [BoTorch](#botorch) | library | 2 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [Google Vizier (open-source)](#google-vizier-open-source) | library | 1 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [GPflow](#gpflow) | library | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [GPJax](#gpjax) | library | 2 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [GPy](#gpy) | library | 0.5 GB | ≤16 GB | cpu | BSD-3-Clause | maintained |
| [GPyTorch](#gpytorch) | library | 2 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [HEBO](#hebo) | library | 1 GB | ≤16 GB | cpu, nvidia | see repo (GitHub detects no licence file) | maintained |
| [Hyperopt](#hyperopt) | library | 0.5 GB | ≤16 GB | cpu | BSD-3-Clause | maintained |
| [Optuna](#optuna) | library | 0.5 GB | ≤16 GB | cpu | MIT | active |
| [OptunaHub](#optunahub) | library | 0.2 GB | ≤16 GB | cpu | MIT | active |
| [Orion](#orion) | library | 0.5 GB | ≤16 GB | cpu | BSD-3-Clause | maintained |
| [scikit-learn GaussianProcessRegressor and GaussianProcessClassifier](#scikit-learn-gaussianprocessregressor-and-gaussianprocessclassifier) | classical-method | 0.5 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [SMAC3](#smac3) | library | 1 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [scikit-optimize (skopt)](#scikit-optimize-skopt) | library | 0.2 GB | ≤16 GB | cpu | BSD-3-Clause | superseded |

## Entries

### Ax (Adaptive Experimentation Platform)

**library** · by Meta · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2019 · active

- **What it does:** A platform for adaptive experiments that wraps BoTorch with a simple client loop (ask for trials, report results), storage and A/B-test style tooling.
- **Good at:** Running real-world experiments with constraints, multiple objectives and noisy measurements through a friendly interface.
- **Weak at:** Heavier than Optuna for plain model tuning; API changed substantially at the 1.0 release.
- **What people say:** One GitHub issue shows a user comparing Ax's acquisition-function candidates against random selection on a 4,000-row regression dataset.
- **Links:** [Repo](https://github.com/meta/Ax) · [Home](https://ax.dev/)
- **Discussion:** [1](https://github.com/meta/Ax/issues/1557)
- **Popularity:** 2,853 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/meta/Ax/issues/768) · [2](https://github.com/meta/Ax/pull/2938) · [3](https://github.com/meta/Ax/issues/769)

### BayBE

**library** · by Merck KGaA (EMD Group) · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2023 · active

- **What it does:** Bayesian optimisation and design of experiments aimed at chemistry and lab work, with categorical and chemical-descriptor encodings and transfer learning across campaigns.
- **Good at:** Experiment campaigns where parameters are substances or other non-numeric choices.
- **Weak at:** Narrower focus than general tuners.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/emdgroup/baybe)
- **Popularity:** 540 GitHub stars · licence on record: Apache-2.0

### BayesianOptimization

**library** · by community · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2014 · maintained

- **What it does:** A minimal pure-Python Gaussian-process Bayesian optimiser for low-dimensional continuous problems.
- **Good at:** Getting started quickly with a handful of continuous parameters.
- **Weak at:** Limited to simple spaces; no pruning or multi-objective features.
- **What people say:** One thread asks how to make the optimiser search integer-valued parameters, since it samples floats by default. Other threads in the set concern Keras Tuner's class with the same name rather than this package.
- **Links:** [Repo](https://github.com/bayesian-optimization/BayesianOptimization)
- **Discussion:** [1](https://stackoverflow.com/questions/57182358)
- **Popularity:** 8,739 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Bayesian optimization works by constructing a posterior distribution of functions (gaussian process) that best describes the function you want to optimize.” [source](https://github.com/bayesian-optimization/BayesianOptimization)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Therefore Bayesian Optimization is most adequate for situations where sampling the function to be optimized is a very expensive endeavor.” [source](https://github.com/bayesian-optimization/BayesianOptimization)
- **Discussions that name it:** [1](https://github.com/bayesian-optimization/BayesianOptimization/pull/441) · [2](https://github.com/bayesian-optimization/BayesianOptimization/pull/549)

### BoTorch

**library** · by Meta · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2018 · active

- **What it does:** A modular Bayesian optimisation library on PyTorch with Monte-Carlo acquisition functions, multi-objective and constrained optimisation, using GPyTorch models.
- **Good at:** Research-grade, customisable Bayesian optimisation with native GPU and autograd.
- **Weak at:** A toolkit rather than a turnkey tuner; users usually go through Ax for a ready workflow.
- **What people say:** Engineers report using BoTorch for expensive simulation-based design, such as particle accelerator work, where it needs far fewer solver runs than design-of-experiments sampling. One team built its own engineering optimisation framework on top of it.
- **Links:** [Repo](https://github.com/meta-pytorch/botorch) · [Home](https://botorch.org/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=37349667) · [2](https://news.ycombinator.com/item?id=37348798)
- **Popularity:** 3,664 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “BoTorch is a library for Bayesian Optimization built on PyTorch.” [source](https://github.com/meta-pytorch/botorch)

### Google Vizier (open-source)

**library** · by Google · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2022 · maintained

- **What it does:** Open-source Python interface and algorithms based on the internal Google Vizier black-box optimisation service, runnable fully locally.
- **Good at:** A principled study-and-trial model and several built-in algorithms including GP-bandit.
- **Weak at:** Less documentation and community than Optuna.
- **What people say:** Commenters mostly discuss Vizier as the design behind Google's internal tuning service, and cite its published white paper for the approach. One GitHub issue reports a notebook failing in its first cell after pip install google-vizier.
- **Links:** [Repo](https://github.com/google/vizier)
- **Discussion:** [1](https://news.ycombinator.com/item?id=23023843) · [2](https://news.ycombinator.com/item?id=19020568) · [3](https://github.com/google/vizier/issues/162)
- **Popularity:** 1,684 GitHub stars · licence on record: Apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “OSS Vizier is a Python-based service for black-box optimization and research, based on Google Vizier, one of the first hyperparameter tuning services designed to work at scale.” [source](https://github.com/google/vizier)
- **Discussions that name it:** [1](https://github.com/google/vizier/issues/1044) · [2](https://github.com/google/vizier/issues/519)

### GPflow

**library** · by community (Secondmind, Prowler and others) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2016 · maintained

- **What it does:** Gaussian processes in TensorFlow 2 with variational and sparse approximations.
- **Good at:** Clean variational GP models for TensorFlow users.
- **Weak at:** Tied to TensorFlow and TensorFlow Probability.
- **What people say:** Researchers point to GPflow as the code to use for sparse Gaussian processes on large datasets, and one says they use it to train on GPUs in research.
- **Links:** [Repo](https://github.com/GPflow/GPflow)
- **Discussion:** [1](https://news.ycombinator.com/item?id=21003173) · [2](https://news.ycombinator.com/item?id=25609793) · [3](https://news.ycombinator.com/item?id=17592936)
- **Popularity:** 1,922 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “GPflow is a package for building Gaussian process models in Python.” “It implements modern Gaussian process inference for composable kernels and likelihoods.” [source](https://github.com/GPflow/GPflow)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=29859722)

### GPJax

**library** · by community (JaxGaussianProcesses) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2020 · active

- **What it does:** Gaussian processes in JAX and Equinox with composable kernels and variational inference.
- **Good at:** JAX-native, differentiable GP research code.
- **Weak at:** Smaller user base than GPyTorch.
- **Links:** [Repo](https://github.com/QuantClimate/GPJax)
- **Popularity:** 679 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/QuantClimate/GPJax/pull/230) · [2](https://github.com/QuantClimate/GPJax/pull/43) · [3](https://github.com/QuantClimate/GPJax/pull/357) · [4](https://github.com/QuantClimate/GPJax/pull/90)

### GPy

**library** · by Sheffield ML group / community · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2012 · maintained

- **What it does:** The classic NumPy-based Gaussian process library with a wide kernel catalogue, sparse GPs and GP latent-variable models.
- **Good at:** Small-data GP regression with many kernels, and teaching.
- **Weak at:** CPU only, slow at scale, and it broke on NumPy 1.24 and later until patched.
- **What people say:** A NumPy-compatibility bug (np.int style removals) hit users in 2023 and was closed in November 2023, a sign that upkeep depends on a few volunteers.
- **Links:** [Repo](https://github.com/SheffieldML/GPy)
- **Discussion:** [1](https://github.com/SheffieldML/GPy/issues/1004)
- **Popularity:** 2,171 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/SheffieldML/GPy/issues/63) · [2](https://github.com/SheffieldML/GPy/issues/366)

### GPyTorch

**library** · by Cornell (Cornellius GP) and community · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2017 · maintained

- **What it does:** Gaussian processes in PyTorch using blackbox matrix-matrix inference, with exact, scalable (KISS-GP), variational and deep-kernel models on GPU.
- **Good at:** Scaling Gaussian processes to large datasets on a GPU and composing them with PyTorch networks.
- **Weak at:** Needs care with kernels and inducing points; releases are infrequent (1.15.2 in February 2026).
- **What people say:** Practitioners say GPyTorch is much faster than scikit-learn's Gaussian processes, and one found it easy to fit high-performance models with it. Kernel design is still the hard part, one user says, and GPU support made some of their work feasible.
- **Links:** [Repo](https://github.com/cornellius-gp/gpytorch) · [Home](https://gpytorch.ai/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=30474522) · [2](https://news.ycombinator.com/item?id=27375178) · [3](https://news.ycombinator.com/item?id=36852950)
- **Popularity:** 3,945 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “GPyTorch is a Gaussian process library implemented using PyTorch.” [source](https://github.com/cornellius-gp/gpytorch)

### HEBO

**library** · by Huawei Noah's Ark Lab · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: see repo (GitHub detects no licence file) · released 2021 · maintained

- **What it does:** A heteroscedastic evolutionary Bayesian optimisation library that handles noisy, non-stationary objectives and mixed spaces.
- **Good at:** Robust black-box tuning with input and output warping.
- **Weak at:** Licence is unclear from the repository metadata; smaller community.
- **What people say:** One commenter simply says HEBO is better than everything else, with no reasons given.
- **Links:** [Repo](https://github.com/huawei-noah/HEBO)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39953315)
- **Popularity:** 2,825 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Optimisation framework enabling efficient in silico design of the CDRH3 region.” [source](https://github.com/huawei-noah/HEBO)
- **Discussions that name it:** [1](https://github.com/huawei-noah/HEBO/issues/101) · [2](https://github.com/huawei-noah/HEBO/pull/84)

### Hyperopt

**library** · by community (James Bergstra and contributors) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2011 · maintained

- **What it does:** Distributed asynchronous hyperparameter search with TPE, random search and adaptive TPE, using MongoDB or Spark for parallel trials.
- **Good at:** Wide range of sampling distributions and nested conditional spaces; widely embedded in older code.
- **Weak at:** Fewer features than Optuna (pruning, dashboard); open issues are mostly stale (pymongo 4 support, progress bars, cloudpickle errors).
- **What people say:** All five open issues carry the stale label, mostly about progress bars and MongoTrials and a request for newer pymongo support; practitioners comparing it with Optuna lean towards Optuna for new work.
- **Links:** [Repo](https://github.com/hyperopt/hyperopt)
- **Discussion:** [1](https://github.com/hyperopt/hyperopt/issues/932) · [2](https://github.com/hyperopt/hyperopt/issues/937) · [3](https://dev.to/jakubczakon/optuna-vs-hyperopt-which-hyperparameter-optimization-library-should-you-choose-j7a)
- **Popularity:** 7,601 GitHub stars
- **Discussions that name it:** [1](https://github.com/hyperopt/hyperopt/issues/565) · [2](https://github.com/hyperopt/hyperopt/issues/267)

### Optuna

**library** · by Preferred Networks / community · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released 2018 · active

- **What it does:** A hyperparameter optimisation framework where you define the search space inside the objective function; ships TPE, CMA-ES, NSGA-II and Gaussian-process samplers, pruners and a web dashboard.
- **Good at:** Flexible conditional search spaces, early pruning, multi-objective search, easy distributed runs through a database, good docs.
- **Weak at:** Not a deep Gaussian-process engine; sampler quality varies by problem.
- **What people say:** A practitioner write-up judged it the better framework than Hyperopt, citing the define-by-run API, pruning callbacks, docs, visualisations and simpler distributed setup, and advised Hyperopt users to consider switching.
- **Links:** [Repo](https://github.com/optuna/optuna) · [Paper](https://arxiv.org/pdf/1907.10902) · [Home](https://optuna.org/)
- **Discussion:** [1](https://dev.to/jakubczakon/optuna-vs-hyperopt-which-hyperparameter-optimization-library-should-you-choose-j7a)
- **Popularity:** 15,129 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49660371) · [2](https://news.ycombinator.com/item?id=49596718)

### OptunaHub

**library** · by Preferred Networks / community · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2024 · active

- **What it does:** A registry and client library for community-contributed Optuna samplers, pruners and benchmarks.
- **Good at:** Trying new samplers without forking Optuna.
- **Weak at:** Quality of contributed packages varies.
- **What people say:** Users hit GitHub API rate limits when OptunaHub loads modules without authentication, which made load_module stall. Other pull requests fix settings propagation and remove a Google Analytics dependency that blocked Anaconda deployment.
- **Links:** [Repo](https://github.com/optuna/optunahub)
- **Discussion:** [1](https://github.com/optuna/optunahub/pull/93) · [2](https://github.com/optuna/optunahub/pull/95)
- **Popularity:** 65 GitHub stars · licence on record: MIT

### Orion

**library** · by Epistimio (Mila) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2017 · maintained

- **What it does:** An asynchronous distributed hyperparameter optimiser with a database-backed experiment store and several algorithms.
- **Good at:** Reproducible distributed tuning with a CLI workflow.
- **Weak at:** Small community; last push in April 2026.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/Epistimio/orion)
- **Popularity:** 305 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Oríon is an asynchronous framework for black-box function optimization.” [source](https://github.com/Epistimio/orion)

### scikit-learn GaussianProcessRegressor and GaussianProcessClassifier

**classical-method** · by community (scikit-learn) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2012 · active

- **What it does:** A simple built-in exact Gaussian process with a kernel catalogue and marginal-likelihood fitting.
- **Good at:** Quick GP regression with uncertainty on a few thousand points without extra dependencies.
- **Weak at:** Exact O(n cubed) cost, no GPU, no sparse approximations.
- **Research note (no link, unverified):** Often the first GP people try; they move to GPyTorch or GPflow when data grows. (General view.).
- **Links:** [Repo](https://github.com/scikit-learn/scikit-learn)
- **Popularity:** 68,451 GitHub stars · licence on record: BSD-3-Clause

### SMAC3

**library** · by AutoML.org (Freiburg and Hannover) · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2016 · active

- **What it does:** Sequential model-based optimisation with random-forest or Gaussian-process surrogates, intensification, multi-fidelity (Hyperband) and multi-objective support, built for algorithm configuration and AutoML.
- **Good at:** Mixed, conditional and high-dimensional configuration spaces; algorithm configuration research.
- **Weak at:** Heavier setup than Optuna; open issues ask for newer Python support, batch ask and ASHA.
- **What people say:** The open list (82 issues) is dominated by requests for multi-fidelity (ASHA), parallel batch ask, and newer Python versions, which suggests a research-driven project with slow platform upkeep.
- **Links:** [Repo](https://github.com/automl/SMAC3)
- **Discussion:** [1](https://github.com/automl/SMAC3/issues/1168) · [2](https://github.com/automl/SMAC3/issues/1170) · [3](https://github.com/automl/SMAC3/issues/1403)
- **Popularity:** 1,275 GitHub stars
- **Discussions that name it:** [1](https://github.com/automl/SMAC3/pull/663) · [2](https://github.com/automl/SMAC3/pull/515) · [3](https://github.com/automl/SMAC3/pull/486) · [4](https://github.com/automl/SMAC3/pull/551) · [5](https://github.com/automl/SMAC3/pull/228)

### scikit-optimize (skopt)

**library** · by community · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2016 · superseded

- **What it does:** A small Bayesian optimisation library with a scipy.optimize-like interface and BayesSearchCV for scikit-learn.
- **Good at:** Was a lightweight way to get GP-based tuning inside scikit-learn pipelines.
- **Weak at:** Archived in February 2024; breaks on modern NumPy (np.int) without patching.
- **What people say:** Users hit the NumPy np.int removal, shared monkeypatches, asked whether the project was maintained, and one suggested moving to Optuna; the owner archived the repository in February 2024.
- **Links:** [Repo](https://github.com/scikit-optimize/scikit-optimize)
- **Discussion:** [1](https://github.com/scikit-optimize/scikit-optimize/issues/1171)
- **Popularity:** 2,830 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=19690335) · [2](https://news.ycombinator.com/item?id=38161317) · [3](https://github.com/scikit-optimize/scikit-optimize/pull/234) · [4](https://github.com/scikit-optimize/scikit-optimize/pull/317)

## Where to watch

- optuna/optuna and OptunaHub
- meta-pytorch/botorch and meta/Ax
- automl.org
- cornellius-gp/gpytorch
- r/MachineLearning
- NeurIPS/ICML BayesOpt workshops
