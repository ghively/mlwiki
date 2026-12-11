# Memory extraction and query expansion

*Family: [Agents & safety](README.md) · 26 entries · maturity: early · researched 2026-12-02*

Turn conversations or documents into small durable facts an agent can store and later recall, and turn a short search request into several better search queries.

**Uses:** Personal-assistant and coding-agent long-term memory; Local hybrid search over notes and docs (keyword plus vector); Entity and relation extraction for knowledge-graph memory; Deduplicating and consolidating stored memories; Conversational query rewriting for RAG

## State of play

Two jobs share this category. Query expansion has a clear small-model recipe: a 1.7B model such as qmd-query-expansion emits keyword, semantic and 'hypothetical document' lines that feed BM25 and vector search; classic methods (RM3/Rocchio, doc2query) still work and cost nothing. Memory extraction is much less settled. Frameworks (mem0, Graphiti, Cognee, Letta, Hindsight, MemOS, OpenViking) all depend on an LLM deciding what to store; practitioner audits show that with default prompts a 2B local model produced mostly junk and a frontier model fared little better, because extraction prompts that are too permissive store everything, including system prompts and task state. The new trend is trained 'memory writer' models: tencent's Hy-Memory-30B-A3B, MemTensor's MemT-1.0 family (latent memory on a 36B MoE), Hindsight's 0.8B decision model, a 4B memory-extraction LoRA, and the 4B mem-agent that reads and edits a markdown vault. Only Hindsight's, mem-agent and the 4B LoRA fit comfortably in a laptop; the MoE writers fit in 16 GB only at roughly 3-bit. Small general extractors (GLiNER2.5, LFM2-Extract, NuExtract) handle structured fact capture well on CPU but do not decide what is worth remembering.

## What's still missing

No trained memory-writer model under about 8B is widely adopted and independently validated; the 4B options come from single authors with their own benchmarks. Nothing open decides what is worth remembering without cloud-grade LLM judgement, and no neutral test set exists for 'junk memory rate' on small models. The memory-writer step reads untrusted text (web pages, tool output, other people's messages). Nothing open was found that is built to stop instructions hidden in that text from steering a small model, and one security-triage model card reported that a further training round for prompt-injection resistance did not help at its size and that defence stays outside the model. Letta, MemOS, LangMem and OpenViking are listed in one combined entry; check each repository's licence before use, and OpenViking is AGPL-3.0.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [DR-Tulu2-4B](#dr-tulu2-4b) | neural-model | 9 GB | ≤16 GB | apple, cpu | Apache 2.0 | active |
| [GLiNER2.5 (small 74M, base 194M, multi) and GLiNER](#gliner25-small-74m-base-194m-multi-and-gliner) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Graphiti, Cognee, Letta, MemOS, LangMem, OpenViking](#graphiti-cognee-letta-memos-langmem-openviking) | library | ? | ? | cpu, nvidia, apple | Apache-2.0 (Graphiti, Cognee, Letta, MemOS); MIT (LangMem); AGPL-3.0 (OpenViking) | active |
| [Hindsight (agent memory system) and hs-decide-1-flash](#hindsight-agent-memory-system-and-hs-decide-1-flash) | neural-model | 2 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 (hs-decide); MIT (Hindsight code) | active |
| [hs-embed-1, hs-rerank-1 and hs-date-1](#hs-embed-1-hs-rerank-1-and-hs-date-1) | neural-model | 0.5 GB | ≤16 GB | cpu | MIT | active |
| [Hy-Memory-30B-A3B](#hy-memory-30b-a3b) | neural-model | 15 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [LangExtract](#langextract) | library | ? | ? | cpu, nvidia, apple | Apache-2.0 | active |
| [LangMem](#langmem) | library | ? | ? | cpu | MIT | active |
| [Letta](#letta) | library | ? | ? | cpu | Apache-2.0 | active |
| [LFM2-350M-Extract and LFM2-1.2B-Extract](#lfm2-350m-extract-and-lfm2-12b-extract) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, phone, amd | LFM Open License v1.0 (commercial use limited by company revenue) | maintained |
| [mem-agent (4B)](#mem-agent-4b) | neural-model | 2.7 GB | ≤16 GB | nvidia, apple, cpu | not stated on the model card | maintained |
| [mem0 (open-source memory layer)](#mem0-open-source-memory-layer) | library | ? | ? | cpu, nvidia, apple | Apache-2.0 | active |
| [MemOS (PyPI package MemoryOS)](#memos-pypi-package-memoryos) | library | ? | ? | cpu | Apache-2.0 | active |
| [MemT-1.0 (Nano, Flash, Pro; and Strata GGUF)](#memt-10-nano-flash-pro-and-strata-gguf) | neural-model | 20 GB | 32 GB class | nvidia | Apache-2.0 (Nano); MIT (Flash); 'other' (Pro) | active |
| [NuExtract (tiny 0.5B, NuExtract3 4.5B)](#nuextract-tiny-05b-nuextract3-45b) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | MIT (tiny); Apache-2.0 (NuExtract3) | active |
| [OpenViking](#openviking) | library | ? | ? | cpu | AGPL-3.0 (main server, frontend and VikingBot); Apache-2.0 (SDKs, CLI, plugins) | active |
| [QMD (local hybrid search CLI and MCP server)](#qmd-local-hybrid-search-cli-and-mcp-server) | tool-app | 2 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [qmd expansion variants (Qwen3.5-2B, Japanese, Russian, LFM2.5-1.2B, Granite-1B MLX)](#qmd-expansion-variants-qwen35-2b-japanese-russian-lfm25-12b-granite-1b-mlx) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 / MIT for most; the LFM2.5 variant uses the LFM licence ('other') | active |
| [qmd-query-expansion-1.7B](#qmd-query-expansion-17b) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, apple, amd | MIT | active |
| [qwen3.5-4b-memory-v2 (ZeroMem)](#qwen35-4b-memory-v2-zeromem) | neural-model | 2.7 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [RM3 / Rocchio pseudo-relevance feedback (Pyserini, Anserini)](#rm3--rocchio-pseudo-relevance-feedback-pyserini-anserini) | classical-method | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [ConvSearch-R1 query rewriters (Qwen2.5-3B, Llama-3.2-3B)](#convsearch-r1-query-rewriters-qwen25-3b-llama-32-3b) | neural-model | 2.2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | stale |
| [doc2query-T5 / docTTTTTquery (document expansion)](#doc2query-t5--doctttttquery-document-expansion) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |
| [Query-expansion-Qwen2.5 (3B, 7B) GGUF](#query-expansion-qwen25-3b-7b-gguf) | neural-model | 2.2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | stale |
| [Search-R1 and ZeroSearch (3B, 7B)](#search-r1-and-zerosearch-3b-7b) | neural-model | 2.2 GB | ≤16 GB | nvidia, apple, cpu | ZeroSearch cards: Apache-2.0; Search-R1 cards declare none in metadata | stale |
| [Triple extractors for graph memory (Triplex, REBEL, ReLiK)](#triple-extractors-for-graph-memory-triplex-rebel-relik) | neural-model | 2.5 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-NC-SA-4.0 for Triplex and REBEL (non-commercial); ReLiK Apache-2.0 | stale |

## Entries

### DR-Tulu2-4B

**neural-model** · by Allen Institute for AI (Ai2) · 4B params · needs about 9 GB of memory (estimate) · runs on apple, cpu · licence: Apache 2.0 · released December 2026 · active

- **What it does:** Acts as a Deep Research agent that answers questions over multiple turns by issuing search queries, reading documents and reasoning over results until it gives a short answer or long-form report.
- **Good at:** Multi-turn research over search and web tools, trained in simulated local search environments for reproducible searching, including general web, science and finance domains.
- **Weak at:** Not meant for open-ended coding or answering from its own knowledge alone; outputs need checking for citation accuracy and unsupported claims.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/allenai/DR-Tulu2-4B)
- **Family** (as declared on Hugging Face): fine-tuned from [Small instruct LLM with constrained decoding (Qwen3.5, Gemma 4 E2B/E4B)](../documents-text/zero-shot-and-few-shot-text-classification.md#small-instruct-llm-with-constrained-decoding-qwen35-gemma-4-e2be4b)
- **Popularity:** 38 Hugging Face likes · 1,455 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “DR-Tulu2-4B can search across many sources and synthesize its findings into a report.” [source](https://huggingface.co/allenai/DR-Tulu2-4B)

### GLiNER2.5 (small 74M, base 194M, multi) and GLiNER

**neural-model** · by Fastino AI / urchade · 74M-194M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-08 · active

- **What it does:** Schema-driven extraction on a DeBERTa encoder: you name the entity types, relations, classes or record fields and it returns matching spans, joint relations and structured records, on CPU. A multilingual sibling exists.
- **Good at:** Entity and relation capture for memory graphs with no GPU; hundreds of thousands of downloads.
- **Weak at:** English-only base checkpoint; decides what is mentioned, not what is worth remembering; long inputs are truncated.
- **What people say:** The comments are mostly GitHub issues and PRs from people trying to use GLiNER2 in practice. They ask about multilingual support (e.g. Danish and Scandinavian text), aspect-level sentiment extraction, and how long an input it can handle. One user reports GLiNER2 not using the GPU and being much slower than GLiNER v1 (about 1s vs 30-50ms), and contributors are working on multi-GPU training and a faster, lighter import path for vLLM serving.
- **Links:** [Hugging Face](https://huggingface.co/fastino/gliner2.5-base-v1) · [Repo](https://github.com/fastino-ai/GLiNER2)
- **Discussion:** [1](https://github.com/fastino-ai/GLiNER2/issues/17) · [2](https://github.com/fastino-ai/GLiNER2/issues/6) · [3](https://github.com/fastino-ai/GLiNER2/issues/11) · [4](https://github.com/fastino-ai/GLiNER2/issues/42) · [5](https://github.com/fastino-ai/GLiNER2/pull/55) · [6](https://github.com/fastino-ai/GLiNER2/pull/144)
- **Popularity:** 2,516 GitHub stars · 45 Hugging Face likes · 251,622 recent downloads · licence on record: apache-2.0

### Graphiti, Cognee, Letta, MemOS, LangMem, OpenViking

**library** · by Zep / Topoteretes / Letta / MemTensor / LangChain / ByteDance Volcengine · memory need unknown · runs on cpu, nvidia, apple · licence: Apache-2.0 (Graphiti, Cognee, Letta, MemOS); MIT (LangMem); AGPL-3.0 (OpenViking) · released 2024 · active

- **What it does:** Other open memory frameworks: Graphiti builds temporal knowledge graphs, Cognee adds graph and vector memory with small models, Letta (MemGPT lineage) keeps stateful agents, MemOS is a memory OS, LangMem is LangChain's memory toolkit, OpenViking is a context database for agent memory and skills.
- **Good at:** Different shapes of memory for different agents; all can be pointed at a local OpenAI-compatible LLM.
- **Weak at:** All depend on an LLM to decide what to store, so small local models bring the same junk and hallucination risks described by practitioners; OpenViking is AGPL.
- **Research note (no link, unverified):** Comparison posts exist on Hacker News (Letta, Mem0, Graphiti, Cognee) but none read in detail for local small-model results.
- **Links:** [Repo](https://github.com/getzep/graphiti) · [Home](https://github.com/topoteretes/cognee)
- **Popularity:** 33,271 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Graphiti is a framework for building and querying temporal context graphs for AI agents.” “Graphiti is an open-source Python framework for building and querying temporal context graphs.” [source](https://github.com/getzep/graphiti)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Build temporal knowledge graphs that evolve with every interaction — tracking what's true now and what was true before.” [source](https://github.com/getzep/graphiti)
- **Discussions that name it:** [1](https://github.com/getzep/graphiti/pull/1024)

### Hindsight (agent memory system) and hs-decide-1-flash

**neural-model** · by Vectorize (hindsight.ai) · 0.8B decision model params · needs about 2 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 (hs-decide); MIT (Hindsight code) · released 2026-10 · active

- **What it does:** hs-decide-1-flash is a 0.8B Qwen3.5-based model that answers small memory decisions (is this new, does it matter, is the evidence enough) as typed probabilities in one forward pass; it runs at recall pruning, deduplication, consolidation and reflection steps inside the Hindsight memory system.
- **Good at:** Replaces many small LLM calls with one cheap one; serve on vLLM, MLX or Transformers.
- **Weak at:** Off by default in open-source Hindsight 1.2; on the cheapest LLMs its own cost can raise the total; reflect quality dips for some LLMs.
- **What people say:** Hindsight itself is one of the most-starred agent-memory projects (about 64k stars); the decision-model release was announced on Hacker News.
- **Links:** [Hugging Face](https://huggingface.co/hindsight-ai/hs-decide-1-flash) · [Repo](https://github.com/hindsightai/hindsight) · [Home](https://hindsight.ai/oss/blog/2026/11/03/hindsight-models)
- **Family** (as declared on Hugging Face): fine-tuned from [Same-family small draft models (Qwen3-0.6B for Qwen3, Qwen3.5-0.8B for Qwen3.5, Llama-3.2-1B for Llama-3.1-8B)](../agents-safety/speculative-decoding-drafters.md#same-family-small-draft-models-qwen3-06b-for-qwen3-qwen35-08b-for-qwen35-llama-32-1b-for-llama-31-8b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50354353)
- **Popularity:** 64,571 GitHub stars · 34 Hugging Face likes · 3,068 recent downloads · licence on record: apache-2.0

### hs-embed-1, hs-rerank-1 and hs-date-1

**neural-model** · by Vectorize (hindsight.ai) · 112M embedder, 114M reranker, 5M date model params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released 2026-10 · active

- **What it does:** CPU-class retrieval parts for Hindsight: a 384-dimension embedder, a reranker on mmBERT-small, and a tiny model for dates. int8 ONNX exports run through Text Embeddings Inference.
- **Good at:** No GPU needed; eight languages; MIT.
- **Weak at:** Switching the embedder means re-embedding every stored memory.
- **What people say:** Users who've adopted it swapped it in for older defaults. One self-hoster moved from ms-marco-MiniLM to hs-rerank-1 behind Text Embeddings Inference and staged hs-embed-1 for a re-embed, noting that the two models are small, at roughly 300 MiB each. A reranker-tracking project flagged hs-rerank-1 for heavy download uptake shortly after release, but cautioned that the count may include Hindsight's own installs. One llama.cpp bug report says the GGUF-converted reranker gave nondeterministic, wrong scores on a Vulkan GPU, while the CPU backend was deterministic and matched the TEI reference.
- **Links:** [Hugging Face](https://huggingface.co/hindsight-ai/hs-rerank-1)
- **Family** (as declared on Hugging Face): fine-tuned from [jhu-clsp/mmBERT-small](https://huggingface.co/jhu-clsp/mmBERT-small)
- **Discussion:** [1](https://github.com/salekseev/stacks/pull/246) · [2](https://github.com/sheephess9527/reranker.uk/pull/66) · [3](https://github.com/ggml-org/llama.cpp/issues/33338)
- **Popularity:** 10 Hugging Face likes · 2,806,000 recent downloads · licence on record: mit

### Hy-Memory-30B-A3B

**neural-model** · by Tencent · 30B total, about 3B active params · needs about 15 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** A 'long-term-memory writer' model: it handles the write path of memory frameworks, deciding what facts to keep, how to represent them and how to update existing memories, and can stand in for the general LLM in mem0, MemOS and Tencent's own framework. Fits 16 GB only at about 3-bit quantisation.
- **Good at:** Purpose-trained extraction into JSON; MoE with 3B active parameters means decent speed once loaded.
- **Weak at:** At the edge of the 16 GB budget; needs a memory framework around it; reported results use small benchmark subsamples; not a chat model.
- **Research note (no link, unverified):** Over 300 likes within weeks and community GGUFs; real-world memory quality reports not yet found.
- **Links:** [Hugging Face](https://huggingface.co/tencent/Hy-Memory-30B-A3B)
- **Popularity:** 318 Hugging Face likes · 4,251 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Hy-Memory-30B-A3B is a compact long-term-memory writer model (~3B active parameters) developed by Tencent Hunyuan to execute the write path inside external memory frameworks.” [source](https://huggingface.co/tencent/Hy-Memory-30B-A3B)

### LangExtract

**library** · by Google · memory need unknown · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025 · active

- **What it does:** A Python library that extracts structured information from text with source grounding (each item is tied to its span) and an HTML review view; works with local models through Ollama.
- **Good at:** Auditable extraction of facts from long notes with exact source spans.
- **Weak at:** Quality depends on the local model you plug in.
- **Research note (no link, unverified):** Very large following (about 39k stars) as a way to get grounded extraction from small models.
- **Links:** [Repo](https://github.com/google/langextract)
- **Popularity:** 39,450 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46234442) · [2](https://news.ycombinator.com/item?id=45062258)

### LangMem

**library** · by LangChain · memory need unknown · runs on cpu · licence: MIT · released 2025-10 · active

- **What it does:** Toolkit that helps agents learn from interactions over time, with memory extraction and prompt-refinement helpers for LangGraph-style agents.
- **Good at:** Open source and self-hostable.
- **Weak at:** Examples use hosted Anthropic and OpenAI models; local use is not documented on the page. Version is 0.0.x.
- **What people say:** One commenter, who built a TypeScript memory library, says it avoids the Python-heavy overhead of LangMem.
- **Links:** [Repo](https://github.com/langchain-ai/langmem) · [Home](https://pypi.org/project/langmem/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47856945)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “InMemoryStore keeps memories in process memory—they'll be lost on restart.” [source](https://github.com/langchain-ai/langmem)

### Letta

**library** · by Letta · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** Platform for stateful agents with memory that persists and improves over time (the MemGPT lineage); run as a self-hosted server.
- **Good at:** Open source and self-hostable.
- **Weak at:** The page does not say whether local OpenAI-compatible endpoints are supported; it depends on an LLM to decide what to store.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/letta-ai/letta) · [Home](https://pypi.org/project/letta/)

### LFM2-350M-Extract and LFM2-1.2B-Extract

**neural-model** · by Liquid AI · 0.35B, 1.2B params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, amd · licence: LFM Open License v1.0 (commercial use limited by company revenue) · released 2025-08 · maintained

- **What it does:** Tiny models that turn unstructured text into JSON, XML or YAML to a schema you give; multilingual. Vision versions (LFM2.5-VL-450M/1.6B-Extract) exist for documents.
- **Good at:** Schema-following extraction on a phone-class CPU; GGUF builds with 90k+ downloads.
- **Weak at:** Single-turn only; synthetic training data; the licence has a revenue threshold.
- **Research note (no link, unverified):** The GGUF of the 350M model is the most downloaded of the family; the tracker pattern shows it is used as a building block rather than discussed.
- **Links:** [Hugging Face](https://huggingface.co/LiquidAI/LFM2-350M-Extract)
- **Family** (as declared on Hugging Face): fine-tuned from [LFM2-350M / LFM2-700M](../tiny-tinyml-on-device/tiny-language-models-100-600m.md#lfm2-350m--lfm2-700m)
- **Popularity:** 92 Hugging Face likes · 2,478 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “Based on LFM2-350M, LFM2-350M-Extract is designed to extract important information from a wide variety of unstructured documents (such as articles, transcripts, or reports) into structured outputs like JSON, XML, or YAML.” [source](https://huggingface.co/LiquidAI/LFM2-350M-Extract)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Converting regulatory filings into XML for compliance systems.” [source](https://huggingface.co/LiquidAI/LFM2-350M-Extract)

### mem-agent (4B)

**neural-model** · by Dria (driaforall) · 4B params · needs about 2.7 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: not stated on the model card · released 2025-08 · maintained

- **What it does:** A Qwen3-4B-Thinking fine-tune trained with GSPO to read, update and query an Obsidian-style markdown vault through Python tools, as an MCP server a bigger model can call. Also asks for clarification when a query conflicts with stored notes.
- **Good at:** Memory as plain markdown files you can read and edit; GGUF and MLX builds.
- **Weak at:** Strict link format; weak on clarification questions per its own benchmark; licence not stated.
- **Research note (no link, unverified):** Nearly 100 likes; the idea of a small local memory-keeper behind an MCP server is the draw.
- **Links:** [Hugging Face](https://huggingface.co/driaforall/mem-agent)
- **Popularity:** 99 Hugging Face likes · 65 recent downloads

### mem0 (open-source memory layer)

**library** · by mem0ai · memory need unknown · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-09 · active

- **What it does:** A memory layer that calls an LLM to extract facts from chats, stores them in a vector DB and retrieves them later; supports Ollama and other local backends.
- **Good at:** Easiest path to adding memory; large ecosystem (about 70k stars).
- **Weak at:** Extraction quality depends on the model and prompt: one production audit found about 98 percent junk in 10,000 stored entries after running a 2B local model and then a frontier model.
- **What people say:** The audit showed that a better model made the memory store more indiscriminately; the extraction prompt, not the model, was the bottleneck. Another Ask-HN thread notes mem0 stores facts but does not learn user patterns.
- **Links:** [Repo](https://github.com/mem0ai/mem0)
- **Discussion:** [1](https://github.com/mem0ai/mem0/issues/4573) · [2](https://news.ycombinator.com/item?id=46891715)
- **Popularity:** 69,974 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Mem0 ("mem-zero") enhances AI assistants and agents with an intelligent memory layer, enabling personalized AI interactions.” [source](https://github.com/mem0ai/mem0)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50592014) · [2](https://news.ycombinator.com/item?id=50408349)

### MemOS (PyPI package MemoryOS)

**library** · by MemTensor · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2026-09 · active

- **What it does:** Memory operating system for LLM agents with hybrid retrieval and cross-task skill reuse; self-hosted through a docker environment file that sets LLM, embedder, vector and graph databases.
- **Good at:** Open source and self-hostable.
- **Weak at:** Local model endpoints are not mentioned on the page; needs an LLM and several backing services.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/MemTensor/MemOS) · [Home](https://pypi.org/project/MemoryOS/)
- **How it works, from the project's page** (picked by a model, not rewritten): “MemOS is a Memory Operating System for LLMs and AI agents that unifies store / retrieve / manage for long-term memory, enabling context-aware and personalized interactions with KB, multi-modal, tool memory, and enterprise-grade optimizations built in.” “Unified Memory API: A single API to add, retrieve, edit, and delete memory—structured as a graph, inspectable and editable by design, not a black-box embedding store.” “One core powers self-evolving memory across L1 traces, L2 policies, L3 world models, and crystallized Skills, with local-first storage and feedback-driven retrieval.” [source](https://github.com/MemTensor/MemOS)

### MemT-1.0 (Nano, Flash, Pro; and Strata GGUF)

**neural-model** · by MemTensor (Baidu Agent Memory for the GGUF) · 36B total / 3B active (Nano) params · needs about 20 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 (Nano); MIT (Flash); 'other' (Pro) · released 2026-10 · active

- **What it does:** Models with a native memory block that stores conversation in a small latent state rather than text. Nano is a fine-tune of Qwen3.6-35B-A3B; the Q8 GGUF is 37 GB. Memory features need custom code (the Strata fork), not stock llama.cpp. Listed for completeness: at about 20 GB it does not fit the 16 GB budget.
- **Good at:** Concept of memory that persists without the transcript.
- **Weak at:** Too large for the 16 GB limit; custom runtime; textual memory systems still lead on long histories according to the card.
- **Research note (no link, unverified):** High like counts (200+ for Nano) but only a few thousand downloads.
- **Links:** [Hugging Face](https://huggingface.co/MemTensor/MemT-1.0-Nano)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3.6 (35B-A3B)](../ecosystems-hubs-catalogs/ollama-library.md#qwen36-35b-a3b)
- **Popularity:** 206 Hugging Face likes · 7,436 recent downloads · licence on record: apache-2.0

### NuExtract (tiny 0.5B, NuExtract3 4.5B)

**neural-model** · by NuMind · 0.46B, 4.5B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT (tiny); Apache-2.0 (NuExtract3) · released 2024-05 · active

- **What it does:** Template-driven structured extraction: give a JSON template, get filled JSON; NuExtract3 adds image input.
- **Good at:** Reliable JSON fill from messy text; permissive licences.
- **Weak at:** Extraction only, not memory selection.
- **What people say:** One user reports using NuExtract to locally OCR bank statements with no fixed layout, finding it far better than Tesseract or a generic vision model and running fine on a single RTX 4090, though NuMind's hosted API is said to cost roughly a third as much. NuMind's CEO says the models are meant to be fine-tuned on your own input-to-output examples to be really useful.
- **Links:** [Hugging Face](https://huggingface.co/numind/NuExtract3)
- **Family** (as declared on Hugging Face): fine-tuned from [Small instruct LLM with constrained decoding (Qwen3.5, Gemma 4 E2B/E4B)](../documents-text/zero-shot-and-few-shot-text-classification.md#small-instruct-llm-with-constrained-decoding-qwen35-gemma-4-e2be4b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49290410) · [2](https://news.ycombinator.com/item?id=40884554)
- **Popularity:** 402 Hugging Face likes · 25,837 recent downloads · licence on record: apache-2.0

### OpenViking

**library** · by Volcengine · memory need unknown · runs on cpu · licence: AGPL-3.0 (main server, frontend and VikingBot); Apache-2.0 (SDKs, CLI, plugins) · released 2026-12 · active

- **What it does:** Context database that unifies agent memory, knowledge retrieval and skills; its setup wizard supports local Ollama among other providers.
- **Good at:** Open source and self-hostable.
- **Weak at:** The AGPL-3.0 server licence constrains network-service redistribution; arbitrary OpenAI-compatible endpoints are not stated.
- **What people say:** One commenter who has run OpenViking self-hosted for over six months says it has worked well, and values that it is open source and accepts a bring-your-own LLM and embedding model. Another, looking for shared agent memory, likes that it stores memory as a file-system structure rather than a graph database, though this is a single opinion.
- **Links:** [Repo](https://github.com/volcengine/OpenViking) · [Home](https://pypi.org/project/openviking/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50412360) · [2](https://news.ycombinator.com/item?id=50780448)
- **How it works, from the project's page** (picked by a model, not rewritten): “OpenViking is an open-source context database for AI agents — one filesystem for everything an agent knows: knowledge, memory, and skills.” “OpenViking organizes context as a virtual filesystem under viking:// instead.” [source](https://github.com/volcengine/OpenViking)

### QMD (local hybrid search CLI and MCP server)

**tool-app** · by tobi (Tobias Lutke) · n/a (uses 0.3B embedder, 0.6B reranker, 1.7B expander) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2026-01 · active

- **What it does:** A command-line search engine for notes and docs that combines BM25, vector search, LLM query expansion and reranking with GGUF models via node-llama-cpp; defaults are embeddinggemma-300M, Qwen3-Reranker-0.6B and the expansion model; also an MCP server and an SDK.
- **Good at:** All-local pipeline in about 2 GB of models; fuses expanded queries with reciprocal-rank fusion.
- **Weak at:** CPU reranking is slow; changing the embedding model forces a full re-embed; HTTP endpoints are unauthenticated by default.
- **What people say:** Very popular with people who want local notes search for coding agents (about 32k stars); open issues are mainly about expansion quality for non-English queries.
- **Links:** [Repo](https://github.com/tobi/qmd)
- **Discussion:** [1](https://github.com/tobi/qmd/issues/909)
- **Popularity:** 31,820 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “QMD combines BM25 full-text search, vector semantic search, and LLM re-ranking—all running locally via node-llama-cpp with GGUF models.” [source](https://github.com/tobi/qmd)
- **Discussions that name it:** [1](https://github.com/tobi/qmd/pull/116) · [2](https://github.com/tobi/qmd/pull/517)

### qmd expansion variants (Qwen3.5-2B, Japanese, Russian, LFM2.5-1.2B, Granite-1B MLX)

**neural-model** · by community · 1B-2B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 / MIT for most; the LFM2.5 variant uses the LFM licence ('other') · released 2026-03 · active

- **What it does:** Re-trainings of the qmd recipe on other bases and languages, aimed at the languages the default model handles badly.
- **Good at:** Fills the CJK and Russian gap that qmd issues complain about.
- **Weak at:** Single-author projects with no evaluation beyond the authors' own tests.
- **What people say:** Evidence of demand for non-English expansion, matching open qmd issues.
- **Links:** [Hugging Face](https://huggingface.co/adsholoko/qmd-query-expansion-ja)
- **Family** (as declared on Hugging Face): quantized from [tobil/qmd-query-expansion-1.7B](https://huggingface.co/tobil/qmd-query-expansion-1.7B)
- **Discussion:** [1](https://github.com/tobi/qmd/issues/909)
- **Popularity:** 208 recent downloads · licence on record: mit

### qmd-query-expansion-1.7B

**neural-model** · by tobi (QMD author) · 1.7B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: MIT · released 2026-01 · active

- **What it does:** A Qwen3-1.7B fine-tune (SFT then GRPO on about 1,000 examples) that turns a query into typed lines: lex: for keyword search, vec: for vector search, hyde: for a hypothetical answer passage. Q4_K_M GGUF is about 1.3 GB.
- **Good at:** Fast local query expansion for hybrid search; small enough to run beside an embedding model and reranker; the most downloaded query-expansion model by far.
- **Weak at:** Open issues in qmd report truncated lex: lines that lose the key term, English-only output for Chinese or Japanese queries, and long expansions that dominate CPU latency; training rewards were rule-based and scored on only 31 queries.
- **What people say:** Users of the tool keep filing issues about lex: truncation and CJK handling; maintainers are open to configurable token budgets. The hype comes with the tool, not the model alone.
- **Links:** [Hugging Face](https://huggingface.co/tobil/qmd-query-expansion-1.7B-gguf) · [Repo](https://github.com/tobi/qmd)
- **Family** (as declared on Hugging Face): quantized from [Qwen3-1.7B](../tiny-tinyml-on-device/tiny-language-models-100-600m.md#qwen3-17b)
- **Discussion:** [1](https://github.com/tobi/qmd/issues/909) · [2](https://github.com/tobi/qmd/issues/1112)
- **Popularity:** 31,820 GitHub stars · 25 Hugging Face likes · 94,557 recent downloads · licence on record: mit

### qwen3.5-4b-memory-v2 (ZeroMem)

**neural-model** · by IMLIULIAN (community) · 4B params · needs about 2.7 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** A LoRA fine-tune of Qwen3.5-4B that extracts atomic facts as strict JSON with evidence ids and audits candidate facts against source passages (pass / revise / drop / hold). Pairs with ZeroMem, a local SQLite-FTS5 memory engine. Q4_K_M is 2.7 GB.
- **Good at:** A two-step extract-then-audit design aimed at the junk-memory problem; runs in Ollama or llama.cpp.
- **Weak at:** Narrow, author-run tests; no released training data or scripts; Q4 weaker than Q8 on rejecting bad candidates.
- **Research note (no link, unverified):** Only the author's benchmark exists.
- **Links:** [Hugging Face](https://huggingface.co/IMLIULIAN/qwen3.5-4b-memory-v2)
- **Family** (as declared on Hugging Face): adapter on [Small instruct LLM with constrained decoding (Qwen3.5, Gemma 4 E2B/E4B)](../documents-text/zero-shot-and-few-shot-text-classification.md#small-instruct-llm-with-constrained-decoding-qwen35-gemma-4-e2be4b)
- **Popularity:** 1 Hugging Face likes · 2,428 recent downloads · licence on record: apache-2.0

### RM3 / Rocchio pseudo-relevance feedback (Pyserini, Anserini)

**classical-method** · by Waterloo (Castorini) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2019 · active

- **What it does:** Classical query expansion: take the top results of a first search and add their most telling terms to the query. Implemented in the Pyserini and Anserini toolkits.
- **Good at:** No model at all; deterministic and fast; still a strong baseline for BM25.
- **Weak at:** Needs a decent first-pass result list; can drift on short, ambiguous queries.
- **Research note (no link, unverified):** A standard baseline that neural expanders are still compared against; both toolkits are actively maintained.
- **Links:** [Repo](https://github.com/castorini/pyserini) · [Home](https://github.com/castorini/anserini)
- **Popularity:** 2,243 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Pyserini is a Python toolkit for reproducible information retrieval research with sparse and dense representations.” [source](https://github.com/castorini/pyserini)

### ConvSearch-R1 query rewriters (Qwen2.5-3B, Llama-3.2-3B)

**neural-model** · by BeastyZ (academic) · 3B params · needs about 2.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-05 · stale

- **What it does:** Conversational query rewriters trained with reinforcement learning so a follow-up question ('and what about the second one?') becomes a standalone search query.
- **Good at:** Resolving references in multi-turn chats before retrieval.
- **Weak at:** Research checkpoints on two datasets; not packaged for general use.
- **Research note (no link, unverified):** Seen in papers.
- **Links:** [Hugging Face](https://huggingface.co/BeastyZ/Qwen2.5-3B-ConvSearch-R1-QReCC)
- **Popularity:** 108 recent downloads · licence on record: apache-2.0

### doc2query-T5 / docTTTTTquery (document expansion)

**neural-model** · by Waterloo / UCL · 0.06B-0.22B params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2019 · stale

- **What it does:** A T5 model that predicts queries a passage could answer, which are appended to the passage before indexing. Expands documents rather than queries but solves the same vocabulary-mismatch problem.
- **Good at:** Runs once at index time on CPU; boosts keyword search recall.
- **Weak at:** Index grows; model and repo not updated since 2022-2023.
- **Research note (no link, unverified):** Classic technique; modern guides often swap it for LLM-generated questions.
- **Links:** [Hugging Face](https://huggingface.co/doc2query/msmarco-t5-base-v1) · [Repo](https://github.com/castorini/docTTTTTquery)
- **Popularity:** 378 GitHub stars · 6 Hugging Face likes · 782 recent downloads · licence on record: apache-2.0

### Query-expansion-Qwen2.5 (3B, 7B) GGUF

**neural-model** · by s-emanuilov · 3B, 7B params · needs about 2.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-01 · stale

- **What it does:** Qwen2.5 fine-tunes that rewrite a query into several search-engine style variants.
- **Good at:** Simple output; GGUF ready.
- **Weak at:** Superseded by newer 1.7B expanders; no updates since early 2025.
- **Research note (no link, unverified):** Low usage.
- **Links:** [Hugging Face](https://huggingface.co/s-emanuilov/query-expansion-Qwen2.5-3B-GGUF)
- **Popularity:** 1 Hugging Face likes · 248 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “This model is designed for enhancing search and retrieval systems by generating semantically relevant query expansions.” [source](https://huggingface.co/s-emanuilov/query-expansion-Qwen2.5-3B-GGUF)

### Search-R1 and ZeroSearch (3B, 7B)

**neural-model** · by UIUC / Alibaba-NLP · 3B, 7B params · needs about 2.2 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: ZeroSearch cards: Apache-2.0; Search-R1 cards declare none in metadata · released 2025-03 · stale

- **What it does:** Small models trained with RL to write their own search queries step by step while reasoning (Search-R1), or against a simulated search engine (ZeroSearch).
- **Good at:** Learns multi-step query reformulation rather than one-shot expansion.
- **Weak at:** Research code tied to specific QA datasets; no maintained local packaging.
- **Research note (no link, unverified):** Widely cited in agentic-search papers; hobbyists rarely run them.
- **Links:** [Hugging Face](https://huggingface.co/PeterJinGo/SearchR1-nq_hotpotqa_train-qwen2.5-3b-em-grpo)
- **Popularity:** 1 Hugging Face likes · 5,616 recent downloads

### Triple extractors for graph memory (Triplex, REBEL, ReLiK)

**neural-model** · by SciPhi / Babelscape / Sapienza NLP · 0.4B-3.8B params · needs about 2.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-NC-SA-4.0 for Triplex and REBEL (non-commercial); ReLiK Apache-2.0 · released 2022-03 · stale

- **What it does:** Models that turn text into subject-relation-object triples to feed a knowledge graph; Triplex (Phi-3 based) was built to make graph-RAG extraction cheap.
- **Good at:** Cheap triple extraction for graph memory.
- **Weak at:** Non-commercial licences for the best-known two; older and not updated.
- **Research note (no link, unverified):** Triplex drew about 300 likes at launch; current graph-memory tools use general LLMs or GLiNER instead.
- **Links:** [Hugging Face](https://huggingface.co/SciPhi/Triplex)
- **Popularity:** 317 Hugging Face likes · 1,995 recent downloads · licence on record: cc-by-nc-sa-4.0

## Where to watch

- tobi/qmd issues and releases
- hindsightai/hindsight and the hindsight-ai Hugging Face org
- mem0ai/mem0 issues (extraction quality audits)
- tencent, MemTensor, driaforall on Hugging Face
- fastino-ai/GLiNER2 and LiquidAI extract models
- Hacker News 'agent memory' Show HN posts
