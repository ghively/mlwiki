# Molecular docking and virtual screening

*Family: [Science, bio & medical](README.md) · 13 entries · maturity: mature · researched 2026-12-02*

Predicts how a small molecule binds a protein pocket and ranks many molecules by likely affinity.

**Uses:** Screening a ligand library against a target; Pose prediction for a known ligand; Pocket finding; Validating poses for chemical plausibility

## State of play

AutoDock Vina remains the free standard; GNINA adds CNN rescoring on top of it, and GPU ports (Uni-Dock, Vina-GPU, AutoDock-GPU) make million-molecule screens feasible. DiffDock brought a generative approach but installation is a frequent complaint. Co-folding models such as Boltz-2 now give an alternative pose-plus-affinity route. Preparing inputs well (Meeko, RDKit, protonation) and checking poses (PoseBusters) matter as much as the docking engine.

## What's still missing

Independent checks suggest ML docking poses often need physical filtering; no Reddit or HN threads read for this pass.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AutoDock Vina](#autodock-vina) | classical-method | 1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [AutoDock-GPU](#autodock-gpu) | classical-method | 2 GB | ≤16 GB | nvidia, amd | GPL-2.0 | maintained |
| [DiffDock / DiffDock-L](#diffdock--diffdock-l) | neural-model | 8 GB | ≤16 GB | nvidia | MIT | maintained |
| [fpocket](#fpocket) | classical-method | 1 GB | ≤16 GB | cpu | MIT | maintained |
| [GNINA](#gnina) | tool-app | 4 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [Meeko](#meeko) | library | 1 GB | ≤16 GB | cpu | LGPL-2.1 | active |
| [P2Rank](#p2rank) | classical-method | 2 GB | ≤16 GB | cpu | MIT | active |
| [PoseBusters](#posebusters) | library | 1 GB | ≤16 GB | cpu | MIT | active |
| [Uni-Dock](#uni-dock) | tool-app | 4 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [EquiBind](#equibind) | neural-model | 4 GB | ≤16 GB | cpu, nvidia | MIT | superseded |
| [RxDock](#rxdock) | classical-method | 1 GB | ≤16 GB | cpu | LGPL (see repo) | stale |
| [smina](#smina) | tool-app | 1 GB | ≤16 GB | cpu | Apache-2.0 | stale |
| [Vina-GPU 2.1](#vina-gpu-21) | tool-app | 4 GB | ≤16 GB | nvidia | Apache-2.0 | stale |

## Entries

### AutoDock Vina

**classical-method** · by Scripps / Forli lab · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2010 · active

- **What it does:** Fast empirical-scoring docking program with Python bindings.
- **Good at:** Default free docking; easy and scriptable
- **Weak at:** Scoring is crude; known to fail on some targets
- **What people say:** Tracker threads ask about full-precision affinity maps and ligand-outside-grid-box errors.
- **Links:** [Repo](https://github.com/forlilab/AutoDock-Vina)
- **Discussion:** [1](https://github.com/forlilab/AutoDock-Vina/issues/112)
- **Popularity:** 1,110 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “It is a turnkey computational docking program that is based on a simple scoring function and rapid gradient-optimization conformational search.” [source](https://github.com/forlilab/AutoDock-Vina)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41507679) · [2](https://news.ycombinator.com/item?id=40302340)

### AutoDock-GPU

**classical-method** · by Forli lab · needs about 2 GB of memory (estimate) · runs on nvidia, amd · licence: GPL-2.0 · released 2019 · maintained

- **What it does:** OpenCL and CUDA port of AutoDock4 with Lamarckian genetic search.
- **Good at:** Large-scale GPU screening with AD4 scoring
- **Weak at:** AD4 scoring only
- **Research note (no link, unverified):** Updated in 2026.
- **Links:** [Repo](https://github.com/ccsb-scripps/AutoDock-GPU)
- **Popularity:** 614 GitHub stars · licence on record: GPL-2.0
- **Discussions that name it:** [1](https://github.com/forlilab/AutoDock-GPU/issues/103) · [2](https://github.com/forlilab/AutoDock-GPU/pull/252) · [3](https://github.com/forlilab/AutoDock-GPU/pull/82)

### DiffDock / DiffDock-L

**neural-model** · by Corso, Jing, Barzilay (MIT) · not stated params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2022 · maintained

- **What it does:** Diffusion model that generates ligand poses blind, without a defined pocket.
- **Good at:** Blind docking and unknown pockets
- **Weak at:** Installation errors, pose quality questioned by independent checks
- **What people say:** The issue tracker leads with installation errors and OpenFold or CUDA failures.
- **Links:** [Repo](https://github.com/gcorso/DiffDock)
- **Discussion:** [1](https://github.com/gcorso/DiffDock/issues/44) · [2](https://github.com/gcorso/DiffDock/issues/228)
- **Popularity:** 1,618 GitHub stars · licence on record: MIT
- **When not to use it, from the project's page** (picked by a model, not rewritten): “While the program might not throw and error when fed with a large biomolecules as input, the model has only been designed, trained and tested for small molecule docking to proteins.” “Therefore, DiffDock is only likely to be able to deal with small peptides and nucleic acids as ligands, we do not recommend using DiffDock for the interactions of larger biomolecules.” [source](https://github.com/gcorso/DiffDock)
- **Discussions that name it:** [1](https://github.com/gcorso/DiffDock/issues/203) · [2](https://github.com/gcorso/DiffDock/issues/138) · [3](https://github.com/gcorso/DiffDock/issues/171)

### fpocket

**classical-method** · by Discngine · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2009 · maintained

- **What it does:** Geometry-based pocket detection.
- **Good at:** Fast pocket finding
- **Weak at:** Geometry only
- **Research note (no link, unverified):** Common first step.
- **Links:** [Repo](https://github.com/Discngine/fpocket)
- **Popularity:** 522 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “The fpocket suite of programs is a very fast open source protein pocket detection algorithm based on Voronoi tessellation.” [source](https://github.com/Discngine/fpocket)
- **Discussions that name it:** [1](https://github.com/Discngine/fpocket/issues/9) · [2](https://github.com/Discngine/fpocket/issues/107) · [3](https://github.com/Discngine/fpocket/issues/106) · [4](https://github.com/Discngine/fpocket/issues/92) · [5](https://github.com/Discngine/fpocket/issues/75)

### GNINA

**tool-app** · by Koes lab (Pittsburgh) · CNN scoring ensemble params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2017 · active

- **What it does:** Vina-derived docking with convolutional neural network scoring and pose ranking.
- **Good at:** Better pose ranking than plain Vina on many sets
- **Weak at:** CPU use is slow; dependency build issues were reported
- **What people say:** A top issue thread is about RDKit and libmolgrid dependencies for building.
- **Links:** [Repo](https://github.com/gnina/gnina)
- **Discussion:** [1](https://github.com/gnina/gnina/issues/183)
- **Popularity:** 1,039 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43646514) · [2](https://github.com/gnina/gnina/issues/330)

### Meeko

**library** · by Forli lab · needs about 1 GB of memory (estimate) · runs on cpu · licence: LGPL-2.1 · released 2021 · active

- **What it does:** Prepares ligands and receptors for Vina and AutoDock from RDKit molecules.
- **Good at:** Clean ligand preparation
- **Weak at:** Preparation only
- **Research note (no link, unverified):** Frequently updated.
- **Links:** [Repo](https://github.com/forlilab/Meeko)
- **Popularity:** 396 GitHub stars · licence on record: LGPL-2.1
- **Discussions that name it:** [1](https://github.com/forlilab/Meeko/issues/295)

### P2Rank

**classical-method** · by Krivak and Hoksza · needs about 2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2018 · active

- **What it does:** Random-forest ligand-binding-site predictor.
- **Good at:** Binding-site prediction on CPU
- **Weak at:** Java; limited to site prediction
- **Research note (no link, unverified):** Current repo.
- **Links:** [Repo](https://github.com/rdk/p2rank)
- **Popularity:** 483 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “P2Rank is a stand-alone command-line program for fast and accurate prediction of ligand-binding sites from protein structures.” “P2Rank makes predictions by scoring and clustering points on the protein's solvent accessible surface.” [source](https://github.com/rdk/p2rank)
- **Discussions that name it:** [1](https://github.com/rdk/p2rank/issues/56) · [2](https://github.com/rdk/p2rank/issues/72)

### PoseBusters

**library** · by Oxford Protein Informatics · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2023 · active

- **What it does:** Checks predicted ligand poses for physical and chemical validity.
- **Good at:** Catching impossible poses from ML docking
- **Weak at:** Check only
- **Research note (no link, unverified):** Used as a sanity filter on ML-docking output.
- **Links:** [Repo](https://github.com/maabuu/posebusters)
- **Popularity:** 425 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40300061) · [2](https://github.com/maabuu/posebusters/issues/58) · [3](https://github.com/maabuu/posebusters/pull/54) · [4](https://github.com/maabuu/posebusters/issues/101)

### Uni-Dock

**tool-app** · by DP Technology · needs about 4 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2023 · maintained

- **What it does:** GPU docking program able to screen tens of millions of ligands.
- **Good at:** Throughput on one GPU
- **Weak at:** Vina-like scoring
- **Research note (no link, unverified):** Updated in 2026.
- **Links:** [Repo](https://github.com/dptech-corp/Uni-Dock)
- **Popularity:** 320 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Uni-Dock is a GPU-accelerated molecular docking program developed by DP Technology.” [source](https://github.com/dptech-corp/Uni-Dock)
- **Discussions that name it:** [1](https://github.com/dptech-corp/Uni-Dock/issues/13) · [2](https://github.com/dptech-corp/Uni-Dock/issues/42) · [3](https://github.com/dptech-corp/Uni-Dock/issues/5) · [4](https://github.com/dptech-corp/Uni-Dock/issues/12) · [5](https://github.com/dptech-corp/Uni-Dock/issues/69)

### EquiBind

**neural-model** · by Stark et al. · not stated params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022 · superseded

- **What it does:** One-shot SE(3)-equivariant docking.
- **Good at:** Very fast
- **Weak at:** Poses poorer than later methods
- **Research note (no link, unverified):** Historic baseline.
- **Links:** [Repo](https://github.com/HannesStark/EquiBind)
- **Popularity:** 557 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/HannesStark/EquiBind/issues/6) · [2](https://github.com/HannesStark/EquiBind/issues/36) · [3](https://github.com/HannesStark/EquiBind/issues/23)

### RxDock

**classical-method** · by community · needs about 1 GB of memory (estimate) · runs on cpu · licence: LGPL (see repo) · released 2020 · stale

- **What it does:** Fork of rDock for proteins and nucleic acids.
- **Good at:** Protein-RNA docking
- **Weak at:** No activity since 2022
- **Research note (no link, unverified):** Rarely updated.
- **Links:** [Repo](https://github.com/RxDock/RxDock)
- **Popularity:** 78 GitHub stars

### smina

**tool-app** · by Koes lab · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2013 · stale

- **What it does:** Vina fork with custom scoring and minimisation.
- **Good at:** Customisable scoring
- **Weak at:** Superseded by GNINA
- **Research note (no link, unverified):** Last update 2018.
- **Links:** [Repo](https://github.com/mwojcikowski/smina)
- **Popularity:** 152 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=10396028)

### Vina-GPU 2.1

**tool-app** · by NJUPT · needs about 4 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2023 · stale

- **What it does:** GPU accelerated Vina family.
- **Good at:** Speed
- **Weak at:** Last push 2024
- **Research note (no link, unverified):** Used in large-scale screening papers.
- **Links:** [Repo](https://github.com/DeltaGroupNJUPT/Vina-GPU-2.1)
- **Popularity:** 177 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/DeltaGroupNJUPT/Vina-GPU-2.1/issues/27) · [2](https://github.com/DeltaGroupNJUPT/Vina-GPU-2.1/issues/24) · [3](https://github.com/DeltaGroupNJUPT/Vina-GPU-2.1/issues/23) · [4](https://github.com/DeltaGroupNJUPT/Vina-GPU-2.1/issues/3) · [5](https://github.com/DeltaGroupNJUPT/Vina-GPU-2.1/issues/34)

## Where to watch

- github.com/forlilab
- github.com/gnina
- r/comp_chem
- r/bioinformatics
