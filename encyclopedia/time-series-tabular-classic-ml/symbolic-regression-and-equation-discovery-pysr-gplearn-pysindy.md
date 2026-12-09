# Symbolic regression and equation discovery (PySR, gplearn, PySINDy)

*Family: [Time series, tabular & classic ML](README.md) · 11 entries · maturity: moving-fast · researched 2026-12-02*

Searches for a short mathematical formula or a set of differential equations that fits your data, instead of fitting a black-box model.

**Uses:** Finding compact formulas for physics, chemistry and engineering data; Discovering the equations that govern a dynamical system from measurements; Interpretable features or surrogate models for simulations; Teaching and exploratory science; Replacing a lookup table with a fast closed-form expression

## State of play

The practical tools are evolutionary: PySR (a Python front end to a fast Julia engine) is the community favourite, with gplearn as the simpler scikit-learn-style genetic programming option and Operon as a very fast C++ engine. For dynamical systems, PySINDy (sparse regression over a library of terms) is the standard. Neural approaches (NeSymReS, end-to-end transformers, TPSR, deep symbolic optimization) learn to propose equations and can have pretrained weights, but most remain research code. All of these run on CPU in a few GB. Open problems are noisy data, high-dimensional inputs, picking the right formula among many that fit, and trusting a formula beyond the range of the data.

## What's still missing

Pretrained transformers cover only small, clean inputs; there is no widely adopted pretrained model for noisy real data. Hugging Face Hub holds only a handful of repos (a single NeSymReS weight set is the useful one found).

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Deep Symbolic Optimization (DSO)](#deep-symbolic-optimization-dso) | neural-model | 2 GB | ≤16 GB | cpu | BSD-3-Clause | maintained |
| [gplearn](#gplearn) | library | 1 GB | ≤16 GB | cpu | BSD-3-Clause | maintained |
| [Operon (PyOperon)](#operon-pyoperon) | library | 1 GB | ≤16 GB | cpu | MIT | active |
| [PySINDy](#pysindy) | library | 1 GB | ≤16 GB | cpu | MIT | active |
| [PySR](#pysr) | library | 2 GB | ≤16 GB | cpu, apple | Apache-2.0 | active |
| [SymbolicRegression.jl](#symbolicregressionjl) | library | 2 GB | ≤16 GB | cpu, apple | Apache-2.0 | active |
| [AI Feynman](#ai-feynman) | classical-method | 2 GB | ≤16 GB | cpu | MIT | stale |
| [End-to-end symbolic regression with transformers (E2E)](#end-to-end-symbolic-regression-with-transformers-e2e) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | superseded |
| [NeSymReS (Neural Symbolic Regression that Scales)](#nesymres-neural-symbolic-regression-that-scales) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [pykan (Kolmogorov-Arnold Networks)](#pykan-kolmogorov-arnold-networks) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [TPSR (Transformer-based Planning for Symbolic Regression)](#tpsr-transformer-based-planning-for-symbolic-regression) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | MIT | stale |

## Entries

### Deep Symbolic Optimization (DSO)

**neural-model** · by Lawrence Livermore National Laboratory · n/a (small RNN) params · needs about 2 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2019-12 · maintained

- **What it does:** Trains a recurrent network with reinforcement learning to generate formulas, with a risk-seeking policy gradient so the best ones are favoured.
- **Good at:** A principled neural-guided search that also supports constraints and priors.
- **Weak at:** Training from scratch per problem; heavier setup than PySR.
- **What people say:** A user asked whether a PyTorch version of the control-task implementation exists, saying PyTorch would be easier to follow.
- **Links:** [Repo](https://github.com/dso-org/deep-symbolic-optimization) · [Paper](https://arxiv.org/abs/1912.04871)
- **Discussion:** [1](https://github.com/dso-org/deep-symbolic-optimization/issues/62)
- **Popularity:** 741 GitHub stars · licence on record: BSD-3-Clause
- **When to use it, from the project's page** (picked by a model, not rewritten): “The package dso includes the core symbolic optimization algorithms, as well as support for two particular symbolic optimization tasks: (1) _symbolic regression_ (recovering tractable mathematical expressions from an input dataset) and (2) discovering _symbolic policies_ for reinforcement learning environments.” [source](https://github.com/dso-org/deep-symbolic-optimization)
- **Discussions that name it:** [1](https://github.com/dso-org/deep-symbolic-optimization/issues/34) · [2](https://github.com/dso-org/deep-symbolic-optimization/issues/84)

### gplearn

**library** · by community (Trevor Stephens) · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2015-05 · maintained

- **What it does:** Genetic programming in a scikit-learn style API for regression, classification and feature creation.
- **Good at:** Pure-Python, simple to install and teach; fits into scikit-learn pipelines.
- **Weak at:** Slower and less capable than PySR or Operon; custom functions complicate pickling; no way to seed a starting formula.
- **What people say:** Users hit pickling errors when saving a fitted model with a custom function, and ask whether a starting formula can be provided. Both are long-standing limits.
- **Links:** [Repo](https://github.com/trevorstephens/gplearn) · [Home](https://pypi.org/project/gplearn/)
- **Discussion:** [1](https://github.com/trevorstephens/gplearn/issues/161) · [2](https://github.com/trevorstephens/gplearn/issues/36)
- **Popularity:** 1,901 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “It begins by building a population of naive random formulas to represent a relationship between known independent variables and their dependent variable targets in order to predict new data.” [source](https://github.com/trevorstephens/gplearn)
- **When to use it, from the project's page** (picked by a model, not rewritten): “While Genetic Programming (GP) can be used to perform a very wide variety of tasks _, gplearn is purposefully constrained to solving symbolic regression problems.” [source](https://github.com/trevorstephens/gplearn)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=24625329) · [2](https://github.com/trevorstephens/gplearn/pull/92)

### Operon (PyOperon)

**library** · by HEAL Research (University of Applied Sciences Upper Austria) · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2022-08 · active

- **What it does:** A C++ genetic-programming framework for symbolic regression with a Python binding (pyoperon), aimed at accurate and interpretable models.
- **Good at:** Speed on CPU and scalability for large symbolic regression searches.
- **Weak at:** C++ build can be a hurdle; the old PyPI 'operon' package is an unrelated 2018 GPL project, so install pyoperon.
- **Links:** [Repo](https://github.com/heal-research/operon) · [Home](https://pypi.org/project/pyoperon/)
- **Popularity:** 230 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/heal-research/operon/pull/48)

### PySINDy

**library** · by Dynamics Lab (University of Washington) and contributors · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2018-12 · active

- **What it does:** Sparse identification of nonlinear dynamics: fits differential equations to time-series data by regressing derivatives on a library of candidate terms and keeping few.
- **Good at:** The standard for discovering ODEs and PDEs from measurements; many variants (weak form, control, ensembles).
- **Weak at:** Sensitive to noise and to derivative estimates; your choice of candidate terms limits what it can find.
- **What people say:** Issues are users working out how to express their model: fitting a generalised Lotka-Volterra system and using different libraries for inputs and control terms. Maintainers answer with worked examples.
- **Links:** [Repo](https://github.com/dynamicslab/pysindy) · [Paper](https://arxiv.org/abs/2111.08481) · [Home](https://pypi.org/project/pysindy/)
- **Discussion:** [1](https://github.com/dynamicslab/pysindy/issues/157) · [2](https://github.com/dynamicslab/pysindy/issues/118)
- **Popularity:** 1,936 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=38387179) · [2](https://news.ycombinator.com/item?id=28508819) · [3](https://github.com/dynamicslab/pysindy/pull/674)

### PySR

**library** · by Miles Cranmer (Cambridge) and contributors · needs about 2 GB of memory (estimate) · runs on cpu, apple · licence: Apache-2.0 · released 2020-09 · active

- **What it does:** Multi-population evolutionary symbolic regression, written in Julia (SymbolicRegression.jl) with a scikit-learn style Python API, custom operators, constraints and SymPy export.
- **Good at:** The most capable and best-supported open tool for discovering formulas; parallel and fast; custom loss and operators.
- **Weak at:** Needs a Julia install (pulled in at first import, which can cause library-path issues on some systems); only 16-, 32- and 64-bit floats unless you do manual tricks.
- **What people say:** In an issue about huge integer data the maintainer said PySR only accepts 16/32/64-bit precision, that arbitrary precision should be easy to support, and gave a manual workaround. Another thread covers it hanging on an old Python 3.7 setup.
- **Links:** [Repo](https://github.com/astroautomata/PySR) · [Paper](https://arxiv.org/abs/2305.01582) · [Home](https://pypi.org/project/pysr/)
- **Discussion:** [1](https://github.com/astroautomata/PySR/issues/236) · [2](https://github.com/astroautomata/PySR/issues/832)
- **Popularity:** 4,325 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50227137) · [2](https://news.ycombinator.com/item?id=46013285)

### SymbolicRegression.jl

**library** · by Miles Cranmer (Cambridge) and contributors · needs about 2 GB of memory (estimate) · runs on cpu, apple · licence: Apache-2.0 · released unknown · active

- **What it does:** The Julia engine under PySR: distributed, high-performance evolutionary symbolic regression.
- **Good at:** Direct use from Julia and the fastest path for large searches on many cores.
- **Weak at:** Julia only; PySR is easier for Python users.
- **Research note (no link, unverified):** PySR's issue tracker carries most of the discussion.
- **Links:** [Repo](https://github.com/astroautomata/SymbolicRegression.jl)
- **Popularity:** 823 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42756759) · [2](https://news.ycombinator.com/item?id=42755419) · [3](https://news.ycombinator.com/item?id=31339637)

### AI Feynman

**classical-method** · by Silviu-Marian Udrescu and Max Tegmark (MIT) · needs about 2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2019-05 · stale

- **What it does:** Physics-inspired symbolic regression that uses dimensional analysis and symmetries to break a problem into easier parts.
- **Good at:** Rediscovering physics formulas from clean data; influential method.
- **Weak at:** Slow and tied to clean, low-noise data; no push since July 2024.
- **Links:** [Repo](https://github.com/SJ001/AI-Feynman) · [Paper](https://arxiv.org/abs/1905.11481)
- **Popularity:** 789 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48833439) · [2](https://github.com/SJ001/AI-Feynman/issues/26) · [3](https://github.com/SJ001/AI-Feynman/issues/13) · [4](https://github.com/SJ001/AI-Feynman/issues/57) · [5](https://github.com/SJ001/AI-Feynman/issues/50) · [6](https://github.com/SJ001/AI-Feynman/issues/39)

### End-to-end symbolic regression with transformers (E2E)

**neural-model** · by Meta AI (FAIR) · n/a (transformer, tens of millions) params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2022-04 · superseded

- **What it does:** A transformer that predicts the whole formula including constants, then refines the constants with a numeric optimiser.
- **Good at:** A baseline for pretrained SR models with accessible training code.
- **Weak at:** The GitHub repo is archived and has had no push since 2022.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/facebookresearch/symbolicregression) · [Paper](https://arxiv.org/abs/2204.10532)
- **Popularity:** 132 GitHub stars · licence on record: Apache-2.0

### NeSymReS (Neural Symbolic Regression that Scales)

**neural-model** · by Sapienza University of Rome and collaborators (Biggio, Bendinelli et al.) · n/a (small transformer) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2021-06 · stale

- **What it does:** A transformer pretrained on millions of synthetic equations that proposes a formula from data points in one pass, with pretrained weights on Hugging Face.
- **Good at:** Fast inference once trained, with downloadable weights for small input dimensions.
- **Weak at:** Limited to the equation families and sizes it was pretrained on; weak on noisy or high-dimensional data.
- **Links:** [Hugging Face](https://huggingface.co/TommasoBendinelli/NeuralSymbolicRegressionThatScales) · [Repo](https://github.com/SymposiumOrganization/NeuralSymbolicRegressionThatScales) · [Paper](https://arxiv.org/abs/2106.06427)
- **Popularity:** 116 GitHub stars · 1 Hugging Face likes · licence on record: mit
- **Discussions that name it:** [1](https://github.com/SymposiumOrganization/NeuralSymbolicRegressionThatScales/issues/9) · [2](https://github.com/SymposiumOrganization/NeuralSymbolicRegressionThatScales/issues/2) · [3](https://github.com/SymposiumOrganization/NeuralSymbolicRegressionThatScales/issues/19) · [4](https://github.com/SymposiumOrganization/NeuralSymbolicRegressionThatScales/issues/6) · [5](https://github.com/SymposiumOrganization/NeuralSymbolicRegressionThatScales/issues/14)

### pykan (Kolmogorov-Arnold Networks)

**neural-model** · by Ziming Liu (MIT) and collaborators · n/a (small) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024-04 · stale

- **What it does:** Networks whose edges are learnable one-dimensional functions, which can be pruned and read off as symbolic formulas.
- **Good at:** Small interpretable models and a route to symbolic formulas for science problems.
- **Weak at:** Slow training and a small-scale design; the repo has had no push since January 2025.
- **Research note (no link, unverified):** The repo's star count shows broad interest.
- **Links:** [Repo](https://github.com/KindXiaoming/pykan) · [Paper](https://arxiv.org/abs/2404.19756) · [Home](https://pypi.org/project/pykan/)
- **Popularity:** 16,341 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41163270) · [2](https://news.ycombinator.com/item?id=40220925) · [3](https://github.com/KindXiaoming/pykan/issues/199) · [4](https://github.com/KindXiaoming/pykan/issues/141)

### TPSR (Transformer-based Planning for Symbolic Regression)

**neural-model** · by Deep Symbolic Mathematics group (NeurIPS 2023) · n/a (uses a pretrained SR transformer) params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2023-03 · stale

- **What it does:** Adds Monte Carlo tree search on top of a pretrained transformer so formula generation looks ahead using fit quality and complexity.
- **Good at:** Improves on plain transformer decoding when you can afford the extra search.
- **Weak at:** Research code; needs the pretrained models from the README.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/deep-symbolic-mathematics/TPSR) · [Paper](https://arxiv.org/abs/2303.06833)
- **Popularity:** 84 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “In this paper, we introduce TPSR, a novel transformer-based planning framework for symbolic regression by leveraging priors of large-scale pretrained models and incorporating lookahead planning.” “TPSR incorporates Monte Carlo Tree Search (MCTS) into the transformer decoding process of symbolic regression models.” “Unlike conventional decoding strategies, TPSR enables the integration of non-differentiable feedback, such as fitting accuracy and complexity, as external sources of knowledge into the transformer-based equation generation process.” [source](https://github.com/deep-symbolic-mathematics/TPSR)

## Where to watch

- github.com/astroautomata (PySR)
- github.com/dynamicslab/pysindy
- github.com/heal-research/operon
- r/MachineLearning
- r/Physics (applied uses)
- SRBench-style benchmark papers on arXiv
