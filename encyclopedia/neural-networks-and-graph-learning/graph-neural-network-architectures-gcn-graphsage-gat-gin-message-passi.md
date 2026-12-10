# Graph neural network architectures (GCN, GraphSAGE, GAT, GIN, message passing)

*Family: [Neural networks and graph learning](README.md) · 11 entries · maturity: mature · researched 2026-12-03*

Neural networks that learn from things and the connections between them, by passing information along the edges of a graph.

**Uses:** Classifying nodes such as accounts, papers or devices; Predicting missing or future links; Predicting properties of whole graphs such as molecules; Recommendations over user and item graphs

## State of play

The core designs are well established and implemented in the main graph libraries. Choosing between them depends on graph size, whether new nodes appear after training, and how much neighbours differ from each other.

## What's still missing

These are methods, not pretrained models: each is trained on your own graph.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ChebNet (spectral graph convolution)](#chebnet-spectral-graph-convolution) | classical-method | 1 GB | ≤16 GB | cpu, nvidia | n/a | maintained |
| [Graph attention network (GAT)](#graph-attention-network-gat) | classical-method | 1 GB | ≤16 GB | cpu, nvidia | n/a | maintained |
| [Graph attention network v2 (GATv2)](#graph-attention-network-v2-gatv2) | classical-method | 1 GB | ≤16 GB | cpu, nvidia | n/a | maintained |
| [Graph convolutional network (GCN)](#graph-convolutional-network-gcn) | classical-method | 1 GB | ≤16 GB | cpu, nvidia | n/a | maintained |
| [Graph isomorphism network (GIN)](#graph-isomorphism-network-gin) | classical-method | 1 GB | ≤16 GB | cpu, nvidia | n/a | maintained |
| [GraphSAGE](#graphsage) | classical-method | 1 GB | ≤16 GB | cpu, nvidia | n/a | maintained |
| [Heterogeneous graph transformer (HGT)](#heterogeneous-graph-transformer-hgt) | classical-method | 1 GB | ≤16 GB | cpu, nvidia | n/a | maintained |
| [Message passing neural network (MPNN)](#message-passing-neural-network-mpnn) | classical-method | 1 GB | ≤16 GB | cpu, nvidia | n/a | maintained |
| [Relational graph convolutional network (R-GCN)](#relational-graph-convolutional-network-r-gcn) | classical-method | 1 GB | ≤16 GB | cpu, nvidia | n/a | maintained |
| [Simplified graph convolution (SGC)](#simplified-graph-convolution-sgc) | classical-method | 1 GB | ≤16 GB | cpu, nvidia | n/a | maintained |
| [Temporal graph network (TGN)](#temporal-graph-network-tgn) | classical-method | 1 GB | ≤16 GB | cpu, nvidia | n/a | maintained |

## Entries

### ChebNet (spectral graph convolution)

**classical-method** · by Defferrard et al. · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: n/a · released 2016-06 · maintained

- **What it does:** ChebNet generalizes convolutional neural networks from regular grids to graphs using spectral graph theory, with fast localized convolutional filters. It is designed to work on any graph structure, such as social networks, brain connectomes or word embeddings.
- **Good at:** It offers linear computational complexity and constant learning complexity like classical CNNs, while working on arbitrary graph structures. It learns local, stationary and compositional features on graphs.
- **Weak at:** Spectral filters are tied to the graph Laplacian, so a model trained on one graph structure does not transfer well to different graphs. Spatial approaches like GraphSAGE or GAT are usually a better fit for inductive settings or when varying neighbor importance matters.
- **What people say:** No community discussion linked yet.
- **Links:** [Paper](https://arxiv.org/abs/1606.09375)

### Graph attention network (GAT)

**classical-method** · by Velickovic et al. · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: n/a · released 2017-10 · maintained

- **What it does:** A graph neural network architecture that uses masked self-attention layers so each node attends over its neighbors' features. This lets it assign different weights to different neighbors when building node representations.
- **Good at:** Learns different weights for different neighbors without costly matrix operations such as inversion or needing the graph structure upfront. It works on both transductive and inductive problems, including test graphs unseen during training.
- **Weak at:** Attention over every neighbor adds computation and memory cost compared with simple convolution or mean aggregation, which can matter on very large or dense graphs. A simpler GCN or GraphSAGE may be enough when neighbors do not need distinct weights.
- **What people say:** One Stack Overflow question reports that a custom GAT layer runs on CPU but fails with a CUDA illegal address error on GPU.
- **Links:** [Paper](https://arxiv.org/abs/1710.10903)
- **Discussion:** [1](https://stackoverflow.com/questions/64289716)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46332481) · [2](https://news.ycombinator.com/item?id=42470817) · [3](https://news.ycombinator.com/item?id=22523771)

### Graph attention network v2 (GATv2)

**classical-method** · by Brody et al. · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: n/a · released 2021-05 · maintained

- **What it does:** GATv2 is a graph attention network variant in which each node attends to its neighbors using dynamic attention, obtained by changing the order of operations in the original GAT scoring function. It is available in PyTorch Geometric, the Deep Graph Library and the TensorFlow GNN library.
- **Good at:** It is strictly more expressive than GAT because its attention ranking can depend on the query node, so it can fit problems where GAT's static attention fails. It outperformed GAT across 11 OGB and other benchmarks at matching parametric cost.
- **Weak at:** Like other attention-based message-passing GNNs, it must compute scores over every edge, so it costs more than a plain GCN on very large graphs. On simple graphs where plain GCN or GraphSAGE already works, the extra expressiveness may bring little gain.
- **What people say:** No community discussion linked yet.
- **Links:** [Paper](https://arxiv.org/abs/2105.14491)

### Graph convolutional network (GCN)

**classical-method** · by Kipf and Welling · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: n/a · released 2016-09 · maintained

- **What it does:** A convolutional neural network architecture that operates directly on graph-structured data for semi-supervised learning, such as classifying nodes. It is motivated by a localized first-order approximation of spectral graph convolutions and learns hidden representations that encode both local graph structure and node features.
- **Good at:** Scales linearly with the number of graph edges, so it is efficient on large sparse graphs. It combines node features with local structure and performed well on citation network and knowledge graph experiments.
- **Weak at:** It typically needs the full graph during training (transductive), which makes it awkward for unseen nodes or very large graphs without sampling. Its fixed neighbor averaging treats all neighbors equally, so GAT or GraphSAGE may suit better when attention weights or inductive learning are needed, and deep stacks tend to over-smooth.
- **Links:** [Paper](https://arxiv.org/abs/1609.02907)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50418525) · [2](https://news.ycombinator.com/item?id=45327706) · [3](https://news.ycombinator.com/item?id=44575869)

### Graph isomorphism network (GIN)

**classical-method** · by Xu et al. · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: n/a · released 2018-10 · maintained

- **What it does:** GIN is a graph neural network architecture that updates each node by aggregating and transforming its neighbors' representation vectors. It is designed to be as discriminative as the Weisfeiler-Lehman graph isomorphism test.
- **Good at:** It is provably the most expressive among message-passing GNNs, so it can tell apart simple graph structures that GCN and GraphSAGE cannot. It performed strongly on graph classification benchmarks.
- **Weak at:** Its expressive power is capped by the Weisfeiler-Lehman test, so it cannot distinguish some non-isomorphic graphs. It has no built-in attention or edge-feature handling, so other architectures may suit tasks that need those.
- **What people say:** Users ask for learning material on GIN and GAT in PyTorch beyond the papers, and how to feed a fully connected network through Spektral's DisjointLoader to compare it with GIN.
- **Links:** [Paper](https://arxiv.org/abs/1810.00826)
- **Discussion:** [1](https://stackoverflow.com/questions/70801537) · [2](https://stackoverflow.com/questions/69476773)

### GraphSAGE

**classical-method** · by Stanford · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: n/a · released 2017-06 · maintained

- **What it does:** GraphSAGE is an inductive framework for graph node embeddings that learns a function which samples and aggregates features from a node's local neighborhood, instead of training a separate embedding per node.
- **Good at:** It generates embeddings for previously unseen nodes and even entirely unseen graphs by using node features such as text attributes. It was shown on node classification over citation, Reddit post and protein-protein interaction graphs.
- **Weak at:** It depends on informative node features, so it is a poor fit when nodes have no attributes. Neighborhood sampling adds variance and can lose information from the full neighborhood, and models with attention-based or more expressive aggregation may suit some tasks better.
- **What people say:** Users ask why GraphSAGE results differ between runs in DGL and StellarGraph, how to predict links involving a new node with a PyG autoencoder, and whether StellarGraph's GraphSAGE can use weighted edges.
- **Links:** [Paper](https://arxiv.org/abs/1706.02216)
- **Discussion:** [1](https://stackoverflow.com/questions/64142041) · [2](https://stackoverflow.com/questions/76099383) · [3](https://stackoverflow.com/questions/57259920) · [4](https://stackoverflow.com/questions/58549321)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=29272352) · [2](https://news.ycombinator.com/item?id=26014864)

### Heterogeneous graph transformer (HGT)

**classical-method** · by UCLA and Microsoft · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: n/a · released 2020-03 · maintained

- **What it does:** A graph neural network architecture for heterogeneous graphs with multiple node and edge types. It uses node- and edge-type dependent parameters to compute attention over each edge, and keeps dedicated representations per type.
- **Good at:** Models graphs with varied node and edge types, handles dynamic graphs through relative temporal encoding, and scales to very large graphs via its HGSampling mini-batch sampler.
- **Weak at:** Adds type-specific parameters and attention, so it is heavier than simpler GNNs like GCN or GraphSAGE and is unnecessary on homogeneous graphs.
- **What people say:** No community discussion linked yet.
- **Links:** [Paper](https://arxiv.org/abs/2003.01332)

### Message passing neural network (MPNN)

**classical-method** · by Google · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: n/a · released 2017-04 · maintained

- **What it does:** A common framework that unifies several existing graph neural network models for molecules. They learn a message passing step and an aggregation procedure to compute a function over an entire input graph, and the models are invariant to molecular symmetries.
- **Good at:** Supervised prediction of molecular properties for chemistry, drug discovery and materials science. Variants within the framework reached state of the art results on an important molecular property prediction benchmark.
- **Weak at:** It is a general framework rather than one fixed model, so results depend on the variant chosen and how it is tuned. Plain message passing can be costly on datasets with larger molecules, and other approaches may suit non-graph data better.
- **What people say:** No community discussion linked yet.
- **Links:** [Paper](https://arxiv.org/abs/1704.01212)

### Relational graph convolutional network (R-GCN)

**classical-method** · by Schlichtkrull et al. · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: n/a · released 2017-03 · maintained

- **What it does:** R-GCN is a graph convolutional network built for multi-relational data such as knowledge graphs. It is applied to link prediction (recovering missing subject-predicate-object triples) and entity classification (recovering missing entity attributes).
- **Good at:** Handles highly multi-relational graphs and works well as a stand-alone model for entity classification. As an encoder it can improve factorization decoders such as DistMult for link prediction by accumulating evidence over multiple steps in the relational graph.
- **Weak at:** Uses separate weights for each relation type, so parameters grow with the number of relations unless basis or block-diagonal regularization is used. For graphs with a single relation type, a plain GCN, GraphSAGE or GAT is simpler.
- **What people say:** No community discussion linked yet.
- **Links:** [Paper](https://arxiv.org/abs/1703.06103)

### Simplified graph convolution (SGC)

**classical-method** · by Wu et al. · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: n/a · released 2019-02 · maintained

- **What it does:** SGC simplifies a Graph Convolutional Network by removing nonlinearities and collapsing the weight matrices between layers. The result is a fixed low-pass graph filter followed by a linear classifier.
- **Good at:** It matches the accuracy of fuller GCNs on many downstream tasks while being simpler, more interpretable and able to scale to larger datasets. It is also much faster than FastGCN.
- **Weak at:** Being a linear model with a fixed filter, it cannot learn adaptive neighbor weighting or complex nonlinear feature interactions, so attention-based or more expressive GNNs such as GAT or GIN may do better on harder graphs.
- **What people say:** No community discussion linked yet.
- **Links:** [Paper](https://arxiv.org/abs/1902.07153)

### Temporal graph network (TGN)

**classical-method** · by Twitter · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: n/a · released 2020-06 · maintained

- **What it does:** A generic framework for deep learning on dynamic graphs represented as sequences of timed events. It combines memory modules with graph-based operators to learn from graphs whose features or connectivity change over time.
- **Good at:** Handles evolving graphs in both transductive and inductive prediction tasks, and is described as computationally efficient. It is general enough that several earlier dynamic-graph models can be expressed as special cases of it.
- **Weak at:** Built for event-stream dynamic graphs, so it adds needless complexity for static graphs, where GCN, GraphSAGE or GAT are simpler choices. Its per-node memory and event-ordered batching also make it more involved to train and tune.
- **What people say:** No community discussion linked yet.
- **Links:** [Paper](https://arxiv.org/abs/2006.10637)

## Where to watch

- github.com/pyg-team/pytorch_geometric
- r/MachineLearning
