# Protein and biomolecular design

*Family: [Science, bio & medical](README.md) · 19 entries · maturity: moving-fast · researched 2026-12-02*

Generates new protein backbones, sequences, binders and enzymes, or redesigns sequences for a given structure or ligand.

**Uses:** Designing a binder to a target protein; Redesigning a sequence to fit a backbone or a ligand pocket; Generating enzyme or antibody-like sequences; Extracting protein embeddings for downstream models

## State of play

A typical open pipeline is a diffusion model for backbones (RFdiffusion family, BoltzGen), ProteinMPNN or LigandMPNN for sequences, and a folding model to filter. BindCraft and BoltzGen package that for binder design; both are MIT and run on a single GPU. Protein language models (ESM-2, ESMC, ProtT5, SaProt, Ankh) supply embeddings and zero-shot scoring and are the cheapest entry point. Autoregressive sequence generators (ProGen2/3, ProtGPT2, ZymCTRL) exist but several carry non-commercial licences. Wet-lab hit rates and safety screening remain the open problems.

## What's still missing

Strong open antibody and enzyme designers that run in 16 GB remain few and mostly research code. Several protein language model licences are non-commercial. Protein embedding and language models do not have a category of their own in the catalog yet.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Ankh / Ankh3](#ankh--ankh3) | neural-model | 4 GB | ≤16 GB | cpu, nvidia | CC-BY-NC-SA-4.0 (non-commercial) | maintained |
| [BindCraft](#bindcraft) | tool-app | 16 GB | ≤16 GB | nvidia | MIT | active |
| [BoltzGen](#boltzgen) | neural-model | 12.3 GB | ≤16 GB | nvidia | MIT | active |
| [ESM C (ESMC)](#esm-c-esmc) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | MIT plus a custom ESM licence (check card per size) | active |
| [ESM-2](#esm-2) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | maintained |
| [ESM3-open (small)](#esm3-open-small) | neural-model | 6 GB | ≤16 GB | nvidia | non-commercial community licence (check card) | maintained |
| [EvoDiff](#evodiff) | neural-model | 4 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [LigandMPNN](#ligandmpnn) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | maintained |
| [ProGen2](#progen2) | neural-model | 4 GB | ≤16 GB | cpu, nvidia | BSD-3-Clause | maintained |
| [ProGen3](#progen3) | neural-model | 8 GB | ≤16 GB | nvidia | CC-BY-NC-SA-4.0 (non-commercial) | maintained |
| [ProteinMPNN](#proteinmpnn) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | maintained |
| [ProtT5 (ProtTrans)](#prott5-prottrans) | neural-model | 4 GB | ≤16 GB | cpu, nvidia | see model card | maintained |
| [RFantibody](#rfantibody) | neural-model | ? | ? | nvidia | see repo (not SPDX-detected) | active |
| [RFdiffusion](#rfdiffusion) | neural-model | 10 GB | ≤16 GB | nvidia | BSD-style (see repo) | maintained |
| [RFdiffusion2](#rfdiffusion2) | neural-model | ? | ? | nvidia | BSD-3-Clause | active |
| [RFdiffusion3 (RFD3, in Foundry)](#rfdiffusion3-rfd3-in-foundry) | neural-model | ? | ? | nvidia | see repo (not SPDX-detected) | active |
| [SaProt](#saprot) | neural-model | 4 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [ZymCTRL](#zymctrl) | neural-model | 4 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [ProtGPT2](#protgpt2) | neural-model | 4 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |

## Entries

### Ankh / Ankh3

**neural-model** · by Elnaggar lab · base to XL params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-NC-SA-4.0 (non-commercial) · released 2023 · maintained

- **What it does:** Encoder-decoder protein language models designed to be parameter-efficient.
- **Good at:** Embeddings and generation on modest hardware
- **Weak at:** Non-commercial licence
- **Research note (no link, unverified):** Ankh-base is downloaded widely as a lighter ProtT5 alternative.
- **Links:** [Hugging Face](https://huggingface.co/ElnaggarLab/ankh-base)
- **Popularity:** 12 Hugging Face likes · 216,565 recent downloads · licence on record: cc-by-nc-sa-4.0

### BindCraft

**tool-app** · by Correia lab (EPFL) · n/a (wraps AF2 weights) params · needs about 16 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2024 · active

- **What it does:** Pipeline that hallucinates binders by back-propagating through AlphaFold2 then filters and redesigns with ProteinMPNN.
- **Good at:** De novo binders with reportedly high experimental hit rates
- **Weak at:** Heavy on GPU time; JAX and CUDA crashes are a recurring complaint
- **What people say:** Its most-discussed issues are floating-point exceptions and segfaults from JAX and environment mismatches.
- **Links:** [Repo](https://github.com/martinpacesa/BindCraft)
- **Discussion:** [1](https://github.com/martinpacesa/BindCraft/issues/2) · [2](https://github.com/martinpacesa/BindCraft/issues/207)
- **Popularity:** 1,280 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/martinpacesa/BindCraft/issues/113) · [2](https://github.com/martinpacesa/BindCraft/issues/254) · [3](https://github.com/martinpacesa/BindCraft/issues/313) · [4](https://news.ycombinator.com/item?id=50173385)

### BoltzGen

**neural-model** · by MIT / Boltz team · not stated params · needs about 12.3 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2025-10 · active

- **What it does:** Boltz-based generative model that designs binders for proteins, peptides and small molecules and includes its own filtering step.
- **Good at:** End-to-end binder design including nanobodies and small-molecule binders
- **Weak at:** Needs a GPU; users report binders not matching the intended site after refolding
- **What people say:** Issues show users asking about default weight locations, Docker problems and nanobodies missing the binding site.
- **Links:** [Hugging Face](https://huggingface.co/boltzgen/boltzgen-1) · [Repo](https://github.com/HannesStark/boltzgen)
- **Family** (as declared on Hugging Face): fine-tuned from [Boltz-2](../science-bio-medical/protein-structure-and-complex-prediction.md#boltz-2)
- **Discussion:** [1](https://github.com/HannesStark/boltzgen/issues/38) · [2](https://github.com/HannesStark/boltzgen/issues/26)
- **Popularity:** 1,113 GitHub stars · 22 Hugging Face likes · 241,322 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “BoltzGen-1 is a generative model for designing proteins and peptides that bind arbitrary biomolecules.” [source](https://huggingface.co/boltzgen/boltzgen-1)
- **When to use it, from the project's page** (picked by a model, not rewritten): “BoltzGen-1 is a generative model for designing proteins and peptides that bind arbitrary biomolecules.” [source](https://huggingface.co/boltzgen/boltzgen-1)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46521249) · [2](https://github.com/HannesStark/boltzgen/issues/20) · [3](https://github.com/HannesStark/boltzgen/issues/95) · [4](https://github.com/HannesStark/boltzgen/issues/153)

### ESM C (ESMC)

**neural-model** · by EvolutionaryScale, now Biohub · 300M, 600M, 6B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT plus a custom ESM licence (check card per size) · released 2024-12 · active

- **What it does:** Embedding-focused successor to ESM-2 that matches larger ESM-2 models at lower cost.
- **Good at:** Drop-in replacement for ESM-2 embeddings with less memory
- **Weak at:** Licence differs by size; the 6B needs more than 16 GB at full precision
- **What people say:** Reported as a cheaper replacement for ESM-2 in embedding pipelines; GitHub issues ask how to extract embeddings.
- **Links:** [Hugging Face](https://huggingface.co/biohub/ESMC-300M)
- **Discussion:** [1](https://github.com/biohub/esm/issues/176)
- **Popularity:** 8 Hugging Face likes · 209,954 recent downloads · licence on record: mit

### ESM-2

**neural-model** · by Meta AI, now Biohub · 8M to 15B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2022 · maintained

- **What it does:** Protein language model that turns sequences into embeddings and zero-shot mutation scores; 650M is the usual practical size.
- **Good at:** Embeddings for downstream classifiers, zero-shot variant effect, fine-tuning
- **Weak at:** Single sequence only; large sizes are heavy
- **What people say:** Practitioners call the 650M ESM-2 a solid baseline. One reports that fine-tuning on a narrow domain such as bacteria gave better scores than the general model, and notes that training sequence length, often cut to 1024 or 2048, matters a lot.
- **Links:** [Hugging Face](https://huggingface.co/biohub/esm2_t33_650M_UR50D)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42319744) · [2](https://news.ycombinator.com/item?id=48434099)
- **Popularity:** 100 Hugging Face likes · 1,908,529 recent downloads · licence on record: mit

### ESM3-open (small)

**neural-model** · by EvolutionaryScale, now Biohub · 1.4B params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: non-commercial community licence (check card) · released 2024 · maintained

- **What it does:** Multimodal generative model over sequence, structure and function tokens; only the small open variant is downloadable.
- **Good at:** Prompting a protein with partial structure or function
- **Weak at:** Licence limits commercial use; larger ESM3 models are API only
- **What people say:** Very popular on HF by likes; GitHub issues show Colab trouble.
- **Links:** [Hugging Face](https://huggingface.co/biohub/esm3-sm-open-v1) · [Repo](https://github.com/biohub/esm)
- **Discussion:** [1](https://github.com/biohub/esm/issues/89)
- **Popularity:** 3,040 GitHub stars · 349 Hugging Face likes · 2,570 recent downloads
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40948381) · [2](https://github.com/Biohub/esm/issues/63) · [3](https://github.com/Biohub/esm/issues/89) · [4](https://github.com/Biohub/esm/issues/2) · [5](https://github.com/Biohub/esm/issues/176)

### EvoDiff

**neural-model** · by Microsoft Research · 38M to 640M params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023 · maintained

- **What it does:** Discrete diffusion model over protein sequences, conditional on MSAs or scaffolds, with no structure needed.
- **Good at:** Generating intrinsically disordered regions and MSA-conditioned sequences
- **Weak at:** Less benchmarked than ESM or ProGen
- **What people say:** A user retraining the 38M model on UniRef50-formatted data hit an unexpected-keys error when loading the ByteNetLMTime state dictionary from the provided checkpoint.
- **Links:** [Repo](https://github.com/microsoft/evodiff)
- **Discussion:** [1](https://github.com/microsoft/evodiff/issues/25)
- **Popularity:** 691 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/microsoft/evodiff/issues/17) · [2](https://github.com/microsoft/evodiff/issues/36) · [3](https://github.com/microsoft/evodiff/issues/9)

### LigandMPNN

**neural-model** · by Baker lab · small params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2023 · maintained

- **What it does:** ProteinMPNN extension that sees ligands, metals and nucleic acids when designing sequences.
- **Good at:** Enzyme and binding-pocket redesign, ligand-aware design
- **Weak at:** Needs the right input structure; installation issues with CUDA wheels are reported
- **What people say:** Users hit pip dependency errors and ask how ligand recognition behaves in the tracker.
- **Links:** [Repo](https://github.com/dauparas/LigandMPNN)
- **Discussion:** [1](https://github.com/dauparas/LigandMPNN/issues/58) · [2](https://github.com/dauparas/LigandMPNN/issues/32)
- **Popularity:** 652 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/dauparas/LigandMPNN/issues/23) · [2](https://github.com/dauparas/LigandMPNN/issues/17)

### ProGen2

**neural-model** · by Salesforce · 151M to 6.4B params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-3-Clause · released 2022 · maintained

- **What it does:** Autoregressive protein language models for generating and scoring sequences.
- **Good at:** Family-specific generation after fine-tuning, easy HF ports
- **Weak at:** Older; sequence-only, no structure awareness
- **What people say:** A user trying to fine-tune ProGen2-small on a custom dataset reported an error when loading the model in code.
- **Links:** [Hugging Face](https://huggingface.co/hugohrban/progen2-small) · [Repo](https://github.com/salesforce/progen)
- **Discussion:** [1](https://github.com/salesforce/progen/issues/21)
- **Popularity:** 709 GitHub stars · 2 Hugging Face likes · 3,345 recent downloads · licence on record: bsd-3-clause

### ProGen3

**neural-model** · by Profluent · 112M to 3B params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: CC-BY-NC-SA-4.0 (non-commercial) · released 2025-03 · maintained

- **What it does:** Family of sparse protein language models for generating sequences, with several sizes that fit a single consumer GPU.
- **Good at:** Sequence generation and fine-tuning for a family
- **Weak at:** Non-commercial licence; the largest sizes are far above 16 GB
- **Research note (no link, unverified):** Download counts on the small checkpoints show it is used mainly as a research baseline.
- **Links:** [Hugging Face](https://huggingface.co/Profluent-Bio/progen3-3b)
- **Popularity:** 2 Hugging Face likes · 1,828 recent downloads · licence on record: cc-by-nc-sa-4.0

### ProteinMPNN

**neural-model** · by Baker lab · ~1.7M params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2022 · maintained

- **What it does:** Designs amino-acid sequences that should fold into a given backbone.
- **Good at:** Fast, small, the standard inverse-folding step; runs on CPU
- **Weak at:** Does not know about ligands or nucleic acids (see LigandMPNN)
- **What people say:** Practitioners describe ProteinMPNN as the usual tool for designing a sequence onto a backbone, often used after RFdiffusion-style backbone generation. Users report that reproducing the paper's CATH 4.2 results with the released weights gave lower scores, and ask how to build training files from custom PDB data.
- **Links:** [Repo](https://github.com/dauparas/ProteinMPNN)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50636522) · [2](https://news.ycombinator.com/item?id=35381263) · [3](https://github.com/dauparas/ProteinMPNN/issues/3) · [4](https://github.com/dauparas/ProteinMPNN/issues/54)
- **Popularity:** 1,926 GitHub stars · licence on record: MIT

### ProtT5 (ProtTrans)

**neural-model** · by Rostlab (TUM) · XL (encoder-only half-precision build) params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: see model card · released 2020 · maintained

- **What it does:** T5-based protein language models that yield per-residue and per-protein embeddings; half-precision encoder-only build is the common one.
- **Good at:** Embeddings for function and localisation predictors
- **Weak at:** Older than ESMC; licence not clearly stated on the card
- **What people say:** A ProtTrans user asked how to fine-tune ProtBert as a masked language model in a memory-friendly way, following up on earlier guidance from the maintainers.
- **Links:** [Hugging Face](https://huggingface.co/Rostlab/prot_t5_xl_half_uniref50-enc) · [Repo](https://github.com/agemagician/ProtTrans)
- **Discussion:** [1](https://github.com/agemagician/ProtTrans/issues/112)
- **Popularity:** 1,323 GitHub stars · 19 Hugging Face likes · 764,563 recent downloads · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/agemagician/ProtTrans/issues/74) · [2](https://github.com/agemagician/ProtTrans/issues/107) · [3](https://github.com/agemagician/ProtTrans/issues/118) · [4](https://github.com/agemagician/ProtTrans/issues/80)

### RFantibody

**neural-model** · by Baker lab / RosettaCommons · not stated params · memory need unknown · runs on nvidia · licence: see repo (not SPDX-detected) · released 2024 · active

- **What it does:** Fine-tuned RFdiffusion and RoseTTAFold2 pipeline for de novo antibody and nanobody design.
- **Good at:** Nanobody and scFv design against a chosen epitope
- **Weak at:** Low hit rates outside the lab's own tests; research pipeline
- **Research note (no link, unverified):** Active repo with recent commits.
- **Links:** [Repo](https://github.com/RosettaCommons/RFantibody)
- **Popularity:** 551 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “RFantibody is a pipeline for the structure-based design of _de novo_ antibodies and nanobodies.” [source](https://github.com/RosettaCommons/RFantibody)

### RFdiffusion

**neural-model** · by Baker lab / RosettaCommons · not stated params · needs about 10 GB of memory (estimate) · runs on nvidia · licence: BSD-style (see repo) · released 2022 · maintained

- **What it does:** Diffusion model for protein backbones: binders, symmetric assemblies, motif scaffolding.
- **Good at:** Binder and scaffold design with a huge user base
- **Weak at:** Backbone only; environment setup is a known pain; needs filtering with a folding model
- **What people say:** The tracker's most-discussed issues are the SE3nv environment installing a CPU-only PyTorch and weak correlation between in-silico metrics and lab binding.
- **Links:** [Repo](https://github.com/RosettaCommons/RFdiffusion)
- **Discussion:** [1](https://github.com/RosettaCommons/RFdiffusion/issues/14) · [2](https://github.com/RosettaCommons/RFdiffusion/issues/232)
- **Popularity:** 3,159 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “RFdiffusion is an open source method for structure generation, with or without conditional information (a motif, target etc).” [source](https://github.com/RosettaCommons/RFdiffusion)
- **Discussions that name it:** [1](https://github.com/RosettaCommons/RFdiffusion/issues/359) · [2](https://github.com/RosettaCommons/RFdiffusion/issues/206) · [3](https://news.ycombinator.com/item?id=43734405) · [4](https://news.ycombinator.com/item?id=50173864)

### RFdiffusion2

**neural-model** · by Baker lab / RosettaCommons · not stated params · memory need unknown · runs on nvidia · licence: BSD-3-Clause · released 2025 · active

- **What it does:** Atom-level enzyme-design diffusion that scaffolds active-site atoms without specifying residue positions.
- **Good at:** Enzyme active-site scaffolding
- **Weak at:** Research code, narrow focus
- **Research note (no link, unverified):** Repo is still updated and distributed alongside the Foundry work.
- **Links:** [Repo](https://github.com/RosettaCommons/RFdiffusion2)
- **Popularity:** 456 GitHub stars · licence on record: BSD-3-Clause

### RFdiffusion3 (RFD3, in Foundry)

**neural-model** · by Baker lab / RosettaCommons · not stated params · memory need unknown · runs on nvidia · licence: see repo (not SPDX-detected) · released 2025 · active

- **What it does:** All-atom diffusion design model shipped in the Foundry package with RF3 and MPNN, pip-installable.
- **Good at:** All-atom design including ligands and nucleic acids; Apple MPS fork exists
- **Weak at:** Young; features like partial diffusion and seeds are still being discussed in issues
- **What people say:** Foundry issues show users asking for partial diffusion and seed control, a sign it is being used in real design runs.
- **Links:** [Repo](https://github.com/RosettaCommons/foundry)
- **Discussion:** [1](https://github.com/RosettaCommons/foundry/issues/69) · [2](https://github.com/RosettaCommons/foundry/issues/170)
- **Popularity:** 1,066 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “RFdiffusion3 is an all-atom generative model capable of designing protein structures under complex constraints.” [source](https://github.com/RosettaCommons/foundry)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50636522) · [2](https://github.com/RosettaCommons/foundry/issues/79)

### SaProt

**neural-model** · by Westlake University · 35M to 1.3B params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023 · maintained

- **What it does:** Protein language model that reads sequence and local structure tokens together.
- **Good at:** Zero-shot mutation effect and structure-aware embeddings
- **Weak at:** Needs a structure (predicted or experimental) as input
- **What people say:** A user reported that the ESM-Foldseek model script was badly formatted, and that its config file and training data could not be found in the linked downloads.
- **Links:** [Hugging Face](https://huggingface.co/westlake-repl/SaProt_650M_AF2) · [Repo](https://github.com/westlake-repl/SaProt)
- **Discussion:** [1](https://github.com/westlake-repl/SaProt/issues/2)
- **Popularity:** 650 GitHub stars · 19 Hugging Face likes · 40,575 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/westlake-repl/SaProt/issues/68) · [2](https://github.com/westlake-repl/SaProt/issues/72) · [3](https://github.com/westlake-repl/SaProt/issues/3)

### ZymCTRL

**neural-model** · by Noelia Ferruz lab · not stated params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2022 · maintained

- **What it does:** Conditional language model that generates enzyme sequences from an EC number.
- **Good at:** Enzyme sequence generation by function
- **Weak at:** Needs fine-tuning for a specific family; validation is experimental
- **Research note (no link, unverified):** Used as the basis for enzyme-generation papers and fine-tuning demos.
- **Links:** [Hugging Face](https://huggingface.co/AI4PD/ZymCTRL)
- **Popularity:** 26 Hugging Face likes · 1,722 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “ZymCTRL is a decoder-only transformer model pre-trained on the Uniprot subset of enzyme sequences, totalling 37M sequences.” [source](https://huggingface.co/AI4PD/ZymCTRL)

### ProtGPT2

**neural-model** · by Noelia Ferruz lab · not stated params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2022 · stale

- **What it does:** GPT-2 style model that generates protein-like sequences.
- **Good at:** Unconditional or fine-tuned sequence generation
- **Weak at:** No structural guidance; superseded by newer families
- **Research note (no link, unverified):** Still downloaded about ten thousand times a month on HF.
- **Links:** [Hugging Face](https://huggingface.co/nferruz/ProtGPT2)
- **Popularity:** 118 Hugging Face likes · 10,992 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “ProtGPT2 (peer-reviewed paper) is a language model that speaks the protein language and can be used for de novo protein design and engineering.” “ProtGPT2 is based on the GPT2 Transformer architecture and contains 36 layers with a model dimensionality of 1280, totalling 738 million parameters.” [source](https://huggingface.co/nferruz/ProtGPT2)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It can be used to generate sequences in a zero-shot fashion or to generate sequences of a particular type after finetuning on a user-defined dataset.” [source](https://huggingface.co/nferruz/ProtGPT2)

## Where to watch

- huggingface.co/biohub
- github.com/RosettaCommons
- github.com/martinpacesa/BindCraft
- huggingface.co/Profluent-Bio
- huggingface.co/boltzgen
- r/bioinformatics
