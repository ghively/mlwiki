# Canopy height and above-ground biomass estimation

*Family: [Geospatial & earth observation](README.md) · 9 entries · maturity: moving-fast · researched 2026-12-02*

Predicts tree or vegetation height and the mass of living plant material per pixel from optical or radar satellite imagery, usually trained against spaceborne or airborne lidar such as GEDI.

**Uses:** Forest carbon accounting and nature-based-solution verification; Mapping tree height from high-resolution imagery for forestry and fire-risk models; Gap-filling lidar coverage with continuous maps; Tracking deforestation and regrowth over time; Cheap baselines using tabular models on GEDI footprints

## State of play

Open canopy-height models now come in three flavours: Meta's high-resolution models built on a self-supervised ViT and trained on commercial 0.6 m imagery (v1 with a DINO backbone, and a 2026 gated v2 on DINOv3), ETH's 10 m global Sentinel-2 model trained against GEDI, and IBM's Granite geospatial fine-tunes of Prithvi for canopy height and biomass from Harmonized Landsat-Sentinel imagery. Biomass is harder: it is rarely observed directly, labels are sparse lidar-derived estimates, and models saturate in dense forest, so most users compare several products or fit their own gradient-boosting model on GEDI footprints. Tooling around GEDI data (gediDB, pySL4Land) is mature. Models trained in one region generalise poorly elsewhere and a third-party validation card for the Meta v2 mirror shows substantial disagreement with its reference tiles, so local validation is essential. Airborne-lidar tree-height tools (lidR) are covered under tree-crown catalog entries.

## What's still missing

No open model reliably estimates biomass in dense tropical forest or transfers between regions; GEDI-trained maps are all noisy there. There is no small open model that combines radar and optical canopy height at meter scale for free.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Canopy Height Model v2 (DINOv3 ViT-L, Meta)](#canopy-height-model-v2-dinov3-vit-l-meta) | neural-model | 3 GB | ≤16 GB | nvidia, cpu, browser | DINOv3 licence (custom Meta licence, gated on the Hub) | active |
| [Depth Any Canopy (base)](#depth-any-canopy-base) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [gediDB](#gedidb) | library | 2 GB | ≤16 GB | cpu | EUPL-1.2 | active |
| [Gradient-boosting and random-forest regression on GEDI footprints](#gradient-boosting-and-random-forest-regression-on-gedi-footprints) | classical-method | 1 GB | ≤16 GB | cpu | n/a (standard libraries) | active |
| [HighResCanopyHeight (Meta and WRI)](#highrescanopyheight-meta-and-wri) | neural-model | 6 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [BioMassters winning solutions](#biomassters-winning-solutions) | neural-model | 8 GB | ≤16 GB | nvidia | MIT | stale |
| [Global canopy height model (ETH Zurich, Lang et al.)](#global-canopy-height-model-eth-zurich-lang-et-al) | neural-model | ? | ? | nvidia, cpu | MIT | stale |
| [Granite geospatial biomass](#granite-geospatial-biomass) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |
| [Granite geospatial canopy height](#granite-geospatial-canopy-height) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |

## Entries

### Canopy Height Model v2 (DINOv3 ViT-L, Meta)

**neural-model** · by Meta AI · 337M (DINOv3 ViT-L/16 plus DPT head; checkpoint 1.5 GB) params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu, browser · licence: DINOv3 licence (custom Meta licence, gated on the Hub) · released 2026-03 · active

- **What it does:** The successor to the Meta canopy-height model: a DPT head on the DINOv3 satellite ViT-L backbone, distributed as a gated checkpoint with an ONNX conversion for transformers.js and a third-party packaged mirror.
- **Good at:** Canopy height estimation with a more modern backbone and a transformers-compatible pipeline.
- **Weak at:** Gated access; new, so little independent testing; the mirror's own validation card shows large disagreement with its reference tiles.
- **Research note (no link, unverified):** Little discussion beyond the model page; one Hub discussion is a request to add Transformers weights.
- **Links:** [Hugging Face](https://huggingface.co/facebook/dinov3-vitl16-chmv2-dpt-head) · [Repo](https://github.com/facebookresearch/dinov3)
- **Popularity:** 11,851 GitHub stars · 36 Hugging Face likes · 1,059 recent downloads

### Depth Any Canopy (base)

**neural-model** · by DarthReca (Hub user) · 97M (Depth Anything base fine-tune) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-07 · maintained

- **What it does:** A Depth Anything V2 model fine-tuned for canopy height from RGB aerial imagery, with a small variant; usable with the standard transformers depth-estimation pipeline.
- **Good at:** A tiny, easy canopy-height estimator for RGB aerial photos.
- **Weak at:** Trained on US NEON-style imagery only; the card says generalization elsewhere is not guaranteed.
- **Research note (no link, unverified):** Downloads in the tens.
- **Links:** [Hugging Face](https://huggingface.co/DarthReca/depth-any-canopy-base)
- **Popularity:** 2 Hugging Face likes · 72 recent downloads · licence on record: apache-2.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The coverage is limited to the US.” [source](https://huggingface.co/DarthReca/depth-any-canopy-base)

### gediDB

**library** · by Simon Besnard et al. (GFZ Potsdam) · needs about 2 GB of memory (estimate) · runs on cpu · licence: EUPL-1.2 · released 2026 · active

- **What it does:** A toolbox for processing and serving GEDI L2A to L4C lidar data in a queryable tile database, the usual source of training labels for canopy-height and biomass models.
- **Good at:** Building label tables of canopy height or biomass footprints for a region.
- **Weak at:** Requires a data store and download of large GEDI archives.
- **What people say:** A user importing gedidb on Windows gets a TileDB warning that tiledb.cc is deprecated and should be replaced with tiledb.libtiledb.
- **Links:** [Repo](https://github.com/simonbesnard1/gedidb)
- **Discussion:** [1](https://github.com/simonbesnard1/gedidb/issues/17)
- **Popularity:** 20 GitHub stars · licence on record: EUPL-1.2
- **How it works, from the project's page** (picked by a model, not rewritten): “This toolbox enables efficient and flexible data querying and management of large GEDI datasets stored with TileDB, a high-performance, multi-dimensional array database.” [source](https://github.com/simonbesnard1/gedidb)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Whether you're investigating biomass distribution, monitoring forest dynamics, or conducting large-scale ecological studies, gediDB supports users with tools to handle and analyze large GEDI datasets with ease.” [source](https://github.com/simonbesnard1/gedidb)
- **Discussions that name it:** [1](https://github.com/simonbesnard1/gedidb/issues/81) · [2](https://github.com/simonbesnard1/gedidb/issues/102)

### Gradient-boosting and random-forest regression on GEDI footprints

**classical-method** · by community (scikit-learn, XGBoost, LightGBM workflows) · needs about 1 GB of memory (estimate) · runs on cpu · licence: n/a (standard libraries) · released 2020 · active

- **What it does:** Joins GEDI footprint height or biomass values with Sentinel-1, Sentinel-2 and terrain features and fits a tabular regressor, then predicts wall to wall.
- **Good at:** Strong cheap baseline and a way to quantify uncertainty for one region.
- **Weak at:** Saturates in dense forest; spatial autocorrelation makes naive validation optimistic.
- **Research note (no link, unverified):** Dozens of small repos on GitHub follow this recipe (for example Sentinel-1/2 plus GEDI biomass pipelines), which shows it is the common first approach.
- **Links:** [Home](https://scikit-learn.org/)

### HighResCanopyHeight (Meta and WRI)

**neural-model** · by Meta AI and World Resources Institute (Tolan et al.) · self-supervised ViT backbone plus DPT head (model download ~2.9 GB) params · needs about 6 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2023-10 · maintained

- **What it does:** Predicts meter-scale canopy height from 0.5 to 1 m RGB aerial or satellite imagery. Inference code and model checkpoints are on GitHub and a global map is hosted on AWS open data.
- **Good at:** Detailed tree-height maps from high-resolution RGB imagery; the global product covers the whole world.
- **Weak at:** Tile seams: predictions jump at tile boundaries unless you overlap tiles; weights are tied to commercial Maxar-style imagery and the setup scripts need data fetched from S3.
- **What people say:** A user mapping the Himalaya saw jumps at tile edges (for example 18 m to 26 m) and the Meta authors replied to use overlapping tiles and blend them. Another thread complained that the project was incomplete and got a data-download command added to the README.
- **Links:** [Repo](https://github.com/facebookresearch/HighResCanopyHeight)
- **Discussion:** [1](https://github.com/facebookresearch/HighResCanopyHeight/issues/14) · [2](https://github.com/facebookresearch/HighResCanopyHeight/issues/3)
- **Popularity:** 374 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/facebookresearch/HighResCanopyHeight/issues/7) · [2](https://github.com/facebookresearch/HighResCanopyHeight/issues/4) · [3](https://github.com/facebookresearch/HighResCanopyHeight/issues/8) · [4](https://news.ycombinator.com/item?id=42597682)

### BioMassters winning solutions

**neural-model** · by BioMassters challenge winners (hosted by DrivenData) · U-Net and UTAE style networks params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2023-02 · stale

- **What it does:** Code from the winners of the BioMassters competition on predicting Finnish forest biomass from time series of Sentinel-1 and Sentinel-2 imagery.
- **Good at:** Reference recipes for multi-temporal, multi-sensor biomass regression.
- **Weak at:** Competition code, regional to Finland, not packaged for reuse.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/drivendataorg/the-biomassters)
- **Popularity:** 49 GitHub stars · licence on record: MIT

### Global canopy height model (ETH Zurich, Lang et al.)

**neural-model** · by ETH Zurich EcoVision lab (Nico Lang et al.) · CNN ensemble regressing GEDI heights params · memory need unknown · runs on nvidia, cpu · licence: MIT · released 2023-06 · stale

- **What it does:** A 10 m global canopy-height approach using Sentinel-2 imagery and GEDI lidar labels, with code for training and for producing the maps.
- **Good at:** Large-area, 10 m canopy-height mapping with an uncertainty estimate.
- **Weak at:** Pretrained weights are hard to find in the repo; dataset files in HDF5.
- **What people say:** Issues ask for pretrained model files, package versions, and help reading the HDF5 dataset; the repo has not been touched since 2023.
- **Links:** [Repo](https://github.com/langnico/global-canopy-height-model)
- **Discussion:** [1](https://github.com/langnico/global-canopy-height-model/issues/4) · [2](https://github.com/langnico/global-canopy-height-model/issues/8)
- **Popularity:** 195 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “The model estimates canopy top height for every Sentinel-2 image pixel and was trained using sparse GEDI LIDAR data as a reference.” [source](https://github.com/langnico/global-canopy-height-model)
- **Discussions that name it:** [1](https://github.com/langnico/global-canopy-height-model/issues/3)

### Granite geospatial biomass

**neural-model** · by IBM Research · Prithvi-class backbone fine-tune (checkpoint ~1.4 GB) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-06 · stale

- **What it does:** Predicts total above-ground biomass from HLS imagery, fine-tuned on GEDI L4A labels collected from 15 biomes; includes a few-shot fine-tuning notebook for a single biome.
- **Good at:** Biomass maps from HLS with an open, TerraTorch-ready checkpoint.
- **Weak at:** Source repository archived; the notebook environment is fragile.
- **What people say:** A GitHub issue reports the few-shot fine-tuning step in the example notebook failing and asks for the right package versions.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-geospatial-biomass) · [Repo](https://github.com/ibm-granite/granite-geospatial-biomass)
- **Discussion:** [1](https://github.com/ibm-granite/granite-geospatial-biomass/issues/3)
- **Popularity:** 28 GitHub stars · 51 Hugging Face likes · 481 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The granite-geospatial-biomass model is a fine-tuned geospatial foundation model for predicting the total above ground biomass (i.e., living and dead plant material on the Earth's surface) using optical satellite imagery.” “The granite-geospatial-biomass model is a geospatial foundation model that has been fine-tuned using HLS and GEDI data to perform regression.” [source](https://huggingface.co/ibm-granite/granite-geospatial-biomass)

### Granite geospatial canopy height

**neural-model** · by IBM Research · Prithvi-class backbone fine-tune (checkpoint ~1.1 GB) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-11 · stale

- **What it does:** Predicts canopy height from Harmonized Landsat-Sentinel-2 imagery, fine-tuned on GEDI L2A labels from 15 biomes; runs through TerraTorch with a Colab notebook.
- **Good at:** Canopy height from HLS tiles anywhere in its 15 biomes.
- **Weak at:** Source repository is archived; HLS 30 m resolution.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-geospatial-canopyheight) · [Repo](https://github.com/ibm-granite/granite-geospatial-canopyheight)
- **Popularity:** 5 GitHub stars · 19 Hugging Face likes · 14 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The granite-geospatial-canopy-height model is a fine-tuned geospatial foundation model for predicting the canopy height (i.e., height of trees and vegetationon the Earth's surface) using optical satellite imagery.” “The granite-geospatial-canopyheight model is a geospatial foundation model that has been fine-tuned using HLS and GEDI data to perform regression.” [source](https://huggingface.co/ibm-granite/granite-geospatial-canopyheight)

## Where to watch

- Meta AI and WRI canopy-height releases
- IBM Granite geospatial on the Hub
- ETH EcoVision lab
- GEDI and ICESat-2 science teams (NASA)
- ESA Biomass mission data products
