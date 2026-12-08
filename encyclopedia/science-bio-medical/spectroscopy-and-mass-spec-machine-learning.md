# Spectroscopy and mass-spec machine learning

*Family: [Science, bio & medical](README.md) · 23 entries · maturity: moving-fast · researched 2026-12-02*

Methods that interpret spectra (mass spectrometry, Raman, X-ray diffraction, NMR) to identify molecules, peptides or phases.

**Uses:** Annotating unknown small molecules from tandem mass spectra; De novo peptide sequencing; Identifying crystalline phases from XRD patterns; Preprocessing and classifying Raman spectra; Matching spectra against libraries

## State of play

Small-molecule mass spec has a strong open Python stack (matchms, Spec2Vec, MS2DeepScore, MS2Query) and newer pretrained models such as DreaMS, along with fragmentation predictors (ICEBERG, FIORA) and structure generators (MIST, DiffMS). Proteomics has open de novo sequencers (Casanovo, InstaNovo) and fragment-intensity predictors (AlphaPeptDeep). XRD phase identification works through XRD-AutoAnalyzer and Dara. Raman and general spectra preprocessing run on classical methods (pybaselines, RamanSPy). Fresh installs often break on TensorFlow, NumPy or pandas version changes.

## What's still missing

NMR and IR machine learning have few maintained open tools in this pass; no Reddit threads read.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AlphaPeptDeep](#alphapeptdeep) | neural-model | 4 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [Casanovo](#casanovo) | neural-model | 4 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [Dara](#dara) | tool-app | 2 GB | ≤16 GB | cpu | MIT | active |
| [DiffMS](#diffms) | neural-model | 8 GB | ≤16 GB | nvidia | MIT | maintained |
| [DreaMS](#dreams) | neural-model | 4 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [FIORA](#fiora) | neural-model | 4 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [HyperSpy](#hyperspy) | library | 2 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [ICEBERG](#iceberg) | neural-model | 4 GB | ≤16 GB | nvidia | MIT | maintained |
| [InstaNovo](#instanovo) | neural-model | 4 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [MassSpecGym](#massspecgym) | library | 2 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [matchms](#matchms) | library | 1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [MS2DeepScore](#ms2deepscore) | neural-model | 1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [MS2Query](#ms2query) | neural-model | 2 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [nmrglue](#nmrglue) | library | 1 GB | ≤16 GB | cpu | BSD-3-Clause | maintained |
| [pybaselines](#pybaselines) | library | 1 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [RamanSPy](#ramanspy) | library | 1 GB | ≤16 GB | cpu | BSD-3-Clause (see repo) | maintained |
| [Sage](#sage) | classical-method | 2 GB | ≤16 GB | cpu | MIT | active |
| [SIRIUS](#sirius) | tool-app | 8 GB | ≤16 GB | cpu | AGPL-3.0 | active |
| [Spec2Vec](#spec2vec) | neural-model | 1 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [XRD-AutoAnalyzer](#xrd-autoanalyzer) | neural-model | 2 GB | ≤16 GB | cpu | MIT | maintained |
| [CASCADE (NMR)](#cascade-nmr) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [MIST](#mist) | neural-model | 4 GB | ≤16 GB | nvidia | MIT | stale |
| [Prosit](#prosit) | neural-model | 4 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |

## Entries

### AlphaPeptDeep

**neural-model** · by Mann lab (MPI) · small params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2022 · active

- **What it does:** Predicts peptide fragment intensities, retention time and CCS, which improves proteomics search.
- **Good at:** Spectrum prediction for DIA
- **Weak at:** Needs proteomics pipeline
- **What people say:** A user fine-tuning AlphaPeptDeep on pFind search results hit a bug reading the pFind spectra files. A pull request later added mzML support and saves and reloads transfer-learning data to avoid recomputing it.
- **Links:** [Repo](https://github.com/MannLabs/alphapeptdeep)
- **Discussion:** [1](https://github.com/MannLabs/alphapeptdeep/issues/74) · [2](https://github.com/MannLabs/alphapeptdeep/pull/95)
- **Popularity:** 161 GitHub stars · licence on record: Apache-2.0

### Casanovo

**neural-model** · by Noble lab (UW) · not stated params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2022 · active

- **What it does:** Transformer for de novo peptide sequencing from tandem mass spectra.
- **Good at:** Open de novo peptide sequencing
- **Weak at:** GPU recommended; sensitive to training data
- **What people say:** A pull request added Casanovo-DB support, with annotate and db-search commands built on the Tide search workflow.
- **Links:** [Repo](https://github.com/Noble-Lab/casanovo)
- **Discussion:** [1](https://github.com/Noble-Lab/casanovo/pull/325)
- **Popularity:** 209 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Powered by a transformer neural network, Casanovo "translates" peaks in MS/MS spectra into amino acid sequences with remarkable precision.” [source](https://github.com/Noble-Lab/casanovo)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Casanovo can be used to find unexpected peptide sequences in any data-dependent acquisition, bottom-up tandem mass spectrometry dataset, and is particularly useful for immunopeptidomics, metaproteomics, paleoproteomics, venomics, or any setting in which you are interested in identifying peptides that may not be in your protein database.” [source](https://github.com/Noble-Lab/casanovo)
- **Discussions that name it:** [1](https://github.com/Noble-Lab/casanovo/pull/87) · [2](https://github.com/Noble-Lab/casanovo/pull/343) · [3](https://github.com/Noble-Lab/casanovo/pull/699)

### Dara

**tool-app** · by Ceder group · needs about 2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2024 · active

- **What it does:** Automated XRD phase identification and refinement with tree search.
- **Good at:** Search-and-refine workflow
- **Weak at:** Needs Rietveld backend
- **Research note (no link, unverified):** Updated 2026.
- **Links:** [Repo](https://github.com/CederGroupHub/dara)
- **Popularity:** 66 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/CederGroupHub/dara/issues/12) · [2](https://github.com/CederGroupHub/dara/pull/20)

### DiffMS

**neural-model** · by Coley lab · small params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2025 · maintained

- **What it does:** Diffusion model generating molecular structures from spectra and formula.
- **Good at:** De novo structure proposal
- **Weak at:** Research stage
- **What people say:** Users reproducing DiffMS on MassSpecGym on an RTX 4090 report that inference is too slow, and ask how to speed it up.
- **Links:** [Repo](https://github.com/coleygroup/DiffMS)
- **Discussion:** [1](https://github.com/coleygroup/DiffMS/issues/20)
- **Popularity:** 128 GitHub stars · licence on record: MIT

### DreaMS

**neural-model** · by Pluskal lab (IOCB Prague) · ~116M params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024 · active

- **What it does:** Transformer pretrained on millions of unannotated tandem mass spectra that yields spectrum embeddings for similarity search and annotation.
- **Good at:** Spectrum embeddings, molecular networking, similarity search
- **Weak at:** Install breaks with newer NumPy; macOS issues
- **What people say:** Issues mention NumPy dtypes errors and macOS problems; a Hugging Face Space demo exists.
- **Links:** [Hugging Face](https://huggingface.co/roman-bushuiev/DreaMS) · [Repo](https://github.com/pluskal-lab/DreaMS)
- **Discussion:** [1](https://github.com/pluskal-lab/DreaMS/issues/21) · [2](https://github.com/pluskal-lab/DreaMS/issues/18)
- **Popularity:** 224 GitHub stars · 4 Hugging Face likes · licence on record: mit
- **Discussions that name it:** [1](https://github.com/pluskal-lab/DreaMS/issues/32) · [2](https://github.com/pluskal-lab/DreaMS/pull/14) · [3](https://github.com/pluskal-lab/DreaMS/issues/8)

### FIORA

**neural-model** · by BAM · small params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024 · maintained

- **What it does:** Graph neural network predicting fragmentation and spectra.
- **Good at:** Open fragmentation prediction
- **Weak at:** Smaller community
- **What people say:** A user reported errors when running the fiora-predict command on an M1 MacBook Pro, even with the example input files in place.
- **Links:** [Repo](https://github.com/BAMeScience/fiora)
- **Discussion:** [1](https://github.com/BAMeScience/fiora/issues/3)
- **Popularity:** 57 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “FIORA has been developed as a computational tool to predict bond cleavages that occur in the MS/MS fragmentation process and estimate the probabilities of resulting fragment ions.” “To that end, FIORA utilizes graph neural networks to learn local molecular neighborhoods around bonds, combined with edge prediction to simulate bond dissociation.” [source](https://github.com/BAMeScience/fiora)
- **When to use it, from the project's page** (picked by a model, not rewritten): “An in silico fragmentation algorithm designed to predict tandem mass spectra (MS/MS) with high accuracy.” “Using a graph neural network, FIORA models bond cleavages, fragment intensities, and estimates retention times (RT) and collision cross sections (CCS).” “FIORA has been developed as a computational tool to predict bond cleavages that occur in the MS/MS fragmentation process and estimate the probabilities of resulting fragment ions.” [source](https://github.com/BAMeScience/fiora)

### HyperSpy

**library** · by community · needs about 2 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2011 · active

- **What it does:** Multi-dimensional spectra and image analysis for electron microscopy and spectroscopy.
- **Good at:** Large data analysis
- **Weak at:** GPL
- **Research note (no link, unverified):** Updated Nov 2026.
- **Links:** [Repo](https://github.com/hyperspy/hyperspy)
- **Popularity:** 592 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42508425) · [2](https://news.ycombinator.com/item?id=42507773) · [3](https://news.ycombinator.com/item?id=42511132)

### ICEBERG

**neural-model** · by Coley lab · small params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2023 · maintained

- **What it does:** Predicts MS/MS spectra from molecules by modelling fragmentation.
- **Good at:** Library expansion in silico
- **Weak at:** Research code
- **Research note (no link, unverified):** Updated 2026.
- **Links:** [Repo](https://github.com/coleygroup/ms-pred)
- **Popularity:** 174 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/coleygroup/ms-pred/issues/6) · [2](https://github.com/coleygroup/ms-pred/issues/29)

### InstaNovo

**neural-model** · by InstaDeep · not stated params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2023 · active

- **What it does:** De novo peptide sequencing model with a diffusion refinement option.
- **Good at:** De novo sequencing
- **Weak at:** Check weight terms
- **What people say:** A user installing InstaNovo on Linux had trouble with the predict command-line options and with setting up the model checkpoint.
- **Links:** [Repo](https://github.com/instadeepai/InstaNovo)
- **Discussion:** [1](https://github.com/instadeepai/InstaNovo/issues/25)
- **Popularity:** 136 GitHub stars · licence on record: Apache-2.0

### MassSpecGym

**library** · by Pluskal lab · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024 · active

- **What it does:** Open benchmark, dataset and baselines for molecule discovery from MS/MS.
- **Good at:** Common evaluation framework
- **Weak at:** Benchmark rather than a tool
- **Research note (no link, unverified):** Maintained.
- **Links:** [Repo](https://github.com/pluskal-lab/MassSpecGym)
- **Popularity:** 163 GitHub stars · licence on record: MIT
- **When to use it, from the project's page** (picked by a model, not rewritten): “Below is an example of how to implement a simple model based on DeepSets for the molecule retrieval task.” [source](https://github.com/pluskal-lab/MassSpecGym)
- **Discussions that name it:** [1](https://github.com/pluskal-lab/MassSpecGym/pull/41) · [2](https://github.com/pluskal-lab/MassSpecGym/issues/71) · [3](https://github.com/pluskal-lab/MassSpecGym/issues/52) · [4](https://github.com/pluskal-lab/MassSpecGym/issues/56)

### matchms

**library** · by Netherlands eScience Center · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2020 · active

- **What it does:** Python library for importing, cleaning and comparing mass spectra.
- **Good at:** Standard spectra workflow
- **Weak at:** Library, not a model
- **Research note (no link, unverified):** Very active.
- **Links:** [Repo](https://github.com/matchms/matchms)
- **Popularity:** 281 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/matchms/matchms/pull/769) · [2](https://github.com/matchms/matchms/pull/119) · [3](https://github.com/matchms/matchms/pull/293) · [4](https://github.com/matchms/matchms/pull/455) · [5](https://github.com/matchms/matchms/pull/170)

### MS2DeepScore

**neural-model** · by Netherlands eScience Center · small params · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2021 · active

- **What it does:** Siamese network predicting structural similarity from two spectra.
- **Good at:** Spectral similarity
- **Weak at:** Library coverage dependent
- **What people say:** A user loading MoNA MSP library data into the scoring function hit an AssertionError about the references input type. Contributors have added a matchms-compatible similarity score, metadata feature generation and Monte Carlo dropout for uncertainty estimates.
- **Links:** [Repo](https://github.com/matchms/ms2deepscore)
- **Discussion:** [1](https://github.com/matchms/ms2deepscore/issues/153) · [2](https://github.com/matchms/ms2deepscore/pull/19) · [3](https://github.com/matchms/ms2deepscore/pull/65)
- **Popularity:** 90 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “To calculate chemical similarity scores, MS2DeepScore first calculates an embedding (vector) representing each spectrum.” [source](https://github.com/matchms/ms2deepscore)

### MS2Query

**neural-model** · by Netherlands eScience Center · small params · needs about 2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2022 · maintained

- **What it does:** Library search that also proposes analogues.
- **Good at:** Analogue search
- **Weak at:** Needs reference library
- **What people say:** A pull request proposed storing embeddings in the SQLite file to drop the pandas dependency. The author notes that a later pull request fixed it.
- **Links:** [Repo](https://github.com/iomega/ms2query)
- **Discussion:** [1](https://github.com/iomega/ms2query/pull/228)
- **Popularity:** 59 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “MS2Query is a tool for MSMS library matching, searching both for analogues and exact matches in one run.” [source](https://github.com/iomega/ms2query)

### nmrglue

**library** · by Jonathan Helmus · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2013 · maintained

- **What it does:** Python module for reading and processing NMR data.
- **Good at:** Format coverage
- **Weak at:** Processing only
- **Research note (no link, unverified):** Maintained.
- **Links:** [Repo](https://github.com/jjhelmus/nmrglue)
- **Popularity:** 280 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/jjhelmus/nmrglue/issues/24) · [2](https://github.com/jjhelmus/nmrglue/issues/13) · [3](https://github.com/jjhelmus/nmrglue/pull/48)

### pybaselines

**library** · by Donald Erb · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2021 · active

- **What it does:** Library of baseline correction algorithms for spectra.
- **Good at:** Wide algorithm coverage
- **Weak at:** Algorithms not learned
- **Research note (no link, unverified):** Updated Nov 2026.
- **Links:** [Repo](https://github.com/derb12/pybaselines)
- **Popularity:** 198 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/derb12/pybaselines/issues/70) · [2](https://github.com/derb12/pybaselines/issues/31)

### RamanSPy

**library** · by Georgiev et al. · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause (see repo) · released 2023 · maintained

- **What it does:** Python package for Raman spectroscopy preprocessing, analysis and machine learning.
- **Good at:** Standard Raman workflow
- **Weak at:** Repo updated 2024
- **Research note (no link, unverified):** Primary Raman toolkit.
- **Links:** [Repo](https://github.com/ramanspy/ramanspy) · [Home](https://ramanspy.readthedocs.io)

### Sage

**classical-method** · by Michael Lazear · needs about 2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2021 · active

- **What it does:** Very fast proteomics database search engine written in Rust.
- **Good at:** Speed on a laptop
- **Weak at:** Not a neural model
- **Research note (no link, unverified):** Updated Nov 2026.
- **Links:** [Repo](https://github.com/lazear/sage)
- **Popularity:** 325 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/lazear/sage/pull/101) · [2](https://github.com/lazear/sage/issues/123) · [3](https://github.com/lazear/sage/pull/166)

### SIRIUS

**tool-app** · by Boecker lab (Jena) · needs about 8 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 · released 2013 · active

- **What it does:** Molecular formula and structure annotation from MS/MS using fragmentation trees and machine learning.
- **Good at:** Widely used metabolomics annotation
- **Weak at:** Some modules use web services; AGPL
- **Research note (no link, unverified):** Repo updated daily.
- **Links:** [Repo](https://github.com/sirius-ms/sirius)
- **Popularity:** 177 GitHub stars · licence on record: AGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “SIRIUS is a java-based software framework for the analysis of LC-MS/MS data of metabolites and other "small molecules of biological interest".” [source](https://github.com/sirius-ms/sirius)
- **Discussions that name it:** [1](https://github.com/sirius-ms/sirius/issues/200) · [2](https://github.com/sirius-ms/sirius/issues/198)

### Spec2Vec

**neural-model** · by Netherlands eScience Center · small params · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2021 · maintained

- **What it does:** Word2vec-style embeddings of mass spectra.
- **Good at:** Fast similarity measure
- **Weak at:** Older than DreaMS
- **What people say:** A pull request added helpers to train new word2vec models for Spec2Vec, with a learning-rate decay setting and logging callbacks.
- **Links:** [Repo](https://github.com/iomega/spec2vec)
- **Discussion:** [1](https://github.com/iomega/spec2vec/pull/14)
- **Popularity:** 89 GitHub stars · licence on record: Apache-2.0

### XRD-AutoAnalyzer

**neural-model** · by Szymanski (Ceder group) · small CNN params · needs about 2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2021 · maintained

- **What it does:** Probabilistic CNN identifying crystalline phases in XRD patterns, trained on simulated patterns from CIFs.
- **Good at:** Phase ID about 10 seconds per pattern on one CPU
- **Weak at:** TensorFlow and BGMN install problems
- **What people say:** Issues describe deprecation errors on fresh installs and a request for synchrotron support.
- **Links:** [Repo](https://github.com/njszym/XRD-AutoAnalyzer)
- **Discussion:** [1](https://github.com/njszym/XRD-AutoAnalyzer/issues/9) · [2](https://github.com/njszym/XRD-AutoAnalyzer/issues/19)
- **Popularity:** 141 GitHub stars · licence on record: MIT

### CASCADE (NMR)

**neural-model** · by Paton lab · small params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2020 · stale

- **What it does:** Graph neural network predicting NMR chemical shifts.
- **Good at:** Fast 13C and 1H shifts
- **Weak at:** Not updated since 2023
- **Research note (no link, unverified):** Standard for ML shift prediction.
- **Links:** [Repo](https://github.com/patonlab/CASCADE)
- **Popularity:** 72 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “It is a stereochemically-aware online calculator for NMR chemical shifts using a graph network approach developed at Colorado State University.” [source](https://github.com/patonlab/CASCADE)

### MIST

**neural-model** · by Coley lab · small params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2022 · stale

- **What it does:** Predicts molecular fingerprints from MS/MS spectra with formula-aware transformers.
- **Good at:** Fingerprint prediction
- **Weak at:** Repo inactive since 2024
- **Research note (no link, unverified):** A baseline.
- **Links:** [Repo](https://github.com/samgoldman97/mist)
- **Popularity:** 84 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “MIST models can be used to predict molecular fingerprints from tandem mass spectrometry data and, when trained in a contrastive learning framework, enable embedding and structure annotation by database lookup.” “Rather than directly embed binned spectra, MIST applies a transformer architecture to directly encode and learn to represent collections of chemical formula.” [source](https://github.com/samgoldman97/mist)

### Prosit

**neural-model** · by Kuster lab (TUM) · small params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2019 · stale

- **What it does:** Fragment-intensity and retention-time predictor for peptides.
- **Good at:** Historic standard
- **Weak at:** Archived
- **Research note (no link, unverified):** Archived.
- **Links:** [Repo](https://github.com/kusterlab/prosit)
- **Popularity:** 91 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Prosit is a deep neural network to predict iRT values and MS2 spectra for given peptide sequences.” [source](https://github.com/kusterlab/prosit)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Please note: Sequences with amino acid U, O, or X are not supported.” [source](https://github.com/kusterlab/prosit)

## Where to watch

- github.com/pluskal-lab
- github.com/matchms
- github.com/coleygroup
- r/massspectrometry
- r/Chempros
