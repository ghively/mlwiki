# Classic anomaly detection (isolation forest, LOF)

*Family: [Time series, tabular & classic ML](README.md) · 15 entries · maturity: mature · researched 2026-12-02*

Scores rows of a table (or feature vectors) by how unusual they are, using trees, distances, densities or statistics, usually without any labelled anomalies.

**Uses:** Fraud and transaction screening; Log and security event triage; Sensor and equipment health; Data-quality checks and drift alarms; Cleaning outliers before modelling

## State of play

The workhorses are Isolation Forest, Local Outlier Factor and One-Class SVM in scikit-learn, plus the PyOD library (now at v3.6, covering tabular, time-series, graph, text, image and audio detectors) with parameter-light methods such as ECOD, COPOD and HBOS. Extended Isolation Forest and the isotree package fix the axis-parallel bias of the original tree method, and RRCF/Random Cut Forest and River's Half-Space Trees cover streaming data. Deep detectors (DeepOD, Deep SVDD) exist but benchmark studies such as ADBench found no single winner, so practitioners often ensemble several simple detectors. The fresh development is FoMo-0D, a tabular foundation model that scores outliers zero-shot. Everything here runs on a CPU in well under a gigabyte; watch the licences, since alibi-detect moved to the Business Source License.

## What's still missing

Nothing missing at the classical level. Pretrained zero-shot detectors are rare (FoMo-0D, plus the outlier extension in TabPFN toolkits); no widely used open pretrained detector for logs or mixed categorical tables was found.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ADBench](#adbench) | library | 2 GB | ≤16 GB | cpu, nvidia | BSD-2-Clause | maintained |
| [alibi-detect](#alibi-detect) | library | 2 GB | ≤16 GB | cpu, nvidia | Business Source License (not open source for competing hosted use) | maintained |
| [DBSCAN / HDBSCAN outlier scores (GLOSH)](#dbscan--hdbscan-outlier-scores-glosh) | classical-method | 0.3 GB | ≤16 GB | cpu | BSD-3-Clause (hdbscan, scikit-learn) | active |
| [ECOD and COPOD](#ecod-and-copod) | classical-method | 0.2 GB | ≤16 GB | cpu | BSD-2-Clause (in PyOD) | active |
| [FoMo-0D](#fomo-0d) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [HBOS, kNN and PCA reconstruction detectors](#hbos-knn-and-pca-reconstruction-detectors) | classical-method | 0.2 GB | ≤16 GB | cpu | n/a (methods; open implementations in PyOD and scikit-learn) | active |
| [isotree](#isotree) | library | 0.2 GB | ≤16 GB | cpu | BSD-2-Clause | maintained |
| [PyOD](#pyod) | library | 0.5 GB | ≤16 GB | cpu, nvidia | BSD-2-Clause | active |
| [River (Half-Space Trees and streaming detectors)](#river-half-space-trees-and-streaming-detectors) | library | 0.2 GB | ≤16 GB | cpu, mcu | BSD-3-Clause | active |
| [Robust Random Cut Forest (rrcf) and AWS Random Cut Forest](#robust-random-cut-forest-rrcf-and-aws-random-cut-forest) | library | 0.2 GB | ≤16 GB | cpu | MIT (rrcf); Apache-2.0 (AWS RCF) | maintained |
| [scikit-learn IsolationForest](#scikit-learn-isolationforest) | classical-method | 0.2 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [scikit-learn LocalOutlierFactor](#scikit-learn-localoutlierfactor) | classical-method | 0.3 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [scikit-learn OneClassSVM and EllipticEnvelope](#scikit-learn-oneclasssvm-and-ellipticenvelope) | classical-method | 0.3 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [DeepOD](#deepod) | library | 2 GB | ≤16 GB | cpu, nvidia | BSD-2-Clause | stale |
| [Extended Isolation Forest (eif)](#extended-isolation-forest-eif) | library | 0.1 GB | ≤16 GB | cpu | MIT (per repository) | stale |

## Entries

### ADBench

**library** · by academic · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-2-Clause · released 2022-06 · maintained

- **What it does:** A NeurIPS 2022 benchmark harness that runs about 30 detectors on dozens of tabular datasets, so you can test which family suits your data.
- **Good at:** A reproducible way to compare unsupervised, semi-supervised and supervised detectors.
- **Weak at:** A research harness, not a production tool.
- **Research note (no link, unverified):** No dedicated community thread read in this pass.
- **Links:** [Repo](https://github.com/Minqi824/ADBench)
- **Popularity:** 1,032 GitHub stars · licence on record: BSD-2-Clause
- **Discussions that name it:** [1](https://github.com/Minqi824/ADBench/issues/1) · [2](https://github.com/Minqi824/ADBench/issues/7) · [3](https://github.com/Minqi824/ADBench/issues/2) · [4](https://github.com/Minqi824/ADBench/issues/15) · [5](https://github.com/Minqi824/ADBench/issues/12)

### alibi-detect

**library** · by Seldon · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Business Source License (not open source for competing hosted use) · released 2019-10 · maintained

- **What it does:** Detectors for outliers, adversarial inputs and data drift (Mahalanobis, VAE, Spot-the-diff, MMD and others) for ML monitoring.
- **Good at:** Drift and outlier monitoring around deployed models.
- **Weak at:** Licence is BSL, not OSI-open; last push December 2025.
- **Research note (no link, unverified):** No dedicated community thread read in this pass; the licence file in the repository is the Seldon Business Source License.
- **Links:** [Repo](https://github.com/SeldonIO/alibi-detect)
- **Popularity:** 2,555 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Alibi Detect is a source-available Python library focused on outlier, adversarial and drift detection.” [source](https://github.com/SeldonIO/alibi-detect)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=29793095) · [2](https://github.com/SeldonIO/alibi-detect/pull/677) · [3](https://github.com/SeldonIO/alibi-detect/pull/656)

### DBSCAN / HDBSCAN outlier scores (GLOSH)

**classical-method** · by community · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause (hdbscan, scikit-learn) · released 2013 · active

- **What it does:** Density-based clustering labels points that belong to no cluster as noise; HDBSCAN also gives a graded outlier score (GLOSH).
- **Good at:** Finding odd points and clusters in one step on moderately sized data.
- **Weak at:** Struggles in very high dimensions without reduction first; needs tuning of minimum cluster size.
- **What people say:** An HN commenter said HDBSCAN works well on high-dimensional data when combined with UMAP and mentioned DBCV for validation.
- **Links:** [Repo](https://github.com/scikit-learn-contrib/hdbscan)
- **Discussion:** [1](https://news.ycombinator.com/item?id=23808821)
- **Popularity:** 3,163 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/scikit-learn-contrib/hdbscan/issues/457) · [2](https://github.com/scikit-learn-contrib/hdbscan/issues/600) · [3](https://github.com/scikit-learn-contrib/hdbscan/issues/258) · [4](https://github.com/scikit-learn-contrib/hdbscan/issues/607) · [5](https://github.com/scikit-learn-contrib/hdbscan/issues/293)

### ECOD and COPOD

**classical-method** · by community (Yue Zhao and collaborators) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: BSD-2-Clause (in PyOD) · released 2020 · active

- **What it does:** Parameter-free detectors that estimate each feature's tail probability from empirical distributions and combine them into one score (ECOD uses empirical CDFs, COPOD uses copulas).
- **Good at:** No hyperparameters, fast, and tells you which feature made a row unusual.
- **Weak at:** Treat features as independent-ish, so interaction anomalies are missed.
- **Research note (no link, unverified):** No dedicated community thread read in this pass.
- **Links:** [Repo](https://github.com/yzhao062/pyod)
- **Popularity:** 10,112 GitHub stars · licence on record: BSD-2-Clause

### FoMo-0D

**neural-model** · by academic · 4.9M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2025-10 · maintained

- **What it does:** A pretrained transformer that scores outliers in any new table without training or tuning (zero-shot).
- **Good at:** No hyperparameters; tiny.
- **Weak at:** New and lightly tested outside the paper.
- **Research note (no link, unverified):** No community discussion found.
- **Links:** [Hugging Face](https://huggingface.co/YuchenShen/FoMo-0D)
- **Popularity:** 1 Hugging Face likes · 6,774 recent downloads · licence on record: mit

### HBOS, kNN and PCA reconstruction detectors

**classical-method** · by community · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: n/a (methods; open implementations in PyOD and scikit-learn) · released 2012 · active

- **What it does:** Histogram-based scores (HBOS), distance to the k-th neighbour, and reconstruction error after PCA are three cheap, interpretable baselines.
- **Good at:** Very fast sanity checks; PCA error works on correlated numeric sensors.
- **Weak at:** HBOS ignores feature interactions; kNN needs scaled features and does not scale to millions of rows.
- **What people say:** A veteran of an anomaly-detection evaluation wrote on HN that an ensemble of simple techniques gets you far and beats any single method.
- **Links:** [Repo](https://github.com/yzhao062/pyod)
- **Discussion:** [1](https://news.ycombinator.com/item?id=8846205)
- **Popularity:** 10,112 GitHub stars · licence on record: BSD-2-Clause
- **Discussions that name it:** [1](https://github.com/yzhao062/pyod/pull/761) · [2](https://github.com/yzhao062/pyod/pull/784)

### isotree

**library** · by community (David Cortes) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: BSD-2-Clause · released 2019-10 · maintained

- **What it does:** A fast C++ implementation of Isolation Forest and its variants (extended hyperplane splits, SCiForest, FCF) with categorical and missing-value support, plus imputation and distance outputs.
- **Good at:** Handles categoricals and missing values natively; multi-threaded; R, Python and C++ interfaces.
- **Weak at:** Smaller community; many options to choose among.
- **Research note (no link, unverified):** No dedicated community thread read in this pass.
- **Links:** [Repo](https://github.com/david-cortes/isotree)
- **Popularity:** 233 GitHub stars · licence on record: BSD-2-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43622564) · [2](https://github.com/david-cortes/isotree/issues/3) · [3](https://github.com/david-cortes/isotree/issues/8) · [4](https://github.com/david-cortes/isotree/issues/13) · [5](https://github.com/david-cortes/isotree/issues/26) · [6](https://github.com/david-cortes/isotree/issues/56)

### PyOD

**library** · by community (Yue Zhao) · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-2-Clause · released 2017-10 · active

- **What it does:** The most complete Python toolkit for outlier detection with dozens of detectors (kNN, LOF, ECOD, COPOD, HBOS, iForest, autoencoders, DeepSVDD) behind one scikit-learn-like API.
- **Good at:** Trying many detectors fast; ensembles; ECOD and COPOD need no tuning.
- **Weak at:** Unsupervised scores are hard to compare without labels; some deep detectors are demo-grade.
- **What people say:** Pull requests keep adding detectors (Deep SAD, FastLOF, EIF, Mahalanobis with shrinkage), so users treat it as the shop window for new methods.
- **Links:** [Repo](https://github.com/yzhao062/pyod)
- **Discussion:** [1](https://github.com/yzhao062/pyod/pull/717) · [2](https://github.com/yzhao062/pyod/pull/699)
- **Popularity:** 10,112 GitHub stars · licence on record: BSD-2-Clause

### River (Half-Space Trees and streaming detectors)

**library** · by community · needs about 0.2 GB of memory (estimate) · runs on cpu, mcu · licence: BSD-3-Clause · released 2019-01 · active

- **What it does:** Online learning library with Half-Space Trees and one-class detectors that learn one sample at a time and can score on the fly.
- **Good at:** Truly incremental detection with no retraining; small memory.
- **Weak at:** Fewer algorithms than PyOD; drift handling needs thought.
- **Research note (no link, unverified):** No dedicated community thread read in this pass.
- **Links:** [Repo](https://github.com/online-ml/river)
- **Popularity:** 6,164 GitHub stars · licence on record: BSD-3-Clause

### Robust Random Cut Forest (rrcf) and AWS Random Cut Forest

**library** · by community; Amazon · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT (rrcf); Apache-2.0 (AWS RCF) · released 2018-10 · maintained

- **What it does:** Streaming tree-based anomaly detection that sketches a sliding window and scores each new point by how much it changes the tree structure.
- **Good at:** Constant memory on streams; the same algorithm underlies AWS's managed detectors.
- **Weak at:** rrcf has been quiet since early 2024; tuning window and tree counts matters.
- **Research note (no link, unverified):** No dedicated community thread read in this pass.
- **Links:** [Repo](https://github.com/kLabUM/rrcf)
- **Popularity:** 522 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “The *Robust Random Cut Forest* (RRCF) algorithm is an ensemble method for detecting outliers in streaming data.” [source](https://github.com/kLabUM/rrcf)
- **Discussions that name it:** [1](https://github.com/kLabUM/rrcf/issues/28) · [2](https://github.com/kLabUM/rrcf/issues/65) · [3](https://github.com/kLabUM/rrcf/issues/78) · [4](https://github.com/kLabUM/rrcf/pull/100) · [5](https://github.com/kLabUM/rrcf/issues/61)

### scikit-learn IsolationForest

**classical-method** · by scikit-learn community · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2018 (in sklearn 0.18) · active

- **What it does:** Isolates points with random axis-parallel splits; points that need few splits to isolate are scored as anomalies.
- **Good at:** Fast on wide, large tables with no distance computation; a sensible first detector.
- **Weak at:** Axis-aligned splits produce banding artefacts; no native categorical support; scores are relative, so thresholds need care.
- **What people say:** The Show HN for Extended Isolation Forest asked whether it fixes the original's inability to handle categorical values.
- **Links:** [Repo](https://github.com/scikit-learn/scikit-learn)
- **Discussion:** [1](https://news.ycombinator.com/item?id=18418446)
- **Popularity:** 68,451 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46685530) · [2](https://news.ycombinator.com/item?id=47304598)

### scikit-learn LocalOutlierFactor

**classical-method** · by scikit-learn community · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2013 · active

- **What it does:** Compares each point's local density with that of its neighbours; points in sparser regions than their neighbours get a high outlier factor.
- **Good at:** Clusters with different densities where a global threshold fails; novelty detection mode for new data.
- **Weak at:** Distance-based so scales poorly beyond a few hundred thousand rows; sensitive to the neighbour count and to unscaled features.
- **Research note (no link, unverified):** No dedicated community thread read in this pass.
- **Links:** [Repo](https://github.com/scikit-learn/scikit-learn)
- **Popularity:** 68,451 GitHub stars · licence on record: BSD-3-Clause

### scikit-learn OneClassSVM and EllipticEnvelope

**classical-method** · by scikit-learn community · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2010 · active

- **What it does:** OneClassSVM draws a flexible boundary around normal data; EllipticEnvelope fits a robust Gaussian (minimum covariance determinant) and flags points far from it.
- **Good at:** Small clean datasets with a well-behaved normal class; EllipticEnvelope is explainable.
- **Weak at:** OneClassSVM is slow on large data and sensitive to kernel settings; EllipticEnvelope assumes roughly Gaussian data.
- **Research note (no link, unverified):** No dedicated community thread read in this pass.
- **Links:** [Repo](https://github.com/scikit-learn/scikit-learn)
- **Popularity:** 68,451 GitHub stars · licence on record: BSD-3-Clause

### DeepOD

**library** · by community (Hongzuo Xu) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-2-Clause · released 2022-10 · stale

- **What it does:** A library of deep anomaly detectors (DeepSVDD, REPEN, RDP, DevNet, PReNet, DAGMM and time-series methods) in one API.
- **Good at:** Experiments with deep and weakly-supervised detectors.
- **Weak at:** No pushes since July 2025; deep detectors often lose to simple ones.
- **Research note (no link, unverified):** No dedicated community thread read in this pass.
- **Links:** [Repo](https://github.com/xuhongzuo/DeepOD)
- **Popularity:** 578 GitHub stars · licence on record: BSD-2-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “DeepOD supports tabular anomaly detection and time-series anomaly detection.” [source](https://github.com/xuhongzuo/DeepOD)
- **Discussions that name it:** [1](https://github.com/xuhongzuo/DeepOD/issues/48) · [2](https://github.com/xuhongzuo/DeepOD/issues/38) · [3](https://github.com/xuhongzuo/DeepOD/pull/36) · [4](https://github.com/xuhongzuo/DeepOD/issues/24)

### Extended Isolation Forest (eif)

**library** · by community (Sahand Hariri et al.) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT (per repository) · released 2018-07 · stale

- **What it does:** Uses randomly oriented hyperplane splits so the anomaly score map is not stuck to the axes.
- **Good at:** Cleaner anomaly score surfaces on low-dimensional data.
- **Weak at:** Last release November 2019; isotree and PyOD maintain successors.
- **What people say:** The 2018 Show HN reply asked about categorical handling; no answer was read in the thread.
- **Links:** [Repo](https://github.com/sahandha/eif)
- **Discussion:** [1](https://news.ycombinator.com/item?id=18418446)
- **Popularity:** 502 GitHub stars
- **Discussions that name it:** [1](https://github.com/sahandha/eif/issues/14) · [2](https://github.com/sahandha/eif/pull/24) · [3](https://github.com/sahandha/eif/issues/18) · [4](https://github.com/sahandha/eif/issues/15) · [5](https://github.com/sahandha/eif/issues/5)

## Where to watch

- yzhao062/pyod pull requests
- Minqi824/ADBench
- david-cortes/isotree
- online-ml/river
- scikit-learn release notes (outlier detection)
- Hugging Face tabular-classification tag for zero-shot outlier models
