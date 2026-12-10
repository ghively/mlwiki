# Air quality, wildfire and ocean-wave forecasting

*Family: [Geospatial & earth observation](README.md) · 18 entries · maturity: moving-fast · researched 2026-12-10*

Estimates future air pollution, fire danger, fire spread, smoke or wave height from model fields, sensors, camera images or satellite data.

**Uses:** Daily PM2.5 or NO2 forecast for a city; Correcting low-cost PurpleAir-type sensor readings; Camera-based early smoke detection on a ridge-top Raspberry Pi; Fire-weather index and fire-spread simulation for a landscape; Wave height and period forecasts for surf, boating or coastal engineering

## State of play

This is three loosely related niches. Wildfire detection has the most practical small models: Pyronear publishes Apache-licensed edge software and YOLO smoke detectors that run through ONNX on CPU. Fire behaviour is dominated by classic simulators (ELMFIRE, Cell2Fire, WRF-SFIRE) and index libraries such as cffdrs, with neural spread models mostly research code. Air quality and waves are still led by physics models (GEOS-Chem, WAVEWATCH III) with ML arriving through Microsoft's Aurora fine-tunes for air pollution and ocean waves, and small satellite-based wave estimators. Most open weights here are research releases, so local, regionally calibrated and maintained tooling is thin.

## What's still missing

No small open neural model for local air-quality forecasts or for wave forecasts that runs on a 16 GB card with maintained weights; neural fire-spread models are research code only; the Aurora pollution and wave checkpoints have unverified memory needs.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Aurora air-pollution and ocean-wave checkpoints](#aurora-air-pollution-and-ocean-wave-checkpoints) | neural-model | 6.1 GB | ≤16 GB | nvidia | MIT on the Hub; repo LICENSE.txt, commercial users asked to contact Microsoft | active |
| [Cell2Fire](#cell2fire) | classical-method | 2 GB | ≤16 GB | cpu | GPL-3.0 (README says for research use only) | maintained |
| [cffdrs (R package)](#cffdrs-r-package) | library | 1 GB | ≤16 GB | cpu | GPL-2.0 | maintained |
| [ELMFIRE](#elmfire) | classical-method | ? | ? | cpu | Commons Clause (source-available, no selling); a separate commercial licence exists | active |
| [GEOS-Chem Classic](#geos-chem-classic) | classical-method | ? | ? | cpu | Open source, custom GEOS-Chem licence (GitHub lists it as other) | active |
| [Granite geospatial ocean](#granite-geospatial-ocean) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [OceanSAR-1-wave](#oceansar-1-wave) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [Open-Meteo marine and air-quality APIs](#open-meteo-marine-and-air-quality-apis) | tool-app | ? | ? | cpu | AGPL-3.0 server; data CC BY 4.0; free API for non-commercial use, commercial needs contact | active |
| [Prithvi-EO-2.0-300M-BurnScars](#prithvi-eo-20-300m-burnscars) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [Pyronear pyro-engine](#pyronear-pyro-engine) | library | 2 GB | ≤16 GB | cpu, phone | Apache-2.0 | active |
| [Pyronear YOLO11s smoke detector](#pyronear-yolo11s-smoke-detector) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, phone | AGPL-3.0 (Ultralytics terms) | active |
| [Samudra](#samudra) | neural-model | ? | ? | nvidia | Apache-2.0 | active |
| [US EPA PurpleAir correction equations](#us-epa-purpleair-correction-equations) | classical-method | 0.1 GB | ≤16 GB | cpu, mcu, browser | Published equations (no licence file) | maintained |
| [wavespectra](#wavespectra) | library | 1 GB | ≤16 GB | cpu | MIT | active |
| [WAVEWATCH III](#wavewatch-iii) | classical-method | ? | ? | cpu | Open source (NOAA-EMC custom licence, listed as other) | active |
| [WRF-SFIRE](#wrf-sfire) | classical-method | ? | ? | cpu | Custom WRF-style licence (listed as other) | active |
| [xclim fire-weather indices](#xclim-fire-weather-indices) | library | 1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [pyro-vision](#pyro-vision) | library | 1 GB | ≤16 GB | cpu, phone | Apache-2.0 | stale |

## Entries

### Aurora air-pollution and ocean-wave checkpoints

**neural-model** · by Microsoft Research · 1.3B-class fine-tunes (exact counts not on the pages read) params · needs about 6.1 GB of memory (estimate) · runs on nvidia · licence: MIT on the Hub; repo LICENSE.txt, commercial users asked to contact Microsoft · released 2024-08 · active

- **What it does:** Fine-tuned versions of the Aurora foundation model: a 0.4 degree air-pollution model on CAMS data and a 0.25 degree wave model on HRES-WAM data, loaded through the aurora package.
- **Good at:** Open weights for global pollution and wave fields from one codebase.
- **Weak at:** Docs state no memory requirement, the full models are large, and the README says the code has not been tested for non-academic use; a 16 GB fit is unverified. Needs ERA5/CAMS-style inputs and static fields.
- **What people say:** Open threads in the repo ask for input-data recommendations for v1.5 and report that an interrupted rollout leaves noise accumulation switched on. Only the small pretrained weather checkpoint is a roughly 500 MB download.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/aurora) · [Repo](https://github.com/microsoft/aurora) · [Home](https://microsoft.github.io/aurora/models.html)
- **Discussion:** [1](https://github.com/microsoft/aurora/issues/207) · [2](https://github.com/microsoft/aurora/issues/200)
- **Popularity:** 1,052 GitHub stars · 67 Hugging Face likes · licence on record: mit

### Cell2Fire

**classical-method** · by Cell2Fire team (Pais et al.) · needs about 2 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 (README says for research use only) · released 2019 · maintained

- **What it does:** Cell-based forest-fire growth simulator with fuel models for the Canadian and US systems and a Python/C++ interface.
- **Good at:** Open, fast cell simulator for research and landscape scenarios.
- **Weak at:** Marked research-only; fewer operational integrations than ELMFIRE.
- **What people say:** A macOS arm64 user could not get it to compile on an M2 Max, because the resources sit in non-standard locations on that platform.
- **Links:** [Repo](https://github.com/cell2fire/Cell2Fire)
- **Discussion:** [1](https://github.com/cell2fire/Cell2Fire/issues/122)
- **Popularity:** 88 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Cell2Fire is a new cell-based forest and wildland landscape fire spread simulator.” [source](https://github.com/cell2fire/Cell2Fire)

### cffdrs (R package)

**library** · by Canadian Forest Service community · needs about 1 GB of memory (estimate) · runs on cpu · licence: GPL-2.0 · released 2020 · maintained

- **What it does:** Computes the Canadian Fire Weather Index (FWI) and Fire Behaviour Prediction (FBP) components from weather and fuel inputs.
- **Good at:** Standard fire-danger indices with no training data needed.
- **Weak at:** Rule-based; needs good weather inputs; R only.
- **What people say:** A user reports a performance fix that replaced ifelse calls and pre-allocated the fwi output made their test run markedly faster. Other reports include a bug where a supplied ISI is ignored in the FBP calculation, and a question about RSI for M3/M4 fuel types.
- **Links:** [Repo](https://github.com/cffdrs/cffdrs_r)
- **Discussion:** [1](https://github.com/cffdrs/cffdrs_r/pull/42) · [2](https://github.com/cffdrs/cffdrs_r/issues/62) · [3](https://github.com/cffdrs/cffdrs_r/issues/47)
- **Popularity:** 23 GitHub stars · licence on record: GPL-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “This project provides a group of new functions to calculate the outputs of the two main components of the Canadian Forest Fire Danger Rating System (CFFDRS) Van Wagner and Pickett (1985) at various time scales: the Fire Weather Index (FWI) System Wan Wagner (1985) and the Fire Behaviour Prediction (FBP) System Forestry Canada Fire Danger Group (1992).” [source](https://github.com/cffdrs/cffdrs_r)
- **Discussions that name it:** [1](https://github.com/cffdrs/cffdrs_r/pull/41)

### ELMFIRE

**classical-method** · by Chris Lautenberger / Cloudfire · memory need unknown · runs on cpu · licence: Commons Clause (source-available, no selling); a separate commercial licence exists · released 2023 · active

- **What it does:** Fortran wildfire spread model using Rothermel and CFFDRS surface spread with level-set front tracking; used for real-time forecasts, burn-probability Monte Carlo and ember spotting.
- **Good at:** Operationally used in US fire forecasting (Pyrecast); runs from a laptop to a cluster.
- **Weak at:** Not a standard open-source licence; Linux and Fortran toolchain; configuration via namelist files.
- **What people say:** Issue tracker shows spotting-model bug fixes and a verification suite in the 1.1 line.
- **Links:** [Repo](https://github.com/lautenberger/elmfire)
- **Discussion:** [1](https://github.com/lautenberger/elmfire/issues/125)
- **Popularity:** 75 GitHub stars
- **Discussions that name it:** [1](https://github.com/lautenberger/elmfire/issues/16) · [2](https://github.com/lautenberger/elmfire/issues/34) · [3](https://github.com/lautenberger/elmfire/issues/111)

### GEOS-Chem Classic

**classical-method** · by GEOS-Chem community (Harvard, WashU and others) · memory need unknown · runs on cpu · licence: Open source, custom GEOS-Chem licence (GitHub lists it as other) · released 2018 · active

- **What it does:** Global atmospheric chemistry and transport model that simulates pollutants such as ozone, NO2 and aerosols; the Classic configuration runs on a single node or workstation.
- **Good at:** The scientific reference for air-pollution modelling; coarse global runs are possible without a cluster.
- **Weak at:** Needs meteorological input data in the tens to hundreds of GB and Fortran build skills; not an ML tool.
- **Research note (no link, unverified):** Active (pushed Dec 2026).
- **Links:** [Repo](https://github.com/geoschem/GCClassic)
- **Popularity:** 30 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “GEOS-Chem is a global 3-D model of atmospheric chemistry driven by meteorological input from the Goddard Earth Observing System (GEOS) of the NASA Global Modeling and Assimilation Office.” [source](https://github.com/geoschem/GCClassic)
- **Discussions that name it:** [1](https://github.com/geoschem/GCClassic/pull/24) · [2](https://github.com/geoschem/GCClassic/pull/86) · [3](https://github.com/geoschem/GCClassic/pull/62) · [4](https://github.com/geoschem/GCClassic/issues/43)

### Granite geospatial ocean

**neural-model** · by IBM and STFC · unknown params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-09 · active

- **What it does:** A masked-autoencoder ViT foundation model pretrained on Sentinel-3 OLCI and SLSTR ocean-colour imagery. It is meant to be fine-tuned for ocean monitoring tasks, with a published example for phytoplankton primary production.
- **Good at:** Fine-tuning on ocean-colour imagery through the TerraTorch toolkit, using a published notebook as a starting point.
- **Weak at:** Trained on a narrow set of ocean-colour bands, so it is not a general wave or weather forecaster.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-geospatial-ocean) · [Paper](https://arxiv.org/abs/2509.21273) · [Home](https://huggingface.co/ibm-granite/granite-geospatial-ocean)

### OceanSAR-1-wave

**neural-model** · by Galeio · about 23.6M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2025-04 · maintained

- **What it does:** Linear regression head on the OceanSAR-1 vision backbone that estimates significant wave height from 256x256 VV Sentinel-1 Wave Mode SAR images.
- **Good at:** Small enough for CPU and gives wave height from free Sentinel-1 satellite data.
- **Weak at:** Satellite imagery only: no forecast, just current-state estimation; the card's usage snippet points at the base repo.
- **Research note (no link, unverified):** Few downloads (about 29) and 2 likes.
- **Links:** [Hugging Face](https://huggingface.co/galeio-research/OceanSAR-1-wave)
- **Family** (as declared on Hugging Face): fine-tuned from [galeio-research/OceanSAR-1](https://huggingface.co/galeio-research/OceanSAR-1)
- **Popularity:** 2 Hugging Face likes · 29 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “OceanSAR-1-wave is a linear probing head for significant wave height (SWH) prediction built on top of the OceanSAR-1 foundation model.” [source](https://huggingface.co/galeio-research/OceanSAR-1-wave)
- **When to use it, from the project's page** (picked by a model, not rewritten): “This model is designed for significant wave height prediction from SAR imagery over ocean surfaces.” [source](https://huggingface.co/galeio-research/OceanSAR-1-wave)

### Open-Meteo marine and air-quality APIs

**tool-app** · by Open-Meteo · memory need unknown · runs on cpu · licence: AGPL-3.0 server; data CC BY 4.0; free API for non-commercial use, commercial needs contact · released 2021 · active

- **What it does:** Self-hostable weather API whose product list includes Marine Forecast and Air Quality endpoints, fetched remotely and cached or downloaded into a local database.
- **Good at:** No-key HTTP access to wave and pollutant forecasts; can be self-hosted with Docker.
- **Weak at:** The page read gives no variable-level detail or hardware requirements for these endpoints; commercial use restricted on the public API.
- **Research note (no link, unverified):** Over 6,700 GitHub stars; the page asks for fair use above 10,000 requests a day.
- **Links:** [Repo](https://github.com/open-meteo/open-meteo) · [Home](https://open-meteo.com/)
- **Popularity:** 6,764 GitHub stars · licence on record: AGPL-3.0

### Prithvi-EO-2.0-300M-BurnScars

**neural-model** · by IBM and NASA · 300M params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2025-02 · maintained

- **What it does:** Fine-tune of Prithvi-EO-2.0 that segments burned area on 512x512 six-band HLS (Landsat/Sentinel-2 harmonised) chips; run with TerraTorch.
- **Good at:** Post-fire burned-area mapping with a permissive licence.
- **Weak at:** Fine-tuned on about 800 continental-US chips and evaluated on single timestamps; elsewhere expect retraining.
- **Research note (no link, unverified):** Hub shows several thousand downloads and community re-uploads that reproduce the fine-tuning.
- **Links:** [Hugging Face](https://huggingface.co/ibm-nasa-geospatial/Prithvi-EO-2.0-300M-BurnScars)
- **Popularity:** 7 Hugging Face likes · 2,991 recent downloads · licence on record: apache-2.0

### Pyronear pyro-engine

**library** · by Pyronear · n/a (runs ONNX detectors) params · needs about 2 GB of memory (estimate) · runs on cpu, phone · licence: Apache-2.0 · released 2020 · active

- **What it does:** Edge software that runs a wildfire-smoke model on camera frames, controls cameras (Reolink, Hikvision, RTSP and others) and sends alerts to the Pyronear API; an optional temporal service reduces false alarms.
- **Good at:** Runs on a Raspberry Pi class device with ONNX Runtime; open end to end including cameras and alerts.
- **Weak at:** Needs a camera network and the Pyronear alert API; the tracker shows startup and upload failures when the API is unreachable and autofocus loops.
- **What people say:** Open issues include the engine exiting when the alert API is unreachable, failed uploads skipping frame analysis, and autofocus re-triggering every round. About 20 stars, very active development.
- **Links:** [Repo](https://github.com/pyronear/pyro-engine)
- **Discussion:** [1](https://github.com/pyronear/pyro-engine/issues/493) · [2](https://github.com/pyronear/pyro-engine/issues/494) · [3](https://github.com/pyronear/pyro-engine/issues/495)
- **Popularity:** 21 GitHub stars · licence on record: Apache-2.0

### Pyronear YOLO11s smoke detector

**neural-model** · by Pyronear · YOLO11s (count not stated) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: AGPL-3.0 (Ultralytics terms) · released 2026-04 · active

- **What it does:** YOLO11s early wildfire-smoke detector at 1024x1024, with ONNX (CPU), NCNN and PyTorch weights, trained on the pyro-dataset.
- **Good at:** Small, CPU-runnable, purpose-built for faint distant smoke from tower cameras.
- **Weak at:** AGPL obligations for deployments; no published classes or precision/recall on the card; false alarms from fog and clouds are the usual field problem.
- **Research note (no link, unverified):** Card gives conf=0.2 and iou=0.01 recommended settings without justification and says no Inference Provider hosts it.
- **Links:** [Hugging Face](https://huggingface.co/pyronear/yolo11s_sensitive-detector)
- **Popularity:** 3 Hugging Face likes · licence on record: agpl-3.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Pyronear YOLO model for early wildfire smoke detection.” [source](https://huggingface.co/pyronear/yolo11s_sensitive-detector)

### Samudra

**neural-model** · by M2LInES (NYU and partners) · not stated params · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2024 · active

- **What it does:** Global ocean emulator that reproduces sea-surface height, currents, temperature and salinity through depth, imitating a climate-model ocean component.
- **Good at:** Orders-of-magnitude cheaper than running the ocean model; free-tier Colab GPU quickstart.
- **Weak at:** An ocean-state emulator, not a wave forecaster; no released weights listed in the repo releases.
- **Research note (no link, unverified):** Active (pushed Dec 2026) but small, ~30 stars.
- **Links:** [Repo](https://github.com/m2lines/Samudra) · [Paper](https://arxiv.org/abs/2412.03795)
- **Popularity:** 30 GitHub stars · licence on record: Apache-2.0

### US EPA PurpleAir correction equations

**classical-method** · by US EPA (Barkjohn et al. and follow-ups) · needs about 0.1 GB of memory (estimate) · runs on cpu, mcu, browser · licence: Published equations (no licence file) · released 2021 · maintained

- **What it does:** Simple regression formulae (using relative humidity and temperature) that convert raw low-cost PurpleAir PM2.5 readings to values closer to regulatory monitors.
- **Good at:** Trivial to run on any device, widely used on public air-quality maps.
- **Weak at:** Calibrated for US conditions and one sensor family; high-smoke episodes need the extended form.
- **Research note (no link, unverified):** Described from the published method.
- **Links:** [Home](https://www.epa.gov/air-sensor-toolbox/)

### wavespectra

**library** · by wavespectra community · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2019 · active

- **What it does:** Python library for reading, converting and analysing ocean wave spectra (partitioning, spectral moments, plotting) from models and buoys.
- **Good at:** Standard wave-spectrum tooling for post-processing model output.
- **Weak at:** Analysis only, not a forecaster.
- **What people say:** Recent merged fixes cover spectral peak definition and PTM5 partition bugs, showing a careful maintainer. ~120 stars.
- **Links:** [Repo](https://github.com/wavespectra/wavespectra)
- **Discussion:** [1](https://github.com/wavespectra/wavespectra/issues/180)
- **Popularity:** 116 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Wavespectra is a powerful, open-source Python library built on top of xarray_ for working with ocean wave spectral data.” “It provides comprehensive tools for reading, analysing, manipulating, and visualising wave spectra from various sources including numerical models and buoy observations.” [source](https://github.com/wavespectra/wavespectra)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It provides comprehensive tools for reading, analysing, manipulating, and visualising wave spectra from various sources including numerical models and buoy observations.” [source](https://github.com/wavespectra/wavespectra)
- **Discussions that name it:** [1](https://github.com/wavespectra/wavespectra/issues/79)

### WAVEWATCH III

**classical-method** · by NOAA EMC · memory need unknown · runs on cpu · licence: Open source (NOAA-EMC custom licence, listed as other) · released 2019 · active

- **What it does:** The standard spectral ocean-wave model behind NOAA's global wave forecasts; forces on winds and computes wave height, period and direction.
- **Good at:** Physically based wave forecasting at any resolution you can afford.
- **Weak at:** Fortran/NetCDF stack with domain setup expertise; fine grids need a cluster.
- **What people say:** Active production repo; open issues are code and diagnostics changes rather than usability complaints. ~370 stars.
- **Links:** [Repo](https://github.com/NOAA-EMC/WW3)
- **Discussion:** [1](https://github.com/NOAA-EMC/WW3/issues/1657)
- **Popularity:** 366 GitHub stars
- **Discussions that name it:** [1](https://github.com/NOAA-EMC/WW3/issues/879) · [2](https://news.ycombinator.com/item?id=14597846)

### WRF-SFIRE

**classical-method** · by OpenWFM (Univ. of Colorado Denver and partners) · memory need unknown · runs on cpu · licence: Custom WRF-style licence (listed as other) · released 2019 · active

- **What it does:** Coupled weather-fire model: the WRF atmosphere model with a fire-spread module so fire and wind influence each other.
- **Good at:** Research-grade fire-atmosphere coupling.
- **Weak at:** A full atmospheric model; heavy build and compute for realistic domains.
- **Research note (no link, unverified):** Pushed Nov 2026.
- **Links:** [Repo](https://github.com/openwfm/WRF-SFIRE)
- **Popularity:** 64 GitHub stars
- **Discussions that name it:** [1](https://github.com/openwfm/WRF-SFIRE/issues/18) · [2](https://github.com/openwfm/WRF-SFIRE/issues/16) · [3](https://github.com/openwfm/WRF-SFIRE/issues/50) · [4](https://github.com/openwfm/WRF-SFIRE/issues/32) · [5](https://github.com/openwfm/WRF-SFIRE/issues/10)

### xclim fire-weather indices

**library** · by Ouranos · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2018 · active

- **What it does:** xarray-based library of climate indicators; among them are fire-weather (FWI) computations that work on gridded model output.
- **Good at:** Fire-danger indicators on large gridded datasets, with units and metadata handling.
- **Weak at:** A broad climate library rather than a fire tool; fire indices are a small corner.
- **Research note (no link, unverified):** Pushed Dec 2026; ~400 stars.
- **Links:** [Repo](https://github.com/Ouranosinc/xclim)
- **Popularity:** 412 GitHub stars · licence on record: Apache-2.0

### pyro-vision

**library** · by Pyronear · needs about 1 GB of memory (estimate) · runs on cpu, phone · licence: Apache-2.0 · released 2019 · stale

- **What it does:** Older PyTorch/ONNX vision library from Pyronear with ResNet, MobileNet and RexNet classifiers for wildfire frames; run on a Raspberry Pi.
- **Good at:** Tiny classifiers that run on very cheap hardware.
- **Weak at:** Last push April 2024; replaced by the YOLO detectors in pyro-engine.
- **Research note (no link, unverified):** Hub classifiers from 2022 show only dozens to a few hundred downloads.
- **Links:** [Hugging Face](https://huggingface.co/pyronear/rexnet1_0x) · [Repo](https://github.com/pyronear/pyro-vision)
- **Popularity:** 65 GitHub stars · 374 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/pyronear/pyro-vision/pull/121) · [2](https://github.com/pyronear/pyro-vision/pull/66) · [3](https://github.com/pyronear/pyro-vision/pull/86) · [4](https://github.com/pyronear/pyro-vision/pull/78)

## Where to watch

- github.com/pyronear
- github.com/microsoft/aurora
- Open-Meteo
- NOAA-EMC/WW3
- geoschem
- r/wildfire
- r/airquality
- r/surfing (wave forecast tools)
