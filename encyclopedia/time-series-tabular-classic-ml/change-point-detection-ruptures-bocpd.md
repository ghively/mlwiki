# Change-point detection (ruptures, BOCPD)

*Family: [Time series, tabular & classic ML](README.md) · 13 entries · maturity: mature · researched 2026-12-02*

Finds the points in a series where its statistical behaviour shifts (mean, variance, trend or pattern), either offline over a whole series or online as data arrives.

**Uses:** monitoring KPIs for sudden shifts; segmenting sensor or activity recordings; detecting drift in production models; regime detection in finance and climate data; log and incident analysis

## State of play

ruptures is the standard Python library for offline detection (PELT, binary segmentation, window and dynamic programming with many cost functions), though it needs penalty and cost choices from the user and has no online mode; its tracker shows 23 open issues, requests for Python 3.14 support and documentation gaps. Bayesian online change-point detection (BOCPD) has mostly small research or hobby implementations; bayesian_changepoint_detection is slow-moving. R has the changepoint and Rbeast packages. ClaSPy and the aeon toolkit offer time-series segmentation, and the Turing Change Point benchmark repository compares many methods. Streaming drift detectors (ADWIN, Page-Hinkley) in River serve the online case. Deep change-point detectors exist in papers but rarely reach production. Everything is lightweight.

## What's still missing

No maintained, general-purpose online multivariate change-point library with uncertainty estimates exists; BOCPD implementations are small research repos.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [aeon (segmentation module)](#aeon-segmentation-module) | library | 1 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [bayesian_changepoint_detection (BOCPD)](#bayesian_changepoint_detection-bocpd) | library | 0.2 GB | ≤16 GB | cpu | MIT | maintained |
| [changepoint (R package)](#changepoint-r-package) | library | 0.2 GB | ≤16 GB | cpu | GPL (see CRAN; GitHub shows none) | maintained |
| [ClaSPy](#claspy) | library | 0.5 GB | ≤16 GB | cpu | BSD-3-Clause | maintained |
| [CUSUM and EWMA control charts (methods)](#cusum-and-ewma-control-charts-methods) | classical-method | 0.1 GB | ≤16 GB | cpu, mcu | n/a (algorithms) | active |
| [Kats (change-point detectors)](#kats-change-point-detectors) | library | 1 GB | ≤16 GB | cpu | MIT | maintained |
| [PELT and Binary Segmentation (methods)](#pelt-and-binary-segmentation-methods) | classical-method | 0.1 GB | ≤16 GB | cpu, mcu | n/a (algorithms) | active |
| [Rbeast (BEAST)](#rbeast-beast) | library | 0.5 GB | ≤16 GB | cpu | see repo (GitHub shows none) | maintained |
| [River drift detectors (ADWIN, DDM, Page-Hinkley)](#river-drift-detectors-adwin-ddm-page-hinkley) | library | 0.1 GB | ≤16 GB | cpu, mcu | BSD-3-Clause | active |
| [ruptures](#ruptures) | library | 0.2 GB | ≤16 GB | cpu | BSD-2-Clause | maintained |
| [STUMPY (FLUSS segmentation)](#stumpy-fluss-segmentation) | library | 1 GB | ≤16 GB | cpu, nvidia | BSD-3-Clause | active |
| [Turing Change Point Detection Benchmark (TCPDBench)](#turing-change-point-detection-benchmark-tcpdbench) | library | 1 GB | ≤16 GB | cpu | MIT | maintained |
| [Deep change-point detectors (TIRE and KL-CPD)](#deep-change-point-detectors-tire-and-kl-cpd) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | varies by research repo | stale |

## Entries

### aeon (segmentation module)

**library** · by community (aeon-toolkit) · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2022 · active

- **What it does:** A time-series machine learning toolkit whose segmentation and anomaly modules include ClaSP-style detectors, and which wraps ruptures in its tests and CI.
- **Good at:** Using change-point detection alongside classification and clustering in one toolkit.
- **Weak at:** Segmentation coverage is smaller than the toolkit's classification coverage.
- **What people say:** ruptures' tracker has an issue about installing ruptures on aeon's CI (#351), showing the two projects are coupled.
- **Links:** [Repo](https://github.com/aeon-toolkit/aeon)
- **Discussion:** [1](https://github.com/deepcharles/ruptures/issues/351)
- **Popularity:** 1,486 GitHub stars · licence on record: BSD-3-Clause

### bayesian_changepoint_detection (BOCPD)

**library** · by community (Johannes Kulick) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2014 · maintained

- **What it does:** A Python implementation of Bayesian online change-point detection (Adams and MacKay) with online and offline variants.
- **Good at:** A probability of a change at every step with uncertainty.
- **Weak at:** Scales quadratically with run length unless pruned; needs a conjugate observation model.
- **What people say:** Its appeal is a probability for each possible change and easier extension to high-dimensional data. Pull requests sped up the online and offline detectors, with offline runs on long series dropping from minutes to seconds.
- **Links:** [Repo](https://github.com/hildensia/bayesian_changepoint_detection)
- **Discussion:** [1](https://news.ycombinator.com/item?id=36417890) · [2](https://github.com/hildensia/bayesian_changepoint_detection/pull/50) · [3](https://github.com/hildensia/bayesian_changepoint_detection/pull/114)
- **Popularity:** 787 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/hildensia/bayesian_changepoint_detection/issues/11) · [2](https://github.com/hildensia/bayesian_changepoint_detection/issues/2)

### changepoint (R package)

**library** · by community (Rebecca Killick and Idris Eckley) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: GPL (see CRAN; GitHub shows none) · released 2016 · maintained

- **What it does:** The standard R package for detecting changes in mean and variance with PELT, binary segmentation and segment neighbourhood.
- **Good at:** Reliable fast PELT; widely cited in statistics.
- **Weak at:** Mean/variance shifts only; limited to univariate series.
- **What people say:** A GitHub issue reports that cpt.mean with the CUSUM method always emits a warning, whatever the parameters.
- **Links:** [Repo](https://github.com/rkillick/changepoint)
- **Discussion:** [1](https://github.com/rkillick/changepoint/issues/15)
- **Popularity:** 142 GitHub stars
- **Discussions that name it:** [1](https://github.com/rkillick/changepoint/pull/29) · [2](https://github.com/rkillick/changepoint/issues/12) · [3](https://github.com/rkillick/changepoint/issues/77) · [4](https://github.com/rkillick/changepoint/issues/47)

### ClaSPy

**library** · by community (Arik Ermshaus, Patrick Schaefer, Ulf Leser) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2023 · maintained

- **What it does:** Time-series segmentation by classification score (ClaSP), which finds changes in shape or pattern rather than only mean or variance.
- **Good at:** Segmenting recordings with repeating patterns such as activity or ECG.
- **Weak at:** Heavier than classic cost-based methods; needs window size choice.
- **What people say:** The on-topic complaint is installation: pip cannot find any claspy distribution to install.
- **Links:** [Repo](https://github.com/ermshaua/claspy)
- **Discussion:** [1](https://github.com/ermshaua/claspy/issues/2)
- **Popularity:** 148 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/ermshaua/claspy/issues/13) · [2](https://github.com/ermshaua/claspy/issues/12) · [3](https://github.com/ermshaua/claspy/issues/9) · [4](https://github.com/ermshaua/claspy/issues/1)

### CUSUM and EWMA control charts (methods)

**classical-method** · by community (Page 1954; industrial statistics) · needs about 0.1 GB of memory (estimate) · runs on cpu, mcu · licence: n/a (algorithms) · released 1954 · active

- **What it does:** Running sums or smoothed averages that alarm when a stream shifts beyond a tolerance, used in quality control and sensors.
- **Good at:** Tiny, transparent online detectors for a known baseline.
- **Weak at:** Need a stable baseline and tuned thresholds.
- **Research note (no link, unverified):** Not sampled in this sweep.
- **Links:** [Repo](https://github.com/facebookresearch/Kats)
- **Popularity:** 6,519 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/facebookresearch/Kats/issues/308) · [2](https://github.com/facebookresearch/Kats/issues/137) · [3](https://github.com/facebookresearch/Kats/issues/108) · [4](https://github.com/facebookresearch/Kats/issues/325) · [5](https://github.com/facebookresearch/Kats/issues/270)

### Kats (change-point detectors)

**library** · by Meta (Facebook Research) · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2021 · maintained

- **What it does:** A time-series toolkit that includes CUSUM and Bayesian online change-point detectors, outlier detection and forecasting.
- **Good at:** Using proven detectors from Meta's internal toolchain.
- **Weak at:** Dependency pins make installation hard on recent Python.
- **What people say:** Installation is the main complaint: pip install kats fails on Windows 10 and in Docker builds, and a numpy build error appears in a clean install. Some users also hit an ImportError on the outlier detector import.
- **Links:** [Repo](https://github.com/facebookresearch/Kats)
- **Discussion:** [1](https://github.com/facebookresearch/Kats/issues/308)
- **Popularity:** 6,519 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/facebookresearch/Kats/issues/137) · [2](https://github.com/facebookresearch/Kats/issues/108) · [3](https://github.com/facebookresearch/Kats/issues/325)

### PELT and Binary Segmentation (methods)

**classical-method** · by community (Killick, Fearnhead and Eckley 2012; Scott and Knott 1974) · needs about 0.1 GB of memory (estimate) · runs on cpu, mcu · licence: n/a (algorithms) · released 2012 · active

- **What it does:** PELT finds the exact optimal set of change points under a penalty in near-linear time; binary segmentation greedily splits the series, faster but approximate.
- **Good at:** Fast offline detection on long series with a clear cost.
- **Weak at:** The penalty value drives the answer; no uncertainty estimate.
- **What people say:** ruptures users keep asking how to choose the penalty (#275) and how pruning works (#306).
- **Links:** [Repo](https://github.com/deepcharles/ruptures)
- **Discussion:** [1](https://github.com/deepcharles/ruptures/issues/275) · [2](https://github.com/deepcharles/ruptures/issues/306)
- **Popularity:** 2,128 GitHub stars · licence on record: BSD-2-Clause
- **Discussions that name it:** [1](https://github.com/deepcharles/ruptures/pull/222) · [2](https://github.com/deepcharles/ruptures/pull/100) · [3](https://github.com/deepcharles/ruptures/pull/240) · [4](https://github.com/deepcharles/ruptures/pull/248) · [5](https://github.com/deepcharles/ruptures/pull/198)

### Rbeast (BEAST)

**library** · by community (Kaiguang Zhao) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: see repo (GitHub shows none) · released 2019 · maintained

- **What it does:** Bayesian change-point detection and decomposition into trend, season and outliers for R, Python and MATLAB, with probabilities for every change.
- **Good at:** Satellite and ecological time series with seasonality and trend breaks.
- **Weak at:** Slower than PELT; model assumptions to understand.
- **What people say:** One issue reports that Rbeast crashes MATLAB on Linux.
- **Links:** [Repo](https://github.com/zhaokg/Rbeast)
- **Discussion:** [1](https://github.com/zhaokg/Rbeast/issues/13)
- **Popularity:** 379 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “BEAST — the Bayesian Estimator of Abrupt change, Seasonality, and Trend — is a fast Bayesian model-averaging algorithm for decomposing time series and other one-dimensional sequential data into abrupt-change, trend, and seasonal/periodic components.” “BEAST is designed to detect abrupt changes, cyclic or seasonal variations, and nonlinear trends in time-series observations.” [source](https://github.com/zhaokg/Rbeast)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Example applications include identifying ecological regime shifts, mapping forest disturbance and land degradation from satellite imagery, detecting market trends, identifying anomalies and extreme events in climate data, and studying system dynamics in biological data.” [source](https://github.com/zhaokg/Rbeast)
- **Discussions that name it:** [1](https://github.com/zhaokg/Rbeast/issues/18) · [2](https://github.com/zhaokg/Rbeast/issues/11) · [3](https://github.com/zhaokg/Rbeast/issues/32) · [4](https://github.com/zhaokg/Rbeast/issues/31)

### River drift detectors (ADWIN, DDM, Page-Hinkley)

**library** · by community (River) · needs about 0.1 GB of memory (estimate) · runs on cpu, mcu · licence: BSD-3-Clause · released 2019 · active

- **What it does:** One-pass detectors that flag a change in the mean of a stream (often a model's error rate) as each value arrives.
- **Good at:** Online change detection with constant memory.
- **Weak at:** Univariate; sensitive to thresholds.
- **What people say:** River maintainers have opened a 'drift module roadmap' issue to broaden detector coverage and build an evaluation harness.
- **Links:** [Repo](https://github.com/online-ml/river)
- **Discussion:** [1](https://github.com/online-ml/river/issues/1914)
- **Popularity:** 6,164 GitHub stars · licence on record: BSD-3-Clause

### ruptures

**library** · by community (Charles Truong, ENS Paris-Saclay) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: BSD-2-Clause · released 2018 · maintained

- **What it does:** Offline change-point detection with PELT, binary segmentation, bottom-up, window sliding and dynamic programming, over cost functions such as L2, RBF, linear and auto-regressive.
- **Good at:** A clean, benchmarked set of classic segmentation algorithms with plots and metrics.
- **Weak at:** No online mode; results depend on cost and penalty choice; users hit misses on spikes and speed limits on large series.
- **What people say:** Open issues ask for advice on penalties and costs, report missed spikes (#331), slow Binseg (#245), and a request to test it in a real-time structural-break competition (#378).
- **Links:** [Repo](https://github.com/deepcharles/ruptures)
- **Discussion:** [1](https://github.com/deepcharles/ruptures/issues/245) · [2](https://github.com/deepcharles/ruptures/issues/331) · [3](https://github.com/deepcharles/ruptures/issues/378)
- **Popularity:** 2,128 GitHub stars · licence on record: BSD-2-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “This package provides methods for the analysis and segmentation of non-stationary signals.” [source](https://github.com/deepcharles/ruptures)
- **Discussions that name it:** [1](https://github.com/deepcharles/ruptures/pull/222) · [2](https://github.com/deepcharles/ruptures/pull/100) · [3](https://github.com/deepcharles/ruptures/pull/240) · [4](https://github.com/deepcharles/ruptures/pull/248) · [5](https://github.com/deepcharles/ruptures/pull/198)

### STUMPY (FLUSS segmentation)

**library** · by community (TD Ameritrade open source) · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-3-Clause · released 2019 · active

- **What it does:** Matrix-profile library whose FLUSS and FLOSS algorithms find regime changes by looking for where nearest-neighbour patterns stop crossing.
- **Good at:** Shape-based regime changes without choosing a cost function; streaming variant exists.
- **Weak at:** Need a window size; compute grows with series length.
- **What people say:** A work-in-progress STUMPY pull request adds top-k nearest-neighbour outputs to its matrix profile functions.
- **Links:** [Repo](https://github.com/stumpy-dev/stumpy)
- **Discussion:** [1](https://github.com/stumpy-dev/stumpy/pull/595)
- **Popularity:** 4,179 GitHub stars

### Turing Change Point Detection Benchmark (TCPDBench)

**library** · by Alan Turing Institute · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2020 · maintained

- **What it does:** A benchmark harness and annotated dataset for comparing change-point detectors written in Python and R.
- **Good at:** Seeing how many methods behave on the same annotated real series.
- **Weak at:** Benchmark code, not a production library.
- **What people say:** Custom-dataset runs hit problems: the prophet method was skipped by the abed runner, a BOCPDMS run failed on array broadcasting, and Docker builds broke on pip and freetype. A Python library wrapper has been requested.
- **Links:** [Repo](https://github.com/alan-turing-institute/TCPDBench)
- **Discussion:** [1](https://github.com/alan-turing-institute/TCPDBench/issues/10) · [2](https://github.com/alan-turing-institute/TCPDBench/issues/8) · [3](https://github.com/alan-turing-institute/TCPDBench/issues/2) · [4](https://github.com/alan-turing-institute/TCPDBench/pull/5) · [5](https://github.com/alan-turing-institute/TCPDBench/issues/3)
- **Popularity:** 148 GitHub stars · licence on record: MIT

### Deep change-point detectors (TIRE and KL-CPD)

**neural-model** · by research groups · about 1M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: varies by research repo · released 2019 · stale

- **What it does:** Neural approaches that learn representations or discrepancy scores for change detection, such as autoencoder embeddings (TIRE) or kernel two-sample tests (KL-CPD).
- **Good at:** Multivariate or high-dimensional streams where classic costs fail.
- **Weak at:** Mostly paper code; rarely beats simple methods on standard benchmarks.
- **Research note (no link, unverified):** Not sampled in this sweep.
- **Links:** [Repo](https://github.com/alan-turing-institute/TCPDBench)
- **Popularity:** 148 GitHub stars · licence on record: MIT

## Where to watch

- deepcharles/ruptures
- alan-turing-institute/TCPDBench
- aeon-toolkit
- r/statistics
- r/datascience
