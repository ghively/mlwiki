# Recommender systems

*Family: [Time series, tabular & classic ML](README.md) · 32 entries · maturity: mature · researched 2026-12-02*

Predict which items (films, products, articles, songs) a given user will want, from past ratings, clicks or plays, item content, or session sequences.

**Uses:** personalised home feeds on a small site or app; 'people who liked this also liked' item-to-item lists; reranking search results for one user; click-through-rate prediction for ads or feeds; self-hosted media/news suggestion; next-item prediction from session history

## State of play

The workhorse methods are still matrix factorisation and nearest-neighbour libraries (implicit, Surprise, LightFM, Cornac, LensKit) plus gradient-boosted rerankers, and all of them run happily on a laptop CPU. The deep-learning libraries (TorchRec, DLRM, DeepCTR, FuxiCTR, RecBole) mostly exist for research and for giant sharded embedding tables, so only their small configurations fit this catalog. The big recent research story is generative recommendation: items become short 'semantic ID' token tuples and a small transformer generates the next item, with open reimplementations (RQ-VAE-Recommender, Snap's GRID, Cornac's TIGER, Meta's HSTU code) and, since January 2026, Kuaishou's OpenOneRec checkpoints (1.7B and 8B, Apache-2.0) on the Hugging Face Hub. Self-hostable engines such as Gorse and Metarank are the practical bridge from library to service. Maintenance is uneven: LightFM and Spotlight have gone quiet, Microsoft's Recommenders moved to the LF AI foundation, and several research repos restrict use to non-commercial or academic purposes.

## What's still missing

Few small, permissively licensed generative recommenders with downloadable weights: OpenOneRec (1.7B, 8B) is the main open one and is tuned to short-video data; most other open ones are training code only. Outside-the-repo community discussion was thin; the added entries lean on GitHub issue threads.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Cornac](#cornac) | library | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [DeepCTR / DeepCTR-Torch](#deepctr--deepctr-torch) | library | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [DLRM](#dlrm) | neural-model | 4 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [Elliot](#elliot) | library | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [FuxiCTR / RecZoo](#fuxictr--reczoo) | library | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [Gorse](#gorse) | tool-app | 1 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [GRID (Generative Recommendation with Semantic IDs)](#grid-generative-recommendation-with-semantic-ids) | library | 16 GB | ≤16 GB | nvidia | non-commercial research licence (Snap Inc. sample code) | maintained |
| [HSTU (generative-recommenders)](#hstu-generative-recommenders) | neural-model | ? | ? | nvidia | Apache-2.0 | active |
| [implicit](#implicit) | library | 0.5 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [LensKit for Python](#lenskit-for-python) | library | 1 GB | ≤16 GB | cpu, nvidia | MIT for the code; bundled datasets have their own terms | active |
| [Metarank](#metarank) | tool-app | 1 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [NVIDIA Merlin (NVTabular, Models, Systems)](#nvidia-merlin-nvtabular-models-systems) | library | 8 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [OpenOneRec (OneRec-1.7B / 8B)](#openonerec-onerec-17b--8b) | neural-model | 5 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 (code and model cards; README notes data/weights may carry their own terms) | active |
| [RecBole](#recbole) | library | 4 GB | ≤16 GB | cpu, nvidia | MIT code, but the README says all data and code may be used only for academic purposes | maintained |
| [ReChorus](#rechorus) | library | 1 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [Recommenders (LF AI, ex-Microsoft)](#recommenders-lf-ai-ex-microsoft) | library | 2 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [RecTools](#rectools) | library | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [RePlay](#replay) | library | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [RQ-VAE-Recommender (TIGER-style generative retrieval)](#rq-vae-recommender-tiger-style-generative-retrieval) | neural-model | 8 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [SASRec (and PyTorch port)](#sasrec-and-pytorch-port) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [Surprise (scikit-surprise)](#surprise-scikit-surprise) | library | 0.3 GB | ≤16 GB | cpu | BSD-3-Clause | maintained |
| [TensorFlow Recommenders](#tensorflow-recommenders) | library | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [torch-rechub](#torch-rechub) | library | 1 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [TorchRec](#torchrec) | library | 4 GB | ≤16 GB | nvidia, cpu | BSD-3-Clause | active |
| [Transformers4Rec](#transformers4rec) | library | 4 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [Vespa](#vespa) | tool-app | 4 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [LibRecommender](#librecommender) | library | 1 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [LightFM](#lightfm) | library | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | stale |
| [PaddleRec](#paddlerec) | library | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |
| [RecPack](#recpack) | library | 1 GB | ≤16 GB | cpu | AGPL-3.0 | stale |
| [Spotlight](#spotlight) | library | 1 GB | ≤16 GB | cpu, nvidia | MIT | superseded |
| [xLearn](#xlearn) | library | 1 GB | ≤16 GB | cpu | Apache-2.0 | stale |

## Entries

### Cornac

**library** · by PreferredAI (Singapore Management University) · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2018-07 · active

- **What it does:** Framework for comparing recommenders that use extra data such as item text, images or social links; ships classic models (MF, BPR, LightGCN), sequential models (SASRec, TIGER) and multimodal ones (VBPR) with split and metric tooling and ANN search.
- **Good at:** Multimodal and cold-start recommenders with fair experiment code; light core dependencies.
- **Weak at:** A research framework rather than a deployable engine, although a Flask serving extra exists.
- **What people say:** The README says an ACM RecSys 2023 tutorial recommended it for evaluation and reproducibility. Most-commented GitHub issues (read this pass): "\[Expand my own dataset?\]" (17 comments); "Unable to Install Cornac on Mac" (15 comments); "Add Sequential Recommendation models" (14 comments).
- **Links:** [Repo](https://github.com/PreferredAI/cornac)
- **Discussion:** [1](https://github.com/PreferredAI/cornac/issues/235) · [2](https://github.com/PreferredAI/cornac/issues/611)
- **Popularity:** 1,066 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Cornac is a comparative framework for multimodal recommender systems.” [source](https://github.com/PreferredAI/cornac)

### DeepCTR / DeepCTR-Torch

**library** · by Weichen Shen (shenweichen) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2017-10 · maintained

- **What it does:** Easy-to-use TensorFlow and PyTorch packages of click-through-rate models (DeepFM, Wide and Deep, DCN, xDeepFM, DIN, AutoInt and others).
- **Good at:** Quickly swapping CTR architectures on tabular click data.
- **Weak at:** Not a full recommender pipeline; no candidate retrieval.
- **What people say:** Most-commented GitHub issues (read this pass): "tf2.7版本 报错" (17 comments); "想问下使用from tensorflow.python.kears import xxx 而非使用tensorflow.kears的原因是什么？" (15 comments); "Run the Examples Classification: Criteo, 报错" (12 comments).
- **Links:** [Repo](https://github.com/shenweichen/DeepCTR)
- **Discussion:** [1](https://github.com/shenweichen/DeepCTR/issues/432) · [2](https://github.com/shenweichen/DeepCTR/issues/510)
- **Popularity:** 8,052 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/shenweichen/DeepCTR/issues/453) · [2](https://github.com/shenweichen/DeepCTR/pull/387)

### DLRM

**neural-model** · by Meta · varies params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2019-05 · maintained

- **What it does:** Reference deep learning recommendation model: embedding tables for sparse features, an MLP for dense features and pairwise interactions between them, for click-through-rate prediction.
- **Good at:** A well-known reference architecture you can train at small scale on public CTR data.
- **Weak at:** Reference code rather than a product; real value needs large embedding tables.
- **What people say:** Most-commented GitHub issues (read this pass): "Terabyte dataset" (21 comments); "Mixed Dimensions Trick" (16 comments); "w/ memory-map on and w/o subsampling, how large RAM do I need to run DLRM …" (14 comments).
- **Links:** [Repo](https://github.com/facebookresearch/dlrm)
- **Discussion:** [1](https://github.com/facebookresearch/dlrm/issues/58) · [2](https://github.com/facebookresearch/dlrm/issues/108)
- **Popularity:** 4,076 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50355558) · [2](https://news.ycombinator.com/item?id=49310717) · [3](https://news.ycombinator.com/item?id=43293324)

### Elliot

**library** · by SisInfLab, Politecnico di Bari · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2020-10 · maintained

- **What it does:** Config-driven framework for rigorous, reproducible recommender evaluation covering dozens of models, data splitting, hyperparameter search and statistical tests.
- **Good at:** Fair, repeatable offline comparisons.
- **Weak at:** Small community; evaluation tool rather than a serving stack.
- **What people say:** Issue traffic is light (a few one-comment threads about speed-ups and a model finishing abruptly).
- **Links:** [Repo](https://github.com/sisinflab/elliot)
- **Discussion:** [1](https://github.com/sisinflab/elliot/issues/12) · [2](https://github.com/sisinflab/elliot/issues/6)
- **Popularity:** 298 GitHub stars · licence on record: Apache-2.0

### FuxiCTR / RecZoo

**library** · by reczoo (Jieming Zhu and collaborators) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2021-09 · active

- **What it does:** Configurable PyTorch/TensorFlow library with about 57 CTR and multi-task models (DeepFM, DCN-V2, DIN, SIM, MMoE, PLE and more) and a reproducibility focus.
- **Good at:** Tuning and comparing many CTR models with one config system.
- **Weak at:** Benchmark claims live in sister projects and were not checked here; needs recent Python and PyTorch.
- **What people say:** Most-commented GitHub issues (read this pass): "关于自己写的一个简单的新模型" (11 comments); "生成的数据格式疑问？" (5 comments).
- **Links:** [Repo](https://github.com/reczoo/FuxiCTR)
- **Discussion:** [1](https://github.com/reczoo/FuxiCTR/issues/90) · [2](https://github.com/reczoo/FuxiCTR/issues/91)
- **Popularity:** 1,504 GitHub stars · licence on record: Apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Click-through rate (CTR) prediction is a critical task for various industrial applications such as online advertising, recommender systems, and sponsored search.” [source](https://github.com/reczoo/FuxiCTR)
- **Discussions that name it:** [1](https://github.com/reczoo/FuxiCTR/pull/107) · [2](https://github.com/reczoo/FuxiCTR/pull/102) · [3](https://github.com/reczoo/FuxiCTR/pull/73) · [4](https://github.com/reczoo/FuxiCTR/pull/167)

### Gorse

**tool-app** · by gorse-io (Zhenghao Zhang) · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2018-08 · active

- **What it does:** Go recommender engine as a service: master, worker and server nodes with a REST API and dashboard, combining latest, item-to-item, user-to-user and collaborative-filtering sources, with optional LLM rankers and embeddings for multimodal content.
- **Good at:** Dropping a self-hosted personalised feed behind your own app without writing training code.
- **Weak at:** Needs a database (MySQL/MariaDB, MongoDB or Postgres) plus a cache, so it is heavier than a library; docs do not state memory needs.
- **What people say:** The project has about 10k GitHub stars and tags a new release as recently as mid 2026. Most-commented GitHub issues (read this pass): "redis 缓存没有设置过期时间，缓存一直在增长" (13 comments); "实时更新问题" (13 comments); "gores的整体架构有具体的介绍吗" (12 comments).
- **Links:** [Repo](https://github.com/gorse-io/gorse)
- **Discussion:** [1](https://github.com/gorse-io/gorse/issues/1006) · [2](https://github.com/gorse-io/gorse/issues/1211)
- **Popularity:** 9,944 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Gorse is an AI powered open-source recommender system written in Go.” [source](https://github.com/gorse-io/gorse)

### GRID (Generative Recommendation with Semantic IDs)

**library** · by Snap Research · needs about 16 GB of memory (estimate) · runs on nvidia · licence: non-commercial research licence (Snap Inc. sample code) · released 2025-06 · maintained

- **What it does:** Framework from a practitioner's handbook paper that turns item text into embeddings, learns residual-quantised semantic IDs (RQ-KMeans, RQ-VAE, RVQ) and trains a TIGER-style transformer on them.
- **Good at:** Systematic ablations of generative recommender components.
- **Weak at:** Licence forbids commercial use; GPU memory needs are not stated in the README.
- **What people say:** Most-commented GitHub issues (read this pass): "_copy_time_dependent_args, _gumbel_softmax_sample, _betaQuantizationLoss i…" (5 comments).
- **Links:** [Repo](https://github.com/snap-research/GRID) · [Paper](https://huggingface.co/papers/2507.22224)
- **Discussion:** [1](https://github.com/snap-research/GRID/issues/6)
- **Popularity:** 775 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “This project implements novel approaches for learning semantic IDs from text embedding and generating recommendations through transformer-based generative models.” [source](https://github.com/snap-research/GRID)
- **Discussions that name it:** [1](https://github.com/snap-research/GRID/issues/12) · [2](https://github.com/snap-research/GRID/issues/11)

### HSTU (generative-recommenders)

**neural-model** · by Meta · varies (tens of millions to billions) params · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2024-04 · active

- **What it does:** Meta's open code for 'Actions Speak Louder than Words': recommendation recast as sequential transduction with the HSTU architecture, with MovieLens and Amazon-review recipes.
- **Good at:** Reproducing a sequence-first recommender recipe with fast attention kernels.
- **Weak at:** Needs an NVIDIA GPU and Triton kernels; memory needs are not stated; code, not a packaged service.
- **Research note (no link, unverified):** Open issues are performance and kernel questions: time spent in dense-to-jagged operations, Triton flash-attention backward with bias and a backward error.
- **Links:** [Repo](https://github.com/facebookresearch/generative-recommenders)
- **Popularity:** 2,038 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/meta-recsys/generative-recommenders/issues/192) · [2](https://github.com/meta-recsys/generative-recommenders/pull/277)

### implicit

**library** · by Ben Frederickson (benfred) · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2016-04 · active

- **What it does:** Fast Cython/CUDA collaborative filtering for implicit feedback (plays, clicks): ALS, BPR, logistic matrix factorisation and item-item nearest neighbours with BM25/TF-IDF weighting.
- **Good at:** Training on millions of interactions in minutes on one machine and serving item-to-item and user-to-item lists.
- **Weak at:** No side features or sequence modelling; installation (especially GPU and Windows/macOS builds) is the top complaint.
- **What people say:** The most-commented issue by far is a Microsoft Visual C++ build error with over 100 comments, and further threads cover macOS and CUDA build failures, NaNs at high iteration counts and crashes above 2^31 interactions. Users also ask how to evaluate with precision-at-k and cross-validate.
- **Links:** [Repo](https://github.com/benfred/implicit)
- **Discussion:** [1](https://github.com/benfred/implicit/issues?q=is%3Aissue+sort%3Acomments-desc)
- **Popularity:** 3,844 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/benfred/implicit/issues/76) · [2](https://github.com/benfred/implicit/issues/108) · [3](https://github.com/benfred/implicit/pull/310)

### LensKit for Python

**library** · by LensKit project (GroupLens-linked researchers) · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT for the code; bundled datasets have their own terms · released 2018-06 · active

- **What it does:** Toolkit for training, running and evaluating recommenders as composable pipelines (ALS, item-kNN, implicit models, scorers/rankers) with PyTorch CPU or CUDA options.
- **Good at:** Rigorous offline experiments with proper data handling; recent 2025.1 release reworked the API.
- **Weak at:** Research-oriented; small user base; migration from the old API needed.
- **What people say:** The repo shows 125 open issues and a migration guide for the 2025.1 changes. Most-commented GitHub issues (read this pass): "Model differences between versions" (11 comments); "Support time-bounded popularity" (10 comments); "Child process initialization fails when TensorFlow 1.x is installed" (9 comments).
- **Links:** [Repo](https://github.com/lenskit/lkpy) · [Home](https://lkpy.lenskit.org/)
- **Discussion:** [1](https://github.com/lenskit/lkpy/issues/258) · [2](https://github.com/lenskit/lkpy/issues/359)
- **Popularity:** 314 GitHub stars
- **Discussions that name it:** [1](https://github.com/lenskit/lkpy/pull/792) · [2](https://github.com/lenskit/lkpy/pull/173) · [3](https://github.com/lenskit/lkpy/pull/209) · [4](https://github.com/lenskit/lkpy/pull/109)

### Metarank

**tool-app** · by Metarank (Roman Grebennikov and contributors) · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2020-08 · maintained

- **What it does:** Self-hosted learning-to-rank service that reranks the results of your existing search or recommendation with a LambdaMART/XGBoost model fed by click and impression events, plus ALS similar-item lists.
- **Good at:** Adding personalised reranking to an existing search stack without a data-science team.
- **Weak at:** Only reranks candidates you already have; needs event logging and Redis outside the demo mode.
- **What people say:** Most-commented GitHub issues (read this pass): "scala.MatchError: config.yml (of class java.lang.String)" (16 comments); "Facing Issue while running the metarank \[DecodingFailure\]" (7 comments); "java.util.NoSuchElementException: head of empty list" (7 comments).
- **Links:** [Repo](https://github.com/metarank/metarank)
- **Discussion:** [1](https://github.com/metarank/metarank/issues/310) · [2](https://github.com/metarank/metarank/issues/644)
- **Popularity:** 2,462 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=30779615) · [2](https://github.com/metarank/metarank/issues/861) · [3](https://github.com/metarank/metarank/issues/1476) · [4](https://github.com/metarank/metarank/issues/1109)

### NVIDIA Merlin (NVTabular, Models, Systems)

**library** · by NVIDIA · varies params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2021-03 · maintained

- **What it does:** GPU-accelerated end-to-end recommender stack: NVTabular feature engineering, HugeCTR/Models training, and Triton serving with a Faiss retrieval stage.
- **Good at:** Multi-stage retrieve-then-rank pipelines on one GPU for mid-size data.
- **Weak at:** Container-first and fiddly; the Triton export path is where reports cluster.
- **What people say:** Top issues report an exported DeepFM model failing to load in an NGC inference container, Triton failing to start while initialising Faiss, and a roadmap item for a multi-stage tutorial.
- **Links:** [Repo](https://github.com/NVIDIA-Merlin/Merlin)
- **Discussion:** [1](https://github.com/NVIDIA-Merlin/Merlin/issues/125) · [2](https://github.com/NVIDIA-Merlin/Merlin/issues/760) · [3](https://github.com/NVIDIA-Merlin/Merlin/issues/286)
- **Popularity:** 915 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=35559982)

### OpenOneRec (OneRec-1.7B / 8B)

**neural-model** · by Kuaishou OneRec team · 1.7B and 8B (Qwen3 backbones) params · needs about 5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 (code and model cards; README notes data/weights may carry their own terms) · released 2025-12 · active

- **What it does:** Open generative-recommendation foundation models that read item 'semantic ID' tokens as a language and generate next-item recommendations, released with training code and a benchmark. Hugging Face checkpoints exist for 1.7B and 8B, plus larger-corpus 'Pro' versions.
- **Good at:** The first open weights for generative recommendation that you can try locally; works as a language model so it also takes text.
- **Weak at:** Industrial-scale item catalogues are not included; the 8B model needs a quantised build to fit 16 GB comfortably.
- **What people say:** Issues ask about balancing the RQ-KMeans item tokenizer, how to fine-tune on a new dataset and how multimodal embeddings are generated. The 1.7B checkpoint has hundreds of thousands of downloads on the Hub.
- **Links:** [Hugging Face](https://huggingface.co/OpenOneRec/OneRec-1.7B) · [Repo](https://github.com/Kuaishou-OneRec/OpenOneRec) · [Paper](https://arxiv.org/abs/2512.24762)
- **Discussion:** [1](https://github.com/Kuaishou-OneRec/OpenOneRec/issues/27) · [2](https://github.com/Kuaishou-OneRec/OpenOneRec/issues/2) · [3](https://github.com/Kuaishou-OneRec/OpenOneRec/issues/54)
- **Popularity:** 993 GitHub stars · 2 Hugging Face likes · 23,006 recent downloads · licence on record: apache-2.0

### RecBole

**library** · by RUC AI Box (Renmin University of China) · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT code, but the README says all data and code may be used only for academic purposes · released 2020-06 · maintained

- **What it does:** Unified PyTorch library with about 94 general, sequential, context-aware and knowledge-graph recommenders and formatted copies of dozens of benchmark datasets.
- **Good at:** Reproducing and comparing many published models under one config system.
- **Weak at:** Academic-use wording muddies commercial use; last tagged release was early 2025.
- **What people say:** Most-commented GitHub issues (read this pass): "how to load from pth file which created earlier and get prediction in recb…" (59 comments); "RuntimeError: gather_out_cuda(): Expected dtype int64 for index" (25 comments); "\[💡SUG\] Top-N Evaluations on Labled data (label created by rating threshold)" (25 comments).
- **Links:** [Repo](https://github.com/RUCAIBox/RecBole)
- **Discussion:** [1](https://github.com/RUCAIBox/RecBole/issues/964) · [2](https://github.com/RUCAIBox/RecBole/issues/707)
- **Popularity:** 4,630 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “We design a unified and flexible data file format, and provide the support for 44 benchmark recommendation datasets.” [source](https://github.com/RUCAIBox/RecBole)
- **Discussions that name it:** [1](https://github.com/RUCAIBox/RecBole/issues/1086) · [2](https://github.com/RUCAIBox/RecBole/issues/1287) · [3](https://github.com/RUCAIBox/RecBole/issues/1550)

### ReChorus

**library** · by Chenyang Wang (THUwangcy), Tsinghua · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2020-05 · maintained

- **What it does:** Light PyTorch framework for top-K recommendation covering general, sequential, context-aware and knowledge-aware models in one reproducible setup.
- **Good at:** Learning and comparing small sequential models quickly.
- **Weak at:** Academic scale; no serving path.
- **What people say:** Issues are modest: a training error with ContraRec, an input error and a thank-you thread.
- **Links:** [Repo](https://github.com/THUwangcy/ReChorus)
- **Discussion:** [1](https://github.com/THUwangcy/ReChorus/issues/38) · [2](https://github.com/THUwangcy/ReChorus/issues/4) · [3](https://github.com/THUwangcy/ReChorus/issues/15)
- **Popularity:** 650 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/THUwangcy/ReChorus/issues/43) · [2](https://github.com/THUwangcy/ReChorus/issues/10)

### Recommenders (LF AI, ex-Microsoft)

**library** · by Recommenders team / LF AI & Data (originally Microsoft) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2018-09 · maintained

- **What it does:** Notebook-driven collection of best-practice recommender implementations (ALS, SAR, NCF, LightGCN, SASRec, xDeepFM, Wide and Deep, news recommenders, LightGBM and Vowpal Wabbit) with data splitting and evaluation utilities.
- **Good at:** Seeing many algorithm families on one dataset with shared evaluation code.
- **Weak at:** An examples repo, not a service; dependency stack is heavy and the algorithms are a snapshot of 2018-2022 practice.
- **What people say:** The repo is large (about 22k stars) and the project says release 1.2.1 in 2025 fixed dependency bugs and improved security. Most-commented GitHub issues (read this pass): "\[BUG\] Spark smoke test error with Criteo" (27 comments); "\[FEATURE\] Create ADO pipeline for generating pypi package" (24 comments); "\[ASK\] In NCF Deep dive and ncf_movielens notebook, I used my own dataset i…" (19 comments).
- **Links:** [Repo](https://github.com/recommenders-team/recommenders)
- **Discussion:** [1](https://github.com/recommenders-team/recommenders/issues/1615) · [2](https://github.com/recommenders-team/recommenders/issues/1408)
- **Popularity:** 22,026 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/recommenders-team/recommenders/pull/448) · [2](https://github.com/recommenders-team/recommenders/pull/390)

### RecTools

**library** · by MTS (MobileTeleSystems) · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2022-07 · active

- **What it does:** Python library with a unified API over classic and neural recommenders (ALS via implicit, LightFM wrappers, SASRec, BERT4Rec) plus metrics and cross-validation, built by a telecom's recommender team.
- **Good at:** Putting several model families behind one interface for production experiments.
- **Weak at:** Newer, smaller community than Cornac or RecBole.
- **Research note (no link, unverified):** No forum thread read; the repo is actively developed with regular releases.
- **Links:** [Repo](https://github.com/MobileTeleSystems/RecTools)
- **Popularity:** 460 GitHub stars · licence on record: Apache-2.0

### RePlay

**library** · by Sber AI Lab · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2022-04 · active

- **What it does:** Framework for end-to-end recommender pipelines (data prep, models, metrics, hyperparameter search) over pandas, Polars or Spark, with SASRec and BERT4Rec options.
- **Good at:** Scaling a recommender experiment to Spark while keeping neural sequence models.
- **Weak at:** Documentation is thinner than Cornac's.
- **What people say:** Reported problems are a NaN training loss, an endless download loop for required models on one Linux distro and a Kafka data-transfer question.
- **Links:** [Repo](https://github.com/sb-ai-lab/RePlay)
- **Discussion:** [1](https://github.com/sb-ai-lab/RePlay/issues/90) · [2](https://github.com/sb-ai-lab/RePlay/issues/66) · [3](https://github.com/sb-ai-lab/RePlay/issues/9)
- **Popularity:** 417 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “RePlay is an advanced framework designed to facilitate the development and evaluation of recommendation systems.” [source](https://github.com/sb-ai-lab/RePlay)

### RQ-VAE-Recommender (TIGER-style generative retrieval)

**neural-model** · by Edoardo Botta (community) · small T5 plus RQ-VAE (tens of millions) params · needs about 8 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2024-06 · active

- **What it does:** PyTorch implementation of semantic-ID tokenisation (residual-quantised VAE over item embeddings) plus a T5 encoder-decoder that generates the next item's ID tuple.
- **Good at:** Experimenting with generative recommendation on Amazon review and MovieLens data using a small MiniLM text encoder.
- **Weak at:** The README itself says the default XXL-encoder setup failed on an 8 GB machine and memory budgets are estimates; research benchmarks are not reproduced by the CPU check configs.
- **What people say:** The author's caveats are candid: MiniLM encoder not shown to match the larger one, and MovieLens 32M retrieval training is not exposed. Most-commented GitHub issues (read this pass): "metrics" (14 comments); "Why doesn't the loss decrease during training？" (12 comments); "One ‘semantic ids’ can match >1 items" (11 comments).
- **Links:** [Repo](https://github.com/EdoardoBotta/RQ-VAE-Recommender) · [Paper](https://huggingface.co/papers/2507.22224)
- **Discussion:** [1](https://github.com/EdoardoBotta/RQ-VAE-Recommender/issues/56) · [2](https://github.com/EdoardoBotta/RQ-VAE-Recommender/issues/11)
- **Popularity:** 861 GitHub stars · licence on record: MIT

### SASRec (and PyTorch port)

**neural-model** · by Wang-Cheng Kang / pmixer · about 1M or less at the original settings params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2018-09 · maintained

- **What it does:** Self-attentive sequential recommender that predicts the next item from a user's recent history; the PyTorch port is still updated.
- **Good at:** Next-item recommendation from click or purchase sequences with tiny models.
- **Weak at:** Original TensorFlow repo untouched since 2023; ID-based, so poor at brand-new items.
- **What people say:** Cornac and Microsoft Recommenders both ship SASRec implementations, which shows it is a standard baseline. Most-commented GitHub issues (read this pass): "process ml-1m dataset" (12 comments); "some question of dataset" (11 comments); "Why put test\[u\]\[0\] into the item_index list ??" (8 comments).
- **Links:** [Repo](https://github.com/pmixer/SASRec.pytorch)
- **Discussion:** [1](https://github.com/pmixer/SASRec.pytorch/issues/3) · [2](https://github.com/pmixer/SASRec.pytorch/issues/46)
- **Popularity:** 617 GitHub stars · licence on record: Apache-2.0

### Surprise (scikit-surprise)

**library** · by Nicolas Hug · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2016-10 · maintained

- **What it does:** Scikit-style toolkit for explicit-rating recommenders: SVD, SVD++, NMF, k-NN variants and baselines with built-in cross-validation and similarity measures.
- **Good at:** Teaching, benchmarking and small explicit-rating datasets that fit in memory.
- **Weak at:** No implicit feedback, no GPU, no partial fitting; not built for big data.
- **What people say:** Heavily-discussed issues include kNN using whatever neighbours it finds rather than a fixed k, requests for the latent matrix, removing the numpy dependency and puzzles about similarity values. A request for partial fitting remains open.
- **Links:** [Repo](https://github.com/NicolasHug/Surprise)
- **Discussion:** [1](https://github.com/NicolasHug/Surprise/issues?q=is%3Aissue+sort%3Acomments-desc)
- **Popularity:** 6,825 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/NicolasHug/Surprise/issues/119) · [2](https://github.com/NicolasHug/Surprise/issues/131)

### TensorFlow Recommenders

**library** · by Google (TensorFlow) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2020-06 · maintained

- **What it does:** Keras-based library for retrieval and ranking models (two-tower, deep cross networks) with ScaNN retrieval integration.
- **Good at:** TensorFlow shops needing retrieval plus ranking tutorials.
- **Weak at:** Companion TensorFlow Ranking repo is archived; the ecosystem has moved towards PyTorch.
- **What people say:** Most-commented GitHub issues (read this pass): "InvalidArgumentError: Requires start <= limit when delta > 0 when trying t…" (50 comments); "Sequential Recommendation" (34 comments); "Similar dataset but recommendations always the same for all users" (32 comments).
- **Links:** [Repo](https://github.com/tensorflow/recommenders)
- **Discussion:** [1](https://github.com/tensorflow/recommenders/issues/274) · [2](https://github.com/tensorflow/recommenders/issues/119)
- **Popularity:** 2,040 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/tensorflow/recommenders/issues/322)

### torch-rechub

**library** · by Datawhale China · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022-05 · active

- **What it does:** Lightweight PyTorch framework of matching, ranking and multi-task recommender models (DSSM, DeepFM, MMoE and others) with tutorials aimed at learners.
- **Good at:** Readable, approachable code with a Chinese-language community.
- **Weak at:** Industrial claims are not independently checked here.
- **What people say:** Chinese-language issues ask about a listwise loss for DSSM, concatenating sparse embeddings of varying dimension and a dataset download source.
- **Links:** [Repo](https://github.com/datawhalechina/torch-rechub)
- **Discussion:** [1](https://github.com/datawhalechina/torch-rechub/issues/104) · [2](https://github.com/datawhalechina/torch-rechub/issues/226) · [3](https://github.com/datawhalechina/torch-rechub/issues/201)
- **Popularity:** 1,247 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/datawhalechina/torch-rechub/pull/143) · [2](https://github.com/datawhalechina/torch-rechub/pull/151)

### TorchRec

**library** · by Meta (PyTorch) · varies (embedding-table dominated) params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: BSD-3-Clause · released 2021-07 · active

- **What it does:** PyTorch library for recommendation models with huge sparse embedding tables, sharding strategies and FBGEMM kernels; powers Meta production models.
- **Good at:** Scaling embedding-heavy ranking models across many GPUs.
- **Weak at:** Built for multi-GPU clusters; small single-GPU use is possible but not the target.
- **Research note (no link, unverified):** No forum thread read in this pass.
- **Links:** [Repo](https://github.com/pytorch/torchrec)
- **Popularity:** 2,632 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43054086) · [2](https://news.ycombinator.com/item?id=31691099)

### Transformers4Rec

**library** · by NVIDIA Merlin · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2021-04 · maintained

- **What it does:** Library that builds session-based and sequence-aware recommenders on Hugging Face transformer blocks (GPT-2, XLNet and others) with NVTabular preprocessing.
- **Good at:** Session-based recommendation with familiar transformer tooling.
- **Weak at:** Heavy NVIDIA-stack dependencies; the most-complained-about thing is installation.
- **What people say:** The most-commented issue is a conda install that takes forever; others ask for local model inference and for help with the session-based tutorial notebook.
- **Links:** [Repo](https://github.com/NVIDIA-Merlin/Transformers4Rec)
- **Discussion:** [1](https://github.com/NVIDIA-Merlin/Transformers4Rec/issues/569) · [2](https://github.com/NVIDIA-Merlin/Transformers4Rec/issues/359) · [3](https://github.com/NVIDIA-Merlin/Transformers4Rec/issues/639)
- **Popularity:** 1,282 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Transformers4Rec is a flexible and efficient library for sequential and session-based recommendation and can work with PyTorch.” “The library works as a bridge between natural language processing (NLP) and recommender systems (RecSys) by integrating with one of the most popular NLP frameworks, Hugging Face Transformers (HF).” [source](https://github.com/NVIDIA-Merlin/Transformers4Rec)

### Vespa

**tool-app** · by Vespa.ai (Yahoo origin) · needs about 4 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2016-06 · active

- **What it does:** Open-source serving engine that stores documents and runs search, recommendation and ranking (BM25, vector, tensor and ONNX model features) at query time.
- **Good at:** Serving personalised ranking with real-time updates from one engine.
- **Weak at:** A heavy JVM plus C++ system; overkill for a small site.
- **What people say:** Busy issues cover setting up a config-server cluster, field types for e-commerce patterns and fuzzy matching under index support.
- **Links:** [Repo](https://github.com/vespa-engine/vespa)
- **Discussion:** [1](https://github.com/vespa-engine/vespa/issues/5419) · [2](https://github.com/vespa-engine/vespa/issues/26104) · [3](https://github.com/vespa-engine/vespa/issues/9371)
- **Popularity:** 7,204 GitHub stars · licence on record: Apache-2.0

### LibRecommender

**library** · by massquantity · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2019-03 · stale

- **What it does:** End-to-end recommender library covering ALS, SVD++, DeepFM, YouTubeRetrieval-style two-tower and others, plus a serving path.
- **Good at:** All-in-one trial of both feature-based and sequential models.
- **Weak at:** Slowing since 2025-07; small community.
- **What people say:** Most-commented GitHub issues (read this pass): "Problem installation" (30 comments); "NCF - How data generated for train and test?" (23 comments); "reproducibility issues" (21 comments).
- **Links:** [Repo](https://github.com/massquantity/LibRecommender)
- **Discussion:** [1](https://github.com/massquantity/LibRecommender/issues/30) · [2](https://github.com/massquantity/LibRecommender/issues/61)
- **Popularity:** 490 GitHub stars · licence on record: MIT
- **When to use it, from the project's page** (picked by a model, not rewritten): “Supports training for both explicit and implicit datasets, as well as negative sampling on implicit data.” [source](https://github.com/massquantity/LibRecommender)
- **Discussions that name it:** [1](https://github.com/massquantity/LibRecommender/issues/357)

### LightFM

**library** · by Lyst (Maciej Kula) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2015-07 · stale

- **What it does:** Hybrid recommender that factorises interactions while also learning embeddings for user and item features, trained with WARP or BPR losses.
- **Good at:** Cold-start cases where you have item metadata, and quick strong baselines.
- **Weak at:** Last release in 2023 and last commit in 2024; install failures and large-data NaNs are common.
- **What people say:** Top threads ask how to train it in production, why precision@k never changes, how to build multi-valued item features, how to update only one side's parameters and how to handle very popular items. One long-running thread reports a conda install failure.
- **Links:** [Repo](https://github.com/lyst/lightfm)
- **Discussion:** [1](https://github.com/lyst/lightfm/issues?q=is%3Aissue+sort%3Acomments-desc)
- **Popularity:** 5,121 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “LightFM is a Python implementation of a number of popular recommendation algorithms for both implicit and explicit feedback, including efficient implementation of BPR and WARP ranking losses.” “It represents each user and item as the sum of the latent representations of their features, thus allowing recommendations to generalise to new items (via item features) and to new users (via user features).” [source](https://github.com/lyst/lightfm)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=17766945) · [2](https://news.ycombinator.com/item?id=18377456)

### PaddleRec

**library** · by Baidu PaddlePaddle · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2020-04 · stale

- **What it does:** PaddlePaddle library of recall, ranking and multi-task recommender models (Wide and Deep, DeepFM, SR-GNN and more) with distributed training scripts.
- **Good at:** Chinese-language docs and many industrial CTR recipes.
- **Weak at:** Tied to the Paddle ecosystem; last push April 2025.
- **What people say:** Chinese-language issues include slow SR-GNN training and inference, a server core dump in asynchronous parameter-server mode and a module-not-found error for the run script.
- **Links:** [Repo](https://github.com/PaddlePaddle/PaddleRec)
- **Discussion:** [1](https://github.com/PaddlePaddle/PaddleRec/issues/219) · [2](https://github.com/PaddlePaddle/PaddleRec/issues/598) · [3](https://github.com/PaddlePaddle/PaddleRec/issues/135)
- **Popularity:** 4,092 GitHub stars · licence on record: Apache-2.0

### RecPack

**library** · by Froomle / University of Antwerp (LienM mirror) · needs about 1 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 · released 2022-10 · stale

- **What it does:** Experimentation toolkit for top-N recommendation with scenario-based evaluation and a scikit-style pipeline.
- **Good at:** Careful time-aware evaluation scenarios.
- **Weak at:** AGPL-3.0; no commits since late 2023 on the GitHub mirror.
- **What people say:** Issues ask about user and item ID mappings disappearing after filters and for cross-validation support in scenarios.
- **Links:** [Repo](https://github.com/LienM/recpack)
- **Discussion:** [1](https://github.com/LienM/recpack/issues/1) · [2](https://github.com/LienM/recpack/issues/2)
- **Popularity:** 22 GitHub stars · licence on record: AGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “RecPack is an experimentation toolkit for top-N recommendation, using implicit feedback data written in Python, with a familiar interface and clear documentation.” “RecPack provides a framework for experimentation with recommendation algorithms.” [source](https://github.com/LienM/recpack)
- **Discussions that name it:** [1](https://github.com/LienM/recpack/issues/3)

### Spotlight

**library** · by Maciej Kula · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2017-06 · superseded

- **What it does:** PyTorch library of factorisation and sequence recommenders (implicit and explicit) from the LightFM author.
- **Good at:** Readable reference code for older sequence models.
- **Weak at:** No commits since 2022; superseded by RecBole, Cornac and others.
- **What people say:** Most-commented GitHub issues (read this pass): "load own dataset" (33 comments); "I ran this command but met problems" (12 comments); "item-item similarity" (11 comments).
- **Links:** [Repo](https://github.com/maciejkula/spotlight)
- **Discussion:** [1](https://github.com/maciejkula/spotlight/issues/30) · [2](https://github.com/maciejkula/spotlight/issues/106)
- **Popularity:** 3,041 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/maciejkula/spotlight/pull/58)

### xLearn

**library** · by Chao Ma (aksnzhy) · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2017-06 · stale

- **What it does:** C++ library with a Python wrapper for linear models, factorisation machines and field-aware factorisation machines on sparse click data.
- **Good at:** Fast CPU training of FM/FFM click-through models on large sparse files.
- **Weak at:** No release activity since 2023; installation and crash reports.
- **What people say:** Top issues are an on-disk block-size option that fails, a segmentation fault and a failed pip install.
- **Links:** [Repo](https://github.com/aksnzhy/xlearn)
- **Discussion:** [1](https://github.com/aksnzhy/xlearn/issues/165) · [2](https://github.com/aksnzhy/xlearn/issues/170) · [3](https://github.com/aksnzhy/xlearn/issues/51)
- **Popularity:** 3,088 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/aksnzhy/xlearn/pull/72) · [2](https://github.com/aksnzhy/xlearn/pull/240) · [3](https://github.com/aksnzhy/xlearn/pull/231)

## Where to watch

- RecSys conference proceedings
- github.com/PreferredAI/cornac
- github.com/gorse-io/gorse
- arXiv cs.IR
- r/MachineLearning and r/datascience recsys threads
- Hugging Face papers search 'semantic IDs'
