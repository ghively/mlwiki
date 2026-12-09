# Land cover, flood and change detection from satellite imagery

*Family: [Geospatial & earth observation](README.md) · 18 entries · maturity: moving-fast · researched 2026-12-02*

Labels each pixel of satellite or aerial imagery as land-cover class, water or flooded area, or marks where two dates differ, using fine-tuned foundation models, small segmentation networks or classical index and time-series methods.

**Uses:** Flood extent mapping after storms from Sentinel-1 radar or Sentinel-2 optical scenes; Land-cover and land-use maps for planning and carbon accounting; Burn-scar and deforestation change monitoring; Building and infrastructure change detection between two image dates; Cheap baselines before spending effort on a bigger model

## State of play

Practitioners now start from an open geospatial foundation model (Prithvi-EO-2.0, TerraMind, Granite geospatial) and fine-tune a small decoder through TerraTorch or TorchGeo; ready-made flood and burn-scar checkpoints exist for these. For radar flood mapping Microsoft's small Sentinel-1 model is a lightweight open option. Bi-temporal change detection remains a research-heavy area with many Siamese transformer and Mamba models, but toolkits like open-cd and torchange bundle them behind one config system, and the repos often need hand-fixing for custom band counts and CUDA ops. Classic methods stay in daily use: water indices with Otsu thresholds, random forests in Orfeo Toolbox or eo-learn, and CCDC-style time-series break detection. Global land-cover products (Dynamic World, ESA WorldCover, Esri) are consumed as data; the research found no open weights for the models behind them. Cloud cover and domain shift between regions remain the main open problems.

## What's still missing

No open, globally trained land-cover model with released weights comparable to Dynamic World or Esri land cover; those models are consumed only as map products. Open multi-class bi-temporal change detection that works across sensors without retraining is also missing.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ChangeMamba](#changemamba) | neural-model | 6 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [eo-learn](#eo-learn) | library | 4 GB | ≤16 GB | cpu | MIT | maintained |
| [Granite geospatial UKI flood detection](#granite-geospatial-uki-flood-detection) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [Microsoft AI for Good flood model (ai4g-flood)](#microsoft-ai-for-good-flood-model-ai4g-flood) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [NDWI/MNDWI water index with Otsu thresholding](#ndwimndwi-water-index-with-otsu-thresholding) | classical-method | 0.1 GB | ≤16 GB | cpu, phone | n/a (standard method; implemented in scikit-image, rasterio and GIS tools) | active |
| [open-cd](#open-cd) | library | 4 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [OpenEarthMap-SAR baseline U-Net (DFC 2025)](#openearthmap-sar-baseline-u-net-dfc-2025) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | CC-BY-4.0 | maintained |
| [Orfeo ToolBox (OTB)](#orfeo-toolbox-otb) | library | 2 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Prithvi-EO-2.0 (300M) with burn-scar and flood fine-tunes](#prithvi-eo-20-300m-with-burn-scar-and-flood-fine-tunes) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [SegFormer land-cover fine-tunes (DeepGlobe, LoveDA, OpenEarthMap)](#segformer-land-cover-fine-tunes-deepglobe-loveda-openearthmap) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | varies per repository (check each card) | active |
| [TerraMind-base-Flood](#terramind-base-flood) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [torchange (AnyChange, Changen2)](#torchange-anychange-changen2) | library | 8 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [BIT (Bitemporal Image Transformer)](#bit-bitemporal-image-transformer) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | no licence file | stale |
| [ChangeFormer](#changeformer) | neural-model | 3 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [Flood foundation Prithvi 600M (chrimerss)](#flood-foundation-prithvi-600m-chrimerss) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | MIT | stale |
| [Fully convolutional Siamese change detection (FC-EF, FC-Siam-conc, FC-Siam-diff)](#fully-convolutional-siamese-change-detection-fc-ef-fc-siam-conc-fc-siam-diff) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | no licence file | stale |
| [Prithvi-EO-1.0 100M Sen1Floods11 flood checkpoint](#prithvi-eo-10-100m-sen1floods11-flood-checkpoint) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | superseded |
| [pyccd (CCDC continuous change detection)](#pyccd-ccdc-continuous-change-detection) | library | 0.5 GB | ≤16 GB | cpu | Unlicense (repository archived) | stale |

## Entries

### ChangeMamba

**neural-model** · by Hongruixuan Chen et al. (University of Tokyo / RIKEN) · Mamba (VMamba) backbones, tiny to base params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-04 · maintained

- **What it does:** Applies state-space (Mamba) backbones to binary change detection, semantic change detection and building damage assessment.
- **Good at:** Change detection with a linear-cost global-context backbone; covers building damage assessment as well.
- **Weak at:** Needs the compiled mamba selective-scan CUDA ops, so NVIDIA GPU only and awkward to install.
- **What people say:** Issue threads include a missing selective_scan CUDA symbol error at inference and users who cannot match the reported accuracy on SYSU-CD when loading checkpoints.
- **Links:** [Repo](https://github.com/ChenHongruixuan/ChangeMamba)
- **Discussion:** [1](https://github.com/ChenHongruixuan/ChangeMamba/issues/59) · [2](https://github.com/ChenHongruixuan/ChangeMamba/issues/24)
- **Popularity:** 663 GitHub stars · licence on record: Apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “ChangeMamba serves as a strong benchmark for change detection tasks, including binary change detection (MambaBCD), semantic change detection (MambaSCD), and building damage assessment (MambaBDA).” [source](https://github.com/ChenHongruixuan/ChangeMamba)
- **Discussions that name it:** [1](https://github.com/ChenHongruixuan/ChangeMamba/issues/111) · [2](https://github.com/ChenHongruixuan/ChangeMamba/issues/37) · [3](https://github.com/ChenHongruixuan/ChangeMamba/issues/50)

### eo-learn

**library** · by Sinergise (Sentinel Hub) · needs about 4 GB of memory (estimate) · runs on cpu · licence: MIT · released 2018-05 · maintained

- **What it does:** A Python framework that structures Sentinel and other EO data into patches, handles cloud masking and compositing, and plugs into scikit-learn or deep-learning training for land cover and crop mapping.
- **Good at:** End-to-end, reproducible EO pipelines from download to classifier.
- **Weak at:** Heavily oriented to Sentinel Hub data access; a large dependency stack.
- **Research note (no link, unverified):** Widely used in the Sentinel Hub community.
- **Links:** [Repo](https://github.com/sentinel-hub/eo-learn)
- **Popularity:** 1,255 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/sentinel-hub/eo-learn/pull/142)

### Granite geospatial UKI flood detection

**neural-model** · by IBM Research · Prithvi-class backbone fine-tune (checkpoint ~1.1 GB) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-12 · maintained

- **What it does:** Segments surface water and flood from Sentinel-2 and Sentinel-1 imagery, fine-tuned on Copernicus Emergency Management events in the UK and Ireland; the base model can be fine-tuned for other regions.
- **Good at:** Flooded-area maps in the UK and Ireland, with a Colab notebook on a T4.
- **Weak at:** Tuned to UK and Ireland flood events; some events were obscured by cloud in training.
- **Research note (no link, unverified):** The card suggests fine-tuning the base model for other places.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-geospatial-uki-flooddetection)
- **Popularity:** 21 Hugging Face likes · 204 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “This is a fine-tuned geospatial foundation model for detecting flood and surface water in the United Kingdom and Ireland using multispectral and synthetic aperture radar (SAR) satellite imagery.” “The model predicts areas of water from Sentinel-2 and Sentinel-1 SAR imagery and was trained on flood events from the United Kingdom and Ireland, recorded by the Copernicus Emergency Management service (CEMS).” [source](https://huggingface.co/ibm-granite/granite-geospatial-uki-flooddetection)

### Microsoft AI for Good flood model (ai4g-flood)

**neural-model** · by Microsoft AI for Good · small (checkpoint ~30 MB) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024-09 · maintained

- **What it does:** A compact Sentinel-1 radar model that takes a pre-event and post-event pair (VV and VH) and outputs flooded areas. Runs from Planetary Computer queries or local image pairs.
- **Good at:** Flood mapping through cloud cover, with a small model that runs on a laptop.
- **Weak at:** Trained on radiometrically terrain-corrected Sentinel-1 data from a specific provider and needs same-satellite, same-time-of-day image pairs; documents post-filtering for false positives.
- **What people say:** Windows users report a NotImplementedError when loading the checkpoint, because it was saved on Linux or macOS with PosixPath objects. A pull request adds a fix for this cross-platform loading problem.
- **Links:** [Hugging Face](https://huggingface.co/torchgeo/ai4g_flood) · [Repo](https://github.com/microsoft/ai4g-flood)
- **Discussion:** [1](https://github.com/microsoft/ai4g-flood/issues/15) · [2](https://github.com/microsoft/ai4g-flood/pull/16)
- **Popularity:** 74 GitHub stars · 76 recent downloads · licence on record: mit

### NDWI/MNDWI water index with Otsu thresholding

**classical-method** · by community (classic remote sensing) · needs about 0.1 GB of memory (estimate) · runs on cpu, phone · licence: n/a (standard method; implemented in scikit-image, rasterio and GIS tools) · released 1996 · active

- **What it does:** Computes a normalized water index from green and near-infrared or shortwave-infrared bands and picks a threshold automatically (Otsu) to map open water.
- **Good at:** Fast, explainable surface-water maps with no training data; a sensible first baseline for flood work.
- **Weak at:** Struggles with shadows, built-up areas, turbid or vegetated water and anything under cloud.
- **Research note (no link, unverified):** Widely recommended as the first thing to try before any deep model.

### open-cd

**library** · by Kaiyu Li (likyoo) · n/a (model zoo) params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2022-07 · maintained

- **What it does:** An OpenMMLab-style change-detection toolbox with many Siamese and transformer models behind one config system.
- **Good at:** Comparing and training many bi-temporal change detectors on building, land-cover or custom datasets.
- **Weak at:** MMCV/MMSeg version juggling; custom band counts need code changes.
- **What people say:** A highly commented issue describes a 4-band RGB plus near-infrared dataset that trains and validates but fails when drawing test masks; custom-dataset and config questions dominate the tracker.
- **Links:** [Repo](https://github.com/likyoo/open-cd)
- **Discussion:** [1](https://github.com/likyoo/open-cd/issues/53)
- **Popularity:** 912 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Open-CD is an open source change detection toolbox based on a series of open source general vision task tools.” [source](https://github.com/likyoo/open-cd)
- **Discussions that name it:** [1](https://github.com/likyoo/open-cd/issues/6) · [2](https://github.com/likyoo/open-cd/issues/40) · [3](https://github.com/likyoo/open-cd/issues/50) · [4](https://github.com/likyoo/open-cd/issues/13)

### OpenEarthMap-SAR baseline U-Net (DFC 2025)

**neural-model** · by IEEE GRSS Data Fusion Contest organisers via TorchGeo · U-Net with EfficientNet-B4 encoder params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-4.0 · released 2025-07 · maintained

- **What it does:** A baseline U-Net trained for land-cover segmentation directly from SAR imagery (Umbra open data).
- **Good at:** Land cover from radar when optical imagery is cloudy.
- **Weak at:** A contest baseline, not a tuned production model; Umbra imagery is high resolution and not global.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/torchgeo/umbra_gec_unet_effb4_openearthmap_sar)
- **Popularity:** 68 recent downloads · licence on record: cc-by-4.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “This repo contains the baseline model for the 2025 IEEE GRSS Data Fusion Contest Track 1 which is trained on the OpenEarthMap-SAR dataset for land cover land use semantic segmentation.” [source](https://huggingface.co/torchgeo/umbra_gec_unet_effb4_openearthmap_sar)

### Orfeo ToolBox (OTB)

**library** · by CNES (French space agency) and community · needs about 2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2015 · active

- **What it does:** An image-processing library for remote sensing with random-forest and SVM classifiers, segmentation, change detection and large-scene streaming; the SR4RS tool also builds on it.
- **Good at:** Classical supervised land-cover classification on large rasters without loading them into RAM.
- **Weak at:** Learning curve; fewer deep-learning conveniences than the Python stacks.
- **Research note (no link, unverified):** Maintained continuously (the GitHub mirror was updated the same day it was checked).
- **Links:** [Repo](https://github.com/orfeotoolbox/OTB)
- **Popularity:** 397 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/orfeotoolbox/OTB/pull/22) · [2](https://github.com/orfeotoolbox/OTB/pull/27) · [3](https://github.com/orfeotoolbox/OTB/pull/25)

### Prithvi-EO-2.0 (300M) with burn-scar and flood fine-tunes

**neural-model** · by IBM and NASA · 300M (checkpoint ~1.3 GB) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-12 · active

- **What it does:** A multi-temporal Harmonized Landsat-Sentinel-2 foundation model with released fine-tuned checkpoints, including one for burn-scar segmentation; a 100M Prithvi-EO-1.0 checkpoint fine-tuned on Sen1Floods11 water mapping is also on the Hub.
- **Good at:** Starting point for flood, burn-scar and cropland segmentation on HLS-style six-band data using TerraTorch.
- **Weak at:** Expects HLS-like bands and 30 m scale; best on the regions and sensors it was trained on.
- **Research note (no link, unverified):** Hub download counts are high for the base model and modest for the task checkpoints; people mostly use them as backbones inside TerraTorch pipelines.
- **Links:** [Hugging Face](https://huggingface.co/ibm-nasa-geospatial/Prithvi-EO-2.0-300M-BurnScars)
- **Popularity:** 7 Hugging Face likes · 2,991 recent downloads · licence on record: apache-2.0

### SegFormer land-cover fine-tunes (DeepGlobe, LoveDA, OpenEarthMap)

**neural-model** · by community (Hub users) · 3.7M (B0) to 64M (B5) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: varies per repository (check each card) · released 2023 · active

- **What it does:** Community SegFormer fine-tunes for land-cover classes on public datasets, for example segformer-b0 on DeepGlobe and SegFormer fine-tunes on LoveDA and landcover datasets.
- **Good at:** Quick RGB land-cover maps and demos on a small GPU or CPU.
- **Weak at:** Trained on a specific aerial dataset and class list; little validation outside it; cards are thin.
- **Research note (no link, unverified):** Download counts reach into the low thousands for the best of them; mostly used as starting points for fine-tuning.
- **Links:** [Hugging Face](https://huggingface.co/nave1616/SegFormer-landcover-FT)
- **Family** (as declared on Hugging Face): fine-tuned from [nvidia/segformer-b4-finetuned-ade-512-512](https://huggingface.co/nvidia/segformer-b4-finetuned-ade-512-512)
- **Popularity:** 2,409 recent downloads

### TerraMind-base-Flood

**neural-model** · by IBM and ESA · TerraMind base fine-tune (checkpoint ~0.7 GB) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2025-11 · active

- **What it does:** TerraMind base model fine-tuned on the ImpactMesh-Flood dataset with a temporal wrapper that fuses multi-date and multi-sensor inputs (optical, radar, elevation) to map floods.
- **Good at:** Multimodal, multi-temporal flood mapping when you have several sensors for the same event.
- **Weak at:** Brand-new; the technical report is marked as coming soon on the card; needs TerraTorch and the ImpactMesh data modules.
- **Research note (no link, unverified):** Little discussion found beyond the model page.
- **Links:** [Hugging Face](https://huggingface.co/ibm-esa-geospatial/TerraMind-base-Flood)
- **Family** (as declared on Hugging Face): fine-tuned from [ibm-esa-geospatial/TerraMind-1.0-base](https://huggingface.co/ibm-esa-geospatial/TerraMind-1.0-base)
- **Popularity:** 4 Hugging Face likes · 269 recent downloads · licence on record: apache-2.0

### torchange (AnyChange, Changen2)

**library** · by Zhuo Zheng et al. (Stanford) · n/a (model zoo; AnyChange builds on SAM) params · needs about 8 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2024-05 · maintained

- **What it does:** A unified change-representation learning library including AnyChange, a zero-shot approach that reuses the Segment Anything model to find changes between two dates without change-specific training.
- **Good at:** Zero-shot change proposals and synthetic change training data.
- **Weak at:** Zero-shot masks are class-agnostic and need filtering; recent dependency breakages are reported.
- **What people say:** Open issues include a request to release AnyChange on the Hub and recent breakages tied to new Albumentations and verbose-flag changes.
- **Links:** [Repo](https://github.com/Z-Zheng/pytorch-change-models)
- **Discussion:** [1](https://github.com/Z-Zheng/pytorch-change-models/issues/5) · [2](https://github.com/Z-Zheng/pytorch-change-models/issues/42)
- **Popularity:** 271 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/Z-Zheng/pytorch-change-models/issues/9) · [2](https://github.com/Z-Zheng/pytorch-change-models/issues/16)

### BIT (Bitemporal Image Transformer)

**neural-model** · by Hao Chen, Zipeng Qi, Zhenwei Shi (Beihang University) · small (ResNet-18 backbone plus transformer) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: no licence file · released 2021-07 · stale

- **What it does:** An early transformer change detector that turns each image into a few tokens and models context between dates.
- **Good at:** A light, easily understood baseline for building change detection.
- **Weak at:** No licence is stated on the repo; not updated since 2021.
- **Research note (no link, unverified):** Often cited and reimplemented in later toolkits.
- **Links:** [Repo](https://github.com/justchenhao/BIT_CD)
- **Popularity:** 526 GitHub stars

### ChangeFormer

**neural-model** · by Wele Gedara Chaminda Bandara, Vishal Patel (Johns Hopkins) · tens of millions (transformer Siamese) params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2021-12 · stale

- **What it does:** A hierarchical transformer Siamese network that compares two aligned images and predicts a binary change map.
- **Good at:** A well-known transformer baseline for building-change datasets like LEVIR-CD and DSIFN.
- **Weak at:** Binary change only out of the box; users keep asking how to extend it to multiple classes or new datasets.
- **What people say:** The most-commented issues are about multi-class labels and training on new datasets, which suggests people adopt it as a starting recipe and then struggle to adapt it.
- **Links:** [Repo](https://github.com/wgcban/ChangeFormer)
- **Discussion:** [1](https://github.com/wgcban/ChangeFormer/issues/42) · [2](https://github.com/wgcban/ChangeFormer/issues/40)
- **Popularity:** 632 GitHub stars · licence on record: MIT

### Flood foundation Prithvi 600M (chrimerss)

**neural-model** · by community · 600M params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2025-07 · stale

- **What it does:** A community fine-tune of the 600M Prithvi model for flood segmentation, published as a single large checkpoint.
- **Good at:** Larger-backbone flood segmentation experiments.
- **Weak at:** About 6.6 GB of files; sparse documentation; last updated 2025-07.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/chrimerss/flood-foundation-prithvi-600m)
- **Popularity:** 343 recent downloads · licence on record: mit

### Fully convolutional Siamese change detection (FC-EF, FC-Siam-conc, FC-Siam-diff)

**neural-model** · by Rodrigo Caye Daudt (ONERA / ETH) · ~1M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: no licence file · released 2018 · stale

- **What it does:** Small fully convolutional networks that take two co-registered images and output a change map; the standard tiny baselines.
- **Good at:** Training from scratch on small datasets on any machine, including CPU.
- **Weak at:** Older architectures; no pretrained foundation-model features.
- **Research note (no link, unverified):** Still re-implemented as the lower bound in newer papers and toolkits.
- **Links:** [Repo](https://github.com/rcdaudt/fully_convolutional_change_detection)
- **Popularity:** 238 GitHub stars

### Prithvi-EO-1.0 100M Sen1Floods11 flood checkpoint

**neural-model** · by IBM and NASA · 100M (checkpoint ~1.2 GB) params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2023-08 · superseded

- **What it does:** Earlier Prithvi checkpoint fine-tuned for surface-water and flood segmentation on the Sen1Floods11 dataset.
- **Good at:** A small, ready checkpoint for water mapping from Sentinel-2 bands.
- **Weak at:** Superseded by Prithvi-EO-2.0 and TerraMind-based flood models; Hub download counts are near zero.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/ibm-nasa-geospatial/Prithvi-EO-1.0-100M-sen1floods11)
- **Popularity:** 58 Hugging Face likes · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The pretrained Prithvi-EO-1.0-100m model is finetuned to segment the extent of floods on Sentinel-2 images from the Sen1Floods11 dataset.” [source](https://huggingface.co/ibm-nasa-geospatial/Prithvi-EO-1.0-100M-sen1floods11)

### pyccd (CCDC continuous change detection)

**library** · by USGS EROS (LCMAP team) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Unlicense (repository archived) · released 2016-09 · stale

- **What it does:** A Python implementation of the Continuous Change Detection and Classification algorithm that fits harmonic time-series models per pixel and flags breaks in Landsat stacks.
- **Good at:** Dating forest loss, burns and land-use change from long Landsat time series.
- **Weak at:** The listed repository is archived; per-pixel fitting is slow in pure Python.
- **Links:** [Repo](https://github.com/repository-preservation/lcmap-pyccd)
- **Popularity:** 43 GitHub stars · licence on record: Unlicense
- **Discussions that name it:** [1](https://github.com/repository-preservation/lcmap-pyccd/issues/23) · [2](https://github.com/repository-preservation/lcmap-pyccd/issues/47) · [3](https://github.com/repository-preservation/lcmap-pyccd/issues/43) · [4](https://github.com/repository-preservation/lcmap-pyccd/issues/28)

## Where to watch

- IBM Research and NASA geospatial on the Hub (Prithvi, TerraMind, Granite)
- Microsoft AI for Good and the Planetary Computer
- TorchGeo and TerraTorch releases
- Sentinel Hub / eo-learn community
- IEEE GRSS Data Fusion Contest releases
