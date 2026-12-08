# Topic modelling

*Family: [Time series, tabular & classic ML](README.md) · 22 entries · maturity: moving-fast · researched 2026-12-02*

Discover and label the themes in a pile of documents without predefined categories, either with probabilistic models like LDA or by clustering document embeddings.

**Uses:** exploring survey responses, support tickets or reviews; organising a corpus of papers, notes or news; trend tracking of themes over time; seeding a taxonomy before labelling; research text-as-data in social science; finding clusters to feed a classifier

## State of play

Two families coexist. Classical probabilistic models (LDA via Gensim, MALLET, tomotopy, scikit-learn NMF/LDA) are fast, CPU-only and good with huge corpora but need preprocessing and a topic count. Embedding-based tools led by BERTopic embed documents with a small sentence model, reduce with UMAP, cluster with HDBSCAN and label with c-TF-IDF; they have become the default, extended by Top2Vec, FASTopic, Turftopic and contextualised neural topic models, and they can optionally ask a local LLM to write labels. BERTopic's busiest issues are about topic counts changing between runs, many documents landing in the outlier topic, memory on large corpora and dependency breakage, so reproducibility is the main practical complaint. Prompt-based approaches such as TopicGPT hand the whole job to an LLM, but a 2025 paper reports that LLM-based topic modelling tends to be over-generic and needs human supervision. A lightweight option is static embeddings such as Model2Vec, which let BERTopic run without a transformer.

## What's still missing

No stable, agreed way to get reproducible topic counts from embedding-clustering methods; the strongest LLM-labelled approaches need a GPU server. Community threads from Reddit and Hacker News were not reachable in this pass.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [all-MiniLM-L6-v2 (default BERTopic encoder)](#all-minilm-l6-v2-default-bertopic-encoder) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, apple, browser, phone | Apache-2.0 | active |
| [BERTopic](#bertopic) | library | 2 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [BERTrend](#bertrend) | library | 2 GB | ≤16 GB | cpu, nvidia | MPL-2.0 | active |
| [BunkaTopics](#bunkatopics) | library | 2 GB | ≤16 GB | cpu, apple | MIT | maintained |
| [Contextualized Topic Models (CombinedTM, ZeroShotTM)](#contextualized-topic-models-combinedtm-zeroshottm) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [FASTopic](#fastopic) | library | 2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [Gensim LDA / LdaMulticore](#gensim-lda--ldamulticore) | classical-method | 1 GB | ≤16 GB | cpu | LGPL-2.1 | maintained |
| [MALLET](#mallet) | library | 1 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [Model2Vec potion-base-8M](#model2vec-potion-base-8m) | neural-model | 50 MB | ≤16 GB | cpu, browser, phone, apple | MIT | active |
| [OCTIS](#octis) | library | 2 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [pyLDAvis](#pyldavis) | library | 0.1 GB | ≤16 GB | cpu, browser | BSD-3-Clause | maintained |
| [scikit-learn LatentDirichletAllocation and NMF](#scikit-learn-latentdirichletallocation-and-nmf) | classical-method | 1 GB | ≤16 GB | cpu, apple | BSD-3-Clause | active |
| [stm (Structural Topic Model, R)](#stm-structural-topic-model-r) | library | 1 GB | ≤16 GB | cpu | MIT | active |
| [tomotopy](#tomotopy) | library | 1 GB | ≤16 GB | cpu, apple | MIT (bundled Eigen under MPL-2.0) | maintained |
| [Top2Vec](#top2vec) | library | 2 GB | ≤16 GB | cpu, nvidia, apple | BSD-3-Clause | maintained |
| [TopicGPT](#topicgpt) | tool-app | 16 GB | ≤16 GB | nvidia | MIT | maintained |
| [TopMost](#topmost) | library | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [Turftopic](#turftopic) | library | 2 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [BTM (Biterm Topic Model)](#btm-biterm-topic-model) | library | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | stale |
| [CorEx topic model](#corex-topic-model) | library | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | stale |
| [Embedded Topic Model (ETM)](#embedded-topic-model-etm) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [GuidedLDA and lda (Gibbs LDA)](#guidedlda-and-lda-gibbs-lda) | library | 0.5 GB | ≤16 GB | cpu | MPL-2.0 | stale |

## Entries

### all-MiniLM-L6-v2 (default BERTopic encoder)

**neural-model** · by sentence-transformers · 22.7M params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, apple, browser, phone · licence: Apache-2.0 · released unknown · active

- **What it does:** Small sentence-embedding model that gives topic tools a semantic vector per document; one of the most-downloaded models on the Hub.
- **Good at:** Fast CPU embeddings for English clustering.
- **Weak at:** English-focused; short context window.
- **What people say:** Users cite all-MiniLM-L6-v2 as a small, cheap embedder that still holds up in a classification test when swapped in for a much larger model, and that fits mobile or edge use. Its 512-token window is noted as a limit for long documents.
- **Links:** [Hugging Face](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2)
- **Family** (as declared on Hugging Face): quantized from [nreimers/MiniLM-L6-H384-uncased](https://huggingface.co/nreimers/MiniLM-L6-H384-uncased); others here built on it: [Xenova all-MiniLM-L6-v2 (ONNX)](../ecosystems-hubs-catalogs/browser-runtimes-webllm-transformers-js-litert-lm.md#xenova-all-minilm-l6-v2-onnx)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49886037) · [2](https://news.ycombinator.com/item?id=49739903)
- **Popularity:** 5,856 Hugging Face likes · 156,551,592 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49833068)

### BERTopic

**library** · by Maarten Grootendorst · n/a (uses a ~22M sentence encoder by default) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2020-09 · active

- **What it does:** Embeds documents with sentence-transformers, reduces with UMAP, clusters with HDBSCAN and describes clusters with class-based TF-IDF; supports guided, online, dynamic, hierarchical, multimodal and zero-shot variants and optional LLM-written labels.
- **Good at:** Readable topics on short texts and mid-sized corpora with a modular pipeline you can swap parts of.
- **Weak at:** Non-deterministic topic counts, large outlier groups and memory use on very large data; many dependency breakages.
- **What people say:** The most-commented issues ask about topic coherence, training on 1.5 million sentences, differing topic counts on the same data, many documents assigned to topic -1, saving and reloading models, hdbscan wheel build failures, numpy binary incompatibility and OpenAI backend errors.
- **Links:** [Hugging Face](https://huggingface.co/MaartenGr/BERTopic_Wikipedia) · [Repo](https://github.com/MaartenGr/BERTopic)
- **Discussion:** [1](https://github.com/MaartenGr/BERTopic/issues?q=is%3Aissue+sort%3Acomments-desc)
- **Popularity:** 7,996 GitHub stars · 50 Hugging Face likes · 129 recent downloads · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “BERTopic is a flexible and modular topic modeling framework that allows for the generation of easily interpretable topics from large datasets.” [source](https://huggingface.co/MaartenGr/BERTopic_Wikipedia)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46571881) · [2](https://news.ycombinator.com/item?id=42755351) · [3](https://news.ycombinator.com/item?id=42471133)

### BERTrend

**library** · by RTE France · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MPL-2.0 · released 2024-09 · active

- **What it does:** Framework built on BERTopic that detects emerging and fading topics in streaming text corpora over time.
- **Good at:** Weak-signal monitoring of news or feeds.
- **Weak at:** Early; installation bugs.
- **What people say:** Few threads: installation bugs, a training bug and an RSS request.
- **Links:** [Repo](https://github.com/rte-france/BERTrend)
- **Discussion:** [1](https://github.com/rte-france/BERTrend/issues/16) · [2](https://github.com/rte-france/BERTrend/issues/3) · [3](https://github.com/rte-france/BERTrend/issues/82)
- **Popularity:** 78 GitHub stars · licence on record: MPL-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “BERTrend is a novel framework for detecting and monitoring weak signals in large, evolving text corpora.” [source](https://github.com/rte-france/BERTrend)
- **Discussions that name it:** [1](https://github.com/rte-france/BERTrend/pull/95)

### BunkaTopics

**library** · by Charles de Dampierre · needs about 2 GB of memory (estimate) · runs on cpu, apple · licence: MIT · released 2022-05 · maintained

- **What it does:** Embedding-based topic and cluster exploration for text with an interactive map and optional LLM labelling.
- **Good at:** Exploring a corpus visually.
- **Weak at:** Small project; thin issue activity.
- **What people say:** A few threads ask how to get topics and predict clusters for new documents.
- **Links:** [Repo](https://github.com/charlesdedampierre/BunkaTopics)
- **Discussion:** [1](https://github.com/charlesdedampierre/BunkaTopics/issues/49) · [2](https://github.com/charlesdedampierre/BunkaTopics/issues/8)
- **Popularity:** 201 GitHub stars · licence on record: MIT

### Contextualized Topic Models (CombinedTM, ZeroShotTM)

**neural-model** · by MilaNLP (Bocconi) · small VAE on top of a sentence encoder params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2020-04 · maintained

- **What it does:** Neural topic models that feed SBERT embeddings (and optionally bag-of-words) into a VAE; ZeroShotTM supports cross-lingual topic inference with multilingual encoders.
- **Good at:** Topics across languages and for documents containing words unseen in training.
- **Weak at:** The authors describe it as a research tool; latest changes in 2025.
- **What people say:** Most-commented GitHub issues (read this pass): "representation embedding" (18 comments); "Numpy error evalation scores" (17 comments); "How to work with Large dataset?" (14 comments).
- **Links:** [Repo](https://github.com/MilaNLProc/contextualized-topic-models)
- **Discussion:** [1](https://github.com/MilaNLProc/contextualized-topic-models/issues/128) · [2](https://github.com/MilaNLProc/contextualized-topic-models/issues/126)
- **Popularity:** 1,277 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/MilaNLProc/contextualized-topic-models/pull/124) · [2](https://github.com/MilaNLProc/contextualized-topic-models/issues/129) · [3](https://github.com/MilaNLProc/contextualized-topic-models/issues/95)

### FASTopic

**library** · by Xiaobao Wu and co-authors · n/a (sentence encoder + small topic module) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-03 · maintained

- **What it does:** NeurIPS 2024 neural topic model that models topics with optimal transport between document, topic and word embeddings from a pretrained transformer.
- **Good at:** Quick training with a fixed topic count and a clean pip install.
- **Weak at:** Small project (about 170 stars); no outside reports read; tuning for speed may cost quality per the README.
- **What people say:** Most-commented GitHub issues (read this pass): "loss value can not decline" (13 comments); "Recommended setup for large embeddings" (6 comments).
- **Links:** [Repo](https://github.com/BobXWu/FASTopic)
- **Discussion:** [1](https://github.com/bobxwu/FASTopic/issues/3) · [2](https://github.com/bobxwu/FASTopic/issues/15)
- **Popularity:** 171 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “It leverages optimal transport between the document, topic, and word embeddings from pretrained Transformers to model topics and topic distributions of documents.” [source](https://github.com/BobXWu/FASTopic)
- **Discussions that name it:** [1](https://github.com/bobxwu/FASTopic/issues/16) · [2](https://github.com/bobxwu/FASTopic/issues/6) · [3](https://github.com/bobxwu/FASTopic/issues/4)

### Gensim LDA / LdaMulticore

**classical-method** · by Gensim project · needs about 1 GB of memory (estimate) · runs on cpu · licence: LGPL-2.1 · released 2011-02 · maintained

- **What it does:** Online variational LDA that streams a corpus from disk so memory stays small, plus LSI/LSA and HDP.
- **Good at:** LDA on corpora bigger than RAM; easy coherence scoring.
- **Weak at:** Variational inference converges less precisely than Gibbs sampling; numpy-compatibility breakages have hit users.
- **What people say:** The most-commented gensim issue is numpy 1.19.2 breaking gensim 4.1.0, and a long thread asks about adding structural topic models.
- **Links:** [Repo](https://github.com/piskvorky/gensim)
- **Discussion:** [1](https://github.com/piskvorky/gensim/issues?q=is%3Aissue+sort%3Acomments-desc)
- **Popularity:** 16,521 GitHub stars · licence on record: LGPL-2.1
- **Discussions that name it:** [1](https://github.com/piskvorky/gensim/pull/2282)

### MALLET

**library** · by Andrew McCallum / David Mimno (UMass Amherst, Cornell) · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2014-04 (GitHub) · maintained

- **What it does:** Java toolkit whose sampling-based LDA is the long-time gold standard for stable, interpretable topics on digital-humanities-sized corpora.
- **Good at:** Reliable LDA with hyperparameter optimisation and command-line workflow.
- **Weak at:** Java 17 and Maven needed; bare-bones interface; 98 open issues.
- **What people say:** Most-commented GitHub issues (read this pass): "Request: Backport Java Upgrade & bsh Removal to 2.0.x (Release 2.0.9)" (19 comments); "topic composition file looks very strange" (15 comments); "mallet can not be used in android" (9 comments).
- **Links:** [Repo](https://github.com/mimno/Mallet)
- **Discussion:** [1](https://github.com/mimno/Mallet/issues/217) · [2](https://github.com/mimno/Mallet/issues/41)
- **Popularity:** 1,033 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “MALLET is a Java-based package for statistical natural language processing, document classification, clustering, topic modeling, information extraction, and other machine learning applications to text.” “MALLET includes sophisticated tools for document classification: efficient routines for converting text to "features", a wide variety of algorithms (including Naïve Bayes, Maximum Entropy, and Decision Trees), and code for evaluating classifier performance using several commonly used metrics.” [source](https://github.com/mimno/Mallet)
- **When to use it, from the project's page** (picked by a model, not rewritten): “The MALLET topic modeling toolkit contains efficient, sampling-based implementations of Latent Dirichlet Allocation, Pachinko Allocation, and Hierarchical LDA.” [source](https://github.com/mimno/Mallet)

### Model2Vec potion-base-8M

**neural-model** · by Minish Lab · 7.6M params · needs about 50 MB of memory (estimate) · runs on cpu, browser, phone, apple · licence: MIT · released unknown · active

- **What it does:** Static (lookup-table) embedding model distilled from a sentence encoder; embeds text on CPU without a transformer forward pass, and BERTopic offers a lightweight install for it.
- **Good at:** Very fast, tiny embeddings for clustering and dedup on weak hardware.
- **Weak at:** Less nuanced than a full transformer encoder.
- **What people say:** One user's default for most tasks except retrieval, such as classification and clustering, is potion-base-8M, and they use potion-retrieval-32M for retrieval. They note a quality trade-off, with potion-base-32M better when performance is critical but larger.
- **Links:** [Hugging Face](https://huggingface.co/minishlab/potion-base-8M)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44023356)
- **Popularity:** 87 Hugging Face likes · 1,154,026 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47203790)

### OCTIS

**library** · by MIND Lab (University of Milan-Bicocca) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2020-03 · maintained

- **What it does:** Framework to train, evaluate and compare topic models (LDA, NMF, LSI, HDP, CTM, ETM, NeuralLDA, ProdLDA) with Bayesian hyperparameter optimisation and coherence and diversity metrics.
- **Good at:** Fair comparisons and tuning of many topic models.
- **Weak at:** Research tool; 35 open issues.
- **What people say:** Most-commented GitHub issues (read this pass): "num_samples should be a positive integer value, but got num_samples=0" (9 comments); "ETM - Possibility of using KeyedVectors input for pre-trained W2V embeddin…" (8 comments); "Docker image failed with OCTIS in requirement" (7 comments).
- **Links:** [Repo](https://github.com/MIND-Lab/OCTIS)
- **Discussion:** [1](https://github.com/MIND-Lab/OCTIS/issues/30) · [2](https://github.com/MIND-Lab/OCTIS/issues/32)
- **Popularity:** 807 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/MIND-Lab/OCTIS/pull/137) · [2](https://github.com/MIND-Lab/OCTIS/pull/36) · [3](https://github.com/MIND-Lab/OCTIS/issues/100)

### pyLDAvis

**library** · by Ben Mabey and community · needs about 0.1 GB of memory (estimate) · runs on cpu, browser · licence: BSD-3-Clause · released 2015-04 · maintained

- **What it does:** Interactive visualisation of LDA-style topics and their term relevance, a port of the R LDAvis.
- **Good at:** Exploring and presenting topic models from Gensim, scikit-learn and others.
- **Weak at:** Visualisation only; last release in 2023.
- **What people say:** Most-commented GitHub issues (read this pass): "pyLDAvis.display() doesn't show anything" (25 comments); "TypeError: (-0.0025023526479494543+0j) is not JSON serializable , with skl…" (21 comments); "KeyError in gensim.prepare" (21 comments).
- **Links:** [Repo](https://github.com/bmabey/pyLDAvis)
- **Discussion:** [1](https://github.com/bmabey/pyLDAvis/issues/101) · [2](https://github.com/bmabey/pyLDAvis/issues/69)
- **Popularity:** 1,848 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “The package extracts information from a fitted LDA topic model to inform an interactive web-based visualization.” [source](https://github.com/bmabey/pyLDAvis)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=36153981) · [2](https://github.com/bmabey/pyLDAvis/pull/63) · [3](https://github.com/bmabey/pyLDAvis/issues/162)

### scikit-learn LatentDirichletAllocation and NMF

**classical-method** · by scikit-learn developers · needs about 1 GB of memory (estimate) · runs on cpu, apple · licence: BSD-3-Clause · released 2010-08 · active

- **What it does:** Built-in LDA and non-negative matrix factorisation on TF-IDF matrices inside the standard scikit-learn pipeline.
- **Good at:** Quick baselines and pipelines where you already use scikit-learn.
- **Weak at:** Fewer topic-model variants and diagnostics than specialised tools.
- **What people say:** Most-commented GitHub issues (read this pass): "Make automatic validation for all scikit-learn public functions" (243 comments); "Ensure that functions's docstrings pass numpydoc validation" (217 comments); "Ensure that docstrings pass numpydoc validation" (212 comments).
- **Links:** [Repo](https://github.com/scikit-learn/scikit-learn)
- **Discussion:** [1](https://github.com/scikit-learn/scikit-learn/issues/24862) · [2](https://github.com/scikit-learn/scikit-learn/issues/21350)
- **Popularity:** 68,451 GitHub stars · licence on record: BSD-3-Clause

### stm (Structural Topic Model, R)

**library** · by Margaret Roberts, Brandon Stewart, Dustin Tingley · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2014-02 · active

- **What it does:** R package for topic models that let document metadata such as date or author shift topic prevalence and content, with effect estimation and plots.
- **Good at:** Social-science analysis of how topics vary with covariates.
- **Weak at:** R only; plotting and out-of-sample fitting are common stumbling blocks.
- **What people say:** Heavily discussed issues cover an error in plot.estimateEffect and fitting topics to new data.
- **Links:** [Repo](https://github.com/bstewart/stm)
- **Discussion:** [1](https://github.com/bstewart/stm/issues/16) · [2](https://github.com/bstewart/stm/issues/56) · [3](https://github.com/bstewart/stm/issues/8)
- **Popularity:** 419 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “It implements variational EM algorithms for estimating topic models with covariates in a framework we call the Structural Topic Model (stm).” [source](https://github.com/bstewart/stm)

### tomotopy

**library** · by bab2min · needs about 1 GB of memory (estimate) · runs on cpu, apple · licence: MIT (bundled Eigen under MPL-2.0) · released 2019-05 · maintained

- **What it does:** C++ Gibbs-sampling topic modelling with a Python wrapper offering LDA, labelled and supervised LDA, hierarchical LDA, HDP, correlated, dynamic and pachinko models, accelerated with AVX/SSE.
- **Good at:** Fast per-iteration training and many model variants on a plain CPU.
- **Weak at:** Needs a SIMD-capable CPU for speed; last release was August 2024.
- **What people say:** Most-commented GitHub issues (read this pass): "Calling `infer` causes a crash" (36 comments); "Is term weighting implemented correctly?" (11 comments); "Adding document metadata into the DMR-Model" (9 comments).
- **Links:** [Repo](https://github.com/bab2min/tomotopy)
- **Discussion:** [1](https://github.com/bab2min/tomotopy/issues/62) · [2](https://github.com/bab2min/tomotopy/issues/9)
- **Popularity:** 603 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/bab2min/tomotopy/issues/107) · [2](https://github.com/bab2min/tomotopy/issues/121) · [3](https://github.com/bab2min/tomotopy/issues/40)

### Top2Vec

**library** · by Dimo Angelov · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: BSD-3-Clause · released 2020-03 · maintained

- **What it does:** Jointly embeds documents and words, reduces with UMAP, finds dense clusters with HDBSCAN and takes the nearest word vectors to each cluster centre as topic words; finds the topic count itself and doubles as semantic search.
- **Good at:** No topic count to choose, with topic, document and word vectors in one space.
- **Weak at:** The contextual version is flagged beta; default Doc2Vec embeddings are weaker than modern sentence encoders; last release late 2023.
- **What people say:** Most-commented GitHub issues (read this pass): "Topic Information Gain implementation" (21 comments); "numpy causing various errors" (12 comments); "ImportError: universal-sentence-encoder is not available." (12 comments).
- **Links:** [Repo](https://github.com/ddangelov/Top2Vec)
- **Discussion:** [1](https://github.com/ddangelov/Top2Vec/issues/158) · [2](https://github.com/ddangelov/Top2Vec/issues/125)
- **Popularity:** 3,118 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/ddangelov/Top2Vec/issues/77) · [2](https://github.com/ddangelov/Top2Vec/issues/56)

### TopicGPT

**tool-app** · by Chau Minh Pham et al. (chtmp223) · depends on the LLM you point it at params · needs about 16 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2023-11 · maintained

- **What it does:** Prompt-based pipeline that has an LLM generate topics, refine them and assign each document with a supporting quote; backends include hosted APIs and local vLLM.
- **Good at:** Natural-language topic names with grounded quotes.
- **Weak at:** Runs only as well as the LLM behind it; local use needs a GPU server, and a mid-sized local model has to fit in 16 GB to count.
- **What people say:** A 2025 human-in-the-loop study reports that LLM-based topic modelling gives readable topics but is often over-generic and needs supervision, whereas LDA is effective but less user-friendly.
- **Links:** [Repo](https://github.com/chtmp223/topicGPT) · [Paper](https://huggingface.co/papers/2502.14748)
- **Discussion:** [1](https://huggingface.co/papers/2502.14748)
- **Popularity:** 429 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/chtmp223/topicGPT/issues/13) · [2](https://github.com/chtmp223/topicGPT/issues/12) · [3](https://github.com/chtmp223/topicGPT/issues/11) · [4](https://github.com/chtmp223/topicGPT/issues/17) · [5](https://github.com/chtmp223/topicGPT/issues/6)

### TopMost

**library** · by Xiaobao Wu (BobXWu) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2023-09 · maintained

- **What it does:** Toolkit that puts many neural and classic topic models (ETM, ProdLDA, NMF and hierarchical or dynamic variants) behind one dataset, training and evaluation interface.
- **Good at:** Comparing topic models fairly from one package.
- **Weak at:** Research toolkit; small user base.
- **What people say:** Issues are small: dataset requests, a tutorial problem and a note that argmax over topic proportions gives one topic for every document in one model.
- **Links:** [Repo](https://github.com/BobXWu/TopMost)
- **Discussion:** [1](https://github.com/bobxwu/TopMost/issues/8) · [2](https://github.com/bobxwu/TopMost/issues/11) · [3](https://github.com/bobxwu/TopMost/issues/18)
- **Popularity:** 294 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “TopMost provides complete lifecycles of topic modeling, including datasets, preprocessing, models, training, and evaluations.” [source](https://github.com/BobXWu/TopMost)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It covers the most popular topic modeling scenarios, like basic, dynamic, hierarchical, and cross-lingual topic modeling.” [source](https://github.com/BobXWu/TopMost)
- **Discussions that name it:** [1](https://github.com/bobxwu/TopMost/issues/19) · [2](https://github.com/bobxwu/TopMost/issues/14)

### Turftopic

**library** · by Márton Kardos (x-tabdeveloping) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2023-11 · active

- **What it does:** scikit-learn-style library bundling many embedding-based topic models (S3, KeyNMF, GMM, FASTopic, BERTopic, Top2Vec, ZeroShotTM, CombinedTM) with dynamic, online, seeded and multimodal variants and optional LLM topic naming.
- **Good at:** Comparing several modern topic approaches behind one API.
- **Weak at:** Young project (about 130 stars).
- **What people say:** Most-commented GitHub issues (read this pass): "Feature Request: Allow Setting encoder to None When Using Pre-Computed Emb…" (8 comments); "sklearn wrapper: 'function' object has no attribute 'fit'" (6 comments); "seed_phrase is ignored" (6 comments).
- **Links:** [Repo](https://github.com/x-tabdeveloping/turftopic)
- **Discussion:** [1](https://github.com/x-tabdeveloping/turftopic/issues/45) · [2](https://github.com/x-tabdeveloping/turftopic/issues/1)
- **Popularity:** 128 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/x-tabdeveloping/turftopic/pull/80)

### BTM (Biterm Topic Model)

**library** · by Xiaohui Yan · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2015-01 · stale

- **What it does:** C++ topic model for short texts such as tweets that models word-pair co-occurrence across the whole corpus rather than per-document.
- **Good at:** Topics in very short documents where LDA is sparse.
- **Weak at:** Unmaintained since 2019; users ask for Python bindings.
- **What people say:** Issues ask for a Python extension, clarify the licence and ask about Jupyter use.
- **Links:** [Repo](https://github.com/xiaohuiyan/BTM)
- **Discussion:** [1](https://github.com/xiaohuiyan/BTM/issues/26) · [2](https://github.com/xiaohuiyan/BTM/issues/18) · [3](https://github.com/xiaohuiyan/BTM/issues/20)
- **Popularity:** 406 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Biterm Topic Model (BTM) is a word co-occurrence based topic model that learns topics by modeling word-word co-occurrences patterns (e.g., biterms).” “Unlike LDA models the word occurrences, BTM models the biterm occurrences in a corpus.” [source](https://github.com/xiaohuiyan/BTM)

### CorEx topic model

**library** · by Greg Ver Steeg · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2015-10 · stale

- **What it does:** Total-correlation-explanation topic model that finds maximally informative topics, can be steered with anchor words and builds hierarchies.
- **Good at:** Small-corpus topics with light domain guidance.
- **Weak at:** No updates since 2021; visualisation functions break.
- **What people say:** Issues are about vis_hierarchy errors and scoring new data.
- **Links:** [Repo](https://github.com/gregversteeg/corex_topic)
- **Discussion:** [1](https://github.com/gregversteeg/corex_topic/issues/26) · [2](https://github.com/gregversteeg/corex_topic/issues/24) · [3](https://github.com/gregversteeg/corex_topic/issues/19)
- **Popularity:** 647 GitHub stars · licence on record: Apache-2.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “For speed reasons, this version of the CorEx topic model works only on binary data and produces binary latent factors.” [source](https://github.com/gregversteeg/corex_topic)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=28670667) · [2](https://github.com/gregversteeg/corex_topic/issues/35) · [3](https://github.com/gregversteeg/corex_topic/issues/34)

### Embedded Topic Model (ETM)

**neural-model** · by Adji Dieng, Francisco Ruiz, David Blei · small params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2019-07 · stale

- **What it does:** Topic model that represents words and topics in an embedding space to cope with big vocabularies.
- **Good at:** Interpretable topics with large vocabularies and rare words.
- **Weak at:** Reference code untouched since 2023; superseded in practice by embedding-clustering tools.
- **What people say:** Most-commented GitHub issues (read this pass): "Example Code for Use" (7 comments); "Preprocessing" (7 comments); "Is that true that a lot of repeated topics appear?" (7 comments).
- **Links:** [Repo](https://github.com/adjidieng/ETM) · [Paper](https://huggingface.co/papers/1907.04907)
- **Discussion:** [1](https://github.com/adjidieng/ETM/issues/4) · [2](https://github.com/adjidieng/ETM/issues/1)
- **Popularity:** 559 GitHub stars · licence on record: MIT

### GuidedLDA and lda (Gibbs LDA)

**library** · by community · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MPL-2.0 · released 2014-09 · stale

- **What it does:** Pure Gibbs-sampling LDA and a semi-supervised variant that nudges topics toward seed words.
- **Good at:** Seeded topic discovery without embeddings.
- **Weak at:** Slowing maintenance (last pushes in 2024 and 2025).
- **What people say:** Most-commented GitHub issues (read this pass): "Strange results on log-likelihood calculation" (14 comments); "Implement the `transform` method" (14 comments); "ModuleNotFoundError: No module named 'lda._lda'; 'lda' is not a package" (10 comments).
- **Links:** [Repo](https://github.com/lda-project/lda) · [Home](https://github.com/vi3k6i5/GuidedLDA)
- **Discussion:** [1](https://github.com/lda-project/lda/issues/102) · [2](https://github.com/lda-project/lda/issues/17)
- **Popularity:** 1,317 GitHub stars · licence on record: MPL-2.0
- **Discussions that name it:** [1](https://github.com/lda-project/lda/issues/113) · [2](https://github.com/lda-project/lda/issues/36)

## Where to watch

- github.com/MaartenGr/BERTopic
- github.com/x-tabdeveloping/turftopic
- arXiv cs.CL topic modelling
- r/LanguageTechnology
- r/datascience
- Hugging Face papers search 'topic modeling'
