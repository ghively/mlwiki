# Prompt compression and context pruning

*Family: [Documents & text](README.md) · 19 entries · maturity: moving-fast · researched 2026-12-02*

Shrinks what goes into an LLM by dropping low-information tokens, pruning irrelevant sentences from retrieved passages, or squeezing text or the KV cache into fewer vectors, to save tokens, latency and memory.

**Uses:** cutting tokens in long RAG contexts; pruning retrieved chunks down to answer-relevant sentences; compressing long chat or meeting histories; running longer contexts in limited VRAM; reducing API or GPU cost for agents

## State of play

Token-level compressors are the mature, runnable end: Microsoft's LLMLingua family (the original used GPT-2 or LLaMA perplexity, while LLMLingua-2 is a BERT or XLM-R token classifier of roughly 177M-559M parameters distilled from GPT-4, capped at 512 tokens per pass) with a JavaScript/ONNX port for browsers. Context pruning for RAG has become a separate and more practical line: Provence (NAVER, but non-commercial and no-derivatives), its multilingual XProvence, the MIT open-source OpenProvence reimplementation (down to ~37M), Zilliz's 0.6B semantic-highlight model and OpenSearch's semantic highlighter all score sentences against the query and drop the rest, often alongside reranking. Learned soft-compression methods (PISCO, OSCAR, xRAG, AutoCompressors, ICAE) turn text into a few embedding vectors but need a specific 7B reader model and mostly have no quantised releases. A separate family, KV-cache compression (NVIDIA kvpress with SnapKV and many others), trims memory inside the model rather than the prompt. People report the big caveats: LLMLingua needs prompt log-probabilities so it cannot use hosted APIs, can garble non-English text, and independent testing finds all methods raise hallucination through information loss; practitioners such as Kapa grade chunks with a small LLM rubric and keep the top few regardless. Open problems are faithful compression for agents, multilingual support, and permissive licences for the best pruners.

## What's still missing

No permissively licensed, multilingual, query-aware pruner that is both small and independently validated; the best-known pruners (Provence, XProvence, PISCO) are non-commercial, and soft-compression methods require specific 7B readers without quantised builds. None of the open compressors is built for agent histories (tool calls, errors, decisions): they were trained on documents or meeting transcripts, and all of them raise hallucination risk because details are lost. Compressors read untrusted text (documents, web pages, tool output), and an attacker's hidden instructions can survive compression, so treat compressed output as data and never as permission to act.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [BM25 or embedding sentence selection (classical pruning)](#bm25-or-embedding-sentence-selection-classical-pruning) | classical-method | 0.1 GB | ≤16 GB | cpu, phone | n/a (technique; rank_bm25 is Apache-2.0, Crawl4AI BM25 filter Apache-2.0) | active |
| [kvpress (KV cache compression)](#kvpress-kv-cache-compression) | library | 6 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [LEAN (base, large)](#lean-base-large) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | MIT | early |
| [LLMLingua-2](#llmlingua-2) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple | MIT (XLM-R large) / Apache-2.0 (BERT-base model card) | maintained |
| [llmlingua-2-js](#llmlingua-2-js) | library | 0.1 GB | ≤16 GB | browser, cpu | MIT | active |
| [OpenProvence (xsmall, base, large)](#openprovence-xsmall-base-large) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [OpenSearch semantic highlighter v1](#opensearch-semantic-highlighter-v1) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [PISCO (mistral, 1.3B variants)](#pisco-mistral-13b-variants) | neural-model | 5 GB | ≤16 GB | nvidia, apple | CC-BY-NC-4.0 (non-commercial; the card metadata says CC-BY) | maintained |
| [Provence (provence-reranker-debertav3-v1)](#provence-provence-reranker-debertav3-v1) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-NC-ND-4.0 (non-commercial, no derivatives) | maintained |
| [semantic-highlight-bilingual-v1](#semantic-highlight-bilingual-v1) | neural-model | 1.2 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [TOON (Token-Oriented Object Notation)](#toon-token-oriented-object-notation) | classical-method | 50 MB | ≤16 GB | cpu, phone, browser | MIT | active |
| [very-small-prompt-compression](#very-small-prompt-compression) | neural-model | 0.3 GB | ≤16 GB | cpu | CC-BY-SA-3.0 | early |
| [XProvence (xprovence-reranker-bgem3-v2)](#xprovence-xprovence-reranker-bgem3-v2) | neural-model | 1.2 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-NC-ND-4.0 (non-commercial, no derivatives) | active |
| [AutoCompressors](#autocompressors) | neural-model | 5 GB | ≤16 GB | nvidia | Apache-2.0 on the model card (Llama-2 terms inherited) | stale |
| [ICAE (In-Context Autoencoder)](#icae-in-context-autoencoder) | neural-model | 5 GB | ≤16 GB | nvidia | CC0-1.0 repo; Apache-2.0 on the HF model; base-model terms apply | stale |
| [LLMLingua (original) and LongLLMLingua](#llmlingua-original-and-longllmlingua) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | MIT | superseded |
| [RECOMP compressors](#recomp-compressors) | neural-model | 1.6 GB | ≤16 GB | cpu, nvidia | MIT (code); model cards not tagged | stale |
| [Selective Context](#selective-context) | classical-method | 0.6 GB | ≤16 GB | cpu, nvidia | Not stated on the repo | stale |
| [xRAG](#xrag) | neural-model | 8 GB | ≤16 GB | nvidia | Not stated | stale |

## Entries

### BM25 or embedding sentence selection (classical pruning)

**classical-method** · by community · needs about 0.1 GB of memory (estimate) · runs on cpu, phone · licence: n/a (technique; rank_bm25 is Apache-2.0, Crawl4AI BM25 filter Apache-2.0) · released 1994 · active

- **What it does:** Keep only the sentences or chunks that score highest against the query using BM25 or sentence embeddings (often with MMR for diversity); Crawl4AI's fit-markdown BM25 filter is one packaged example.
- **Good at:** Fast, explainable, no neural model needed; a strong first stage before any learned pruner.
- **Weak at:** Misses answers that need paraphrase or multi-sentence evidence; threshold tuning per corpus.
- **What people say:** A kapa.ai write-up says reranker score cutoffs, fixed chunk budgets and unscaled LLM picks all performed worse than an LLM-graded rubric; HN readers added that bad context can hurt more than less context.
- **Links:** [Repo](https://github.com/dorianbrown/rank_bm25)
- **Discussion:** [1](https://www.kapa.ai/blog/how-we-prune-rag-context) · [2](https://news.ycombinator.com/item?id=48809354)
- **Popularity:** 1,422 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/dorianbrown/rank_bm25/issues/25) · [2](https://github.com/dorianbrown/rank_bm25/issues/27) · [3](https://github.com/dorianbrown/rank_bm25/issues/18)

### kvpress (KV cache compression)

**library** · by NVIDIA · needs about 6 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-11 · active

- **What it does:** Hugging Face transformers library of 'presses' that prune the key-value cache during prefill: SnapKV, Expected Attention, TOVA, StreamingLLM, PyramidKV, DuoAttention and more, training-free for most; works with Llama, Mistral, Phi-3, Qwen2/3 and Gemma 3.
- **Good at:** Fitting longer contexts in limited VRAM and trying many cache-pruning methods behind one API.
- **Weak at:** CUDA-oriented examples; quality loss is task-dependent; not a prompt-level compressor.
- **What people say:** Related HN threads on KV-compression papers draw scepticism, for example one commenter asks why a 2025 paper uses Llama 2 7B.
- **Links:** [Repo](https://github.com/NVIDIA/kvpress)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43496244)
- **Popularity:** 1,273 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/NVIDIA/kvpress/pull/120) · [2](https://github.com/NVIDIA/kvpress/pull/138)

### LEAN (base, large)

**neural-model** · by nlpai-lab · 149M, 395M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2026-12 · early

- **What it does:** ModernBERT sentence-level evidence extractor for RAG: it encodes the question with each retrieved passage once and keeps or drops each sentence, trained with reinforcement learning against a frozen reader model.
- **Good at:** Compressing top-20 retrieved passages in one pass per passage with a subset of the original sentences (extractive, so nothing is invented).
- **Weak at:** English only so far; 512 tokens per question-passage pair; paper (AAAI 2027) is not yet on arXiv and training needs four GPUs.
- **Research note (no link, unverified):** Published on the day of this research, so no community reports; inference is cheap but the model class lives in the repo, not in transformers.
- **Links:** [Hugging Face](https://huggingface.co/nlpai-lab/LEAN-base) · [Repo](https://github.com/dltmddbs100/LEAN)
- **Family** (as declared on Hugging Face): fine-tuned from [ModernBERT (base, large)](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#modernbert-base-large)
- **Popularity:** 2 GitHub stars · 21 Hugging Face likes · 46 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “LEAN-base is a lightweight extractive context compressor for retrieval-augmented generation, from the paper *LEAN: Lightweight Evidence Extraction for Advanced Context Compression through Goal-aligned Training*.” “One encoder pass per passage: the question and every sentence of a passage are encoded together, and all keep/drop decisions come from that single forward pass.” [source](https://huggingface.co/nlpai-lab/LEAN-base)

### LLMLingua-2

**neural-model** · by Microsoft Research · 177M (BERT multilingual base) / 559M (XLM-RoBERTa large) params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT (XLM-R large) / Apache-2.0 (BERT-base model card) · released 2024-03 · maintained

- **What it does:** Task-agnostic prompt compressor: a token-classification encoder trained on GPT-4-distilled MeetingBank data predicts which tokens to keep, giving 2x-5x shorter prompts without a causal LM.
- **Good at:** Fast CPU-friendly compression of long documents or transcripts with a controllable rate and no query needed.
- **Weak at:** 512-token limit per pass (same as base model); compression raises hallucination risk because details are lost; trained on meeting data.
- **What people say:** A maintainer states the context limit equals the base model's 512 tokens. An independent 2025 study ranks the LLMLingua family near the top at high compression but reports all methods increase hallucination.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/llmlingua-2-xlm-roberta-large-meetingbank) · [Repo](https://github.com/microsoft/LLMLingua) · [Paper](https://arxiv.org/abs/2403.12968) · [Home](https://www.microsoft.com/en-us/research/project/llmlingua/)
- **Discussion:** [1](https://huggingface.co/microsoft/llmlingua-2-xlm-roberta-large-meetingbank/discussions/2)
- **Popularity:** 6,932 GitHub stars · 30 Hugging Face likes · 304,893 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “It is a XLM-RoBERTa (large-sized model) finetuned to perform token classification for task agnostic prompt compression.” [source](https://huggingface.co/microsoft/llmlingua-2-xlm-roberta-large-meetingbank)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45026163) · [2](https://github.com/microsoft/LLMLingua/issues/44) · [3](https://github.com/microsoft/LLMLingua/issues/4) · [4](https://github.com/microsoft/LLMLingua/issues/71) · [5](https://github.com/microsoft/LLMLingua/issues/55)

### llmlingua-2-js

**library** · by atjsh (community) · tinyBERT, mobileBERT, BERT-base, XLM-R-large (ONNX) params · needs about 0.1 GB of memory (estimate) · runs on browser, cpu · licence: MIT · released 2025-05 · active

- **What it does:** Experimental JavaScript/TypeScript implementation of LLMLingua-2 with ONNX models, including small distilled tinyBERT and mobileBERT variants, with an in-browser demo.
- **Good at:** Private prompt compression in the page or Node with no Python.
- **Weak at:** Experimental; compression quality of the tiny variants is unproven.
- **What people say:** Shared as a Show HN with a browser demo; no discussion yet.
- **Links:** [Hugging Face](https://huggingface.co/atjsh/llmlingua-2-js-tinybert-meetingbank) · [Repo](https://github.com/atjsh/llmlingua-2-js)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44013971)
- **Popularity:** 33 GitHub stars · 3,169 recent downloads · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/atjsh/llmlingua-2-js/pull/34) · [2](https://github.com/atjsh/llmlingua-2-js/pull/21)

### OpenProvence (xsmall, base, large)

**neural-model** · by hotchpotch (community) · 37M / 132M / larger params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2025-10 · active

- **What it does:** Independent MIT-licensed Provence-style reranker-pruners built from Japanese and English ModernBERT encoders (xsmall from ruri-v3-30m, plus a gte-modernbert-base variant), labelled with DeepSeek-V3 and Qwen3-4B teachers.
- **Good at:** Tiny, commercially usable query-aware pruning, strong fit for Japanese and English.
- **Weak at:** English and Japanese only; training-label licences are unspecified; fewer users and no independent evaluation.
- **What people say:** One user evaluating Provence-style reranker/pruning for Japanese/English RAG found that batching independent question/context pairs, which the docs suggest should work with lists, raised an error on the xsmall reranker model. The other comment is a developer PR about type-checking tooling and says nothing about model quality.
- **Links:** [Hugging Face](https://huggingface.co/hotchpotch/open-provence-reranker-xsmall-v1) · [Repo](https://github.com/hotchpotch/open_provence)
- **Family** (as declared on Hugging Face): fine-tuned from [japanese-reranker v2 (tiny / xsmall / small / base)](../retrieval-embeddings/language-specific-retrieval-models.md#japanese-reranker-v2-tiny--xsmall--small--base)
- **Discussion:** [1](https://github.com/hotchpotch/open_provence/issues/15)
- **Popularity:** 70 GitHub stars · 1 Hugging Face likes · 376 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “OpenProvence follows the Provence approach to simultaneously prune irrelevant passages and produce a reranking score for question-answering workflows.” “OpenProvence checkpoints expose a single process method that accepts raw question/context strings, applies sentence-level pruning, and returns the reranking score alongside compression metrics.” [source](https://huggingface.co/hotchpotch/open-provence-reranker-xsmall-v1)

### OpenSearch semantic highlighter v1

**neural-model** · by OpenSearch project · 109M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2025-04 · maintained

- **What it does:** BERT-class sentence-relevance classifier used by OpenSearch to highlight the answer-bearing sentences inside retrieved documents; usable as a context-pruning filter.
- **Good at:** Small Apache-licensed query-aware sentence selector.
- **Weak at:** Designed for OpenSearch's highlighting API; documentation for standalone pruning is thin.
- **Research note (no link, unverified):** No community discussion found.
- **Links:** [Hugging Face](https://huggingface.co/opensearch-project/opensearch-semantic-highlighter-v1)
- **Popularity:** 12 Hugging Face likes · 2,297 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The OpenSearch semantic highlighter is a trained classifier that takes a document and query as input and returns a binary score for each sentence in the document indicating its relevance to the query.” [source](https://huggingface.co/opensearch-project/opensearch-semantic-highlighter-v1)

### PISCO (mistral, 1.3B variants)

**neural-model** · by NAVER LABS Europe · 7.3B (Mistral-7B-Instruct + adapters); a 2.2B community variant params · needs about 5 GB of memory (estimate) · runs on nvidia, apple · licence: CC-BY-NC-4.0 (non-commercial; the card metadata says CC-BY) · released 2024-12 · maintained

- **What it does:** Soft compression for RAG: an encoder adapter squeezes each retrieved document (about 128 tokens) into 8 embedding vectors, a 16x rate, and a decoder adapter answers from them; reported about 5x faster inference with pre-compressed collections.
- **Good at:** Very high compression of a retrieved collection that can be pre-computed once.
- **Weak at:** Bound to one 7B reader, non-commercial, no quantised builds noted, answer-only (not a general prompt shrinker).
- **Research note (no link, unverified):** Low download counts; it appears mainly in research comparisons rather than practitioner threads.
- **Links:** [Hugging Face](https://huggingface.co/naver/pisco-mistral)
- **Family** (as declared on Hugging Face): fine-tuned from [mistralai/Mistral-7B-Instruct-v0.2](https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2)
- **Popularity:** 10 Hugging Face likes · 582 recent downloads · licence on record: cc-by-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “PISCO is a context compression model to be used for efficient inference when doing Retrieval Augmented Generation (RAG), particularly optimized for question answering.” [source](https://huggingface.co/naver/pisco-mistral)

### Provence (provence-reranker-debertav3-v1)

**neural-model** · by NAVER LABS Europe · 435M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-NC-ND-4.0 (non-commercial, no derivatives) · released 2024-12 · maintained

- **What it does:** DeBERTa-v3 cross-encoder that, in one pass, outputs a rerank score and a sentence-level keep/drop mask so irrelevant sentences are pruned from a retrieved passage at almost no extra cost.
- **Good at:** Question-aware pruning that works as a drop-in step between retriever and reader.
- **Weak at:** Licence blocks commercial use and derivatives; English-centric.
- **Research note (no link, unverified):** Presented at ICLR 2025; the OpenProvence author credits it as inspiration for an MIT-licensed reimplementation, which is the usual route for anyone needing a commercial licence.
- **Links:** [Hugging Face](https://huggingface.co/naver/provence-reranker-debertav3-v1) · [Paper](https://arxiv.org/abs/2501.16214) · [Home](https://huggingface.co/blog/nadiinchi/provence)
- **Family** (as declared on Hugging Face): fine-tuned from [naver/trecdl22-crossencoder-debertav3](https://huggingface.co/naver/trecdl22-crossencoder-debertav3)
- **Popularity:** 75 Hugging Face likes · 1,213 recent downloads · licence on record: cc-by-nc-nd-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Provence is a lightweight context pruning model for retrieval-augmented generation, particularly optimized for question answering.” [source](https://huggingface.co/naver/provence-reranker-debertav3-v1)

### semantic-highlight-bilingual-v1

**neural-model** · by Zilliz (Milvus) · 0.57B params · needs about 1.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2026-01 · active

- **What it does:** Encoder based on BGE-M3 Reranker v2 that scores each context token for relevance to the query, averages to sentence scores and keeps sentences above a threshold; English and Chinese, 8K context.
- **Good at:** MIT-licensed sentence-level pruning for RAG context that can be used standalone.
- **Weak at:** English and Chinese only; larger than OpenProvence.
- **What people say:** Posted to HN with a single 'welcome to try it' reply; no independent reports yet.
- **Links:** [Hugging Face](https://huggingface.co/zilliz/semantic-highlight-bilingual-v1) · [Home](https://milvus.io/blog/semantic-highlighting-model-for-rag-context-pruning-and-token-saving.md)
- **Family** (as declared on Hugging Face): fine-tuned from [bge-reranker-v2-m3](../retrieval-embeddings/rerankers.md#bge-reranker-v2-m3)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46707075)
- **Popularity:** 100 Hugging Face likes · 427 recent downloads · licence on record: mit

### TOON (Token-Oriented Object Notation)

**classical-method** · by toon-format · needs about 50 MB of memory (estimate) · runs on cpu, phone, browser · licence: MIT · released 2025 · active

- **What it does:** Deterministic compact serialisation of JSON-like data for LLM prompts, with a TypeScript SDK; saves tokens on uniform arrays without any model.
- **Good at:** Lossless, reversible token savings on structured data, with zero hallucination risk.
- **Weak at:** Only helps structured data; models are less used to the syntax than to JSON.
- **Links:** [Repo](https://github.com/toon-format/toon)
- **Popularity:** 25,689 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/toon-format/toon/issues/2)

### very-small-prompt-compression

**neural-model** · by gravitee-io (community) · 60M params · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: CC-BY-SA-3.0 · released 2025-10 · early

- **What it does:** A T5-small summariser fine-tuned on Dolly-15k to rewrite prompts shorter (abstractive compression), with a demo Space and GGUF builds.
- **Good at:** Cheap CPU-only prompt shortening for short instructions.
- **Weak at:** Abstractive, so it can drop or alter facts; trained on a small instruction dataset and licensed share-alike from Dolly.
- **Research note (no link, unverified):** Very little use (single-digit likes); an example of the long tail of tiny prompt compressors on the Hub.
- **Links:** [Hugging Face](https://huggingface.co/gravitee-io/very-small-prompt-compression)
- **Family** (as declared on Hugging Face): fine-tuned from [Falconsai text_summarization (T5-small)](../documents-text/summarization.md#falconsai-text_summarization-t5-small)
- **Popularity:** 3 Hugging Face likes · 36 recent downloads · licence on record: cc-by-sa-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The gravitee-io/very-small-prompt-compression checkpoint distills a compact sequence-to-sequence model that trims short user prompts (≤64 tokens) before they are forwarded to a larger assistant.” “Instead of full summarization, the decoder focuses on deleting optional tokens, rewriting phrases more succinctly, and stripping trailing punctuation while keeping intent, modality, polarity, entities, and numeric constraints intact.” [source](https://huggingface.co/gravitee-io/very-small-prompt-compression)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Prompt compression layer for human → LLM chat, API gateways, or routing pipelines where reducing prompt tokens improves throughput and latency.” [source](https://huggingface.co/gravitee-io/very-small-prompt-compression)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Training data is English-only and derived from Dolly-style instructions; performance on other languages or domain-specific jargon may degrade.” [source](https://huggingface.co/gravitee-io/very-small-prompt-compression)

### XProvence (xprovence-reranker-bgem3-v2)

**neural-model** · by NAVER LABS Europe · 568M params · needs about 1.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-NC-ND-4.0 (non-commercial, no derivatives) · released 2025-11 · active

- **What it does:** Multilingual (100+ languages) Provence initialised from BAAI bge-reranker-v2-m3; trained only on English data and relies on cross-lingual transfer.
- **Good at:** Multilingual query-aware pruning plus reranking in one model.
- **Weak at:** Same non-commercial, no-derivatives licence; training data is English only.
- **Research note (no link, unverified):** A Hugging Face text-embeddings-inference pull request proposes adding support; its merge status was not confirmed.
- **Links:** [Hugging Face](https://huggingface.co/naver/xprovence-reranker-bgem3-v2) · [Paper](https://arxiv.org/abs/2601.18886)
- **Family** (as declared on Hugging Face): fine-tuned from [bge-reranker-v2-m3](../retrieval-embeddings/rerankers.md#bge-reranker-v2-m3)
- **Popularity:** 18 Hugging Face likes · 321 recent downloads · licence on record: cc-by-nc-nd-4.0

### AutoCompressors

**neural-model** · by Princeton NLP · Llama-2-7B / OPT params · needs about 5 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 on the model card (Llama-2 terms inherited) · released 2023-10 · stale

- **What it does:** Fine-tunes a language model to fold long contexts into a handful of 'summary vectors' that later prompts can attend to.
- **Good at:** Research baseline for learned soft-prompt compression of long contexts.
- **Weak at:** Llama-2 7B base; repo inactive since Sept 2024.
- **Research note (no link, unverified):** No community discussion found.
- **Links:** [Hugging Face](https://huggingface.co/princeton-nlp/AutoCompressor-Llama-2-7b-6k) · [Repo](https://github.com/princeton-nlp/AutoCompressors)
- **Popularity:** 339 GitHub stars · 2 Hugging Face likes · 529 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “FullAttention-Llama-2-7b-6k uses full uncompressed contexts whereas AutoCompressor-Llama-2-7b-6k compresses segments of 2048 tokens into 50 summary vectors.” [source](https://huggingface.co/princeton-nlp/AutoCompressor-Llama-2-7b-6k)

### ICAE (In-Context Autoencoder)

**neural-model** · by Tao Ge et al. · Llama-2-7B / Mistral-7B plus LoRA params · needs about 5 GB of memory (estimate) · runs on nvidia · licence: CC0-1.0 repo; Apache-2.0 on the HF model; base-model terms apply · released 2023-07 · stale

- **What it does:** Learns to encode long text into a small set of memory slots with a LoRA-adapted encoder so the frozen LLM can read the compressed context.
- **Good at:** Illustrates 4x-style learned context compression.
- **Weak at:** Research code; stale since May 2024.
- **Research note (no link, unverified):** No community discussion found.
- **Links:** [Hugging Face](https://huggingface.co/sggetao/icae) · [Repo](https://github.com/getao/icae)
- **Popularity:** 180 GitHub stars · 5 Hugging Face likes · licence on record: apache-2.0

### LLMLingua (original) and LongLLMLingua

**neural-model** · by Microsoft Research · GPT-2 small (124M) to LLaMA-7B (quantised) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2023-10 · superseded

- **What it does:** Uses a small causal LM's token perplexity to drop low-information tokens under a budget controller; LongLLMLingua adds question-aware ordering and compression for long RAG contexts to fight 'lost in the middle'.
- **Good at:** Query-aware compression for long retrieved contexts, with LangChain and LlamaIndex integrations.
- **Weak at:** Needs prompt log-probabilities, so it cannot call hosted APIs; slower than LLMLingua-2; garbles some non-English text.
- **What people say:** HN called it a 'zip for prompts' and speculated about reading compressed text. A maintainer confirms web APIs cannot be used because prompt logprobs are unavailable, and users reported garbled output with a Chinese LLaMA model.
- **Links:** [Repo](https://github.com/microsoft/LLMLingua)
- **Discussion:** [1](https://news.ycombinator.com/item?id=38689653) · [2](https://github.com/microsoft/LLMLingua/issues/44) · [3](https://github.com/microsoft/LLMLingua/issues/4)
- **Popularity:** 6,932 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “LLMLingua utilizes a compact, well-trained language model (e.g., GPT2-small, LLaMA-7B) to identify and remove non-essential tokens in prompts.” [source](https://github.com/microsoft/LLMLingua)

### RECOMP compressors

**neural-model** · by Princeton NLP (Fangyuan Xu et al.) · T5-large class (about 770M) params · needs about 1.6 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT (code); model cards not tagged · released 2023-10 · stale

- **What it does:** Extractive and abstractive retrieval-augmented compressors that turn retrieved documents into short query-focused summaries, and can output nothing when documents are irrelevant (selective augmentation).
- **Good at:** Query-focused abstractive compression of retrieved passages, trained specifically for RAG.
- **Weak at:** Per-dataset checkpoints (for example NQ) with limited generality; T5-era quality.
- **Research note (no link, unverified):** Referenced as the abstractive-compression baseline; no forum thread read.
- **Links:** [Hugging Face](https://huggingface.co/fangyuan/nq_abstractive_compressor) · [Repo](https://github.com/carriex/recomp)
- **Popularity:** 154 GitHub stars · 223 recent downloads · licence on record: MIT

### Selective Context

**classical-method** · by Yucheng Li · GPT-2 class params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia · licence: Not stated on the repo · released 2023 · stale

- **What it does:** Drops lexical units with low self-information, measured by a small causal LM, so the prompt keeps the surprising content.
- **Good at:** Simple precursor to LLMLingua that needs no training.
- **Weak at:** Superseded; repo inactive since early 2024 and no licence.
- **Research note (no link, unverified):** Cited as a baseline in later compression papers; no direct discussion read.
- **Links:** [Repo](https://github.com/liyucheng09/Selective_Context)
- **Popularity:** 426 GitHub stars
- **Discussions that name it:** [1](https://github.com/liyucheng09/Selective_Context/issues/6) · [2](https://github.com/liyucheng09/Selective_Context/issues/22) · [3](https://github.com/liyucheng09/Selective_Context/issues/15) · [4](https://github.com/liyucheng09/Selective_Context/issues/14)

### xRAG

**neural-model** · by Hannibal046 (academic) · 7B reader plus a retriever embedding model params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Not stated · released 2024-04 · stale

- **What it does:** Compresses each retrieved document to a single token by projecting a retriever embedding into the LLM, claiming large FLOP savings.
- **Good at:** Extreme compression ratio for retrieval-augmented QA in research settings.
- **Weak at:** Needs the specific 7B reader and embedder pair; repo inactive since mid-2024; no licence.
- **Research note (no link, unverified):** No community discussion found.
- **Links:** [Hugging Face](https://huggingface.co/Hannibal046/xrag-7b) · [Repo](https://github.com/Hannibal046/xRAG)
- **Popularity:** 184 GitHub stars · 5 Hugging Face likes · 1,367 recent downloads

## Where to watch

- github.com/microsoft/LLMLingua
- NAVER LABS Europe (provence, xprovence, pisco, oscar)
- hotchpotch and Zilliz releases on Hugging Face
- github.com/NVIDIA/kvpress
- r/LocalLLaMA and r/Rag for context-pruning threads
- arXiv: empirical studies on prompt compression and hallucination
