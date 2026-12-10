# Text embeddings

*Family: [Retrieval & embeddings](README.md) · 49 entries · maturity: mature · researched 2026-12-10*

Turns a piece of text into a list of numbers so that texts with similar meaning land close together and can be found by distance.

**Uses:** Semantic search and RAG over notes, docs and tickets; Near-duplicate detection and clustering; Agent memory and skill/tool lookup; Cross-language search

## State of play

A crowded, well-understood category. The workhorses by sheer download count are still the 2022-2023 sentence-transformers and BGE models (all-MiniLM-L6-v2 has the largest download count of any embedding model on the Hub), but the live frontier has moved to 0.3-0.6B models built on decoder LLM backbones: Qwen3-Embedding-0.6B, Microsoft Harrier, EmbeddingGemma 2, Octen, Perplexity pplx-embed, Jina v5, Liquid LFM2.5-Embedding and NVIDIA Nemotron-3-Embed. Licences are the main trap: Jina v5 and older Jina models are CC-BY-NC, EmbeddingGemma-300m (v1) is under Gemma terms with a manual gate, while EmbeddingGemma 2, Harrier (MIT), Qwen3 (Apache) and Nemotron (OpenMDW) are open for commercial use. Practitioners repeatedly warn that switching embedders forces a full re-index, that vectors can differ across serving stacks and GPUs, and that chunking and a keyword first stage often matter more than the model. New 2026 work is mostly multilingual, long-context (8k-32k) and Matryoshka-truncatable models, plus a wave of small language-specific encoders (Indic, Russian, Japanese, Korean). Second pass note: the 22-50M class is no longer just MiniLM. MongoDB's LEAF models, Snowflake arctic-embed-xs and IBM Granite small R2 all sit at that size, and each has millions of monthly downloads. At the large end, Qwen3-Embedding-8B and NVIDIA's llama-embed-nemotron-8b only fit 16 GB when quantized. Jina v3 (non-commercial) remains one of the most downloaded models of all, which means many indexes carry a licence risk.

## What's still missing

Truly tiny (under 30M) multilingual models and good small embedders for low-resource languages remain thin. Not many models publish drift-safe, version-pinned embeddings, and there is little independent head-to-head comparison among the 2026 releases (Harrier, EmbeddingGemma 2, Nemotron, LFM2.5) on practitioners' own data.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [all-MiniLM-L6-v2](#all-minilm-l6-v2) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser, mcu | Apache-2.0 | maintained |
| [bge-base-en-v1.5 / bge-large-en-v1.5](#bge-base-en-v15--bge-large-en-v15) | neural-model | 0.25 GB | ≤16 GB | cpu, nvidia, amd, apple, browser | MIT | maintained |
| [BGE-M3](#bge-m3) | neural-model | 1.2 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | maintained |
| [BGE-Multilingual-Gemma2 (9.2B, bf16)](#bge-multilingual-gemma2-92b-bf16) | neural-model | 19 GB | 32 GB class | nvidia, apple, amd | Gemma terms | maintained |
| [bge-small-en-v1.5](#bge-small-en-v15) | neural-model | 0.15 GB | ≤16 GB | cpu, nvidia, amd, apple, browser, phone | MIT | maintained |
| [EdgeCoder-31M / Multilingual-61M](#edgecoder-31m--multilingual-61m) | neural-model | 70 MB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | active |
| [EmbeddingGemma 2 (text-only 270M configuration)](#embeddinggemma-2-text-only-270m-configuration) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser, npu | Apache-2.0 | active |
| [EmbeddingNandi (150M / 450M)](#embeddingnandi-150m--450m) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [F2LLM-v2 (80M to 4B)](#f2llm-v2-80m-to-4b) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [FastEmbed](#fastembed) | library | ? | ? | cpu, nvidia, apple | Apache-2.0 | active |
| [FRIDA (Russian/English)](#frida-russianenglish) | neural-model | 1.7 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | maintained |
| [granite-embedding-311m-multilingual-r2](#granite-embedding-311m-multilingual-r2) | neural-model | 0.7 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [granite-embedding-97m-multilingual-r2](#granite-embedding-97m-multilingual-r2) | neural-model | 0.25 GB | ≤16 GB | cpu, nvidia, amd, apple, browser | Apache-2.0 | active |
| [granite-embedding-english-r2 / small-english-r2](#granite-embedding-english-r2--small-english-r2) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, amd, apple, browser | Apache-2.0 | active |
| [gte-base-en-v1.5](#gte-base-en-v15) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, amd, apple, browser | Apache-2.0 | maintained |
| [gte-multilingual-base / gte-modernbert-base](#gte-multilingual-base--gte-modernbert-base) | neural-model | 0.35 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | maintained |
| [Harrier-OSS-v1 (270M / 0.6B)](#harrier-oss-v1-270m--06b) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | active |
| [Harrier-OSS-v1 (27B)](#harrier-oss-v1-27b) | neural-model | 19.9 GB | 32 GB class | nvidia, amd, apple | MIT | active |
| [Infinity (embedding server)](#infinity-embedding-server) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [jina-embeddings-v5-text-nano / small](#jina-embeddings-v5-text-nano--small) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple | CC-BY-NC-4.0 (non-commercial; contact vendor for commercial use) | active |
| [KaLM-Embedding-V2.5 (multilingual mini instruct)](#kalm-embedding-v25-multilingual-mini-instruct) | neural-model | 2.4 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [LFM2.5-Embedding-350M](#lfm25-embedding-350m) | neural-model | 0.7 GB | ≤16 GB | cpu, nvidia, apple, phone, npu | LFM Open License v1.0 | active |
| [llama-embed-nemotron-8b](#llama-embed-nemotron-8b) | neural-model | 4.5 GB | ≤16 GB | nvidia, apple, cpu | Custom NVIDIA licence (listed as 'other' on the Hub; check terms before commercial use) | active |
| [mdbr-leaf-ir / mdbr-leaf-mt (LEAF)](#mdbr-leaf-ir--mdbr-leaf-mt-leaf) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, amd, apple, browser, phone | Apache-2.0 | active |
| [ModernBERT-embed-base](#modernbert-embed-base) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, amd, apple, browser | Apache-2.0 | maintained |
| [multilingual-e5 (small / base / large)](#multilingual-e5-small--base--large) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, amd, apple, browser, phone | MIT | maintained |
| [multilingual-e5-large-instruct](#multilingual-e5-large-instruct) | neural-model | 1.1 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | maintained |
| [mxbai-embed-large-v1](#mxbai-embed-large-v1) | neural-model | 0.7 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | maintained |
| [Nemotron-3-Embed-1B](#nemotron-3-embed-1b) | neural-model | 2.4 GB | ≤16 GB | nvidia, cpu | OpenMDW-1.1 (open model licence; commercial use allowed) | active |
| [nomic-embed-text-v1.5](#nomic-embed-text-v15) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, amd, apple, browser | Apache-2.0 | maintained |
| [nomic-embed-text-v2-moe](#nomic-embed-text-v2-moe) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | maintained |
| [Octen-Embedding-0.6B / 4B / 8B](#octen-embedding-06b--4b--8b) | neural-model | 1.2 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 | active |
| [pplx-embed-v1-0.6b](#pplx-embed-v1-06b) | neural-model | 1.2 GB | ≤16 GB | nvidia, cpu, apple | MIT | active |
| [Qwen3-Embedding-0.6B](#qwen3-embedding-06b) | neural-model | 1.2 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | Apache-2.0 | active |
| [Qwen3-Embedding-4B](#qwen3-embedding-4b) | neural-model | 2.6 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 | active |
| [Qwen3-Embedding-8B](#qwen3-embedding-8b) | neural-model | 4.7 GB | ≤16 GB | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Qwen3-VL-Embedding-8B (bf16)](#qwen3-vl-embedding-8b-bf16) | neural-model | 17 GB | 32 GB class | nvidia, apple, amd | Apache-2.0 | active |
| [sentence-transformers (library)](#sentence-transformers-library) | library | ? | ? | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Skill-Venus-Embedding-0.6B](#skill-venus-embedding-06b) | neural-model | 1.2 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 | active |
| [snowflake-arctic-embed-l-v2.0](#snowflake-arctic-embed-l-v20) | neural-model | 1.2 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | maintained |
| [snowflake-arctic-embed-xs / m-v2.0](#snowflake-arctic-embed-xs--m-v20) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, amd, apple, browser, phone | Apache-2.0 | maintained |
| [stella_en_400M_v5](#stella_en_400m_v5) | neural-model | 0.9 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | maintained |
| [Text Embeddings Inference (TEI)](#text-embeddings-inference-tei) | tool-app | ? | ? | cpu, nvidia, apple | Apache-2.0 | active |
| [Universal Sentence Encoder / TF-IDF + LSA (classic baselines)](#universal-sentence-encoder--tf-idf--lsa-classic-baselines) | classical-method | 50 MB | ≤16 GB | cpu, browser, phone, mcu | Apache-2.0 (scikit-learn, gensim) | maintained |
| [zembed-1](#zembed-1) | neural-model | 9.7 GB | ≤16 GB | nvidia, amd, apple | Apache-2.0 | active |
| [all-mpnet-base-v2](#all-mpnet-base-v2) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple, browser | Apache-2.0 | superseded |
| [EmbeddingGemma-300m (v1)](#embeddinggemma-300m-v1) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser, npu | Gemma terms of use (manual-approval gate on the Hub) | superseded |
| [gte-Qwen2-1.5B-instruct](#gte-qwen2-15b-instruct) | neural-model | 3.6 GB | ≤16 GB | nvidia, apple, cpu, amd | Apache-2.0 | superseded |
| [jina-embeddings-v3](#jina-embeddings-v3) | neural-model | 1.2 GB | ≤16 GB | cpu, nvidia, apple, amd | CC-BY-NC-4.0 (non-commercial) | superseded |

## Entries

### all-MiniLM-L6-v2

**neural-model** · by sentence-transformers (UKP Lab / Hugging Face) · 22.7M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser, mcu · licence: Apache-2.0 · released 2022-03 · maintained

- **What it does:** A tiny 384-dimension English sentence encoder, the default example model in most embedding tutorials and vector-database quickstarts.
- **Good at:** Fast on CPU, tiny download, runs in the browser and on phones, huge tooling support (ONNX, TEI, FastEmbed, transformers.js).
- **Weak at:** Short context (256 word-pieces), English-centric, clearly behind 2025-2026 models on hard retrieval and multilingual search.
- **What people say:** Still the single most downloaded embedding model on the Hub. A recent Hugging Face discussion on Qwen3-Embedding shows people measuring newer models against this kind of small baseline before deciding whether the upgrade is worth the memory.
- **Links:** [Hugging Face](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2)
- **Family** (as declared on Hugging Face): quantized from [nreimers/MiniLM-L6-H384-uncased](https://huggingface.co/nreimers/MiniLM-L6-H384-uncased); others here built on it: [Xenova all-MiniLM-L6-v2 (ONNX)](../ecosystems-hubs-catalogs/browser-runtimes-webllm-transformers-js-litert-lm.md#xenova-all-minilm-l6-v2-onnx)
- **Discussion:** [1](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B/discussions/63)
- **Popularity:** 5,856 Hugging Face likes · 156,551,592 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49886037) · [2](https://news.ycombinator.com/item?id=49833068)

### bge-base-en-v1.5 / bge-large-en-v1.5

**neural-model** · by BAAI · 109M / 335M params · needs about 0.25 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, browser · licence: MIT · released 2023-09 · maintained

- **What it does:** The base and large English siblings of bge-small: 768- and 1024-dimension retrieval embedders with a query instruction prefix.
- **Good at:** Solid English retrieval at base size with ONNX and TEI support; the reference model in countless RAG tutorials.
- **Weak at:** English only, 512 tokens, older than the 2025-2026 generation.
- **What people say:** Users find similarity scores cluster high, with unrelated words such as happy and stone both around 0.8. One heavy user found that after fine-tuning the embedder, stacking a reranker made results worse, and others ask whether the 512-token input limit applies.
- **Links:** [Hugging Face](https://huggingface.co/BAAI/bge-base-en-v1.5) · [Repo](https://github.com/FlagOpen/FlagEmbedding)
- **Discussion:** [1](https://github.com/FlagOpen/FlagEmbedding/issues/21) · [2](https://github.com/FlagOpen/FlagEmbedding/issues/296) · [3](https://github.com/FlagOpen/FlagEmbedding/issues/199)
- **Popularity:** 12,384 GitHub stars · 462 Hugging Face likes · 8,651,750 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/FlagOpen/FlagEmbedding/issues/58)

### BGE-M3

**neural-model** · by BAAI · 568M params · needs about 1.2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2024-01 · maintained

- **What it does:** One multilingual model (100+ languages, 8k tokens) that can emit dense vectors, sparse lexical weights and ColBERT-style multi-vectors from the same pass.
- **Good at:** Multilingual and cross-lingual retrieval, long documents, hybrid dense+sparse search from a single model; widely used as a first stage in pipelines.
- **Weak at:** Heavier than the small English models (XLM-R-large backbone) and slow on CPU for big corpora; a newer generation of 0.3-0.6B decoder-based models beats it on recent evaluations.
- **What people say:** A local reranking write-up used BGE-M3 vectors as the first stage in a pgvector pipeline and found the reranker could rescue a weak first stage but not fully replace a good one. It is also the model that most community distillations and GGUF conversions start from.
- **Links:** [Hugging Face](https://huggingface.co/BAAI/bge-m3) · [Repo](https://github.com/FlagOpen/FlagEmbedding)
- **Family** (as declared on Hugging Face): others here built on it: [Vietnamese_Embedding_v2](../retrieval-embeddings/language-specific-retrieval-models.md#vietnamese_embedding_v2), [Llama-Karmx-Indic-Embedding-bge-m3](../retrieval-embeddings/language-specific-retrieval-models.md#llama-karmx-indic-embedding-bge-m3), [KURE-v1](../retrieval-embeddings/language-specific-retrieval-models.md#kure-v1)
- **Discussion:** [1](https://jacar.es/en/local-reranking-llama-cpp-pgvector/)
- **Popularity:** 12,384 GitHub stars · 3,658 Hugging Face likes · 37,635,195 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “Multi-Functionality: It can simultaneously perform the three common retrieval functionalities of embedding model: dense retrieval, multi-vector retrieval, and sparse retrieval.” “Multi-Granularity: It is able to process inputs of different granularities, spanning from short sentences to long documents of up to 8192 tokens.” [source](https://huggingface.co/BAAI/bge-m3)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49740582) · [2](https://news.ycombinator.com/item?id=48875295) · [3](https://news.ycombinator.com/item?id=47078119) · [4](https://github.com/FlagOpen/FlagEmbedding/issues/296)

### BGE-Multilingual-Gemma2 (9.2B, bf16)

**neural-model** · by BAAI · 9.2B params · needs about 19 GB of memory (estimate) · runs on nvidia, apple, amd · licence: Gemma terms · released 2024-07 · maintained

- **What it does:** Gemma-2-9B-based multilingual dense text embedder.
- **Good at:** Multilingual and cross-lingual retrieval; fits a 24 GB GPU at bf16 (about 18.5 GB weights).
- **Weak at:** Heavy for an embedder; slow indexing; Gemma licence terms; older than Qwen3-Embedding. The hub copy is stored in fp32 (37 GB download).
- **What people say:** One thread reports NaN embeddings with the example code, and a commenter says setting float16 through model kwargs avoided the problem. Another reports that a custom inference endpoint did not recognize the gemma2 architecture, and a pull request adds a pinned transformers version. A Chinese-language thread reports an import error that is fixed by installing FlagEmbedding from git.
- **Links:** [Hugging Face](https://huggingface.co/BAAI/bge-multilingual-gemma2)
- **Discussion:** [1](https://huggingface.co/BAAI/bge-multilingual-gemma2/discussions/2) · [2](https://huggingface.co/BAAI/bge-multilingual-gemma2/discussions/9) · [3](https://huggingface.co/BAAI/bge-multilingual-gemma2/discussions/5) · [4](https://huggingface.co/BAAI/bge-multilingual-gemma2/discussions/12)
- **Popularity:** 204 Hugging Face likes · 63,189 recent downloads · licence on record: gemma

### bge-small-en-v1.5

**neural-model** · by BAAI · 33M params · needs about 0.15 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, browser, phone · licence: MIT · released 2023-09 · maintained

- **What it does:** A small English retrieval embedder (384 dimensions, 512 tokens) from the BGE family, with official ONNX and quantized community builds.
- **Good at:** Best-known small English retriever for CPU RAG; very good quality per megabyte; supports a query instruction prefix.
- **Weak at:** English only, short context, and the 2026 small models (Granite R2, Harrier-270M, EmbeddingGemma 2) have overtaken it on paper.
- **What people say:** Practitioners use bge-small-en-v1.5 as the local embedder behind hybrid BM25 search over personal notes and project docs, and for offline semantic search via ONNX. One developer moving a backend from Python to Go found the C and Python ML stack, reached through CGO, was the real pain point rather than the model.
- **Links:** [Hugging Face](https://huggingface.co/BAAI/bge-small-en-v1.5) · [Repo](https://github.com/FlagOpen/FlagEmbedding)
- **Family** (as declared on Hugging Face): others here built on it: [MCP ToolRank 33M](../how-people-use-them-app-level-categories/helper-model-slots-for-local-agents-vision-compression-web-extract-app.md#mcp-toolrank-33m), [SetFit-ABSA](../documents-text/aspect-based-sentiment-analysis.md#setfit-absa), [SetFit ABSA (aspect-based sentiment)](../documents-text/sentiment-and-emotion-classification.md#setfit-absa-aspect-based-sentiment)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48813994) · [2](https://news.ycombinator.com/item?id=47306582) · [3](https://news.ycombinator.com/item?id=46748307) · [4](https://news.ycombinator.com/item?id=43965384)
- **Popularity:** 12,384 GitHub stars · 575 Hugging Face likes · 41,698,530 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45160130) · [2](https://github.com/FlagOpen/FlagEmbedding/issues/21)

### EdgeCoder-31M / Multilingual-61M

**neural-model** · by Knowledgator · 31M / 61M (142M with full embedding table) params · needs about 70 MB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** Compact 8k-context encoder backbones trained with a replaced-token-detection recipe (ModernELECTRA); they are fine-tune bases for classification and embedding, not ready-made embedders. Despite the name they are general text encoders, not code-specific.
- **Good at:** Tiny, long-context starting point for training your own small embedder or classifier.
- **Weak at:** Not usable for search out of the box; needs fine-tuning.
- **What people say:** Users of the FlashDeBERTa library that accompanies these backbones hit an out-of-shared-memory error on an RTX 3090 and a PyPI release that breaks model loading on a transformers key check, and ask for a new release. These reports are about the library rather than the encoders themselves.
- **Links:** [Hugging Face](https://huggingface.co/knowledgator/EdgeCoder-31M) · [Repo](https://github.com/Knowledgator/FlashDeBERTa)
- **Discussion:** [1](https://github.com/Knowledgator/FlashDeBERTa/issues/3) · [2](https://github.com/Knowledgator/FlashDeBERTa/issues/5) · [3](https://github.com/Knowledgator/FlashDeBERTa/issues/7)
- **Popularity:** 100 GitHub stars · 31 Hugging Face likes · 1,153 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “EdgeCoder-31M is a compact English text encoder (31M parameters, 8 layers) with a context of up to 8192 tokens.” [source](https://huggingface.co/knowledgator/EdgeCoder-31M)

### EmbeddingGemma 2 (text-only 270M configuration)

**neural-model** · by Google DeepMind · 270M (text) within 740M total params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser, npu · licence: Apache-2.0 · released 2026-09 · active

- **What it does:** The text and code part of Google's Gemma-4-based embedder (768 dims, Matryoshka, 100+ languages); the vision and audio encoders are optional extras you load only if needed.
- **Good at:** Small multilingual text and code embedding with a permissive licence; official ONNX, GGUF (Unsloth) and LiteRT builds; designed for laptops and phones.
- **Weak at:** Very new, so tooling and fine-tuning recipes are still catching up; some practitioners want a direct comparison with Voyage and Qwen on text before switching.
- **What people say:** HN readers welcomed a modern small embedder under Apache 2.0 (previous EmbeddingGemma used Gemma terms) and one planned to adopt it in an agent harness after testing; another asked for comparisons against Qwen and Voyage on pure text.
- **Links:** [Hugging Face](https://huggingface.co/google/embeddinggemma-2) · [Paper](https://arxiv.org/abs/2610.37364) · [Home](https://blog.google/innovation-and-ai/technology/developers-tools/embeddinggemma-2/)
- **Family** (as declared on Hugging Face): others here built on it: [Smaug-AI-Image-Detector](../security-ops/image-and-video-deepfake-detection.md#smaug-ai-image-detector), [MediaPipe Universal Embedder and Semantic Retriever (EmbeddingGemma 2)](../ecosystems-hubs-catalogs/mediapipe-task-bundles.md#mediapipe-universal-embedder-and-semantic-retriever-embeddinggemma-2), [egemma-pii-secrets](../security-ops/secret-detection-in-code-and-logs.md#egemma-pii-secrets), [EmbeddingGemma Multimodal JEV (Indic)](../retrieval-embeddings/language-specific-retrieval-models.md#embeddinggemma-multimodal-jev-indic)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49980487)
- **Popularity:** 3,283 Hugging Face likes · 448,535 recent downloads · licence on record: apache-2.0

### EmbeddingNandi (150M / 450M)

**neural-model** · by FrontiersMind · 146M / 445M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** Long-context (16k and 32k) embedders for English, Indic and Southeast Asian languages built on the NandiBERT encoders.
- **Good at:** Indic and SEA-language retrieval that mainstream English-first models handle poorly.
- **Weak at:** Brand new (Nov 2026) with almost no outside testing.
- **Research note (no link, unverified):** Launch blog and cards only.
- **Links:** [Hugging Face](https://huggingface.co/FrontiersMind/EmbeddingNandi-150M)
- **Family** (as declared on Hugging Face): fine-tuned from [FrontiersMind/NandiBERT-150M](https://huggingface.co/FrontiersMind/NandiBERT-150M)
- **Popularity:** 14 Hugging Face likes · 277 recent downloads · licence on record: apache-2.0

### F2LLM-v2 (80M to 4B)

**neural-model** · by CodeFuse (Ant Group) · 80M / 330M / 0.6B / 1.7B / 4B (14B also exists) params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-03 · active

- **What it does:** A full size ladder of embedding models from 80M up, intended to let people choose the exact size they can afford.
- **Good at:** Fine-grained size choice, including a very small 80M member.
- **Weak at:** Less community discussion than Qwen3 or Harrier.
- **Research note (no link, unverified):** A community Model2Vec distillation of the 330M model already exists.
- **Links:** [Hugging Face](https://huggingface.co/codefuse-ai/F2LLM-v2-80M)
- **Family** (as declared on Hugging Face): fine-tuned from [codefuse-ai/F2LLM-v2-0.6B-Preview-Pruned-80M](https://huggingface.co/codefuse-ai/F2LLM-v2-0.6B-Preview-Pruned-80M)
- **Popularity:** 23 Hugging Face likes · 23,745 recent downloads · licence on record: apache-2.0

### FastEmbed

**library** · by Qdrant · memory need unknown · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2023 · active

- **What it does:** A light ONNX-based Python library (and a Rust port) that runs dense, sparse, late-interaction embedders and rerankers without PyTorch.
- **Good at:** Small install, quick CPU inference, bundled model catalogue.
- **Weak at:** Only supports models someone has exported and added to the catalogue.
- **Research note (no link, unverified):** Hub model cards for potion, answerai-colbert and Qwen3-Embedding have open pull requests adding FastEmbed usage snippets; the Rust port fastembed-rs appeared on HN.
- **Links:** [Repo](https://github.com/qdrant/fastembed)
- **Popularity:** 3,320 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “FastEmbed is a lightweight, fast, Python library built for embedding generation.” [source](https://github.com/qdrant/fastembed)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45391052) · [2](https://news.ycombinator.com/item?id=42612945) · [3](https://news.ycombinator.com/item?id=48756992)

### FRIDA (Russian/English)

**neural-model** · by ai-forever (Sber) · 823M params · needs about 1.7 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2024-12 · maintained

- **What it does:** A T5-based Russian and English embedder with prefixes for different tasks; the leading open Russian-first embedder among those that fit small hardware.
- **Good at:** Russian retrieval, clustering and paraphrase tasks; MIT licence.
- **Weak at:** Encoder-decoder T5 backbone makes it heavier than BERT-class peers; Russian/English only.
- **Research note (no link, unverified):** About 5.2M monthly downloads and several Russian RAG and benchmark spaces use it, which marks it as the community default for Russian.
- **Links:** [Hugging Face](https://huggingface.co/ai-forever/FRIDA) · [Paper](https://arxiv.org/abs/2408.12503)
- **Family** (as declared on Hugging Face): fine-tuned from [ai-forever/FRED-T5-1.7B](https://huggingface.co/ai-forever/FRED-T5-1.7B); others here built on it: [FRIDA-Decisions](../retrieval-embeddings/language-specific-retrieval-models.md#frida-decisions)
- **Popularity:** 161 Hugging Face likes · 705,973 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “FRIDA is a full-scale finetuned general text embedding model inspired by denoising architecture based on T5.” [source](https://huggingface.co/ai-forever/FRIDA)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Maximum input text length is limited to 512 tokens.” [source](https://huggingface.co/ai-forever/FRIDA)

### granite-embedding-311m-multilingual-r2

**neural-model** · by IBM Granite · 311M params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** A multilingual text embedding model from the IBM Granite line, in its second revision, published on Hugging Face under an Apache-2.0 licence. It is the larger of the two multilingual r2 text models.
- **Good at:** Covers a long list of languages in one compact model, as listed on its model card.
- **Weak at:** Text only, so it does not embed images or audio.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-embedding-311m-multilingual-r2)
- **Family** (as declared on Hugging Face): others here built on it: [granite-embedding-748m-vision-r2](../retrieval-embeddings/multimodal-embeddings-text-image-audio.md#granite-embedding-748m-vision-r2)

### granite-embedding-97m-multilingual-r2

**neural-model** · by IBM · 97M params · needs about 0.25 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, browser · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** A 97M multilingual embedder (384 dims, 32k context, 200+ languages with enhanced training for 52 languages and code) trained only on permissively licensed data; English small and 311M siblings exist.
- **Good at:** CPU-friendly multilingual retrieval with very long context and a clean data-licensing story.
- **Weak at:** Short of the quality of 0.6B decoder-based models; the model card was just updated, so ecosystem support is still settling.
- **Research note (no link, unverified):** Granite R2 English-small has 7.7M monthly downloads, indicating real adoption; the multilingual 97M card positions itself directly against multilingual-e5-small.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-embedding-97m-multilingual-r2)
- **Popularity:** 156 Hugging Face likes · 233,942 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The model uses a bi-encoder architecture to generate high-quality embeddings from text inputs such as queries, passages, code, and documents, enabling seamless comparison through cosine similarity.” [source](https://huggingface.co/ibm-granite/granite-embedding-97m-multilingual-r2)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Use granite-embedding-97m-multilingual-r2 for latency-sensitive production workloads, edge deployment, or when you need maximum encoding throughput with competitive multilingual quality.” “Intended Use: The model is designed to produce fixed-length vector representations for a given text, which can be used for text similarity, retrieval, and search applications across multiple languages.” [source](https://huggingface.co/ibm-granite/granite-embedding-97m-multilingual-r2)

### granite-embedding-english-r2 / small-english-r2

**neural-model** · by IBM · 149M / 47.7M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, browser · licence: Apache-2.0 · released 2025-08 · active

- **What it does:** ModernBERT-based English embedders with long context, trained on permissively licensed data; the 47.7M small variant is a very cheap CPU option.
- **Good at:** Tiny-to-base English retrieval with 8k context and a clean data-licensing story.
- **Weak at:** English only; less multilingual than the 97M r2 sibling.
- **Research note (no link, unverified):** The small English r2 is downloaded about 41M times a month, among the heaviest on the Hub, which suggests it is embedded in CI and default stacks.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-embedding-small-english-r2) · [Paper](https://arxiv.org/abs/2508.21085)
- **Popularity:** 92 Hugging Face likes · 7,835,087 recent downloads · licence on record: apache-2.0

### gte-base-en-v1.5

**neural-model** · by Alibaba-NLP (Tongyi) · 137M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, browser · licence: Apache-2.0 · released 2024-04 · maintained

- **What it does:** An English 8k-context embedder (768 dims) with a transformers.js/ONNX build; the long-context English sibling of gte-multilingual.
- **Good at:** Long English documents at base size; runs in the browser via transformers.js.
- **Weak at:** English only; needs trust_remote_code custom architecture.
- **Research note (no link, unverified):** About 21M downloads per month on the Hub and the card was still updated in Nov 2026, so it is actively used.
- **Links:** [Hugging Face](https://huggingface.co/Alibaba-NLP/gte-base-en-v1.5) · [Paper](https://arxiv.org/abs/2407.19669)
- **Popularity:** 71 Hugging Face likes · 599,207 recent downloads · licence on record: apache-2.0

### gte-multilingual-base / gte-modernbert-base

**neural-model** · by Alibaba-NLP (Tongyi) · 305M / 149M params · needs about 0.35 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2024-07 · maintained

- **What it does:** Two long-context (8k) base-size embedders: a multilingual one (75+ languages) and an English ModernBERT-based one with matching rerankers.
- **Good at:** Long inputs at base size; the multilingual version is widely used as a drop-in multilingual encoder (6M monthly downloads).
- **Weak at:** Custom code is required for the multilingual one; older than Qwen3-Embedding from the same lab.
- **Research note (no link, unverified):** Widely deployed but quiet; the ModernBERT variant is the backbone for several community rerankers and ColBERT builds.
- **Links:** [Hugging Face](https://huggingface.co/Alibaba-NLP/gte-multilingual-base)
- **Popularity:** 385 Hugging Face likes · 6,808,346 recent downloads · licence on record: apache-2.0

### Harrier-OSS-v1 (270M / 0.6B)

**neural-model** · by Microsoft · 268M / 596M params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2026-03 · active

- **What it does:** Open multilingual embedders (94 languages, long context) in three sizes; the small ones are built on Gemma 3 (270M) and Qwen3 (0.6B) backbones, and a 27B top model also exists.
- **Good at:** MIT-licensed, multilingual, long-context small models with sentence-transformers, TEI and ONNX support.
- **Weak at:** Young; few independent comparisons yet; the 27B variant is outside the 16 GB envelope.
- **What people say:** HN posters highlighted that the 0.6B and 270M models are the strongest in their size classes with long context; the 270M and 0.6B quickly reached ~2M monthly downloads each.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/harrier-oss-v1-0.6b) · [Home](https://blogs.bing.com/search/April-2026/Microsoft-Open-Sources-Industry-Leading-Embedding-Model)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47681078)
- **Popularity:** 343 Hugging Face likes · 149,822 recent downloads · licence on record: mit

### Harrier-OSS-v1 (27B)

**neural-model** · by Microsoft · 27B params · needs about 19.9 GB of memory (estimate) · runs on nvidia, amd, apple · licence: MIT · released 2026-03 · active

- **What it does:** The largest size in the Microsoft harrier-oss-v1 multilingual embedding family, a decoder-only model with last-token pooling and normalized output. Community GGUF builds exist, and a Q4_K_M build is about 16.6 GB on disk.
- **Good at:** Multilingual text embeddings across a wide language list on its model card, including retrieval and reranking-style tasks.
- **Weak at:** The full-precision weights are about 54 GB, so a quantized build is needed on a 24 to 32 GB machine.
- **What people say:** One thread reports that the 27B model fails to load in sentence-transformers v5, while the 0.6B and 270M models load. The reporter traces it to a tokenizer configuration difference that makes the Gemma3 processor load without the image settings it needs.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/harrier-oss-v1-27b)
- **Discussion:** [1](https://huggingface.co/microsoft/harrier-oss-v1-27b/discussions/3)

### Infinity (embedding server)

**tool-app** · by michaelfeil (community) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2023 · active

- **What it does:** An OpenAI-compatible REST server for text embeddings, rerankers, CLIP and CLAP with batching and several backends (torch, ONNX, optimum).
- **Good at:** One server for text, image and audio embeddings plus rerankers; often supports new architectures sooner than TEI.
- **Weak at:** Python stack; fewer production references than TEI.
- **Research note (no link, unverified):** Frequently suggested in model-card discussions as the alternative when TEI cannot load a new architecture.
- **Links:** [Repo](https://github.com/michaelfeil/infinity)
- **Popularity:** 2,997 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/michaelfeil/infinity/pull/353) · [2](https://github.com/michaelfeil/infinity/pull/364)

### jina-embeddings-v5-text-nano / small

**neural-model** · by Jina AI (Elastic) · 212M / 596M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: CC-BY-NC-4.0 (non-commercial; contact vendor for commercial use) · released 2026-02 · active

- **What it does:** Multilingual embedders (EuroBERT-210m and Qwen3-0.6B backbones) with per-task adapters for retrieval, classification, clustering and text matching, plus pre-merged task variants and GGUF builds.
- **Good at:** Task-specific adapters, multilingual, long context, shares an embedding space with the omni versions.
- **Weak at:** Non-commercial licence blocks most product use; custom code required.
- **Research note (no link, unverified):** Downloaded in the millions; the licence is the recurring caveat on the model card.
- **Links:** [Hugging Face](https://huggingface.co/jinaai/jina-embeddings-v5-text-small) · [Paper](https://arxiv.org/abs/2602.15547)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3-0.6B-Base](https://huggingface.co/Qwen/Qwen3-0.6B-Base)
- **Popularity:** 209 Hugging Face likes · 67,133 recent downloads · licence on record: cc-by-nc-4.0

### KaLM-Embedding-V2.5 (multilingual mini instruct)

**neural-model** · by KaLM-Embedding project · 0.5B params · needs about 2.4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-09 · active

- **What it does:** A compact English and Chinese embedding model based on Qwen2.5-0.5B, published with an arXiv technical report and used through the sentence-transformers interface.
- **Good at:** A small footprint for English and Chinese retrieval and similarity tasks.
- **Weak at:** Covers English and Chinese only, so other languages need a broader multilingual model.
- **What people say:** One thread asks how this release relates to the earlier v2 model, and the maintainers reply that v2.5 was obtained by further training on top of v2.
- **Links:** [Hugging Face](https://huggingface.co/KaLM-Embedding/KaLM-embedding-multilingual-mini-instruct-v2.5) · [Paper](https://arxiv.org/abs/2506.20923)
- **Discussion:** [1](https://huggingface.co/KaLM-Embedding/KaLM-embedding-multilingual-mini-instruct-v2.5/discussions/2)

### LFM2.5-Embedding-350M

**neural-model** · by Liquid AI · 354M params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, npu · licence: LFM Open License v1.0 · released 2026-06 · active

- **What it does:** A bidirectional dense embedder from the LFM2.5 edge family covering 11 languages, released with a matching ColBERT model and GGUF builds.
- **Good at:** Fast multilingual embeddings with short-convolution architecture on edge hardware; drop-in for existing RAG.
- **Weak at:** Custom licence rather than OSI-approved; only 11 languages.
- **What people say:** Users on the ColBERT sibling ask about untrained languages (Russian); Liquid says the backbone generalizes and fine-tuning with PyLate is quick.
- **Links:** [Hugging Face](https://huggingface.co/LiquidAI/LFM2.5-Embedding-350M) · [Home](https://www.liquid.ai/blog/lfm2-5-retrievers)
- **Family** (as declared on Hugging Face): fine-tuned from [LiquidAI/LFM2.5-350M-Base](https://huggingface.co/LiquidAI/LFM2.5-350M-Base)
- **Discussion:** [1](https://huggingface.co/LiquidAI/LFM2.5-ColBERT-350M/discussions/2)
- **Popularity:** 167 Hugging Face likes · 23,473 recent downloads · licence on record: other
- **When to use it, from the project's page** (picked by a model, not rewritten): “E-commerce: find products across many languages with semantic search at scale.” [source](https://huggingface.co/LiquidAI/LFM2.5-Embedding-350M)

### llama-embed-nemotron-8b

**neural-model** · by NVIDIA · 7.5B params · needs about 4.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Custom NVIDIA licence (listed as 'other' on the Hub; check terms before commercial use) · released 2025-11 · active

- **What it does:** An 8B multilingual embedder from a bidirectional Llama backbone; fits 16 GB only when quantized or in a tight bf16 setup.
- **Good at:** Broad multilingual retrieval from a large open training dataset that NVIDIA also published.
- **Weak at:** Licence is not OSI-approved; needs custom code; heavy for CPU.
- **What people say:** One commenter floats it as a local alternative that might beat a small hosted model for ticket retrieval, using its large context to fit a whole ticket. This is untested speculation rather than a report of results.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/llama-embed-nemotron-8b) · [Paper](https://arxiv.org/abs/2511.07025)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47943726)
- **Popularity:** 171 Hugging Face likes · 13,560 recent downloads · licence on record: other
- **When to use it, from the project's page** (picked by a model, not rewritten): “This model has robust capabilities for multilingual and cross-lingual text retrieval.” “It is designed to serve as a foundational component in text-based Retrieval-Augmented Generation (RAG) systems.” [source](https://huggingface.co/nvidia/llama-embed-nemotron-8b)

### mdbr-leaf-ir / mdbr-leaf-mt (LEAF)

**neural-model** · by MongoDB Research · 22.6M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, browser, phone · licence: Apache-2.0 · released 2025-09 · active

- **What it does:** Tiny 22.6M-parameter English embedders distilled from a larger teacher with the LEAF method; -ir is tuned for retrieval, -mt for multi-task use, and both ship ONNX plus transformers.js builds.
- **Good at:** MiniLM-sized footprint with distillation-based quality gains; works asymmetrically (cheap query side); WebGPU demo exists.
- **Weak at:** English only; short context like MiniLM; little independent testing.
- **Research note (no link, unverified):** The -ir model reaches ~890k monthly downloads and has WebGPU browser demo spaces, so it has genuine small-device uptake.
- **Links:** [Hugging Face](https://huggingface.co/MongoDB/mdbr-leaf-ir) · [Paper](https://arxiv.org/abs/2509.12539)
- **Popularity:** 68 Hugging Face likes · 12,590 recent downloads · licence on record: apache-2.0

### ModernBERT-embed-base

**neural-model** · by Nomic AI · 149M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, browser · licence: Apache-2.0 · released 2025-01 · maintained

- **What it does:** A ModernBERT-base encoder fine-tuned on Nomic's contrastive data for English retrieval with Matryoshka output.
- **Good at:** Long context at base size with transformers.js and ONNX support.
- **Weak at:** English only; needs search_query/search_document prefixes.
- **Research note (no link, unverified):** About 3.9M monthly downloads; a common backbone for local RAG demos.
- **Links:** [Hugging Face](https://huggingface.co/nomic-ai/modernbert-embed-base)
- **Family** (as declared on Hugging Face): fine-tuned from [ModernBERT (base, large)](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#modernbert-base-large); others here built on it: [Free Law Project ModernBERT embeddings and caselaw tagger](../long-tail-domains/legal-text-models.md#free-law-project-modernbert-embeddings-and-caselaw-tagger)
- **Popularity:** 238 Hugging Face likes · 114,606 recent downloads · licence on record: apache-2.0

### multilingual-e5 (small / base / large)

**neural-model** · by Microsoft Research (intfloat) · 118M / 278M / 560M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, browser, phone · licence: MIT · released 2023-06 · maintained

- **What it does:** A multilingual retrieval embedding family that needs 'query:' / 'passage:' prefixes on inputs.
- **Good at:** Cheap multilingual baseline; the small variant runs well on CPU and in browsers.
- **Weak at:** 512-token limit, needs the prefixes to be applied correctly, and has been passed by Granite R2, Harrier and Qwen3.
- **Research note (no link, unverified):** Still very heavily downloaded (10M monthly for small, 7.8M for large). IBM's Granite R2 card explicitly names multilingual-e5-small as the model it is meant to replace at the same size.
- **Links:** [Hugging Face](https://huggingface.co/intfloat/multilingual-e5-small)
- **Family** (as declared on Hugging Face): others here built on it: [Shield Small (ZeroLeaks)](../agents-safety/prompt-injection-detection.md#shield-small-zeroleaks)
- **Popularity:** 432 Hugging Face likes · 10,161,640 recent downloads · licence on record: mit

### multilingual-e5-large-instruct

**neural-model** · by Microsoft Research (intfloat) · 560M params · needs about 1.1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2024-02 · maintained

- **What it does:** An instruction-aware multilingual e5 variant: you put a short task description in the query instead of fixed prefixes.
- **Good at:** One of the most-downloaded multilingual embedders (37M per month); good cross-lingual retrieval with a clean MIT licence.
- **Weak at:** Needs the instruction template formatted exactly; 512 tokens; XLM-R-large speed on CPU.
- **Research note (no link, unverified):** Its monthly download count (37M) is bigger than most 2026 releases combined, so it is the entrenched multilingual default in many stacks.
- **Links:** [Hugging Face](https://huggingface.co/intfloat/multilingual-e5-large-instruct) · [Paper](https://arxiv.org/abs/2402.05672)
- **Popularity:** 647 Hugging Face likes · 1,940,118 recent downloads · licence on record: mit

### mxbai-embed-large-v1

**neural-model** · by Mixedbread · 335M params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2024-03 · maintained

- **What it does:** English 1024-dimension embedder with 2D-Matryoshka sibling; an xsmall (24M) version exists for edge use.
- **Good at:** Strong English retrieval at BERT-large size, truncatable vectors, available as GGUF for llama.cpp / Ollama.
- **Weak at:** English only, 512 tokens; Mixedbread's own newer work has moved to ColBERT and rerankers.
- **Research note (no link, unverified):** Used as the teacher for community static-model distillations (NIFE) and in many Ollama-based local RAG guides.
- **Links:** [Hugging Face](https://huggingface.co/mixedbread-ai/mxbai-embed-large-v1)
- **Popularity:** 834 Hugging Face likes · 1,879,667 recent downloads · licence on record: apache-2.0

### Nemotron-3-Embed-1B

**neural-model** · by NVIDIA · 1.14B params · needs about 2.4 GB of memory (estimate) · runs on nvidia, cpu · licence: OpenMDW-1.1 (open model licence; commercial use allowed) · released 2026-07 · active

- **What it does:** A multilingual text embedder (34 evaluated languages) tuned for agentic RAG, in BF16 and NVFP4, with 1B and 8B sizes.
- **Good at:** Multilingual and cross-lingual retrieval; NVFP4 build for Blackwell GPUs; NVIDIA NIM and vLLM serving.
- **Weak at:** Built on a Ministral architecture that Hugging Face TEI does not yet load; best served with vLLM or NVIDIA's container.
- **What people say:** A Hub discussion confirms TEI 1.9 fails to load the ministral3 architecture, with vLLM and NIM as the working paths; another user asked for an FP8 quant.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/Nemotron-3-Embed-1B-BF16) · [Home](https://huggingface.co/blog/nvidia/nemotron-3-embed-wins-rteb)
- **Family** (as declared on Hugging Face): fine-tuned from [Ministral 3 (3B, 8B, 14B)](../documents-text/summarization.md#ministral-3-3b-8b-14b); others here built on it: [KURE-v3](../retrieval-embeddings/language-specific-retrieval-models.md#kure-v3)
- **Discussion:** [1](https://huggingface.co/nvidia/Nemotron-3-Embed-1B-BF16/discussions/6)
- **Popularity:** 170 Hugging Face likes · 191,060 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “The Nemotron-3-Embed-1B-BF16 model is a transformer-based text embedding model trained with bidirectional attention masking, where the final embedding vector is obtained by applying average pooling to the transformer’s token-level representations.” [source](https://huggingface.co/nvidia/Nemotron-3-Embed-1B-BF16)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Nemotron-3-Embed-1B-BF16 is a versatile text embedding model trained by NVIDIA and optimized for retrieval and semantic similarity tasks.” “It provides strong multilingual and cross-lingual retrieval capabilities and is designed to serve as a foundational component in text-based Retrieval-Augmented Generation (RAG) systems.” “Nemotron-3-Embed-1B-BF16 is most suitable for users who want to build a multilingual question-and-answer application over a large text corpus, leveraging the latest dense retrieval technologies.” [source](https://huggingface.co/nvidia/Nemotron-3-Embed-1B-BF16)

### nomic-embed-text-v1.5

**neural-model** · by Nomic AI · 137M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, browser · licence: Apache-2.0 · released 2024-02 · maintained

- **What it does:** An English long-context (8k) embedder with Matryoshka dimensions (768 down to 64) and official GGUF builds, with open training data and code.
- **Good at:** Long English documents on modest hardware, flexible vector sizes, fully open recipe, easy llama.cpp / Ollama use.
- **Weak at:** English only; needs task prefixes (search_query / search_document); beaten by 2025-2026 models on hard retrieval.
- **What people say:** Commenters prefer it over all-MiniLM-L6-v2 for new embedding work because it is newer and has a much longer context, which allows bigger chunks. Users run it locally, including in LM Studio, and use it with pgvector for search.
- **Links:** [Hugging Face](https://huggingface.co/nomic-ai/nomic-embed-text-v1.5) · [Repo](https://github.com/nomic-ai/contrastors)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46081800) · [2](https://news.ycombinator.com/item?id=40515454) · [3](https://news.ycombinator.com/item?id=42182257) · [4](https://news.ycombinator.com/item?id=48841008)
- **Popularity:** 807 GitHub stars · 912 Hugging Face likes · 10,468,203 recent downloads · licence on record: apache-2.0

### nomic-embed-text-v2-moe

**neural-model** · by Nomic AI · 475M (MoE, ~305M active) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-02 · maintained

- **What it does:** A multilingual mixture-of-experts embedding model with Matryoshka output and an official GGUF release.
- **Good at:** Multilingual retrieval with open training data; MoE keeps compute per token lower than the parameter count suggests.
- **Weak at:** 512-token context, larger download than the small models, and the MoE routing is less supported by some inference servers.
- **Research note (no link, unverified):** Has an official GGUF repo and a distilled community variant, which suggests local-runner demand.
- **Links:** [Hugging Face](https://huggingface.co/nomic-ai/nomic-embed-text-v2-moe)
- **Family** (as declared on Hugging Face): fine-tuned from [nomic-ai/nomic-embed-text-v2-moe-unsupervised](https://huggingface.co/nomic-ai/nomic-embed-text-v2-moe-unsupervised)
- **Popularity:** 505 Hugging Face likes · 529,175 recent downloads · licence on record: apache-2.0

### Octen-Embedding-0.6B / 4B / 8B

**neural-model** · by Octen · 0.6B / 4B / 8B params · needs about 1.2 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** Qwen3-based embedders fine-tuned for web and search-agent retrieval, from the same company that publishes small web-grounded reasoning models.
- **Good at:** Search-style queries; the 4B has 226k downloads, suggesting production use.
- **Weak at:** Little public documentation outside the cards; 8B only fits 16 GB when quantized.
- **Research note (no link, unverified):** Octen-Embedding-8B has 161 likes and a community static-distillation series (octen-8b-static) exists.
- **Links:** [Hugging Face](https://huggingface.co/Octen/Octen-Embedding-0.6B)
- **Family** (as declared on Hugging Face): fine-tuned from [Embedding model plus logistic regression (linear probe)](../documents-text/zero-shot-and-few-shot-text-classification.md#embedding-model-plus-logistic-regression-linear-probe)
- **Popularity:** 55 Hugging Face likes · 11,978 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Octen-Embedding-0.6B is a text embedding model developed by Octen for semantic search and retrieval tasks.” [source](https://huggingface.co/Octen/Octen-Embedding-0.6B)

### pplx-embed-v1-0.6b

**neural-model** · by Perplexity · 596M params · needs about 1.2 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: MIT · released 2026-01 · active

- **What it does:** A Qwen3-based 0.6B embedder (also 4B, plus 'context' variants for chunk-in-document embedding) open-sourced by a search company.
- **Good at:** MIT-licensed, web-search-tuned embedding with a contextual-chunk variant and an int8 ONNX community build.
- **Weak at:** Little independent testing; the larger context-9B is outside the envelope.
- **Research note (no link, unverified):** Moderate adoption (43k downloads, 241 likes).
- **Links:** [Hugging Face](https://huggingface.co/perplexity-ai/pplx-embed-v1-0.6b)
- **Popularity:** 241 Hugging Face likes · 40,788 recent downloads · licence on record: mit

### Qwen3-Embedding-0.6B

**neural-model** · by Alibaba Qwen · 0.6B params · needs about 1.2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: Apache-2.0 · released 2025-06 · active

- **What it does:** A decoder-LLM-based embedder (1024 dims, 32k context, 100+ languages, instruction-aware, Matryoshka) with official GGUF and a 4B / 8B sibling.
- **Good at:** The current default 'small but good' multilingual embedder for local RAG; instruction-aware queries; runs natively in Ollama and llama.cpp.
- **Weak at:** Needs the right query instruction and end-of-text handling to perform; embeddings differ across vLLM versions and GPUs; static (Model2Vec) distillations of it have been disappointing.
- **What people say:** On its model page, users report vector drift across vLLM releases and GPU models (the reply: freeze model revision, dtype, instructions and serving stack), and one builder asked which embedder to pick on a 16 GB M4 Mac. A Model2Vec issue says distilling it into a static model gave disappointing quality.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B) · [Paper](https://arxiv.org/abs/2506.05176) · [Home](https://qwenlm.github.io/blog/qwen3-embedding/)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3-0.6B-Base](https://huggingface.co/Qwen/Qwen3-0.6B-Base); others here built on it: [Octen-Embedding-0.6B / 4B / 8B](../retrieval-embeddings/text-embeddings.md#octen-embedding-06b--4b--8b), [Skill-Venus-Embedding-0.6B](../retrieval-embeddings/text-embeddings.md#skill-venus-embedding-06b)
- **Discussion:** [1](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B/discussions/60) · [2](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B/discussions/63) · [3](https://github.com/MinishLab/model2vec/issues/261)
- **Popularity:** 1,304 Hugging Face likes · 5,503,110 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47619455) · [2](https://news.ycombinator.com/item?id=47585050)

### Qwen3-Embedding-4B

**neural-model** · by Alibaba Qwen · 4.0B params · needs about 2.6 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 · released 2025-06 · active

- **What it does:** The mid-size Qwen3 embedder (2560 dims, 32k context); about 8 GB in bf16 and roughly 2.5-3 GB as a 4-bit GGUF.
- **Good at:** Higher accuracy than 0.6B when you have a 6-8 GB GPU or a Mac; same instruction interface.
- **Weak at:** Several times slower and larger per document; the 8B sibling needs quantization to fit 16 GB comfortably.
- **What people say:** Users pair it with pgvector or LanceDB for local RAG, often through Ollama. One commenter called the 4B nearly as good as the 8B, so a sensible default unless the largest size is needed.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-Embedding-4B) · [Paper](https://arxiv.org/abs/2506.05176)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3-4B-Base](https://huggingface.co/Qwen/Qwen3-4B-Base)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48841008) · [2](https://news.ycombinator.com/item?id=46629103) · [3](https://news.ycombinator.com/item?id=44753164)
- **Popularity:** 347 Hugging Face likes · 1,536,312 recent downloads · licence on record: apache-2.0

### Qwen3-Embedding-8B

**neural-model** · by Alibaba Qwen · 7.6B params · needs about 4.7 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-06 · active

- **What it does:** The largest Qwen3 embedder (4096 dims, 32k context); about 15 GB at bf16, so quantization (roughly 4-5 GB at Q4) is what makes it practical in 16 GB.
- **Good at:** Highest-accuracy member of the Qwen3 embedding line that still fits a single consumer card when quantized.
- **Weak at:** Slow and memory hungry relative to 0.6B; bf16 leaves no headroom in 16 GB.
- **What people say:** Commenters call it surprisingly strong for its class, and one found it picked the expected words in a king-minus-man-plus-woman test. One ran it on a 16 GB MacBook Air, where it fits but inference is slower than on a larger Mac, and others see it as a candidate for semantic embedding at scale.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-Embedding-8B) · [Paper](https://arxiv.org/abs/2506.05176)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3-8B-Base](https://huggingface.co/Qwen/Qwen3-8B-Base); others here built on it: [Euler-Legal-Embedding-V1](../mid-size-single-job-llms/legal-llms.md#euler-legal-embedding-v1)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46691422) · [2](https://news.ycombinator.com/item?id=45779635) · [3](https://news.ycombinator.com/item?id=44753164) · [4](https://news.ycombinator.com/item?id=44986144)
- **Popularity:** 862 Hugging Face likes · 2,075,437 recent downloads · licence on record: apache-2.0

### Qwen3-VL-Embedding-8B (bf16)

**neural-model** · by Qwen · 8.1B params · needs about 17 GB of memory (estimate) · runs on nvidia, apple, amd · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** Vision-language embedding model that maps text, images and screenshots into one vector space.
- **Good at:** Multimodal and visual-document retrieval from a single model; about 16.3 GB of bf16 weights.
- **Weak at:** Weights alone exceed 16 GB at bf16; quantised GGUF support for the multimodal path is less mature than for text-only embedders.
- **What people say:** Users ask in Chinese whether the model accepts multiple images per input, and replies say it does. A follow-up asks about a maximum number of images, which the thread does not answer.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-VL-Embedding-8B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-VL 2B / 4B / 8B](../vision/small-vision-language-models-image-chat.md#qwen3-vl-2b--4b--8b)
- **Discussion:** [1](https://huggingface.co/Qwen/Qwen3-VL-Embedding-8B/discussions/7)
- **Popularity:** 501 Hugging Face likes · 196,993 recent downloads · licence on record: apache-2.0

### sentence-transformers (library)

**library** · by Hugging Face (UKP Lab) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2019 · active

- **What it does:** The standard Python library to load, run and fine-tune embedding, reranker (CrossEncoder) and now multi-vector models; 6.x adds a MultiVectorEncoder for ColBERT-style models.
- **Good at:** One API for almost every model in this family, Matryoshka and quantization helpers, training loop.
- **Weak at:** Python-only; heavy dependency chain compared to FastEmbed or Rust crates.
- **Research note (no link, unverified):** Project joined Hugging Face in 2025 (HN thread); most Hub embedders now ship a 'Sentence Transformers usage' pull request.
- **Links:** [Repo](https://github.com/huggingface/sentence-transformers) · [Home](https://www.sbert.net)
- **Popularity:** 19,334 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50365372) · [2](https://github.com/huggingface/sentence-transformers/issues/75) · [3](https://github.com/huggingface/sentence-transformers/pull/2449)

### Skill-Venus-Embedding-0.6B

**neural-model** · by inclusionAI (Ant Group) · 596M params · needs about 1.2 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** An embedder fine-tuned to let agents search large libraries of agent skills (tool and skill descriptions) by intent.
- **Good at:** Agent skill and tool retrieval, with released training data.
- **Weak at:** Narrow domain; not a general-purpose embedder.
- **Research note (no link, unverified):** Brand new.
- **Links:** [Hugging Face](https://huggingface.co/inclusionAI/Skill-Venus-Embedding-0.6B) · [Repo](https://github.com/inclusionAI/Skill-Venus) · [Paper](https://arxiv.org/abs/2611.38132)
- **Family** (as declared on Hugging Face): fine-tuned from [Embedding model plus logistic regression (linear probe)](../documents-text/zero-shot-and-few-shot-text-classification.md#embedding-model-plus-logistic-regression-linear-probe)
- **Popularity:** 18 GitHub stars · 16 Hugging Face likes · 1,885 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Skill-Venus-Embedding-0.6B is a dense retrieval model fine-tuned from Qwen3-Embedding-0.6B to retrieve relevant skills for both agents' search queries during task execution and complete task requests.” [source](https://huggingface.co/inclusionAI/Skill-Venus-Embedding-0.6B)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Skill-Venus focuses on agent-oriented skill search: helping agents find and use skills that meet their needs as a task unfolds.” [source](https://huggingface.co/inclusionAI/Skill-Venus-Embedding-0.6B)

### snowflake-arctic-embed-l-v2.0

**neural-model** · by Snowflake · 568M params · needs about 1.2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2024-11 · maintained

- **What it does:** Multilingual retrieval embedder with Matryoshka output; the Arctic-embed family also has xs, s, m and long-context variants down to ~23M parameters.
- **Good at:** Compression-friendly vectors (small dimensions and quantization hold up well) and a full size ladder from tiny to large.
- **Weak at:** Needs a query prefix; larger variants are heavier than newer 0.6B decoder models offering similar quality.
- **Research note (no link, unverified):** Hub downloads are high (6.8M monthly for the multilingual large). An HN interview thread with the authors exists but was not read.
- **Links:** [Hugging Face](https://huggingface.co/Snowflake/snowflake-arctic-embed-l-v2.0)
- **Popularity:** 256 Hugging Face likes · 6,982,741 recent downloads · licence on record: apache-2.0

### snowflake-arctic-embed-xs / m-v2.0

**neural-model** · by Snowflake · 22.6M / 305M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, browser, phone · licence: Apache-2.0 · released 2024-07 · maintained

- **What it does:** The small and mid rungs of the Arctic-embed ladder: xs is a 22.6M English model, m-v2.0 a 305M multilingual Matryoshka model with an ONNX/transformers.js build.
- **Good at:** xs is a MiniLM-class model that is very popular for CPU; m-v2.0 is a light multilingual option.
- **Weak at:** Need a query prefix; m-v2.0 needs custom code; English-only xs.
- **Research note (no link, unverified):** arctic-embed-xs is downloaded about 10.7M times monthly and m-v2.0 3.2M, so the small rungs see far more real use than the large model.
- **Links:** [Hugging Face](https://huggingface.co/Snowflake/snowflake-arctic-embed-m-v2.0) · [Paper](https://arxiv.org/abs/2412.04506)
- **Popularity:** 112 Hugging Face likes · 44,170 recent downloads · licence on record: apache-2.0

### stella_en_400M_v5

**neural-model** · by NovaSearch · 435M params · needs about 0.9 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2024-12 · maintained

- **What it does:** An English embedder with Matryoshka output (dims from 512 to 8192) that was widely used as a permissively licensed mid-size option.
- **Good at:** MIT licence, flexible vector sizes, strong English retrieval at ~0.4B.
- **Weak at:** Custom code required; English only; 2026 models have passed it.
- **Research note (no link, unverified):** Downloaded about 19.5M times per month, so it is a quiet production staple despite little forum chatter.
- **Links:** [Hugging Face](https://huggingface.co/NovaSearch/stella_en_400M_v5) · [Paper](https://arxiv.org/abs/2412.19048)
- **Popularity:** 237 Hugging Face likes · 69,580 recent downloads · licence on record: mit

### Text Embeddings Inference (TEI)

**tool-app** · by Hugging Face · memory need unknown · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2023 · active

- **What it does:** A Rust server that exposes embedding and reranker models over HTTP with batching, with CPU and GPU images.
- **Good at:** Production-style self-hosting for BERT/XLM-R/Qwen3-class models; used for hs-rerank-1 and many others.
- **Weak at:** Lags behind new architectures (e.g. Nemotron's ministral3 fails to load).
- **What people say:** Users routinely ask in model discussions whether a new embedder works with TEI, which shows it is the default serving target.
- **Links:** [Repo](https://github.com/huggingface/text-embeddings-inference)
- **Discussion:** [1](https://huggingface.co/nvidia/Nemotron-3-Embed-1B-BF16/discussions/6)
- **Popularity:** 5,150 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44994043) · [2](https://news.ycombinator.com/item?id=41765403)

### Universal Sentence Encoder / TF-IDF + LSA (classic baselines)

**classical-method** · by Google / community · needs about 50 MB of memory (estimate) · runs on cpu, browser, phone, mcu · licence: Apache-2.0 (scikit-learn, gensim) · released 2018 · maintained

- **What it does:** Non-neural-transformer baselines: TF-IDF plus truncated SVD (LSA) in scikit-learn, and Google's small Universal Sentence Encoder in TF-Lite form.
- **Good at:** Zero-dependency semantic matching, tiny RAM, deterministic, easy to audit; good enough for keyword-rich domains.
- **Weak at:** No deep paraphrase understanding; weak across languages and for short queries.
- **Research note (no link, unverified):** General practitioner advice repeated across retrieval write-ups is to try BM25 or TF-IDF first because chunking and keyword matching often matter more than the embedder (this is a recurring theme in the sources read for the first pass, not a single thread).
- **Links:** [Repo](https://scikit-learn.org/stable/modules/decomposition.html)

### zembed-1

**neural-model** · by ZeroEntropy · 4B params · needs about 9.7 GB of memory (estimate) · runs on nvidia, amd, apple · licence: Apache-2.0 · released 2026-03 · active

- **What it does:** A 4B multilingual embedding model built on a Qwen3-4B base and distilled from the maker's reranker zerank-2. Its model card describes output at several vector sizes and quantization down to binary vectors.
- **Good at:** Multilingual retrieval with flexible output dimensions and compressed vectors, as described on its model card.
- **Weak at:** Its model card reports the maker's own evaluations, and the technical report is listed there as coming soon, so the claims are not checked independently in this entry.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/zeroentropy/zembed-1-embedding)

### all-mpnet-base-v2

**neural-model** · by sentence-transformers · 110M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, browser · licence: Apache-2.0 · released 2022-03 · superseded

- **What it does:** The larger, higher-quality sibling of MiniLM in the same family: 768-dimension English sentence embeddings.
- **Good at:** Solid general English similarity and clustering, extremely well supported.
- **Weak at:** Old; 384-token limit, no multilingual support, superseded by BGE, GTE, Nomic and Qwen3-class models for retrieval.
- **Research note (no link, unverified):** Seen on the Hub download charts as a high-volume legacy choice (17M+ monthly downloads).
- **Links:** [Hugging Face](https://huggingface.co/sentence-transformers/all-mpnet-base-v2)
- **Popularity:** 1,322 Hugging Face likes · 17,654,256 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “This is a sentence-transformers model: It maps sentences & paragraphs to a 768 dimensional dense vector space and can be used for tasks like clustering or semantic search.” [source](https://huggingface.co/sentence-transformers/all-mpnet-base-v2)
- **When to use it, from the project's page** (picked by a model, not rewritten): “This is a sentence-transformers model: It maps sentences & paragraphs to a 768 dimensional dense vector space and can be used for tasks like clustering or semantic search.” “Our model is intented to be used as a sentence and short paragraph encoder.” [source](https://huggingface.co/sentence-transformers/all-mpnet-base-v2)

### EmbeddingGemma-300m (v1)

**neural-model** · by Google DeepMind · 303M params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser, npu · licence: Gemma terms of use (manual-approval gate on the Hub) · released 2025-07 · superseded

- **What it does:** The first on-device Gemma embedder (768 dims, 2k context, Matryoshka), with quantized LiteRT and ONNX builds.
- **Good at:** Well-tested small multilingual embedder with broad runtime support (llama.cpp, MLX, transformers.js, LiteRT).
- **Weak at:** Gemma licence terms and a manual access gate; superseded by EmbeddingGemma 2 which is Apache-2.0.
- **What people say:** Still ~860k monthly downloads. The Apache-2.0 relicensing in v2 was highlighted by HN commenters as the reason to move.
- **Links:** [Hugging Face](https://huggingface.co/google/embeddinggemma-300m)
- **Family** (as declared on Hugging Face): others here built on it: [Sony Interactive grooming-risk-classifier](../agents-safety/child-safety-grooming-and-personal-information-detection-roblox-pii-cl.md#sony-interactive-grooming-risk-classifier)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49980487)
- **Popularity:** 2,110 Hugging Face likes · 854,433 recent downloads · licence on record: gemma

### gte-Qwen2-1.5B-instruct

**neural-model** · by Alibaba-NLP (Tongyi) · 1.78B params · needs about 3.6 GB of memory (estimate) · runs on nvidia, apple, cpu, amd · licence: Apache-2.0 · released 2024-06 · superseded

- **What it does:** A Qwen2-based instruction-aware embedder (1536 dims, long context) that preceded Qwen3-Embedding.
- **Good at:** Earlier proof that small decoder LLMs make strong embedders; Apache-2.0.
- **Weak at:** Custom code; replaced by Qwen3-Embedding at similar size.
- **Research note (no link, unverified):** Still about 8M monthly downloads, mostly legacy pipelines.
- **Links:** [Hugging Face](https://huggingface.co/Alibaba-NLP/gte-Qwen2-1.5B-instruct) · [Paper](https://arxiv.org/abs/2308.03281)
- **Popularity:** 240 Hugging Face likes · 80,762 recent downloads · licence on record: apache-2.0

### jina-embeddings-v3

**neural-model** · by Jina AI · 572M params · needs about 1.2 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: CC-BY-NC-4.0 (non-commercial) · released 2024-09 · superseded

- **What it does:** A 570M multilingual model with task LoRA adapters (retrieval, classification, separation, matching) and Matryoshka output.
- **Good at:** Task adapters in one model; 89 languages; 8k context.
- **Weak at:** Non-commercial licence; custom code; replaced by v5.
- **Research note (no link, unverified):** Still about 84M monthly downloads (1,100+ likes), far above v5, so a lot of existing indexes were built with it and users face a licence-driven migration.
- **Links:** [Hugging Face](https://huggingface.co/jinaai/jina-embeddings-v3) · [Paper](https://arxiv.org/abs/2409.10173)
- **Popularity:** 1,168 Hugging Face likes · 992,242 recent downloads · licence on record: cc-by-nc-4.0

## Where to watch

- MTEB / RTEB leaderboards and the MTEB Hub org
- huggingface.co/Qwen, google, microsoft, ibm-granite, nvidia, jinaai, LiquidAI, mixedbread-ai, nomic-ai, Snowflake
- r/LocalLLaMA and r/Rag for practitioner picks
- Tom Aarsen / sentence-transformers release notes
- Hacker News 'embedding' Show HN posts
