# Classic keyword search ranking (BM25)

*Family: [Time series, tabular & classic ML](README.md) · 36 entries · maturity: mature · researched 2026-12-02*

Rank documents against a keyword query by term frequency, rarity and document length (BM25), with no neural network needed.

**Uses:** site and app search; first-stage retrieval before a reranker or LLM; log, wiki and notes search; hybrid search alongside embeddings; in-browser offline search; research baselines for retrieval

## State of play

BM25 is the default or a built-in option in nearly every serious search engine: Lucene and the servers built on it, Tantivy, Xapian, SQLite FTS5, DuckDB and a growing list of Postgres extensions. In Python the scene shifted from the slow rank_bm25 to sparse-matrix libraries such as BM25S, which also load and save indexes through the Hugging Face hub. The current practice is hybrid retrieval: BM25 for exact terms and names plus an embedding model for meaning, and learned sparse models such as SPLADE sit between them but carry non-commercial licences. Licensing is the real trap here: Elasticsearch is AGPL/SSPL/Elastic-licensed, ParadeDB and VectorChord-bm25 are AGPL, Meilisearch mixes MIT with a business-source enterprise tier, while Lucene, OpenSearch, Tantivy and SQLite are permissive. Everything in this category runs on a CPU in well under 16 GB for normal corpora. Also worth knowing: pg_textsearch (Timescale) brings BM25 to Postgres under the permissive PostgreSQL licence, unlike the AGPL ParadeDB and VectorChord options, and ZincSearch is now archived.

## What's still missing

No open learned-sparse model with a permissive licence was found among the popular checkpoints.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Apache Lucene](#apache-lucene) | library | 0.5 GB | ≤16 GB | cpu, apple, nvidia, amd | Apache-2.0 | active |
| [Apache Solr](#apache-solr) | tool-app | 2 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Bleve](#bleve) | library | 0.5 GB | ≤16 GB | cpu, apple | Apache-2.0 | active |
| [bm25 (Rust crate)](#bm25-rust-crate) | library | 0.1 GB | ≤16 GB | cpu, browser | MIT | active |
| [BM25S](#bm25s) | library | 0.5 GB | ≤16 GB | cpu, apple, nvidia, amd | MIT | active |
| [DuckDB full-text search extension](#duckdb-full-text-search-extension) | library | 0.2 GB | ≤16 GB | cpu, apple, browser | MIT | active |
| [Elasticsearch](#elasticsearch) | tool-app | 4 GB | ≤16 GB | cpu | triple licence: AGPL-3.0, SSPL-1.0 or Elastic License 2.0 | active |
| [FlexSearch](#flexsearch) | library | 0.1 GB | ≤16 GB | browser, cpu | Apache-2.0 | maintained |
| [Infinity](#infinity) | tool-app | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [LanceDB (full-text search)](#lancedb-full-text-search) | library | 1 GB | ≤16 GB | cpu, apple, nvidia | Apache-2.0 | active |
| [Manticore Search](#manticore-search) | tool-app | 0.1 GB | ≤16 GB | cpu | GPL-3.0-or-later | active |
| [Meilisearch](#meilisearch) | tool-app | 0.5 GB | ≤16 GB | cpu, apple | MIT (community edition) plus Business Source License for enterprise features | active |
| [MiniSearch](#minisearch) | library | 50 MB | ≤16 GB | browser, cpu, phone | MIT | maintained |
| [OpenSearch](#opensearch) | tool-app | 4 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Orama](#orama) | library | 50 MB | ≤16 GB | browser, cpu, phone | Apache-2.0 | active |
| [Pagefind](#pagefind) | library | 0.1 GB | ≤16 GB | browser, cpu | MIT | active |
| [ParadeDB pg_search](#paradedb-pg_search) | library | 1 GB | ≤16 GB | cpu | AGPL-3.0 (community); separate commercial enterprise licence | active |
| [pg_textsearch](#pg_textsearch) | library | 1 GB | ≤16 GB | cpu | PostgreSQL licence | active |
| [PISA](#pisa) | library | 2 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Pyserini / Anserini](#pyserini--anserini) | library | 2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [PyTerrier / Terrier](#pyterrier--terrier) | library | 2 GB | ≤16 GB | cpu, nvidia | MPL-2.0 (PyTerrier); MPL-1.1 (Terrier core) | active |
| [Quickwit](#quickwit) | tool-app | 1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [rank_bm25](#rank_bm25) | library | 0.2 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [retriv](#retriv) | library | 0.3 GB | ≤16 GB | cpu | MIT | maintained |
| [SeekStorm](#seekstorm) | library | 0.3 GB | ≤16 GB | cpu, apple | Apache-2.0 | active |
| [SPLADE (learned sparse retrieval)](#splade-learned-sparse-retrieval) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | CC BY-NC-SA 4.0 (non-commercial); splade-v3 is also gated | maintained |
| [SQLite FTS5](#sqlite-fts5) | library | 50 MB | ≤16 GB | cpu, apple, phone, browser, mcu | public domain | active |
| [Tantivy (and tantivy-py)](#tantivy-and-tantivy-py) | library | 0.2 GB | ≤16 GB | cpu, apple, phone | MIT | active |
| [txtai (keyword and hybrid indexes)](#txtai-keyword-and-hybrid-indexes) | library | 1 GB | ≤16 GB | cpu, apple, nvidia | Apache-2.0 | active |
| [Typesense](#typesense) | tool-app | 0.5 GB | ≤16 GB | cpu, apple | GPL-3.0 (community); managed cloud is paid | active |
| [VectorChord-bm25](#vectorchord-bm25) | library | 1 GB | ≤16 GB | cpu | AGPL-3.0 or Elastic License 2.0 (your choice) | maintained |
| [Xapian](#xapian) | library | 0.2 GB | ≤16 GB | cpu | GPL-2.0-or-later | active |
| [Zoekt](#zoekt) | library | 1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Lunr.js](#lunrjs) | library | 20 MB | ≤16 GB | browser, cpu | MIT | stale |
| [Whoosh](#whoosh) | library | 0.1 GB | ≤16 GB | cpu | BSD-2-Clause | superseded |
| [ZincSearch](#zincsearch) | tool-app | 0.3 GB | ≤16 GB | cpu, apple | Apache-2.0 | stale |

## Entries

### Apache Lucene

**library** · by Apache Software Foundation · needs about 0.5 GB of memory (estimate) · runs on cpu, apple, nvidia, amd · licence: Apache-2.0 · released unknown · active

- **What it does:** The reference Java full-text search library; most search servers build on it and its BM25 scoring is the common baseline.
- **Good at:** Mature analysers, language support, filters, faceting and a huge ecosystem.
- **Weak at:** JVM-only; embedding it takes real engineering; building currently needs a very recent JDK.
- **What people say:** It is the foundation under OpenSearch, Pyserini/Anserini and others listed here. Most-commented GitHub issues: "Change IndexSearcher multisegment searches to search each individual segme…" (319 comments); "Further steps towards flexible indexing \[LUCENE-1458\]" (256 comments); "Per thread DocumentsWriters that write their own private segments \[LUCENE-…" (241 comments).
- **Links:** [Repo](https://github.com/apache/lucene)
- **Discussion:** [1](https://github.com/apache/lucene/issues/2557) · [2](https://github.com/apache/lucene/issues/2532)
- **Popularity:** 3,620 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9832495) · [2](https://news.ycombinator.com/item?id=9071637)

### Apache Solr

**tool-app** · by Apache Software Foundation · needs about 2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2004 (GitHub mirror 2021) · active

- **What it does:** Mature Lucene-based search server with BM25 default ranking, faceting, replication and a large plugin set.
- **Good at:** Established enterprise-style search with a permissive licence.
- **Weak at:** JVM server with real memory needs; configuration-heavy.
- **What people say:** Commenters report that Solr did well in Jepsen distributed-systems tests, and one built an open-source archival records system on Solr with MySQL.
- **Links:** [Repo](https://github.com/apache/solr)
- **Discussion:** [1](https://news.ycombinator.com/item?id=9418451) · [2](https://news.ycombinator.com/item?id=9418447) · [3](https://news.ycombinator.com/item?id=9435554)
- **Popularity:** 1,712 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Solr is the blazing-fast, open source, multi-modal search platform built on Apache Lucene.” [source](https://github.com/apache/solr)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It powers full-text, vector, and geospatial search at many of the world's largest organizations.” [source](https://github.com/apache/solr)

### Bleve

**library** · by Couchbase and community · needs about 0.5 GB of memory (estimate) · runs on cpu, apple · licence: Apache-2.0 · released 2014-04 · active

- **What it does:** Go library for text, numeric, geo and vector indexing whose README lists TF-IDF and BM25 scoring models and rank-fusion options for hybrid queries.
- **Good at:** Embedding full-text search in a Go program.
- **Weak at:** Write throughput on some stores has been criticised.
- **What people say:** Long issues ask for a Badger backend, a Levenshtein-automaton fuzzy search and complain about BoltDB write performance.
- **Links:** [Repo](https://github.com/blevesearch/bleve)
- **Discussion:** [1](https://github.com/blevesearch/bleve/issues/591) · [2](https://github.com/blevesearch/bleve/issues/112) · [3](https://github.com/blevesearch/bleve/issues/1086)
- **Popularity:** 11,262 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9371266) · [2](https://news.ycombinator.com/item?id=9201743)

### bm25 (Rust crate)

**library** · by Michael-JB · needs about 0.1 GB of memory (estimate) · runs on cpu, browser · licence: MIT · released 2024-08 · active

- **What it does:** Rust BM25 embedder, scorer and small search engine; its sparse embeddings can feed vector databases that support sparse vectors.
- **Good at:** Minimal-dependency BM25 inside Rust services.
- **Weak at:** In-memory by default; people ask for disk storage.
- **What people say:** The most-discussed issue asks for storing the index on disk; others ask for document access and score-range semantics.
- **Links:** [Repo](https://github.com/Michael-JB/bm25)
- **Discussion:** [1](https://github.com/Michael-JB/bm25/issues/13) · [2](https://github.com/Michael-JB/bm25/issues/2) · [3](https://github.com/Michael-JB/bm25/issues/16)
- **Popularity:** 78 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9082538)

### BM25S

**library** · by Xing Han Lu (xhluca) · needs about 0.5 GB of memory (estimate) · runs on cpu, apple, nvidia, amd · licence: MIT · released 2024-04 · active

- **What it does:** Python BM25 built on NumPy sparse matrices (Numba optional) with Robertson, ATIRE, BM25L, BM25+ and Lucene variants, optional stemming and memory-mapped indexes.
- **Good at:** Fast in-memory BM25 over millions of documents with no Java or PyTorch; indexes can be pushed to and pulled from the Hugging Face hub.
- **Weak at:** A ranking library only: no query language, filters or incremental updates like a search server.
- **What people say:** The project claims it is much faster than rank_bm25 on its benchmarked datasets; the README reports memory-mapping cut post-index RAM on a 2M-document set from about 4.4 GB to about 0.5 GB. Most-commented GitHub issues: "Updating an index for batch indexing" (16 comments); "error occurs when retrieving from a different corpus when using a customiz…" (11 comments); "Index out of bounds errors in 0.2.0 and 0.2.1" (9 comments).
- **Links:** [Repo](https://github.com/xhluca/bm25s) · [Home](https://pypi.org/project/bm25s/)
- **Discussion:** [1](https://github.com/xhluca/bm25s/issues/5) · [2](https://github.com/xhluca/bm25s/issues/91)
- **Popularity:** 1,834 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Welcome to bm25s, a library that implements BM25 in Python, allowing you to rank documents based on a query.” [source](https://github.com/xhluca/bm25s)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44970646) · [2](https://news.ycombinator.com/item?id=42194312) · [3](https://github.com/xhluca/bm25s/pull/223) · [4](https://github.com/xhluca/bm25s/pull/202)

### DuckDB full-text search extension

**library** · by DuckDB Foundation · needs about 0.2 GB of memory (estimate) · runs on cpu, apple, browser · licence: MIT · released 2024-11 (extension repo) · active

- **What it does:** Extension that builds an inverted index over a DuckDB table and ranks with a BM25 function in SQL.
- **Good at:** Keyword search next to analytical SQL on local data.
- **Weak at:** Index is built in a batch and has to be rebuilt when data changes.
- **What people say:** Most-commented GitHub issues: "I think stop words are not handled correctly with conjunctive := 1" (5 comments).
- **Links:** [Repo](https://github.com/duckdb/duckdb-fts) · [Home](https://duckdb.org/docs/2.0/core_extensions/full_text_search.html)
- **Discussion:** [1](https://github.com/duckdb/duckdb-fts/issues/15)
- **Popularity:** 45 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Full-Text Search is an extension to DuckDB that allows for search through strings, similar to SQLite's FTS5 extension.” [source](https://github.com/duckdb/duckdb-fts)
- **Discussions that name it:** [1](https://github.com/duckdb/duckdb-fts/pull/83)

### Elasticsearch

**tool-app** · by Elastic · needs about 4 GB of memory (estimate) · runs on cpu · licence: triple licence: AGPL-3.0, SSPL-1.0 or Elastic License 2.0 · released 2010-02 · active

- **What it does:** The original Lucene-based search server; BM25 is its default scorer, with vector search and a very large ecosystem.
- **Good at:** Mature tooling and documentation.
- **Weak at:** Licence is not a permissive open-source one; heavy memory use for small jobs.
- **What people say:** Most-commented GitHub issues: "\[CI\] RepositoryS3MinioBasicCredentialsRestIT class failing" (343 comments); "\[CI\] RepositoryS3MinioBasicCredentialsRestIT class failing" (318 comments); "\[CI\] MinioSearchableSnapshotsIT class failing" (311 comments).
- **Links:** [Repo](https://github.com/elastic/elasticsearch)
- **Discussion:** [1](https://github.com/elastic/elasticsearch/issues/159128) · [2](https://github.com/elastic/elasticsearch/issues/160283)
- **Popularity:** 78,940 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9999197) · [2](https://github.com/elastic/elasticsearch/pull/34714)

### FlexSearch

**library** · by Thomas Wilkerling (nextapps-de) · needs about 0.1 GB of memory (estimate) · runs on browser, cpu · licence: Apache-2.0 · released 2018-02 · maintained

- **What it does:** JavaScript full-text search for browser and Node with several tokenisers and scoring options (the README lists bm25 among them).
- **Good at:** Very fast in-memory search in the browser.
- **Weak at:** Type definitions and ESM usage have been recurring pain points.
- **What people say:** Top issues cover incorrect type definitions, usage in ESM environments and requests for an advanced-query example.
- **Links:** [Repo](https://github.com/nextapps-de/flexsearch)
- **Discussion:** [1](https://github.com/nextapps-de/flexsearch/issues/342) · [2](https://github.com/nextapps-de/flexsearch/issues/341) · [3](https://github.com/nextapps-de/flexsearch/issues/138)
- **Popularity:** 13,825 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46612928) · [2](https://news.ycombinator.com/item?id=44800026) · [3](https://github.com/nextapps-de/flexsearch/issues/72)

### Infinity

**tool-app** · by InfiniFlow · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2022-07 · active

- **What it does:** AI-native database for LLM applications that stores vectors, sparse vectors, tensors and full-text indexes and fuses their results with rerankers such as RRF.
- **Good at:** Hybrid keyword and vector retrieval in one engine.
- **Weak at:** Young engine with crash reports and limited Mac support.
- **What people say:** Issues include a crash when building a full-text index with the standard analyser and a request for macOS support.
- **Links:** [Repo](https://github.com/infiniflow/infinity)
- **Discussion:** [1](https://github.com/infiniflow/infinity/issues/1533) · [2](https://github.com/infiniflow/infinity/issues/1720) · [3](https://github.com/infiniflow/infinity/issues/338)
- **Popularity:** 4,786 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Infinity is a cutting-edge AI-native database that provides a wide range of search capabilities for rich data types such as dense vector, sparse vector, tensor, full-text, and structured data.” “Supports a hybrid search of dense embedding, sparse embedding, tensor, and full text, in addition to filtering.” [source](https://github.com/infiniflow/infinity)
- **Discussions that name it:** [1](https://github.com/infiniflow/infinity/pull/3584)

### LanceDB (full-text search)

**library** · by LanceDB · needs about 1 GB of memory (estimate) · runs on cpu, apple, nvidia · licence: Apache-2.0 · released 2023-02 · active

- **What it does:** Embedded retrieval database for multimodal data that combines vector search with built-in BM25 full-text indexes in the same table.
- **Good at:** Hybrid keyword plus vector search from one embedded store with no server.
- **Weak at:** Index builds can use a lot of memory on big tables.
- **What people say:** Top issues include a failed npm publish, running out of memory during index creation and a Float16Array request for the Node client.
- **Links:** [Repo](https://github.com/lancedb/lancedb)
- **Discussion:** [1](https://github.com/lancedb/lancedb/issues/3036) · [2](https://github.com/lancedb/lancedb/issues/767) · [3](https://github.com/lancedb/lancedb/issues/2716)
- **Popularity:** 12,027 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49924724) · [2](https://news.ycombinator.com/item?id=50087011)

### Manticore Search

**tool-app** · by Manticore Software · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0-or-later · released 2017-06 · active

- **What it does:** C++ SQL-first search database (Sphinx lineage) with over 20 ranking factors including BM25-based rankers, plus vector and hybrid search; an empty instance uses about 40 MB.
- **Good at:** Small-footprint self-hosted full-text search with a MySQL-compatible interface.
- **Weak at:** GPL licence; smaller community than Elasticsearch-family tools.
- **What people say:** Most-commented GitHub issues: "Problems configuring logstash using manticore" (76 comments); "Lost connection to MySQL server during query" (57 comments); "Vector Query returns different results across Nodes" (47 comments).
- **Links:** [Repo](https://github.com/manticoresoftware/manticoresearch)
- **Discussion:** [1](https://github.com/manticoresoftware/manticoresearch/issues/2307) · [2](https://github.com/manticoresoftware/manticoresearch/issues/325)
- **Popularity:** 12,113 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Manticore Search is an easy-to-use, open-source, and fast database designed for search.” [source](https://github.com/manticoresoftware/manticoresearch)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48595015) · [2](https://news.ycombinator.com/item?id=48447263) · [3](https://news.ycombinator.com/item?id=45955101)

### Meilisearch

**tool-app** · by Meili SAS · needs about 0.5 GB of memory (estimate) · runs on cpu, apple · licence: MIT (community edition) plus Business Source License for enterprise features · released 2018-04 · active

- **What it does:** Self-hosted search engine with typo tolerance and hybrid semantic plus full-text search; it ranks with its own ordered rules, not plain BM25.
- **Good at:** Instant typo-tolerant site search that is simple to run.
- **Weak at:** Sharding and some operations are enterprise-only under a non-open licence.
- **What people say:** Most-commented GitHub issues: "Using Docker, Meilisearch v0.24 does not write data in /data.ms anymore" (46 comments); "Meilisearch slow on updates, backlogged/behind by 30-50min" (42 comments); "The attribute does not work attributesToHighlight" (42 comments).
- **Links:** [Repo](https://github.com/meilisearch/meilisearch)
- **Discussion:** [1](https://github.com/meilisearch/meilisearch/issues/1969) · [2](https://github.com/meilisearch/meilisearch/issues/1098)
- **Popularity:** 60,092 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Meilisearch is a search engine for fast, relevant full-text, semantic, and hybrid search.” [source](https://github.com/meilisearch/meilisearch)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Media — Search movies and streaming platforms to watch them using hybrid search.” [source](https://github.com/meilisearch/meilisearch)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49362278) · [2](https://news.ycombinator.com/item?id=48910458) · [3](https://news.ycombinator.com/item?id=48903452)

### MiniSearch

**library** · by Luca Ongaro · needs about 50 MB of memory (estimate) · runs on browser, cpu, phone · licence: MIT · released 2018-09 · maintained

- **What it does:** Tiny in-memory JavaScript full-text engine with prefix and fuzzy search and relevance ranking, zero dependencies, for browser or Node.
- **Good at:** Offline search in a static site or app.
- **Weak at:** Everything is held in memory; no persistence server.
- **What people say:** Most-commented GitHub issues: "Issue to track v5.0.0 beta feedback" (20 comments); "Fuzzy score issues" (20 comments); "Removing items by id" (17 comments).
- **Links:** [Repo](https://github.com/lucaong/minisearch)
- **Discussion:** [1](https://github.com/lucaong/minisearch/issues/142) · [2](https://github.com/lucaong/minisearch/issues/263)
- **Popularity:** 6,217 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47537622) · [2](https://github.com/lucaong/minisearch/issues/129)

### OpenSearch

**tool-app** · by OpenSearch project (Linux Foundation) · needs about 4 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2021-01 · active

- **What it does:** Distributed search and analytics server forked from Elasticsearch under a permissive licence, with BM25 as the lexical scorer and vector and hybrid search.
- **Good at:** Full search server with a large plugin ecosystem and a permissive licence.
- **Weak at:** Heavy for small sites (JVM, several GB); overkill for a single-user wiki.
- **What people say:** Most-commented GitHub issues: "\[RFC\] Replace Java Security Manager (JSM)" (109 comments); "\[Demote\] ZStd compression from GA / LTS to experimental and release a 2.9.…" (86 comments); "Add flattened field type" (83 comments).
- **Links:** [Repo](https://github.com/opensearch-project/OpenSearch)
- **Discussion:** [1](https://github.com/opensearch-project/OpenSearch/issues/1687) · [2](https://github.com/opensearch-project/OpenSearch/issues/9422)
- **Popularity:** 14,106 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “OpenSearch is an open-source, enterprise-grade search and observability suite that brings order to unstructured data at scale.” [source](https://github.com/opensearch-project/OpenSearch)
- **Discussions that name it:** [1](https://github.com/opensearch-project/OpenSearch/pull/7648) · [2](https://github.com/opensearch-project/OpenSearch/pull/4084) · [3](https://github.com/opensearch-project/OpenSearch/pull/7850) · [4](https://github.com/opensearch-project/OpenSearch/pull/12782) · [5](https://github.com/opensearch-project/OpenSearch/pull/9415)

### Orama

**library** · by OramaSearch · needs about 50 MB of memory (estimate) · runs on browser, cpu, phone · licence: Apache-2.0 · released 2022-05 · active

- **What it does:** JavaScript search engine for browser, server or edge that lists BM25 among its features and adds vector and hybrid modes.
- **Good at:** Search in front-end apps with optional embeddings.
- **Weak at:** The company also sells a cloud product; check which features sit behind it.
- **What people say:** Most-commented GitHub issues: "Tolerance disables prefix search" (30 comments); "Search with `exact: true` doesn't work as intended" (30 comments); "Count term occurrencies in document" (17 comments).
- **Links:** [Repo](https://github.com/oramasearch/orama)
- **Discussion:** [1](https://github.com/oramasearch/orama/issues/544) · [2](https://github.com/oramasearch/orama/issues/866)
- **Popularity:** 10,631 GitHub stars

### Pagefind

**library** · by CloudCannon · needs about 0.1 GB of memory (estimate) · runs on browser, cpu · licence: MIT · released 2022-05 · active

- **What it does:** Builds a chunked static search index at site build time and a small client script that loads only the pieces a query needs, so a static site gets full-text search with no server.
- **Good at:** Static-site and documentation search with tiny bandwidth cost.
- **Weak at:** Search runs only over what was indexed at build time; ranking details are not documented as BM25 in the README.
- **Research note (no link, unverified):** The repo has thousands of stars and frequent releases.
- **Links:** [Repo](https://github.com/CloudCannon/pagefind)
- **Popularity:** 5,592 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/Pagefind/pagefind/pull/751) · [2](https://github.com/Pagefind/pagefind/issues/215)

### ParadeDB pg_search

**library** · by ParadeDB · needs about 1 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 (community); separate commercial enterprise licence · released 2023-06 · active

- **What it does:** Postgres extension adding a BM25 index built on Tantivy, with filtering, aggregates, facets and hybrid vector search in SQL.
- **Good at:** BM25 relevance inside the same Postgres database as application data.
- **Weak at:** AGPL-3.0 can be a blocker for closed products; self-hosting the enterprise tier needs a sales contact.
- **What people say:** Most-commented GitHub issues: "Error when creating an index on MacOS" (28 comments); "Add `pg_search` support for Prisma ORM" (28 comments); "Publish ParadeDB extension to APT, Homebrew, and Yum" (27 comments).
- **Links:** [Repo](https://github.com/paradedb/paradedb)
- **Discussion:** [1](https://github.com/paradedb/paradedb/issues/1107) · [2](https://github.com/paradedb/paradedb/issues/1100)
- **Popularity:** 9,585 GitHub stars · licence on record: AGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “ParadeDB upgrades Postgres with a custom index for fast full-text and vector search, BM25 scoring, filters, facets, aggregations, and joins.” “Built as a Postgres extension, it keeps your application data and search engine in one database with standard SQL and ACID transactions.” [source](https://github.com/paradedb/paradedb)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47596006) · [2](https://news.ycombinator.com/item?id=44845704) · [3](https://news.ycombinator.com/item?id=49778048)

### pg_textsearch

**library** · by Timescale (Tiger Data) · needs about 1 GB of memory (estimate) · runs on cpu · licence: PostgreSQL licence · released 2025-07 · active

- **What it does:** Postgres extension adding BM25 ranked full-text search indexes next to the rest of your relational data.
- **Good at:** BM25 in Postgres under a permissive licence, unlike the AGPL alternatives.
- **Weak at:** Young: a v1.0.0 concurrency hang and a crash when a transaction rolls back an index scan were reported.
- **What people say:** Threads: concurrent updates hanging in v1.0.0, a crash in a rolled-back index scan and a missing Chinese text-search configuration.
- **Links:** [Repo](https://github.com/timescale/pg_textsearch)
- **Discussion:** [1](https://github.com/timescale/pg_textsearch/issues/370) · [2](https://github.com/timescale/pg_textsearch/issues/247) · [3](https://github.com/timescale/pg_textsearch/issues/156)
- **Popularity:** 4,086 GitHub stars · licence on record: PostgreSQL
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50091212) · [2](https://news.ycombinator.com/item?id=50133009)

### PISA

**library** · by Academic consortium (PISA engine) · needs about 2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2018-09 · active

- **What it does:** Research search engine for studying fast query processing over compressed inverted indexes (block-max WAND and relatives) with BM25 and learned sparse scoring.
- **Good at:** Reproducing and benchmarking index compression and dynamic-pruning algorithms.
- **Weak at:** A research engine; not a drop-in server.
- **What people say:** Issues ask for better concurrency and space use in the collection parser, documentation of the query format and clarification of block-max WAND behaviour.
- **Links:** [Repo](https://github.com/pisa-engine/pisa)
- **Discussion:** [1](https://github.com/pisa-engine/pisa/issues/403) · [2](https://github.com/pisa-engine/pisa/issues/245) · [3](https://github.com/pisa-engine/pisa/issues/281)
- **Popularity:** 1,064 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “PISA is a text search engine able to run on large-scale collections of documents.” [source](https://github.com/pisa-engine/pisa)
- **Discussions that name it:** [1](https://github.com/pisa-engine/pisa/pull/624) · [2](https://github.com/pisa-engine/pisa/pull/429) · [3](https://github.com/pisa-engine/pisa/pull/37)

### Pyserini / Anserini

**library** · by Waterloo Castorini lab · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2019-11 · active

- **What it does:** Python (Pyserini) and Java (Anserini) toolkits that give reproducible BM25 over Lucene plus learned sparse (uniCOIL, SPLADE) and dense retrieval, prebuilt indexes and a REST and MCP interface.
- **Good at:** Reproducing retrieval research and getting strong BM25 baselines on standard collections.
- **Weak at:** Needs Java 21 and a recent Python; a research toolkit rather than an application search server.
- **What people say:** The README lists v2.5.0 as the latest release. Most-commented GitHub issues: "Dense retrieval: query encoder" (29 comments); "ONNX Model not found" (22 comments); "problems with requiring an abandoned `nmslib` for py>3.10 (doesn't build)" (21 comments).
- **Links:** [Repo](https://github.com/castorini/pyserini)
- **Discussion:** [1](https://github.com/castorini/pyserini/issues/293) · [2](https://github.com/castorini/pyserini/issues/2028)
- **Popularity:** 2,243 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Pyserini is a Python toolkit for reproducible information retrieval research with sparse and dense representations.” [source](https://github.com/castorini/pyserini)
- **Discussions that name it:** [1](https://github.com/castorini/pyserini/pull/230) · [2](https://github.com/castorini/pyserini/pull/278)

### PyTerrier / Terrier

**library** · by University of Glasgow Terrier team · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MPL-2.0 (PyTerrier); MPL-1.1 (Terrier core) · released 2020-04 · active

- **What it does:** Declarative Python framework for retrieval experiments (BM25, DFR models, rerankers, learned sparse) on top of the Java Terrier platform.
- **Good at:** Composing retrieval pipelines of BM25 plus rerankers as operators.
- **Weak at:** Also Java-dependent and research-oriented.
- **What people say:** Most-commented GitHub issues: "RM3 does not add additional terms to the query for very small corpora" (18 comments); "more documentation on how to tune weightmodels" (17 comments); "TerrierIndex (artifact) API support loading indices into memory" (16 comments).
- **Links:** [Repo](https://github.com/terrier-org/pyterrier)
- **Discussion:** [1](https://github.com/terrier-org/pyterrier/issues/407) · [2](https://github.com/terrier-org/pyterrier/issues/192)
- **Popularity:** 519 GitHub stars · licence on record: MPL-2.0

### Quickwit

**tool-app** · by Quickwit / community · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2021-04 · active

- **What it does:** Search engine for logs and traces built on Tantivy that keeps indexes on object storage and decouples compute from storage.
- **Good at:** Cheap full-text search over large append-only data.
- **Weak at:** Built for log-style data, not rich relevance tuning; memory spikes reported.
- **What people say:** Users report out-of-memory after repeated queries over larger data and an async storage bug in search streaming.
- **Links:** [Repo](https://github.com/quickwit-oss/quickwit)
- **Discussion:** [1](https://github.com/quickwit-oss/quickwit/issues/3165) · [2](https://github.com/quickwit-oss/quickwit/issues/1366) · [3](https://github.com/quickwit-oss/quickwit/issues/1679)
- **Popularity:** 11,835 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48368811)

### rank_bm25

**library** · by Dorian Brown (dorianbrown) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2019-01 · maintained

- **What it does:** Small pure-Python collection of BM25 variants (Okapi, L, Plus) that scores a tokenised corpus per query.
- **Good at:** Tutorials, RAG demos and corpora of a few thousand documents.
- **Weak at:** Scores every document in Python per query, so large corpora are slow; last release in 2022.
- **What people say:** The most-commented issues ask about retrieval speed on large corpora, whether 500K documents are feasible, and batch or async support. Others report zero scores when a term appears in exactly half the documents and a crash on an empty corpus.
- **Links:** [Repo](https://github.com/dorianbrown/rank_bm25)
- **Discussion:** [1](https://github.com/dorianbrown/rank_bm25/issues?q=is%3Aissue+sort%3Acomments-desc)
- **Popularity:** 1,422 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “A collection of algorithms for querying a set of documents and returning the ones most relevant to the query.” [source](https://github.com/dorianbrown/rank_bm25)
- **When to use it, from the project's page** (picked by a model, not rewritten): “The most common use case for these algorithms is, as you might have guessed, to create search engines.” [source](https://github.com/dorianbrown/rank_bm25)
- **Discussions that name it:** [1](https://github.com/dorianbrown/rank_bm25/issues/25) · [2](https://github.com/dorianbrown/rank_bm25/issues/27) · [3](https://github.com/dorianbrown/rank_bm25/issues/18)

### retriv

**library** · by Elias Bassani (AmenRa) · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: MIT · released 2022-11 · maintained

- **What it does:** Python search engine for people that builds BM25 sparse retrievers (plus dense and hybrid) with Numba-accelerated scoring.
- **Good at:** Quick BM25 index with persistence.
- **Weak at:** Small project; log corruption and offline-use questions in issues.
- **What people say:** Issues ask for indexing with other metadata, report a corrupted log when using the search engine class and ask how to use it with no network.
- **Links:** [Repo](https://github.com/AmenRa/retriv)
- **Discussion:** [1](https://github.com/AmenRa/retriv/issues/9) · [2](https://github.com/AmenRa/retriv/issues/24) · [3](https://github.com/AmenRa/retriv/issues/10)
- **Popularity:** 255 GitHub stars · licence on record: MIT

### SeekStorm

**library** · by SeekStorm (independent) · needs about 0.3 GB of memory (estimate) · runs on cpu, apple · licence: Apache-2.0 · released 2024-02 · active

- **What it does:** Rust search library and server with BM25F and BM25F-proximity ranking, vector and hybrid search with rank fusion, an MCP server mode and indexes that live in RAM or memory-mapped files.
- **Good at:** In-process or tiny-server search with agent (MCP) access.
- **Weak at:** One-person project; some demo parts still run on the older C# code base.
- **What people say:** Most-commented GitHub issues: "Panic at commit" (22 comments); "new panicked issue when commit" (19 comments); "Crashing with Index out of bounds or range out of range for slice of length" (15 comments).
- **Links:** [Repo](https://github.com/SeekStorm/SeekStorm)
- **Discussion:** [1](https://github.com/SeekStorm/SeekStorm/issues/20) · [2](https://github.com/SeekStorm/SeekStorm/issues/57)
- **Popularity:** 1,941 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50179783) · [2](https://news.ycombinator.com/item?id=45952410) · [3](https://github.com/SeekStorm/SeekStorm/issues/5)

### SPLADE (learned sparse retrieval)

**neural-model** · by NAVER Labs Europe · about 110M (BERT-base) up to 0.6B for the code variant params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC BY-NC-SA 4.0 (non-commercial); splade-v3 is also gated · released 2021-07 · maintained

- **What it does:** BERT-based encoders that expand queries and documents into weighted sparse term vectors you can index in an ordinary inverted index like BM25.
- **Good at:** BM25-style serving with semantic term expansion.
- **Weak at:** Non-commercial licence on the checkpoints; needs a neural encoder at index time.
- **What people say:** The checkpoints are widely downloaded on the Hub (tens of millions of downloads for the cocondenser-ensembledistil model). Most-commented GitHub issues: "Multilingual version of SPLADE" (16 comments); "Can SPLADE adapt to Chinese language ?" (10 comments); "Is it possible to get a commercial license?" (10 comments).
- **Links:** [Hugging Face](https://huggingface.co/naver/splade-cocondenser-ensembledistil) · [Repo](https://github.com/naver/splade)
- **Discussion:** [1](https://github.com/naver/splade/issues/28) · [2](https://github.com/naver/splade/issues/44)
- **Popularity:** 1,021 GitHub stars · 64 Hugging Face likes · 453,777 recent downloads · licence on record: cc-by-nc-sa-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “It maps sentences & paragraphs to a 30522-dimensional sparse vector space and can be used for semantic search and sparse retrieval.” [source](https://huggingface.co/naver/splade-cocondenser-ensembledistil)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It maps sentences & paragraphs to a 30522-dimensional sparse vector space and can be used for semantic search and sparse retrieval.” [source](https://huggingface.co/naver/splade-cocondenser-ensembledistil)

### SQLite FTS5

**library** · by SQLite project · needs about 50 MB of memory (estimate) · runs on cpu, apple, phone, browser, mcu · licence: public domain · released 2015 · active

- **What it does:** Full-text search virtual table inside SQLite whose built-in bm25() function (k1 1.2, b 0.75, column weights adjustable) is also the default ranking.
- **Good at:** BM25 search in a single file with no server, available wherever SQLite runs including browsers and phones.
- **Weak at:** Constants k1 and b are hard-coded; limited language analysis compared with Lucene-class engines.
- **Research note (no link, unverified):** The official docs state that FTS5 negates the score so that better matches sort lower, which surprises newcomers.
- **Links:** [Home](https://www.sqlite.org/fts5.html)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50721496) · [2](https://news.ycombinator.com/item?id=50595969)

### Tantivy (and tantivy-py)

**library** · by Quickwit / community · needs about 0.2 GB of memory (estimate) · runs on cpu, apple, phone · licence: MIT · released 2016-01 · active

- **What it does:** Rust full-text search library inspired by Lucene with BM25 scoring, phrase queries, facets, JSON fields and mmap indexes; Python bindings exist as tantivy-py.
- **Good at:** Embedding fast search into a Rust or Python program, with millisecond start-up.
- **Weak at:** A library, not a server; documents are immutable so edits need delete and reindex.
- **What people say:** The README names companies that build on it (ParadeDB, Nuclia and others) and the project claims faster search than Lucene while warning results vary by query. The latest open discussion is about a configurable position gap for phrase queries across multi-valued fields.
- **Links:** [Repo](https://github.com/quickwit-oss/tantivy)
- **Discussion:** [1](https://github.com/quickwit-oss/tantivy/discussions/3149)
- **Popularity:** 16,528 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50469132) · [2](https://news.ycombinator.com/item?id=49411963)

### txtai (keyword and hybrid indexes)

**library** · by NeuML · needs about 1 GB of memory (estimate) · runs on cpu, apple, nvidia · licence: Apache-2.0 · released 2020-08 · active

- **What it does:** Python framework whose embeddings database also offers a sparse keyword index scored with BM25 and combines it with dense vectors for hybrid search.
- **Good at:** Local semantic plus keyword search in a few lines.
- **Weak at:** Broad framework: more than a BM25 user needs.
- **What people say:** Issues include a feature request for a Bayesian BM25 variant, a change to the ONNX pipeline and a request for a .NET binding.
- **Links:** [Repo](https://github.com/neuml/txtai)
- **Discussion:** [1](https://github.com/neuml/txtai/issues/1023) · [2](https://github.com/neuml/txtai/issues/371) · [3](https://github.com/neuml/txtai/issues/283)
- **Popularity:** 13,768 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48722985) · [2](https://news.ycombinator.com/item?id=48816301)

### Typesense

**tool-app** · by Typesense Inc. · needs about 0.5 GB of memory (estimate) · runs on cpu, apple · licence: GPL-3.0 (community); managed cloud is paid · released 2017-01 · active

- **What it does:** C++ search server that keeps its index in RAM, with typo tolerance, filtering, faceting and optional vector search; a self-hosted alternative to Algolia.
- **Good at:** Fast as-you-type search for sites and apps with a simple single-binary setup.
- **Weak at:** GPL-3.0 server; the index lives in memory so RAM scales with data; non-space-separated languages were a long-running ask.
- **What people say:** Long threads cover high-availability clusters ignoring a nodes setting, indexing nested fields and supporting writing systems without spaces between words.
- **Links:** [Repo](https://github.com/typesense/typesense) · [Home](https://typesense.org)
- **Discussion:** [1](https://github.com/typesense/typesense/issues/465) · [2](https://github.com/typesense/typesense/issues/227) · [3](https://github.com/typesense/typesense/issues/228)
- **Popularity:** 27,204 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50515257) · [2](https://news.ycombinator.com/item?id=49745354)

### VectorChord-bm25

**library** · by TensorChord (supervc-stack) · needs about 1 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 or Elastic License 2.0 (your choice) · released 2024-09 · maintained

- **What it does:** Postgres extension for BM25 ranking using the Block-WeakAnd algorithm, paired with a tokenizer extension that supports trained or pre-trained tokenisers.
- **Good at:** Native BM25 next to pgvector-style vector search in one Postgres.
- **Weak at:** Only English was tested; the index returns up to 100 results by default; tokenizer models can use 100-200 MB.
- **What people say:** Most-commented GitHub issues: "feat: Support more tokenizers/stemmers/filter" (9 comments); "Request: exact search" (7 comments); "Release schedule" (6 comments).
- **Links:** [Repo](https://github.com/supervc-stack/VectorChord-bm25)
- **Discussion:** [1](https://github.com/supervc-stack/VectorChord-bm25/issues/10) · [2](https://github.com/supervc-stack/VectorChord-bm25/issues/74)
- **Popularity:** 381 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “VectorChord-BM25 is a PostgreSQL extension for bm25 ranking algorithm.” [source](https://github.com/supervc-stack/VectorChord-bm25)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43242606) · [2](https://news.ycombinator.com/item?id=43240747)

### Xapian

**library** · by Xapian project · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: GPL-2.0-or-later · released unknown · active

- **What it does:** C++ search engine library with bindings for many languages, probabilistic ranking (BM25 weighting among several schemes), stemming and spelling support.
- **Good at:** Long-lived embedded search in desktop and mail tools.
- **Weak at:** GPL licence is a constraint for proprietary embedding; smaller community than Lucene.
- **Research note (no link, unverified):** Its site shows version 2.2.0 released on 2 December 2026.
- **Links:** [Repo](https://github.com/xapian/xapian) · [Home](https://xapian.org/)
- **Popularity:** 882 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9202503) · [2](https://news.ycombinator.com/item?id=9432195) · [3](https://news.ycombinator.com/item?id=905169)

### Zoekt

**library** · by Sourcegraph · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2018-10 · active

- **What it does:** Trigram-based code search engine that ranks matches with code-aware signals and offers an optional BM25 scoring mode.
- **Good at:** Fast substring and regex search over many repositories.
- **Weak at:** Code search specifically; BM25 is an option, not the main ranker.
- **What people say:** Threads ask for a topics filter, cloning without a GitHub token and showing context for lower-indented lines.
- **Links:** [Repo](https://github.com/sourcegraph/zoekt)
- **Discussion:** [1](https://github.com/sourcegraph/zoekt/issues/783) · [2](https://github.com/sourcegraph/zoekt/issues/925) · [3](https://github.com/sourcegraph/zoekt/issues/897)
- **Popularity:** 2,109 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Zoekt supports indexing and searching repositories on the command line.” [source](https://github.com/sourcegraph/zoekt)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48120357) · [2](https://news.ycombinator.com/item?id=47724432) · [3](https://news.ycombinator.com/item?id=47948546)

### Lunr.js

**library** · by Oliver Nightingale · needs about 20 MB of memory (estimate) · runs on browser, cpu · licence: MIT · released 2011-06 · stale

- **What it does:** Small client-side JavaScript full-text index with stemming and field boosts, historically used by static-site generators.
- **Good at:** Search on small static sites.
- **Weak at:** No releases for years and weaker ranking and scale than newer JS engines.
- **What people say:** Most-commented GitHub issues: "Lunr throws in Safari sometimes when calling the query method" (39 comments); "Highlighted matched terms" (26 comments); "Exact phrase matching?" (24 comments).
- **Links:** [Repo](https://github.com/olivernn/lunr.js)
- **Discussion:** [1](https://github.com/olivernn/lunr.js/issues/279) · [2](https://github.com/olivernn/lunr.js/issues/25)
- **Popularity:** 9,200 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Lunr.js is a small, full-text search library for use in the browser.” “It indexes JSON documents and provides a simple search interface for retrieving documents that best match text queries.” [source](https://github.com/olivernn/lunr.js)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9915326) · [2](https://news.ycombinator.com/item?id=6867258)

### Whoosh

**library** · by Matt Chaput · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: BSD-2-Clause · released unknown · superseded

- **What it does:** Pure-Python search library with BM25F ranking that used to be the go-to for small Python projects.
- **Good at:** Zero-dependency search in old code bases.
- **Weak at:** Unmaintained since early 2024; slow compared with Tantivy or BM25S.
- **What people say:** Commenters from 2009 describe Whoosh as not yet matching Lucene on synonym expansion and stemming, and one reports it was slower than a Xapian-based library in a small test.
- **Links:** [Repo](https://github.com/mchaput/whoosh)
- **Discussion:** [1](https://news.ycombinator.com/item?id=478730) · [2](https://news.ycombinator.com/item?id=478608)
- **Popularity:** 667 GitHub stars
- **Discussions that name it:** [1](https://github.com/mchaput/whoosh/issues/56)

### ZincSearch

**tool-app** · by Zinc Labs · needs about 0.3 GB of memory (estimate) · runs on cpu, apple · licence: Apache-2.0 · released 2021-12 · stale

- **What it does:** Go single-binary search server with an Elasticsearch-style API; the GitHub repository is now archived (read-only).
- **Good at:** Lightweight log and document search before it was archived.
- **Weak at:** Archived, so no fixes; treat as legacy.
- **What people say:** Last-year issues were about a console pane showing only 20 records, Gitea failing to connect and a request for Logstash-style log support.
- **Links:** [Repo](https://github.com/zincsearch/zincsearch)
- **Discussion:** [1](https://github.com/zincsearch/zincsearch/issues/62) · [2](https://github.com/zincsearch/zincsearch/issues/538) · [3](https://github.com/zincsearch/zincsearch/issues/6)
- **Popularity:** 17,928 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “ZincSearch is a search engine that does full text indexing.” [source](https://github.com/zincsearch/zincsearch)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44660993) · [2](https://news.ycombinator.com/item?id=41953548) · [3](https://news.ycombinator.com/item?id=45479998)

## Where to watch

- Anserini/Pyserini releases
- github.com/xhluca/bm25s
- Tantivy and Quickwit
- SIGIR proceedings
- r/Rag and r/LocalLLaMA hybrid-search threads
- arXiv cs.IR
