# Clustering and dimensionality reduction

*Family: [Time series, tabular & classic ML](README.md) · 17 entries · maturity: mature · researched 2026-12-02*

Groups similar rows without labels (k-means, density, hierarchical, graph methods) and squeezes many columns or embeddings into a few for compression, plotting or noise removal.

**Uses:** Customer and document segmentation; Visualising embeddings and datasets; Topic modelling pipelines (UMAP plus HDBSCAN); Compression and denoising before modelling; Single-cell and scientific data exploration

## State of play

scikit-learn covers the basics (k-means, mini-batch k-means, Gaussian mixtures, agglomerative, DBSCAN, HDBSCAN, spectral, PCA, t-SNE, Isomap) and is the default. For visualisation, UMAP (0.6.0 in November 2026) displaced t-SNE in most workflows, with PaCMAP, TriMap and openTSNE as alternatives; for density clustering, HDBSCAN is the go-to and is now in scikit-learn itself. GPU users get the same algorithms from NVIDIA cuML, which is widely recommended as much faster than CPU UMAP. Practitioners repeatedly warn that cluster sizes and between-cluster distances in UMAP or t-SNE plots mean little, so plots should be checked with other methods. BERTopic and Apple's Embedding Atlas show the current pattern: embed text with a small model, reduce with UMAP, cluster with HDBSCAN, then browse locally. Everything here fits comfortably in 16 GB for typical datasets.

## What's still missing

Nothing missing as an open method. The open problem is validation: no widely accepted way to trust cluster shapes and distances in 2-D projections, and little independent comparison of PaCMAP, UMAP and t-SNE on practitioner data.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [BERTopic](#bertopic) | library | 3 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [cuML (UMAP, t-SNE, HDBSCAN, k-means on GPU)](#cuml-umap-t-sne-hdbscan-k-means-on-gpu) | library | 4 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [Embedding Atlas](#embedding-atlas) | tool-app | 1 GB | ≤16 GB | cpu, apple, browser | MIT | active |
| [Faiss (k-means and similarity search)](#faiss-k-means-and-similarity-search) | library | 2 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [HDBSCAN](#hdbscan) | library | 0.5 GB | ≤16 GB | cpu | BSD-3-Clause | maintained |
| [k-means and Gaussian mixtures (methods)](#k-means-and-gaussian-mixtures-methods) | classical-method | 0.1 GB | ≤16 GB | cpu, mcu, browser | n/a (method; open implementations) | active |
| [leidenalg (graph community detection)](#leidenalg-graph-community-detection) | library | 0.5 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [openTSNE](#opentsne) | library | 1 GB | ≤16 GB | cpu | BSD-3-Clause | maintained |
| [PaCMAP](#pacmap) | library | 1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [PCA, TruncatedSVD and randomized PCA](#pca-truncatedsvd-and-randomized-pca) | classical-method | 0.1 GB | ≤16 GB | cpu, mcu, browser | n/a (method; open implementations) | active |
| [PHATE](#phate) | library | 1 GB | ≤16 GB | cpu | Yale non-commercial licence | maintained |
| [scikit-learn (cluster and decomposition)](#scikit-learn-cluster-and-decomposition) | library | 0.3 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [scikit-learn-extra (k-medoids) and kmodes](#scikit-learn-extra-k-medoids-and-kmodes) | library | 0.2 GB | ≤16 GB | cpu | BSD-3-Clause (extra); MIT (kmodes) | maintained |
| [t-SNE (method)](#t-sne-method) | classical-method | 0.5 GB | ≤16 GB | cpu, nvidia | n/a (method; open implementations) | maintained |
| [TriMap](#trimap) | library | 1 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [tslearn (DTW k-means)](#tslearn-dtw-k-means) | library | 0.5 GB | ≤16 GB | cpu | BSD-2-Clause | active |
| [UMAP](#umap) | library | 1 GB | ≤16 GB | cpu | BSD-3-Clause | active |

## Entries

### BERTopic

**library** · by community (Maarten Grootendorst) · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2020-09 · active

- **What it does:** Topic modelling pipeline: sentence embeddings, UMAP reduction, HDBSCAN clustering and class-based TF-IDF to label topics.
- **Good at:** Readable topics from text with a small local embedding model; modular steps you can swap.
- **Weak at:** Topic quality depends on the embedding model and UMAP/HDBSCAN settings; many documents end up as noise.
- **Research note (no link, unverified):** An HN guide on clustering LLM chat transcripts with HDBSCAN reflects how common this embed-reduce-cluster pattern has become.
- **Links:** [Repo](https://github.com/MaartenGr/BERTopic)
- **Popularity:** 7,996 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “By default, the main steps for topic modeling with BERTopic are sentence-transformers, UMAP, HDBSCAN, and c-TF-IDF run in sequence.” [source](https://github.com/MaartenGr/BERTopic)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46762752) · [2](https://news.ycombinator.com/item?id=46571881) · [3](https://news.ycombinator.com/item?id=42755351) · [4](https://news.ycombinator.com/item?id=42471133) · [5](https://github.com/MaartenGr/BERTopic/issues/90) · [6](https://github.com/MaartenGr/BERTopic/issues/151)

### cuML (UMAP, t-SNE, HDBSCAN, k-means on GPU)

**library** · by NVIDIA RAPIDS · needs about 4 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2018-10 · active

- **What it does:** GPU implementations of k-means, DBSCAN, HDBSCAN, PCA, UMAP and t-SNE with a scikit-learn-like API.
- **Good at:** Order-of-magnitude speed-ups for UMAP and clustering on millions of points, within an NVIDIA GPU's memory.
- **Weak at:** NVIDIA only; results differ slightly from CPU versions; 16 GB VRAM caps dataset size.
- **What people say:** A commenter on the How UMAP Works thread said that if you have a GPU, cuML's UMAP is much much faster than the original Python code.
- **Links:** [Repo](https://github.com/rapidsai/cuml)
- **Discussion:** [1](https://news.ycombinator.com/item?id=21155058)
- **Popularity:** 5,332 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43965121) · [2](https://news.ycombinator.com/item?id=45397458)

### Embedding Atlas

**tool-app** · by Apple · needs about 1 GB of memory (estimate) · runs on cpu, apple, browser · licence: MIT · released 2025-05 · active

- **What it does:** An open-source tool for interactive visualisation, clustering and search of large embedding sets, running locally in the browser or a notebook.
- **Good at:** Exploring millions of embeddings with cross-filtering and automatic labels, without sending data to a cloud service.
- **Weak at:** Visualisation tool, not an algorithm library; relies on UMAP-style projections.
- **Research note (no link, unverified):** About 5,000 GitHub stars and frequent releases (0.26 in October 2026).
- **Links:** [Repo](https://github.com/apple/embedding-atlas)
- **Popularity:** 5,065 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Embedding Atlas is a tool that provides interactive visualizations for large embeddings and their metadata.” [source](https://github.com/apple/embedding-atlas)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44889790) · [2](https://github.com/apple/embedding-atlas/issues/50)

### Faiss (k-means and similarity search)

**library** · by Meta · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2017-02 · active

- **What it does:** A library for similarity search and clustering of dense vectors, with very fast k-means and product quantisation on CPU or GPU.
- **Good at:** Clustering millions of embeddings and compressing vectors.
- **Weak at:** Vector-oriented; not a general clustering toolkit.
- **What people say:** An HN commenter on a clustering article said any article on clustering should mention the ANN benchmarks and the state of the art in nearest-neighbour search.
- **Links:** [Repo](https://github.com/facebookresearch/faiss)
- **Discussion:** [1](https://news.ycombinator.com/item?id=23808821)
- **Popularity:** 42,011 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Faiss is a library for efficient similarity search and clustering of dense vectors.” [source](https://github.com/facebookresearch/faiss)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50733451) · [2](https://news.ycombinator.com/item?id=50441319)

### HDBSCAN

**library** · by community (Leland McInnes et al.) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2015-04 · maintained

- **What it does:** Hierarchical density-based clustering that finds clusters of varying density, labels noise points and needs only a minimum cluster size.
- **Good at:** No need to pick the number of clusters; finds odd-shaped clusters and outliers; also available inside scikit-learn.
- **Weak at:** Needs dimensionality reduction first in high dimensions; can mark most points as noise with a bad setting.
- **What people say:** An HN commenter used it in a master's thesis, said it works well on high-dimensional data when paired with UMAP and recommended DBCV for validating clusters; another thread discussed clustering on UMAP outputs.
- **Links:** [Repo](https://github.com/scikit-learn-contrib/hdbscan)
- **Discussion:** [1](https://news.ycombinator.com/item?id=23808821) · [2](https://news.ycombinator.com/item?id=21155058)
- **Popularity:** 3,163 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50435768) · [2](https://news.ycombinator.com/item?id=50213043) · [3](https://news.ycombinator.com/item?id=48132621) · [4](https://github.com/scikit-learn-contrib/hdbscan/issues/457) · [5](https://github.com/scikit-learn-contrib/hdbscan/issues/600) · [6](https://github.com/scikit-learn-contrib/hdbscan/issues/258)

### k-means and Gaussian mixtures (methods)

**classical-method** · by community · needs about 0.1 GB of memory (estimate) · runs on cpu, mcu, browser · licence: n/a (method; open implementations) · released 1957 · active

- **What it does:** k-means assigns points to the nearest of k centres; Gaussian mixtures fit soft, elliptical clusters with expectation-maximisation.
- **Good at:** Fast, interpretable segmentation when clusters are roughly round.
- **Weak at:** You must choose k; sensitive to scaling and outliers.
- **Links:** [Repo](https://github.com/scikit-learn/scikit-learn)
- **Popularity:** 68,451 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42096484)

### leidenalg (graph community detection)

**library** · by community (Vincent Traag) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2018-08 · active

- **What it does:** The Leiden algorithm for clustering graphs and neighbour networks, widely used for single-cell and network data.
- **Good at:** High-quality graph clusters at scale.
- **Weak at:** GPL licence; needs a graph, not raw features.
- **What people say:** One thread asks why Leiden fails to find clusters on the iris dataset, while the documented example on a graph works.
- **Links:** [Repo](https://github.com/vtraag/leidenalg)
- **Discussion:** [1](https://stackoverflow.com/questions/76270413)
- **Popularity:** 803 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/vtraag/leidenalg/issues/35) · [2](https://github.com/vtraag/leidenalg/pull/46)

### openTSNE

**library** · by community (Pavlin Policar) · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2018-06 · maintained

- **What it does:** A fast, extensible t-SNE implementation with FFT-accelerated interpolation, the ability to embed new points into an existing map, and multi-scale affinities.
- **Good at:** Large t-SNE runs on CPU; adding new data to a reference embedding.
- **Weak at:** Last release was August 2024; t-SNE shares the misreading hazards described by Distill.
- **What people say:** In the classic Distill t-SNE thread, HN readers asked whether standalone packages existed and pointed out that a single global perplexity cannot capture all cluster scales.
- **Links:** [Repo](https://github.com/pavlin-policar/openTSNE)
- **Discussion:** [1](https://news.ycombinator.com/item?id=12713388)
- **Popularity:** 1,626 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/pavlin-policar/openTSNE/issues/101) · [2](https://github.com/pavlin-policar/openTSNE/issues/7)

### PaCMAP

**library** · by Duke (Yingfan Wang et al.) · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2020-08 · active

- **What it does:** Pairwise-controlled manifold approximation that preserves both local and global structure using three types of point pairs.
- **Good at:** More faithful global layout than t-SNE or UMAP at similar speed, with fewer parameters.
- **Weak at:** Smaller community; fewer integrations.
- **What people say:** An HN commenter on the Understanding UMAP thread called PaCMAP the current state of the art in dimensionality reduction.
- **Links:** [Repo](https://github.com/YingfanWang/PaCMAP)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40266922)
- **Popularity:** 1,035 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “PaCMAP (Pairwise Controlled Manifold Approximation) is a dimensionality reduction method that can be used for visualization, preserving both local and global structure of the data in original space.” [source](https://github.com/YingfanWang/PaCMAP)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45013180) · [2](https://github.com/YingfanWang/PaCMAP/issues/94)

### PCA, TruncatedSVD and randomized PCA

**classical-method** · by community · needs about 0.1 GB of memory (estimate) · runs on cpu, mcu, browser · licence: n/a (method; open implementations) · released 1901 · active

- **What it does:** Projects data onto directions of maximum variance; randomized and incremental variants handle big matrices, and TruncatedSVD works on sparse text matrices.
- **Good at:** Fast, deterministic compression and denoising; the usual first step before UMAP or clustering.
- **Weak at:** Linear only; the first components may not reveal cluster structure.
- **What people say:** Users ask which Python implementation of PCA to use for high-dimensional data, with one thread asking whether NumPy or SciPy provide a ready-made version beyond SVD. Another asks how to identify which original features matter after PCA, since components mix the inputs.
- **Links:** [Repo](https://github.com/scikit-learn/scikit-learn)
- **Discussion:** [1](https://stackoverflow.com/questions/1730600) · [2](https://stackoverflow.com/questions/50796024)
- **Popularity:** 68,451 GitHub stars · licence on record: BSD-3-Clause

### PHATE

**library** · by Yale (Krishnaswamy Lab) · needs about 1 GB of memory (estimate) · runs on cpu · licence: Yale non-commercial licence · released 2017-04 · maintained

- **What it does:** Diffusion-based embedding that reveals trajectories and branches, built for biological data such as single-cell experiments.
- **Good at:** Continuous progressions and branching structure.
- **Weak at:** Non-commercial licence; designed for biology.
- **Links:** [Repo](https://github.com/KrishnaswamyLab/PHATE)
- **Popularity:** 565 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “PHATE uses a novel conceptual framework for learning and visualizing the manifold to preserve both local and global distances.” [source](https://github.com/KrishnaswamyLab/PHATE)
- **Discussions that name it:** [1](https://github.com/KrishnaswamyLab/PHATE/issues/135) · [2](https://github.com/KrishnaswamyLab/PHATE/issues/95)

### scikit-learn (cluster and decomposition)

**library** · by scikit-learn community · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2010-08 · active

- **What it does:** Reference implementations of KMeans, MiniBatchKMeans, GaussianMixture, AgglomerativeClustering, DBSCAN, HDBSCAN, SpectralClustering, PCA, TruncatedSVD, t-SNE, Isomap and more.
- **Good at:** The stable, documented baseline for every method here; pipelines and metrics included.
- **Weak at:** CPU only; t-SNE and spectral clustering do not scale to millions of points.
- **What people say:** Intel's sklearnex extension was launched on HN as a way to speed up scikit-learn on CPUs.
- **Links:** [Repo](https://github.com/scikit-learn/scikit-learn)
- **Discussion:** [1](https://news.ycombinator.com/item?id=29066712)
- **Popularity:** 68,451 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/scikit-learn/scikit-learn/pull/3306) · [2](https://news.ycombinator.com/item?id=9958028)

### scikit-learn-extra (k-medoids) and kmodes

**library** · by community · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause (extra); MIT (kmodes) · released 2013 · maintained

- **What it does:** k-medoids for arbitrary distances and k-modes / k-prototypes for categorical or mixed data.
- **Good at:** Clustering categorical customer data or data with custom distance functions.
- **Weak at:** kmodes has had no release since June 2024; scales poorly.
- **Links:** [Repo](https://github.com/nicodv/kmodes)
- **Popularity:** 1,284 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/nicodv/kmodes/issues/57) · [2](https://github.com/nicodv/kmodes/pull/44) · [3](https://github.com/nicodv/kmodes/pull/129) · [4](https://github.com/nicodv/kmodes/pull/171)

### t-SNE (method)

**classical-method** · by community (van der Maaten and Hinton) · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: n/a (method; open implementations) · released 2008 · maintained

- **What it does:** Embeds points in two dimensions by matching neighbour probabilities, producing tight local clusters.
- **Good at:** Local structure and cluster separation in small to medium datasets.
- **Weak at:** Global layout and cluster sizes are unreliable; perplexity changes the picture; slow without approximations.
- **What people say:** A decade-old HN thread on 'How to use t-SNE effectively' is the standard warning about misreading t-SNE plots.
- **Links:** [Home](http://distill.pub/2016/misread-tsne/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=12713388)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=8902188) · [2](https://news.ycombinator.com/item?id=8901561)

### TriMap

**library** · by community (Ehsan Amid) · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2018-04 · maintained

- **What it does:** Dimensionality reduction using triplet constraints to keep global structure better than t-SNE.
- **Good at:** Global structure preservation on large data.
- **Weak at:** Less used than UMAP.
- **What people say:** One commenter says TriMap does quite well in comparisons, while PaCMAP is faster, and points to a paper comparing UMAP, t-SNE, PaCMAP and TriMap.
- **Links:** [Repo](https://github.com/eamid/trimap)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40281532)
- **Popularity:** 341 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/eamid/trimap/issues/9)

### tslearn (DTW k-means)

**library** · by community · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: BSD-2-Clause · released 2017-05 · active

- **What it does:** Clusters time series with dynamic time warping and soft-DTW so shifted shapes still match.
- **Good at:** Shape-based clustering of short time series.
- **Weak at:** Quadratic cost with series length.
- **What people say:** One thread asks how to cluster series of different lengths with DTW k-means and whether zero-padding is an appropriate fix.
- **Links:** [Repo](https://github.com/tslearn-team/tslearn)
- **Discussion:** [1](https://stackoverflow.com/questions/56478455)
- **Popularity:** 3,197 GitHub stars · licence on record: BSD-2-Clause
- **When to use it, from the project's page** (picked by a model, not rewritten): “Depending on the use case, tslearn supports different tasks: classification, clustering and regression.” [source](https://github.com/tslearn-team/tslearn)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=39344409) · [2](https://news.ycombinator.com/item?id=36434135) · [3](https://news.ycombinator.com/item?id=36433346) · [4](https://news.ycombinator.com/item?id=28156353) · [5](https://github.com/tslearn-team/tslearn/pull/116)

### UMAP

**library** · by community (Leland McInnes) · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2017-07 · active

- **What it does:** Uniform Manifold Approximation and Projection: builds a neighbour graph and embeds it in two or more dimensions, also usable as a general reducer and with a parametric neural version.
- **Good at:** Fast, widely used visualisation and pre-clustering reduction; supports transforming new data.
- **Weak at:** Hyperparameters strongly change the picture; distances between clusters are not meaningful; slower than GPU versions on millions of points.
- **What people say:** HN readers summarising Google's interactive explainer list the pitfalls: hyperparameters matter, cluster sizes mean nothing, distances between clusters might not mean anything. One commenter said some scientists are pushing back on UMAP and t-SNE, another called PaCMAP the current state of the art, and another recommended cuML for GPU speed.
- **Links:** [Repo](https://github.com/lmcinnes/umap) · [Home](https://pair-code.github.io/understanding-umap/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40266922) · [2](https://news.ycombinator.com/item?id=21155058)
- **Popularity:** 8,345 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “UMAP also supports fitting to sparse matrix data.” [source](https://github.com/lmcinnes/umap)
- **Discussions that name it:** [1](https://github.com/lmcinnes/umap/issues/37) · [2](https://github.com/lmcinnes/umap/issues/58) · [3](https://github.com/lmcinnes/umap/issues/62)

## Where to watch

- lmcinnes/umap and pynndescent
- rapidsai/cuml releases
- YingfanWang/PaCMAP
- scikit-learn release notes
- apple/embedding-atlas
- Distill-style articles on misreading projections
