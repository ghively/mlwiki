# Classic graph algorithms and community detection (NetworkX, igraph, rustworkx, Leiden)

*Family: [Time series, tabular & classic ML](README.md) · 11 entries · maturity: mature · researched 2026-12-02*

Libraries that build graphs and run standard algorithms on them: shortest paths, centrality, matching, flows, and finding clusters (communities) of densely connected nodes.

**Uses:** social and citation network analysis; clustering single-cell or embedding neighbour graphs; knowledge-graph analytics; route and dependency analysis; circuit and compiler DAG handling

## State of play

NetworkX is the pure-Python default, comfortable for teaching and graphs up to modest sizes. igraph (C core with Python and R bindings), graph-tool and NetworKit are the faster options, rustworkx is a Rust-based library created for Qiskit's circuit graphs, and cuGraph targets NVIDIA GPUs. For community detection, Leiden (Traag, Waltman, van Eck) replaced Louvain because it guarantees connected communities; implementations live in leidenalg, igraph, graspologic and cuGraph. Infomap and graph-tool's stochastic block model inference are the main alternatives to modularity methods. Most of this runs on CPU; the practical limit is whether the graph fits in memory. Licence differences matter: igraph and leidenalg are GPL, NetworkX and rustworkx are permissive.

## What's still missing

Large-graph GPU community detection is limited to NVIDIA hardware; there is no widely used permissively licensed Leiden implementation with the flexibility of leidenalg.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [graph-tool](#graph-tool) | library | 0.5 GB | ≤16 GB | cpu | LGPL-3.0 | active |
| [graspologic](#graspologic) | library | 0.5 GB | ≤16 GB | cpu | MIT | maintained |
| [igraph (C library, python-igraph, R igraph)](#igraph-c-library-python-igraph-r-igraph) | library | 0.2 GB | ≤16 GB | cpu | GPL-2.0 | active |
| [Infomap](#infomap) | library | 0.3 GB | ≤16 GB | cpu, browser | GPL-3.0-or-later (dual: contact authors for non-copyleft terms) | active |
| [Leiden algorithm](#leiden-algorithm) | classical-method | 0.2 GB | ≤16 GB | cpu | n/a (published algorithm, several implementations) | active |
| [leidenalg](#leidenalg) | library | 0.3 GB | ≤16 GB | cpu | GPL-3.0 | maintained |
| [NetworKit](#networkit) | library | 0.5 GB | ≤16 GB | cpu | MIT | active |
| [NetworkX](#networkx) | library | 0.1 GB | ≤16 GB | cpu, browser | BSD-3-Clause | active |
| [NVIDIA cuGraph](#nvidia-cugraph) | library | ? | ? | nvidia | Apache-2.0 | active |
| [rustworkx](#rustworkx) | library | 0.2 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [scikit-network](#scikit-network) | library | 0.2 GB | ≤16 GB | cpu | BSD | maintained |

## Entries

### graph-tool

**library** · by Tiago Peixoto · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: LGPL-3.0 · released unknown · active

- **What it does:** A Python module with a C++/Boost core and OpenMP parallelism, with inferential community detection using stochastic block models (rather than modularity), plus the map equation and hierarchical random graphs. Current release is 4.1.
- **Good at:** Principled statistical community detection and fast algorithms.
- **Weak at:** Harder to install than pip packages (conda, distro packages or Docker).
- **Research note (no link, unverified):** The project page cautions against off-the-shelf modularity methods and recommends inferential approaches.
- **Links:** [Home](https://graph-tool.skewed.de/)

### graspologic

**library** · by graspologic-org · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · maintained

- **What it does:** A Python package for graph statistics, with embeddings, hypothesis tests and clustering tools.
- **Good at:** Statistical analysis of graphs and embeddings with a scikit-learn-style API.
- **Weak at:** Supports Python 3.9 to 3.12 per the repo page, so newer Python versions may lag.
- **Links:** [Repo](https://github.com/graspologic-org/graspologic)
- **Popularity:** 1,021 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “In this package, we provide utilities and algorithms designed for the processing and analysis of graphs with specialized graph statistical algorithms.” [source](https://github.com/graspologic-org/graspologic)
- **Discussions that name it:** [1](https://github.com/graspologic-org/graspologic/pull/419) · [2](https://github.com/graspologic-org/graspologic/pull/541) · [3](https://github.com/graspologic-org/graspologic/pull/562) · [4](https://github.com/graspologic-org/graspologic/pull/518) · [5](https://github.com/graspologic-org/graspologic/pull/336)

### igraph (C library, python-igraph, R igraph)

**library** · by igraph core team · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: GPL-2.0 · released unknown · active

- **What it does:** A C library for network analysis with efficiency and portability as stated goals, with Python, R and Mathematica bindings. Includes its own Leiden community detection that is faster but narrower than leidenalg.
- **Good at:** Fast analysis of mid-size to large graphs with a broad algorithm set, and community detection used widely in single-cell pipelines.
- **Weak at:** GPL licence is a concern for some products. Python binding has open reports on Leiden crashing on a scanpy graph and slow matplotlib import.
- **What people say:** Python issues include a Leiden crash on a scanpy graph, a request for Python 3.14 free-threading support, and a note that a pure-Python cycle basis beat the C core on grid graphs. The core repo has a pause on AI-assisted contributions pending a policy.
- **Links:** [Repo](https://github.com/igraph/igraph)
- **Discussion:** [1](https://github.com/igraph/python-igraph/issues)
- **Popularity:** 2,029 GitHub stars · licence on record: GPL-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=8754698)

### Infomap

**library** · by mapequation · needs about 0.3 GB of memory (estimate) · runs on cpu, browser · licence: GPL-3.0-or-later (dual: contact authors for non-copyleft terms) · released unknown · active

- **What it does:** Network clustering based on the map equation, with a command-line tool, Python and R packages, a JavaScript build and Docker images.
- **Good at:** Flow-based and multilevel community structure, including directed and higher-order networks.
- **Weak at:** GPL licence; results differ from modularity methods, which can surprise people.
- **What people say:** A leidenalg issue asks whether Infomap from igraph can be integrated, showing users compare the two approaches.
- **Links:** [Repo](https://github.com/mapequation/infomap)
- **Discussion:** [1](https://github.com/vtraag/leidenalg/issues/100)
- **Popularity:** 492 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/mapequation/infomap/pull/808)

### Leiden algorithm

**classical-method** · by V. Traag, L. Waltman, N. J. van Eck · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: n/a (published algorithm, several implementations) · released 2018 · active

- **What it does:** A community-detection method that fixes Louvain's tendency to produce poorly connected or even disconnected communities, guarantees connected communities, and is faster than Louvain.
- **Good at:** Clustering large networks into well-connected groups; the default in most modern pipelines.
- **Weak at:** Results still depend on the quality function and resolution you choose.
- **What people say:** Leiden implementations are widely adopted; leidenalg issues show users asking how to fix the number of clusters and reporting disconnected communities on very large graphs.
- **Links:** [Paper](https://arxiv.org/abs/1810.08473)
- **Discussion:** [1](https://github.com/vtraag/leidenalg/issues)

### leidenalg

**library** · by Vincent Traag · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released unknown · maintained

- **What it does:** The reference Python and C++ implementation of Leiden on top of python-igraph, supporting modularity, CPM, Significance, Surprise, multiplex optimisation and partial optimisation.
- **Good at:** The most flexible Leiden: many quality functions and multiplex networks.
- **Weak at:** GPL-3.0 licence; installation needs igraph C core and libleidenalg, which is harder on Windows. The igraph built-in Leiden is faster but only supports undirected graphs and modularity or CPM.
- **What people say:** Issues include a report that wheels were built without optimisation, a memory leak in aggregate_partition, an optimiser hang in multiplex runs, and disconnected communities on very large graphs.
- **Links:** [Repo](https://github.com/vtraag/leidenalg)
- **Discussion:** [1](https://github.com/vtraag/leidenalg/issues) · [2](https://github.com/vtraag/leidenalg/issues/242) · [3](https://github.com/vtraag/leidenalg/issues/175)
- **Popularity:** 803 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/vtraag/leidenalg/issues/35) · [2](https://github.com/vtraag/leidenalg/pull/40)

### NetworKit

**library** · by NetworKit team · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · active

- **What it does:** A toolkit for large-scale network analysis with C++ algorithms, Python via Cython, and OpenMP parallelism for graphs from thousands to billions of edges; includes parallel Louvain-style community detection.
- **Good at:** Multicore speed on large graphs with a permissive licence.
- **Weak at:** Smaller algorithm coverage than NetworkX; building from source needs OpenMP.
- **Links:** [Repo](https://github.com/networkit/networkit)
- **Popularity:** 888 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Built with efficiency and scalability at its core, NetworKit implements parallel graph algorithms that leverage multicore architectures to compute standard measures of network analysis.” “The toolkit is available as a Python module with high-performance C++ algorithms exposed through Cython, combining Python's interactivity and rich ecosystem with C++'s computational efficiency.” [source](https://github.com/networkit/networkit)
- **Discussions that name it:** [1](https://github.com/networkit/networkit/pull/624) · [2](https://github.com/networkit/networkit/pull/1553) · [3](https://github.com/networkit/networkit/pull/619) · [4](https://github.com/networkit/networkit/pull/1246) · [5](https://github.com/networkit/networkit/pull/1276)

### NetworkX

**library** · by community · needs about 0.1 GB of memory (estimate) · runs on cpu, browser · licence: BSD-3-Clause · released 2004 · active

- **What it does:** A pure-Python package for creating, manipulating and analysing networks, with a very wide set of algorithms and generators.
- **Good at:** Readable API, huge algorithm coverage, and the standard choice for teaching and prototyping.
- **Weak at:** Slow on very large graphs because it is pure Python; speed ups come from backends.
- **What people say:** Discussions show people proposing pure-Python speed ups (such as faster betweenness centrality), new backends like Arrow and Steiner tree, and extra community-detection variants.
- **Links:** [Repo](https://github.com/networkx/networkx)
- **Discussion:** [1](https://github.com/networkx/networkx/discussions)
- **Popularity:** 17,441 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9897108) · [2](https://news.ycombinator.com/item?id=9416223) · [3](https://news.ycombinator.com/item?id=9364787)

### NVIDIA cuGraph

**library** · by NVIDIA RAPIDS · memory need unknown · runs on nvidia · licence: Apache-2.0 · released unknown · active

- **What it does:** GPU-accelerated graph analytics in the RAPIDS suite with a NetworkX-like API that works on cuDF DataFrames.
- **Good at:** Large graphs where a GPU is available.
- **Weak at:** NVIDIA-only; memory requirement depends on graph size and is not stated on the repo page.
- **Links:** [Repo](https://github.com/rapidsai/cugraph)
- **Popularity:** 2,266 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “NVIDIA cuGraph is a collection of packages focused on GPU-accelerated graph analytics. cuGraph supports the creation and manipulation of graphs followed by the execution of scalable fast graph algorithms.” [source](https://github.com/rapidsai/cugraph)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49128242) · [2](https://news.ycombinator.com/item?id=49129027) · [3](https://news.ycombinator.com/item?id=49128773)

### rustworkx

**library** · by Qiskit community · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released unknown · active

- **What it does:** A Python graph library implemented in Rust, created as a faster replacement for NetworkX inside Qiskit's circuit compiler, with typed graph classes and many shortest-path algorithms.
- **Good at:** Faster graph operations in Python while staying permissively licensed.
- **Weak at:** API is not a drop-in NetworkX replacement and algorithm coverage is smaller.
- **What people say:** One commenter says rustworkx is older and much more mature than PyGraphina, with a larger collection of graph algorithms.
- **Links:** [Repo](https://github.com/Qiskit/rustworkx)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46194450)
- **Popularity:** 1,793 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “A high-performance, general-purpose graph library for Python, written in Rust.” [source](https://github.com/Qiskit/rustworkx)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=38582285)

### scikit-network

**library** · by community · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: BSD · released unknown · maintained

- **What it does:** Graph machine learning on SciPy sparse matrices with a scikit-learn-style API.
- **Good at:** Light-weight clustering, ranking and embedding on sparse graphs.
- **Weak at:** Smaller algorithm set than NetworkX or igraph.
- **What people say:** One commenter reports using it for work on a graph far larger than networkx could handle, alongside two other libraries, and notes that these tools cope with such graphs through sparse CSR representations.
- **Links:** [Repo](https://github.com/sknetwork-team/scikit-network)
- **Discussion:** [1](https://news.ycombinator.com/item?id=25638228)
- **Popularity:** 634 GitHub stars
- **Discussions that name it:** [1](https://github.com/sknetwork-team/scikit-network/issues/576) · [2](https://github.com/sknetwork-team/scikit-network/issues/498)

## Where to watch

- github.com/networkx/networkx discussions
- github.com/igraph
- github.com/vtraag/leidenalg
- github.com/Qiskit/rustworkx
- r/networkscience
