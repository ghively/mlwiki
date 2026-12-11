# Conformal prediction and calibrated uncertainty (MAPIE, crepes)

*Family: [Time series, tabular & classic ML](README.md) · 12 entries · maturity: moving-fast · researched 2026-12-02*

Wraps any trained model so that it returns prediction intervals or prediction sets with a stated coverage rate, or recalibrates its probabilities, instead of a single bare guess.

**Uses:** Prediction intervals around a regression forecast; Prediction sets for a classifier that say 'could be A or B'; Probability calibration for risk scoring; Flagging uncertain predictions for human review; Uncertainty on top of a boosted-tree or neural model you already trained

## State of play

Conformal methods are cheap: they add a small calibration step on top of any scikit-learn-style or PyTorch model and run on CPU. MAPIE (scikit-learn-contrib, version 1.x) is the most-used general library, crepes is a tidy alternative with conformal predictive systems and Mondrian variants, and puncc and TorchCP serve deep-learning users. Older tools like nonconformist and Fortuna are no longer updated. The theory behind them is well established but the guarantees hold on average, not for every individual prediction, and need data that is roughly exchangeable between calibration and test. Open problems are memory use for the cross-validation variants, time series and shift, and making set sizes small enough to be useful.

## What's still missing

Little for time-series under distribution shift, and nothing pretrained on Hugging Face Hub (only a couple of stray repos matched a search). Memory-hungry CV variants are an unsolved practical issue.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Conformal Prediction (Angelopoulos and Bates notebooks)](#conformal-prediction-angelopoulos-and-bates-notebooks) | library | 2 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [Conformalized Quantile Regression (CQR)](#conformalized-quantile-regression-cqr) | classical-method | 1 GB | ≤16 GB | cpu | MIT | maintained |
| [ConformalPrediction.jl](#conformalpredictionjl) | library | 2 GB | ≤16 GB | cpu | MIT | maintained |
| [crepes](#crepes) | library | 1 GB | ≤16 GB | cpu | BSD-3-Clause | maintained |
| [MAPIE](#mapie) | library | 1 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [netcal](#netcal) | library | 1 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [PUNCC](#puncc) | library | 1 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [TorchCP](#torchcp) | library | 2 GB | ≤16 GB | cpu, nvidia | LGPL-3.0 | active |
| [Venn-ABERS](#venn-abers) | library | 1 GB | ≤16 GB | cpu | MIT | active |
| [Fortuna (AWS)](#fortuna-aws) | library | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | superseded |
| [nonconformist](#nonconformist) | library | 1 GB | ≤16 GB | cpu | MIT | superseded |
| [Uncertainty Toolbox](#uncertainty-toolbox) | library | 1 GB | ≤16 GB | cpu | MIT | stale |

## Entries

### Conformal Prediction (Angelopoulos and Bates notebooks)

**library** · by Anastasios Angelopoulos (UC Berkeley) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released unknown · maintained

- **What it does:** Short, self-contained notebooks that implement conformal methods on real data (images, text, time series, regression), as a learning companion to the well-known gentle introduction.
- **Good at:** Learning the methods and copying a minimal implementation into your own code.
- **Weak at:** Not a pip package; no maintained API.
- **Research note (no link, unverified):** It is mostly used as teaching material.
- **Links:** [Repo](https://github.com/aangelopoulos/conformal-prediction)
- **Popularity:** 1,122 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/aangelopoulos/conformal-prediction/issues/8) · [2](https://github.com/aangelopoulos/conformal-prediction/issues/13)

### Conformalized Quantile Regression (CQR)

**classical-method** · by Yaniv Romano, Evan Patterson, Emmanuel Candes · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2019-05 · maintained

- **What it does:** Takes quantile regression and calibrates it so the intervals have guaranteed coverage while still widening and narrowing with the data. The reference code is on GitHub and the idea is built into MAPIE and crepes.
- **Good at:** Adaptive-width intervals; a standard way to get calibrated intervals from gradient boosting quantile models.
- **Weak at:** Reference repo is for reproducing the paper, so use the maintained libraries instead.
- **Links:** [Repo](https://github.com/yromano/cqr) · [Paper](https://arxiv.org/abs/1905.03222)
- **Popularity:** 328 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “CQR is a technique for constructing prediction intervals that attain valid coverage in finite samples, without making distributional assumptions.” [source](https://github.com/yromano/cqr)
- **Discussions that name it:** [1](https://github.com/yromano/cqr/issues/5) · [2](https://github.com/yromano/cqr/issues/1) · [3](https://github.com/yromano/cqr/issues/6)

### ConformalPrediction.jl

**library** · by Julia Trustworthy AI · needs about 2 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · maintained

- **What it does:** Conformal prediction for Julia's MLJ machine-learning models.
- **Good at:** Julia users who want conformal wrappers around MLJ models.
- **Weak at:** Julia only; small community.
- **Links:** [Repo](https://github.com/JuliaTrustworthyAI/ConformalPrediction.jl)
- **Popularity:** 148 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “ConformalPrediction.jl is a package for Predictive Uncertainty Quantification (UQ) through Conformal Prediction (CP) in Julia.” [source](https://github.com/JuliaTrustworthyAI/ConformalPrediction.jl)
- **Discussions that name it:** [1](https://github.com/JuliaTrustworthyAI/ConformalPrediction.jl/issues/6) · [2](https://github.com/JuliaTrustworthyAI/ConformalPrediction.jl/pull/125) · [3](https://github.com/JuliaTrustworthyAI/ConformalPrediction.jl/pull/81)

### crepes

**library** · by community (Henrik Bostrom) · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2021-11 · maintained

- **What it does:** Conformal classifiers, regressors and conformal predictive systems (full predictive distributions) on top of any model, with Mondrian and normalised variants and a crepes.extras module for difficulty estimates.
- **Good at:** Predictive systems that return whole distributions, per-category (Mondrian) calibration, a small clear API from an academic conformal group.
- **Weak at:** Smaller community than MAPIE; predictive systems can use a lot of memory on very large test sets.
- **What people say:** An issue reports a MemoryError calling predict on a conformal predictive system for a simple linear model with about 480k observations. Another asks beginner questions about how the wrapper treats predict_proba.
- **Links:** [Repo](https://github.com/henrikbostrom/crepes) · [Home](https://pypi.org/project/crepes/)
- **Discussion:** [1](https://github.com/henrikbostrom/crepes/issues/9) · [2](https://github.com/henrikbostrom/crepes/issues/13)
- **Popularity:** 587 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/henrikbostrom/crepes/issues/31) · [2](https://github.com/henrikbostrom/crepes/issues/25)

### MAPIE

**library** · by scikit-learn-contrib (Capgemini Invent, Quantmetry and contributors) · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2021-04 · active

- **What it does:** A scikit-learn-compatible library that gives prediction intervals for regression, prediction sets for classification, and risk control, using split, CV+, jackknife+ and related conformal methods.
- **Good at:** Drop-in over scikit-learn estimators, many methods, active development (version 1.x in late 2026).
- **Weak at:** The cross-validation variants build arrays of size (training rows x test rows), which causes memory errors on large data; version 1 changed the API from 0.x.
- **What people say:** A maintainer explained a MemoryError with the CV+ method: the arrays are vectorised at size n_train by n_test, and the advice is to predict in batches; a built-in batch size was proposed but is in the backlog. Another long issue involved using MAPIE with a scikit-learn pipeline that does its own encoding.
- **Links:** [Repo](https://github.com/scikit-learn-contrib/MAPIE) · [Home](https://pypi.org/project/mapie/)
- **Discussion:** [1](https://github.com/scikit-learn-contrib/MAPIE/issues/160) · [2](https://github.com/scikit-learn-contrib/MAPIE/issues/128)
- **Popularity:** 1,712 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “An open-source Python library for quantifying uncertainties and controlling the risks of machine learning models.” [source](https://github.com/scikit-learn-contrib/MAPIE)
- **Discussions that name it:** [1](https://github.com/scikit-learn-contrib/MAPIE/pull/320)

### netcal

**library** · by EFS (Elektronische Fahrwerksysteme) · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2019-09 · maintained

- **What it does:** A calibration framework for measuring and fixing over- or under-confidence: temperature scaling, histogram binning, isotonic, beta calibration, plus calibration metrics and reliability diagrams.
- **Good at:** Many post-hoc calibration methods in one place, with metrics and plots; also covers detection and regression.
- **Weak at:** Gives probability calibration, not coverage-guaranteed sets.
- **Links:** [Repo](https://github.com/EFS-OpenSource/calibration-framework) · [Home](https://pypi.org/project/netcal/)
- **Popularity:** 381 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The netcal calibration framework is a Python 3 library for measuring and mitigating miscalibration of uncertainty estimates, e.g., by a neural network.” [source](https://github.com/EFS-OpenSource/calibration-framework)
- **When to use it, from the project's page** (picked by a model, not rewritten): “This framework can also be used to calibrate object detection models.” [source](https://github.com/EFS-OpenSource/calibration-framework)
- **Discussions that name it:** [1](https://github.com/EFS-OpenSource/calibration-framework/issues/9) · [2](https://github.com/EFS-OpenSource/calibration-framework/issues/43) · [3](https://github.com/EFS-OpenSource/calibration-framework/issues/19)

### PUNCC

**library** · by DEEL (IRT Saint Exupery) · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023-12 · active

- **What it does:** Predictive uncertainty quantification with conformal methods for regression, classification, anomaly detection and object detection, working with scikit-learn, Keras or PyTorch models.
- **Good at:** Covers object detection and anomaly detection as well as plain tables; clear documentation.
- **Weak at:** Fewer users than MAPIE; some methods have had correction issues reported.
- **What people say:** Issues are narrow technical ones (a quantile correction missing in a CV method, a locally adaptive method complaining about the scale model's output).
- **Links:** [Repo](https://github.com/deel-ai/puncc) · [Home](https://pypi.org/project/puncc/)
- **Discussion:** [1](https://github.com/deel-ai/puncc/issues/5) · [2](https://github.com/deel-ai/puncc/issues/50)
- **Popularity:** 415 GitHub stars
- **Discussions that name it:** [1](https://github.com/deel-ai/puncc/pull/98)

### TorchCP

**library** · by Sustech ML-Stat group · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: LGPL-3.0 · released 2023-12 · active

- **What it does:** A PyTorch toolbox of conformal methods for deep models, including classification, regression, graph neural networks and large language models, with GPU acceleration.
- **Good at:** Conformal methods for deep nets on GPU, including graph and LLM settings that other libraries skip.
- **Weak at:** The README calls the codebase under construction; LGPL licence.
- **What people say:** Users ask how to apply it to multi-task and non-scalar output models; the maintainers answered with example pointers.
- **Links:** [Repo](https://github.com/ml-stat-Sustech/TorchCP) · [Paper](https://arxiv.org/abs/2402.12683) · [Home](https://pypi.org/project/torchcp/)
- **Discussion:** [1](https://github.com/ml-stat-Sustech/TorchCP/issues/25) · [2](https://github.com/ml-stat-Sustech/TorchCP/issues/26)
- **Popularity:** 481 GitHub stars · licence on record: LGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “TorchCP: A Python toolbox for Conformal Prediction in Deep Learning.” [source](https://github.com/ml-stat-Sustech/TorchCP)
- **Discussions that name it:** [1](https://github.com/ml-stat-Sustech/TorchCP/issues/40) · [2](https://github.com/ml-stat-Sustech/TorchCP/issues/27) · [3](https://github.com/ml-stat-Sustech/TorchCP/issues/22)

### Venn-ABERS

**library** · by community (ip200) · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2023-08 · active

- **What it does:** Venn-ABERS calibration for binary and multi-class classifiers: turns scores into probability intervals with validity guarantees.
- **Good at:** Better-behaved probabilities than Platt scaling or isotonic regression on small calibration sets, and it reports how uncertain the probability itself is.
- **Weak at:** Calibration only (no intervals for regression); small project.
- **Links:** [Repo](https://github.com/ip200/venn-abers) · [Home](https://pypi.org/project/venn-abers/)
- **Popularity:** 208 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “This library contains the Python implementation of Venn-ABERS calibration for binary and multiclass classification problems.” [source](https://github.com/ip200/venn-abers)
- **Discussions that name it:** [1](https://github.com/ip200/venn-abers/issues/24) · [2](https://github.com/ip200/venn-abers/issues/10) · [3](https://github.com/ip200/venn-abers/issues/4) · [4](https://github.com/ip200/venn-abers/issues/26) · [5](https://github.com/ip200/venn-abers/issues/2)

### Fortuna (AWS)

**library** · by Amazon Web Services Labs · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2022-11 · superseded

- **What it does:** A JAX-based uncertainty library with Bayesian and conformal methods for deep networks.
- **Good at:** Joined calibration, conformal and Bayesian approaches under one roof for JAX users.
- **Weak at:** Archived on GitHub; last push April 2025.
- **Research note (no link, unverified):** The archived flag is the main thing to know.
- **Links:** [Repo](https://github.com/awslabs/fortuna)
- **Popularity:** 929 GitHub stars · licence on record: Apache-2.0

### nonconformist

**library** · by community (Henrik Linusson) · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · superseded

- **What it does:** An early Python implementation of the conformal prediction framework for classification and regression, which many later libraries borrowed from.
- **Good at:** A readable reference implementation.
- **Weak at:** No push since March 2021; use MAPIE or crepes.
- **What people say:** One thread reports a 'data must be 1-dimensional' exception when calibrating an inductive conformal predictor on a pandas DataFrame.
- **Links:** [Repo](https://github.com/donlnz/nonconformist)
- **Discussion:** [1](https://stackoverflow.com/questions/62535931)
- **Popularity:** 479 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/donlnz/nonconformist/issues/16) · [2](https://github.com/donlnz/nonconformist/issues/8) · [3](https://github.com/donlnz/nonconformist/issues/18) · [4](https://github.com/donlnz/nonconformist/pull/7)

### Uncertainty Toolbox

**library** · by community (Stanford and Berkeley contributors) · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2022-01 · stale

- **What it does:** Metrics, visualisations and recalibration for predictive uncertainty in regression.
- **Good at:** Quickly checking whether predicted uncertainty is well calibrated with standard plots.
- **Weak at:** Last release January 2023 and last push March 2025.
- **Links:** [Repo](https://github.com/uncertainty-toolbox/uncertainty-toolbox) · [Home](https://pypi.org/project/uncertainty-toolbox/)
- **Popularity:** 2,028 GitHub stars · licence on record: MIT
- **When to use it, from the project's page** (picked by a model, not rewritten): “This toolbox currently focuses on regression tasks.” [source](https://github.com/uncertainty-toolbox/uncertainty-toolbox)
- **Discussions that name it:** [1](https://github.com/uncertainty-toolbox/uncertainty-toolbox/issues/21) · [2](https://github.com/uncertainty-toolbox/uncertainty-toolbox/issues/39)

## Where to watch

- github.com/scikit-learn-contrib/MAPIE
- github.com/henrikbostrom/crepes
- r/MachineLearning
- r/statistics
