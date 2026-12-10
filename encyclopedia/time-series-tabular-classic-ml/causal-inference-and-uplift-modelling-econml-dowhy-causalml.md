# Causal inference and uplift modelling (EconML, DoWhy, CausalML)

*Family: [Time series, tabular & classic ML](README.md) · 13 entries · maturity: moving-fast · researched 2026-12-02*

Estimates what would happen if you changed something (a price, a treatment, a campaign) rather than just predicting what usually happens, including who responds most (uplift).

**Uses:** Marketing uplift: who to send the offer to; Estimating the effect of a price or policy change from observational data; Heterogeneous treatment effects in medicine and economics; Discovering a causal graph from data; Quasi-experiments such as synthetic control and difference-in-differences

## State of play

A real Python stack now exists and runs on CPU in memory sized to your table. DoWhy provides the workflow (state assumptions, identify, estimate, refute) and EconML provides many machine-learning effect estimators, both under the PyWhy organisation. CausalML (Uber) is the most uplift-focused. DoubleML implements double machine learning, and CausalPy covers quasi-experiments with Bayesian methods. Causal discovery (causal-learn, LiNGAM, Tigramite) is a research-grade area. The biggest limits are not code but assumptions: every estimate depends on unverifiable ones, and installs can be fragile because the stacks pull in heavy dependencies.

## What's still missing

No pretrained causal models; assumptions remain the real bottleneck. Hugging Face Hub search found no causal-inference tabular models (matches were unrelated causal language models). Causal discovery tools are research-grade.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [causal-learn](#causal-learn) | library | 1 GB | ≤16 GB | cpu | MIT | active |
| [CausalML](#causalml) | library | 2 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [CausalPy](#causalpy) | library | 2 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [CausalTune](#causaltune) | library | 2 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [DoubleML](#doubleml) | library | 1 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [DoWhy](#dowhy) | library | 2 GB | ≤16 GB | cpu | MIT | active |
| [EconML](#econml) | library | 2 GB | ≤16 GB | cpu | MIT | active |
| [LiNGAM (lingam)](#lingam-lingam) | library | 1 GB | ≤16 GB | cpu | MIT | active |
| [pgmpy](#pgmpy) | library | 1 GB | ≤16 GB | cpu | MIT | active |
| [Tigramite](#tigramite) | library | 1 GB | ≤16 GB | cpu | GPL-3.0 | maintained |
| [CausalNex](#causalnex) | library | 1 GB | ≤16 GB | cpu | Apache-2.0 | superseded |
| [pylift](#pylift) | library | 1 GB | ≤16 GB | cpu | BSD-2-Clause | superseded |
| [scikit-uplift](#scikit-uplift) | library | 1 GB | ≤16 GB | cpu | MIT | stale |

## Entries

### causal-learn

**library** · by PyWhy (CMU) · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2021-11 · active

- **What it does:** Causal discovery algorithms in Python (PC, FCI, GES, LiNGAM-style) that learn a graph from data.
- **Good at:** A Python port of the Tetrad-style discovery family under one roof.
- **Weak at:** Research-grade; the API for variable names is rough, and discovered graphs need domain checks.
- **What people say:** Users ask how to interpret BIC scores and how to handle named variables, which the maintainers acknowledge as missing.
- **Links:** [Repo](https://github.com/py-why/causal-learn) · [Home](https://pypi.org/project/causal-learn/)
- **Discussion:** [1](https://github.com/py-why/causal-learn/issues/23) · [2](https://github.com/py-why/causal-learn/issues/38)
- **Popularity:** 1,732 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “It aims to recover causal structure from observational data, without requiring interventional experiments, while offering provable correctness guarantees.” [source](https://github.com/py-why/causal-learn)
- **Discussions that name it:** [1](https://github.com/py-why/causal-learn/pull/51) · [2](https://github.com/py-why/causal-learn/pull/87) · [3](https://github.com/py-why/causal-learn/pull/61)

### CausalML

**library** · by Uber · needs about 2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2019-08 · active

- **What it does:** Uplift modelling and treatment-effect estimation: meta-learners (S, T, X, R), uplift trees and forests, plus evaluation curves for uplift.
- **Good at:** The most uplift-focused library, with uplift curves and Qini-style evaluation for marketing use.
- **Weak at:** Installation has been a recurring pain with compiled dependencies.
- **What people say:** Two of its most-discussed issues are about install failures with pip and conda on different Python versions.
- **Links:** [Repo](https://github.com/uber/causalml) · [Paper](https://arxiv.org/abs/2002.11631) · [Home](https://pypi.org/project/causalml/)
- **Discussion:** [1](https://github.com/uber/causalml/issues/76) · [2](https://github.com/uber/causalml/issues/671)
- **Popularity:** 6,056 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “It provides a standard interface that allows user to estimate the Conditional Average Treatment Effect (CATE) from experimental or observational data.” [source](https://github.com/uber/causalml)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=28662982)

### CausalPy

**library** · by PyMC Labs · needs about 2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2022-11 · active

- **What it does:** Quasi-experimental causal inference with Bayesian and classical methods: synthetic control, difference-in-differences, regression discontinuity, interrupted time series.
- **Good at:** Posterior uncertainty on the effect and plots built for these designs.
- **Weak at:** Needs PyMC and its sampling time; tied to a quasi-experiment setup.
- **What people say:** Issues are feature work (a Bayesian interactive-fixed-effects synthetic control) and questions on accessing fitted values for custom plots.
- **Links:** [Repo](https://github.com/pymc-labs/CausalPy) · [Home](https://pypi.org/project/causalpy/)
- **Discussion:** [1](https://github.com/pymc-labs/CausalPy/issues/418) · [2](https://github.com/pymc-labs/CausalPy/issues/1244)
- **Popularity:** 1,219 GitHub stars · licence on record: Apache-2.0

### CausalTune

**library** · by PyWhy (Wise) · needs about 2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2023-06 · maintained

- **What it does:** AutoML for causal inference: tunes EconML estimators and picks one using causal validation metrics.
- **Good at:** Removes the guesswork of choosing a treatment-effect estimator.
- **Weak at:** Small project; model selection for causal tasks is itself unsolved.
- **Links:** [Repo](https://github.com/py-why/causaltune) · [Home](https://pypi.org/project/causaltune/)
- **Popularity:** 246 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “CausalTune is a library for automated tuning and selection for causal estimators.” “Our contribution is enabling automatic estimator tuning and selection by out-of-sample scoring of causal estimators, notably using the energy score.” [source](https://github.com/py-why/causaltune)
- **Discussions that name it:** [1](https://github.com/py-why/causaltune/pull/63) · [2](https://github.com/py-why/causaltune/issues/68)

### DoubleML

**library** · by DoubleML community (Bach, Chernozhukov, Kurz, Spindler) · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2020-12 · active

- **What it does:** Double/debiased machine learning with an object-oriented interface that works with any scikit-learn learner, for partially linear, interactive and IV models; has an R twin.
- **Good at:** Valid confidence intervals for a treatment effect when using flexible models.
- **Weak at:** Some combinations are not supported, such as a continuous treatment with a categorical outcome.
- **What people say:** Issues show users asking about heterogeneous effects with continuous treatment and a binary outcome (not supported) and panel-data support.
- **Links:** [Repo](https://github.com/DoubleML/doubleml-for-py) · [Paper](https://arxiv.org/abs/2104.03220) · [Home](https://pypi.org/project/doubleml/)
- **Discussion:** [1](https://github.com/DoubleML/doubleml-for-py/issues/203) · [2](https://github.com/DoubleML/doubleml-for-py/issues/194)
- **Popularity:** 807 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=37894178) · [2](https://github.com/DoubleML/doubleml-for-py/pull/365) · [3](https://github.com/DoubleML/doubleml-for-py/pull/231) · [4](https://github.com/DoubleML/doubleml-for-py/pull/158)

### DoWhy

**library** · by PyWhy (Microsoft and AWS contributors) · needs about 2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2019-07 · active

- **What it does:** A four-step causal workflow (model, identify, estimate, refute) on top of a graph or assumptions, with a graphical causal model module for what-if and root-cause questions.
- **Good at:** Forces you to state assumptions and then tests them with refutation checks; plugs into EconML for estimation.
- **Weak at:** Setup of the graph and assumptions is on you; the last release was November 2025.
- **What people say:** Issue threads are mostly users asking how to apply the graph-based tools to their own data, for example finding feature influence on a target node.
- **Links:** [Repo](https://github.com/py-why/dowhy) · [Paper](https://arxiv.org/abs/2011.04216) · [Home](https://pypi.org/project/dowhy/)
- **Discussion:** [1](https://github.com/py-why/dowhy/issues/1169)
- **Popularity:** 8,426 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “DoWhy is a Python library that guides you through the various steps of causal reasoning and provides a unified interface for answering causal questions.” [source](https://github.com/py-why/dowhy)
- **Discussions that name it:** [1](https://github.com/py-why/dowhy/pull/746) · [2](https://github.com/py-why/dowhy/pull/833) · [3](https://github.com/py-why/dowhy/pull/640)

### EconML

**library** · by PyWhy (originally Microsoft Research ALICE) · needs about 2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2019-03 · active

- **What it does:** Machine-learning estimators of heterogeneous treatment effects: double machine learning, causal forests, doubly robust learners, instrumental variables, with confidence intervals.
- **Good at:** The broadest set of modern effect estimators with scikit-learn style models underneath; interpretation helpers for effect-by-segment.
- **Weak at:** Results can shift between versions; some tools (such as SHAP on its causal forests) do not behave like ordinary models.
- **What people say:** An open issue notes that SHAP's additivity check fails on CausalForestDML because the model averages moments before inverting rather than averaging per-tree predictions; the maintainer says the values are still useful for importance. Another reports changed results between versions 0.8.1 and 0.9.0b1.
- **Links:** [Repo](https://github.com/py-why/EconML) · [Home](https://pypi.org/project/econml/)
- **Discussion:** [1](https://github.com/py-why/EconML/issues/445) · [2](https://github.com/py-why/EconML/issues/387)
- **Popularity:** 4,868 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “EconML is a Python package for estimating heterogeneous treatment effects from observational data via machine learning.” [source](https://github.com/py-why/EconML)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=28662982)

### LiNGAM (lingam)

**library** · by CDT15 (Osaka University and collaborators) · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2019-09 · active

- **What it does:** Causal discovery assuming non-Gaussian linear relationships (LiNGAM variants, including time-series and latent-confounder versions).
- **Good at:** Identifies direction of cause when the noise is non-Gaussian; actively updated.
- **Weak at:** Relies on assumptions that fail on many real tables.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/cdt15/lingam) · [Home](https://pypi.org/project/lingam/)
- **Popularity:** 514 GitHub stars · licence on record: MIT

### pgmpy

**library** · by community (pgmpy contributors) · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · active

- **What it does:** Bayesian networks, structure learning, inference and causal inference tools in Python.
- **Good at:** Probabilistic graphical models and discrete causal reasoning.
- **Weak at:** Exact inference scales poorly with large graphs.
- **Links:** [Repo](https://github.com/pgmpy/pgmpy)
- **Popularity:** 3,395 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “It implements data structures for a range of causal and graphical models such as DAGs, PDAGs, MAGs, PAGs, Bayesian Networks, Dynamic Bayesian Networks, and Structural Equation Models, along with algorithms for various tasks such as causal discovery, causal identification, causal and probabilistic inference, model validation, parameter estimation, simulations, and more.” [source](https://github.com/pgmpy/pgmpy)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46417817)

### Tigramite

**library** · by Jakob Runge · needs about 1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2018-11 · maintained

- **What it does:** Causal discovery and effect estimation for time series (PCMCI and relatives).
- **Good at:** Time-series causal discovery with conditional-independence tests.
- **Weak at:** GPL licence; tests can be slow for many variables or lags.
- **What people say:** One thread asks why a tuple index out of range error appears when generating time series with the tigramite toy structural causal process functions.
- **Links:** [Repo](https://github.com/jakobrunge/tigramite) · [Home](https://pypi.org/project/tigramite/)
- **Discussion:** [1](https://stackoverflow.com/questions/78131881)
- **Popularity:** 1,751 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Tigramite is a causal inference for time series python package.” “It allows to efficiently estimate causal graphs from high-dimensional time series datasets (causal discovery) and to use graphs for robust forecasting and the estimation and prediction of direct, total, and mediated effects.” “Causal discovery is based on linear as well as non-parametric conditional independence tests applicable to discrete or continuously-valued time series.” [source](https://github.com/jakobrunge/tigramite)
- **Discussions that name it:** [1](https://github.com/jakobrunge/tigramite/issues/283) · [2](https://github.com/jakobrunge/tigramite/issues/79) · [3](https://github.com/jakobrunge/tigramite/issues/267) · [4](https://github.com/jakobrunge/tigramite/issues/170)

### CausalNex

**library** · by QuantumBlack (McKinsey) · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2020-01 · superseded

- **What it does:** Bayesian-network based causal reasoning with the NOTEARS structure learner and what-if queries.
- **Good at:** Readable Bayesian-network workflow with domain-expert edits.
- **Weak at:** Archived on GitHub, so it receives no further changes.
- **Research note (no link, unverified):** The repo is read-only now.
- **Links:** [Repo](https://github.com/mckinsey/causalnex) · [Home](https://pypi.org/project/causalnex/)
- **Popularity:** 2,492 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “CausalNex aims to become one of the leading libraries for causal reasoning and "what-if" analysis using Bayesian Networks.” [source](https://github.com/mckinsey/causalnex)
- **Discussions that name it:** [1](https://github.com/mckinsey/causalnex/pull/50) · [2](https://github.com/mckinsey/causalnex/pull/41) · [3](https://github.com/mckinsey/causalnex/pull/54) · [4](https://github.com/mckinsey/causalnex/pull/169)

### pylift

**library** · by Wayfair · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-2-Clause · released 2019-10 · superseded

- **What it does:** Uplift modelling with a transformed-outcome approach and Qini-style evaluation.
- **Good at:** Historic reference for the transformed-outcome method.
- **Weak at:** Archived on GitHub; no release since 2019.
- **What people say:** Users ask whether pylift supports more than one treatment in uplift modelling. One thread reports that installing pylift in a Jupyter notebook fails after a git clone command is run as a notebook cell.
- **Links:** [Repo](https://github.com/wayfair/pylift) · [Home](https://pypi.org/project/pylift/)
- **Discussion:** [1](https://stackoverflow.com/questions/56433557) · [2](https://stackoverflow.com/questions/69151609)
- **Popularity:** 376 GitHub stars · licence on record: BSD-2-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=25554433) · [2](https://github.com/wayfair/pylift/issues/11) · [3](https://github.com/wayfair/pylift/issues/28) · [4](https://github.com/wayfair/pylift/issues/31) · [5](https://github.com/wayfair/pylift/issues/33)

### scikit-uplift

**library** · by community (Maksim Shevchenko) · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2019-12 · stale

- **What it does:** Uplift models and uplift metrics in a scikit-learn style (class transformation, two-model approaches, Qini curves).
- **Good at:** Small and simple for classic uplift approaches.
- **Weak at:** Last release August 2022 and last push October 2023.
- **Research note (no link, unverified):** CausalML is the more active option.
- **Links:** [Repo](https://github.com/maks-sh/scikit-uplift) · [Home](https://pypi.org/project/scikit-uplift/)
- **Popularity:** 821 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/maks-sh/scikit-uplift/issues/199)

## Where to watch

- github.com/py-why
- github.com/uber/causalml
- github.com/pymc-labs/CausalPy
- r/datascience
- r/statistics
- r/MachineLearning
