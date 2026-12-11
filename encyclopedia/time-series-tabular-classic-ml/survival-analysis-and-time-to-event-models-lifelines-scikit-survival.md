# Survival analysis and time-to-event models (lifelines, scikit-survival)

*Family: [Time series, tabular & classic ML](README.md) · 10 entries · maturity: mature · researched 2026-12-02*

Predicts how long until an event (death, churn, failure, recovery) when some subjects have not had the event yet (censoring).

**Uses:** Customer churn and subscription lifetime; Machine failure and maintenance planning; Clinical outcomes and trial analysis; Credit default and loan lifetime; Competing risks, where one event prevents another

## State of play

Classical survival analysis (Kaplan-Meier, Cox regression, parametric models, random survival forests) is solved, runs on a laptop CPU in seconds to minutes, and has a stable Python stack: lifelines for statistics-style work and scikit-survival for scikit-learn pipelines. Neural options (pycox, torchsurv, auton-survival) add deep Cox and discrete-time models but are research-grade and some are barely maintained. The weak spots are competing risks, scalable random forests, and agreement on how to evaluate models. The ecosystem is Python and R (the R packages survival and randomForestSRC are the reference tools); this catalog only lists the Python side that people run locally.

## What's still missing

Competing risks, scalable forests on millions of rows, and a maintained neural survival zoo are thin; most deep-survival repos are research code. No pretrained survival models on Hugging Face Hub were found.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [comprisk (formerly crforest)](#comprisk-formerly-crforest) | library | 2 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [lifelines](#lifelines) | library | 1 GB | ≤16 GB | cpu | MIT | maintained |
| [scikit-survival](#scikit-survival) | library | 2 GB | ≤16 GB | cpu | GPL-3.0-or-later | active |
| [SurvivalEVAL](#survivaleval) | library | 1 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [TorchSurv](#torchsurv) | library | 2 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [auton-survival](#auton-survival) | library | 2 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [DeepSurv (original code)](#deepsurv-original-code) | neural-model | 1 GB | ≤16 GB | cpu | MIT | superseded |
| [pycox](#pycox) | library | 2 GB | ≤16 GB | cpu, nvidia | BSD-2-Clause | stale |
| [PySurvival](#pysurvival) | library | 2 GB | ≤16 GB | cpu | Apache-2.0 | stale |
| [XGBSE (XGBoost Survival Embeddings)](#xgbse-xgboost-survival-embeddings) | library | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | superseded |

## Entries

### comprisk (formerly crforest)

**library** · by community (sunnyadn) · needs about 2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** A pure-Python competing-risks toolkit: a competing-risks random survival forest, Fine-Gray, cause-specific Cox, Aalen-Johansen curves and Gray's test, with scikit-learn style classes.
- **Good at:** Fills the competing-risks gap in lifelines and scikit-survival without going through R; its README claims large speed-ups on big datasets.
- **Weak at:** Marked alpha and brand new with a tiny user base (about 10 stars); its speed claims come from the authors.
- **What people say:** It was recommended in a 2026 comment on the lifelines competing-risks thread, which is how it surfaced here. Nothing more from independent users was found.
- **Links:** [Repo](https://github.com/sunnyadn/comprisk) · [Home](https://pypi.org/project/comprisk/)
- **Discussion:** [1](https://github.com/CamDavidsonPilon/lifelines/issues/619)
- **Popularity:** 10 GitHub stars · licence on record: Apache-2.0

### lifelines

**library** · by community (Cameron Davidson-Pilon) · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2013-12 · maintained

- **What it does:** The friendliest Python library for survival statistics: Kaplan-Meier, Nelson-Aalen, Cox regression with time-varying covariates, parametric and accelerated failure time models, with plotting and tests built in.
- **Good at:** Clear, statistics-first API with good plots and summaries; the go-to for analysis and reporting rather than prediction at scale.
- **Weak at:** No full competing-risks regression (Fine-Gray); not designed for very large data or machine-learning pipelines; recent pushes are sparse (last in March 2026).
- **What people say:** A long thread on competing risks says lifelines offers Aalen-Johansen cumulative incidence but not covariate-adjusted Fine-Gray; recoding competing events as censored gives only cause-specific hazards. Commenters pointed to wrappers around R's cmprsk and newer Python packages instead.
- **Links:** [Repo](https://github.com/CamDavidsonPilon/lifelines) · [Home](https://pypi.org/project/lifelines/)
- **Discussion:** [1](https://github.com/CamDavidsonPilon/lifelines/issues/619)
- **Popularity:** 2,627 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/CamDavidsonPilon/lifelines/pull/89) · [2](https://github.com/CamDavidsonPilon/lifelines/pull/450) · [3](https://github.com/CamDavidsonPilon/lifelines/pull/145) · [4](https://github.com/CamDavidsonPilon/lifelines/pull/947) · [5](https://github.com/CamDavidsonPilon/lifelines/pull/57)

### scikit-survival

**library** · by community (Sebastian Poelsterl) · needs about 2 GB of memory (estimate) · runs on cpu · licence: GPL-3.0-or-later · released 2016-12 · active

- **What it does:** Survival models in the scikit-learn style: penalised Cox (Coxnet), random survival forests, gradient boosting, survival SVMs, plus evaluation metrics such as concordance and time-dependent AUC.
- **Good at:** Fits into scikit-learn pipelines and cross-validation; broad set of machine-learning survival models with standard metrics.
- **Weak at:** Random survival forests get slow and memory-hungry on hundreds of thousands of rows; GPL licence matters if you ship it inside closed software.
- **What people say:** An issue reports hours of fitting and out-of-memory on 500k rows. The maintainer sped up the sort step, then said the remaining cost is storing survival functions in every tree node and that he has no easy fix.
- **Links:** [Repo](https://github.com/sebp/scikit-survival) · [Home](https://pypi.org/project/scikit-survival/)
- **Discussion:** [1](https://github.com/sebp/scikit-survival/issues/343)
- **Popularity:** 1,335 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/sebp/scikit-survival/pull/592) · [2](https://github.com/sebp/scikit-survival/pull/612) · [3](https://github.com/sebp/scikit-survival/pull/500) · [4](https://github.com/sebp/scikit-survival/pull/369) · [5](https://github.com/sebp/scikit-survival/pull/291)

### SurvivalEVAL

**library** · by community · needs about 1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2024-06 · active

- **What it does:** An evaluation package for survival models: concordance, calibration, and error metrics that handle censoring, usable with predictions from any library.
- **Good at:** Comparing models from different libraries on the same footing, including censoring-aware error and calibration.
- **Weak at:** Evaluation only; GPL licence; small project.
- **Links:** [Repo](https://github.com/shi-ang/SurvivalEVAL) · [Home](https://pypi.org/project/survivaleval/)
- **Popularity:** 61 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “SurvivalEVAL is a Python 3.10+ package for evaluating survival analysis predictions.” [source](https://github.com/shi-ang/SurvivalEVAL)
- **Discussions that name it:** [1](https://github.com/shi-ang/SurvivalEVAL/pull/24) · [2](https://github.com/shi-ang/SurvivalEVAL/pull/28) · [3](https://github.com/shi-ang/SurvivalEVAL/pull/22) · [4](https://github.com/shi-ang/SurvivalEVAL/pull/23) · [5](https://github.com/shi-ang/SurvivalEVAL/pull/50)

### TorchSurv

**library** · by Novartis · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2024-04 · active

- **What it does:** A lightweight set of PyTorch losses and metrics for Cox and Weibull survival models, so you can attach survival objectives to any network.
- **Good at:** Plugging survival losses into custom deep models with GPU support; evaluation metrics included; JOSS-reviewed and actively updated.
- **Weak at:** Provides losses and metrics rather than ready model zoos; small community.
- **What people say:** Issues are practical: users asking how to plot Kaplan-Meier curves from model predictions, and a note that the Cox loss goes to zero at batch size 1.
- **Links:** [Repo](https://github.com/Novartis/torchsurv) · [Paper](https://arxiv.org/abs/2404.10761) · [Home](https://pypi.org/project/torchsurv/)
- **Discussion:** [1](https://github.com/Novartis/torchsurv/issues/63) · [2](https://github.com/Novartis/torchsurv/issues/35)
- **Popularity:** 218 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “TorchSurv is a Python package that serves as a companion tool to perform deep survival modeling within the PyTorch environment.” “Unlike existing libraries that impose specific parametric forms on users, TorchSurv enables the use of custom PyTorch-based deep survival models.” [source](https://github.com/Novartis/torchsurv)

### auton-survival

**library** · by Carnegie Mellon Auton Lab · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023-10 · stale

- **What it does:** A toolbox for censored time-to-event data covering preprocessing, deep survival regression, counterfactual estimation, clustering and phenotyping, and propensity-adjusted evaluation.
- **Good at:** Wide coverage in one package, including deep survival machines and treatment-effect style analyses.
- **Weak at:** Last push in April 2024; research-style code with few releases.
- **Research note (no link, unverified):** The maintainers' README presents it as a research toolbox.
- **Links:** [Repo](https://github.com/autonlab/auton-survival) · [Paper](https://arxiv.org/abs/2204.07276) · [Home](https://pypi.org/project/auton-survival/)
- **Popularity:** 371 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41982983) · [2](https://news.ycombinator.com/item?id=37670101) · [3](https://github.com/autonlab/auton-survival/issues/141)

### DeepSurv (original code)

**neural-model** · by Jared Katzman et al. · n/a (small MLP) params · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2016-06 · superseded

- **What it does:** A neural network with a Cox partial-likelihood loss, the model that started deep survival work.
- **Good at:** Historic reference; modern copies live in pycox and torchsurv.
- **Weak at:** Original Theano-era package has one 2016 release; use pycox or torchsurv instead.
- **Research note (no link, unverified):** People now use the newer PyTorch re-implementations.
- **Links:** [Repo](https://github.com/jaredleekatzman/DeepSurv) · [Paper](https://arxiv.org/abs/1606.00931) · [Home](https://pypi.org/project/deepsurv/)
- **Popularity:** 710 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “DeepSurv implements a deep learning generalization of the Cox proportional hazards model using Theano and Lasagne.” [source](https://github.com/jaredleekatzman/DeepSurv)
- **When to use it, from the project's page** (picked by a model, not rewritten): “One medical application is provided: recommend_treatment, which provides treatment recommendations for a set of patient observations.” [source](https://github.com/jaredleekatzman/DeepSurv)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=25859770) · [2](https://github.com/jaredleekatzman/DeepSurv/issues/17) · [3](https://github.com/jaredleekatzman/DeepSurv/issues/3) · [4](https://github.com/jaredleekatzman/DeepSurv/issues/33) · [5](https://github.com/jaredleekatzman/DeepSurv/issues/14) · [6](https://github.com/jaredleekatzman/DeepSurv/issues/27)

### pycox

**library** · by community (Havard Kvamme) · n/a (small MLPs) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-2-Clause · released 2019-12 · stale

- **What it does:** PyTorch survival models: DeepSurv-style Cox networks, Logistic Hazard and PMF discrete-time models, with benchmark datasets and evaluation tools.
- **Good at:** Compact reference implementations of the best-known neural survival models that run on CPU.
- **Weak at:** Last release in September 2024 and breaks on newer pandas versions; few new methods.
- **What people say:** A recent issue shows EvalSurv failing because newer pandas removed an attribute; users edit the assertion or pin an older pandas. A pull request is mentioned but the thread was still open.
- **Links:** [Repo](https://github.com/havakv/pycox) · [Paper](https://arxiv.org/abs/1907.00825) · [Home](https://pypi.org/project/pycox/)
- **Discussion:** [1](https://github.com/havakv/pycox/issues/162)
- **Popularity:** 1,004 GitHub stars · licence on record: BSD-2-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=25859770) · [2](https://github.com/havakv/pycox/issues/92) · [3](https://github.com/havakv/pycox/pull/66) · [4](https://github.com/havakv/pycox/issues/49) · [5](https://github.com/havakv/pycox/issues/25)

### PySurvival

**library** · by community (Stephane Fotso) · needs about 2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2019-04 · stale

- **What it does:** A survival library with a single PyPI release in April 2019 that bundled linear, tree and neural survival models.
- **Good at:** Was a broad single-package option; now mainly seen in older tutorials.
- **Weak at:** No release since 2019; dependencies are old, so use lifelines, scikit-survival or pycox.
- **What people say:** Users ask how to get point predictions, such as expected survival times, from a Cox model, since predict_survival returns survival curves, and how to interpret its output array. One thread reports an installation error on macOS whose compiler output includes Python C API deprecation notes.
- **Links:** [Home](https://pypi.org/project/pysurvival/)
- **Discussion:** [1](https://stackoverflow.com/questions/67120861) · [2](https://stackoverflow.com/questions/65589991) · [3](https://stackoverflow.com/questions/77016718)

### XGBSE (XGBoost Survival Embeddings)

**library** · by Loft · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released unknown · superseded

- **What it does:** Uses XGBoost to build embeddings and then Kaplan-Meier or logistic models to give full survival curves instead of a single risk score.
- **Good at:** Full survival curves from a boosted-tree workflow that many teams already use.
- **Weak at:** The repo is archived (last push October 2024), so expect to freeze versions.
- **Research note (no link, unverified):** The archived status is the main thing to know.
- **Links:** [Repo](https://github.com/loft-br/xgboost-survival-embeddings)
- **Popularity:** 342 GitHub stars · licence on record: Apache-2.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Currently the implementation only supports extrapolation assuming constant risk.” [source](https://github.com/loft-br/xgboost-survival-embeddings)
- **Discussions that name it:** [1](https://github.com/loft-br/xgboost-survival-embeddings/issues/76) · [2](https://github.com/loft-br/xgboost-survival-embeddings/issues/31) · [3](https://github.com/loft-br/xgboost-survival-embeddings/issues/72) · [4](https://github.com/loft-br/xgboost-survival-embeddings/issues/58)

## Where to watch

- github.com/sebp/scikit-survival
- github.com/CamDavidsonPilon/lifelines
- github.com/Novartis/torchsurv
- r/statistics
- r/datascience
- Stack Overflow tag survival-analysis
