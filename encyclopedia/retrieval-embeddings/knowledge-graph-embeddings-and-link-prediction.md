# Knowledge-graph embeddings and link prediction

*Family: [Retrieval & embeddings](README.md) · 10 entries · maturity: mature · researched 2026-12-02*

Learn vectors or graph-neural-network scorers for the entities and relations of a knowledge graph so that missing links (head, relation, tail) can be predicted.

**Uses:** completing and cleaning knowledge graphs; recommendation and entity linking features; biomedical link prediction; zero-shot link prediction on a new graph

## State of play

The classic embedding models (TransE, DistMult, ComplEx, RotatE and relatives) are well covered by a few maintained libraries: PyKEEN (40 models, many datasets and losses), LibKGE for reproducible research, AmpliGraph on TensorFlow, and DGL-KE for very large graphs. The big recent change is ULTRA, a foundation model of about 170k parameters that does zero-shot link prediction on graphs it never saw, with larger-pre-trained checkpoints on Hugging Face and a complex-query variant. Several older toolkits (OpenKE, GraphVite, PyTorch-BigGraph, NeuralKG) are stale or archived. Open problems are scaling GNN-style methods to very large graphs on small GPUs and getting fair, reproducible comparisons.

## What's still missing

Zero-shot graph foundation models like ULTRA are small and fast, but there is no easy packaged service with a simple API; KG tooling is mostly research code that needs a PyTorch Geometric or DGL stack.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AmpliGraph](#ampligraph) | library | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [DGL-KE](#dgl-ke) | library | 8 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [GraphStorm](#graphstorm) | library | 8 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [LibKGE](#libkge) | library | 2 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [PyKEEN](#pykeen) | library | 2 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [ULTRA (foundation model for KG reasoning)](#ultra-foundation-model-for-kg-reasoning) | neural-model | 2 GB | ≤16 GB | nvidia, cpu, apple | MIT | maintained |
| [GraphVite](#graphvite) | library | 8 GB | ≤16 GB | nvidia | Apache-2.0 | stale |
| [NeuralKG](#neuralkg) | library | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | stale |
| [OpenKE](#openke) | library | 2 GB | ≤16 GB | nvidia, cpu | none stated | stale |
| [PyTorch-BigGraph](#pytorch-biggraph) | library | 8 GB | ≤16 GB | cpu, nvidia | other (check repository) | superseded |

## Entries

### AmpliGraph

**library** · by Accenture Labs · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2019-01 · maintained

- **What it does:** TensorFlow 2 and Keras-style KGE library (TransE, DistMult, ComplEx, HolE, RotatE) with discovery helpers; v2.2 is the latest stable on its page.
- **Good at:** Keras-style API for TensorFlow users and knowledge-discovery utilities.
- **Weak at:** Python 3.9 to 3.11 only per its page, and ConvE and ConvKB were dropped in 2.0.
- **What people say:** A user asked what inputs it accepts, and the maintainers answered that any knowledge graph works, read from CSV or RDF, with the main use case filling gaps in an existing graph. A GitHub issue asks for support for predicting unseen entities.
- **Links:** [Repo](https://github.com/Accenture/AmpliGraph)
- **Discussion:** [1](https://news.ycombinator.com/item?id=19579460) · [2](https://news.ycombinator.com/item?id=19581179) · [3](https://github.com/Accenture/AmpliGraph/issues/82)
- **Popularity:** 2,247 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Open source library based on TensorFlow that predicts links between concepts in a knowledge graph.” [source](https://github.com/Accenture/AmpliGraph)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Complete large knowledge graphs with missing statements.” [source](https://github.com/Accenture/AmpliGraph)
- **Discussions that name it:** [1](https://github.com/Accenture/AmpliGraph/issues/193)

### DGL-KE

**library** · by AWS Labs · needs about 8 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2020-03 · maintained

- **What it does:** Library on Deep Graph Library for training TransE, TransR, RESCAL, DistMult, ComplEx and RotatE on graphs with tens of millions of nodes using multi-GPU and distributed training.
- **Good at:** Very large graphs on multi-GPU or multi-machine setups.
- **Weak at:** Needs DGL; its README suggests AWS GraphStorm if you only need TransE, DistMult or RotatE; far more machinery than a laptop needs.
- **Research note (no link, unverified):** Used mostly in scale-oriented benchmarks; the README claims large speed-ups over competitors, which I did not verify.
- **Links:** [Repo](https://github.com/awslabs/dgl-ke)
- **Popularity:** 1,337 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “DGL-KE is a high performance, easy-to-use, and scalable package for learning large-scale knowledge graph embeddings.” [source](https://github.com/awslabs/dgl-ke)
- **Discussions that name it:** [1](https://github.com/awslabs/dgl-ke/issues/84)

### GraphStorm

**library** · by AWS Labs · needs about 8 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2022-12 · active

- **What it does:** Enterprise graph-ML framework for billion-scale graphs; DGL-KE's README points users to it for TransE, DistMult and RotatE.
- **Good at:** Scaling graph learning in cloud pipelines.
- **Weak at:** Aimed at cloud-scale teams, so heavy for local small-graph work.
- **Research note (no link, unverified):** Mentioned here mainly because DGL-KE's own page redirects users to it.
- **Links:** [Repo](https://github.com/awslabs/graphstorm)
- **Popularity:** 461 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “GraphStorm is an enterprise-grade graph machine learning (GML) framework designed for scalability and ease of use.” [source](https://github.com/awslabs/graphstorm)

### LibKGE

**library** · by Uni Mannheim (uma-pi1) · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2019-02 · maintained

- **What it does:** Config-driven PyTorch library for knowledge graph embeddings with RESCAL, TransE, DistMult, ComplEx, ConvE, TuckER, RotatE and more, with grid, random and Bayesian hyperparameter search.
- **Good at:** Fair, reproducible comparisons because settings that affect outcomes are explicit.
- **Weak at:** Research-oriented and last pushed in April 2026.
- **Research note (no link, unverified):** Cited for careful baselines.
- **Links:** [Repo](https://github.com/uma-pi1/kge)
- **Popularity:** 837 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/uma-pi1/kge/pull/94) · [2](https://github.com/uma-pi1/kge/pull/99)

### PyKEEN

**library** · by PyKEEN team (Hoyt, Ali et al.) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2020-02 · active

- **What it does:** PyTorch library for training and evaluating knowledge-graph embeddings, with 40 built-in models, 34 scoring functions, 37 standard datasets plus inductive ones, 15 losses, several negative samplers and Optuna-based hyperparameter search.
- **Good at:** Reproducible, configurable experiments and the broadest model zoo of the maintained libraries.
- **Weak at:** Recent stable releases need Python 3.11 or newer, and multi-GPU scaling is not its focus.
- **Research note (no link, unverified):** The default recommendation for KGE work; active repository with thousands of commits.
- **Links:** [Repo](https://github.com/pykeen/pykeen)
- **Popularity:** 2,055 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42074657) · [2](https://news.ycombinator.com/item?id=40160709)

### ULTRA (foundation model for KG reasoning)

**neural-model** · by DeepGraphLearning (Mikhail Galkin, Jian Tang and collaborators) · about 0.17M params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: MIT · released 2023-10 · maintained

- **What it does:** GNN that learns relative relation representations so one checkpoint can predict links on any knowledge graph with no retraining, plus fine-tuning; the 3g and 4g checkpoints are about 2 MB each and a 50-graph checkpoint is on Hugging Face.
- **Good at:** Zero-shot link prediction on unseen graphs and inductive settings, with a complex-query extension called UltraQuery.
- **Weak at:** Needs PyTorch Geometric and a custom kernel compiled with nvcc on GPUs; the fast kernel covers only TransE and DistMult message functions; shipped checkpoints were pre-trained on 4 A100s.
- **What people say:** A user reported a TypeError ('propagate() got an unexpected keyword argument input') when running the ULTRA demo on a GPU.
- **Links:** [Hugging Face](https://huggingface.co/mgalkin/ultra_50g) · [Repo](https://github.com/DeepGraphLearning/ULTRA)
- **Discussion:** [1](https://github.com/DeepGraphLearning/ULTRA/issues/30)
- **Popularity:** 656 GitHub stars · 64 Hugging Face likes · 154 recent downloads · licence on record: mit
- **When to use it, from the project's page** (picked by a model, not rewritten): “A single pre-trained ULTRA model performs link prediction tasks on any multi-relational graph with any entity / relation vocabulary.” [source](https://huggingface.co/mgalkin/ultra_50g)
- **Discussions that name it:** [1](https://github.com/DeepGraphLearning/ULTRA/issues/26)

### GraphVite

**library** · by DeepGraphLearning · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2019-07 · stale

- **What it does:** High-performance GPU graph embedding system that handled node and KG embedding at scale.
- **Good at:** Fast multi-GPU embedding for its time.
- **Weak at:** Last pushed June 2024, pinned to older CUDA stacks.
- **Research note (no link, unverified):** Historic reference; newer work uses PyKEEN or DGL-KE.
- **Links:** [Repo](https://github.com/DeepGraphLearning/graphvite)
- **Popularity:** 1,268 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/DeepGraphLearning/graphvite/issues/23) · [2](https://github.com/DeepGraphLearning/graphvite/issues/5) · [3](https://github.com/DeepGraphLearning/graphvite/issues/47) · [4](https://github.com/DeepGraphLearning/graphvite/issues/19) · [5](https://github.com/DeepGraphLearning/graphvite/issues/10)

### NeuralKG

**library** · by ZJU KG Lab · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2022-01 · stale

- **What it does:** Open-source library covering several families of KG representation learning, from translational models to GNN and rule-based ones.
- **Good at:** Broad coverage of method families in one place.
- **Weak at:** Last pushed in March 2024.
- **Research note (no link, unverified):** Mentioned in SIGIR 2022 as a toolkit; little recent discussion.
- **Links:** [Repo](https://github.com/zjukg/NeuralKG)
- **Popularity:** 402 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “NeuralKG, as a library for diverse representation learning of KGs, provides implementations of three series of KGE methods, including Conventional KGEs, GNN-based KGEs, and Rule-based KGEs.” [source](https://github.com/zjukg/NeuralKG)
- **Discussions that name it:** [1](https://github.com/zjukg/NeuralKG/issues/44) · [2](https://github.com/zjukg/NeuralKG/issues/38) · [3](https://github.com/zjukg/NeuralKG/issues/47) · [4](https://github.com/zjukg/NeuralKG/issues/21) · [5](https://github.com/zjukg/NeuralKG/issues/34)

### OpenKE

**library** · by THUNLP · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: none stated · released 2017-10 · stale

- **What it does:** Early open-source package for knowledge embedding implementing TransE, TransH, TransR, RESCAL and others.
- **Good at:** Original reference implementations used in many baselines.
- **Weak at:** Last pushed January 2024 and no licence stated.
- **Research note (no link, unverified):** Still cited, rarely recommended for new work.
- **Links:** [Repo](https://github.com/thunlp/OpenKE)
- **Popularity:** 4,060 GitHub stars
- **Discussions that name it:** [1](https://github.com/thunlp/OpenKE/issues/274) · [2](https://github.com/thunlp/OpenKE/issues/179)

### PyTorch-BigGraph

**library** · by Meta (FAIR) · needs about 8 GB of memory (estimate) · runs on cpu, nvidia · licence: other (check repository) · released 2018-10 · superseded

- **What it does:** Partitioned graph embedding for very large graphs, archived in 2024.
- **Good at:** Out-of-core embedding of billion-edge graphs.
- **Weak at:** Archived and read-only.
- **Research note (no link, unverified):** Listed for completeness as an archived tool.
- **Links:** [Repo](https://github.com/facebookresearch/PyTorch-BigGraph)
- **Popularity:** 3,454 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “PyTorch-BigGraph (PBG) is a distributed system for learning graph embeddings for large graphs, particularly big web interaction graphs with up to billions of entities and trillions of edges.” [source](https://github.com/facebookresearch/PyTorch-BigGraph)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=22353112) · [2](https://news.ycombinator.com/item?id=25006683)

## Where to watch

- github.com/DeepGraphLearning/ULTRA
- huggingface.co/mgalkin
- github.com/pykeen/pykeen
- Logic and Graphs Learning (LoG) and NeurIPS graph foundation model papers
- r/MachineLearning graph learning threads
