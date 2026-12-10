# Astronomy source detection and light-curve classification

*Family: [Science, bio & medical](README.md) · 12 entries · maturity: mature · researched 2026-12-02*

Find stars and galaxies in telescope images, measure their brightness, and classify variable stars, transients and exoplanet candidates from how their brightness changes over time.

**Uses:** detecting and measuring sources in survey images; PSF photometry in crowded fields; classifying supernovae and variable stars in alert streams; detecting transits in TESS and Kepler light curves; separating overlapping galaxies (deblending)

## State of play

Classical, non-neural code dominates source detection: SExtractor, its Python/C core SEP, photutils (the Astropy package) and SourceXtractor++ do thresholding, deblending and photometry on a laptop. Time-series classification is typically feature extraction plus tree-based classifiers (random forests, gradient boosting) in broker pipelines such as ALeRCE and Fink, with a few pretrained deep models (ASTROMER) and image-based detectors (DeepDISC). Lightkurve and astropy.timeseries cover periodograms and transit searches. Most big surveys do their heavy processing on their own infrastructure; the local-friendly parts are the libraries and small models. Open problems are crowded-field accuracy, domain shift from simulations to real alerts and the lack of well-maintained open transient classifiers.

## What's still missing

Few well-maintained open pretrained transient classifiers with documented licences; most pipelines are survey-specific and not packaged for local use.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ALeRCE pipeline and Fink science modules](#alerce-pipeline-and-fink-science-modules) | library | 2 GB | ≤16 GB | cpu | Fink science modules Apache-2.0; ALeRCE pipeline see repo | active |
| [ASTROMER](#astromer) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [Box Least Squares and Lomb-Scargle (astropy.timeseries)](#box-least-squares-and-lomb-scargle-astropytimeseries) | classical-method | 0.5 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [DeepDISC](#deepdisc) | neural-model | 8 GB | ≤16 GB | nvidia | MIT | maintained |
| [light-curve (feature extraction package)](#light-curve-feature-extraction-package) | library | 0.5 GB | ≤16 GB | cpu | GPL-3.0 | maintained |
| [Lightkurve](#lightkurve) | library | 1 GB | ≤16 GB | cpu | MIT | active |
| [photutils](#photutils) | library | 1 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [SEP (Source Extractor as a Python library)](#sep-source-extractor-as-a-python-library) | library | 0.5 GB | ≤16 GB | cpu | LGPL-3.0 and BSD-style (see repo) | maintained |
| [Source Extractor (SExtractor)](#source-extractor-sextractor) | tool-app | 0.5 GB | ≤16 GB | cpu | GPL-3.0 | maintained |
| [SourceXtractor++](#sourcextractor) | tool-app | 2 GB | ≤16 GB | cpu | LGPL-3.0 | active |
| [astrodash](#astrodash) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [AVOCADO](#avocado) | library | 2 GB | ≤16 GB | cpu | MIT | stale |

## Entries

### ALeRCE pipeline and Fink science modules

**library** · by ALeRCE broker (Chile); Fink broker (France) · tree ensembles and small neural nets params · needs about 2 GB of memory (estimate) · runs on cpu · licence: Fink science modules Apache-2.0; ALeRCE pipeline see repo · released 2019-11 · active

- **What it does:** Open code of two alert brokers for survey alerts (ZTF, soon Rubin): light-curve feature extraction and classifiers for supernovae, variable stars and other transients.
- **Good at:** Real, production-grade classifier code that you can read and rerun on downloaded alerts.
- **Weak at:** Tied to broker infrastructure and schemas; classifiers may need survey-specific retraining.
- **Links:** [Repo](https://github.com/astrolabsoftware/fink-science) · [Home](https://github.com/alercebroker/pipeline)
- **Popularity:** 14 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/astrolabsoftware/fink-science/pull/681) · [2](https://github.com/astrolabsoftware/fink-science/pull/396) · [3](https://github.com/astrolabsoftware/fink-science/pull/139)

### ASTROMER

**neural-model** · by ASTROMER science group (Donoso-Oliva et al.) · small (a few million or less) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022-03 · maintained

- **What it does:** Transformer pretrained on millions of light curves to produce embeddings that can be fine-tuned for variable-star classification with few labels.
- **Good at:** Small pretrained encoder for sparse, irregular light curves; new weights (astromer2, ZTF variants) on the Hub.
- **Weak at:** Python library last updated 2023; training data is survey-specific.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/light-curve/astromer2) · [Repo](https://github.com/astromer-science/python-library)
- **Popularity:** 3 GitHub stars · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “Astromer 2 is a BERT-inspired transformer encoder pretrained on 1.5 million MACHO light curves via masked magnitude prediction.” “It produces per-timestep contextual embeddings that can be aggregated into a fixed-size representation for downstream tasks such as few-shot classification.” [source](https://huggingface.co/light-curve/astromer2)

### Box Least Squares and Lomb-Scargle (astropy.timeseries)

**classical-method** · by Astropy project · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2013 · active

- **What it does:** Periodogram methods: Lomb-Scargle finds periodic variability in unevenly sampled light curves and Box Least Squares searches for transit-like dips.
- **Good at:** Fast, standard, no training; the base of transit detection pipelines.
- **Weak at:** Struggles with high noise and stellar variability; many false positives.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://docs.astropy.org/en/stable/timeseries/)

### DeepDISC

**neural-model** · by Merz et al. (community) · Detectron2-based detector (tens of millions) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2022-09 · maintained

- **What it does:** Detection, instance segmentation and classification of astronomical objects, including blended galaxies, using Detectron2 transformer or CNN backbones.
- **Good at:** Handles overlapping sources in a single pass; MIT licence.
- **Weak at:** Research code; needs training data from simulations or labelled images.
- **What people say:** A recent pull request added a DDLoader class that builds file path dictionaries and dataset annotations from a directory layout, with annotation support for HSC and DECAM data.
- **Links:** [Repo](https://github.com/grantmerz/deepdisc)
- **Discussion:** [1](https://github.com/grantmerz/deepdisc/pull/61)
- **Popularity:** 26 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Using deep learning for Detection, Instance Segmentation, and Classification on astronomical survey images.” [source](https://github.com/grantmerz/deepdisc)
- **Discussions that name it:** [1](https://github.com/grantmerz/deepdisc/issues/16)

### light-curve (feature extraction package)

**library** · by Konstantin Malanchev and community · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2019-08 · maintained

- **What it does:** Rust-backed Python package that computes dozens of standard time-series features from light curves for use in classifiers.
- **Good at:** Fast feature extraction suited to random-forest or boosting pipelines.
- **Weak at:** GPL-3.0; small community; features only.
- **Links:** [Repo](https://github.com/light-curve/light-curve)
- **Popularity:** 20 GitHub stars · licence on record: GPL-3.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “The project is aimed to build high-performance tools for light curve analysis suitable to process alert and archival data of current ZTF and future Vera Rubin Observatory LSST photometric surveys.” [source](https://github.com/light-curve/light-curve)
- **Discussions that name it:** [1](https://github.com/light-curve/light-curve/pull/32) · [2](https://github.com/light-curve/light-curve/issues/25)

### Lightkurve

**library** · by NASA / Kepler-TESS community · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2018-01 · active

- **What it does:** Python package to download, clean and analyse Kepler and TESS light curves: flattening, periodograms, folding, and basic transit searches.
- **Good at:** Friendly, well documented; the standard entry for exoplanet and variable-star analysis.
- **Weak at:** No built-in deep classifier; large downloads.
- **What people say:** Users report NaN values in most of a light curve after binning to a fixed number of points, a NoneType attribute error when a search returns no results for a list of Kepler IDs, and blank images when saving lightkurve plots to a NumPy array through BytesIO.
- **Links:** [Repo](https://github.com/lightkurve/lightkurve)
- **Discussion:** [1](https://stackoverflow.com/questions/66533025) · [2](https://stackoverflow.com/questions/72940643) · [3](https://stackoverflow.com/questions/56706944)
- **Popularity:** 550 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=23010397) · [2](https://github.com/lightkurve/lightkurve/pull/163)

### photutils

**library** · by Astropy project (Larry Bradley and contributors) · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2011-10 · active

- **What it does:** Astropy package for source detection (DAOStarFinder, image segmentation and deblending), aperture and PSF photometry, background estimation and more.
- **Good at:** Standard Python route to detection and photometry; integrates with Astropy; actively maintained.
- **Weak at:** PSF photometry in crowded fields has been slow compared with older compiled tools; speed depends on settings.
- **What people say:** An early issue reported about ten minutes for around 900 stars on a laptop where IRAF allstar took seconds; maintainers said it had not been optimised and suspected an astropy bug since fixed.
- **Links:** [Repo](https://github.com/astropy/photutils) · [Home](https://photutils.readthedocs.io)
- **Discussion:** [1](https://github.com/astropy/photutils/issues/631) · [2](https://github.com/astropy/photutils/issues/67)
- **Popularity:** 315 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/astropy/photutils/pull/385) · [2](https://github.com/astropy/photutils/pull/1) · [3](https://github.com/astropy/photutils/pull/138) · [4](https://github.com/astropy/photutils/pull/114) · [5](https://github.com/astropy/photutils/pull/26)

### SEP (Source Extractor as a Python library)

**library** · by sep developers (Kyle Barbary and contributors) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: LGPL-3.0 and BSD-style (see repo) · released 2014-03 · maintained

- **What it does:** Python and C library that reimplements the core of SExtractor: background estimation, source detection and aperture photometry on NumPy arrays.
- **Good at:** Very fast; used under many pipelines; simple array interface.
- **Weak at:** Low-level; no PSF fitting; updates are infrequent (latest push 2025-02).
- **What people say:** A long photutils issue discussed adopting the SEP C library for photutils, showing it as the speed reference.
- **Links:** [Repo](https://github.com/sep-developers/sep)
- **Discussion:** [1](https://github.com/astropy/photutils/issues/67)
- **Popularity:** 211 GitHub stars
- **Discussions that name it:** [1](https://github.com/sep-developers/sep/pull/37) · [2](https://github.com/sep-developers/sep/pull/69) · [3](https://github.com/sep-developers/sep/issues/33)

### Source Extractor (SExtractor)

**tool-app** · by Emmanuel Bertin / AstrOmatic · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 1996 · maintained

- **What it does:** The classic command-line program for building catalogues from astronomical images with background modelling, deblending and a star-galaxy classifier based on a small neural net.
- **Good at:** Decades of use and tuning knowledge; fast; configurable.
- **Weak at:** Config-file workflow; works best with its companions (SCAMP, SWarp).
- **Research note (no link, unverified):** The repo remains maintained.
- **Links:** [Repo](https://github.com/astromatic/sextractor)
- **Popularity:** 182 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50696923) · [2](https://news.ycombinator.com/item?id=40528207) · [3](https://github.com/astromatic/sextractor/issues/35) · [4](https://github.com/astromatic/sextractor/issues/28) · [5](https://github.com/astromatic/sextractor/issues/17)

### SourceXtractor++

**tool-app** · by Euclid Consortium (astrorama) · needs about 2 GB of memory (estimate) · runs on cpu · licence: LGPL-3.0 · released 2017-09 · active

- **What it does:** Next-generation SExtractor built for Euclid, with model-fitting photometry across multiple images and Python-configured measurement.
- **Good at:** Model-fitting measurement across bands; scriptable in Python; actively developed.
- **Weak at:** Heavier than SExtractor; steeper learning curve.
- **Links:** [Repo](https://github.com/astrorama/SourceXtractorPlusPlus)
- **Popularity:** 88 GitHub stars · licence on record: LGPL-3.0
- **Discussions that name it:** [1](https://github.com/astrorama/SourceXtractorPlusPlus/issues/361) · [2](https://github.com/astrorama/SourceXtractorPlusPlus/issues/334) · [3](https://github.com/astrorama/SourceXtractorPlusPlus/issues/382) · [4](https://github.com/astrorama/SourceXtractorPlusPlus/issues/469)

### astrodash

**neural-model** · by Daniel Muthukrishna · small CNN params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2016-12 · stale

- **What it does:** Deep-learning classifier for supernova spectra that gives type, age and redshift and runs in a web app or Python.
- **Good at:** Lightweight; spectral classification for supernova types.
- **Weak at:** Not updated since 2023; spectra rather than light curves.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/daniel-muthukrishna/astrodash)
- **Popularity:** 41 GitHub stars · licence on record: MIT

### AVOCADO

**library** · by Kyle Boone · n/a (gradient-boosted trees on Gaussian-process features) params · needs about 2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2018-10 · stale

- **What it does:** Photometric classification of transients and variables using Gaussian-process light-curve features and boosted trees, built for the PLAsTiCC challenge.
- **Good at:** Reproducible classic ML pipeline for photometric classification.
- **Weak at:** Not updated since 2021; superseded by newer survey-specific tools.
- **Links:** [Repo](https://github.com/kboone/avocado)
- **Popularity:** 93 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/kboone/avocado/issues/3) · [2](https://github.com/kboone/avocado/pull/6)

## Where to watch

- github.com/astropy
- github.com/astrorama
- alerce.science and fink-broker.org
- r/Astronomy and r/AskAstronomy
- Astropy discourse and the arXiv astro-ph.IM listing
