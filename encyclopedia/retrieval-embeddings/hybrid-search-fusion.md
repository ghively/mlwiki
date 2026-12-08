# Hybrid search fusion

*Family: [Retrieval & embeddings](README.md) · 17 entries · maturity: mature · researched 2026-12-02*

Combine keyword (BM25) ranking and dense or sparse vector ranking into one result list, using rank-based or score-based fusion.

**Uses:** personal and team document search; RAG retrieval where exact terms and meaning both matter; code and log search; product and help-centre search

## State of play

Almost every local search stack now offers keyword plus vector fusion, and reciprocal rank fusion with a constant of about 60 is the usual default because it needs no score calibration. Research on fusion functions argues that a tuned convex combination of normalised scores can beat RRF, and several engines (Weaviate, Qdrant) ship score-based options alongside RRF. Practitioners in the Ask HN local-RAG thread are blunt that BM25 alone often goes a long way, especially for code, and that vector search adds noise without a reranker. The practical pipeline is lexical first (FTS5, BM25, ripgrep), vectors added where words fail, and a small reranker on the fused top few dozen. Open problems are tuning weights without labelled queries and keeping a lexical index and a vector index in sync.

## What's still missing

Nothing learns fusion weights automatically for small local corpora without labelled queries; the choice between RRF and tuned score fusion is still manual and mostly folk wisdom.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [bm25s](#bm25s) | library | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [Convex combination and score-based fusion (relative score, DBSF)](#convex-combination-and-score-based-fusion-relative-score-dbsf) | classical-method | <1 MB | ≤16 GB | cpu, phone, browser | n/a (published method) | active |
| [haiku.rag](#haikurag) | tool-app | 2 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [LanceDB hybrid search](#lancedb-hybrid-search) | library | 0.3 GB | ≤16 GB | cpu, apple, nvidia | Apache-2.0 | active |
| [Lexical-first retrieval (BM25 and trigram or ripgrep before vectors)](#lexical-first-retrieval-bm25-and-trigram-or-ripgrep-before-vectors) | classical-method | <1 MB | ≤16 GB | cpu, phone, browser | n/a (pattern) | active |
| [Meilisearch hybrid search](#meilisearch-hybrid-search) | tool-app | 0.3 GB | ≤16 GB | cpu, apple | MIT (Community Edition); Business Source License or commercial for Enterprise features | active |
| [ParadeDB (pg_search)](#paradedb-pg_search) | tool-app | 1 GB | ≤16 GB | cpu | AGPL-3.0 (community); commercial enterprise edition | active |
| [plpgsql_bm25](#plpgsql_bm25) | library | 0.1 GB | ≤16 GB | cpu | Unlicense | maintained |
| [Qdrant hybrid queries (prefetch, RRF, weighted RRF, DBSF)](#qdrant-hybrid-queries-prefetch-rrf-weighted-rrf-dbsf) | tool-app | 0.5 GB | ≤16 GB | cpu, apple | Apache-2.0 | active |
| [rank_bm25](#rank_bm25) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [ranx](#ranx) | library | 0.1 GB | ≤16 GB | cpu | MIT | maintained |
| [Reciprocal Rank Fusion (RRF)](#reciprocal-rank-fusion-rrf) | classical-method | <1 MB | ≤16 GB | cpu, phone, browser, mcu | n/a (published method) | active |
| [SQLite FTS5](#sqlite-fts5) | library | 10 MB | ≤16 GB | cpu, apple, phone, browser, mcu | public domain | active |
| [SQLite FTS5 plus sqlite-vec RRF recipe](#sqlite-fts5-plus-sqlite-vec-rrf-recipe) | classical-method | 0.1 GB | ≤16 GB | cpu, apple, phone, browser | n/a (blog recipe, sqlite-vec is Apache-2.0 or MIT) | maintained |
| [Tantivy](#tantivy) | library | 0.1 GB | ≤16 GB | cpu, apple | MIT | active |
| [Typesense](#typesense) | tool-app | 0.2 GB | ≤16 GB | cpu, apple | GPL-3.0 (server); Apache-2.0 (client libraries) | active |
| [Weaviate hybrid search](#weaviate-hybrid-search) | tool-app | 1 GB | ≤16 GB | cpu | BSD-3-Clause (check repository licence file) | active |

## Entries

### bm25s

**library** · by Xing Han Lu · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2024-04 · active

- **What it does:** BM25 in pure Python on NumPy (optional Numba) that precomputes per-token scores in sparse matrices, with memory-mapped indexes, several BM25 variants, stemming, a CLI and an MCP server.
- **Good at:** Quick, dependency-light lexical half of a hybrid pipeline with no Java or PyTorch, and disk-friendly large indexes.
- **Weak at:** Index must be rebuilt for changed corpora in a batch style, and tokenisation for non-space languages needs a custom tokenizer.
- **What people say:** Common recommendation in RAG write-ups as the replacement for rank_bm25; HN commenters report BM25 carrying many deployments.
- **Links:** [Repo](https://github.com/xhluca/bm25s)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46616529)
- **Popularity:** 1,834 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Welcome to bm25s, a library that implements BM25 in Python, allowing you to rank documents based on a query.” [source](https://github.com/xhluca/bm25s)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44970646) · [2](https://news.ycombinator.com/item?id=42194312) · [3](https://github.com/xhluca/bm25s/pull/33) · [4](https://github.com/xhluca/bm25s/pull/223) · [5](https://github.com/xhluca/bm25s/issues/5) · [6](https://github.com/xhluca/bm25s/pull/143)

### Convex combination and score-based fusion (relative score, DBSF)

**classical-method** · by Bruch, Gai and Ingber (analysis); Weaviate and Qdrant (products) · needs about <1 MB of memory (estimate) · runs on cpu, phone, browser · licence: n/a (published method) · released 2022 · active

- **What it does:** Normalises keyword and vector scores (min-max, or distribution-based) and takes a weighted sum, with one weight (alpha) between pure keyword and pure vector search.
- **Good at:** Keeps score magnitudes, needs only a small set of labelled queries to tune one parameter, and is largely indifferent to which normaliser you pick.
- **Weak at:** Needs normalisation choices and some labelled data; scores from different models or corpora drift.
- **Research note (no link, unverified):** Weaviate made relative-score fusion its default from v1.24 and requires it for autocut; Qdrant offers distribution-based score fusion beside RRF.
- **Links:** [Paper](https://arxiv.org/abs/2210.11934) · [Home](https://docs.weaviate.io/weaviate/search/hybrid)

### haiku.rag

**tool-app** · by Yiorgis Gozadinos (ggozad) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2024-10 · active

- **What it does:** Agentic RAG tool for local and self-hosted document search with hybrid retrieval and reranking on an embedded LanceDB store, using docling for parsing.
- **Good at:** A ready-made local pipeline: parse, chunk, hybrid search, rerank, with local models via Ollama.
- **Weak at:** Opinionated stack; relies on you supplying embedding and chat models.
- **What people say:** Recommended in the Ask HN thread for convenience, built-in evaluation, and pairing qwen3-embedding with a local gpt-oss model.
- **Links:** [Repo](https://github.com/ggozad/haiku.rag)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46616529)
- **Popularity:** 673 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46629103) · [2](https://news.ycombinator.com/item?id=46084754) · [3](https://news.ycombinator.com/item?id=49447563)

### LanceDB hybrid search

**library** · by LanceDB · needs about 0.3 GB of memory (estimate) · runs on cpu, apple, nvidia · licence: Apache-2.0 · released 2024 · active

- **What it does:** Embedded hybrid queries that merge full-text and vector results with reciprocal rank fusion by default, with a separate reranking page for model-based rerankers.
- **Good at:** Hybrid search with no server, using the same table for both indexes.
- **Weak at:** Docs page names RRF only; other rerankers are on a separate page I did not verify.
- **What people say:** Kiln and haiku.rag are built on LanceDB and expose vector, BM25 and hybrid options.
- **Links:** [Home](https://docs.lancedb.com/search/hybrid-search)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46616529)

### Lexical-first retrieval (BM25 and trigram or ripgrep before vectors)

**classical-method** · by community · needs about <1 MB of memory (estimate) · runs on cpu, phone, browser · licence: n/a (pattern) · released unknown · active

- **What it does:** Run exact or BM25 search first, let an agent or reranker widen it, and add embeddings only where keywords fail.
- **Good at:** Code, logs, identifiers and anything where exact terms matter; snappy, no re-embedding on every edit.
- **Weak at:** Misses paraphrases and cross-language matches that dense retrieval finds.
- **What people say:** Several HN commenters say BM25 plus trigram or ripgrep beats embeddings for code, that embeddings need constant re-indexing, and that vector search adds noise without a reranker; another says static embedding models are a fast middle ground.
- **Discussion:** [1](https://news.ycombinator.com/item?id=46616529)

### Meilisearch hybrid search

**tool-app** · by Meilisearch · needs about 0.3 GB of memory (estimate) · runs on cpu, apple · licence: MIT (Community Edition); Business Source License or commercial for Enterprise features · released 2018-04 · active

- **What it does:** Single-binary search engine that combines typo-tolerant keyword search with semantic search for hybrid ranking.
- **Good at:** Simple self-hosted site and app search with instant results and a hybrid option.
- **Weak at:** Its repository page links vector search to an experimental doc, and enterprise features are not allowed in production without a commercial agreement.
- **What people say:** Commenters call Meilisearch's hybrid search strong out of the box. One says the main gap is high availability, since without clustering it is hard to run serious production workloads. The team says reranking is not built in yet, and one user pointed out a mismatch between the site's RRF description and the team's statement.
- **Links:** [Repo](https://github.com/meilisearch/meilisearch)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43683120) · [2](https://news.ycombinator.com/item?id=38753767) · [3](https://news.ycombinator.com/item?id=43689132)
- **Popularity:** 60,092 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43689963)

### ParadeDB (pg_search)

**tool-app** · by ParadeDB · needs about 1 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 (community); commercial enterprise edition · released 2023-06 · active

- **What it does:** Postgres extension that brings Tantivy-powered BM25 full-text indexes, facets and aggregations, and vector retrieval, to Postgres tables.
- **Good at:** Real BM25 inside Postgres, so hybrid queries combine it with pgvector in SQL.
- **Weak at:** AGPL community edition, and enterprise features need a commercial agreement.
- **What people say:** Vendor staff say ParadeDB's BM25 indexes stay in sync with inserts, updates and deletes on the underlying Postgres table without extra steps, and that indexes can be built concurrently. One commenter asked whether it works alongside TimescaleDB hypertables and a custom Postgres image.
- **Links:** [Repo](https://github.com/paradedb/paradedb)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50520081) · [2](https://news.ycombinator.com/item?id=50521231) · [3](https://news.ycombinator.com/item?id=50520060)
- **Popularity:** 9,585 GitHub stars · licence on record: AGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “ParadeDB upgrades Postgres with a custom index for fast full-text and vector search, BM25 scoring, filters, facets, aggregations, and joins.” “Built as a Postgres extension, it keeps your application data and search engine in one database with standard SQL and ACID transactions.” [source](https://github.com/paradedb/paradedb)

### plpgsql_bm25

**library** · by András Jankovics (jankovicsandras) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Unlicense · released 2024-09 · maintained

- **What it does:** BM25 written in PL/pgSQL (several variants, stopword filters in many languages) plus a bundled function that fuses it with pgvector by RRF.
- **Good at:** Hybrid search on stock Postgres with just SQL files, no extension to compile.
- **Weak at:** Small one-person project with documentation still on its roadmap.
- **What people say:** Shared in the Ask HN thread when someone asked for BM25 plus vector without half a dozen microservices.
- **Links:** [Repo](https://github.com/jankovicsandras/plpgsql_bm25)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46616529)
- **Popularity:** 132 GitHub stars · licence on record: Unlicense
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49446561) · [2](https://news.ycombinator.com/item?id=49371344) · [3](https://news.ycombinator.com/item?id=46629181) · [4](https://news.ycombinator.com/item?id=46288972) · [5](https://news.ycombinator.com/item?id=45804191) · [6](https://news.ycombinator.com/item?id=45654119)

### Qdrant hybrid queries (prefetch, RRF, weighted RRF, DBSF)

**tool-app** · by Qdrant · needs about 0.5 GB of memory (estimate) · runs on cpu, apple · licence: Apache-2.0 · released 2024 · active

- **What it does:** A query API where nested prefetch sub-queries (dense, sparse, BM25 text, multi-vector) feed a final fusion step by RRF, weighted RRF or distribution-based score fusion, or a ColBERT-style rescoring.
- **Good at:** Dense plus sparse plus late-interaction in one server-side query, with weights per sub-query.
- **Weak at:** Prefetch limits must cover the final limit plus offset, and it needs a running Qdrant.
- **What people say:** Users note that Qdrant's Query API covers dense and sparse hybrid retrieval with fusion, and that fastembed handles embedding creation. One commenter argues that dense-plus-sparse hybrid gains are small and do not solve exact-match queries.
- **Links:** [Home](https://qdrant.tech/documentation/concepts/hybrid-queries/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42317210) · [2](https://news.ycombinator.com/item?id=40982038)

### rank_bm25

**library** · by Dorian Brown · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2019-01 · maintained

- **What it does:** Small pure-Python collection of BM25 variants (Okapi, L, Plus) that scores every document per query.
- **Good at:** Easiest BM25 to read and embed in a tutorial or notebook.
- **Weak at:** Scores the whole corpus per query, so it gets slow on large collections; the sparse-matrix libraries are far faster.
- **What people say:** Users like rank_bm25 as a light, quick pure-Python BM25 for prototypes and small corpora. It is slow at scale, with one GitHub report of very slow retrieval over about 20 million Wikipedia documents, and a commenter suggests BM25S as a much faster alternative.
- **Links:** [Repo](https://github.com/dorianbrown/rank_bm25)
- **Discussion:** [1](https://news.ycombinator.com/item?id=31232847) · [2](https://news.ycombinator.com/item?id=44970646) · [3](https://github.com/dorianbrown/rank_bm25/issues/25)
- **Popularity:** 1,422 GitHub stars · licence on record: Apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “The most common use case for these algorithms is, as you might have guessed, to create search engines.” [source](https://github.com/dorianbrown/rank_bm25)
- **Discussions that name it:** [1](https://github.com/dorianbrown/rank_bm25/issues/27) · [2](https://github.com/dorianbrown/rank_bm25/issues/18)

### ranx

**library** · by Elias Bassani · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2020-06 · maintained

- **What it does:** Python library for ranking evaluation, comparison and fusion, with dozens of fusion algorithms (CombSUM, CombMNZ, RRF, Borda, Condorcet and more), normalisation strategies and an automatic fusion-weight optimiser.
- **Good at:** Trying many fusion methods on your own ranked lists and tuning weights against judgments.
- **Weak at:** Offline experimentation tool, not a serving engine, and its last commit is from August 2025.
- **What people say:** One user praises ranx for its broad set of fusion algorithms but asks for a way to plug a custom training function into its fusion-weight optimiser.
- **Links:** [Repo](https://github.com/AmenRa/ranx) · [Home](https://amenra.github.io/ranx/fusion)
- **Discussion:** [1](https://github.com/AmenRa/ranx/issues/32)
- **Popularity:** 709 GitHub stars · licence on record: MIT
- **When not to use it, from the project's page** (picked by a model, not rewritten): “NB: ranx is not suited for evaluating classifiers.” [source](https://github.com/AmenRa/ranx)
- **Discussions that name it:** [1](https://github.com/AmenRa/ranx/pull/72) · [2](https://github.com/AmenRa/ranx/issues/50) · [3](https://github.com/AmenRa/ranx/issues/4) · [4](https://github.com/AmenRa/ranx/issues/74)

### Reciprocal Rank Fusion (RRF)

**classical-method** · by Cormack, Clarke and Buettcher (University of Waterloo) · needs about <1 MB of memory (estimate) · runs on cpu, phone, browser, mcu · licence: n/a (published method) · released 2009 · active

- **What it does:** Scores each document as the sum over result lists of one divided by (k plus its rank), with k conventionally 60, so documents ranked well by several retrievers rise to the top without any score normalisation.
- **Good at:** Zero training, zero calibration, works across lists with incompatible score scales, and a few lines of SQL or Python.
- **Weak at:** Throws away score magnitudes, is sensitive to its parameters, and a tuned score combination can beat it when you have labelled queries.
- **What people say:** The default in the sqlite-vec hybrid recipe, plpgsql_bm25 and LanceDB. A fusion-function study found a convex combination beat RRF in and out of domain, and that RRF is parameter-sensitive.
- **Links:** [Paper](http://cormack.uwaterloo.ca/cormacksigir09-rrf.pdf)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46616529) · [2](https://alexgarcia.xyz/blog/2024/sqlite-vec-hybrid-search/index.html)

### SQLite FTS5

**library** · by SQLite project · needs about 10 MB of memory (estimate) · runs on cpu, apple, phone, browser, mcu · licence: public domain · released 2015 · active

- **What it does:** Full-text search virtual table built into SQLite with a bm25() ranking function, column weights, phrase, prefix and NEAR queries, and unicode, porter-stemming and trigram tokenizers.
- **Good at:** Free, already installed, tiny, and a strong lexical half for hybrid search or for agents that write their own queries.
- **Weak at:** No semantic matching, and its query syntax does not combine cleanly with vector extensions.
- **What people say:** Named repeatedly in the Ask HN local-RAG thread as the first thing to try; one commenter says agents write good SQL against it, and another wires FTS5 plus sqlite-vec plus a local reranking LLM.
- **Links:** [Home](https://www.sqlite.org/fts5.html)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46616529)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50721496) · [2](https://news.ycombinator.com/item?id=50595969)

### SQLite FTS5 plus sqlite-vec RRF recipe

**classical-method** · by Alex Garcia · needs about 0.1 GB of memory (estimate) · runs on cpu, apple, phone, browser · licence: n/a (blog recipe, sqlite-vec is Apache-2.0 or MIT) · released 2024 · maintained

- **What it does:** A single SQL query that runs a vec0 KNN search and an FTS5 search, full-outer-joins them and sums weighted 1/(k+rank) scores, with separate weights for keyword and vector sides.
- **Good at:** Hybrid search in one file with no extra service, with the weights exposed as query parameters.
- **Weak at:** No highlighting for vector hits, FTS5 operators do not combine well with vector search, and metadata filtering in sqlite-vec was missing when it was written.
- **What people say:** Cited as the reference recipe for hybrid search on SQLite and echoed by HN users running vec0 plus FTS5.
- **Links:** [Home](https://alexgarcia.xyz/blog/2024/sqlite-vec-hybrid-search/index.html)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46616529)

### Tantivy

**library** · by Quickwit (open-source community) · needs about 0.1 GB of memory (estimate) · runs on cpu, apple · licence: MIT · released 2016-01 · active

- **What it does:** Lucene-inspired full-text search library in Rust with BM25, phrase and range queries, facets, JSON fields and multithreaded incremental indexing; Python bindings exist as tantivy-py.
- **Good at:** Fast embeddable lexical engine and the base of ParadeDB and Quickwit.
- **Weak at:** A library rather than a server; stemming covers Latin-script languages out of the box, with third-party tokenizers for Chinese, Japanese and Korean.
- **What people say:** Developers building local search over coding-agent transcripts have used Tantivy as their index, and one switched from SQLite to it for a large speed gain. A commenter in another thread notes that Tantivy itself has no vector search, so hybrid setups need a separate system.
- **Links:** [Repo](https://github.com/quickwit-oss/tantivy)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49389642) · [2](https://news.ycombinator.com/item?id=50469132)
- **Popularity:** 16,528 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50421842) · [2](https://news.ycombinator.com/item?id=49411963) · [3](https://news.ycombinator.com/item?id=49767467)

### Typesense

**tool-app** · by Typesense · needs about 0.2 GB of memory (estimate) · runs on cpu, apple · licence: GPL-3.0 (server); Apache-2.0 (client libraries) · released 2017-01 · active

- **What it does:** In-memory fuzzy search engine whose semantic and hybrid search can generate embeddings inside the server using built-in models such as S-BERT and E5.
- **Good at:** Low latency and small footprint (a fresh server uses tens of MB; its own page reports about 165 MB for a million short titles).
- **Weak at:** Everything lives in RAM, and the GPL server licence matters if you embed it in a product.
- **What people say:** Users run Typesense for BM25 keyword retrieval in RAG-style setups, and one prefers it over SQLite text search. Complaints include a team wanting to retire it for ParadeDB but being unable to install it on CloudSQL, and a GitHub issue reporting that clustering ignores the nodes setting.
- **Links:** [Repo](https://github.com/typesense/typesense)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49745354) · [2](https://news.ycombinator.com/item?id=49631594) · [3](https://news.ycombinator.com/item?id=50515257) · [4](https://github.com/typesense/typesense/issues/465)
- **Popularity:** 27,204 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/typesense/typesense/issues/227) · [2](https://github.com/typesense/typesense/issues/228) · [3](https://github.com/typesense/typesense/issues/229)

### Weaviate hybrid search

**tool-app** · by Weaviate · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause (check repository licence file) · released 2016-03 · active

- **What it does:** Server-side hybrid query combining BM25 and vector search with an alpha weight and a choice of ranked fusion or relative-score fusion (default since v1.24).
- **Good at:** Explicit control over fusion type and weighting, with score-based fusion that also supports cutting results by score.
- **Weak at:** A heavier service than an embedded library, and I did not verify its licence text in this pass.
- **What people say:** Users value Weaviate's built-in hybrid search with adjustable keyword-versus-vector weights, since running BM25 and vector search as separate systems is hard to keep in sync. One user reported they could not get the LangChain hybrid retriever to work asynchronously.
- **Links:** [Repo](https://github.com/weaviate/weaviate) · [Home](https://docs.weaviate.io/weaviate/search/hybrid)
- **Discussion:** [1](https://news.ycombinator.com/item?id=35054487) · [2](https://news.ycombinator.com/item?id=36017768) · [3](https://news.ycombinator.com/item?id=37313463)
- **Popularity:** 16,982 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Weaviate is a cloud-native vector database that stores both objects and vectors, enabling semantic search at scale.” “It combines vector similarity search with keyword filtering, retrieval-augmented generation (RAG), and reranking in a single query interface.” “Weaviate supports two approaches to store vectors: automatic vectorization at import using integrated models (OpenAI, Cohere, HuggingFace, and others) or direct import of pre-computed vector embeddings.” [source](https://github.com/weaviate/weaviate)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Common use cases include RAG systems, semantic and image search, recommendation engines, chatbots, and content classification.” [source](https://github.com/weaviate/weaviate)

## Where to watch

- Ask HN local-RAG threads
- r/LocalLLaMA retrieval threads
- github.com/AmenRa/ranx
- Qdrant, Weaviate and LanceDB release notes
- github.com/xhluca/bm25s
