# Embedding and reranker serving runtimes (TEI, FastEmbed, llama.cpp rerank)

*Family: [Runtimes, tooling & serving](README.md) · 8 entries · maturity: mature · researched 2026-12-02*

Serve text embedding and reranking models behind a fast API or library so search and RAG pipelines can run locally.

**Uses:** local RAG indexing; semantic search; rerank retrieved passages; batch embedding on CPU; OpenAI-style /v1/embeddings endpoints

## State of play

Hugging Face's Text Embeddings Inference is a Rust server with dynamic batching and CPU, CUDA and Metal builds; Qdrant's FastEmbed is a light ONNX library that needs no PyTorch; Infinity serves embeddings, rerankers and classifiers, though its new Rust v3 server needs Ampere or newer GPUs and has a restricted licence on new code. llama-server also exposes embedding and reranking endpoints that accept TEI-style and Jina-style requests, so one GGUF stack can cover chat, embeddings and rerank. Open problems are keeping up with new architectures (Qwen3-Embedding broke Infinity until dependencies moved), CPU speed against plain sentence-transformers, and memory growth with long inputs.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [BitNet embedding models (bitnet.cpp)](#bitnet-embedding-models-bitnetcpp) | neural-model | 0.3 GB | ≤16 GB | cpu | MIT | active |
| [FastEmbed](#fastembed) | library | 0.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [FlagEmbedding (BGE)](#flagembedding-bge) | library | 1 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [Infinity](#infinity) | library | 2 GB | ≤16 GB | nvidia, cpu | MIT for the Python packages; original v3 Rust-server contributions under a custom 'Infinity Restricted MIT' source-available licence | maintained |
| [llama.cpp embeddings and reranking endpoints](#llamacpp-embeddings-and-reranking-endpoints) | library | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | active |
| [rerankers (AnswerDotAI)](#rerankers-answerdotai) | library | 0.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [sentence-transformers](#sentence-transformers) | library | 0.5 GB | ≤16 GB | cpu, nvidia, apple, amd | Apache-2.0 | active |
| [Text Embeddings Inference (TEI)](#text-embeddings-inference-tei) | library | 1 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |

## Entries

### BitNet embedding models (bitnet.cpp)

**neural-model** · by Microsoft · 0.6B and 270M params · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: MIT · released 2026 · active

- **What it does:** Two official 1-bit embedding models for bitnet.cpp, currently running only on x86 CPUs.
- **Good at:** Extremely small embedding footprint.
- **Weak at:** x86 only, no ARM kernels; very new.
- **What people say:** One commenter describes the Microsoft bitnet-embedding model as a small multilingual embedding model built for search and RAG that runs efficiently on CPU. Users of bitnet.cpp report build failures, such as setup_env.py failing to compile on macOS.
- **Links:** [Repo](https://github.com/microsoft/BitNet)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48995002) · [2](https://github.com/microsoft/BitNet/issues/202) · [3](https://github.com/microsoft/BitNet/issues/25)
- **Popularity:** 42,597 GitHub stars · licence on record: MIT
- **When to use it, from the project's page** (picked by a model, not rewritten): “BitNet-embedding-270M is a compact 270M-parameter 1-bit embedding model designed for resource-constrained environments, offering fast inference with minimal memory footprint.” [source](https://github.com/microsoft/BitNet)

### FastEmbed

**library** · by Qdrant · e.g. bge-small 33M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2023-07 · active

- **What it does:** Python library on ONNX Runtime for dense, sparse (SPLADE++), late-interaction (ColBERT, ColPali), image embeddings and cross-encoder reranking without PyTorch; fastembed-gpu adds CUDA and CoreML works on Apple silicon.
- **Good at:** Lightweight, no GPU needed, default bge-small model; good fit for serverless and containers.
- **Weak at:** Only listed models work out of the box; CoreML compiles per token length and falls back to CPU for small batches; GPU setup can need troubleshooting.
- **What people say:** A container user reports memory growing until the pod is killed when embedding many texts with a small bge model, echoing an older report of high memory on large texts.
- **Links:** [Repo](https://github.com/qdrant/fastembed)
- **Discussion:** [1](https://github.com/qdrant/fastembed/issues/222)
- **Popularity:** 3,320 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “FastEmbed is a lightweight, fast, Python library built for embedding generation.” [source](https://github.com/qdrant/fastembed)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48756992) · [2](https://news.ycombinator.com/item?id=45391052) · [3](https://news.ycombinator.com/item?id=42612945) · [4](https://news.ycombinator.com/item?id=42317210)

### FlagEmbedding (BGE)

**library** · by BAAI · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023-08 · active

- **What it does:** Toolkit and model family (BGE embeddings, bge-m3, rerankers) for retrieval and RAG.
- **Good at:** Source of widely served models like bge-m3, requested in TEI, FastEmbed and others.
- **Weak at:** Not itself a serving runtime.
- **What people say:** bge-m3 support is among the most-commented feature requests in both the TEI and FastEmbed trackers.
- **Links:** [Repo](https://github.com/FlagOpen/FlagEmbedding)
- **Discussion:** [1](https://github.com/huggingface/text-embeddings-inference/issues/141) · [2](https://github.com/qdrant/fastembed/issues/107)
- **Popularity:** 12,384 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40322358) · [2](https://news.ycombinator.com/item?id=39961556) · [3](https://github.com/FlagOpen/FlagEmbedding/issues/21) · [4](https://github.com/FlagOpen/FlagEmbedding/issues/296)

### Infinity

**library** · by community (Michael Feil) · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT for the Python packages; original v3 Rust-server contributions under a custom 'Infinity Restricted MIT' source-available licence · released 2023-10 · maintained

- **What it does:** REST server for embeddings, rerankers, sequence and token classification and SPLADE sparse vectors; the Python v2 server has multiple backends, while the 2026 Rust v3 server uses LibTorch.
- **Good at:** One server for many model types including CLIP-style multimodal in v2.
- **Weak at:** The v3 Docker image needs an NVIDIA GPU of compute capability SM80 or newer; each GPU must hold a full replica; dependency lag on new architectures.
- **What people say:** A thread says Qwen3-Embedding does not work because of outdated transformers; users share pip-upgrade workarounds, and one asks whether to migrate to vLLM for embedding and reranking.
- **Links:** [Repo](https://github.com/michaelfeil/infinity)
- **Discussion:** [1](https://github.com/michaelfeil/infinity/issues/611)
- **Popularity:** 2,997 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/michaelfeil/infinity/pull/353) · [2](https://github.com/michaelfeil/infinity/pull/364)

### llama.cpp embeddings and reranking endpoints

**library** · by ggml-org · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2024 · active

- **What it does:** llama-server --embedding serves /v1/embeddings with selectable normalisation, and with a reranker GGUF serves /rerank and /v1/rerank accepting TEI-style texts or Jina-style documents with top_n.
- **Good at:** Same GGUF stack and quantisation for chat, embedding and rerank; Jina format also supports multimodal inputs.
- **Weak at:** Bidirectional encoder rerankers must fit the entire prompt in the micro-batch size; multimodal support is experimental.
- **Research note (no link, unverified):** No practitioner thread read on this feature in this pass.
- **Links:** [Repo](https://github.com/ggml-org/llama.cpp) · [Home](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)
- **Popularity:** 137,067 GitHub stars · licence on record: MIT

### rerankers (AnswerDotAI)

**library** · by Answer.AI · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-03 · maintained

- **What it does:** One Python API over cross-encoders, FlashRank (ONNX), ColBERT, T5 and LLM pointwise and listwise rerankers, and several hosted APIs.
- **Good at:** Swap rerankers with one line; FlashRank is fast on CPU.
- **Weak at:** README calls it beta; last push December 2025.
- **Research note (no link, unverified):** No practitioner thread read in this pass.
- **Links:** [Repo](https://github.com/AnswerDotAI/rerankers)
- **Popularity:** 1,647 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50245760) · [2](https://github.com/AnswerDotAI/rerankers/issues/29)

### sentence-transformers

**library** · by Hugging Face (UKP Lab origin) · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: Apache-2.0 · released 2019-07 · active

- **What it does:** The standard Python library for loading, using and training embedding, reranker and sparse-encoder models.
- **Good at:** Reference behaviour and training; surprisingly strong CPU throughput according to a TEI thread.
- **Weak at:** Not a production server with batching and metrics out of the box.
- **What people say:** A TEI user found it faster than TEI on CPU.
- **Links:** [Repo](https://github.com/huggingface/sentence-transformers)
- **Discussion:** [1](https://github.com/huggingface/text-embeddings-inference/issues/31)
- **Popularity:** 19,334 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/huggingface/sentence-transformers/pull/2449) · [2](https://github.com/huggingface/sentence-transformers/issues/695) · [3](https://github.com/huggingface/sentence-transformers/pull/1215) · [4](https://github.com/huggingface/sentence-transformers/issues/75)

### Text Embeddings Inference (TEI)

**library** · by Hugging Face · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2023-10 · active

- **What it does:** Rust server for embedding and sequence-classification (reranker) models with token-based dynamic batching, safetensors and ONNX loading, OpenTelemetry, Prometheus and optional OpenAI-compatible routes.
- **Good at:** Production-grade serving of BERT-family, Qwen3, ModernBERT and Gemma3 embedders; small fast-booting images.
- **Weak at:** No Volta; Turing and Blackwell images are experimental; classification support is limited to listed model types; CPU speed has been questioned.
- **What people say:** An early thread reported slow CPU inference and a commenter later found sentence-transformers about twice as fast than TEI on both AMD and Intel CPUs; other threads asked for bge-m3 and ModernBERT support.
- **Links:** [Repo](https://github.com/huggingface/text-embeddings-inference)
- **Discussion:** [1](https://github.com/huggingface/text-embeddings-inference/issues/31)
- **Popularity:** 5,150 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44994043) · [2](https://news.ycombinator.com/item?id=41765403) · [3](https://news.ycombinator.com/item?id=46850187)

## Where to watch

- huggingface/text-embeddings-inference
- qdrant/fastembed
- ggml-org/llama.cpp tools/server
- r/LocalLLaMA and r/Rag
