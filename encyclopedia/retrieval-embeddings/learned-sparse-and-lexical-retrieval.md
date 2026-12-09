# Learned sparse and lexical retrieval

*Family: [Retrieval & embeddings](README.md) · 6 entries · maturity: mature · researched 2026-12-02*

Matches queries to documents by weighted keywords: classic BM25 scoring, or neural models (SPLADE-style) that expand text into weighted vocabulary terms stored in an ordinary inverted index.

**Uses:** First-stage search before a reranker; Hybrid search combined with dense vectors; Exact-term lookup for names, IDs and code; Search with no GPU at all

## State of play

BM25 remains the baseline that every dense model is measured against, and fast pure-Python and Rust implementations (bm25s, Tantivy, Lucene via Pyserini) make it trivial to run on a laptop. Learned sparse models keep the inverted-index architecture but add term expansion, and the open options are modest in number: OpenSearch's neural-sparse encoders are Apache-2.0 and include an inference-free document-side variant, while the best-known academic SPLADE-v3 is non-commercial and gated. The sentence-transformers library now has a sparse-encoder class so these models load like any embedder. BGE-M3 also emits sparse lexical weights, which is the easiest way to get hybrid retrieval from one model. Gaps are multilingual learned-sparse models with permissive licences. Evidence in this section comes from Hub model cards and metadata.

## What's still missing

Permissively licensed multilingual learned-sparse models are scarce, and the research did not locate a good small CPU-first learned-sparse model beyond the OpenSearch distilled ones.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [bm25s](#bm25s) | library | ? | ? | cpu, apple | MIT | active |
| [OpenSearch neural-sparse encoders (v2-distill, doc-v3-distill)](#opensearch-neural-sparse-encoders-v2-distill-doc-v3-distill) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Pyserini / Lucene](#pyserini--lucene) | library | ? | ? | cpu | Apache-2.0 | active |
| [SPLADE-v3](#splade-v3) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, amd | CC-BY-NC-SA-4.0 (non-commercial; gated on the Hub) | maintained |
| [SQLite FTS5 / Meilisearch / Typesense (local lexical search engines)](#sqlite-fts5--meilisearch--typesense-local-lexical-search-engines) | tool-app | ? | ? | cpu, apple | SQLite public domain; Meilisearch MIT (community edition); Typesense GPL-3.0 | active |
| [Tantivy / tantivy-py](#tantivy--tantivy-py) | library | ? | ? | cpu, apple | MIT | active |

## Entries

### bm25s

**library** · by xhluca (community) · memory need unknown · runs on cpu, apple · licence: MIT · released 2024 · active

- **What it does:** A pure-Python BM25 implementation using sparse matrices (NumPy/SciPy) that is far faster than the older rank_bm25 package.
- **Good at:** No Java or server needed; index persistence; fast enough for millions of documents on a laptop.
- **Weak at:** Pure scoring only: no analyzers or distributed search; English-centric tokenisation by default.
- **Research note (no link, unverified):** Commonly named as the modern replacement for rank_bm25 in recent RAG tutorials (observed in repo documentation.
- **Links:** [Repo](https://github.com/xhluca/bm25s)
- **Popularity:** 1,834 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Welcome to bm25s, a library that implements BM25 in Python, allowing you to rank documents based on a query.” [source](https://github.com/xhluca/bm25s)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46562823) · [2](https://news.ycombinator.com/item?id=44970646) · [3](https://news.ycombinator.com/item?id=42194312)

### OpenSearch neural-sparse encoders (v2-distill, doc-v3-distill)

**neural-model** · by OpenSearch Project · 67M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-04 · active

- **What it does:** DistilBERT-based learned-sparse encoders; the doc-v3 variants are 'inference-free', meaning queries are tokenised without running a model and only documents pass through the network.
- **Good at:** Cheap query-time latency, plugs into any inverted index, permissive licence.
- **Weak at:** English only; fewer integrations outside OpenSearch/Lucene stacks.
- **Research note (no link, unverified):** v2-distill has about 1.3M downloads on the Hub; the inference-free design is the main reason it is picked.
- **Links:** [Hugging Face](https://huggingface.co/opensearch-project/opensearch-neural-sparse-encoding-v2-distill) · [Paper](https://arxiv.org/abs/2411.04403)
- **Popularity:** 11 Hugging Face likes · 19,887 recent downloads · licence on record: apache-2.0

### Pyserini / Lucene

**library** · by University of Waterloo (Anserini) · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2020 · active

- **What it does:** A Python toolkit wrapping Lucene for BM25 plus dense and sparse retrieval reproducibility baselines.
- **Good at:** Gold-standard reproducible baselines and prebuilt indexes for standard corpora.
- **Weak at:** Needs a Java runtime; research-flavoured packaging.
- **Research note (no link, unverified):** The default tool academic papers cite for BM25 baselines.
- **Links:** [Repo](https://github.com/castorini/pyserini)
- **Popularity:** 2,243 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Pyserini is a Python toolkit for reproducible information retrieval research with sparse and dense representations.” [source](https://github.com/castorini/pyserini)
- **Discussions that name it:** [1](https://github.com/castorini/pyserini/pull/278) · [2](https://github.com/castorini/pyserini/pull/230)

### SPLADE-v3

**neural-model** · by NAVER Labs Europe · 110M (BERT-base) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: CC-BY-NC-SA-4.0 (non-commercial; gated on the Hub) · released 2024-03 · maintained

- **What it does:** The reference learned-sparse retriever that expands queries and documents into weighted vocabulary terms.
- **Good at:** Best-known open learned-sparse research model; strong when paired with dense retrieval.
- **Weak at:** Non-commercial licence and an access gate; English only.
- **Research note (no link, unverified):** About 2.9M monthly downloads even with the licence gate, so research and internal use is substantial.
- **Links:** [Hugging Face](https://huggingface.co/naver/splade-v3) · [Paper](https://arxiv.org/abs/2403.06789)
- **Popularity:** 122 Hugging Face likes · 80,881 recent downloads · licence on record: cc-by-nc-sa-4.0

### SQLite FTS5 / Meilisearch / Typesense (local lexical search engines)

**tool-app** · by community / vendors · memory need unknown · runs on cpu, apple · licence: SQLite public domain; Meilisearch MIT (community edition); Typesense GPL-3.0 · released 2015 · active

- **What it does:** Embedded and self-hosted keyword search with typo tolerance and BM25-style ranking, no ML model required.
- **Good at:** Zero-ML search with a few MB of RAM; combines well with a vector index for hybrid search.
- **Weak at:** Lexical only; no semantic matching without adding an embedder.
- **Research note (no link, unverified):** Frequently paired with embeddings in self-hosted RAG guides; licence differs by engine so check which edition you deploy.
- **Links:** [Repo](https://www.sqlite.org/fts5.html)

### Tantivy / tantivy-py

**library** · by Quickwit (community) · memory need unknown · runs on cpu, apple · licence: MIT · released 2017 · active

- **What it does:** A Rust full-text search library with BM25 scoring, similar in spirit to Lucene, with Python bindings.
- **Good at:** Very fast and memory-light single-binary search; embeds in apps.
- **Weak at:** Lower-level than Elasticsearch-style servers.
- **Research note (no link, unverified):** Used as the engine under several local search tools.
- **Links:** [Repo](https://github.com/quickwit-oss/tantivy)
- **Popularity:** 16,528 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/quickwit-oss/tantivy/pull/1513) · [2](https://github.com/quickwit-oss/tantivy/pull/2198) · [3](https://github.com/quickwit-oss/tantivy/pull/2711)

## Where to watch

- castorini (Pyserini/Anserini)
- naver and opensearch-project on Hugging Face
- sentence-transformers sparse-encoder docs
- r/Rag and r/elasticsearch threads on hybrid search
