# Vector indexes and local vector databases

*Family: [Retrieval & embeddings](README.md) · 23 entries · maturity: mature · researched 2026-12-10*

Store embedding vectors (dense, sparse or multi-vector) and return the nearest ones to a query quickly, either as an in-process library or as a small database.

**Uses:** local RAG over documents and notes; agent memory and skill search; semantic search inside an app or a SQLite/Postgres database; deduplication and recommendation by similarity

## State of play

Graph indexes (HNSW) and quantised flat scans are the working tools, and nearly every option below runs comfortably in well under 16 GB for personal-scale corpora. In the Ask HN thread on local RAG, people name a long list: faiss with pickle, SQLite with FTS5 and sqlite-vec, Chroma, Qdrant, LanceDB, USearch and pgvector, and several say plain BM25 gets them most of the way. The split is between libraries (FAISS, hnswlib, USearch, Voyager, Annoy), embedded databases (sqlite-vec, LanceDB, Chroma, DuckDB) and servers (Qdrant, pgvector in Postgres). Recent movement is disk-resident and compressed indexes (DiskANN rewrite, RaBitQ-style codes, quantised scans in sqlite-vector), SQLite getting an official vector module (vec1), and multi-vector and learned-sparse engines (NextPlaid, Seismic, PISA) becoming usable on a laptop. Open problems are filtered search quality in graph indexes, keeping vector ids in sync with a separate document store, and updates and deletes on static or approximate indexes.

## What's still missing

No single embedded engine does filtered approximate search, incremental updates and hybrid ranking well in one file; sqlite-vec is still brute-force in stable form and vec1 is brand new. Independent, like-for-like benchmark threads for local-scale corpora are rare; most comparisons come from vendors.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ann-benchmarks](#ann-benchmarks) | tool-app | 2 GB | ≤16 GB | cpu | MIT | maintained |
| [Annoy](#annoy) | library | 50 MB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [Chroma](#chroma) | library | 0.3 GB | ≤16 GB | cpu, apple | Apache-2.0 | active |
| [DiskANN (DiskANN3 rewrite)](#diskann-diskann3-rewrite) | library | 0.5 GB | ≤16 GB | cpu | MIT | active |
| [DuckDB vss extension](#duckdb-vss-extension) | library | 0.2 GB | ≤16 GB | cpu, apple | MIT | maintained |
| [FAISS](#faiss) | library | 0.1 GB | ≤16 GB | cpu, nvidia, amd | MIT | active |
| [hnswlib](#hnswlib) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [LanceDB](#lancedb) | library | 0.3 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Milvus Lite](#milvus-lite) | library | ? | ? | cpu, apple | Apache-2.0 | active |
| [NextPlaid and fast-plaid](#nextplaid-and-fast-plaid) | tool-app | 1 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 (NextPlaid); MIT (fast-plaid) | active |
| [pgvector](#pgvector) | library | 0.5 GB | ≤16 GB | cpu | PostgreSQL License | active |
| [pgvectorscale](#pgvectorscale) | library | 1 GB | ≤16 GB | cpu | PostgreSQL License | maintained |
| [PISA](#pisa) | library | 2 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [Qdrant](#qdrant) | tool-app | 0.5 GB | ≤16 GB | cpu, apple | Apache-2.0 | active |
| [ScaNN](#scann) | library | 0.2 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [Seismic](#seismic) | library | 2 GB | ≤16 GB | cpu | MIT | active |
| [sqlite-vec](#sqlite-vec) | library | 50 MB | ≤16 GB | cpu, apple, phone, browser | Apache-2.0 OR MIT | maintained |
| [sqlite-vector](#sqlite-vector) | library | 50 MB | ≤16 GB | cpu, apple, phone, browser | Apache-2.0 | active |
| [USearch](#usearch) | library | 0.1 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | active |
| [vec1 (SQLite official vector module)](#vec1-sqlite-official-vector-module) | library | 50 MB | ≤16 GB | cpu | SQLite public-domain blessing (check the project page) | active |
| [Voyager](#voyager) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [zvec](#zvec) | library | ? | ? | cpu | Apache-2.0 | active |
| [sqlite-vss](#sqlite-vss) | library | 0.2 GB | ≤16 GB | cpu | MIT | superseded |

## Entries

### ann-benchmarks

**tool-app** · by Erik Bernhardsson and contributors · needs about 2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2015-05 · maintained

- **What it does:** Harness that runs many nearest-neighbour libraries on shared datasets so you can compare recall against speed yourself.
- **Good at:** Reproducible side-by-side comparison on standard datasets, including most libraries on this list.
- **Weak at:** Standard datasets are not your embeddings, and parameter defaults differ between libraries, so matching settings matters.
- **What people say:** Commenters point to ann-benchmarks as the place to compare nearest-neighbour libraries on recall versus speed. Complaints are that each algorithm runs on a single core in Docker and that it tests algorithms rather than full database stacks, so concurrent writes and filtering are not covered.
- **Links:** [Repo](https://github.com/erikbern/ann-benchmarks)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44139605) · [2](https://news.ycombinator.com/item?id=45801170) · [3](https://news.ycombinator.com/item?id=49353037)
- **Popularity:** 5,756 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “This project contains tools to benchmark various implementations of approximate nearest neighbor (ANN) search for selected metrics.” [source](https://github.com/erikbern/ann-benchmarks)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49524402) · [2](https://news.ycombinator.com/item?id=47023815) · [3](https://news.ycombinator.com/item?id=47200519)

### Annoy

**library** · by Spotify · needs about 50 MB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2013-04 · maintained

- **What it does:** Random-projection-tree nearest-neighbour index that builds once, saves to a file, and is memory-mapped read-only by many processes.
- **Good at:** Tiny memory footprint at serve time, shared mapped files, simple API.
- **Weak at:** Indexes are immutable after building, and graph indexes generally beat it on recall versus speed.
- **What people say:** A pull request adds multithreaded index builds, and its author reports the C++, Python and Lua tests passing locally, with the Go build still unfinished.
- **Links:** [Repo](https://github.com/spotify/annoy)
- **Discussion:** [1](https://github.com/spotify/annoy/pull/495)
- **Popularity:** 14,345 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/spotify/annoy/pull/303)

### Chroma

**library** · by Chroma · needs about 0.3 GB of memory (estimate) · runs on cpu, apple · licence: Apache-2.0 · released 2022-10 · active

- **What it does:** Python and JavaScript package that runs in-process or as a small server, storing documents, metadata and embeddings with filter options.
- **Good at:** Fastest path to a working prototype with a few lines of code, and widely supported by RAG frameworks.
- **Weak at:** Hybrid search is mainly pitched for the hosted Chroma Cloud service; for the local package the common advice is to pair it with a separate BM25 index.
- **What people say:** Several Ask HN replies use ChromaDB with Ollama and nomic-embed-text, or with docling, for personal projects; one says it worked well but was untested at scale.
- **Links:** [Repo](https://github.com/chroma-core/chroma)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46616529)
- **Popularity:** 29,823 GitHub stars · licence on record: Apache-2.0

### DiskANN (DiskANN3 rewrite)

**library** · by Microsoft Research · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released 2020-06 · active

- **What it does:** Composable vector-indexing library with in-memory and disk providers, attribute-filter hooks, range and paginated search, and PQ, MinMax, scalar and spherical quantisers. The older C++ code sits on a separate unmaintained branch.
- **Good at:** Larger-than-memory indexes on a single SSD machine and filtered search.
- **Weak at:** Aimed at database builders rather than end users; bindings for the new rewrite are not documented on its page, and the older diskannpy package refers to the legacy code.
- **Research note (no link, unverified):** Mostly encountered inside other products (pgvectorscale, LEANN's backend); LEANN notes it must be built from source with MKL, Boost and protobuf.
- **Links:** [Repo](https://github.com/microsoft/DiskANN)
- **Popularity:** 1,981 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50088340) · [2](https://news.ycombinator.com/item?id=50087986) · [3](https://news.ycombinator.com/item?id=48425549) · [4](https://news.ycombinator.com/item?id=48417733)

### DuckDB vss extension

**library** · by DuckDB Labs · needs about 0.2 GB of memory (estimate) · runs on cpu, apple · licence: MIT · released 2024-01 · maintained

- **What it does:** DuckDB extension that adds HNSW indexes (via USearch) over array columns so vector search can sit beside analytical SQL.
- **Good at:** Vector search in the same engine as columnar analytics and Parquet files.
- **Weak at:** The research did not open its documentation; from general knowledge, index persistence has been marked experimental.
- **What people say:** Users describe the DuckDB VSS extension as fine for quick approximate-nearest-neighbour work inside DuckDB, with one reporting single-digit millisecond lookups thanks to the columnar store. Another notes its HNSW index is managed by DuckDB and is not designed to be shared as a standalone file.
- **Links:** [Repo](https://github.com/duckdb/duckdb-vss)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45232956) · [2](https://news.ycombinator.com/item?id=46500539) · [3](https://news.ycombinator.com/item?id=49383467)
- **Popularity:** 271 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “This is an experimental extension for DuckDB that adds indexing support to accelerate Vector Similarity Search using DuckDB's new fixed-size ARRAY type added in version v0.10.0.” “This extension is based on the usearch library and serves as a proof of concept for providing a custom index type, in this case a HNSW index, from within an extension and exposing it to DuckDB.” [source](https://github.com/duckdb/duckdb-vss)
- **Discussions that name it:** [1](https://github.com/duckdb/duckdb-vss/issues/16) · [2](https://github.com/duckdb/duckdb-vss/issues/19) · [3](https://github.com/duckdb/duckdb-vss/issues/81) · [4](https://github.com/duckdb/duckdb-vss/issues/37)

### FAISS

**library** · by Meta (FAIR) · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, amd · licence: MIT · released 2017-02 · active

- **What it does:** C++ library with Python bindings for exact and approximate nearest-neighbour search: flat, IVF, product-quantised, scalar-quantised, HNSW and NSG indexes, with optional GPU backends (CUDA, ROCm, NVIDIA cuVS).
- **Good at:** The widest menu of index and compression types, billion-scale compressed search in RAM, GPU acceleration, and being the reference everything else is compared with.
- **Weak at:** It is a library, not a database: no metadata filtering, persistence or document store, so you manage ids and payloads yourself. The HNSW index does not support removing vectors.
- **What people say:** In the Ask HN local-RAG thread the common pattern is faiss-cpu with pickle for small corpora. Another HN reply in the same thread warns that keeping vectors in faiss and text in SQLite can silently drift out of sync when chunks change but ids do not.
- **Links:** [Repo](https://github.com/facebookresearch/faiss) · [Home](https://github.com/facebookresearch/faiss/wiki/Faiss-indexes)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46616529)
- **Popularity:** 42,011 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Faiss is a library for efficient similarity search and clustering of dense vectors.” [source](https://github.com/facebookresearch/faiss)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Faiss contains several methods for similarity search.” [source](https://github.com/facebookresearch/faiss)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50733451)

### hnswlib

**library** · by nmslib community (Yury Malkov and contributors) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2017-07 · maintained

- **What it does:** Header-only C++ implementation of HNSW with Python bindings: incremental adds, mark-as-deleted, label filters, save/load, multithreaded queries.
- **Good at:** Small, dependency-free, simple API, and a long-standing default inside other tools (Chroma started on it and Voyager is a fork).
- **Weak at:** All in RAM. Python wheels have a history of failing to build on some platforms. Release cadence is slow and filtering from Python is limited by the GIL.
- **What people say:** The most-commented issues are about pip install failing to build wheels (missing C++ build tools, old Python versions). Third-party trackers rate releases as inactive, while the repository still receives commits.
- **Links:** [Repo](https://github.com/nmslib/hnswlib)
- **Discussion:** [1](https://github.com/nmslib/hnswlib/issues/442)
- **Popularity:** 5,375 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47024103)

### LanceDB

**library** · by LanceDB · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2023-02 · active

- **What it does:** Embedded, in-process retrieval library on the Lance columnar format: vector, full-text and SQL queries over data on local disk or object storage, with Python, TypeScript and Rust SDKs.
- **Good at:** No server to run, versioned tables, multimodal data alongside vectors, hybrid search with RRF as the default fusion, and integrations with LangChain, LlamaIndex, Pandas and DuckDB.
- **Weak at:** Enterprise features (distributed search) are commercial. Release tags move quickly (0.43 betas at the time of writing).
- **What people say:** Used by local RAG projects named in the Ask HN thread (haiku.rag, an Ollama plus nomic-embed-text demo, Kiln). An independent GitHub study found LanceDB faster for vector search and Elasticsearch faster for full-text.
- **Links:** [Repo](https://github.com/lancedb/lancedb) · [Home](https://docs.lancedb.com/search/hybrid-search)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46616529)
- **Popularity:** 12,027 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “LanceDB is designed for fast, scalable, and production-ready vector search.” [source](https://github.com/lancedb/lancedb)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49924724) · [2](https://news.ycombinator.com/item?id=50087011)

### Milvus Lite

**library** · by Zilliz (Milvus project) · memory need unknown · runs on cpu, apple · licence: Apache-2.0 · released 2026-05 · active

- **What it does:** The lightweight local edition of the Milvus vector database, published on PyPI and described there as intended for local development and testing. Its 3.0 line began in May 2026, and the 3.2 line was current on PyPI at the time of writing.
- **Good at:** Local development and testing without running a Milvus cluster.
- **Weak at:** Its PyPI description positions it for development and testing rather than large production clusters, which need the full Milvus deployment.
- **What people say:** Commenters describe Milvus Lite as an in-process, SQLite-like option that is easy to run locally, including with LlamaIndex.
- **Links:** [Repo](https://github.com/milvus-io/milvus-lite) · [Home](https://pypi.org/project/milvus-lite/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=37771042) · [2](https://news.ycombinator.com/item?id=40535007)

### NextPlaid and fast-plaid

**tool-app** · by LightOn · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 (NextPlaid); MIT (fast-plaid) · released 2026-01 · active

- **What it does:** Local multi-vector (ColBERT-style) search: fast-plaid is the PLAID engine, NextPlaid adds a REST server with memory-mapped incremental indexes, optional 2- or 4-bit product quantisation and bundled ONNX encoders, and ColGREP is a code-search CLI built on it.
- **Good at:** Late-interaction search without a separate inference server, small RAM footprint because indexes are paged from disk, and agent integrations for Claude Code, Codex and others.
- **Weak at:** Young project; some agent integrations are marked basic, and multi-vector indexes are still larger than single-vector ones.
- **What people say:** Contributors have been adding Windows CUDA support to the colgrep code-search CLI and tuning its GPU batching. Recent work adds an asymmetric residual scoring option that speeds up rescoring without changing retrieval quality.
- **Links:** [Repo](https://github.com/lightonai/next-plaid) · [Home](https://github.com/lightonai/fast-plaid)
- **Discussion:** [1](https://github.com/lightonai/next-plaid/pull/36) · [2](https://github.com/lightonai/next-plaid/pull/169)
- **Popularity:** 627 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/lightonai/next-plaid/pull/67)

### pgvector

**library** · by Andrew Kane and contributors · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: PostgreSQL License · released 2021-04 · active

- **What it does:** Postgres extension adding vector, halfvec, bit and sparsevec types with HNSW and IVFFlat indexes, exact search, and iterative index scans so filtered queries keep scanning until enough rows are found.
- **Good at:** Vectors next to relational data with joins, transactions and ordinary backups; works with Postgres full-text search for hybrid queries; half-precision and bit indexes cut size.
- **Weak at:** HNSW indexes want to fit in RAM and slow down when paged from disk; builds need enough maintenance memory, and Docker's small default shared memory trips parallel builds. Approximate indexes filter after the scan unless iterative scans are on.
- **What people say:** Recommended when you already run Postgres and want to avoid a second database; used with docling and Ollama in several HN replies. The most-discussed issues are raising the indexable dimension limit and filtered-query behaviour (iterative scans).
- **Links:** [Repo](https://github.com/pgvector/pgvector)
- **Discussion:** [1](https://github.com/pgvector/pgvector/issues/678) · [2](https://news.ycombinator.com/item?id=46616529)
- **Popularity:** 23,907 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “By default, pgvector performs exact nearest neighbor search, which provides perfect recall.” [source](https://github.com/pgvector/pgvector)
- **When to use it, from the project's page** (picked by a model, not rewritten): “You can add an index to use approximate nearest neighbor search, which trades some recall for speed.” [source](https://github.com/pgvector/pgvector)
- **Discussions that name it:** [1](https://github.com/pgvector/pgvector/issues/259) · [2](https://github.com/pgvector/pgvector/issues/54)

### pgvectorscale

**library** · by Timescale · needs about 1 GB of memory (estimate) · runs on cpu · licence: PostgreSQL License · released 2023-07 · maintained

- **What it does:** Postgres extension that adds a DiskANN-style streaming index with statistical binary quantisation on top of pgvector.
- **Good at:** Larger-than-RAM vector sets inside Postgres with lower memory pressure than in-memory HNSW.
- **Weak at:** Postgres only, and the headline comparisons with Qdrant come from Timescale's own benchmarks.
- **What people say:** One commenter says their team uses it. Its author said its recall was unpredictable, which led to a partition-based successor index, and another commenter calls it unmaintained.
- **Links:** [Repo](https://github.com/timescale/pgvectorscale)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50093878) · [2](https://news.ycombinator.com/item?id=50090761) · [3](https://news.ycombinator.com/item?id=50090420)
- **Popularity:** 3,173 GitHub stars · licence on record: PostgreSQL

### PISA

**library** · by PISA engine contributors (academic) · needs about 2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2018-09 · maintained

- **What it does:** C++ text search engine for large collections built for efficiency research, with many index-compression methods (such as partitioned Elias-Fano) and dynamic-pruning query processors.
- **Good at:** Fast, compact inverted-index retrieval used as the baseline engine for BM25 and learned-sparse efficiency studies.
- **Weak at:** A research tool: command-line pipeline, little packaging for application developers, and its page does not mention learned-sparse support explicitly.
- **Research note (no link, unverified):** Cited in efficiency papers.
- **Links:** [Repo](https://github.com/pisa-engine/pisa)
- **Popularity:** 1,064 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “PISA is a text search engine able to run on large-scale collections of documents.” [source](https://github.com/pisa-engine/pisa)
- **Discussions that name it:** [1](https://github.com/pisa-engine/pisa/pull/624) · [2](https://github.com/pisa-engine/pisa/pull/429)

### Qdrant

**tool-app** · by Qdrant · needs about 0.5 GB of memory (estimate) · runs on cpu, apple · licence: Apache-2.0 · released 2020-05 · active

- **What it does:** Rust vector search engine with payload filtering, dense, sparse and multi-vector (ColBERT-style) fields, hybrid fusion, scalar, product, binary and TurboQuant compression, and an in-process Edge mode.
- **Good at:** Filtered search, strong memory control (compressed vectors in RAM, originals on disk), and one engine for dense, sparse and late-interaction queries.
- **Weak at:** A separate service to run (Docker, volume, monitoring), and the default container has no authentication and listens on all interfaces.
- **What people say:** Praised in forum comments for performance and for running locally in memory or on a directory, similar to SQLite; one HN user wires it to a personal-documents MCP server. Docker's tiny default /dev/shm is a known gotcha during large index builds.
- **Links:** [Repo](https://github.com/qdrant/qdrant) · [Home](https://qdrant.tech/documentation/guides/quantization/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46616529)
- **Popularity:** 35,864 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Qdrant (read: _quadrant_) is a vector similarity search engine and vector database.” “It provides a production-ready service with a convenient API to store, search, and manage points—vectors with an additional payload.” [source](https://github.com/qdrant/qdrant)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50728256) · [2](https://news.ycombinator.com/item?id=50725631) · [3](https://news.ycombinator.com/item?id=50725456) · [4](https://github.com/qdrant/qdrant/pull/6635) · [5](https://github.com/qdrant/qdrant/pull/2315) · [6](https://github.com/qdrant/qdrant/pull/8143)

### ScaNN

**library** · by Google Research · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2019 · maintained

- **What it does:** Approximate nearest-neighbour search library using anisotropic vector quantisation with partitioning and re-scoring, shipped inside the google-research repository.
- **Good at:** Fast CPU maximum-inner-product search with compact codes.
- **Weak at:** Lives inside a very large research monorepo with fewer ecosystem integrations than FAISS or hnswlib, and the research did not open its page, so details are from general knowledge.
- **Research note (no link, unverified):** Usually cited in benchmark and comparison lists rather than in hands-on local-RAG threads.
- **Links:** [Repo](https://github.com/google-research/google-research)
- **Popularity:** 39,634 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/google-research/google-research/issues/779)

### Seismic

**library** · by Bruch, Nardini, Rulli and Venturini (ISTI-CNR, TusKANNy) · needs about 2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2024-04 · active

- **What it does:** Rust search engine with Python bindings for learned sparse embeddings (SPLADE-style), organising inverted lists into geometric blocks with summary vectors and checking candidates against a forward index.
- **Good at:** Approximate retrieval over learned sparse vectors at very low latency on one CPU thread, with a packed variant to save memory.
- **Weak at:** Approximate by design, small user base, and the PyPI package name differs from the project name (pyseismic-lsr).
- **Research note (no link, unverified):** Referenced in the research literature and by sparse-retrieval practitioners.
- **Links:** [Repo](https://github.com/TusKANNy/seismic) · [Paper](https://arxiv.org/abs/2404.18812v1)
- **Popularity:** 144 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Seismic is a fast and lightweight search engine for learned sparse embeddings, written in Rust with Python bindings.” “Seismic is an approximate algorithm designed for high-performance retrieval over learned sparse representations.” [source](https://github.com/TusKANNy/seismic)
- **Discussions that name it:** [1](https://github.com/tusKANNy/seismic/issues/6) · [2](https://github.com/tusKANNy/seismic/issues/9) · [3](https://github.com/tusKANNy/seismic/issues/11) · [4](https://github.com/tusKANNy/seismic/issues/4)

### sqlite-vec

**library** · by Alex Garcia (asg017), sponsored by Mozilla Builders and others · needs about 50 MB of memory (estimate) · runs on cpu, apple, phone, browser · licence: Apache-2.0 OR MIT · released 2024-04 · maintained

- **What it does:** Pure-C, dependency-free SQLite extension that stores float, int8 and binary vectors in vec0 virtual tables and runs KNN queries in SQL, next to ordinary tables and FTS5 full-text indexes.
- **Good at:** The lowest-friction start for single-user local RAG: one extension, one file, runs on Linux, macOS, Windows, Raspberry Pi and WASM, and combines naturally with FTS5 for hybrid search.
- **Weak at:** Pre-v1 (expect breaking changes) and brute-force scanning in the stable releases, so it suits tens to hundreds of thousands of vectors rather than millions. Approximate-index code exists in the repo but only ships in alpha builds.
- **What people say:** Frequently named as the go-to for small local setups (SQLite plus vec0 plus FTS5). A 2025 issue asked whether the project was abandoned after a long quiet stretch; the reply pointed to the maintainer's Discord saying a release was coming, and a 2026 release series followed. A community fork exists adding distance constraints.
- **Links:** [Repo](https://github.com/asg017/sqlite-vec) · [Home](https://alexgarcia.xyz/blog/2024/sqlite-vec-hybrid-search/index.html)
- **Discussion:** [1](https://github.com/asg017/sqlite-vec/issues/226) · [2](https://news.ycombinator.com/item?id=46616529)
- **Popularity:** 8,293 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50116702) · [2](https://news.ycombinator.com/item?id=50088087) · [3](https://github.com/asg017/sqlite-vec/issues/13) · [4](https://github.com/asg017/sqlite-vec/issues/25)

### sqlite-vector

**library** · by SQLite Cloud (sqliteai) · needs about 50 MB of memory (estimate) · runs on cpu, apple, phone, browser · licence: Apache-2.0 · released 2025-04 · active

- **What it does:** SQLite extension that keeps vectors as plain BLOB columns in ordinary tables and scans them through a compact quantised copy (int8, uint8, 1-bit, or low-bit TURBO modes), so there is no index to build or rebuild when rows change.
- **Good at:** No preindexing, updates need no rebuild, default memory use is small, and prebuilt binaries cover iOS, Android, Windows, Linux, macOS and WASM.
- **Weak at:** Still a scan, so cost grows with row count. Its own benchmark uses random data, which the page itself calls a worst case. Younger and less widely used than sqlite-vec.
- **What people say:** One HN user reports good success with it for SQLite semantic search when they want an off-the-shelf option, and another says it is better than sqlite-vec. A GitHub issue reports random failures when quantize runs from concurrent HTTP requests, raising a thread-safety question.
- **Links:** [Repo](https://github.com/sqliteai/sqlite-vector)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47048947) · [2](https://news.ycombinator.com/item?id=47873027) · [3](https://news.ycombinator.com/item?id=49512238) · [4](https://github.com/sqliteai/sqlite-vector/issues/25)
- **Popularity:** 1,230 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “SQLite Vector is a cross-platform, ultra-efficient SQLite extension that brings vector search capabilities to your embedded database.” [source](https://github.com/sqliteai/sqlite-vector)
- **Discussions that name it:** [1](https://github.com/sqliteai/sqlite-vector/issues/7) · [2](https://github.com/sqliteai/sqlite-vector/issues/29) · [3](https://github.com/sqliteai/sqlite-vector/issues/10) · [4](https://github.com/sqliteai/sqlite-vector/issues/52)

### USearch

**library** · by Unum Cloud · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2023-02 · active

- **What it does:** Compact HNSW-style proximity-graph index with a C ABI and bindings for around fourteen languages, storing vectors as f32, bf16, i8 or packed bits, with user-defined metrics and a disk-resident (NVMe) mode.
- **Good at:** Tiny dependency-free build, low-precision storage, many language bindings, and use inside other databases (it is named as a backend by ClickHouse and DuckDB among others).
- **Weak at:** Fewer index families than FAISS (no IVF), and the speed claims on its own pages are the authors' own measurements.
- **What people say:** Mentioned in the Ask HN local-RAG thread as an embedded vector store people drop in. A paper from a competing embedded-search project reported hnswlib as faster and more accurate than USearch in one single-core test, so benchmark on your own data.
- **Links:** [Repo](https://github.com/unum-cloud/usearch) · [Paper](https://arxiv.org/pdf/2606.19458)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46616529)
- **Popularity:** 4,413 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “USearch is an open-source proximity-graph index for nearest-neighbor search over dense vectors, sequences, shapes & geospatial sets.” [source](https://github.com/unum-cloud/usearch)
- **Discussions that name it:** [1](https://github.com/unum-cloud/USearch/issues/377) · [2](https://github.com/unum-cloud/USearch/issues/405) · [3](https://github.com/unum-cloud/USearch/issues/439)

### vec1 (SQLite official vector module)

**library** · by SQLite project · needs about 50 MB of memory (estimate) · runs on cpu · licence: SQLite public-domain blessing (check the project page) · released 2026 · active

- **What it does:** A vector-search module documented on sqlite.org that, per its description, uses an inverted-file index with asymmetric distance computation and optimised product quantisation.
- **Good at:** Official home and the SQLite team's stability record; a compressed approximate index rather than a brute-force scan.
- **Weak at:** Very new, thinly documented outside sqlite.org, and the research could only see a search-result summary of the page, so treat the details as unverified.
- **Research note (no link, unverified):** Appeared next to sqlite-vec and sqlite-vector in search results for SQLite vector search.
- **Links:** [Home](https://sqlite.org/vec1/doc/trunk/doc/vec1.md)

### Voyager

**library** · by Spotify · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2023-04 · active

- **What it does:** HNSW nearest-neighbour library derived from hnswlib with Python and Java bindings that share an index format; used in production at Spotify.
- **Good at:** Easy install (pip), cross-language index compatibility, battle-tested at music-recommendation scale.
- **Weak at:** In-memory only, Windows support is x86-64 only, and free-threaded Python builds are not supported yet.
- **Research note (no link, unverified):** Mentioned as the hnswlib descendant with a friendlier API.
- **Links:** [Repo](https://github.com/spotify/voyager)
- **Popularity:** 1,612 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/spotify/voyager/pull/61) · [2](https://github.com/spotify/voyager/issues/106)

### zvec

**library** · by Alibaba (zvec project) · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** A vector database engine with a native C++ backend and Python bindings, published on PyPI by the zvec project. It is a library-level engine that a local application can call directly.
- **Good at:** Installs with pip and offers a native C++ core behind a Python interface.
- **Weak at:** Short public release history, since the first PyPI release dates from April 2026, so it has less track record than the long-established engines in this category.
- **What people say:** One commenter suggests it as a good fit for a local corpus, since it runs in-process with no separate server.
- **Links:** [Repo](https://github.com/alibaba/zvec) · [Home](https://zvec.org)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48681548)

### sqlite-vss

**library** · by Alex Garcia (asg017) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2023-01 · superseded

- **What it does:** Earlier SQLite vector extension built on Faiss; replaced by the author's own sqlite-vec.
- **Good at:** Gave SQLite users approximate search through Faiss indexes before sqlite-vec existed.
- **Weak at:** Last commit in May 2024, depends on Faiss which made builds and portability painful, and the author moved on to sqlite-vec.
- **Research note (no link, unverified):** Mostly referenced as the thing sqlite-vec replaced.
- **Links:** [Repo](https://github.com/asg017/sqlite-vss)
- **Popularity:** 2,007 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44119387) · [2](https://github.com/asg017/sqlite-vss/issues/98)

## Where to watch

- github.com/unum-cloud/usearch
- github.com/asg017/sqlite-vec and sqlite.org/vec1
- github.com/lancedb/lancedb
- github.com/qdrant/qdrant releases
- github.com/pgvector/pgvector
- github.com/microsoft/DiskANN
- r/LocalLLaMA and r/selfhosted RAG threads
- Ask HN local-RAG threads
