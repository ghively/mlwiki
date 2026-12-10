# AutoML

*Family: [Time series, tabular & classic ML](README.md) · 17 entries · maturity: mature · researched 2026-12-02*

Automatically searches models, features and hyperparameters (or stacks and ensembles many models) so a table or series gets a strong predictor with a few lines of code.

**Uses:** Tabular baselines without manual tuning; Time-series forecasting ensembles; Hyperparameter search for any model; Low-code and visual model building; Benchmarking which model family wins on your data

## State of play

AutoGluon (Amazon, Apache-2.0, release 1.6.3 in September 2026) is the active centre of gravity: it stacks boosters and neural nets on tables, bundles foundation models such as Chronos for time series, and is the natural home for Mitra and other tabular foundation models. FLAML, LightAutoML, MLJAR AutoML and H2O keep shipping, while auto-sklearn has not had a release since February 2023, TPOT went through a TPOT 2 rewrite with reported runtime regressions, Microsoft's NNI is archived, and PyCaret moved to the Functional Source License. Optuna (5.1, MIT) has become the default hyperparameter engine inside many tools. Because tabular foundation models need no tuning at all, the AutoML story is shifting from searching to ensembling those models with boosters. Everything runs on CPU, though most search jobs benefit from more cores rather than a GPU.

## What's still missing

Local AutoML that natively ensembles the new tabular foundation models with boosters is only just appearing (AutoGluon plus Mitra). No maintained open AutoML for edge targets (microcontroller or phone) beyond Edge Impulse-style hosted services was found.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AutoGluon (Tabular, TimeSeries, Multimodal)](#autogluon-tabular-timeseries-multimodal) | library | 4 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [AutoKeras](#autokeras) | library | 3 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [Featuretools](#featuretools) | library | 1 GB | ≤16 GB | cpu | BSD-3-Clause | maintained |
| [FLAML](#flaml) | library | 1 GB | ≤16 GB | cpu | MIT | active |
| [H2O AutoML (H2O-3)](#h2o-automl-h2o-3) | library | 2 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [Hyperopt](#hyperopt) | library | 0.3 GB | ≤16 GB | cpu | BSD-style (repository licence) | maintained |
| [LightAutoML](#lightautoml) | library | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [Ludwig](#ludwig) | library | 3 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [MLJAR AutoML (mljar-supervised)](#mljar-automl-mljar-supervised) | library | 2 GB | ≤16 GB | cpu | MIT | active |
| [Optuna](#optuna) | library | 0.3 GB | ≤16 GB | cpu | MIT | active |
| [Orange Data Mining](#orange-data-mining) | tool-app | 1 GB | ≤16 GB | cpu | GPL-3.0 or later (free) | active |
| [PyCaret](#pycaret) | library | 2 GB | ≤16 GB | cpu | Functional Source License (converts to MIT after two years) | maintained |
| [SMAC3](#smac3) | library | 0.5 GB | ≤16 GB | cpu | SMAC licence (BSD-style, see repository) | active |
| [TPOT (TPOT 2)](#tpot-tpot-2) | library | 2 GB | ≤16 GB | cpu | LGPL-3.0 | maintained |
| [auto-sklearn](#auto-sklearn) | library | 2 GB | ≤16 GB | cpu | BSD-3-Clause | stale |
| [EvalML](#evalml) | library | 2 GB | ≤16 GB | cpu | BSD-3-Clause | stale |
| [NNI](#nni) | library | 2 GB | ≤16 GB | cpu, nvidia | MIT | superseded |

## Entries

### AutoGluon (Tabular, TimeSeries, Multimodal)

**library** · by Amazon · needs about 4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2019-07 · active

- **What it does:** Trains and stacks many model types (LightGBM, CatBoost, XGBoost, neural nets, tabular foundation models, Chronos) into a weighted ensemble with a three-line API.
- **Good at:** Best default ensemble on tables and forecasting; the home of the Mitra tabular foundation model and the fev forecast evaluation library (separate repo).
- **Weak at:** Large install and memory use; slow if you ask for best quality; ensemble is harder to explain.
- **What people say:** An HN commenter on a zero-shot forecasting trial said an automated AutoGluon fit/evaluation would probably produce a weighted-average model that wins out over any single foundation model.
- **Links:** [Repo](https://github.com/autogluon/autogluon)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44265833)
- **Popularity:** 10,856 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48749298) · [2](https://news.ycombinator.com/item?id=48748545) · [3](https://news.ycombinator.com/item?id=48742261)

### AutoKeras

**library** · by community (Texas A&M) · needs about 3 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2017-11 · maintained

- **What it does:** Neural-architecture-search AutoML on Keras for images, text and structured data.
- **Good at:** Easy deep-learning model search in Keras.
- **Weak at:** Slow; usually worse than boosters on plain tables; version 3 came in November 2025.
- **What people say:** One self-described amateur found AutoKeras very helpful and got decent results nearly out of the box, though tuning it for a specific use case took considerable work. Another commenter says AutoKeras is the kind of high-level interface that neural-network users need.
- **Links:** [Repo](https://github.com/keras-team/autokeras)
- **Discussion:** [1](https://news.ycombinator.com/item?id=32900169) · [2](https://news.ycombinator.com/item?id=29129007)
- **Popularity:** 9,339 GitHub stars · licence on record: Apache-2.0

### Featuretools

**library** · by Alteryx · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2017-09 · maintained

- **What it does:** Deep feature synthesis that automatically builds aggregate features across related tables.
- **Good at:** Multi-table relational data where hand feature work is the bottleneck.
- **Weak at:** Generates many features; needs selection.
- **Links:** [Repo](https://github.com/alteryx/featuretools)
- **Popularity:** 7,704 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “Featuretools is a python library for automated feature engineering.” [source](https://github.com/alteryx/featuretools)
- **When to use it, from the project's page** (picked by a model, not rewritten): “In this demonstration, we use a multi-table dataset of 3 million online grocery orders from Instacart to predict what a customer will buy next.” [source](https://github.com/alteryx/featuretools)
- **Discussions that name it:** [1](https://github.com/alteryx/featuretools/pull/361) · [2](https://github.com/alteryx/featuretools/pull/1627) · [3](https://github.com/alteryx/featuretools/pull/2398)

### FLAML

**library** · by Microsoft · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2020-08 · active

- **What it does:** A lightweight, cost-aware AutoML and tuning library that searches learners and hyperparameters under a time budget.
- **Good at:** Small compute budgets; works on top of LightGBM and XGBoost; tunes any function.
- **Weak at:** Less ensembling than AutoGluon.
- **What people say:** Mentioned on HN as a cost-effective hyperparameter-optimisation AutoML library.
- **Links:** [Repo](https://github.com/microsoft/FLAML)
- **Discussion:** [1](https://news.ycombinator.com/item?id=27934346)
- **Popularity:** 4,425 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “FLAML enables economical automation and tuning for ML/AI workflows, including model selection and hyperparameter optimization under resource constraints.” [source](https://github.com/microsoft/FLAML)
- **When to use it, from the project's page** (picked by a model, not rewritten): “For common machine learning tasks like classification and regression, it quickly finds quality models for user-provided data with low computational resources.” [source](https://github.com/microsoft/FLAML)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=32864807) · [2](https://news.ycombinator.com/item?id=35736687) · [3](https://github.com/microsoft/FLAML/pull/846)

### H2O AutoML (H2O-3)

**library** · by H2O.ai · needs about 2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2014-03 · maintained

- **What it does:** Trains and cross-validates GBM, random forest, GLM, deep nets and stacked ensembles, with a leaderboard.
- **Good at:** Mature leaderboard workflow with exportable Java MOJO scoring artefacts.
- **Weak at:** JVM dependency; heavier than pure-Python tools.
- **What people say:** Users ask how to plot feature importance for an AutoML leader model and how to recover its best hyperparameters for retraining. Others report a categorical-column mismatch error when predicting with a reloaded model, and ask how to save every model in an AutoML run rather than only the leader.
- **Links:** [Repo](https://github.com/h2oai/h2o-3)
- **Discussion:** [1](https://stackoverflow.com/questions/51640086) · [2](https://stackoverflow.com/questions/55081358) · [3](https://stackoverflow.com/questions/57524459) · [4](https://stackoverflow.com/questions/52298858)
- **Popularity:** 7,534 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=29213807) · [2](https://news.ycombinator.com/item?id=26165189)

### Hyperopt

**library** · by community (James Bergstra) · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: BSD-style (repository licence) · released 2011-09 · maintained

- **What it does:** Tree-structured Parzen Estimator and random search for hyperparameters, with optional Spark or MongoDB parallelism.
- **Good at:** Long-standing TPE implementation used by many older projects.
- **Weak at:** Less active; Optuna is more convenient.
- **Links:** [Repo](https://github.com/hyperopt/hyperopt)
- **Popularity:** 7,601 GitHub stars
- **Discussions that name it:** [1](https://github.com/hyperopt/hyperopt/issues/267) · [2](https://github.com/hyperopt/hyperopt/issues/565)

### LightAutoML

**library** · by Sber AI Lab · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2022-04 · maintained

- **What it does:** Fast AutoML with presets for tabular data, text and time series, built on boosters and linear models with automatic feature handling.
- **Good at:** Fast preset-driven runs; includes interpretation reports.
- **Weak at:** Smaller community; last release December 2025.
- **What people say:** One thread reports that the library rejects input with null values and asks how to preprocess NaN values.
- **Links:** [Repo](https://github.com/sb-ai-lab/LightAutoML)
- **Discussion:** [1](https://stackoverflow.com/questions/71120633)
- **Popularity:** 1,487 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “LightAutoML (LAMA) allows you create machine learning models using just a few lines of code, or build your own custom pipeline using ready blocks.” [source](https://github.com/sb-ai-lab/LightAutoML)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=29213807) · [2](https://github.com/sb-ai-lab/LightAutoML/issues/145)

### Ludwig

**library** · by Linux Foundation (originally Uber) · needs about 3 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2018-12 · active

- **What it does:** Declarative low-code deep learning: describe inputs and outputs in a YAML file and Ludwig builds, trains and tunes the model, including tabular and LLM fine-tuning.
- **Good at:** Config-driven experiments, mixed-modality tables.
- **Weak at:** Not the strongest option for plain tables.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/ludwig-ai/ludwig)
- **Popularity:** 11,796 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Declarative deep learning framework for LLMs, multimodal models, and tabular AI.” “Ludwig is a declarative deep learning framework that lets you train, fine-tune, and deploy AI models — from LLM fine-tuning to tabular classification — using a YAML config file and zero boilerplate Python.” [source](https://github.com/ludwig-ai/ludwig)

### MLJAR AutoML (mljar-supervised)

**library** · by MLJAR · needs about 2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2018-11 · active

- **What it does:** AutoML for tabular data with feature engineering, hyperparameter tuning, markdown reports that explain each model and several modes (Explain, Perform, Compete).
- **Good at:** Readable automatic reports; a good fit for teaching and audits.
- **Weak at:** Smaller ecosystem than AutoGluon.
- **What people say:** The author compared AutoML frameworks on ten tabular Kaggle competitions in a Show HN, and the Optuna integration was announced separately.
- **Links:** [Repo](https://github.com/mljar/mljar-supervised)
- **Discussion:** [1](https://news.ycombinator.com/item?id=26165192)
- **Popularity:** 3,307 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=32724486) · [2](https://news.ycombinator.com/item?id=36123662) · [3](https://news.ycombinator.com/item?id=25644804)

### Optuna

**library** · by Preferred Networks · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: MIT · released 2018-02 · active

- **What it does:** A define-by-run hyperparameter optimisation framework with pruning, many samplers and a dashboard.
- **Good at:** The default tuner for boosters and neural nets; huge ecosystem integration.
- **Weak at:** It is a tuner, not an end-to-end AutoML; some users prefer other samplers or tracking dashboards.
- **What people say:** HN users said it worked well as a black-box optimiser and was an easy default, while one early comparison favoured Weights and Biases for dashboards and hyperband; another commenter championed HEBO.
- **Links:** [Repo](https://github.com/optuna/optuna)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39950929)
- **Popularity:** 15,129 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49660371) · [2](https://news.ycombinator.com/item?id=49596718)

### Orange Data Mining

**tool-app** · by University of Ljubljana · needs about 1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 or later (free) · released 2013-02 · active

- **What it does:** A free visual-programming desktop app for data mining: wire widgets for loading, cleaning, modelling, clustering and plotting without code.
- **Good at:** Teaching and quick exploration with an offline GUI; includes clustering, PCA, t-SNE and classifiers.
- **Weak at:** Not for large-scale or production pipelines.
- **What people say:** HN users described it as intuitive for a masters thesis and for explaining the data-mining process to laymen, and compared it with RapidMiner and SAS EG.
- **Links:** [Repo](https://github.com/biolab/orange3)
- **Discussion:** [1](https://news.ycombinator.com/item?id=12027635)
- **Popularity:** 5,773 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40103426) · [2](https://news.ycombinator.com/item?id=39897261) · [3](https://news.ycombinator.com/item?id=42472877)

### PyCaret

**library** · by community · needs about 2 GB of memory (estimate) · runs on cpu · licence: Functional Source License (converts to MIT after two years) · released 2019-11 · maintained

- **What it does:** A low-code wrapper that compares many scikit-learn-style models in one call and builds pipelines; version 4 moves to a scikit-learn-native engine.
- **Good at:** Quick model comparison and notebook-friendly tutorials.
- **Weak at:** The licence is no longer plain MIT: the Functional Source licence limits competing commercial use for two years per release; the last tagged PyPI-style release found was 3.3.2 in April 2024.
- **What people say:** The older HN threads question whether low-code wrappers simplify machine learning.
- **Links:** [Repo](https://github.com/pycaret/pycaret)
- **Discussion:** [1](https://news.ycombinator.com/item?id=23680166)
- **Popularity:** 9,876 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41918430) · [2](https://github.com/pycaret/pycaret/issues/3371) · [3](https://github.com/pycaret/pycaret/issues/21) · [4](https://news.ycombinator.com/item?id=30158036)

### SMAC3

**library** · by AutoML Freiburg · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: SMAC licence (BSD-style, see repository) · released 2016-08 · active

- **What it does:** Bayesian optimisation with random-forest surrogates for hyperparameter tuning, used inside auto-sklearn.
- **Good at:** Handles mixed categorical and numeric search spaces.
- **Weak at:** Less popular than Optuna.
- **What people say:** Users report import errors from SciPy internals (a missing sobol_seq module) when importing SMAC3 under conda. Others ask how to run SMAC3 on Windows, since it is primarily built for Linux, and whether installing via pip in a venv is safe compared with the conda route the docs recommend.
- **Links:** [Repo](https://github.com/automl/SMAC3)
- **Discussion:** [1](https://stackoverflow.com/questions/68176331) · [2](https://stackoverflow.com/questions/51254986) · [3](https://stackoverflow.com/questions/79207322)
- **Popularity:** 1,275 GitHub stars

### TPOT (TPOT 2)

**library** · by Epistasis Lab (Penn) · needs about 2 GB of memory (estimate) · runs on cpu · licence: LGPL-3.0 · released 2015-11 · maintained

- **What it does:** Genetic-programming AutoML that evolves whole scikit-learn pipelines, rewritten as TPOT 2 (release 1.x).
- **Good at:** Produces exportable pipeline code and explores preprocessing choices.
- **Weak at:** Runs for a long time; the rewrite changed defaults (60-minute stop, 10-minute per-model timeout).
- **What people say:** A user documented a large runtime regression between TPOT 0.12 and 1.0 on a 638-row regression set, and a maintainer explained the changed defaults (larger timeout, smaller population, more crossover, stop after 60 minutes).
- **Links:** [Repo](https://github.com/EpistasisLab/tpot)
- **Discussion:** [1](https://github.com/EpistasisLab/tpot/issues/1388)
- **Popularity:** 10,063 GitHub stars · licence on record: LGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “TPOT is a Python Automated Machine Learning tool that optimizes machine learning pipelines using genetic programming.” [source](https://github.com/EpistasisLab/tpot)

### auto-sklearn

**library** · by AutoML Freiburg · needs about 2 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2015-07 · stale

- **What it does:** Bayesian-optimisation AutoML over scikit-learn pipelines with meta-learning warm starts and ensemble selection.
- **Good at:** Historic standard for scikit-learn pipeline search.
- **Weak at:** Latest release v0.15.0 dates from February 2023; compatibility with new Python and NumPy versions lags.
- **Research note (no link, unverified):** The release page shows no release since early 2023.
- **Links:** [Repo](https://github.com/automl/auto-sklearn)
- **Popularity:** 8,149 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=37274671) · [2](https://news.ycombinator.com/item?id=30402056) · [3](https://news.ycombinator.com/item?id=29213807)

### EvalML

**library** · by Alteryx · needs about 2 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2019-07 · stale

- **What it does:** AutoML with objective-aware search for classification, regression and time-series.
- **Good at:** Objective-driven search with business-cost metrics.
- **Weak at:** Slowing releases; last push January 2026.
- **What people say:** Several threads report errors. Users hit a DataTable AttributeError when splitting data, a worker crash when EvalML runs under Redis Queue on an Ubuntu server, and a vowpalwabbit build failure during pip install on Windows. Another thread reports an import error for a featuretools primitive when importing EvalML.
- **Links:** [Repo](https://github.com/alteryx/evalml)
- **Discussion:** [1](https://stackoverflow.com/questions/67447825) · [2](https://stackoverflow.com/questions/76177390) · [3](https://stackoverflow.com/questions/76184497) · [4](https://stackoverflow.com/questions/76329456)
- **Popularity:** 852 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “EvalML is an AutoML library which builds, optimizes, and evaluates machine learning pipelines using domain-specific objective functions.” [source](https://github.com/alteryx/evalml)

### NNI

**library** · by Microsoft · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2018-06 · superseded

- **What it does:** AutoML toolkit for hyperparameter tuning, neural architecture search, compression and feature engineering.
- **Good at:** Historic all-in-one toolkit.
- **Weak at:** Archived in July 2024.
- **Research note (no link, unverified):** The repository is archived.
- **Links:** [Repo](https://github.com/microsoft/nni)
- **Popularity:** 14,371 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “NNI automates feature engineering, neural architecture search, hyperparameter tuning, and model compression for deep learning.” [source](https://github.com/microsoft/nni)
- **Discussions that name it:** [1](https://github.com/microsoft/nni/pull/910) · [2](https://github.com/microsoft/nni/pull/3507)

## Where to watch

- autogluon/autogluon and autogluon/tabarena
- microsoft/FLAML
- optuna/optuna
- automl.org (Freiburg and Hannover groups)
- mljar/mljar-supervised
- TabArena living benchmark
