# Classic statistical forecasting (ARIMA, ETS, Theta)

*Family: [Time series, tabular & classic ML](README.md) · 25 entries · maturity: mature · researched 2026-12-02*

Forecasts a time series from its own past using fitted statistical models (exponential smoothing, ARIMA, Theta, decomposition), one model per series, with prediction intervals.

**Uses:** Demand and sales forecasting; Capacity and load planning; Baselines that new models must beat; Intermittent spare-parts demand; Home energy and sensor trend forecasts

## State of play

The methods themselves (ETS, ARIMA, Theta, Croston) are decades old and settled; what moved is the tooling. Nixtla's StatsForecast made them fast enough to run over hundreds of thousands of series on a laptop CPU, while pmdarima and statsmodels remain the default in older notebooks. Prophet is still everywhere in tutorials but practitioners on HN are openly sceptical of it, and NeuralProphet was shown to lose to plain ETS in Nixtla's rerun. Foundation models (see the next category) now ship as drop-in models inside Darts, sktime and AutoGluon, so the usual workflow is to run a statistical ensemble as the baseline and only keep a bigger model if it clearly wins on your data. Everything here runs on CPU in well under 1 GB of RAM.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ARIMA / SARIMAX](#arima--sarimax) | classical-method | 0.1 GB | ≤16 GB | cpu | n/a (method; open implementations) | active |
| [AutoTS](#autots) | library | 1 GB | ≤16 GB | cpu | MIT | maintained |
| [Croston family (Croston, ADIDA, IMAPA, TSB) for intermittent demand](#croston-family-croston-adida-imapa-tsb-for-intermittent-demand) | classical-method | 0.1 GB | ≤16 GB | cpu | n/a (method; open implementations) | active |
| [Darts](#darts) | library | 1 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [ETS / Holt-Winters exponential smoothing](#ets--holt-winters-exponential-smoothing) | classical-method | 0.1 GB | ≤16 GB | cpu, browser | n/a (method; open implementations) | active |
| [fable / fpp3 (tidyverts)](#fable--fpp3-tidyverts) | library | 0.3 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [forecast (R)](#forecast-r) | library | 0.3 GB | ≤16 GB | cpu | GPL-3 (per CRAN) | maintained |
| [GluonTS](#gluonts) | library | 2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [Kats](#kats) | library | 1 GB | ≤16 GB | cpu | MIT | maintained |
| [MLForecast](#mlforecast) | library | 1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [NeuralForecast](#neuralforecast) | library | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [NeuralProphet](#neuralprophet) | library | 1 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [OpenSTEF](#openstef) | library | 0.5 GB | ≤16 GB | cpu, nvidia | MPL-2.0 | active |
| [Orbit](#orbit) | library | 1 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [pmdarima](#pmdarima) | library | 0.3 GB | ≤16 GB | cpu | MIT | maintained |
| [Prophet](#prophet) | library | 0.5 GB | ≤16 GB | cpu | MIT | maintained |
| [PyTorch Forecasting](#pytorch-forecasting) | library | 0.5 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [skforecast](#skforecast) | library | 0.5 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [sktime](#sktime) | library | 1 GB | ≤16 GB | cpu, nvidia | BSD-3-Clause | active |
| [StatsForecast](#statsforecast) | library | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [statsmodels (tsa)](#statsmodels-tsa) | library | 0.3 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [STL / MSTL decomposition](#stl--mstl-decomposition) | classical-method | 0.1 GB | ≤16 GB | cpu | n/a (method; open implementations) | active |
| [TBATS (python)](#tbats-python) | library | 0.3 GB | ≤16 GB | cpu | MIT | maintained |
| [Theta method (and Dynamic Optimised Theta)](#theta-method-and-dynamic-optimised-theta) | classical-method | 0.1 GB | ≤16 GB | cpu | n/a (method; open implementations) | active |
| [Greykite / Silverkite](#greykite--silverkite) | library | 1 GB | ≤16 GB | cpu | BSD-2-Clause | stale |

## Entries

### ARIMA / SARIMAX

**classical-method** · by community · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: n/a (method; open implementations) · released 1970 · active

- **What it does:** Models a differenced series as a linear combination of its own past values and past errors, with optional seasonal terms and external regressors.
- **Good at:** Autocorrelated series with clear structure; principled intervals; exogenous drivers via SARIMAX.
- **Weak at:** Order selection is fiddly; assumes linear stationary structure after differencing; poor with multiple seasonality.
- **What people say:** HN commenters note you may need to refit continuously for fine-grained data and that Bayesian structural time series is an alternative some prefer.
- **Links:** [Repo](https://github.com/statsmodels/statsmodels)
- **Discussion:** [1](https://news.ycombinator.com/item?id=20253622)
- **Popularity:** 11,783 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=39352000) · [2](https://news.ycombinator.com/item?id=27696941) · [3](https://news.ycombinator.com/item?id=24548188)

### AutoTS

**library** · by community · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2019-11 · maintained

- **What it does:** Automatic time-series forecasting that searches a big pool of statistical, regression and neural models and builds ensembles by genetic search.
- **Good at:** Hands-off model search including ensembles and anomaly handling on modest CPUs.
- **Weak at:** Search can be long; opaque about why a model won.
- **Links:** [Repo](https://github.com/winedarksea/AutoTS)
- **Popularity:** 1,435 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/winedarksea/AutoTS/issues/200) · [2](https://github.com/winedarksea/AutoTS/issues/159)

### Croston family (Croston, ADIDA, IMAPA, TSB) for intermittent demand

**classical-method** · by community · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: n/a (method; open implementations) · released 1972 · active

- **What it does:** Forecasts series that are mostly zeros (spare parts, slow sellers) by modelling demand size and the interval between demands separately, or by aggregating over time.
- **Good at:** Lumpy and sparse demand where ordinary ETS or ARIMA predict a useless small number.
- **Weak at:** Gives a rate, not a spike timing; needs care choosing among variants.
- **Research note (no link, unverified):** StatsForecast ships all four and its tutorial covers intermittent data; the repository tracks fixes to ADIDA and IMAPA.
- **Links:** [Repo](https://github.com/Nixtla/statsforecast)
- **Popularity:** 5,004 GitHub stars · licence on record: Apache-2.0

### Darts

**library** · by Unit8 · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2018-09 · active

- **What it does:** A scikit-learn-style forecasting and anomaly-detection library that unifies ETS/ARIMA/Theta, regression models, deep nets and, increasingly, pretrained foundation models behind one API.
- **Good at:** Trying many model families on the same data with backtesting and ensembling; adds Chronos-2, TiRex and TimesFM wrappers.
- **Weak at:** Large dependency tree; the unified API hides model-specific options.
- **What people say:** Open pull requests on the repo show contributors wiring in Chronos-2, TiRex and TimesFM 2.5, so it is where many people first try foundation models next to classical ones.
- **Links:** [Repo](https://github.com/unit8co/darts)
- **Discussion:** [1](https://github.com/unit8co/darts/pull/2944) · [2](https://github.com/unit8co/darts/pull/3038)
- **Popularity:** 9,612 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/unit8co/darts/pull/909) · [2](https://github.com/unit8co/darts/pull/1256)

### ETS / Holt-Winters exponential smoothing

**classical-method** · by community · needs about 0.1 GB of memory (estimate) · runs on cpu, browser · licence: n/a (method; open implementations) · released 1957 · active

- **What it does:** Level, trend and seasonality are updated recursively with smoothing weights; the ETS state-space form adds error models and prediction intervals.
- **Good at:** Smooth business series with trend and seasonality; tiny, fast and hard to beat on short monthly or quarterly data.
- **Weak at:** No external drivers; breaks on structural change; one seasonal period.
- **What people say:** The Nixtla rerun showed ETS beating a neural Prophet variant on most datasets, and an HN commenter running post-outage loss estimates uses Holt-Winters for exactly this reason: it is intuitive and cheap.
- **Links:** [Repo](https://github.com/Nixtla/statsforecast)
- **Discussion:** [1](https://news.ycombinator.com/item?id=32500725) · [2](https://news.ycombinator.com/item?id=8846205)
- **Popularity:** 5,004 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/Nixtla/statsforecast/pull/1029) · [2](https://github.com/Nixtla/statsforecast/pull/667)

### fable / fpp3 (tidyverts)

**library** · by tidyverts · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2018-02 · active

- **What it does:** Tidy R framework that fits ETS, ARIMA, Theta, TSLM, NNETAR and reconciled hierarchies for many series at once with tibble-based workflows.
- **Good at:** Fitting and comparing many model types across many series in R, with proper probabilistic forecasts and reconciliation.
- **Weak at:** R only; smaller ecosystem than the Python tools.
- **Research note (no link, unverified):** It is the supported successor path from the forecast package.
- **Links:** [Repo](https://github.com/tidyverts/fable)
- **Popularity:** 595 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/tidyverts/fable/issues/213) · [2](https://github.com/tidyverts/fable/issues/226) · [3](https://github.com/tidyverts/fable/issues/230)

### forecast (R)

**library** · by Rob Hyndman · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: GPL-3 (per CRAN) · released 2012 · maintained

- **What it does:** The original auto.arima, ets, tbats, thetaf and stlf functions; the code that defined what a good automatic baseline looks like.
- **Good at:** Best-validated automatic ARIMA/ETS selection; accompanies the free Forecasting: Principles and Practice textbooks.
- **Weak at:** R only; the author's newer tidyverts packages (fable) are the direction for new work; one series at a time.
- **Research note (no link, unverified):** It is the implementation that StatsForecast and pmdarima benchmark against and port.
- **Links:** [Repo](https://github.com/robjhyndman/forecast)
- **Popularity:** 1,187 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “The R package *forecast* provides methods and tools for displaying and analysing univariate time series forecasts including exponential smoothing via state space models and automatic ARIMA modelling.” [source](https://github.com/robjhyndman/forecast)
- **When to use it, from the project's page** (picked by a model, not rewritten): “The R package *forecast* provides methods and tools for displaying and analysing univariate time series forecasts including exponential smoothing via state space models and automatic ARIMA modelling.” [source](https://github.com/robjhyndman/forecast)
- **Discussions that name it:** [1](https://github.com/robjhyndman/forecast/issues/747) · [2](https://github.com/robjhyndman/forecast/issues/600) · [3](https://github.com/robjhyndman/forecast/pull/696)

### GluonTS

**library** · by Amazon · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2019-05 · maintained

- **What it does:** Probabilistic time-series modelling toolkit with deep models (DeepAR, TFT, N-BEATS-style) plus simple baselines and evaluation metrics.
- **Good at:** Probabilistic forecasts over many series and a standard evaluation harness.
- **Weak at:** Deep models need GPU for larger jobs; classical methods are thin compared with StatsForecast.
- **What people say:** Commenters find GluonTS easy to use from Python and enjoyable to work with, and one says it includes other time-series models beyond its deep ones. A commenter says its documentation is not great.
- **Links:** [Repo](https://github.com/awslabs/gluonts)
- **Discussion:** [1](https://news.ycombinator.com/item?id=27700194) · [2](https://news.ycombinator.com/item?id=40136445) · [3](https://news.ycombinator.com/item?id=23042206)
- **Popularity:** 5,268 GitHub stars · licence on record: Apache-2.0

### Kats

**library** · by Meta · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2021-02 · maintained

- **What it does:** A toolkit covering forecasting models, change-point and outlier detection, and time-series feature extraction in one package.
- **Good at:** Broad all-in-one toolbox, including detectors that are not in most forecasting libraries.
- **Weak at:** Jack of all trades; heavy dependencies; overlaps with newer libraries.
- **Links:** [Repo](https://github.com/facebookresearch/Kats)
- **Popularity:** 6,519 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Kats is a toolkit to analyze time series data, a lightweight, easy-to-use, and generalizable framework to perform time series analysis.” [source](https://github.com/facebookresearch/Kats)
- **Discussions that name it:** [1](https://github.com/facebookresearch/Kats/issues/308) · [2](https://github.com/facebookresearch/Kats/issues/137) · [3](https://github.com/facebookresearch/Kats/issues/108) · [4](https://github.com/facebookresearch/Kats/issues/325)

### MLForecast

**library** · by Nixtla · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2021-04 · active

- **What it does:** Feature engineering plus LightGBM/XGBoost/scikit-learn regressors for global forecasting across many series, with lag, rolling and date features computed with numba.
- **Good at:** The gradient-boosting route to forecasting at scale with fast lag-feature pipelines.
- **Weak at:** You manage the features and horizon strategy; pure univariate tiny series are better served by ETS.
- **What people say:** A May 2026 comparison paper listed in search results uses a boosted tree on lag and calendar features as the stiff baseline for foundation models; practitioners on HN repeat that a boosted-tree global model is hard to beat when you have lots of history.
- **Links:** [Repo](https://github.com/Nixtla/mlforecast)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50150434)
- **Popularity:** 1,313 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=29461482) · [2](https://github.com/Nixtla/mlforecast/pull/842) · [3](https://github.com/Nixtla/mlforecast/pull/208) · [4](https://github.com/Nixtla/mlforecast/pull/196) · [5](https://github.com/Nixtla/mlforecast/pull/526) · [6](https://github.com/Nixtla/mlforecast/pull/722)

### NeuralForecast

**library** · by Nixtla · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2022 · active

- **What it does:** Nixtla library of 30+ per-dataset deep forecasters (NBEATS, NHITS, TFT, PatchTST, TiDE, iTransformer, TimesNet, DLinear, DeepAR, TimeLLM) with a StatsForecast-style fit/predict API and auto-tuned variants.
- **Good at:** Training small neural forecasters on many series on one GPU or CPU, with one API shared with the classical StatsForecast package.
- **Weak at:** Per-dataset training is still needed; on small or noisy data well-tuned statistical baselines are often as good; TimeLLM cannot be saved and loaded.
- **Research note (no link, unverified):** From the README: release 3.3.0 changed saved models to safetensors plus JSON so loading no longer runs embedded code, and old pickle directories need an explicit allow_pickle or a one-time migrate command.
- **Links:** [Repo](https://github.com/Nixtla/neuralforecast) · [Home](https://pypi.org/project/neuralforecast)
- **Popularity:** 4,331 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “NeuralForecast offers a large collection of neural forecasting models focusing on their performance, usability, and robustness.” [source](https://github.com/Nixtla/neuralforecast)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=37665167)

### NeuralProphet

**library** · by community · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2020-05 · maintained

- **What it does:** A PyTorch re-implementation of Prophet's structure that adds autoregression, lagged regressors and a small neural component.
- **Good at:** Familiar Prophet-style interface with covariates and AR terms; runs on CPU.
- **Weak at:** In Nixtla's comparison it was beaten by plain exponential smoothing in accuracy and speed; slower than ETS.
- **What people say:** The HN thread on Nixtla's ETS-versus-NeuralProphet experiment criticised the setup (default hyperparameters, only four datasets) but nobody disputed that ETS is a strong, cheap baseline.
- **Links:** [Repo](https://github.com/ourownstory/neural_prophet)
- **Discussion:** [1](https://news.ycombinator.com/item?id=32500725)
- **Popularity:** 4,318 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “NeuralProphet is an easy to learn framework for interpretable time series forecasting.” “NeuralProphet is built on PyTorch and combines Neural Networks and traditional time-series algorithms, inspired by Facebook Prophet and AR-Net.” [source](https://github.com/ourownstory/neural_prophet)
- **When to use it, from the project's page** (picked by a model, not rewritten): “NeuralProphet is best suited for time series data that is of higher-frequency (sub-daily) and longer duration (at least two full periods/years).” [source](https://github.com/ourownstory/neural_prophet)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=33794301) · [2](https://news.ycombinator.com/item?id=37666623)

### OpenSTEF

**library** · by LF Energy · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MPL-2.0 · released 2019 · active

- **What it does:** Short-term energy-load and generation forecasting framework with preprocessing, feature engineering, probabilistic models and backtesting packages.
- **Good at:** Grid-style 15-minute to 48-hour load and solar/wind forecasts with weather features, with evaluation tooling built in.
- **Weak at:** Domain-specific; v4 was a complete architectural refactor so older tutorials may not apply.
- **Research note (no link, unverified):** Read only the repo page: LF Energy project with regular community meetings and 4.0.0 as a ground-up refactor.
- **Links:** [Repo](https://github.com/OpenSTEF/openstef)
- **Popularity:** 187 GitHub stars · licence on record: MPL-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “OpenSTEF (Open Short-Term Energy Forecasting) is an open-source, model-agnostic Python framework for creating short-term forecasts in the energy sector.” “It provides complete machine learning pipelines for data preprocessing, feature engineering, model training, probabilistic forecasting, and evaluation.” [source](https://github.com/OpenSTEF/openstef)
- **Discussions that name it:** [1](https://github.com/OpenSTEF/openstef/pull/23) · [2](https://github.com/OpenSTEF/openstef/pull/771) · [3](https://github.com/OpenSTEF/openstef/pull/102)

### Orbit

**library** · by Uber · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2020-01 · maintained

- **What it does:** Bayesian forecasting with damped local trend and Bayesian ETS-style models fitted with Stan or Pyro, giving full posterior uncertainty.
- **Good at:** Honest uncertainty intervals and regression terms with priors on short noisy series.
- **Weak at:** Slower than ETS; slow commit pace (last push May 2026).
- **Links:** [Repo](https://github.com/uber/orbit)
- **Popularity:** 2,085 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Orbit is a Python package for Bayesian time series forecasting and inference.” [source](https://github.com/uber/orbit)
- **Discussions that name it:** [1](https://github.com/uber/orbit/issues/520)

### pmdarima

**library** · by community · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: MIT · released 2017-03 · maintained

- **What it does:** Auto-ARIMA for Python in the style of R's auto.arima: searches seasonal and non-seasonal orders and wraps statsmodels.
- **Good at:** One-line automatic ARIMA selection with scikit-learn style API; cross-validation helpers.
- **Weak at:** Slow next to StatsForecast; had a long period of breakage with NumPy 2 before release 2.1.0.
- **What people say:** Issue 577 (numpy 2 incompatibility, 27 comments) ran for months before a maintainer announced 2.1.0 with NumPy 2 support. Many users have since moved to StatsForecast AutoARIMA for speed.
- **Links:** [Repo](https://github.com/alkaline-ml/pmdarima)
- **Discussion:** [1](https://github.com/alkaline-ml/pmdarima/issues/577)
- **Popularity:** 1,741 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=33448696) · [2](https://news.ycombinator.com/item?id=24548735) · [3](https://github.com/alkaline-ml/pmdarima/issues/23) · [4](https://github.com/alkaline-ml/pmdarima/issues/124) · [5](https://news.ycombinator.com/item?id=28168107)

### Prophet

**library** · by Meta · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released 2017-02 · maintained

- **What it does:** An additive trend-plus-seasonality-plus-holidays model fitted with Stan, aimed at business series with strong calendar effects and missing data.
- **Good at:** Analyst-friendly knobs for holidays, changepoints and multiple seasonalities; tolerant of gaps and outliers.
- **Weak at:** Inconsistent accuracy on real data; slow compared with ETS/ARIMA; needs a Stan toolchain; weak on short or irregular series.
- **What people say:** A 2023 HN thread was full of people reporting inconsistent results, and one linked a long critique (since offline) saying it promises to abstract away the hard parts of forecasting but does not deliver. Release 1.5.0 (October 2026) is mostly bug fixes from new contributors.
- **Links:** [Repo](https://github.com/facebook/prophet)
- **Discussion:** [1](https://news.ycombinator.com/item?id=37663820)
- **Popularity:** 20,530 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Prophet is a procedure for forecasting time series data based on an additive model where non-linear trends are fit with yearly, weekly, and daily seasonality, plus holiday effects.” [source](https://github.com/facebook/prophet)
- **Discussions that name it:** [1](https://github.com/meta/prophet/issues/2) · [2](https://github.com/meta/prophet/pull/2088)

### PyTorch Forecasting

**library** · by sktime community · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2020 · active

- **What it does:** PyTorch Lightning package with Temporal Fusion Transformer, N-BEATS, N-HiTS, DeepAR and PatchTST plus a TimeSeriesDataSet class for covariate-rich multi-series data.
- **Good at:** Multi-horizon forecasting with known and unknown covariates and static features; interpretable TFT attention outputs.
- **Weak at:** Heavier setup than StatsForecast or Darts; v2 is in beta and its README advises v1 for production; large open-issue backlog.
- **Research note (no link, unverified):** The repo shows 646 open issues and v2 in beta with API changes expected, so expect to pin versions.
- **Links:** [Repo](https://github.com/sktime/pytorch-forecasting)
- **Popularity:** 5,016 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=33449067) · [2](https://news.ycombinator.com/item?id=27696807)

### skforecast

**library** · by community · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2021-02 · active

- **What it does:** Turns any scikit-learn-compatible regressor (including LightGBM and XGBoost) into a recursive or direct multi-step forecaster, with backtesting and a statistical-model wrapper.
- **Good at:** Global models across many series with exogenous features; also the forecasting engine behind the EMHASS home energy planner.
- **Weak at:** You do the feature design; not a zero-shot tool.
- **Research note (no link, unverified):** It is the forecasting backbone that EMHASS uses for Home Assistant energy planning.
- **Links:** [Repo](https://github.com/skforecast/skforecast)
- **Popularity:** 1,554 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “Skforecast is a Python library for time series forecasting using scikit-learn compatible models, statistical methods, and foundation models.” [source](https://github.com/skforecast/skforecast)

### sktime

**library** · by community · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-3-Clause · released 2018-11 · active

- **What it does:** A unified Python framework for forecasting, classification, clustering and anomaly detection on time series, wrapping statsmodels, StatsForecast, pmdarima, Prophet and neural models.
- **Good at:** One interface to hundreds of estimators, composable pipelines and tuning; adapters for MOMENT and PatchTST.
- **Weak at:** Breadth over polish; heavy optional dependencies; learning curve of the estimator registry.
- **What people say:** Active pull requests (a 67-comment PyTorch-forecasting adapter, MOMENT and PatchTST interfaces) show it acting as the glue layer between classical and neural time-series tools.
- **Links:** [Repo](https://github.com/sktime/sktime)
- **Discussion:** [1](https://github.com/sktime/sktime/pull/6228)
- **Popularity:** 10,115 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “It provides a unified interface for multiple time series learning tasks.” “It comes with time series algorithms and \[scikit-learn\] compatible tools to build, tune, and validate time series models.” “Our objective is to enhance the interoperability and usability of the time series analysis ecosystem in its entirety. sktime provides a unified interface for distinct but related time series learning tasks.” [source](https://github.com/sktime/sktime)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=36435678) · [2](https://news.ycombinator.com/item?id=36436100) · [3](https://news.ycombinator.com/item?id=39344409)

### StatsForecast

**library** · by Nixtla · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2021-11 · active

- **What it does:** Numba-compiled implementations of AutoARIMA, AutoETS, AutoCES, AutoTheta, MSTL, TBATS and intermittent-demand models, built to fit many thousands of series in parallel.
- **Good at:** Very fast fitting across huge numbers of series; a ready-made battery of baseline models; hierarchical reconciliation via its sibling package.
- **Weak at:** Univariate only; the simplest models are slower with multiprocessing than without; no learned cross-series effects.
- **What people say:** The Nixtla benchmark threads on HN drew the usual argument that results depend on the 3,003 M3 series chosen and that GBM and Gaussian-process baselines were missing. A GitHub issue shows a user surprised that SeasonalNaive over a million series spent its time in thread locks; a maintainer replied that for trivial models n_jobs=1 is faster.
- **Links:** [Repo](https://github.com/Nixtla/statsforecast)
- **Discussion:** [1](https://news.ycombinator.com/item?id=33818531) · [2](https://news.ycombinator.com/item?id=32500725) · [3](https://github.com/Nixtla/statsforecast/issues/898)
- **Popularity:** 5,004 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “StatsForecast offers a collection of widely used univariate time series forecasting models, including automatic ARIMA, ETS, CES, and Theta modeling optimized for high performance.” “StatsForecast includes an extensive battery of models that can efficiently fit millions of time series.” [source](https://github.com/Nixtla/statsforecast)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=33777097) · [2](https://news.ycombinator.com/item?id=37677984)

### statsmodels (tsa)

**library** · by community · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2011-06 · active

- **What it does:** The reference Python implementation of ARIMA/SARIMAX, exponential smoothing (ETS, Holt-Winters), Theta, STL/MSTL decomposition, state-space and unobserved-components models with diagnostics.
- **Good at:** Rigorous statistical output (confidence intervals, tests, residual diagnostics); exogenous regressors; the standard teaching library.
- **Weak at:** Slow for many series; you pick orders yourself; the API is stateful and awkward for forecasting on new series.
- **What people say:** An HN commenter on an ARIMA guide complained that a fitted statsmodels model could not simply be applied to a new series without refitting. It is still the default people reach for when they want proper diagnostics rather than speed.
- **Links:** [Repo](https://github.com/statsmodels/statsmodels)
- **Discussion:** [1](https://news.ycombinator.com/item?id=20253622)
- **Popularity:** 11,783 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “RLM: Robust linear models with support for several M-estimators.” [source](https://github.com/statsmodels/statsmodels)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9729039) · [2](https://news.ycombinator.com/item?id=9581801)

### STL / MSTL decomposition

**classical-method** · by community · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: n/a (method; open implementations) · released 1990 · active

- **What it does:** Separates a series into trend, one or several seasonal components and a remainder with LOESS, so each part can be forecast or monitored on its own.
- **Good at:** Multiple seasonalities (hourly series with daily and weekly cycles); the first step of many anomaly detectors.
- **Weak at:** Not a forecaster on its own; trend handling is crude at the series end.
- **Research note (no link, unverified):** StatsForecast and statsmodels both implement it.
- **Links:** [Repo](https://github.com/Nixtla/statsforecast)
- **Popularity:** 5,004 GitHub stars · licence on record: Apache-2.0

### TBATS (python)

**library** · by community · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: MIT · released 2018-12 · maintained

- **What it does:** BATS and TBATS models for series with several or non-integer seasonal periods (for example daily plus weekly plus yearly).
- **Good at:** Multiple and fractional seasonality without manual feature work.
- **Weak at:** Slow to fit on long series; StatsForecast and MSTL are faster alternatives.
- **What people say:** Users ask how to add holiday effects to TBATS forecasts, noting that dummy variables treat all holidays alike. Another thread reports numerically unstable fits, with a very large fitted variance, in R forecast's tbats.
- **Links:** [Repo](https://github.com/intive-DataScience/tbats)
- **Discussion:** [1](https://stackoverflow.com/questions/46873899) · [2](https://stackoverflow.com/questions/34333967)
- **Popularity:** 183 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/intive-DataScience/tbats/issues/23) · [2](https://github.com/intive-DataScience/tbats/issues/35) · [3](https://github.com/intive-DataScience/tbats/issues/5) · [4](https://github.com/intive-DataScience/tbats/issues/28) · [5](https://github.com/intive-DataScience/tbats/issues/19)

### Theta method (and Dynamic Optimised Theta)

**classical-method** · by community · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: n/a (method; open implementations) · released 2000 · active

- **What it does:** Splits a series into a linear trend line and a curved component, extrapolates each (simple exponential smoothing on the curve) and recombines them.
- **Good at:** A tough, cheap baseline for monthly and quarterly data; part of the standard StatsForecast ensemble.
- **Weak at:** Little control and no covariates; weak on strongly irregular series.
- **What people say:** In the HN thread on statistical versus deep forecasting, a commenter reminded readers that Makridakis-competition results kept showing sophisticated methods not beating simple ones.
- **Links:** [Repo](https://github.com/Nixtla/statsforecast)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44265833)
- **Popularity:** 5,004 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/Nixtla/statsforecast/pull/1029) · [2](https://github.com/Nixtla/statsforecast/pull/667) · [3](https://github.com/Nixtla/statsforecast/pull/1081) · [4](https://github.com/Nixtla/statsforecast/pull/24) · [5](https://github.com/Nixtla/statsforecast/pull/1080)

### Greykite / Silverkite

**library** · by LinkedIn · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-2-Clause · released 2021-04 · stale

- **What it does:** LinkedIn's forecasting library built around Silverkite, a regularised regression with growth, seasonality, holiday and autoregression features, plus change-point detection.
- **Good at:** Interpretable regression-style forecasts with strong holiday handling.
- **Weak at:** No pushes since February 2025; dependency drift makes new installs fiddly.
- **Research note (no link, unverified):** Repository activity shows it has gone quiet.
- **Links:** [Repo](https://github.com/linkedin/greykite)
- **Popularity:** 1,856 GitHub stars · licence on record: BSD-2-Clause
- **Discussions that name it:** [1](https://github.com/linkedin/greykite/issues/11) · [2](https://github.com/linkedin/greykite/issues/21) · [3](https://github.com/linkedin/greykite/issues/111) · [4](https://github.com/linkedin/greykite/issues/94)

## Where to watch

- Nixtla (statsforecast, mlforecast, utilsforecast)
- unit8co/darts
- sktime/sktime
- robjhyndman and tidyverts
- autogluon/fev forecast evaluation library
- Hacker News threads on 'statistical vs deep learning forecasting'
- M-competition (Makridakis) results
