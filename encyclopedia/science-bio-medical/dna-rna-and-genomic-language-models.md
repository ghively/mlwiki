# DNA, RNA and genomic language models

*Family: [Science, bio & medical](README.md) · 18 entries · maturity: moving-fast · researched 2026-12-02*

Models trained on nucleotide sequences that embed genomes, predict regulatory function or variant effect, and in some cases generate new DNA.

**Uses:** Predicting regulatory activity or variant effects from sequence; Embedding DNA for downstream classifiers; Scoring mutations in coding and non-coding regions; Generating synthetic genomic sequence; RNA structure and function prediction

## State of play

Encoder models such as DNABERT-2, Nucleotide Transformer and GENA-LM are the practical start for classification tasks, while long-context state-space models (HyenaDNA, Caduceus) and the Evo family cover very long sequences and generation. Evo 2 is open under Apache-2.0 but only the 7B build runs without Hopper FP8 hardware, which excludes most consumer cards. Several large models have restrictive licences (Nucleotide Transformer is non-commercial; NTv3 is gated). Practitioners warn that gains over simple baselines are task dependent, and reproduction of published fine-tuning results is a recurring complaint. RNA-specific models (RiNALMo, RNA-FM) and classic folding software remain the standard for RNA.

## What's still missing

No strong open DNA model fits a 16 GB consumer card without Hopper FP8 other than the 7B Evo 2 build; many reproducibility complaints. AlphaGenome is API-only or non-commercial, so it is left out. No Reddit or HN threads were read for this pass.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Borzoi](#borzoi) | neural-model | 6 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [Caduceus](#caduceus) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [DNABERT-2](#dnabert-2) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | maintained |
| [Enformer (PyTorch)](#enformer-pytorch) | neural-model | 8 GB | ≤16 GB | nvidia | MIT (PyTorch port) | maintained |
| [Evo 2](#evo-2) | neural-model | 15 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [GENA-LM](#gena-lm) | neural-model | 3 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [Genos](#genos) | neural-model | 4 GB | ≤16 GB | nvidia | MIT | active |
| [GPN](#gpn) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [HyenaDNA](#hyenadna) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | BSD-3-Clause | maintained |
| [MultiMolecule](#multimolecule) | library | 1 GB | ≤16 GB | cpu, nvidia | AGPL-3.0 | active |
| [NTv3](#ntv3) | neural-model | 5 GB | ≤16 GB | nvidia | gated (custom licence; check card) | active |
| [Nucleotide Transformer v2](#nucleotide-transformer-v2) | neural-model | 3 GB | ≤16 GB | cpu, nvidia | CC-BY-NC-SA-4.0 (non-commercial) | maintained |
| [OmniGenome](#omnigenome) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [RiNALMo](#rinalmo) | neural-model | 4 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [ViennaRNA](#viennarna) | classical-method | 1 GB | ≤16 GB | cpu | custom permissive (non-SPDX; see repo) | active |
| [DNABERT (v1)](#dnabert-v1) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | superseded |
| [Evo (v1)](#evo-v1) | neural-model | 15 GB | ≤16 GB | nvidia | Apache-2.0 | superseded |
| [RNA-FM](#rna-fm) | neural-model | 3 GB | ≤16 GB | cpu, nvidia | MIT | stale |

## Entries

### Borzoi

**neural-model** · by Calico · ~186M params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2023 · maintained

- **What it does:** Predicts RNA-seq coverage and regulatory tracks from 524 kb of DNA, useful for variant effects.
- **Good at:** Gene expression and splicing effect prediction
- **Weak at:** Needs a GPU for long windows; PyTorch ports are community made
- **What people say:** In a thread about AlphaGenome, Borzoi is described as the prior state of the art that AlphaGenome barely improved on. A GitHub user asked how the clip_soft values in the targets file apply to non-RNA-seq assays such as ATAC, ChIP and CAGE.
- **Links:** [Hugging Face](https://huggingface.co/johahi/borzoi-replicate-0) · [Repo](https://github.com/calico/borzoi)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49614889) · [2](https://news.ycombinator.com/item?id=49615722) · [3](https://github.com/calico/borzoi/issues/57)
- **Popularity:** 272 GitHub stars · 2 Hugging Face likes · 17,560 recent downloads · licence on record: cc-by-4.0
- **Discussions that name it:** [1](https://github.com/calico/borzoi/issues/40)

### Caduceus

**neural-model** · by Kuleshov group (Cornell) · ~8M params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-02 · maintained

- **What it does:** Bi-directional, reverse-complement-equivariant Mamba DNA models with 131k context.
- **Good at:** Long-range variant effect on a small GPU
- **Weak at:** Users report difficulty reproducing published fine-tuning and high storage needs for VEP embedding
- **What people say:** The tracker is mostly reproducibility questions: NaN loss on Genomic Benchmark and big embedding files.
- **Links:** [Hugging Face](https://huggingface.co/kuleshov-group/caduceus-ps_seqlen-131k_d_model-256_n_layer-16) · [Repo](https://github.com/kuleshov-group/caduceus)
- **Discussion:** [1](https://github.com/kuleshov-group/caduceus/issues/37) · [2](https://github.com/kuleshov-group/caduceus/issues/34)
- **Popularity:** 256 GitHub stars · 14 Hugging Face likes · 5,352 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/kuleshov-group/caduceus/issues/16)

### DNABERT-2

**neural-model** · by MAGICS Lab · 117M params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2023-06 · maintained

- **What it does:** BERT-style DNA model using byte-pair encoding rather than fixed k-mers so it is smaller and quicker.
- **Good at:** Genomic classification fine-tuning on a modest GPU
- **Weak at:** Context length is short; flash-attention install can fail (a no-flash port exists)
- **What people say:** Users hit Triton flash-attention errors and compilation failures, CUDA out-of-memory errors when fine-tuning on long sequences, and got different embeddings for the same sequence on repeated runs.
- **Links:** [Hugging Face](https://huggingface.co/zhihan1996/DNABERT-2-117M) · [Repo](https://github.com/MAGICS-LAB/DNABERT_2)
- **Discussion:** [1](https://github.com/MAGICS-LAB/DNABERT_2/issues/19) · [2](https://github.com/MAGICS-LAB/DNABERT_2/issues/57) · [3](https://github.com/MAGICS-LAB/DNABERT_2/issues/90) · [4](https://github.com/MAGICS-LAB/DNABERT_2/issues/91)
- **Popularity:** 521 GitHub stars · 115 Hugging Face likes · 140,286 recent downloads · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “DNABERT-2 is a transformer-based genome foundation model trained on multi-species genome.” [source](https://huggingface.co/zhihan1996/DNABERT-2-117M)
- **Discussions that name it:** [1](https://github.com/MAGICS-LAB/DNABERT_2/issues/11)

### Enformer (PyTorch)

**neural-model** · by DeepMind / lucidrains port · not stated params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: MIT (PyTorch port) · released 2021 · maintained

- **What it does:** Predicts gene expression tracks from 200 kb of DNA with attention.
- **Good at:** Regulatory variant effect prediction
- **Weak at:** Older, superseded by Borzoi in many uses
- **What people say:** A discussion credits Enformer as the first genuinely decent sequence-to-function model, developed mainly by Ziga Avsec. A commenter notes that Enformer shipped both weights and source, which argues for a weight release for later fine-tuning. A GitHub user of the PyTorch port could not reproduce the claimed results when training it.
- **Links:** [Repo](https://github.com/lucidrains/enformer-pytorch)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49614993) · [2](https://news.ycombinator.com/item?id=44393520) · [3](https://github.com/lucidrains/enformer-pytorch/issues/28)
- **Popularity:** 577 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/lucidrains/enformer-pytorch/issues/16) · [2](https://github.com/lucidrains/enformer-pytorch/issues/32)

### Evo 2

**neural-model** · by Arc Institute · 1B, 7B, 20B, 40B params · needs about 15 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-02 · active

- **What it does:** Genome-scale language model trained on DNA from all domains of life with up to 1M-token context; can score variants and generate sequence.
- **Good at:** Variant effect scoring, long-range genome modelling, sequence generation
- **Weak at:** The 1B, 20B and 40B builds require Hopper-class FP8 hardware; the 7B is the only one that fits a 16 GB-class card
- **What people say:** GitHub issues show users unable to run on GPUs with compute capability 8.9 and asking about BF16 precision problems. The 40B model needs multiple H100s.
- **Links:** [Hugging Face](https://huggingface.co/arcinstitute/evo2_7b) · [Repo](https://github.com/ArcInstitute/evo2)
- **Discussion:** [1](https://github.com/ArcInstitute/evo2/issues/14) · [2](https://github.com/ArcInstitute/evo2/issues/74)
- **Popularity:** 4,342 GitHub stars · 88 Hugging Face likes · 1,714 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/ArcInstitute/evo2/issues/21) · [2](https://github.com/ArcInstitute/evo2/issues/157)

### GENA-LM

**neural-model** · by AIRI Institute · ~135M to ~330M params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023 · maintained

- **What it does:** BERT and BigBird models for human DNA with longer contexts (up to about 36 kb).
- **Good at:** Longer-context human genome classification
- **Weak at:** Mostly human genome
- **What people say:** A GitHub user calls the repo great and beginner friendly for DNA sequence work. Other issues ask for the pretraining and tokenizer code, report that the BigBird variant trains much slower than the standard transformer, report DeepSpeed sparse-attention install failures, and report running out of memory when training the BPE tokenizer on a large multi-species dataset.
- **Links:** [Hugging Face](https://huggingface.co/AIRI-Institute/gena-lm-bert-base-t2t) · [Repo](https://github.com/AIRI-Institute/GENA_LM)
- **Discussion:** [1](https://github.com/AIRI-Institute/GENA_LM/issues/3) · [2](https://github.com/AIRI-Institute/GENA_LM/issues/22) · [3](https://github.com/AIRI-Institute/GENA_LM/issues/23) · [4](https://github.com/AIRI-Institute/GENA_LM/issues/12) · [5](https://github.com/AIRI-Institute/GENA_LM/issues/14)
- **Popularity:** 235 GitHub stars · 4 Hugging Face likes · 1,098 recent downloads · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “GENA-LM is a Family of Open-Source Foundational Models for Long DNA Sequences.” “GENA-LM models are transformer masked language models trained on human DNA sequence.” [source](https://huggingface.co/AIRI-Institute/gena-lm-bert-base-t2t)

### Genos

**neural-model** · by BGI-Research · 1.2B, 10B params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2025-10 · active

- **What it does:** Human-genome foundation models from BGI with a 1.2B open model that fits consumer GPUs.
- **Good at:** Human genomic embedding
- **Weak at:** New with a small community
- **Research note (no link, unverified):** Download counts are in the low hundreds.
- **Links:** [Hugging Face](https://huggingface.co/BGI-HangzhouAI/Genos-1.2B)
- **Popularity:** 22 Hugging Face likes · 143 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “Genos, as a foundational model in the field of human genomics, trained on hundreds of high-quality genome reference data, has achieved the ability to contextually model human genome sequences up to millions of base pairs.” “Through single-base resolution learning, this model possesses the capability to identify hidden deep sequence patterns and functional features within genomes, providing scientists with a new research method that connects genetic information with life activities.” [source](https://huggingface.co/BGI-HangzhouAI/Genos-1.2B)

### GPN

**neural-model** · by Song lab (Berkeley) · not stated params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022 · maintained

- **What it does:** Genomic pre-trained network for scoring variant effects in plant and other genomes.
- **Good at:** Variant effect scoring in non-human genomes
- **Weak at:** Narrow species focus
- **Research note (no link, unverified):** Repo is current; follow-ups such as GPN-MSA exist.
- **Links:** [Repo](https://github.com/songlab-cal/gpn)
- **Popularity:** 390 GitHub stars · licence on record: MIT

### HyenaDNA

**neural-model** · by HazyResearch / Stanford · 0.45M to 54M params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-3-Clause · released 2023-11 · maintained

- **What it does:** Tiny long-context DNA models using Hyena operators that read up to 1M nucleotides at single-base resolution.
- **Good at:** Very long context on a single GPU, single-nucleotide tokenisation
- **Weak at:** Small models so limited capacity; fine-tuning results vary
- **What people say:** Discussion points to HyenaDNA as a long-context DNA model worth looking at, and a paper on its single-nucleotide long-range modeling is cited as a source of useful techniques. One GitHub user found the Docker image was missing git-lfs and converted it to Singularity to run on an HPC cluster.
- **Links:** [Hugging Face](https://huggingface.co/LongSafari/hyenadna-large-1m-seqlen-hf) · [Repo](https://github.com/HazyResearch/hyena-dna)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40101143) · [2](https://news.ycombinator.com/item?id=39355103) · [3](https://github.com/HazyResearch/hyena-dna/issues/14)
- **Popularity:** 812 GitHub stars · 27 Hugging Face likes · 1,389 recent downloads · licence on record: bsd-3-clause
- **How it works, from the project's page** (picked by a model, not rewritten): “HyenaDNA is a long-range genomic foundation model pretrained on context lengths of up to 1 million tokens at single nucleotide resolution.” [source](https://huggingface.co/LongSafari/hyenadna-large-1m-seqlen-hf)
- **Discussions that name it:** [1](https://github.com/HazyResearch/hyena-dna/issues/34) · [2](https://github.com/HazyResearch/hyena-dna/issues/20)

### MultiMolecule

**library** · by MultiMolecule · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: AGPL-3.0 · released 2024 · active

- **What it does:** Library that wraps many DNA, RNA and protein models in a Hugging Face compatible form.
- **Good at:** One interface to many biomolecular language models
- **Weak at:** AGPL licence limits closed use
- **Research note (no link, unverified):** Updated frequently.
- **Links:** [Repo](https://github.com/multimolecule/multimolecule)
- **Popularity:** 59 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://github.com/MultiMolecule/multimolecule/issues/12) · [2](https://github.com/MultiMolecule/multimolecule/issues/6) · [3](https://github.com/MultiMolecule/multimolecule/issues/4) · [4](https://github.com/MultiMolecule/multimolecule/issues/13) · [5](https://github.com/MultiMolecule/multimolecule/issues/14)

### NTv3

**neural-model** · by InstaDeep · 650M params · needs about 5 GB of memory (estimate) · runs on nvidia · licence: gated (custom licence; check card) · released 2025-12 · active

- **What it does:** Third-generation Nucleotide Transformer with longer context and a pre-trained 650M model.
- **Good at:** Longer-context genomic embedding
- **Weak at:** Gated access; less open than v2
- **Research note (no link, unverified):** Auto-gated on HF.
- **Links:** [Hugging Face](https://huggingface.co/InstaDeepAI/NTv3_650M_pre)
- **Popularity:** 16 Hugging Face likes · 12,467 recent downloads · licence on record: other

### Nucleotide Transformer v2

**neural-model** · by InstaDeep · 50M to 500M (2.5B v1) params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-NC-SA-4.0 (non-commercial) · released 2023-07 · maintained

- **What it does:** Encoder language models over DNA 6-mers trained on many species, used for embeddings and fine-tuning.
- **Good at:** Regulatory element classification, embeddings
- **Weak at:** Non-commercial licence; gains over simple baselines vary by task
- **What people say:** Users report that the inference notebook fails unless the input length is divisible by a power of two set by the model's pooling layers, and that the 2B5 models threw errors while the smaller models worked. One noted that the example training CSV link is invalid.
- **Links:** [Hugging Face](https://huggingface.co/InstaDeepAI/nucleotide-transformer-v2-500m-multi-species) · [Repo](https://github.com/instadeepai/nucleotide-transformer)
- **Discussion:** [1](https://github.com/instadeepai/nucleotide-transformer/issues/66) · [2](https://github.com/instadeepai/nucleotide-transformer/issues/4) · [3](https://github.com/instadeepai/nucleotide-transformer/issues/104)
- **Popularity:** 945 GitHub stars · 34 Hugging Face likes · 15,594 recent downloads · licence on record: cc-by-nc-sa-4.0

### OmniGenome

**neural-model** · by Heng Yang · 52M, 186M, 418M params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024 · maintained

- **What it does:** Genomic foundation models and a benchmark toolkit with RNA structure awareness.
- **Good at:** RNA and DNA tasks including structure-informed ones
- **Weak at:** Small community
- **Research note (no link, unverified):** Modest HF downloads.
- **Links:** [Hugging Face](https://huggingface.co/yangheng/OmniGenome-186M)
- **Popularity:** 1 Hugging Face likes · 3,155 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “OmniGenome is an advanced RNA foundation model that introduces sequence-structure alignment to genomic modeling.” [source](https://huggingface.co/yangheng/OmniGenome-186M)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “OmniGenome is primarily trained on RNA data and its transferability to other genomic data (like human DNA) may require further finetuning.” “While it demonstrates excellent performance in in-silico experiments, in-vivo validation is yet to be performed.” [source](https://huggingface.co/yangheng/OmniGenome-186M)

### RiNALMo

**neural-model** · by LBCB (Zagreb) · 650M params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024 · maintained

- **What it does:** RNA language model for secondary structure, family and function prediction.
- **Good at:** RNA secondary structure generalisation
- **Weak at:** Large for some CPUs
- **What people say:** A GitHub user hit a C compile error (a for-loop declaration in list_to_cuuint64_array) and then a model-call error when running the small inference example.
- **Links:** [Repo](https://github.com/lbcb-sci/RiNALMo)
- **Discussion:** [1](https://github.com/lbcb-sci/RiNALMo/issues/3)
- **Popularity:** 181 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “RiNALMo is the largest RNA language model to date with 650 million parameters pre-trained on 36 million non-coding RNA sequences from several available databases.” [source](https://github.com/lbcb-sci/RiNALMo)
- **When to use it, from the project's page** (picked by a model, not rewritten): “We provide pre-trained RiNALMo weights and fine-tuned weights for three downstream tasks: mean ribosome loading prediction, secondary structure prediction and splice-site prediction.” [source](https://github.com/lbcb-sci/RiNALMo)
- **Discussions that name it:** [1](https://github.com/lbcb-sci/RiNALMo/issues/24) · [2](https://github.com/lbcb-sci/RiNALMo/issues/16) · [3](https://github.com/lbcb-sci/RiNALMo/issues/36) · [4](https://github.com/lbcb-sci/RiNALMo/issues/13)

### ViennaRNA

**classical-method** · by TBI Vienna · needs about 1 GB of memory (estimate) · runs on cpu · licence: custom permissive (non-SPDX; see repo) · released 1994 · active

- **What it does:** Thermodynamic RNA secondary structure prediction and design package.
- **Good at:** Fast, trusted RNA folding and partition functions
- **Weak at:** No learned tertiary structure
- **Research note (no link, unverified):** Still the reference baseline that learned RNA models are compared against.
- **Links:** [Repo](https://github.com/ViennaRNA/ViennaRNA)
- **Popularity:** 446 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “A C code library and several stand-alone programs for the prediction and comparison of RNA secondary structures.” [source](https://github.com/ViennaRNA/ViennaRNA)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=25601020) · [2](https://github.com/ViennaRNA/ViennaRNA/issues/206) · [3](https://github.com/ViennaRNA/ViennaRNA/issues/30) · [4](https://github.com/ViennaRNA/ViennaRNA/issues/207) · [5](https://github.com/ViennaRNA/ViennaRNA/issues/238)

### DNABERT (v1)

**neural-model** · by Ji lab · ~110M params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2021 · superseded

- **What it does:** Original k-mer BERT for DNA.
- **Good at:** Historic baseline
- **Weak at:** Superseded by DNABERT-2
- **Research note (no link, unverified):** Used mainly for comparison.
- **Links:** [Repo](https://github.com/jerryji1993/DNABERT)
- **Popularity:** 784 GitHub stars · licence on record: Apache-2.0

### Evo (v1)

**neural-model** · by Arc Institute / Together · 7B params · needs about 15 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-02 · superseded

- **What it does:** StripedHyena based 7B DNA model trained on prokaryotic and phage genomes with 131k context.
- **Good at:** Prokaryotic sequence modelling and generation
- **Weak at:** Superseded by Evo 2; prokaryote-focused
- **Research note (no link, unverified):** Repo still receives updates; most attention has moved to Evo 2.
- **Links:** [Repo](https://github.com/evo-design/evo)
- **Popularity:** 1,591 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Evo uses the StripedHyena architecture to enable modeling of sequences at a single-nucleotide, byte-level resolution with near-linear scaling of compute and memory relative to context length.” [source](https://github.com/evo-design/evo)

### RNA-FM

**neural-model** · by ml4bio · not stated params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022 · stale

- **What it does:** RNA foundation model used for structure and function prediction.
- **Good at:** Embeddings for ncRNA tasks
- **Weak at:** Repo not updated since 2025
- **Research note (no link, unverified):** A common baseline in RNA papers.
- **Links:** [Repo](https://github.com/ml4bio/RNA-FM)
- **Popularity:** 397 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “RNA-FM is a 12-layer BERT encoder pre-trained with masked‐token prediction on 23.7 M non-coding RNA sequences (RNAcentral100).” [source](https://github.com/ml4bio/RNA-FM)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Consequently, RNA-FM generates general-purpose RNA embeddings suitable for a broad range of downstream tasks, including but not limited to secondary and tertiary structure prediction, RNA family clustering, and functional RNA analysis.” [source](https://github.com/ml4bio/RNA-FM)

## Where to watch

- huggingface.co/arcinstitute
- huggingface.co/InstaDeepAI
- github.com/kuleshov-group
- github.com/HazyResearch
- r/bioinformatics
