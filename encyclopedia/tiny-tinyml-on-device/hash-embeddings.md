# Hash embeddings

*Family: [Tiny, TinyML & on-device](README.md) · 17 entries · maturity: early · researched 2026-12-02*

Replace the big token-embedding table in a text model with hashed or projected lookups (or drop the transformer for static vectors) so embedding and classification models shrink from tens of MB to under a few MB.

**Uses:** on-device semantic search and RAG; tiny text classifiers and routers; browser and microcontroller-class retrieval; fuzzy deduplication and clustering; late-interaction reranking at very low memory

## State of play

There are two meanings in play. The strict one is hashed token embeddings: NeuML's BERT Hash models (late 2025) project BERT's 30,522-token vocabulary through a handful of hash-like projections (inspired by Google's MUVERA), cutting a 768-wide embedding table from about 94 MB to well under 1 MB and giving 0.24M, 0.45M and 0.97M parameter encoders that serve as embeddings, ColBERT late-interaction models and even starter models for classifiers (prompt-injection fine-tunes exist). The older and much more used meaning is cheap static or hashed representations: fastText's hashed n-grams, scikit-learn's HashingVectorizer, spaCy's hash embeddings, Vowpal Wabbit's hashing trick, and distilled static embeddings such as MinishLab's Model2Vec/potion and Sentence-Transformers' static models, which skip the transformer entirely and run hundreds of times faster on CPU at a modest quality cost. In practice people reach for Model2Vec when they want quality per MB, and for BERT Hash when they need a real transformer in under a megabyte; the latter is still niche, with very low adoption (hundreds of downloads) and a single main maintainer.

## What's still missing

No hash-embedding model with retrieval quality comparable to even a 22M MiniLM, no multilingual BERT Hash, and no broad independent evaluation of the sub-1M encoders.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [all-MiniLM-L6-v2 (dense baseline)](#all-minilm-l6-v2-dense-baseline) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, apple, browser, phone | Apache-2.0 | maintained |
| [BERT Hash Femto / Pico / Nano](#bert-hash-femto--pico--nano) | neural-model | 4 MB | ≤16 GB | cpu, phone, browser, mcu | Apache-2.0 | active |
| [bert-hash embeddings (femto / pico / nano, incl. LiteRT)](#bert-hash-embeddings-femto--pico--nano-incl-litert) | neural-model | 4 MB | ≤16 GB | cpu, phone, browser, npu | Apache-2.0 | active |
| [BioMedBERT Hash Nano (embeddings, ColBERT)](#biomedbert-hash-nano-embeddings-colbert) | neural-model | 4 MB | ≤16 GB | cpu, phone | Apache-2.0 | active |
| [ColBERT MUVERA (femto / pico / nano / micro / small)](#colbert-muvera-femto--pico--nano--micro--small) | neural-model | 10 MB | ≤16 GB | cpu, phone | Apache-2.0 | active |
| [Community bert-hash fine-tunes (Turkish ColBERT, Arabic, STS, prompt-injection)](#community-bert-hash-fine-tunes-turkish-colbert-arabic-sts-prompt-injection) | neural-model | 4 MB | ≤16 GB | cpu, phone | MIT or Apache-2.0 (varies) | active |
| [EmbeddingGemma 300M](#embeddinggemma-300m) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple, phone, browser | Gemma Terms of Use (custom; gated) | active |
| [GloVe 6B quantized (NeuML)](#glove-6b-quantized-neuml) | neural-model | 0.1 GB | ≤16 GB | cpu, phone | PDDL (data licence on the card) | maintained |
| [Model2Vec / potion / blink static embeddings](#model2vec--potion--blink-static-embeddings) | neural-model | 30 MB | ≤16 GB | cpu, phone, browser | MIT | active |
| [scikit-learn HashingVectorizer / feature hashing](#scikit-learn-hashingvectorizer--feature-hashing) | classical-method | 10 MB | ≤16 GB | cpu | BSD-3-Clause | active |
| [Sentence-Transformers static embedding models](#sentence-transformers-static-embedding-models) | neural-model | 0.2 GB | ≤16 GB | cpu, browser | Apache-2.0 (set in the model metadata) | maintained |
| [spaCy HashEmbed / MultiHashEmbed (Bloom embeddings)](#spacy-hashembed--multihashembed-bloom-embeddings) | library | 50 MB | ≤16 GB | cpu | MIT | active |
| [txtai](#txtai) | library | ? | ? | cpu, nvidia, apple | Apache-2.0 | active |
| [Vowpal Wabbit hashing and MinHash / SimHash / LSH (datasketch)](#vowpal-wabbit-hashing-and-minhash--simhash--lsh-datasketch) | classical-method | 10 MB | ≤16 GB | cpu | BSD-3-Clause (VW); MIT (datasketch) | active |
| [WordLlama](#wordllama) | library | 50 MB | ≤16 GB | cpu | MIT | maintained |
| [EELBERT (dynamic embeddings)](#eelbert-dynamic-embeddings) | neural-model | ? | ? | phone | not released | stale |
| [fastText hashed n-gram embeddings](#fasttext-hashed-n-gram-embeddings) | library | 0.1 GB | ≤16 GB | cpu, phone | MIT (code); CC-BY-SA / CC-BY-NC for different pretrained vectors and the language-ID model | stale |

## Entries

### all-MiniLM-L6-v2 (dense baseline)

**neural-model** · by sentence-transformers · 22.7M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, apple, browser, phone · licence: Apache-2.0 · released 2021 · maintained

- **What it does:** The de-facto small dense sentence embedding model; not a hash embedding but the reference point every hash or static model is compared with. ONNX and OpenVINO builds exist.
- **Good at:** Universal default for small local semantic search.
- **Weak at:** English-only, 256-token cap, old; beaten by newer small embedders.
- **What people say:** Commenters like that all-MiniLM-L6-v2 is small enough to ship client-side and still works for intent-style classification. One advised against it for new embedding datasets, citing its older design and short 512-token context.
- **Links:** [Hugging Face](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2)
- **Family** (as declared on Hugging Face): quantized from [nreimers/MiniLM-L6-H384-uncased](https://huggingface.co/nreimers/MiniLM-L6-H384-uncased); others here built on it: [Xenova all-MiniLM-L6-v2 (ONNX)](../ecosystems-hubs-catalogs/browser-runtimes-webllm-transformers-js-litert-lm.md#xenova-all-minilm-l6-v2-onnx)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49886037)
- **Popularity:** 5,856 Hugging Face likes · 156,551,592 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Our model is intended to be used as a sentence and short paragraph encoder.” “The sentence vector may be used for information retrieval, clustering or sentence similarity tasks.” [source](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49833068) · [2](https://news.ycombinator.com/item?id=49739903)

### BERT Hash Femto / Pico / Nano

**neural-model** · by NeuML · 0.24M (femto), 0.45M (pico), 0.97M (nano) params · needs about 4 MB of memory (estimate) · runs on cpu, phone, browser, mcu · licence: Apache-2.0 · released 2025-10 · active

- **What it does:** Compact BERT encoders pretrained like BERT but with a hashed embedding layer: the full vocabulary is projected through a small number of hash-like projections and re-encoded to the hidden size, so token embeddings cost well under a megabyte instead of tens. Custom architecture needs trust_remote_code.
- **Good at:** By far the smallest real transformer encoders available; good starting points for fine-tuning classifiers and embeddings where size is the constraint.
- **Weak at:** On the maker's own GLUE comparison they trail the 4.4M bert-tiny baseline on sentence-pair tasks while being several times smaller; need task fine-tuning; custom code.
- **Research note (no link, unverified):** Barely discussed outside the NeuML community; fine-tunes appear for prompt-injection detection and Turkish/Arabic text, but the Hub shows only hundreds of downloads.
- **Links:** [Hugging Face](https://huggingface.co/NeuML/bert-hash-nano) · [Paper](https://arxiv.org/abs/2405.19504)
- **Family** (as declared on Hugging Face): others here built on it: [bert-hash embeddings (femto / pico / nano, incl. LiteRT)](../tiny-tinyml-on-device/hash-embeddings.md#bert-hash-embeddings-femto--pico--nano-incl-litert), [Community bert-hash fine-tunes (Turkish ColBERT, Arabic, STS, prompt-injection)](../tiny-tinyml-on-device/hash-embeddings.md#community-bert-hash-fine-tunes-turkish-colbert-arabic-sts-prompt-injection)
- **Popularity:** 21 Hugging Face likes · 273 recent downloads · licence on record: apache-2.0

### bert-hash embeddings (femto / pico / nano, incl. LiteRT)

**neural-model** · by NeuML · 0.24M to 0.97M params · needs about 4 MB of memory (estimate) · runs on cpu, phone, browser, npu · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** Sentence-embedding versions of BERT Hash trained for semantic similarity and search, usable with txtai and sentence-transformers, with a fp16 LiteRT (.tflite) export for phones and edge accelerators.
- **Good at:** On-device semantic search where even a 20 MB model is too big; the LiteRT build is the most downloaded part of the family.
- **Weak at:** Retrieval quality is well below normal small embedding models; for most uses Model2Vec or a 22M MiniLM is stronger.
- **What people say:** A HN commenter called BERT Hash an interesting project for tiny vector embedding models.
- **Links:** [Hugging Face](https://huggingface.co/NeuML/bert-hash-nano-embeddings) · [Home](https://huggingface.co/NeuML/bert-hash-nano-embeddings-litert)
- **Family** (as declared on Hugging Face): fine-tuned from [BERT Hash Femto / Pico / Nano](../tiny-tinyml-on-device/hash-embeddings.md#bert-hash-femto--pico--nano)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48813151)
- **Popularity:** 4 Hugging Face likes · 117 recent downloads · licence on record: apache-2.0

### BioMedBERT Hash Nano (embeddings, ColBERT)

**neural-model** · by NeuML · ~1M params · needs about 4 MB of memory (estimate) · runs on cpu, phone · licence: Apache-2.0 · released 2025-12 · active

- **What it does:** Biomedical-domain versions of the hash-nano encoder with embeddings, ColBERT and LiteRT variants.
- **Good at:** Domain-specific tiny retrieval for biomedical text.
- **Weak at:** Domain-narrow; very small user base.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/NeuML/biomedbert-hash-nano-embeddings)
- **Family** (as declared on Hugging Face): fine-tuned from [NeuML/biomedbert-hash-nano](https://huggingface.co/NeuML/biomedbert-hash-nano)
- **Popularity:** 4 Hugging Face likes · 1,360 recent downloads · licence on record: apache-2.0

### ColBERT MUVERA (femto / pico / nano / micro / small)

**neural-model** · by NeuML · sub-1M (femto, pico, nano) up to a few tens of M (small) params · needs about 10 MB of memory (estimate) · runs on cpu, phone · licence: Apache-2.0 · released 2025-09 · active

- **What it does:** PyLate late-interaction (ColBERT) models fine-tuned from BERT Hash on MS MARCO with un-normalised scores so they work with MUVERA fixed-dimensional encoding; used through txtai both as a retriever and as a reranker.
- **Good at:** A reranker or retriever that runs on-device; the tiniest members need almost no memory.
- **Weak at:** Late-interaction indexes are larger than single-vector ones; quality at the smallest sizes is limited.
- **What people say:** A commenter noted that per-token multi-vector retrieval can greatly increase storage, and that MUVERA's fixed-dimensional encoding addresses this. Weaviate has added MUVERA.
- **Links:** [Hugging Face](https://huggingface.co/NeuML/colbert-muvera-pico)
- **Family** (as declared on Hugging Face): fine-tuned from [NeuML/bert-hash-pico](https://huggingface.co/NeuML/bert-hash-pico)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44387617)
- **Popularity:** 1 Hugging Face likes · 73 recent downloads · licence on record: apache-2.0

### Community bert-hash fine-tunes (Turkish ColBERT, Arabic, STS, prompt-injection)

**neural-model** · by community (newmindai, Waqf-AI, dleemiller, mrm8488) · 0.24M to 1M params · needs about 4 MB of memory (estimate) · runs on cpu, phone · licence: MIT or Apache-2.0 (varies) · released 2025-10 · active

- **What it does:** Third-party fine-tunes built on NeuML's hash encoders: Turkish ColBERT-hash models, an Arabic BERT-hash, STS cross-encoders and femto/pico/nano prompt-injection classifiers.
- **Good at:** Shows the hash encoders are fine-tunable for several languages and tasks.
- **Weak at:** Single-author experiments with little documentation.
- **Research note (no link, unverified):** Evidence of early community uptake rather than of proven quality.
- **Links:** [Hugging Face](https://huggingface.co/mrm8488/bert-hash-nano-ft-prompt-injection)
- **Family** (as declared on Hugging Face): fine-tuned from [BERT Hash Femto / Pico / Nano](../tiny-tinyml-on-device/hash-embeddings.md#bert-hash-femto--pico--nano)
- **Popularity:** 56 recent downloads · licence on record: mit

### EmbeddingGemma 300M

**neural-model** · by Google · 303M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, browser · licence: Gemma Terms of Use (custom; gated) · released 2025-09 · active

- **What it does:** Google's small multilingual embedding model with Matryoshka output sizes, designed to run on-device.
- **Good at:** Multilingual on-device retrieval in a few hundred MB.
- **Weak at:** Gated custom licence.
- **What people say:** Users have built on EmbeddingGemma 300M for on-device work, such as an INT8 ONNX classifier on CPU inside a security tool. Community GGUF quants were published for it, and one commenter noted its download is larger than all-MiniLM's.
- **Links:** [Hugging Face](https://huggingface.co/google/embeddinggemma-300m) · [Paper](https://arxiv.org/abs/2509.20354)
- **Family** (as declared on Hugging Face): others here built on it: [Sony Interactive grooming-risk-classifier](../agents-safety/child-safety-grooming-and-personal-information-detection-roblox-pii-cl.md#sony-interactive-grooming-risk-classifier)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46337446) · [2](https://news.ycombinator.com/item?id=45129498) · [3](https://news.ycombinator.com/item?id=46082499)
- **Popularity:** 2,110 Hugging Face likes · 854,433 recent downloads · licence on record: gemma
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45143161)

### GloVe 6B quantized (NeuML)

**neural-model** · by NeuML (from Stanford GloVe) · 400k words x 50-300 dims (quantized) params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone · licence: PDDL (data licence on the card) · released 2025-01 · maintained

- **What it does:** Quantised classic word vectors packaged for txtai and sentence-transformers as a lightweight static embedding.
- **Good at:** Tiny general-English static vectors.
- **Weak at:** Word-level only, English only, dated vocabulary.
- **Research note (no link, unverified):** A modest download count (tens of thousands); used as a baseline.
- **Links:** [Hugging Face](https://huggingface.co/NeuML/glove-6B-quantized)
- **Family** (as declared on Hugging Face): fine-tuned from [NeuML/glove-6B](https://huggingface.co/NeuML/glove-6B)
- **Popularity:** 3 Hugging Face likes · 57,453 recent downloads · licence on record: pddl

### Model2Vec / potion / blink static embeddings

**neural-model** · by MinishLab · 2M, 4M, 8M, 32M; potion-multilingual 128M; blink-8M params · needs about 30 MB of memory (estimate) · runs on cpu, phone, browser · licence: MIT · released 2024-10 · active

- **What it does:** Distils a sentence transformer into a static token-embedding lookup table: no attention at inference, so embedding is a table lookup plus an average. The potion-base 2M/4M/8M/32M, potion-multilingual-128M, code and retrieval models and the November 2026 blink-8M all use it.
- **Good at:** Embedding on CPUs at very high speed and tiny size (potion-base-8M has over a million downloads); a standard choice for light RAG and for classifier heads.
- **Weak at:** Cannot disambiguate word senses from context; a clear quality gap against full transformers.
- **What people say:** HN commenters ask how it compares with BM25 and see it as a first-stage retriever for on-device RAG with a bigger reranker; the semble code-search tool built on it drew a large HN thread.
- **Links:** [Hugging Face](https://huggingface.co/minishlab/potion-base-8M) · [Repo](https://github.com/MinishLab/model2vec)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42164071) · [2](https://news.ycombinator.com/item?id=48169874)
- **Popularity:** 2,300 GitHub stars · 87 Hugging Face likes · 1,154,026 recent downloads · licence on record: mit

### scikit-learn HashingVectorizer / feature hashing

**classical-method** · by scikit-learn · n/a (fixed-width sparse vector) params · needs about 10 MB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released unknown · active

- **What it does:** The hashing trick: turn words or n-grams into column indexes with a hash function so text becomes a fixed-width sparse vector with no vocabulary to store.
- **Good at:** Stateless, streaming-friendly features for linear classifiers; no vocabulary to ship to a device.
- **Weak at:** Collisions blur features and there is no semantic similarity.
- **What people say:** A long-standing recommended pattern for large text-classification jobs; an HN piece on feature hashing walks through its sparse-matrix use.
- **Links:** [Home](https://scikit-learn.org/stable/modules/generated/sklearn.feature_extraction.text.HashingVectorizer.html)
- **Discussion:** [1](https://news.ycombinator.com/item?id=10920045)

### Sentence-Transformers static embedding models

**neural-model** · by Hugging Face (Tom Aarsen) · tens of M (lookup table) params · needs about 0.2 GB of memory (estimate) · runs on cpu, browser · licence: Apache-2.0 (set in the model metadata) · released 2024-10 · maintained

- **What it does:** static-retrieval-mrl-en-v1 and static-similarity-mrl-multilingual-v1: embedding models that map tokens to learned vectors and average them, trained with contrastive and Matryoshka losses so embeddings can be truncated.
- **Good at:** Per the blog post, one to two orders of magnitude faster than normal encoders on CPU with a modest quality loss.
- **Weak at:** Fixed per-token vectors, so no context; the multilingual one is for similarity, not retrieval.
- **Research note (no link, unverified):** Praised in the original blog for speed; the post itself notes long-document behaviour is unclear.
- **Links:** [Hugging Face](https://huggingface.co/sentence-transformers/static-retrieval-mrl-en-v1) · [Home](https://huggingface.co/blog/static-embeddings)
- **Popularity:** 62 Hugging Face likes · licence on record: apache-2.0

### spaCy HashEmbed / MultiHashEmbed (Bloom embeddings)

**library** · by Explosion · needs about 50 MB of memory (estimate) · runs on cpu · licence: MIT · released 2015-02 · active

- **What it does:** spaCy's small pipelines hash several lexical attributes (norm, prefix, suffix, shape) into compact embedding tables so a tagger or NER model stays only a few MB.
- **Good at:** The production-proven hash-embedding recipe behind spaCy's CPU pipelines.
- **Weak at:** No pretrained transformer-level semantics; not a standalone embedding product.
- **Research note (no link, unverified):** Widely used but rarely discussed as a distinct choice.
- **Links:** [Home](https://spacy.io/api/architectures)

### txtai

**library** · by NeuML · memory need unknown · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2020-08 · active

- **What it does:** The embeddings-database and RAG framework that NeuML's hash and ColBERT models are built for; version 9 added late-interaction models.
- **Good at:** One library for indexing, search and reranking with tiny models.
- **Weak at:** Smaller community than LangChain or LlamaIndex.
- **What people say:** Recommended by its maintainer in HN threads on text classification; steady but modest adoption.
- **Links:** [Home](https://huggingface.co/NeuML/colbert-muvera-pico)
- **Discussion:** [1](https://news.ycombinator.com/item?id=35503456)
- **Popularity:** 1 Hugging Face likes · 73 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49275777) · [2](https://news.ycombinator.com/item?id=48816301) · [3](https://news.ycombinator.com/item?id=48722985)

### Vowpal Wabbit hashing and MinHash / SimHash / LSH (datasketch)

**classical-method** · by Microsoft Research (VW); community (datasketch) · needs about 10 MB of memory (estimate) · runs on cpu · licence: BSD-3-Clause (VW); MIT (datasketch) · released unknown · active

- **What it does:** Hash-based classical tools: Vowpal Wabbit hashes features straight into model weights for online learning; MinHash, SimHash and locality-sensitive hashing build compact set signatures for near-duplicate detection and approximate nearest neighbours.
- **Good at:** Fuzzy dedup of huge text collections and online learning in tiny memory.
- **Weak at:** Surface similarity only, not meaning.
- **Research note (no link, unverified):** Standard fare in data-pipeline work.
- **Links:** [Home](https://vowpalwabbit.org/)

### WordLlama

**library** · by community (dleemiller) · n/a (compressed LLM token embeddings; sub-20M) params · needs about 50 MB of memory (estimate) · runs on cpu · licence: MIT · released 2024-09 · maintained

- **What it does:** A toolkit that reuses the token-embedding matrices of large LLMs, compressed and trained, for fuzzy deduplication, similarity, ranking, clustering and semantic text splitting on CPU; added Model2Vec support in January 2025.
- **Good at:** Very small and fast, with a handy API for dedup and ranking.
- **Weak at:** Older and less accurate than MiniLM-class models; a Show HN commenter called it technically dated.
- **What people say:** The 370-point Show HN thread liked the tiny size and game and tool uses, and asked for other languages and for similarity-type toggles.
- **Links:** [Repo](https://github.com/dleemiller/WordLlama)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41544969)
- **Popularity:** 1,449 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “WordLlama is a utility for natural language processing (NLP) that recycles components from large language models (LLMs) to create efficient and compact word representations, similar to GloVe, Word2Vec, or FastText.” [source](https://github.com/dleemiller/WordLlama)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Because of its fast and portable size, WordLlama serves as a versatile tool for exploratory analysis and utility applications, such as LLM output evaluators or preparatory tasks in multi-hop or agentic workflows.” [source](https://github.com/dleemiller/WordLlama)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50507787) · [2](https://news.ycombinator.com/item?id=42327318)

### EELBERT (dynamic embeddings)

**neural-model** · by Apple research · research (up to 15x smaller embedding layer) params · memory need unknown · runs on phone · licence: not released · released 2023-10 · stale

- **What it does:** A paper that computes token embeddings on the fly from hash functions instead of storing a table, yielding BERT models with no embedding layer to ship.
- **Good at:** The original argument for hash-style embeddings in on-device BERT.
- **Weak at:** No public weights found; remains a paper.
- **What people say:** Posted to HN in 2023; cited by later hash-embedding work.
- **Links:** [Paper](https://arxiv.org/abs/2310.20144)
- **Discussion:** [1](https://news.ycombinator.com/item?id=38767863)

### fastText hashed n-gram embeddings

**library** · by Meta (archived) · n/a (hash buckets over character n-grams) params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone · licence: MIT (code); CC-BY-SA / CC-BY-NC for different pretrained vectors and the language-ID model · released 2016-08 · stale

- **What it does:** Learns word vectors by hashing character n-grams into a fixed set of buckets, so out-of-vocabulary words and misspellings still get a vector; pretrained vectors in 157 languages and a language-ID model exist.
- **Good at:** The classic memory-capped embedding, still the engine behind language identification and many production classifiers.
- **Weak at:** Archived since March 2024; no context sensitivity.
- **What people say:** The 2016 HN thread asked what it replaces and asked for pretrained models and bindings; it is now background infrastructure.
- **Links:** [Hugging Face](https://huggingface.co/facebook/fasttext-language-identification) · [Repo](https://github.com/facebookresearch/fastText)
- **Discussion:** [1](https://news.ycombinator.com/item?id=12226988)
- **Popularity:** 26,494 GitHub stars · 288 Hugging Face likes · 334,243 recent downloads · licence on record: cc-by-nc-4.0

## Where to watch

- NeuML on Hugging Face and txtai releases
- MinishLab (Model2Vec) and sentence-transformers blog
- answerdotai and lightonai (PyLate, ColBERT)
- arXiv: hash embeddings, MUVERA, static embeddings
