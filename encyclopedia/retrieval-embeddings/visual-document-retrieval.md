# Visual document retrieval

*Family: [Retrieval & embeddings](README.md) · 27 entries · maturity: moving-fast · researched 2026-12-10*

Find the right page of a PDF, slide deck or scan from a text question by embedding the page image directly, with no OCR step.

**Uses:** RAG over PDFs with charts, tables and slides; Searching scanned archives and invoices; Visual page search inside self-hosted knowledge bases

## State of play

The ColPali family (PaliGemma-3B, then ColQwen2 and ColQwen2.5) made late-interaction page-image retrieval practical in 2024; 2025-2026 brought smaller and newer backbones: ColSmol (256M/500M), ColModernVBERT (250M), ColQwen3/ColQwen3.5, Nemotron ColEmbed and Nemotron-3.5-Embed, IBM Granite vision embeddings, and Tencent EVIE with token compression. Two trends matter for 16 GB machines: tiny encoders (250M) that match older 3B models, and cheap serving tricks such as inference-free sparse (V-SPLADE) or distilling the query side into a 70M text-only encoder (NanoVDR). Licences are a minefield: several strong models are non-commercial (Nemotron ColEmbed, Jina v4 via the Qwen Research licence) or carry base-model terms (Gemma). The practical problem people hit is index size and scale: multi-vector stores are large, brute-force scoring does not scale past a few tens of thousands of pages, and ColPali code has version-sensitive setup. Recent HF uploads show the Qwen3.5 generation of ColQwen retrievers (Argus, athrael-soju's 4.5B, 0.8B/2B adapters, vLLM-ready builds) arriving alongside GGUF conversions of ColQwen2 and Ops-ColQwen3, so quantized local serving is becoming realistic.

## What's still missing

Few sub-1B models with clear commercial licences and strong multilingual support; no mature, scalable open multi-vector store recipe for 100k+ pages on a single 16 GB box.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Argus-ColQwen3.5 (2B / 4B / 9B)](#argus-colqwen35-2b--4b--9b) | neural-model | 5 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [ColFlor](#colflor) | neural-model | 0.4 GB | ≤16 GB | nvidia, apple, cpu | MIT | maintained |
| [ColModernVBERT](#colmodernvbert) | neural-model | 0.6 GB | ≤16 GB | nvidia, apple, cpu | MIT | active |
| [ColNomic Embed Multimodal (3B / 7B)](#colnomic-embed-multimodal-3b--7b) | neural-model | 3 GB | ≤16 GB | nvidia, apple | 7B Apache-2.0; 3B card shows no licence (Qwen2.5-VL-3B research terms likely) | maintained |
| [colpali-engine and Byaldi](#colpali-engine-and-byaldi) | library | ? | ? | nvidia, apple, cpu | MIT; Apache-2.0 | active |
| [ColQwen2 v1.0](#colqwen2-v10) | neural-model | 4.5 GB | ≤16 GB | nvidia, apple | Apache-2.0 | maintained |
| [ColQwen2.5 v0.2](#colqwen25-v02) | neural-model | 6.5 GB | ≤16 GB | nvidia, apple | MIT on the card (Qwen2.5-VL-3B base terms apply) | maintained |
| [ColQwen3.5 4.5B (v3/v4)](#colqwen35-45b-v3v4) | neural-model | 9 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [ColQwen3.5-0.8B / 2B Embedding (leo-vnuuet)](#colqwen35-08b--2b-embedding-leo-vnuuet) | neural-model | 2 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 | active |
| [ColSmol (256M and 500M)](#colsmol-256m-and-500m) | neural-model | 0.6 GB | ≤16 GB | nvidia, apple, cpu | MIT | maintained |
| [ColUltraVBERT](#colultravbert) | neural-model | 0.6 GB | ≤16 GB | nvidia, apple | MIT | active |
| [EVIE-4.5B / OmniEVIE-4B](#evie-45b--omnievie-4b) | neural-model | 9 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [Granite Vision 3.3 2B embedding and granite-embedding-748m-vision-r2](#granite-vision-33-2b-embedding-and-granite-embedding-748m-vision-r2) | neural-model | 1.5 GB | ≤16 GB | nvidia, apple | Apache-2.0 | active |
| [Jina Embeddings v4](#jina-embeddings-v4) | neural-model | 8 GB | ≤16 GB | nvidia, apple | Qwen Research License (non-commercial); the card says the correct licence is Qwen Research | maintained |
| [LCO-Embedding-Omni (3B / 7B, GGUF builds)](#lco-embedding-omni-3b--7b-gguf-builds) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [NanoVDR](#nanovdr) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Nemotron ColEmbed VL v2 (3B / 4B / 8B)](#nemotron-colembed-vl-v2-3b--4b--8b) | neural-model | 8 GB | ≤16 GB | nvidia | CC-BY-NC-4.0 on the 4B card (non-commercial) | active |
| [Nemotron-3.5-Embed (1B / 8B)](#nemotron-35-embed-1b--8b) | neural-model | 3 GB | ≤16 GB | nvidia, apple, cpu | OpenMDW-1.1 (open model licence; Ministral bases are Apache-2.0) | active |
| [NetraEmbed](#netraembed) | neural-model | 8.6 GB | ≤16 GB | nvidia, apple | Gemma terms | maintained |
| [Ops-ColQwen3-4B](#ops-colqwen3-4b) | neural-model | 5 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [Qwen3-VL-Embedding (2B / 8B)](#qwen3-vl-embedding-2b--8b) | neural-model | 3 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [Tomoro ColQwen3 Embed 4B](#tomoro-colqwen3-embed-4b) | neural-model | 3 GB | ≤16 GB | nvidia, apple | Apache-2.0 | active |
| [V-SPLADE (quality / efficient)](#v-splade-quality--efficient) | neural-model | 0.7 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [vdr-2b-multi-v1 and DSE-Qwen2-2B](#vdr-2b-multi-v1-and-dse-qwen2-2b) | neural-model | 3 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | maintained |
| [WeMM-Embedding (2B / 9B)](#wemm-embedding-2b--9b) | neural-model | 22.6 GB | 32 GB class | nvidia | Apache-2.0 | active |
| [ColPali v1.3](#colpali-v13) | neural-model | 6.5 GB | ≤16 GB | nvidia, apple, cpu | MIT on the card (base PaliGemma/Gemma terms also apply) | superseded |
| [VisRAG-Ret](#visrag-ret) | neural-model | 7 GB | ≤16 GB | nvidia | Apache-2.0 | superseded |

## Entries

### Argus-ColQwen3.5 (2B / 4B / 9B)

**neural-model** · by DataScience-UIBK (Univ. of Innsbruck) · ~2B / 4.7B / ~9B (mixture-of-experts) params · needs about 5 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2026-05 · active

- **What it does:** ColQwen3.5-based late-interaction page retriever with query-conditioned expert routing, released in several sizes with bf16 variants; needs custom code.
- **Good at:** Apache licence at sizes that fit 8-16 GB cards; ViDoRe-style training data (colpali train set plus multilingual vdr).
- **Weak at:** Needs trust_remote_code custom architecture; the 9B size needs quantization on a 16 GB card; small community so far.
- **Research note (no link, unverified):** Few discussions yet; downloads are in the low hundreds to a couple thousand per size, so it is early.
- **Links:** [Hugging Face](https://huggingface.co/DataScience-UIBK/Argus-Colqwen3.5-4b-v0) · [Paper](https://arxiv.org/abs/2606.04300)
- **Popularity:** 3 Hugging Face likes · 299 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “DataScience-UIBK/Argus-Colqwen3.5-4b-v0 is a 4-billion-parameter visual-document retriever built on Qwen3.5-VL-4B-Instruct.” [source](https://huggingface.co/DataScience-UIBK/Argus-Colqwen3.5-4b-v0)

### ColFlor

**neural-model** · by ahmed-masry (community) · 174M (Florence-2) params · needs about 0.4 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT · released 2024-10 · maintained

- **What it does:** ColPali recipe on Florence-2, one of the first sub-200M page retrievers.
- **Good at:** Very small.
- **Weak at:** Superseded by ColModernVBERT and ColSmol; custom code.
- **Research note (no link, unverified):** Still downloaded in large numbers; a demo Space exists.
- **Links:** [Hugging Face](https://huggingface.co/ahmed-masry/ColFlor)
- **Popularity:** 20 Hugging Face likes · 90 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42067071)

### ColModernVBERT

**neural-model** · by ModernVBERT · 250M params · needs about 0.6 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT · released 2025-09 · active

- **What it does:** A compact ModernBERT-plus-SigLIP vision encoder trained for late-interaction page retrieval; also exists as a bi-encoder (BiModernVBERT).
- **Good at:** Tiny and MIT; Qdrant ships an ONNX build; Core ML build exists.
- **Weak at:** English plus a handful of languages.
- **Research note (no link, unverified):** Referenced as the baseline that newer small models are compared against, including V-SPLADE.
- **Links:** [Hugging Face](https://huggingface.co/ModernVBERT/colmodernvbert) · [Paper](https://arxiv.org/abs/2510.01149)
- **Popularity:** 42 Hugging Face likes · 1,452 recent downloads · licence on record: mit
- **When to use it, from the project's page** (picked by a model, not rewritten): “This is the model card for ColModernVBERT, the late-interaction version of ModernVBERT that is fine-tuned for visual document retrieval tasks, our most performant model on this task.” [source](https://huggingface.co/ModernVBERT/colmodernvbert)

### ColNomic Embed Multimodal (3B / 7B)

**neural-model** · by Nomic AI · 3B / 7B (Qwen2.5-VL) params · needs about 3 GB of memory (estimate) · runs on nvidia, apple · licence: 7B Apache-2.0; 3B card shows no licence (Qwen2.5-VL-3B research terms likely) · released 2025-03 · maintained

- **What it does:** Multilingual (en, it, fr, de, es) late-interaction page retriever, with matching single-vector Nomic Embed Multimodal models.
- **Good at:** Commercially usable 7B; 4-bit MLX and GGUF builds exist.
- **Weak at:** 7B is heavy; 3B licence unclear.
- **Research note (no link, unverified):** Community GGUF and MLX 4-bit conversions suggest local users run it despite the size.
- **Links:** [Hugging Face](https://huggingface.co/nomic-ai/colnomic-embed-multimodal-7b)
- **Family** (as declared on Hugging Face): adapter on [Qwen2.5-VL 3B / 7B](../vision/small-vision-language-models-image-chat.md#qwen25-vl-3b--7b)
- **Popularity:** 110 Hugging Face likes · 2,891 recent downloads · licence on record: apache-2.0

### colpali-engine and Byaldi

**library** · by Illuin; AnswerDotAI · memory need unknown · runs on nvidia, apple, cpu · licence: MIT; Apache-2.0 · released 2024 · active

- **What it does:** colpali-engine trains and runs the Col* family; Byaldi is a thin wrapper to index and search pages in a few lines.
- **Good at:** Fast way to try page retrieval locally.
- **Weak at:** Byaldi has been quiet since early 2025; in-memory scoring does not scale to large corpora.
- **What people say:** A Hacker News user on a ColQwen RAG project said the unindexed approach would not scale past about 10k pages; the author answered they use bit-array Hamming approximation instead.
- **Links:** [Repo](https://github.com/illuin-tech/colpali)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43208013) · [2](https://github.com/illuin-tech/colpali/issues/17)
- **Popularity:** 2,863 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “With *ColPali*, we propose to leverage VLMs to construct efficient multi-vector embeddings in the visual space for document retrieval.” [source](https://github.com/illuin-tech/colpali)
- **Discussions that name it:** [1](https://github.com/illuin-tech/colpali/pull/36) · [2](https://github.com/illuin-tech/colpali/pull/234)

### ColQwen2 v1.0

**neural-model** · by Illuin / vidore · 2.2B (Qwen2-VL-2B) params · needs about 4.5 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2024-11 · maintained

- **What it does:** ColPali recipe on Qwen2-VL-2B with dynamic image resolution, so it reads pages at their native aspect ratio.
- **Good at:** Smaller than ColPali, Apache-2.0, millions of downloads.
- **Weak at:** Superseded by ColQwen2.5 and Qwen3-based versions.
- **What people say:** Users report that results from the hosted demo did not match a locally run setup of the ColPali-style pipeline.
- **Links:** [Hugging Face](https://huggingface.co/vidore/colqwen2-v1.0) · [Repo](https://github.com/illuin-tech/colpali)
- **Family** (as declared on Hugging Face): fine-tuned from [vidore/colqwen2-base](https://huggingface.co/vidore/colqwen2-base)
- **Discussion:** [1](https://github.com/illuin-tech/colpali/issues/17)
- **Popularity:** 2,863 GitHub stars · 122 Hugging Face likes · 51,733 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “It is a Qwen2-VL-2B extension that generates ColBERT- style multi-vector representations of text and images.” [source](https://huggingface.co/vidore/colqwen2-v1.0)

### ColQwen2.5 v0.2

**neural-model** · by Illuin / vidore · 3B (Qwen2.5-VL-3B) params · needs about 6.5 GB of memory (estimate) · runs on nvidia, apple · licence: MIT on the card (Qwen2.5-VL-3B base terms apply) · released 2025-01 · maintained

- **What it does:** The Qwen2.5-VL generation of the ColPali recipe.
- **Good at:** A solid, widely supported mid-size choice.
- **Weak at:** The 3B base model has its own research licence, so commercial use needs checking.
- **What people say:** Users report that results from the hosted demo did not match a locally run setup of the ColPali-style pipeline.
- **Links:** [Hugging Face](https://huggingface.co/vidore/colqwen2.5-v0.2) · [Repo](https://github.com/illuin-tech/colpali)
- **Family** (as declared on Hugging Face): fine-tuned from [vidore/colqwen2.5-base](https://huggingface.co/vidore/colqwen2.5-base)
- **Discussion:** [1](https://github.com/illuin-tech/colpali/issues/17)
- **Popularity:** 2,863 GitHub stars · 106 Hugging Face likes · 10,843 recent downloads · licence on record: mit

### ColQwen3.5 4.5B (v3/v4)

**neural-model** · by athrael-soju (community) · 4.5B (Qwen3.5-4B) params · needs about 9 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2026-03 · active

- **What it does:** A LoRA model-soup ColPali-style retriever on Qwen3.5, with vLLM builds from the vLLM org.
- **Good at:** Nearly a million downloads on v3 and an active line of releases.
- **Weak at:** Single-author; 9 GB at bf16.
- **Research note (no link, unverified):** Showing up in several leaderboard Spaces.
- **Links:** [Hugging Face](https://huggingface.co/athrael-soju/colqwen3.5-4.5B-v3)
- **Family** (as declared on Hugging Face): adapter on [Small instruct LLM with constrained decoding (Qwen3.5, Gemma 4 E2B/E4B)](../documents-text/zero-shot-and-few-shot-text-classification.md#small-instruct-llm-with-constrained-decoding-qwen35-gemma-4-e2be4b)
- **Popularity:** 17 Hugging Face likes · 2,498 recent downloads · licence on record: apache-2.0

### ColQwen3.5-0.8B / 2B Embedding (leo-vnuuet)

**neural-model** · by community · 0.8B / 2B (LoRA adapters) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 · released 2026-03 · active

- **What it does:** PEFT adapters on Qwen3.5 0.8B and 2B that give ColPali-style multi-vector, Matryoshka page embeddings.
- **Good at:** Smallest Qwen3.5-based visual-document retrievers; tiny enough for 4 GB GPUs.
- **Weak at:** Individual contributor; adapters need the Qwen3.5 base model loaded alongside.
- **Research note (no link, unverified):** Low downloads, a handful of likes; mostly an indicator that sub-1B ColQwen3.5 variants are being tried.
- **Links:** [Hugging Face](https://huggingface.co/leo-vnuuet/ColQwen3.5-0.8B-Embedding)
- **Family** (as declared on Hugging Face): adapter on [Same-family small draft models (Qwen3-0.6B for Qwen3, Qwen3.5-0.8B for Qwen3.5, Llama-3.2-1B for Llama-3.1-8B)](../agents-safety/speculative-decoding-drafters.md#same-family-small-draft-models-qwen3-06b-for-qwen3-qwen35-08b-for-qwen35-llama-32-1b-for-llama-31-8b)
- **Popularity:** 6 Hugging Face likes · 39 recent downloads · licence on record: apache-2.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Performance on non-English documents (e.g., Vietnamese, French) is expected to degrade without multilingual fine-tuning.” [source](https://huggingface.co/leo-vnuuet/ColQwen3.5-0.8B-Embedding)

### ColSmol (256M and 500M)

**neural-model** · by Illuin / vidore · 256M / 500M (SmolVLM) params · needs about 0.6 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT · released 2025-01 · maintained

- **What it does:** ColPali recipe on SmolVLM so page retrieval fits a laptop.
- **Good at:** Runs on small GPUs or CPU; ONNX and quantised community builds exist.
- **Weak at:** Less accurate than 3B models, English-leaning.
- **Research note (no link, unverified):** A go-to for demos and low-resource setups.
- **Links:** [Hugging Face](https://huggingface.co/vidore/colSmol-500M) · [Repo](https://github.com/illuin-tech/colpali)
- **Family** (as declared on Hugging Face): fine-tuned from [vidore/ColSmolVLM-Instruct-500M-base](https://huggingface.co/vidore/ColSmolVLM-Instruct-500M-base)
- **Popularity:** 2,863 GitHub stars · 26 Hugging Face likes · 2,582 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/illuin-tech/colpali/issues/17)

### ColUltraVBERT

**neural-model** · by athrael-soju (community) · 254M params · needs about 0.6 GB of memory (estimate) · runs on nvidia, apple · licence: MIT · released 2026-10 · active

- **What it does:** A multilingual (en, es, de, fr, it, pt) small late-interaction page retriever built on UltraVBERT, also available as a bi-encoder.
- **Good at:** Small, European-language coverage.
- **Weak at:** Single-author project; custom code.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/athrael-soju/ColUltraVBERT)
- **Family** (as declared on Hugging Face): fine-tuned from [athrael-soju/UltraVBERT](https://huggingface.co/athrael-soju/UltraVBERT)
- **Popularity:** 9 Hugging Face likes · 168 recent downloads · licence on record: mit

### EVIE-4.5B / OmniEVIE-4B

**neural-model** · by Tencent · 4.5B (Qwen3.5) params · needs about 9 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** Late-interaction retrievers with Matryoshka vector sizes and training-free token compression to shrink the index; OmniEVIE extends to video and mixed modalities.
- **Good at:** Index-size reduction features; OpenVINO INT4 community build exists.
- **Weak at:** Large for a 16 GB card at bf16; brand new.
- **Research note (no link, unverified):** OmniEVIE has a lot of likes quickly (over a hundred).
- **Links:** [Hugging Face](https://huggingface.co/tencent/EVIE-4.5B)
- **Family** (as declared on Hugging Face): fine-tuned from [tencent/EVIE-Preview-4.5B](https://huggingface.co/tencent/EVIE-Preview-4.5B)
- **Popularity:** 40 Hugging Face likes · 1,435 recent downloads · licence on record: apache-2.0

### Granite Vision 3.3 2B embedding and granite-embedding-748m-vision-r2

**neural-model** · by IBM Granite · 2.98B and 748M params · needs about 1.5 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2025-06 · active

- **What it does:** IBM's visual-document embedders; the new 748M r2 is multilingual (23 languages), multi-vector and late-interaction.
- **Good at:** Apache-2.0 and a small 748M multilingual option.
- **Weak at:** r2 is days old (Dec 2026) with custom code.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2)
- **Family** (as declared on Hugging Face): fine-tuned from [granite-embedding-311m-multilingual-r2](../retrieval-embeddings/text-embeddings.md#granite-embedding-311m-multilingual-r2)
- **Popularity:** 74 Hugging Face likes · 453 recent downloads · licence on record: apache-2.0

### Jina Embeddings v4

**neural-model** · by Jina AI · 3.75B (Qwen2.5-VL-3B) params · needs about 8 GB of memory (estimate) · runs on nvidia, apple · licence: Qwen Research License (non-commercial); the card says the correct licence is Qwen Research · released 2025-05 · maintained

- **What it does:** A universal embedder for text, images and visual documents that outputs both single-vector and multi-vector forms, with task LoRA adapters and GGUF text builds.
- **Good at:** One model for text, code and page images; Matryoshka sizes.
- **Weak at:** Non-commercial licence; 8 GB at bf16.
- **What people say:** Practitioners say Jina Embeddings v4 works well for search: one tested it against API embedders and found v3 and v4 performed well, and another uses v4 as the embedding step in a local CLI file search tool that also runs Whisper and other models.
- **Links:** [Hugging Face](https://huggingface.co/jinaai/jina-embeddings-v4)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47764705) · [2](https://news.ycombinator.com/item?id=44713607)
- **Popularity:** 545 Hugging Face likes · 188,611 recent downloads
- **How it works, from the project's page** (picked by a model, not rewritten): “Unified embeddings for text, images, and visual documents, supporting both dense (single-vector) and late-interaction (multi-vector) retrieval.” [source](https://huggingface.co/jinaai/jina-embeddings-v4)
- **When to use it, from the project's page** (picked by a model, not rewritten): “The model is specially designed for complex document retrieval, including visually rich documents with charts, tables, and illustrations.” [source](https://huggingface.co/jinaai/jina-embeddings-v4)

### LCO-Embedding-Omni (3B / 7B, GGUF builds)

**neural-model** · by LCO-Embedding (GGUF by marksverdhei) · 3B / 7B params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-03 · active

- **What it does:** Qwen2.5-Omni based embedding model that maps text, images (including page screenshots) and audio into one single-vector space; community GGUF quants run in llama.cpp.
- **Good at:** One model for text, image and audio retrieval through llama.cpp; quantized builds fit 4-8 GB.
- **Weak at:** Single-vector rather than late interaction, so fine page-level detail is coarser than ColPali-style models; GGUF multimodal support in tooling is still uneven.
- **Research note (no link, unverified):** Several thousand downloads on the 3B GGUF; read as an early practical route to omni-modal embeddings in llama.cpp.
- **Links:** [Hugging Face](https://huggingface.co/marksverdhei/LCO-Embedding-Omni-3B-GGUF) · [Paper](https://arxiv.org/abs/2510.11693)
- **Family** (as declared on Hugging Face): quantized from [LCO-Embedding-Omni (3B / 7B, 2605 update)](../retrieval-embeddings/multimodal-embeddings-text-image-audio.md#lco-embedding-omni-3b--7b-2605-update)
- **Popularity:** 5 Hugging Face likes · 946 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “LCO-Embedding-Omni-3B is a multimodal embedding model based on the Thinker component of Qwen 2.5 Omni, fine-tuned with LoRA and contrastive learning to produce 2048-dimensional embeddings from text, images, audio, and video.” [source](https://huggingface.co/marksverdhei/LCO-Embedding-Omni-3B-GGUF)

### NanoVDR

**neural-model** · by nanovdr · 69M query encoder (DistilBERT/BERT/ModernBERT variants) params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** Distils a 2B vision-language retriever into a text-only query encoder, so at query time you embed text on CPU; documents are still indexed once with the teacher (Qwen3-VL-Embedding-2B).
- **Good at:** Fast CPU queries against an existing page index.
- **Weak at:** Index side still needs the 2B teacher; English baseline with a multilingual ML variant.
- **Research note (no link, unverified):** Spaces and a blog post exist.
- **Links:** [Hugging Face](https://huggingface.co/nanovdr/NanoVDR-Q-DistilBERT-Qwen3VL2B-2048) · [Paper](https://arxiv.org/abs/2603.12824)
- **Family** (as declared on Hugging Face): fine-tuned from [DistilBERT and DistilRoBERTa](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#distilbert-and-distilroberta)
- **Popularity:** 1 Hugging Face likes · 90 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “NanoVDR-Q-DistilBERT-Qwen3VL2B-2048 is a 69M-parameter text-only query encoder for visual document retrieval, trained via asymmetric cross-modal distillation from Qwen3-VL-Embedding-2B.” [source](https://huggingface.co/nanovdr/NanoVDR-Q-DistilBERT-Qwen3VL2B-2048)

### Nemotron ColEmbed VL v2 (3B / 4B / 8B)

**neural-model** · by NVIDIA · 3B to 8B params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: CC-BY-NC-4.0 on the 4B card (non-commercial) · released 2026-01 · active

- **What it does:** Multilingual late-interaction page retrievers from NVIDIA, successors to the llama-nemoretriever-colembed 1B/3B of 2025.
- **Good at:** Multilingual page retrieval at several sizes.
- **Weak at:** Non-commercial; tuned for NVIDIA Ampere and newer.
- **Research note (no link, unverified):** Some adoption; the card says research use only.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/nemotron-colembed-vl-4b-v2)
- **Popularity:** 39 Hugging Face likes · 1,036 recent downloads · licence on record: cc-by-nc-4.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “It is instrumental in multimodal RAG systems, where queries are in text format and documents are images, such as pages, text, charts, tables or infographics.” “Potential applications include multimedia search engines, cross-modal retrieval systems, and conversational AI with rich input understanding.” [source](https://huggingface.co/nvidia/nemotron-colembed-vl-4b-v2)

### Nemotron-3.5-Embed (1B / 8B)

**neural-model** · by NVIDIA · 1.55B / 8.4B (Ministral 3 base) params · needs about 3 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: OpenMDW-1.1 (open model licence; Ministral bases are Apache-2.0) · released 2026-10 · active

- **What it does:** A single-vector multimodal bi-encoder that embeds a page image, text, or both, for 34 text languages; BF16, NVFP4 and community GGUF builds, plus matching Nemotron-3.5-Rerank models.
- **Good at:** Small 1B tier with GGUF for llama.cpp; open licence; no multi-vector index bloat.
- **Weak at:** Single vector gives up some fine page detail versus late interaction; very new.
- **Research note (no link, unverified):** GGUF conversions already pulled by thousands within weeks.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/Nemotron-3.5-Embed-1B-BF16)
- **Family** (as declared on Hugging Face): fine-tuned from [mistralai/Ministral-3-3B-Instruct-2512-BF16](https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16)
- **Popularity:** 75 Hugging Face likes · 33,908 recent downloads · licence on record: other

### NetraEmbed

**neural-model** · by Cognitive Lab · 4.3B (Gemma 3 4B) params · needs about 8.6 GB of memory (estimate) · runs on nvidia, apple · licence: Gemma terms · released 2025-12 · maintained

- **What it does:** A Gemma-3-based dense page retriever with Matryoshka sizes covering 22 languages including many Indic scripts.
- **Good at:** Indic and other multilingual pages.
- **Weak at:** Gemma licence; 4B.
- **Research note (no link, unverified):** Moderate adoption; Indic-language niche.
- **Links:** [Hugging Face](https://huggingface.co/Cognitive-Lab/NetraEmbed)
- **Family** (as declared on Hugging Face): fine-tuned from [Gemma 3 4B-it](../general-purpose-local-llms/general-purpose-small-chat-and-reasoning-llms-1-14b.md#gemma-3-4b-it)
- **Popularity:** 28 Hugging Face likes · 806 recent downloads · licence on record: gemma
- **How it works, from the project's page** (picked by a model, not rewritten): “NetraEmbed is a multilingual multimodal embedding model that encodes both visual documents and text queries into single dense vectors.” [source](https://huggingface.co/Cognitive-Lab/NetraEmbed)

### Ops-ColQwen3-4B

**neural-model** · by OpenSearch-AI · 4.4B params · needs about 5 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** OpenSearch's ColQwen3-based multilingual page retriever, wired into its multimodal search work.
- **Good at:** Apache-2.0 with OpenSearch integration; a community GGUF exists.
- **Weak at:** Custom code; mid-size.
- **Research note (no link, unverified):** Moderate adoption.
- **Links:** [Hugging Face](https://huggingface.co/OpenSearch-AI/Ops-Colqwen3-4B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-VL 4B Instruct](../how-people-use-them-app-level-categories/nvr-camera-ai-descriptions.md#qwen3-vl-4b-instruct)
- **Popularity:** 12 Hugging Face likes · 1,510 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Ops-Colqwen3-4B is a ColPali-style multimodal embedding model based on the Qwen3-VL-4B-Instruct architecture, developed and open-sourced by the Alibaba Cloud OpenSearch-AI team.” “It maps text queries and visual documents such as images and PDF pages into a unified, aligned multi-vector embedding space, enabling highly effective retrieval of visual documents.” “The model is trained using a multi-stage strategy that combines large-scale text-based retrieval datasets with diverse visual document data.” [source](https://huggingface.co/OpenSearch-AI/Ops-Colqwen3-4B)

### Qwen3-VL-Embedding (2B / 8B)

**neural-model** · by Alibaba Qwen · 2.1B / 8B params · needs about 3 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** General multimodal embedding models (text, images, documents) that many newer document retrievers use as teacher or baseline; GGUF and FP8 builds exist.
- **Good at:** Permissive licence, many quantised builds, simple single-vector use through Sentence Transformers.
- **Weak at:** Not specialised for page layout like ColPali-style models.
- **What people say:** One developer built an offline semantic video search CLI on Qwen3-VL-Embedding that runs on Apple Silicon (MPS) and NVIDIA CUDA, noting the 8B model needs a lot of RAM while the 2B model suits smaller machines. Other commenters only asked whether it could serve as a local alternative to hosted embedding APIs.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-VL-Embedding-2B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-VL-2B-Instruct](../documents-text/document-question-answering-legacy.md#qwen3-vl-2b-instruct)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47587873) · [2](https://news.ycombinator.com/item?id=47513178)
- **Popularity:** 487 Hugging Face likes · 317,866 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47513187)

### Tomoro ColQwen3 Embed 4B

**neural-model** · by Tomoro AI · 4.4B (Qwen3-VL-4B); 8B sibling params · needs about 3 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2025-11 · active

- **What it does:** Multilingual late-interaction embedder for text, images and video on Qwen3-VL, with official AWQ 4-bit builds.
- **Good at:** Apache-2.0, quantised builds exist, heavy download numbers.
- **Weak at:** Custom code; 4B bf16 needs around 9 GB.
- **Research note (no link, unverified):** Large download count (hundreds of thousands) shows real adoption.
- **Links:** [Hugging Face](https://huggingface.co/TomoroAI/tomoro-colqwen3-embed-4b)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-VL 4B Instruct](../how-people-use-them-app-level-categories/nvr-camera-ai-descriptions.md#qwen3-vl-4b-instruct)
- **Popularity:** 36 Hugging Face likes · 32,220 recent downloads · licence on record: apache-2.0

### V-SPLADE (quality / efficient)

**neural-model** · by NAVER Labs Europe · ~0.25-0.33B (ModernVBERT) params · needs about 0.7 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2026-07 · active

- **What it does:** Encodes page images directly into learned-sparse vectors; queries are an inference-free word lookup, so search runs on a plain inverted index (Pyserini or PISA) without a GPU.
- **Good at:** Cheap CPU serving and fast indexing compared with OCR or captioning pipelines.
- **Weak at:** English only; custom code; needs a GPU to index pages.
- **Research note (no link, unverified):** A Hugging Face team-built demo Space exists.
- **Links:** [Hugging Face](https://huggingface.co/naver/v-splade-quality) · [Repo](https://github.com/naver/v-splade)
- **Popularity:** 45 GitHub stars · 25 Hugging Face likes · 181 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “V-SPLADE is a 0.25B (250M) inference-free sparse retriever for visual-document retrieval — retrieving image-based document pages (rendered PDFs, slides, scanned reports) from a text query.” [source](https://huggingface.co/naver/v-splade-quality)

### vdr-2b-multi-v1 and DSE-Qwen2-2B

**neural-model** · by LlamaIndex, Tevatron (MrLight) · 2.2B (Qwen2-VL-2B) params · needs about 3 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2025-01 · maintained

- **What it does:** Single-vector (dense) page retrievers: DSE embeds screenshots into one vector, and LlamaIndex's multilingual vdr-2b fine-tunes it for en/it/fr/de/es.
- **Good at:** Compact single-vector index, vLLM and GGUF builds.
- **Weak at:** Single vector cannot match late interaction on dense pages.
- **Research note (no link, unverified):** vdr-2b-multi was announced on Hacker News and is widely used in LlamaIndex pipelines.
- **Links:** [Hugging Face](https://huggingface.co/llamaindex/vdr-2b-multi-v1)
- **Family** (as declared on Hugging Face): fine-tuned from [MrLight/dse-qwen2-2b-mrl-v1](https://huggingface.co/MrLight/dse-qwen2-2b-mrl-v1)
- **Popularity:** 128 Hugging Face likes · 15,175 recent downloads · licence on record: apache-2.0

### WeMM-Embedding (2B / 9B)

**neural-model** · by Tencent · 2B / 9B params · needs about 22.6 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2026-08 · active

- **What it does:** Universal multimodal embedding models built on Qwen3.5 that accept text, images, video, visual documents and interleaved inputs and return normalized vectors, 2048 dimensions for the 2B model and 4096 for the 9B model. Audio input is not supported. The footprint shown is for the 9B model at bf16.
- **Good at:** Text, image, video and document inputs in one embedding space, as described on the model card.
- **Weak at:** No audio input. The 9B model needs about 19 GB for bf16 weights alone.
- **What people say:** One thread asks why the card pins SGLang 0.5.9, and the maintainers reply that it is the minimum verified version and newer releases also work.
- **Links:** [Hugging Face](https://huggingface.co/tencent/WeMM-Embedding-9B)
- **Discussion:** [1](https://huggingface.co/tencent/WeMM-Embedding-9B/discussions/3)

### ColPali v1.3

**neural-model** · by Illuin / vidore · 3B (PaliGemma) params · needs about 6.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT on the card (base PaliGemma/Gemma terms also apply) · released 2024-11 · superseded

- **What it does:** The original ColBERT-style visual retriever: a vision-language model turns each page image into about a thousand patch vectors scored with late interaction.
- **Good at:** Proved OCR-free page retrieval; huge adoption, easy colpali-engine API.
- **Weak at:** Larger and older than ColQwen2.5/ColSmol; PaliGemma terms; big multi-vector index.
- **What people say:** An early GitHub issue shows people getting poor results locally versus the hosted demo until PEFT/loading details were fixed, and an MPS issue after a transformers update; the repo later added support for newer backbones.
- **Links:** [Hugging Face](https://huggingface.co/vidore/colpali-v1.3) · [Repo](https://github.com/illuin-tech/colpali)
- **Family** (as declared on Hugging Face): fine-tuned from [vidore/colpaligemma-3b-pt-448-base](https://huggingface.co/vidore/colpaligemma-3b-pt-448-base)
- **Discussion:** [1](https://github.com/illuin-tech/colpali/issues/17) · [2](https://github.com/illuin-tech/colpali/issues/209)
- **Popularity:** 2,863 GitHub stars · 101 Hugging Face likes · 9,702 recent downloads · licence on record: mit

### VisRAG-Ret

**neural-model** · by OpenBMB · 3.4B (MiniCPM-V-2) params · needs about 7 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-10 · superseded

- **What it does:** The retriever half of the VisRAG pipeline; embeds page images with MiniCPM-V.
- **Good at:** Early open page retriever; its training data is reused by newer models.
- **Weak at:** Older and bigger than current small options.
- **Research note (no link, unverified):** Mostly cited through its training datasets.
- **Links:** [Hugging Face](https://huggingface.co/openbmb/VisRAG-Ret)
- **Family** (as declared on Hugging Face): fine-tuned from [openbmb/MiniCPM-V-2](https://huggingface.co/openbmb/MiniCPM-V-2)
- **Popularity:** 75 Hugging Face likes · 1,241 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “VisRAG-Ret is a document embedding model built on MiniCPM-V 2.0, a vision-language model that integrates SigLIP as the vision encoder and MiniCPM-2B as the language model.” [source](https://huggingface.co/openbmb/VisRAG-Ret)

## Where to watch

- vidore org and the ViDoRe leaderboard Space
- Illuin Technology blog
- athrael-soju, nvidia, tencent and ibm-granite model pages
- Qdrant and Vespa multi-vector docs
- Hacker News ColPali threads
