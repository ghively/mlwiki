# Retrieval & embeddings

21 categories · 404 entries · [all families](../README.md)

| Category | Entries | Maturity | What it does |
|---|---|---|---|
| [Vector indexes and local vector databases](vector-indexes-and-local-vector-databases.md) | 23 | mature | Store embedding vectors (dense, sparse or multi-vector) and return the nearest ones to a query quickly, either as an in-process library or as a small database. |
| [Text embeddings](text-embeddings.md) | 49 | mature | Turns a piece of text into a list of numbers so that texts with similar meaning land close together and can be found by distance. |
| [Rerankers](rerankers.md) | 26 | mature | Reads a query together with each candidate result and re-sorts the shortlist so the best match comes first. |
| [Multimodal embeddings (text + image + audio)](multimodal-embeddings-text-image-audio.md) | 18 | moving-fast | Maps text, images, audio and sometimes video into one shared vector space so a text query can retrieve a photo, clip or page, or the reverse. |
| [Visual document retrieval](visual-document-retrieval.md) | 27 | moving-fast | Find the right page of a PDF, slide deck or scan from a text question by embedding the page image directly, with no OCR step. |
| [Hybrid search fusion](hybrid-search-fusion.md) | 17 | mature | Combine keyword (BM25) ranking and dense or sparse vector ranking into one result list, using rank-based or score-based fusion. |
| [Embedding compression](embedding-compression.md) | 12 | moving-fast | Shrink stored embeddings or the indexes over them by truncating dimensions, using fewer bits per value, quantising with codebooks, or collapsing many vectors into one. |
| [Embedding fine-tuning and distillation toolkits](embedding-fine-tuning-and-distillation-toolkits.md) | 10 | moving-fast | Train, adapt or shrink embedding, reranker and late-interaction models on your own domain or language, including distilling them into tiny lookup-table models. |
| [Language-specific retrieval models](language-specific-retrieval-models.md) | 25 | moving-fast | Embedding and reranking models trained for one language or script so they retrieve better than generic multilingual models in that language. |
| [Tool and skill retrieval for agents](tool-and-skill-retrieval-for-agents.md) | 17 | early | Pick the few tools, MCP servers or skills relevant to a request out of a large catalogue, so the agent loads only those into context. |
| [Knowledge-graph embeddings and link prediction](knowledge-graph-embeddings-and-link-prediction.md) | 10 | mature | Learn vectors or graph-neural-network scorers for the entities and relations of a knowledge graph so that missing links (head, relation, tail) can be predicted. |
| [Learning-to-rank and personalised reranking](learning-to-rank-and-personalised-reranking.md) | 14 | mature | Train a model, usually boosted trees, to re-order search or recommendation candidates using features and relevance labels or click logs, optionally personalised per user. |
| [Static (lookup-table) embeddings](static-lookup-table-embeddings.md) | 12 | moving-fast | Produces text vectors by looking up and averaging pre-computed token vectors, with no transformer run at inference, so it is hundreds of times faster than a normal embedder. |
| [Code embeddings and code search](code-embeddings-and-code-search.md) | 15 | moving-fast | Finds code snippets, functions and files from a natural-language question or from other code, by meaning rather than by exact words. |
| [Late-interaction retrieval (ColBERT)](late-interaction-retrieval-colbert.md) | 20 | moving-fast | Stores one small vector per token and scores a query against a document by matching each query token to its best document token (MaxSim), giving sharper search than one vector per document. |
| [Learned sparse and lexical retrieval](learned-sparse-and-lexical-retrieval.md) | 6 | mature | Matches queries to documents by weighted keywords: classic BM25 scoring, or neural models (SPLADE-style) that expand text into weighted vocabulary terms stored in an ordinary inverted index. |
| [Sparse retrieval encoders](sparse-retrieval-encoders.md) | 34 | moving-fast | Turn text into weighted keyword vectors (often with learned term expansion) that live in an ordinary inverted index, so you get meaning-aware matching with keyword-search infrastructure. |
| [Music and audio embeddings / similarity](music-and-audio-embeddings-similarity.md) | 20 | moving-fast | Map audio clips or whole songs to vectors so similar sounds, genres, moods or text descriptions land near each other. |
| [Command-line embeddings](command-line-embeddings.md) | 8 | early | Embed shell and operating-system command lines so that commands doing the same thing but written differently land close together. |
| [Graph ML and graph foundation models](graph-ml-and-graph-foundation-models.md) | 18 | research-only | Learn from data shaped like networks (nodes and edges) such as knowledge graphs, social graphs, citation graphs and tabular data with relations, and analyse graphs with classic algorithms. |
| [3D point-cloud encoders](3d-point-cloud-encoders.md) | 23 | research-only | Turn 3D scans (points from lidar, depth cameras or photogrammetry) into features for classification, segmentation, detection and retrieval. |
