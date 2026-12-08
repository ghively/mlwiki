# Retrosynthesis and reaction prediction

*Family: [Science, bio & medical](README.md) · 13 entries · maturity: moving-fast · researched 2026-12-02*

Suggests how to make a target molecule from purchasable starting materials, and predicts the products or atom mapping of reactions.

**Uses:** Route planning for a target compound; Scoring synthetic accessibility; Mapping atoms in reaction records; Forward product prediction

## State of play

AiZynthFinder is the dependable open planner and runs on a CPU. Syntheseus provides a common framework for comparing single-step models, while ASKCOS has been archived in its older form. Template-free transformer models exist but are often a research baseline. Commercial services such as IBM RXN are cloud-only and excluded here. The open problems are route realism, stock handling and condition prediction.

## What's still missing

Few well-maintained open template-free retrosynthesis models; no Reddit or HN threads read.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AiZynthFinder](#aizynthfinder) | tool-app | 2 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [DRFP](#drfp) | classical-method | 1 GB | ≤16 GB | cpu | MIT | maintained |
| [LocalRetro](#localretro) | neural-model | 3 GB | ≤16 GB | cpu, nvidia | see repo (not SPDX-detected) | maintained |
| [Open Reaction Database schema (ord-schema)](#open-reaction-database-schema-ord-schema) | library | 1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [RXNMapper](#rxnmapper) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [Syntheseus](#syntheseus) | library | 2 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [ASKCOS (legacy v0 and v1)](#askcos-legacy-v0-and-v1) | tool-app | 8 GB | ≤16 GB | cpu, nvidia | see repo (not SPDX-detected) | superseded |
| [Chemformer](#chemformer) | neural-model | 4 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |
| [Molecular Transformer](#molecular-transformer) | neural-model | 4 GB | ≤16 GB | cpu, nvidia | see repo (not SPDX-detected) | stale |
| [RAscore](#rascore) | neural-model | 1 GB | ≤16 GB | cpu | MIT | stale |
| [RDChiral](#rdchiral) | library | 1 GB | ≤16 GB | cpu | MIT | stale |
| [SCScore](#scscore) | neural-model | 1 GB | ≤16 GB | cpu | MIT | stale |
| [SYBA](#syba) | classical-method | 1 GB | ≤16 GB | cpu | GPL-3.0 | stale |

## Entries

### AiZynthFinder

**tool-app** · by AstraZeneca (MolecularAI) · small template policy networks params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2020 · active

- **What it does:** Monte-Carlo tree search retrosynthesis planner using neural template policies and a stock list.
- **Good at:** Runs on a laptop; open and scriptable
- **Weak at:** Template based, limited novelty; users ask why MCTS results look unexpected
- **What people say:** Tracker threads concern MCTS returning unexpected results, template application errors and Jupyter interface issues.
- **Links:** [Repo](https://github.com/MolecularAI/aizynthfinder)
- **Discussion:** [1](https://github.com/MolecularAI/aizynthfinder/issues/110) · [2](https://github.com/MolecularAI/aizynthfinder/issues/42)
- **Popularity:** 927 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “AiZynthFinder is a tool for retrosynthetic planning.” “The default algorithm is based on a Monte Carlo tree search that recursively breaks down a molecule to purchasable precursors.” “The tree search is guided by a policy that suggests possible precursors by utilizing a neural network trained on a library of known reaction templates.” [source](https://github.com/MolecularAI/aizynthfinder)
- **Discussions that name it:** [1](https://github.com/MolecularAI/aizynthfinder/pull/16) · [2](https://github.com/MolecularAI/aizynthfinder/issues/128) · [3](https://github.com/MolecularAI/aizynthfinder/issues/38)

### DRFP

**classical-method** · by Reymond group · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2022 · maintained

- **What it does:** Reaction fingerprints for similarity and yield tasks.
- **Good at:** Cheap reaction featurisation
- **Weak at:** Fingerprints only
- **Research note (no link, unverified):** Easy to use.
- **Links:** [Repo](https://github.com/reymond-group/drfp)
- **Popularity:** 85 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “An NLP-inspired chemical reaction fingerprint based on basic set arithmetic.” “The *DRFP* algorithm takes a reaction SMILES as an input and creates a binary fingerprint based on the symmetric difference of two sets containing the circular molecular n-grams generated from the molecules listed left and right from the reaction arrow, respectively, without the need for distinguishing between reactants and reagents.” [source](https://github.com/reymond-group/drfp)
- **Discussions that name it:** [1](https://github.com/reymond-group/drfp/pull/2) · [2](https://github.com/reymond-group/drfp/issues/4) · [3](https://github.com/reymond-group/drfp/issues/10) · [4](https://github.com/reymond-group/drfp/pull/8)

### LocalRetro

**neural-model** · by KAIST · small params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia · licence: see repo (not SPDX-detected) · released 2021 · maintained

- **What it does:** Local reaction-site template-based single-step retrosynthesis.
- **Good at:** Template-guided single step
- **Weak at:** Template limited
- **What people say:** A non-chemist user asked for step-by-step guidance on extracting reaction templates and running retrosynthesis from reaction SMILES from scratch.
- **Links:** [Repo](https://github.com/kaist-amsg/LocalRetro)
- **Discussion:** [1](https://github.com/kaist-amsg/LocalRetro/issues/14)
- **Popularity:** 123 GitHub stars
- **Discussions that name it:** [1](https://github.com/kaist-amsg/LocalRetro/issues/19) · [2](https://github.com/kaist-amsg/LocalRetro/issues/15) · [3](https://github.com/kaist-amsg/LocalRetro/issues/17) · [4](https://github.com/kaist-amsg/LocalRetro/issues/8)

### Open Reaction Database schema (ord-schema)

**library** · by ORD community · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2020 · active

- **What it does:** Standard format and tooling for open reaction records.
- **Good at:** Data standardisation
- **Weak at:** Data format only
- **Research note (no link, unverified):** Active.
- **Links:** [Repo](https://github.com/open-reaction-database/ord-schema)
- **Popularity:** 117 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/open-reaction-database/ord-schema/pull/496) · [2](https://github.com/open-reaction-database/ord-schema/pull/242) · [3](https://github.com/open-reaction-database/ord-schema/pull/982)

### RXNMapper

**neural-model** · by IBM Research · small params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2021 · maintained

- **What it does:** Atom-mapping reactions using attention from a transformer.
- **Good at:** Accurate unsupervised atom mapping
- **Weak at:** Only mapping
- **What people say:** A GitHub report describes a pip install failure for rxnmapper under Python 3.11 in a fresh conda environment.
- **Links:** [Repo](https://github.com/rxn4chemistry/rxnmapper)
- **Discussion:** [1](https://github.com/rxn4chemistry/rxnmapper/issues/37)
- **Popularity:** 389 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/rxn4chemistry/rxnmapper/issues/75) · [2](https://github.com/rxn4chemistry/rxnmapper/issues/56) · [3](https://github.com/rxn4chemistry/rxnmapper/pull/17) · [4](https://github.com/rxn4chemistry/rxnmapper/issues/10)

### Syntheseus

**library** · by Microsoft Research · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023 · active

- **What it does:** Framework for benchmarking and running single-step and multi-step retrosynthesis models.
- **Good at:** Fair comparison of models
- **Weak at:** Framework not a model
- **Research note (no link, unverified):** Updated in 2026.
- **Links:** [Repo](https://github.com/microsoft/syntheseus)
- **Popularity:** 219 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Syntheseus is a package for end-to-end retrosynthetic planning.” [source](https://github.com/microsoft/syntheseus)
- **Discussions that name it:** [1](https://github.com/microsoft/syntheseus/pull/82) · [2](https://github.com/microsoft/syntheseus/pull/172)

### ASKCOS (legacy v0 and v1)

**tool-app** · by MIT Coley and Jensen groups · needs about 8 GB of memory (estimate) · runs on cpu, nvidia · licence: see repo (not SPDX-detected) · released 2018 · superseded

- **What it does:** Open suite for retrosynthesis, forward prediction and condition recommendation.
- **Good at:** Complete open pipeline
- **Weak at:** Older versions are archived
- **Research note (no link, unverified):** Both legacy repos are archived.
- **Links:** [Repo](https://github.com/ASKCOS/ASKCOS-legacy-v0)
- **Popularity:** 279 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=30339909) · [2](https://github.com/ASKCOS/ASKCOS-legacy-v0/issues/42) · [3](https://github.com/ASKCOS/ASKCOS-legacy-v0/issues/30) · [4](https://github.com/ASKCOS/ASKCOS-legacy-v0/issues/43)

### Chemformer

**neural-model** · by AstraZeneca (MolecularAI) · ~45M to 230M params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2022 · stale

- **What it does:** BART-style SMILES transformer for synthesis prediction and molecular tasks.
- **Good at:** Pretrained base for fine-tuning
- **Weak at:** Repository archived
- **Research note (no link, unverified):** Archive flag is set on the repo.
- **Links:** [Repo](https://github.com/MolecularAI/Chemformer)
- **Popularity:** 292 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The Chemformer project aimed to pre-train a BART transformer language model on molecular SMILES strings by optimising a de-noising objective.” [source](https://github.com/MolecularAI/Chemformer)
- **When to use it, from the project's page** (picked by a model, not rewritten): “The pre-trained model was tested on downstream tasks such as reaction prediction, retrosynthetic prediction, molecular optimisation and molecular property prediction in our original manuscript .” [source](https://github.com/MolecularAI/Chemformer)
- **Discussions that name it:** [1](https://github.com/MolecularAI/Chemformer/issues/13) · [2](https://github.com/MolecularAI/Chemformer/issues/11) · [3](https://github.com/MolecularAI/Chemformer/issues/19) · [4](https://github.com/MolecularAI/Chemformer/issues/10) · [5](https://github.com/MolecularAI/Chemformer/issues/40)

### Molecular Transformer

**neural-model** · by Schwaller et al. · not stated params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: see repo (not SPDX-detected) · released 2018 · stale

- **What it does:** Seq2seq transformer for forward reaction prediction on SMILES.
- **Good at:** Forward prediction baseline
- **Weak at:** No updates since 2022
- **Research note (no link, unverified):** A reference baseline.
- **Links:** [Repo](https://github.com/pschwllr/MolecularTransformer)
- **Popularity:** 431 GitHub stars
- **Discussions that name it:** [1](https://github.com/pschwllr/MolecularTransformer/issues/8) · [2](https://github.com/pschwllr/MolecularTransformer/issues/5) · [3](https://github.com/pschwllr/MolecularTransformer/issues/2) · [4](https://github.com/pschwllr/MolecularTransformer/issues/13) · [5](https://github.com/pschwllr/MolecularTransformer/issues/12)

### RAscore

**neural-model** · by Reymond group · small params · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2020 · stale

- **What it does:** Predicts whether AiZynthFinder will find a route.
- **Good at:** Fast triage before full planning
- **Weak at:** Tied to AiZynthFinder
- **Research note (no link, unverified):** Used as a retrosynthetic accessibility filter.
- **Links:** [Repo](https://github.com/reymond-group/RAscore)
- **Popularity:** 101 GitHub stars · licence on record: MIT
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The tool has been trained on 200,000 compounds from ChEMBL and so is limited to compounds within similar regions of chemical space.” “The models may not generalise well in regions of chemical space that deviate from the training domains (ChEMBL and GDB subsets in this case), this is a problem inherent to ML based classifiers.” “The models have not been tested for the use case of molecular generation.” [source](https://github.com/reymond-group/RAscore)

### RDChiral

**library** · by Coley lab · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2019 · stale

- **What it does:** Wraps RDKit reaction SMARTS to apply templates with correct stereochemistry.
- **Good at:** Template application with stereochemistry
- **Weak at:** Not updated since 2023
- **Research note (no link, unverified):** A standard building block.
- **Links:** [Repo](https://github.com/connorcoley/rdchiral)
- **Popularity:** 194 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/connorcoley/rdchiral/issues/42) · [2](https://github.com/connorcoley/rdchiral/issues/49) · [3](https://github.com/connorcoley/rdchiral/pull/40) · [4](https://github.com/connorcoley/rdchiral/issues/39)

### SCScore

**neural-model** · by Coley lab · small params · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2018 · stale

- **What it does:** Learned synthetic complexity score.
- **Good at:** Quick synthesis complexity estimate
- **Weak at:** Old
- **Research note (no link, unverified):** Widely cited.
- **Links:** [Repo](https://github.com/connorcoley/scscore)
- **Popularity:** 128 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “The SCScore model assigns a synthetic complexity score between 1 and 5 to a molecule.” [source](https://github.com/connorcoley/scscore)

### SYBA

**classical-method** · by UCT Prague · needs about 1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2020 · stale

- **What it does:** Bayesian fragment-based synthetic accessibility classifier.
- **Good at:** Fast CPU triage
- **Weak at:** GPL, old
- **Research note (no link, unverified):** Reference score.
- **Links:** [Repo](https://github.com/lich-uct/syba)
- **Popularity:** 49 GitHub stars · licence on record: GPL-3.0

## Where to watch

- github.com/MolecularAI
- github.com/microsoft/syntheseus
- r/comp_chem
- r/chemistry
