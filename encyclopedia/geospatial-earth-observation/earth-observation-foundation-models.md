# Earth-observation foundation models

*Family: [Geospatial & earth observation](README.md) · 24 entries · maturity: moving-fast · researched 2026-12-02*

Pre-trained networks that turn satellite pixels (optical, radar, time series) into reusable features or embeddings, which a small head or a few labels can adapt to crops, floods, land cover and change.

**Uses:** Crop and land-cover mapping from Sentinel-2 or Landsat; Flood and burn-scar extent from a few labelled tiles; Similarity search: find places that look like this one; Deforestation and canopy monitoring; Zero-label location features for ecology or insurance models

## State of play

The field now has several open families that fit a single consumer GPU or even a CPU: OlmoEarth (Ai2, 1.4M to 308M parameters), TerraMind and Prithvi-EO-2.0 (IBM with ESA and NASA, Apache-2.0), Galileo, Clay, DOFA, Copernicus-FM, Panopticon, AnySat and Presto. Most are vision transformers pre-trained by masked reconstruction or contrastive learning on Sentinel-1, Sentinel-2 and Landsat; the newest ones accept any set of bands by encoding wavelength, so one backbone covers many sensors. The practical pattern is: freeze a small or base backbone, fine-tune a decoder through TorchGeo or TerraTorch, or just export embeddings (OlmoEarth, Clay and TESSERA all ship global or precomputed embeddings). Licences are the trap: OlmoEarth uses a custom artifact licence that forbids military, surveillance and extractive-industry use, Clay's weights carry conflicting statements (Apache-2.0 on the card, OpenRAIL-M in older release notes), and several older checkpoints are non-commercial or unstated. Issue trackers show the recurring pains are fine-tuning recipes that silently underperform (TerraMind and Prithvi example notebooks), blurry pixel-level regression, positional-encoding stripe artefacts (fixed in OlmoEarth v1.2) and dependency churn. The honest open problem is that nobody can say which model is best for a given task: a NeurIPS 2026 position paper on exactly that is listed in the taylor-geospatial/state-of-gfms repo. Meta released DINOv3 backbones pretrained on satellite RGB (gated, custom licence), and small remote-sensing VLMs such as Falcon (0.7B, MIT) now cover detection, grounding and change detection in one model.

## What's still missing

AlphaEarth Foundations weights are not released; only the Earth Engine embedding layer exists (not verified in this run) and a community emulator called beta-earth has appeared on GitHub. There is no trusted, independent comparison of which small model suits which task, and almost none of these models ship quantized or ONNX builds for phones or browsers.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AnySat](#anysat) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [Clay v1.5](#clay-v15) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 per the Hub card and repo; older release notes say OpenRAIL-M. Embeddings are ODC-BY or CC-BY-4.0 depending on the page | maintained |
| [Copernicus-FM](#copernicus-fm) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 code (some third-party parts CC-BY-NC-4.0); weights CC-BY-4.0 | maintained |
| [DINOv3 satellite backbones (SAT-493M)](#dinov3-satellite-backbones-sat-493m) | neural-model | 1 GB | ≤16 GB | nvidia, cpu, apple | DINOv3 licence (custom, gated: manual approval on the Hub) | active |
| [DOFA (Dynamic One-For-All)](#dofa-dynamic-one-for-all) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | MIT code; torchgeo-hosted weights CC-BY-4.0 | maintained |
| [Falcon (remote-sensing vision-language model)](#falcon-remote-sensing-vision-language-model) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | MIT (README notes third-party parts keep their own licences) | active |
| [Galileo](#galileo) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [Granite geospatial land-surface-temperature](#granite-geospatial-land-surface-temperature) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [OlmoEarth (v1 to v1.3)](#olmoearth-v1-to-v13) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | OlmoEarth Artifact License (custom: free use and derivatives allowed, but bans military/defence/surveillance use and extractive uses such as mining, oil and gas, deforestation planning) | active |
| [Panopticon](#panopticon) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 code; weights CC-BY-4.0 | maintained |
| [Presto](#presto) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [Prithvi-EO-2.0](#prithvi-eo-20) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [RemoteCLIP and GeoRSCLIP](#remoteclip-and-georsclip) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | no licence tag on the RemoteCLIP Hub mirror; GeoRSCLIP tagged 'cc' - check the repos before commercial use | maintained |
| [rs-embed](#rs-embed) | library | ? | ? | cpu, nvidia | Apache-2.0 | active |
| [SatCLIP](#satclip) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [SatlasPretrain models](#satlaspretrain-models) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [SSL4EO-S12 and SSL4EO Landsat backbones](#ssl4eo-s12-and-ssl4eo-landsat-backbones) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-4.0 (Sentinel-2 weights) and CC0-1.0 (Landsat weights) as tagged on the TorchGeo hub repos | maintained |
| [TerraMind 1.0](#terramind-10) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [TerraTorch](#terratorch) | library | ? | ? | cpu, nvidia | Apache-2.0 | active |
| [TESSERA (and GeoTessera)](#tessera-and-geotessera) | neural-model | ? | ? | cpu, nvidia | MIT for the code and GeoTessera library; embedding-data licence not stated on the pages read | active |
| [TorchGeo](#torchgeo) | library | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [CROMA](#croma) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [GeoChat (7B) and EarthDial (4B)](#geochat-7b-and-earthdial-4b) | neural-model | 5 GB | ≤16 GB | nvidia, cpu | Apache-2.0 (GeoChat); no licence tag on the EarthDial Hub mirror | stale |
| [Prithvi-EO-1.0 (100M)](#prithvi-eo-10-100m) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | superseded |

## Entries

### AnySat

**neural-model** · by Astruc et al. (academic) · base only (count not stated) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024-12 · maintained

- **What it does:** One model for very different inputs: aerial and SPOT images at 0.2 to 1.25 m, Sentinel-1 and -2 time series, Landsat, ALOS and MODIS, loaded in one line through torch.hub.
- **Good at:** Mixes metre-scale aerial imagery with 10 m time series; runs on CPU by default; MIT licence.
- **Weak at:** Only the base size exists; tiles above about 1024 patches strain GPU memory.
- **What people say:** The only relevant comments are GitHub issues, where users are trying to use and fine-tune AnySat on their own data. They ask how to normalize inputs, whether very-high-resolution imagery at other resolutions such as 0.6 m is supported, and how patch size relates to resolution. They also ask for a fine-tuning tutorial, a mapping from the paper to the code, and clearer steps for reproducing the GeoPlex pretraining data and the TreeSAT .h5 files, so documentation gaps are the main theme.
- **Links:** [Hugging Face](https://huggingface.co/g-astruc/AnySat) · [Repo](https://github.com/gastruc/AnySat)
- **Discussion:** [1](https://github.com/gastruc/AnySat/issues/3) · [2](https://github.com/gastruc/AnySat/issues/13) · [3](https://github.com/gastruc/AnySat/issues/20) · [4](https://github.com/gastruc/AnySat/issues/23) · [5](https://github.com/gastruc/AnySat/issues/14) · [6](https://github.com/gastruc/AnySat/issues/17)
- **Popularity:** 222 GitHub stars · 18 Hugging Face likes · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “AnySat is a versatile Earth Observation model designed to handle diverse data across resolutions, scales, and modalities.” “Using a scale-adaptive joint embedding predictive architecture (JEPA), AnySat can train in a self-supervised manner on highly heterogeneous datasets.” [source](https://huggingface.co/g-astruc/AnySat)

### Clay v1.5

**neural-model** · by Clay Foundation (Made with Clay) · 311M encoder (632M including decoder and DINOv2 teacher) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 per the Hub card and repo; older release notes say OpenRAIL-M. Embeddings are ODC-BY or CC-BY-4.0 depending on the page · released 2024 · maintained

- **What it does:** A sensor-agnostic ViT that takes imagery, location and time (Sentinel-2, Landsat, NAIP, LINZ, Sentinel-1, MODIS) and outputs 1024-dimension embeddings; precomputed Sentinel-2 embeddings are public on Source Cooperative and the AWS open data registry.
- **Good at:** Embedding-first workflows and similarity search; precomputed global embeddings so you may never need to run the model; accepts any band count.
- **Weak at:** The checkpoint file is 5.2 GB because it includes training state (the encoder alone is about 1.25 GB); licence text is inconsistent across pages; macOS support was an open epic; some users report regression checkerboard artefacts.
- **What people say:** Issue titles show requests for a global embeddings run, macOS support, missing documentation for the v1.5 data module and a regression checkerboard problem. Read at list level only, not thread bodies.
- **Links:** [Hugging Face](https://huggingface.co/made-with-clay/Clay) · [Repo](https://github.com/Clay-foundation/model) · [Home](https://madewithclay.org)
- **Discussion:** [1](https://github.com/Clay-foundation/model/issues/161) · [2](https://github.com/Clay-foundation/model/issues/317) · [3](https://github.com/Clay-foundation/model/issues/356)
- **Popularity:** 640 GitHub stars · 62 Hugging Face likes · 272 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/Clay-foundation/model/pull/166) · [2](https://github.com/Clay-foundation/model/issues/277)

### Copernicus-FM

**neural-model** · by TUM Zhu lab · not stated on the repo page (DOFA-style ViT) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 code (some third-party parts CC-BY-NC-4.0); weights CC-BY-4.0 · released 2025-03 · maintained

- **What it does:** Extends DOFA with dynamic hypernetworks and flexible metadata so one model reads Sentinel-1, 2, 3 and 5P data, trained on the Copernicus-Pretrain set; comes with the Copernicus-Bench evaluation sets.
- **Good at:** Covers atmospheric and ocean-colour Sentinels as well as land sensors; open weights and data.
- **Weak at:** Little documentation of size or hardware on the repo page; no maintained ecosystem of fine-tunes yet.
- **What people say:** Practitioners on GitHub are trying to fine-tune it on their own data, for example segmenting geomorphological structures or using only RGB+NIR Sentinel-2 bands. They report gaps in the documentation: the pretraining normalization mean and std for Sentinel-2 are not given, and the examples only use the spectral and variable input modes separately, not together. The maintainer also disclosed a data-loading bug in the BigEarthNet benchmark code that affected all evaluated models equally, and was re-running those experiments.
- **Links:** [Hugging Face](https://huggingface.co/wangyi111/Copernicus-FM) · [Repo](https://github.com/zhu-xlab/Copernicus-FM) · [Paper](https://arxiv.org/abs/2503.11849)
- **Discussion:** [1](https://github.com/zhu-xlab/Copernicus-FM/issues/4) · [2](https://github.com/zhu-xlab/Copernicus-FM/issues/5) · [3](https://github.com/zhu-xlab/Copernicus-FM/issues/2)
- **Popularity:** 154 GitHub stars · 9 Hugging Face likes · licence on record: cc-by-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Copernicus-FM is an extension of the DOFA foundation model, able to process any spectral or non-spectral sensor modality using extended dynamic hypernetworks and flexible metadata encoding.” [source](https://huggingface.co/wangyi111/Copernicus-FM)

### DINOv3 satellite backbones (SAT-493M)

**neural-model** · by Meta · 0.3B (ViT-L); a 6.7B ViT-7B sibling also exists params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: DINOv3 licence (custom, gated: manual approval on the Hub) · released 2025-08 · active

- **What it does:** Self-supervised image backbones pretrained on about 493 million Maxar satellite images; the ViT-L distilled model gives dense features for segmentation, canopy or land-cover probes.
- **Good at:** Strong frozen features for high-resolution RGB satellite and aerial work with a small linear or light head; the ViT-L fits easily on a laptop GPU.
- **Weak at:** RGB only, so no multispectral or radar bands; gated custom licence rather than a standard open one; the 7B variant needs about 14 GB in bf16.
- **Research note (no link, unverified):** The Hub model pages show the gated manual-approval flow and the custom licence tag; I did not find a practitioner thread comparing it to TerraMind or Prithvi.
- **Links:** [Hugging Face](https://huggingface.co/facebook/dinov3-vitl16-pretrain-sat493m) · [Home](https://huggingface.co/facebook/dinov3-vit7b16-pretrain-sat493m)
- **Family** (as declared on Hugging Face): fine-tuned from [facebook/dinov3-vit7b16-pretrain-sat493m](https://huggingface.co/facebook/dinov3-vit7b16-pretrain-sat493m)
- **Popularity:** 151 Hugging Face likes · 12,807 recent downloads · licence on record: other

### DOFA (Dynamic One-For-All)

**neural-model** · by TUM Zhu lab · base and large (checkpoints 445 MB and 1.35 GB) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT code; torchgeo-hosted weights CC-BY-4.0 · released 2024-02 · maintained

- **What it does:** A ViT whose input layer is generated from each band's wavelength by a hypernetwork, so one set of weights handles optical, SAR and hyperspectral inputs. Available through TorchGeo.
- **Good at:** Any-band inputs; permissive licence; easy to load through TorchGeo.
- **Weak at:** Superseded in scope by Copernicus-FM and Panopticon, which extend the same idea; no ready task heads.
- **What people say:** The only relevant feedback comes from GitHub issues, which are mostly about usability rather than model quality. Users report trouble loading the segmentation dataset for fine-tuning, import and dependency errors (a missing timm dependency, a `norm_first` TypeError, a 'No module named util' error), and unclear library versions. They also ask for pretraining code, which is not released, and note that the pretrained checkpoint URL is mutable and its contents have changed.
- **Links:** [Hugging Face](https://huggingface.co/torchgeo/dofa) · [Repo](https://github.com/zhu-xlab/DOFA)
- **Discussion:** [1](https://github.com/zhu-xlab/DOFA/issues/12) · [2](https://github.com/zhu-xlab/DOFA/pull/31) · [3](https://github.com/zhu-xlab/DOFA/pull/33) · [4](https://github.com/zhu-xlab/DOFA/issues/8) · [5](https://github.com/zhu-xlab/DOFA/issues/9) · [6](https://github.com/zhu-xlab/DOFA/issues/3)
- **Popularity:** 223 GitHub stars · 831 recent downloads · licence on record: cc-by-4.0

### Falcon (remote-sensing vision-language model)

**neural-model** · by TianHuiLab · 0.7B (Large) and 0.3B (Base) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT (README notes third-party parts keep their own licences) · released 2024-11 · active

- **What it does:** Small vision-language model for aerial and satellite imagery covering 14 tasks: classification, VQA, counting, captioning, oriented and horizontal box detection, grounding, segmentation and change detection.
- **Good at:** One sub-1B model handles many remote-sensing tasks including oriented-box detection and change detection; weights also on ModelScope.
- **Weak at:** The multi-instruction checkpoint is marked unstable in the README; no hardware figures published; far less used than GeoChat.
- **What people say:** A GitHub user asked when the falcon_sft training dataset would be released.
- **Links:** [Hugging Face](https://huggingface.co/TianHuiLab/Falcon-Single-Instruction-Base) · [Repo](https://github.com/TianHuiLab/Falcon)
- **Discussion:** [1](https://github.com/TianHuiLab/Falcon/issues/8)
- **Popularity:** 388 GitHub stars · 4 Hugging Face likes · licence on record: llama3.2
- **Discussions that name it:** [1](https://github.com/TianHuiLab/Falcon/issues/13)

### Galileo

**neural-model** · by NASA Harvest · nano ~1M, tiny ~5M, base ~87M (encoder checkpoint 346 MB) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2025-02 · maintained

- **What it does:** Pretrained encoders for remote sensing that take space-time, space-only and time-only inputs from many sources and learn both global and local features. Ships a single-file loader that is easy to port.
- **Good at:** MIT licence; nano and tiny sizes; flexible mixed inputs; simple single-file model definition.
- **Weak at:** Masked inputs can produce NaNs unless handled; smaller community than Prithvi or TerraMind.
- **What people say:** A closed GitHub issue shows NaN outputs from the tiny encoder in eval mode traced to torch.empty when inputs are masked; the thread is the main community evidence of rough edges.
- **Links:** [Hugging Face](https://huggingface.co/nasaharvest/galileo) · [Repo](https://github.com/nasaharvest/galileo)
- **Discussion:** [1](https://github.com/nasaharvest/galileo/issues/15)
- **Popularity:** 206 GitHub stars · 14 Hugging Face likes · licence on record: mit
- **Discussions that name it:** [1](https://github.com/nasaharvest/galileo/issues/2)

### Granite geospatial land-surface-temperature

**neural-model** · by IBM / NASA · ~100M (Prithvi-EO-1.0 backbone, per card family) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2024-11 · maintained

- **What it does:** Prithvi-based fine-tune that predicts land-surface temperature from Harmonized Landsat Sentinel inputs; one of several IBM downstream checkpoints.
- **Good at:** Ready-made task checkpoint that shows how to fine-tune the Prithvi backbone with TerraTorch.
- **Weak at:** Narrow, region-tied task; low download count; not a general model.
- **Research note (no link, unverified):** Hub shows a few hundred downloads; no practitioner discussion found.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-geospatial-land-surface-temperature)
- **Popularity:** 21 Hugging Face likes · 279 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The granite-geospatial-land-surface-temperature model is a fine-tuned geospatial foundation model for predicting the land surface temperature (LST) using satellite imagery along with climate statistics.” [source](https://huggingface.co/ibm-granite/granite-geospatial-land-surface-temperature)

### OlmoEarth (v1 to v1.3)

**neural-model** · by Allen Institute for AI (Ai2) · Nano 1.4M, Tiny 6.2M-12.5M, Small 35.6M, Base 89M-128M, Large 308M (encoder) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: OlmoEarth Artifact License (custom: free use and derivatives allowed, but bans military/defence/surveillance use and extractive uses such as mining, oil and gas, deforestation planning) · released 2025-10 · active

- **What it does:** A family of vision transformers pre-trained on Sentinel-1, Sentinel-2 and Landsat image time series plus derived maps (OpenStreetMap, WorldCover, crop layers, DEM, canopy height). Ships fine-tuning recipes, embedding generation and global annual embeddings; v1.3 Base adds a Perceiver and a 128-dimension student used for the global embeddings.
- **Good at:** Very small sizes (the Nano checkpoint is about 14 MB) that run on CPU; multi-sensor time series; ready tutorials for segmentation and embedding export through rslearn and olmoearth_run.
- **Weak at:** Custom licence with real use bans; pixel-level regression comes out blurry in one open report; inference-only installs have had environment errors; the Large model is a 2.7 GB checkpoint.
- **What people say:** Users hit repeating stripe artefacts in Sentinel-2 embeddings that maintainers traced to absolute positional encodings and fixed with rotary embeddings in v1.2. One user doing crop-yield regression reports blurry output and an open thread is still working out loss and patch-size choices.
- **Links:** [Hugging Face](https://huggingface.co/allenai/OlmoEarth-v1_3-Base) · [Repo](https://github.com/allenai/olmoearth_pretrain) · [Paper](https://arxiv.org/abs/2511.13655) · [Home](https://olmoearth.allenai.org/)
- **Discussion:** [1](https://github.com/allenai/olmoearth_pretrain/issues/499) · [2](https://github.com/allenai/olmoearth_pretrain/issues/482) · [3](https://github.com/allenai/olmoearth_pretrain/issues/476)
- **Popularity:** 372 GitHub stars · 19 Hugging Face likes · 4,474 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “OlmoEarth-v1_3-Base is a ViT-Base (128M parameters) foundation model for remote sensing tasks over Sentinel-1, Sentinel-2, and Landsat images or image time series.” [source](https://huggingface.co/allenai/OlmoEarth-v1_3-Base)
- **When to use it, from the project's page** (picked by a model, not rewritten): “OlmoEarth-v1_3-Base is a ViT-Base (128M parameters) foundation model for remote sensing tasks over Sentinel-1, Sentinel-2, and Landsat images or image time series.” [source](https://huggingface.co/allenai/OlmoEarth-v1_3-Base)
- **Discussions that name it:** [1](https://github.com/allenai/olmoearth_pretrain/pull/467) · [2](https://github.com/allenai/olmoearth_pretrain/pull/556)

### Panopticon

**neural-model** · by Panopticon-FM (academic group) · ViT-Base class (768-dimension features) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 code; weights CC-BY-4.0 · released 2025-03 · maintained

- **What it does:** A DINOv2-based any-sensor model: you pass an image plus per-channel wavelengths (or special ids for SAR) and get features, so it handles optical, SAR and multispectral data without retraining.
- **Good at:** Truly sensor-agnostic input interface; DINOv2 features transfer well to dense tasks.
- **Weak at:** Python 3.9 conda recipe; training data are huge (the README lists terabyte-scale sets) so you rely on released weights; small community.
- **What people say:** The only relevant feedback comes from GitHub issues, where users thank the authors for the work and ask practical questions. They want a run script or config for GeoBench NeonTree segmentation, ask why hyperspectral benchmarks like Indian Pines weren't evaluated, and ask whether the patch_embed.proj layer is skipped when loading the pretrained weights.
- **Links:** [Hugging Face](https://huggingface.co/lewaldm/panopticon) · [Repo](https://github.com/Panopticon-FM/panopticon)
- **Discussion:** [1](https://github.com/Panopticon-FM/panopticon/issues/1) · [2](https://github.com/Panopticon-FM/panopticon/issues/2) · [3](https://github.com/Panopticon-FM/panopticon/issues/3)
- **Popularity:** 49 GitHub stars · 1 Hugging Face likes · licence on record: cc-by-4.0

### Presto

**neural-model** · by NASA Harvest · very small transformer (count not stated; lightweight by design) params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023-04 · maintained

- **What it does:** A lightweight transformer pre-trained on per-pixel time series (1 to 24 months of Sentinel and weather features) rather than image patches, so it classifies crops or land cover per pixel cheaply.
- **Good at:** Per-pixel crop and land-cover classification with very small compute; works with sparse labels.
- **Weak at:** No spatial context (pixel-wise); fewer features than image-based models.
- **What people say:** The few relevant GitHub reports are from users trying to adapt Presto: one wants it to handle missing timesteps natively (e.g. a month with no valid Sentinel-2 composite) rather than interpolating, though missing bands are already masked automatically. Another had trouble downloading the Dynamic World feature files needed for the CropHarvest multi-class validation, and a contributor proposed allowing a custom model path.
- **Links:** [Hugging Face](https://huggingface.co/torchgeo/presto) · [Repo](https://github.com/nasaharvest/presto) · [Paper](https://arxiv.org/abs/2304.14065)
- **Discussion:** [1](https://github.com/nasaharvest/presto/issues/26) · [2](https://github.com/nasaharvest/presto/issues/38) · [3](https://github.com/nasaharvest/presto/pull/22)
- **Popularity:** 290 GitHub stars · 79 recent downloads · licence on record: mit

### Prithvi-EO-2.0

**neural-model** · by IBM and NASA (with Juelich Supercomputing Centre) · tiny 5M, 100M, 300M, 600M (with and without time/location embeddings) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-12 · active

- **What it does:** A masked-autoencoder ViT with 3D patch embeddings trained on 4.2M global time series of Harmonized Landsat-Sentinel (HLS) data at 30 m; the TL variants also take date and location. Fine-tuned examples exist for floods, burn scars, crops and landslides, and IBM publishes derived Granite geospatial models.
- **Good at:** Multi-temporal inputs (up to four frames); small tiny-TL checkpoint of about 130 MB; Colab examples that run on a free T4; derived task models for burn scars and flood extent.
- **Weak at:** Expects specific HLS bands and normalisation; the repo has had little maintenance since early 2025; the multitemporal crop example reportedly trains poorly out of the box.
- **What people say:** Open issues report the official multi-temporal crop classification notebook giving very poor accuracy, users asking how to run inference on a single image after fine-tuning, and a missing data file for the crop dataset. Maintainer follow-up is sparse.
- **Links:** [Hugging Face](https://huggingface.co/ibm-nasa-geospatial/Prithvi-EO-2.0-tiny-TL) · [Repo](https://github.com/NASA-IMPACT/Prithvi-EO-2.0)
- **Discussion:** [1](https://github.com/NASA-IMPACT/Prithvi-EO-2.0/issues/8) · [2](https://github.com/NASA-IMPACT/Prithvi-EO-2.0/issues/16) · [3](https://github.com/NASA-IMPACT/Prithvi-EO-2.0/issues/11)
- **Popularity:** 345 GitHub stars · 11 Hugging Face likes · 3,938 recent downloads · licence on record: apache-2.0

### RemoteCLIP and GeoRSCLIP

**neural-model** · by Academic groups (RemoteCLIP: MVRL/Liu et al.; GeoRSCLIP: Zhang et al.) · RemoteCLIP ResNet-50, ViT-B/32 (151M), ViT-L/14 (428M); GeoRSCLIP ViT-B/L/H params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: no licence tag on the RemoteCLIP Hub mirror; GeoRSCLIP tagged 'cc' - check the repos before commercial use · released 2023 · maintained

- **What it does:** CLIP models re-trained on remote sensing image-caption pairs so you can search aerial and satellite tiles with text or classify scenes zero-shot.
- **Good at:** Text search over tile collections; zero-shot scene classification; small enough for a laptop.
- **Weak at:** Scene-level only; tile captions are generic; licence statements are thin.
- **Research note (no link, unverified):** No forum thread read for this entry; the Hub shows the RemoteCLIP ViT-B/32 mirror has the most downloads.
- **Links:** [Hugging Face](https://huggingface.co/MVRL/remote-clip-vit-base-patch32)
- **Popularity:** 1,802 recent downloads

### rs-embed

**library** · by CyberGIS (University of Illinois) · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 · released unknown · active

- **What it does:** A wrapper that gets embeddings from many remote sensing foundation models for any place and time in one call.
- **Good at:** Comparing several embedding models without learning each API.
- **Weak at:** Young project; only the repo description was read here.
- **Research note (no link, unverified):** No forum thread read for this entry.
- **Links:** [Repo](https://github.com/cybergis/rs-embed)
- **Popularity:** 170 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/cybergis/rs-embed/pull/85) · [2](https://github.com/cybergis/rs-embed/pull/28) · [3](https://github.com/cybergis/rs-embed/issues/44)

### SatCLIP

**neural-model** · by Microsoft Research · location encoders on ResNet18, ResNet50 and ViT16 (tiny) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2023-12 · maintained

- **What it does:** Contrastively trained location encoder: give it a latitude and longitude and it returns an embedding that summarises what satellite imagery looks like there, useful as extra features for any geospatial model.
- **Good at:** Needs only coordinates (no imagery download); several small variants; MIT licence.
- **Weak at:** Coarse (Sentinel-2 scale context); not for per-pixel work.
- **What people say:** Practitioners using SatCLIP mostly report friction getting it running: it originally had to be used from a clone with no declared dependencies, torchgeo import errors came up, and the README command failed out of the box, prompting community PRs and a modern packaging refactor. One user reproducing the paper's elevation and air-temperature tests got R² close to the paper but a far higher MSE, and asked what preprocessing was missing. The Clay team suggested SatCLIP combined with OSM tags as a better approach than mapping OSM tags to Clay embeddings.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/SatCLIP-ViT16-L40) · [Repo](https://github.com/microsoft/satclip)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41557706) · [2](https://github.com/microsoft/satclip/issues/25) · [3](https://github.com/microsoft/satclip/pull/19) · [4](https://github.com/microsoft/satclip/issues/10) · [5](https://github.com/microsoft/satclip/pull/18) · [6](https://github.com/microsoft/satclip/issues/29)
- **Popularity:** 383 GitHub stars · 4 Hugging Face likes · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “SatCLIP is a model for contrastive pretraining of satellite image-location pairs.” “SatCLIP is trained via contrastive learning, by matching the correct image-location pairs in a batch of images and locations.” [source](https://huggingface.co/microsoft/SatCLIP-ViT16-L40)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Fine-grained geographic problems (i.e. problems constrained to small geographic areas or including many close locations) are out of scope for SatCLIP.” [source](https://huggingface.co/microsoft/SatCLIP-ViT16-L40)
- **Discussions that name it:** [1](https://github.com/microsoft/satclip/pull/24)

### SatlasPretrain models

**neural-model** · by Ai2 · Swin-V2-Base class backbones for NAIP and Sentinel-2 params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2023 · maintained

- **What it does:** Swin backbones pre-trained with many supervised remote sensing labels (buildings, roads, solar farms, vegetation, wind turbines), distributed through TorchGeo.
- **Good at:** Supervised pretraining that gives strong features for aerial and Sentinel-2 imagery; Apache-2.0.
- **Weak at:** Older than OlmoEarth, which Ai2 now recommends for new work; tied to its own label taxonomy.
- **What people say:** Practitioners mostly report friction around the Satlas repo: a broken supplementary-material link, confusion over what the 'coast' dynamic label means, and a renewables data product whose latest file reportedly held no solar farms. Others noted visible tile-border discontinuities that hurt downstream segmentation, erratic segmentation and polygon output when running the Sentinel-2 ResNet50 checkpoint on stacked multi-image inputs, and researchers benchmarking against it asked for the exact 50-image fine-tuning lists to compare directly.
- **Links:** [Hugging Face](https://huggingface.co/torchgeo/satlas) · [Repo](https://github.com/allenai/satlas)
- **Discussion:** [1](https://github.com/allenai/satlas/issues/10) · [2](https://github.com/allenai/satlas/issues/54) · [3](https://github.com/allenai/satlas/issues/29) · [4](https://github.com/allenai/satlas/issues/51) · [5](https://github.com/allenai/satlas/issues/38) · [6](https://github.com/allenai/satlas/issues/26)
- **Popularity:** 291 GitHub stars · 37,218 recent downloads · licence on record: apache-2.0

### SSL4EO-S12 and SSL4EO Landsat backbones

**neural-model** · by TUM Zhu lab (via TorchGeo) · ResNet-18/50 and ViT-small params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-4.0 (Sentinel-2 weights) and CC0-1.0 (Landsat weights) as tagged on the TorchGeo hub repos · released 2023 · maintained

- **What it does:** Small ResNet and ViT backbones pre-trained with MoCo, DINO, MAE or data2vec on a global multi-season Sentinel-1/2 and Landsat corpus.
- **Good at:** Tiny CNN backbones that fine-tune on a CPU or laptop GPU; easiest EO weights to drop into a normal PyTorch pipeline.
- **Weak at:** Plain 2023-era self-supervised features; no time dimension or multi-sensor flexibility.
- **Research note (no link, unverified):** No forum thread read for this entry.
- **Links:** [Hugging Face](https://huggingface.co/torchgeo/resnet50_sentinel2_all_moco)
- **Popularity:** 1 Hugging Face likes · 599 recent downloads · licence on record: cc-by-4.0

### TerraMind 1.0

**neural-model** · by IBM, ESA and Forschungszentrum Juelich · tiny, small, base, large (checkpoints 0.21 GB to 3.8 GB) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2025 · active

- **What it does:** An any-to-any multimodal EO model: it ingests Sentinel-2, Sentinel-1, DEM, land-use maps, NDVI and coordinates, tolerates missing modalities, and can generate one modality from another. Used as a backbone via TerraTorch, with an optional Thinking-in-Modalities mode that predicts land cover as an intermediate step.
- **Good at:** Fusing optical and radar with missing inputs; Apache-2.0 weights; tiny and small sizes that the authors say are meant for edge hardware; many ready TerraTorch configs.
- **Weak at:** Example notebooks have produced broken segmentation for users because of TerraTorch version drift; Apple MPS can fail with the UNet decoder; generation needs pinned diffusers and setuptools versions.
- **What people say:** Issue threads show newcomers getting dotted or random-looking flood masks from the Sen1Floods11 notebook; the maintainer eventually found it was a TerraTorch bug, updated the notebooks, and a tiny model trained for 20 epochs then gave sensible predictions. Others report decoder keyword errors after dependency upgrades.
- **Links:** [Hugging Face](https://huggingface.co/ibm-esa-geospatial/TerraMind-1.0-tiny) · [Repo](https://github.com/IBM/terramind) · [Paper](https://arxiv.org/abs/2504.11171) · [Home](https://ibm.github.io/terramind/)
- **Discussion:** [1](https://github.com/IBM/terramind/issues/38) · [2](https://github.com/IBM/terramind/issues/19) · [3](https://github.com/IBM/terramind/issues/17)
- **Popularity:** 340 GitHub stars · 4 Hugging Face likes · 4,576 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/IBM/terramind/issues/43) · [2](https://github.com/IBM/terramind/issues/35)

### TerraTorch

**library** · by IBM and TorchGeo community · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 · released unknown · active

- **What it does:** Fine-tuning toolkit for geospatial foundation models built on PyTorch Lightning and TorchGeo, with YAML configs for Prithvi, TerraMind and others plus ready decoders.
- **Good at:** Config-driven fine-tuning of Prithvi and TerraMind; updated daily.
- **Weak at:** Version drift between TerraTorch, notebooks and dependencies breaks examples; Mac GPU support patchy.
- **What people say:** Issue threads on TerraMind and Prithvi show most newcomer failures are TerraTorch or dependency version mismatches rather than model problems.
- **Links:** [Repo](https://github.com/torchgeo/terratorch)
- **Discussion:** [1](https://github.com/IBM/terramind/issues/19) · [2](https://github.com/IBM/terramind/issues/38)
- **Popularity:** 890 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “TerraTorch’s main purpose is to provide a flexible fine-tuning framework for Geospatial Foundation Models, which can be interacted with at different abstraction levels.” [source](https://github.com/torchgeo/terratorch)
- **Discussions that name it:** [1](https://github.com/torchgeo/terratorch/pull/342) · [2](https://github.com/torchgeo/terratorch/pull/1112) · [3](https://github.com/torchgeo/terratorch/pull/54) · [4](https://github.com/torchgeo/terratorch/pull/929)

### TESSERA (and GeoTessera)

**neural-model** · by University of Cambridge (ucam-eo) · not stated params · memory need unknown · runs on cpu, nvidia · licence: MIT for the code and GeoTessera library; embedding-data licence not stated on the pages read · released unknown · active

- **What it does:** A foundation model that compresses a full year of Sentinel-1 and Sentinel-2 time series into a 128-channel, 10 m embedding map. The GeoTessera library downloads precomputed global tiles for 2017 to 2025 on demand, so most users never run the model.
- **Good at:** Wall-to-wall global embeddings you can just download; Zarr and browser explorers for land-cover classification with a few labels.
- **Weak at:** Running the model yourself needs heavy Sentinel preprocessing and lots of disk; v2 embeddings are being produced slowly; embeddings from different versions or variants do not mix.
- **Research note (no link, unverified):** No forum thread read for this entry; the maintainers' own README warns that v2 has no guaranteed turnaround and that v1.1 tiles exist only for one variant.
- **Links:** [Repo](https://github.com/ucam-eo/tessera) · [Home](https://github.com/ucam-eo/geotessera)
- **Popularity:** 834 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/ucam-eo/tessera/issues/11)

### TorchGeo

**library** · by Microsoft / TorchGeo community (Linux Foundation) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released unknown · active

- **What it does:** PyTorch library of geospatial datasets, samplers, transforms and a hub of pretrained weights (DOFA, CROMA, SatlasPretrain, SSL4EO, Copernicus-FM, FTW and more).
- **Good at:** The standard way to load EO weights and datasets; huge ecosystem; very active.
- **Weak at:** Not a model itself; large dependency stack (GDAL, rasterio).
- **Research note (no link, unverified):** No forum thread read for this entry; it is the base layer for TerraTorch and several other toolkits.
- **Links:** [Repo](https://github.com/torchgeo/torchgeo)
- **Popularity:** 4,261 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “TorchGeo is a PyTorch domain library, similar to torchvision, providing datasets, samplers, transforms, and pre-trained models specific to geospatial data.” [source](https://github.com/torchgeo/torchgeo)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=35268279) · [2](https://github.com/torchgeo/torchgeo/pull/3309)

### CROMA

**neural-model** · by Fuller et al. (academic) · base and large params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023 · stale

- **What it does:** Contrastive radar-optical masked autoencoder that jointly learns from Sentinel-1 and Sentinel-2; weights also hosted in TorchGeo.
- **Good at:** Radar plus optical fusion with a permissive licence.
- **Weak at:** Repository has seen no updates since early 2024; newer models cover the same ground.
- **Research note (no link, unverified):** No forum thread read for this entry.
- **Links:** [Hugging Face](https://huggingface.co/torchgeo/croma) · [Repo](https://github.com/antofuller/CROMA)
- **Popularity:** 60 GitHub stars · 513 recent downloads · licence on record: mit

### GeoChat (7B) and EarthDial (4B)

**neural-model** · by MBZUAI (GeoChat); EarthDial authors · 7B (GeoChat), 4.1B (EarthDial) params · needs about 5 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 (GeoChat); no licence tag on the EarthDial Hub mirror · released 2024-02 · stale

- **What it does:** Remote-sensing vision-language chat models: ask questions about an aerial image, ground objects by region, describe scenes. EarthDial adds multispectral and multi-temporal inputs.
- **Good at:** Natural-language questions about aerial scenes; community GGUF builds of GeoChat exist so it fits in about 5 GB quantized.
- **Weak at:** Based on older LLaVA-class stacks; GeoChat's last update was March 2024; quantized builds are community-made.
- **Research note (no link, unverified):** No forum thread read for this entry; the Hub shows GeoChat-7B at several thousand downloads and a community GGUF conversion, so people do run it locally.
- **Links:** [Hugging Face](https://huggingface.co/MBZUAI/geochat-7B)
- **Popularity:** 28 Hugging Face likes · 6,681 recent downloads · licence on record: apache-2.0

### Prithvi-EO-1.0 (100M)

**neural-model** · by IBM and NASA · 100M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2023 · superseded

- **What it does:** The first Prithvi: a ViT trained on HLS imagery over the contiguous US, used for flood, burn-scar and crop fine-tunes.
- **Good at:** Many published fine-tuned checkpoints and tutorials; small enough for laptops.
- **Weak at:** Superseded by Prithvi-EO-2.0; US-centred training data.
- **Research note (no link, unverified):** No forum thread read for this entry; the Hub shows it still has hundreds of likes, and community fine-tunes such as flood-foundation models are built on the 2.0 line now.
- **Links:** [Hugging Face](https://huggingface.co/ibm-nasa-geospatial/Prithvi-EO-1.0-100M)
- **Popularity:** 295 Hugging Face likes · 1,298 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Prithvi-EO-1.0 is a first-of-its-kind temporal Vision transformer pre-trained by the IBM and NASA team on contiguous US Harmonised Landsat Sentinel 2 (HLS) data.” “The model adopts a self-supervised encoder developed with a ViT architecture and Masked AutoEncoder (MAE) learning strategy, with an MSE loss function.” [source](https://huggingface.co/ibm-nasa-geospatial/Prithvi-EO-1.0-100M)

## Where to watch

- allenai/olmoearth_pretrain and olmoearth_projects
- IBM/terramind and terrastackai/terratorch
- NASA-IMPACT and ibm-nasa-geospatial on the Hub
- torchgeo/torchgeo model hub
- taylor-geospatial/state-of-gfms and VMarsocci/pangaea-bench (comparison harnesses)
- Jack-bo1220/Awesome-Remote-Sensing-Foundation-Models
- r/remotesensing, r/gis and the TorchGeo and TerraTorch GitHub discussions
