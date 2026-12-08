# Sparse retrieval encoders

*Family: [Retrieval & embeddings](README.md) · 34 entries · maturity: moving-fast · researched 2026-12-02*

Turn text into weighted keyword vectors (often with learned term expansion) that live in an ordinary inverted index, so you get meaning-aware matching with keyword-search infrastructure.

**Uses:** Hybrid search next to dense vectors in OpenSearch, Qdrant, Milvus, Elasticsearch-style engines; Explainable retrieval where you can see which terms matched; Cheap first-stage retrieval on CPU-only servers; Domain or language specific search where BM25 misses synonyms

## State of play

The English workhorses are still BERT-sized SPLADE-family models: NAVER's SPLADE-v3 and SPLADE++ are the reference but carry a non-commercial licence, while OpenSearch's neural-sparse v2/v3 line (Apache-2.0, 23M to 167M) and IBM's 30M Granite sparse are the commercially usable picks. The big 2025-2026 shift is inference-free sparse (queries are only tokenised and looked up, so no query-time model) and, at the other end, LLM-backbone sparse retrievers (SPLADE-Code 0.6B/8B, LACONIC 1B/3B/8B) plus sparse-autoencoder variants (SAE-SPLADE, SPLARE, MILCO). Sentence Transformers v5 added a SparseEncoder class, which made fine-tuning and publishing language-specific SPLADE models easy, so Korean, Polish, Japanese, French, Dutch and Portuguese models now exist. Qdrant's BM42 claim was publicly walked back by Qdrant itself after an evaluation bug, and miniCOIL is its more modest follow-up. Open problems: SPLADE trained on web data can lose to plain BM25 on out-of-domain corpora, tooling support lags (Hugging Face TEI cannot serve the v3 pooling), and many 2026 releases have unclear licences. Lexical baselines matter as much as the neural encoders: bm25s has largely replaced rank_bm25 in small Python stacks because it precomputes scores and can memory-map its index, and most sparse encoders are run beside BM25 rather than instead of it. Note that many naver SPLADE checkpoints are non-commercial, so Apache models (Splade_PP_en_v2, OpenSearch, Granite, Atto) are what commercial users reach for.

## What's still missing

No permissively licensed learned-sparse model that clearly beats SPLADE-v3 on English; SPLARE (NAVER, ICLR 2026) reports 2B and 7B sparse-autoencoder retrievers but I only found a third-party ONNX port, not the official weights. Elasticsearch ELSER is not included because its licence and distribution are not an open-weights release. Little independent evidence on out-of-domain behaviour.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Atto sparse embeddings (17M / 28M)](#atto-sparse-embeddings-17m--28m) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [BGE-M3 (sparse head)](#bge-m3-sparse-head) | neural-model | 1.2 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | maintained |
| [bm25s](#bm25s) | library | 0.1 GB | ≤16 GB | cpu, apple, browser | MIT | active |
| [FastEmbed](#fastembed) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Granite Embedding 30M Sparse](#granite-embedding-30m-sparse) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [japanese-splade-v2 and sae-splade-ja-30m](#japanese-splade-v2-and-sae-splade-ja-30m) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [KURE-Sparse-nano / splade-ko-v1 / PIXIE-Splade (v1.0, v1.5 and Preview, Korean+English)](#kure-sparse-nano--splade-ko-v1--pixie-splade-v10-v15-and-preview-koreanenglish) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [LACONIC (1B / 3B / 8B)](#laconic-1b--3b--8b) | neural-model | 2.5 GB | ≤16 GB | nvidia, cpu | not stated on the HF cards (Llama 3 base model terms probably apply; check) | active |
| [MILCO-650M](#milco-650m) | neural-model | 1.4 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [miniCOIL v1](#minicoil-v1) | neural-model | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [NeuML pubmedbert-base-splade](#neuml-pubmedbert-base-splade) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [OpenSearch neural-sparse asym-v1](#opensearch-neural-sparse-asym-v1) | neural-model | 0.7 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [OpenSearch neural-sparse doc-v2-mini](#opensearch-neural-sparse-doc-v2-mini) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 | maintained |
| [OpenSearch neural-sparse doc-v3-distill](#opensearch-neural-sparse-doc-v3-distill) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [OpenSearch neural-sparse doc-v3-gte](#opensearch-neural-sparse-doc-v3-gte) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [OpenSearch neural-sparse multilingual-v1](#opensearch-neural-sparse-multilingual-v1) | neural-model | 0.7 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [PISA and BMP (block-max pruning)](#pisa-and-bmp-block-max-pruning) | library | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [polish-splade and Bielik-SPLADE](#polish-splade-and-bielik-splade) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 (polish-splade); Gemma terms (Bielik-SPLADE) | active |
| [Pyserini / Anserini](#pyserini--anserini) | library | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Seismic](#seismic) | library | 0.5 GB | ≤16 GB | cpu | MIT | active |
| [Sentence Transformers SparseEncoder](#sentence-transformers-sparseencoder) | library | 0.1 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Sentence-Transformers SPLADE models (French, Dutch, Portuguese)](#sentence-transformers-splade-models-french-dutch-portuguese) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [SPLADE-Code 0.6B](#splade-code-06b) | neural-model | 1.3 GB | ≤16 GB | nvidia, apple, cpu | CC-BY-NC-SA-4.0 (non-commercial) | active |
| [SPLADE-Code 8B](#splade-code-8b) | neural-model | 5.5 GB | ≤16 GB | nvidia | CC-BY-NC-SA-4.0 (non-commercial) | active |
| [splade-tiny / mini / small](#splade-tiny--mini--small) | neural-model | 20 MB | ≤16 GB | cpu, phone, browser | MIT | maintained |
| [SPLADE-v3](#splade-v3) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple | CC-BY-NC-SA-4.0 (non-commercial; HF repo auto-gated) | maintained |
| [SPLADE-v3-DistilBERT](#splade-v3-distilbert) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, amd, apple | CC-BY-NC-SA-4.0 (non-commercial) | maintained |
| [Splade_PP_en_v1 (FastEmbed build)](#splade_pp_en_v1-fastembed-build) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [Splade_PP_en_v2](#splade_pp_en_v2) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [BM42](#bm42) | neural-model | 0.1 GB | ≤16 GB | cpu | Apache-2.0 (FastEmbed) | superseded |
| [efficient-splade (VI-BT-large doc + query)](#efficient-splade-vi-bt-large-doc--query) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | CC-BY-NC-SA-4.0 (non-commercial) | superseded |
| [rank_bm25](#rank_bm25) | library | 50 MB | ≤16 GB | cpu | Apache-2.0 | stale |
| [SPLADE++ (CoCondenser-EnsembleDistil / SelfDistil)](#splade-cocondenser-ensembledistil--selfdistil) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple | CC-BY-NC-SA-4.0 (non-commercial) | superseded |
| [uniCOIL and doc2query-T5 (Anserini/Pyserini lineage)](#unicoil-and-doc2query-t5-anserinipyserini-lineage) | neural-model | 0.9 GB | ≤16 GB | cpu, nvidia | Apache-2.0 (doc2query-T5); uniCOIL card has no licence tag | superseded |

## Entries

### Atto sparse embeddings (17M / 28M)

**neural-model** · by NeuML · 17.8M and 28M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** Contextual SPLADE-style models that pool into an 8192-dimension sparse vector (not tied to a word vocabulary), made to work with txtai 9.0 sparse scoring.
- **Good at:** Extremely small; Apache; integrates with txtai.
- **Weak at:** Lower quality than SlideOn-class siblings per NeuML's own numbers; very new.
- **Research note (no link, unverified):** Brand new (Nov 2026); no community feedback yet.
- **Links:** [Hugging Face](https://huggingface.co/NeuML/atto-17m-8192d-sparse-embeddings)
- **Family** (as declared on Hugging Face): fine-tuned from [NeuML/atto-17m-8192d](https://huggingface.co/NeuML/atto-17m-8192d)
- **Popularity:** 2 Hugging Face likes · 100 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “This model can be used to build embeddings databases with txtai for semantic search and/or as a knowledge source for retrieval augmented generation (RAG).” [source](https://huggingface.co/NeuML/atto-17m-8192d-sparse-embeddings)

### BGE-M3 (sparse head)

**neural-model** · by BAAI · ~568M params · needs about 1.2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2024-01 · maintained

- **What it does:** One XLM-RoBERTa model that outputs dense, sparse (lexical weights) and multi-vector representations at once, 8k context, 100+ languages.
- **Good at:** Multilingual sparse-plus-dense from one checkpoint; MIT; supported in FlagEmbedding, Milvus, Qdrant and others.
- **Weak at:** Its sparse side is a by-product, so dedicated SPLADE models can do better; larger than BERT-base sparse encoders.
- **What people say:** Practitioners use BGE-M3 as the local embedder in memory and search tools, often served through Ollama, and one user rates it well above an alternative for retrieval. Its 8,192-token input window is also noted.
- **Links:** [Hugging Face](https://huggingface.co/BAAI/bge-m3)
- **Family** (as declared on Hugging Face): others here built on it: [Vietnamese_Embedding_v2](../retrieval-embeddings/language-specific-retrieval-models.md#vietnamese_embedding_v2), [Llama-Karmx-Indic-Embedding-bge-m3](../retrieval-embeddings/language-specific-retrieval-models.md#llama-karmx-indic-embedding-bge-m3), [KURE-v1](../retrieval-embeddings/language-specific-retrieval-models.md#kure-v1)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47078119) · [2](https://news.ycombinator.com/item?id=46083076) · [3](https://news.ycombinator.com/item?id=44465263)
- **Popularity:** 3,658 Hugging Face likes · 37,635,195 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48875295) · [2](https://news.ycombinator.com/item?id=49740582)

### bm25s

**library** · by Xing Han Lu (community) · needs about 0.1 GB of memory (estimate) · runs on cpu, apple, browser · licence: MIT · released 2024 · active

- **What it does:** Pure-Python BM25 that precomputes per-token scores into scipy sparse matrices, with several BM25 variants (Lucene default), stemming, memory-mapped indexes, a CLI and a built-in MCP server.
- **Good at:** Very fast lexical search with a tiny dependency footprint; index can stay on disk; saves and loads indexes through the Hugging Face Hub.
- **Weak at:** Lexical only, no semantic matching; no distributed serving; not a full search engine (no filters, no live updates).
- **Research note (no link, unverified):** Repo README positions it as a drop-in replacement for rank_bm25 for people who found that library too slow; used as the lexical half of small hybrid-search stacks. I read the README only, not user threads.
- **Links:** [Repo](https://github.com/xhluca/bm25s)
- **Popularity:** 1,834 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Welcome to bm25s, a library that implements BM25 in Python, allowing you to rank documents based on a query.” [source](https://github.com/xhluca/bm25s)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44970646) · [2](https://news.ycombinator.com/item?id=42194312)

### FastEmbed

**library** · by Qdrant · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2023 · active

- **What it does:** ONNX-based, CPU-first Python library with SPLADE++, BM25, BM42 and miniCOIL sparse embedders.
- **Good at:** Install-and-go CPU embedding without PyTorch.
- **Weak at:** Tied to Qdrant's model choices.
- **What people say:** Widely used glue; its BM42 default drew criticism before Qdrant corrected the benchmark.
- **Links:** [Repo](https://github.com/qdrant/fastembed)
- **Discussion:** [1](https://qdrant.tech/articles/bm42/)
- **Popularity:** 3,320 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “FastEmbed is a lightweight, fast, Python library built for embedding generation.” [source](https://github.com/qdrant/fastembed)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45391052) · [2](https://news.ycombinator.com/item?id=42612945)

### Granite Embedding 30M Sparse

**neural-model** · by IBM Granite · 30M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-02 · maintained

- **What it does:** A 6-layer RoBERTa-style sparse bi-encoder (50k vocabulary, 512 tokens) trained on data that excludes MS MARCO to keep the licence clean.
- **Good at:** Smallest well-documented Apache-2.0 SPLADE-style model; interpretable term matches; Milvus and Sentence Transformers support.
- **Weak at:** English only, 512 token limit; labelled experimental.
- **What people say:** The card itself points out its Milvus example encodes queries with the document function, a thing to double-check; otherwise little discussion.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-embedding-30m-sparse)
- **Discussion:** [1](https://huggingface.co/ibm-granite/granite-embedding-30m-sparse/discussions/3)
- **Popularity:** 28 Hugging Face likes · 1,023 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The model is designed to produce variable length bag-of-word like dictionary, containing expansions of sentence tokens and their corresponding weights, for a given text, which can be used for text similarity, retrieval, and search applications.” [source](https://huggingface.co/ibm-granite/granite-embedding-30m-sparse)

### japanese-splade-v2 and sae-splade-ja-30m

**neural-model** · by hotchpotch, mahiyama · 136M and 36.7M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024-12 · active

- **What it does:** Japanese SPLADE; the newer one swaps the MLM head for a sparse autoencoder on a 30M ModernBERT-ja backbone.
- **Good at:** Small Japanese sparse retrieval under MIT.
- **Weak at:** Japanese only; the SAE one is brand new (Nov 2026).
- **Research note (no link, unverified):** No notable community discussion found.
- **Links:** [Hugging Face](https://huggingface.co/hotchpotch/japanese-splade-v2)
- **Family** (as declared on Hugging Face): fine-tuned from [hotchpotch/japanese-splade-base-v1_5](https://huggingface.co/hotchpotch/japanese-splade-base-v1_5)
- **Popularity:** 17 Hugging Face likes · 1,920 recent downloads · licence on record: mit

### KURE-Sparse-nano / splade-ko-v1 / PIXIE-Splade (v1.0, v1.5 and Preview, Korean+English)

**neural-model** · by nlpai-lab, yjoonjang, TelePIX · 149M (ModernBERT) params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** A cluster of Korean learned-sparse encoders on ModernBERT-style backbones, including an inference-free KURE variant. PIXIE-Splade-v1.5 (Jan to Apr 2026 releases) is a 149M ModernBERT sparse encoder for Korean and English, Apache-2.0.
- **Good at:** Korean (and some English) hybrid search with commercial-safe licences.
- **Weak at:** Korean-focused; young models.
- **Research note (no link, unverified):** Korean is the best-served non-English language for sparse models on the Hub right now; splade-ko-v1 has solid download numbers.
- **Links:** [Hugging Face](https://huggingface.co/nlpai-lab/KURE-Sparse-nano)
- **Family** (as declared on Hugging Face): fine-tuned from [nlpai-lab/KURE-v2-unsupervised](https://huggingface.co/nlpai-lab/KURE-v2-unsupervised)
- **Popularity:** 20 Hugging Face likes · 1,745 recent downloads · licence on record: apache-2.0

### LACONIC (1B / 3B / 8B)

**neural-model** · by UT Salt Lake / Waterloo (utahnlp) · 1.2B / 3B / 8B (Llama 3 base) params · needs about 2.5 GB of memory (estimate) · runs on nvidia, cpu · licence: not stated on the HF cards (Llama 3 base model terms probably apply; check) · released 2025-12 · active

- **What it does:** Learned sparse retrievers built by converting Llama 3 into a bidirectional encoder with a two-phase training curriculum; the paper says the 8B index uses about 74 percent less memory than an equivalent dense model.
- **Good at:** LLM-quality sparse retrieval with compact indexes; 1B variant is small enough for a laptop.
- **Weak at:** Licence unclear; heavy for CPU-only indexing; very little tooling yet.
- **Research note (no link, unverified):** Only a paper and sparse downloads so far; no practitioner threads found.
- **Links:** [Hugging Face](https://huggingface.co/utahnlp/laconic-1b) · [Paper](https://arxiv.org/abs/2601.01684)
- **Popularity:** 2 Hugging Face likes · 668 recent downloads

### MILCO-650M

**neural-model** · by omai-research · ~650M params · needs about 1.4 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** A multilingual (100+ languages) learned-sparse model aimed at cross-lingual retrieval, shipped with custom code.
- **Good at:** Cross-language sparse retrieval under Apache-2.0.
- **Weak at:** Custom code, new, little documentation outside the card.
- **Research note (no link, unverified):** Some traction (about 15k downloads) but no discussion found.
- **Links:** [Hugging Face](https://huggingface.co/omai-research/milco-650m)
- **Popularity:** 12 Hugging Face likes · 460 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “MILCO is trained with a two-stage regime that combines Sparse Alignment Pretraining with contrastive learning, designed to provide representation transparency and effectiveness while mitigating semantic collapse.” [source](https://huggingface.co/omai-research/milco-650m)

### miniCOIL v1

**neural-model** · by Qdrant · small (4-dim per word stem on top of a small encoder) params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2025-05 · maintained

- **What it does:** BM25-style term scoring where each word stem gets a tiny 4-dimensional context vector, so the sparse score understands word sense; words outside its vocabulary fall back to BM25.
- **Good at:** Light, fast, ONNX, no expansion bloat; easy to add to Qdrant hybrid search.
- **Weak at:** English; vocabulary-limited; no term expansion so it cannot fix pure vocabulary mismatch.
- **What people say:** Described on Hacker News as a contextualized per-word embedding with 4 to 8 dimensions per word, keeping word sense while staying very small.
- **Links:** [Hugging Face](https://huggingface.co/Qdrant/minicoil-v1) · [Repo](https://github.com/qdrant/fastembed) · [Home](https://qdrant.tech/articles/minicoil/)
- **Family** (as declared on Hugging Face): quantized from [jinaai/jina-embeddings-v2-small-en](https://huggingface.co/jinaai/jina-embeddings-v2-small-en)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44006339)
- **Popularity:** 3,320 GitHub stars · 28 Hugging Face likes · 13,962 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “MiniCOIL is a sparse neural embedding model for textual retrieval.” [source](https://huggingface.co/Qdrant/minicoil-v1)

### NeuML pubmedbert-base-splade

**neural-model** · by NeuML · 109.5M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-07 · maintained

- **What it does:** A biomedical SPLADE encoder trained on PubMedBERT with Sentence Transformers SpladeLoss, for sparse search over medical abstracts.
- **Good at:** Domain vocabulary expansion for biomedical text; plugs into txtai and Sentence Transformers SparseEncoder.
- **Weak at:** Biomedical English only; single-author project.
- **Research note (no link, unverified):** Tens of thousands of downloads and used in a hybrid-RAG demo Space; limited discussion elsewhere.
- **Links:** [Hugging Face](https://huggingface.co/NeuML/pubmedbert-base-splade)
- **Family** (as declared on Hugging Face): fine-tuned from [BiomedBERT (PubMedBERT) and Bio_ClinicalBERT](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#biomedbert-pubmedbert-and-bio_clinicalbert)
- **Popularity:** 6 Hugging Face likes · 148 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “It maps sentences & paragraphs to a 30522-dimensional sparse vector space and can be used for semantic search and sparse retrieval.” [source](https://huggingface.co/NeuML/pubmedbert-base-splade)
- **When to use it, from the project's page** (picked by a model, not rewritten): “This model can be used to build embeddings databases with txtai for semantic search and/or as a knowledge source for retrieval augmented generation (RAG).” [source](https://huggingface.co/NeuML/pubmedbert-base-splade)

### OpenSearch neural-sparse asym-v1

**neural-model** · by OpenSearch Project · ~41M query tower + 137M document tower params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** A two-tower sparse model: a small bert-medium query encoder (ONNX available for CPU) plus the GTE document encoder, trading a little query latency for better matching than the inference-free v3.
- **Good at:** Best relevance of the OpenSearch sparse line by the vendor's own card; ONNX query encoder runs on CPU with the tokenizers library.
- **Weak at:** Higher query cost and more term activations than the inference-free models; very new, almost no third-party feedback yet.
- **Research note (no link, unverified):** Too new for community feedback; the model card is the only source.
- **Links:** [Hugging Face](https://huggingface.co/opensearch-project/opensearch-neural-sparse-encoding-asym-v1)
- **Popularity:** 7 Hugging Face likes · 219 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “OpenSearch neural sparse encoding models produce sparse term vectors over the BERT WordPiece vocabulary and are served with an inverted index. asym-v1 moves neural sparse search from inference-free to inference-light: it is an asymmetric (two-tower) model that pairs a small query encoder (bert-medium, 41 M) with a large document encoder (GTE, 137 M), which runs offline at index time.” [source](https://huggingface.co/opensearch-project/opensearch-neural-sparse-encoding-asym-v1)

### OpenSearch neural-sparse doc-v2-mini

**neural-model** · by OpenSearch Project · 22.7M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 · released 2024-07 · maintained

- **What it does:** A very small inference-free sparse document encoder; GGUF conversions exist from the community.
- **Good at:** Tiny footprint; runs comfortably on CPU or small boards.
- **Weak at:** Older v2 recipe, lower quality than v3.
- **Research note (no link, unverified):** Community GGUF conversions of the v2 mini and distill models exist, showing people run it outside OpenSearch.
- **Links:** [Hugging Face](https://huggingface.co/opensearch-project/opensearch-neural-sparse-encoding-doc-v2-mini)
- **Popularity:** 6 Hugging Face likes · 5,482 recent downloads · licence on record: apache-2.0

### OpenSearch neural-sparse doc-v3-distill

**neural-model** · by OpenSearch Project · 67M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-03 · active

- **What it does:** A distilled inference-free sparse encoder: half the size of the GTE version, with a lookup-table query side.
- **Good at:** Smallest of the v3 line; cheap indexing on CPU.
- **Weak at:** Slightly less accurate than the 137M version per the vendor's own comparison.
- **Research note (no link, unverified):** Recommended in OpenSearch docs as the lightweight option; little independent discussion found.
- **Links:** [Hugging Face](https://huggingface.co/opensearch-project/opensearch-neural-sparse-encoding-doc-v3-distill)
- **Popularity:** 10 Hugging Face likes · 3,706 recent downloads · licence on record: apache-2.0

### OpenSearch neural-sparse doc-v3-gte

**neural-model** · by OpenSearch Project · 137M params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-06 · active

- **What it does:** An inference-free sparse model: documents are encoded by a GTE-based network, queries are only tokenised and looked up in a learned table, so search needs no neural step.
- **Good at:** Commercially usable, near-zero query latency, runs on a plain inverted index.
- **Weak at:** Hugging Face Text Embeddings Inference cannot serve it (v3 uses a log1p-ReLU pooling TEI lacks); English only.
- **What people say:** A model-card thread reports it unexpectedly strong on a long-memory benchmark for 137M parameters; another thread shows a SageMaker/TEI deployment failing and the maintainer pointing people to ml-commons instead.
- **Links:** [Hugging Face](https://huggingface.co/opensearch-project/opensearch-neural-sparse-encoding-doc-v3-gte)
- **Discussion:** [1](https://huggingface.co/opensearch-project/opensearch-neural-sparse-encoding-doc-v3-gte/discussions/2) · [2](https://huggingface.co/opensearch-project/opensearch-neural-sparse-encoding-doc-v3-gte/discussions/3)
- **Popularity:** 18 Hugging Face likes · 11,436 recent downloads · licence on record: apache-2.0

### OpenSearch neural-sparse multilingual-v1

**neural-model** · by OpenSearch Project · 167M params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-02 · maintained

- **What it does:** Multilingual learned-sparse encoder for cross-language keyword-plus-semantic search.
- **Good at:** One Apache-2.0 sparse model for many languages.
- **Weak at:** Larger and older than the English v3 models; language coverage details are in the card.
- **Research note (no link, unverified):** Gets steady downloads but little public discussion.
- **Links:** [Hugging Face](https://huggingface.co/opensearch-project/opensearch-neural-sparse-encoding-multilingual-v1)
- **Popularity:** 24 Hugging Face likes · 8,761 recent downloads · licence on record: apache-2.0

### PISA and BMP (block-max pruning)

**library** · by PISA engine contributors · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2019 · active

- **What it does:** PISA is an academic inverted-index engine; BMP adds exact block-max pruning that makes learned sparse retrieval much faster on CPU.
- **Good at:** Raw CPU speed for SPLADE-style vectors; V-SPLADE's card recommends PISA or Pyserini for serving.
- **Weak at:** C++ research code, command-line first.
- **Research note (no link, unverified):** BMP was shown on Hacker News as a fast exact learned-sparse retriever but drew no comments.
- **Links:** [Repo](https://github.com/pisa-engine/BMP)
- **Popularity:** 39 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/pisa-engine/BMP/pull/13) · [2](https://github.com/pisa-engine/BMP/pull/5) · [3](https://github.com/pisa-engine/BMP/pull/7)

### polish-splade and Bielik-SPLADE

**neural-model** · by sdadas, SpeakLeash · 82M (50M variant also) params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 (polish-splade); Gemma terms (Bielik-SPLADE) · released 2023-10 · active

- **What it does:** Polish SPLADE retrievers; Bielik-SPLADE (Nov 2026) comes in 50M/82M plus ONNX INT8 builds and a static variant.
- **Good at:** Polish retrieval with CPU-friendly INT8 builds.
- **Weak at:** Bielik builds carry Gemma terms; Polish only.
- **Research note (no link, unverified):** Fresh releases with almost no discussion yet.
- **Links:** [Hugging Face](https://huggingface.co/sdadas/polish-splade)
- **Popularity:** 2 Hugging Face likes · 5,675 recent downloads · licence on record: apache-2.0

### Pyserini / Anserini

**library** · by Castorini (Waterloo) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2019 · active

- **What it does:** Lucene-based research toolkits that index and search BM25, SPLADE and uniCOIL representations with reproducible recipes.
- **Good at:** Gold-standard reproducibility; sparse and dense under one API.
- **Weak at:** Java/Lucene stack; research ergonomics rather than production.
- **Research note (no link, unverified):** Standard in IR research papers.
- **Links:** [Repo](https://github.com/castorini/pyserini)
- **Popularity:** 2,243 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Pyserini is a Python toolkit for reproducible information retrieval research with sparse and dense representations.” [source](https://github.com/castorini/pyserini)

### Seismic

**library** · by TusKANNy (ISTI-CNR) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released 2024 · active

- **What it does:** Approximate retrieval index for learned sparse vectors (Rust, Python bindings) built for very large collections.
- **Good at:** Fast approximate search over SPLADE-sized vectors on CPU.
- **Weak at:** Research-grade project with a small user base.
- **Research note (no link, unverified):** Referenced by Elastic/OpenSearch-style sparse ANN work; no forum threads found.
- **Links:** [Repo](https://github.com/tusKANNy/seismic)
- **Popularity:** 144 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Seismic is a fast and lightweight search engine for learned sparse embeddings, written in Rust with Python bindings.” “Seismic is an approximate algorithm designed for high-performance retrieval over learned sparse representations.” [source](https://github.com/tusKANNy/seismic)
- **Discussions that name it:** [1](https://github.com/tusKANNy/seismic/issues/6) · [2](https://github.com/tusKANNy/seismic/issues/9) · [3](https://github.com/tusKANNy/seismic/issues/4)

### Sentence Transformers SparseEncoder

**library** · by Hugging Face · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025 · active

- **What it does:** Since v5 it has a SparseEncoder class to load, train and evaluate SPLADE and inference-free sparse models with encode_query/encode_document and a decode helper to inspect terms.
- **Good at:** De-facto standard interface; nearly every 2025-2026 sparse model card uses it.
- **Weak at:** Not an index: you still need Qdrant, OpenSearch, PISA, Seismic and so on to search.
- **What people say:** Maintainers regularly open pull requests adding SparseEncoder support to other organisations' sparse models.
- **Links:** [Repo](https://github.com/huggingface/sentence-transformers)
- **Discussion:** [1](https://huggingface.co/naver/splade-code-06B/discussions/1)
- **Popularity:** 19,334 GitHub stars · licence on record: Apache-2.0

### Sentence-Transformers SPLADE models (French, Dutch, Portuguese)

**neural-model** · by Sentence Transformers community, AxelPCG · ~110M params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-07 · maintained

- **What it does:** Example/community SPLADE checkpoints (splade-camembert-base-v2, splade-robbert-dutch-base-v1, splade-pt-br) produced with the SparseEncoder trainer.
- **Good at:** Show how to train a SPLADE for any language in an afternoon.
- **Weak at:** Quality varies; some are demos.
- **Research note (no link, unverified):** The Portuguese model shows hundreds of thousands of downloads which looks like automated pulls rather than users, so treat download counts here with caution.
- **Links:** [Hugging Face](https://huggingface.co/sparse-encoder/splade-camembert-base-v2)
- **Family** (as declared on Hugging Face): fine-tuned from [almanach/camembert-base](https://huggingface.co/almanach/camembert-base)
- **Popularity:** 9,788 recent downloads · licence on record: apache-2.0

### SPLADE-Code 0.6B

**neural-model** · by NAVER Labs Europe · 0.6B (596M, Qwen3-based) params · needs about 1.3 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: CC-BY-NC-SA-4.0 (non-commercial) · released 2026-02 · active

- **What it does:** A learned-sparse retriever for code search with a 152k-term vocabulary, usable through Sentence Transformers SparseEncoder or plain Transformers.
- **Good at:** Explainable code retrieval where you can decode which terms drove a match; sparse index friendly.
- **Weak at:** Non-commercial; needs trust_remote_code; very large vocabulary makes vectors heavier than BERT-sized SPLADE.
- **What people say:** The Hub PR that added Sentence Transformers support shows early users hitting meta-tensor and FlashAttention install errors on older torch, fixed after reworking weight tying.
- **Links:** [Hugging Face](https://huggingface.co/naver/splade-code-06B)
- **Discussion:** [1](https://huggingface.co/naver/splade-code-06B/discussions/1)
- **Popularity:** 12 Hugging Face likes · 1,109 recent downloads · licence on record: cc-by-nc-sa-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “SPLADE-Code-06B is a sparse retrieval model designed for code retrieval tasks.” [source](https://huggingface.co/naver/splade-code-06B)
- **When to use it, from the project's page** (picked by a model, not rewritten): “SPLADE-Code-06B is a sparse retrieval model designed for code retrieval tasks.” [source](https://huggingface.co/naver/splade-code-06B)

### SPLADE-Code 8B

**neural-model** · by NAVER Labs Europe · 8B params · needs about 5.5 GB of memory (estimate) · runs on nvidia · licence: CC-BY-NC-SA-4.0 (non-commercial) · released 2026-02 · active

- **What it does:** The large sibling of SPLADE-Code for code retrieval; bf16 needs about 16 GB, so it only fits a 16 GB budget with 8-bit or lower quantisation, and I did not find an official quantised build.
- **Good at:** Highest-quality learned-sparse code retriever listed here.
- **Weak at:** Does not fit 16 GB at bf16; non-commercial; remote code.
- **What people say:** Maintainer offered to apply the same Sentence Transformers port to the 8B model; no usage reports found.
- **Links:** [Hugging Face](https://huggingface.co/naver/splade-code-8B)
- **Discussion:** [1](https://huggingface.co/naver/splade-code-06B/discussions/1)
- **Popularity:** 13 Hugging Face likes · 576 recent downloads · licence on record: cc-by-nc-sa-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “SPLADE-Code-8B is a sparse retrieval model designed for code retrieval tasks.” [source](https://huggingface.co/naver/splade-code-8B)

### splade-tiny / mini / small

**neural-model** · by rasyosef (community) · 4.4M (tiny) up to small params · needs about 20 MB of memory (estimate) · runs on cpu, phone, browser · licence: MIT · released 2025-07 · maintained

- **What it does:** Very small SPLADE models trained from tiny BERT backbones, plus the SPLADE-Index Python search library by the same author.
- **Good at:** Tiny; handy for demos, edge boxes and teaching.
- **Weak at:** Lower recall than BERT-base models.
- **Research note (no link, unverified):** Reasonable download counts for such a niche; mostly used as a tiny baseline.
- **Links:** [Hugging Face](https://huggingface.co/rasyosef/splade-tiny) · [Repo](https://github.com/rasyosef/splade-index)
- **Family** (as declared on Hugging Face): fine-tuned from [prajjwal1/bert-tiny](https://huggingface.co/prajjwal1/bert-tiny)
- **Popularity:** 39 GitHub stars · 10 Hugging Face likes · 6,110 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “This is a SPLADE sparse retrieval model based on BERT-Tiny (4M) that was trained by distilling a Cross-Encoder on the MSMARCO dataset.” [source](https://huggingface.co/rasyosef/splade-tiny)

### SPLADE-v3

**neural-model** · by NAVER Labs Europe · ~110M (BERT-base) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: CC-BY-NC-SA-4.0 (non-commercial; HF repo auto-gated) · released 2024-03 · maintained

- **What it does:** The reference learned-sparse model: a BERT masked-language-model head turns text into weights over the 30k WordPiece vocabulary, expanding queries and documents with related terms.
- **Good at:** Strong English first-stage retrieval, interpretable term weights, works with Lucene/PISA-style inverted indexes.
- **Weak at:** Non-commercial licence blocks product use; needs a query encoder at search time; can underperform BM25 outside web-like domains.
- **What people say:** Hub discussions are mostly about loading it (ModuleNotFoundError via transformers, pipeline errors, asking how to get only the embedding step) and a community-made SPLADE-Index package to search it quickly. The licence is the recurring practical objection in vendor guides.
- **Links:** [Hugging Face](https://huggingface.co/naver/splade-v3) · [Repo](https://github.com/naver/splade)
- **Discussion:** [1](https://huggingface.co/naver/splade-v3/discussions/8) · [2](https://huggingface.co/naver/splade-v3/discussions/7)
- **Popularity:** 1,021 GitHub stars · 122 Hugging Face likes · 80,881 recent downloads · licence on record: cc-by-nc-sa-4.0
- **Discussions that name it:** [1](https://github.com/naver/splade/issues/52) · [2](https://github.com/naver/splade/issues/28) · [3](https://github.com/naver/splade/issues/44)

### SPLADE-v3-DistilBERT

**neural-model** · by NAVER Labs Europe · ~67M (DistilBERT) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: CC-BY-NC-SA-4.0 (non-commercial) · released 2024-03 · maintained

- **What it does:** A DistilBERT-sized SPLADE-v3 for cheaper query encoding.
- **Good at:** Lighter than SPLADE-v3 with similar behaviour; ungated download.
- **Weak at:** Same non-commercial licence; IBM's 30M Granite sparse model is now smaller and Apache-2.0.
- **What people say:** Users ask for a multilingual SPLADE trained beyond English, and report unsatisfying retrieval after adapting it to Chinese. Others find MS MARCO evaluation via the BEIR notebook very slow, and ask for an ONNX export tutorial and a commercial license.
- **Links:** [Hugging Face](https://huggingface.co/naver/splade-v3-distilbert) · [Repo](https://github.com/naver/splade)
- **Discussion:** [1](https://github.com/naver/splade/issues/28) · [2](https://github.com/naver/splade/issues/44) · [3](https://github.com/naver/splade/issues/9) · [4](https://github.com/naver/splade/issues/47) · [5](https://github.com/naver/splade/issues/52)
- **Popularity:** 1,021 GitHub stars · 9 Hugging Face likes · 1,919 recent downloads · licence on record: cc-by-nc-sa-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “It maps sentences & paragraphs to a 30522-dimensional sparse vector space and can be used for semantic search and sparse retrieval.” [source](https://huggingface.co/naver/splade-v3-distilbert)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It maps sentences & paragraphs to a 30522-dimensional sparse vector space and can be used for semantic search and sparse retrieval.” [source](https://huggingface.co/naver/splade-v3-distilbert)
- **Discussions that name it:** [1](https://github.com/naver/splade/issues/60)

### Splade_PP_en_v1 (FastEmbed build)

**neural-model** · by Prithivi Da / Qdrant · ~110M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-02 · maintained

- **What it does:** An independently trained, Apache-2.0 SPLADE++ English model shipped as ONNX in Qdrant's FastEmbed.
- **Good at:** Commercial-friendly SPLADE with a one-line CPU/ONNX path.
- **Weak at:** English only; older than the OpenSearch v3 models.
- **What people say:** Recommended on Hacker News as an open-source SPLADE variant.
- **Links:** [Hugging Face](https://huggingface.co/Qdrant/Splade_PP_en_v1) · [Repo](https://github.com/qdrant/fastembed)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40687597)
- **Popularity:** 3,320 GitHub stars · 9 Hugging Face likes · 62,481 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “ONNX port of prithivida/Splade_PP_en_v1 for text classification and similarity searches.” [source](https://huggingface.co/Qdrant/Splade_PP_en_v1)

### Splade_PP_en_v2

**neural-model** · by prithivida · ~110M (BERT-base) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-03 · maintained

- **What it does:** Apache-licensed SPLADE++-style document encoder (BERT-base, ONNX weights included) for English passage retrieval; the follow-up to Splade_PP_en_v1.
- **Good at:** Permissive licence for commercial use where naver SPLADE models are non-commercial; ONNX ready for CPU serving.
- **Weak at:** English only; older training recipe than newer inference-free and SAE-based sparse models.
- **Research note (no link, unverified):** Shows a few hundred thousand Hub downloads, so it is a common drop-in for hybrid pipelines; I did not find a thread comparing it directly to v1.
- **Links:** [Hugging Face](https://huggingface.co/prithivida/Splade_PP_en_v2) · [Paper](https://arxiv.org/abs/2205.04733)
- **Popularity:** 32 Hugging Face likes · 4,912 recent downloads · licence on record: apache-2.0

### BM42

**neural-model** · by Qdrant · ~22M (all-MiniLM-L6-v2 attention weights) params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 (FastEmbed) · released 2024-07 · superseded

- **What it does:** Keeps BM25 IDF but replaces term frequency with the CLS-token attention weights of a small transformer, with subwords merged into words.
- **Good at:** Cheap contextual keyword weights for short documents.
- **Weak at:** Qdrant's own article now says the benchmark had an evaluation bug and BM42 does not beat well-tuned BM25 from other vendors; described as experimental.
- **What people say:** Launch drew immediate scepticism; Qdrant added a correction notice at the top of the post that BM25 (tantivy) comes out best after the fix.
- **Links:** [Repo](https://github.com/qdrant/bm42_eval) · [Home](https://qdrant.tech/articles/bm42/)
- **Discussion:** [1](https://qdrant.tech/articles/bm42/)
- **Popularity:** 75 GitHub stars

### efficient-splade (VI-BT-large doc + query)

**neural-model** · by NAVER Labs · ~340M doc / query encoders params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-NC-SA-4.0 (non-commercial) · released 2022-07 · superseded

- **What it does:** The SIGIR 2022 'efficient SPLADE' pair: a heavy document encoder and a separate lightweight query encoder so queries are cheap at serving time.
- **Good at:** Showed that query-side cost can be cut sharply; still downloaded widely.
- **Weak at:** Non-commercial; English; replaced by SPLADE-v3 and inference-free sparse models.
- **Research note (no link, unverified):** Still has tens of thousands of monthly downloads, mostly via older tutorials; practitioners now point to v3 or OpenSearch inference-free models.
- **Links:** [Hugging Face](https://huggingface.co/naver/efficient-splade-VI-BT-large-doc)
- **Popularity:** 23 Hugging Face likes · 56,555 recent downloads · licence on record: cc-by-nc-sa-4.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “It maps sentences & paragraphs to a 30522-dimensional sparse vector space and can be used for semantic search and sparse retrieval.” [source](https://huggingface.co/naver/efficient-splade-VI-BT-large-doc)

### rank_bm25

**library** · by Dorian Brown (community) · needs about 50 MB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2018 · stale

- **What it does:** Small pure-Python collection of BM25 variants (Okapi, BM25L, BM25+, BM25-Adpt, BM25T) that scores a list of tokenised documents against a query.
- **Good at:** Ten lines to get a lexical baseline; ubiquitous in tutorials and RAG demos.
- **Weak at:** No preprocessing, scores every document per query so it slows down on large corpora; the README itself points to retriv for production scale.
- **Research note (no link, unverified):** README says to use retriv for large-scale work; many newer projects switch to bm25s for speed. Treat as the classic baseline, not a serving tool.
- **Links:** [Repo](https://github.com/dorianbrown/rank_bm25)
- **Popularity:** 1,422 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “A collection of algorithms for querying a set of documents and returning the ones most relevant to the query.” [source](https://github.com/dorianbrown/rank_bm25)
- **When to use it, from the project's page** (picked by a model, not rewritten): “The most common use case for these algorithms is, as you might have guessed, to create search engines.” [source](https://github.com/dorianbrown/rank_bm25)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42005150) · [2](https://github.com/dorianbrown/rank_bm25/issues/25) · [3](https://github.com/dorianbrown/rank_bm25/issues/27) · [4](https://github.com/dorianbrown/rank_bm25/issues/18)

### SPLADE++ (CoCondenser-EnsembleDistil / SelfDistil)

**neural-model** · by NAVER Labs Europe · ~110M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: CC-BY-NC-SA-4.0 (non-commercial) · released 2022-05 · superseded

- **What it does:** The 2022 SPLADE++ checkpoints that most tutorials and engines still default to.
- **Good at:** Very widely supported (Pyserini, Sentence Transformers, vector databases); hundreds of thousands of downloads.
- **Weak at:** Superseded by SPLADE-v3 and the OpenSearch v3 models; non-commercial.
- **Research note (no link, unverified):** Still the checkpoint most blog posts and examples use; Qdrant's Splade_PP_en_v1 and others are Apache-2.0 re-trainings made because of this licence.
- **Links:** [Hugging Face](https://huggingface.co/naver/splade-cocondenser-ensembledistil) · [Repo](https://github.com/naver/splade)
- **Popularity:** 1,021 GitHub stars · 64 Hugging Face likes · 453,777 recent downloads · licence on record: cc-by-nc-sa-4.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “It maps sentences & paragraphs to a 30522-dimensional sparse vector space and can be used for semantic search and sparse retrieval.” [source](https://huggingface.co/naver/splade-cocondenser-ensembledistil)

### uniCOIL and doc2query-T5 (Anserini/Pyserini lineage)

**neural-model** · by Castorini (Waterloo) · BERT-base / T5-base params · needs about 0.9 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 (doc2query-T5); uniCOIL card has no licence tag · released 2021 · superseded

- **What it does:** The pre-SPLADE sparse recipes: uniCOIL learns one weight per term, doc2query-T5 appends predicted queries to documents before BM25.
- **Good at:** Reproducible baselines that run in Lucene.
- **Weak at:** Replaced by SPLADE-family models in practice.
- **Research note (no link, unverified):** Still used mostly as research baselines and in tutorials.
- **Links:** [Hugging Face](https://huggingface.co/castorini/unicoil-msmarco-passage) · [Repo](https://github.com/castorini/pyserini)
- **Popularity:** 2,243 GitHub stars · 5 Hugging Face likes · 357 recent downloads · licence on record: Apache-2.0

## Where to watch

- huggingface.co/naver and opensearch-project org pages
- Sentence Transformers releases (SparseEncoder)
- Qdrant and OpenSearch blogs
- arXiv cs.IR (SPLARE, SAE-SPLADE, LACONIC follow-ups)
- r/LocalLLaMA and r/Rag for hybrid-search threads (Reddit was not reachable from this session)
