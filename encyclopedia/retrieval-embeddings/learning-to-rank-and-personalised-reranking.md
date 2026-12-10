# Learning-to-rank and personalised reranking

*Family: [Retrieval & embeddings](README.md) · 14 entries · maturity: mature · researched 2026-12-02*

Train a model, usually boosted trees, to re-order search or recommendation candidates using features and relevance labels or click logs, optionally personalised per user.

**Uses:** search relevance tuning in Elasticsearch, OpenSearch and Solr; e-commerce and content ranking from click data; personalised feeds and listings; reranking RAG candidates with tabular features

## State of play

LambdaMART-style gradient-boosted trees remain the workhorse: LightGBM (lambdarank, rank_xendcg), XGBoost (rank:ndcg, rank:pairwise, unbiased LambdaMART) and CatBoost (YetiRank and pairwise losses) all train on a CPU in minutes and run in a few MB. Search engines expose them through plugins (Elasticsearch and OpenSearch LTR, Solr). Neural rankers exist (allRank, TF-Ranking, Rax) but are less used. Click logs are biased by position, so unbiased LTR toolkits (ULTRA) and Baidu's large click dataset exist, and a reproducibility study on that dataset is a sobering read on how much those methods help in practice. Personalisation is thin: Metarank is the main open service, and most teams add user features to a normal ranker.

## What's still missing

There is no small open pretrained reranker that learns from your click logs out of the box; click-based personalised reranking still means building features and training boosted trees yourself, with Metarank as the main packaged option.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Baidu-ULTR dataset and reproducibility study](#baidu-ultr-dataset-and-reproducibility-study) | library | 8 GB | ≤16 GB | nvidia | MIT (reproducibility code); dataset terms on the dataset page | maintained |
| [CatBoost ranking (YetiRank, PairLogit, QuerySoftMax)](#catboost-ranking-yetirank-pairlogit-querysoftmax) | library | 0.2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [Elasticsearch Learning to Rank plugin](#elasticsearch-learning-to-rank-plugin) | tool-app | 1 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [Gorse](#gorse) | tool-app | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [LambdaMART](#lambdamart) | classical-method | <1 MB | ≤16 GB | cpu, mcu | n/a (published method) | active |
| [LightGBM (lambdarank and rank_xendcg)](#lightgbm-lambdarank-and-rank_xendcg) | library | 0.1 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [Metarank](#metarank) | tool-app | 1 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [OpenSearch Learning to Rank base](#opensearch-learning-to-rank-base) | tool-app | 1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [RankyMcRankFace (RankLib fork)](#rankymcrankface-ranklib-fork) | library | 0.3 GB | ≤16 GB | cpu | see repository LICENSE | maintained |
| [Rax](#rax) | library | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [XGBoost ranking (rank:ndcg, rank:pairwise, rank:map)](#xgboost-ranking-rankndcg-rankpairwise-rankmap) | library | 0.1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [allRank](#allrank) | library | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | stale |
| [TensorFlow Ranking](#tensorflow-ranking) | library | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | superseded |
| [ULTRA (Unbiased Learning to Rank Algorithms toolbox)](#ultra-unbiased-learning-to-rank-algorithms-toolbox) | library | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | stale |

## Entries

### Baidu-ULTR dataset and reproducibility study

**library** · by Baidu; Philipp Hager et al. (SIGIR 2024) · needs about 8 GB of memory (estimate) · runs on nvidia · licence: MIT (reproducibility code); dataset terms on the dataset page · released 2022 · maintained

- **What it does:** A very large real click dataset from Baidu and a reproducibility study with Jax and Rax implementations of unbiased LTR methods and datasets on Hugging Face.
- **Good at:** A real-world testbed for click-based reranking research.
- **Weak at:** Large and heavy for 16 GB; the study's conclusions were not shown on the page read.
- **Research note (no link, unverified):** The paper is titled as lessons from Baidu's large-scale search dataset, i.e. a critical look at how much unbiased methods help in practice.
- **Links:** [Repo](https://github.com/philipphager/ultr-reproducibility) · [Paper](https://dl.acm.org/doi/10.1145/3626772.3657892) · [Home](https://github.com/ChuXiaokai/baidu_ultr_dataset)
- **Popularity:** 8 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/philipphager/ultr-reproducibility/pull/9) · [2](https://github.com/philipphager/ultr-reproducibility/pull/16)

### CatBoost ranking (YetiRank, PairLogit, QuerySoftMax)

**library** · by Yandex · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2017-07 · active

- **What it does:** Gradient boosting with built-in ranking losses (YetiRank, YetiRankPairwise, PairLogit, QueryRMSE, QuerySoftMax and a LambdaMart mode), several of which train on GPU.
- **Good at:** Strong defaults, categorical feature handling and a ranking loss tailored to search.
- **Weak at:** LambdaMart and StochasticRank modes are CPU only, and some documented losses have tripped users in the Python wrapper.
- **What people say:** Early users asked for a ranking tutorial; maintainers answered with the list of modes and told them to pass query ids as group_id.
- **Links:** [Repo](https://github.com/catboost/catboost) · [Home](https://catboost.ai/docs/en/concepts/loss-functions-ranking)
- **Discussion:** [1](https://github.com/catboost/catboost/issues/358)
- **Popularity:** 9,234 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=24350575) · [2](https://news.ycombinator.com/item?id=34585634) · [3](https://news.ycombinator.com/item?id=14796810)

### Elasticsearch Learning to Rank plugin

**tool-app** · by OpenSource Connections (o19s) · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2016-12 · maintained

- **What it does:** Stores features as query templates inside Elasticsearch, logs feature scores for training sets, stores linear, XGBoost or RankLib models, and applies them to rerank results.
- **Good at:** Production reranking inside a search engine with trained models.
- **Weak at:** Prebuilt plugins track specific Elasticsearch versions (officially x.y.1 releases), and it is a JVM stack.
- **What people say:** The maintainer says much of the work is plugin support and packaging rather than machine learning, and says the plugin was built with the Wikimedia Foundation and a client. A commenter notes that Elasticsearch, OpenSearch and Solr each have their own learning-to-rank plugins.
- **Links:** [Repo](https://github.com/o19s/elasticsearch-learning-to-rank)
- **Discussion:** [1](https://news.ycombinator.com/item?id=23013807) · [2](https://news.ycombinator.com/item?id=23642263) · [3](https://news.ycombinator.com/item?id=30782896)
- **Popularity:** 1,519 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The Elasticsearch Learning to Rank plugin uses machine learning to improve search relevance ranking.” [source](https://github.com/o19s/elasticsearch-learning-to-rank)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=15350954)

### Gorse

**tool-app** · by Gorse · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2018-08 · active

- **What it does:** Open-source recommender engine with classical and LLM rankers and multimodal content.
- **Good at:** A complete recommender service that ranks per user.
- **Weak at:** Recommendation rather than search reranking, and the research did not read its docs.
- **Research note (no link, unverified):** Nearly ten thousand GitHub stars.
- **Links:** [Repo](https://github.com/gorse-io/gorse)
- **Popularity:** 9,944 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Gorse is an AI powered open-source recommender system written in Go.” [source](https://github.com/gorse-io/gorse)

### LambdaMART

**classical-method** · by Burges et al. (Microsoft Research) · needs about <1 MB of memory (estimate) · runs on cpu, mcu · licence: n/a (published method) · released 2010 · active

- **What it does:** Boosted regression trees trained with lambda gradients that weight each pair's loss by the change in an IR metric such as NDCG, so the model optimises ranking quality directly.
- **Good at:** Still a top baseline for feature-based ranking and tiny at serving time.
- **Weak at:** Needs engineered features and labelled judgments or click-derived labels.
- **What people say:** XGBoost and LightGBM users regularly discuss which objective is the real LambdaMART.
- **Links:** [Paper](https://www.microsoft.com/en-us/research/publication/from-ranknet-to-lambdarank-to-lambdamart-an-overview/)
- **Discussion:** [1](https://github.com/dmlc/xgboost/issues/4177)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44588983) · [2](https://news.ycombinator.com/item?id=30497647) · [3](https://news.ycombinator.com/item?id=26983877)

### LightGBM (lambdarank and rank_xendcg)

**library** · by Microsoft, now lightgbm-org · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2016-08 · active

- **What it does:** Gradient-boosted tree library whose lambdarank objective implements LambdaMART and rank_xendcg a faster NDCG-style alternative, with label gains, truncation level and a position-bias regularisation parameter for click data.
- **Good at:** Fast CPU training on query-grouped data, the usual first model for tabular reranking.
- **Weak at:** Labels must be small integers (a common error is a label larger than the gain table), and it needs hand-built features.
- **What people say:** A frequent GitHub error report is the label-gain mismatch ('label 72 is not less than the number of label mappings').
- **Links:** [Repo](https://github.com/lightgbm-org/LightGBM) · [Home](https://lightgbm.readthedocs.io/en/latest/Parameters.html)
- **Discussion:** [1](https://github.com/lightgbm-org/LightGBM/issues/4808)
- **Popularity:** 19,046 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “LightGBM is a gradient boosting framework that uses tree based learning algorithms.” [source](https://github.com/lightgbm-org/LightGBM)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50521316)

### Metarank

**tool-app** · by Metarank (Roman Grebennikov) · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2020-08 · maintained

- **What it does:** Open-source personalised ranking service that learns a LambdaMART model from ranking and click events and reranks items per user and session, with automatic feature generation, retraining and A/B model serving.
- **Good at:** Personalised reranking for search, feeds and recommendations from click logs without writing a training pipeline.
- **Weak at:** Needs Redis for production state, some docs are unfinished, and the page has no stability statement.
- **What people say:** A commenter was skeptical that machine learning is needed for content ranking in small, well-defined contexts, arguing rules-based systems are easier to specify. Another reported CORS errors on the demo page, and a GitHub user hit a scala.MatchError when following the RankLens tutorial.
- **Links:** [Repo](https://github.com/metarank/metarank)
- **Discussion:** [1](https://news.ycombinator.com/item?id=30779615) · [2](https://news.ycombinator.com/item?id=30782010) · [3](https://github.com/metarank/metarank/issues/310)
- **Popularity:** 2,462 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=30782896) · [2](https://github.com/metarank/metarank/issues/861) · [3](https://github.com/metarank/metarank/issues/644)

### OpenSearch Learning to Rank base

**tool-app** · by OpenSearch project · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2022-05 · active

- **What it does:** Fork of the Elasticsearch LTR plugin for OpenSearch.
- **Good at:** Gives OpenSearch users the same feature store and model hosting.
- **Weak at:** Small star count and the research did not open its documentation.
- **Research note (no link, unverified):** Updated in December 2026 per the repository.
- **Links:** [Repo](https://github.com/opensearch-project/opensearch-learning-to-rank-base)
- **Popularity:** 21 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “OpenSearch Learning to Rank is an OpenSearch plugin that uses machine learning to improve search relevance ranking.” [source](https://github.com/opensearch-project/opensearch-learning-to-rank-base)
- **Discussions that name it:** [1](https://github.com/opensearch-project/opensearch-learning-to-rank-base/pull/436) · [2](https://github.com/opensearch-project/opensearch-learning-to-rank-base/pull/397) · [3](https://github.com/opensearch-project/opensearch-learning-to-rank-base/pull/389)

### RankyMcRankFace (RankLib fork)

**library** · by OpenSource Connections · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: see repository LICENSE · released 2021 · maintained

- **What it does:** API-compatible hardened fork of RankLib published to Maven, faster at reading models for the Elasticsearch and OpenSearch LTR plugins, and prints per-feature impact during training.
- **Good at:** A JVM LTR trainer that plugs straight into the plugins.
- **Weak at:** Small repository and the licence is not stated on the page.
- **What people say:** Users like that the fork is published to Maven and improves on RankLib. One reports a large speedup in training time, but found that MAP, P@K and NDCG results differed from RankLib.
- **Links:** [Repo](https://github.com/o19s/RankyMcRankFace)
- **Discussion:** [1](https://github.com/o19s/RankyMcRankFace/issues/9) · [2](https://github.com/o19s/RankyMcRankFace/pull/1)
- **Popularity:** 46 GitHub stars

### Rax

**library** · by Google · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2022-01 · maintained

- **What it does:** JAX library of ranking losses, metrics (MRR, NDCG) and loss-building transformations that compose with JAX code.
- **Good at:** Writing neural rankers in JAX with proven loss implementations.
- **Weak at:** No published releases listed on its page; small community.
- **Research note (no link, unverified):** Used as the implementation base in the Baidu-ULTR reproducibility code.
- **Links:** [Repo](https://github.com/google/rax)
- **Popularity:** 342 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Rax is a Learning-to-Rank library written in JAX.” [source](https://github.com/google/rax)

### XGBoost ranking (rank:ndcg, rank:pairwise, rank:map)

**library** · by DMLC community · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2014-02 · active

- **What it does:** Gradient-boosted trees with ranking objectives, configurable pair construction, GPU training and an experimental Unbiased LambdaMART mode for click data (since 2.0).
- **Good at:** GPU-accelerated ranking and a built-in position-bias correction option.
- **Weak at:** The unbiased option is experimental, and the difference between rank:ndcg and rank:pairwise confuses new users.
- **What people say:** A long GitHub thread explains rank:ndcg as the pairwise loss weighted by the change in NDCG, in answer to a user surprised it scored lower than pairwise.
- **Links:** [Repo](https://github.com/dmlc/xgboost) · [Home](https://xgboost.readthedocs.io/en/stable/tutorials/learning_to_rank.html)
- **Discussion:** [1](https://github.com/dmlc/xgboost/issues/4177)
- **Popularity:** 29,053 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=26983877)

### allRank

**library** · by Allegro · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2019-10 · stale

- **What it does:** PyTorch framework for neural learning-to-rank with losses such as ListNet, ListMLE, RankNet, LambdaLoss, ApproxNDCG and NeuralNDCG, fully connected and Transformer-like scorers, and click-model simulation.
- **Good at:** Experimenting with listwise neural losses via a config file.
- **Weak at:** Last commit August 2024.
- **Research note (no link, unverified):** Used in papers more than in production.
- **Links:** [Repo](https://github.com/allegro/allRank)
- **Popularity:** 1,014 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/allegro/allRank/issues/59) · [2](https://github.com/allegro/allRank/issues/41) · [3](https://github.com/allegro/allRank/issues/23) · [4](https://github.com/allegro/allRank/issues/57) · [5](https://github.com/allegro/allRank/issues/26)

### TensorFlow Ranking

**library** · by Google · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2018-12 · superseded

- **What it does:** TensorFlow library for neural learning-to-rank, now an archived repository.
- **Good at:** Large-scale neural ranking in the TensorFlow ecosystem when it was active.
- **Weak at:** Archived; last push March 2024.
- **Research note (no link, unverified):** Superseded by Rax and PyTorch tools for new work.
- **Links:** [Repo](https://github.com/tensorflow/ranking)
- **Popularity:** 2,771 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=21240291) · [2](https://github.com/tensorflow/ranking/issues/244) · [3](https://github.com/tensorflow/ranking/issues/189) · [4](https://github.com/tensorflow/ranking/issues/46)

### ULTRA (Unbiased Learning to Rank Algorithms toolbox)

**library** · by Qingyao Ai and the ULTR community · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2019-11 · stale

- **What it does:** Toolbox of algorithms that learn rankers from biased click logs (naive, DLA, IPW, regression EM, pairwise debiasing, online methods) with click simulators and propensity estimation.
- **Good at:** Researching position-bias correction with ready-made simulators.
- **Weak at:** Last pushed in 2023; a PyTorch port has under a hundred stars.
- **Research note (no link, unverified):** Still the reference toolbox in ULTR papers.
- **Links:** [Repo](https://github.com/ULTR-Community/ULTRA_pytorch)
- **Popularity:** 95 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/ULTR-Community/ULTRA_pytorch/issues/1) · [2](https://github.com/ULTR-Community/ULTRA_pytorch/issues/11)

## Where to watch

- github.com/lightgbm-org/LightGBM
- github.com/dmlc/xgboost
- github.com/o19s (OpenSource Connections)
- github.com/metarank/metarank
- SIGIR and ECIR unbiased LTR papers
- r/MachineLearning and r/elasticsearch
