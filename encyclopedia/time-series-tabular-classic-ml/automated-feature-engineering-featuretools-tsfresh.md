# Automated feature engineering (featuretools, tsfresh)

*Family: [Time series, tabular & classic ML](README.md) · 10 entries · maturity: mature · researched 2026-12-02*

Automatically builds many candidate input columns from raw tables or time series (aggregates, ratios, statistical summaries) and keeps the useful ones, so a model needs less hand-made feature work.

**Uses:** Turning relational tables (customers, orders, items) into one feature table; Extracting hundreds of summary features from sensor or time-series windows; Quick strong baselines for boosted trees; Feature selection before training; Wearable and industrial signal classification

## State of play

Two established libraries define the category: featuretools (Deep Feature Synthesis on related tables) and tsfresh (hundreds of time-series features with hypothesis-test-based selection). Both run on CPU, although tsfresh can use lots of memory on very large inputs. Featuretools has had no release since May 2024, while tsfresh is still being updated. Faster time-series feature libraries (tsfel, tsflex, catch22) exist for edge and streaming cases, and feature-engine and autofeat cover general tabular preprocessing and symbolic features. A newer branch asks a language model to write features (CAAFE), which is outside the pure local scope when it calls a cloud model. Open problems are explosion of redundant features, leakage across time, and lack of maintenance on several projects.

## What's still missing

Featuretools is no longer being released and no maintained successor handles multi-table feature synthesis at scale. Local language-model feature generation is only a prototype. Hugging Face Hub has no real feature-engineering models.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [catch22 (pycatch22)](#catch22-pycatch22) | library | 1 GB | ≤16 GB | cpu, mcu | GPL-3.0 | active |
| [Feature-engine](#feature-engine) | library | 1 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [TSFEL](#tsfel) | library | 1 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [tsfresh](#tsfresh) | library | 2 GB | ≤16 GB | cpu | MIT | maintained |
| [autofeat](#autofeat) | library | 1 GB | ≤16 GB | cpu | MIT | stale |
| [CAAFE](#caafe) | library | ? | ? | cpu | Apache-2.0 | stale |
| [featuretools](#featuretools) | library | 2 GB | ≤16 GB | cpu | BSD-3-Clause | stale |
| [featurewiz](#featurewiz) | library | 1 GB | ≤16 GB | cpu | Apache-2.0 | stale |
| [OpenFE](#openfe) | library | 2 GB | ≤16 GB | cpu | MIT | stale |
| [tsflex](#tsflex) | library | 1 GB | ≤16 GB | cpu | MIT | stale |

## Entries

### catch22 (pycatch22)

**library** · by Dynamics and Neural Systems group (Sydney) · needs about 1 GB of memory (estimate) · runs on cpu, mcu · licence: GPL-3.0 · released 2022-07 · active

- **What it does:** A fixed set of 22 carefully chosen features that describe a time series, implemented in C with Python, R and Julia wrappers.
- **Good at:** Very small and fast feature set with strong general performance in classification tasks; C code suits constrained devices.
- **Weak at:** Only 22 features; GPL licence.
- **Links:** [Repo](https://github.com/DynamicsAndNeuralSystems/catch22) · [Paper](https://arxiv.org/abs/1901.10200) · [Home](https://pypi.org/project/pycatch22/)
- **Popularity:** 508 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/DynamicsAndNeuralSystems/catch22/issues/4) · [2](https://github.com/DynamicsAndNeuralSystems/catch22/issues/15) · [3](https://github.com/DynamicsAndNeuralSystems/catch22/issues/7)

### Feature-engine

**library** · by community (Soledad Galli) · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2018-12 · active

- **What it does:** A scikit-learn-compatible library of feature transformers: encoders, imputers, discretisers, outlier handlers, creation of math and datetime features, and feature selection.
- **Good at:** Reliable building blocks that return data frames and fit in pipelines.
- **Weak at:** Not automatic in the generate-hundreds-of-features sense; you pick the transformers.
- **What people say:** Issues include a performance complaint that MathFeatures was much slower than a plain pandas sum and a request for smoothing on the mean encoder; the maintainers engaged with both.
- **Links:** [Repo](https://github.com/feature-engine/feature_engine) · [Home](https://pypi.org/project/feature-engine/)
- **Discussion:** [1](https://github.com/feature-engine/feature_engine/issues/576) · [2](https://github.com/feature-engine/feature_engine/issues/315)
- **Popularity:** 2,298 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “Feature-engine is a Python library with multiple transformers to engineer and select features for use in machine learning models.” [source](https://github.com/feature-engine/feature_engine)
- **Discussions that name it:** [1](https://github.com/feature-engine/feature_engine/pull/132)

### TSFEL

**library** · by Fraunhofer Portugal · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2019-05 · active

- **What it does:** Extracts 60-plus statistical, temporal and spectral features from time series, with a configuration file and a windowing helper.
- **Good at:** A lighter, faster-to-run alternative to tsfresh for sensor and wearable data.
- **Weak at:** No built-in feature selection from hypothesis tests; smaller feature set.
- **What people say:** Early issues ask about rolling-window extraction and the number of output samples, which are about learning the windowing options.
- **Links:** [Repo](https://github.com/fraunhoferportugal/tsfel) · [Home](https://pypi.org/project/tsfel/)
- **Discussion:** [1](https://github.com/fraunhoferportugal/tsfel/issues/33) · [2](https://github.com/fraunhoferportugal/tsfel/issues/32)
- **Popularity:** 1,120 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “TSFEL is an open-source Python library for time series analysis.” [source](https://github.com/fraunhoferportugal/tsfel)
- **Discussions that name it:** [1](https://github.com/fraunhoferportugal/tsfel/issues/107) · [2](https://github.com/fraunhoferportugal/tsfel/issues/90) · [3](https://github.com/fraunhoferportugal/tsfel/pull/189)

### tsfresh

**library** · by Blue Yonder (community maintained) · needs about 2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2016-10 · maintained

- **What it does:** Extracts hundreds of time-series features (statistics, spectral, entropy) and filters them with scalable hypothesis tests, with Dask and Spark support.
- **Good at:** The classic route from raw sensor series to a feature table for tree models; parallelised; selection built in.
- **Weak at:** Large inputs cause memory problems; feature calculation is slow on long series compared to lighter libraries.
- **What people say:** A long-running thread covers a pandas overflow error when extracting features from 350 million rows with about a million ids; the maintainer concluded it was a pandas limit and advised splitting the data. A very long feature request asked for shapelet extraction.
- **Links:** [Repo](https://github.com/blue-yonder/tsfresh) · [Paper](https://arxiv.org/abs/1610.07717) · [Home](https://pypi.org/project/tsfresh/)
- **Discussion:** [1](https://github.com/blue-yonder/tsfresh/issues/418) · [2](https://github.com/blue-yonder/tsfresh/issues/111)
- **Popularity:** 9,497 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “The package provides systematic time-series feature extraction by combining established algorithms from statistics, time-series analysis, signal processing, and nonlinear dynamics with a robust feature selection algorithm.” [source](https://github.com/blue-yonder/tsfresh)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=33449945) · [2](https://news.ycombinator.com/item?id=33448645) · [3](https://news.ycombinator.com/item?id=32398559)

### autofeat

**library** · by community (Franziska Horn) · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2019-01 · stale

- **What it does:** Builds nonlinear features (products, ratios, powers, logs) with physical units awareness and selects a sparse set for a linear model.
- **Good at:** Interpretable, formula-like features that keep a linear model readable.
- **Weak at:** Last release July 2024; slower on many features.
- **What people say:** Users report a ValueError ('truth value of an array with more than one element') when calling AutoFeatRegressor on NumPy inputs. One thread asks why negative values cause problems when scoring autofeat output with SelectKBest and chi2.
- **Links:** [Repo](https://github.com/cod3licious/autofeat) · [Home](https://pypi.org/project/autofeat/)
- **Discussion:** [1](https://stackoverflow.com/questions/64596532) · [2](https://stackoverflow.com/questions/64576838)
- **Popularity:** 546 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Autofeat is a Python library that provides sklearn-compatible linear prediction models with automated feature engineering and selection capabilities.” “Autofeat simplifies the process of improving linear model performance by automating feature generation and selection.” “It first generates a wide range of non-linear features, then selects a small, robust subset of meaningful features that enhance the predictive power of linear models.” [source](https://github.com/cod3licious/autofeat)
- **Discussions that name it:** [1](https://github.com/cod3licious/autofeat/issues/37) · [2](https://github.com/cod3licious/autofeat/issues/5) · [3](https://github.com/cod3licious/autofeat/pull/45) · [4](https://github.com/cod3licious/autofeat/issues/3)

### CAAFE

**library** · by Noah Hollmann, Samuel Mueller, Frank Hutter (University of Freiburg) · n/a (calls a language model) params · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2023-05 · stale

- **What it does:** Context-Aware Automated Feature Engineering: asks a language model to write feature code from a dataset description, then keeps features that improve a classifier.
- **Good at:** Uses a description of what columns mean, which classic automated tools cannot.
- **Weak at:** The README example uses a hosted GPT-4 model, so it is only local if you plug in your own model; last push December 2024.
- **Links:** [Repo](https://github.com/noahho/CAAFE) · [Paper](https://arxiv.org/abs/2305.03403)
- **Popularity:** 207 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “CAAFE lets you semi-automate your feature engineering process based on your explanations on the dataset and with the help of language models.” “CAAFE uses a systematic verification process to ensure that the generated features are actually useful for the machine learning task at hand by: iteratively creating new code, verifying their performance using cross validation and providing feedback to the language model.” [source](https://github.com/noahho/CAAFE)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=36325262) · [2](https://github.com/noahho/CAAFE/issues/1)

### featuretools

**library** · by Alteryx · needs about 2 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2017-07 · stale

- **What it does:** Deep Feature Synthesis: given related tables and their relationships, it stacks aggregation and transformation primitives to produce a flat feature matrix.
- **Good at:** The standard open tool for features from multi-table relational data; transparent primitives you can read.
- **Weak at:** Slow and memory-hungry on large data; Spark and distributed support requests ran long; the last release was May 2024.
- **What people say:** Its longest threads ask for Spark and Koalas dataframe support, which shows how often people hit scale limits.
- **Links:** [Repo](https://github.com/alteryx/featuretools) · [Home](https://pypi.org/project/featuretools/)
- **Discussion:** [1](https://github.com/alteryx/featuretools/issues/203) · [2](https://github.com/alteryx/featuretools/issues/887)
- **Popularity:** 7,704 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “Featuretools is a python library for automated feature engineering.” [source](https://github.com/alteryx/featuretools)
- **Discussions that name it:** [1](https://github.com/alteryx/featuretools/pull/361) · [2](https://github.com/alteryx/featuretools/pull/1627) · [3](https://github.com/alteryx/featuretools/pull/2398)

### featurewiz

**library** · by AutoViML · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2020-11 · stale

- **What it does:** One-line feature selection and engineering using SULOV and recursive XGBoost, aimed at quick tabular baselines.
- **Good at:** Minimal-code way to prune features and add simple engineered ones.
- **Weak at:** Last release February 2025; opinionated pipeline.
- **What people say:** One thread reports an AttributeError ('Adam' object has no attribute 'get_weights') in Keras cross-validation that began after featurewiz was installed with conda.
- **Links:** [Repo](https://github.com/AutoViML/featurewiz) · [Home](https://pypi.org/project/featurewiz/)
- **Discussion:** [1](https://stackoverflow.com/questions/74761791)
- **Popularity:** 685 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “MRMR Algorithm: Employs Minimum Redundancy Maximum Relevance (MRMR) for effective feature selection.” [source](https://github.com/AutoViML/featurewiz)
- **Discussions that name it:** [1](https://github.com/AutoViML/featurewiz/issues/112) · [2](https://github.com/AutoViML/featurewiz/issues/9) · [3](https://github.com/AutoViML/featurewiz/issues/2) · [4](https://github.com/AutoViML/featurewiz/issues/84) · [5](https://github.com/AutoViML/featurewiz/issues/21)

### OpenFE

**library** · by IIIS Li Group (Tsinghua University) · needs about 2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2022-11 · stale

- **What it does:** Automatically generates and ranks candidate features (operator combinations) for tabular data using a fast feature-boosting and pruning algorithm.
- **Good at:** Search for useful feature combinations with a method designed to stay fast on large datasets.
- **Weak at:** No release since May 2023 and Windows multiprocessing and pandas version errors in issues.
- **What people say:** Issues report a multiprocessing global-variable failure on Windows and an error from a pandas version change (Int64Index), both signs of aging dependencies.
- **Links:** [Repo](https://github.com/IIIS-Li-Group/OpenFE) · [Paper](https://arxiv.org/abs/2211.12507) · [Home](https://pypi.org/project/openfe/)
- **Discussion:** [1](https://github.com/IIIS-Li-Group/OpenFE/issues/1) · [2](https://github.com/IIIS-Li-Group/OpenFE/issues/25)
- **Popularity:** 901 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “OpenFE is a new framework for automated feature generation for tabular data.” “OpenFE can discover effective candidate features for improving the learning performance of both GBDT and neural networks.” [source](https://github.com/IIIS-Li-Group/OpenFE)
- **When to use it, from the project's page** (picked by a model, not rewritten): “OpenFE supports binary-classification, multi-classification, and regression tasks.” [source](https://github.com/IIIS-Li-Group/OpenFE)

### tsflex

**library** · by IDLab (Ghent University) · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2021-06 · stale

- **What it does:** Flexible time-series feature extraction and processing on windows, handling multiple series with different sampling rates.
- **Good at:** Handles irregular or multi-rate sensor data and works with any feature function.
- **Weak at:** Last release September 2024.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/predict-idlab/tsflex) · [Home](https://pypi.org/project/tsflex/)
- **Popularity:** 443 GitHub stars · licence on record: MIT

## Where to watch

- github.com/alteryx/featuretools
- github.com/blue-yonder/tsfresh
- github.com/feature-engine/feature_engine
- r/datascience
- r/MachineLearning
- Kaggle feature engineering notebooks
