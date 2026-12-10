# Rerankers

*Family: [Retrieval & embeddings](README.md) · 26 entries · maturity: mature · researched 2026-12-10*

Reads a query together with each candidate result and re-sorts the shortlist so the best match comes first.

**Uses:** Improving RAG answers; Site and document search; Memory retrieval for agents; Context pruning before the LLM

## State of play

Cross-encoder rerankers remain the cheapest quality upgrade to a retrieval pipeline. The old MiniLM and TinyBERT MS MARCO models still account for tens of millions of downloads, BGE-reranker-v2-m3 is the common multilingual default, and the Qwen3-Reranker family (0.6B, 4B, 8B) is the main open decoder-based line, joined by mixedbread v2, zerank, Nemotron-3.5-Rerank (text plus page images), Tencent Yuanbao and the tiny hs-rerank-1. Practitioners find rerankers help but are not magic: a local test found Qwen3-Reranker-0.6B and bge-reranker-v2-m3 statistically tied, reranking 20 candidates was enough, and a reranker cannot recover documents a weak first stage missed. CPU latency dominates (seconds per question for decoder rerankers). Two practical traps: community GGUF conversions of Qwen3-Reranker were often broken in llama.cpp (near-zero scores), and score scales differ across models so thresholds must be set per model. Licence traps: all Jina rerankers and Contextual AI v2 are non-commercial.

## What's still missing

There is still no small, Apache-2.0, instruction-following listwise reranker that runs fast on CPU. Community GGUF conversion quality is uneven. Few rerankers declare score calibration, so thresholds must be set per model. Open rerankers that reason about long documents or tables are thin.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [bge-reranker-v2-m3](#bge-reranker-v2-m3) | neural-model | 1.1 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | maintained |
| [CLM-v0.1-8B (Contrastive Language Model)](#clm-v01-8b-contrastive-language-model) | neural-model | 19.7 GB | 32 GB class | nvidia | Apache-2.0 | active |
| [ctxl-rerank-v2-instruct-multilingual](#ctxl-rerank-v2-instruct-multilingual) | neural-model | 2.7 GB | ≤16 GB | nvidia, cpu, apple | CC-BY-NC-SA-4.0 (non-commercial) | maintained |
| [Decision-model reranking ('Jev' / bag of decisions)](#decision-model-reranking-jev--bag-of-decisions) | classical-method | ? | ? | cpu, nvidia, apple | varies | active |
| [ettin-reranker (17M / 32M / 68M / 150M)](#ettin-reranker-17m--32m--68m--150m) | neural-model | 50 MB | ≤16 GB | cpu, nvidia, apple, browser | not stated on the card (trained on the open Ettin encoders, which are MIT) | active |
| [FlashRank](#flashrank) | library | ? | ? | cpu, mcu | Apache-2.0 | maintained |
| [gte-reranker-modernbert-base](#gte-reranker-modernbert-base) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [Horizon-Labs multilingual-reranker-small](#horizon-labs-multilingual-reranker-small) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [hs-rerank-1](#hs-rerank-1) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, apple, phone | MIT | active |
| [jina-reranker (v2 multilingual / v3 / v3.5)](#jina-reranker-v2-multilingual--v3--v35) | neural-model | 0.6 GB | ≤16 GB | nvidia, cpu, apple | CC-BY-NC-4.0 (non-commercial) | active |
| [llama.cpp /v1/rerank endpoint](#llamacpp-v1rerank-endpoint) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [ms-marco-MiniLM-L6-v2 (and L2 / L4 / L12)](#ms-marco-minilm-l6-v2-and-l2--l4--l12) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, amd, apple, browser | Apache-2.0 | maintained |
| [ms-marco-TinyBERT-L2-v2](#ms-marco-tinybert-l2-v2) | neural-model | 20 MB | ≤16 GB | cpu, mcu, phone, browser | Apache-2.0 | maintained |
| [mxbai-rerank-v2 (base 0.5B / large 1.5B)](#mxbai-rerank-v2-base-05b--large-15b) | neural-model | 1 GB | ≤16 GB | nvidia, cpu, apple, amd | Apache-2.0 | maintained |
| [mxbai-rerank-xsmall-v1](#mxbai-rerank-xsmall-v1) | neural-model | 0.15 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | maintained |
| [Nemotron-3.5-Rerank (1B / 8B)](#nemotron-35-rerank-1b--8b) | neural-model | 3.1 GB | ≤16 GB | nvidia, cpu | OpenMDW-1.1 (open model licence; commercial use allowed) | active |
| [Provence / open-provence](#provence--open-provence) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, apple | Naver: CC-BY-NC-ND-4.0 (non-commercial); open-provence: MIT | maintained |
| [Qwen3-Reranker (0.6B / 4B / 8B)](#qwen3-reranker-06b--4b--8b) | neural-model | 1.2 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 | active |
| [Qwen3-Reranker-8B (bf16)](#qwen3-reranker-8b-bf16) | neural-model | 17 GB | 32 GB class | nvidia, apple, amd | Apache-2.0 | active |
| [Qwen3-VL-Reranker-2B](#qwen3-vl-reranker-2b) | neural-model | 4.3 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [Qwen3-VL-Reranker-8B (bf16)](#qwen3-vl-reranker-8b-bf16) | neural-model | 19 GB | 32 GB class | nvidia, apple, amd | Apache-2.0 | active |
| [rerankers (library)](#rerankers-library) | library | ? | ? | cpu, nvidia, apple | Apache-2.0 | maintained |
| [ruri-v3-reranker-310m (Japanese) and other language-specific rerankers](#ruri-v3-reranker-310m-japanese-and-other-language-specific-rerankers) | neural-model | 0.7 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [Tencent Yuanbao Reranker (0.4B to 8B)](#tencent-yuanbao-reranker-04b-to-8b) | neural-model | 0.9 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 (Yuanbao-Search 0.6B); 'other' on the Tencent v1.5 cards | active |
| [zerank-1-small / zerank-2](#zerank-1-small--zerank-2) | neural-model | 3.4 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 (weights re-listed in 2026) | maintained |
| [bge-reranker-base](#bge-reranker-base) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | superseded |

## Entries

### bge-reranker-v2-m3

**neural-model** · by BAAI · 568M params · needs about 1.1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2024-03 · maintained

- **What it does:** The standard open multilingual cross-encoder (XLM-R-large) with 8k input; GGUF builds are widely used with llama.cpp's rerank endpoint.
- **Good at:** Reliable multilingual reranking; fast enough on CPU at top-20; well-supported across stacks; language-tuned forks (Korean, Polish) exist.
- **Weak at:** Returns raw logits (apply sigmoid); heavier than small BERT rerankers; older than the Qwen3 line.
- **What people say:** 14 million monthly downloads. A CPU pgvector benchmark in Spanish found it statistically tied with Qwen3-Reranker-0.6B, and several times faster on CPU; reranking 20 candidates was enough and 50 added cost without gain.
- **Links:** [Hugging Face](https://huggingface.co/BAAI/bge-reranker-v2-m3) · [Repo](https://github.com/FlagOpen/FlagEmbedding)
- **Family** (as declared on Hugging Face): others here built on it: [XProvence (xprovence-reranker-bgem3-v2)](../documents-text/prompt-compression-and-context-pruning.md#xprovence-xprovence-reranker-bgem3-v2), [semantic-highlight-bilingual-v1](../documents-text/prompt-compression-and-context-pruning.md#semantic-highlight-bilingual-v1)
- **Discussion:** [1](https://jacar.es/en/local-reranking-llama-cpp-pgvector/)
- **Popularity:** 12,384 GitHub stars · 1,232 Hugging Face likes · 14,108,645 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47161787)

### CLM-v0.1-8B (Contrastive Language Model)

**neural-model** · by Contrastive-LM · 8B params · needs about 19.7 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2026-09 · active

- **What it does:** A scorer that adds two small projection heads on a frozen Qwen3-8B encoder and ranks candidate actions or tool calls for a given state using contrastive similarity. It is served through a companion Python package together with a separate vLLM encoder server.
- **Good at:** Ranking many candidate actions for one state, where action and state embeddings are encoded separately and can be reused.
- **Weak at:** Built for agent action ranking rather than general document search, and it needs a second model server running alongside it.
- **What people say:** One thread asks why the model uses Qwen3-8B as its base, and the reply clarifies that Qwen3-8B serves only as a frozen encoder.
- **Links:** [Hugging Face](https://huggingface.co/Contrastive-LM/CLM-v0.1-8B) · [Home](https://contrastive-lm.notion.site)
- **Discussion:** [1](https://huggingface.co/Contrastive-LM/CLM-v0.1-8B/discussions/3)

### ctxl-rerank-v2-instruct-multilingual

**neural-model** · by Contextual AI · 1.3B (also ~3B and 6B) params · needs about 2.7 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: CC-BY-NC-SA-4.0 (non-commercial) · released 2025-08 · maintained

- **What it does:** An instruction-following multilingual reranker you can steer with natural-language instructions on how to rank.
- **Good at:** Instruction-following ranking (e.g. 'prefer recent, official sources').
- **Weak at:** Non-commercial, share-alike licence; low download count.
- **Research note (no link, unverified):** Announced with a Show HN thread; adoption is modest (under 1k monthly downloads).
- **Links:** [Hugging Face](https://huggingface.co/ContextualAI/ctxl-rerank-v2-instruct-multilingual-1b)
- **Popularity:** 12 Hugging Face likes · 726 recent downloads · licence on record: cc-by-nc-sa-4.0

### Decision-model reranking ('Jev' / bag of decisions)

**classical-method** · by community (Doug Turnbull and others) · small encoder (decision-model family) params · memory need unknown · runs on cpu, nvidia, apple · licence: varies · released 2026-10 · active

- **What it does:** A technique where an LLM expands a query into several yes/no questions and a small local decision model scores each document's probability of 'yes' to each, then sums the scores to rerank.
- **Good at:** Cheap per-document scoring once the LLM expands the query once; explainable.
- **Weak at:** Needs an LLM call for query expansion; HN commenters note it resembles natural-language inference and want an LLM-only baseline.
- **What people say:** HN discussion argues about whether to sum or multiply the scores and whether pure LLM reranking would do as well; a second post titled 'Jev is NOT a reranker (but wow it's close)' appeared.
- **Links:** [Home](https://softwaredoug.com/blog/2026/10/08/bag-of-decisions.html)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50034950)

### ettin-reranker (17M / 32M / 68M / 150M)

**neural-model** · by community (Tom Aarsen / Sentence Transformers) · 17M / 32M / 68M / 150M params · needs about 50 MB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: not stated on the card (trained on the open Ettin encoders, which are MIT) · released 2025-11 · active

- **What it does:** A ladder of MS MARCO cross-encoders trained on the Ettin encoder series, with ONNX exports appearing for the 17M size.
- **Good at:** A modern tiny-to-small English reranker ladder to replace MiniLM and TinyBERT.
- **Weak at:** Card is a training demo with no declared licence; small community.
- **Research note (no link, unverified):** An ONNX conversion of the 17M model appeared on 2026-12-01; low download counts so far.
- **Links:** [Hugging Face](https://huggingface.co/tomaarsen/ms-marco-ettin-150m-reranker)
- **Family** (as declared on Hugging Face): fine-tuned from [Ettin encoders (17M to 1B)](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#ettin-encoders-17m-to-1b)
- **Popularity:** 1 Hugging Face likes · 92 recent downloads
- **When to use it, from the project's page** (picked by a model, not rewritten): “It computes scores for pairs of texts, which can be used for text reranking and semantic search.” [source](https://huggingface.co/tomaarsen/ms-marco-ettin-150m-reranker)

### FlashRank

**library** · by community (Prithivi Da) · memory need unknown · runs on cpu, mcu · licence: Apache-2.0 · released 2023 · maintained

- **What it does:** A tiny ONNX-based reranker library bundling MiniLM and TinyBERT-class models that runs on CPU with no PyTorch.
- **Good at:** Smallest install for adding reranking to a service.
- **Weak at:** Only the models it bundles.
- **Research note (no link, unverified):** About 1k GitHub stars; pushed in July 2026.
- **Links:** [Repo](https://github.com/PrithivirajDamodaran/FlashRank)
- **Popularity:** 1,016 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/PrithivirajDamodaran/FlashRank/issues/29) · [2](https://github.com/PrithivirajDamodaran/FlashRank/pull/44)

### gte-reranker-modernbert-base

**neural-model** · by Alibaba-NLP (Tongyi) · 150M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-01 · maintained

- **What it does:** An English ModernBERT cross-encoder (8k context) and the base for several community open-provence pruners.
- **Good at:** Long-context English reranking at 150M.
- **Weak at:** English only.
- **Research note (no link, unverified):** 1.3M monthly downloads; GGUF conversions exist.
- **Links:** [Hugging Face](https://huggingface.co/Alibaba-NLP/gte-reranker-modernbert-base)
- **Family** (as declared on Hugging Face): fine-tuned from [ModernBERT (base, large)](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#modernbert-base-large); others here built on it: [VerbatimRAG extractor (verbatim-rag-modern-bert-v2, acl-verbatim-modernbert)](../documents-text/extractive-question-answering-legacy.md#verbatimrag-extractor-verbatim-rag-modern-bert-v2-acl-verbatim-modernbert)
- **Popularity:** 103 Hugging Face likes · 1,355,959 recent downloads · licence on record: apache-2.0

### Horizon-Labs multilingual-reranker-small

**neural-model** · by Horizon Labs · 141M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** A small multilingual cross-encoder that already has 167k downloads a month.
- **Good at:** Compact multilingual reranking.
- **Research note (no link, unverified):** Download count suggests use in a larger project.
- **Links:** [Hugging Face](https://huggingface.co/Horizon-Labs/multilingual-reranker-small)
- **Family** (as declared on Hugging Face): quantized from [jhu-clsp/mmBERT-small](https://huggingface.co/jhu-clsp/mmBERT-small)
- **Popularity:** 3 Hugging Face likes · 167,271 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “A cross-encoder reranker for search and RAG in 40+ languages, built on mmBERT-small.” [source](https://huggingface.co/Horizon-Labs/multilingual-reranker-small)

### hs-rerank-1

**neural-model** · by Hindsight (Vectorize) · 114M (15M transformer + 98M embedding table) params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: MIT · released 2026-10 · active

- **What it does:** A multilingual cross-encoder (8 languages, 8k tokens) built on mmBERT-small for the Hindsight agent-memory system, shipped with an int8 ONNX CPU build, TEI images and a LiteRT build.
- **Good at:** Tiny compute cost per query (only 15M active parameters), CPU-friendly, long inputs, permissive licence; strong for agent memory recall.
- **Weak at:** Only 8 languages; author-run benchmarks compare mainly against other tiny rerankers.
- **What people say:** 2.7M monthly downloads within weeks (it is bundled into a very popular memory project). A Hub discussion criticises the model card for benchmarking only against other ultra-small models and leaving out bge-reranker-large.
- **Links:** [Hugging Face](https://huggingface.co/hindsight-ai/hs-rerank-1) · [Repo](https://github.com/vectorize-io/hindsight)
- **Family** (as declared on Hugging Face): fine-tuned from [jhu-clsp/mmBERT-small](https://huggingface.co/jhu-clsp/mmBERT-small)
- **Discussion:** [1](https://huggingface.co/hindsight-ai/hs-rerank-1/discussions/1)
- **Popularity:** 64,614 GitHub stars · 10 Hugging Face likes · 2,806,000 recent downloads · licence on record: mit

### jina-reranker (v2 multilingual / v3 / v3.5)

**neural-model** · by Jina AI (Elastic) · 278M / 597M / 597M params · needs about 0.6 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: CC-BY-NC-4.0 (non-commercial) · released 2024-06 · active

- **What it does:** Multilingual rerankers; v3 and v3.5 are 0.6B listwise-style models reading many candidates in one pass.
- **Good at:** Listwise scoring with long context on 0.6B.
- **Weak at:** Non-commercial licence only; contact vendor for commercial use.
- **What people say:** Listed as a supported reranker in the GoodMem retrieval layer, alongside Cohere and Voyage, and can be self-hosted through TEI.
- **Links:** [Hugging Face](https://huggingface.co/jinaai/jina-reranker-v3)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3 0.6B and 1.7B](../how-people-use-them-app-level-categories/background-task-models-for-chat-apps.md#qwen3-06b-and-17b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46850187)
- **Popularity:** 146 Hugging Face likes · 739,521 recent downloads · licence on record: cc-by-nc-4.0

### llama.cpp /v1/rerank endpoint

**tool-app** · by ggml-org (community) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2025 · active

- **What it does:** llama-server can serve reranker GGUFs (BGE, Qwen3) with --reranking / rank pooling.
- **Good at:** Single static binary that runs rerankers on CPU or any GPU, quantized.
- **Weak at:** Needs correctly converted GGUFs; Qwen3's instruction field is not exposed; llama-server did not validate top_n in one write-up.
- **What people say:** The most useful local-reranker write-up found uses it for a CPU pgvector pipeline, while the llama.cpp bug thread shows how many community GGUFs were wrong.
- **Links:** [Repo](https://github.com/ggml-org/llama.cpp)
- **Discussion:** [1](https://github.com/ggml-org/llama.cpp/issues/16407) · [2](https://jacar.es/en/local-reranking-llama-cpp-pgvector/)
- **Popularity:** 137,067 GitHub stars · licence on record: MIT

### ms-marco-MiniLM-L6-v2 (and L2 / L4 / L12)

**neural-model** · by sentence-transformers (cross-encoder) · 22.7M (L6); L4 19M; L12 33M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, browser · licence: Apache-2.0 · released 2022-03 · maintained

- **What it does:** The classic small English MS MARCO cross-encoder; the default reranker in tutorials and many libraries.
- **Good at:** Very fast on CPU, tiny, huge tooling support (ONNX, FlashRank, Sentence Transformers).
- **Weak at:** English only; short context; trained only on MS MARCO so weak on other domains.
- **What people say:** 52 million monthly downloads, the most downloaded reranker on the Hub by a wide margin; it is the baseline against which newer small rerankers like hs-rerank-1 are compared.
- **Links:** [Hugging Face](https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2)
- **Family** (as declared on Hugging Face): quantized from [cross-encoder/ms-marco-MiniLM-L12-v2](https://huggingface.co/cross-encoder/ms-marco-MiniLM-L12-v2)
- **Discussion:** [1](https://huggingface.co/hindsight-ai/hs-rerank-1/discussions/1)
- **Popularity:** 328 Hugging Face likes · 51,689,216 recent downloads · licence on record: apache-2.0

### ms-marco-TinyBERT-L2-v2

**neural-model** · by sentence-transformers (cross-encoder) · 4.4M params · needs about 20 MB of memory (estimate) · runs on cpu, mcu, phone, browser · licence: Apache-2.0 · released 2022-03 · maintained

- **What it does:** The smallest popular cross-encoder reranker, two transformer layers.
- **Good at:** Millisecond reranking on any CPU; good for edge boxes.
- **Weak at:** Clearly weaker accuracy than MiniLM-L6; English only.
- **Research note (no link, unverified):** 264k monthly downloads; chosen when latency budget dominates.
- **Links:** [Hugging Face](https://huggingface.co/cross-encoder/ms-marco-TinyBERT-L2-v2)
- **Family** (as declared on Hugging Face): quantized from [nreimers/BERT-Tiny_L-2_H-128_A-2](https://huggingface.co/nreimers/BERT-Tiny_L-2_H-128_A-2)
- **Popularity:** 44 Hugging Face likes · 256,425 recent downloads · licence on record: apache-2.0

### mxbai-rerank-v2 (base 0.5B / large 1.5B)

**neural-model** · by Mixedbread · 494M / 1.54B params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu, apple, amd · licence: Apache-2.0 · released 2025-03 · maintained

- **What it does:** Qwen2.5-based rerankers trained with reinforcement learning; handle 100+ languages, code and JSON with GGUF community builds.
- **Good at:** Strong reranking in Apache-2.0 at 0.5-1.5B sizes; multilingual and code-aware.
- **Weak at:** Slower than cross-encoder BERTs; the company's newest listwise reranker (v3.1) was announced separately and may be API-first.
- **Research note (no link, unverified):** An HN discussion of the v2 launch exists; the listwise v3.1 post followed in July 2026.
- **Links:** [Hugging Face](https://huggingface.co/mixedbread-ai/mxbai-rerank-base-v2) · [Home](https://www.mixedbread.com/blog/mxbai-rerank-v2)
- **Popularity:** 66 Hugging Face likes · 23,515 recent downloads · licence on record: apache-2.0

### mxbai-rerank-xsmall-v1

**neural-model** · by Mixedbread · 71M params · needs about 0.15 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2024-02 · maintained

- **What it does:** A small English cross-encoder (v1 family: xsmall, base, large) with GGUF builds.
- **Good at:** More accurate than MiniLM-L6 at similar speed class; Apache-2.0.
- **Weak at:** English only; superseded by the v2 generation.
- **Research note (no link, unverified):** 272k monthly downloads for xsmall.
- **Links:** [Hugging Face](https://huggingface.co/mixedbread-ai/mxbai-rerank-xsmall-v1)
- **Popularity:** 59 Hugging Face likes · 256,670 recent downloads · licence on record: apache-2.0

### Nemotron-3.5-Rerank (1B / 8B)

**neural-model** · by NVIDIA · 1.55B / 8.38B params · needs about 3.1 GB of memory (estimate) · runs on nvidia, cpu · licence: OpenMDW-1.1 (open model licence; commercial use allowed) · released 2026-10 · active

- **What it does:** Multilingual (34 languages) and multimodal reranker: scores a text query against documents that are text, page images, or both; BF16 and NVFP4 builds.
- **Good at:** One reranker for text and page-image RAG with a commercial-use licence; the 8B NVFP4 version fits roughly 5 GB on Blackwell cards.
- **Weak at:** NVIDIA-optimised runtimes; brand new (1B appeared mid-November).
- **Research note (no link, unverified):** Quick uptake of the 8B (19k downloads) and NVFP4 builds.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/Nemotron-3.5-Rerank-1B-BF16)
- **Family** (as declared on Hugging Face): fine-tuned from [mistralai/Ministral-3-3B-Instruct-2512-BF16](https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16)
- **Popularity:** 21 Hugging Face likes · 9,358 recent downloads · licence on record: other

### Provence / open-provence

**neural-model** · by Naver Labs Europe (original); hotchpotch (open reproduction) · 435M (Naver) / 37M to larger (open-provence) params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Naver: CC-BY-NC-ND-4.0 (non-commercial); open-provence: MIT · released 2024-12 · maintained

- **What it does:** A reranker that also prunes each retrieved passage down to the sentences that answer the question, so the LLM sees less text.
- **Good at:** Cuts context length before generation while ranking; the MIT open reproduction has xsmall and gte-modernbert-based sizes.
- **Weak at:** Original is non-commercial and no-derivatives; small community.
- **Research note (no link, unverified):** Hundreds of downloads on the open reproductions.
- **Links:** [Hugging Face](https://huggingface.co/hotchpotch/open-provence-reranker-xsmall-v1)
- **Family** (as declared on Hugging Face): fine-tuned from [japanese-reranker v2 (tiny / xsmall / small / base)](../retrieval-embeddings/language-specific-retrieval-models.md#japanese-reranker-v2-tiny--xsmall--small--base)
- **Popularity:** 1 Hugging Face likes · 376 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “OpenProvence follows the Provence approach to simultaneously prune irrelevant passages and produce a reranking score for question-answering workflows.” “OpenProvence checkpoints expose a single process method that accepts raw question/context strings, applies sentence-level pruning, and returns the reranking score alongside compression metrics.” [source](https://huggingface.co/hotchpotch/open-provence-reranker-xsmall-v1)

### Qwen3-Reranker (0.6B / 4B / 8B)

**neural-model** · by Alibaba Qwen · 0.6B / 4B / 8B params · needs about 1.2 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 · released 2025-05 · active

- **What it does:** Instruction-aware decoder rerankers (yes/no relevance prompt) in three sizes with official GGUF and an official sentence-transformers integration; the 4B is about 8 GB in bf16 and 2.5 GB at Q4.
- **Good at:** Best small open instruction-following reranker; the 0.6B is a CPU/GPU workhorse and the 4B a quality step up; multilingual, 32k context.
- **Weak at:** Much slower on CPU than BERT cross-encoders; many community GGUF conversions were broken in llama.cpp; llama.cpp's /v1/rerank endpoint does not accept the instruction field.
- **What people say:** GitHub and Hub reports show most community GGUF conversions returned near-zero scores until converted correctly (ggml-org published a fixed Q8_0 build), and users note the llama.cpp rerank API lacks a way to pass instructions. A CPU test found 0.6B several times slower than bge-reranker-v2-m3 for similar quality, and it ran out of memory in a 4 GiB container.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-Reranker-0.6B) · [Paper](https://arxiv.org/abs/2506.05176)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3-0.6B-Base](https://huggingface.co/Qwen/Qwen3-0.6B-Base)
- **Discussion:** [1](https://github.com/ggml-org/llama.cpp/issues/16407) · [2](https://huggingface.co/Qwen/Qwen3-Reranker-0.6B/discussions/22) · [3](https://jacar.es/en/local-reranking-llama-cpp-pgvector/)
- **Popularity:** 433 Hugging Face likes · 1,328,380 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50120300) · [2](https://news.ycombinator.com/item?id=49918498) · [3](https://news.ycombinator.com/item?id=45646275) · [4](https://news.ycombinator.com/item?id=44753164)

### Qwen3-Reranker-8B (bf16)

**neural-model** · by Qwen · 8.2B params · needs about 17 GB of memory (estimate) · runs on nvidia, apple, amd · licence: Apache-2.0 · released 2025-05 · active

- **What it does:** Text cross-encoder-style reranker built on Qwen3-8B.
- **Good at:** Multilingual reranking at full precision (about 16.4 GB weights); instruction-aware.
- **Weak at:** Q8/Q4 variants fit in under 16 GB, so the band only applies to bf16 serving.
- **What people say:** Users report errors when starting the reranker under vLLM, and a reply asks which vLLM version is used. Questions ask whether the reranker can be fine-tuned, and a comment points to SWIFT with pointwise and listwise options. Users ask for a rerank score API, and a reply says it is now supported.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-Reranker-8B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3-8B-Base](https://huggingface.co/Qwen/Qwen3-8B-Base)
- **Discussion:** [1](https://huggingface.co/Qwen/Qwen3-Reranker-8B/discussions/2) · [2](https://huggingface.co/Qwen/Qwen3-Reranker-8B/discussions/5) · [3](https://huggingface.co/Qwen/Qwen3-Reranker-8B/discussions/1)
- **Popularity:** 292 Hugging Face likes · 57,984 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44753164)

### Qwen3-VL-Reranker-2B

**neural-model** · by Alibaba Qwen · 2.1B params · needs about 4.3 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** Reranks text, image and video candidates against a text or multimodal query; pairs with Qwen3-VL-Embedding.
- **Good at:** Multimodal and page-image reranking in an Apache-2.0 model that fits 8 GB.
- **Weak at:** Slow; GGUF builds are community-made.
- **Research note (no link, unverified):** 337k monthly downloads; users publish Q4 GGUFs for llama.cpp.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-VL-Reranker-2B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-VL-2B-Instruct](../documents-text/document-question-answering-legacy.md#qwen3-vl-2b-instruct)
- **Popularity:** 230 Hugging Face likes · 362,807 recent downloads · licence on record: apache-2.0

### Qwen3-VL-Reranker-8B (bf16)

**neural-model** · by Qwen · 8.8B params · needs about 19 GB of memory (estimate) · runs on nvidia, apple, amd · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** Multimodal reranker scoring query-document pairs where documents can be text, images or screenshots.
- **Good at:** Reranking visual documents and mixed results; about 17.5 GB bf16 weights.
- **Weak at:** Large and slow per candidate compared with small rerankers; no mature quantised path found.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-VL-Reranker-8B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-VL 2B / 4B / 8B](../vision/small-vision-language-models-image-chat.md#qwen3-vl-2b--4b--8b)
- **Popularity:** 176 Hugging Face likes · 27,313 recent downloads · licence on record: apache-2.0

### rerankers (library)

**library** · by Answer.AI · memory need unknown · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024 · maintained

- **What it does:** A single Python interface for cross-encoders, ColBERT, LLM rerankers and API rerankers so models can be swapped in one line.
- **Good at:** Comparing and swapping rerankers without rewriting code.
- **Weak at:** Last push December 2025; newer model families may need manual wiring.
- **Research note (no link, unverified):** About 1.6k stars.
- **Links:** [Repo](https://github.com/AnswerDotAI/rerankers)
- **Popularity:** 1,647 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/AnswerDotAI/rerankers/issues/29)

### ruri-v3-reranker-310m (Japanese) and other language-specific rerankers

**neural-model** · by Nagoya University and community · 315M params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-04 · maintained

- **What it does:** Language-specific cross-encoders: Ruri v3 for Japanese, plus hotchpotch Japanese xsmall (MIT, 37M), Polish (sdadas), Korean (dragonkue, KURE).
- **Good at:** Much better than multilingual defaults on the target language.
- **Weak at:** One language each.
- **Research note (no link, unverified):** The Korean bge-reranker-v2-m3 fork has 371k monthly downloads, showing real demand for language-specific tuning.
- **Links:** [Hugging Face](https://huggingface.co/cl-nagoya/ruri-v3-reranker-310m)
- **Family** (as declared on Hugging Face): fine-tuned from [cl-nagoya/ruri-v3-pt-310m](https://huggingface.co/cl-nagoya/ruri-v3-pt-310m)
- **Popularity:** 18 Hugging Face likes · 57,875 recent downloads · licence on record: apache-2.0

### Tencent Yuanbao Reranker (0.4B to 8B)

**neural-model** · by Tencent · 0.4B / 0.6B / 2B / 4B / 8B params · needs about 0.9 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 (Yuanbao-Search 0.6B); 'other' on the Tencent v1.5 cards · released 2026-11 · active

- **What it does:** A fresh family of rerankers from Tencent search, including a v1.5 line (0.4B, 2B) published just after November 30.
- **Good at:** Chinese-first search reranking in many sizes; GGUF builds already exist.
- **Weak at:** Licence differs between repos; almost no independent testing yet.
- **Research note (no link, unverified):** Hub cards only.
- **Links:** [Hugging Face](https://huggingface.co/Yuanbao-Search/Yuanbao-Reranker-0.6B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3 0.6B and 1.7B](../how-people-use-them-app-level-categories/background-task-models-for-chat-apps.md#qwen3-06b-and-17b)
- **Popularity:** 3 Hugging Face likes · 511 recent downloads · licence on record: apache-2.0

### zerank-1-small / zerank-2

**neural-model** · by ZeroEntropy · 1.7B / 4.0B params · needs about 3.4 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 (weights re-listed in 2026) · released 2025-06 · maintained

- **What it does:** Open reranker weights from a company that also sells a hosted reranker; the small one is a 1.7B Qwen-based model.
- **Good at:** Strong reranking in Apache-2.0 sizes that fit consumer GPUs.
- **Weak at:** Slow compared to BERT cross-encoders; Q4 GGUFs are community-made.
- **Research note (no link, unverified):** zerank-2 has 151 likes and community GGUFs.
- **Links:** [Hugging Face](https://huggingface.co/zeroentropy/zerank-1-small-reranker)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-4B](../general-purpose-local-llms/general-purpose-small-chat-and-reasoning-llms-1-14b.md#qwen3-4b)
- **Popularity:** 68 Hugging Face likes · 24,035 recent downloads · licence on record: apache-2.0

### bge-reranker-base

**neural-model** · by BAAI · 278M params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2023-09 · superseded

- **What it does:** The earlier English and Chinese BGE cross-encoder (large version 560M also exists).
- **Good at:** Compact bilingual reranking, still in many production stacks.
- **Weak at:** Superseded by v2-m3.
- **What people say:** 1.5M monthly downloads; cited in a Hub complaint as the kind of stronger model new tiny rerankers should compare against.
- **Links:** [Hugging Face](https://huggingface.co/BAAI/bge-reranker-base)
- **Discussion:** [1](https://huggingface.co/hindsight-ai/hs-rerank-1/discussions/1)
- **Popularity:** 248 Hugging Face likes · 1,524,897 recent downloads · licence on record: mit

## Where to watch

- MTEB reranking and BEIR-style evaluations (read the model cards, not the scores)
- sentence-transformers CrossEncoder release notes
- mixedbread-ai, jinaai, Qwen, BAAI, nvidia, zeroentropy, tencent on Hugging Face
- llama.cpp rerank issues
- r/LocalLLaMA and HN 'reranker' posts
