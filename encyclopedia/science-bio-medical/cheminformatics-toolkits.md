# Cheminformatics toolkits

*Family: [Science, bio & medical](README.md) · 19 entries · maturity: mature · researched 2026-12-02*

Libraries for reading, writing, searching, standardising and featurising molecules, from file conversion to ML-ready descriptors.

**Uses:** Parsing SMILES and structure files; Substructure search and fingerprints; Descriptors for property models; Converting between chemical file formats; Reading structures from images or names

## State of play

RDKit is the de facto standard. Open Babel remains the Swiss-army converter but its pip packaging is a frequent complaint. CDK serves the Java side. On top sit Datamol, molfeat, scikit-mol and DeepChem for ML featurisation, Chemprop for message-passing property prediction, and pretrained chemistry language models (ChemBERTa, MoLFormer) for embeddings. OPSIN, DECIMER and MolScribe turn names and images into structures. The area is stable and slow-moving.

## What's still missing

Mature category; the main gap is packaging (Open Babel wheels). No Reddit threads read.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ADMET-AI](#admet-ai) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [CDK (Chemistry Development Kit)](#cdk-chemistry-development-kit) | library | 1 GB | ≤16 GB | cpu | LGPL-2.1 | active |
| [ChemBERTa](#chemberta) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | see model card (none stated) | maintained |
| [ChEMBL Structure Pipeline](#chembl-structure-pipeline) | library | 1 GB | ≤16 GB | cpu | MIT | maintained |
| [Chemprop](#chemprop) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | MIT (see repo) | active |
| [Datamol](#datamol) | library | 1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [DECIMER](#decimer) | neural-model | 8 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [DeepChem](#deepchem) | library | 4 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [molfeat](#molfeat) | library | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [MoLFormer-XL](#molformer-xl) | neural-model | 3 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [MolScribe](#molscribe) | neural-model | 8 GB | ≤16 GB | nvidia | MIT | maintained |
| [Open Babel](#open-babel) | library | 1 GB | ≤16 GB | cpu | GPL-2.0 | maintained |
| [OpenFF Toolkit](#openff-toolkit) | library | 1 GB | ≤16 GB | cpu | MIT | active |
| [OPSIN](#opsin) | classical-method | 1 GB | ≤16 GB | cpu | MIT | active |
| [RDKit](#rdkit) | library | 1 GB | ≤16 GB | cpu, browser | BSD-3-Clause | active |
| [scikit-mol](#scikit-mol) | library | 1 GB | ≤16 GB | cpu | LGPL-3.0 | maintained |
| [Therapeutics Data Commons (TDC)](#therapeutics-data-commons-tdc) | library | 1 GB | ≤16 GB | cpu | MIT | maintained |
| [Mordred](#mordred) | library | 1 GB | ≤16 GB | cpu | BSD-3-Clause | stale |
| [Uni-Mol](#uni-mol) | neural-model | 4 GB | ≤16 GB | nvidia | MIT | stale |

## Entries

### ADMET-AI

**neural-model** · by Swanson et al. · Chemprop ensembles params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023 · maintained

- **What it does:** Fast local ADMET property predictor trained on TDC datasets.
- **Good at:** Quick property triage on CPU
- **Weak at:** Training-data domain limits
- **What people say:** A GitHub user installing from source on a Linux machine with a GPU hit a torch.load warning when running the basic prediction example.
- **Links:** [Repo](https://github.com/swansonk14/admet_ai)
- **Discussion:** [1](https://github.com/swansonk14/admet_ai/issues/19)
- **Popularity:** 364 GitHub stars · licence on record: MIT

### CDK (Chemistry Development Kit)

**library** · by community · needs about 1 GB of memory (estimate) · runs on cpu · licence: LGPL-2.1 · released 2000 · active

- **What it does:** Java cheminformatics library.
- **Good at:** JVM integrations, KNIME, depictions
- **Weak at:** Java only
- **Research note (no link, unverified):** Actively developed.
- **Links:** [Repo](https://github.com/cdk/cdk)
- **Popularity:** 614 GitHub stars · licence on record: LGPL-2.1
- **How it works, from the project's page** (picked by a model, not rewritten): “The CDK is an open-source Java library for cheminformatics and bioinformatics.” [source](https://github.com/cdk/cdk)
- **Discussions that name it:** [1](https://github.com/cdk/cdk/pull/916) · [2](https://github.com/cdk/cdk/issues/538)

### ChemBERTa

**neural-model** · by DeepChem · 77M and 100M params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: see model card (none stated) · released 2020 · maintained

- **What it does:** RoBERTa models pretrained on SMILES for embeddings and property prediction.
- **Good at:** Easy baseline embeddings
- **Weak at:** Outperformed by graph models on many tasks
- **What people say:** A GitHub report says the pretrained ChemBERTa tokenizer mislabels the Cl atom as C when extracting features from SMILES. One HN post describes PLAPT, which uses ChemBERTa and ProtBERT embeddings for transfer learning to predict protein-ligand binding affinity.
- **Links:** [Hugging Face](https://huggingface.co/DeepChem/ChemBERTa-77M-MLM) · [Repo](https://github.com/seyonechithrananda/bert-loves-chemistry)
- **Discussion:** [1](https://github.com/seyonechithrananda/bert-loves-chemistry/issues/60) · [2](https://news.ycombinator.com/item?id=39326176)
- **Popularity:** 502 GitHub stars · 29 Hugging Face likes · 40,689 recent downloads · licence on record: MIT

### ChEMBL Structure Pipeline

**library** · by ChEMBL / EMBL-EBI · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2020 · maintained

- **What it does:** Standardises and checks molecules following ChEMBL's rules.
- **Good at:** Consistent molecule cleaning
- **Weak at:** Narrow
- **Research note (no link, unverified):** Reference implementation.
- **Links:** [Repo](https://github.com/chembl/ChEMBL_Structure_Pipeline)
- **Popularity:** 251 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/chembl/ChEMBL_Structure_Pipeline/issues/24) · [2](https://github.com/chembl/ChEMBL_Structure_Pipeline/issues/53)

### Chemprop

**neural-model** · by Coley and Green groups · ~1M params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT (see repo) · released 2019 · active

- **What it does:** Directed message-passing neural networks for molecular property prediction.
- **Good at:** Strong small-data property prediction
- **Weak at:** Needs your own data
- **What people say:** Practitioners praise the Chemprop code as unusually high quality for academic software. One called Chemprop 'meh' as a method, arguing that the value in a study that used it came from its large experimental dataset.
- **Links:** [Repo](https://github.com/chemprop/chemprop)
- **Discussion:** [1](https://news.ycombinator.com/item?id=22381683) · [2](https://news.ycombinator.com/item?id=37910495)
- **Popularity:** 2,543 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Chemprop is a repository containing message passing neural networks for molecular property prediction.” [source](https://github.com/chemprop/chemprop)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Discovery of a structural class of antibiotics with explainable deep learning - _Nature_ (2023): Identified a structural class of antibiotics selective against methicillin-resistant _S. aureus_ (MRSA) and vancomycin-resistant enterococci using ensembles of Chemprop models, and explained results using Chemprop's interpret method.” [source](https://github.com/chemprop/chemprop)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=38784973)

### Datamol

**library** · by Valence Labs · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2021 · active

- **What it does:** Friendly RDKit wrapper with sensible defaults.
- **Good at:** Cleaner API for common tasks
- **Weak at:** Thin layer
- **Research note (no link, unverified):** Maintained.
- **Links:** [Repo](https://github.com/datamol-io/datamol)
- **Popularity:** 560 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Datamol is a python library to work with molecules.” [source](https://github.com/datamol-io/datamol)

### DECIMER

**neural-model** · by Steinbeck lab (Jena) · not stated params · needs about 8 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2020 · active

- **What it does:** Deep learning optical chemical structure recognition from images.
- **Good at:** Open OCSR for printed structures
- **Weak at:** Handwriting and low-quality scans
- **What people say:** A GitHub user asked how to check whether a SMILES predicted from a molecule image actually matches that image.
- **Links:** [Repo](https://github.com/Kohulan/DECIMER-Image_Transformer)
- **Discussion:** [1](https://github.com/Kohulan/DECIMER-Image_Transformer/issues/31)
- **Popularity:** 420 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/Kohulan/DECIMER-Image_Transformer/issues/51)

### DeepChem

**library** · by community · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2016 · maintained

- **What it does:** Deep learning toolkit for chemistry, biology and materials.
- **Good at:** Large collection of featurisers and models
- **Weak at:** Heavy dependencies
- **Research note (no link, unverified):** Seven thousand stars; slower recent cadence.
- **Links:** [Repo](https://github.com/deepchem/deepchem)
- **Popularity:** 7,179 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=36828714) · [2](https://news.ycombinator.com/item?id=18850528) · [3](https://news.ycombinator.com/item?id=32161212)

### molfeat

**library** · by Valence Labs · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2023 · active

- **What it does:** Unified hub for molecular featurisers, from fingerprints to pretrained models.
- **Good at:** One interface to many featurisers
- **Weak at:** Needs the underlying packages
- **Research note (no link, unverified):** Maintained.
- **Links:** [Repo](https://github.com/datamol-io/molfeat)
- **Popularity:** 236 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “It supports a wide variety of out-of-the-box molecular featurizers and can be easily extended to include your own custom featurizers.” [source](https://github.com/datamol-io/molfeat)
- **Discussions that name it:** [1](https://github.com/datamol-io/molfeat/issues/84)

### MoLFormer-XL

**neural-model** · by IBM Research · 47M params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2023 · maintained

- **What it does:** Linear-attention SMILES encoder pretrained on 1.1B molecules.
- **Good at:** Embeddings and property prediction
- **Weak at:** Fixed tokenisation
- **What people say:** Users report install trouble, mainly building pytorch-fast-transformers and undefined-symbol import errors that block training or finetuning. Others found the notebooks needed checkpoint files (linear_rotary.ckpt, full_rotary.ckpt) missing from the pretrained zip, and one could not reproduce the notebook's reported classification accuracy with the pretrained weights.
- **Links:** [Hugging Face](https://huggingface.co/ibm-research/MoLFormer-XL-both-10pct) · [Repo](https://github.com/IBM/molformer)
- **Discussion:** [1](https://github.com/IBM/molformer/issues/6) · [2](https://github.com/IBM/molformer/issues/18) · [3](https://github.com/IBM/molformer/issues/2) · [4](https://github.com/IBM/molformer/issues/10) · [5](https://github.com/IBM/molformer/issues/20) · [6](https://github.com/IBM/molformer/issues/17)
- **Popularity:** 423 GitHub stars · 44 Hugging Face likes · 153,814 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “MoLFormer leverges masked language modeling and employs a linear attention Transformer combined with rotary embeddings.” [source](https://huggingface.co/ibm-research/MoLFormer-XL-both-10pct)
- **When to use it, from the project's page** (picked by a model, not rewritten): “You can use the model for masked language modeling, but it is mainly intended to be used as a feature extractor or to be fine-tuned for a prediction task.” “The model may also be fine-tuned for sequence classification tasks (e.g., solubility, toxicity, etc.).” [source](https://huggingface.co/ibm-research/MoLFormer-XL-both-10pct)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “It is also not tested for molecules larger than ~200 atoms (i.e., macromolecules).” [source](https://huggingface.co/ibm-research/MoLFormer-XL-both-10pct)

### MolScribe

**neural-model** · by Barzilay lab · not stated params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2022 · maintained

- **What it does:** Image to molecular graph model that handles abbreviations.
- **Good at:** Publication image to structure
- **Weak at:** No updates since early 2025
- **What people say:** A GitHub user hit an in-place modification RuntimeError during gradient computation when training with the provided USPTO script.
- **Links:** [Repo](https://github.com/thomas0809/MolScribe)
- **Discussion:** [1](https://github.com/thomas0809/MolScribe/issues/7)
- **Popularity:** 350 GitHub stars · licence on record: MIT

### Open Babel

**library** · by community · needs about 1 GB of memory (estimate) · runs on cpu · licence: GPL-2.0 · released 2005 · maintained

- **What it does:** Chemical file format converter and toolkit supporting hundreds of formats.
- **Good at:** Format conversion, 3D coordinate generation
- **Weak at:** pip install failures and 3D generation errors; GPL
- **What people say:** The busiest issue is pip install failing due to an invalid version.
- **Links:** [Repo](https://github.com/openbabel/openbabel)
- **Discussion:** [1](https://github.com/openbabel/openbabel/issues/2408) · [2](https://github.com/openbabel/openbabel/issues/2317)
- **Popularity:** 1,417 GitHub stars · licence on record: GPL-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41192180)

### OpenFF Toolkit

**library** · by Open Force Field Initiative · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2019 · active

- **What it does:** Small-molecule force-field parameterisation built on RDKit.
- **Good at:** Parameterising drug-like molecules for MD
- **Weak at:** Force-field assignment, not ML
- **Research note (no link, unverified):** Frequently updated.
- **Links:** [Repo](https://github.com/openforcefield/openff-toolkit)
- **Popularity:** 420 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “The Open Force Field Toolkit, built by the Open Force Field Initiative, is a Python toolkit for the development and application of modern molecular mechanics force fields based on direct chemical perception and rigorous statistical parameterization methods.” “This repository provides tools for using the SMIRKS Native Open Force Field (SMIRNOFF) specification, which currently supports an XML representation for force field definition files.” [source](https://github.com/openforcefield/openff-toolkit)
- **Discussions that name it:** [1](https://github.com/openforcefield/openff-toolkit/pull/86) · [2](https://github.com/openforcefield/openff-toolkit/pull/472) · [3](https://github.com/openforcefield/openff-toolkit/pull/548) · [4](https://github.com/openforcefield/openff-toolkit/pull/1368)

### OPSIN

**classical-method** · by Daniel Lowe · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2011 · active

- **What it does:** Rule-based IUPAC name to structure converter.
- **Good at:** Reliable offline name parsing
- **Weak at:** Names only
- **Research note (no link, unverified):** Still updated in 2026.
- **Links:** [Repo](https://github.com/dan2097/opsin)
- **Popularity:** 249 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “OPSIN is a Java library for IUPAC name-to-structure conversion offering high recall and precision on organic chemical nomenclature.” [source](https://github.com/dan2097/opsin)
- **Discussions that name it:** [1](https://github.com/dan2097/opsin/issues/217) · [2](https://github.com/dan2097/opsin/issues/207)

### RDKit

**library** · by Greg Landrum / community · needs about 1 GB of memory (estimate) · runs on cpu, browser · licence: BSD-3-Clause · released 2006 · active

- **What it does:** Open-source cheminformatics toolkit in C++ with Python bindings: fingerprints, substructure search, conformers, reactions.
- **Good at:** Everything standard, runs everywhere including WebAssembly
- **Weak at:** Some stereo and format edge cases
- **Research note (no link, unverified):** The default; the repo sees several commits daily.
- **Links:** [Repo](https://github.com/rdkit/rdkit)
- **Popularity:** 3,719 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “The RDKit is a collection of cheminformatics and machine-learning software written in C++ and Python.” [source](https://github.com/rdkit/rdkit)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=8623741) · [2](https://news.ycombinator.com/item?id=50358901)

### scikit-mol

**library** · by Esben Bjerrum · needs about 1 GB of memory (estimate) · runs on cpu · licence: LGPL-3.0 · released 2022 · maintained

- **What it does:** scikit-learn compatible RDKit transformers.
- **Good at:** Sklearn pipelines on molecules
- **Weak at:** Small project
- **Research note (no link, unverified):** Active since 2022.
- **Links:** [Repo](https://github.com/EBjerrum/scikit-mol)
- **Popularity:** 204 GitHub stars · licence on record: LGPL-3.0
- **Discussions that name it:** [1](https://github.com/EBjerrum/scikit-mol/pull/12) · [2](https://github.com/EBjerrum/scikit-mol/pull/39)

### Therapeutics Data Commons (TDC)

**library** · by Harvard Zitnik lab · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2021 · maintained

- **What it does:** Datasets and benchmark loaders for therapeutic ML.
- **Good at:** Standard data access
- **Weak at:** Data only
- **Research note (no link, unverified):** Mainstream resource.
- **Links:** [Repo](https://github.com/mims-harvard/TDC)
- **Popularity:** 1,304 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Therapeutics Data Commons is a coordinated initiative to access and evaluate artificial intelligence capability across therapeutic modalities and stages of discovery.” [source](https://github.com/mims-harvard/TDC)
- **Discussions that name it:** [1](https://github.com/mims-harvard/TDC/issues/63) · [2](https://github.com/mims-harvard/TDC/issues/238) · [3](https://github.com/mims-harvard/TDC/issues/235)

### Mordred

**library** · by Moriwaki · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2018 · stale

- **What it does:** Calculates over 1800 molecular descriptors.
- **Good at:** Descriptor breadth
- **Weak at:** Not updated since 2024
- **Research note (no link, unverified):** Widely used for QSAR.
- **Links:** [Repo](https://github.com/mordred-descriptor/mordred)
- **Popularity:** 487 GitHub stars · licence on record: BSD-3-Clause

### Uni-Mol

**neural-model** · by DP Technology · ~48M params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2022 · stale

- **What it does:** 3D molecular pretraining framework.
- **Good at:** Conformer-aware representations
- **Weak at:** Repo quiet since 2025
- **Research note (no link, unverified):** Often a baseline.
- **Links:** [Repo](https://github.com/deepmodeling/Uni-Mol)
- **Popularity:** 1,184 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Uni-Mol is a universal 3D molecular pretraining framework that offers a significant expansion of representation capacity and application scope in drug design.” [source](https://github.com/deepmodeling/Uni-Mol)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Moreover, Uni-Mol has achieved exceptional accuracy in 3D spatial tasks, such as protein-ligand binding pose prediction and molecular conformation generation.” [source](https://github.com/deepmodeling/Uni-Mol)

## Where to watch

- rdkit.org
- github.com/datamol-io
- r/comp_chem
- r/cheminformatics
