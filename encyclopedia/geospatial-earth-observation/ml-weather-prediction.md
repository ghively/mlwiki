# ML weather prediction

*Family: [Geospatial & earth observation](README.md) · 31 entries · maturity: moving-fast · researched 2026-12-10*

Neural networks that forecast global or regional weather (or short-term rain) from today's atmospheric state, in seconds to minutes on one GPU instead of hours on a supercomputer.

**Uses:** Local and regional forecasts without a supercomputer; Energy and solar planning inputs; Ensembles and tropical cyclone tracks; Radar-based rain nowcasting; Downscaling coarse forecasts to local scale

## State of play

Operational AI forecasting is real: ECMWF runs AIFS Single and AIFS ENS (version 2 went live on 12 May 2026 with wave and snow variables, CC-BY-4.0 weights of about 1 GB and 2.5 GB), and Google DeepMind's WeatherNext 2 and Cyclones models have open code and weights. The biggest recent change is licensing: on 6 August 2026 the DeepMind weights (GraphCast, GenCast, WeatherNext) moved to CC BY 4.0 and commercial use is now allowed. Memory is the dividing line for small hardware. The 1-degree GraphCast_small and WeatherNext Cyclones Mini models fit a 16 GB card, community patches claim the 0.25-degree GraphCast fits in about 8 GB and WeatherNext 2 in about 6.4 GiB per step, while Microsoft's Aurora needs roughly 40 GB for inference per its maintainers, so only its small debugging checkpoint fits. Older open models such as Pangu-Weather (non-commercial), FuXi and ClimaX are no longer where the action is, and ECMWF's ai-models runner now says it is unmaintained in favour of the Anemoi framework. For short-range rain, classical optical-flow nowcasting (pysteps) is still the dependable open option, and the DGMR radar model ships only sample-trained weights. Most people who just want AI forecasts use the data feeds (ECMWF open data, Open-Meteo) rather than running a model. Two additions worth knowing: Ai2 ACE2 (Apache-2.0) targets cheap long climate-scale emulation rather than daily forecasts, and Aardvark Weather (CC0) tries to skip the data-assimilation step entirely. Classical tooling (MetPy, wradlib, pysteps) is still how most people read radar and turn model output into numbers.

## What's still missing

The research could not confirm what GPU memory AIFS, FourCastNet 3, GenCast and NeuralGCM need on a 16 GB card, and no small model gives trustworthy convective rain nowcasts from satellite imagery alone. A trusted, maintained 16 GB recipe for AIFS with chunked inference would be the most useful missing piece.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Aardvark Weather](#aardvark-weather) | neural-model | ? | ? | nvidia | CC0-1.0 | maintained |
| [ACE2 (Ai2 Climate Emulator)](#ace2-ai2-climate-emulator) | neural-model | 2.2 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [Anemoi (anemoi-core and anemoi-inference)](#anemoi-anemoi-core-and-anemoi-inference) | library | ? | ? | nvidia, cpu | Apache-2.0 | active |
| [Aurora (small pretrained checkpoint)](#aurora-small-pretrained-checkpoint) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | MIT on the Hub; the GitHub repo points to a LICENSE.txt and asks commercial users to contact Microsoft | active |
| [CorrDiff](#corrdiff) | neural-model | 3.3 GB | ≤16 GB | nvidia | OpenMDW-1.1 on the era5-hrrr checkpoint | active |
| [Earth2Studio](#earth2studio) | library | ? | ? | nvidia | Apache-2.0 (individual checkpoints have their own terms) | active |
| [earthkit-data](#earthkit-data) | library | ? | ? | cpu | unknown | active |
| [earthkit-transforms](#earthkit-transforms) | library | ? | ? | cpu | unknown | active |
| [ECMWF AIFS ENS v2](#ecmwf-aifs-ens-v2) | neural-model | 3.1 GB | ≤16 GB | nvidia | CC-BY-4.0 | active |
| [ECMWF AIFS Single v2](#ecmwf-aifs-single-v2) | neural-model | 1.2 GB | ≤16 GB | nvidia | CC-BY-4.0 | active |
| [Faster-WeatherNext](#faster-weathernext) | tool-app | 8 GB | ≤16 GB | nvidia | Apache-2.0 (downloads the CC BY 4.0 weights without redistributing them) | active |
| [FourCastNet 3 (and Makani)](#fourcastnet-3-and-makani) | neural-model | 3.4 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [FuXi (and FuXi-2.1)](#fuxi-and-fuxi-21) | neural-model | ? | ? | nvidia, cpu | not stated on the repo page; check before use | maintained |
| [GenCast (WeatherNext Gen)](#gencast-weathernext-gen) | neural-model | ? | ? | nvidia | Apache-2.0 code; weights CC BY 4.0 since 6 August 2026 | maintained |
| [GraphCast and GraphCast_small](#graphcast-and-graphcast_small) | neural-model | 16 GB | ≤16 GB | nvidia | Apache-2.0 code; weights CC BY 4.0 since 6 August 2026 (earlier terms were non-commercial) | maintained |
| [GraphCast-Lite](#graphcast-lite) | neural-model | 8 GB | ≤16 GB | nvidia | BSD-3-Clause (code); built on the DeepMind weights | active |
| [Herbie](#herbie) | library | ? | ? | cpu | MIT | active |
| [MetPy](#metpy) | library | 1 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [NeuralGCM](#neuralgcm) | neural-model | ? | ? | nvidia, cpu | Apache-2.0 code; weights CC BY-SA 4.0 | active |
| [Open-Meteo](#open-meteo) | tool-app | ? | ? | cpu | Server code AGPL-3.0; API free for non-commercial use, data CC BY 4.0, over 10,000 requests a day needs contact | active |
| [Prithvi WxC](#prithvi-wxc) | neural-model | ? | ? | nvidia | CDLA-Permissive-2.0 | maintained |
| [pysteps](#pysteps) | classical-method | 2 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [WeatherNext 2 and WeatherNext Cyclones (incl. Mini)](#weathernext-2-and-weathernext-cyclones-incl-mini) | neural-model | 16 GB | ≤16 GB | nvidia | Apache-2.0 for code; weights CC BY 4.0 (commercial use allowed) | active |
| [wradlib](#wradlib) | library | 1 GB | ≤16 GB | cpu | MIT-style (GitHub lists it as other; read the LICENSE file) | active |
| [ai-models (ECMWF-lab)](#ai-models-ecmwf-lab) | library | ? | ? | nvidia, cpu | Apache-2.0 (model weights have their own, sometimes non-commercial, terms) | superseded |
| [ArchesWeather](#archesweather) | neural-model | ? | ? | nvidia | BSD (Hub card tag) | superseded |
| [ClimaX](#climax) | neural-model | 0.5 GB | ≤16 GB | nvidia | MIT | superseded |
| [DGMR (deep generative model of radar) PyTorch port](#dgmr-deep-generative-model-of-radar-pytorch-port) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | MIT | stale |
| [ECMWF AIFS Single v1.1](#ecmwf-aifs-single-v11) | neural-model | 1.2 GB | ≤16 GB | nvidia | CC-BY-4.0 | superseded |
| [FengWu](#fengwu) | neural-model | ? | ? | nvidia | no licence file shown on the GitHub repo | stale |
| [Pangu-Weather](#pangu-weather) | neural-model | ? | ? | nvidia, cpu | CC BY-NC-SA 4.0 (commercial use forbidden) | stale |

## Entries

### Aardvark Weather

**neural-model** · by University of Cambridge / Alan Turing Institute · memory need unknown · runs on nvidia · licence: CC0-1.0 · released 2024-06 · maintained

- **What it does:** End-to-end data-driven weather system that ingests raw observations and produces forecasts without a traditional analysis step.
- **Good at:** Open code under CC0 and demonstrates the observation-to-forecast idea on modest compute.
- **Weak at:** Repo last pushed May 2025; research code rather than a packaged tool.
- **Research note (no link, unverified):** About 227 stars.
- **Links:** [Repo](https://github.com/anna-allen/aardvark-weather-public)
- **Popularity:** 227 GitHub stars · licence on record: CC0-1.0

### ACE2 (Ai2 Climate Emulator)

**neural-model** · by Allen Institute for AI · n/a (spherical Fourier neural operator) params · needs about 2.2 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-11 · active

- **What it does:** Fast ML emulator of the atmosphere that runs weather to multi-decade climate rollouts; ERA5-trained and SHiELD-trained checkpoints plus the fme training package.
- **Good at:** Stable long rollouts that conserve quantities; open weights, code and forcing data under Apache-2.0.
- **Weak at:** Aimed at climate-scale emulation more than daily forecasting; the repo does not state GPU memory; data and forcing downloads are large.
- **Research note (no link, unverified):** Repo was pushed the same day as this check and the ERA5 checkpoint has about 1,000 downloads.
- **Links:** [Hugging Face](https://huggingface.co/allenai/ACE2-ERA5) · [Repo](https://github.com/ai2cm/ace)
- **Popularity:** 264 GitHub stars · 20 Hugging Face likes · 997 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Ai2 Climate Emulator (ACE) is a family of models designed to simulate atmospheric variability from the time scale of days to centuries.” [source](https://huggingface.co/allenai/ACE2-ERA5)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Disclaimer: ACE models are research tools and should not be used for operational climate predictions.” [source](https://huggingface.co/allenai/ACE2-ERA5)

### Anemoi (anemoi-core and anemoi-inference)

**library** · by ECMWF and European met services · memory need unknown · runs on nvidia, cpu · licence: Apache-2.0 · released 2024-07 · active

- **What it does:** The open toolkit behind AIFS: build datasets, graphs, train and run data-driven weather models; anemoi-inference runs published checkpoints from a YAML file.
- **Good at:** The supported route to run AIFS; modular; growing set of national models.
- **Weak at:** Inference docs are marked work-in-progress; the tracker shows frequent PyTorch version pinning problems on HPC systems.
- **What people say:** Most-discussed issues are about PyTorch version restrictions on HPC clusters, dataset-versus-graph mesh mismatches that fail late, and transfer-learning checkpoint loading.
- **Links:** [Repo](https://github.com/ecmwf/anemoi-core)
- **Discussion:** [1](https://github.com/ecmwf/anemoi-core/issues/560) · [2](https://github.com/ecmwf/anemoi-core/issues/674)
- **Popularity:** 180 GitHub stars · licence on record: Apache-2.0

### Aurora (small pretrained checkpoint)

**neural-model** · by Microsoft Research · small pretrained checkpoint about 450 MB; the full models are 1.3B-class params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT on the Hub; the GitHub repo points to a LICENSE.txt and asks commercial users to contact Microsoft · released 2024-08 · active

- **What it does:** Foundation model for the Earth system (weather, waves, air pollution). Only the small checkpoint, which the docs say is for debugging, is realistic on small hardware.
- **Good at:** Published in Nature; many task variants (0.1 degree, air pollution, waves, Aurora 1.5 and ensemble) for people with big GPUs.
- **Weak at:** Maintainers say inference should run on about 40 GB and training within 80 GB, so the useful models do not fit 16 GB; users report out-of-memory errors even on 80 GB cards and unstable air-pollution rollouts.
- **What people say:** Issues ask how to run such a memory-intensive model, report out-of-memory on A800 80 GB, and describe NaNs or value explosions in long air-pollution rollouts.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/aurora) · [Repo](https://github.com/microsoft/aurora) · [Paper](https://doi.org/10.1038/s41586-025-09005-y)
- **Discussion:** [1](https://github.com/microsoft/aurora/issues/174) · [2](https://github.com/microsoft/aurora/issues/165) · [3](https://github.com/microsoft/aurora/issues/183)
- **Popularity:** 1,052 GitHub stars · 67 Hugging Face likes · licence on record: mit
- **Discussions that name it:** [1](https://github.com/microsoft/aurora/pull/202) · [2](https://github.com/microsoft/aurora/pull/199) · [3](https://github.com/microsoft/aurora/pull/128) · [4](https://github.com/microsoft/aurora/pull/36)

### CorrDiff

**neural-model** · by NVIDIA · diffusion downscaling checkpoints (sizes not read) params · needs about 3.3 GB of memory (estimate) · runs on nvidia · licence: OpenMDW-1.1 on the era5-hrrr checkpoint · released 2026-09 · active

- **What it does:** Generative downscaling from coarse ERA5-scale fields to kilometre-scale regional weather (ERA5 to HRRR, COSMO and CMIP6 variants on the Hub).
- **Good at:** Local-scale detail for regional users; open checkpoints.
- **Weak at:** Diffusion sampling is costly; region-specific.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/corrdiff-era5-hrrr)
- **Popularity:** 1 Hugging Face likes · 219 recent downloads · licence on record: openmdw-1.1
- **How it works, from the project's page** (picked by a model, not rewritten): “It predicts 99 state variables at km scale over the Continental United States (CONUS) from coarse global ERA5 reanalysis, with dense vertical resolution in the atmospheric boundary layer.” [source](https://huggingface.co/nvidia/corrdiff-era5-hrrr)

### Earth2Studio

**library** · by NVIDIA · memory need unknown · runs on nvidia · licence: Apache-2.0 (individual checkpoints have their own terms) · released 2024-05 · active

- **What it does:** Framework with a zoo of prognostic, diagnostic and data-assimilation models behind one API for running AI weather and climate models.
- **Good at:** One interface across many models; includes data fetchers.
- **Weak at:** Each checkpoint carries separate licence terms you must check.
- **What people say:** The community WeatherNext patch notes that Earth2Studio's WeatherNext wrapper has to pin a git URL because the official package is not on PyPI.
- **Links:** [Repo](https://github.com/NVIDIA/earth2studio)
- **Discussion:** [1](https://github.com/google-deepmind/weathernext/issues/223)
- **Popularity:** 1,273 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46772016) · [2](https://github.com/NVIDIA/earth2studio/pull/723) · [3](https://github.com/NVIDIA/earth2studio/pull/733) · [4](https://github.com/NVIDIA/earth2studio/pull/1257) · [5](https://github.com/NVIDIA/earth2studio/pull/730) · [6](https://github.com/NVIDIA/earth2studio/pull/912)

### earthkit-data

**library** · by ECMWF · memory need unknown · runs on cpu · licence: unknown · released 2026-06 · active

- **What it does:** A Python library that gives one interface to read, convert and handle geospatial and meteorological data in many file formats. It is part of the earthkit family that ECMWF launched as version 1.0.
- **Good at:** Uniform access to gridded weather and climate data in several formats, as its package summary describes.
- **Weak at:** It is a data layer only and does not run any forecast model.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/ecmwf/earthkit-data/) · [Home](https://earthkit-data.readthedocs.io/)

### earthkit-transforms

**library** · by ECMWF · memory need unknown · runs on cpu · licence: unknown · released 2026-06 · active

- **What it does:** A Python library of aggregation, analysis and transformation tools for meteorological and climate data on arbitrary dimensions. Version 1.0.0 is part of the earthkit 1.0 release.
- **Good at:** Aggregations and climatology calculations on gridded data, with a stable interface promised across the 1.x series.
- **Weak at:** It only transforms data and needs a separate data library to read and write files.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://earthkit-transforms.readthedocs.io/en/stable/release-notes/version_1.0_updates.html)

### ECMWF AIFS ENS v2

**neural-model** · by ECMWF · 2.55 GB checkpoint (CRPS-trained ensemble model) params · needs about 3.1 GB of memory (estimate) · runs on nvidia · licence: CC-BY-4.0 · released 2026-01 · active

- **What it does:** ECMWF's operational AI ensemble: many perturbed forecast members for probabilistic outputs, trained with a CRPS loss.
- **Good at:** Native probabilistic forecasts with open weights.
- **Weak at:** Larger than the single-run model; hardware requirement unpublished on the card.
- **What people say:** One thread reports that AIFS ENS 2.0 fails with the ERA5 complete reanalysis dataset while v1.0 worked, and the maintainer attributes it to checkpoint metadata that sets a default stream, advising that the stream be set in the input configuration.
- **Links:** [Hugging Face](https://huggingface.co/ecmwf/aifs-ens-2.0)
- **Discussion:** [1](https://huggingface.co/ecmwf/aifs-ens-2.0/discussions/1)
- **Popularity:** 8 Hugging Face likes · 3,844 recent downloads · licence on record: cc-by-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The AIFS is ECMWF's Artificial Intelligence Forecasting System.” “It is run operationally by ECMWF, generating a 51-member 15-day (6-hourly) global forecast four times per day.” “AIFS ENS v2 is based on a graph neural network (GNN) encoder and decoder, and a sliding window transformer processor.” [source](https://huggingface.co/ecmwf/aifs-ens-2.0)

### ECMWF AIFS Single v2

**neural-model** · by ECMWF · graph neural network encoder/decoder with a sliding-window transformer processor (994 MB checkpoint) params · needs about 1.2 GB of memory (estimate) · runs on nvidia · licence: CC-BY-4.0 · released 2026-01 · active

- **What it does:** ECMWF's operational data-driven global forecast: one 15-day, 6-hourly run four times a day, now with 11 wave variables, snow and 10 hPa levels. The checkpoint is open and runs with anemoi-inference; the forecast outputs are also free on ECMWF open data.
- **Good at:** Official open weights from a national weather centre; wave and snow outputs; the same model also served through third-party APIs.
- **Weak at:** Hardware needed to run it yourself is not stated on the card (it was trained on 16 GH200 GPUs) so a 16 GB fit is unverified; needs ECMWF initial conditions; known issues are listed on an ECMWF Confluence page.
- **What people say:** Hub threads for v1.1 are about flash-attn install errors on Colab and difficulty running inference; v2's discussion page is empty. RoofCast and the Open-Meteo ecosystem list AIFS among the weather models they consume as data.
- **Links:** [Hugging Face](https://huggingface.co/ecmwf/aifs-single-2.0) · [Repo](https://github.com/ecmwf/anemoi-inference)
- **Discussion:** [1](https://huggingface.co/ecmwf/aifs-single-1.1/discussions/10) · [2](https://huggingface.co/ecmwf/aifs-single-1.1/discussions/5)
- **Popularity:** 45 GitHub stars · 22 Hugging Face likes · 1,905 recent downloads · licence on record: cc-by-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The AIFS is ECMWF's Artificial Intelligence Forecasting System.” “It is run operationally by ECMWF, generating a single 15-day (6-hourly) global forecast four times per day.” “AIFS Single v2 is based on a graph neural network (GNN) encoder and decoder, and a sliding window transformer processor.” [source](https://huggingface.co/ecmwf/aifs-single-2.0)
- **When to use it, from the project's page** (picked by a model, not rewritten): “AIFS Single v2 is trained to produce 6-hour forecasts.” [source](https://huggingface.co/ecmwf/aifs-single-2.0)

### Faster-WeatherNext

**tool-app** · by community (Raymondlol) · run-time patch of the official WeatherNext 2 code; official weights unchanged params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 (downloads the CC BY 4.0 weights without redistributing them) · released 2026-10 · active

- **What it does:** Patches the official JAX code with a Pallas flash-attention kernel and blocked graph networks so the full 0.25 degree WeatherNext 2 uses about 6.4 GiB per step instead of about 34 GiB; the author says it adds no quantization or approximation.
- **Good at:** Puts the full-resolution model on a consumer NVIDIA card; self-reported match to the official outputs.
- **Weak at:** Very young (a few dozen commits, few users); NVIDIA only; Apple unsupported; an 8 GB card needs a memory-fraction setting and the first step adds about a minute of compilation; runs are not bit-identical.
- **What people say:** Posted in the official repo's issues with no maintainer reply visible; the author asks whether Google will publish the package to PyPI.
- **Links:** [Repo](https://github.com/Raymondlol/Faster-WeatherNext)
- **Discussion:** [1](https://github.com/google-deepmind/weathernext/issues/223)
- **Popularity:** 15 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/Raymondlol/Faster-WeatherNext/pull/1)

### FourCastNet 3 (and Makani)

**neural-model** · by NVIDIA · 2.84 GB checkpoint; spherical convolutional architecture params · needs about 3.4 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-11 · active

- **What it does:** Probabilistic global ensemble forecasting with a purely convolutional spherical network, up to 60-day rollouts; NVIDIA says a 60-day 0.25 degree forecast takes under 4 minutes on a single GPU. Makani is the training library.
- **Good at:** Very fast ensemble generation; Apache-2.0 checkpoint on the Hub.
- **Weak at:** Single-GPU memory use is not published in the sources read; training aimed at 100+ GPUs; custom torch-harmonics build needed.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/fourcastnet3) · [Repo](https://github.com/NVIDIA/makani)
- **Popularity:** 410 GitHub stars · 44 Hugging Face likes · 875 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46332715) · [2](https://github.com/NVIDIA/makani/pull/132) · [3](https://github.com/NVIDIA/makani/issues/65)

### FuXi (and FuXi-2.1)

**neural-model** · by Fudan University and partners · cascade of short, medium and long ONNX models params · memory need unknown · runs on nvidia, cpu · licence: not stated on the repo page; check before use · released 2023-06 · maintained

- **What it does:** A 15-day cascade forecast system released as ONNX models; FuXi-2.1 on the Hub is a newer deterministic global model with sharper output.
- **Good at:** ONNX weights run through onnxruntime; active updates.
- **Weak at:** Licence and hardware needs unstated; inputs are a specific ERA5-derived array of 70 variable-level combinations.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/tpys/FuXi) · [Paper](https://arxiv.org/abs/2306.12873)
- **Popularity:** 195 GitHub stars

### GenCast (WeatherNext Gen)

**neural-model** · by Google DeepMind · diffusion ensemble (1 degree and 0.25 degree checkpoints; sizes not read) params · memory need unknown · runs on nvidia · licence: Apache-2.0 code; weights CC BY 4.0 since 6 August 2026 · released 2024-12 · maintained

- **What it does:** Diffusion-based ensemble forecaster: many sampled 15-day trajectories for probabilistic weather.
- **Good at:** Probabilistic forecasts; relicensed for commercial use.
- **Weak at:** Ensemble sampling is memory and compute hungry; open complaint that the operational 0.25 degree model does poorly on HRES and GFS inputs; rollout failures on some JAX setups.
- **What people say:** The most-discussed open issue in the repo is GenCast 0p25deg performing poorly on HRES and GFS inputs; another reports autoregressive rollout errors on both GPU and TPU.
- **Links:** [Repo](https://github.com/google-deepmind/graphcast)
- **Discussion:** [1](https://github.com/google-deepmind/weathernext/issues/172) · [2](https://github.com/google-deepmind/weathernext/issues/203)
- **Popularity:** 7,769 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46331704) · [2](https://news.ycombinator.com/item?id=45969204) · [3](https://github.com/google-deepmind/weathernext/issues/113)

### GraphCast and GraphCast_small

**neural-model** · by Google DeepMind · 0.25 degree model; GraphCast_small at 1 degree with 13 pressure levels and a smaller mesh params · needs about 16 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 code; weights CC BY 4.0 since 6 August 2026 (earlier terms were non-commercial) · released 2023 · maintained

- **What it does:** The graph-neural-network forecaster that started the field, now maintained as 'WeatherNext Graph'; the small 1 degree checkpoint is the low-memory option.
- **Good at:** Well documented; many derived and re-implemented versions; commercial use now allowed.
- **Weak at:** Superseded by WeatherNext 2 for accuracy; official path wants large memory at 0.25 degree.
- **What people say:** Dependency problems with xarray, pandas and numpy dominate recent issues; a community 'GraphCast-Lite' claims the 0.25 degree model in about 8 GB.
- **Links:** [Repo](https://github.com/google-deepmind/graphcast)
- **Discussion:** [1](https://github.com/google-deepmind/weathernext/issues/213) · [2](https://github.com/google-deepmind/weathernext/issues/218)
- **Popularity:** 7,769 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/google-deepmind/weathernext/issues/119) · [2](https://github.com/google-deepmind/weathernext/issues/43)

### GraphCast-Lite

**neural-model** · by community (VectorElectron) · re-packaged GraphCast at 1 degree (13 levels) and 0.25 degree (37 levels) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: BSD-3-Clause (code); built on the DeepMind weights · released 2026-08 · active

- **What it does:** A PyTorch and TensorRT reimplementation that uses a static memory pool and chunking to claim the 0.25 degree model in about 8 GB (about 6 GB in half precision), with a 10-day forecast in tens of seconds.
- **Good at:** Small GPUs; avoids xarray and dask dependencies.
- **Weak at:** Early-stage with a few users; performance figures are self-reported and the FP32 timing is unclear; the TensorRT sub-graphs are not easily reproducible from public code.
- **What people say:** Posted as an issue in the official repo with no replies yet.
- **Links:** [Repo](https://github.com/VectorElectron/graphcast-lite)
- **Discussion:** [1](https://github.com/google-deepmind/weathernext/issues/218)
- **Popularity:** 3 GitHub stars · licence on record: BSD-3-Clause

### Herbie

**library** · by Brian Blaylock · memory need unknown · runs on cpu · licence: MIT · released unknown · active

- **What it does:** Python library that finds and downloads numerical weather prediction data (HRRR, GFS, IFS and more) from NOMADS and cloud archives, a common way to get initial conditions for AI models.
- **Good at:** Painless access to model GRIBs with caching.
- **Weak at:** Data access only, not a forecaster.
- **Links:** [Repo](https://github.com/blaylockbk/Herbie)
- **Popularity:** 803 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Herbie is a Python package that makes downloading and working with numerical weather prediction (NWP) model data simple and fast.” [source](https://github.com/blaylockbk/Herbie)
- **Discussions that name it:** [1](https://github.com/blaylockbk/Herbie/issues/2) · [2](https://github.com/blaylockbk/Herbie/pull/459)

### MetPy

**library** · by Unidata · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released unknown · active

- **What it does:** Classic Python toolkit for reading, calculating and plotting meteorological data: thermodynamics, skew-T plots, wind and stability diagnostics.
- **Good at:** The standard non-neural meteorology library; good for turning model output into decision numbers.
- **Weak at:** No forecasting of its own.
- **What people say:** Contributors are drafting derivative and map-factor support so vorticity can be computed on xarray data arrays.
- **Links:** [Repo](https://github.com/Unidata/MetPy)
- **Discussion:** [1](https://github.com/Unidata/MetPy/pull/2743)
- **Popularity:** 1,459 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/Unidata/MetPy/pull/2437) · [2](https://github.com/Unidata/MetPy/pull/1656) · [3](https://github.com/Unidata/MetPy/pull/444) · [4](https://github.com/Unidata/MetPy/pull/3266)

### NeuralGCM

**neural-model** · by Google Research · checkpoints at 0.7, 1.4 and 2.8 degrees (deterministic) plus 1.4 and 2.8 degree stochastic params · memory need unknown · runs on nvidia, cpu · licence: Apache-2.0 code; weights CC BY-SA 4.0 · released 2024-07 · active

- **What it does:** A hybrid model: a differentiable physics core for the dynamics with neural networks for the unresolved processes, usable for both weather and multi-year climate runs.
- **Good at:** Physically consistent, stable over long runs (about two years for the 1.4 degree deterministic model); coarser checkpoints are cheap.
- **Weak at:** Atmosphere only, so you must supply sea-surface temperature and sea ice; 0.7 degree is slow; CC BY-SA share-alike weights; hardware needs are not stated in the docs read.
- **Research note (no link, unverified):** The maintainers' docs list the stability limits and the negative-precipitation quirk of the 2.8 degree evaporation model.
- **Links:** [Repo](https://github.com/neuralgcm/neuralgcm) · [Paper](https://arxiv.org/abs/2311.07222) · [Home](https://neuralgcm.readthedocs.io/)
- **Popularity:** 1,047 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45957078) · [2](https://news.ycombinator.com/item?id=45960250) · [3](https://github.com/neuralgcm/neuralgcm/issues/108)

### Open-Meteo

**tool-app** · by Open-Meteo · n/a (serves model data from NOAA, DWD, ECMWF and others) params · memory need unknown · runs on cpu · licence: Server code AGPL-3.0; API free for non-commercial use, data CC BY 4.0, over 10,000 requests a day needs contact · released unknown · active

- **What it does:** Free weather API and self-hostable server that exposes forecasts, history and solar radiation from many numerical and AI models; downstream tools such as RoofCast read AIFS and other models through it.
- **Good at:** The easiest way to consume AI and physics forecasts with no GPU; self-hosting by Docker or an Ubuntu package.
- **Weak at:** Free tier is non-commercial; self-hosting disk needs not stated in the repo README.
- **Research note (no link, unverified):** The Home Assistant solar projects in this wiki all rely on it, which is the strongest adoption signal.
- **Links:** [Repo](https://github.com/open-meteo/open-meteo) · [Home](https://open-meteo.com/)
- **Popularity:** 6,764 GitHub stars · licence on record: AGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Open-Meteo is an open-source weather API that offers free access for non-commercial use.” “Open-Meteo uses open weather forecasts published by national weather services.” “Open-Meteo combines high-resolution regional and global weather models.” [source](https://github.com/open-meteo/open-meteo)
- **Discussions that name it:** [1](https://github.com/open-meteo/open-meteo/issues/1801) · [2](https://github.com/open-meteo/open-meteo/issues/1870) · [3](https://github.com/open-meteo/open-meteo/issues/488) · [4](https://github.com/open-meteo/open-meteo/issues/117) · [5](https://news.ycombinator.com/item?id=50134456)

### Prithvi WxC

**neural-model** · by NASA and IBM · 2.3B (base and rollout variants) params · memory need unknown · runs on nvidia · licence: CDLA-Permissive-2.0 · released 2024-09 · maintained

- **What it does:** Foundation model trained on MERRA-2 reanalysis for weather and climate tasks; fine-tuned for climate downscaling (a Granite model) and gravity-wave parameterisation, with a rollout checkpoint for forecasting.
- **Good at:** Permissive licence; downscaling and gravity-wave use cases other models lack.
- **Weak at:** 2.3 billion parameters means weights alone are several GB and the fit in 16 GB is unverified; not tuned as a standalone operational forecaster.
- **Research note (no link, unverified):** Its Hub page is among the more liked geospatial weights.
- **Links:** [Hugging Face](https://huggingface.co/ibm-nasa-geospatial/Prithvi-WxC-1.0-2300M) · [Paper](https://arxiv.org/abs/2409.13598)
- **Popularity:** 89 Hugging Face likes · 3,395 recent downloads · licence on record: cdla-permissive-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41645156)

### pysteps

**classical-method** · by pySTEPS community · needs about 2 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released unknown · active

- **What it does:** Probabilistic radar nowcasting by optical flow and the STEPS stochastic generator, with blending into numerical forecasts, verification tools and plotting.
- **Good at:** Reliable, CPU-only, ensemble rain nowcasts from radar; well-tested; pip install.
- **Weak at:** Needs radar data you supply; extrapolates existing rain rather than predicting new storm growth.
- **Links:** [Repo](https://github.com/pySTEPS/pysteps)
- **Popularity:** 596 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “Pysteps is an open-source and community-driven Python library for probabilistic precipitation nowcasting, i.e. short-term ensemble prediction systems.” “The pysteps library supports standard input/output file formats and implements several optical flow methods as well as advanced stochastic generators to produce ensemble nowcasts.” [source](https://github.com/pySTEPS/pysteps)
- **Discussions that name it:** [1](https://github.com/pySTEPS/pysteps/pull/443) · [2](https://github.com/pySTEPS/pysteps/pull/233) · [3](https://github.com/pySTEPS/pysteps/pull/607) · [4](https://github.com/pySTEPS/pysteps/pull/436) · [5](https://github.com/pySTEPS/pysteps/pull/435)

### WeatherNext 2 and WeatherNext Cyclones (incl. Mini)

**neural-model** · by Google DeepMind and Google Research · 0.25 degree models with four checkpoints of about 735 MB each; Mini variants at 1 degree params · needs about 16 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 for code; weights CC BY 4.0 (commercial use allowed) · released 2025 · active

- **What it does:** Global medium-range ensemble forecasting from the functional generative network (FGN) approach, plus operational tropical-cyclone forecasting; the repo also carries GraphCast and GenCast. Weights sit in a public Google Cloud bucket.
- **Good at:** Open weights for the same model family DeepMind serves operationally; Mini models run in a free Colab TPU or on a P100-class GPU.
- **Weak at:** Non-Mini 0.25 degree models need an H100 or v5p by the official path (community patch below changes that); research code with no API stability; JAX and xarray version breakage.
- **What people say:** The tracker's most-discussed open issue is GenCast doing badly on HRES or GFS initial conditions; other issues are xarray 2026.4 breaking the GraphCast demo and PJRT plugin mismatches. Two community projects claim to run the 0.25 degree models on 6 to 8 GB cards.
- **Links:** [Repo](https://github.com/google-deepmind/graphcast) · [Paper](https://arxiv.org/abs/2506.10772) · [Home](https://developers.google.com/weathernext/guides/models)
- **Discussion:** [1](https://github.com/google-deepmind/weathernext/issues/172) · [2](https://github.com/google-deepmind/weathernext/issues/213) · [3](https://github.com/google-deepmind/weathernext/issues/223)
- **Popularity:** 7,769 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/google-deepmind/weathernext/issues/119) · [2](https://github.com/google-deepmind/weathernext/issues/43)

### wradlib

**library** · by wradlib community · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT-style (GitHub lists it as other; read the LICENSE file) · released unknown · active

- **What it does:** Python package for weather-radar data: reading formats, clutter removal, attenuation, rainfall estimation and gridding; the usual front end for pysteps nowcasts.
- **Good at:** Handles many national radar formats without any machine learning.
- **Weak at:** Needs your own radar feed; not a forecaster.
- **What people say:** A contributor's pull request converts radar sweeps to rasters and drops the GDAL and rasterio dependencies, following GIS bounds conventions.
- **Links:** [Repo](https://github.com/wradlib/wradlib)
- **Discussion:** [1](https://github.com/wradlib/wradlib/pull/713)
- **Popularity:** 323 GitHub stars
- **Discussions that name it:** [1](https://github.com/wradlib/wradlib/pull/376) · [2](https://github.com/wradlib/wradlib/pull/345) · [3](https://github.com/wradlib/wradlib/issues/116) · [4](https://github.com/wradlib/wradlib/pull/592)

### ai-models (ECMWF-lab)

**library** · by ECMWF-lab · n/a (runs Pangu-Weather, FourCastNet, FourCastNetV2, GraphCast) params · memory need unknown · runs on nvidia, cpu · licence: Apache-2.0 (model weights have their own, sometimes non-commercial, terms) · released 2023-05 · superseded

- **What it does:** Command-line runner that feeds ECMWF data to several AI weather models and handles the output; a 10-day forecast takes minutes on a GPU or hours on a CPU.
- **Good at:** Historical one-command runs of the first generation of AI models.
- **Weak at:** The README says it is no longer actively maintained and must not be used operationally; replaced by Anemoi.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/ecmwf-lab/ai-models)
- **Popularity:** 607 GitHub stars · licence on record: Apache-2.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “It will remain available for reference or historical purposes, but should NOT be used for any active operational purposes.” [source](https://github.com/ecmwf-lab/ai-models)

### ArchesWeather

**neural-model** · by Inria and partners · M and S variants (sizes not stated) params · memory need unknown · runs on nvidia · licence: BSD (Hub card tag) · released 2024-05 · superseded

- **What it does:** A weather model designed to be trainable and runnable on academic-scale hardware, with weights on the Hub; the repo says it is unmaintained and points to the geoarches codebase.
- **Good at:** Light-compute design philosophy.
- **Weak at:** Repository unmaintained; licence unstated.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/gcouairon/ArchesWeather) · [Repo](https://github.com/gcouairon/ArchesWeather) · [Paper](https://arxiv.org/abs/2405.14527)
- **Popularity:** 55 GitHub stars · 1 recent downloads · licence on record: bsd

### ClimaX

**neural-model** · by Microsoft Research and UCLA · not stated on the repo page params · needs about 0.5 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2023 · superseded

- **What it does:** An early weather-and-climate foundation model fine-tunable for forecasting, downscaling and projection.
- **Good at:** Historical reference for foundation-model weather work.
- **Weak at:** The repository was archived and made read-only on 3 October 2026.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/microsoft/ClimaX)
- **Popularity:** 704 GitHub stars · licence on record: MIT

### DGMR (deep generative model of radar) PyTorch port

**neural-model** · by Open Climate Fix (from DeepMind's DGMR) · 394 MB checkpoint (generator and discriminator parts) params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2022-03 · stale

- **What it does:** Precipitation nowcasting (next 90 minutes of radar) with a generative model that samples several plausible futures; weights on the Hub are trained only on the sample dataset.
- **Good at:** Open reimplementation with data on the Hub (UK radar and US MRMS).
- **Weak at:** Pretrained weights are sample-trained, not full-scale; the full UK dataset is about 1 TB; last Hub update 2022.
- **What people say:** One thread reports a TypeError when calling from_pretrained, caused by a missing use_auth_token argument in the hub mixin, and the reporter says a local edit to the hub mixin fixed it.
- **Links:** [Hugging Face](https://huggingface.co/openclimatefix/dgmr) · [Repo](https://github.com/openclimatefix/skillful_nowcasting)
- **Discussion:** [1](https://huggingface.co/openclimatefix/dgmr/discussions/1)
- **Popularity:** 301 GitHub stars · 1 Hugging Face likes · 2,304 recent downloads · licence on record: mit

### ECMWF AIFS Single v1.1

**neural-model** · by ECMWF · similar GNN-transformer, earlier training data params · needs about 1.2 GB of memory (estimate) · runs on nvidia · licence: CC-BY-4.0 · released 2025-07 · superseded

- **What it does:** The previous operational AIFS Single release, replaced on 12 May 2026 by v2.
- **Good at:** Still documented with the Colab notebook many people started from.
- **Weak at:** No waves, no snow; two fewer years of training data.
- **What people say:** Its Hub community tab has threads about a flash_attn install error on Colab and difficulty running inference.
- **Links:** [Hugging Face](https://huggingface.co/ecmwf/aifs-single-1.1)
- **Discussion:** [1](https://huggingface.co/ecmwf/aifs-single-1.1/discussions/10) · [2](https://huggingface.co/ecmwf/aifs-single-1.1/discussions/5)
- **Popularity:** 12 Hugging Face likes · 1,684 recent downloads · licence on record: cc-by-4.0

### FengWu

**neural-model** · by OpenEarthLab (Shanghai AI Lab) · memory need unknown · runs on nvidia · licence: no licence file shown on the GitHub repo · released 2023 · stale

- **What it does:** Multi-modal, multi-task medium-range global weather model with a companion 4D-Var data-assimilation variant.
- **Good at:** Early strong global forecaster that people still compare against.
- **Weak at:** No stated licence; patchy documentation; hardware needs not stated.
- **Research note (no link, unverified):** About 180 stars; the repo was pushed in Dec 2025 but is mostly code drops.
- **Links:** [Repo](https://github.com/OpenEarthLab/FengWu)
- **Popularity:** 181 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “This repository presents the inference code and pre-trained model of FengWu, a deep learning-based weather forecasting model that pushes the skillful global weather forecasts beyond 10 days lead.” [source](https://github.com/OpenEarthLab/FengWu)

### Pangu-Weather

**neural-model** · by Huawei Cloud · four ONNX models of 1.1 GB each (1, 3, 6 and 24 hour) params · memory need unknown · runs on nvidia, cpu · licence: CC BY-NC-SA 4.0 (commercial use forbidden) · released 2023-07 · stale

- **What it does:** The 3D Earth-specific transformer that first matched traditional forecasts; released as ONNX files that run on CPU or GPU through onnxruntime.
- **Good at:** Easy ONNX route; the ECMWF ai-models runner supports it.
- **Weak at:** Non-commercial; wants ERA5 or ECMWF initial fields in a specific format; accuracy drops slightly with ECMWF initial conditions; RAM needs not stated.
- **What people say:** One commenter describes Pangu-Weather as essentially a vision transformer with little explicit physics, and finds such simple approaches surprisingly accurate. A developer of an alternative says that Pangu-Weather and similar models need ERA5 data and more than 80GB of GPU memory for inference.
- **Links:** [Repo](https://github.com/198808xc/Pangu-Weather)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41139121) · [2](https://news.ycombinator.com/item?id=46655420)
- **Popularity:** 1,403 GitHub stars

## Where to watch

- ecmwf/anemoi-core and Hugging Face ecmwf org
- google-deepmind/graphcast (WeatherNext) issues, especially community memory patches
- NVIDIA/earth2studio and Hub nvidia org
- microsoft/aurora
- open-meteo changelog (AI model additions)
- openclimatefix (nowcasting and cloudcasting)
- r/weather, r/meteorology and r/MachineLearning weather threads
- ai2cm/ace
- Unidata/MetPy
- wradlib
