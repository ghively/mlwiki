# Predictive maintenance and remaining-useful-life estimation

*Family: [Time series, tabular & classic ML](README.md) · 12 entries · maturity: early · researched 2026-12-02*

Uses sensor data from machines to predict failures or estimate how many hours or cycles of life a component has left, so maintenance can be scheduled before it breaks.

**Uses:** turbofan, bearing and battery remaining-life estimation; vibration-based fault classification; anomaly alerts on pumps and motors; survival and reliability analysis of fleets; digital-twin style prognostics

## State of play

There is no single dominant open model. Practitioners combine general tools: survival analysis (lifelines, scikit-survival) and reliability fitting (Weibull), gradient boosting on engineered features, anomaly detection and matrix-profile methods, and neural nets (LSTM, CNN, transformer) trained per asset on benchmarks such as NASA C-MAPSS turbofan data. NASA's ProgPy provides physics-based and data-driven prognostics models with particle-filter-style state estimation and uncertainty propagation. The Hugging Face Hub mostly holds C-MAPSS datasets and tiny one-off tutorial models, with near-zero downloads. Real deployments are limited by data: failures are rare, labels are sparse, and models trained on simulated benchmarks transfer poorly. Models are small and run on CPU or microcontrollers.

## What's still missing

No open pretrained remaining-useful-life model or maintained foundation model for machine degradation exists; open material is limited to simulated benchmark datasets, small tutorial models and general survival or anomaly libraries. For disk drives, open local tools exist only as SMART dashboards with failure-rate thresholds (Scrutiny) and aging pre-trained models frozen around 2021 (Ceph diskprediction_local and its standalone wrapper); no maintained, regularly retrained SMART failure model exists despite Backblaze's quarterly open dataset.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Ceph diskprediction_local module](#ceph-diskprediction_local-module) | library | 0.1 GB | ≤16 GB | cpu | LGPL-2.1 or LGPL-3 (Ceph) | maintained |
| [Deep RUL regressors on C-MAPSS (LSTM, CNN, transformer baselines)](#deep-rul-regressors-on-c-mapss-lstm-cnn-transformer-baselines) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | varies by research repo | active |
| [Gradient boosting and anomaly detection on engineered features](#gradient-boosting-and-anomaly-detection-on-engineered-features) | classical-method | 0.5 GB | ≤16 GB | cpu, mcu | n/a (methods; XGBoost and LightGBM are Apache-2.0, scikit-learn is BSD-3-Clause) | active |
| [lifelines](#lifelines) | library | 0.2 GB | ≤16 GB | cpu | MIT | maintained |
| [NanoEdge AI Studio](#nanoedge-ai-studio) | tool-app | 0.5 GB | ≤16 GB | cpu, mcu | proprietary freeware (free to use per my recollection; terms not verified) | maintained |
| [ProgPy (NASA Prognostics Python Packages)](#progpy-nasa-prognostics-python-packages) | library | 1 GB | ≤16 GB | cpu | NASA Open Source Agreement (NOSA) | active |
| [scikit-survival](#scikit-survival) | library | 0.5 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [Scrutiny](#scrutiny) | tool-app | 0.5 GB | ≤16 GB | cpu | MIT | active |
| [STUMPY (matrix profile)](#stumpy-matrix-profile) | library | 1 GB | ≤16 GB | cpu, nvidia | BSD-3-Clause | active |
| [Weibull and Cox survival models (methods)](#weibull-and-cox-survival-models-methods) | classical-method | 0.1 GB | ≤16 GB | cpu, mcu | n/a (algorithms) | active |
| [disk-health-predictor](#disk-health-predictor) | library | 0.2 GB | ≤16 GB | cpu | MIT | stale |
| [reliability (Python)](#reliability-python) | library | 0.2 GB | ≤16 GB | cpu | LGPL-3.0 | stale |

## Entries

### Ceph diskprediction_local module

**library** · by Ceph project (models by Red Hat AICoE and ProphetStor) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: LGPL-2.1 or LGPL-3 (Ceph) · released unknown · maintained

- **What it does:** Ceph Manager module that runs bundled pre-trained models on six or more days of each disk's SMART data and labels the disk Good, Warning, Bad or Unknown with a predicted life expectancy; the Red Hat models were trained on the Backblaze SMART dataset.
- **Good at:** Fully local, built-in failure prediction for storage clusters; runs daily with no external service.
- **Weak at:** Tied to a Ceph cluster; bundled models cover a fixed list of HDD vendors and have not been retrained in years (recent commits only touch type checking); Ceph docs describe its accuracy as modest.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/ceph/ceph/tree/main/src/pybind/mgr/diskprediction_local) · [Home](https://docs.ceph.com/en/latest/mgr/diskprediction/)

### Deep RUL regressors on C-MAPSS (LSTM, CNN, transformer baselines)

**neural-model** · by research groups · 0.1M to 5M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: varies by research repo · released 2016 · active

- **What it does:** Neural networks that map a window of sensor readings to a remaining-life estimate, trained on NASA turbofan degradation benchmarks. Datasets such as SoyVitou/NASA-C-MAPSS-Turbofan-Engine are on the Hugging Face Hub.
- **Good at:** Learning degradation patterns from run-to-failure data when a lot of it exists.
- **Weak at:** Trained on simulated benchmarks; transfer to real fleets is unproven and labels are scarce.
- **Research note (no link, unverified):** The Hub search found only a single old turbofan RUL predictor with zero downloads and a handful of tutorial predictive-maintenance models, so there is no community consensus model.
- **Links:** [Hugging Face](https://huggingface.co/datasets/SoyVitou/NASA-C-MAPSS-Turbofan-Engine)

### Gradient boosting and anomaly detection on engineered features

**classical-method** · by community · needs about 0.5 GB of memory (estimate) · runs on cpu, mcu · licence: n/a (methods; XGBoost and LightGBM are Apache-2.0, scikit-learn is BSD-3-Clause) · released 2016 · active

- **What it does:** Hand-built features (RMS, kurtosis, spectral bands, rolling statistics) fed to boosted trees or isolation forests to classify faults or flag drift.
- **Good at:** Strong, explainable, tiny models that run on edge gateways.
- **Weak at:** Needs domain-specific feature engineering and labelled faults.
- **Research note (no link, unverified):** On the Hub, the typical predictive-maintenance model is a single-user XGBoost classifier on a public tabular dataset, with tens of downloads.
- **Links:** [Hugging Face](https://huggingface.co/kritikesh28/predictive-maintenance-xgboost)
- **Popularity:** 44 recent downloads · licence on record: mit

### lifelines

**library** · by community (Cameron Davidson-Pilon) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2013 · maintained

- **What it does:** A pure Python survival-analysis library with Kaplan-Meier, Cox regression, Weibull and other parametric models.
- **Good at:** Readable survival and reliability fits with plots and tests.
- **Weak at:** Last push in March 2026 with many open issues; less suited to big data.
- **What people say:** Users have hit failing CoxPH tests on normalized data, and a faster n log n concordance-index implementation was proposed because the original Fortran version scales quadratically. Aalen-Johansen and mixture-cure fitters have also been proposed.
- **Links:** [Repo](https://github.com/CamDavidsonPilon/lifelines)
- **Discussion:** [1](https://github.com/CamDavidsonPilon/lifelines/pull/89)
- **Popularity:** 2,627 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/CamDavidsonPilon/lifelines/pull/450) · [2](https://github.com/CamDavidsonPilon/lifelines/pull/145) · [3](https://github.com/CamDavidsonPilon/lifelines/pull/947) · [4](https://github.com/CamDavidsonPilon/lifelines/pull/57)

### NanoEdge AI Studio

**tool-app** · by STMicroelectronics · tiny (kilobytes) params · needs about 0.5 GB of memory (estimate) · runs on cpu, mcu · licence: proprietary freeware (free to use per my recollection; terms not verified) · released 2019 · maintained

- **What it does:** A desktop tool that searches for and exports a tiny anomaly-detection or classification library for microcontrollers from sensor samples, widely used for vibration-based predictive maintenance demos.
- **Good at:** Getting a working on-device anomaly detector from a few minutes of sensor data without ML expertise.
- **Weak at:** Closed tooling tied to ST ecosystems; hard to audit the generated models.
- **What people say:** One user says NanoEdge AI Studio is used for predictive maintenance and can retrain a small model on the device after deployment, so each machine, such as a particular water pump, gets its own model.
- **Discussion:** [1](https://news.ycombinator.com/item?id=39026247)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=22412951)

### ProgPy (NASA Prognostics Python Packages)

**library** · by NASA Ames Prognostics Center of Excellence · needs about 1 GB of memory (estimate) · runs on cpu · licence: NASA Open Source Agreement (NOSA) · released 2022 · active

- **What it does:** A Python framework combining the prog_models and prog_algs packages to build, simulate and evaluate prognostics models and estimate remaining useful life with state estimators and uncertainty propagation; optional data-driven models.
- **Good at:** Physics-based component models and a clear workflow from state estimation to RUL prediction with uncertainty.
- **Weak at:** Needs a model of the component; a NOSA licence rather than a standard OSI one; smaller community.
- **What people say:** A contributor submitted a PR adding a load-profiles example to the ProgPy simulation workflow.
- **Links:** [Repo](https://github.com/nasa/progpy)
- **Discussion:** [1](https://github.com/nasa/progpy/pull/83)
- **Popularity:** 141 GitHub stars
- **Discussions that name it:** [1](https://github.com/nasa/progpy/pull/178)

### scikit-survival

**library** · by community (Sebastian Polsterl) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2016 · active

- **What it does:** Survival analysis on top of scikit-learn: Cox models, random survival forests, gradient-boosted survival and survival SVMs with censoring-aware metrics.
- **Good at:** Time-to-failure modelling with censored data in a scikit-learn pipeline.
- **Weak at:** GPL licence; not specific to machines.
- **What people say:** Users report that SurvivalTree.predict used too much memory on large inputs and that CoxPH fitting hit a singular-matrix error on a wide, large dataset; they have also asked for polars input and apply/decision_path support.
- **Links:** [Repo](https://github.com/sebp/scikit-survival)
- **Discussion:** [1](https://github.com/sebp/scikit-survival/pull/369) · [2](https://github.com/sebp/scikit-survival/issues/28) · [3](https://github.com/sebp/scikit-survival/pull/592) · [4](https://github.com/sebp/scikit-survival/pull/291)
- **Popularity:** 1,335 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/sebp/scikit-survival/pull/612) · [2](https://github.com/sebp/scikit-survival/pull/500)

### Scrutiny

**tool-app** · by AnalogJ and community · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released 2020 · active

- **What it does:** Self-hosted hard-drive health dashboard built on smartd/smartctl data; it stores SMART history and grades each ATA attribute against buckets of observed annual failure rates (with confidence intervals) rather than only the vendor thresholds, and sends alerts.
- **Good at:** Practical home-lab and small-server drive monitoring with history, temperature tracking and webhook alerts; Docker all-in-one image; per-device attribute overrides added in December 2026.
- **Weak at:** A rule and lookup-table scorer, not a trained predictor of time to failure; README still calls it a work in progress; the code does not name the source of its failure-rate tables. A community fork (Starosdev/scrutiny) adds Backblaze-informed drive profiles and a remaining-life estimate.
- **What people say:** In a Hacker News thread, commenters were split: some replace drives when a short list of Backblaze-highlighted SMART values go abnormal and report no surprise failures, while others said SMART software never warned them before a drive died and that SSD firmware failures give no SMART warning.
- **Links:** [Repo](https://github.com/AnalogJ/scrutiny)
- **Discussion:** [1](https://news.ycombinator.com/item?id=33587988)
- **How it works, from the project's page** (picked by a model, not rewritten): “Scrutiny is a Hard Drive Health Dashboard & Monitoring solution, merging manufacturer provided S.M.A.R.T metrics with real-world failure rates.” [source](https://github.com/AnalogJ/scrutiny)

### STUMPY (matrix profile)

**library** · by community (TD Ameritrade open source) · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-3-Clause · released 2019 · active

- **What it does:** Finds recurring patterns (motifs) and unusual segments (discords) in vibration or sensor series without labels.
- **Good at:** Unsupervised discovery of abnormal operating patterns.
- **Weak at:** Needs a window size; scales with series length.
- **What people say:** A contributor opened a PR adding top-k nearest-neighbour output to the matrix profile function stump.
- **Links:** [Repo](https://github.com/stumpy-dev/stumpy)
- **Discussion:** [1](https://github.com/stumpy-dev/stumpy/pull/595)
- **Popularity:** 4,179 GitHub stars

### Weibull and Cox survival models (methods)

**classical-method** · by community (textbook methods) · needs about 0.1 GB of memory (estimate) · runs on cpu, mcu · licence: n/a (algorithms) · released 1951 · active

- **What it does:** Statistical life models: Weibull describes how hazard changes with age, Cox proportional hazards links covariates such as load to failure risk.
- **Good at:** Fleet-level failure forecasts and warranty analysis from few failures.
- **Weak at:** Coarse for individual machines without sensor features.
- **What people say:** Implementers of Cox models in lifelines have hit fragile behaviour: CoxPH tests failed on normalized data, and Harrell's concordance index was slow until a faster version was proposed.
- **Links:** [Repo](https://github.com/CamDavidsonPilon/lifelines)
- **Discussion:** [1](https://github.com/CamDavidsonPilon/lifelines/pull/89) · [2](https://github.com/CamDavidsonPilon/lifelines/pull/145) · [3](https://github.com/CamDavidsonPilon/lifelines/pull/57)
- **Popularity:** 2,627 GitHub stars · licence on record: MIT

### disk-health-predictor

**library** · by Red Hat AICoE (aicoe-aiops) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2022 · stale

- **What it does:** Python package that wraps the same public ProphetStor and Red Hat pre-trained disk-failure models as standalone classes, taking a drive's SMART data and returning health and time-to-failure estimates outside Ceph.
- **Good at:** The only packaged, ready-to-use open SMART failure model usable without Ceph.
- **Weak at:** No commits since January 2022; pinned to old scikit-learn; installed from GitHub; models are the same aging ones shipped in Ceph.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/aicoe-aiops/disk-health-predictor)
- **How it works, from the project's page** (picked by a model, not rewritten): “A python package that provides ready-to-use machine learning models to predict time-to-failure of a hard disk drive.” “Disk Health Predictor is Python module that packages several pre-trained disk failure prediction models into readily usable Python classes.” “These models take a hard disk drive's SMART data as input, and estimate the disk's health and its time-to-failure based on that.” [source](https://github.com/aicoe-aiops/disk-health-predictor)

### reliability (Python)

**library** · by community (Matthew Reid) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: LGPL-3.0 · released 2019 · stale

- **What it does:** A reliability-engineering toolkit with Weibull and other life-distribution fitting for censored failure data, accelerated life testing and repairable-system models.
- **Good at:** Classic Weibull-style analysis that maintenance engineers know.
- **Weak at:** Last push March 2025.
- **Links:** [Repo](https://github.com/MatthewReid854/reliability)
- **Popularity:** 441 GitHub stars · licence on record: LGPL-3.0
- **Discussions that name it:** [1](https://github.com/MatthewReid854/reliability/issues/37) · [2](https://github.com/MatthewReid854/reliability/issues/8) · [3](https://github.com/MatthewReid854/reliability/pull/19) · [4](https://github.com/MatthewReid854/reliability/issues/21)

## Where to watch

- nasa/progpy and the PHM Society
- Hugging Face C-MAPSS datasets
- STUMPY
- r/MachineLearning and r/PLC for industrial use
- Annual PHM conference
- Backblaze Drive Stats open dataset (quarterly SMART snapshots, latest Q2 2026)
- AnalogJ/scrutiny and the Starosdev/scrutiny fork
- Ceph diskprediction_local module
