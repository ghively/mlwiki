# Precipitation nowcasting and downscaling (pysteps, DGMR, CorrDiff)

*Family: [Geospatial & earth observation](README.md) · 15 entries · maturity: moving-fast · researched 2026-12-02*

Predicts the next minutes to hours of rainfall from radar or satellite frames (nowcasting), and turns coarse weather or climate fields into finer local ones (downscaling).

**Uses:** Short-range rain alerts from a national or local radar feed; Ensemble rainfall scenarios for flood and hydrology models; Blending radar extrapolation with a numerical weather forecast; Turning 25 km climate-model output into km-scale fields for impact studies; Home-lab radar nowcasting for a garden, farm or event

## State of play

The workhorse that people actually run is still pysteps, a classical optical-flow-plus-stochastic-noise toolkit that needs no GPU and gives probabilistic ensembles; a v2 release is being prepared. On the neural side, DeepMind's DGMR was ported to PyTorch by Open Climate Fix and remains the best-known open generative radar model, but the port is quiet and its open issues are mostly about getting sensible output from the pretrained weights. Newer diffusion and transformer research code (Earthformer, PreDiff, DiffCast, NowcastNet) is published for research, usually trained on one region's radar (SEVIR, MRMS, European or Chinese networks) with no ready global weights. For downscaling, NVIDIA's CorrDiff and IBM's Granite downscaling model on Prithvi WxC are the visible open options, and both are sized for data-centre GPUs, so a 16 GB card is a stretch. The open problem is a small, regionally portable, ready-to-run neural nowcaster with maintained weights; most people fall back on pysteps.

## What's still missing

No small, maintained, regionally portable neural radar nowcaster with ready weights that fits a laptop; DGMR and NowcastNet are research ports, and downscaling checkpoints are sized for data-centre GPUs.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [CorrDiff (CMIP6-ERA5 checkpoint)](#corrdiff-cmip6-era5-checkpoint) | neural-model | ? | ? | nvidia | NVIDIA Open Model License (card says usable commercially) | active |
| [DGMR (Deep Generative Model of Radar), PyTorch port](#dgmr-deep-generative-model-of-radar-pytorch-port) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [DiffCast](#diffcast) | neural-model | ? | ? | nvidia | GPL-3.0 | maintained |
| [Earth2Studio](#earth2studio) | library | ? | ? | nvidia | Apache-2.0 | active |
| [Granite geospatial WxC downscaling](#granite-geospatial-wxc-downscaling) | neural-model | ? | ? | nvidia | CDLA-Permissive-2.0 | maintained |
| [MetNet and MetNet-2 (PyTorch port)](#metnet-and-metnet-2-pytorch-port) | neural-model | ? | ? | nvidia | MIT | maintained |
| [NowcastNet (OneScience port)](#nowcastnet-onescience-port) | neural-model | ? | ? | nvidia | Apache-2.0 | early |
| [OpenSTL](#openstl) | library | 4 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [PhysicsNeMo](#physicsnemo) | library | ? | ? | nvidia | Apache-2.0 | active |
| [PreDiff](#prediff) | neural-model | ? | ? | nvidia | Apache-2.0 | maintained |
| [pysteps](#pysteps) | library | 2 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [ClimaX](#climax) | neural-model | ? | ? | nvidia | MIT | superseded |
| [Earthformer](#earthformer) | neural-model | 4 GB | ≤16 GB | nvidia | Apache-2.0 | stale |
| [RainNet](#rainnet) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | MIT | stale |
| [rainymotion](#rainymotion) | library | 1 GB | ≤16 GB | cpu | MIT | stale |

## Entries

### CorrDiff (CMIP6-ERA5 checkpoint)

**neural-model** · by NVIDIA · 158M params · memory need unknown · runs on nvidia · licence: NVIDIA Open Model License (card says usable commercially) · released 2026-01 · active

- **What it does:** Corrector-diffusion U-Net that downscales coarse (2.8 degree) CMIP6 climate fields to an ERA5-like hourly 25 km global grid, 75 output variables, with ensembles.
- **Good at:** Turns coarse climate-model output into finer, plausible fields with uncertainty; runs inside PhysicsNeMo/Earth2Studio.
- **Weak at:** Card names Ampere, Hopper, Blackwell and Turing data-centre-class GPUs and gives no minimum memory; the card itself contradicts itself about output resolution.
- **Research note (no link, unverified):** Hub shows 151 downloads and 13 likes. The sibling era5-hrrr checkpoint (678M, 1024x1792 grid over the continental US) was tested on an 80 GB H100 and likely does not fit 16 GB.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/corrdiff-cmip6-era5) · [Paper](https://arxiv.org/abs/2309.15214)
- **Popularity:** 13 Hugging Face likes · 155 recent downloads
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45959462)

### DGMR (Deep Generative Model of Radar), PyTorch port

**neural-model** · by Open Climate Fix (from Google DeepMind) · not stated on the card params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2021 · maintained

- **What it does:** A GAN with a context stack, latent stack and sampler plus two discriminators that generates sharp, plausible radar sequences for the next hour; the PyTorch re-implementation ships weights on the Hub as separate parts.
- **Good at:** Realistic-looking, sharp rain structure and multiple plausible futures; Hugging Face weights exist for quick tries.
- **Weak at:** Hard to reproduce for a new region; the model card is unfilled; users report poor or odd output from the pretrained weights on their own data.
- **What people say:** The repo's open issues include 'Using pre trained weights, but the prediction results are poor', a failure when input_channels is not 1, and train/test dimension mismatches. Hub card has no training-data or limitations text.
- **Links:** [Hugging Face](https://huggingface.co/openclimatefix/dgmr) · [Repo](https://github.com/openclimatefix/skillful_nowcasting)
- **Discussion:** [1](https://github.com/openclimatefix/skillful_nowcasting/issues/86) · [2](https://github.com/openclimatefix/skillful_nowcasting/issues/85)
- **Popularity:** 301 GitHub stars · 1 Hugging Face likes · 2,304 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/openclimatefix/skillful_nowcasting/issues/1) · [2](https://github.com/openclimatefix/skillful_nowcasting/issues/6) · [3](https://github.com/openclimatefix/skillful_nowcasting/issues/59)

### DiffCast

**neural-model** · by Demin Yu et al. · not read params · memory need unknown · runs on nvidia · licence: GPL-3.0 · released 2024 · maintained

- **What it does:** Residual diffusion model for nowcasting: a deterministic predictor handles the large-scale motion and diffusion adds the chaotic small-scale detail (CVPR 2024).
- **Good at:** Fine detail and uncertainty on top of any backbone nowcaster.
- **Weak at:** Research code; copyleft GPL-3.0 limits reuse in closed products.
- **Research note (no link, unverified):** No forum thread read; roughly 150 stars.
- **Links:** [Repo](https://github.com/DeminYu98/DiffCast)
- **Popularity:** 148 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/DeminYu98/DiffCast/issues/8) · [2](https://github.com/DeminYu98/DiffCast/issues/10) · [3](https://github.com/DeminYu98/DiffCast/issues/4) · [4](https://github.com/DeminYu98/DiffCast/issues/13)

### Earth2Studio

**library** · by NVIDIA · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2024 · active

- **What it does:** Python framework that wraps data sources, weather and downscaling models (including CorrDiff and StormCast) and ensemble runners behind one API.
- **Good at:** The easiest route to try NVIDIA's downscaling checkpoints and run inference pipelines.
- **Weak at:** Targets NVIDIA GPUs; much of the model zoo is sized for data-centre cards.
- **What people say:** Very active (pushes on the day of research); its open issues are about evaluation tooling, ensemble verification and forecast initialisation rather than user complaints. ~1,300 stars.
- **Links:** [Repo](https://github.com/NVIDIA/earth2studio) · [Home](https://nvidia.github.io/earth2studio/)
- **Discussion:** [1](https://github.com/NVIDIA/earth2studio/issues)
- **Popularity:** 1,273 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/NVIDIA/earth2studio/pull/730) · [2](https://github.com/NVIDIA/earth2studio/pull/723)

### Granite geospatial WxC downscaling

**neural-model** · by IBM and NASA · not stated params · memory need unknown · runs on nvidia · licence: CDLA-Permissive-2.0 · released 2024-09 · maintained

- **What it does:** Fine-tune of the Prithvi WxC weather model that wraps convolutional up-sampling around the transformer layers to downscale fields such as 2 m temperature (MERRA-2) and wind (ECCC, EURO-CORDEX).
- **Good at:** One recipe across several data sources; MERRA-2 weights included; permissive licence.
- **Weak at:** Parent Prithvi WxC is a multi-billion-parameter model, so memory needs are probably above 16 GB; no hardware guidance; paper listed as to appear.
- **Research note (no link, unverified):** 37 Hub likes and 124 downloads; there are community re-uploads of related checkpoints. No forum thread read.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-geospatial-wxc-downscaling)
- **Popularity:** 37 Hugging Face likes · 143 recent downloads · licence on record: cdla-permissive-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “It is based on the Prithvi WxC foundation model. granite-geospatial-downscaling has been used to downscale both MERRA-2 data, ECCC data as well as EURO-CORDEX climate simulations.” [source](https://huggingface.co/ibm-granite/granite-geospatial-wxc-downscaling)

### MetNet and MetNet-2 (PyTorch port)

**neural-model** · by Open Climate Fix · n/a (code only) params · memory need unknown · runs on nvidia · licence: MIT · released 2021 · maintained

- **What it does:** PyTorch re-implementation of Google Research's MetNet and MetNet-2 satellite/radar nowcasting networks; code to train your own, without published weights.
- **Good at:** A starting point if you have your own radar or satellite archive and want a MetNet-style model.
- **Weak at:** No pretrained weights; original MetNet inputs and scale are far beyond a single home GPU.
- **Research note (no link, unverified):** Pushed in Nov 2026 alongside the DGMR port; no forum thread read.
- **Links:** [Repo](https://github.com/openclimatefix/metnet)
- **Popularity:** 306 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/openclimatefix/metnet/pull/72) · [2](https://github.com/openclimatefix/metnet/pull/76) · [3](https://github.com/openclimatefix/metnet/issues/19) · [4](https://github.com/openclimatefix/metnet/issues/66) · [5](https://github.com/openclimatefix/metnet/issues/54)

### NowcastNet (OneScience port)

**neural-model** · by OneScience Group (from Tsinghua's NowcastNet) · not stated params · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2026-08 · early

- **What it does:** Physics-conditioned radar nowcaster that combines an advection-style evolution network with a generative network; this Hub repo carries the model code and inference script for the MRMS radar dataset.
- **Good at:** Reference code for a physics-plus-generative design; a recent, regional (US MRMS) re-implementation.
- **Weak at:** The Hub repo's weight folder holds only a placeholder, so you must train or find weights yourself; a handful of downloads so far.
- **Research note (no link, unverified):** Hub page shows 9 downloads and no weight file in the listing. Other GitHub re-implementations (for example nowcastnet-rewritten) are tiny and unofficial.
- **Links:** [Hugging Face](https://huggingface.co/OneScience-Group/NowcastNet_Earth)
- **Popularity:** 18 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “NowcastNet combines data-driven deep learning with numerical methods based on physical equations in a unified framework.” [source](https://huggingface.co/OneScience-Group/NowcastNet_Earth)

### OpenSTL

**library** · by Westlake University (Lirong Wu, Cheng Tan et al.) · n/a (many models) params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2022 · maintained

- **What it does:** Benchmark and toolbox that re-implements dozens of spatio-temporal predictive models (ConvLSTM, PredRNN, SimVP and others) behind one training interface, including weather and radar datasets.
- **Good at:** Quick way to try many frame-prediction architectures on your own radar sequences.
- **Weak at:** A research benchmark, not an operational nowcaster; no ready regional weights.
- **What people say:** A user reproducing a SimVP variant on the MMNIST dataset with the shipped config on one GPU reports results short of the benchmark and asks which parameters to change.
- **Links:** [Repo](https://github.com/chengtan9907/OpenSTL) · [Home](https://openstl.readthedocs.io/en/latest/)
- **Discussion:** [1](https://github.com/chengtan9907/OpenSTL/issues/99)
- **Popularity:** 1,169 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “OpenSTL decomposes STL algorithms into methods (training and prediction), models (network architectures), and modules, while providing unified experiment API.” [source](https://github.com/chengtan9907/OpenSTL)
- **Discussions that name it:** [1](https://github.com/chengtan9907/OpenSTL/issues/29) · [2](https://github.com/chengtan9907/OpenSTL/issues/166) · [3](https://github.com/chengtan9907/OpenSTL/issues/125)

### PhysicsNeMo

**library** · by NVIDIA · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2023 · active

- **What it does:** Open framework for training and deploying physics-AI models; the home of the CorrDiff training recipes.
- **Good at:** Reproducible training recipes for diffusion downscaling.
- **Weak at:** Heavy framework aimed at multi-GPU training.
- **Research note (no link, unverified):** ~3,500 stars and pushed daily. No forum thread read.
- **Links:** [Repo](https://github.com/NVIDIA/physicsnemo) · [Home](https://developer.nvidia.com/physicsnemo)
- **Popularity:** 3,503 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49222329) · [2](https://github.com/NVIDIA/physicsnemo/pull/1401) · [3](https://github.com/NVIDIA/physicsnemo/pull/1186) · [4](https://github.com/NVIDIA/physicsnemo/pull/1690) · [5](https://github.com/NVIDIA/physicsnemo/pull/1149)

### PreDiff

**neural-model** · by Zhihan Gao et al. (HKUST/Amazon) · not read params · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2023 · maintained

- **What it does:** Latent diffusion nowcaster built on Earthformer that adds a 'knowledge alignment' step so predictions respect physical constraints.
- **Good at:** Sharper, less blurry rain forecasts than regression models; NeurIPS 2023 reference.
- **Weak at:** Heavier than regression nowcasters; trained for SEVIR; no consumer-ready weights beyond the paper checkpoints.
- **Research note (no link, unverified):** No forum thread read; repo last pushed Oct 2025.
- **Links:** [Repo](https://github.com/gaozhihan/PreDiff)
- **Popularity:** 161 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “We develop PreDiff, a conditional latent diffusion model capable of probabilistic forecasts.” [source](https://github.com/gaozhihan/PreDiff)
- **Discussions that name it:** [1](https://github.com/gaozhihan/PreDiff/issues/20) · [2](https://github.com/gaozhihan/PreDiff/issues/14) · [3](https://github.com/gaozhihan/PreDiff/issues/17) · [4](https://github.com/gaozhihan/PreDiff/issues/26)

### pysteps

**library** · by pySTEPS community · needs about 2 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2018 · active

- **What it does:** Python framework for short-term ensemble prediction: motion-field estimation (optical flow), advection extrapolation, stochastic STEPS/LINDA ensembles, blending with NWP and verification tools.
- **Good at:** Probabilistic radar nowcasts on a CPU, no training needed, well-documented, mature verification scores and a clean plugin design for radar readers.
- **Weak at:** Rainfall that grows or decays quickly (convective initiation) is beyond pure advection; setup needs GDAL-style geospatial dependencies; plotting and some scripts have open bugs.
- **What people say:** The GitHub tracker shows steady maintenance: a v2.0.0 preparation PR, a fixed memory regression in v2 STEPS blending, and open requests to publish a Python wheel and to speed up blending with MPI. Open bugs include a CRPS scoring error and a broken velocity-perturbation analysis script.
- **Links:** [Repo](https://github.com/pySTEPS/pysteps) · [Home](https://pysteps.readthedocs.io)
- **Discussion:** [1](https://github.com/pySTEPS/pysteps/issues) · [2](https://github.com/pySTEPS/pysteps/issues/655) · [3](https://github.com/pySTEPS/pysteps/issues/641)
- **Popularity:** 596 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “Pysteps is an open-source and community-driven Python library for probabilistic precipitation nowcasting, i.e. short-term ensemble prediction systems.” “The pysteps library supports standard input/output file formats and implements several optical flow methods as well as advanced stochastic generators to produce ensemble nowcasts.” [source](https://github.com/pySTEPS/pysteps)
- **Discussions that name it:** [1](https://github.com/pySTEPS/pysteps/pull/443) · [2](https://github.com/pySTEPS/pysteps/pull/233) · [3](https://github.com/pySTEPS/pysteps/pull/607) · [4](https://github.com/pySTEPS/pysteps/pull/436) · [5](https://github.com/pySTEPS/pysteps/pull/435)

### ClimaX

**neural-model** · by Microsoft Research and UCLA · not stated on the repo page params · memory need unknown · runs on nvidia · licence: MIT · released 2023 · superseded

- **What it does:** First widely used weather-and-climate foundation transformer; fine-tuning recipes cover forecasting and downscaling.
- **Good at:** Historical reference for pretrain-then-fine-tune climate models.
- **Weak at:** No pushes since Sep 2023; overtaken by newer weather foundation models.
- **Research note (no link, unverified):** About 700 stars; repo dormant. No forum thread read.
- **Links:** [Repo](https://github.com/microsoft/ClimaX)
- **Popularity:** 704 GitHub stars · licence on record: MIT

### Earthformer

**neural-model** · by Amazon Science · not read params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2022 · stale

- **What it does:** Space-time transformer with 'cuboid attention' for forecasting earth-system fields; includes SEVIR radar nowcasting configs.
- **Good at:** Strong research baseline for gridded spatio-temporal prediction with training code and configs.
- **Weak at:** No update since 2023; dependency pins on old PyTorch Lightning cause errors; users report weaker results than newer designs on their data.
- **What people say:** Open issues include PyTorch Lightning incompatibilities and a user finding it less accurate than a rival model on their own data.
- **Links:** [Repo](https://github.com/amazon-science/earth-forecasting-transformer)
- **Discussion:** [1](https://github.com/amazon-science/earth-forecasting-transformer/issues/70) · [2](https://github.com/amazon-science/earth-forecasting-transformer/issues/67)
- **Popularity:** 478 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “In this paper, we propose Earthformer, a space-time Transformer for Earth system forecasting.” “Earthformer is based on a generic, flexible and efficient space-time attention block, named Cuboid Attention.” [source](https://github.com/amazon-science/earth-forecasting-transformer)

### RainNet

**neural-model** · by Georgy Ayzel (hydrogo) · U-Net style CNN (size not read) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2020 · stale

- **What it does:** Convolutional encoder-decoder trained on German DWD radar composites to predict the next radar frame.
- **Good at:** Simple, small, a clean example of a CNN radar nowcaster with published weights.
- **Weak at:** Trained for German radar; outputs blur at longer lead times; open issues ask basic questions about input shape and decoding the radar archive.
- **What people say:** Open issues are mostly how-to questions (input size and shape, decompressing the RADOLAN/RY data, where to get weights), a sign the repo is used as a teaching reference and is no longer maintained.
- **Links:** [Repo](https://github.com/hydrogo/rainnet)
- **Discussion:** [1](https://github.com/hydrogo/rainnet/issues/17) · [2](https://github.com/hydrogo/rainnet/issues/15)
- **Popularity:** 157 GitHub stars · licence on record: MIT

### rainymotion

**library** · by Georgy Ayzel (hydrogo) · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2018 · stale

- **What it does:** Python library for radar-based nowcasting with classic optical flow (Sparse, Dense, DenseRotation, Persistence); a simple, readable alternative to pysteps.
- **Good at:** Tiny and easy to read; good as a baseline against which to compare a neural model.
- **Weak at:** No updates since 2019; no ensembles or uncertainty; superseded by pysteps for production use.
- **Research note (no link, unverified):** Last push October 2019, so treat it as a reference implementation rather than a living tool. No forum thread read.
- **Links:** [Repo](https://github.com/hydrogo/rainymotion)
- **Popularity:** 197 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “The main idea of the rainymotion library is to provide an open baseline solution for radar-based precipitation nowcasting.” [source](https://github.com/hydrogo/rainymotion)
- **Discussions that name it:** [1](https://github.com/hydrogo/rainymotion/issues/18) · [2](https://github.com/hydrogo/rainymotion/issues/5) · [3](https://github.com/hydrogo/rainymotion/issues/11) · [4](https://github.com/hydrogo/rainymotion/issues/6) · [5](https://github.com/hydrogo/rainymotion/issues/4)

## Where to watch

- github.com/pySTEPS
- github.com/openclimatefix
- huggingface.co/nvidia (CorrDiff)
- huggingface.co/OneScience-Group
- NVIDIA/earth2studio
- r/meteorology
- r/weather
