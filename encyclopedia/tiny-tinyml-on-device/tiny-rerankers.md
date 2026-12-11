# Tiny rerankers

*Family: [Tiny, TinyML & on-device](README.md) · 23 entries · maturity: moving-fast · researched 2026-12-02*

Take a search query and a short list of candidate passages and re-score them with a model that reads query and passage together (cross-encoder) or token by token (late-interaction), so the best passages end up first.

**Uses:** second stage of RAG and semantic search; local document and code search; re-ordering BM25 or vector hits before an LLM; memory retrieval for agents; multilingual search on CPUs

## State of play

The default tiny reranker for years has been Sentence-Transformers' ms-marco-MiniLM-L6-v2 (22.7M parameters, tens of millions of downloads), with TinyBERT-L2 (4.4M) and MiniLM-L2/L4 as the speed options. In 2026 that is changing: the Sentence-Transformers team released ettin-reranker at 17M, 32M, 68M, 150M, 400M and 1B on ModernBERT-style Ettin encoders with an 8k context, and new multilingual small rerankers appeared (Horizon-Labs 141M distilled from Qwen3-Reranker-4B, Hindsight's hs-rerank-1 with a 15M-parameter transformer and an int8 ONNX export, which already has millions of downloads). Late-interaction ColBERT models are the other branch: answerai-colbert-small (33M), Mixedbread's edge-colbert (17M/32M) and LiquidAI's 350M. The 0.5-0.6B tier is dominated by Qwen3-Reranker-0.6B, bge-reranker-v2-m3 and Jina's models (v2 and v3 are non-commercial), while NVIDIA's and Tencent's late-2026 rerankers sit at 0.4B-1.5B. Practitioners discuss a new alternative: using general 'decision models' to score relevance with rubric questions, which one team found close to the best hosted reranker but not cheaper or faster; classic BM25 remains the baseline everyone tests against. Little forum chatter exists about the tiniest models, so choices are usually made by running your own eval. Beyond the tiny MiniLM cross-encoders, the practical middle tier is 150M to 600M (granite-embedding-reranker-english-r2, gte-multilingual-reranker-base, mxbai-rerank-base-v2, Qwen3-Reranker-0.6B), and download counts show bge-reranker-base and ms-marco-MiniLM-L12-v2 (about 81M pulls) are still pinned by most RAG frameworks.

## What's still missing

No open reranker under about 20M parameters beats BM25 on code or on long technical documents with confidence, and there is no widely trusted independent small-reranker comparison across languages.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [answerai-colbert-small-v1 and mxbai-edge-colbert-v0 (17M / 32M)](#answerai-colbert-small-v1-and-mxbai-edge-colbert-v0-17m--32m) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, browser | Apache-2.0 | active |
| [bge-reranker-v2-m3](#bge-reranker-v2-m3) | neural-model | 1.2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [BM25 (bm25s, rank_bm25, Lucene-family)](#bm25-bm25s-rank_bm25-lucene-family) | classical-method | 10 MB | ≤16 GB | cpu, phone, browser | MIT (bm25s) / Apache-2.0 (Lucene) | active |
| [ettin-reranker (17M / 32M / 68M / 150M / 400M / 1B)](#ettin-reranker-17m--32m--68m--150m--400m--1b) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | active |
| [FlashRank](#flashrank) | library | 50 MB | ≤16 GB | cpu | Apache-2.0 for the code (verify in the repo); the HF weights repo lists CC-BY-SA-4.0 | maintained |
| [granite-embedding-reranker-english-r2](#granite-embedding-reranker-english-r2) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [gte-multilingual-reranker-base](#gte-multilingual-reranker-base) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [gte-reranker-modernbert-base](#gte-reranker-modernbert-base) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [Horizon-Labs multilingual-reranker-small / base](#horizon-labs-multilingual-reranker-small--base) | neural-model | 0.3 GB | ≤16 GB | cpu, browser, nvidia | Apache-2.0 | active |
| [hs-rerank-1](#hs-rerank-1) | neural-model | 0.15 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [japanese-reranker-tiny-v2](#japanese-reranker-tiny-v2) | neural-model | 0.1 GB | ≤16 GB | cpu, browser | MIT | maintained |
| [Jina reranker v2 / v3 / v3.5](#jina-reranker-v2--v3--v35) | neural-model | 0.7 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-NC-4.0 (non-commercial) | active |
| [jina-reranker-v1-tiny-en / turbo-en](#jina-reranker-v1-tiny-en--turbo-en) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, browser | Apache-2.0 | maintained |
| [LFM2.5-ColBERT-350M](#lfm25-colbert-350m) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, phone | LFM Open License v1.0 (custom) | active |
| [llama-nemotron-rerank-1b-v2](#llama-nemotron-rerank-1b-v2) | neural-model | 1.3 GB | ≤16 GB | nvidia, cpu | NVIDIA custom licence (Hub tag 'other') | active |
| [ms-marco-MiniLM-L6-v2 / L4 / L2 and TinyBERT-L2](#ms-marco-minilm-l6-v2--l4--l2-and-tinybert-l2) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, apple, browser, phone | Apache-2.0 | maintained |
| [mxbai-rerank xsmall / base (v1)](#mxbai-rerank-xsmall--base-v1) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [mxbai-rerank-base-v2](#mxbai-rerank-base-v2) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Qwen3-Reranker-0.6B](#qwen3-reranker-06b) | neural-model | 0.7 GB | ≤16 GB | cpu, nvidia, apple, amd | Apache-2.0 | active |
| [Rubric-style relevance with decision models (Jev-style)](#rubric-style-relevance-with-decision-models-jev-style) | classical-method | ? | ? | nvidia, cpu | varies; some open-weight clones are Apache-2.0 | active |
| [SPLADE v3](#splade-v3) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia | CC-BY-NC-SA-4.0 (non-commercial; gated) | maintained |
| [Tencent Yuanbao Reranker (0.4B / 0.6B / 2B)](#tencent-yuanbao-reranker-04b--06b--2b) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 for the community 0.6B copy; 'other' licence for the Tencent 0.4B and 2B releases | active |
| [bge-reranker-base](#bge-reranker-base) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple | MIT | stale |

## Entries

### answerai-colbert-small-v1 and mxbai-edge-colbert-v0 (17M / 32M)

**neural-model** · by Answer.AI; Mixedbread · 33M; 17M and 32M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: Apache-2.0 · released 2024-08 · active

- **What it does:** Compact ColBERT-style late-interaction models: you encode passages once into per-token vectors and rerank (or retrieve) with MaxSim; edge-colbert has ONNX int8 and LiteRT conversions.
- **Good at:** Small late-interaction retrievers/rerankers that run on CPU and phones.
- **Weak at:** Larger index storage than single-vector embeddings.
- **Research note (no link, unverified):** Popular in the PyLate and RAGatouille crowd.
- **Links:** [Hugging Face](https://huggingface.co/answerdotai/answerai-colbert-small-v1) · [Home](https://huggingface.co/mixedbread-ai/mxbai-edge-colbert-v0-17m)
- **Popularity:** 167 Hugging Face likes · 132,283 recent downloads · licence on record: apache-2.0

### bge-reranker-v2-m3

**neural-model** · by BAAI · 568M params · needs about 1.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-03 · maintained

- **What it does:** A multilingual cross-encoder on XLM-RoBERTa-large that has become the most used open multilingual reranker; fine-tunes for Korean and Polish also exist.
- **Good at:** Reliable multilingual reranking that many RAG stacks default to; very high download count.
- **Weak at:** Large for a CPU-only box; older than Qwen3 and ettin.
- **Research note (no link, unverified):** Treated as the standard multilingual baseline; ettin and Qwen3 rerankers are compared with it.
- **Links:** [Hugging Face](https://huggingface.co/BAAI/bge-reranker-v2-m3)
- **Family** (as declared on Hugging Face): others here built on it: [XProvence (xprovence-reranker-bgem3-v2)](../documents-text/prompt-compression-and-context-pruning.md#xprovence-xprovence-reranker-bgem3-v2), [semantic-highlight-bilingual-v1](../documents-text/prompt-compression-and-context-pruning.md#semantic-highlight-bilingual-v1)
- **Popularity:** 1,232 Hugging Face likes · 14,108,645 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47161787)

### BM25 (bm25s, rank_bm25, Lucene-family)

**classical-method** · by community · needs about 10 MB of memory (estimate) · runs on cpu, phone, browser · licence: MIT (bm25s) / Apache-2.0 (Lucene) · released 1994 · active

- **What it does:** Term-frequency based ranking with no neural model at all; the baseline against which every reranker and embedding model is judged and the first stage in most hybrid search stacks.
- **Good at:** Needs no training, is instant, handles exact terms and rare identifiers well.
- **Weak at:** No synonyms or paraphrase understanding.
- **What people say:** HN readers keep asking how embeddings and static models compare against BM25 and rewrite explainers about it; it keeps appearing in Postgres extensions and hybrid-search products.
- **Links:** [Repo](https://github.com/xhluca/bm25s)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42190650) · [2](https://news.ycombinator.com/item?id=40722299)
- **Popularity:** 1,834 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Welcome to bm25s, a library that implements BM25 in Python, allowing you to rank documents based on a query.” [source](https://github.com/xhluca/bm25s)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9082538) · [2](https://news.ycombinator.com/item?id=9246416) · [3](https://news.ycombinator.com/item?id=9246596)

### ettin-reranker (17M / 32M / 68M / 150M / 400M / 1B)

**neural-model** · by Sentence-Transformers (cross-encoder org; Tom Aarsen) on JHU's Ettin encoders · 17M, 32M, 68M, 150M, 400M, 1B params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2026-05 · active

- **What it does:** A family of cross-encoder rerankers trained on an open dataset with the sentence-transformers library, fine-tuned from ModernBERT-style Ettin encoders and handling inputs up to about 8k tokens. The release blog compares recipe and speed against other public rerankers.
- **Good at:** The smallest modern open cross-encoder family with long-context support and a clean licence; the 17M model is the new small default.
- **Weak at:** Mostly English; very new so little field feedback; long inputs cost more compute.
- **Research note (no link, unverified):** Downloads (17M is the most pulled) suggest quick adoption by sentence-transformers users.
- **Links:** [Hugging Face](https://huggingface.co/cross-encoder/ettin-reranker-17m-v1) · [Home](https://huggingface.co/blog/ettin-reranker)
- **Family** (as declared on Hugging Face): quantized from [jhu-clsp/ettin-encoder-17m](https://huggingface.co/jhu-clsp/ettin-encoder-17m)
- **Popularity:** 12 Hugging Face likes · 13,247 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “It computes scores for pairs of texts, which can be used for text reranking and semantic search.” [source](https://huggingface.co/cross-encoder/ettin-reranker-17m-v1)

### FlashRank

**library** · by community (Prithiviraj Damodaran) · n/a (wraps ONNX MiniLM/TinyBERT-class rerankers) params · needs about 50 MB of memory (estimate) · runs on cpu · licence: Apache-2.0 for the code (verify in the repo); the HF weights repo lists CC-BY-SA-4.0 · released 2024-03 · maintained

- **What it does:** A tiny Python library that runs quantised ONNX rerankers on CPU with no GPU or torch dependency.
- **Good at:** The easiest way to add a reranker to a serverless function or small VPS.
- **Weak at:** Limited to the models it bundles; the weights repo licence differs from the code.
- **Research note (no link, unverified):** Common in lightweight RAG stacks.
- **Links:** [Hugging Face](https://huggingface.co/prithivida/flashrank)
- **Popularity:** 5 Hugging Face likes · 15 recent downloads · licence on record: cc-by-sa-4.0

### granite-embedding-reranker-english-r2

**neural-model** · by IBM · 150M (ModernBERT) params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-08 · maintained

- **What it does:** An English ModernBERT cross-encoder reranker released alongside the Granite embedding R2 models.
- **Good at:** Clean licence, 8k-class context through ModernBERT, tiny footprint.
- **Weak at:** English only.
- **Research note (no link, unverified):** About 220K downloads, 29 likes.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-embedding-reranker-english-r2) · [Paper](https://arxiv.org/abs/2508.21085)
- **Family** (as declared on Hugging Face): fine-tuned from [ibm-granite/granite-embedding-english-r2](https://huggingface.co/ibm-granite/granite-embedding-english-r2)
- **Popularity:** 29 Hugging Face likes · 9,451 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The _granite-embedding-reranker-english-r2_ model uses a cross-encoder architecture to compute high-quality relevance scores between queries and documents by jointly encoding their text, enabling precise reranking based on contextual alignment.” [source](https://huggingface.co/ibm-granite/granite-embedding-reranker-english-r2)

### gte-multilingual-reranker-base

**neural-model** · by Alibaba-NLP · 306M params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-07 · active

- **What it does:** A 306M multilingual cross-encoder covering 70+ languages.
- **Good at:** One of the most used multilingual small rerankers; works with sentence-transformers.
- **Weak at:** Older generation; tasks needing long documents need chunking.
- **Research note (no link, unverified):** About 6M downloads and a Hub update in Nov 2026, so it is still very actively used.
- **Links:** [Hugging Face](https://huggingface.co/Alibaba-NLP/gte-multilingual-reranker-base) · [Paper](https://arxiv.org/abs/2407.19669)
- **Popularity:** 197 Hugging Face likes · 608,562 recent downloads · licence on record: apache-2.0

### gte-reranker-modernbert-base

**neural-model** · by Alibaba-NLP · 150M params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2025-01 · maintained

- **What it does:** A ModernBERT-based English reranker with long-context support; a sibling multilingual model exists.
- **Good at:** Good accuracy for 150M parameters with long inputs.
- **Weak at:** English-only version; larger than the sub-50M options.
- **Research note (no link, unverified):** Over a million downloads and a standard mid-size choice.
- **Links:** [Hugging Face](https://huggingface.co/Alibaba-NLP/gte-reranker-modernbert-base)
- **Family** (as declared on Hugging Face): fine-tuned from [ModernBERT (base, large)](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#modernbert-base-large); others here built on it: [VerbatimRAG extractor (verbatim-rag-modern-bert-v2, acl-verbatim-modernbert)](../documents-text/extractive-question-answering-legacy.md#verbatimrag-extractor-verbatim-rag-modern-bert-v2-acl-verbatim-modernbert)
- **Popularity:** 103 Hugging Face likes · 1,355,959 recent downloads · licence on record: apache-2.0

### Horizon-Labs multilingual-reranker-small / base

**neural-model** · by Horizon Labs · 141M (small, on mmBERT-small); base is larger params · needs about 0.3 GB of memory (estimate) · runs on cpu, browser, nvidia · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** A 40+ language cross-encoder distilled from Qwen3-Reranker-4B into a model about 28x smaller, trained on openly licensed web text, with ONNX files for CPU and the browser (transformers.js).
- **Good at:** Cross-language reranking in a browser or on CPU with an Apache licence.
- **Weak at:** Distilled from a bigger model so it inherits its biases; new and lightly reviewed.
- **Research note (no link, unverified):** Downloads are in the hundreds of thousands.
- **Links:** [Hugging Face](https://huggingface.co/Horizon-Labs/multilingual-reranker-small)
- **Family** (as declared on Hugging Face): quantized from [jhu-clsp/mmBERT-small](https://huggingface.co/jhu-clsp/mmBERT-small)
- **Popularity:** 3 Hugging Face likes · 167,271 recent downloads · licence on record: apache-2.0

### hs-rerank-1

**neural-model** · by Hindsight (Vectorize) · 114M (about 15M transformer, 98M embedding table) params · needs about 0.15 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2026-10 · active

- **What it does:** A multilingual cross-encoder reranker (English, Spanish, French, German, Portuguese, Japanese, Korean, Chinese) for the Hindsight agent-memory project; supports 8k inputs, ships an int8 ONNX export for CPU and fp16 safetensors for GPU, and serves on Hugging Face TEI.
- **Good at:** Multilingual reranking at roughly 15M compute with a permissive licence and a CPU-ready export.
- **Weak at:** Built for one project's memory-search use; little independent evaluation.
- **Research note (no link, unverified):** Already pulled millions of times.
- **Links:** [Hugging Face](https://huggingface.co/hindsight-ai/hs-rerank-1)
- **Family** (as declared on Hugging Face): fine-tuned from [jhu-clsp/mmBERT-small](https://huggingface.co/jhu-clsp/mmBERT-small)
- **Popularity:** 10 Hugging Face likes · 2,806,000 recent downloads · licence on record: mit

### japanese-reranker-tiny-v2

**neural-model** · by hotchpotch · 29M params · needs about 0.1 GB of memory (estimate) · runs on cpu, browser · licence: MIT · released 2025-05 · maintained

- **What it does:** A tiny cross-encoder reranker trained for Japanese text.
- **Good at:** CPU-friendly Japanese reranking with a clean licence.
- **Weak at:** Japanese only.
- **Research note (no link, unverified):** Representative of the language-specific tiny rerankers appearing for Japanese, Korean and Polish.
- **Links:** [Hugging Face](https://huggingface.co/hotchpotch/japanese-reranker-tiny-v2)
- **Family** (as declared on Hugging Face): quantized from [cl-nagoya/ruri-v3-pt-30m](https://huggingface.co/cl-nagoya/ruri-v3-pt-30m)
- **Popularity:** 6 Hugging Face likes · 1,404 recent downloads · licence on record: mit

### Jina reranker v2 / v3 / v3.5

**neural-model** · by Jina AI · v2 base multilingual; v3 0.6B (597M) params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-NC-4.0 (non-commercial) · released 2025-09 · active

- **What it does:** Jina's newer multilingual rerankers (v3 at 0.6B uses a listwise approach).
- **Good at:** Strong multilingual quality for local research use.
- **Weak at:** Non-commercial licence stops production use without a deal.
- **Research note (no link, unverified):** Widely used in hobby projects; the licence is the usual complaint.
- **Links:** [Hugging Face](https://huggingface.co/jinaai/jina-reranker-v3)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3 0.6B and 1.7B](../how-people-use-them-app-level-categories/background-task-models-for-chat-apps.md#qwen3-06b-and-17b)
- **Popularity:** 146 Hugging Face likes · 739,521 recent downloads · licence on record: cc-by-nc-4.0

### jina-reranker-v1-tiny-en / turbo-en

**neural-model** · by Jina AI · 33M (tiny), 38M (turbo) params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: Apache-2.0 · released 2024-04 · maintained

- **What it does:** Compact English rerankers from Jina designed for fast CPU use, with GGUF conversions available.
- **Good at:** Small Apache-licensed English rerankers with a handy long-context design.
- **Weak at:** Later Jina models (v2, v3, v3.5) are non-commercial (CC-BY-NC-4.0).
- **Research note (no link, unverified):** A reasonable pick when MiniLM is too short-context.
- **Links:** [Hugging Face](https://huggingface.co/jinaai/jina-reranker-v1-tiny-en)
- **Popularity:** 30 Hugging Face likes · 12,940 recent downloads · licence on record: apache-2.0

### LFM2.5-ColBERT-350M

**neural-model** · by Liquid AI · 350M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: LFM Open License v1.0 (custom) · released 2026-05 · active

- **What it does:** A late-interaction retriever and reranker built on Liquid's hybrid LFM2.5 backbone, sold alongside an LFM2.5 embedding model of the same size.
- **Good at:** On-device retrieval with long context at 350M.
- **Weak at:** Custom licence; larger than the sub-100M options.
- **What people say:** One thread asks whether the model works for Russian, and the maintainers say it was not trained on Russian pairs but should generalise, with fine-tuning suggested if it underperforms.
- **Links:** [Hugging Face](https://huggingface.co/LiquidAI/LFM2.5-ColBERT-350M)
- **Family** (as declared on Hugging Face): fine-tuned from [LiquidAI/LFM2.5-350M-Base](https://huggingface.co/LiquidAI/LFM2.5-350M-Base)
- **Discussion:** [1](https://huggingface.co/LiquidAI/LFM2.5-ColBERT-350M/discussions/2)
- **Popularity:** 125 Hugging Face likes · 34,617 recent downloads · licence on record: other
- **When to use it, from the project's page** (picked by a model, not rewritten): “E-commerce: find products across many languages with semantic search at scale.” [source](https://huggingface.co/LiquidAI/LFM2.5-ColBERT-350M)

### llama-nemotron-rerank-1b-v2

**neural-model** · by NVIDIA · 1.2B params · needs about 1.3 GB of memory (estimate) · runs on nvidia, cpu · licence: NVIDIA custom licence (Hub tag 'other') · released 2025 · active

- **What it does:** A bidirectional Llama-based multilingual cross-encoder reranker; custom code required.
- **Good at:** Multilingual reranking on a single small GPU.
- **Weak at:** Custom licence, custom code, bigger than MiniLM-class rerankers.
- **Research note (no link, unverified):** About 4.4M downloads.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/llama-nemotron-rerank-1b-v2)
- **Popularity:** 68 Hugging Face likes · 20,978 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “The Llama Nemotron Reranking 1B model is a transformer cross-encoder fine-tuned with contrastive learning.” [source](https://huggingface.co/nvidia/llama-nemotron-rerank-1b-v2)
- **When to use it, from the project's page** (picked by a model, not rewritten): “The Llama Nemotron Reranking 1B model is optimized for providing a logit score that represents how relevant a document(s) is to a given query.” “The model was fine-tuned for multilingual, cross-lingual text question-answering retrieval, with support for long documents (up to 8192 tokens).” “The Llama Nemotron Reranking 1B model is most suitable for users who want to improve their multilingual retrieval tasks by reranking a set of candidates for a given question.” [source](https://huggingface.co/nvidia/llama-nemotron-rerank-1b-v2)

### ms-marco-MiniLM-L6-v2 / L4 / L2 and TinyBERT-L2

**neural-model** · by Sentence-Transformers (UKP Lab) · 22.7M (L6), 4.4M (TinyBERT-L2 and MiniLM-L2) params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, apple, browser, phone · licence: Apache-2.0 · released 2022-03 · maintained

- **What it does:** The classic MS MARCO cross-encoders trained for English passage reranking; L6 is the long-time default, TinyBERT-L2 and MiniLM-L2 trade accuracy for speed.
- **Good at:** Dependable, tiny, fast on CPU, supported everywhere (ONNX, FlashRank, LangChain, Haystack).
- **Weak at:** Limited to 512 tokens, English, trained only on web-question data so weaker on code and long documents; surpassed by ettin and newer.
- **Research note (no link, unverified):** Still the most downloaded reranker on the Hub by a wide margin, which tells you it is the pipeline default; commentators using newer ones report it is the baseline to beat.
- **Links:** [Hugging Face](https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2)
- **Family** (as declared on Hugging Face): quantized from [cross-encoder/ms-marco-MiniLM-L12-v2](https://huggingface.co/cross-encoder/ms-marco-MiniLM-L12-v2)
- **Popularity:** 328 Hugging Face likes · 51,689,216 recent downloads · licence on record: apache-2.0

### mxbai-rerank xsmall / base (v1)

**neural-model** · by Mixedbread · 71M (xsmall), 184M (base) params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-02 · maintained

- **What it does:** Small cross-encoders from Mixedbread with an Apache licence; the v2 line (0.5B and 1.5B) is RL-trained and covered in Mixedbread's blog.
- **Good at:** Solid xsmall option with a clean licence.
- **Weak at:** Older; ettin has taken over the small tier.
- **What people say:** Steady downloads; Mixedbread's v2 blog got only a little HN attention.
- **Links:** [Hugging Face](https://huggingface.co/mixedbread-ai/mxbai-rerank-xsmall-v1) · [Home](https://www.mixedbread.com/blog/mxbai-rerank-v2)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43356579)
- **Popularity:** 59 Hugging Face likes · 256,670 recent downloads · licence on record: apache-2.0

### mxbai-rerank-base-v2

**neural-model** · by Mixedbread · 0.5B (Qwen2.5-based) params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-03 · active

- **What it does:** A reinforcement-learning-trained multilingual reranker built on a 0.5B Qwen2.5 backbone.
- **Good at:** Multilingual reranking at under a gigabyte with a permissive licence.
- **Weak at:** Larger and slower than MiniLM cross-encoders; LLM-style loading.
- **Research note (no link, unverified):** About 838K downloads at last look; used in leaderboards such as hakari-bench.
- **Links:** [Hugging Face](https://huggingface.co/mixedbread-ai/mxbai-rerank-base-v2) · [Paper](https://arxiv.org/abs/2506.03487)
- **Popularity:** 66 Hugging Face likes · 23,515 recent downloads · licence on record: apache-2.0

### Qwen3-Reranker-0.6B

**neural-model** · by Alibaba Qwen · 0.6B params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: Apache-2.0 · released 2025-05 · active

- **What it does:** A multilingual LLM-based reranker that scores query-document pairs with an instruction prompt; GGUF (Q8_0), sequence-classification and vLLM builds exist for the 0.6B and 4B sizes.
- **Good at:** Strong multilingual relevance judgements with instruction control; widely packaged for llama.cpp and vLLM.
- **Weak at:** Heavier than MiniLM-class models; needs the right prompt wrapper; slower on CPU.
- **What people say:** Popular enough to have several community conversions (sequence-classification and GGUF forks) that exist to make it easier to run in standard pipelines.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-Reranker-0.6B) · [Home](https://qwenlm.github.io/blog/qwen3-embedding/)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3-0.6B-Base](https://huggingface.co/Qwen/Qwen3-0.6B-Base)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44192624)
- **Popularity:** 433 Hugging Face likes · 1,328,380 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50120300) · [2](https://news.ycombinator.com/item?id=49918498) · [3](https://news.ycombinator.com/item?id=47585050)

### Rubric-style relevance with decision models (Jev-style)

**classical-method** · by various (TypeSafe Jev, community clones) · memory need unknown · runs on nvidia, cpu · licence: varies; some open-weight clones are Apache-2.0 · released 2026-09 · active

- **What it does:** Scores each query-passage pair by asking a decision model yes/no or 1-10 questions and summing the probabilities; a way to steer a reranker with a rubric instead of training one.
- **Good at:** Steerable relevance without new training; one write-up found it close to the best hosted reranker.
- **Weak at:** The authors still preferred a hosted reranker on score, cost and latency; each pair needs a model call, and it is only as good as the rubric questions.
- **What people say:** A kapa.ai blog and an October 2026 HN thread ('Bag of Decisions Reranker') debate it: commenters call it a rediscovery of natural language inference and ask for an LLM-only baseline.
- **Links:** [Home](https://www.kapa.ai/blog/jev-reranker-benchmark)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50034950)

### SPLADE v3

**neural-model** · by Naver · BERT-base (about 110M) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-NC-SA-4.0 (non-commercial; gated) · released 2024-03 · maintained

- **What it does:** A learned sparse retriever that expands text into weighted vocabulary terms for use in inverted indexes alongside BM25.
- **Good at:** Better first-stage recall than BM25 with an ordinary inverted index.
- **Weak at:** Non-commercial licence; gated.
- **What people say:** A commenter asked whether SPLADE v3 could replace hybrid dense plus BM25 search for technical text, since dense retrieval was weak on technical words and the v3 models looked promising for balancing semantic and lexical matching.
- **Links:** [Hugging Face](https://huggingface.co/naver/splade-v3) · [Paper](https://arxiv.org/abs/2403.06789)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45647160)
- **Popularity:** 122 Hugging Face likes · 80,881 recent downloads · licence on record: cc-by-nc-sa-4.0

### Tencent Yuanbao Reranker (0.4B / 0.6B / 2B)

**neural-model** · by Tencent · 0.4B, 0.6B, 2B params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 for the community 0.6B copy; 'other' licence for the Tencent 0.4B and 2B releases · released 2026-11 · active

- **What it does:** Recent Chinese-search rerankers from Tencent's Yuanbao team, available at 0.4B to 2B.
- **Good at:** Strong Chinese and multilingual search relevance for the size, per the vendor.
- **Weak at:** Brand new; licence terms vary by release.
- **Research note (no link, unverified):** Released in November 2026 and only a handful of downloads so far.
- **Links:** [Hugging Face](https://huggingface.co/Yuanbao-Search/Yuanbao-Reranker-0.6B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3 0.6B and 1.7B](../how-people-use-them-app-level-categories/background-task-models-for-chat-apps.md#qwen3-06b-and-17b)
- **Popularity:** 3 Hugging Face likes · 511 recent downloads · licence on record: apache-2.0

### bge-reranker-base

**neural-model** · by BAAI · 278M params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2023-09 · stale

- **What it does:** The English/Chinese XLM-RoBERTa cross-encoder from the BGE family, with ONNX builds.
- **Good at:** Widely supported default in RAG frameworks.
- **Weak at:** Superseded by bge-reranker-v2-m3 and newer.
- **Research note (no link, unverified):** Hub shows about 56M downloads, mostly pinned by frameworks and tutorials.
- **Links:** [Hugging Face](https://huggingface.co/BAAI/bge-reranker-base)
- **Popularity:** 248 Hugging Face likes · 1,524,897 recent downloads · licence on record: mit

## Where to watch

- cross-encoder, sentence-transformers and tomaarsen on Hugging Face
- answerdotai, lightonai (PyLate), mixedbread-ai
- Qwen and BAAI
- Horizon-Labs and hindsight-ai
- r/LocalLLaMA and r/Rag threads on rerankers
- Tom Aarsen's blog posts
