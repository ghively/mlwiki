# Late-interaction retrieval (ColBERT)

*Family: [Retrieval & embeddings](README.md) · 20 entries · maturity: moving-fast · researched 2026-12-02*

Stores one small vector per token and scores a query against a document by matching each query token to its best document token (MaxSim), giving sharper search than one vector per document.

**Uses:** Reasoning-heavy and agentic search; Long documents and out-of-domain corpora; Local semantic code search; Cheap re-ranking of a shortlist

## State of play

Late interaction went from a research topic to practical local tooling over 2025-2026. Models range from sub-20M (mxbai-edge-colbert 17M/32M, answerai-colbert-small 33M, NeuML's tiny colbert-atto family) through 150M ModernBERT-based LateOn, GTE-ModernColBERT and ColBERT-Zero (the first large-scale ColBERT pretrained only on public data) to 350M multilingual LFM2.5-ColBERT and Perplexity's multimodal late model. Libraries made training and serving easy: LightOn's PyLate (training), pylate-rs, fast-plaid and NextPlaid (Rust engines), plus Sentence Transformers 6's native multi-vector support, txtai 9 and FastEmbed. The agent-search crowd (ColGREP, Agent-ModernColBERT, Reason-ModernColBERT) is the most active user base. Open problems: storage size of multi-vector indexes, compatibility with compression schemes like MUVERA, silent pitfalls in loaders (a ColBERT repo can include extra heads that standard loaders ignore), and non-commercial licences on the best reasoning-tuned models.

## What's still missing

No open multi-vector model is both small and strongly multilingual with a fully permissive licence (the best reasoning-tuned ones are CC-BY-NC). Index size and clean compression (MUVERA-style) remain open; the loaders sometimes silently drop model components. There is no mature llama.cpp or Ollama path for late-interaction scoring.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Agent-ModernColBERT](#agent-moderncolbert) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [answerai-colbert-small-v1](#answerai-colbert-small-v1) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [BGE-M3 (multi-vector mode)](#bge-m3-multi-vector-mode) | neural-model | 1.2 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | maintained |
| [ColBERT (Stanford library) / PLAID](#colbert-stanford-library--plaid) | library | ? | ? | cpu, nvidia | MIT | maintained |
| [colbert-bert-tiny and the colbert-atto family](#colbert-bert-tiny-and-the-colbert-atto-family) | neural-model | 20 MB | ≤16 GB | cpu, mcu, phone, browser | Apache-2.0 | active |
| [ColBERT-Zero](#colbert-zero) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [GTE-ModernColBERT-v1](#gte-moderncolbert-v1) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [jina-colbert-v2](#jina-colbert-v2) | neural-model | 1.2 GB | ≤16 GB | nvidia, cpu, apple | CC-BY-NC-4.0 (non-commercial) | maintained |
| [LateOn (149M)](#lateon-149m) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple, amd | Apache-2.0 | active |
| [LFM2.5-ColBERT-350M](#lfm25-colbert-350m) | neural-model | 0.7 GB | ≤16 GB | cpu, nvidia, apple, phone | LFM Open License v1.0 | active |
| [MUVERA (fixed-dimensional encodings)](#muvera-fixed-dimensional-encodings) | classical-method | ? | ? | cpu | paper method; implementations vary | active |
| [mxbai-edge-colbert-v0 (17M / 32M)](#mxbai-edge-colbert-v0-17m--32m) | neural-model | 70 MB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | active |
| [NextPlaid / fast-plaid](#nextplaid--fast-plaid) | library | ? | ? | cpu, nvidia, apple, amd | Apache-2.0 (NextPlaid) / MIT (fast-plaid) | active |
| [pplx-embed-v2-late (0.6B / 9B)](#pplx-embed-v2-late-06b--9b) | neural-model | 1.2 GB | ≤16 GB | nvidia, apple, cpu | MIT | active |
| [PyLate](#pylate) | library | ? | ? | cpu, nvidia, apple | MIT | active |
| [Reason-ModernColBERT](#reason-moderncolbert) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-NC-4.0 (non-commercial) | maintained |
| [SmallReason-ColBERT-32M](#smallreason-colbert-32m) | neural-model | 70 MB | ≤16 GB | cpu, nvidia, apple | CC-BY-NC-4.0 (non-commercial) | active |
| [txtai (late-interaction support)](#txtai-late-interaction-support) | library | ? | ? | cpu, nvidia, apple | Apache-2.0 | active |
| [ColBERTv2](#colbertv2) | neural-model | 0.25 GB | ≤16 GB | cpu, nvidia, apple | MIT | superseded |
| [RAGatouille](#ragatouille) | library | ? | ? | cpu, nvidia | Apache-2.0 | stale |

## Entries

### Agent-ModernColBERT

**neural-model** · by LightOn · 149M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-05 · active

- **What it does:** A ModernColBERT tuned for deep-research agents that issue iterative search queries and browse the web.
- **Good at:** Agentic web search retrieval where queries are long and self-generated.
- **Weak at:** Niche; GGUF conversions are community-made.
- **Research note (no link, unverified):** Small downloads (650 monthly) but 35 likes; used as the basis for agent search experiments.
- **Links:** [Hugging Face](https://huggingface.co/lightonai/Agent-ModernColBERT)
- **Family** (as declared on Hugging Face): fine-tuned from [GTE-ModernColBERT-v1](../retrieval-embeddings/late-interaction-retrieval-colbert.md#gte-moderncolbert-v1)
- **Popularity:** 35 Hugging Face likes · 643 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “It maps sentences & paragraphs to sequences of 128-dimensional dense vectors and can be used for semantic textual similarity using the MaxSim operator.” [source](https://huggingface.co/lightonai/Agent-ModernColBERT)

### answerai-colbert-small-v1

**neural-model** · by Answer.AI · 33M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-08 · maintained

- **What it does:** A 33M ColBERT that trains from a small-footprint distilled base and became the standard tiny late-interaction model; ONNX (MUVERA) builds were posted in 2026.
- **Good at:** Small enough for CPU and edge; strong for its size; widely supported (PyLate, FastEmbed, RAGatouille, Sentence Transformers).
- **Weak at:** Short context (512); English only.
- **What people say:** 134k monthly downloads; a Hub user asked about slow CPU performance on 16 GB RAM (no resolution recorded), and the model was used to debug a PyLate MUVERA question.
- **Links:** [Hugging Face](https://huggingface.co/answerdotai/answerai-colbert-small-v1)
- **Discussion:** [1](https://github.com/lightonai/pylate/issues/142) · [2](https://huggingface.co/answerdotai/answerai-colbert-small-v1/discussions/11)
- **Popularity:** 167 Hugging Face likes · 132,283 recent downloads · licence on record: apache-2.0

### BGE-M3 (multi-vector mode)

**neural-model** · by BAAI · 568M params · needs about 1.2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2024-01 · maintained

- **What it does:** The same BGE-M3 model that gives dense vectors also emits per-token ColBERT vectors, so a single deployment can do dense, sparse and late-interaction search.
- **Good at:** One model for hybrid multi-vector search across 100+ languages.
- **Weak at:** Not as strong as dedicated ColBERTs; index size.
- **What people say:** Practitioners use BGE-M3 as the local embedder behind memory and search tools, often served through Ollama. One user says it is clearly stronger than the alternative they tried for their retrieval work. Its 8,192-token input window is also noted.
- **Links:** [Hugging Face](https://huggingface.co/BAAI/bge-m3)
- **Family** (as declared on Hugging Face): others here built on it: [Vietnamese_Embedding_v2](../retrieval-embeddings/language-specific-retrieval-models.md#vietnamese_embedding_v2), [Llama-Karmx-Indic-Embedding-bge-m3](../retrieval-embeddings/language-specific-retrieval-models.md#llama-karmx-indic-embedding-bge-m3), [KURE-v1](../retrieval-embeddings/language-specific-retrieval-models.md#kure-v1)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47078119) · [2](https://news.ycombinator.com/item?id=46083076) · [3](https://news.ycombinator.com/item?id=49740582)
- **Popularity:** 3,658 Hugging Face likes · 37,635,195 recent downloads · licence on record: mit

### ColBERT (Stanford library) / PLAID

**library** · by Stanford (Khattab and Zaharia lab) · memory need unknown · runs on cpu, nvidia · licence: MIT · released 2020 · maintained

- **What it does:** The original ColBERT research codebase including the PLAID efficient index.
- **Good at:** Research reproducibility; the reference implementation.
- **Weak at:** Heavy to deploy; superseded by Rust engines for local use.
- **Research note (no link, unverified):** About 4k stars, last push Oct 2025.
- **Links:** [Repo](https://github.com/stanford-futuredata/ColBERT)
- **Popularity:** 3,966 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44387617) · [2](https://news.ycombinator.com/item?id=39945474)

### colbert-bert-tiny and the colbert-atto family

**neural-model** · by NeuML (txtai) · 4.4M (bert-tiny) down to under 1M (atto variants up to ~25M) params · needs about 20 MB of memory (estimate) · runs on cpu, mcu, phone, browser · licence: Apache-2.0 · released 2025-08 · active

- **What it does:** Micro ColBERT models for txtai (down to 9k parameters with 16-dimension vectors) fine-tuned with PyLate for embedded and edge search.
- **Good at:** Smallest ColBERTs in existence for toy, device or test deployments; direct txtai integration.
- **Weak at:** Aggressively shrunk, so quality is experimental.
- **Research note (no link, unverified):** colbert-bert-tiny has 76k monthly downloads, mostly from testing pipelines; the atto family was released in Nov 2026.
- **Links:** [Hugging Face](https://huggingface.co/NeuML/colbert-bert-tiny) · [Repo](https://github.com/neuml/txtai)
- **Family** (as declared on Hugging Face): fine-tuned from [google/bert_uncased_L-2_H-128_A-2](https://huggingface.co/google/bert_uncased_L-2_H-128_A-2)
- **Popularity:** 13,768 GitHub stars · 2 Hugging Face likes · 78,084 recent downloads · licence on record: apache-2.0

### ColBERT-Zero

**neural-model** · by LightOn · 149M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** The first large-scale ColBERT fully pre-trained from scratch on public data only (rather than a small distillation step on a dense model), with a published recipe.
- **Good at:** Fully reproducible training; good for researchers and compliance-sensitive teams needing open data provenance.
- **Weak at:** English; benchmark-oriented positioning.
- **Research note (no link, unverified):** Paper and blog published with the model; Sentence Transformers usage added by a PR.
- **Links:** [Hugging Face](https://huggingface.co/lightonai/ColBERT-Zero) · [Paper](https://arxiv.org/abs/2602.16609) · [Home](https://huggingface.co/blog/lightonai/colbert-zero)
- **Popularity:** 45 Hugging Face likes · 9,538 recent downloads · licence on record: apache-2.0

### GTE-ModernColBERT-v1

**neural-model** · by LightOn (on Alibaba GTE-ModernBERT) · 149M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-04 · maintained

- **What it does:** A ModernBERT-based ColBERT with 8k context, trained with PyLate, widely used as the strong open general-purpose ColBERT.
- **Good at:** Long documents (up to 8k), English general retrieval, PyLate/NextPlaid-compatible.
- **Weak at:** English; CPU inference can be slow without patches (a PyLate thread discusses a CPU monkey-patch).
- **What people say:** A PyLate maintainer recommended a code patch to run it on CPU; the model has become the baseline for newer LightOn ColBERTs.
- **Links:** [Hugging Face](https://huggingface.co/lightonai/GTE-ModernColBERT-v1)
- **Family** (as declared on Hugging Face): quantized from [Alibaba-NLP/gte-modernbert-base](https://huggingface.co/Alibaba-NLP/gte-modernbert-base); others here built on it: [Agent-ModernColBERT](../retrieval-embeddings/late-interaction-retrieval-colbert.md#agent-moderncolbert), [Reason-ModernColBERT](../retrieval-embeddings/late-interaction-retrieval-colbert.md#reason-moderncolbert)
- **Discussion:** [1](https://github.com/lightonai/pylate/issues/142)
- **Popularity:** 181 Hugging Face likes · 16,251 recent downloads · licence on record: apache-2.0

### jina-colbert-v2

**neural-model** · by Jina AI · 559M params · needs about 1.2 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: CC-BY-NC-4.0 (non-commercial) · released 2024-08 · maintained

- **What it does:** A multilingual (89 languages) ColBERT with 8k context and Matryoshka vector sizes (down to 64 dims).
- **Good at:** Multilingual late interaction with long context; community int8/int4 ONNX and MLX conversions.
- **Weak at:** Non-commercial licence; large for a ColBERT.
- **What people say:** Used by a txtai maintainer in MUVERA experiments, where it behaved well, supporting the view that the compression, not the model, was the problem.
- **Links:** [Hugging Face](https://huggingface.co/jinaai/jina-colbert-v2)
- **Discussion:** [1](https://github.com/lightonai/pylate/issues/142)
- **Popularity:** 150 Hugging Face likes · 126,552 recent downloads · licence on record: cc-by-nc-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “JinaColBERT V2: A General-Purpose Multilingual Late Interaction Retriever.” [source](https://huggingface.co/jinaai/jina-colbert-v2)

### LateOn (149M)

**neural-model** · by LightOn · 149M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: Apache-2.0 · released 2026-03 · active

- **What it does:** LightOn's flagship general-purpose ColBERT, with unsupervised and regularized checkpoints.
- **Good at:** Strong open English ColBERT with several checkpoints for research.
- **Weak at:** Not multilingual; storage cost of per-token vectors.
- **Research note (no link, unverified):** 12k monthly downloads; community uses it through ColGREP and NextPlaid.
- **Links:** [Hugging Face](https://huggingface.co/lightonai/LateOn)
- **Popularity:** 55 Hugging Face likes · 12,757 recent downloads · licence on record: apache-2.0

### LFM2.5-ColBERT-350M

**neural-model** · by Liquid AI · 353M params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: LFM Open License v1.0 · released 2026-05 · active

- **What it does:** A multilingual (11 languages) late-interaction model on the LFM2.5 edge backbone with MLX 4-bit and 8-bit builds and GGUF.
- **Good at:** Multilingual ColBERT with fast per-query speed and Apple-silicon builds; cross-lingual search.
- **Weak at:** Custom licence; bigger index per document than a dense model.
- **What people say:** Users asked about Russian, a language not in training; the vendor says it generalises and recommends fine-tuning with PyLate.
- **Links:** [Hugging Face](https://huggingface.co/LiquidAI/LFM2.5-ColBERT-350M) · [Home](https://www.liquid.ai/blog/lfm2-5-retrievers)
- **Family** (as declared on Hugging Face): fine-tuned from [LiquidAI/LFM2.5-350M-Base](https://huggingface.co/LiquidAI/LFM2.5-350M-Base)
- **Discussion:** [1](https://huggingface.co/LiquidAI/LFM2.5-ColBERT-350M/discussions/2)
- **Popularity:** 125 Hugging Face likes · 34,617 recent downloads · licence on record: other
- **When to use it, from the project's page** (picked by a model, not rewritten): “E-commerce: find products across many languages with semantic search at scale.” [source](https://huggingface.co/LiquidAI/LFM2.5-ColBERT-350M)

### MUVERA (fixed-dimensional encodings)

**classical-method** · by Google Research · memory need unknown · runs on cpu · licence: paper method; implementations vary · released 2024 · active

- **What it does:** A way to compress a set of token vectors into one fixed-size vector so multi-vector retrieval can use ordinary single-vector indexes, with answerai-colbert-muvera ONNX models on the Hub.
- **Good at:** Lets ColBERT-style models live in standard vector databases.
- **Weak at:** Quality loss can be large; community tests with PyLate models were bad before a fix was found.
- **What people say:** A txtai maintainer found PyLate models scored poorly with MUVERA, while the PyLate authors saw no reason for the difference and suggested patches; the issue stays open.
- **Links:** [Hugging Face](https://huggingface.co/answerdotai/colbert-muvera-small-onnx)
- **Family** (as declared on Hugging Face): quantized from [NeuML/colbert-muvera-small](https://huggingface.co/NeuML/colbert-muvera-small)
- **Discussion:** [1](https://github.com/lightonai/pylate/issues/142)
- **Popularity:** licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44641885) · [2](https://news.ycombinator.com/item?id=44387617)

### mxbai-edge-colbert-v0 (17M / 32M)

**neural-model** · by Mixedbread · 17M / 32M params · needs about 70 MB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2025-10 · active

- **What it does:** Edge-sized ColBERTs (64-dim vectors, ONNX exports) aimed at local RAG and CPU/GPU re-ranking, with long-context improvements over ColBERTv2.
- **Good at:** Smallest serious ColBERT models; designed for on-device retrieval and fast reranking; ONNX included.
- **Weak at:** Edge-sized recall ceiling; English.
- **What people say:** The tech report says the goal is local retrieval and efficient reranking on CPU or GPU; community PRs added Sentence Transformers and ColGREP ONNX support.
- **Links:** [Hugging Face](https://huggingface.co/mixedbread-ai/mxbai-edge-colbert-v0-32m) · [Paper](https://arxiv.org/abs/2510.14880) · [Home](https://www.mixedbread.com/blog/edge-v0)
- **Family** (as declared on Hugging Face): others here built on it: [SmallReason-ColBERT-32M](../retrieval-embeddings/late-interaction-retrieval-colbert.md#smallreason-colbert-32m)
- **Discussion:** [1](https://huggingface.co/mixedbread-ai/mxbai-edge-colbert-v0-32m/discussions/1)
- **Popularity:** 52 Hugging Face likes · 9,002 recent downloads · licence on record: apache-2.0

### NextPlaid / fast-plaid

**library** · by LightOn · memory need unknown · runs on cpu, nvidia, apple, amd · licence: Apache-2.0 (NextPlaid) / MIT (fast-plaid) · released 2025-06 · active

- **What it does:** Rust multi-vector search engines (a faster PLAID implementation and the full NextPlaid server) for indexing and querying ColBERT vectors, also the engine under ColGREP.
- **Good at:** Much faster and lighter than the original PLAID for local late-interaction search.
- **Weak at:** Large dataset indexing errors were reported in PyLate integration; GPU variants are Linux/CUDA only in releases.
- **What people say:** An HN Show HN introduced fast-plaid as a Rust per-token late-interaction search; a PyLate issue reports errors indexing large datasets with it.
- **Links:** [Repo](https://github.com/lightonai/next-plaid)
- **Discussion:** [1](https://github.com/lightonai/next-plaid/issues/201)
- **Popularity:** 627 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/lightonai/next-plaid/pull/67) · [2](https://github.com/lightonai/next-plaid/pull/36)

### pplx-embed-v2-late (0.6B / 9B)

**neural-model** · by Perplexity · 0.6B (340M active) / 9B params · needs about 1.2 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT · released 2026-08 · active

- **What it does:** Multimodal ColBERT retrievers for text, images and visual documents built on Qwen3.5 with bidirectional attention; the two sizes share a vector space.
- **Good at:** Visual-document and text late interaction in one model; 0.6B can query a 9B index.
- **Weak at:** 9B version too big for 16 GB without quantization; large index size.
- **Research note (no link, unverified):** Hub card only.
- **Links:** [Hugging Face](https://huggingface.co/perplexity-ai/pplx-embed-v2-late-0.6b)
- **Popularity:** 80 Hugging Face likes · 2,544 recent downloads · licence on record: mit
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Mixed text+image inputs are not supported.” [source](https://huggingface.co/perplexity-ai/pplx-embed-v2-late-0.6b)

### PyLate

**library** · by LightOn · memory need unknown · runs on cpu, nvidia, apple · licence: MIT · released 2024-08 · active

- **What it does:** The training and inference library built on Sentence Transformers for ColBERT-style models (the standard way to train and serve the models in this list); the Rust sibling pylate-rs runs them in WASM.
- **Good at:** Training late-interaction models with the Sentence Transformers trainer; index and rerank pipelines.
- **Weak at:** Dependency problems (voyager) broke installs on Python 3.12-3.13 and Apple Silicon; MUVERA compatibility unresolved.
- **What people say:** GitHub issues show install failures from the voyager dependency on Python above 3.12 and on M-series Macs, and a long thread on getting MUVERA compression to work with PyLate models.
- **Links:** [Repo](https://github.com/lightonai/pylate)
- **Discussion:** [1](https://github.com/lightonai/pylate/issues/119) · [2](https://github.com/lightonai/pylate/issues/142)
- **Popularity:** 918 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/lightonai/pylate/pull/223) · [2](https://news.ycombinator.com/item?id=44499863)

### Reason-ModernColBERT

**neural-model** · by LightOn · 149M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-NC-4.0 (non-commercial) · released 2025-05 · maintained

- **What it does:** A ColBERT trained on reasoning-intensive retrieval data, strong on queries that need inference rather than keyword matching.
- **Good at:** Reasoning-intensive search such as technical and math questions.
- **Weak at:** Non-commercial because of its training data.
- **Research note (no link, unverified):** 251 likes, the most-liked LightOn model; German fine-tunes exist and the SmallReason paper compares against it.
- **Links:** [Hugging Face](https://huggingface.co/lightonai/Reason-ModernColBERT)
- **Family** (as declared on Hugging Face): quantized from [GTE-ModernColBERT-v1](../retrieval-embeddings/late-interaction-retrieval-colbert.md#gte-moderncolbert-v1)
- **Popularity:** 251 Hugging Face likes · 6,034 recent downloads · licence on record: cc-by-nc-4.0

### SmallReason-ColBERT-32M

**neural-model** · by University of Innsbruck (DataScience-UIBK) · 32M plus a 129-parameter importance head params · needs about 70 MB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-NC-4.0 (non-commercial) · released 2026-08 · active

- **What it does:** An ultra-small ColBERT for reasoning-intensive retrieval that adds a tiny query-side token-importance head.
- **Good at:** Reasoning-focused retrieval in only 32M parameters.
- **Weak at:** Plain PyLate loading silently ignores the importance head and returns the base model, so you must use the paper's WeightedColBERT loader; non-commercial.
- **Research note (no link, unverified):** The card itself warns that a standard load drops the head without any error, a good example of how ColBERT repos can fail silently.
- **Links:** [Hugging Face](https://huggingface.co/DataScience-UIBK/SmallReason-ColBERT-32M) · [Paper](https://huggingface.co/papers/2609.29652)
- **Family** (as declared on Hugging Face): fine-tuned from [mxbai-edge-colbert-v0 (17M / 32M)](../retrieval-embeddings/late-interaction-retrieval-colbert.md#mxbai-edge-colbert-v0-17m--32m)
- **Popularity:** 4 Hugging Face likes · 465 recent downloads · licence on record: cc-by-nc-4.0

### txtai (late-interaction support)

**library** · by NeuML · memory need unknown · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2020 · active

- **What it does:** An all-in-one embeddings database and RAG framework whose 9.0 release adds late-interaction models and a reranker pipeline.
- **Good at:** One package for index, search, rerank and RAG using the tiny NeuML ColBERTs.
- **Weak at:** Opinionated stack; late interaction needs txtai 9.0+.
- **Research note (no link, unverified):** About 13.8k stars and pushed daily.
- **Links:** [Repo](https://github.com/neuml/txtai)
- **Popularity:** 13,768 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48816301) · [2](https://news.ycombinator.com/item?id=48722985)

### ColBERTv2

**neural-model** · by Stanford (Khattab and Zaharia lab) · 110M params · needs about 0.25 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2023-06 · superseded

- **What it does:** The original widely used late-interaction retriever (BERT-base, 128-dim token vectors, PLAID index).
- **Good at:** Reference baseline everyone compares against; the Stanford ColBERT repo, RAGatouille and PyLate-format copies exist.
- **Weak at:** Old; short context (180 tokens), English only, trained with 2020-era recipes.
- **What people say:** 891k monthly downloads and still the model most tutorials reach for; RAGatouille has about 4k stars but has not been pushed since May 2025.
- **Links:** [Hugging Face](https://huggingface.co/colbert-ir/colbertv2.0) · [Repo](https://github.com/stanford-futuredata/ColBERT)
- **Discussion:** [1](https://github.com/lightonai/pylate/issues/142)
- **Popularity:** 3,966 GitHub stars · 347 Hugging Face likes · 894,680 recent downloads · licence on record: mit

### RAGatouille

**library** · by Answer.AI · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 · released 2023 · stale

- **What it does:** A Python wrapper that made the Stanford ColBERT stack easy to use for RAG.
- **Good at:** Simplest way to try ColBERTv2 on a document set.
- **Weak at:** No push since May 2025; PyLate, txtai and Sentence Transformers 6 are the maintained paths.
- **Research note (no link, unverified):** About 4k stars.
- **Links:** [Repo](https://github.com/AnswerDotAI/RAGatouille)
- **Popularity:** 3,980 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=39985846) · [2](https://github.com/AnswerDotAI/RAGatouille/issues/14) · [3](https://github.com/AnswerDotAI/RAGatouille/pull/173)

## Where to watch

- github.com/lightonai (pylate, next-plaid)
- huggingface.co/mixedbread-ai, LiquidAI, lightonai, NeuML, perplexity-ai
- BEIR, BRIGHT and BrowseComp-Plus evaluations (read cards, not scores)
- HN threads on ColBERT, ColGREP and multi-vector search
- the Sentence Transformers 6.x MultiVectorEncoder release notes
