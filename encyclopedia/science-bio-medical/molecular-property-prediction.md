# Molecular property prediction

*Family: [Science, bio & medical](README.md) · 26 entries · maturity: mature · researched 2026-12-02*

Predicts chemical properties (solubility, toxicity, activity, energies) from a molecule given as SMILES, a graph or 3D coordinates, using fingerprints, graph networks, chemical language models or learned interatomic potentials.

**Uses:** ADMET screening of drug candidates; Ranking virtual libraries before docking; Energies and forces for molecular dynamics; Property regression on a small in-house dataset

## State of play

For small datasets the dependable recipe is still RDKit fingerprints or descriptors plus gradient boosting, or Chemprop message-passing networks trained from scratch. Pretrained chemical language models (ChemBERTa, MoLFormer, SMI-TED, roberta_zinc) are popular as frozen feature extractors but practitioners report mixed gains over fingerprints on small data. ADMET-AI wraps Chemprop models trained on the TDC datasets and runs on CPU. A newer wave is machine-learned interatomic potentials (MACE, AIMNet2, TorchANI, UMA) that replace quantum chemistry for energies and forces, with licences that vary by checkpoint. Open problems are out-of-distribution molecules, honest uncertainty and reproducibility across dataset splits. Newer entries to watch: CheMeleon (a descriptor-pretrained Chemprop) and the universal interatomic potentials (Orb, MatterSim), plus xtb as a cheap quantum step. GROMACS-style molecular dynamics is out of scope for models but OpenMM is the usual engine for GPU dynamics.

## What's still missing

No clean, permissively licensed, community-validated chemical language model that clearly beats fingerprints plus boosting on small data; uncertainty estimates are still weak. Most interatomic-potential checkpoints carry non-standard or gated licences.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ADMET-AI](#admet-ai) | library | 2 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [AIMNet2](#aimnet2) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | MIT | active |
| [Boltz-2 (affinity head)](#boltz-2-affinity-head) | neural-model | ? | ? | nvidia, cpu | MIT (code and weights) | active |
| [CheMeleon](#chemeleon) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [Chemprop (v2)](#chemprop-v2) | library | 2 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [datamol and molfeat](#datamol-and-molfeat) | library | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [DeepChem](#deepchem) | library | 2 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [Fingerprints plus gradient boosting or random forest](#fingerprints-plus-gradient-boosting-or-random-forest) | classical-method | 1 GB | ≤16 GB | cpu | BSD / Apache (scikit-learn, XGBoost, LightGBM) | active |
| [IBM biomed.omics MAMMAL (458M)](#ibm-biomedomics-mammal-458m) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [MACE (MACE-MP, MACE-OFF foundation models)](#mace-mace-mp-mace-off-foundation-models) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple | Code MIT; MACE-MP-0a and 0b3 MIT; several other checkpoints (MACE-OFF23, OMAT-0, OMOL-0, MH) under the Academic Software License | active |
| [MatterSim](#mattersim) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | MIT | active |
| [MoLFormer-XL (10 percent checkpoint)](#molformer-xl-10-percent-checkpoint) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [Open Babel](#open-babel) | library | 0.3 GB | ≤16 GB | cpu | GPL-2.0 | maintained |
| [Orb models](#orb-models) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [RDKit](#rdkit) | library | 0.5 GB | ≤16 GB | cpu, browser | BSD-3-Clause | active |
| [roberta_zinc_480m](#roberta_zinc_480m) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia | not stated on the Hub card | maintained |
| [SMI-TED (materials.smi-ted)](#smi-ted-materialssmi-ted) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [Therapeutics Data Commons (PyTDC)](#therapeutics-data-commons-pytdc) | library | 1 GB | ≤16 GB | cpu | MIT code; individual datasets keep their own licences | maintained |
| [TorchANI (ANI-2x)](#torchani-ani-2x) | library | 1 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [TxGemma 27B predict/chat (Q4_K_M)](#txgemma-27b-predictchat-q4_k_m) | neural-model | 18 GB | 32 GB class | nvidia, apple, amd, cpu | Health AI Developer Foundations terms (Gemma-derived, gated) | active |
| [TxGemma 2B and 9B (predict)](#txgemma-2b-and-9b-predict) | neural-model | 2 GB | ≤16 GB | nvidia, apple, cpu | Health AI Developer Foundations terms; gated | maintained |
| [UMA (Universal Model for Atoms) and fairchem](#uma-universal-model-for-atoms-and-fairchem) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | gated on Hugging Face; fairchem code MIT but checkpoint licences vary by application area | active |
| [Uni-Mol and Uni-Mol2](#uni-mol-and-uni-mol2) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | MIT | active |
| [xtb (GFN-xTB semi-empirical)](#xtb-gfn-xtb-semi-empirical) | classical-method | 0.5 GB | ≤16 GB | cpu | LGPL-3.0 | active |
| [ChemBERTa (DeepChem 5M to 100M, seyonec zinc-base)](#chemberta-deepchem-5m-to-100m-seyonec-zinc-base) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple | not stated on the Hub cards (check the repo) | stale |
| [MolT5 (base, small)](#molt5-base-small) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | stale |

## Entries

### ADMET-AI

**library** · by Swanson et al. (Stanford) · ensemble of Chemprop models params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023 · active

- **What it does:** Predicts many absorption, distribution, metabolism, excretion and toxicity endpoints for SMILES using Chemprop models trained on Therapeutics Data Commons data, with a CLI, Python API and local web server.
- **Good at:** Pip install and run on CPU; batch predictions with a local web UI; v2 is faster after dropping RDKit fingerprints.
- **Weak at:** Predictions are limited to the training chemistry and v2 retrained models do not exactly match v1.
- **Research note (no link, unverified):** The README stresses that v2 results differ from v1.
- **Links:** [Repo](https://github.com/swansonk14/admet_ai)
- **Popularity:** 364 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/swansonk14/admet_ai/issues/19) · [2](https://github.com/swansonk14/admet_ai/issues/3) · [3](https://github.com/swansonk14/admet_ai/issues/22)

### AIMNet2

**neural-model** · by Isayev Lab (Carnegie Mellon) · small neural potential (size not stated) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2023 · active

- **What it does:** Neural-network potential for organic, open-shell, reactive and palladium chemistry predicting energies, forces, charges and Hessians.
- **Good at:** Charges and long-range Coulomb and dispersion handled in the model; CUDA-graph replay speeds up MD.
- **Weak at:** GPU-oriented; README does not say whether CPU-only use is supported or how it performs; limited element list.
- **What people say:** Recent pull requests add compiled inference and training paths, opt-in CUDA-graph inference with padded batches, and integration of a neighbour-list ops library. Development is focused on speeding up the calculator rather than on user reports.
- **Links:** [Repo](https://github.com/isayevlab/aimnetcentral)
- **Discussion:** [1](https://github.com/isayevlab/aimnetcentral/pull/135) · [2](https://github.com/isayevlab/aimnetcentral/pull/146) · [3](https://github.com/isayevlab/aimnetcentral/pull/35)
- **Popularity:** 126 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “AIMNet2 predicts energies, forces, atomic charges, stress tensors, and Hessians for molecules and periodic systems.” [source](https://github.com/isayevlab/aimnetcentral)

### Boltz-2 (affinity head)

**neural-model** · by MIT / Recursion (Boltz team) · not stated in README params · memory need unknown · runs on nvidia, cpu · licence: MIT (code and weights) · released 2025 · active

- **What it does:** Predicts biomolecular complex structures and, for small molecules, a binding probability and an estimated affinity value.
- **Good at:** Adds a learned affinity estimate to structure prediction; MIT licence permits commercial use.
- **Weak at:** README gives no GPU memory figure; CPU path is described as much slower; large complexes may not fit in 16 GB.
- **Research note (no link, unverified):** The README claims accuracy close to physics-based free-energy methods at far lower cost, which is the makers' claim.
- **Links:** [Repo](https://github.com/jwohlwend/boltz)
- **Popularity:** 4,357 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/jwohlwend/boltz/issues/4) · [2](https://github.com/jwohlwend/boltz/issues/433) · [3](https://github.com/jwohlwend/boltz/issues/570) · [4](https://github.com/jwohlwend/boltz/issues/334) · [5](https://github.com/jwohlwend/boltz/issues/17)

### CheMeleon

**neural-model** · by Jackson Burns (MIT) and collaborators · Chemprop-sized (about 10M) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2025-03 · active

- **What it does:** Chemprop message-passing network pre-trained on molecular descriptors (rather than labels); fine-tunes as a drop-in start for small property datasets.
- **Good at:** Small-data property prediction; plugs straight into Chemprop.
- **Weak at:** Gains over fingerprints plus boosted trees depend on the dataset; checkpoint size is not stated on the repo front page.
- **What people say:** One GitHub user asks whether other pretrained models of this kind exist for different property endpoints or molecule datasets, since this one is pretrained on molecular descriptors computed for PubChem molecules.
- **Links:** [Repo](https://github.com/jacksonburns/chemeleon)
- **Discussion:** [1](https://github.com/JacksonBurns/chemeleon/issues/28)
- **Popularity:** 175 GitHub stars · licence on record: MIT

### Chemprop (v2)

**library** · by MIT / community · n/a (trains small graph networks) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2019 · active

- **What it does:** Directed message-passing neural networks for molecular property prediction with a command line, uncertainty options and hyperparameter search; v2 is a ground-up rewrite and v1 is no longer supported.
- **Good at:** Strong default for training your own property model on thousands of molecules; ensembles and conformal uncertainty.
- **Weak at:** Apple-silicon accelerator detection and Ray Tune hyperparameter search have repeated problems; v1 to v2 migration is rough.
- **What people say:** The GitHub discussions are full of Ray Tune errors, Apple M1 accelerator issues, checkpoint and conversion failures, and questions on uncertainty calibration and custom atom descriptors.
- **Links:** [Repo](https://github.com/chemprop/chemprop)
- **Discussion:** [1](https://github.com/chemprop/chemprop/discussions/1347) · [2](https://github.com/chemprop/chemprop/discussions/1201) · [3](https://github.com/chemprop/chemprop/discussions/1277)
- **Popularity:** 2,543 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Chemprop is a repository containing message passing neural networks for molecular property prediction.” [source](https://github.com/chemprop/chemprop)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=38784973) · [2](https://news.ycombinator.com/item?id=37910495) · [3](https://news.ycombinator.com/item?id=22381683)

### datamol and molfeat

**library** · by datamol-io · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2021-02 · active

- **What it does:** Thin RDKit wrappers (datamol) and a hub of molecular featurisers (molfeat) with a common API, including pretrained models.
- **Good at:** Less boilerplate around RDKit; one interface for many fingerprints and learned embeddings.
- **Weak at:** Another dependency layer; both track RDKit changes.
- **Research note (no link, unverified):** Both repos were pushed to within the last two weeks.
- **Links:** [Repo](https://github.com/datamol-io/datamol) · [Home](https://github.com/datamol-io/molfeat)
- **Popularity:** 560 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/datamol-io/datamol/pull/201)

### DeepChem

**library** · by DeepChem community · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2016 · maintained

- **What it does:** Toolchain for deep learning in drug discovery and materials with featurisers, models and dataset loaders across TensorFlow, PyTorch and JAX.
- **Good at:** Broad range of models and datasets in one package.
- **Weak at:** Heavy, backend-dependent installs; README lists Python 3.7 to 3.10 which looks dated.
- **Research note (no link, unverified):** The ChemBERTa checkpoints it hosts attract hundreds of thousands to millions of downloads.
- **Links:** [Repo](https://github.com/deepchem/deepchem)
- **Popularity:** 7,179 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=36828714) · [2](https://news.ycombinator.com/item?id=32161212) · [3](https://news.ycombinator.com/item?id=18850528)

### Fingerprints plus gradient boosting or random forest

**classical-method** · by community · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD / Apache (scikit-learn, XGBoost, LightGBM) · released 2010 · active

- **What it does:** Turn each molecule into an ECFP/Morgan fingerprint or descriptor vector with RDKit and train a tree ensemble on it.
- **Good at:** Fast, cheap, hard to beat on small datasets; trains in seconds on CPU; easy to explain.
- **Weak at:** No transfer from big pre-training; weak on activity cliffs and unseen scaffolds.
- **Research note (no link, unverified):** This is the baseline that papers on chemical language models are expected to compare against.

### IBM biomed.omics MAMMAL (458M)

**neural-model** · by IBM Research · 458M params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2024-10 · maintained

- **What it does:** Multi-domain encoder-decoder over proteins and small molecules, with fine-tuned heads such as protein solubility.
- **Good at:** One model over protein and chemistry text.
- **Weak at:** Few downstream checkpoints and little community use.
- **Research note (no link, unverified):** Only a few hundred downloads for the checkpoint read, suggesting little uptake.
- **Links:** [Hugging Face](https://huggingface.co/ibm-research/biomed.omics.bl.sm.ma-ted-458m)
- **Popularity:** 57 Hugging Face likes · 215 recent downloads · licence on record: apache-2.0

### MACE (MACE-MP, MACE-OFF foundation models)

**neural-model** · by Csanyi group (Cambridge) and collaborators · small, medium and large variants params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Code MIT; MACE-MP-0a and 0b3 MIT; several other checkpoints (MACE-OFF23, OMAT-0, OMOL-0, MH) under the Academic Software License · released 2022 · active

- **What it does:** Equivariant machine-learned interatomic potentials with general-purpose models for materials (89 elements) and organic molecules (10 elements).
- **Good at:** Energies and forces near quantum-chemistry quality at far lower cost; runs on CPU, CUDA or Apple MPS.
- **Weak at:** Licences vary per checkpoint; a v1.0 rewrite will break code and checkpoint compatibility; physics-correctness bugs are still being found.
- **What people say:** Open issues describe silently dropped config, forces that are not the energy gradient, DDP deadlocks and resume-training off-by-one errors.
- **Links:** [Repo](https://github.com/ACEsuit/mace)
- **Discussion:** [1](https://github.com/ACEsuit/mace/issues/1840) · [2](https://github.com/ACEsuit/mace/issues/1825) · [3](https://github.com/ACEsuit/mace/issues/1843)
- **Popularity:** 1,440 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “MACE provides fast and accurate machine learning interatomic potentials with higher order equivariant message passing.” [source](https://github.com/ACEsuit/mace)
- **Discussions that name it:** [1](https://github.com/ACEsuit/mace/issues/321)

### MatterSim

**neural-model** · by Microsoft Research · not stated params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2024-09 · active

- **What it does:** Universal machine-learned force field for materials across elements, temperatures and pressures.
- **Good at:** Materials property and molecular-dynamics workflows on one GPU.
- **Weak at:** Trained for materials rather than drug-like molecules.
- **What people say:** A recent pull request adds batched graph construction that can run on the GPU to speed up input preparation.
- **Links:** [Repo](https://github.com/microsoft/mattersim)
- **Discussion:** [1](https://github.com/microsoft/mattersim/pull/138)
- **Popularity:** 615 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “MatterSim-v1 is designed specifically for atomistic simulations of bulk materials.” [source](https://github.com/microsoft/mattersim)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “For instance, when using the model for simulations involving surfaces, interfaces, or properties influenced by long-range interactions, the results may be qualitatively accurate but are not suitable for quantitative analysis.” [source](https://github.com/microsoft/mattersim)

### MoLFormer-XL (10 percent checkpoint)

**neural-model** · by IBM Research · 46.8M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2022 · maintained

- **What it does:** Linear-attention SMILES language model with rotary embeddings; the released checkpoint was trained on about 10 percent of ZINC and PubChem, not the full XL run.
- **Good at:** Compact frozen embeddings for property regression; Apache licence.
- **Weak at:** The released weights are the partial 10 percent version; custom code; the original repo was only tested on V100 GPUs.
- **What people say:** Hub threads ask whether the full MolFormer-XL will be released, how to fine-tune on custom SMILES, and report difficulty reproducing QM9 results and an attribute error on load.
- **Links:** [Hugging Face](https://hf.co/ibm-research/MoLFormer-XL-both-10pct) · [Repo](https://github.com/IBM/molformer) · [Paper](https://arxiv.org/abs/2106.09553)
- **Discussion:** [1](https://huggingface.co/ibm-research/MoLFormer-XL-both-10pct/discussions/5) · [2](https://huggingface.co/ibm-research/MoLFormer-XL-both-10pct/discussions/3) · [3](https://huggingface.co/ibm-research/MoLFormer-XL-both-10pct/discussions/2)
- **Popularity:** 423 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “MoLFormer leverges masked language modeling and employs a linear attention Transformer combined with rotary embeddings.” [source](https://github.com/IBM/molformer)
- **When to use it, from the project's page** (picked by a model, not rewritten): “You can use the model for masked language modeling, but it is mainly intended to be used as a feature extractor or to be fine-tuned for a prediction task.” [source](https://github.com/IBM/molformer)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “It is also not tested for molecules larger than ~200 atoms (i.e., macromolecules).” [source](https://github.com/IBM/molformer)

### Open Babel

**library** · by Open Babel community · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: GPL-2.0 · released 2008-12 · maintained

- **What it does:** Chemistry file-format converter and descriptor toolbox that speaks over 100 formats, plus basic force fields and fingerprints.
- **Good at:** Format conversion and quick descriptors when RDKit is not wanted.
- **Weak at:** GPL licence is awkward in closed products; fewer ML hooks than RDKit.
- **Research note (no link, unverified):** Still the default for conversion scripts; the repo had a push in September 2026.
- **Links:** [Repo](https://github.com/openbabel/openbabel)
- **Popularity:** 1,417 GitHub stars · licence on record: GPL-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41192180) · [2](https://news.ycombinator.com/item?id=4871726) · [3](https://github.com/openbabel/openbabel/issues/2408)

### Orb models

**neural-model** · by Orbital Materials · not stated params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2024-08 · active

- **What it does:** Pretrained universal interatomic potentials for relaxing and simulating materials and molecules.
- **Good at:** Fast forces and energies across the periodic table.
- **Weak at:** Per-checkpoint licences can differ; check the repo for the exact weights you load.
- **What people say:** Users ask whether Orb runs in float16 or bfloat16 and whether D3 dispersion variants will be released for Orb-V3. Recent work adds OrbMol-v2 with learnable electrostatics, and a user requests batch relaxation support.
- **Links:** [Repo](https://github.com/orbital-materials/orb-models)
- **Discussion:** [1](https://github.com/orbital-materials/orb-models/issues/71) · [2](https://github.com/orbital-materials/orb-models/issues/95) · [3](https://github.com/orbital-materials/orb-models/issues/127) · [4](https://github.com/orbital-materials/orb-models/pull/162)
- **Popularity:** 631 GitHub stars · licence on record: Apache-2.0

### RDKit

**library** · by RDKit community · needs about 0.5 GB of memory (estimate) · runs on cpu, browser · licence: BSD-3-Clause · released 2006 · active

- **What it does:** Cheminformatics toolkit that parses SMILES, generates fingerprints and descriptors, does substructure and similarity search and conformers.
- **Good at:** The foundation under nearly every other tool here; fingerprints plus scikit-learn or XGBoost are the baseline to beat.
- **Weak at:** Not a predictor by itself; learning curve for the API.
- **Research note (no link, unverified):** The other libraries in this category (DeepChem, Chemprop, ADMET-AI) all list it as a dependency.
- **Links:** [Repo](https://github.com/rdkit/rdkit)
- **Popularity:** 3,719 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “The RDKit is a collection of cheminformatics and machine-learning software written in C++ and Python.” [source](https://github.com/rdkit/rdkit)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50358901) · [2](https://news.ycombinator.com/item?id=6442528)

### roberta_zinc_480m

**neural-model** · by entropy (community) · 102M params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia · licence: not stated on the Hub card · released 2024 · maintained

- **What it does:** RoBERTa trained on about 480M ZINC SMILES, used for molecular embeddings.
- **Good at:** Larger pretraining set than ChemBERTa at similar size.
- **Weak at:** Community model with no stated licence.
- **Research note (no link, unverified):** Around 390K downloads.
- **Links:** [Hugging Face](https://hf.co/entropy/roberta_zinc_480m)

### SMI-TED (materials.smi-ted)

**neural-model** · by IBM Research · about 289M params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-07 · maintained

- **What it does:** Encoder-decoder SMILES foundation model from IBM's FM4M family for embeddings and property prediction.
- **Good at:** Apache licence and demos for property prediction.
- **Weak at:** Larger than other chemistry encoders without clear gains reported by independent users; custom code.
- **Research note (no link, unverified):** Nearly 800K Hub downloads.
- **Links:** [Hugging Face](https://hf.co/ibm-research/materials.smi-ted) · [Paper](https://arxiv.org/abs/2407.20267)

### Therapeutics Data Commons (PyTDC)

**library** · by Harvard (Zitnik Lab) · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT code; individual datasets keep their own licences · released 2021 · maintained

- **What it does:** Provides ready-to-load drug-discovery datasets (including ADMET sets) with scaffold splits.
- **Good at:** Saves the effort of collecting and splitting public ADMET data.
- **Weak at:** Still labelled beta; dataset licences vary.
- **Research note (no link, unverified):** It is the data source ADMET-AI cites for training.
- **Links:** [Repo](https://github.com/mims-harvard/TDC)
- **Popularity:** 1,304 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/mims-harvard/TDC/issues/63) · [2](https://github.com/mims-harvard/TDC/issues/238) · [3](https://github.com/mims-harvard/TDC/issues/235)

### TorchANI (ANI-2x)

**library** · by Roitberg Group (University of Florida) · small ensembles params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2018 · maintained

- **What it does:** PyTorch library for ANI neural-network potentials on small organic molecules.
- **Good at:** Mature, simple energy and force predictions.
- **Weak at:** CUDA strongly recommended; untested on Apple MPS and AMD; narrower chemistry than newer potentials.
- **Research note (no link, unverified):** README lists one open issue and a migration guide for breaking changes.
- **Links:** [Repo](https://github.com/aiqm/torchani)
- **Popularity:** 568 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=23746166) · [2](https://github.com/aiqm/torchani/pull/284)

### TxGemma 27B predict/chat (Q4_K_M)

**neural-model** · by Google · 27B params · needs about 18 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Health AI Developer Foundations terms (Gemma-derived, gated) · released 2025-03 · active

- **What it does:** Gemma 2 27B fine-tuned on Therapeutics Data Commons tasks: toxicity, ADME, binding, clinical-trial outcomes from SMILES and sequences in text.
- **Good at:** Single-model alternative to many property predictors; chat variant explains reasoning; Q4_K_M 16.6 GB (bartowski).
- **Weak at:** Slow versus small dedicated GNNs; accuracy varies per task; gated licence.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/google/txgemma-27b-chat)
- **Popularity:** 64 Hugging Face likes · 1,046 recent downloads · licence on record: other

### TxGemma 2B and 9B (predict)

**neural-model** · by Google · 2.6B and 9.2B params · needs about 2 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Health AI Developer Foundations terms; gated · released 2025-03 · maintained

- **What it does:** Gemma 2 models fine-tuned on therapeutic data to predict properties such as toxicity and binding from SMILES, protein or text prompts.
- **Good at:** One small text-in, text-out model for many drug-discovery tasks.
- **Weak at:** Gated licence; the 2B model is a weaker predictor than the 9B; quantised builds are community-made.
- **Research note (no link, unverified):** The 2B model has tens of thousands of Hub downloads, the 9B very few.
- **Links:** [Hugging Face](https://huggingface.co/google/txgemma-2b-predict)
- **Popularity:** 61 Hugging Face likes · 27,906 recent downloads · licence on record: other

### UMA (Universal Model for Atoms) and fairchem

**neural-model** · by Meta FAIR Chemistry · UMA-S about 6.6M active / 290M total; UMA-M about 50M active / 1.4B total params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: gated on Hugging Face; fairchem code MIT but checkpoint licences vary by application area · released 2025 · active

- **What it does:** One family of interatomic potentials covering molecules, materials, catalysis, MOFs and molecular crystals through task heads.
- **Good at:** UMA-S is the fast general-purpose small model; one API across chemistries.
- **Weak at:** Gated access and mixed licences; default fast mode needs Ampere or newer NVIDIA GPUs; the UMA-M model is heavier.
- **What people say:** Recent changes add on-the-fly normalization and element references to training, NVIDIA GPU-accelerated neighbour lists, and datasets that load structures directly from ASE.
- **Links:** [Hugging Face](https://hf.co/facebook/UMA) · [Repo](https://github.com/facebookresearch/fairchem)
- **Discussion:** [1](https://github.com/facebookresearch/fairchem/pull/715) · [2](https://github.com/facebookresearch/fairchem/pull/1737) · [3](https://github.com/facebookresearch/fairchem/pull/492)
- **Popularity:** 2,378 GitHub stars
- **Discussions that name it:** [1](https://github.com/facebookresearch/fairchem/pull/150)

### Uni-Mol and Uni-Mol2

**neural-model** · by DP Technology · Uni-Mol2 from about 84M up to 1.1B (README also mentions 8.4M) params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2022 · active

- **What it does:** 3D molecular pretraining on hundreds of millions of conformations; unimol-tools wraps property prediction and embedding extraction.
- **Good at:** Uses 3D conformer information; one pip package for training property models.
- **Weak at:** README gives no hardware requirements; the largest Uni-Mol2 sizes exceed 16 GB fp32.
- **What people say:** Users report script errors when running the molecular property prediction pipeline, and warnings that fused kernels are not installed. A pad-handling fix for the pretraining and docking-pose code has been submitted, and a user asks for help getting the models running at all.
- **Links:** [Hugging Face](https://hf.co/dptech/Uni-Mol-Models) · [Repo](https://github.com/deepmodeling/Uni-Mol)
- **Discussion:** [1](https://github.com/deepmodeling/Uni-Mol/issues/301) · [2](https://github.com/deepmodeling/Uni-Mol/issues/184) · [3](https://github.com/deepmodeling/Uni-Mol/pull/211) · [4](https://github.com/deepmodeling/Uni-Mol/issues/289)
- **Popularity:** 1,184 GitHub stars · licence on record: MIT

### xtb (GFN-xTB semi-empirical)

**classical-method** · by Grimme group · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: LGPL-3.0 · released 2019-09 · active

- **What it does:** Fast semi-empirical quantum method that gives geometries, energies and charges for molecules of hundreds of atoms in seconds on a laptop.
- **Good at:** Cheap quantum-chemistry features for small-molecule ML and pre-optimisation of conformers.
- **Weak at:** Less accurate than DFT; large metal systems are hit-and-miss.
- **Research note (no link, unverified):** The usual middle step between RDKit conformers and full DFT in screening pipelines.
- **Links:** [Repo](https://github.com/grimme-lab/xtb)
- **Popularity:** 893 GitHub stars · licence on record: LGPL-3.0
- **Discussions that name it:** [1](https://github.com/grimme-lab/xtb/pull/1381) · [2](https://github.com/grimme-lab/xtb/issues/1315) · [3](https://github.com/grimme-lab/xtb/pull/1178) · [4](https://github.com/grimme-lab/xtb/pull/1374)

### ChemBERTa (DeepChem 5M to 100M, seyonec zinc-base)

**neural-model** · by DeepChem / Seyone Chithrananda · 5M, 10M, 77M, 100M params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: not stated on the Hub cards (check the repo) · released 2020 · stale

- **What it does:** RoBERTa models pre-trained on SMILES strings, used as frozen or fine-tuned feature extractors for property tasks.
- **Good at:** Tiny; runs anywhere; easy to try on a new dataset.
- **Weak at:** Weak tokenizer handling reported by users; no stated licence; older than newer chemical language models.
- **What people say:** Hub threads on the 77M model report a broken tokenizer twice and ask what the licence is, and one user says there was no readme or usage guide. Despite that it sits at millions of downloads.
- **Links:** [Hugging Face](https://hf.co/DeepChem/ChemBERTa-77M-MLM)
- **Discussion:** [1](https://huggingface.co/DeepChem/ChemBERTa-77M-MLM/discussions/3) · [2](https://huggingface.co/DeepChem/ChemBERTa-77M-MLM/discussions/5) · [3](https://huggingface.co/DeepChem/ChemBERTa-77M-MLM/discussions/6)

### MolT5 (base, small)

**neural-model** · by Edwards et al. (UIUC) · 60M small / 220M base params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2022-04 · stale

- **What it does:** T5 models that translate between SMILES and plain-language captions in both directions.
- **Good at:** Caption a molecule or generate one from a text description.
- **Weak at:** Not a numeric property predictor; older.
- **Research note (no link, unverified):** The base model has about 100K downloads.
- **Links:** [Hugging Face](https://hf.co/laituan245/molt5-base) · [Paper](https://arxiv.org/abs/2204.11817)

## Where to watch

- chemprop and DeepChem discussions on GitHub
- IBM Research FM4M on Hugging Face
- ACEsuit/mace and facebookresearch/fairchem releases
- Therapeutics Data Commons
- r/cheminformatics and r/comp_chem
- OpenMol and Open Catalyst datasets
