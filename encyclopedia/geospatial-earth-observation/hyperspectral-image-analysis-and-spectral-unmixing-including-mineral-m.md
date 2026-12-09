# Hyperspectral image analysis and spectral unmixing (including mineral mapping)

*Family: [Geospatial & earth observation](README.md) · 14 entries · maturity: moving-fast · researched 2026-12-02*

Analyses images with tens to hundreds of narrow spectral bands to classify materials, separate mixed pixels into fractions of pure endmembers (spectral unmixing), and identify minerals or gases from their absorption features.

**Uses:** Mineral mapping and mining exploration from airborne or EMIT/EnMAP satellite data; Methane and other gas plume detection from imaging spectrometers; Crop, tree-species and land-cover classification from hyperspectral cubes; Coastal and water-quality analysis; Unmixing mixed pixels into material fractions

## State of play

Classical spectroscopy still does most of the real work: spectral angle mapping, linear unmixing with algorithms like N-FINDR, VCA, FCLS and SUnSAL (implemented in Spectral Python, PySptools and the HySUPP package, which bundles 20 methods), and USGS Tetracorder, which NASA's EMIT mineral products use. Deep learning is strongest in classification benchmarks (DeepHyperX, HyperSIGMA, SpectralGPT, SpectralEarth) and, for operational use, in methane detection (UNEP-IMEO's EMIT models). The new EnMAP, EMIT and PRISMA data have pushed open hyperspectral foundation models, but their repos mix research code with replication problems; users on HyperSIGMA report low accuracy when loading released weights. Hyperspectral labels are scarce, spectral libraries do not transfer between sensors and atmospheric correction affects everything. Tools like EnMAP-Box (QGIS) and HyperCoast make visualisation approachable but are still developer-grade.

## What's still missing

No open model reliably identifies minerals across sensors without spectral-library matching; open hyperspectral foundation models fail to reproduce in third-party hands and rarely ship with permissive licences.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [EMIT mineral mapping (emit-sds-l2b with Tetracorder)](#emit-mineral-mapping-emit-sds-l2b-with-tetracorder) | library | ? | ? | cpu | Apache-2.0 | active |
| [EMIT-Data-Resources](#emit-data-resources) | library | 4 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [EnMAP-Box](#enmap-box) | tool-app | 4 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [Hand-specimen mineral image classifiers on the Hub](#hand-specimen-mineral-image-classifiers-on-the-hub) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | varies per repository | active |
| [HyperCoast](#hypercoast) | library | 4 GB | ≤16 GB | cpu | MIT | active |
| [HyperSIGMA](#hypersigma) | neural-model | ? | ? | nvidia | Apache-2.0 | maintained |
| [HySUPP](#hysupp) | library | 4 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [MARS hyperspectral methane models](#mars-hyperspectral-methane-models) | neural-model | 3 GB | ≤16 GB | nvidia, cpu | CC-BY-NC-SA-4.0 (non-commercial) | active |
| [Spectral angle mapper, linear unmixing and band-ratio mineral indices](#spectral-angle-mapper-linear-unmixing-and-band-ratio-mineral-indices) | classical-method | 1 GB | ≤16 GB | cpu | n/a (standard methods; implemented in SPy, PySptools and HySUPP) | active |
| [Spectral Python (SPy)](#spectral-python-spy) | library | 2 GB | ≤16 GB | cpu | MIT | active |
| [SpectralEarth](#spectralearth) | neural-model | ? | ? | nvidia | no licence file on the repo | maintained |
| [DeepHyperX](#deephyperx) | library | 2 GB | ≤16 GB | cpu, nvidia | unspecified licence (archived) | stale |
| [PySptools](#pysptools) | library | 1 GB | ≤16 GB | cpu | Apache-2.0 | stale |
| [SpectralGPT](#spectralgpt) | neural-model | ? | ? | nvidia | no licence file | stale |

## Entries

### EMIT mineral mapping (emit-sds-l2b with Tetracorder)

**library** · by NASA JPL EMIT science data system and USGS · n/a (spectral matching) params · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2022-01 · active

- **What it does:** Generates EMIT mineral maps by running USGS Tetracorder spectral identification against library spectra and aggregating the band-depth maps into a 10-class mineral abundance product.
- **Good at:** Interpretable, expert-curated mineral identification from imaging spectroscopy.
- **Weak at:** Needs the Tetracorder environment and ISOFIT-corrected reflectance; unusual to install outside a JPL-style environment.
- **Links:** [Repo](https://github.com/emit-sds/emit-sds-l2b)
- **Popularity:** 4 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/emit-sds/emit-sds-l2b/issues/11)

### EMIT-Data-Resources

**library** · by NASA (LP DAAC and EMIT team) · needs about 4 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2022-12 · maintained

- **What it does:** NASA guides and notebooks for downloading, orthorectifying and working with EMIT hyperspectral data.
- **Good at:** The fastest path to practical EMIT workflows.
- **Weak at:** Tutorial collection rather than a polished package.
- **What people say:** Users call the EMIT notebooks excellent and build on them, such as the HyperCoast package for interactive visualization. Reported problems include a glt_x orientation flip needed for some granules and a KeyError in the methane time-series tutorial.
- **Links:** [Repo](https://github.com/nasa/EMIT-Data-Resources)
- **Discussion:** [1](https://github.com/nasa/EMIT-Data-Resources/issues/57) · [2](https://github.com/nasa/EMIT-Data-Resources/issues/28) · [3](https://github.com/nasa/EMIT-Data-Resources/issues/55)
- **Popularity:** 201 GitHub stars · licence on record: Apache-2.0

### EnMAP-Box

**tool-app** · by EnMAP-Box team (Humboldt University Berlin, GFZ and others) · needs about 4 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2022-08 · active

- **What it does:** A QGIS plugin for visualising and processing hyperspectral data, with spectral library handling, classification and regression workflows aimed at EnMAP and similar sensors.
- **Good at:** A GUI route into hyperspectral analysis for GIS users, with spectral profile plotting.
- **Weak at:** Plugin crashes and metadata glitches (wavelength units, losing wavelength info in GeoTIFFs) are common complaints.
- **What people say:** Busiest issues include QGIS crashing when activating the plugin, support for spatial profile plotting, and wavelength metadata lost or guessed when saving GeoTIFFs.
- **Links:** [Repo](https://github.com/EnMAP-Box/enmap-box)
- **Discussion:** [1](https://github.com/EnMAP-Box/enmap-box/issues/403) · [2](https://github.com/EnMAP-Box/enmap-box/issues/1051)
- **Popularity:** 67 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/EnMAP-Box/enmap-box/issues/58) · [2](https://github.com/EnMAP-Box/enmap-box/issues/25) · [3](https://github.com/EnMAP-Box/enmap-box/issues/862)

### Hand-specimen mineral image classifiers on the Hub

**neural-model** · by community (various Hub users) · SwinV2, DeiT and SegFormer fine-tunes params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: varies per repository · released 2023 · active

- **What it does:** Ordinary-photo classifiers trained to name minerals or segment ore minerals from rock-sample pictures, not spectral cubes.
- **Good at:** Teaching demos and quick lookup of common minerals.
- **Weak at:** Not a substitute for spectroscopy; small, curated datasets.
- **Research note (no link, unverified):** Download counts are small, tens to low hundreds.
- **Links:** [Hugging Face](https://huggingface.co/minatosnow/swinv2-base-patch4-window8-256-mineral)
- **Family** (as declared on Hugging Face): fine-tuned from [microsoft/swinv2-base-patch4-window8-256](https://huggingface.co/microsoft/swinv2-base-patch4-window8-256)
- **Popularity:** 121 recent downloads · licence on record: apache-2.0

### HyperCoast

**library** · by Qiusheng Wu (University of Tennessee, opengeos) · needs about 4 GB of memory (estimate) · runs on cpu · licence: MIT · released 2024-04 · active

- **What it does:** A Python package for visualising and analysing hyperspectral data for coastal environments, including readers for EMIT, PACE, DESIS and others, interactive maps and a QGIS plugin.
- **Good at:** Interactive exploration of new spaceborne hyperspectral datasets in notebooks.
- **Weak at:** Newer sensors are added slowly; one user could not get 3-D cubes to work for Wyvern imagery.
- **What people say:** A request thread about Wyvern cubes shows users pushing it to new commercial sensors with mixed results.
- **Links:** [Repo](https://github.com/opengeos/HyperCoast)
- **Discussion:** [1](https://github.com/opengeos/HyperCoast/issues/236)
- **Popularity:** 294 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “HyperCoast is a Python package designed to provide an accessible and comprehensive set of tools for visualizing and analyzing hyperspectral data in coastal environments.” “Leveraging the capabilities of popular packages like Leafmap and PyVista, HyperCoast streamlines the exploration and interpretation of complex hyperspectral remote sensing data from existing spaceborne and airborne missions.” [source](https://github.com/opengeos/HyperCoast)

### HyperSIGMA

**neural-model** · by Wuhan University (WHU-Sigma group, Di Wang et al.) · spatial and spectral ViT backbones, base to large (full release ~31 GB) params · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2024-05 · maintained

- **What it does:** A hyperspectral foundation model pretrained on the HyperGlobal-450K dataset, with separate spatial and spectral ViT branches and downstream recipes for classification, detection, unmixing-style tasks and fusion.
- **Good at:** A large pretrained backbone for hyperspectral tasks with released code and weights.
- **Weak at:** Multi-gigabyte weights; users struggled to reproduce reported classification results from the released checkpoints.
- **What people say:** A heavily commented issue asks whether the image-classification model has been replicated, with one user getting poor test accuracy after loading the released spatial and spectral checkpoints; others report keyword-argument errors and ask about dataset download.
- **Links:** [Hugging Face](https://huggingface.co/WHU-Sigma/HyperSIGMA) · [Repo](https://github.com/WHU-Sigma/HyperSIGMA)
- **Discussion:** [1](https://github.com/WHU-Sigma/HyperSIGMA/issues/3) · [2](https://github.com/WHU-Sigma/HyperSIGMA/issues/5)
- **Popularity:** 398 GitHub stars · 6 Hugging Face likes · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/WHU-Sigma/HyperSIGMA/issues/2) · [2](https://github.com/WHU-Sigma/HyperSIGMA/issues/4)

### HySUPP

**library** · by Behnood Rasti, Jocelyn Chanussot and colleagues · 20 unmixing methods (classical and deep) params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023-01 · maintained

- **What it does:** An open-source Python package for hyperspectral unmixing that bundles twenty methods in three categories (geometrical, statistical, deep), with simulated and real datasets and four metrics.
- **Good at:** Comparing unmixing algorithms under one interface and dataset set.
- **Weak at:** Dependency friction (SPAMS) and the MLXP experiment manager, which has config incompatibilities with newer versions.
- **What people say:** Issues cover a logger attribute error, figure errors and an MLXP configuration key rejected by newer versions.
- **Links:** [Repo](https://github.com/BehnoodRasti/HySUPP)
- **Discussion:** [1](https://github.com/BehnoodRasti/HySUPP/issues/6) · [2](https://github.com/BehnoodRasti/HySUPP/issues/3)
- **Popularity:** 72 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/BehnoodRasti/HySUPP/issues/2)

### MARS hyperspectral methane models

**neural-model** · by UNEP International Methane Emissions Observatory · ensemble of five U-Nets on EMIT RGB+WMF inputs (checkpoints ~1.5 GB total) params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: CC-BY-NC-SA-4.0 (non-commercial) · released 2026-03 · active

- **What it does:** Models from a paper on operational machine-learning detection of methane point sources from imaging spectrometers; the recommended setup is an ensemble of five EMIT RGB plus matched-filter models.
- **Good at:** Operational methane plume detection from EMIT and similar sensors.
- **Weak at:** Non-commercial licence; very new with no community reports.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/UNEP-IMEO/MARS-Hyperspectral-models)
- **Popularity:** 1 Hugging Face likes · licence on record: cc-by-nc-sa-4.0

### Spectral angle mapper, linear unmixing and band-ratio mineral indices

**classical-method** · by community (classical remote sensing) · needs about 1 GB of memory (estimate) · runs on cpu · licence: n/a (standard methods; implemented in SPy, PySptools and HySUPP) · released unknown · active

- **What it does:** The classic recipe: compare each pixel's spectrum to library endmembers by angle, solve a constrained least-squares fit for abundance fractions, or use hand-designed band ratios for clay or iron-oxide indices.
- **Good at:** Transparent and effective when you have good reference spectra; the backbone of mineral mapping.
- **Weak at:** Sensitive to atmospheric correction and to spectral libraries that do not match the sensor.
- **Research note (no link, unverified):** Where people typically start before any deep model.

### Spectral Python (SPy)

**library** · by Thomas Boggs (spectralpython) · needs about 2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2014-02 · active

- **What it does:** A pure-Python library for reading ENVI and other hyperspectral cubes, viewing them, and running classic algorithms such as spectral angle mapper, PCA, MNF, matched filters and classifiers.
- **Good at:** A lightweight first stop for exploring hyperspectral data and running textbook algorithms.
- **Weak at:** Visualisation depends on wxPython and OpenGL, which breaks on modern systems; deep learning is out of scope.
- **What people say:** A long-running issue thread concerns the 3-D cube viewer failing to import on newer setups, so people use it mostly for I/O and algorithms.
- **Links:** [Repo](https://github.com/spectralpython/spectral)
- **Discussion:** [1](https://github.com/spectralpython/spectral/issues/45)
- **Popularity:** 690 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/spectralpython/spectral/pull/109) · [2](https://github.com/spectralpython/spectral/pull/106)

### SpectralEarth

**neural-model** · by Nassim Ait Ali Braham et al. (DLR and TUM) · ViT-class backbones pretrained on EnMAP (checkpoints ~2.4 GB total) params · memory need unknown · runs on nvidia · licence: no licence file on the repo · released 2025-04 · maintained

- **What it does:** Pretrained hyperspectral models from a 3.3 TB EnMAP dataset, with fine-tuning code for crop-type, land-cover and tree-species tasks.
- **Good at:** A hyperspectral pretraining recipe specifically using spaceborne EnMAP data.
- **Weak at:** Large dataset behind a DLR portal registration; no licence stated.
- **Links:** [Hugging Face](https://huggingface.co/aabnassim/spectral-earth-checkpoints) · [Repo](https://github.com/AABNassim/spectral_earth) · [Paper](https://arxiv.org/abs/2408.08447)
- **Popularity:** 49 GitHub stars
- **Discussions that name it:** [1](https://github.com/AABNassim/spectral_earth/issues/3) · [2](https://github.com/AABNassim/spectral_earth/issues/2)

### DeepHyperX

**library** · by Nicolas Audebert (CNAM) · small 1-D, 2-D and 3-D CNNs params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: unspecified licence (archived) · released 2019-01 · stale

- **What it does:** A PyTorch toolbox for hyperspectral classification that wraps many published networks and standard datasets (Indian Pines, Pavia).
- **Good at:** Reproducing and comparing classic hyperspectral classification networks.
- **Weak at:** Archived and old.
- **Research note (no link, unverified):** Used as a reference in many papers.
- **Links:** [Repo](https://github.com/nshaud/DeepHyperX)
- **Popularity:** 490 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “A Python tool to perform deep learning experiments on various hyperspectral datasets.” [source](https://github.com/nshaud/DeepHyperX)
- **Discussions that name it:** [1](https://github.com/nshaud/DeepHyperX/issues/5) · [2](https://github.com/nshaud/DeepHyperX/issues/13) · [3](https://github.com/nshaud/DeepHyperX/issues/6) · [4](https://github.com/nshaud/DeepHyperX/issues/47)

### PySptools

**library** · by Christian Therien · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2016-03 · stale

- **What it does:** A hyperspectral library for Python with endmember extraction (PPI, N-FINDR, ATGP), abundance mapping (NNLS, FCLS, UCLS), detectors and classifiers.
- **Good at:** Compact reference implementations of standard unmixing steps.
- **Weak at:** Not updated since 2018; the repository listed here is a fork copy.
- **Research note (no link, unverified):** Frequently cited and wrapped by other packages.
- **Links:** [Repo](https://github.com/ctherien/pysptools)
- **Popularity:** 55 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/ctherien/pysptools/issues/3) · [2](https://github.com/ctherien/pysptools/issues/11) · [3](https://github.com/ctherien/pysptools/pull/15)

### SpectralGPT

**neural-model** · by Danfeng Hong et al. · spectral foundation model (tens to hundreds of millions) params · memory need unknown · runs on nvidia · licence: no licence file · released 2024-02 · stale

- **What it does:** A spectral remote-sensing foundation model trained on a million multispectral images with 3-D tokens over bands.
- **Good at:** Pretraining for multi- and hyperspectral tasks.
- **Weak at:** No licence is stated; environment details are thin.
- **What people say:** Issues ask for the Python version, whether multispectral and multitemporal inputs can be used together, and about hyperspectral inputs.
- **Links:** [Repo](https://github.com/danfenghong/IEEE_TPAMI_SpectralGPT)
- **Discussion:** [1](https://github.com/danfenghong/IEEE_TPAMI_SpectralGPT/issues/24) · [2](https://github.com/danfenghong/IEEE_TPAMI_SpectralGPT/issues/34)
- **Popularity:** 282 GitHub stars

## Where to watch

- NASA JPL EMIT and PRISMA/EnMAP science teams
- USGS spectroscopy lab (Tetracorder)
- UNEP IMEO and Carbon Mapper
- EnMAP-Box and Spectral Python communities
- Hyperspectral foundation model authors at WHU, DLR and TUM
