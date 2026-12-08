# Molecular generation and de novo design

*Family: [Science, bio & medical](README.md) · 16 entries · maturity: moving-fast · researched 2026-12-02*

Generates new molecules, usually as SMILES, guided toward a property or target by reinforcement learning, language models or diffusion.

**Uses:** Proposing new hit-like molecules; Lead optimisation with RL; Pocket-conditioned design; Scaffold hopping and linker design

## State of play

REINVENT 4 is the production-grade open framework and runs on CPU or a modest GPU. SMILES language models (ChemGPT, MolGPT, GP-MoLFormer, SAFE-GPT) are small and easy to fine-tune. Structure-based generators (DiffSBDD, TargetDiff) are research code. NVIDIA's GenMol is open but under a custom licence. Practitioners increasingly value synthesisability-aware generators such as SynFormer and SyntheMol. Evaluation benchmarks (GuacaMol, MOSES, PMO) are often criticised for being easy to game.

## What's still missing

No clear, community-agreed open benchmark for real-world usefulness of generators. No Reddit or HN threads read.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [DiffSBDD](#diffsbdd) | neural-model | 8 GB | ≤16 GB | nvidia | MIT | maintained |
| [GenMol](#genmol) | neural-model | 4 GB | ≤16 GB | nvidia | NVIDIA open model licence (see card) | maintained |
| [GP-MoLFormer](#gp-molformer) | neural-model | 3 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [GuacaMol and MOSES](#guacamol-and-moses) | library | 1 GB | ≤16 GB | cpu | MIT | maintained |
| [MolGen (zjunlp)](#molgen-zjunlp) | neural-model | 4 GB | ≤16 GB | nvidia | MIT | maintained |
| [REINVENT 4](#reinvent-4) | tool-app | 4 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [SAFE-GPT / SAFE](#safe-gpt--safe) | neural-model | 3 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [SynFormer](#synformer) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [SyntheMol](#synthemol) | tool-app | 4 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [ChemGPT](#chemgpt) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | see model card (none stated) | stale |
| [GB-GA (graph genetic algorithm)](#gb-ga-graph-genetic-algorithm) | classical-method | 1 GB | ≤16 GB | cpu | MIT | stale |
| [GraphINVENT](#graphinvent) | neural-model | 4 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [MoLeR](#moler) | neural-model | 3 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [MolGPT](#molgpt) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [REINVENT 3](#reinvent-3) | tool-app | 4 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | superseded |
| [TargetDiff](#targetdiff) | neural-model | 8 GB | ≤16 GB | nvidia | no licence file | stale |

## Entries

### DiffSBDD

**neural-model** · by Schneuing et al. · not stated params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2022 · maintained

- **What it does:** Equivariant diffusion that generates ligands inside a protein pocket.
- **Good at:** Pocket-conditioned design
- **Weak at:** Research code; generated molecules need filtering
- **What people say:** Users report trouble with the CrossDocked preprocessing scripts, including RDKit invariant violations and OpenBabel failures and many skipped entries during processing. Others asked how to sample ligands for specific test-set pockets and could not fully reproduce the published evaluation.
- **Links:** [Repo](https://github.com/arneschneuing/DiffSBDD)
- **Discussion:** [1](https://github.com/arneschneuing/DiffSBDD/issues/2) · [2](https://github.com/arneschneuing/DiffSBDD/issues/52) · [3](https://github.com/arneschneuing/DiffSBDD/issues/54) · [4](https://github.com/arneschneuing/DiffSBDD/issues/25) · [5](https://github.com/arneschneuing/DiffSBDD/issues/19)
- **Popularity:** 543 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/arneschneuing/DiffSBDD/issues/33)

### GenMol

**neural-model** · by NVIDIA · 89M params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: NVIDIA open model licence (see card) · released 2025 · maintained

- **What it does:** Masked discrete-diffusion generator for fragment-based molecule design.
- **Good at:** Fast fragment-aware generation
- **Weak at:** Custom licence
- **Research note (no link, unverified):** Versions v1 and v2 are published on HF.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/NV-GenMol-89M-v2)
- **Popularity:** 3 Hugging Face likes · 317 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “GenMol is a masked diffusion model 1 trained on molecular Sequential Attachment-based Fragment Embedding (SAFE) representations 2 for fragment-based molecule generation, which can serve as a generalist model for various drug discovery tasks, including De Novo generation, linker design, motif extension, scaffold decoration/morphing, hit generation, and lead optimization.” [source](https://huggingface.co/nvidia/NV-GenMol-89M-v2)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Use Case: GenMol is a flexible generative AI tool for small molecule design in drug discovery.” “Generating novel molecules: GenMol can create new, valid molecules from scratch (de novo design).” “Optimizing existing molecules: It can be used to modify and improve current molecules through inference tasks like scaffold decoration, motif extension, superstructure generation, and linker design.” [source](https://huggingface.co/nvidia/NV-GenMol-89M-v2)

### GP-MoLFormer

**neural-model** · by IBM Research · ~47M params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024 · maintained

- **What it does:** Generative chemical language model trained on over a billion SMILES.
- **Good at:** Large-scale unconditional generation
- **Weak at:** Needs fine-tuning for property control
- **What people say:** Users report install trouble, mainly building pytorch-fast-transformers and undefined-symbol import errors that block training or finetuning. Others found the notebooks needed checkpoint files (linear_rotary.ckpt, full_rotary.ckpt) missing from the pretrained zip, and one could not reproduce the notebook's reported classification accuracy with the pretrained weights.
- **Links:** [Hugging Face](https://huggingface.co/ibm-research/GP-MoLFormer-Uniq) · [Repo](https://github.com/IBM/molformer)
- **Discussion:** [1](https://github.com/IBM/molformer/issues/6) · [2](https://github.com/IBM/molformer/issues/18) · [3](https://github.com/IBM/molformer/issues/2) · [4](https://github.com/IBM/molformer/issues/10) · [5](https://github.com/IBM/molformer/issues/20) · [6](https://github.com/IBM/molformer/issues/17)
- **Popularity:** 423 GitHub stars · 6 Hugging Face likes · 2,214 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “GP-MoLFormer is a large-scale autoregressive chemical language model intended for molecule generation tasks.” “GP-MoLFormer employs the same architecture as MoLFormer-XL, including linear attention and rotary position embeddings, but uses decoder-only Transformer blocks trained with a causal language modeling objective.” [source](https://huggingface.co/ibm-research/GP-MoLFormer-Uniq)
- **When to use it, from the project's page** (picked by a model, not rewritten): “GP-MoLFormer was evaluated on _de novo_ generation (*at scale*), scaffold-constrained decoration, and molecular property optimization tasks.” “The pretrained model may be used out-of-the-box for unconditional, _de novo_ molecule generation.” “It can also be prompted with a partial SMILES string to do scaffold completion/decoration.” [source](https://huggingface.co/ibm-research/GP-MoLFormer-Uniq)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “It is also not tested for molecules larger than ~200 atoms (i.e., macromolecules).” [source](https://huggingface.co/ibm-research/GP-MoLFormer-Uniq)

### GuacaMol and MOSES

**library** · by BenevolentAI; Insilico · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2018 · maintained

- **What it does:** Benchmark frameworks and datasets for generative chemistry.
- **Good at:** Standard evaluation harnesses
- **Weak at:** Benchmarks can be gamed
- **Research note (no link, unverified):** Used to compare generators.
- **Links:** [Repo](https://github.com/BenevolentAI/guacamol)
- **Popularity:** 539 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/BenevolentAI/guacamol/pull/32) · [2](https://github.com/BenevolentAI/guacamol/issues/12) · [3](https://github.com/BenevolentAI/guacamol/issues/33)

### MolGen (zjunlp)

**neural-model** · by Zhejiang University · ~400M params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2023 · maintained

- **What it does:** Pretrained SELFIES language model with chemical feedback.
- **Good at:** Valid molecule generation
- **Weak at:** Large for CPU
- **What people say:** A GitHub report says that after fine-tuning on the provided ZINC data the model generates garbled characters, while the pretrained model generates correctly.
- **Links:** [Repo](https://github.com/zjunlp/MolGen)
- **Discussion:** [1](https://github.com/zjunlp/MolGen/issues/29)
- **Popularity:** 194 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/zjunlp/MolGen/issues/20)

### REINVENT 4

**tool-app** · by AstraZeneca (MolecularAI) · ~few M to tens of M params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2023 · active

- **What it does:** Reinforcement-learning framework with pretrained SMILES generators for de novo, scaffold, linker and R-group design.
- **Good at:** Production use, easy scoring plugins, CPU-capable
- **Weak at:** New GPUs can break scorers; training is best on GPU
- **What people say:** A highly commented tracker thread describes a silent scorer crash on an RTX 5090 / newer CUDA.
- **Links:** [Repo](https://github.com/MolecularAI/REINVENT4)
- **Discussion:** [1](https://github.com/MolecularAI/REINVENT4/issues/276)
- **Popularity:** 918 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/MolecularAI/REINVENT4/issues/23) · [2](https://github.com/MolecularAI/REINVENT4/issues/32)

### SAFE-GPT / SAFE

**neural-model** · by Datamol / Valence · ~87M params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024 · active

- **What it does:** Fragment-based SAFE representation and a GPT generating molecules fragment by fragment.
- **Good at:** Scaffold decoration and linker design
- **Weak at:** Smaller community
- **What people say:** A contributor fixed RDKit parsing failures on generated SAFE strings by labelling attachment points, making outputs more compatible with RDKit.
- **Links:** [Repo](https://github.com/datamol-io/safe)
- **Discussion:** [1](https://github.com/datamol-io/safe/pull/23)
- **Popularity:** 191 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/datamol-io/safe/pull/46) · [2](https://github.com/datamol-io/safe/pull/59)

### SynFormer

**neural-model** · by Gao et al. · not stated params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024 · maintained

- **What it does:** Generates synthesis pathways instead of molecules so every output has a route.
- **Good at:** Synthesisable generation
- **Weak at:** Fixed building-block space
- **What people say:** A GitHub user said the experiment scripts for reproducing the paper's Section 3.1 results seemed incomplete and that the test set was not included.
- **Links:** [Hugging Face](https://huggingface.co/whgao/synformer) · [Repo](https://github.com/wenhao-gao/synformer)
- **Discussion:** [1](https://github.com/wenhao-gao/synformer/issues/2)
- **Popularity:** 94 GitHub stars · 4 Hugging Face likes · licence on record: apache-2.0

### SyntheMol

**tool-app** · by Swanson et al. (Stanford) · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024 · maintained

- **What it does:** Monte Carlo tree search over a make-on-demand building-block space guided by property predictors.
- **Good at:** Synthesisable antibiotic-like designs
- **Weak at:** Tied to the Enamine space
- **Research note (no link, unverified):** Used in an antibiotic discovery paper.
- **Links:** [Repo](https://github.com/swansonk14/SyntheMol)
- **Popularity:** 239 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/swansonk14/SyntheMol/issues/19) · [2](https://github.com/swansonk14/SyntheMol/issues/28) · [3](https://github.com/swansonk14/SyntheMol/issues/26)

### ChemGPT

**neural-model** · by Frey et al. (MIT/Lincoln) · 4.7M, 19M, 1.2B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: see model card (none stated) · released 2022 · stale

- **What it does:** GPT-Neo language models over SELFIES strings used to study neural scaling for chemistry.
- **Good at:** Small generative models, easy to run
- **Weak at:** Not state of the art; research artefact
- **Research note (no link, unverified):** The 19M model is downloaded about thirty thousand times a month on HF.
- **Links:** [Hugging Face](https://huggingface.co/ncfrey/ChemGPT-19M)
- **Popularity:** 5 Hugging Face likes · 31,299 recent downloads
- **How it works, from the project's page** (picked by a model, not rewritten): “ChemGPT is a transformers model for generative molecular modeling, which was pretrained on the PubChem10M dataset.” [source](https://huggingface.co/ncfrey/ChemGPT-19M)

### GB-GA (graph genetic algorithm)

**classical-method** · by Jensen group · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2019 · stale

- **What it does:** Genetic algorithm over molecular graphs that often rivals neural generators in benchmarks.
- **Good at:** Strong cheap baseline, runs on CPU
- **Weak at:** No learned prior
- **Research note (no link, unverified):** Frequently noted as a hard-to-beat baseline.
- **Links:** [Repo](https://github.com/jensengroup/GB_GA)
- **Popularity:** 97 GitHub stars · licence on record: MIT

### GraphINVENT

**neural-model** · by AstraZeneca · small params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2020 · stale

- **What it does:** Graph-based generative model.
- **Good at:** Graph generation baseline
- **Weak at:** Archived
- **Research note (no link, unverified):** Archived.
- **Links:** [Repo](https://github.com/MolecularAI/GraphINVENT)
- **Popularity:** 379 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “GraphINVENT is a platform for graph-based molecular generation using graph neural networks.” “GraphINVENT uses a tiered deep neural network architecture to probabilistically generate new molecules a single bond at a time.” [source](https://github.com/MolecularAI/GraphINVENT)

### MoLeR

**neural-model** · by Microsoft Research · small params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2021 · stale

- **What it does:** Scaffold-conditioned graph generator.
- **Good at:** Motif-based generation
- **Weak at:** Repository archived
- **Research note (no link, unverified):** Archive flag set.
- **Links:** [Repo](https://github.com/microsoft/molecule-generation)
- **Popularity:** 327 GitHub stars · licence on record: MIT

### MolGPT

**neural-model** · by Devalab · not stated params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2021 · stale

- **What it does:** Small conditional GPT over SMILES.
- **Good at:** Property-conditioned generation baseline
- **Weak at:** Old
- **Research note (no link, unverified):** Baseline in papers.
- **Links:** [Repo](https://github.com/devalab/molgpt)
- **Popularity:** 179 GitHub stars · licence on record: MIT

### REINVENT 3

**tool-app** · by AstraZeneca (MolecularAI) · small params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2021 · superseded

- **What it does:** Previous generation of REINVENT.
- **Good at:** Historic
- **Weak at:** Archived
- **Research note (no link, unverified):** Archive flag set.
- **Links:** [Repo](https://github.com/MolecularAI/Reinvent)
- **Popularity:** 381 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/MolecularAI/Reinvent/issues/15) · [2](https://github.com/MolecularAI/Reinvent/issues/32) · [3](https://github.com/MolecularAI/Reinvent/issues/36)

### TargetDiff

**neural-model** · by Guan et al. · not stated params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: no licence file · released 2023 · stale

- **What it does:** 3D equivariant diffusion for target-aware molecule generation.
- **Good at:** Baseline for structure-based generation
- **Weak at:** No licence stated, inactive
- **Research note (no link, unverified):** Used as a comparison in papers.
- **Links:** [Repo](https://github.com/guanjq/targetdiff)
- **Popularity:** 355 GitHub stars

## Where to watch

- github.com/MolecularAI
- huggingface.co/ibm-research
- r/comp_chem
- r/bioinformatics
