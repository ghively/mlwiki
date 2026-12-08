# Graph ML and graph foundation models

*Family: [Retrieval & embeddings](README.md) · 18 entries · maturity: research-only · researched 2026-12-02*

Learn from data shaped like networks (nodes and edges) such as knowledge graphs, social graphs, citation graphs and tabular data with relations, and analyse graphs with classic algorithms.

**Uses:** Node classification and regression on a graph without retraining (fraud rings, accounts, products); Knowledge-graph link prediction and completion; Community detection and centrality on networks; Recommendation and relational data modelling

## State of play

Graph foundation models are real but narrow: ULTRA (about 170k parameters) does zero-shot knowledge-graph link prediction on any graph, Flock extends that idea with random walks, GraphAny does training-free node classification, and GraphPFN (ICML 2026) brings the prior-data-fitted-network idea to node tasks on top of a tabular model whose weights have their own licence. Most graph foundation models need a CUDA GPU and old pinned PyTorch versions, and zero-shot claims are contested because several evaluate on the pretraining graph. For everyday work the standard stack is PyTorch Geometric for GNNs (DGL now looks stale and NVIDIA's PhysicsNeMo is migrating from DGL to PyG), PyKEEN for knowledge-graph embeddings, and non-neural libraries (NetworkX, igraph, rustworkx, NetworKit, cuGraph) for algorithms. Note that the Hub graph-ml tag is noisy: it contains weather models, chat finetunes and personal projects (for example a hypergraph model of one private legal case) that are not general graph tools.

## What's still missing

Almost every graph foundation model needs a CUDA GPU with pinned older PyTorch; no CPU-friendly, pip-installable, permissively licensed model for general node classification exists; TRIX (knowledge graph foundation model) is described in papers but I found no repo or weights; evaluation of 'zero-shot' claims is disputed.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [cuGraph](#cugraph) | library | ? | ? | nvidia | Apache-2.0 | active |
| [Flock](#flock) | neural-model | ? | ? | nvidia | MIT | active |
| [GFM-checkpoints (graph foundation model benchmark)](#gfm-checkpoints-graph-foundation-model-benchmark) | neural-model | ? | ? | nvidia | CC-BY-4.0 | active |
| [GraphAny](#graphany) | neural-model | ? | ? | nvidia, cpu | MIT | maintained |
| [Graphormer](#graphormer) | neural-model | 0.5 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [GraphPFN-1.3](#graphpfn-13) | neural-model | ? | ? | nvidia | Apache-2.0 for the adapter; the required LimiX base weights carry a separate licence (some LimiX releases non-commercial) | active |
| [graspologic](#graspologic) | library | 0.2 GB | ≤16 GB | cpu | MIT | maintained |
| [igraph and leidenalg](#igraph-and-leidenalg) | library | 0.1 GB | ≤16 GB | cpu | GPL-2.0 (python-igraph); GPL-3.0 (leidenalg) | active |
| [NetworkX](#networkx) | library | 0.1 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [PyKEEN and DGL-KE](#pykeen-and-dgl-ke) | library | ? | ? | cpu, nvidia | MIT; Apache-2.0 | active |
| [PyTorch Geometric (PyG)](#pytorch-geometric-pyg) | library | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [rustworkx and NetworKit](#rustworkx-and-networkit) | library | 0.2 GB | ≤16 GB | cpu | Apache-2.0; MIT | active |
| [ULTRA](#ultra) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [Deep Graph Library (DGL)](#deep-graph-library-dgl) | library | ? | ? | cpu, nvidia | Apache-2.0 | stale |
| [Graph-LLM hybrids (G-Retriever, GraphGPT)](#graph-llm-hybrids-g-retriever-graphgpt) | neural-model | ? | ? | nvidia | MIT (G-Retriever); Apache-2.0 (GraphGPT) | stale |
| [GraphGPS](#graphgps) | neural-model | 0.5 GB | ≤16 GB | nvidia, cpu | MIT | stale |
| [node2vec / DeepWalk / Karate Club](#node2vec--deepwalk--karate-club) | classical-method | 0.1 GB | ≤16 GB | cpu | MIT (node2vec); GPL-3.0 (Karate Club) | stale |
| [OpenGraph and AnyGraph](#opengraph-and-anygraph) | neural-model | ? | ? | nvidia | OpenGraph Apache-2.0; AnyGraph none stated | stale |

## Entries

### cuGraph

**library** · by NVIDIA RAPIDS · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2018 · active

- **What it does:** GPU-accelerated graph analytics with a NetworkX-compatible backend.
- **Good at:** Large graph algorithms on a single NVIDIA GPU.
- **Weak at:** NVIDIA only; graph must fit GPU memory.
- **Research note (no link, unverified):** Common recommendation when NetworkX runs out of time.
- **Links:** [Repo](https://github.com/rapidsai/cugraph)
- **Popularity:** 2,266 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “NVIDIA cuGraph is a collection of packages focused on GPU-accelerated graph analytics. cuGraph supports the creation and manipulation of graphs followed by the execution of scalable fast graph algorithms.” “At the Python layer, cuGraph operates on GPU DataFrames, thereby allowing for seamless passing of data between ETL tasks in cuDF and machine learning tasks in cuML.” [source](https://github.com/rapidsai/cugraph)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49128953) · [2](https://news.ycombinator.com/item?id=49128716) · [3](https://news.ycombinator.com/item?id=49128423)

### Flock

**neural-model** · by jw9730 (ICLR 2026) · not stated in what I saw params · memory need unknown · runs on nvidia · licence: MIT · released 2026 · active

- **What it does:** A knowledge-graph foundation model that learns on random walks instead of ULTRA-style relation graphs, aiming at better transfer across graphs.
- **Good at:** Newer approach in the same lightweight regime as ULTRA.
- **Weak at:** Research repo with few stars; I did not find hosted weights.
- **Research note (no link, unverified):** No community threads found.
- **Links:** [Repo](https://github.com/jw9730/flock)
- **Popularity:** 21 GitHub stars · licence on record: MIT

### GFM-checkpoints (graph foundation model benchmark)

**neural-model** · by smufang (community) · multiple research checkpoints params · memory need unknown · runs on nvidia · licence: CC-BY-4.0 · released 2026-11 · active

- **What it does:** A collection of pretrained graph foundation model checkpoints released with a few-shot benchmark paper (arXiv 2603.10033).
- **Good at:** Lets you compare several graph foundation models from one place.
- **Weak at:** Research collection with no documentation I could read.
- **Research note (no link, unverified):** No community threads.
- **Links:** [Hugging Face](https://huggingface.co/smufang/GFM-checkpoints) · [Paper](https://arxiv.org/abs/2603.10033)
- **Popularity:** licence on record: cc-by-4.0

### GraphAny

**neural-model** · by Deep Graph Learning · tiny (training-free linear GNN combination) params · memory need unknown · runs on nvidia, cpu · licence: MIT · released 2025-02 · maintained

- **What it does:** Fully inductive node classification: combines several analytical linear graph models with attention learned once, so it can label nodes on a graph it never saw.
- **Good at:** Runs on CPU or a 16 GB GPU for all its benchmark datasets.
- **Weak at:** A 2026 paper notes its zero-shot evaluation pretrains on a real graph (ogbn-arxiv), unlike the synthetic-prior models.
- **Research note (no link, unverified):** Used as the standard zero-shot baseline in several 2026 comparisons.
- **Links:** [Repo](https://github.com/DeepGraphLearning/GraphAny)
- **Popularity:** 161 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “GraphAny is a fully-inductive model for node classification.” [source](https://github.com/DeepGraphLearning/GraphAny)
- **Discussions that name it:** [1](https://github.com/DeepGraphLearning/GraphAny/issues/1) · [2](https://github.com/DeepGraphLearning/GraphAny/issues/3)

### Graphormer

**neural-model** · by Microsoft · tens of millions params · needs about 0.5 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2021 · maintained

- **What it does:** A graph transformer with centrality and spatial encodings, mostly used for molecular property prediction; a Transformers-format PCQM4Mv2 checkpoint exists.
- **Good at:** Well-known graph-level baseline with Hugging Face support.
- **Weak at:** Molecule-centred; not a general graph foundation model.
- **What people say:** One user reported that after following the install guide and running the example scripts, Graphormer produced no response.
- **Links:** [Hugging Face](https://huggingface.co/clefourrier/graphormer-base-pcqm4mv2) · [Repo](https://github.com/microsoft/Graphormer)
- **Discussion:** [1](https://github.com/microsoft/Graphormer/issues/100)
- **Popularity:** 2,489 GitHub stars · 90 Hugging Face likes · 848 recent downloads · licence on record: mit
- **When to use it, from the project's page** (picked by a model, not rewritten): “This model should be used for graph classification tasks or graph representation tasks; the most likely associated task is molecule modeling.” [source](https://huggingface.co/clefourrier/graphormer-base-pcqm4mv2)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The Graphormer model is ressource intensive for large graphs, and might lead to OOM errors.” [source](https://huggingface.co/clefourrier/graphormer-base-pcqm4mv2)
- **Discussions that name it:** [1](https://github.com/microsoft/Graphormer/issues/103) · [2](https://github.com/microsoft/Graphormer/issues/90) · [3](https://github.com/microsoft/Graphormer/issues/194)

### GraphPFN-1.3

**neural-model** · by Yandex Research · adapter weights on top of LimiX (size not stated) params · memory need unknown · runs on nvidia · licence: Apache-2.0 for the adapter; the required LimiX base weights carry a separate licence (some LimiX releases non-commercial) · released 2026-07 · active

- **What it does:** A prior-data-fitted graph foundation model for node classification and regression: pretrained only on synthetic graphs (stochastic block models plus causal models), then used in-context or finetuned on your graph.
- **Good at:** No per-graph training needed in in-context mode; Apache adapter; tabular node features handled by the PFN.
- **Weak at:** Needs a CUDA GPU, Python 3.11 and torch below 2.5 (DGL pin); fiddly set-up; memory figures and graph size limits are not documented.
- **What people say:** Tens of thousands of downloads but almost no discussion; a single early GitHub issue asks about split files. A 2026 comparison paper calls it the strongest node-classification foundation model in its set.
- **Links:** [Hugging Face](https://huggingface.co/eremeev-d/graphpfn-1.3) · [Repo](https://github.com/yandex-research/graphpfn)
- **Discussion:** [1](https://github.com/yandex-research/graphpfn/issues/1)
- **Popularity:** 64 GitHub stars · 2 Hugging Face likes · 18,599 recent downloads · licence on record: apache-2.0

### graspologic

**library** · by Microsoft / JHU NeuroData · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2019 · maintained

- **What it does:** Python package of graph statistics: spectral embeddings, graph matching, hypothesis tests and Leiden community detection.
- **Good at:** Statistical analysis of networks, spectral embedding without a GPU; used inside Microsoft GraphRAG's Leiden step.
- **Weak at:** Not deep learning; Python 3.9-3.12 stated in README.
- **Research note (no link, unverified):** I only read the repo page; the GraphRAG link is widely known but not verified here.
- **Links:** [Repo](https://github.com/graspologic-org/graspologic)
- **Popularity:** 1,021 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “In this package, we provide utilities and algorithms designed for the processing and analysis of graphs with specialized graph statistical algorithms.” [source](https://github.com/graspologic-org/graspologic)
- **Discussions that name it:** [1](https://github.com/graspologic-org/graspologic/pull/419) · [2](https://github.com/graspologic-org/graspologic/pull/541) · [3](https://github.com/graspologic-org/graspologic/pull/562) · [4](https://github.com/graspologic-org/graspologic/pull/518) · [5](https://github.com/graspologic-org/graspologic/pull/336)

### igraph and leidenalg

**library** · by igraph team; Vincent Traag · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: GPL-2.0 (python-igraph); GPL-3.0 (leidenalg) · released 2006 · active

- **What it does:** C-core graph library with Leiden and Louvain community detection.
- **Good at:** Much faster than pure Python; standard for community detection.
- **Weak at:** GPL licences matter for commercial code.
- **Research note (no link, unverified):** Typical answer to NetworkX being too slow.
- **Links:** [Repo](https://github.com/igraph/python-igraph)
- **Popularity:** 1,469 GitHub stars · licence on record: GPL-2.0
- **Discussions that name it:** [1](https://github.com/igraph/python-igraph/issues/560)

### NetworkX

**library** · by NetworkX developers · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2005 · active

- **What it does:** Pure-Python graph algorithms: shortest paths, PageRank, centrality, community detection and more.
- **Good at:** Easiest API and the widest algorithm coverage.
- **Weak at:** Slow on millions of edges; backends such as cuGraph are the speed-up route.
- **Research note (no link, unverified):** Default tool for prototyping.
- **Links:** [Repo](https://github.com/networkx/networkx)
- **Popularity:** 17,441 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9897108) · [2](https://news.ycombinator.com/item?id=9416223) · [3](https://github.com/networkx/networkx/pull/7443) · [4](https://github.com/networkx/networkx/pull/8509)

### PyKEEN and DGL-KE

**library** · by PyKEEN community; AWS Labs · memory need unknown · runs on cpu, nvidia · licence: MIT; Apache-2.0 · released 2019 · active

- **What it does:** Libraries for training and evaluating knowledge-graph embedding models (TransE, RotatE and many more).
- **Good at:** PyKEEN is the broad, well-maintained option; DGL-KE targets big graphs.
- **Weak at:** Per-graph training, unlike ULTRA's zero-shot approach; OpenKE has been idle since 2024.
- **Research note (no link, unverified):** Standard choice for KG embedding experiments.
- **Links:** [Repo](https://github.com/pykeen/pykeen)
- **Popularity:** 2,055 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/pykeen/pykeen/pull/618) · [2](https://github.com/pykeen/pykeen/pull/107) · [3](https://github.com/pykeen/pykeen/pull/398) · [4](https://github.com/pykeen/pykeen/pull/123) · [5](https://github.com/pykeen/pykeen/pull/722)

### PyTorch Geometric (PyG)

**library** · by PyG team · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2019 · active

- **What it does:** The dominant GNN library: layers, datasets, samplers and utilities including LLM-graph helpers.
- **Good at:** Largest ecosystem; most graph foundation models are built on it; NVIDIA PhysicsNeMo now recommends it over DGL.
- **Weak at:** Memory use on big graphs needs sampling or sparse tensors; extension wheels must match torch/CUDA versions.
- **What people say:** Out-of-memory questions on large graphs are the classic issue; maintainers answer with sparse-tensor aggregation and neighbour sampling.
- **Links:** [Repo](https://github.com/pyg-team/pytorch_geometric) · [Home](https://docs.nvidia.com/physicsnemo/latest/resources/dgl_to_pyg_migration.html)
- **Discussion:** [1](https://github.com/pyg-team/pytorch_geometric/issues/2730)
- **Popularity:** 24,162 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “PyG *(PyTorch Geometric)* is a library built upon PyTorch to easily write and train Graph Neural Networks (GNNs) for a wide range of applications related to structured data.” [source](https://github.com/pyg-team/pytorch_geometric)
- **Discussions that name it:** [1](https://github.com/pyg-team/pytorch_geometric/pull/5972) · [2](https://github.com/pyg-team/pytorch_geometric/issues/3958)

### rustworkx and NetworKit

**library** · by Qiskit; NetworKit team · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0; MIT · released 2019 · active

- **What it does:** High-performance graph libraries in Rust (rustworkx) and C++ (NetworKit) for large networks.
- **Good at:** Large graphs on CPU without a GPU.
- **Weak at:** Smaller algorithm catalogue than NetworkX.
- **Research note (no link, unverified):** Frequently suggested as the fast, permissive alternative.
- **Links:** [Repo](https://github.com/Qiskit/rustworkx)
- **Popularity:** 1,793 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=38582285) · [2](https://github.com/Qiskit/rustworkx/pull/572) · [3](https://github.com/Qiskit/rustworkx/pull/220)

### ULTRA

**neural-model** · by DeepGraphLearning (Galkin et al.) · ~169k (about 2 MB checkpoint) params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2023-10 · maintained

- **What it does:** A foundation model for knowledge-graph reasoning: one tiny pretrained network predicts links on any multi-relational graph without per-graph training, by learning relative relation representations.
- **Good at:** Absurdly small; runs on CPU; zero-shot link prediction on new graphs; UltraQuery extends to logical queries.
- **Weak at:** Custom rspmm kernel only accelerates some message functions; GPU set-up depends on PyG versions; one-hop training means complex queries need score thresholds.
- **What people say:** Issues show people hitting PyG version mismatches and unable to get the Hugging Face loader onto GPU; the maintainer points to the distributed-launch route.
- **Links:** [Hugging Face](https://huggingface.co/mgalkin/ultra_50g) · [Repo](https://github.com/DeepGraphLearning/ULTRA) · [Paper](https://arxiv.org/abs/2310.04562)
- **Discussion:** [1](https://github.com/DeepGraphLearning/ULTRA/issues/31) · [2](https://github.com/DeepGraphLearning/ULTRA/issues/30)
- **Popularity:** 656 GitHub stars · 64 Hugging Face likes · 154 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “ULTRA is a foundation model for knowledge graph (KG) reasoning.” “Under the hood, ULTRA employs graph neural networks and modified versions of NBFNet.” [source](https://huggingface.co/mgalkin/ultra_50g)
- **When to use it, from the project's page** (picked by a model, not rewritten): “A single pre-trained ULTRA model performs link prediction tasks on any multi-relational graph with any entity / relation vocabulary.” [source](https://huggingface.co/mgalkin/ultra_50g)

### Deep Graph Library (DGL)

**library** · by DMLC · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 · released 2018 · stale

- **What it does:** GNN library on PyTorch, TensorFlow or MXNet backends.
- **Good at:** Large existing code base and tutorials; GraphPFN still depends on it.
- **Weak at:** Last commits mid-2025 and no official support for newer PyTorch; NVIDIA PhysicsNeMo is moving examples to PyG.
- **Research note (no link, unverified):** NVIDIA wrote a DGL-to-PyG migration guide, which is the strongest public signal that users are leaving it.
- **Links:** [Repo](https://github.com/dmlc/dgl) · [Home](https://docs.nvidia.com/physicsnemo/latest/resources/dgl_to_pyg_migration.html)
- **Popularity:** 14,306 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “DGL is an easy-to-use, high performance and scalable Python package for deep learning on graphs.” “We provide a variety of functions for computing with graph objects including efficient and customizable message passing primitives for Graph Neural Networks.” [source](https://github.com/dmlc/dgl)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=29273755) · [2](https://news.ycombinator.com/item?id=18856304) · [3](https://news.ycombinator.com/item?id=38947311)

### Graph-LLM hybrids (G-Retriever, GraphGPT)

**neural-model** · by XiaoxinHe et al.; HKUDS · GNN plus a 7B LLM params · memory need unknown · runs on nvidia · licence: MIT (G-Retriever); Apache-2.0 (GraphGPT) · released 2024 · stale

- **What it does:** Combine a graph encoder with an LLM for question answering over textual graphs and instruction-tuned graph tasks.
- **Good at:** Research reference for graph-RAG.
- **Weak at:** Need a 7B-class LLM (quantised builds would be required for 16 GB); repos idle since 2024-2025.
- **Research note (no link, unverified):** Mostly cited in surveys.
- **Links:** [Repo](https://github.com/XiaoxinHe/G-Retriever)
- **Popularity:** 560 GitHub stars · licence on record: MIT
- **When to use it, from the project's page** (picked by a model, not rewritten): “We introduce G-Retriever, a flexible question-answering framework targeting real-world textual graphs, applicable to multiple applications including scene graph understanding, common sense reasoning, and knowledge graph reasoning.” [source](https://github.com/XiaoxinHe/G-Retriever)

### GraphGPS

**neural-model** · by Rampasek et al. · recipe (configurable) params · needs about 0.5 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2022 · stale

- **What it does:** A recipe that mixes message passing with global attention for scalable graph transformers.
- **Good at:** Reference implementation for graph transformers.
- **Weak at:** Not updated since mid-2024.
- **Research note (no link, unverified):** Used as a baseline in graph transformer papers.
- **Links:** [Repo](https://github.com/rampasek/GraphGPS)
- **Popularity:** 888 GitHub stars · licence on record: MIT

### node2vec / DeepWalk / Karate Club

**classical-method** · by Grover and Leskovec; Rozemberczki · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT (node2vec); GPL-3.0 (Karate Club) · released 2016 · stale

- **What it does:** Random-walk and matrix-factorisation node embeddings that need no GPU and no labels.
- **Good at:** Simple, fast baselines that are still hard to beat on small graphs.
- **Weak at:** Reference repos idle since 2022 to 2024; no node features.
- **Research note (no link, unverified):** Still the first recipe in most 'embed my graph' tutorials.
- **Links:** [Repo](https://github.com/aditya-grover/node2vec)
- **Popularity:** 2,741 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/aditya-grover/node2vec/issues/2) · [2](https://github.com/aditya-grover/node2vec/issues/18) · [3](https://github.com/aditya-grover/node2vec/issues/61) · [4](https://github.com/aditya-grover/node2vec/issues/39) · [5](https://github.com/aditya-grover/node2vec/issues/10)

### OpenGraph and AnyGraph

**neural-model** · by HKU Data Intelligence Lab (HKUDS) · small graph transformers params · memory need unknown · runs on nvidia · licence: OpenGraph Apache-2.0; AnyGraph none stated · released 2024 · stale

- **What it does:** Early open graph foundation models trained across many graphs for zero-shot recommendation and node tasks.
- **Good at:** Historic reference points for cross-graph transfer.
- **Weak at:** Repos untouched since late 2024; AnyGraph has no licence file.
- **Research note (no link, unverified):** Cited in surveys; little hands-on discussion.
- **Links:** [Repo](https://github.com/HKUDS/OpenGraph)
- **Popularity:** 341 GitHub stars · licence on record: Apache-2.0

## Where to watch

- huggingface.co graph-ml tag
- DeepGraphLearning, yandex-research and HKUDS GitHub orgs
- Michael Galkin's graph foundation model writing and the LoG conference
- PyG releases and NVIDIA PhysicsNeMo docs
- arXiv cs.LG graph foundation model papers
