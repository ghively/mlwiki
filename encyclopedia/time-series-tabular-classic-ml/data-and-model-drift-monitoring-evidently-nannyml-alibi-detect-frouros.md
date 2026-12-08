# Data and model drift monitoring (Evidently, NannyML, alibi-detect, frouros)

*Family: [Time series, tabular & classic ML](README.md) · 9 entries · maturity: moving-fast · researched 2026-12-02*

Checks whether the data a deployed model sees today has shifted from what it was trained on, and estimates whether its performance is slipping even when true labels have not arrived yet.

**Uses:** Daily drift reports on a deployed model's input features; Estimating accuracy without labels (delayed ground truth); Alerts when a data feed changes format or distribution; Outlier and novelty detection on tabular, image or text embeddings; Streaming change detection in online learners

## State of play

Drift monitoring is mostly statistical tests (Kolmogorov-Smirnov, chi-squared, population stability index, MMD) wrapped in reports and dashboards, so it runs on CPU in a few hundred MB. Evidently is the most widely used and now also covers LLM evaluation; NannyML is distinctive for estimating performance without labels. alibi-detect offers broader detectors, including deep-embedding ones, but changed to a Business Source licence. Frouros is a research-flavoured library with streaming and batch detectors. Several former leaders have gone quiet: whylogs and NannyML have had no release since 2025 or earlier, and TorchDrift and Menelaus are stale. Open problems are false alarms from multi-feature tests, deciding whether drift actually matters, and consistent evaluation of detectors.

## What's still missing

No open pretrained drift models; fragmented tooling with several abandoned projects and licence changes (alibi-detect, Deepchecks). A maintained, permissive, embedding-aware detector library is missing.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [alibi-detect](#alibi-detect) | library | 2 GB | ≤16 GB | cpu, nvidia | Business Source License 1.1 (not open source; production use needs a Seldon licence except for non-profit educational use; converts to Apache-2.0 four years after each release) | maintained |
| [Evidently](#evidently) | library | 1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Frouros](#frouros) | library | 1 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [NannyML](#nannyml) | library | 2 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [River (drift detectors)](#river-drift-detectors) | library | 1 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [Deepchecks](#deepchecks) | library | 2 GB | ≤16 GB | cpu, nvidia | AGPL-3.0 (per its file headers and issue discussion; commercial licence offered separately) | stale |
| [Menelaus](#menelaus) | library | 1 GB | ≤16 GB | cpu | Apache-2.0 | stale |
| [TorchDrift](#torchdrift) | library | 2 GB | ≤16 GB | cpu, nvidia | unclear (GitHub reports no recognised licence; check the repo) | stale |
| [whylogs](#whylogs) | library | 1 GB | ≤16 GB | cpu | Apache-2.0 | stale |

## Entries

### alibi-detect

**library** · by Seldon · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Business Source License 1.1 (not open source; production use needs a Seldon licence except for non-profit educational use; converts to Apache-2.0 four years after each release) · released 2019-11 · maintained

- **What it does:** Algorithms for outlier, adversarial and drift detection on tables, images, text and time series, including MMD and learned-kernel detectors, with TensorFlow and PyTorch backends.
- **Good at:** The widest range of detectors, including deep and embedding-based ones.
- **Weak at:** The licence moved to Business Source, which blocks free commercial production use; GPU memory trouble reported on its example notebooks.
- **What people say:** An open issue reports a PyTorch out-of-memory error on a 10 GB RTX 3080 running the CIFAR-10 MMD example that worked in TensorFlow. Another shows a dtype error in the Wine Quality interpretable-drift example.
- **Links:** [Repo](https://github.com/SeldonIO/alibi-detect) · [Home](https://pypi.org/project/alibi-detect/)
- **Discussion:** [1](https://github.com/SeldonIO/alibi-detect/issues/432) · [2](https://github.com/SeldonIO/alibi-detect/issues/411)
- **Popularity:** 2,555 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Alibi Detect is a source-available Python library focused on outlier, adversarial and drift detection.” [source](https://github.com/SeldonIO/alibi-detect)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=29793095) · [2](https://github.com/SeldonIO/alibi-detect/pull/677) · [3](https://github.com/SeldonIO/alibi-detect/pull/469) · [4](https://github.com/SeldonIO/alibi-detect/pull/656)

### Evidently

**library** · by Evidently AI · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2020-11 · active

- **What it does:** Open-source library that generates drift, data-quality and model-performance reports and test suites, and now also LLM evaluation metrics, with a self-hostable dashboard.
- **Good at:** The most polished reports and monitoring dashboards; many drift tests with sensible defaults; easy to self-host.
- **Weak at:** API has changed between versions, so older tutorials may not match; large HTML reports on big data.
- **What people say:** Old issues show users hitting errors with classification presets and complaining that exported HTML reports were too large, both from earlier versions. Maintainers have been actively refactoring since.
- **Links:** [Repo](https://github.com/evidentlyai/evidently) · [Home](https://pypi.org/project/evidently/)
- **Discussion:** [1](https://github.com/evidentlyai/evidently/issues/701) · [2](https://github.com/evidentlyai/evidently/issues/15)
- **Popularity:** 8,094 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “An open-source framework to evaluate, test and monitor ML and LLM-powered systems.” “Evidently is an open-source Python library to evaluate, test, and monitor ML and LLM systems—from experiments to production.” [source](https://github.com/evidentlyai/evidently)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Best for regression testing, CI/CD checks, or data validation.” [source](https://github.com/evidentlyai/evidently)

### Frouros

**library** · by IFCA (Spanish National Research Council and University of Cantabria) · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2022-08 · active

- **What it does:** A library of concept-drift and data-drift detectors, both batch and streaming (KS, MMD, DDM, ADWIN-style), with scikit-learn friendly callbacks.
- **Good at:** Many documented detectors under a permissive licence; fits streaming use.
- **Weak at:** Smaller user base; latest PyPI release was October 2024 although the repo is active.
- **What people say:** Issues are bug reports from careful users (an incremental KS test failing, a histogram intersection distance returned as 1 minus the value), which were fixed.
- **Links:** [Repo](https://github.com/IFCA-Advanced-Computing/frouros) · [Paper](https://arxiv.org/abs/2208.06868) · [Home](https://pypi.org/project/frouros/)
- **Discussion:** [1](https://github.com/IFCA-Advanced-Computing/frouros/issues/297) · [2](https://github.com/IFCA-Advanced-Computing/frouros/issues/156)
- **Popularity:** 262 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “Frouros is a Python library for drift detection in machine learning systems that provides a combination of classical and more recent algorithms for both concept and data drift detection.” [source](https://github.com/IFCA-Advanced-Computing/frouros)

### NannyML

**library** · by NannyML · needs about 2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2022-04 · maintained

- **What it does:** Estimates model performance without ground truth (CBPE for classification, DLE for regression), plus univariate and multivariate drift detection, and links drift to expected impact.
- **Good at:** The label-free performance estimate, which answers 'does this drift matter?' better than plain drift scores.
- **Weak at:** Slow releases (the last in July 2025); dependency upgrades such as Pydantic 2 and plotting libraries have lagged.
- **What people say:** Issues are mostly dependency housekeeping: a request for Pydantic 2 support and a move to a newer plotting stack and the uv tool.
- **Links:** [Repo](https://github.com/NannyML/nannyml) · [Home](https://pypi.org/project/nannyml/)
- **Discussion:** [1](https://github.com/NannyML/nannyml/issues/331) · [2](https://github.com/NannyML/nannyml/issues/450)
- **Popularity:** 2,163 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “NannyML is an open-source python library that allows you to estimate post-deployment model performance (without access to targets), detect data drift, and intelligently link data drift alerts back to changes in model performance.” [source](https://github.com/NannyML/nannyml)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=31386279) · [2](https://github.com/NannyML/nannyml/pull/433)

### River (drift detectors)

**library** · by River community (merger of creme and scikit-multiflow) · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2021-04 · active

- **What it does:** An online machine-learning library that includes streaming drift detectors such as ADWIN, Page-Hinkley and DDM alongside incremental models.
- **Good at:** Per-record streaming detection with tiny memory; models learn on the fly.
- **Weak at:** Not a reporting tool: no dashboards or reports.
- **Links:** [Repo](https://github.com/online-ml/river) · [Home](https://pypi.org/project/river/)
- **Popularity:** 6,164 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/online-ml/river/pull/362) · [2](https://github.com/online-ml/river/pull/895)

### Deepchecks

**library** · by Deepchecks · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: AGPL-3.0 (per its file headers and issue discussion; commercial licence offered separately) · released 2021-10 · stale

- **What it does:** Test suites for data and models (integrity, train-test validation, drift) for tables, vision and text.
- **Good at:** Ready-made test suites with HTML reports that fit continuous validation.
- **Weak at:** Last release December 2024; AGPL can be a blocker for closed software; the packaging metadata once mislabeled it as BSD.
- **What people say:** An issue points out that PyPI metadata wrongly said BSD even though the repo is AGPL, a point worth checking before embedding it.
- **Links:** [Repo](https://github.com/deepchecks/deepchecks) · [Home](https://pypi.org/project/deepchecks/)
- **Discussion:** [1](https://github.com/deepchecks/deepchecks/issues/532)
- **Popularity:** 4,070 GitHub stars
- **When to use it, from the project's page** (picked by a model, not rewritten): “Tracking and validating your deployed models behavior when in production (open source & managed offering).” [source](https://github.com/deepchecks/deepchecks)
- **Discussions that name it:** [1](https://github.com/deepchecks/deepchecks/pull/1907)

### Menelaus

**library** · by MITRE · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2022-06 · stale

- **What it does:** Online and batch concept-drift and data-drift detectors with a unified interface.
- **Good at:** Clean detector API and a range of classic algorithms.
- **Weak at:** Last PyPI release December 2022; last push December 2023.
- **Links:** [Repo](https://github.com/mitre/menelaus) · [Home](https://pypi.org/project/menelaus/)
- **Popularity:** 67 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Menelaus implements drift detectors for both streaming and batch data.” [source](https://github.com/mitre/menelaus)
- **Discussions that name it:** [1](https://github.com/mitre/menelaus/pull/60) · [2](https://github.com/mitre/menelaus/pull/113)

### TorchDrift

**library** · by community · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: unclear (GitHub reports no recognised licence; check the repo) · released 2021-02 · stale

- **What it does:** Drift detection for PyTorch models using MMD tests on feature embeddings, with a clear tutorial.
- **Good at:** Embedding-level drift for image and other PyTorch models with a simple API.
- **Weak at:** No release since March 2021 and no push since August 2022.
- **Links:** [Repo](https://github.com/TorchDrift/TorchDrift) · [Home](https://pypi.org/project/torchdrift/)
- **Popularity:** 328 GitHub stars
- **Discussions that name it:** [1](https://github.com/TorchDrift/TorchDrift/issues/2) · [2](https://github.com/TorchDrift/TorchDrift/issues/10) · [3](https://github.com/TorchDrift/TorchDrift/issues/17)

### whylogs

**library** · by WhyLabs · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2020-09 · stale

- **What it does:** Creates small statistical profiles of datasets (sketches) that can be compared over time to spot drift, without keeping the raw data.
- **Good at:** Lightweight, privacy-friendly summaries that scale to streaming and big data.
- **Weak at:** Last release December 2024 and last push January 2025, so treat as unmaintained.
- **What people say:** Open issues are mostly platform bugs (Windows) and CI warnings; no active maintainer discussion in the threads read.
- **Links:** [Repo](https://github.com/whylabs/whylogs) · [Home](https://pypi.org/project/whylogs/)
- **Discussion:** [1](https://github.com/whylabs/whylogs/issues/1304)
- **Popularity:** 2,838 GitHub stars · licence on record: Apache-2.0

## Where to watch

- github.com/evidentlyai/evidently
- github.com/IFCA-Advanced-Computing/frouros
- r/mlops
- r/MachineLearning
- MLOps Community Slack
