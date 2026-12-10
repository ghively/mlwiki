# Time-series foundation models (zero-shot forecasting)

*Family: [Time series, tabular & classic ML](README.md) · 33 entries · maturity: moving-fast · researched 2026-12-10*

Pretrained models that forecast a new time series directly from its history, with no training on your data, usually returning quantile (probabilistic) forecasts.

**Uses:** Forecasting many series with little history; Cold-start demand and load forecasts; Observability and capacity metrics; Energy and weather-adjacent forecasting; A quick strong baseline before building a custom model

## State of play

This is the busiest category in the family: since late 2025 nearly every major lab has shipped open weights, and most are small enough (5M to 400M parameters, under 2 GB) to run on a CPU. Chronos-2 (120M, Apache-2.0) and TimesFM 3.0 handle covariates and multiple variates; Mistral's Timestral and The Forecasting Company's t0 arrived in autumn 2026 and sit at the top of public leaderboards, but Timestral's licence blocks companies earning over 20 million dollars a month and TimesFM 3.0 is non-commercial. Datadog's Toto 2.0 spans 4M to 2.5B parameters under Apache-2.0, and IBM's Granite family goes down to about 1M parameters. Practitioners on HN are split: some say a foundation model saves enormous work when you have thousands of short series, others say it is overhyped and a boosted-tree or ETS baseline is as good once you have history. Licences vary wildly, so check before commercial use, and treat leaderboard claims as the vendors' own.

## What's still missing

Only Timer-S1 (8.3B total parameters, 0.75B active) was left out as too large to run unquantised in 16 GB and with no quantised build found. Large frontier sizes of Toto (2.5B) are fine but need a GPU. No independent practitioner-run, non-vendor comparison on messy business data exists yet; most evidence is vendor or academic benchmarks.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Aurora](#aurora) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [ChakraTS-OS-10M](#chakrats-os-10m) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia | Custom YHat model licence (not an OSI licence) | active |
| [Chronos-2-small](#chronos-2-small) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Chronos-3 Base](#chronos-3-base) | neural-model | 1 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [Cisco Time Series Model 1.0](#cisco-time-series-model-10) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [FlowState](#flowstate) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [Granite PatchTST-FM r1/r2](#granite-patchtst-fm-r1r2) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | OpenMDW-1.0 | active |
| [Granite Timeseries Ensemble r1](#granite-timeseries-ensemble-r1) | library | 2.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [Granite TTM (TinyTimeMixer) r1/r2/r3](#granite-ttm-tinytimemixer-r1r2r3) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, apple, mcu | Apache-2.0 | active |
| [Kumo-Forecast (DARR)](#kumo-forecast-darr) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [Moirai 2.0 (small)](#moirai-20-small) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia | CC-BY-NC-4.0 | maintained |
| [MoiraiAgent (expert selection over candidate forecasts)](#moiraiagent-expert-selection-over-candidate-forecasts) | neural-model | 8.2 GB | ≤16 GB | nvidia | CC-BY-NC-4.0 (non-commercial) | active |
| [MOMENT](#moment) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [Sundial](#sundial) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [t0 (alpha, beta, gamma)](#t0-alpha-beta-gamma) | neural-model | 1.2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Tabby (TSFM)](#tabby-tsfm) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | CC-BY-NC-4.0 | active |
| [TempoPFN](#tempopfn) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [TimeCopilot](#timecopilot) | library | 2 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [TimesFM 2.5](#timesfm-25) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [TimesFM 3.0](#timesfm-30) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple | TimesFM Non-Commercial License v1.0 | active |
| [Timestral (5M, 28M, 123M, 209M)](#timestral-5m-28m-123m-209m) | neural-model | 0.9 GB | ≤16 GB | cpu, nvidia, apple | Modified MIT (barred if your company earns over 20 million dollars in a month) | active |
| [TiRex (xLSTM)](#tirex-xlstm) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia | NXAI Community License (Llama-style with custom commercial terms) | maintained |
| [TiRex-2](#tirex-2) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [Toto 2.0 (4M to 2.5B)](#toto-20-4m-to-25b) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [Chronos (original T5 family)](#chronos-original-t5-family) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | superseded |
| [Chronos-2](#chronos-2) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | superseded |
| [Chronos-Bolt (tiny, mini, small, base)](#chronos-bolt-tiny-mini-small-base) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | superseded |
| [Lag-Llama](#lag-llama) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | superseded |
| [Moirai 1.x and Moirai-MoE](#moirai-1x-and-moirai-moe) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | CC-BY-NC-4.0 | superseded |
| [Time-MoE](#time-moe) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |
| [TimesFM 2.0 / 1.0](#timesfm-20--10) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | superseded |
| [Toto 1.0 (Open-Base)](#toto-10-open-base) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | superseded |
| [YingLong](#yinglong) | neural-model | 0.7 GB | ≤16 GB | cpu, nvidia | CC-BY-4.0 | stale |

## Entries

### Aurora

**neural-model** · by Tsinghua (DecisionIntelligence) · 211M params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2026-01 · maintained

- **What it does:** The first pretrained multimodal time-series model: it conditions forecasts on text or image context using flow matching, accepted at ICLR 2026.
- **Good at:** Using domain text alongside the numbers; generative probabilistic output.
- **Weak at:** Niche; needs aligned text or image context to shine.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/DecisionIntelligence/Aurora)
- **Popularity:** 11 Hugging Face likes · 4,463 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “Aurora is a highly capable multimodal time series foundation model.” “Based on the Modality-Guided Multi-head Self-Attention and Prototype-Guided Flow Matching, Aurora can effectively utilize the domain-specific knowledge contained in modalities and support generative probabilistic forecasting, thus covering versatile forecasting scenarios.” [source](https://huggingface.co/DecisionIntelligence/Aurora)

### ChakraTS-OS-10M

**neural-model** · by YHat Labs · 10.6M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia · licence: Custom YHat model licence (not an OSI licence) · released 2026-11 · active

- **What it does:** A 10.6M-parameter open-weight forecaster with covariates, multivariate input and a 32k context, from a company that also sells a hosted API.
- **Good at:** Very small with covariate support.
- **Weak at:** Brand new, vendor-claimed accuracy, bespoke licence.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/yhatlabs/ChakraTS-OS-10M)
- **Popularity:** 14 Hugging Face likes · 299 recent downloads · licence on record: other

### Chronos-2-small

**neural-model** · by Amazon (AutoGluon team) · 28M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-12 · active

- **What it does:** A 28M-parameter variant of Chronos-2 with the same covariate and multivariate abilities at about a quarter of the size.
- **Good at:** CPU deployment of a modern covariate-aware forecaster; high download count shows it is a common default.
- **Weak at:** Less accurate than the full 120M model on hard series, according to the vendor.
- **What people say:** Mistral's launch claim that its 28M Timestral beats a Chronos-2 four times larger drew HN scepticism about how much a 0.03 margin means.
- **Links:** [Hugging Face](https://huggingface.co/autogluon/chronos-2-small)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50150434)
- **Popularity:** 8 Hugging Face likes · 1,731,178 recent downloads · licence on record: apache-2.0

### Chronos-3 Base

**neural-model** · by Amazon · 473M params · needs about 1 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2026-11-30 · active

- **What it does:** Zero-shot time series forecasting for univariate, multivariate and covariate-informed series, with optional steering by natural language text and aggregate forecasts (sum, max, min).
- **Good at:** Accurate probabilistic forecasts without training on your data, with a long context window and many quantile levels.
- **Weak at:** Needs a GPU for practical use; fine-tuning is not yet available.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/amazon/chronos-3-base)

### Cisco Time Series Model 1.0

**neural-model** · by Cisco · 255M params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2026-03 · active

- **What it does:** A TimesFM-2.0-inspired decoder that takes a coarse and a fine resolution context (60x apart) to use very long history cheaply, built for monitoring data.
- **Good at:** Long multiresolution context for telemetry and metrics.
- **Weak at:** Univariate; small community.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/cisco-ai/cisco-time-series-model-1.0)
- **Family** (as declared on Hugging Face): superseded by [cisco-ai/cisco-time-series-model-1.5](https://huggingface.co/cisco-ai/cisco-time-series-model-1.5)
- **Popularity:** 12 Hugging Face likes · 1,341 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The Cisco Time Series Model is a foundation model trained to perform univariate zero-shot forecasting.” “It is architecturally inspired by the TimesFM2.0 model, with multiresolution modifications aimed at efficient use of long context.” [source](https://huggingface.co/cisco-ai/cisco-time-series-model-1.0)

### FlowState

**neural-model** · by IBM Research · 9M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2025-09 · active

- **What it does:** A state-space encoder with a functional-basis decoder that forecasts in a continuous, time-scale-adjustable way so one model adapts to different sampling rates.
- **Good at:** Handling data at different sampling rates without retraining; tiny footprint; synthetic-data pretraining in r1.1.
- **Weak at:** Univariate; less known than Chronos or TimesFM.
- **What people say:** One thread asks whether FlowState supports multivariate input. A maintainer reply says the model supports several channels but the released code only demonstrates univariate use and raises an error for more than one channel.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-timeseries-flowstate-r1) · [Repo](https://github.com/ibm-granite/granite-tsfm) · [Paper](https://arxiv.org/abs/2508.05287)
- **Discussion:** [1](https://huggingface.co/ibm-granite/granite-timeseries-flowstate-r1/discussions/1)
- **Popularity:** 929 GitHub stars · 29 Hugging Face likes · 33,704 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “FlowState is the first time-scale adjustable Time Series Foundation Model (TSFM), open-sourced by IBM Research.” “FlowState: We present an SSM-based time series foundation model that can be dynamically adjusted to the specific characteristics of the time series during evaluation.” [source](https://huggingface.co/ibm-granite/granite-timeseries-flowstate-r1)
- **Discussions that name it:** [1](https://github.com/ibm-granite/granite-tsfm/issues/118)

### Granite PatchTST-FM r1/r2

**neural-model** · by IBM Research · 385M (r2) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: OpenMDW-1.0 · released 2026-03 · active

- **What it does:** A zero-shot version of PatchTST with convolution and half-step feed-forward blocks, released under a permissive open-model-data licence.
- **Good at:** IBM positions r2 as the top permissively licensed zero-shot model on GIFT-Eval; nearly 2M downloads.
- **Weak at:** Large for the family (3 GB on disk); the rank claim is the vendor's.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-timeseries-patchtst-fm-r2) · [Repo](https://github.com/ibm-granite/granite-tsfm)
- **Popularity:** 929 GitHub stars · 18 Hugging Face likes · 1,973,701 recent downloads · licence on record: openmdw-1.0

### Granite Timeseries Ensemble r1

**library** · by IBM Research · n/a (wraps four Granite models) params · needs about 2.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2026-09 · active

- **What it does:** Pools the quantile forecasts of PatchTST-FM r1/r2, FlowState and TTM-r3 so you do not have to choose one model, with no fitted weights.
- **Good at:** A choose-nothing default across four permissively licensed models.
- **Weak at:** Runs four models, so slower; very new (277 downloads).
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-timeseries-ensemble-r1)
- **Popularity:** 9 Hugging Face likes · 280 recent downloads · licence on record: apache-2.0

### Granite TTM (TinyTimeMixer) r1/r2/r3

**neural-model** · by IBM Research · 0.8M to 35M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, apple, mcu · licence: Apache-2.0 · released 2024-04 · active

- **What it does:** Tiny MLP-mixer forecasters that are pretrained for fixed context and horizon lengths, then used zero-shot or fine-tuned on a few thousand samples.
- **Good at:** Lowest compute in the family; r3 uses a router over models from 1M to 35M parameters; fine-tuning on small data is fast.
- **Weak at:** Fixed context and prediction lengths; less covariate machinery than Chronos-2 or Timestral.
- **Research note (no link, unverified):** Hugging Face downloads (1.8M for r3 alone) show real usage.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-timeseries-ttm-r3) · [Repo](https://github.com/ibm-granite/granite-tsfm)
- **Popularity:** 929 GitHub stars · 21 Hugging Face likes · 1,767,454 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/ibm-granite/granite-tsfm/issues/118)

### Kumo-Forecast (DARR)

**neural-model** · by NVIDIA · unknown (MOMENT encoder plus head) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** Combines MOMENT encoder predictions with retrieval of similar historical patterns for long-horizon forecasts.
- **Good at:** Long-horizon forecasting with retrieval from the series' own history.
- **Weak at:** Little documentation of use; new.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/Kumo-Forecast)
- **Popularity:** 25 Hugging Face likes · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “NVIDIA Kumo-Forecast provides forecasting functionality via NVIDIA's novel DARR (Domain-Aware Representation and Retrieval) which is a context-enhanced forecasting mode that combines direct model predictions with pattern retrieval from historical data.” “The Kumo-Forecast is a Transformer-based model for time series forecasting.” [source](https://huggingface.co/nvidia/Kumo-Forecast)

### Moirai 2.0 (small)

**neural-model** · by Salesforce · 11M params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-NC-4.0 · released 2025-08 · maintained

- **What it does:** A decoder-only universal forecaster using quantile loss and multi-token prediction, trained on GIFT-Eval pretrain data and synthetic series.
- **Good at:** Very small and fast; quantile output with missing-value awareness.
- **Weak at:** Non-commercial licence; univariate-leaning.
- **What people say:** Recent HN discussion centres on newer models.
- **Links:** [Hugging Face](https://huggingface.co/Salesforce/moirai-2.0-R-small)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50150434)
- **Popularity:** 53 Hugging Face likes · 171,377 recent downloads · licence on record: cc-by-nc-4.0

### MoiraiAgent (expert selection over candidate forecasts)

**neural-model** · by Salesforce · 3.4B params · needs about 8.2 GB of memory (estimate) · runs on nvidia · licence: CC-BY-NC-4.0 (non-commercial) · released 2025-12 · active

- **What it does:** An expert-selection model that chooses the best forecast from a set of candidate forecasters for a given time series. The weights were published by Salesforce on Hugging Face as a research release with a pipeline tag for time-series forecasting.
- **Good at:** Picking among several forecasters when different series follow different patterns, instead of relying on one forecaster for all of them.
- **Weak at:** The model card says the release is for research purposes only and is not evaluated for all downstream uses. The non-commercial licence rules out commercial use.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/Salesforce/moirai-agent) · [Home](https://www.salesforce.com/blog/moiraiagent/)

### MOMENT

**neural-model** · by CMU Auton Lab · 40M, 125M, 385M params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024-05 · maintained

- **What it does:** A general-purpose time-series model that does forecasting, classification, anomaly detection and imputation with a single pretrained backbone.
- **Good at:** Multitask use and embeddings; the backbone behind NVIDIA's Kumo-Forecast.
- **Weak at:** Fixed 512-length windows; zero-shot forecasts trail the dedicated forecasters.
- **Research note (no link, unverified):** The model is mostly picked for anomaly, classification and imputation experiments rather than raw forecasting.
- **Links:** [Hugging Face](https://huggingface.co/AutonLab/MOMENT-1-large) · [Paper](https://arxiv.org/abs/2402.03885)
- **Popularity:** 103 Hugging Face likes · 74,781 recent downloads · licence on record: mit

### Sundial

**neural-model** · by Tsinghua (THUML) · 128M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2025-05 · maintained

- **What it does:** A generative time-series model (also called Timer 3.0) pretrained on one trillion time points that samples many future trajectories instead of predicting a single point.
- **Good at:** Probabilistic forecasting by sampling, so you can ask for any statistic; integrated into Apache IoTDB; GGUF conversion exists.
- **Weak at:** Sampling costs more than quantile heads; repository has been quiet since September 2025.
- **What people say:** A user questioned whether the Hugging Face flow_loss implementation predicts the sample directly rather than the velocity, suggesting a possible bug in the velocity computation.
- **Links:** [Hugging Face](https://huggingface.co/thuml/sundial-base-128m) · [Repo](https://github.com/thuml/Sundial) · [Paper](https://arxiv.org/abs/2502.00816)
- **Discussion:** [1](https://github.com/thuml/Sundial/issues/4)
- **Popularity:** 237 GitHub stars · 82 Hugging Face likes · 56,489 recent downloads · licence on record: apache-2.0

### t0 (alpha, beta, gamma)

**neural-model** · by The Forecasting Company · 256M (gamma) params · needs about 1.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-06 · active

- **What it does:** A decoder-style patch transformer that forecasts 21 quantiles and natively takes covariates, with PyTorch and Apple-silicon MLX runtimes.
- **Good at:** Permissive licence with a top public ranking claim; MLX path for Macs.
- **Weak at:** Young project (about 80 GitHub stars); vendor also sells a hosted platform.
- **What people say:** A co-founder joined the Timestral HN thread, and commenters called t0-gamma the leader that Timestral narrowly trails while noting t0's permissive licence.
- **Links:** [Hugging Face](https://huggingface.co/theforecastingcompany/t0-gamma) · [Repo](https://github.com/theforecastingcompany/tfc-t0)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50150434)
- **Popularity:** 82 GitHub stars · 48 Hugging Face likes · 81,002 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “It can be used for univariate and multivariate forecasting, forecasting with historical or known-future covariates and multi-horizon forecasting.” [source](https://huggingface.co/theforecastingcompany/t0-gamma)

### Tabby (TSFM)

**neural-model** · by Huawei Noah's Ark · 147M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-NC-4.0 · released 2026-09 · active

- **What it does:** A frozen pretrained backbone plus a trained prompt that produces 99 quantiles for a requested horizon.
- **Good at:** Dense probabilistic output; appeared alongside Timestral and t0 in an October 2026 GIFT-Eval comparison article.
- **Weak at:** Non-commercial licence.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/paris-noah/Tabby) · [Paper](https://arxiv.org/abs/2609.13956)
- **Popularity:** 8 Hugging Face likes · 19,313 recent downloads · licence on record: cc-by-nc-4.0

### TempoPFN

**neural-model** · by AutoML Freiburg · unknown (0.5 GB checkpoint) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2025-11 · maintained

- **What it does:** A linear-RNN forecaster pretrained entirely on synthetic series so that no real data leaks into evaluation.
- **Good at:** Reproducible training, fully synthetic pretraining, parallel inference.
- **Weak at:** Univariate and little used (75 downloads).
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/AutoML-org/TempoPFN) · [Paper](https://arxiv.org/abs/2510.25502)
- **Popularity:** 10 Hugging Face likes · 75 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “TempoPFN introduced in TempoPFN: Synthetic Pre-Training of Linear RNNs for Zero-Shot Time Series Forecasting, is a univariate time series foundation model pretrained entirely on synthetic data.” “Built on a Linear RNN (GatedDeltaProduct) backbone, TempoPFN performs end-to-end forecasting without patching or windowing.” [source](https://huggingface.co/AutoML-org/TempoPFN)

### TimeCopilot

**library** · by community · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2025-06 · active

- **What it does:** An agent framework that lets an LLM pick, run, compare and explain forecasting models including Chronos, Moirai, TimesFM and statistical baselines.
- **Good at:** Natural-language forecasting workflows and model comparison.
- **Weak at:** The LLM part usually means a cloud model unless you point it at a local one.
- **What people say:** Introduced on HN as a forecasting agent combining LLMs with time-series foundation models.
- **Links:** [Repo](https://github.com/TimeCopilot/timecopilot)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45203146)
- **Popularity:** 643 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Combines 30+ time-series foundation models (Chronos, Moirai, TimesFM, TimeGPT…) with LLM reasoning for automated model selection and explanation.” [source](https://github.com/TimeCopilot/timecopilot)
- **Discussions that name it:** [1](https://github.com/TimeCopilot/timecopilot/pull/312) · [2](https://github.com/TimeCopilot/timecopilot/pull/281) · [3](https://github.com/TimeCopilot/timecopilot/pull/309)

### TimesFM 2.5

**neural-model** · by Google Research · 200M (231M stored) params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-09 · maintained

- **What it does:** A decoder-only patch transformer with a 16k context and quantile heads; univariate in its public form.
- **Good at:** Long context, Apache licence, about 2M downloads; ONNX, GGUF, MLX and LiteRT community conversions exist.
- **Weak at:** Univariate; superseded by 3.0 in capability but 3.0 is non-commercial.
- **What people say:** The 16k-context HN thread was mostly sceptical (the world has more entropy than any model captures), with a few asking whether anyone has built something real on it.
- **Links:** [Hugging Face](https://huggingface.co/google/timesfm-2.5-200m-pytorch) · [Repo](https://github.com/google-research/timesfm)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47583045)
- **Popularity:** 35,945 GitHub stars · 272 Hugging Face likes · 1,940,161 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “TimesFM (Time Series Foundation Model) is a pretrained time-series foundation model developed by Google Research for time-series forecasting.” [source](https://huggingface.co/google/timesfm-2.5-200m-pytorch)
- **Discussions that name it:** [1](https://github.com/google-research/timesfm/issues/1) · [2](https://github.com/google-research/timesfm/pull/52)

### TimesFM 3.0

**neural-model** · by Google Research · 331M params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: TimesFM Non-Commercial License v1.0 · released 2026-08 · active

- **What it does:** A mixing-transformer forecaster with variate attention for multivariate input, trained on GiftEval pretraining data, Wikipedia pageviews, Google Trends and synthetic series.
- **Good at:** Strong zero-shot multivariate forecasting with quantiles; the most-liked time-series checkpoint on Hugging Face.
- **Weak at:** Non-commercial licence; commercial use only through Google BigQuery; larger than most rivals.
- **What people say:** HN readers asked basic questions (can it predict stocks, what is it for) and others repeated the old argument that no general model can forecast both egg prices and inflation.
- **Links:** [Hugging Face](https://huggingface.co/google/timesfm-3.0-pytorch) · [Repo](https://github.com/google-research/timesfm) · [Paper](https://arxiv.org/abs/2310.10688)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50526068) · [2](https://news.ycombinator.com/item?id=47583045)
- **Popularity:** 35,945 GitHub stars · 993 Hugging Face likes · 325,520 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “TimesFM (Time Series Foundation Model) is a pretrained time-series foundation model developed by Google Research for time-series forecasting.” [source](https://huggingface.co/google/timesfm-3.0-pytorch)
- **Discussions that name it:** [1](https://github.com/google-research/timesfm/issues/1) · [2](https://github.com/google-research/timesfm/pull/369) · [3](https://github.com/google-research/timesfm/pull/404) · [4](https://github.com/google-research/timesfm/pull/52)

### Timestral (5M, 28M, 123M, 209M)

**neural-model** · by Mistral AI · 5M to 209M params · needs about 0.9 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Modified MIT (barred if your company earns over 20 million dollars in a month) · released 2026-10 · active

- **What it does:** A family of patch-transformers with time and variate attention that does multivariate forecasting with past and known-future covariates, 21 quantiles, 32k context and 1,024-step horizon in one pass.
- **Good at:** A very wide size range; 5M variant is tiny enough for edge CPUs; covariates, missing-value masks and categorical features.
- **Weak at:** Licence excludes larger companies; accuracy and speed claims come from Mistral's own benchmark runs.
- **What people say:** HN (626 points) split between people migrating a macro desk to it and sceptics saying the launch shows an imaginary customer and that a 0.03 improvement is dressed up as a big gap; several lamented the restrictive licence next to t0-gamma.
- **Links:** [Hugging Face](https://huggingface.co/mistralai/Timestral-209M) · [Repo](https://github.com/mistralai/timestral) · [Home](https://mistral.ai/news/timestral/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50150434)
- **Popularity:** 1,289 GitHub stars · 487 Hugging Face likes · 26,084 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “Timestral is a family of time series foundation models for zero-shot forecasting, available in 5M, 28M, 123M, and 209M parameter versions.” [source](https://huggingface.co/mistralai/Timestral-209M)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Timestral supports univariate and multivariate forecasting, past-only and known-future covariates, and probabilistic predictions across 21 quantiles.” [source](https://huggingface.co/mistralai/Timestral-209M)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50505072) · [2](https://news.ycombinator.com/item?id=50496165) · [3](https://news.ycombinator.com/item?id=50179866) · [4](https://github.com/mistralai/timestral/issues/11) · [5](https://github.com/mistralai/timestral/issues/3)

### TiRex (xLSTM)

**neural-model** · by NXAI · 35M params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia · licence: NXAI Community License (Llama-style with custom commercial terms) · released 2025-05 · maintained

- **What it does:** An xLSTM-based recurrent forecaster that keeps state, giving good in-context learning for short and long horizons without a transformer.
- **Good at:** Small and quick (the fastest median runtime in a comparison summary); streaming-friendly recurrent design.
- **Weak at:** Univariate; licence is not OSI open; the open-source repo is not marked with an SPDX licence.
- **What people say:** A Show HN built a JavaScript SDK around Chronos-2 and TiRex, and a live benchmark ranked it second on point error behind TimesFM 2.5.
- **Links:** [Hugging Face](https://huggingface.co/NX-AI/TiRex) · [Repo](https://github.com/NX-AI/tirex) · [Paper](https://arxiv.org/abs/2505.23719)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45981149)
- **Popularity:** 313 GitHub stars · 102 Hugging Face likes · 128,863 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “TiRex is a 35M parameter pre-trained time series forecasting model based on xLSTM.” [source](https://huggingface.co/NX-AI/TiRex)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44157546) · [2](https://github.com/NX-AI/tirex/issues/22) · [3](https://github.com/NX-AI/tirex/issues/9) · [4](https://github.com/NX-AI/tirex/issues/6)

### TiRex-2

**neural-model** · by NXAI · 82.5M params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2026-06 · active

- **What it does:** The multivariate, covariate-aware successor to TiRex with a recurrent design meant for streaming; accepted as a NeurIPS 2026 oral.
- **Good at:** Multivariate plus past and future covariates in a recurrent model; Apache licence for the open release.
- **Weak at:** A separate paid TiRex-2 PRO adds streaming, edge-optimised inference, fine-tuning and classification, so the open release is the cut-down one.
- **What people say:** Described as one checkpoint that forecasts univariate or multivariate series zero-shot, optionally with covariates, in a streaming fashion. A docs pull request shows that repeating a series as context helps it recognise a periodic pattern it misses zero-shot, without fine-tuning.
- **Links:** [Hugging Face](https://huggingface.co/NX-AI/TiRex-2) · [Repo](https://github.com/NX-AI/tirex-2) · [Paper](https://arxiv.org/abs/2607.01204)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48771927) · [2](https://github.com/NX-AI/tirex-2/pull/69)
- **Popularity:** 173 GitHub stars · 51 Hugging Face likes · 3,166 recent downloads · licence on record: apache-2.0

### Toto 2.0 (4M to 2.5B)

**neural-model** · by Datadog · 4M, 22M, 313M and two larger sizes up to 2.5B params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** A scaling family of multivariate forecasting transformers trained on Datadog's own observability data plus synthetic data, all from one recipe so quality rises with size.
- **Good at:** Metrics and infrastructure-style series; a 4M 16 MB edge model and a 22M 84 MB default; Apache licence across sizes.
- **Weak at:** Training data skews to observability metrics; the larger sizes (up to 2.5B) want a real GPU.
- **What people say:** A Datadog researcher introduced the family on HN, saying it is the first time they could scale these models and watch quality keep improving with size; reactions were thanks plus jokes about making money with it.
- **Links:** [Hugging Face](https://huggingface.co/Datadog/Toto-2.0-313m) · [Repo](https://github.com/DataDog/toto)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48137547)
- **Popularity:** 580 GitHub stars · 26 Hugging Face likes · 61,259 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Toto (Time Series Optimized Transformer for Observability) is a family of time series foundation models for multivariate forecasting developed by Datadog.” [source](https://huggingface.co/Datadog/Toto-2.0-313m)
- **Discussions that name it:** [1](https://github.com/DataDog/toto/issues/37)

### Chronos (original T5 family)

**neural-model** · by Amazon · 8M to 710M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-02 · superseded

- **What it does:** Scales and quantises series into tokens and uses a T5 language-model backbone to sample future tokens.
- **Good at:** Historic reference point; tiny to large sizes; still widely mirrored and cited.
- **Weak at:** Autoregressive sampling is slow; superseded by Bolt and Chronos-2; the 710M large variant is the only one that strains small machines.
- **What people say:** An HN commenter recalls Nixtla showing a simple statistical ensemble outperforming Chronos in 2024 and the Chronos team responding, with back-and-forth in the comments.
- **Links:** [Hugging Face](https://huggingface.co/amazon/chronos-t5-small) · [Repo](https://github.com/amazon-science/chronos-forecasting)
- **Family** (as declared on Hugging Face): superseded by [Chronos-2](../ecosystems-hubs-catalogs/hugging-face-hub.md#chronos-2)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44265833)
- **Popularity:** 6,392 GitHub stars · 140 Hugging Face likes · 373,793 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Chronos is a family of pretrained time series forecasting models based on language model architectures.” [source](https://huggingface.co/amazon/chronos-t5-small)

### Chronos-2

**neural-model** · by Amazon (AutoGluon team) · 120M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-10 · superseded

- **What it does:** A T5-encoder style model with group attention that forecasts univariate, multivariate and covariate-informed series in one architecture, returning quantiles.
- **Good at:** Handles past and known-future covariates and related series jointly; strong all-round zero-shot behaviour; easy install and wide integration (AutoGluon, Darts, SQL and JS wrappers).
- **Weak at:** Heavier on CPU than the tiniest models; the original univariate Chronos-Bolt/T5 are not covariate-aware.
- **What people say:** A comparison summary found TiRex roughly four times faster than Chronos-2 per forecast and the winner depending on metric: Chronos-2 on probabilistic quality, other models on point error in a live benchmark. HN builders have wrapped it for Postgres and JavaScript.
- **Links:** [Hugging Face](https://huggingface.co/amazon/chronos-2) · [Repo](https://github.com/amazon-science/chronos-forecasting) · [Paper](https://arxiv.org/abs/2510.15821)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45981149) · [2](https://news.ycombinator.com/item?id=50460864) · [3](https://news.ycombinator.com/item?id=50150434)
- **Popularity:** 6,392 GitHub stars · 508 Hugging Face likes · 10,964,371 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Chronos-2 is a 120M-parameter, encoder-only time series foundation model for zero-shot forecasting.” “Inspired by the T5 encoder, Chronos-2 produces multi-step-ahead quantile forecasts and uses a group attention mechanism for efficient in-context learning across related series and covariates.” [source](https://huggingface.co/amazon/chronos-2)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46375288) · [2](https://github.com/amazon-science/chronos-forecasting/pull/331) · [3](https://github.com/amazon-science/chronos-forecasting/issues/12)

### Chronos-Bolt (tiny, mini, small, base)

**neural-model** · by Amazon · 9M to 205M params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-11 · superseded

- **What it does:** Patch-based T5 variant that predicts several steps and quantiles at once, much faster than the original Chronos, univariate only.
- **Good at:** Fast CPU inference and small sizes; millions of downloads, still the lightweight default in many pipelines.
- **Weak at:** No covariates or multivariate modelling; superseded by Chronos-2.
- **Research note (no link, unverified):** An Electricity-price benchmark cited in search results found Chronos-Bolt among the strongest foundation models, roughly on par with traditional models rather than clearly ahead.
- **Links:** [Hugging Face](https://huggingface.co/amazon/chronos-bolt-base) · [Repo](https://github.com/amazon-science/chronos-forecasting)
- **Family** (as declared on Hugging Face): superseded by [Chronos-2](../ecosystems-hubs-catalogs/hugging-face-hub.md#chronos-2)
- **Popularity:** 6,392 GitHub stars · 85 Hugging Face likes · 627,235 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Chronos-Bolt is a family of pretrained time series forecasting models which can be used for zero-shot forecasting.” [source](https://huggingface.co/amazon/chronos-bolt-base)

### Lag-Llama

**neural-model** · by community (ServiceNow, Mila) · 2.4M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-02 · superseded

- **What it does:** A small decoder-only model using lagged values as features to produce probabilistic univariate forecasts.
- **Good at:** Extremely small; a probabilistic baseline with GGUF and MLX conversions.
- **Weak at:** No longer competitive with newer models; had mixed results against XGBoost in blog comparisons.
- **Research note (no link, unverified):** A blog comparing it with XGBoost on hourly wave heights concluded the foundation model did not simply win.
- **Links:** [Hugging Face](https://huggingface.co/time-series-foundation-models/Lag-Llama)
- **Popularity:** 259 Hugging Face likes · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Lag-Llama is a probabilistic forecasting model trained to output a probability distribution for each timestep to be predicted.” [source](https://huggingface.co/time-series-foundation-models/Lag-Llama)

### Moirai 1.x and Moirai-MoE

**neural-model** · by Salesforce · 14M to 935M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-NC-4.0 · released 2024-02 · superseded

- **What it does:** The first any-variate universal forecaster and its mixture-of-experts follow-up, handling multivariate series with flattened tokens.
- **Good at:** Historic reference for multivariate zero-shot forecasting.
- **Weak at:** Non-commercial; the MoE base is 935M parameters (3.7 GB on disk).
- **Research note (no link, unverified):** The 2024 HN launch thread drew 196 points; today it is mostly cited as a baseline.
- **Links:** [Hugging Face](https://huggingface.co/Salesforce/moirai-1.1-R-base)
- **Popularity:** 8 Hugging Face likes · 60,741 recent downloads · licence on record: cc-by-nc-4.0

### Time-MoE

**neural-model** · by Maple728 / academic · 50M and 200M active (453M stored) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-09 · stale

- **What it does:** A decoder-only mixture-of-experts forecaster with sparse activation.
- **Good at:** Strong results among the 2024 models in an electricity-price study.
- **Weak at:** Little maintenance since 2024; superseded by newer MoE models.
- **Research note (no link, unverified):** An electricity-price benchmark cited in search results named Chronos-Bolt and Time-MoE as the strongest foundation models, on par with traditional methods.
- **Links:** [Hugging Face](https://huggingface.co/Maple728/TimeMoE-200M)
- **Popularity:** 15 Hugging Face likes · 1,997 recent downloads · licence on record: apache-2.0

### TimesFM 2.0 / 1.0

**neural-model** · by Google Research · 200M to 500M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-05 · superseded

- **What it does:** The original decoder-only forecasting transformers from Google that started the foundation-model wave for time series.
- **Good at:** Historic baseline; numerous fine-tunes (for example monthly tourism, finance variants from FinText).
- **Weak at:** Replaced by 2.5 and 3.0.
- **What people say:** Its May 2024 launch thread drew 317 points on HN; a 2026 thread on the 200M/16k-context repo called it old news (the post dates from 2024) and asked if anyone had built on it.
- **Links:** [Hugging Face](https://huggingface.co/google/timesfm-2.0-500m-pytorch)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47583045)
- **Popularity:** 265 Hugging Face likes · 28,242 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “TimesFM (Time Series Foundation Model) is a pretrained time-series foundation model developed by Google Research for time-series forecasting.” [source](https://huggingface.co/google/timesfm-2.0-500m-pytorch)

### Toto 1.0 (Open-Base)

**neural-model** · by Datadog · 151M params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2025-04 · superseded

- **What it does:** The first Toto release, a multivariate observability forecaster that came with the BOOM benchmark of Datadog metrics.
- **Good at:** Kubernetes and monitoring metrics; was the strongest model in a Parseable team's trial on pod metrics.
- **Weak at:** Superseded by 2.0.
- **What people say:** A blog author tried several zero-shot models on Kubernetes pod metrics and found Toto best, which HN readers dismissed as unsurprising given the data; they also criticised the use of MAPE and forward-filled gaps.
- **Links:** [Hugging Face](https://huggingface.co/Datadog/Toto-Open-Base-1.0) · [Repo](https://github.com/DataDog/toto)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44265833)
- **Popularity:** 580 GitHub stars · 142 Hugging Face likes · 43,013 recent downloads · licence on record: apache-2.0

### YingLong

**neural-model** · by academic · 6M to 300M params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-4.0 · released 2025-05 · stale

- **What it does:** A non-causal transformer forecaster that fills masked future tokens in one pass.
- **Good at:** Four sizes under a permissive Creative Commons licence.
- **Weak at:** Tiny user base (tens of downloads).
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/qcw2333/YingLong_300m)
- **Popularity:** 2 Hugging Face likes · 69 recent downloads · licence on record: cc-by-4.0

## Where to watch

- Hugging Face tag time-series-forecasting (sort by trending)
- GIFT-Eval, fev-bench and TIME leaderboard Spaces
- amazon-science/chronos-forecasting
- google-research/timesfm
- mistralai/timestral and theforecastingcompany/tfc-t0
- DataDog/toto
- ibm-granite/granite-tsfm
- NX-AI
- Hacker News threads on time series foundation models
