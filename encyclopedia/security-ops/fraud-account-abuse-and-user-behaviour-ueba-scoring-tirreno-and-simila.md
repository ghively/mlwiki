# Fraud, account-abuse and user-behaviour (UEBA) scoring (tirreno and similar)

*Family: [Security & ops](README.md) · 11 entries · maturity: early · researched 2026-12-02*

Scores accounts, sessions or events for fraud, takeover, abuse or insider risk using rules, anomaly detectors and sometimes graph models.

**Uses:** Detecting account takeover and signup abuse in your own product; Insider-risk review queues; Credit-card fraud model experiments; Anomalous user activity on HTTP logs

## State of play

Open self-hosted options are few. tirreno is the clearest in-house fraud and abuse tool and is rule-based with review queues, not machine learning. OpenUBA is an open UEBA framework that is still labelled beta, and Kassandra is an early research system using Extended Isolation Forests on HTTP logs. Most real work uses general libraries: PyOD for tabular anomaly detection, PyGOD for graph outliers, River for streaming detectors, gradient boosting for supervised fraud models, and the free Fraud Detection Handbook for method guidance. Most Hub 'fraud' models are text classifiers or LLM fine-tunes on case texts, not behaviour scorers. Labelled real data is scarce, so progress is hard to verify.

## What's still missing

No open, pre-trained behavioural fraud or UEBA model that transfers across products; the best open tool (tirreno) is rule-based. Web search was exhausted, so Elastic ML, Apache Metron and XGBoost/LightGBM pages were not verified.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [adaptive-classifier/fraud-detection](#adaptive-classifierfraud-detection) | neural-model | 1 GB | ≤16 GB | cpu | apache-2.0 | active |
| [FingerprintJS (open-source library)](#fingerprintjs-open-source-library) | library | 50 MB | ≤16 GB | browser | MIT (the commercial Fingerprint Identification platform is closed-source) | active |
| [Fraud Detection Handbook](#fraud-detection-handbook) | library | 2 GB | ≤16 GB | cpu | code GPL-3.0; text and images CC BY-SA 4.0 | maintained |
| [OpenUBA](#openuba) | tool-app | 16 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [PyGOD](#pygod) | library | 4 GB | ≤16 GB | cpu, nvidia | BSD-2-Clause | maintained |
| [PyOD](#pyod) | library | 1 GB | ≤16 GB | cpu, nvidia | BSD-2-Clause | active |
| [River (online anomaly detection)](#river-online-anomaly-detection) | library | 0.5 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [tirreno](#tirreno) | tool-app | 1 GB | ≤16 GB | cpu | AGPL-3.0 (name is a registered trademark; the data-enrichment API is proprietary and paid) | active |
| [DGFraud](#dgfraud) | library | 4 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |
| [Kassandra](#kassandra) | classical-method | 1 GB | ≤16 GB | cpu | Apache-2.0 | stale |
| [Nebula (threathunterX)](#nebula-threathunterx) | tool-app | 2 GB | ≤16 GB | cpu | unknown | stale |

## Entries

### adaptive-classifier/fraud-detection

**neural-model** · by adaptive-classifier (community) · small text encoder (not stated) params · needs about 1 GB of memory (estimate) · runs on cpu · licence: apache-2.0 · released 2025-07 · active

- **What it does:** Multilingual text classifier for fraud with continuous learning; typical of Hub fraud models that classify messages rather than score behaviour.
- **Good at:** Small and updateable.
- **Weak at:** Text only; does not look at account behaviour.
- **Research note (no link, unverified):** 384 downloads; the research did not read the card in full.
- **Links:** [Hugging Face](https://huggingface.co/adaptive-classifier/fraud-detection)
- **Popularity:** 386 recent downloads · licence on record: apache-2.0

### FingerprintJS (open-source library)

**library** · by Fingerprint · needs about 50 MB of memory (estimate) · runs on browser · licence: MIT (the commercial Fingerprint Identification platform is closed-source) · released 2014 · active

- **What it does:** Browser library that computes a hashed visitor ID from browser attributes for abuse detection and device recognition.
- **Good at:** Free client-side signal for multi-account detection.
- **Weak at:** README says accuracy is significantly lower than the commercial version and client-side IDs can be spoofed.
- **Research note (no link, unverified):** Top-starred repo on GitHub's fraud-detection topic (28.9k stars).
- **Links:** [Repo](https://github.com/fingerprintjs/fingerprintjs)
- **Popularity:** 28,884 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “FingerprintJS is an open-source, client-side, browser fingerprinting library that queries browser attributes and computes a hashed visitor identifier from them.” [source](https://github.com/fingerprintjs/fingerprintjs)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9968730) · [2](https://news.ycombinator.com/item?id=8804208) · [3](https://news.ycombinator.com/item?id=8725498) · [4](https://news.ycombinator.com/item?id=8358715) · [5](https://news.ycombinator.com/item?id=6808479) · [6](https://news.ycombinator.com/item?id=49424075)

### Fraud Detection Handbook

**library** · by ULB Machine Learning Group and Worldline · needs about 2 GB of memory (estimate) · runs on cpu · licence: code GPL-3.0; text and images CC BY-SA 4.0 · released 2021 · maintained

- **What it does:** Free reproducible-ML book with notebooks for credit-card fraud: metrics, model selection, imbalanced learning and deep learning (chapters 1 to 7 out).
- **Good at:** Practical guidance on evaluation and class imbalance.
- **Weak at:** Card-fraud focus; interpretability chapter not yet published.
- **Research note (no link, unverified):** 761 stars; the authors point to the lack of shared benchmarks in the field as the reason for the book.
- **Links:** [Repo](https://github.com/Fraud-Detection-Handbook/fraud-detection-handbook)
- **Popularity:** 761 GitHub stars
- **Discussions that name it:** [1](https://github.com/Fraud-Detection-Handbook/fraud-detection-handbook/issues/1)

### OpenUBA

**tool-app** · by GACWR · models vary (sklearn Isolation Forest, PyTorch, TensorFlow) params · needs about 16 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2020 · active

- **What it does:** Kubernetes-native open UEBA framework with Next.js frontend, FastAPI backend, PostgreSQL, Elasticsearch and Spark, plus a community model hub; labelled beta at v0.0.2.
- **Good at:** Open models you can inspect and swap; model marketplace concept.
- **Weak at:** Heavy stack (Docker, kind, kubectl, Spark); beta; small catalogue (seven models).
- **Research note (no link, unverified):** 529 stars and 281 forks.
- **Links:** [Repo](https://github.com/GACWR/OpenUBA)
- **Popularity:** 529 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “OpenUBA v0.0.2 is a Kubernetes-native platform with a modular, cloud-native architecture.” [source](https://github.com/GACWR/OpenUBA)
- **Discussions that name it:** [1](https://github.com/GACWR/OpenUBA/issues/49) · [2](https://github.com/GACWR/OpenUBA/issues/25) · [3](https://github.com/GACWR/OpenUBA/issues/99)

### PyGOD

**library** · by PyGOD team · small GNNs params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-2-Clause · released 2022 · maintained

- **What it does:** PyTorch Geometric library for node-, edge- and graph-level outlier detection with 17 listed detectors (SCAN to CARD), PyOD-style API and mini-batch support for large graphs.
- **Good at:** Account-network and ring-fraud style anomaly detection.
- **Weak at:** Needs graph construction; topic listing shows last update in November 2024.
- **Research note (no link, unverified):** 1.5k stars; a 2024 JMLR software paper.
- **Links:** [Repo](https://github.com/pygod-team/pygod)
- **Popularity:** 1,501 GitHub stars · licence on record: BSD-2-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “PyGOD is a Python library for graph outlier detection (anomaly detection).” [source](https://github.com/pygod-team/pygod)
- **Discussions that name it:** [1](https://github.com/pygod-team/pygod/issues/24) · [2](https://github.com/pygod-team/pygod/issues/99)

### PyOD

**library** · by Yue Zhao and contributors · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-2-Clause · released 2017 · active

- **What it does:** Python library with 61 anomaly detectors for tabular, time-series, graph, text, image and audio data; version 3 is current.
- **Good at:** Standard way to try many outlier detectors on user-activity features.
- **Weak at:** Detectors need good features; unsupervised scores need calibration.
- **Research note (no link, unverified):** 10.1k stars and a large user base; it is tagged under fraud detection on GitHub's topic page.
- **Links:** [Repo](https://github.com/yzhao062/pyod)
- **Popularity:** 10,112 GitHub stars · licence on record: BSD-2-Clause

### River (online anomaly detection)

**library** · by online-ml · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2019 · active

- **What it does:** Streaming machine learning library whose algorithm families include anomaly detection, useful for scoring events one at a time as they arrive.
- **Good at:** Learns incrementally with small memory.
- **Weak at:** The page read names no specific detectors.
- **Research note (no link, unverified):** 6.2k stars.
- **Links:** [Repo](https://github.com/online-ml/river)
- **Popularity:** 6,164 GitHub stars · licence on record: BSD-3-Clause

### tirreno

**tool-app** · by Tirreno Technologies · needs about 1 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 (name is a registered trademark; the data-enrichment API is proprietary and paid) · released 2024 · active

- **What it does:** Self-hosted security framework that ingests events through SDKs (PHP, Python, Node.js, WordPress) or an API, scores users with a rule engine, and routes them to automatic suspension or manual review with timelines and field audit trails.
- **Good at:** Lightweight stack (PHP, PostgreSQL; about 3 GB storage per million events); readable rules; runs on a small VPS.
- **Weak at:** Rules only, no learned model; enrichment API is paid and sends data to the company; self-hosting upkeep.
- **What people say:** On Hacker News commenters liked the light dependencies; the author confirmed the enrichment API is proprietary and the main objections were its paid status and upkeep, with no direct quality criticism.
- **Links:** [Repo](https://github.com/tirrenotechnologies/tirreno)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42562421)
- **Popularity:** 1,582 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48422374) · [2](https://github.com/tirrenotechnologies/tirreno/issues/18)

### DGFraud

**library** · by safe-graph · small GNNs params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2019 · stale

- **What it does:** Toolbox of nine graph neural network fraud detectors (SemiGNN, Player2Vec, GAS, FdGars, GeniePath, GEM, GraphSAGE, GraphConsis, HACUD).
- **Good at:** Reference implementations of classic fraud GNNs.
- **Weak at:** Original code targets TensorFlow 1.x and Python 3.6 or 3.7; a TF2 port is separate.
- **Research note (no link, unverified):** 766 stars; dated stack.
- **Links:** [Repo](https://github.com/safe-graph/DGFraud)
- **Popularity:** 766 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “DGFraud is a Graph Neural Network (GNN) based toolbox for fraud detection.” [source](https://github.com/safe-graph/DGFraud)
- **Discussions that name it:** [1](https://github.com/safe-graph/DGFraud/issues/29) · [2](https://github.com/safe-graph/DGFraud/issues/34)

### Kassandra

**classical-method** · by Egida-Kassandra · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2021 · stale

- **What it does:** Unsupervised UEBA on HTTP logs with Extended Isolation Forests; trains on about 40,000 requests and scores new ones through a UDP server, with adjustable per-feature danger weights in YAML.
- **Good at:** Finds odd-but-allowed requests that signature tools miss.
- **Weak at:** Early research project (25 stars); last visible activity 2023.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/Egida-Kassandra/kassandra)
- **Popularity:** 25 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Kassandra analyzes user activity and detects anomalous behaviour in HTTP requests that could be identified as non-malicious by other systems.” “Kassandra allows designing of anomaly detection policies.” [source](https://github.com/Egida-Kassandra/kassandra)

### Nebula (threathunterX)

**tool-app** · by ThreatHunter · needs about 2 GB of memory (estimate) · runs on cpu · licence: unknown · released 2018 · stale

- **What it does:** Real-time rule engine for risk and fraud events (Nebula 1.x), archived and unmaintained since 2019.
- **Good at:** Historical reference for rule-based realtime risk engines.
- **Weak at:** Archived and not for production.
- **Research note (no link, unverified):** 1.1k stars with an unmaintained warning on the topic page.
- **Links:** [Repo](https://github.com/threathunterX/nebula)
- **Popularity:** 1,094 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/threathunterX/nebula/issues/19) · [2](https://github.com/threathunterX/nebula/issues/5)

## Where to watch

- github.com/topics/fraud-detection and /ueba
- safe-graph graph-fraud-detection-papers
- tirreno blog
- r/MachineLearning
