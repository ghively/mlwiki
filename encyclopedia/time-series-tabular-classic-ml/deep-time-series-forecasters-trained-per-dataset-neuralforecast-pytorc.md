# Deep time-series forecasters trained per dataset (NeuralForecast, PyTorch Forecasting, Time-Series-Library)

*Family: [Time series, tabular & classic ML](README.md) · 13 entries · maturity: moving-fast · researched 2026-12-02*

Neural forecasting models (MLPs, recurrent nets, patch-transformers) that you train from scratch on your own series, usually a few million parameters or fewer, rather than using a pretrained foundation model.

**Uses:** demand and sales forecasting across many series; energy load and weather-adjacent forecasting; traffic and sensor forecasting; probabilistic forecasts with quantiles; research benchmarking of new architectures

## State of play

Three toolkits dominate: Nixtla's NeuralForecast (N-BEATS, N-HiTS, TFT, PatchTST, iTransformer, TimesNet, TiDE, TSMixer, DLinear and more behind one fit/predict API with Optuna or Ray tuning), PyTorch Forecasting (TFT, N-BEATS, N-HiTS, DeepAR, PatchTST on Lightning, with a v2 redesign in beta), and Tsinghua's Time-Series-Library for research reproduction. Darts and GluonTS (DeepAR) cover similar ground and are listed in other categories. A recurring debate since the DLinear paper is whether simple linear models beat transformers, and TSLib issues show that reproducing published numbers is hard. Pretrained foundation models (Chronos, TimesFM) have taken the zero-shot niche, but per-dataset training is still the norm when you have lots of history or need custom losses. Everything trains on a single consumer GPU or even CPU; models are tiny.

## What's still missing

No single maintained benchmark settles which per-dataset architecture is best; reproducibility of published numbers is a documented problem.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [BasicTS](#basicts) | library | 4 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [DeepAR (GluonTS)](#deepar-gluonts) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [DLinear and NLinear (LTSF-Linear)](#dlinear-and-nlinear-ltsf-linear) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [iTransformer](#itransformer) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [N-BEATS and N-HiTS](#n-beats-and-n-hits) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 / MIT via NeuralForecast and PyTorch Forecasting | maintained |
| [NeuralForecast](#neuralforecast) | library | 2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [PatchTST](#patchtst) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [PyTorch Forecasting](#pytorch-forecasting) | library | 2 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [RevIN (Reversible Instance Normalization)](#revin-reversible-instance-normalization) | classical-method | 0.1 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [Temporal Fusion Transformer (TFT)](#temporal-fusion-transformer-tft) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | MIT / Apache-2.0 via PyTorch Forecasting and NeuralForecast | maintained |
| [Time-Series-Library (TSLib)](#time-series-library-tslib) | library | 4 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [TimeMixer](#timemixer) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [Informer](#informer) | neural-model | 4 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | superseded |

## Entries

### BasicTS

**library** · by Gestalt Cognition Team (Beijing Jiaotong University) · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2022 · active

- **What it does:** A fair benchmark and toolkit for time-series and spatio-temporal forecasting, with unified data loaders and many baseline models.
- **Good at:** Reproducible comparisons across traffic and general forecasting models.
- **Weak at:** Research-oriented; less polished for production.
- **What people say:** A user found that running its data preparation and training scripts from PyCharm could not locate the dataset files, and shared path fixes along with usability suggestions.
- **Links:** [Repo](https://github.com/GestaltCogTeam/BasicTS)
- **Discussion:** [1](https://github.com/GestaltCogTeam/BasicTS/issues/139)
- **Popularity:** 1,847 GitHub stars · licence on record: Apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “It now supports a wide range of tasks and datasets such as spatial-temporal forecasting, long-term time series forecasting, classification, and imputation.” [source](https://github.com/GestaltCogTeam/BasicTS)
- **Discussions that name it:** [1](https://github.com/GestaltCogTeam/BasicTS/issues/71)

### DeepAR (GluonTS)

**neural-model** · by Amazon · 0.1M to 5M params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2019 · maintained

- **What it does:** An autoregressive recurrent network that learns one global model across many related series and outputs a probability distribution.
- **Good at:** Probabilistic forecasts over thousands of similar series, including cold-start items.
- **Weak at:** Slower training and decoding than newer MLP models.
- **What people say:** A practitioner in payments forecasting found deep models trailed gradient-boosted trees, since they learn seasonality well but handle trends and shocks poorly. Another notes that DeepAR has supported external regressors since 2018.
- **Links:** [Repo](https://github.com/awslabs/gluonts)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40980151) · [2](https://news.ycombinator.com/item?id=39789407)
- **Popularity:** 5,268 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42302337)

### DLinear and NLinear (LTSF-Linear)

**neural-model** · by CUHK and IDEA researchers (Ailing Zeng et al.) · under 1M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2022 · maintained

- **What it does:** One-layer linear forecasters (with trend/seasonal split in DLinear and last-value normalisation in NLinear) that the authors say match or beat transformers on long-horizon benchmarks.
- **Good at:** Tiny, fast, hard-to-beat baselines that train in seconds.
- **Weak at:** No cross-series interactions or nonlinear covariate handling.
- **What people say:** Users say their DLinear reproductions on ETT datasets do not match the multivariate numbers in the paper, and ask why results changed between paper versions. Others have questions about the label_len logic in the data loader and an error when enabling do_predict with Informer.
- **Links:** [Repo](https://github.com/cure-lab/LTSF-Linear)
- **Discussion:** [1](https://github.com/cure-lab/LTSF-Linear/issues/76) · [2](https://github.com/cure-lab/LTSF-Linear/issues/16) · [3](https://github.com/cure-lab/LTSF-Linear/issues/18) · [4](https://github.com/cure-lab/LTSF-Linear/issues/2)
- **Popularity:** 2,539 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/cure-lab/LTSF-Linear/issues/54) · [2](https://github.com/cure-lab/LTSF-Linear/issues/79)

### iTransformer

**neural-model** · by Tsinghua University (THUML) · 1M to 10M params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023 · maintained

- **What it does:** Applies attention across variables (inverted tokens) rather than across time steps, so each series becomes one token.
- **Good at:** Multivariate forecasting with many related channels.
- **Weak at:** Less natural for single-series problems.
- **What people say:** Users report that iTransformer's output includes many negative values on positive targets, and that runs on Traffic and PEMS datasets fall short of the paper's results even with the provided scripts. One person ran it on Apple hardware by swapping CUDA for MPS and got poor forecasts.
- **Links:** [Repo](https://github.com/thuml/iTransformer)
- **Discussion:** [1](https://github.com/thuml/iTransformer/issues/116) · [2](https://github.com/thuml/iTransformer/issues/52) · [3](https://github.com/thuml/iTransformer/issues/93) · [4](https://github.com/thuml/iTransformer/issues/64)
- **Popularity:** 2,255 GitHub stars · licence on record: MIT

### N-BEATS and N-HiTS

**neural-model** · by Element AI / ServiceNow; Nixtla and CMU (N-HiTS) · 1M to 20M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 / MIT via NeuralForecast and PyTorch Forecasting · released 2019 · maintained

- **What it does:** Stacked fully connected forecasters with trend and seasonality blocks (N-BEATS) and multi-rate pooling for long horizons (N-HiTS). Available in NeuralForecast and PyTorch Forecasting.
- **Good at:** Strong, fast univariate and multi-series forecasting without heavy feature engineering.
- **Weak at:** Limited support for rich exogenous covariates in the original form (NBEATSx and TFT add them).
- **What people say:** Common defaults in forecasting toolkits; the NeuralForecast tracker shows a 2026 report of a missing activation between linear layers in the NHITS block, so check current versions.
- **Links:** [Repo](https://github.com/Nixtla/neuralforecast)
- **Discussion:** [1](https://github.com/Nixtla/neuralforecast/issues/1702)
- **Popularity:** 4,331 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/Nixtla/neuralforecast/pull/1049) · [2](https://github.com/Nixtla/neuralforecast/pull/1368)

### NeuralForecast

**library** · by Nixtla · 0.1M to 50M depending on model params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2021 · active

- **What it does:** A scalable library of neural forecasters (NBEATS, NHITS, TFT, PatchTST, iTransformer, TimesNet, TiDE, DeepAR, TSMixer, DLinear, Informer and more) with automatic hyperparameter tuning and probabilistic losses.
- **Good at:** Training many models across thousands of series with a uniform API and pandas or polars frames.
- **Weak at:** Open issues report some leakage-prone and memory/speed behaviours (for example cross-validation without refit using held-out targets in scaling).
- **What people say:** The issue tracker (42 open) shows heavy performance and correctness hygiene work: scaler leakage in cross_validation(refit=False), quantile prediction overwriting trained quantiles, host-device syncs, and a proposal to make Ray optional and default Auto models to Optuna.
- **Links:** [Repo](https://github.com/Nixtla/neuralforecast)
- **Discussion:** [1](https://github.com/Nixtla/neuralforecast/issues/1792) · [2](https://github.com/Nixtla/neuralforecast/issues/1795) · [3](https://github.com/Nixtla/neuralforecast/issues/1677)
- **Popularity:** 4,331 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “NeuralForecast offers a large collection of neural forecasting models focusing on their performance, usability, and robustness.” [source](https://github.com/Nixtla/neuralforecast)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=37665167)

### PatchTST

**neural-model** · by Princeton and IBM researchers (Yuqi Nie et al.) · 1M to 10M params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2022 · maintained

- **What it does:** A transformer that cuts each channel of a series into patches and shares weights across channels, for long-horizon forecasting and self-supervised pretraining.
- **Good at:** Long-horizon multivariate forecasting on modest hardware.
- **Weak at:** Weak on cross-channel interactions by design; official repo has had no commits since 2024.
- **What people say:** TSLib users report that its PatchTST configs differ from the official paper implementation (issue #838).
- **Links:** [Repo](https://github.com/yuqinie98/PatchTST)
- **Discussion:** [1](https://github.com/thuml/Time-Series-Library/issues/838)
- **Popularity:** 2,754 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/yuqinie98/PatchTST/issues/29) · [2](https://github.com/yuqinie98/PatchTST/issues/30) · [3](https://github.com/yuqinie98/PatchTST/issues/32)

### PyTorch Forecasting

**library** · by sktime community · 0.1M to 30M depending on model params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2020 · active

- **What it does:** A PyTorch Lightning library with Temporal Fusion Transformer, N-BEATS, N-HiTS, DeepAR and PatchTST plus baselines, dataset classes and hyperparameter tuning.
- **Good at:** Interpretable TFT with variable importance and a well-structured TimeSeriesDataSet.
- **Weak at:** Its own README says the v2 API is unstable and to use v1 for production; verbose dataset setup.
- **What people say:** Users point to its Temporal Fusion Transformer implementation as a good fit for series that mix time-varying values with categorical and numeric features. One commenter prefers DARTS instead, citing more responsive developers and better docs.
- **Links:** [Repo](https://github.com/sktime/pytorch-forecasting)
- **Discussion:** [1](https://news.ycombinator.com/item?id=27696807) · [2](https://news.ycombinator.com/item?id=33449067) · [3](https://news.ycombinator.com/item?id=27697520)
- **Popularity:** 5,016 GitHub stars · licence on record: MIT

### RevIN (Reversible Instance Normalization)

**classical-method** · by KAIST researchers (Taesung Kim et al.) · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022 · maintained

- **What it does:** A normalise-then-denormalise layer that removes per-window mean and scale before the model and restores it after, easing distribution shift.
- **Good at:** A one-line change that helps almost any neural forecaster.
- **Weak at:** Not a model by itself.
- **What people say:** One user applying it on top of Informer raised a double-normalisation concern, since the data is already standardised before the RevIN layer.
- **Links:** [Repo](https://github.com/ts-kim/RevIN)
- **Discussion:** [1](https://github.com/ts-kim/RevIN/issues/17)
- **Popularity:** 451 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/ts-kim/RevIN/issues/13) · [2](https://github.com/ts-kim/RevIN/issues/12) · [3](https://github.com/ts-kim/RevIN/issues/1) · [4](https://github.com/ts-kim/RevIN/pull/11)

### Temporal Fusion Transformer (TFT)

**neural-model** · by Google Cloud AI research; implementations by the community · 1M to 10M params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT / Apache-2.0 via PyTorch Forecasting and NeuralForecast · released 2019 · maintained

- **What it does:** An attention model for multi-horizon forecasting with static, known-future and past covariates and interpretable variable selection and attention.
- **Good at:** Series with many covariates and a need to explain which inputs mattered.
- **Weak at:** Heavier and slower to train than MLP-style models; sensitive to setup.
- **Research note (no link, unverified):** Not sampled in this sweep; included in both major toolkits.
- **Links:** [Repo](https://github.com/sktime/pytorch-forecasting)
- **Popularity:** 5,016 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=39787591) · [2](https://news.ycombinator.com/item?id=35563852)

### Time-Series-Library (TSLib)

**library** · by Tsinghua University (THUML) · 0.1M to 100M depending on model params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2023 · active

- **What it does:** A research codebase implementing dozens of deep models (TimesNet, iTransformer, PatchTST, Autoformer, DLinear and others) for long and short forecasting, imputation, anomaly detection and classification.
- **Good at:** Comparing many architectures under one training script and standard benchmark datasets.
- **Weak at:** Reproducibility is a recurring complaint, and several issues raise data-leakage worries.
- **What people say:** Open issues repeatedly report that results do not match papers (#809, #759), ask whether implementations match original sources (#705), say PatchTST/TSMixer configs differ from official code (#838), and flag possible data leakage in imputation (#819).
- **Links:** [Repo](https://github.com/thuml/Time-Series-Library)
- **Discussion:** [1](https://github.com/thuml/Time-Series-Library/issues/705) · [2](https://github.com/thuml/Time-Series-Library/issues/809) · [3](https://github.com/thuml/Time-Series-Library/issues/819) · [4](https://github.com/thuml/Time-Series-Library/issues/838)
- **Popularity:** 13,147 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=37896121) · [2](https://github.com/thuml/Time-Series-Library/issues/339) · [3](https://github.com/thuml/Time-Series-Library/issues/774) · [4](https://github.com/thuml/Time-Series-Library/issues/698)

### TimeMixer

**neural-model** · by Ant Group / Tsinghua researchers · 1M to 10M params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024 · maintained

- **What it does:** An all-MLP model that mixes decomposed multiscale seasonal and trend components for forecasting.
- **Good at:** Multi-scale patterns at low parameter count.
- **Weak at:** Mostly benchmarked on standard research datasets.
- **What people say:** Users report an IndexError during training and find that adapting the scripts to their own data is unclear. Others ask how to add future covariates such as forecast temperature, and one could not reproduce the weather results because the output only showed the scale-0 setting.
- **Links:** [Repo](https://github.com/kwuking/TimeMixer)
- **Discussion:** [1](https://github.com/kwuking/TimeMixer/issues/28) · [2](https://github.com/kwuking/TimeMixer/issues/49) · [3](https://github.com/kwuking/TimeMixer/issues/24) · [4](https://github.com/kwuking/TimeMixer/issues/39)
- **Popularity:** 1,997 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “TimeMixer as a fully MLP-based architecture with Past-Decomposable-Mixing (PDM) and Future-Multipredictor-Mixing (FMM) blocks to take full advantage of disentangled multiscale series in both past extraction and future prediction phases.” [source](https://github.com/kwuking/TimeMixer)
- **Discussions that name it:** [1](https://github.com/kwuking/TimeMixer/issues/88) · [2](https://github.com/kwuking/TimeMixer/issues/19)

### Informer

**neural-model** · by Beihang University (Haoyi Zhou et al.) · 10M to 50M params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2020 · superseded

- **What it does:** A ProbSparse-attention transformer that was the first widely used model for long-sequence forecasting.
- **Good at:** Historic reference point and still included in toolkits.
- **Weak at:** Outperformed by simpler and newer models in later benchmarks.
- **Research note (no link, unverified):** Cited mainly as the model the DLinear paper challenged. (General view.)
- **Links:** [Repo](https://github.com/zhouhaoyi/Informer2020)
- **Popularity:** 6,543 GitHub stars · licence on record: Apache-2.0

## Where to watch

- Nixtla (nixtlaverse) blog and GitHub
- thuml on GitHub
- sktime community
- r/MachineLearning forecasting threads
- ICLR and NeurIPS time-series workshops
