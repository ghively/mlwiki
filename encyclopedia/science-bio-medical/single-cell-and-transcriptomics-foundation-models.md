# Single-cell and transcriptomics foundation models

*Family: [Science, bio & medical](README.md) · 16 entries · maturity: early · researched 2026-12-10*

Pretrained models on millions of single-cell expression profiles that embed cells, annotate types, integrate batches or predict perturbation responses.

**Uses:** Annotating cell types in a new dataset; Integrating datasets across batches; Predicting response to a gene knockout or drug; Cross-species cell embedding

## State of play

Geneformer, scGPT, scFoundation and UCE are the best known open models; TranscriptFormer and State are newer. Cell2Sentence turns expression into text so ordinary language models can be used, with a 2B Gemma version that fits a consumer GPU. Practitioners keep reporting that for many tasks the classic stack (Scanpy, scVI, CellTypist, Harmony) is as good or better and far cheaper. Installation and version drift are major pain points. Perturbation prediction remains the least settled use.

## What's still missing

Zero-shot reliability of foundation models over classic baselines is not settled. Community links here are issue threads only.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [C2S-Scale Gemma-2 27B (Q4_K_M)](#c2s-scale-gemma-2-27b-q4_k_m) | neural-model | 18 GB | 32 GB class | nvidia, apple, amd, cpu | CC-BY-4.0 (check card) | active |
| [Cell2Sentence (C2S-Scale)](#cell2sentence-c2s-scale) | neural-model | 6 GB | ≤16 GB | nvidia | CC-BY-4.0 | active |
| [CellGemma (e4b)](#cellgemma-e4b) | neural-model | 18.6 GB | 32 GB class | nvidia, apple, cpu | Apache-2.0 | active |
| [CellTypist](#celltypist) | library | 1 GB | ≤16 GB | cpu | MIT | maintained |
| [Geneformer](#geneformer) | neural-model | 3 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [Scanpy](#scanpy) | library | 2 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [scFoundation](#scfoundation) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [scGPT](#scgpt) | neural-model | 4 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [SCimilarity](#scimilarity) | neural-model | 4 GB | ≤16 GB | cpu, nvidia | see repo (not SPDX-detected) | maintained |
| [scVI / scvi-tools](#scvi--scvi-tools) | library | 4 GB | ≤16 GB | cpu, nvidia | BSD-3-Clause | active |
| [Stack-Large](#stack-large) | neural-model | 1 GB | ≤16 GB | nvidia, apple, cpu | Arc Research Institute Stack Model Non-Commercial License | active |
| [State](#state) | neural-model | ? | ? | nvidia | non-commercial (code CC-BY-NC-SA, model licence non-commercial) | active |
| [Tahoe-x1](#tahoe-x1) | neural-model | 7.2 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [TranscriptFormer](#transcriptformer) | neural-model | 16 GB | ≤16 GB | nvidia | MIT | active |
| [UCE (Universal Cell Embeddings)](#uce-universal-cell-embeddings) | neural-model | 8 GB | ≤16 GB | nvidia | MIT | maintained |
| [GEARS](#gears) | neural-model | 4 GB | ≤16 GB | cpu, nvidia | MIT | stale |

## Entries

### C2S-Scale Gemma-2 27B (Q4_K_M)

**neural-model** · by Yale vanDijk lab and Google · 27B params · needs about 18 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: CC-BY-4.0 (check card) · released 2025-10 · active

- **What it does:** Gemma-2 27B trained on single-cell data as text for cell-type annotation, perturbation reasoning and cluster captioning.
- **Good at:** Natural-language queries over cell sentences; Q4_K_M 16.7 GB (Mungert GGUF).
- **Weak at:** Needs cells converted to gene-rank sentences; GGUF repos are community conversions.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/vandijklab/C2S-Scale-Gemma-2-27B)
- **Family** (as declared on Hugging Face): fine-tuned from [google/gemma-2-27b](https://huggingface.co/google/gemma-2-27b)
- **Popularity:** 177 Hugging Face likes · 1,218 recent downloads · licence on record: cc-by-4.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Performance on out-of-distribution data (e.g., completely novel cell types or technologies) is not guaranteed and requires validation.” [source](https://huggingface.co/vandijklab/C2S-Scale-Gemma-2-27B)

### Cell2Sentence (C2S-Scale)

**neural-model** · by van Dijk lab (Yale) / Google · 2B and 27B Gemma 2 params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: CC-BY-4.0 · released 2025-10 · active

- **What it does:** Turns a cell's expression into a gene-name sentence so a standard language model can annotate, generate and answer questions.
- **Good at:** Text-based cell annotation; 2B version fits a consumer GPU, 27B quantised builds exist
- **Weak at:** Base model licensing follows Gemma terms; 27B is above 16 GB unless heavily quantised
- **What people say:** A user reports the data-preparation tutorial runs without issues, but the rank-transformation tutorial raised an AttributeError ('float' object has no attribute 'item') and a benchmark-function fix was suggested. Another user could not find the Pythia checkpoint the tutorial refers to. A pull request adds PEFT LoRA support to the CSModel class.
- **Links:** [Hugging Face](https://huggingface.co/vandijklab/C2S-Scale-Gemma-2-2B) · [Repo](https://github.com/vandijklab/cell2sentence)
- **Family** (as declared on Hugging Face): fine-tuned from [google/gemma-2-2b](https://huggingface.co/google/gemma-2-2b)
- **Discussion:** [1](https://github.com/vandijklab/cell2sentence/issues/14) · [2](https://github.com/vandijklab/cell2sentence/issues/4) · [3](https://github.com/vandijklab/cell2sentence/issues/5) · [4](https://github.com/vandijklab/cell2sentence/pull/28)
- **Popularity:** 904 GitHub stars · 7 Hugging Face likes · 4,332 recent downloads · licence on record: cc-by-4.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Performance on out-of-distribution data (e.g., completely novel cell types or technologies) is not guaranteed and requires validation.” [source](https://huggingface.co/vandijklab/C2S-Scale-Gemma-2-2B)

### CellGemma (e4b)

**neural-model** · by Google DeepMind · about 7.7B total (Gemma 4 E4B based) params · needs about 18.6 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-09 · active

- **What it does:** Predicts how a cell's gene expression responds to a perturbation, starting from a baseline single-cell expression profile. It is built on the Gemma 4 E4B architecture and extends the tokenizer with human gene symbols.
- **Good at:** Perturbation response prediction on top of a baseline expression profile, with per-context decoders shipped in the same repository.
- **Weak at:** Not a conversational model. Predictions cover only the contexts the decoders were trained on, and the model card describes it as research use.
- **What people say:** One commenter who read the paper argues CellGemma gets an advantage from being given mean expression values in its context, and that several compared models fail to beat a simple mean baseline.
- **Links:** [Hugging Face](https://huggingface.co/google/cellgemma-e4b) · [Home](https://gemma.ai/models/cellgemma/model-card/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50731162)

### CellTypist

**library** · by Teichmann lab · logistic regression models params · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2022 · maintained

- **What it does:** Automated cell-type annotation using pretrained linear classifiers.
- **Good at:** Fast, CPU-only annotation
- **Weak at:** Limited to supported tissues
- **Research note (no link, unverified):** Often the baseline for annotation tasks.
- **Links:** [Repo](https://github.com/Teichlab/celltypist)
- **Popularity:** 519 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “CellTypist is an automated cell type annotation tool for scRNA-seq datasets on the basis of logistic regression classifiers optimised by the stochastic gradient descent algorithm.” [source](https://github.com/Teichlab/celltypist)
- **When to use it, from the project's page** (picked by a model, not rewritten): “CellTypist allows for cell prediction using either built-in (with a current focus on immune sub-populations) or custom models, in order to assist in the accurate classification of different cell types and subtypes.” [source](https://github.com/Teichlab/celltypist)
- **Discussions that name it:** [1](https://github.com/Teichlab/celltypist/issues/155) · [2](https://github.com/Teichlab/celltypist/issues/39) · [3](https://github.com/Teichlab/celltypist/issues/164) · [4](https://github.com/Teichlab/celltypist/issues/119) · [5](https://github.com/Teichlab/celltypist/issues/86)

### Geneformer

**neural-model** · by Theodoris lab (Gladstone / Broad) · 10M to 316M params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2022-03 · active

- **What it does:** Rank-value encoder transformer pretrained on millions of human cells; used for embeddings and in-silico perturbation.
- **Good at:** Context-aware gene embeddings, network analysis, fine-tuning
- **Weak at:** Fine-tuning needs care; zero-shot performance debated
- **What people say:** Discussion places Geneformer among the newer single-cell models, alongside scGPT and scVI, that are increasingly built in Python on anndata. A news thread on its predicted heart-disease gene targets questions how often its novel predictions hold up. It is described as pretrained on about 30 million single-cell profiles and tunable for downstream gene-network tasks.
- **Links:** [Hugging Face](https://huggingface.co/ctheodoris/Geneformer)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40385379) · [2](https://news.ycombinator.com/item?id=39664429) · [3](https://news.ycombinator.com/item?id=36178970)
- **Popularity:** 327 Hugging Face likes · 1,259 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Geneformer is a foundational transformer model pretrained on a large-scale corpus of human single cell transcriptomes to enable context-aware predictions in settings with limited data in network biology.” “Geneformer is a foundational transformer model pretrained on a large-scale corpus of single cell transcriptomes representing a broad range of human tissues.” [source](https://huggingface.co/ctheodoris/Geneformer)
- **When to use it, from the project's page** (picked by a model, not rewritten): “The pretrained Geneformer model can be used directly for zero-shot learning, for example for in silico perturbation analysis, or by fine-tuning towards the relevant downstream task, such as gene or cell state classification.” [source](https://huggingface.co/ctheodoris/Geneformer)

### Scanpy

**library** · by scverse · needs about 2 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2017 · active

- **What it does:** Standard Python toolkit for single-cell preprocessing, clustering and visualisation.
- **Good at:** End-to-end classic workflow
- **Weak at:** No pretrained cell knowledge
- **Research note (no link, unverified):** The default; foundation models plug into AnnData objects used by Scanpy.
- **Links:** [Repo](https://github.com/scverse/scanpy)
- **Popularity:** 2,631 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “Scanpy is a scalable toolkit for analyzing single-cell gene expression data built jointly with \[anndata\]\[\].” [source](https://github.com/scverse/scanpy)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It includes preprocessing, visualization, clustering, trajectory inference and differential expression testing.” [source](https://github.com/scverse/scanpy)

### scFoundation

**neural-model** · by BioMap · not stated params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2023 · maintained

- **What it does:** Large asymmetric transformer for expression data used for embeddings and drug-response tasks.
- **Good at:** Large-scale pretraining on human cells
- **Weak at:** Heavy to fine-tune
- **What people say:** A GitHub issue asks for the pretraining script and a sample of the processed pretraining data so the model can be pretrained from scratch.
- **Links:** [Repo](https://github.com/biomap-research/scFoundation)
- **Discussion:** [1](https://github.com/biomap-research/scFoundation/issues/21)
- **Popularity:** 435 GitHub stars · licence on record: Apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “This repository provides the source code necessary to use the scFoundation generated cell and gene embeddings for several downstream tasks such as gene expression enhancement, drug response prediction and perturbation prediction.” [source](https://github.com/biomap-research/scFoundation)
- **Discussions that name it:** [1](https://github.com/biomap-research/scFoundation/issues/24) · [2](https://github.com/biomap-research/scFoundation/issues/19) · [3](https://github.com/biomap-research/scFoundation/issues/15) · [4](https://github.com/biomap-research/scFoundation/issues/37)

### scGPT

**neural-model** · by Bo Wang lab (Toronto) · ~51M params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023 · maintained

- **What it does:** Generative pretrained transformer over single-cell data for annotation, integration, perturbation and GRN inference.
- **Good at:** Reference mapping and annotation with a pretrained whole-human checkpoint
- **Weak at:** Installation is the top complaint; zero-shot gains are mixed
- **What people say:** The tracker's busiest threads ask for complete installation instructions and a requirements file; flash-attention is optional.
- **Links:** [Hugging Face](https://huggingface.co/tdc/scGPT) · [Repo](https://github.com/bowang-lab/scGPT)
- **Family** (as declared on Hugging Face): fine-tuned from [apliko/scGPT](https://huggingface.co/apliko/scGPT)
- **Discussion:** [1](https://github.com/bowang-lab/scGPT/issues/58) · [2](https://github.com/bowang-lab/scGPT/issues/15)
- **Popularity:** 1,684 GitHub stars · 22 Hugging Face likes · 372 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “Using burgeoning single-cell sequencing data, we have constructed a foundation model for single-cell biology, scGPT, based on a generative pretrained transformer across a repository of over 33 million cells.” [source](https://huggingface.co/tdc/scGPT)
- **Discussions that name it:** [1](https://github.com/bowang-lab/scGPT/issues/10) · [2](https://github.com/bowang-lab/scGPT/issues/69) · [3](https://github.com/bowang-lab/scGPT/issues/64)

### SCimilarity

**neural-model** · by Genentech · not stated params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: see repo (not SPDX-detected) · released 2023 · maintained

- **What it does:** Metric-learning model that searches a cell atlas for cells similar to a query profile.
- **Good at:** Cell-state similarity search
- **Weak at:** Atlas-specific
- **What people say:** A GitHub user who retrained SCimilarity on their own data could not find instructions for saving the annotation and cellsearch folders, such as labelled_kNN.bin, from the official tutorial.
- **Links:** [Repo](https://github.com/Genentech/scimilarity)
- **Discussion:** [1](https://github.com/Genentech/scimilarity/issues/30)
- **Popularity:** 271 GitHub stars
- **When to use it, from the project's page** (picked by a model, not rewritten): “A cell atlas foundation model for scalable search of similar human cells.” [source](https://github.com/Genentech/scimilarity)
- **Discussions that name it:** [1](https://github.com/Genentech/scimilarity/issues/26) · [2](https://github.com/Genentech/scimilarity/issues/22) · [3](https://github.com/Genentech/scimilarity/issues/24) · [4](https://github.com/Genentech/scimilarity/issues/1)

### scVI / scvi-tools

**library** · by Yosef lab / scverse · small VAEs params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-3-Clause · released 2018 · active

- **What it does:** Probabilistic deep generative models for single-cell integration, annotation and differential expression.
- **Good at:** Batch integration and probabilistic modelling that runs on CPU
- **Weak at:** Needs training per dataset
- **Research note (no link, unverified):** Regularly cited as a strong baseline that foundation models fail to beat clearly.
- **Links:** [Repo](https://github.com/scverse/scvi-tools)
- **Popularity:** 1,739 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/scverse/scvi-tools/pull/708) · [2](https://github.com/scverse/scvi-tools/pull/930) · [3](https://github.com/scverse/scvi-tools/pull/1457) · [4](https://github.com/scverse/scvi-tools/pull/2421) · [5](https://github.com/scverse/scvi-tools/pull/374)

### Stack-Large

**neural-model** · by Arc Institute · 217M params · needs about 1 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Arc Research Institute Stack Model Non-Commercial License · released 2025-12 · active

- **What it does:** An encoder-decoder foundation model for single-cell biology that uses a tabular attention design over cell-by-gene chunks. It supports in-context prompting with example cells to generate profiles for new contexts.
- **Good at:** In-context prediction of cell profiles in contexts not seen in training, and embedding cells.
- **Weak at:** Non-commercial licence only. The pretrained checkpoint is large to download and needs the arc-stack package.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/arcinstitute/Stack-Large) · [Paper](https://www.biorxiv.org/content/10.64898/2026.01.09.698608v1) · [Home](https://arcinstitute.org/news/foundation-model-stack)

### State

**neural-model** · by Arc Institute · not stated params · memory need unknown · runs on nvidia · licence: non-commercial (code CC-BY-NC-SA, model licence non-commercial) · released 2025 · active

- **What it does:** Models predicting how cells respond to perturbation, from the Arc Virtual Cell effort.
- **Good at:** Perturbation response prediction
- **Weak at:** Non-commercial weights
- **Research note (no link, unverified):** Active repo with several hundred stars.
- **Links:** [Repo](https://github.com/ArcInstitute/state)
- **Popularity:** 754 GitHub stars
- **Discussions that name it:** [1](https://github.com/ArcInstitute/state/issues/138)

### Tahoe-x1

**neural-model** · by Tahoe Therapeutics (Tahoe Bio) · 70M, 1B and 3B checkpoints params · needs about 7.2 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2025-08 · active

- **What it does:** A family of single-cell transcriptomics foundation models trained on perturbation data, for generating cell embeddings and related predictions. Checkpoints come in three sizes.
- **Good at:** Embedding single cells and reasoning about perturbation effects, with the Tahoe-100M perturbation compendium as training data.
- **Weak at:** Needs the single-cell Python stack and a GPU for the larger sizes. Documentation is aimed at researchers.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/tahoebio/Tahoe-x1) · [Paper](https://www.biorxiv.org/content/10.1101/2025.10.23.683759v1) · [Home](https://www.tahoebio.ai/news/tahoe-x1-blog)

### TranscriptFormer

**neural-model** · by Chan Zuckerberg Initiative · not stated params · needs about 16 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2025 · active

- **What it does:** Cross-species generative model for single-cell expression; inference works on a 16 GB GPU with small batches.
- **Good at:** Cross-species cell embeddings and annotation
- **Weak at:** A100 40 GB is recommended for speed
- **What people say:** A discussion mentions TranscriptFormer as a recently released cross-species model for single-cell expression. A GitHub user asks whether the clip_count of 30 in the config and paper applies to raw or normalized counts.
- **Links:** [Repo](https://github.com/czi-ai/transcriptformer)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43865924) · [2](https://github.com/czi-ai/transcriptformer/issues/20)
- **Popularity:** 173 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “TranscriptFormer is designed to learn rich, context-aware representations of single-cell transcriptomes while jointly modeling genes and transcripts using a novel generative architecture.” “It employs a generative autoregressive joint model over genes and their expression levels per cell across species, with a transformer-based architecture, including a novel coupling between gene and transcript heads, expression-aware multi-head self-attention, causal masking, and a count likelihood to capture transcript-level variability.” [source](https://github.com/czi-ai/transcriptformer)
- **When to use it, from the project's page** (picked by a model, not rewritten): “TranscriptFormer demonstrates robust zero-shot performance for cell type classification across species, disease state identification in human cells, and prediction of cell type specific transcription factors and gene-gene regulatory relationships.” [source](https://github.com/czi-ai/transcriptformer)

### UCE (Universal Cell Embeddings)

**neural-model** · by Stanford SNAP · 650M (33-layer), 4-layer variant params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2023 · maintained

- **What it does:** Zero-shot cell embedding across species using ESM-2 protein embeddings of genes.
- **Good at:** Cross-species cell embedding without fine-tuning
- **Weak at:** The 33-layer model is heavy; new species can give collapsed embeddings
- **What people say:** Issues mention missing files and collapsed embeddings for a novel species.
- **Links:** [Repo](https://github.com/snap-stanford/UCE)
- **Discussion:** [1](https://github.com/snap-stanford/UCE/issues/64) · [2](https://github.com/snap-stanford/UCE/issues/4)
- **Popularity:** 360 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/snap-stanford/UCE/issues/5) · [2](https://github.com/snap-stanford/UCE/issues/16) · [3](https://github.com/snap-stanford/UCE/issues/17)

### GEARS

**neural-model** · by Leskovec lab · small params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023 · stale

- **What it does:** Graph neural network predicting transcriptional effects of multi-gene perturbations.
- **Good at:** Perturbation prediction baseline
- **Weak at:** Repo inactive since early 2025
- **Research note (no link, unverified):** Widely used as the perturbation baseline.
- **Links:** [Repo](https://github.com/snap-stanford/GEARS)
- **Popularity:** 436 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “This repository hosts the official implementation of GEARS, a method that can predict transcriptional response to both single and multi-gene perturbations using single-cell RNA-sequencing data from perturbational screens.” [source](https://github.com/snap-stanford/GEARS)

## Where to watch

- github.com/vandijklab
- github.com/scverse
- huggingface.co/ctheodoris
- huggingface.co/vandijklab
- r/bioinformatics
