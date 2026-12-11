# Galaxy morphology

*Family: [Science, bio & medical](README.md) · 8 entries · maturity: moving-fast · researched 2026-12-02*

Classifies galaxy shapes (spiral, elliptical, bars, mergers) or measures morphology from survey images using trained networks or classical statistics.

**Uses:** Sorting survey images by morphology; Finding rare types such as rings and mergers; Embedding and similarity search over galaxy images; Measuring concentration, asymmetry and Sersic profiles

## State of play

Zoobot is the established toolkit: encoders pretrained on Galaxy Zoo volunteer votes, fine-tunable on small labelled sets, runs on CPU and is part of the Euclid pipeline. Newer multimodal foundation models (AstroCLIP, AION-1, AstroPT) provide embeddings from images and spectra, with MIT, MIT and AGPL or CC-BY-SA terms. Classical measurements (statmorph, photutils-style segmentation, Sersic fits) remain the standard for non-parametric morphology. Open problems are domain shift between surveys, labelling noise and fitting foundation models in 16 GB.

## What's still missing

No small open model handles multiple surveys (Euclid, Rubin, DESI) with calibrated uncertainty out of the box; foundation models above the base size do not fit in 16 GB.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AION-1 (base)](#aion-1-base) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu | MIT | active |
| [AstroCLIP](#astroclip) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [AstroPT](#astropt) | neural-model | 0.5 GB | ≤16 GB | nvidia, cpu | AGPL-3.0 code; Hub v2.0 weights CC-BY-SA-4.0 | active |
| [Galaxy Zoo label sets](#galaxy-zoo-label-sets) | classical-method | ? | ? | cpu | dataset terms vary; check each release | active |
| [Galaxy10 DECaLS community classifiers](#galaxy10-decals-community-classifiers) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [photutils (source detection and segmentation)](#photutils-source-detection-and-segmentation) | library | 0.5 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [statmorph](#statmorph) | classical-method | 0.5 GB | ≤16 GB | cpu | BSD-3-Clause | maintained |
| [Zoobot](#zoobot) | library | 1 GB | ≤16 GB | cpu, nvidia | GPL-3.0 code; Hub encoders tagged Apache-2.0 | active |

## Entries

### AION-1 (base)

**neural-model** · by Polymathic AI · 318M params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2025-10 · active

- **What it does:** Omnimodal astronomy model trained across Legacy Survey, HSC, Gaia, SDSS and DESI data that maps between modalities.
- **Good at:** One model for images, spectra and catalogue data; base size fits easily.
- **Weak at:** Larger siblings may not fit; early adoption.
- **Research note (no link, unverified):** About 48K downloads.
- **Links:** [Hugging Face](https://hf.co/polymathic-ai/aion-base) · [Paper](https://arxiv.org/abs/2510.17960)

### AstroCLIP

**neural-model** · by Polymathic AI · 370M (302M image ViT plus 43M spectrum encoder) params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2023-10 · maintained

- **What it does:** Cross-modal galaxy model aligning DESI Legacy Survey images with DESI spectra in one embedding space for similarity search and property prediction.
- **Good at:** Embedding search and few-shot property regression from images alone.
- **Weak at:** Training needed many A100s; Linux and PyTorch 2 only tested; fixed to DESI-style inputs.
- **What people say:** Users report that the Hugging Face dataset download times out shortly after starting, and that loading the legacy_survey dataset fails. Others found the legacy survey image files too large to use and asked for a cross-matched version.
- **Links:** [Hugging Face](https://hf.co/polymathic-ai/astroclip) · [Repo](https://github.com/PolymathicAI/AstroCLIP) · [Paper](https://arxiv.org/abs/2310.03024)
- **Discussion:** [1](https://github.com/PolymathicAI/AstroCLIP/issues/18) · [2](https://github.com/PolymathicAI/AstroCLIP/issues/15) · [3](https://github.com/PolymathicAI/AstroCLIP/issues/21)
- **Popularity:** 185 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/PolymathicAI/AstroCLIP/issues/20)

### AstroPT

**neural-model** · by Michael Smith (Aspia Space) and collaborators · about 95M (v2.0, per example path) params · needs about 0.5 GB of memory (estimate) · runs on nvidia, cpu · licence: AGPL-3.0 code; Hub v2.0 weights CC-BY-SA-4.0 · released 2023 · active

- **What it does:** Autoregressive transformer for astronomical images and SEDs derived from nanoGPT, with DESI Legacy and Euclid checkpoints.
- **Good at:** Small foundation model that is easy to fine-tune; Euclid variants exist.
- **Weak at:** Copyleft licences (AGPL code, share-alike weights) complicate reuse.
- **What people say:** Users report that loading GalaxyImageDataset failed in astropt v2.0 when training linear probes. Recent changes add HDF5 image input and a BERT-style masked autoencoder training loop.
- **Links:** [Hugging Face](https://hf.co/Smith42/astroPT_v2.0) · [Repo](https://github.com/Smith42/astroPT)
- **Discussion:** [1](https://github.com/Smith42/astroPT/issues/32) · [2](https://github.com/Smith42/astroPT/pull/51) · [3](https://github.com/Smith42/astroPT/pull/67)
- **Popularity:** 52 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40489111)

### Galaxy Zoo label sets

**classical-method** · by Galaxy Zoo / Zooniverse · memory need unknown · runs on cpu · licence: dataset terms vary; check each release · released 2007 · active

- **What it does:** Volunteer vote catalogues (GZ DECaLS, GZ DESI, GZ Evo with about 107M labels) used to train morphology models.
- **Good at:** Largest open pool of human morphology labels.
- **Weak at:** Votes are noisy and survey-specific.
- **Research note (no link, unverified):** Referenced as the training source in the Zoobot README.
- **Links:** [Repo](https://github.com/mwalmsley/zoobot)
- **Popularity:** 134 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/mwalmsley/zoobot/issues/125)

### Galaxy10 DECaLS community classifiers

**neural-model** · by matthieulel (community) · ViT-B 85.8M; ConvNeXt V2 femto and atto params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024 · maintained

- **What it does:** Hub fine-tunes (ViT, BEiT, ConvNeXt V2) on the 10-class Galaxy10 DECaLS set.
- **Good at:** Drop-in ten-class morphology labelling with tiny models.
- **Weak at:** Only ten coarse classes; download counts are small.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://hf.co/matthieulel/galaxy10_decals_vit)
- **Family** (as declared on Hugging Face): fine-tuned from [google/vit-base-patch16-224-in21k](https://huggingface.co/google/vit-base-patch16-224-in21k)

### photutils (source detection and segmentation)

**library** · by Astropy project · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2013 · active

- **What it does:** Astropy package for detecting sources, building segmentation maps and doing aperture and isophote photometry, the usual front end for morphology measurements.
- **Good at:** Standard Python pipeline step before statmorph; well documented.
- **Weak at:** Not a classifier; facts here are from general knowledge, not a page read.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://pypi.org/project/photutils/)

### statmorph

**classical-method** · by Vicente Rodriguez-Gomez · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2019 · maintained

- **What it does:** Python package computing non-parametric morphological diagnostics and Sersic fits for galaxy images.
- **Good at:** Reproducible morphology numbers with no training; on PyPI and conda-forge.
- **Weak at:** Needs good segmentation maps and point-spread functions; README does not enumerate statistics.
- **Links:** [Repo](https://github.com/vrodgom/statmorph)
- **Popularity:** 47 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/vrodgom/statmorph/issues/2) · [2](https://github.com/vrodgom/statmorph/issues/1) · [3](https://github.com/vrodgom/statmorph/issues/7) · [4](https://github.com/vrodgom/statmorph/issues/4) · [5](https://github.com/vrodgom/statmorph/issues/13)

### Zoobot

**library** · by Mike Walmsley (Galaxy Zoo) · ConvNeXt (pico, nano, tiny, base, large), EfficientNetV2, MaxViT encoders params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: GPL-3.0 code; Hub encoders tagged Apache-2.0 · released 2021 · active

- **What it does:** Pretrained galaxy morphology encoders trained on millions of Galaxy Zoo answers for fine-tuning on your own label (rings, bars, mergers) with classification or regression.
- **Good at:** Fine-tunes on a few hundred labelled galaxies; CPU works; Colab notebook; used in the Euclid pipeline.
- **Weak at:** Dependency drift (timm and Albumentations changes broke older checkpoints and code); TensorFlow support deprecated.
- **What people say:** Open issues are about an unexpected keyword argument (layer_decay), Albumentations 2.0 breaking changes and documentation gaps around the data module.
- **Links:** [Hugging Face](https://hf.co/mwalmsley/zoobot-encoder-convnext_nano) · [Repo](https://github.com/mwalmsley/zoobot)
- **Family** (as declared on Hugging Face): fine-tuned from [timm/convnext_nano.in12k](https://huggingface.co/timm/convnext_nano.in12k)
- **Discussion:** [1](https://github.com/mwalmsley/zoobot/issues/125) · [2](https://github.com/mwalmsley/zoobot/issues/120)
- **Popularity:** 134 GitHub stars · licence on record: GPL-3.0

## Where to watch

- mwalmsley/zoobot
- polymathic-ai on Hugging Face
- Smith42 on Hugging Face
- Galaxy Zoo and Zooniverse blog
- r/astrophotography and r/askastronomy
- arXiv astro-ph.GA and astro-ph.IM
