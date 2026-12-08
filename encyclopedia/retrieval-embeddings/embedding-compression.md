# Embedding compression

*Family: [Retrieval & embeddings](README.md) · 12 entries · maturity: moving-fast · researched 2026-12-02*

Shrink stored embeddings or the indexes over them by truncating dimensions, using fewer bits per value, quantising with codebooks, or collapsing many vectors into one.

**Uses:** fitting millions of vectors into laptop RAM; cheaper and faster vector search; keeping a quantised copy in RAM and originals on disk; making late-interaction retrieval practical

## State of play

The standard recipe is a quantised first pass plus a full-precision rescoring pass: 8-bit scalar quantisation gives about four times smaller vectors with little loss, and binary quantisation about thirty-two times, if you rescore. Matryoshka-trained models let you cut a vector to a leading prefix, and many recent embedders ship with it. Newer data-oblivious quantisers (RaBitQ, TurboQuant) with error guarantees have moved from papers into engines such as Qdrant, FAISS, DiskANN and Lucene. MUVERA turns multi-vector sets into single fixed-size vectors so ordinary vector indexes can search them. How well a given model survives binary quantisation varies a lot, and one model in the original embedding-quantisation study fell far behind, so test each model.

## What's still missing

No standard way to know in advance whether a given embedding model survives binary or very low-bit quantisation; practitioners have to measure per model and per corpus.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Embedding quantization in sentence-transformers (binary and int8)](#embedding-quantization-in-sentence-transformers-binary-and-int8) | library | 0.1 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [FAISS product, scalar and binary quantisation (PQ, OPQ, SQ, IVFPQ)](#faiss-product-scalar-and-binary-quantisation-pq-opq-sq-ivfpq) | library | 0.1 GB | ≤16 GB | cpu, nvidia, amd | MIT | active |
| [LEANN](#leann) | tool-app | 2 GB | ≤16 GB | cpu, apple, nvidia | MIT | active |
| [Matryoshka Representation Learning (and sentence-transformers MatryoshkaLoss)](#matryoshka-representation-learning-and-sentence-transformers-matryoshkaloss) | classical-method | <1 MB | ≤16 GB | cpu, nvidia, apple, phone, browser | paper; MatryoshkaLoss is Apache-2.0 in sentence-transformers | active |
| [MUVERA (fixed-dimensional encodings)](#muvera-fixed-dimensional-encodings) | classical-method | 0.5 GB | ≤16 GB | cpu | Apache-2.0 (reference C++ in google/graph-mining, now archived) | active |
| [muvera-py](#muvera-py) | library | 1 GB | ≤16 GB | cpu | Apache-2.0 (per README) | maintained |
| [pgvector halfvec and bit types](#pgvector-halfvec-and-bit-types) | library | 0.5 GB | ≤16 GB | cpu | PostgreSQL License | active |
| [PLAID residual compression (ColBERT)](#plaid-residual-compression-colbert) | library | 1 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [Qdrant quantization (scalar, product, binary, 1.5/2-bit, TurboQuant)](#qdrant-quantization-scalar-product-binary-152-bit-turboquant) | tool-app | 0.5 GB | ≤16 GB | cpu, apple | Apache-2.0 | active |
| [RaBitQ and RaBitQ-Library](#rabitq-and-rabitq-library) | library | 0.1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [sqlite-vector quantised scans](#sqlite-vector-quantised-scans) | library | 50 MB | ≤16 GB | cpu, apple, phone, browser | Apache-2.0 | active |
| [TurboQuant](#turboquant) | classical-method | <1 MB | ≤16 GB | cpu, nvidia, apple, browser | paper (third-party implementations in Rust, Go, Swift and WASM have their own licences) | active |

## Entries

### Embedding quantization in sentence-transformers (binary and int8)

**library** · by Hugging Face, mixedbread.ai · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-03 · active

- **What it does:** quantize_embeddings turns float32 vectors into binary (about 32 times smaller, searched by Hamming distance) or int8 (about 4 times smaller, using calibration ranges), with a rescoring step against the full-precision query.
- **Good at:** Simple big memory cut and faster CPU search; the original blog showed a 41-million-text index in single-digit GB.
- **Weak at:** Binary needs rescoring for good quality and one tested model lost much more than the rest; int8 depends on the calibration set.
- **Research note (no link, unverified):** The blog advises testing every model. Qdrant, sqlite-vec, pgvector and USearch all adopted similar binary or int8 modes.
- **Links:** [Repo](https://github.com/huggingface/sentence-transformers) · [Home](https://huggingface.co/blog/embedding-quantization)
- **Popularity:** 19,334 GitHub stars · licence on record: Apache-2.0

### FAISS product, scalar and binary quantisation (PQ, OPQ, SQ, IVFPQ)

**library** · by Meta (FAIR) · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, amd · licence: MIT · released 2017-02 · active

- **What it does:** Splits vectors into sub-vectors and stores each as a short code (a 128-dimension float vector of 512 bytes can become 16 bytes), alongside scalar quantisers and binary codes; combined with IVF or HNSW.
- **Good at:** Compression ratios of tens to hundreds with an index that never keeps raw vectors, the basis of billion-scale RAM search.
- **Weak at:** Training the codebook needs representative data and tuning, and recall drops are larger than with rescored scalar or binary schemes.
- **What people say:** Recent contributor work adds GPU and other hardware paths to FAISS, including ROCm support, a move from RAFT to cuVS, an Intel ScalableVectorSearch index, and a RaBitQ fast-scan index.
- **Links:** [Repo](https://github.com/facebookresearch/faiss) · [Home](https://github.com/facebookresearch/faiss/wiki/Faiss-indexes)
- **Discussion:** [1](https://github.com/facebookresearch/faiss/pull/3462) · [2](https://github.com/facebookresearch/faiss/pull/3549) · [3](https://github.com/facebookresearch/faiss/pull/4548)
- **Popularity:** 42,011 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Faiss is a library for efficient similarity search and clustering of dense vectors.” [source](https://github.com/facebookresearch/faiss)
- **Discussions that name it:** [1](https://github.com/facebookresearch/faiss/pull/4595)

### LEANN

**tool-app** · by Yichuan Wang and collaborators (UC Berkeley and others) · needs about 2 GB of memory (estimate) · runs on cpu, apple, nvidia · licence: MIT · released 2025-06 · active

- **What it does:** Personal-device RAG index that stores a pruned graph instead of all embeddings and recomputes embeddings only for nodes visited during a search.
- **Good at:** Very small indexes for email, browser history, chat exports and code, with a Claude Code MCP server.
- **Weak at:** Recomputation costs query-time compute, some personal-data connectors are macOS-only, and the DiskANN backend needs a source build.
- **Research note (no link, unverified):** Popular on GitHub with a large star count; its README flags that cloud embedding providers send data off the device.
- **Links:** [Repo](https://github.com/StarTrail-org/LEANN) · [Paper](https://arxiv.org/abs/2506.08276)
- **Popularity:** 13,852 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/StarTrail-org/LEANN/pull/103) · [2](https://github.com/StarTrail-org/LEANN/pull/58)

### Matryoshka Representation Learning (and sentence-transformers MatryoshkaLoss)

**classical-method** · by Kusupati et al. (University of Washington, Google); sentence-transformers · needs about <1 MB of memory (estimate) · runs on cpu, nvidia, apple, phone, browser · licence: paper; MatryoshkaLoss is Apache-2.0 in sentence-transformers · released 2022-05 · active

- **What it does:** Trains an embedding so its leading dimensions are useful on their own; at inference you truncate to 64, 128, 256 and so on, and pay only for the stored vector.
- **Good at:** Cheap storage and search at lower dimension, shortlist-then-rerank with full vectors, and easy fine-tuning by wrapping a base loss.
- **Weak at:** Only helps models trained for it, saves storage rather than model compute, and truncated vectors need normalising again for cosine.
- **What people say:** Practitioners cite Matryoshka embeddings as a cheap way to cut storage: truncating a vector to a shorter prefix, as offered by Gemini's output_dimensionality parameter and OpenAI's shortened embeddings, keeps much of the quality. One author compared it against quantization for RAG storage costs.
- **Links:** [Paper](https://arxiv.org/abs/2205.13147) · [Home](https://sbert.net/examples/sentence_transformer/training/matryoshka/README.html)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47350946) · [2](https://news.ycombinator.com/item?id=44747991) · [3](https://news.ycombinator.com/item?id=39213959) · [4](https://news.ycombinator.com/item?id=42713483)

### MUVERA (fixed-dimensional encodings)

**classical-method** · by Google Research (Dhulipala, Hadian, Jayaram, Lee, Mirrokni) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 (reference C++ in google/graph-mining, now archived) · released 2024-05 · active

- **What it does:** Encodes a set of token vectors (queries and documents) into one fixed-size vector whose dot product approximates multi-vector similarity, so ordinary single-vector ANN indexes can retrieve candidates for ColBERT-style models.
- **Good at:** Makes multi-vector retrieval fit standard vector databases with far lower latency.
- **Weak at:** Approximate and produces large encodings by default (hundreds of thousands of dimensions in the Python port's example unless projected); candidates still need exact multi-vector rescoring.
- **Research note (no link, unverified):** Weaviate, Qdrant and others added support; the paper was revised in 2026.
- **Links:** [Repo](https://github.com/google/graph-mining) · [Paper](https://arxiv.org/abs/2405.19504)
- **Popularity:** 751 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44641885) · [2](https://news.ycombinator.com/item?id=44387617) · [3](https://news.ycombinator.com/item?id=44640376)

### muvera-py

**library** · by Sionic AI · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 (per README) · released 2025 · maintained

- **What it does:** Unofficial Python port of MUVERA that turns multi-vector embeddings into fixed-dimensional encodings using SimHash partitioning.
- **Good at:** Lets you try MUVERA on your own ColBERT outputs without compiling the C++ code.
- **Weak at:** Small project; indexing was slow in its example, recall fell relative to native ColBERT, and parts of the guide are pseudocode.
- **Research note (no link, unverified):** Most visible Python implementation by stars among several community ports (Rust and others).
- **Links:** [Repo](https://github.com/sionic-ai/muvera-py) · [Paper](https://arxiv.org/pdf/2405.19504)
- **Popularity:** 424 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “FDE transforms multiple vectors into a single fixed-size vector while preserving the similarity relationships.” [source](https://github.com/sionic-ai/muvera-py)

### pgvector halfvec and bit types

**library** · by pgvector · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: PostgreSQL License · released 2024 · active

- **What it does:** Half-precision and 1-bit column types with HNSW and IVFFlat support, so index size drops without leaving Postgres.
- **Good at:** Quantised storage and binary re-ranking patterns inside SQL.
- **Weak at:** You manage the rescoring query yourself.
- **What people say:** Users ask for pgvector's HNSW to filter well, since a restrictive filter can leave too few results after the index scan; contributors have worked on iterative and streaming index scans to address this. A commenter highlighted halfvec and bit types as a way to shrink index size, and an issue questions the 2000-dimension cap on HNSW and IVFFlat.
- **Links:** [Repo](https://github.com/pgvector/pgvector)
- **Discussion:** [1](https://github.com/pgvector/pgvector/issues/259) · [2](https://github.com/pgvector/pgvector/pull/282) · [3](https://github.com/pgvector/pgvector/issues/678) · [4](https://github.com/pgvector/pgvector/issues/461) · [5](https://news.ycombinator.com/item?id=40021662)
- **Popularity:** 23,907 GitHub stars

### PLAID residual compression (ColBERT)

**library** · by Stanford Future Data Systems · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2020-05 · maintained

- **What it does:** ColBERTv2 stores each token vector as a centroid id plus a few-bit residual, and PLAID searches centroid interactions first.
- **Good at:** The original way to make late-interaction indexes practical in disk and RAM.
- **Weak at:** Stanford repository last pushed October 2025; newer engines (fast-plaid, NextPlaid) reimplement it.
- **Research note (no link, unverified):** Superseded in practice by faster reimplementations.
- **Links:** [Repo](https://github.com/stanford-futuredata/ColBERT)
- **Popularity:** 3,966 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/stanford-futuredata/ColBERT/issues/81) · [2](https://github.com/stanford-futuredata/ColBERT/issues/38) · [3](https://github.com/stanford-futuredata/ColBERT/issues/73)

### Qdrant quantization (scalar, product, binary, 1.5/2-bit, TurboQuant)

**tool-app** · by Qdrant · needs about 0.5 GB of memory (estimate) · runs on cpu, apple · licence: Apache-2.0 · released 2023 · active

- **What it does:** Per-collection quantisation of stored vectors with oversampling and rescoring, keeping compressed copies in RAM and optional originals on disk; options go from about 4 times to about 64 times smaller.
- **Good at:** Clear guidance by target ratio, asymmetric binary-store with 8-bit queries, and 2-bit variants for small vectors.
- **Weak at:** Rescoring from disk adds reads; product quantisation is slower and less accurate.
- **What people say:** Qdrant staff say they run billions of vectors across clusters and recommend starting with existing infrastructure before adopting a dedicated vector store. A developer building a competing tool said Qdrant's quantization support made it the fairer comparison point.
- **Links:** [Home](https://qdrant.tech/documentation/guides/quantization/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=37245682) · [2](https://news.ycombinator.com/item?id=38420931) · [3](https://news.ycombinator.com/item?id=41605480)

### RaBitQ and RaBitQ-Library

**library** · by NTU VectorDB group (Jianyang Gao, Cheng Long and others) · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-04 · active

- **What it does:** Encodes vectors as compact 1 to 9-bit codes with a theoretical error bound on distance estimates, packaged with IVF-RaBitQ and HNSW-RaBitQ indexes.
- **Good at:** Error-bounded estimates at tiny code sizes, and broad adoption of the technique across engines (Milvus, FAISS, cuVS, DiskANN, Lucene, Qdrant, LanceDB and others per its page).
- **Weak at:** Research-grade library with a narrow API; most users meet it inside another engine.
- **What people say:** Requests on the RaBitQ-Library tracker ask for Windows and macOS builds and for AVX256 support, since Extended RaBitQ currently needs AVX512. Contributors have added Rust bindings and a Python quantisation module so codes can be stored in other systems.
- **Links:** [Repo](https://github.com/VectorDB-NTU/RaBitQ-Library)
- **Discussion:** [1](https://github.com/VectorDB-NTU/RaBitQ-Library/issues/110) · [2](https://github.com/VectorDB-NTU/RaBitQ-Library/issues/28) · [3](https://github.com/VectorDB-NTU/RaBitQ-Library/pull/15) · [4](https://github.com/VectorDB-NTU/RaBitQ-Library/pull/210)
- **Popularity:** 298 GitHub stars · licence on record: Apache-2.0

### sqlite-vector quantised scans

**library** · by SQLite Cloud · needs about 50 MB of memory (estimate) · runs on cpu, apple, phone, browser · licence: Apache-2.0 · released 2025-04 · active

- **What it does:** vector_quantize() builds a compact copy (uint8, int8, 1-bit or 2 to 4-bit TURBO modes) that scans read instead of raw vectors, with exact search still available.
- **Good at:** Compression without an index structure, on phones and in the browser too.
- **Weak at:** Scan cost still grows with row count; benchmark data is random vectors.
- **Research note (no link, unverified):** Few independent reports.
- **Links:** [Repo](https://github.com/sqliteai/sqlite-vector)
- **Popularity:** 1,230 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “SQLite Vector is a cross-platform, ultra-efficient SQLite extension that brings vector search capabilities to your embedded database.” [source](https://github.com/sqliteai/sqlite-vector)
- **Discussions that name it:** [1](https://github.com/sqliteai/sqlite-vector/issues/25) · [2](https://github.com/sqliteai/sqlite-vector/issues/7)

### TurboQuant

**classical-method** · by Google Research (Zandieh, Daliri, Hadian, Mirrokni) · needs about <1 MB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: paper (third-party implementations in Rust, Go, Swift and WASM have their own licences) · released 2025-04 · active

- **What it does:** Data-independent online quantiser: randomly rotates vectors, applies per-coordinate scalar quantisers, then adds a 1-bit residual correction to get unbiased inner-product estimates close to the theoretical limit.
- **Good at:** No training or codebook, usable at 1 to 8 bits per value, works as an online step as vectors arrive.
- **Weak at:** Handles the Manhattan (L1) metric poorly per Qdrant's guide; many implementations are small community ports.
- **What people say:** Local-inference users run TurboQuant-style KV cache quantization in a llama.cpp fork to fit very long contexts on older GPUs, with one reporting about 195k context on a 9B model. Another found they got better speed by disabling it when using multi-token prediction.
- **Links:** [Paper](https://arxiv.org/abs/2504.19874)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49952938) · [2](https://news.ycombinator.com/item?id=50129914) · [3](https://news.ycombinator.com/item?id=49496431)

## Where to watch

- arXiv cs.IR and cs.DB vector-quantisation papers
- Qdrant, FAISS and DiskANN release notes
- sentence-transformers release notes
- huggingface.co/blog (embedding quantization follow-ups)
