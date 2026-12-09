# Satellite cloud and shadow masking (OmniCloudMask)

*Family: [Geospatial & earth observation](README.md) · 10 entries · maturity: mature · researched 2026-12-02*

Labels each pixel of a satellite scene as clear, thick cloud, thin cloud or cloud shadow so cloudy pixels can be dropped before analysis or compositing.

**Uses:** Masking Sentinel-2 and Landsat scenes before time-series analysis; Building cloud-free median mosaics; Screening scenes in tasking and archive search; Preparing training data for land-cover, flood and crop models; Onboard or pipeline cloud screening for small satellites

## State of play

Classical rule-based masks (Fmask, Sen2Cor scene classification) are built into most processing chains and remain the default, but they miss thin cloud and shadow. Open learned models fill the gap: OmniCloudMask works across Sentinel-2, Landsat 8, PlanetScope and Maxar from just red, green and near-infrared bands and has become a common drop-in; s2cloudless is the older gradient-boosted pixel classifier; CloudSEN12 gave the community expert-labelled data and pretrained U-Nets. Fmask 5 now combines machine learning with the original geometry-based shadow logic. Licences vary in important ways: OmniCloudMask code and recent weights are MIT but its first weights are non-commercial, and the CloudSEN12 model repos differ between CC0 and non-commercial. Google's Cloud Score+ is Earth Engine only and left out. Typical remaining problems are bright snow, sand or salt flats read as cloud, no-data handling and resolution changes.

## What's still missing

There is no open, validated cloud mask for thin cirrus over snow, ice and bright desert, and none for radar-optical fusion; most users still pair a model with a rule-based mask and manually check problem scenes.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [CloudSEN12 community fine-tunes (Hub)](#cloudsen12-community-fine-tunes-hub) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | varies per repository | active |
| [CloudSEN12 models (cloudsen12_models)](#cloudsen12-models-cloudsen12_models) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | package LGPL-3.0; weights CC0 on one Hub repo and CC-BY-NC-4.0 on another | maintained |
| [Fmask 5 (Physics-informed ML)](#fmask-5-physics-informed-ml) | library | 3 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [OmniCloudMask](#omnicloudmask) | neural-model | 3 GB | ≤16 GB | nvidia, apple, cpu | MIT code; weights V2 to V4 MIT, V1 CC-BY-NC-4.0 | active |
| [python-fmask](#python-fmask) | library | 2 GB | ≤16 GB | cpu | GPL-3.0 | maintained |
| [s2cloudless (Sentinel Hub cloud detector)](#s2cloudless-sentinel-hub-cloud-detector) | neural-model | 1 GB | ≤16 GB | cpu | CC-BY-SA-4.0 | maintained |
| [S2Mosaic](#s2mosaic) | library | 3 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [MAJA (CNES multi-temporal cloud and atmosphere)](#maja-cnes-multi-temporal-cloud-and-atmosphere) | library | ? | ? | cpu | Apache-2.0 | stale |
| [SEnSeI (Sensor-Independent cloud masking)](#sensei-sensor-independent-cloud-masking) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | GPL-3.0 | stale |
| [VHR cloudmask (NASA CISTO)](#vhr-cloudmask-nasa-cisto) | neural-model | 3 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | stale |

## Entries

### CloudSEN12 community fine-tunes (Hub)

**neural-model** · by community (various Hub users) · U-Net and CLIPSeg variants params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: varies per repository · released 2026 · active

- **What it does:** Hub-hosted U-Net and CLIPSeg fine-tunes trained on CloudSEN12 or CloudSEN12+ data.
- **Good at:** Starting points for text-prompted or custom cloud masks.
- **Weak at:** Unreviewed cards and unspecified licences on some.
- **Research note (no link, unverified):** Download counts are in the tens to low hundreds.
- **Links:** [Hugging Face](https://huggingface.co/Ritberger/cloudsen12-unet-cloud-detection)
- **Popularity:** 277 recent downloads

### CloudSEN12 models (cloudsen12_models)

**neural-model** · by IPL-UV, Universitat de Valencia (Aybar, Mateo-Garcia, Gomez-Chova) · small U-Nets (checkpoints ~0.2 to 0.4 GB) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: package LGPL-3.0; weights CC0 on one Hub repo and CC-BY-NC-4.0 on another · released 2022 · maintained

- **What it does:** Pretrained cloud and shadow models from the CloudSEN12 project, trained on 13-band Sentinel-2 L1C or 12-band L2A inputs from an expert-labelled global dataset; run with a Python package.
- **Good at:** Well-labelled training data heritage and models for both L1C and L2A inputs.
- **Weak at:** Weight licences differ per repo; check before commercial use.
- **Research note (no link, unverified):** Little public chatter found beyond the dataset papers.
- **Links:** [Hugging Face](https://huggingface.co/tacofoundation/CloudSEN12-models) · [Repo](https://github.com/IPL-UV/cloudsen12_models) · [Home](https://ipl-uv.github.io/cloudsen12_models/)
- **Popularity:** 4 GitHub stars · 2 Hugging Face likes · licence on record: cc0-1.0

### Fmask 5 (Physics-informed ML)

**library** · by GERSL (Zhe Zhu, University of Connecticut) · small segmentation networks plus physical shadow rules params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2025-10 · active

- **What it does:** The latest of the Fmask line: machine-learning cloud detection plus geometry-based shadow detection for Landsat 4 to 9 and Sentinel-2 L1C, with UPL and LPL model options and tuning on your own scenes.
- **Good at:** A widely trusted scientific mask for Landsat and Sentinel-2 that handles shadows explicitly.
- **Weak at:** Install is a conda-and-pip assembly (rasterio, GDAL, segmentation-models-pytorch); Hawaii and other tricky landscapes can fail.
- **What people say:** An issue thread collects problem scenes; a USGS land-cover team reported cases in Hawaii where it struggles.
- **Links:** [Repo](https://github.com/GERSL/Fmask)
- **Discussion:** [1](https://github.com/GERSL/Fmask/issues/1)
- **Popularity:** 34 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/GERSL/Fmask/pull/6)

### OmniCloudMask

**neural-model** · by Nick Wright et al. (DPIRD-DMA on GitHub) · RegNetY-004, EdgeNeXt-small and ConvNeXtV2-nano ensemble (weights ~0.5 GB) params · needs about 3 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT code; weights V2 to V4 MIT, V1 CC-BY-NC-4.0 · released 2024-06 · active

- **What it does:** A Python library that segments cloud and cloud shadow from just red, green and near-infrared bands at 10 to 50 m (5 m in the newest versions). Outputs clear, thick cloud, thin cloud and shadow. Validated on Sentinel-2, Landsat 8, PlanetScope and Maxar imagery.
- **Good at:** Sensor-agnostic masking from only three bands; installs with pip and has loaders for Sentinel-2 SAFE files, HLS and PlanetScope.
- **Weak at:** Reported false cloud over bright lagoon and reef areas; the model is sensitive to band order; resolution choice matters.
- **What people say:** Users like the accuracy at 10 m but report large false regions when running on 20 m Sentinel-2 bands, areas that are always labeled cloud over a Pacific atoll, no-data pixels sharing the clear label, and different results when the band order is swapped.
- **Links:** [Hugging Face](https://huggingface.co/NickWright/OmniCloudMask) · [Repo](https://github.com/DPIRD-DMA/OmniCloudMask) · [Home](https://omnicloudmask.readthedocs.io/)
- **Family** (as declared on Hugging Face): fine-tuned from [timm/convnextv2_nano.fcmae_ft_in1k](https://huggingface.co/timm/convnextv2_nano.fcmae_ft_in1k)
- **Discussion:** [1](https://github.com/DPIRD-DMA/OmniCloudMask/issues/9) · [2](https://github.com/DPIRD-DMA/OmniCloudMask/issues/1) · [3](https://github.com/DPIRD-DMA/OmniCloudMask/issues/11) · [4](https://github.com/DPIRD-DMA/OmniCloudMask/issues/25)
- **Popularity:** 219 GitHub stars · 4 Hugging Face likes · licence on record: other
- **Discussions that name it:** [1](https://github.com/DPIRD-DMA/OmniCloudMask/issues/32)

### python-fmask

**library** · by UBARSC (Sam Gillingham, Neil Flood) · n/a (rule-based) params · needs about 2 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2015 · maintained

- **What it does:** A Python implementation of the original Fmask rule-based cloud and shadow algorithm for Landsat and Sentinel-2, used as a command-line tool.
- **Good at:** Classic, deterministic and auditable cloud and shadow masks without training data.
- **Weak at:** Rule-based; weak on thin cloud; GPL-3.0 licence.
- **What people say:** Users want python-fmask published as an official PyPI package, so it can be pip-installed as a dependency and is protected from name conflicts.
- **Links:** [Repo](https://github.com/ubarsc/python-fmask)
- **Discussion:** [1](https://github.com/ubarsc/python-fmask/issues/30)
- **Popularity:** 79 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/ubarsc/python-fmask/issues/45) · [2](https://github.com/ubarsc/python-fmask/issues/44) · [3](https://github.com/ubarsc/python-fmask/issues/6) · [4](https://github.com/ubarsc/python-fmask/issues/14)

### s2cloudless (Sentinel Hub cloud detector)

**neural-model** · by Sinergise (Sentinel Hub) · gradient-boosted trees on 10 Sentinel-2 bands params · needs about 1 GB of memory (estimate) · runs on cpu · licence: CC-BY-SA-4.0 · released 2018-01 · maintained

- **What it does:** A pixel-based cloud detector for Sentinel-2 that uses a gradient-boosted classifier on band values, with an optional morphological step for the cloud probability mask.
- **Good at:** Fast on CPU, tiny, easy to reason about; works as a cloud-probability layer for compositing.
- **Weak at:** Pixel-wise, no context; no shadow detection; share-alike licence.
- **What people say:** One user asks for an example of preparing Sentinel-2 bands as an ndarray input without using the WMS service.
- **Links:** [Repo](https://github.com/sentinel-hub/sentinel2-cloud-detector)
- **Discussion:** [1](https://github.com/sentinel-hub/sentinel2-cloud-detector/issues/1)
- **Popularity:** 499 GitHub stars · licence on record: CC-BY-SA-4.0

### S2Mosaic

**library** · by DPIRD-DMA · n/a (uses OmniCloudMask) params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024-08 · active

- **What it does:** Creates cloud-free Sentinel-2 mosaics for a tile, bounding box or polygon by choosing scenes and masking clouds, with OmniCloudMask as the mask.
- **Good at:** One-call cloud-free composites from public Sentinel-2 archives.
- **Weak at:** Relies on the quality of the underlying mask.
- **What people say:** Users report that the AWS source is hard-coded to an older Sentinel-2 L2A collection, and one hit a failure fetching tiles by grid ID in Databricks. A contributor added a cloud-percentage filter because the cloud mask did poorly on mostly cloudy scenes.
- **Links:** [Repo](https://github.com/DPIRD-DMA/S2Mosaic)
- **Discussion:** [1](https://github.com/DPIRD-DMA/S2Mosaic/issues/5) · [2](https://github.com/DPIRD-DMA/S2Mosaic/issues/3) · [3](https://github.com/DPIRD-DMA/S2Mosaic/pull/1)
- **Popularity:** 75 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “S2Mosaic is a Python package for creating cloud-free mosaics from Sentinel-2 satellite imagery.” “It can mosaic full MGRS tiles, rectangular bounds, or polygon AOIs over a chosen time window, with configurable scene ordering, masking, aggregation, and export options.” [source](https://github.com/DPIRD-DMA/S2Mosaic)
- **Discussions that name it:** [1](https://github.com/DPIRD-DMA/S2Mosaic/issues/2)

### MAJA (CNES multi-temporal cloud and atmosphere)

**library** · by CNES and DLR · n/a (multi-temporal rules) params · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2016 · stale

- **What it does:** CNES's Level-2A processor that uses temporal series of images to detect clouds and shadows and correct the atmosphere; powers French Theia products.
- **Good at:** High-quality multi-date masks for operational production.
- **Weak at:** Heavy setup; the GitHub mirror has not been updated since 2021 and points to a newer repository.
- **Links:** [Repo](https://github.com/CNES/MAJA)
- **Popularity:** 147 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/CNES/MAJA/issues/5) · [2](https://github.com/CNES/MAJA/issues/55) · [3](https://github.com/CNES/MAJA/issues/24) · [4](https://github.com/CNES/MAJA/issues/14)

### SEnSeI (Sensor-Independent cloud masking)

**neural-model** · by Alistair Francis (University of Oxford) · encoder plus segmentation network params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: GPL-3.0 · released 2021-05 · stale

- **What it does:** A spectral encoder that lets a single cloud-mask model take any set of bands from different satellites, so it can be trained on one sensor and applied to another.
- **Good at:** Sensor-independent cloud detection across mixed instrument sets.
- **Weak at:** Research code, last updated in 2021.
- **Links:** [Repo](https://github.com/aliFrancis/SEnSeI)
- **Popularity:** 8 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “A python 3 package for developing sensor independent deep learning models for cloud masking in satellite imagery.” [source](https://github.com/aliFrancis/SEnSeI)
- **Discussions that name it:** [1](https://github.com/aliFrancis/SEnSeI/issues/1)

### VHR cloudmask (NASA CISTO)

**neural-model** · by NASA Center for Climate Simulation, CISTO data science group · U-Net-class, checkpoint ~0.75 GB params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2023-12 · stale

- **What it does:** A cloud-mask model for very-high-resolution commercial imagery of the kind NASA uses for ice and vegetation mapping.
- **Good at:** VHR cloud masks where Sentinel-2 oriented tools do not fit.
- **Weak at:** Sparse documentation; one-off release.
- **Research note (no link, unverified):** Zero downloads recorded.
- **Links:** [Hugging Face](https://huggingface.co/nasa-cisto-data-science-group/vhr-cloudmask)
- **Popularity:** licence on record: apache-2.0

## Where to watch

- DPIRD-DMA (OmniCloudMask, S2Mosaic)
- IPL-UV CloudSEN12 and the CloudSEN12+ dataset
- GERSL Fmask
- Sentinel Hub / Sinergise
- ESA Sen2Cor and SNAP forums
