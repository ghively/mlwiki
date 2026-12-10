# Protein language models

*Family: [Science, bio & medical](README.md) · 35 entries · maturity: moving-fast · researched 2026-12-02*

Models that read amino-acid sequences (sometimes plus 3D structure tokens) and produce embeddings, mutation-effect scores, designed sequences or predicted structures.

**Uses:** Embedding proteins for function, localisation or binding-site classifiers; Scoring mutations without wet-lab data; Designing sequences for a given backbone; Fast homology and structure search over sequence collections

## State of play

The small end is dominated by the ESM family: ESM-2 (8M to 650M) is still the most downloaded protein model on the Hub, and the newer ESM Cambrian 300M and 600M checkpoints are drop-in upgrades. The ESM code and weights now live under the Biohub organisation on GitHub and Hugging Face (older facebook/ and EvolutionaryScale/ names still resolve). Challengers include Profluent E1 (150M to 600M, can take homologous sequences as extra context), AMPLIFY, ProtTrans T5 encoders and Ankh. Structure-aware variants (SaProt, ProSST, ProstT5) use Foldseek 3Di tokens, and classical tools (MMseqs2, Foldseek, HMMER) remain the workhorses for search. Licences are the main trap: several of the best are non-commercial or click-through, and the ESMC licence is described inconsistently across hosts. Open problems are long sequences, memory for the largest folding models and the lack of independent, community-written comparisons. In late 2026 the ESM line moved to Biohub: ESMC now has a 6B model and ESMFold2 (all-atom, ligands and nucleic acids) replaces ESMFold v1. Open structure predictors (Boltz, Chai-1, Protenix, OpenFold3) and design models (RFD4-Proteina, Proteina-Complexa, RFdiffusion2) now cover the AlphaFold3 workflow with permissive licences, but most want more than 16 GB for large complexes. Check licences per checkpoint: ProGen3 and Ankh weights are non-commercial.

## What's still missing

Almost no independent community comparisons exist (most evidence is the makers' own papers). No small open model matches ESM3-style joint sequence-structure-function generation with a clean permissive licence; the 6B ESMC and ESMFold2 do not fit in 16 GB.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AMPLIFY (120M, 350M)](#amplify-120m-350m) | neural-model | 0.8 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [Ankh, Ankh2 and Ankh3](#ankh-ankh2-and-ankh3) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu | CC-BY-NC-SA-4.0 (non-commercial) | maintained |
| [Boltz-1 and Boltz-2 (structure prediction)](#boltz-1-and-boltz-2-structure-prediction) | neural-model | 5.2 GB | ≤16 GB | nvidia, apple, cpu | MIT (code and weights) | active |
| [Chai-1](#chai-1) | neural-model | 16 GB | ≤16 GB | nvidia | Apache-2.0 (code and weights) | maintained |
| [ColabFold (local)](#colabfold-local) | library | ? | ? | nvidia, cpu | MIT code; AlphaFold2 weights CC-BY-4.0 | active |
| [Dayhoff (170M)](#dayhoff-170m) | neural-model | 0.5 GB | ≤16 GB | nvidia, cpu | MIT | active |
| [DSM (Diffusion Sequence Model, 650M)](#dsm-diffusion-sequence-model-650m) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu | other (custom; read the card) | active |
| [ESM Cambrian (ESMC) 300M and 600M](#esm-cambrian-esmc-300m-and-600m) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | Hub cards tag 'mit' and 'other' (third-party notice); earlier announcements described a non-commercial Cambrian licence for some weights, so read the licence file on the exact repo before commercial use | active |
| [ESM++ (Synthyra, small and large)](#esm-synthyra-small-and-large) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | MIT (see ESMC licence caveat on the upstream weights) | active |
| [ESM-2 (8M, 35M, 150M, 650M checkpoints)](#esm-2-8m-35m-150m-650m-checkpoints) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, amd, apple, browser | MIT | maintained |
| [ESM3-open (esm3-sm-open-v1)](#esm3-open-esm3-sm-open-v1) | neural-model | 3.5 GB | ≤16 GB | nvidia, cpu | The EvolutionaryScale model card says MIT; a Hub page seen earlier called it the Cambrian Non-Commercial licence. Treat as unclear and check before commercial use | maintained |
| [ESMC-6B](#esmc-6b) | neural-model | 7 GB | ≤16 GB | nvidia, apple | Hub cards tag 'mit' and 'other'; see the third-party notice in the Biohub esm repo | active |
| [ESMFold2 and ESMFold2-Fast](#esmfold2-and-esmfold2-fast) | neural-model | 14 GB | ≤16 GB | nvidia | MIT (with third-party notice) | active |
| [Foldseek](#foldseek) | classical-method | 4 GB | ≤16 GB | cpu, nvidia | GPL-3.0 | active |
| [gLM2 650M (genomic language model with proteins)](#glm2-650m-genomic-language-model-with-proteins) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [HMMER (profile hidden Markov models)](#hmmer-profile-hidden-markov-models) | classical-method | 2 GB | ≤16 GB | cpu | BSD-3-Clause | maintained |
| [LigandMPNN](#ligandmpnn) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [MMseqs2](#mmseqs2) | classical-method | 4 GB | ≤16 GB | cpu | MIT | active |
| [OpenFold3](#openfold3) | neural-model | 14.5 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [Profluent E1 (150M, 300M, 600M)](#profluent-e1-150m-300m-600m) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu | Code Apache-2.0; weights under a Profluent click-through licence with attribution requirements (permissive for research and commercial use per the makers) | active |
| [ProGen3 (112M to 3B)](#progen3-112m-to-3b) | neural-model | 1 GB | ≤16 GB | nvidia | Weights CC-BY-NC-SA-4.0 (non-commercial); code Apache-2.0 | maintained |
| [ProSST](#prosst) | neural-model | 0.5 GB | ≤16 GB | nvidia, cpu | not stated on the Hub card | maintained |
| [ProstT5](#prostt5) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [Proteina-Complexa (160M)](#proteina-complexa-160m) | neural-model | ? | ? | nvidia | NVIDIA Open Model License (commercial use allowed) | active |
| [ProteinMPNN](#proteinmpnn) | neural-model | 0.5 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [Protenix (and Protenix-Mini)](#protenix-and-protenix-mini) | neural-model | ? | ? | nvidia | Apache-2.0 for released weights; README says Protenix-v2 weights are proprietary and not released | active |
| [ProTrek 650M (community encoder conversion)](#protrek-650m-community-encoder-conversion) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu | unknown; check the repo | maintained |
| [ProtT5-XL-U50 (ProtTrans)](#prott5-xl-u50-prottrans) | neural-model | 3 GB | ≤16 GB | nvidia, cpu | MIT (the ProtTrans repository LICENSE file is MIT; the Hub card does not state it) | maintained |
| [RFD4-Proteina](#rfd4-proteina) | neural-model | 2.1 GB | ≤16 GB | nvidia | BSD-3-Clause | active |
| [RFdiffusion and RFdiffusion2](#rfdiffusion-and-rfdiffusion2) | neural-model | ? | ? | nvidia | RFdiffusion: BSD-style licence file in repo (GitHub does not detect it); RFdiffusion2: BSD-3-Clause | maintained |
| [SaProt 650M (structure-aware)](#saprot-650m-structure-aware) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [BioEmu](#bioemu) | neural-model | 0.2 GB | ≤16 GB | nvidia | MIT | stale |
| [ESMFold v1](#esmfold-v1) | neural-model | 10 GB | ≤16 GB | nvidia, cpu | MIT | superseded |
| [ProGen2 (small, Hub port)](#progen2-small-hub-port) | neural-model | 0.5 GB | ≤16 GB | nvidia, cpu | BSD-3-Clause | stale |
| [ProtGPT2](#protgpt2) | neural-model | 2 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 | stale |

## Entries

### AMPLIFY (120M, 350M)

**neural-model** · by Chandar Lab (Mila / Polytechnique Montreal) · 120M / 350M params · needs about 0.8 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2024 · maintained

- **What it does:** Protein masked language model trained on a curated UniRef100-derived set with a modern transformer; positioned as a cheaper-to-train ESM-2 alternative.
- **Good at:** Small sizes and permissive licence; trained with data-curation emphasis rather than just scale.
- **Weak at:** Custom code on the Hub; smaller ecosystem of fine-tunes than ESM-2.
- **Research note (no link, unverified):** The Hub shows hundreds of thousands of downloads for the 350M model, so it has real use.
- **Links:** [Hugging Face](https://hf.co/chandar-lab/AMPLIFY_350M)

### Ankh, Ankh2 and Ankh3

**neural-model** · by Elnaggar Lab · base about 450M, large about 1.1B, Ankh3 up to a few B params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu · licence: CC-BY-NC-SA-4.0 (non-commercial) · released 2023-01 · maintained

- **What it does:** Encoder-decoder protein language models built for efficiency; the Ankh3 line trains with multi-task objectives.
- **Good at:** Reasonable quality at base size and low compute; useful when you can accept non-commercial terms.
- **Weak at:** Non-commercial licence; the base paper's claims are the authors' own comparisons; a later preprint found Ankh embeddings did not combine well with other embeddings.
- **Research note (no link, unverified):** Papers comparing embedders disagree on a clear winner, and ESM-2 stays easier to run locally.
- **Links:** [Hugging Face](https://hf.co/ElnaggarLab/ankh-base) · [Paper](https://arxiv.org/abs/2301.06568)

### Boltz-1 and Boltz-2 (structure prediction)

**neural-model** · by Boltz (MIT and others) · not stated params · needs about 5.2 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT (code and weights) · released 2024-11 · active

- **What it does:** Open biomolecular structure predictors for proteins, nucleic acids and ligands; Boltz-2 adds a binding-affinity head (see the molecular category).
- **Good at:** Fully permissive licence including weights; runs on CPU or Apple GPU at low speed.
- **Weak at:** Memory grows quickly with sequence length (a 40 GB card failed on a 2100-residue homodimer early on; a low-memory mode followed). On CPU, Boltz 2 needs the --no_trifast flag or folds come out wrong.
- **What people say:** A maintainer replied that it can run on a personal computer but slowly, and that M1 speeds are reasonable. Users report CPU times of minutes to hours.
- **Links:** [Hugging Face](https://huggingface.co/boltz-community/boltz-2) · [Repo](https://github.com/jwohlwend/boltz)
- **Family** (as declared on Hugging Face): others here built on it: [BoltzGen](../science-bio-medical/protein-and-biomolecular-design.md#boltzgen)
- **Discussion:** [1](https://github.com/jwohlwend/boltz/issues/341) · [2](https://github.com/jwohlwend/boltz/issues/17)
- **Popularity:** 4,357 GitHub stars · 19 Hugging Face likes · licence on record: mit
- **Discussions that name it:** [1](https://github.com/jwohlwend/boltz/issues/4) · [2](https://github.com/jwohlwend/boltz/issues/433) · [3](https://github.com/jwohlwend/boltz/issues/570) · [4](https://github.com/jwohlwend/boltz/issues/334)

### Chai-1

**neural-model** · by Chai Discovery · not stated params · needs about 16 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 (code and weights) · released 2024-09 · maintained

- **What it does:** Multi-modal structure predictor for proteins, nucleic acids, ligands and glycans with optional restraints and single-sequence mode.
- **Good at:** Apache-2.0 weights; works without an MSA.
- **Weak at:** The README recommends 40 to 80 GB cards; an A10 or A30 handles smaller complexes and an RTX 4090 has been reported to work. With 16 GB only small complexes fit.
- **What people say:** Users ask whether Chai-1 can run CPU-only and how to supply structural templates for a chain with a known structure. One user reports protein-ligand predictions that differ from RoseTTAFold-All-Atom, and a GPU-cluster user reports failures when the model tries to download its dependency assets over the network.
- **Links:** [Hugging Face](https://huggingface.co/chaidiscovery/chai-1) · [Repo](https://github.com/chaidiscovery/chai-lab)
- **Discussion:** [1](https://github.com/chaidiscovery/chai-lab/issues/19) · [2](https://github.com/chaidiscovery/chai-lab/issues/101) · [3](https://github.com/chaidiscovery/chai-lab/issues/42) · [4](https://github.com/chaidiscovery/chai-lab/issues/318)
- **Popularity:** 2,021 GitHub stars · 26 Hugging Face likes · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Chai-1 enables unified prediction of proteins, small molecules, DNA, RNA, glycosylations, and more.” [source](https://huggingface.co/chaidiscovery/chai-1)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41508197) · [2](https://news.ycombinator.com/item?id=41507728) · [3](https://news.ycombinator.com/item?id=41507689)

### ColabFold (local)

**library** · by Sergey Ovchinnikov, Martin Steinegger and Milot Mirdita · n/a (wraps AlphaFold2 weights) params · memory need unknown · runs on nvidia, cpu · licence: MIT code; AlphaFold2 weights CC-BY-4.0 · released 2021-07 · active

- **What it does:** Fast AlphaFold2 pipeline that replaces the slow database search with MMseqs2 and can be run locally.
- **Good at:** Quick folds of monomers and multimers on one GPU.
- **Weak at:** Large sequences need more than 16 GB; local runs need an MSA server or big databases.
- **What people say:** The standard answer to how most people run folding without a cluster; Colab timeouts are the common complaint.
- **Links:** [Repo](https://github.com/sokrypton/ColabFold)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40162413)
- **Popularity:** 3,009 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/sokrypton/ColabFold/issues/339) · [2](https://github.com/sokrypton/ColabFold/issues/549) · [3](https://github.com/sokrypton/ColabFold/issues/691)

### Dayhoff (170M)

**neural-model** · by Microsoft Research · 170M params · needs about 0.5 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2025-02 · active

- **What it does:** Hybrid attention-state-space protein generator trained on a large atlas of natural and synthetic sequences.
- **Good at:** Small, permissively licensed generative model trained with metagenomic diversity.
- **Weak at:** Little community validation so far; low download count.
- **Research note (no link, unverified):** The card shows only a few thousand downloads.
- **Links:** [Hugging Face](https://hf.co/microsoft/Dayhoff-170m-UR90) · [Paper](https://arxiv.org/abs/2502.12479)

### DSM (Diffusion Sequence Model, 650M)

**neural-model** · by Gleghorn Lab · 653M params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu · licence: other (custom; read the card) · released 2025-06 · active

- **What it does:** Masked-diffusion protein model built on an ESM-style backbone that both embeds and generates sequences.
- **Good at:** One model for generation and embeddings in the ESM weight format.
- **Weak at:** Custom licence; very young.
- **Research note (no link, unverified):** Few downloads.
- **Links:** [Hugging Face](https://hf.co/GleghornLab/DSM_650) · [Paper](https://arxiv.org/abs/2506.08293)

### ESM Cambrian (ESMC) 300M and 600M

**neural-model** · by EvolutionaryScale / Biohub · 333M and 575M on the Hub (the 6B sibling, listed separately, fits in 16 GB only in half precision or lower) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Hub cards tag 'mit' and 'other' (third-party notice); earlier announcements described a non-commercial Cambrian licence for some weights, so read the licence file on the exact repo before commercial use · released 2024-12 · active

- **What it does:** Representation model trained to replace ESM-2 as a drop-in embedding model; the 300M and 600M checkpoints are over-trained small variants released for local inference and fine-tuning.
- **Good at:** Better embeddings than ESM-2 at similar size per the makers; small enough for a consumer GPU or CPU; has a pip package and transformers loading path.
- **Weak at:** Custom code and licence ambiguity; install problems with flash-attn on CPU have been reported; the 6B flagship cannot run in 16 GB.
- **What people say:** The Biohub GitHub issues show users hitting install and loading problems and asking about training data and model access rather than quality. The Hub community tab for the 300M card holds only a pinned community-invite post.
- **Links:** [Hugging Face](https://hf.co/biohub/ESMC-300M) · [Repo](https://github.com/Biohub/esm) · [Paper](https://www.biorxiv.org/content/10.64898/2026.06.03.729735) · [Home](https://evolutionaryscale.ai/blog/esm-cambrian)
- **Discussion:** [1](https://github.com/Biohub/esm/issues/399) · [2](https://github.com/Biohub/esm/issues/296) · [3](https://huggingface.co/biohub/ESMC-300M/discussions/1)
- **Popularity:** 3,040 GitHub stars
- **Discussions that name it:** [1](https://github.com/Biohub/esm/issues/176) · [2](https://github.com/Biohub/esm/issues/165)

### ESM++ (Synthyra, small and large)

**neural-model** · by Synthyra · 333M (small) / 575M (large) params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT (see ESMC licence caveat on the upstream weights) · released 2024 · active

- **What it does:** Faster reimplementation of the ESMC architecture with Hugging Face compatibility and efficient attention.
- **Good at:** Easy transformers loading and fast batched embedding.
- **Weak at:** Custom code; derived from ESMC so the upstream licence question applies.
- **Research note (no link, unverified):** Hub download counts near 600K for each size suggest a lot of pipelines use it as the easy path to ESMC-class embeddings.
- **Links:** [Hugging Face](https://hf.co/Synthyra/ESMplusplus_small)

### ESM-2 (8M, 35M, 150M, 650M checkpoints)

**neural-model** · by Meta FAIR (now hosted under Biohub) · 8M / 35M / 150M / 650M (3B and 15B exist but are too large here) params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, browser · licence: MIT · released 2022 · maintained

- **What it does:** Masked protein language model producing per-residue and per-protein embeddings; the default backbone for protein classifiers, LoRA fine-tunes and mutation scoring.
- **Good at:** Runs on a laptop CPU at the 8M and 35M sizes; works with plain Hugging Face transformers; huge amount of downstream tooling and fine-tunes (localisation, binding sites, secondary structure).
- **Weak at:** Older training data than the newer ESMC and E1 models; no structure input; maximum useful sequence length is limited (about 1,000 residues in common use).
- **What people say:** Hub discussion threads are mostly basic usage questions (maximum sequence length, how to get fixed-size embeddings, whether a CLS token was used in pre-training). The Hub shows tens of millions of downloads for the 8M, 150M and 650M checkpoints, which makes it the de facto starting point.
- **Links:** [Hugging Face](https://hf.co/biohub/esm2_t33_650M_UR50D) · [Repo](https://github.com/Biohub/esm)
- **Discussion:** [1](https://huggingface.co/biohub/esm2_t33_650M_UR50D/discussions/5) · [2](https://huggingface.co/biohub/esm2_t33_650M_UR50D/discussions/4)
- **Popularity:** 3,040 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48434099) · [2](https://news.ycombinator.com/item?id=42319744)

### ESM3-open (esm3-sm-open-v1)

**neural-model** · by EvolutionaryScale / Biohub · 1.4B params · needs about 3.5 GB of memory (estimate) · runs on nvidia, cpu · licence: The EvolutionaryScale model card says MIT; a Hub page seen earlier called it the Cambrian Non-Commercial licence. Treat as unclear and check before commercial use · released 2024-06 · maintained

- **What it does:** Generative multimodal protein model that can complete a protein from partial sequence, structure and function prompts.
- **Good at:** Prompt-based protein design that mixes sequence, structure and function tokens; small enough for one consumer GPU.
- **Weak at:** Viral and select-agent data were removed from training so some design tasks refuse or fail; the open model is the smallest of the family; licence wording is inconsistent.
- **What people say:** The Biohub repo issues show people struggling with partial-structure prompts, HETATM handling and batch training.
- **Links:** [Hugging Face](https://hf.co/biohub/esm3-sm-open-v1) · [Repo](https://github.com/Biohub/esm)
- **Discussion:** [1](https://github.com/Biohub/esm/issues/287) · [2](https://github.com/Biohub/esm/issues/288) · [3](https://github.com/Biohub/esm/issues/260)
- **Popularity:** 3,040 GitHub stars
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Safety is an important part of our model - data related to viruses has been removed from the training dataset, as well as some proteins belonging to organisms on the USDA Select Agents and Toxins list.” [source](https://github.com/Biohub/esm)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40948381) · [2](https://github.com/Biohub/esm/issues/63) · [3](https://github.com/Biohub/esm/issues/89)

### ESMC-6B

**neural-model** · by Biohub (formerly EvolutionaryScale) · 6.35B (80 layers) params · needs about 7 GB of memory (estimate) · runs on nvidia, apple · licence: Hub cards tag 'mit' and 'other'; see the third-party notice in the Biohub esm repo · released 2026-05 · active

- **What it does:** The large Cambrian protein language model; ESMFold2 is trained on top of its frozen weights. Embeddings and variant-effect scoring at the top of the open ESM range.
- **Good at:** Richest open protein embeddings from the ESM line; also has a sparse-autoencoder release for interpretability.
- **Weak at:** About 13 GB in bf16, so it fits a 16 GB card only barely; 8-bit or 4-bit builds are the practical way. Little independent comparison against the 600M model exists.
- **What people say:** Users ask how to pull per-sequence embeddings from ESMC for similarity search or property prediction with a simple linear head. One report says the sequence head fails a basic reconstruction test, returning something other than the input sequence.
- **Links:** [Hugging Face](https://huggingface.co/biohub/ESMC-6B) · [Repo](https://github.com/Biohub/esm)
- **Discussion:** [1](https://github.com/Biohub/esm/issues/176) · [2](https://github.com/Biohub/esm/issues/165) · [3](https://github.com/Biohub/esm/issues/2)
- **Popularity:** 3,040 GitHub stars · 44 Hugging Face likes · 31,304 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “ESMC is based on the transformer architecture.” [source](https://huggingface.co/biohub/ESMC-6B)

### ESMFold2 and ESMFold2-Fast

**neural-model** · by Biohub (formerly EvolutionaryScale) · 6.58B params · needs about 14 GB of memory (estimate) · runs on nvidia · licence: MIT (with third-party notice) · released 2026-05 · active

- **What it does:** All-atom structure predictor trained on the frozen ESMC 6B model. Handles proteins, small molecules, DNA, RNA and modified residues from a single sequence, with optional MSA input; the Fast variant is single-sequence only and tuned for speed.
- **Good at:** Single-sequence prediction without an MSA search, so it is quick; confidence outputs (pLDDT, pAE, pTM, ipTM) included.
- **Weak at:** The weights alone are about 13 GB in bf16, so only a 16 GB card with short sequences works; longer complexes need more. Brand new, little community mileage.
- **What people say:** A reported concern is that ESMFold2 assigns high pLDDT confidence to disordered regions of proteins. The report compares its output against AlphaFold2 and AlphaFold3 on disordered proteins.
- **Links:** [Hugging Face](https://huggingface.co/biohub/ESMFold2) · [Repo](https://github.com/Biohub/esm) · [Paper](https://www.biorxiv.org/content/10.64898/2026.06.03.729735)
- **Discussion:** [1](https://github.com/Biohub/esm/issues/326)
- **Popularity:** 3,040 GitHub stars · 70 Hugging Face likes · 201,829 recent downloads · licence on record: mit
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Dataset biases: The model may reflect biases present in the training data (PDB, AFDB), including over-representation of certain protein families, experimental conditions, or structural classes.” [source](https://huggingface.co/biohub/ESMFold2)

### Foldseek

**classical-method** · by Steinegger Lab · n/a (can call ProstT5) params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: GPL-3.0 · released 2022 · active

- **What it does:** Searches and clusters protein structures by encoding backbones as 3Di letters; can also start from FASTA using ProstT5.
- **Good at:** Structure search at database scale on CPU; optional GPU speed-up; multimer and interface modes.
- **Weak at:** Large databases are RAM-hungry (the full AlphaFold clustered set needs tens to over a hundred GB), so on 16 GB use small databases or the public web server.
- **Research note (no link, unverified):** The README documents memory options and the ProstT5 route.
- **Links:** [Repo](https://github.com/steineggerlab/foldseek)
- **Popularity:** 1,336 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Foldseek enables fast and sensitive comparisons of large protein structure sets, supporting monomer and multimer searches, as well as clustering.” “Fast and accurate protein structure search with Foldseek.” [source](https://github.com/steineggerlab/foldseek)
- **Discussions that name it:** [1](https://github.com/steineggerlab/foldseek/issues/285) · [2](https://github.com/steineggerlab/foldseek/issues/270)

### gLM2 650M (genomic language model with proteins)

**neural-model** · by Tatta Bio · 671M params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2024 · active

- **What it does:** Mixed-modality model trained on metagenomic contigs that reads proteins together with their genomic neighbourhood.
- **Good at:** Captures operon and context signals that single-protein models miss.
- **Weak at:** Custom code; narrower tooling than ESM.
- **Research note (no link, unverified):** Around 140K Hub downloads.
- **Links:** [Hugging Face](https://hf.co/tattabio/gLM2_650M)

### HMMER (profile hidden Markov models)

**classical-method** · by Eddy / Rivas Lab (Harvard) · needs about 2 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 1998 · maintained

- **What it does:** Builds and searches profile HMMs to find remote homologs and assign protein families (the engine behind Pfam).
- **Good at:** Sensitive family detection with well understood statistics; runs in tiny memory.
- **Weak at:** Slower than MMseqs2 for huge searches; no learned embeddings.
- **Research note (no link, unverified):** Still the reference method that new protein language models are compared against in papers.
- **Links:** [Home](http://hmmer.org/)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49921025) · [2](https://news.ycombinator.com/item?id=6596521) · [3](https://news.ycombinator.com/item?id=5880759)

### LigandMPNN

**neural-model** · by Dauparas et al. · small params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2023-11 · maintained

- **What it does:** Sequence-design network like ProteinMPNN that also sees ligands, nucleotides and metals around the pocket.
- **Good at:** Designing pockets that bind small molecules or metals.
- **Weak at:** No push since early 2025; needs a backbone from elsewhere.
- **What people say:** Users report that ligands such as a lanthanum metal or a lysine in the pocket are not always recognised as input, and that installation hits CUDA and tree-module errors. One user reports a bug in how the redesigned-residue list is parsed when multiple lists are supplied.
- **Links:** [Repo](https://github.com/dauparas/LigandMPNN)
- **Discussion:** [1](https://github.com/dauparas/LigandMPNN/issues/23) · [2](https://github.com/dauparas/LigandMPNN/issues/32) · [3](https://github.com/dauparas/LigandMPNN/issues/58) · [4](https://github.com/dauparas/LigandMPNN/issues/17) · [5](https://github.com/dauparas/LigandMPNN/issues/9)
- **Popularity:** 652 GitHub stars · licence on record: MIT

### MMseqs2

**classical-method** · by Steinegger Lab / Soding Lab · needs about 4 GB of memory (estimate) · runs on cpu · licence: MIT · released 2017 · active

- **What it does:** Very fast protein and nucleotide sequence search and clustering; memory is about one byte per residue and the target database can be split to fit a RAM cap.
- **Good at:** Clustering and searching millions of sequences on one machine; static binaries; the engine behind many MSA servers.
- **Weak at:** Alignment-based so it misses remote homologs that language models or profile HMMs can catch.
- **Research note (no link, unverified):** Widely reported as the standard first step before any protein language model pipeline.
- **Links:** [Repo](https://github.com/soedinglab/MMseqs2)
- **Popularity:** 2,185 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=31700588) · [2](https://news.ycombinator.com/item?id=42096484) · [3](https://github.com/soedinglab/MMseqs2/issues/941) · [4](https://github.com/soedinglab/MMseqs2/issues/400)

### OpenFold3

**neural-model** · by OpenFold consortium (AlQuraishi Lab) · not stated params · needs about 14.5 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-10 · active

- **What it does:** Open reproduction of AlphaFold3 trained and released by the OpenFold consortium; current default weights are the OpenBind-0 set.
- **Good at:** Fully open and Apache-2.0; has a low-memory inference mode and ongoing pull requests that cut peak memory.
- **Weak at:** Still labelled a research preview; memory needs for 16 GB cards are not documented in the README.
- **What people say:** Development discussion is about environment setup and peak memory.
- **Links:** [Hugging Face](https://huggingface.co/OpenFold/OpenFold3) · [Repo](https://github.com/aqlaboratory/openfold-3)
- **Discussion:** [1](https://github.com/aqlaboratory/openfold-3/pull/321)
- **Popularity:** 940 GitHub stars · 61 Hugging Face likes · licence on record: apache-2.0

### Profluent E1 (150M, 300M, 600M)

**neural-model** · by Profluent · 150M / 274M (300m) / 600M params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu · licence: Code Apache-2.0; weights under a Profluent click-through licence with attribution requirements (permissive for research and commercial use per the makers) · released 2025-11 · active

- **What it does:** Retrieval-augmented protein encoder: it can embed a sequence on its own or with homologous sequences prepended as context, designed as a drop-in for ESM models.
- **Good at:** Retrieval mode lets you inject homologs instead of retraining; three small sizes; code supports CPU and GPU.
- **Weak at:** Recommends BF16 Ampere-class GPUs and flash-attn for speed; custom licence and attribution duty; young project with few third-party write-ups.
- **What people say:** Praised as an impressive model. Installation is limited by a hard Python 3.12-only requirement in pyproject.toml. Questions have come up about the role of the 1 and 2 tokens beyond bos/eos, and whether the training code will be released.
- **Links:** [Hugging Face](https://hf.co/Profluent-Bio/E1-300m) · [Repo](https://github.com/Profluent-AI/E1) · [Paper](https://www.biorxiv.org/content/10.1101/2025.11.12.688125.full.pdf) · [Home](https://www.profluent.bio/showcase/e1)
- **Discussion:** [1](https://github.com/Profluent-AI/E1/issues/8) · [2](https://github.com/Profluent-AI/E1/issues/3) · [3](https://github.com/Profluent-AI/E1/issues/2)
- **Popularity:** 116 GitHub stars

### ProGen3 (112M to 3B)

**neural-model** · by Profluent · 112M, 219M, 339M, 762M, 1B, 3B params · needs about 1 GB of memory (estimate) · runs on nvidia · licence: Weights CC-BY-NC-SA-4.0 (non-commercial); code Apache-2.0 · released 2025-03 · maintained

- **What it does:** Sparse protein language model family that generates new protein sequences, with a range of sizes small enough for one consumer GPU.
- **Good at:** Sequence generation and likelihood scoring across a scaling ladder of open sizes.
- **Weak at:** Non-commercial weights; the repo has had no push since mid 2025.
- **What people say:** Users report installation trouble with the megablocks and flash-attn dependencies under uv on Linux. Others ask for a fine-tuning package like the one ProGen2 has, and report that batched logits differ from unbatched runs of the 3B model.
- **Links:** [Hugging Face](https://huggingface.co/Profluent-Bio/progen3-3b) · [Repo](https://github.com/Profluent-AI/progen3)
- **Discussion:** [1](https://github.com/Profluent-AI/progen3/issues/3) · [2](https://github.com/Profluent-AI/progen3/issues/7) · [3](https://github.com/Profluent-AI/progen3/issues/6)
- **Popularity:** 116 GitHub stars · 2 Hugging Face likes · 1,828 recent downloads · licence on record: cc-by-nc-sa-4.0

### ProSST

**neural-model** · by AI4Protein · 117M params · needs about 0.5 GB of memory (estimate) · runs on nvidia, cpu · licence: not stated on the Hub card · released 2024-07 · maintained

- **What it does:** Structure-aware protein language model that quantises local structure into tokens, aimed at zero-shot mutation-effect scoring.
- **Good at:** Small enough for CPU or a modest GPU; targets mutation effects.
- **Weak at:** Custom code; no licence stated; modest community.
- **Research note (no link, unverified):** The Hub shows a couple hundred thousand downloads for the 2048-codebook model.
- **Links:** [Hugging Face](https://hf.co/AI4Protein/ProSST-2048)

### ProstT5

**neural-model** · by Rostlab (TU Munich) · about 3B (half-precision build available) params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2023 · maintained

- **What it does:** Translates between amino-acid sequences and Foldseek 3Di structure strings, so you can get structure-like tokens without a folding step.
- **Good at:** Lets Foldseek search from sequences alone; works on CPU or GPU.
- **Weak at:** 3Di strings are an approximation of structure; large batches are slow without a GPU.
- **Research note (no link, unverified):** The Foldseek README documents ProstT5 as the way to build a structural database straight from FASTA, which is how most people meet it.
- **Links:** [Hugging Face](https://hf.co/Rostlab/ProstT5)

### Proteina-Complexa (160M)

**neural-model** · by NVIDIA · 160M params · memory need unknown · runs on nvidia · licence: NVIDIA Open Model License (commercial use allowed) · released 2026-03 · active

- **What it does:** Generative model that designs fully atomistic protein binders to protein or small-molecule targets and can scaffold enzyme motifs.
- **Good at:** Binder design to ligand targets as well as proteins; small checkpoint.
- **Weak at:** NVIDIA licence, not an OSI licence; limited community tooling beyond the official repo.
- **Research note (no link, unverified):** Official repo only.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/NV-Proteina-Complexa-Protein-Target-160M-v1) · [Repo](https://github.com/NVIDIA-Digital-Bio/Proteina-Complexa)
- **Popularity:** 473 GitHub stars · 8 Hugging Face likes · 1,700 recent downloads · licence on record: other

### ProteinMPNN

**neural-model** · by Baker Lab (Institute for Protein Design) · about 1.7M params · needs about 0.5 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2022 · maintained

- **What it does:** Given a protein backbone, proposes amino-acid sequences likely to fold into it; includes CA-only and fixed-position options.
- **Good at:** Tiny and fast; the standard sequence-design step after backbone generation.
- **Weak at:** Needs a backbone as input; fixed-position and chain options confuse users; the default random seed is not reported.
- **What people say:** The issue tracker is full of usage questions: chain and fixed-position JSON options not behaving as expected, unclear sampling modes, a request to print the effective seed.
- **Links:** [Repo](https://github.com/dauparas/ProteinMPNN)
- **Discussion:** [1](https://github.com/dauparas/ProteinMPNN/issues/154) · [2](https://github.com/dauparas/ProteinMPNN/issues/148) · [3](https://github.com/dauparas/ProteinMPNN/issues/149)
- **Popularity:** 1,926 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=35381263) · [2](https://news.ycombinator.com/item?id=50636522) · [3](https://github.com/dauparas/ProteinMPNN/issues/3) · [4](https://github.com/dauparas/ProteinMPNN/issues/54)

### Protenix (and Protenix-Mini)

**neural-model** · by ByteDance · about 464M (v2); Mini is smaller params · memory need unknown · runs on nvidia · licence: Apache-2.0 for released weights; README says Protenix-v2 weights are proprietary and not released · released 2024-11 · active

- **What it does:** AlphaFold3-style open reproduction with lightweight Mini variants that cut inference cost.
- **Good at:** Permissive licence and active development; Mini variants target low-cost inference.
- **Weak at:** The newest model (v2) is not released; memory needs of released models are not stated in the README.
- **What people say:** Issues discuss kernel choices (cuEquivariance vs DeepSpeed) and long-RNA inference settings.
- **Links:** [Repo](https://github.com/bytedance/Protenix)
- **Discussion:** [1](https://github.com/bytedance/Protenix/issues/163)
- **Popularity:** 2,131 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/bytedance/Protenix/issues/265) · [2](https://github.com/bytedance/Protenix/issues/186)

### ProTrek 650M (community encoder conversion)

**neural-model** · by Westlake University (conversion by community user) · 650M params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu · licence: unknown; check the repo · released 2025 · maintained

- **What it does:** Contrastive protein encoder that links sequence, structure and text so you can search proteins with natural-language queries.
- **Good at:** Text-to-protein and protein-to-text retrieval.
- **Weak at:** Only a community conversion of the encoder was found on the Hub; licence unclear.
- **Research note (no link, unverified):** The conversion has under a thousand downloads.
- **Links:** [Hugging Face](https://hf.co/yosshstd/ProTrek_650M_UniRef50_protein_encoder)
- **Family** (as declared on Hugging Face): fine-tuned from [westlake-repl/ProTrek_650M](https://huggingface.co/westlake-repl/ProTrek_650M)

### ProtT5-XL-U50 (ProtTrans)

**neural-model** · by Rostlab (TU Munich) · about 3B full, encoder-only half-precision build about 1.2B params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT (the ProtTrans repository LICENSE file is MIT; the Hub card does not state it) · released 2021 · maintained

- **What it does:** T5-based protein language model; the encoder half is widely used for per-protein embeddings.
- **Good at:** Strong, long-standing choice for per-protein embeddings; half-precision encoder-only build is small enough for 16 GB cards.
- **Weak at:** Slower and heavier than ESM-2 at equal quality; no licence stated on the Hub card.
- **What people say:** Discussion threads read are housekeeping (tokenizer config, a load error, safetensors request). The half-precision encoder-only build has several hundred thousand downloads, which shows that is the variant people actually run.
- **Links:** [Hugging Face](https://hf.co/Rostlab/prot_t5_xl_uniref50)
- **Discussion:** [1](https://huggingface.co/Rostlab/prot_t5_xl_uniref50/discussions/2)

### RFD4-Proteina

**neural-model** · by Baker Lab with NVIDIA · 436M params · needs about 2.1 GB of memory (estimate) · runs on nvidia · licence: BSD-3-Clause · released 2026-10 · active

- **What it does:** Flow-matching model that designs protein sequence and all-atom structure together, conditioned on a binding target, enzyme motif, ligand or other context (including nucleic-acid and glycan targets).
- **Good at:** Joint sequence and structure design with rich conditioning; permissive licence.
- **Weak at:** Memory needs for long targets are not stated on the card; a hosted Studio demo exists, which hints that people expect to run it on a GPU.
- **Research note (no link, unverified):** Very new, so there is no real forum record; the repo already has several hundred stars.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/RFD4-Proteina) · [Repo](https://github.com/RosettaCommons/RFD4-Proteina) · [Home](https://rfd4-proteina.org/)
- **Popularity:** 640 GitHub stars · 55 Hugging Face likes · 46,319 recent downloads · licence on record: bsd-3-clause
- **How it works, from the project's page** (picked by a model, not rewritten): “RFD4-Proteína is a flow-matching model for biomolecular design.” “It generates protein sequences and all-atom structures together, conditioned on the molecular context you want to preserve: a binding target, an enzyme motif, a ligand, or selected structural features.” [source](https://huggingface.co/nvidia/RFD4-Proteina)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It generates protein sequences and all-atom structures together, conditioned on the molecular context you want to preserve: a binding target, an enzyme motif, a ligand, or selected structural features.” [source](https://huggingface.co/nvidia/RFD4-Proteina)

### RFdiffusion and RFdiffusion2

**neural-model** · by Baker Lab (RosettaCommons) · not stated params · memory need unknown · runs on nvidia · licence: RFdiffusion: BSD-style licence file in repo (GitHub does not detect it); RFdiffusion2: BSD-3-Clause · released 2023-03 · maintained

- **What it does:** Diffusion models that generate protein backbones for binders, symmetric assemblies and enzyme active sites, later fed to ProteinMPNN or LigandMPNN for sequences.
- **Good at:** The standard open starting point for backbone design.
- **Weak at:** Heavy install; v1 is largely superseded by the newer RFD4-Proteina and RFdiffusion2.
- **What people say:** The Ask HN thread on computational-biology tooling notes people mostly run RFdiffusion, AlphaFold and ESMFold from Colab notebooks that time out often.
- **Links:** [Repo](https://github.com/RosettaCommons/RFdiffusion)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40162413)
- **Popularity:** 3,159 GitHub stars
- **Discussions that name it:** [1](https://github.com/RosettaCommons/RFdiffusion/issues/14) · [2](https://github.com/RosettaCommons/RFdiffusion/issues/359) · [3](https://github.com/RosettaCommons/RFdiffusion/issues/206) · [4](https://github.com/RosettaCommons/RFdiffusion/issues/103)

### SaProt 650M (structure-aware)

**neural-model** · by Westlake University (westlake-repl) · 650M params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2023 · maintained

- **What it does:** Protein language model whose tokens combine each residue with a Foldseek 3Di structure letter, so it reads sequence and local structure together.
- **Good at:** Mutation-effect and function tasks where structure helps; uses ordinary ESM-style loading.
- **Weak at:** Needs a predicted or experimental structure plus Foldseek to build inputs; extra preprocessing step.
- **Research note (no link, unverified):** Over a million Hub downloads show it is a common choice in mutation-scoring pipelines.
- **Links:** [Hugging Face](https://hf.co/westlake-repl/SaProt_650M_AF2)

### BioEmu

**neural-model** · by Microsoft Research · not stated params · needs about 0.2 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2025-02 · stale

- **What it does:** Generative model that samples the ensemble of shapes a protein takes at equilibrium, a cheap stand-in for long molecular dynamics runs.
- **Good at:** Thousands of structures per hour per GPU, according to the repo.
- **Weak at:** The GitHub repo is archived.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/bioemu) · [Repo](https://github.com/microsoft/bioemu)
- **Popularity:** 899 GitHub stars · 25 Hugging Face likes · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “BioEmu is a large-scale deep learning model for efficient prediction of biomolecular equilibrium structure ensembles.” “Biomolecular Emulator (BioEmu) is a deep learning model that, given a protein sequence, can sample thousands of statistically independent structures from the protein structure ensemble per hour on a single graphics processing unit.” “The model is used for predicting diverse protein structures that emulate the thermodynamic ensemble (i.e., Boltzmann distribution) given an amino acid sequence.” [source](https://huggingface.co/microsoft/bioemu)
- **When to use it, from the project's page** (picked by a model, not rewritten): “The BioEmu model is intended for prediction of protein equilibrium structure ensembles.” [source](https://huggingface.co/microsoft/bioemu)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The current model has low prediction quality for protein-protein interactions, including multi-chain proteins, and does not feature explicit interactions with other chemical entities like small molecules.” [source](https://huggingface.co/microsoft/bioemu)

### ESMFold v1

**neural-model** · by Meta FAIR (now hosted under Biohub) · about 3B language-model trunk plus folding head params · needs about 10 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2022 · superseded

- **What it does:** Predicts a protein 3D structure from a single sequence with no multiple sequence alignment, using an ESM-2 language model inside. Biohub now ships ESMFold2 (listed below) for all-atom prediction including ligands, DNA and RNA; v1 stays useful because it is smaller and needs no MSA.
- **Good at:** Very fast single-sequence folding; one transformers class (EsmForProteinFolding); useful for screening thousands of designed sequences.
- **Weak at:** Memory grows quickly with sequence length so long proteins exceed 16 GB; lower quality than MSA-based tools on hard natural proteins; a newer ESMFold2 on a 6B backbone does not fit.
- **What people say:** Hub spaces and downloads (over a hundred million) show it is embedded in many pipelines. The Biohub issues list shows ESMFold2 reports (ligand naming, precomputed hidden states) rather than ESMFold v1 complaints.
- **Links:** [Hugging Face](https://hf.co/biohub/esmfold_v1) · [Repo](https://github.com/Biohub/esm)
- **Discussion:** [1](https://github.com/Biohub/esm/issues/421) · [2](https://github.com/Biohub/esm/issues/420)
- **Popularity:** 3,040 GitHub stars

### ProGen2 (small, Hub port)

**neural-model** · by Salesforce Research (Hub port by hugohrban) · 151M (small); larger sizes exist params · needs about 0.5 GB of memory (estimate) · runs on nvidia, cpu · licence: BSD-3-Clause · released 2022-06 · stale

- **What it does:** Autoregressive protein generator that continues a sequence prompt; also scores sequence likelihood.
- **Good at:** Generating protein-like sequences and likelihood scoring with a permissive licence.
- **Weak at:** Older; custom code; the original repo ships no local-run instructions in its README.
- **Research note (no link, unverified):** The community Hub port has a few hundred thousand downloads, indicating it is still used as a generative baseline.
- **Links:** [Hugging Face](https://hf.co/hugohrban/progen2-small) · [Repo](https://github.com/salesforce/progen) · [Paper](https://arxiv.org/abs/2206.13517)
- **Popularity:** 709 GitHub stars · licence on record: BSD-3-Clause

### ProtGPT2

**neural-model** · by Noelia Ferruz lab · 738M params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 · released 2022 · stale

- **What it does:** GPT-2 style generator that writes novel protein sequences that look like natural ones.
- **Good at:** Loads as a normal transformers text-generation model; a classic baseline for de novo sequence generation.
- **Weak at:** Superseded by structure-conditioned design tools; no conditioning on function.
- **Research note (no link, unverified):** Roughly two million Hub downloads show lasting use as a baseline.
- **Links:** [Hugging Face](https://hf.co/nferruz/ProtGPT2)

## Where to watch

- Biohub (formerly facebookresearch/esm and EvolutionaryScale)
- Profluent-AI on GitHub and Profluent-Bio on Hugging Face
- chandar-lab (AMPLIFY)
- Rostlab and ElnaggarLab on Hugging Face
- steineggerlab (Foldseek, MMseqs2, ProstT5 users)
- ProteinGym benchmark repository for new mutation-effect models
- r/bioinformatics and r/proteomics
- bioRxiv bioinformatics feed
- huggingface.co/biohub
- github.com/RosettaCommons
- github.com/jwohlwend/boltz
- github.com/aqlaboratory/openfold-3
- r/bioinformatics
