# Field boundary and agricultural parcel delineation (Delineate Anything, Fields of the World)

*Family: [Geospatial & earth observation](README.md) · 7 entries · maturity: moving-fast · researched 2026-12-02*

Finds the outlines of individual agricultural fields or parcels in satellite and aerial images and returns them as polygons.

**Uses:** Building field-boundary layers for crop monitoring and yield models; Farm-level analytics without a cadastral dataset; Subsidy and insurance checks against declared parcels; Preparing field masks for per-field crop-type classification; Country-scale field inventories

## State of play

Two open lines dominate. Delineate Anything (v2, an AGPL YOLO-style instance model trained on a 73-million-field dataset at 0.25 to 10 m resolution) is the practical choice when you have RGB imagery at almost any resolution and want polygons directly. The Fields of the World project provides a Sentinel-2 two-season segmentation baseline (field, boundary, background), a command-line tool that downloads imagery, predicts and polygonizes, and newer PlanetScope 3 m models. Older work (ResUNet-a field delineation from Sinergise, the DECODE approach) is still referenced but stale. Parcels and fields differ: models can merge neighbouring fields on high-resolution orthophotos, and no model tells you the legal parcel. AGPL and non-commercial licences matter for products. Classical segmentation (mean-shift, watershed) still works as a preprocessing or fallback tool.

## What's still missing

Nothing open predicts legal cadastral parcels with confidence scores or separates fields from parcels reliably; permissive-licence (MIT or Apache) field models at meter resolution are missing, since the strongest ones are AGPL or non-commercial.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Delineate Anything (v2)](#delineate-anything-v2) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | AGPL-3.0 | active |
| [Delineate Anything small, TorchGeo and ONNX builds](#delineate-anything-small-torchgeo-and-onnx-builds) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, browser | AGPL-3.0 | maintained |
| [Fields of the Planet (FTP-PRUE+ B3 and B7)](#fields-of-the-planet-ftp-prue-b3-and-b7) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | CC-BY-NC-4.0 (non-commercial) | active |
| [Fields of the World baselines and ftw CLI](#fields-of-the-world-baselines-and-ftw-cli) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple | MIT (code); model weights have their own licences (some CC-BY, some non-commercial) | active |
| [Mean-shift and watershed segmentation (OTB, scikit-image)](#mean-shift-and-watershed-segmentation-otb-scikit-image) | classical-method | 2 GB | ≤16 GB | cpu | Apache-2.0 (OTB); BSD-3-Clause (scikit-image) | active |
| [DECODE (Fractal ResUNet)](#decode-fractal-resunet) | neural-model | 4 GB | ≤16 GB | nvidia | no licence file | stale |
| [Sinergise field-delineation (ResUNet-a)](#sinergise-field-delineation-resunet-a) | neural-model | 6 GB | ≤16 GB | nvidia | MIT (repository archived) | stale |

## Entries

### Delineate Anything (v2)

**neural-model** · by Mykola Lavreniuk, Nataliia Kussul and colleagues (listed with ESA APEX) · YOLO-style instance segmentation (small build ~20 MB, full checkpoint ~0.3 GB) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: AGPL-3.0 · released 2025-04 · active

- **What it does:** A resolution-agnostic field instance-segmentation model trained on a 73-million-instance dataset from 61 countries; v2 was accepted at ECCV 2026. Works from RGB tiles with a merging step for seams; runs in QGIS and there is a Hugging Face demo.
- **Good at:** Direct field polygons from almost any imagery source and resolution without retraining.
- **Weak at:** Over-merging of neighbouring fields on very high-resolution orthophotos; AGPL-3.0 licence limits closed use; models distinguish fields from parcels only roughly.
- **What people say:** A QGIS user on 0.6 m orthophotos reported one giant polygon merging six cultivated areas while missing visible boundaries. Other threads ask for dataset availability, for the weights to be published on the Hub, and whether the post-processing stage can be used on masks from another model.
- **Links:** [Hugging Face](https://huggingface.co/MykolaL/DelineateAnything) · [Repo](https://github.com/Lavreniuk/Delineate-Anything) · [Paper](https://arxiv.org/abs/2504.02534) · [Home](https://lavreniuk.github.io/Delineate-Anything/)
- **Discussion:** [1](https://github.com/Lavreniuk/Delineate-Anything/issues/42) · [2](https://github.com/Lavreniuk/Delineate-Anything/issues/1) · [3](https://github.com/Lavreniuk/Delineate-Anything/issues/7)
- **Popularity:** 174 GitHub stars · 11 Hugging Face likes · 26,588 recent downloads · licence on record: agpl-3.0
- **Discussions that name it:** [1](https://github.com/Lavreniuk/Delineate-Anything/issues/3)

### Delineate Anything small, TorchGeo and ONNX builds

**neural-model** · by TorchGeo community and Hub users · small model (~20 MB file) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: AGPL-3.0 · released 2025-07 · maintained

- **What it does:** Re-hosted and converted small variants of Delineate Anything for TorchGeo and ONNX runtimes.
- **Good at:** Embedding field delineation in other Python or edge pipelines.
- **Weak at:** Download counts are small; inherits AGPL-3.0.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/torchgeo/delineate-anything-s)
- **Popularity:** 151 recent downloads · licence on record: agpl-3.0

### Fields of the Planet (FTP-PRUE+ B3 and B7)

**neural-model** · by Taylor Geospatial Institute and collaborators · 13M (B3) and 67M (B7) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-NC-4.0 (non-commercial) · released 2026-07 · active

- **What it does:** 3 m PlanetScope field-boundary models from the Fields of the Planet companion to FTW, with U-Net decoders on EfficientNet encoders and ONNX exports.
- **Good at:** Higher-resolution (3 m) field boundaries than Sentinel-2, with tiny checkpoints.
- **Weak at:** Non-commercial licence; needs PlanetScope data, which is commercial.
- **Research note (no link, unverified):** Very new and very few downloads.
- **Links:** [Hugging Face](https://huggingface.co/fieldsoftheworld/ftp-b3)
- **Popularity:** 1 Hugging Face likes · 48 recent downloads · licence on record: cc-by-nc-4.0

### Fields of the World baselines and ftw CLI

**neural-model** · by Fields of the World project (Kerner Lab, Taylor Geospatial) · U-Net with EfficientNet encoders (several checkpoint sizes) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT (code); model weights have their own licences (some CC-BY, some non-commercial) · released 2024-09 · active

- **What it does:** A Sentinel-2 field-boundary baseline: pairs of images from planting and harvest windows feed a 3-class segmentation model (field, boundary, background); the ftw command downloads imagery, runs inference and polygonizes to GeoParquet. The CLI also wraps Delineate Anything.
- **Good at:** A reproducible, CPU-capable, country-scale Sentinel-2 pipeline with downloadable pretrained checkpoints.
- **Weak at:** Needs two aligned seasonal scenes; the tool depends on the GDAL/rasterio stack and tracker issues cover environment and output-format errors.
- **What people say:** Issues include a request to split the CLI into its own repository, an inference example that did not work, and hard-coded coordinate system problems when polygonizing.
- **Links:** [Hugging Face](https://huggingface.co/fieldsoftheworld/ftw-q) · [Repo](https://github.com/fieldsoftheworld/ftw-baselines) · [Home](https://fieldsofthe.world/)
- **Discussion:** [1](https://github.com/fieldsoftheworld/ftw-baselines/issues/28) · [2](https://github.com/fieldsoftheworld/ftw-baselines/issues/14) · [3](https://github.com/fieldsoftheworld/ftw-baselines/issues/160)
- **Popularity:** 164 GitHub stars · licence on record: cc-by-4.0
- **Discussions that name it:** [1](https://github.com/fieldsoftheworld/ftw-baselines/pull/144) · [2](https://github.com/fieldsoftheworld/ftw-baselines/pull/185) · [3](https://github.com/fieldsoftheworld/ftw-baselines/pull/167) · [4](https://github.com/fieldsoftheworld/ftw-baselines/pull/123)

### Mean-shift and watershed segmentation (OTB, scikit-image)

**classical-method** · by Orfeo Toolbox and scikit-image communities · needs about 2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 (OTB); BSD-3-Clause (scikit-image) · released 2015 · active

- **What it does:** Classic large-scale mean-shift segmentation, region growing and watershed on imagery or edge maps, then polygonize.
- **Good at:** Works with no training data and scales to big rasters; a fallback when the deep models fail on your imagery.
- **Weak at:** Over- and under-segments heterogeneous fields; needs parameter tuning per region.
- **Research note (no link, unverified):** Used as the baseline in many field-boundary papers.
- **Links:** [Repo](https://github.com/orfeotoolbox/OTB)
- **Popularity:** 397 GitHub stars · licence on record: Apache-2.0

### DECODE (Fractal ResUNet)

**neural-model** · by Francois Waldner (CSIRO) and colleagues · Fractal ResUNet (MXNet) params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: no licence file · released 2020-11 · stale

- **What it does:** Python code for the DECODE method: a fractal ResUNet predicts field extent, boundary and distance, then conventional segmentation closes contours.
- **Good at:** An early convolutional approach to boundaries that explains the 3-output design reused by later models.
- **Weak at:** MXNet code and no licence; not maintained since 2021.
- **Links:** [Repo](https://github.com/waldnerf/decode)
- **Popularity:** 55 GitHub stars
- **Discussions that name it:** [1](https://github.com/waldnerf/decode/issues/1)

### Sinergise field-delineation (ResUNet-a)

**neural-model** · by Sinergise (Sentinel Hub) · ResUNet-a (tens of millions) params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: MIT (repository archived) · released 2020-10 · stale

- **What it does:** A Sentinel-2 field-delineation pipeline built on eo-learn and the ResUNet-a architecture, producing extent, boundary and distance masks.
- **Good at:** A documented, end-to-end open recipe for per-field extents from Sentinel-2.
- **Weak at:** Archived; superseded by newer models.
- **Research note (no link, unverified):** Cited as an early reference.
- **Links:** [Repo](https://github.com/sentinel-hub/field-delineation)
- **Popularity:** 165 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/sentinel-hub/field-delineation/issues/19) · [2](https://github.com/sentinel-hub/field-delineation/issues/14) · [3](https://github.com/sentinel-hub/field-delineation/issues/1)

## Where to watch

- Fields of the World project and source.coop
- Delineate Anything authors and ESA APEX
- Taylor Geospatial Institute (Fields of the Planet)
- Hugging Face tags for field-boundary segmentation
- TorchGeo model weights
