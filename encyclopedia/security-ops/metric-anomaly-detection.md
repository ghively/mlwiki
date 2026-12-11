# Metric anomaly detection

*Family: [Security & ops](README.md) · 24 entries · maturity: mature · researched 2026-12-02*

Notices when a server or application metric (CPU, request rate, latency, queue depth) behaves unlike its usual pattern, without hand-set thresholds.

**Uses:** Ops alerting on Prometheus, Graphite, InfluxDB or VictoriaMetrics data; Spotting stuck jobs and traffic drops; Detecting subtle shape changes in sensor or telemetry streams; Per-metric baselines for thousands of series on one box

## State of play

For plain server metrics the working tools are statistical: PromQL recording rules that build mean-and-deviation or median-and-MAD bands (Grafana's promql-anomaly-detection), Netdata's on-agent k-means models (18 per metric, about 18 KB of RAM per metric by its docs), random cut forest in OpenSearch, and older ensembles such as Skyline. Python libraries cover the rest: PyOD (60+ detectors), ADTK, STUMPY matrix profiles, River for streaming, TSB-AD as a benchmark harness. The newer story is small pretrained time-series models: IBM's TSPulse (about 1M parameters, CPU-friendly, specialised for anomaly detection and similarity search), MOMENT (a general model with an anomaly head) and forecasting models such as Datadog's Toto 2.0 (4M to 2.5B parameters, trained for observability data) and Chronos-Bolt, whose forecast error can flag anomalies. Several big names are now stale or archived (Merlion, Twitter's AnomalyDetection, Etsy Skyline, the Prometheus anomaly detector from Red Hat), and VictoriaMetrics' vmanomaly needs an enterprise licence. Open problems are seasonality that shifts, deploy-induced level changes, and sparse or zero-heavy series.

## What's still missing

No small model that handles sparse, zero-heavy counters and level shifts after deploys without per-metric tuning; most detectors assume smooth, dense, seasonal series.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Chronos and Chronos-Bolt](#chronos-and-chronos-bolt) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Datadog Toto 2.0 (4M-2.5B)](#datadog-toto-20-4m-25b) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [grafana/augurs](#grafanaaugurs) | library | 0.1 GB | ≤16 GB | cpu, browser | Apache-2.0 or MIT | active |
| [grafana/promql-anomaly-detection](#grafanapromql-anomaly-detection) | classical-method | <1 MB | ≤16 GB | cpu | Apache-2.0 | active |
| [IBM Granite TSPulse r1](#ibm-granite-tspulse-r1) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Kats](#kats) | library | 1 GB | ≤16 GB | cpu | MIT | maintained |
| [MOMENT](#moment) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [Netdata ML anomaly detection](#netdata-ml-anomaly-detection) | tool-app | 0.2 GB | ≤16 GB | cpu | GPL-3.0 (Netdata agent) | active |
| [OpenSearch anomaly detection / Random Cut Forest](#opensearch-anomaly-detection--random-cut-forest) | classical-method | ? | ? | cpu | Apache-2.0 | active |
| [PyOD](#pyod) | library | 0.5 GB | ≤16 GB | cpu, nvidia | BSD-2-Clause | active |
| [River (online anomaly detectors)](#river-online-anomaly-detectors) | library | 0.1 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [Robust statistical bands (rolling median/MAD, EWMA, STL residuals)](#robust-statistical-bands-rolling-medianmad-ewma-stl-residuals) | classical-method | <1 MB | ≤16 GB | cpu | n/a (method) | active |
| [scikit-learn IsolationForest, LocalOutlierFactor and OneClassSVM](#scikit-learn-isolationforest-localoutlierfactor-and-oneclasssvm) | classical-method | 0.2 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [Skyline (earthgecko)](#skyline-earthgecko) | tool-app | ? | ? | cpu | licence file present, not identified by GitHub | active |
| [STUMPY (matrix profile)](#stumpy-matrix-profile) | library | 0.5 GB | ≤16 GB | cpu, nvidia | BSD-3-Clause | active |
| [TSB-AD (benchmark and detector collection)](#tsb-ad-benchmark-and-detector-collection) | library | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 (datasets carry their own licences) | active |
| [VictoriaMetrics vmanomaly](#victoriametrics-vmanomaly) | tool-app | ? | ? | cpu | Enterprise licence required (works with open-source and enterprise VictoriaMetrics) | active |
| [ADTK (Anomaly Detection Toolkit)](#adtk-anomaly-detection-toolkit) | library | 0.2 GB | ≤16 GB | cpu | MPL-2.0 | stale |
| [Luminol](#luminol) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | stale |
| [Merlion](#merlion) | library | 1 GB | ≤16 GB | cpu | BSD-3-Clause | superseded |
| [Numenta HTM and NAB](#numenta-htm-and-nab) | classical-method | 0.2 GB | ≤16 GB | cpu | MIT (NAB benchmark) | stale |
| [Research deep detectors (Donut, OmniAnomaly, TranAD, Anomaly Transformer, DCdetector)](#research-deep-detectors-donut-omnianomaly-tranad-anomaly-transformer-dcdetector) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | MIT or BSD-3 for most; Donut and DCdetector declare none | stale |
| [Telemanom](#telemanom) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | NASA licence file (not an SPDX licence) | stale |
| [Twitter AnomalyDetection and Prometheus Anomaly Detector (archived)](#twitter-anomalydetection-and-prometheus-anomaly-detector-archived) | classical-method | 0.2 GB | ≤16 GB | cpu | GPL-3.0 | superseded |

## Entries

### Chronos and Chronos-Bolt

**neural-model** · by Amazon · Bolt tiny to base and T5 tiny to large (Bolt small is 47.7M) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024 · active

- **What it does:** Pretrained probabilistic forecasting models; for metrics you flag points that fall outside the predicted interval, so anomaly detection is a use rather than a built-in feature.
- **Good at:** Strong zero-shot forecasts with very small variants; Chronos-2 is the latest generation on the Hub.
- **Weak at:** Forecast-based flagging needs your own thresholding; not trained for sparse or zero-heavy infrastructure counters.
- **What people say:** Users ask whether fine-tuning instructions will be released, and one called the project really cool and fun to test. Chronos Base gives different forecasts when series are predicted one at a time versus in a batch, a problem seen less with Chronos-Bolt.
- **Links:** [Hugging Face](https://huggingface.co/amazon/chronos-bolt-small) · [Repo](https://github.com/amazon-science/chronos-forecasting) · [Paper](https://arxiv.org/abs/2403.07815)
- **Family** (as declared on Hugging Face): superseded by [Chronos-2](../ecosystems-hubs-catalogs/hugging-face-hub.md#chronos-2)
- **Discussion:** [1](https://github.com/amazon-science/chronos-forecasting/issues/12) · [2](https://github.com/amazon-science/chronos-forecasting/issues/262)
- **Popularity:** 6,392 GitHub stars · 27 Hugging Face likes · 1,278,811 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Chronos-Bolt is a family of pretrained time series forecasting models which can be used for zero-shot forecasting.” [source](https://huggingface.co/amazon/chronos-bolt-small)

### Datadog Toto 2.0 (4M-2.5B)

**neural-model** · by Datadog · 4M, 22M, 313M, 1B and 2.5B family params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2026-06 · active

- **What it does:** A family of open time-series forecasting transformers trained for observability metrics; for anomaly detection you compare actuals against its forecast band (an reading; it is not an anomaly detector by itself).
- **Good at:** Built and benchmarked on observability-style data, with tiny sizes that run on CPU.
- **Weak at:** No ready anomaly-detection head; users ask for a fine-tuning example.
- **What people say:** A GitHub issue asking for a fine-tuning example collected several 'same here' comments; the 22M and 313M checkpoints already have hundreds of thousands of Hub downloads.
- **Links:** [Hugging Face](https://huggingface.co/Datadog/Toto-2.0-22m) · [Repo](https://github.com/DataDog/toto)
- **Discussion:** [1](https://github.com/DataDog/toto/issues/37)
- **Popularity:** 580 GitHub stars · 15 Hugging Face likes · 203,950 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Toto (Time Series Optimized Transformer for Observability) is a family of time series foundation models for multivariate forecasting developed by Datadog.” “Toto 2.0 adds contiguous patch masking (CPM) for single-pass parallel decoding, a quantile output head trained with pinball loss, a robust arcsinh input scaler, residual MLP patch projections, and is trained with NorMuon.” [source](https://huggingface.co/Datadog/Toto-2.0-22m)
- **Discussions that name it:** [1](https://github.com/DataDog/toto/pull/115) · [2](https://github.com/DataDog/toto/pull/25)

### grafana/augurs

**library** · by Grafana Labs (not an official product) · needs about 0.1 GB of memory (estimate) · runs on cpu, browser · licence: Apache-2.0 or MIT · released 2023-05 · active

- **What it does:** A Rust time-series library with Python (pyaugurs) and JavaScript/WASM bindings covering ETS and Prophet forecasting, changepoint detection, outlier detection, MSTL decomposition, clustering and DTW.
- **Good at:** Small and fast, runs in a browser via WASM.
- **Weak at:** The README calls it early-stage and not an official Grafana project, with rough edges and API changes expected.
- **Research note (no link, unverified):** The maintainers themselves warn about slower-than-usual maintenance.
- **Links:** [Repo](https://github.com/grafana/augurs)
- **Popularity:** 584 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “This repository contains augurs, a time series toolkit built in Rust.” [source](https://github.com/grafana/augurs)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42184414) · [2](https://news.ycombinator.com/item?id=43143602)

### grafana/promql-anomaly-detection

**classical-method** · by Grafana Labs · needs about <1 MB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2024-09 · active

- **What it does:** A set of Prometheus recording and alerting rules that build upper and lower bands per tagged series, with an 'adaptive' mean-and-deviation strategy and a 'robust' median-and-MAD strategy, so any Prometheus can do anomaly alerts with no extra service.
- **Good at:** Zero new infrastructure and fully explainable; separate modes for request rates, latency, errors and resource gauges.
- **Weak at:** Needs about a day of history to settle; zero values are treated as missing so a drop to zero is not flagged; inputs must be non-negative; the repo says the demo is not for production.
- **What people say:** Users hit the 26-hour smoothing: after a huge spike on a very stable series the upper band stays inflated for a long time, and the maintainers agreed and discussed exponential decay as a fix. Another thread reports that a metric going to zero is not detected, and the demo did not work at first for some people.
- **Links:** [Repo](https://github.com/grafana/promql-anomaly-detection)
- **Discussion:** [1](https://github.com/grafana/promql-anomaly-detection/issues/7) · [2](https://github.com/grafana/promql-anomaly-detection/issues/66) · [3](https://github.com/grafana/promql-anomaly-detection/issues/2)
- **Popularity:** 440 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Framework for anomaly detection in time series data using Prometheus/PromQL.” “The framework is composed of two main components: a set of base recording rules that generate anomaly bands for each desired time series, and a set of alerting rules that detect when a time series crosses the anomaly bands.” [source](https://github.com/grafana/promql-anomaly-detection)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Use it when you want to detect long term changes and for spiky or non-normally distributed metrics.” [source](https://github.com/grafana/promql-anomaly-detection)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Sparse metrics (under 5 requests per minute on average) are excluded.” [source](https://github.com/grafana/promql-anomaly-detection)

### IBM Granite TSPulse r1

**neural-model** · by IBM Research · 1.1M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-05 · active

- **What it does:** An ultra-compact pretrained time-series model (about 1M parameters, GPU-free inference) that handles anomaly detection, classification, imputation and similarity search; a hybrid variant is the recommended one for anomaly detection.
- **Good at:** Tiny model that works zero-shot or lightly tuned for anomaly scoring, runs on CPU.
- **Weak at:** Requires the granite-tsfm toolkit; multivariate use needs the channel settings right; the toolkit once failed to import on Python 3.12.
- **What people say:** Hub users asked how to get multivariate anomaly detection working (the cause was the input-channel count) and how to read the per-variable scores when they sum above 1; an issue reported the toolkit breaking on Python 3.12.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-timeseries-tspulse-r1) · [Repo](https://github.com/ibm-granite/granite-tsfm) · [Paper](https://arxiv.org/pdf/2505.13033)
- **Family** (as declared on Hugging Face): others here built on it: [Energy-TSPulse](../time-series-tabular-classic-ml/time-series-anomaly-imputation-and-classification.md#energy-tspulse)
- **Discussion:** [1](https://huggingface.co/ibm-granite/granite-timeseries-tspulse-r1/discussions/2) · [2](https://huggingface.co/ibm-granite/granite-timeseries-tspulse-r1/discussions/3) · [3](https://github.com/ibm-granite/granite-tsfm/issues/118)
- **Popularity:** 929 GitHub stars · 39 Hugging Face likes · 97,858 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “TSPulse models are ultra-compact pre-trained models for time-series data, featuring just 1M parameters and supporting GPU-free inference.” “At the architecture level, TSPulse introduces a novel dual-space masked reconstruction strategy that learns jointly from both time and frequency domains —- capturing complementary patterns in a unified embedding space.” [source](https://huggingface.co/ibm-granite/granite-timeseries-tspulse-r1)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Designed for versatility, TSPulse excels across a wide range of tasks including classification, anomaly detection (AD), imputation, and similarity search.” [source](https://huggingface.co/ibm-granite/granite-timeseries-tspulse-r1)
- **Discussions that name it:** [1](https://github.com/ibm-granite/granite-tsfm/pull/344) · [2](https://github.com/ibm-granite/granite-tsfm/pull/367) · [3](https://github.com/ibm-granite/granite-tsfm/pull/353)

### Kats

**library** · by Meta · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2021-02 · maintained

- **What it does:** Meta's time-series toolkit with detectors for outliers, change points and trend shifts, plus forecasting and feature extraction.
- **Good at:** Wide menu of detectors in one package.
- **Weak at:** Installation pain: the top issues are all failed pip installs and build errors for the Prophet dependency, including on Windows.
- **What people say:** The most-commented issue is simply 'pip install kats fails'; users report trying new conda environments with no luck and asking maintainers to improve installation.
- **Links:** [Repo](https://github.com/facebookresearch/Kats)
- **Discussion:** [1](https://github.com/facebookresearch/Kats/issues/308) · [2](https://github.com/facebookresearch/Kats/issues/137)
- **Popularity:** 6,519 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Kats is a toolkit to analyze time series data, a lightweight, easy-to-use, and generalizable framework to perform time series analysis.” [source](https://github.com/facebookresearch/Kats)
- **Discussions that name it:** [1](https://github.com/facebookresearch/Kats/issues/108) · [2](https://github.com/facebookresearch/Kats/issues/325)

### MOMENT

**neural-model** · by CMU Auton Lab · small, base and large (large is 346M) params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024 · maintained

- **What it does:** An open general time-series foundation model whose card lists forecasting, classification, anomaly detection and imputation as tasks, with anomaly scores from reconstruction error.
- **Good at:** One model for several tasks, runs zero-shot or with light fine-tuning.
- **Weak at:** Larger than TSPulse; the issue tracker has an open request about fine-tuning for anomaly detection.
- **What people say:** Users say the documentation does not make clear whether forecast generation runs on one GPU, several GPUs or several nodes.
- **Links:** [Hugging Face](https://huggingface.co/AutonLab/MOMENT-1-large) · [Repo](https://github.com/moment-timeseries-foundation-model/moment) · [Paper](https://arxiv.org/abs/2402.03885)
- **Discussion:** [1](https://github.com/moment-timeseries-foundation-model/moment/issues/24)
- **Popularity:** 886 GitHub stars · 103 Hugging Face likes · 74,781 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “MOMENT is a family of foundation models for general-purpose time-series analysis.” [source](https://huggingface.co/AutonLab/MOMENT-1-large)
- **Discussions that name it:** [1](https://github.com/moment-timeseries-foundation-model/moment/issues/6) · [2](https://github.com/moment-timeseries-foundation-model/moment/issues/14)

### Netdata ML anomaly detection

**tool-app** · by Netdata · k-means (k=2), 18 models per metric params · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 (Netdata agent) · released 2022 · active

- **What it does:** Built into the Netdata agent: each metric gets 18 small unsupervised k-means models trained on a rolling six-hour window, and a point is flagged only when all of them agree; the docs say about 18 KB of RAM per metric and roughly 2-4% of one CPU for 10,000 metrics, with no cloud needed.
- **Good at:** Nothing to configure, runs on the monitored machine itself, very small.
- **Weak at:** Only works inside Netdata; the model only sees recent hours so slow drifts and weekly seasonality are invisible to it.
- **What people say:** Netdata's issue tracker has long threads on measuring the ML overhead on the agent, excluding constant or uninteresting charts from training, and a bug report that anomaly detection was switched on by default for new installs.
- **Links:** [Repo](https://github.com/netdata/netdata) · [Home](https://learn.netdata.cloud/docs/netdata-ai/anomaly-detection/)
- **Discussion:** [1](https://github.com/netdata/netdata/issues/12173) · [2](https://github.com/netdata/netdata/issues/13223) · [3](https://github.com/netdata/netdata/issues/12177)
- **Popularity:** 81,754 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=38239549) · [2](https://news.ycombinator.com/item?id=26894648)

### OpenSearch anomaly detection / Random Cut Forest

**classical-method** · by OpenSearch Project / AWS · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2019-11 · active

- **What it does:** The random cut forest streaming algorithm (library by AWS) and the OpenSearch plugin built on it, which scores numeric aggregates as they are ingested and fires alerts.
- **Good at:** True streaming, handles seasonality-ish patterns, multi-feature detectors; library also supports density estimation and imputation.
- **Weak at:** The plugin needs an OpenSearch cluster; the standalone library is Java-first.
- **Research note (no link, unverified):** It is the standard answer when people ask for a built-in option on an OpenSearch stack.
- **Links:** [Repo](https://github.com/aws/random-cut-forest-by-aws)
- **Popularity:** 243 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/aws/random-cut-forest-by-aws/pull/401) · [2](https://github.com/aws/random-cut-forest-by-aws/pull/64) · [3](https://github.com/aws/random-cut-forest-by-aws/pull/56)

### PyOD

**library** · by Yue Zhao (community) · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-2-Clause · released 2017-10 · active

- **What it does:** The big Python library of outlier and anomaly detectors (isolation forest, LOF, KNN, autoencoders, ECOD, Deep SAD and more, 60+ detectors) with one scikit-learn-style interface for tabular, time-series, graph, text and image data.
- **Good at:** Fast to try many detectors on the same data; widely used baselines.
- **Weak at:** Treats rows as independent, so time-series structure (seasonality, order) must be put into features by you; has no streaming mode.
- **What people say:** Popular threads are about saving trained models, using IForest when the training set has no anomalies, and how to evaluate with precision@n; early issues were pip install failures.
- **Links:** [Repo](https://github.com/yzhao062/pyod)
- **Discussion:** [1](https://github.com/yzhao062/pyod/issues/482) · [2](https://github.com/yzhao062/pyod/issues/88)
- **Popularity:** 10,112 GitHub stars · licence on record: BSD-2-Clause

### River (online anomaly detectors)

**library** · by online-ml · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2019-01 · active

- **What it does:** A streaming machine-learning library that learns one event at a time and includes anomaly detection among its features, alongside drift detection, forecasting and clustering.
- **Good at:** Constant memory and updates per sample; fits metric streams without retraining.
- **Weak at:** Fewer ready-made time-series detectors than PyOD; you assemble the pipeline.
- **Links:** [Repo](https://github.com/online-ml/river)
- **Popularity:** 6,164 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/online-ml/river/pull/447) · [2](https://github.com/online-ml/river/pull/362) · [3](https://github.com/online-ml/river/pull/895)

### Robust statistical bands (rolling median/MAD, EWMA, STL residuals)

**classical-method** · by community · needs about <1 MB of memory (estimate) · runs on cpu · licence: n/a (method) · released unknown · active

- **What it does:** Compare each point with a rolling median plus a multiple of the median absolute deviation, an exponentially weighted average, or the residual after removing trend and seasonality.
- **Good at:** Explainable, runs inside a database or a Prometheus rule, and often matches fancier models in practice.
- **Weak at:** Hand-tuned multipliers; struggles with several seasonalities and sparse data.
- **Research note (no link, unverified):** Grafana's rules offer exactly this pair (adaptive mean-and-deviation versus robust median-and-MAD) because the second copes better with spiky, non-normal metrics.
- **Links:** [Repo](https://github.com/grafana/promql-anomaly-detection)
- **Popularity:** 440 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/grafana/promql-anomaly-detection/issues/7) · [2](https://github.com/grafana/promql-anomaly-detection/issues/66) · [3](https://github.com/grafana/promql-anomaly-detection/issues/2) · [4](https://github.com/grafana/promql-anomaly-detection/pull/18)

### scikit-learn IsolationForest, LocalOutlierFactor and OneClassSVM

**classical-method** · by scikit-learn community · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2016 · active

- **What it does:** The standard unsupervised outlier detectors, usually applied to windowed features (rolling mean, deviation, rate of change) of a metric.
- **Good at:** Tiny, dependable, and the default choice when you build features yourself.
- **Weak at:** No notion of time; you must engineer window features.
- **What people say:** PyOD users repeatedly ask what to do with IForest when the training window has no true anomalies, a common situation with metrics.
- **Links:** [Home](https://scikit-learn.org/stable/modules/outlier_detection.html)
- **Discussion:** [1](https://github.com/yzhao062/pyod/issues/482)

### Skyline (earthgecko)

**tool-app** · by earthgecko (community; original by Etsy) · memory need unknown · runs on cpu · licence: licence file present, not identified by GitHub · released 2014-06 · active

- **What it does:** A real-time metrics anomaly detection system with multi-algorithm ensembles and pattern recognition, reading from Graphite, InfluxDB, Prometheus or VictoriaMetrics, with no per-metric thresholds.
- **Good at:** Long production history ('11 years' per its own repo description) and runs on a small VPS with no GPU.
- **Weak at:** Heavy setup; documentation lives separately; Etsy's original repository was archived in 2016.
- **What people say:** One commenter who evaluated anomaly detectors advises against trying to install Skyline, suggesting that re-implementing its ensemble of simple detectors would get most of the way there. Another, comparing it with the Banshee tool, calls Skyline great work but says its algorithms are simple and its web app a basic results viewer.
- **Links:** [Repo](https://github.com/earthgecko/skyline)
- **Discussion:** [1](https://news.ycombinator.com/item?id=8847128) · [2](https://news.ycombinator.com/item?id=10994553)
- **Popularity:** 595 GitHub stars
- **Discussions that name it:** [1](https://github.com/earthgecko/skyline/issues/651) · [2](https://github.com/earthgecko/skyline/issues/652) · [3](https://github.com/earthgecko/skyline/issues/25) · [4](https://github.com/earthgecko/skyline/issues/470) · [5](https://news.ycombinator.com/item?id=9935918)

### STUMPY (matrix profile)

**library** · by TD Ameritrade / community · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-3-Clause · released 2019-05 · active

- **What it does:** Computes the matrix profile of a time series, which finds repeating motifs and the most unusual subsequences (discords) without training a model; supports CPU, GPU and distributed use.
- **Good at:** Finding an odd shape in a long series with a single window-length parameter and no labels.
- **Weak at:** Cost grows quickly with series length; you choose the window size; not a real-time alerting engine.
- **What people say:** The longest threads are about speed (an FFT-based sliding dot product with 90 comments), multi-dimensional motif discovery and GPU speed-ups.
- **Links:** [Repo](https://github.com/stumpy-dev/stumpy)
- **Discussion:** [1](https://github.com/stumpy-dev/stumpy/issues/938)
- **Popularity:** 4,179 GitHub stars

### TSB-AD (benchmark and detector collection)

**library** · by TheDatumOrg · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 (datasets carry their own licences) · released 2024-06 · active

- **What it does:** A pip-installable suite of about 40 detectors (statistical, neural and foundation-model-based such as Chronos, TimesFM, MOMENT) with 1,070 labelled series from 40 source datasets.
- **Good at:** Quickly trying many detectors on your own series; a map of the whole field.
- **Weak at:** A benchmark harness, not an alerting system.
- **Research note (no link, unverified):** Its README lists the classic statistical detectors next to the foundation models, which shows how the field now mixes both.
- **Links:** [Repo](https://github.com/TheDatumOrg/TSB-AD)
- **Popularity:** 349 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/thedatumorg/TSB-AD/issues/19) · [2](https://github.com/thedatumorg/TSB-AD/pull/79) · [3](https://github.com/thedatumorg/TSB-AD/pull/71)

### VictoriaMetrics vmanomaly

**tool-app** · by VictoriaMetrics · memory need unknown · runs on cpu · licence: Enterprise licence required (works with open-source and enterprise VictoriaMetrics) · released unknown · active

- **What it does:** A separate anomaly-detection service that reads VictoriaMetrics, VictoriaLogs or VictoriaTraces data and writes anomaly scores back, with univariate, multivariate and peer-group models.
- **Good at:** Turnkey if you already run VictoriaMetrics.
- **Weak at:** Not free: the docs say it needs an enterprise licence key (trial keys exist).
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://docs.victoriametrics.com/anomaly-detection/)

### ADTK (Anomaly Detection Toolkit)

**library** · by Arundo · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MPL-2.0 · released 2019-09 · stale

- **What it does:** A pandas-friendly toolkit of rule-based and unsupervised detectors (threshold, level shift, persist, seasonal), transformers and pipelines for time series.
- **Good at:** Readable detectors you can chain, good for univariate series with clear shapes.
- **Weak at:** Last pushed in 2024; multivariate detectors cannot tell you which series caused the alert.
- **What people say:** A multivariate question was answered by maintainers: apply a univariate detector per series if you want to know the culprit, as multivariate detectors look at relationships; other users cannot find the maths behind PersistAD.
- **Links:** [Repo](https://github.com/arundo/adtk)
- **Discussion:** [1](https://github.com/arundo/adtk/issues/99)
- **Popularity:** 1,215 GitHub stars · licence on record: MPL-2.0
- **Discussions that name it:** [1](https://github.com/arundo/adtk/issues/152)

### Luminol

**library** · by LinkedIn · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2015-11 · stale

- **What it does:** A small Python library for anomaly detection and correlation of time series, handy for finding what else moved at the same moment.
- **Good at:** Simple API, correlation of series around an anomaly.
- **Weak at:** Little development in recent years.
- **What people say:** One thread asks for a working anomaly-detection example, reporting that example 1 from the README fails.
- **Links:** [Repo](https://github.com/linkedin/luminol)
- **Discussion:** [1](https://stackoverflow.com/questions/42068309)
- **Popularity:** 1,232 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Luminol is a light weight python library for time series data analysis.” [source](https://github.com/linkedin/luminol)
- **Discussions that name it:** [1](https://github.com/linkedin/luminol/issues/32)

### Merlion

**library** · by Salesforce · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2021-07 · superseded

- **What it does:** A library that put forecasting and anomaly detection (including ensembles and post-processing) behind one interface, with a benchmark harness.
- **Good at:** A well-designed API for combining detectors and thresholds.
- **Weak at:** The GitHub repository is archived (read-only), so no fixes for new Python or NumPy versions.
- **Research note (no link, unverified):** The repository is archived and the last push was in early 2026.
- **Links:** [Repo](https://github.com/salesforce/Merlion)
- **Popularity:** 4,487 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “Merlion is a Python library for time series intelligence.” [source](https://github.com/salesforce/Merlion)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43212358) · [2](https://news.ycombinator.com/item?id=43209309) · [3](https://github.com/salesforce/Merlion/pull/134) · [4](https://github.com/salesforce/Merlion/pull/119)

### Numenta HTM and NAB

**classical-method** · by Numenta · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT (NAB benchmark) · released 2014-05 · stale

- **What it does:** The Numenta Anomaly Benchmark and the hierarchical temporal memory detector that came with it, once a popular streaming anomaly approach.
- **Good at:** Historical reference and streaming datasets.
- **Weak at:** Largely superseded; last pushed in 2024.
- **Links:** [Repo](https://github.com/numenta/NAB)
- **Popularity:** 2,117 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=15552849) · [2](https://github.com/numenta/NAB/pull/328)

### Research deep detectors (Donut, OmniAnomaly, TranAD, Anomaly Transformer, DCdetector)

**neural-model** · by academic · small (millions) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT or BSD-3 for most; Donut and DCdetector declare none · released 2018-2023 · stale

- **What it does:** The well-cited neural designs for KPI and multivariate anomaly detection: VAE for seasonal KPIs, stochastic RNN, transformer with adversarial training, and association discrepancy.
- **Good at:** Reference implementations to learn from; most are included in TSB-AD.
- **Weak at:** Per-dataset training, mostly untouched since 2023-2024, no packaged service.
- **Research note (no link, unverified):** They appear as baselines in TSB-AD rather than as tools people run in production.
- **Links:** [Repo](https://github.com/imperial-qore/TranAD)
- **Popularity:** 711 GitHub stars · licence on record: BSD-3-Clause

### Telemanom

**neural-model** · by NASA JPL · small LSTM params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: NASA licence file (not an SPDX licence) · released 2018-06 · stale

- **What it does:** LSTM forecasting plus dynamic thresholding to find anomalies in spacecraft telemetry, with the Mars Science Laboratory and SMAP datasets.
- **Good at:** An influential design for multivariate telemetry.
- **Weak at:** Dataset link returned 403 for some users; last pushed in early 2025.
- **What people say:** Issues are mostly users trying it on non-telemetry multivariate data, asking about categorical inputs, and one reporting a dead dataset link.
- **Links:** [Repo](https://github.com/khundman/telemanom)
- **Discussion:** [1](https://github.com/khundman/telemanom/issues/86) · [2](https://github.com/khundman/telemanom/issues/39)
- **Popularity:** 1,209 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Telemanom employs vanilla LSTMs using Keras/Tensorflow to identify anomalies in multivariate sensor data.” [source](https://github.com/khundman/telemanom)

### Twitter AnomalyDetection and Prometheus Anomaly Detector (archived)

**classical-method** · by Twitter; Red Hat AICoE · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2014 · superseded

- **What it does:** Older detectors: the seasonal hybrid ESD test in R and a Prometheus-scraping forecaster; both repositories are archived.
- **Good at:** Historical interest only.
- **Weak at:** Archived, GPL, last pushed 2019 and 2023.
- **Research note (no link, unverified):** Both repos are archived.
- **Links:** [Repo](https://github.com/twitter/AnomalyDetection)
- **Popularity:** 3,604 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/twitter/AnomalyDetection/issues/2) · [2](https://github.com/twitter/AnomalyDetection/issues/15) · [3](https://github.com/twitter/AnomalyDetection/issues/23)

## Where to watch

- github.com/grafana (promql-anomaly-detection, augurs)
- ibm-granite on Hugging Face (TSPulse, TTM)
- Datadog on Hugging Face (Toto) and the BOOM benchmark
- TheDatumOrg/TSB-AD
- netdata/netdata releases
- r/PrometheusMonitoring and r/devops
