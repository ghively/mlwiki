# Time-series anomaly, imputation and classification

*Family: [Time series, tabular & classic ML](README.md) · 23 entries · maturity: mature · researched 2026-12-02*

Finds unusual stretches in sensor and metric streams, fills in missing values, and labels whole series or windows (for example activity or fault type).

**Uses:** Server and IoT metric anomaly alerts; Machine fault and vibration monitoring; Filling gaps in sensor logs; Wearable and ECG classification; Motif and repeated-pattern search

## State of play

The practical toolbox is still mostly non-neural: matrix profile (STUMPY), STL/robust-z-score detectors, change-point methods, and the ROCKET family of random-convolution classifiers, all of which run in seconds on a CPU. The new development is tiny pretrained models: IBM's 1M-parameter TSPulse does anomaly detection, imputation, classification and similarity search without a GPU, and Mantis (4 to 8M) is a classification-specific foundation model. Imputation has a dedicated toolkit in PyPOTS and SAITS. Benchmarks such as TSB-AD and TimeEval exist because published anomaly claims have been hard to reproduce, and community threads repeat that an ensemble of simple detectors beats any single clever one. Several once-popular tools have gone quiet: Merlion is archived, TODS and Telemanom have not been updated in years.

## What's still missing

Few pretrained open anomaly detectors exist outside TSPulse and MOMENT; zero-shot anomaly detection built on the forecasting foundation models (Chronos-2, Timestral) is mostly DIY via forecast residuals. No pretrained open model for ECG or vibration classification with a clear licence and community behind it was found.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [aeon](#aeon) | library | 1 GB | ≤16 GB | cpu, nvidia | BSD-3-Clause | active |
| [Energy-TSPulse](#energy-tspulse) | neural-model | 50 MB | ≤16 GB | cpu, mcu | Apache-2.0 | active |
| [Forecast-residual and control-chart detectors (CUSUM, EWMA, robust z-score on STL residuals)](#forecast-residual-and-control-chart-detectors-cusum-ewma-robust-z-score-on-stl-residuals) | classical-method | 50 MB | ≤16 GB | cpu, mcu, browser | n/a (method; open implementations) | active |
| [Mantis (v1, Plus, V2)](#mantis-v1-plus-v2) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [MOMENT (anomaly / classification / imputation heads)](#moment-anomaly--classification--imputation-heads) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [Orion](#orion) | library | 1 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [PyPOTS](#pypots) | library | 2 GB | ≤16 GB | cpu, nvidia | BSD-3-Clause | active |
| [River (streaming anomaly detection)](#river-streaming-anomaly-detection) | library | 0.2 GB | ≤16 GB | cpu, mcu | BSD-3-Clause | active |
| [ROCKET family (MiniRocket, MultiRocket, HYDRA)](#rocket-family-minirocket-multirocket-hydra) | classical-method | 0.2 GB | ≤16 GB | cpu, nvidia | GPL-3.0 (reference repos); BSD-3 via aeon | maintained |
| [ruptures (change-point detection)](#ruptures-change-point-detection) | library | 0.2 GB | ≤16 GB | cpu | BSD-2-Clause | active |
| [SAITS](#saits) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [STUMPY (matrix profile)](#stumpy-matrix-profile) | library | 0.5 GB | ≤16 GB | cpu, nvidia | BSD-3-Clause | active |
| [Time-Series-Library (TSLib)](#time-series-library-tslib) | library | 0.5 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [tsai](#tsai) | library | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [TSB-AD and TimeEval](#tsb-ad-and-timeeval) | library | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 (TSB-AD), MIT (TimeEval) | active |
| [tsfresh](#tsfresh) | library | 0.5 GB | ≤16 GB | cpu | MIT | active |
| [tslearn](#tslearn) | library | 0.5 GB | ≤16 GB | cpu | BSD-2-Clause | active |
| [TSPulse](#tspulse) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, apple, mcu | Apache-2.0 | active |
| [ADTK](#adtk) | library | 0.3 GB | ≤16 GB | cpu | MPL-2.0 | stale |
| [Merlion](#merlion) | library | 1 GB | ≤16 GB | cpu | BSD-3-Clause | superseded |
| [Telemanom (LSTM anomaly detection)](#telemanom-lstm-anomaly-detection) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Caltech research licence (not OSI) | stale |
| [TODS](#tods) | library | 1 GB | ≤16 GB | cpu | Apache-2.0 | stale |
| [Twitter AnomalyDetection (S-H-ESD)](#twitter-anomalydetection-s-h-esd) | classical-method | 0.1 GB | ≤16 GB | cpu | GPL-3 (R package) | stale |

## Entries

### aeon

**library** · by community · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-3-Clause · released 2022-12 · active

- **What it does:** A scikit-learn-style toolkit for time-series classification, regression, clustering, anomaly detection and forecasting, including ROCKET, MiniRocket, HYDRA and InceptionTime.
- **Good at:** The widest set of modern time-series classifiers and distance measures in one permissively licensed package.
- **Weak at:** Fast-moving API; overlaps with sktime.
- **What people say:** One commenter says aeon's advantage is a friendly deep-learning interface, with many models from a review of deep time-series classification included and with adjustable architecture settings.
- **Links:** [Repo](https://github.com/aeon-toolkit/aeon)
- **Discussion:** [1](https://news.ycombinator.com/item?id=36435940)
- **Popularity:** 1,486 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/aeon-toolkit/aeon/pull/2465) · [2](https://github.com/aeon-toolkit/aeon/pull/2382)

### Energy-TSPulse

**neural-model** · by EnergyFM · 0.17M params · needs about 50 MB of memory (estimate) · runs on cpu, mcu · licence: Apache-2.0 · released 2026-06 · active

- **What it does:** A domain-specific TSPulse variant pretrained on real smart-meter data (EnergyBench) for energy-meter analytics.
- **Good at:** Smart-meter anomaly and imputation work at a fraction of a million parameters.
- **Weak at:** Only meter-style data; very new.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/EnergyFM/energy-tspulse)
- **Family** (as declared on Hugging Face): fine-tuned from [IBM Granite TSPulse r1](../security-ops/metric-anomaly-detection.md#ibm-granite-tspulse-r1)
- **Popularity:** 46 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Energy-TSPulse is a domain-specific Time Series Foundation Model (TSFM) for energy meter data analytics, pretrained on large-scale real-world smart meter data from the EnergyBench corpus.” [source](https://huggingface.co/EnergyFM/energy-tspulse)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It can be adapted to a variety of downstream energy analytics tasks, including anomaly detection, appliance classification, and missing value imputation.” [source](https://huggingface.co/EnergyFM/energy-tspulse)

### Forecast-residual and control-chart detectors (CUSUM, EWMA, robust z-score on STL residuals)

**classical-method** · by community · needs about 50 MB of memory (estimate) · runs on cpu, mcu, browser · licence: n/a (method; open implementations) · released 1954 · active

- **What it does:** Fit any forecaster or smoother, then flag points whose residual is statistically large, or track cumulative drift with CUSUM and EWMA charts.
- **Good at:** Monitoring that fits in a few lines, explains itself, and runs on microcontrollers.
- **Weak at:** Breaks when the baseline drifts or noise is non-Gaussian; needs sensible thresholds.
- **What people say:** The HN consensus in the anomaly threads is that a simple ensemble of such detectors usually beats one clever method.
- **Discussion:** [1](https://news.ycombinator.com/item?id=8846205)

### Mantis (v1, Plus, V2)

**neural-model** · by Huawei Noah's Ark (paris-noah) · 4M to 8M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-10 · active

- **What it does:** A lightweight pretrained encoder for time-series classification that is used as a frozen feature extractor or fine-tuned.
- **Good at:** Few-label classification with tiny compute.
- **Weak at:** Classification only; small community.
- **What people say:** A user of the Mantis repo asked which downstream classifier the paper used for its UCR results, Random Forest or Logistic Regression with StandardScaler, which points to reproducibility questions about the reported numbers.
- **Links:** [Hugging Face](https://huggingface.co/paris-noah/MantisV2) · [Repo](https://github.com/vfeofanov/mantis)
- **Discussion:** [1](https://github.com/vfeofanov/mantis/issues/21)
- **Popularity:** 161 GitHub stars · 2 Hugging Face likes · 45,444 recent downloads · licence on record: apache-2.0

### MOMENT (anomaly / classification / imputation heads)

**neural-model** · by CMU Auton Lab · 40M to 385M params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024-05 · maintained

- **What it does:** A foundation backbone that reconstructs masked patches, giving zero-shot anomaly scores, imputation and embeddings for classification.
- **Good at:** General multitask use with no training; sktime adapter exists.
- **Weak at:** Fixed window length; heavier than TSPulse.
- **Links:** [Hugging Face](https://huggingface.co/AutonLab/MOMENT-1-large) · [Paper](https://arxiv.org/abs/2402.03885)
- **Discussion:** [1](https://github.com/sktime/sktime/pull/6570)
- **Popularity:** 103 Hugging Face likes · 74,781 recent downloads · licence on record: mit

### Orion

**library** · by MIT Data-to-AI Lab · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2018-07 · maintained

- **What it does:** An unsupervised time-series anomaly detection library with pipelines such as AER, TadGAN and LSTM-DT and a benchmark framework.
- **Good at:** End-to-end pipelines with human-in-the-loop labelling.
- **Weak at:** Pipeline-style API with a learning curve.
- **Links:** [Repo](https://github.com/sintel-dev/Orion)
- **Popularity:** 1,372 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Orion is a machine learning library built for *unsupervised time series anomaly detection*.” [source](https://github.com/sintel-dev/Orion)
- **When to use it, from the project's page** (picked by a model, not rewritten): “A machine learning library for unsupervised time series anomaly detection.” [source](https://github.com/sintel-dev/Orion)
- **Discussions that name it:** [1](https://github.com/sintel-dev/Orion/pull/281)

### PyPOTS

**library** · by community (Wenjie Du) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-3-Clause · released 2022-03 · active

- **What it does:** A toolkit for partially observed time series: imputation, forecasting, classification, clustering and anomaly detection with many deep imputers (SAITS, BRITS, CSDI and others).
- **Good at:** The most complete open set of missing-value imputation models behind one API.
- **Weak at:** Mostly deep models that need training per dataset.
- **Links:** [Repo](https://github.com/WenjieDu/PyPOTS)
- **Popularity:** 2,102 GitHub stars · licence on record: BSD-3-Clause
- **When to use it, from the project's page** (picked by a model, not rewritten): “It is designed for real-world time series, including those with missing values.” “Native missing-value support: Missingness-aware models can learn directly from incomplete time series without prior imputation.” [source](https://github.com/WenjieDu/PyPOTS)
- **Discussions that name it:** [1](https://github.com/WenjieDu/PyPOTS/issues/575) · [2](https://github.com/WenjieDu/PyPOTS/issues/141) · [3](https://github.com/WenjieDu/PyPOTS/pull/900) · [4](https://github.com/WenjieDu/PyPOTS/pull/820) · [5](https://github.com/WenjieDu/PyPOTS/issues/431)

### River (streaming anomaly detection)

**library** · by community · needs about 0.2 GB of memory (estimate) · runs on cpu, mcu · licence: BSD-3-Clause · released 2019-01 · active

- **What it does:** Online machine-learning library with streaming anomaly detectors (Half-Space Trees, running z-scores, quantile filters) that update one sample at a time.
- **Good at:** Constant-memory detection on live streams without retraining.
- **Weak at:** Smaller set of detectors; tuning window sizes matters.
- **Links:** [Repo](https://github.com/online-ml/river)
- **Popularity:** 6,164 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/online-ml/river/pull/895)

### ROCKET family (MiniRocket, MultiRocket, HYDRA)

**classical-method** · by community (Dempster, Schmidt, Webb) · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia · licence: GPL-3.0 (reference repos); BSD-3 via aeon · released 2020 · maintained

- **What it does:** Transforms each series with thousands of random convolution kernels and fits a linear classifier on the features, giving a strong classifier in seconds.
- **Good at:** Fast, accurate series classification with no deep-learning training; scales to large sets.
- **Weak at:** Not interpretable; classification and regression only; reference repositories are GPL.
- **Research note (no link, unverified):** The reference MiniRocket repo has not been updated since 2022 and the maintained implementations live in aeon and sktime.
- **Links:** [Repo](https://github.com/angus924/minirocket)
- **Popularity:** 358 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/angus924/minirocket/issues/1) · [2](https://github.com/angus924/minirocket/issues/3) · [3](https://github.com/angus924/minirocket/issues/17) · [4](https://github.com/angus924/minirocket/issues/24) · [5](https://github.com/angus924/minirocket/issues/26)

### ruptures (change-point detection)

**library** · by community (Charles Truong) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: BSD-2-Clause · released 2018-01 · active

- **What it does:** Offline change-point detection with PELT, binary segmentation, window and dynamic-programming search over several cost functions.
- **Good at:** Locating where a series changes regime with a clear algorithmic choice.
- **Weak at:** Offline only; you must pick a penalty or number of changes.
- **What people say:** One commenter reports using ruptures alongside numpy, scipy and pandas to automate analysis of thousands of related signals when alerting systems flag problems.
- **Links:** [Repo](https://github.com/deepcharles/ruptures)
- **Discussion:** [1](https://news.ycombinator.com/item?id=19789608)
- **Popularity:** 2,128 GitHub stars · licence on record: BSD-2-Clause
- **Discussions that name it:** [1](https://github.com/deepcharles/ruptures/pull/222) · [2](https://github.com/deepcharles/ruptures/pull/100) · [3](https://github.com/deepcharles/ruptures/pull/240) · [4](https://github.com/deepcharles/ruptures/pull/248) · [5](https://github.com/deepcharles/ruptures/pull/198)

### SAITS

**neural-model** · by community (Wenjie Du) · n/a (trained per dataset) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2021-12 · maintained

- **What it does:** A self-attention imputation model for multivariate series with missing values, trained on your data.
- **Good at:** Filling gaps in multivariate sensor logs with learned correlations.
- **Weak at:** Must be trained per dataset; no pretrained zero-shot version.
- **What people say:** A user running SAITS on the Air Quality dataset in Colab hit an 'Unable to open file' error while trying to use CSV files where the code expects h5 data, so the data format needs care.
- **Links:** [Repo](https://github.com/WenjieDu/SAITS)
- **Discussion:** [1](https://github.com/WenjieDu/SAITS/issues/1)
- **Popularity:** 521 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “SAITS is the first work applying pure self-attention without any recursive design in the algorithm for general time series imputation.” [source](https://github.com/WenjieDu/SAITS)
- **Discussions that name it:** [1](https://github.com/WenjieDu/SAITS/issues/33) · [2](https://github.com/WenjieDu/SAITS/issues/30) · [3](https://github.com/WenjieDu/SAITS/issues/11) · [4](https://github.com/WenjieDu/SAITS/issues/44)

### STUMPY (matrix profile)

**library** · by community (TD Ameritrade origin) · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-3-Clause · released 2019-05 · active

- **What it does:** Computes the matrix profile, which finds repeated patterns (motifs), unusual subsequences (discords) and regime changes in a time series using fast nearest-neighbour search.
- **Good at:** Parameter-light motif and discord discovery over long series, with multi-core and GPU support.
- **Weak at:** A rare anomaly that happens twice matches itself and looks normal; needs a window length.
- **What people say:** On the matrix-profile HN thread readers asked how a two-off anomaly could be detected, and the developer's blog claim of processing 20 years of five-minute data in seconds was singled out.
- **Links:** [Repo](https://github.com/stumpy-dev/stumpy)
- **Discussion:** [1](https://news.ycombinator.com/item?id=18824315)
- **Popularity:** 4,179 GitHub stars

### Time-Series-Library (TSLib)

**library** · by Tsinghua THUML · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023 · maintained

- **What it does:** Benchmark codebase implementing TimesNet, TimeMixer, TimeXer, iTransformer, PatchTST, DLinear and Transformer variants across forecasting, imputation, anomaly detection and classification, with zero-shot runners for Chronos, TimesFM, Moirai, Sundial, TiRex and Time-MoE added in 2025-11.
- **Good at:** One reference place to run the same deep baseline on all four task types; a reproducible research starting point.
- **Weak at:** Research code, not a production package; maintainers said in April 2026 they will not add new features and that its benchmarks may be dated.
- **Research note (no link, unverified):** The README itself says the baselines remain correct but many benchmarks may no longer reflect current research.
- **Links:** [Repo](https://github.com/thuml/Time-Series-Library)
- **Popularity:** 13,147 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/thuml/Time-Series-Library/issues/774) · [2](https://github.com/thuml/Time-Series-Library/issues/698) · [3](https://news.ycombinator.com/item?id=37896121)

### tsai

**library** · by timeseriesAI · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2019-09 · maintained

- **What it does:** fastai-based deep-learning library for time-series classification, regression and forecasting with InceptionTime, TST, ROCKET variants and data-augmentation helpers.
- **Good at:** Quick notebook experiments on classification with GPU models.
- **Weak at:** Last push July 2026 and tied to fastai; less rigorous benchmarking than aeon.
- **Links:** [Repo](https://github.com/timeseriesAI/tsai)
- **Popularity:** 6,159 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/timeseriesAI/tsai/issues/72) · [2](https://github.com/timeseriesAI/tsai/issues/126) · [3](https://github.com/timeseriesAI/tsai/issues/258) · [4](https://github.com/timeseriesAI/tsai/issues/231)

### TSB-AD and TimeEval

**library** · by academic · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 (TSB-AD), MIT (TimeEval) · released 2021-12 · active

- **What it does:** Algorithm collections plus evaluation harnesses for time-series anomaly detection, bundling dozens of detectors and datasets so you can compare them on your own data.
- **Good at:** Picking a detector with evidence instead of guessing; includes both classical and neural detectors.
- **Weak at:** Research code with heavy dependencies; running everything is slow.
- **What people say:** The existence of these harnesses reflects a recurring complaint that published anomaly results do not reproduce; a veteran HN commenter said an ensemble of simple techniques beats any single detector.
- **Links:** [Repo](https://github.com/TheDatumOrg/TSB-AD)
- **Discussion:** [1](https://news.ycombinator.com/item?id=8846205)
- **Popularity:** 349 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/thedatumorg/TSB-AD/pull/79) · [2](https://github.com/thedatumorg/TSB-AD/pull/71)

### tsfresh

**library** · by Blue Yonder · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released 2016-10 · active

- **What it does:** Extracts hundreds of statistical features from each series and selects the relevant ones for a downstream classifier or regressor.
- **Good at:** Feeding a gradient-boosted model with interpretable time-series features.
- **Weak at:** Feature extraction is slow on large datasets; superseded by ROCKET for pure accuracy.
- **What people say:** Several threads report that extract_relevant_features runs for many hours on large sensor datasets. Users ask how to limit extraction to specific features, such as variance and standard deviation, and how to keep only the N most relevant features. One thread reports a neural-network regression that predicts a constant value after tsfresh feature generation.
- **Links:** [Repo](https://github.com/blue-yonder/tsfresh)
- **Discussion:** [1](https://stackoverflow.com/questions/41148099) · [2](https://stackoverflow.com/questions/43253461) · [3](https://stackoverflow.com/questions/50426458) · [4](https://stackoverflow.com/questions/62991201)
- **Popularity:** 9,497 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “The package provides systematic time-series feature extraction by combining established algorithms from statistics, time-series analysis, signal processing, and nonlinear dynamics with a robust feature selection algorithm.” [source](https://github.com/blue-yonder/tsfresh)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=33449945) · [2](https://news.ycombinator.com/item?id=33448645) · [3](https://news.ycombinator.com/item?id=33448397) · [4](https://news.ycombinator.com/item?id=32398559)

### tslearn

**library** · by community · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: BSD-2-Clause · released 2017-05 · active

- **What it does:** Time-series machine learning with dynamic time warping (DTW) k-means clustering, kNN classification, shapelets and piecewise-aggregate representations.
- **Good at:** DTW-based clustering and nearest-neighbour classification of short series.
- **Weak at:** DTW is quadratic in length; older design than aeon.
- **What people say:** Users ask how to cluster series of different lengths with DTW and whether zero-padding is valid. Other questions concern converting pandas rows or R data frames into the nested format that to_time_series_dataset expects, with one R reticulate thread reporting a TypeError.
- **Links:** [Repo](https://github.com/tslearn-team/tslearn)
- **Discussion:** [1](https://stackoverflow.com/questions/56478455) · [2](https://stackoverflow.com/questions/58577600) · [3](https://stackoverflow.com/questions/77157476) · [4](https://stackoverflow.com/questions/55662705)
- **Popularity:** 3,197 GitHub stars · licence on record: BSD-2-Clause
- **When to use it, from the project's page** (picked by a model, not rewritten): “Depending on the use case, tslearn supports different tasks: classification, clustering and regression.” [source](https://github.com/tslearn-team/tslearn)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=39344409) · [2](https://news.ycombinator.com/item?id=36434135) · [3](https://news.ycombinator.com/item?id=36433346) · [4](https://github.com/tslearn-team/tslearn/pull/152)

### TSPulse

**neural-model** · by IBM Research · 1M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, apple, mcu · licence: Apache-2.0 · released 2025-06 · active

- **What it does:** A 1M-parameter dual-space (time and frequency) masked-reconstruction model that does classification, anomaly detection, imputation and similarity search, with GPU-free inference.
- **Good at:** One tiny model for four analysis tasks; accepted at ICLR 2026; domain variant Energy-TSPulse exists for smart-meter data.
- **Weak at:** Fixed window lengths; less proven outside IBM's benchmarks.
- **What people say:** Contributors to the granite-tsfm repo have added TSPulse model code, a TSPulse-based anomaly detection pipeline and a time-series search recipe that uses it on the UCR ShapesAll dataset.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-timeseries-tspulse-r1) · [Repo](https://github.com/ibm-granite/granite-tsfm)
- **Family** (as declared on Hugging Face): others here built on it: [Energy-TSPulse](../time-series-tabular-classic-ml/time-series-anomaly-imputation-and-classification.md#energy-tspulse)
- **Discussion:** [1](https://github.com/ibm-granite/granite-tsfm/pull/344)
- **Popularity:** 929 GitHub stars · 39 Hugging Face likes · 97,858 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “TSPulse models are ultra-compact pre-trained models for time-series data, featuring just 1M parameters and supporting GPU-free inference.” “At the architecture level, TSPulse introduces a novel dual-space masked reconstruction strategy that learns jointly from both time and frequency domains —- capturing complementary patterns in a unified embedding space.” [source](https://huggingface.co/ibm-granite/granite-timeseries-tspulse-r1)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Designed for versatility, TSPulse excels across a wide range of tasks including classification, anomaly detection (AD), imputation, and similarity search.” [source](https://huggingface.co/ibm-granite/granite-timeseries-tspulse-r1)
- **Discussions that name it:** [1](https://github.com/ibm-granite/granite-tsfm/issues/118) · [2](https://github.com/ibm-granite/granite-tsfm/pull/353) · [3](https://github.com/ibm-granite/granite-tsfm/pull/367)

### ADTK

**library** · by Arundo · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: MPL-2.0 · released 2019-09 · stale

- **What it does:** Rule-based and unsupervised time-series detectors (threshold, quantile, persist, seasonal, level-shift) that you chain into pipelines.
- **Good at:** Transparent, explainable detectors an operator can tune.
- **Weak at:** No releases since 2024; pandas compatibility may lag.
- **What people say:** Users report a matplotlib style error (seaborn-whitegrid not valid) when running ADTK plots. Others hit a 'Series does not follow any known frequency' error with SeasonalAD after resampling, and ask how to filter the boolean anomaly output.
- **Links:** [Repo](https://github.com/arundo/adtk)
- **Discussion:** [1](https://stackoverflow.com/questions/78019854) · [2](https://stackoverflow.com/questions/62391189) · [3](https://stackoverflow.com/questions/71476726)
- **Popularity:** 1,215 GitHub stars · licence on record: MPL-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=21559543) · [2](https://github.com/arundo/adtk/issues/99) · [3](https://github.com/arundo/adtk/issues/152)

### Merlion

**library** · by Salesforce · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2021-07 · superseded

- **What it does:** A time-series intelligence framework with forecasting and anomaly detection plus a benchmark harness, now archived.
- **Good at:** Reference for how to evaluate detectors on time series.
- **Weak at:** Repository archived in March 2026; no further fixes.
- **Research note (no link, unverified):** Archived status is visible on the repository.
- **Links:** [Repo](https://github.com/salesforce/Merlion)
- **Popularity:** 4,487 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “Merlion is a Python library for time series intelligence.” [source](https://github.com/salesforce/Merlion)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43212358) · [2](https://news.ycombinator.com/item?id=43209309)

### Telemanom (LSTM anomaly detection)

**neural-model** · by NASA JPL / Caltech · small LSTMs params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Caltech research licence (not OSI) · released 2018-06 · stale

- **What it does:** Trains an LSTM per telemetry channel to forecast, then flags dynamically thresholded forecast errors; published with spacecraft data.
- **Good at:** A well-known template for forecast-then-threshold detection.
- **Weak at:** Not updated since January 2025; per-channel training; non-OSI licence.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/khundman/telemanom)
- **Popularity:** 1,209 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Telemanom employs vanilla LSTMs using Keras/Tensorflow to identify anomalies in multivariate sensor data.” [source](https://github.com/khundman/telemanom)

### TODS

**library** · by Texas A&M DATA Lab · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2020-09 · stale

- **What it does:** An automated time-series outlier detection system with a pipeline search over detectors.
- **Good at:** Research reference for automated detector search.
- **Weak at:** No pushes since September 2023.
- **Links:** [Repo](https://github.com/datamllab/tods)
- **Popularity:** 1,665 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “TODS is a full-stack automated machine learning system for outlier detection on multivariate time-series data.” “TODS provides exhaustive modules for building machine learning-based outlier detection systems, including: data processing, time series processing, feature analysis (extraction), detection algorithms, and reinforcement module.” [source](https://github.com/datamllab/tods)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Three common outlier detection scenarios on time-series data can be performed: point-wise detection (time points as outliers), pattern-wise detection (subsequences as outliers), and system-wise detection (sets of time series as outliers), and a wide-range of corresponding algorithms are provided in TODS.” [source](https://github.com/datamllab/tods)
- **Discussions that name it:** [1](https://github.com/datamllab/tods/issues/33) · [2](https://github.com/datamllab/tods/issues/46) · [3](https://github.com/datamllab/tods/issues/48) · [4](https://github.com/datamllab/tods/issues/74) · [5](https://github.com/datamllab/tods/issues/72)

### Twitter AnomalyDetection (S-H-ESD)

**classical-method** · by Twitter · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: GPL-3 (R package) · released 2015 · stale

- **What it does:** Seasonal-decompose the series, then run a generalised ESD outlier test on the residual to flag point and trend anomalies.
- **Good at:** A cheap, explainable seasonal detector that many later systems copy.
- **Weak at:** Unmaintained; assumes stable seasonality.
- **What people say:** The 2015 HN thread asked what ESD stands for and recommended pairing it with Etsy's Skyline; a veteran said you can get far with an ensemble of simple techniques.
- **Discussion:** [1](https://news.ycombinator.com/item?id=8846205)

## Where to watch

- ibm-granite/granite-tsfm (TSPulse)
- TheDatumOrg/TSB-AD
- aeon-toolkit/aeon
- WenjieDu/PyPOTS
- sktime/sktime
- stumpy-dev/stumpy
- paris-noah (Mantis)
- Numenta Anomaly Benchmark discussions
