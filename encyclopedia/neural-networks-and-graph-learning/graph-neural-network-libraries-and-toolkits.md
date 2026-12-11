# Graph neural network libraries and toolkits

*Family: [Neural networks and graph learning](README.md) · 11 entries · maturity: moving-fast · researched 2026-12-03*

Software for building, training and testing neural networks on graph data.

**Uses:** Training graph models on your own data; Spatio-temporal forecasting on road or sensor networks; Detecting unusual nodes or transactions; Molecule and materials modelling; Comparing methods on standard datasets

## State of play

PyTorch Geometric and DGL are the two general libraries listed under graph ML; the tools here cover other frameworks and particular jobs. Several older projects are no longer maintained.

## What's still missing

Maintenance varies widely; check the last commit before depending on one.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [city2graph](#city2graph) | library | 2 GB | ≤16 GB | cpu, nvidia | BSD-3-Clause | active |
| [e3nn](#e3nn) | library | 2 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [GraphScope](#graphscope) | library | 8 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Open Graph Benchmark (OGB)](#open-graph-benchmark-ogb) | library | 4 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [PyTorch Geometric Temporal](#pytorch-geometric-temporal) | library | 2 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [Spektral](#spektral) | library | 2 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [TensorFlow GNN](#tensorflow-gnn) | library | 4 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [CogDL](#cogdl) | library | 2 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [Jraph](#jraph) | library | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |
| [StellarGraph](#stellargraph) | library | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |
| [TorchDrug](#torchdrug) | library | 4 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |

## Entries

### city2graph

**library** · by c2g-dev · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-3-Clause · released 2025-01 · active

- **What it does:** A Python library that turns geospatial data such as buildings, streets, public transport feeds, origin-destination matrices, zones and points of interest into spatial and heterogeneous graphs. It bridges GeoPandas, NetworkX and PyTorch Geometric so the same data can be used for network analysis and Graph Neural Networks.
- **Good at:** Builds many kinds of urban graphs (morphology, transport, mobility flows, proximity and contiguity graphs, metapaths) and converts them back and forth between GeoDataFrames, NetworkX and PyTorch Geometric Data/HeteroData. The core install works without PyTorch, which is only needed for GNN features.
- **Weak at:** It prepares graphs and tensors rather than providing GNN models or training itself, so you still need PyTorch Geometric for that. Its GNN features need a matching PyTorch install, and it is aimed at geospatial and urban data rather than general graph work.
- **Links:** [Repo](https://github.com/c2g-dev/city2graph) · [Home](https://city2graph.net)
- **Popularity:** 2,071 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46008502)

### e3nn

**library** · by e3nn developers · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2020-01 · maintained

- **What it does:** e3nn is a PyTorch library for building E(3)-equivariant neural networks, meaning networks with Euclidean symmetry. It provides core mathematical operations such as tensor products, spherical harmonics and equivariant linear layers.
- **Good at:** Gives modular building blocks for equivariant models, including irreps-based linear layers and tensor products that can optionally be compiled with torch.compile. It is documented, with a Colab notebook and citations to the foundational papers.
- **Weak at:** It is a low-level toolkit rather than a ready-made model, so you must design the architecture yourself. The API is still evolving, with breaking changes between minor versions, and compiled tensor products can be slow on the first calls.
- **What people say:** Commenters describe e3nn as academic software that is high-level by design, and suggest NVIDIA's cuEquivariance as the better performance baseline.
- **Links:** [Repo](https://github.com/e3nn/e3nn)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46705109) · [2](https://news.ycombinator.com/item?id=46706520)
- **Popularity:** 1,295 GitHub stars

### GraphScope

**library** · by Alibaba · needs about 8 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2020-10 · active

- **What it does:** GraphScope is a unified distributed graph computing platform from Alibaba that offers a Python interface for interactive graph queries, graph analytics and graph neural network training. It combines GRAPE, MaxGraph, Graph-Learn and the Vineyard in-memory store, and runs in standalone mode or on Kubernetes clusters.
- **Good at:** Covers several graph workloads in one environment: Gremlin traversal queries, built-in analytics algorithms such as k-core and triangle counting, and GNN training, with results passed between stages as graph columns. It installs with pip and models data as property graphs, with loaders for OGB and SNAP datasets.
- **Weak at:** It is built for large-scale distributed graph processing, so it is heavier than needed for small graphs on a single machine, where a lighter GNN library is simpler. The GNN examples shown use a TensorFlow backend, and Windows needs WSL2.
- **Links:** [Repo](https://github.com/alibaba/GraphScope) · [Home](https://graphscope.io)
- **Popularity:** 3,564 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41119519) · [2](https://news.ycombinator.com/item?id=35957347) · [3](https://news.ycombinator.com/item?id=29459741)

### Open Graph Benchmark (OGB)

**library** · by Stanford SNAP · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2019-11 · maintained

- **What it does:** A Python package of benchmark graph datasets, data loaders and evaluators for graph machine learning, covering node-, link- and graph-level prediction. Loaders work with PyTorch Geometric and DGL and handle automatic downloading and standardized splits.
- **Good at:** Gives a standardized way to load datasets and evaluate results, so different methods can be compared reliably. Covers diverse scales and domains, from small graphs that fit on one GPU to larger ones, including heterogeneous knowledge graphs.
- **Weak at:** It is a benchmark suite and data loader, not a model library. Medium and large datasets may need multiple GPUs or sampling and partitioning.
- **Links:** [Repo](https://github.com/snap-stanford/ogb) · [Home](https://ogb.stanford.edu)
- **Popularity:** 2,102 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/snap-stanford/ogb/issues/73) · [2](https://github.com/snap-stanford/ogb/issues/92) · [3](https://github.com/snap-stanford/ogb/pull/421) · [4](https://news.ycombinator.com/item?id=28072825)

### PyTorch Geometric Temporal

**library** · by Benedek Rozemberczki · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2020-06 · maintained

- **What it does:** A temporal extension library for PyTorch Geometric that collects dynamic and temporal graph neural network layers and spatio-temporal regression methods from published papers. It also provides dataset loaders, a train-test splitter and a temporal snapshot iterator for dynamic graphs.
- **Good at:** Offers many ready-made recurrent and attention-based temporal GNN models (e.g. DCRNN, GConvGRU, STGCN, MTGNN) with GPU support, benchmark datasets for epidemiology, web traffic, energy and sharing economy, and PyTorch Lightning integration. Index-batching and Dask-DDP distributed training help it scale to larger spatiotemporal datasets.
- **Weak at:** Requires PyTorch and PyTorch Geometric and is tied to their versions. It is oriented toward discrete-time snapshot graphs and spatiotemporal forecasting, so it is a weaker fit for continuous-time event-stream graphs.
- **What people say:** One Stack Overflow question asks how to handle time-series graph data in PyTorch Geometric, and whether PyG Temporal is the better choice.
- **Links:** [Repo](https://github.com/benedekrozemberczki/pytorch_geometric_temporal)
- **Discussion:** [1](https://stackoverflow.com/questions/64838556)
- **Popularity:** 2,994 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/benedekrozemberczki/pytorch_geometric_temporal/issues/87) · [2](https://github.com/benedekrozemberczki/pytorch_geometric_temporal/issues/93)

### Spektral

**library** · by Daniele Grattarola · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2019-01 · maintained

- **What it does:** Spektral is a Python library for building graph neural networks on top of the Keras API and TensorFlow 2. It provides graph convolutional and pooling layers, graph data containers, loaders, transforms and datasets.
- **Good at:** Offers many popular GNN layers (GCN, GAT, GraphSAGE, GIN, DiffPool and others) in a simple Keras-style interface, with utilities for batching and transforming graphs. It suits tasks like node classification, molecular property prediction, link prediction and graph generation.
- **Weak at:** It is tied to TensorFlow and Keras, so PyTorch users are better served elsewhere. The last release was in January 2024.
- **What people say:** One commenter suggests Spektral as a graph neural network alternative for TensorFlow and Keras users.
- **Links:** [Repo](https://github.com/danielegrattarola/spektral) · [Home](https://graphneural.network)
- **Discussion:** [1](https://news.ycombinator.com/item?id=25515188)
- **Popularity:** 2,404 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=19730607) · [2](https://github.com/danielegrattarola/spektral/issues/42)

### TensorFlow GNN

**library** · by Google · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2021-08 · active

- **What it does:** A library for building Graph Neural Networks on TensorFlow. It provides a GraphTensor type for graphs with multiple node and edge types, data preparation tools including a graph sampler, ready-to-use Keras models and layers, and a training orchestration API.
- **Good at:** Handles heterogeneous graphs natively and can sample subgraphs from very large graph databases into streams for training and inference using Apache Beam. It ships with ready-made models and Keras layers, and has Colab demos for molecular classification, OGBN-MAG and shortest paths.
- **Weak at:** It requires legacy Keras v2 and does not work with multi-backend Keras v3, so TF 2.16+ users need extra setup. It is developed and tested mainly on Linux and is tied to the TensorFlow ecosystem, so PyTorch users are better served elsewhere.
- **What people say:** One Stack Overflow question reports an index error during model.fit for a skeleton-based GNN built from the TF-GNN example.
- **Links:** [Repo](https://github.com/tensorflow/gnn)
- **Discussion:** [1](https://stackoverflow.com/questions/75712151)
- **Popularity:** 1,553 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/tensorflow/gnn/issues/7) · [2](https://github.com/tensorflow/gnn/issues/24) · [3](https://github.com/tensorflow/gnn/issues/5) · [4](https://news.ycombinator.com/item?id=29270836)

### CogDL

**library** · by THUDM · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2019-03 · stale

- **What it does:** CogDL is a PyTorch-based graph deep learning toolkit for training and comparing baseline or custom GNN models on tasks such as node classification and graph classification. It offers an experiment API, a command-line script, and many built-in models and datasets.
- **Good at:** It makes it easy to run and compare models on standard datasets with a single call, including multiple seeds, multi-GPU runs and hyper-parameter search. It also provides optimized operators such as a fast SpMM to speed up GNN training and save GPU memory, and it can reuse PyTorch Geometric layers.
- **Weak at:** The fast GPU operators are described as still in testing and may not work under some CUDA versions. For the largest or most actively maintained ecosystem of GNN models, a library such as PyTorch Geometric or DGL may be the better choice.
- **Links:** [Repo](https://github.com/THUDM/CogDL) · [Home](https://cogdl.ai)
- **Popularity:** 1,819 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/THUDM/CogDL/issues/241) · [2](https://github.com/THUDM/CogDL/issues/396) · [3](https://github.com/THUDM/CogDL/issues/366) · [4](https://github.com/THUDM/CogDL/issues/339)

### Jraph

**library** · by Google DeepMind · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2020-11 · stale

- **What it does:** Jraph is a lightweight library for building graph neural networks in JAX. It provides a GraphsTuple data structure for graphs, utilities for batching and padding, and a zoo of forkable message-passing models.
- **Good at:** Handles variable-shaped graphs under jit via padding and masking, and batches many graphs into one GraphsTuple. It stays flexible by not prescribing how models are written, and it includes examples for pmap, OGB datasets and distributed training of very large graphs.
- **Weak at:** It does not manage parameters, so you must pair it with Haiku or Flax to build and train models. Its model zoo is meant as reference code to fork, not a large catalog of ready-made layers, and it is tied to the JAX ecosystem.
- **Links:** [Repo](https://github.com/google-deepmind/jraph) · [Home](https://jraph.readthedocs.io/en/latest/)
- **Popularity:** 1,476 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/google-deepmind/jraph/pull/37) · [2](https://github.com/google-deepmind/jraph/issues/31)

### StellarGraph

**library** · by CSIRO Data61 · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2018-04 · stale

- **What it does:** StellarGraph is a Python library for machine learning on graphs and networks, built on TensorFlow 2, Keras, Pandas and NumPy. It provides graph algorithms such as GCN, GAT, GraphSAGE and HinSAGE for node and edge representation learning, node classification, link prediction and whole-graph classification.
- **Good at:** It handles many graph types, including homogeneous, heterogeneous, knowledge graphs and weighted graphs, and its models are ordinary Keras models that work with Pandas and scikit-learn. It ships many narrated example notebooks that make it easy to get started.
- **Weak at:** It is tied to TensorFlow 2 and Keras and recommends an old Python version (3.6), so it may not suit PyTorch-based workflows or current Python environments. The project is no longer actively maintained, so newer libraries such as PyTorch Geometric or DGL are usually better for current work.
- **What people say:** One maintainer notes that the library focuses on graphs that fit in memory, because out-of-core data adds caching and data-management complexity.
- **Links:** [Repo](https://github.com/stellargraph/stellargraph) · [Home](https://stellargraph.readthedocs.io/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=22564851)
- **Popularity:** 3,067 GitHub stars · licence on record: Apache-2.0

### TorchDrug

**library** · by DeepGraphLearning · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2021-08 · stale

- **What it does:** TorchDrug is a PyTorch-based machine learning toolbox for drug discovery, built around graph-structured data and molecules. It provides graph operations, common datasets, standard models such as GIN, and task and training components.
- **Good at:** Makes it easy to build graph and molecule pipelines, such as property prediction on Tox21, with little code and without domain knowledge. The same Engine runs on single or multiple CPUs and GPUs, and experiments can be tracked with Weights & Biases.
- **Weak at:** It does not support Apple's mps devices, and the Apple Silicon install requires compiling torch-scatter and torch-cluster from source. It also depends on those extension packages and targets Python 3.7 to 3.10, so setup on newer environments can be difficult.
- **Links:** [Repo](https://github.com/DeepGraphLearning/torchdrug) · [Home](https://torchdrug.ai/)
- **Popularity:** 1,593 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/DeepGraphLearning/torchdrug/issues/8) · [2](https://github.com/DeepGraphLearning/torchdrug/issues/116) · [3](https://github.com/DeepGraphLearning/torchdrug/issues/131) · [4](https://github.com/DeepGraphLearning/torchdrug/issues/191) · [5](https://github.com/DeepGraphLearning/torchdrug/issues/48)

## Where to watch

- github.com/pyg-team/pytorch_geometric
- github.com/snap-stanford/ogb
