# Protein structure and complex prediction

*Family: [Science, bio & medical](README.md) · 15 entries · maturity: moving-fast · researched 2026-12-10*

Predicts the 3D shape of proteins, and in newer models of whole complexes with DNA, RNA, ligands and ions, from sequence.

**Uses:** Checking a designed protein folds as intended; Modelling a protein-ligand or protein-protein complex before an experiment; Getting a quick structure for a sequence with no experimental model; Antibody and nanobody modelling

## State of play

Open AlphaFold3-style co-folding models now exist in several flavours (Boltz-1/2, Chai-1, Protenix, OpenFold3, RF3), and most are permissively licensed. Boltz-2 is the one people reach for locally because it is MIT licensed, runs on a single consumer GPU for modest-sized complexes and adds a binding-affinity head. ESMFold (no MSA, fast) has just been followed by the much larger ESMFold2 from Biohub, which needs a 16 GB-class GPU in bf16. AlphaFold2/ColabFold remain the stable workhorse for single chains. The open problems are conformational change, disordered regions, and honest confidence scores for ligand poses.

## What's still missing

Ligand pose confidence is still weak in every open co-folding model, and none of the strongest ones fit under 16 GB for large complexes. Community notes come from issue trackers and vendor docs.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AlphaFold 2](#alphafold-2) | neural-model | ? | ? | nvidia | Apache-2.0 code; weights CC-BY-4.0 | maintained |
| [AlphaFold 3](#alphafold-3) | neural-model | ? | ? | nvidia | code CC-BY-NC-SA; weights on request, non-commercial only (gated) | maintained |
| [BioEmu-2](#bioemu-2) | neural-model | 1.2 GB | ≤16 GB | nvidia, apple, cpu | MIT | active |
| [Boltz-2](#boltz-2) | neural-model | 8 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [Chai-1](#chai-1) | neural-model | 1.4 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [ColabFold](#colabfold) | tool-app | 8 GB | ≤16 GB | nvidia | MIT | maintained |
| [ESMFold2 / ESMFold2-Fast](#esmfold2--esmfold2-fast) | neural-model | 14 GB | ≤16 GB | nvidia | MIT (weights on HF) | active |
| [Foldseek](#foldseek) | classical-method | 4 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [ImmuneBuilder (ABodyBuilder2, NanoBodyBuilder2, TCRBuilder2)](#immunebuilder-abodybuilder2-nanobodybuilder2-tcrbuilder2) | neural-model | 4 GB | ≤16 GB | cpu, nvidia | BSD-3-Clause | active |
| [MMseqs2](#mmseqs2) | classical-method | 4 GB | ≤16 GB | cpu | MIT | active |
| [OpenFold3](#openfold3) | neural-model | 14.5 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [Protenix](#protenix) | neural-model | ? | ? | nvidia | Apache-2.0 | maintained |
| [RoseTTAFold3 (RF3, in Foundry)](#rosettafold3-rf3-in-foundry) | neural-model | ? | ? | nvidia | see repo (not SPDX-detected) | active |
| [Boltz-1](#boltz-1) | neural-model | 8 GB | ≤16 GB | cpu, nvidia | MIT | superseded |
| [ESMFold (v1)](#esmfold-v1) | neural-model | 8 GB | ≤16 GB | cpu, nvidia | MIT | superseded |

## Entries

### AlphaFold 2

**neural-model** · by Google DeepMind · ~93M per model params · memory need unknown · runs on nvidia · licence: Apache-2.0 code; weights CC-BY-4.0 · released 2021 · maintained

- **What it does:** The model that made protein structure prediction routine; takes a sequence plus MSA and templates.
- **Good at:** Accurate monomers and multimers, huge ecosystem
- **Weak at:** Full local install needs very large sequence databases; no ligands
- **Research note (no link, unverified):** Still the accuracy yardstick for single chains and the base of tools like BindCraft.
- **Links:** [Repo](https://github.com/google-deepmind/alphafold)
- **Popularity:** 14,963 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50444107) · [2](https://news.ycombinator.com/item?id=49107081) · [3](https://github.com/google-deepmind/alphafold/issues/597)

### AlphaFold 3

**neural-model** · by Google DeepMind · not stated params · memory need unknown · runs on nvidia · licence: code CC-BY-NC-SA; weights on request, non-commercial only (gated) · released 2024 · maintained

- **What it does:** Diffusion-based co-folding of proteins, nucleic acids, ligands and ions; weights are given out on request for academic use.
- **Good at:** Best-known complex prediction quality for academic users
- **Weak at:** Gated, non-commercial, and memory-hungry for large inputs
- **Research note (no link, unverified):** The licence limits are the main reason open Boltz, Chai, Protenix and OpenFold3 projects exist.
- **Links:** [Repo](https://github.com/google-deepmind/alphafold3)
- **Popularity:** 8,830 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/google-deepmind/alphafold3/issues/59) · [2](https://github.com/google-deepmind/alphafold3/issues/341) · [3](https://news.ycombinator.com/item?id=49107081)

### BioEmu-2

**neural-model** · by Microsoft Research · about 500M params · needs about 1.2 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT · released 2026-10 · active

- **What it does:** Generates ensembles of plausible all-atom 3D structures for biomolecules from their sequence or composition, covering multi-chain complexes, ligands and nucleic acids. It is the second version of the BioEmu line, which is already listed in this catalog.
- **Good at:** Sampling several conformations instead of a single structure, and optional distance-based guidance.
- **Weak at:** Not intended for binding affinity or free-energy values, or for de novo small-molecule design. The checkpoint is labelled preview.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/bioemu2) · [Repo](https://github.com/microsoft/bioemu2) · [Home](https://huggingface.co/microsoft/bioemu2)

### Boltz-2

**neural-model** · by MIT / Recursion · not stated params · needs about 8 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2025-06 · active

- **What it does:** Open AlphaFold3-class co-folding model for proteins, nucleic acids and small molecules that also predicts a binding-affinity value for ligands.
- **Good at:** Complexes with ligands, quick local runs, batch screening of a few ligands against one protein, permissive licence
- **Weak at:** Large complexes need a lot of VRAM, CPU-only runs are very slow, affinity head is a screening aid not a replacement for experiment
- **What people say:** A UCSF ChimeraX workshop page reports a 400-residue complex finishing in about 2 minutes on an RTX 3070 versus about 10 minutes on CPU. The issue tracker shows users asking how protein length maps to GPU memory and hitting Triton install problems.
- **Links:** [Hugging Face](https://huggingface.co/boltz-community/boltz-2) · [Repo](https://github.com/jwohlwend/boltz)
- **Family** (as declared on Hugging Face): others here built on it: [BoltzGen](../science-bio-medical/protein-and-biomolecular-design.md#boltzgen)
- **Discussion:** [1](https://www.rbvi.ucsf.edu/chimerax/data/pncc-workshop-sep2025/pncc_boltz.html) · [2](https://github.com/jwohlwend/boltz/issues/17) · [3](https://github.com/jwohlwend/boltz/issues/433)
- **Popularity:** 4,357 GitHub stars · 19 Hugging Face likes · licence on record: mit
- **Discussions that name it:** [1](https://github.com/jwohlwend/boltz/issues/4) · [2](https://github.com/jwohlwend/boltz/issues/570) · [3](https://github.com/jwohlwend/boltz/issues/334)

### Chai-1

**neural-model** · by Chai Discovery · not stated params · needs about 1.4 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-09 · maintained

- **What it does:** Multimodal structure predictor for proteins, nucleic acids and ligands that can run with or without MSAs and accepts restraints.
- **Good at:** Complex prediction with optional restraints, runs single-sequence
- **Weak at:** Large inputs need more than 16 GB; later models from the company are not open
- **What people say:** Seen in ChimeraX documentation as an open-inference alternative to AlphaFold3, whose terms are non-commercial.
- **Links:** [Hugging Face](https://huggingface.co/chaidiscovery/chai-1) · [Repo](https://github.com/chaidiscovery/chai-lab)
- **Discussion:** [1](https://www.rbvi.ucsf.edu/trac/ChimeraX/ticket/16690)
- **Popularity:** 2,021 GitHub stars · 26 Hugging Face likes · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Chai-1 enables unified prediction of proteins, small molecules, DNA, RNA, glycosylations, and more.” [source](https://huggingface.co/chaidiscovery/chai-1)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41508197) · [2](https://news.ycombinator.com/item?id=41507728) · [3](https://news.ycombinator.com/item?id=41507689) · [4](https://github.com/chaidiscovery/chai-lab/issues/19) · [5](https://github.com/chaidiscovery/chai-lab/issues/101)

### ColabFold

**tool-app** · by Steinegger lab / community · n/a (wraps AlphaFold2) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2021 · maintained

- **What it does:** Fast AlphaFold2 front end using MMseqs2 for MSAs so you do not need terabytes of local databases.
- **Good at:** Single-chain and multimer prediction with minimal setup, runs on a free Colab T4
- **Weak at:** Not for ligands; long multimers hit GPU memory
- **Research note (no link, unverified):** Remains the usual starting point for anyone who just wants an AF2 structure without maintaining the full install.
- **Links:** [Repo](https://github.com/sokrypton/ColabFold)
- **Popularity:** 3,009 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40301896) · [2](https://github.com/sokrypton/ColabFold/issues/339) · [3](https://github.com/sokrypton/ColabFold/issues/691)

### ESMFold2 / ESMFold2-Fast

**neural-model** · by Biohub (ex-EvolutionaryScale team) · 6.5B params · needs about 14 GB of memory (estimate) · runs on nvidia · licence: MIT (weights on HF) · released 2026-05 · active

- **What it does:** Large successor to ESMFold that predicts structures from sequence with an optional MSA, released with a 'Fast' inference-optimised variant.
- **Good at:** MSA-free prediction at scale, fast screening of many sequences, permissive weights
- **Weak at:** 6.5B parameters leave little room on a 16 GB card for long sequences; users report over-confident scores in disordered regions
- **What people say:** Coverage describes it as open with no commercial restrictions and in the same accuracy class as AlphaFold3 per the maker's own tests. A GitHub issue notes unusually high pLDDT in disordered regions.
- **Links:** [Hugging Face](https://huggingface.co/biohub/ESMFold2) · [Repo](https://github.com/biohub/esm)
- **Discussion:** [1](https://github.com/biohub/esm/issues/326) · [2](https://rosettacommons.org/2026/06/09/biohub-releases-open-source-models-that-utilize-evolution-to-design-disease-target-binders/)
- **Popularity:** 3,040 GitHub stars · 70 Hugging Face likes · 201,829 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “The model predicts high-resolution, all-atom 3D protein structures directly from amino acid sequences, with optional multiple sequence alignment (MSA) input for enhanced accuracy on challenging targets.” [source](https://huggingface.co/biohub/ESMFold2)

### Foldseek

**classical-method** · by Steinegger lab · needs about 4 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2022 · active

- **What it does:** Structure-aware search that aligns a 3D model against huge predicted-structure databases in seconds.
- **Good at:** Finding structural homologues of predicted or experimental models
- **Weak at:** Needs a structure as input; GPL licence limits embedding in closed code
- **Research note (no link, unverified):** Used together with predicted-structure databases to annotate novel proteins.
- **Links:** [Repo](https://github.com/steineggerlab/foldseek)
- **Popularity:** 1,336 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Foldseek enables fast and sensitive comparisons of large protein structure sets, supporting monomer and multimer searches, as well as clustering.” [source](https://github.com/steineggerlab/foldseek)
- **Discussions that name it:** [1](https://github.com/steineggerlab/foldseek/issues/285) · [2](https://github.com/steineggerlab/foldseek/issues/270) · [3](https://github.com/steineggerlab/foldseek/issues/155)

### ImmuneBuilder (ABodyBuilder2, NanoBodyBuilder2, TCRBuilder2)

**neural-model** · by Oxford Protein Informatics Group · small params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-3-Clause · released 2023 · active

- **What it does:** Specialist models for antibody, nanobody and T-cell-receptor structures that run in seconds on CPU.
- **Good at:** Fast antibody and nanobody modelling with pip install
- **Weak at:** Only immune receptors; CDR H3 loops remain the hard part
- **What people say:** A user needed exported PDB files with raw consecutive numbering and no insertion codes, and asked for an option to produce them, which a pull request then proposed.
- **Links:** [Repo](https://github.com/oxpig/ImmuneBuilder)
- **Discussion:** [1](https://github.com/oxpig/ImmuneBuilder/pull/6)
- **Popularity:** 199 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “Here, we present ImmuneBuilder, a set of deep learning models trained to accurately predict the structure of antibodies (ABodyBuilder2), nanobodies (NanoBodyBuilder2) and T-Cell receptors (TCRBuilder2).” [source](https://github.com/oxpig/ImmuneBuilder)

### MMseqs2

**classical-method** · by Steinegger lab · needs about 4 GB of memory (estimate) · runs on cpu · licence: MIT · released 2017 · active

- **What it does:** Ultra-fast sequence search and clustering used to build the MSAs that AF2, ColabFold and others consume.
- **Good at:** Building MSAs and clustering millions of sequences on a laptop or server
- **Weak at:** Search only; no structure itself
- **Research note (no link, unverified):** The quiet enabler behind ColabFold's speed.
- **Links:** [Repo](https://github.com/soedinglab/MMseqs2)
- **Popularity:** 2,185 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42096484) · [2](https://news.ycombinator.com/item?id=31700588) · [3](https://github.com/soedinglab/MMseqs2/issues/941) · [4](https://github.com/soedinglab/MMseqs2/issues/400)

### OpenFold3

**neural-model** · by OpenFold consortium (AlQuraishi lab) · not stated params · needs about 14.5 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-06 · active

- **What it does:** Open reproduction of the AlphaFold3 architecture and training for proteins, nucleic acids and ligands, with a low-memory inference mode.
- **Good at:** Fully permissive AF3-style modelling, training and fine-tuning on your own data
- **Weak at:** Research-preview weights; setup has been awkward and memory needs depend heavily on input size
- **What people say:** The tracker shows active work on a modernised conda environment and chunk-size controls for small GPUs.
- **Links:** [Hugging Face](https://huggingface.co/OpenFold/OpenFold3) · [Repo](https://github.com/aqlaboratory/openfold-3)
- **Discussion:** [1](https://github.com/aqlaboratory/openfold-3/issues/34)
- **Popularity:** 940 GitHub stars · 61 Hugging Face likes · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40301309) · [2](https://news.ycombinator.com/item?id=50636522)

### Protenix

**neural-model** · by ByteDance · not stated params · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2024-11 · maintained

- **What it does:** Open AlphaFold3 reimplementation with trained weights and smaller 'mini' variants.
- **Good at:** Permissive AF3-class modelling, includes cheaper small models
- **Weak at:** Full model is heavy; documentation is thinner than Boltz
- **Research note (no link, unverified):** Appears in the community mini-model uploads on Hugging Face, showing people want lighter variants.
- **Links:** [Repo](https://github.com/bytedance/Protenix)
- **Popularity:** 2,131 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Protenix is built for high-accuracy structure prediction.” [source](https://github.com/bytedance/Protenix)
- **Discussions that name it:** [1](https://github.com/bytedance/Protenix/issues/265) · [2](https://github.com/bytedance/Protenix/issues/186)

### RoseTTAFold3 (RF3, in Foundry)

**neural-model** · by Baker lab / RosettaCommons · not stated params · memory need unknown · runs on nvidia · licence: see repo (not SPDX-detected) · released 2025 · active

- **What it does:** All-atom co-folding model that ships in the Foundry toolkit next to RFD3 and ProteinMPNN, built on the AtomWorks data framework.
- **Good at:** Folding checks inside a Foundry design pipeline
- **Weak at:** Newer and less documented than Boltz or AF2; some pieces Linux-only
- **What people say:** Foundry's README says RFD3, RF3 and MPNN all run on Apple Silicon through a community MPS fork, in float32 only.
- **Links:** [Repo](https://github.com/RosettaCommons/foundry)
- **Discussion:** [1](https://github.com/RosettaCommons/foundry/issues/69)
- **Popularity:** 1,066 GitHub stars

### Boltz-1

**neural-model** · by MIT · not stated params · needs about 8 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024-11 · superseded

- **What it does:** First open AlphaFold3-style model from the Boltz team, structure only, no affinity head.
- **Good at:** Reproducible complex prediction, still a baseline in many pipelines
- **Weak at:** Superseded by Boltz-2 for most uses
- **What people say:** Used as the reference point when people report speed on different GPUs; ChimeraX documentation describes Boltz-1 on an RTX 4090 being about 7x faster than on an Apple M2 Ultra.
- **Links:** [Hugging Face](https://huggingface.co/boltz-community/boltz-1) · [Repo](https://github.com/jwohlwend/boltz)
- **Discussion:** [1](https://www.rbvi.ucsf.edu/trac/ChimeraX/ticket/16690)
- **Popularity:** 4,357 GitHub stars · 51 Hugging Face likes · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “Boltz-1 is an open-source model which predicts the 3D structure of proteins, rna, dna and small molecules; it handles modified residues, covalent ligands and glycans, as well as condition the generation on pocket residues.” [source](https://huggingface.co/boltz-community/boltz-1)

### ESMFold (v1)

**neural-model** · by Meta AI, now hosted by Biohub · ESM-2 3B backbone plus folding trunk params · needs about 8 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022-11 · superseded

- **What it does:** Single-sequence structure predictor built on the ESM-2 protein language model; no MSA search needed so it is very fast.
- **Good at:** Quick folds of single chains, designed proteins, metagenomic-scale screening
- **Weak at:** Less accurate than AlphaFold2 with MSAs on hard targets; no ligands or complexes beyond a linker trick
- **Research note (no link, unverified):** Still the default 'does my designed sequence fold' check in many design pipelines because it needs no database. The original repo is archived and weights now live under the biohub namespace.
- **Links:** [Hugging Face](https://huggingface.co/biohub/esmfold_v1) · [Repo](https://github.com/Biohub/esm-archive)
- **Popularity:** 4,175 GitHub stars · 59 Hugging Face likes · 290,075 recent downloads · licence on record: mit

## Where to watch

- github.com/jwohlwend/boltz
- huggingface.co/biohub
- github.com/aqlaboratory/openfold-3
- github.com/RosettaCommons/foundry
- r/bioinformatics
- r/comp_chem
