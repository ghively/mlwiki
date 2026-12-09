# Mineral and rock identification

*Family: [Science, bio & medical](README.md) · 8 entries · maturity: early · researched 2026-12-02*

Names minerals or rocks from photos, or identifies mineral phases from spectra and diffraction patterns, using image classifiers, spectral matching and phase-identification networks.

**Uses:** Hobbyist rock and mineral photo ID; Mineral phase identification from X-ray diffraction patterns; Raman spectrum matching in a lab; Hyperspectral mineral mapping

## State of play

This is a genuinely thin area. For photos, the only open models found are a handful of Hugging Face fine-tunes (SwinV2 sizes by one user, a ten-class DeiT) with no model card detail, and a small public mineral photo set. The mature work is in spectra and diffraction: XRD-AutoAnalyzer identifies phases with a CNN, RamanSPy handles Raman preprocessing and unmixing, and pymatgen handles crystal structures. Large geoscience language models (GeoGPT) are open-weight but 70B and above, so they do not fit in 16 GB. There is no maintained open mineral-photo identifier comparable to what exists for plants, birds or fungi.

## What's still missing

No maintained open mineral or rock photo identifier exists; the only photo models are unreviewed fine-tunes on small sets. The open geoscience language models (GeoGPT 70B and 72B) do not fit in 16 GB. Mineral photo ID needs a community dataset with locality and lighting metadata.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [mineral-classification-deit (10 classes)](#mineral-classification-deit-10-classes) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple | not stated | active |
| [pymatgen](#pymatgen) | library | 1 GB | ≤16 GB | cpu | MIT | active |
| [RamanSPy](#ramanspy) | library | 1 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [spectral (Spectral Python)](#spectral-spectral-python) | library | 1 GB | ≤16 GB | cpu | MIT | active |
| [Spectral angle mapper and linear unmixing (classical mineral mapping)](#spectral-angle-mapper-and-linear-unmixing-classical-mineral-mapping) | classical-method | 1 GB | ≤16 GB | cpu | various open implementations | maintained |
| [XRD-AutoAnalyzer (autoXRD)](#xrd-autoanalyzer-autoxrd) | library | 4 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [HyperspectralViTs (on-board hyperspectral mineral and methane detection)](#hyperspectralvits-on-board-hyperspectral-mineral-and-methane-detection) | neural-model | ? | ? | nvidia | unknown | stale |
| [SwinV2 mineral classifiers (tiny, small, base, large)](#swinv2-mineral-classifiers-tiny-small-base-large) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | stale |

## Entries

### mineral-classification-deit (10 classes)

**neural-model** · by DariaZielinska (community) · DeiT (about 22M to 86M, exact size not stated) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: not stated · released 2026-10 · active

- **What it does:** DeiT classifier for ten minerals (quartz, topaz, chalcedony, cassiterite, hematite, agate, magnetite, beryl, silver, gold) trained on a balanced slice of the Mineral Image 5K set.
- **Good at:** Transparent card that states its small dataset and ten-class limit.
- **Weak at:** Only ten minerals; performance on other minerals and photo conditions is not expected to hold.
- **Research note (no link, unverified):** The card itself says performance may be lower for other minerals and image conditions.
- **Links:** [Hugging Face](https://hf.co/DariaZielinska/mineral-classification-deit)

### pymatgen

**library** · by Materials Project · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2011 · active

- **What it does:** Python library for crystal structures, composition, phase diagrams and CIF I/O; the usual way to build reference structures and simulate patterns for phase matching.
- **Good at:** Standard structure handling; Materials Project API integration.
- **Weak at:** Not a classifier; the research could not confirm XRD calculation features from the page read.
- **Links:** [Repo](https://github.com/materialsproject/pymatgen)
- **Popularity:** 2,026 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46391768) · [2](https://news.ycombinator.com/item?id=41471483)

### RamanSPy

**library** · by Barahona Research Group (Imperial College) · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2023 · active

- **What it does:** Python package for Raman spectroscopy: loaders, baseline removal, denoising, normalisation, NFINDR spectral unmixing and ML integration.
- **Good at:** Complete preprocessing and unmixing pipeline for spectra of minerals and other materials.
- **Weak at:** README does not say whether mineral spectra are bundled.
- **Links:** [Repo](https://github.com/barahona-research-group/RamanSPy)
- **Popularity:** 205 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/barahona-research-group/RamanSPy/pull/6) · [2](https://github.com/barahona-research-group/RamanSPy/issues/32) · [3](https://github.com/barahona-research-group/RamanSPy/issues/5) · [4](https://github.com/barahona-research-group/RamanSPy/issues/28) · [5](https://github.com/barahona-research-group/RamanSPy/issues/27)

### spectral (Spectral Python)

**library** · by Thomas Boggs and community · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2014-02 · active

- **What it does:** Python library for hyperspectral imagery with spectral angle mapper, classification and unmixing.
- **Good at:** The classical route to mineral mapping from hyperspectral cubes.
- **Weak at:** No pretrained models.
- **Research note (no link, unverified):** Repo pushed on 30 Nov 2026.
- **Links:** [Repo](https://github.com/spectralpython/spectral)
- **Popularity:** 690 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/spectralpython/spectral/pull/109) · [2](https://github.com/spectralpython/spectral/pull/106) · [3](https://github.com/spectralpython/spectral/issues/45) · [4](https://github.com/spectralpython/spectral/issues/121)

### Spectral angle mapper and linear unmixing (classical mineral mapping)

**classical-method** · by community (remote sensing) · needs about 1 GB of memory (estimate) · runs on cpu · licence: various open implementations · released 1993 · maintained

- **What it does:** Matches measured spectra to library mineral spectra by angle or solves for end-member abundances; NFINDR unmixing is available in RamanSPy.
- **Good at:** No training data; interpretable; the long-standing method for hyperspectral mineral maps.
- **Weak at:** Needs a good reference library; mixtures and noise confuse it.
- **Research note (no link, unverified):** Stated here from general knowledge with the RamanSPy NFINDR example as the link.
- **Links:** [Repo](https://github.com/barahona-research-group/RamanSPy)
- **Popularity:** 205 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/barahona-research-group/RamanSPy/pull/6) · [2](https://github.com/barahona-research-group/RamanSPy/issues/32) · [3](https://github.com/barahona-research-group/RamanSPy/issues/5) · [4](https://github.com/barahona-research-group/RamanSPy/issues/28) · [5](https://github.com/barahona-research-group/RamanSPy/issues/27)

### XRD-AutoAnalyzer (autoXRD)

**library** · by Szymanski, Ceder group (UC Berkeley) · CNN trained per chemical space params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2021 · maintained

- **What it does:** Identifies crystalline phases from X-ray diffraction patterns with a CNN trained on simulated patterns from CIF files, optionally merges PDF-based predictions and estimates weight fractions with Rietveld refinement.
- **Good at:** About ten seconds per spectrum on one CPU; train your own model from a folder of CIFs.
- **Weak at:** Only knows phases in its training set; assumes Cu K-alpha; default limit of three phases; low-confidence phases below 40 percent are unreliable per the README.
- **Research note (no link, unverified):** The README itself urges caution below the default confidence cutoff and says it only works inside the trained chemical space.
- **Links:** [Repo](https://github.com/njszym/XRD-AutoAnalyzer)
- **Popularity:** 141 GitHub stars · licence on record: MIT

### HyperspectralViTs (on-board hyperspectral mineral and methane detection)

**neural-model** · by research group (arXiv paper) · small ViT architecture params · memory need unknown · runs on nvidia · licence: unknown · released 2024-10 · stale

- **What it does:** Paper describing a vision-transformer architecture for hyperspectral satellite data aimed at methane and mineral detection with fast inference.
- **Good at:** Reported as faster and more accurate than classical and earlier deep methods for hyperspectral mineral detection.
- **Weak at:** The research saw only the paper summary, not weights or code; treat as research-only.
- **What people say:** No community discussion linked yet.
- **Links:** [Paper](https://arxiv.org/abs/2410.17248)

### SwinV2 mineral classifiers (tiny, small, base, large)

**neural-model** · by minatosnow (community) · 28M to 197M depending on size params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2023-07 · stale

- **What it does:** Hub image classifiers fine-tuned on an unspecified mineral image folder dataset.
- **Good at:** Quick starting point for a photo mineral classifier.
- **Weak at:** The model card says only that it was trained on an imagefolder dataset; number of classes and limitations are not stated.
- **Research note (no link, unverified):** The models have only tens to low hundreds of downloads.
- **Links:** [Hugging Face](https://hf.co/minatosnow/swinv2-base-patch4-window8-256-mineral)
- **Family** (as declared on Hugging Face): fine-tuned from [microsoft/swinv2-base-patch4-window8-256](https://huggingface.co/microsoft/swinv2-base-patch4-window8-256)

## Where to watch

- RRUFF and Mindat databases (data, not models)
- Hugging Face datasets and models tagged mineral
- Materials Project and pymatgen releases
- GeoGPT-Research-Project (too large but watch for small variants)
- r/geology and r/mineralcollectors
- arXiv physics.geo-ph and cond-mat.mtrl-sci
