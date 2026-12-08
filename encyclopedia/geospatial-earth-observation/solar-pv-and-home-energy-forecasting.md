# Solar PV and home-energy forecasting

*Family: [Geospatial & earth observation](README.md) · 21 entries · maturity: moving-fast · researched 2026-12-02*

Predicts how much a rooftop array will produce and how much a home will use over the next hours to days, so batteries, EV chargers and heat pumps can be scheduled.

**Uses:** Day-ahead PV output for a home array; Battery and EV charge planning against tariffs; Household load forecasting from smart-meter history; Calibrating public weather forecasts to one roof; Feeding Home Assistant energy dashboards

## State of play

The working stack for homes is small and local: pull weather from Open-Meteo, convert irradiance to power with pvlib physics, then correct it with a per-roof model learned from your own inverter history. Home Assistant projects do exactly this: RoofCast and the ML PV forecast integration (both MIT) calibrate or learn per plant with quantile bands, Solar-Forecast-ML runs a local attention model but under a proprietary non-commercial licence, and EMHASS and Nimbus add load forecasts plus a linear-programming optimiser to schedule batteries and loads. Open Climate Fix's Open Quartz (gradient boosting trained on about 25,000 UK sites) and PVNet cover site-level and national UK forecasting but were trained on UK data. Generic time-series foundation models (TimesFM 2.5, Chronos-Bolt, IBM Granite TTM at about 1M parameters) can forecast household load zero-shot on a CPU and are catalogued in more depth under time-series. What people say, in repo issues and READMEs, is that history length and clean power sensors matter more than model choice: most tools need weeks to a year of data and warn that hybrid inverters and curtailment confuse learning. Several of the best tools are single-author projects with maturing APIs. Newer general forecasters with covariate support or tiny footprints (Chronos-2, TiRex, Toto, Sundial, Moirai 2.0) now sit beside TimesFM and TTM; licences differ (Apache-2.0 for most, a custom NX-AI licence for TiRex, non-commercial for Moirai), so check before shipping.

## What's still missing

There is no open, trained-everywhere PV forecast model you can use without history: Open Quartz and PVNet are UK-trained, and every home-grade tool needs weeks to a year of your own data. No open model combines satellite cloud nowcasting with per-roof calibration for the next two hours. Solcast, the reference commercial source, is not open.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Chronos-2](#chronos-2) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Chronos-Bolt](#chronos-bolt) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [EMHASS](#emhass) | tool-app | 1 GB | ≤16 GB | cpu | MIT | active |
| [HA Energy Forecast (LightGBM)](#ha-energy-forecast-lightgbm) | tool-app | 0.5 GB | ≤16 GB | cpu | MIT | active |
| [IBM Granite TinyTimeMixer (TTM-R2)](#ibm-granite-tinytimemixer-ttm-r2) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [ML PV Forecast for Home Assistant](#ml-pv-forecast-for-home-assistant) | tool-app | 0.5 GB | ≤16 GB | cpu | MIT | active |
| [Moirai 2.0 (small)](#moirai-20-small) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | CC-BY-NC-4.0 (non-commercial) | active |
| [Nimbus](#nimbus) | tool-app | 0.5 GB | ≤16 GB | cpu | MIT | active |
| [Open Quartz Solar Forecast](#open-quartz-solar-forecast) | neural-model | 1 GB | ≤16 GB | cpu | MIT | maintained |
| [Open-Meteo Solar Forecast (HA integration)](#open-meteo-solar-forecast-ha-integration) | tool-app | 0.2 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Predbat](#predbat) | tool-app | 1 GB | ≤16 GB | cpu | Copyright Trefor Southwell: free for personal use, no warranty (not a standard open licence); a paid hosted PredBat Cloud exists | active |
| [pvlib-python](#pvlib-python) | library | 0.5 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [PVNet and open-data-pvnet](#pvnet-and-open-data-pvnet) | neural-model | ? | ? | nvidia | MIT | active |
| [RoofCast](#roofcast) | tool-app | 0.5 GB | ≤16 GB | cpu | MIT | active |
| [Solar Forecast ML (SFML)](#solar-forecast-ml-sfml) | tool-app | 1 GB | ≤16 GB | cpu | Proprietary, free for personal and educational non-commercial use (not open source; parts protected with PyArmor) | active |
| [Sundial](#sundial) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [TimesFM 2.5 (and 3.0)](#timesfm-25-and-30) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, apple | 2.5: Apache-2.0; 3.0 weights: non-commercial, non-production only | active |
| [TiRex](#tirex) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | NX-AI Community License (custom) | active |
| [Toto (Datadog)](#toto-datadog) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [SkyGPT](#skygpt) | neural-model | ? | ? | nvidia | MIT | stale |
| [SolNet](#solnet) | neural-model | ? | ? | cpu, nvidia | MIT | stale |

## Entries

### Chronos-2

**neural-model** · by Amazon · 120M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-10 · active

- **What it does:** Zero-shot time-series foundation model that takes extra covariates (for example forecast irradiance or temperature) as well as history.
- **Good at:** Covariate support suits PV and load forecasts with a weather forecast as input; Apache-2.0; hugely downloaded.
- **Weak at:** Heavier than Chronos-Bolt; not trained on your specific panels so it still needs a calibration check.
- **What people say:** Commentators describe Chronos-2 as a T5-based model whose setup closely resembles that of LLMs. They note that zero-shot transfer depends on the training data, which they recommend checking.
- **Links:** [Hugging Face](https://huggingface.co/amazon/chronos-2)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46375288) · [2](https://news.ycombinator.com/item?id=46363153)
- **Popularity:** 508 Hugging Face likes · 10,964,371 recent downloads · licence on record: apache-2.0

### Chronos-Bolt

**neural-model** · by Amazon · mini, small 48M, base 205M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-11 · active

- **What it does:** Pre-trained probabilistic time-series forecaster that works zero-shot on load and generation series with quantile outputs, much faster than the original Chronos.
- **Good at:** Probabilistic forecasts on CPU; small checkpoint (191 MB for the small model).
- **Weak at:** Univariate focus; no weather covariates by default.
- **Research note (no link, unverified):** No forum thread read for this entry; Hub download counts (millions) show it is a default baseline.
- **Links:** [Hugging Face](https://huggingface.co/amazon/chronos-bolt-small) · [Repo](https://github.com/amazon-science/chronos-forecasting)
- **Family** (as declared on Hugging Face): superseded by [Chronos-2](../ecosystems-hubs-catalogs/hugging-face-hub.md#chronos-2)
- **Popularity:** 6,392 GitHub stars · 27 Hugging Face likes · 1,278,811 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Chronos-Bolt is a family of pretrained time series forecasting models which can be used for zero-shot forecasting.” [source](https://huggingface.co/amazon/chronos-bolt-small)
- **Discussions that name it:** [1](https://github.com/amazon-science/chronos-forecasting/issues/12) · [2](https://github.com/amazon-science/chronos-forecasting/issues/262)

### EMHASS

**tool-app** · by David Usb (community) · linear-programming optimiser plus scikit-learn load forecaster (mlforecaster tuned with Optuna) params · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · active

- **What it does:** Energy management for Home Assistant: forecasts PV (Open-Meteo through pvlib, Solcast or Forecast.Solar) and load (typical-day profile, naive, or an ML forecaster), then optimises a daily schedule for batteries and deferrable loads; an adjusted-PV regression corrects systematic errors like shading.
- **Good at:** Mature, widely used; add-on, Docker and PyPI; model-predictive control loop.
- **Weak at:** ML forecaster is optional and must be fitted; forecast uncertainty is not yet part of the optimisation; heavy configuration.
- **What people say:** Most-discussed issues include the optimiser not accounting for inverter output limits, requests to model forecast uncertainty using Solcast's P10 and P90, and hybrid heating sources.
- **Links:** [Repo](https://github.com/davidusb-geek/emhass) · [Home](https://emhass.readthedocs.io/)
- **Discussion:** [1](https://github.com/davidusb-geek/emhass/issues/220) · [2](https://github.com/davidusb-geek/emhass/issues/841) · [3](https://github.com/davidusb-geek/emhass/issues/539)
- **Popularity:** 757 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “EMHASS is a Python module designed to optimize your home energy interfacing with Home Assistant.” “The package uses a Linear Programming approach to optimize energy usage while considering factors such as electricity prices, power generation from solar panels, and energy storage from batteries.” [source](https://github.com/davidusb-geek/emhass)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Whether you have solar panels, energy storage, or just a controllable load, EMHASS can provide an optimized daily schedule for your devices, allowing you to save money and minimize your environmental impact.” [source](https://github.com/davidusb-geek/emhass)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47556075) · [2](https://news.ycombinator.com/item?id=44258078) · [3](https://news.ycombinator.com/item?id=44256824) · [4](https://news.ycombinator.com/item?id=43538977)

### HA Energy Forecast (LightGBM)

**tool-app** · by m-zenker (community) · LightGBM with K-Means day-regime clustering and q10/q90 quantile models params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · active

- **What it does:** AppDaemon app that forecasts hourly household consumption 48 hours ahead from a cumulative grid-import sensor plus weather, with calibrated intervals and SHAP explanations; falls back to scikit-learn when LightGBM cannot install.
- **Good at:** Needs only a grid-import meter and coordinates; explains its forecast; tiny storage.
- **Weak at:** Cold start of days to weeks; defaults assume Switzerland (holiday country); version labelling is inconsistent; some options experimental.
- **What people say:** Home Assistant users report scikit-learn not importing after LightGBM failed to install, and a retraining crash on startup.
- **Links:** [Repo](https://github.com/m-zenker/ha-energy-forecast)
- **Discussion:** [1](https://github.com/m-zenker/ha-energy-forecast/issues/10) · [2](https://github.com/m-zenker/ha-energy-forecast/issues/18)
- **Popularity:** 22 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/m-zenker/ha-energy-forecast/issues/21)

### IBM Granite TinyTimeMixer (TTM-R2)

**neural-model** · by IBM Research · from about 0.8M parameters (3 MB checkpoint) params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-10 · active

- **What it does:** Compact pre-trained multivariate forecaster that IBM says runs zero-shot or fine-tuned on a laptop; a practical zero-shot baseline for household load and PV series.
- **Good at:** Tiny; CPU is enough; Apache-2.0; multivariate with exogenous inputs.
- **Weak at:** Fixed context and horizon variants; not specialised for solar geometry.
- **What people say:** A GitHub issue reports that the granite-tsfm toolkit fails to import on Python 3.12 because it relies on distutils. A pull request added an anomaly-detection pipeline built on TTM.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-timeseries-ttm-r2) · [Repo](https://github.com/ibm-granite/granite-tsfm)
- **Discussion:** [1](https://github.com/ibm-granite/granite-tsfm/issues/118) · [2](https://github.com/ibm-granite/granite-tsfm/pull/367)
- **Popularity:** 929 GitHub stars · 169 Hugging Face likes · 95,668 recent downloads · licence on record: apache-2.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Other lower resolutions (say monthly or yearly) are currently not supported in this version, as the model needs a minimum context length of 512 or 1024.” [source](https://huggingface.co/ibm-granite/granite-timeseries-ttm-r2)

### ML PV Forecast for Home Assistant

**tool-app** · by dominikamann (community) · one histogram gradient-boosting model per plant, with P10, P50 and P90 outputs params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · active

- **What it does:** Learns each plant's forecast purely from its own history (no tilt, azimuth or kWp needed), 30 minutes to 72 hours ahead, using archived Open-Meteo forecasts so training sees the same kind of input as prediction. The author wrote a numpy version of the gradient-boosting algorithm because scikit-learn will not install on Home Assistant OS.
- **Good at:** No geometry to configure; retrains weekly and keeps a new model only if it beats the old one; has a backtest tool and a physics fallback under 30 days of data.
- **Weak at:** Wants about a year of history; the author's own backtest found the P90 band too low; first training takes minutes; depends on Open-Meteo's non-commercial free tier.
- **What people say:** Early issues are about a dashboard card failing to load after a Home Assistant update; the README is candid that the author tested on two plants.
- **Links:** [Repo](https://github.com/dominikamann/ha-machine-learning-based-pv-forecast)
- **Discussion:** [1](https://github.com/dominikamann/ha-machine-learning-based-pv-forecast/issues/2)
- **Popularity:** 12 GitHub stars · licence on record: MIT

### Moirai 2.0 (small)

**neural-model** · by Salesforce · 11M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-NC-4.0 (non-commercial) · released 2025-08 · active

- **What it does:** Very small decoder-only time-series model with quantile output.
- **Good at:** Tiny footprint; decent zero-shot behaviour on varied series.
- **Weak at:** Non-commercial licence rules out product use.
- **Research note (no link, unverified):** Over 170k downloads on the Hub; I did not read user threads.
- **Links:** [Hugging Face](https://huggingface.co/Salesforce/moirai-2.0-R-small)
- **Popularity:** 53 Hugging Face likes · 171,377 recent downloads · licence on record: cc-by-nc-4.0

### Nimbus

**tool-app** · by code-imstillalive (community) · pure-numpy k-NN and gradient-boosted regression trees, plus a HiGHS linear-programming solver params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · active

- **What it does:** Home Assistant integration that learns household load from recorder history, retrains daily, and plans battery and grid dispatch over a rolling horizon with optional stochastic hedging against solar uncertainty.
- **Good at:** Picks whichever of two forecaster families wins on held-out data; compares itself with a perfect-foresight oracle.
- **Weak at:** One author, validated on one reference household; 1.0 not due until about January 2027; no built-in PV forecast; 64-bit hosts only.
- **What people say:** A living side-by-side comparison scores Nimbus against HAEO and EMHASS, with corrections invited as features ship.
- **Links:** [Repo](https://github.com/code-imstillalive/nimbus)
- **Discussion:** [1](https://github.com/code-imstillalive/nimbus/issues/1797)
- **Popularity:** 4 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/code-imstillalive/nimbus/issues/773)

### Open Quartz Solar Forecast

**neural-model** · by Open Climate Fix · gradient-boosted trees (default) and an XGBoost option params · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2024 · maintained

- **What it does:** Site-level PV forecast for 0 to 48 hours from nine weather variables (GFS, ICON or ECMWF via Open-Meteo), solar geometry and system capacity; the default model was trained on PV history from about 25,000 sites.
- **Good at:** pip-installable, CPU-only, MIT licence; open data in and out.
- **Weak at:** Trained on UK data with Met Office weather but inference uses Open-Meteo; no live PV feedback yet; README has unfinished sections and benchmarking is still a TODO.
- **What people say:** The busiest issue is a Google Summer of Code project to connect live Enphase inverter data, showing that using your own measurements is the missing piece for many users.
- **Links:** [Hugging Face](https://huggingface.co/openclimatefix/open-source-quartz-solar-forecast) · [Repo](https://github.com/openclimatefix/open-source-quartz-solar-forecast)
- **Discussion:** [1](https://github.com/openclimatefix/open-source-quartz-solar-forecast/issues/59)
- **Popularity:** 163 GitHub stars · licence on record: mit
- **Discussions that name it:** [1](https://github.com/openclimatefix/open-source-quartz-solar-forecast/pull/170) · [2](https://github.com/openclimatefix/open-source-quartz-solar-forecast/pull/118) · [3](https://github.com/openclimatefix/open-source-quartz-solar-forecast/pull/183) · [4](https://github.com/openclimatefix/open-source-quartz-solar-forecast/pull/288)

### Open-Meteo Solar Forecast (HA integration)

**tool-app** · by rany2 (community) · physics conversion of Open-Meteo irradiance, no machine learning described params · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released unknown · active

- **What it does:** Home Assistant integration that estimates multi-array PV output from Open-Meteo irradiance with damping, horizon shading, tracker types and inverter clipping.
- **Good at:** No API key; multi-array; simple.
- **Weak at:** Inverter clipping is shared or per-array but not both; partial-shading mode experimental; no learning from your history.
- **What people say:** Users like the multi-orientation and horizon-shading additions, but report the forecast dropping to zero by end of day and ask for finer dumping controls and a configurable location after setup.
- **Links:** [Repo](https://github.com/rany2/ha-open-meteo-solar-forecast)
- **Discussion:** [1](https://github.com/rany2/ha-open-meteo-solar-forecast/issues/33) · [2](https://github.com/rany2/ha-open-meteo-solar-forecast/issues/47) · [3](https://github.com/rany2/ha-open-meteo-solar-forecast/issues/59) · [4](https://github.com/rany2/ha-open-meteo-solar-forecast/pull/70)
- **Popularity:** 173 GitHub stars · licence on record: Apache-2.0

### Predbat

**tool-app** · by Trefor Southwell and community · battery plan simulation; method of load and PV prediction not confirmed here params · needs about 1 GB of memory (estimate) · runs on cpu · licence: Copyright Trefor Southwell: free for personal use, no warranty (not a standard open licence); a paid hosted PredBat Cloud exists · released unknown · active

- **What it does:** Home battery prediction and automatic charging for Home Assistant across many inverter brands (GivEnergy, Solis, Huawei, SolarEdge, Tesla Powerwall and others).
- **Good at:** Very large user base and inverter coverage.
- **Weak at:** Non-standard licence; setup is hard enough that the author sells a hosted version; hundreds of open issues.
- **What people say:** A Home Assistant user runs it to manage a home battery, and requests ask for support for more inverters such as Sigenergy.
- **Links:** [Repo](https://github.com/springfall2008/batpred)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44257375) · [2](https://github.com/springfall2008/batpred/issues/2077)
- **Popularity:** 387 GitHub stars
- **Discussions that name it:** [1](https://github.com/springfall2008/batpred/issues/259) · [2](https://github.com/springfall2008/batpred/issues/1206) · [3](https://github.com/springfall2008/batpred/issues/367) · [4](https://github.com/springfall2008/batpred/issues/3051)

### pvlib-python

**library** · by pvlib community (NumFOCUS affiliated) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2013 · active

- **What it does:** Open reference implementations of PV system models: solar position, clear-sky, transposition to the tilted plane, cell temperature, module and inverter models.
- **Good at:** The physics layer under most home forecasters; benchmark-quality code; no ML.
- **Weak at:** Not a forecaster by itself; needs weather inputs.
- **What people say:** Practitioners point to pvlib's solar-position functions as the go-to for PV simulation, and contributors extend it for multi-array systems, tracker slopes and single-diode IV curves.
- **Links:** [Repo](https://github.com/pvlib/pvlib-python)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39031495) · [2](https://github.com/pvlib/pvlib-python/pull/1076) · [3](https://github.com/pvlib/pvlib-python/pull/823) · [4](https://github.com/pvlib/pvlib-python/pull/409)
- **Popularity:** 1,743 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44137041)

### PVNet and open-data-pvnet

**neural-model** · by Open Climate Fix and community · multimodal network over NWP, satellite and PV data (size not stated) params · memory need unknown · runs on nvidia · licence: MIT · released unknown · active

- **What it does:** National-scale solar generation forecasting (starting with the UK); the open-data project rebuilds the pipeline on public NWP such as Met Office UK and GFS plus PVlive generation data.
- **Good at:** Research-grade open pipeline from the group behind the UK national forecast.
- **Weak at:** Aimed at national grids rather than a single roof; open-data variant is volunteer-run and UK-first.
- **Research note (no link, unverified):** No forum thread read for this entry.
- **Links:** [Repo](https://github.com/openclimatefix/open-data-pvnet)
- **Popularity:** 57 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/openclimatefix/open-data-pvnet/pull/125) · [2](https://github.com/openclimatefix/open-data-pvnet/issues/2)

### RoofCast

**tool-app** · by JustAnotherPU (community) · pvlib physics plus nightly per-array calibration over up to eight weather models params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · active

- **What it does:** Pulls forecasts from several Open-Meteo weather models (ICON, ECMWF IFS and AIFS, GFS and others), converts each to PV with pvlib, then calibrates per array, model and lead day against your inverter; outputs Solcast-format sensors that EMHASS and existing cards read unchanged.
- **Good at:** Drop-in for Solcast; self-calibrating; runs as a small container or add-on on a Raspberry Pi; about 350 MB of SQLite.
- **Weak at:** Rough under two weeks of data; needs power (not energy) sensors; European model defaults; a snow day can look like an outage; one author's single-roof validation.
- **What people say:** Backtests found the P10 band was breached far more often than intended and that the member spread did not fix it; a write-up traces the calibration behind those results.
- **Links:** [Repo](https://github.com/JustAnotherPU/roofcast)
- **Discussion:** [1](https://github.com/JustAnotherPU/roofcast/issues/6)
- **Popularity:** 32 GitHub stars · licence on record: MIT

### Solar Forecast ML (SFML)

**tool-app** · by Zara-Toorox · local attention transformer implemented without TensorFlow or PyTorch params · needs about 1 GB of memory (estimate) · runs on cpu · licence: Proprietary, free for personal and educational non-commercial use (not open source; parts protected with PyArmor) · released unknown · active

- **What it does:** A fully local Home Assistant PV forecast: a transformer pre-trained on weather and climate data then adapted to your installation, with weather APIs receiving only coordinates.
- **Good at:** Runs on x86, ARM and Raspberry Pi; keeps learning from your DC production.
- **Weak at:** Not open source and code is obfuscated; needs a DC power reading; AC-coupled battery systems unsupported; setup needs two Home Assistant restarts; claims such as 'first fully local AI forecast' come from the author.
- **What people say:** Users report nightly retraining stuck on a pending candidate shadow evaluation, a model architecture mismatch that blocks training, and a forecast that swung badly after an update.
- **Links:** [Repo](https://github.com/Zara-Toorox/Solar-Forecast-ML)
- **Discussion:** [1](https://github.com/Zara-Toorox/Solar-Forecast-ML/issues/176) · [2](https://github.com/Zara-Toorox/Solar-Forecast-ML/issues/185) · [3](https://github.com/Zara-Toorox/Solar-Forecast-ML/issues/126) · [4](https://github.com/Zara-Toorox/Solar-Forecast-ML/issues/206)
- **Popularity:** 319 GitHub stars
- **Discussions that name it:** [1](https://github.com/Zara-Toorox/Solar-Forecast-ML/issues/69)

### Sundial

**neural-model** · by Tsinghua University (THUML) · 128M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2025-05 · active

- **What it does:** Generative time-series foundation model that samples many probable futures rather than one curve.
- **Good at:** Gives forecast distributions useful for battery or tariff planning.
- **Weak at:** Sampling costs more compute; not tuned for PV.
- **Research note (no link, unverified):** About 56k downloads on the Hub; no field report read.
- **Links:** [Hugging Face](https://huggingface.co/thuml/sundial-base-128m)
- **Popularity:** 82 Hugging Face likes · 56,489 recent downloads · licence on record: apache-2.0

### TimesFM 2.5 (and 3.0)

**neural-model** · by Google Research · 200M (2.5, 231M on the Hub) and about 330M (3.0) params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: 2.5: Apache-2.0; 3.0 weights: non-commercial, non-production only · released 2025-09 · active

- **What it does:** Decoder-only time-series foundation model for zero-shot forecasting with covariates and an optional quantile head.
- **Good at:** Strong general-purpose zero-shot baseline for load; 2.5 weights are Apache-2.0.
- **Weak at:** Version 3.0 weights restrict commercial and production use; no energy-specific tuning.
- **What people say:** A GitHub user reported a dependency conflict between praxis and lingvo when creating the conda environment from the repository.
- **Links:** [Hugging Face](https://huggingface.co/google/timesfm-2.5-200m-pytorch) · [Repo](https://github.com/google-research/timesfm)
- **Discussion:** [1](https://github.com/google-research/timesfm/issues/1)
- **Popularity:** 35,945 GitHub stars · 272 Hugging Face likes · 1,940,161 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/google-research/timesfm/pull/52)

### TiRex

**neural-model** · by NX-AI · small (~35M, per project description) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: NX-AI Community License (custom) · released 2025-05 · active

- **What it does:** xLSTM-based zero-shot forecaster with an ONNX file shipped in the repo.
- **Good at:** Tiny and fast; ONNX export makes edge deployment simple.
- **Weak at:** Custom licence, not OSI; read it before commercial use.
- **What people say:** Coverage presents TiRex as a small, memory-efficient xLSTM forecaster that is also fast. Its successor, TiRex-2, is described as a zero-shot model that accepts covariates and streams updates.
- **Links:** [Hugging Face](https://huggingface.co/NX-AI/TiRex) · [Repo](https://github.com/NX-AI/tirex)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44157546) · [2](https://news.ycombinator.com/item?id=48771927)
- **Popularity:** 313 GitHub stars · 102 Hugging Face likes · 128,863 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “TiRex is a 35M parameter pre-trained time series forecasting model based on xLSTM.” “TiRex is a pre-trained model that performs time series forecasting without requiring any training on your data.” [source](https://huggingface.co/NX-AI/TiRex)
- **Discussions that name it:** [1](https://github.com/NX-AI/tirex/issues/22) · [2](https://github.com/NX-AI/tirex/issues/6)

### Toto (Datadog)

**neural-model** · by Datadog · 151M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2025-04 · active

- **What it does:** Decoder-only time-series foundation model trained heavily on observability metrics.
- **Good at:** Open weights, Apache-2.0, handles many short noisy series.
- **Weak at:** Trained for infrastructure metrics rather than energy; needs a trial against a persistence baseline.
- **Research note (no link, unverified):** About 44k downloads on the Hub; no energy-specific thread read.
- **Links:** [Hugging Face](https://huggingface.co/Datadog/Toto-Open-Base-1.0)
- **Popularity:** 142 Hugging Face likes · 43,013 recent downloads · licence on record: apache-2.0

### SkyGPT

**neural-model** · by Stanford (yuhao-nie) · physics-constrained sky-video prediction model (size not read) params · memory need unknown · runs on nvidia · licence: MIT · released 2024 · stale

- **What it does:** Probabilistic short-term solar forecasting from ground-based sky camera video; research code from the group that released a large sky-image and PV dataset.
- **Good at:** Intra-hour cloud-driven ramps that satellite or NWP products miss.
- **Weak at:** Needs a sky camera; research-only; last update May 2024.
- **Research note (no link, unverified):** No forum thread read for this entry.
- **Links:** [Repo](https://github.com/yuhao-nie/SkyGPT)
- **Popularity:** 78 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Here, we introduce *SkyGPT*, a physics-constrained stochastic video prediction model, to generate plausible future sky videos with diverse cloud motion patterns based on past sky image sequences.” [source](https://github.com/yuhao-nie/SkyGPT)

### SolNet

**neural-model** · by Joris-Dprtr (community) · not stated params · memory need unknown · runs on cpu, nvidia · licence: MIT · released 2025-03 · stale

- **What it does:** Open tool for obtaining a pre-trained deep learning model for solar forecasting that you fine-tune on a new site.
- **Good at:** Transfer-learning approach for sites with little history.
- **Weak at:** Only the repository description was read; last pushed March 2025.
- **Research note (no link, unverified):** No forum thread read for this entry.
- **Links:** [Repo](https://github.com/Joris-Dprtr/SolNet)
- **Popularity:** 21 GitHub stars · licence on record: MIT

## Where to watch

- openclimatefix on GitHub and the Hub
- davidusb-geek/emhass releases
- Home Assistant community forum energy threads and HACS new PV forecast integrations
- open-meteo changelog (solar radiation and AI models)
- pvlib release notes
- r/homeassistant and r/solar
