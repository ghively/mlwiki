# Language-specific retrieval models

*Family: [Retrieval & embeddings](README.md) · 25 entries · maturity: moving-fast · researched 2026-12-02*

Embedding and reranking models trained for one language or script so they retrieve better than generic multilingual models in that language.

**Uses:** Japanese, Korean, Russian, Polish, Vietnamese and other local-language RAG; legal and government search; fine-tuning starting points for narrow domains

## State of play

The best-served languages have whole families: Ruri v3 and Japanese rerankers for Japanese, KURE for Korean, FRIDA and USER2 for Russian, and MMLW, stella-pl and Polish rerankers for Polish. Most start from BGE-M3, ModernBERT variants or a large LLM teacher, and many ship ONNX or quantised builds for CPU. Indic languages are thinner: the dedicated models are older sentence-similarity models from L3Cube or fresh BGE-M3 fine-tunes, and people mostly use general multilingual models. Watch the licence column, since several Polish models inherit the Gemma terms and one Indic decision model carries a research-mixed licence.

## What's still missing

No strong, current, permissively licensed Indic retriever or reranker family comparable to Ruri or KURE exists; Indic users fall back on BGE-M3 or multilingual-e5. Several language families (Polish, one Indic) carry Gemma or research-mixed licences.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Arabic Matryoshka embeddings and GATE-AraBert-v1](#arabic-matryoshka-embeddings-and-gate-arabert-v1) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [EmbeddingGemma Multimodal JEV (Indic)](#embeddinggemma-multimodal-jev-indic) | neural-model | 1.6 GB | ≤16 GB | nvidia, cpu | research-mixed (some share-alike, some non-commercial, plus base-model terms) | active |
| [FRIDA](#frida) | neural-model | 1.7 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [FRIDA-Decisions](#frida-decisions) | neural-model | 1.7 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [FRIDA-Embeddings-V2-2B](#frida-embeddings-v2-2b) | neural-model | 4.5 GB | ≤16 GB | nvidia, cpu | MIT | active |
| [japanese-reranker v2 (tiny / xsmall / small / base)](#japanese-reranker-v2-tiny--xsmall--small--base) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [KURE-Reranker (nano / base)](#kure-reranker-nano--base) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [KURE-v1](#kure-v1) | neural-model | 1.2 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [KURE-v3](#kure-v3) | neural-model | 2.3 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 | active |
| [Llama-Karmx-Indic-Embedding-bge-m3](#llama-karmx-indic-embedding-bge-m3) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia | MIT (note: name tied to Llama 3.3 community licence by data provenance) | active |
| [MMLW retrieval models (roberta-base, roberta-large-v2, e5-small)](#mmlw-retrieval-models-roberta-base-roberta-large-v2-e5-small) | neural-model | 0.25 GB | ≤16 GB | cpu, nvidia | Apache-2.0 (original base and e5-small); Gemma terms (roberta-large-v2) | maintained |
| [persian-embeddings](#persian-embeddings) | neural-model | 1.2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [PLaMo-Embedding-1B](#plamo-embedding-1b) | neural-model | 2.2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [polish-reranker (roberta-v3, bge-v2 and others)](#polish-reranker-roberta-v3-bge-v2-and-others) | neural-model | 0.9 GB | ≤16 GB | cpu, nvidia | Gemma terms | active |
| [Ruri v3 (30m / 70m / 130m / 310m)](#ruri-v3-30m--70m--130m--310m) | neural-model | 0.15 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [ruri-v3-reranker-310m](#ruri-v3-reranker-310m) | neural-model | 0.7 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [static-embedding-japanese](#static-embedding-japanese) | neural-model | 0.1 GB | ≤16 GB | cpu, browser | MIT | maintained |
| [stella-pl-retrieval (8k and mini-8k)](#stella-pl-retrieval-8k-and-mini-8k) | neural-model | 3.1 GB | ≤16 GB | nvidia, cpu | Gemma terms | active |
| [turkish-embedding-model](#turkish-embedding-model) | neural-model | 0.25 GB | ≤16 GB | cpu, nvidia | not stated on the model page | maintained |
| [USER-bge-m3 and BERTA / rubert-mini-frida](#user-bge-m3-and-berta--rubert-mini-frida) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 (USER-bge-m3); MIT (BERTA, rubert-mini-frida) | maintained |
| [USER2 (small / base)](#user2-small--base) | neural-model | 0.15 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [vietnamese-document-embedding](#vietnamese-document-embedding) | neural-model | 0.65 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [Vietnamese_Embedding_v2](#vietnamese_embedding_v2) | neural-model | 1.2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [bge-large-zh-v1.5 (and the BGE Chinese line)](#bge-large-zh-v15-and-the-bge-chinese-line) | neural-model | 0.7 GB | ≤16 GB | cpu, nvidia, apple | MIT | superseded |
| [IndicSBERT (L3Cube MahaNLP)](#indicsbert-l3cube-mahanlp) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | CC-BY-4.0 | stale |

## Entries

### Arabic Matryoshka embeddings and GATE-AraBert-v1

**neural-model** · by Omartificial Intelligence Space and others · 135M and up params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-07 · maintained

- **What it does:** Arabic embedding models, many trained with Matryoshka truncation on Arabic NLI and triplet data; GATE-AraBert is a 135M AraBERT-based model.
- **Good at:** Small Arabic embedders for similarity and retrieval, truncatable to save space.
- **Weak at:** Mostly NLI and similarity trained; passage-retrieval quality should be tested on your data.
- **Research note (no link, unverified):** A handful of community models share the Arabic Matryoshka naming; downloads are in the low thousands.
- **Links:** [Hugging Face](https://huggingface.co/Omartificial-Intelligence-Space/GATE-AraBert-v1)
- **Family** (as declared on Hugging Face): fine-tuned from [Omartificial-Intelligence-Space/Arabic-Triplet-Matryoshka-V2](https://huggingface.co/Omartificial-Intelligence-Space/Arabic-Triplet-Matryoshka-V2)
- **Popularity:** 20 Hugging Face likes · 3,474 recent downloads · licence on record: apache-2.0

### EmbeddingGemma Multimodal JEV (Indic)

**neural-model** · by sulabhkatiyar · 0.75B params · needs about 1.6 GB of memory (estimate) · runs on nvidia, cpu · licence: research-mixed (some share-alike, some non-commercial, plus base-model terms) · released 2026-10 · active

- **What it does:** A compact decision model on EmbeddingGemma that answers yes/no, choice and score questions over English and Indian-language text, images or short speech in one pass, instead of generating text.
- **Good at:** Cheap classification and ranking-style judgments in many Indian languages including speech.
- **Weak at:** Non-commercial mix in the licence, speech clips are cropped at 11.2 seconds, and questions must be text.
- **Research note (no link, unverified):** Early, with only a handful of downloads.
- **Links:** [Hugging Face](https://huggingface.co/sulabhkatiyar/embedding-gemma-multimodal-jev-indic)
- **Family** (as declared on Hugging Face): fine-tuned from [embeddinggemma-2](../ecosystems-hubs-catalogs/ollama-library.md#embeddinggemma-2)
- **Popularity:** 1 Hugging Face likes · 112 recent downloads · licence on record: other

### FRIDA

**neural-model** · by Sber AI (ai-forever) · 0.8B params · needs about 1.7 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024-12 · maintained

- **What it does:** Russian-focused general text embedder built on the encoder half of FRED-T5, with task prefixes for search, paraphrase and several categorise modes; 512-token limit.
- **Good at:** Russian retrieval, clustering and classification with a permissive licence; ONNX exports and a GGUF build exist.
- **Weak at:** English quality is unverified, 512-token limit, and the model card's citation is a placeholder.
- **What people say:** Very heavily downloaded; the community threads are about missing prompts in the sentence-transformers config and contributed int8 ONNX files.
- **Links:** [Hugging Face](https://huggingface.co/ai-forever/FRIDA) · [Paper](https://arxiv.org/abs/2309.10931)
- **Family** (as declared on Hugging Face): fine-tuned from [ai-forever/FRED-T5-1.7B](https://huggingface.co/ai-forever/FRED-T5-1.7B); others here built on it: [FRIDA-Decisions](../retrieval-embeddings/language-specific-retrieval-models.md#frida-decisions)
- **Discussion:** [1](https://huggingface.co/ai-forever/FRIDA/discussions)
- **Popularity:** 161 Hugging Face likes · 705,973 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “FRIDA is a full-scale finetuned general text embedding model inspired by denoising architecture based on T5.” [source](https://huggingface.co/ai-forever/FRIDA)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The model is designed to process texts in Russian, the quality in English is unknown.” “Maximum input text length is limited to 512 tokens.” [source](https://huggingface.co/ai-forever/FRIDA)

### FRIDA-Decisions

**neural-model** · by Sber AI · 0.8B params · needs about 1.7 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2026-10 · active

- **What it does:** A FRIDA encoder fine-tuned on about 1.4 million examples across 151 question types so one forward pass answers choice, score, true/false and ranking questions over Russian text, with options written in the request instead of retraining.
- **Good at:** Fast structured judgments and candidate ranking on a consumer GPU without text generation.
- **Weak at:** Only returns declared options, Russian-focused, and new.
- **Research note (no link, unverified):** Gained a few dozen likes quickly.
- **Links:** [Hugging Face](https://huggingface.co/ai-forever/FRIDA-Decisions)
- **Family** (as declared on Hugging Face): fine-tuned from [FRIDA (Russian/English)](../retrieval-embeddings/text-embeddings.md#frida-russianenglish)
- **Popularity:** 60 Hugging Face likes · 1,278 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “FRIDA-Decisions makes structured decisions over Russian text in a single encoder pass: pick one of K options, place a text on an ordinal scale, answer yes / no, or rank candidates.” [source](https://huggingface.co/ai-forever/FRIDA-Decisions)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “T5's relative positions accept a longer state_max, but the model was trained on texts up to 512 tokens, and on longer ones accuracy may drop, especially for questions about details deep in the text.” [source](https://huggingface.co/ai-forever/FRIDA-Decisions)

### FRIDA-Embeddings-V2-2B

**neural-model** · by Sber AI · 2.2B params · needs about 4.5 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2026-11 · active

- **What it does:** Larger successor-style Russian and English embedding model from the FRIDA team.
- **Good at:** Higher capacity for Russian and English retrieval.
- **Weak at:** Barely documented when checked; 2.2B parameters needs about 4.5 GB in half precision.
- **Research note (no link, unverified):** Only a few hundred downloads so far.
- **Links:** [Hugging Face](https://huggingface.co/ai-forever/FRIDA-Embeddings-V2-2B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3.5-2B (general VLM for document QA)](../documents-text/document-question-answering-legacy.md#qwen35-2b-general-vlm-for-document-qa)
- **Popularity:** 13 Hugging Face likes · 409 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “FRIDA-Embeddings-V2-2B is a 2B embedding model for semantic retrieval.” [source](https://huggingface.co/ai-forever/FRIDA-Embeddings-V2-2B)
- **When to use it, from the project's page** (picked by a model, not rewritten): “The same model can be used for dense retrieval, late interaction, or a combination of both.” [source](https://huggingface.co/ai-forever/FRIDA-Embeddings-V2-2B)

### japanese-reranker v2 (tiny / xsmall / small / base)

**neural-model** · by Yuichi Tateno (hotchpotch) · 29M to 132M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2025-05 · active

- **What it does:** Very small Japanese rerankers fine-tuned from Ruri v3 pre-trained encoders, with ONNX and int8 variants for AVX2, AVX-512 and ARM.
- **Good at:** Reranking on CPU or Apple silicon without a GPU.
- **Weak at:** The smaller sizes trade some ranking quality for speed by the author's own comparison, and inputs are truncated at 512 tokens in the examples.
- **What people say:** The Hugging Face threads are mostly contributed quantised ONNX exports, which suggests CPU users are the audience.
- **Links:** [Hugging Face](https://huggingface.co/hotchpotch/japanese-reranker-xsmall-v2)
- **Family** (as declared on Hugging Face): quantized from [cl-nagoya/ruri-v3-pt-30m](https://huggingface.co/cl-nagoya/ruri-v3-pt-30m); others here built on it: [OpenProvence (xsmall, base, large)](../documents-text/prompt-compression-and-context-pruning.md#openprovence-xsmall-base-large)
- **Discussion:** [1](https://huggingface.co/hotchpotch/japanese-reranker-xsmall-v2/discussions)
- **Popularity:** 7 Hugging Face likes · 49,038 recent downloads · licence on record: mit

### KURE-Reranker (nano / base)

**neural-model** · by Korea University NLP&AI Lab · 149M (nano), 1.7B (base) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2026-09 · active

- **What it does:** Korean-English cross-encoder rerankers released with the KURE-v3 and KURE-Sparse family.
- **Good at:** A small nano option for CPU and a larger base option for GPUs.
- **Weak at:** Base is large for 16 GB if run in full precision; very new.
- **Research note (no link, unverified):** Little community discussion yet.
- **Links:** [Hugging Face](https://huggingface.co/nlpai-lab/KURE-Reranker-base)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-1.7B](../tiny-tinyml-on-device/tiny-language-models-100-600m.md#qwen3-17b)
- **Popularity:** 11 Hugging Face likes · 1,659 recent downloads · licence on record: apache-2.0

### KURE-v1

**neural-model** · by Korea University NLP&AI Lab · 0.57B params · needs about 1.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2024-12 · maintained

- **What it does:** Korean and English retrieval embedder fine-tuned from BGE-M3 on about two million Korean query-document-hard-negative examples with CachedGISTEmbedLoss; 1024-dimension vectors, 8192-token inputs.
- **Good at:** Korean retrieval with a permissive licence and a GGUF community build.
- **Weak at:** Performance claims are the authors' own on mostly Korean data; the card says little about training sources.
- **What people say:** Korean users on its Hugging Face page ask about fine-tuning, dataset construction and the guide model; an open request asks for an ARM64 ONNX build.
- **Links:** [Hugging Face](https://huggingface.co/nlpai-lab/KURE-v1)
- **Family** (as declared on Hugging Face): fine-tuned from [bge-m3](../ecosystems-hubs-catalogs/ollama-library.md#bge-m3)
- **Discussion:** [1](https://huggingface.co/nlpai-lab/KURE-v1/discussions)
- **Popularity:** 104 Hugging Face likes · 501,613 recent downloads · licence on record: mit

### KURE-v3

**neural-model** · by Korea University NLP&AI Lab · 1.1B params · needs about 2.3 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** Newer Korean-English retriever fine-tuned from NVIDIA's Nemotron-3-Embed-1B, with 2048-dimension vectors, Matryoshka truncation down to 256, and 8192-token context.
- **Good at:** Larger Korean embedder with flexible vector size.
- **Weak at:** Roughly double the size of v1 and new, with little independent feedback.
- **Research note (no link, unverified):** Very few downloads or comments so far.
- **Links:** [Hugging Face](https://huggingface.co/nlpai-lab/KURE-v3)
- **Family** (as declared on Hugging Face): fine-tuned from [Nemotron-3-Embed-1B](../retrieval-embeddings/text-embeddings.md#nemotron-3-embed-1b)
- **Popularity:** 29 Hugging Face likes · 4,488 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “KURE-v3 is a Korean-English bilingual dense retrieval model.” [source](https://huggingface.co/nlpai-lab/KURE-v3)

### Llama-Karmx-Indic-Embedding-bge-m3

**neural-model** · by karmx · 0.57B params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT (note: name tied to Llama 3.3 community licence by data provenance) · released 2026-09 · active

- **What it does:** BGE-M3 fine-tuned by listwise distillation from bge-reranker-v2-m3 for ten Indian languages (Hindi, Bengali, Tamil, Telugu, Marathi, Gujarati, Kannada, Malayalam, Punjabi, Odia), with int8 and fp16 ONNX files.
- **Good at:** Indic RAG on CPU through the int8 ONNX file of about 570 MB.
- **Weak at:** Trained on only about 28,500 questions in one pass; licence notes mix MIT with Llama-generated data.
- **Research note (no link, unverified):** Little community feedback yet.
- **Links:** [Hugging Face](https://huggingface.co/karmx/Llama-Karmx-Indic-Embedding-bge-m3)
- **Family** (as declared on Hugging Face): quantized from [bge-m3](../ecosystems-hubs-catalogs/ollama-library.md#bge-m3)
- **Popularity:** 2 Hugging Face likes · 62 recent downloads · licence on record: mit

### MMLW retrieval models (roberta-base, roberta-large-v2, e5-small)

**neural-model** · by Slawomir Dadas (sdadas) · 118M to 435M params · needs about 0.25 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 (original base and e5-small); Gemma terms (roberta-large-v2) · released 2023-10 · maintained

- **What it does:** Polish retrieval encoders distilled from English teachers on millions of translated pairs and then fine-tuned contrastively; queries need a \[query\]: prefix.
- **Good at:** Polish retrieval at base size on CPU or a large size for GPUs.
- **Weak at:** Missing the query prefix hurts results; the larger v2 inherits Gemma licence terms.
- **Research note (no link, unverified):** The original mmlw-retrieval-roberta-large remains the most downloaded Polish retriever.
- **Links:** [Hugging Face](https://huggingface.co/sdadas/mmlw-retrieval-roberta-large-v2)
- **Popularity:** 3 Hugging Face likes · 6,048 recent downloads · licence on record: gemma

### persian-embeddings

**neural-model** · by heydariAI · 0.56B params · needs about 1.2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-11 · maintained

- **What it does:** Persian and English embedding model, with a GGUF build from another user.
- **Good at:** A working Persian embedder when no larger family exists.
- **Weak at:** Little documentation was read when checked.
- **Research note (no link, unverified):** Modest community interest.
- **Links:** [Hugging Face](https://huggingface.co/heydariAI/persian-embeddings)
- **Family** (as declared on Hugging Face): fine-tuned from [XLM-RoBERTa (base, large)](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#xlm-roberta-base-large)
- **Popularity:** 44 Hugging Face likes · 11,232 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “This model is a fine-tuned version of xlm-roberta-base, specifically trained on a massive corpus of Persian data to create high-quality contextual embeddings for Persian sentences and paragraphs.” [source](https://huggingface.co/heydariAI/persian-embeddings)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It is designed to perform exceptionally well on tasks such as semantic search, clustering, and contextual similarity for Persian text, while also supporting multilingual tasks in English and Persian.” [source](https://huggingface.co/heydariAI/persian-embeddings)

### PLaMo-Embedding-1B

**neural-model** · by Preferred Networks · 1B params · needs about 2.2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2025-04 · maintained

- **What it does:** Japanese embedding model with a 4096-token limit and 2048-dimension output, with separate encode_query and encode_document methods.
- **Good at:** Higher-capacity Japanese embeddings with commercial-friendly licence.
- **Weak at:** Needs trust_remote_code, was trained at 1024-token context, and a user reported it cannot load in Transformers.js.
- **What people say:** Heavily downloaded; open issues on its page are about browser and batching support.
- **Links:** [Hugging Face](https://huggingface.co/pfnet/plamo-embedding-1b)
- **Discussion:** [1](https://huggingface.co/pfnet/plamo-embedding-1b/discussions)
- **Popularity:** 48 Hugging Face likes · 525,629 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “It can convert Japanese text input into numerical vectors and can be used for a wide range of applications, including information retrieval, text classification, and clustering.” [source](https://huggingface.co/pfnet/plamo-embedding-1b)

### polish-reranker (roberta-v3, bge-v2 and others)

**neural-model** · by Slawomir Dadas · 443M and 568M params · needs about 0.9 GB of memory (estimate) · runs on cpu, nvidia · licence: Gemma terms · released 2024-09 · active

- **What it does:** General Polish cross-encoder rerankers for RAG, trained by distilling a Gemma-based multilingual reranker with RankNet loss; roberta-v3 extends the context to 8192 tokens.
- **Good at:** Polish reranking, with an ONNX quantised third-party build for CPU.
- **Weak at:** Gemma licence terms limit reuse; the base models are not tiny.
- **What people say:** polish-reranker-bge-v2 has more than a hundred thousand downloads, the most for any Polish reranker.
- **Links:** [Hugging Face](https://huggingface.co/sdadas/polish-reranker-roberta-v3)
- **Discussion:** [1](https://huggingface.co/sdadas/polish-reranker-bge-v2/discussions)
- **Popularity:** 13 Hugging Face likes · 5,577 recent downloads · licence on record: gemma

### Ruri v3 (30m / 70m / 130m / 310m)

**neural-model** · by Nagoya University (cl-nagoya, Hayato Tsukagoshi) · 37M to 315M params · needs about 0.15 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-04 · active

- **What it does:** Japanese general text embedding family built on ModernBERT-Ja with an 8192-token context and a 100K SentencePiece vocabulary, so no external word segmenter is needed.
- **Good at:** Japanese retrieval, classification and clustering via prefixes for each use, with sizes from very small to mid.
- **Weak at:** Japanese only; needs transformers 4.48 or newer; prefixes must be added by you.
- **What people say:** By far the most downloaded Japanese embedder family; ONNX conversions of the 30m model exist, and the Hugging Face threads are quiet.
- **Links:** [Hugging Face](https://huggingface.co/cl-nagoya/ruri-v3-310m) · [Paper](https://arxiv.org/abs/2409.07737)
- **Family** (as declared on Hugging Face): fine-tuned from [cl-nagoya/ruri-v3-pt-310m](https://huggingface.co/cl-nagoya/ruri-v3-pt-310m)
- **Discussion:** [1](https://huggingface.co/cl-nagoya/ruri-v3-310m/discussions)
- **Popularity:** 86 Hugging Face likes · 400,157 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Ruri v3 is a general-purpose Japanese text embedding model built on top of ModernBERT-Ja.” [source](https://huggingface.co/cl-nagoya/ruri-v3-310m)

### ruri-v3-reranker-310m

**neural-model** · by Nagoya University (cl-nagoya) · 315M params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-04 · active

- **What it does:** Japanese cross-encoder reranker from the Ruri v3 line.
- **Good at:** Rescoring top candidates from Ruri or any Japanese retriever.
- **Weak at:** Larger than the small Japanese rerankers and slower on CPU.
- **Research note (no link, unverified):** Used as the stronger step above the lighter hotchpotch rerankers.
- **Links:** [Hugging Face](https://huggingface.co/cl-nagoya/ruri-v3-reranker-310m)
- **Family** (as declared on Hugging Face): fine-tuned from [cl-nagoya/ruri-v3-pt-310m](https://huggingface.co/cl-nagoya/ruri-v3-pt-310m)
- **Popularity:** 18 Hugging Face likes · 57,875 recent downloads · licence on record: apache-2.0

### static-embedding-japanese

**neural-model** · by Yuichi Tateno (hotchpotch) · static (tens of M) params · needs about 0.1 GB of memory (estimate) · runs on cpu, browser · licence: MIT · released 2025-01 · maintained

- **What it does:** Japanese static embedding model (lookup-table style) with an ONNX build for JavaScript.
- **Good at:** Instant CPU or browser embedding for Japanese.
- **Weak at:** Static vectors cannot match transformer embedders on hard retrieval.
- **Research note (no link, unverified):** Liked by users (dozens of likes) but little download or discussion data.
- **Links:** [Hugging Face](https://huggingface.co/hotchpotch/static-embedding-japanese)
- **Popularity:** 42 Hugging Face likes · licence on record: mit

### stella-pl-retrieval (8k and mini-8k)

**neural-model** · by Slawomir Dadas · 1.5B (8k) params · needs about 3.1 GB of memory (estimate) · runs on nvidia, cpu · licence: Gemma terms · released 2025-11 · active

- **What it does:** Polish retriever adapted from stella_en_1.5B_v5, stretched to an 8192-token context with 1024-dimension vectors; requires trust_remote_code.
- **Good at:** Long Polish documents.
- **Weak at:** Gemma licence terms, custom code, and the base is a 1.5B model.
- **Research note (no link, unverified):** Modest downloads; used by Polish RAG builders who need the 8k context.
- **Links:** [Hugging Face](https://huggingface.co/sdadas/stella-pl-retrieval-8k)
- **Popularity:** 8 Hugging Face likes · 12,516 recent downloads · licence on record: gemma

### turkish-embedding-model

**neural-model** · by trmteb · 111M params · needs about 0.25 GB of memory (estimate) · runs on cpu, nvidia · licence: not stated on the model page · released 2025-05 · maintained

- **What it does:** Turkish sentence embedding model with an ONNX conversion by another user.
- **Good at:** Small CPU-friendly Turkish embeddings.
- **Weak at:** No licence stated on the card.
- **Research note (no link, unverified):** Small community.
- **Links:** [Hugging Face](https://huggingface.co/trmteb/turkish-embedding-model)
- **Family** (as declared on Hugging Face): fine-tuned from [dbmdz/bert-base-turkish-uncased](https://huggingface.co/dbmdz/bert-base-turkish-uncased)
- **Popularity:** 8 Hugging Face likes · 3,035 recent downloads

### USER-bge-m3 and BERTA / rubert-mini-frida

**neural-model** · by deepvk; Sergey Zh (sergeyzh) · 32M to 359M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 (USER-bge-m3); MIT (BERTA, rubert-mini-frida) · released 2024-07 · maintained

- **What it does:** Russian embedding options: USER-bge-m3 is a BGE-M3 adaptation, BERTA a 128M Russian-English encoder, and rubert-mini-frida a 32M model distilled from FRIDA.
- **Good at:** Small Russian embedders for CPU use, including a GGUF build of BERTA.
- **Weak at:** Smaller community and thinner documentation than FRIDA.
- **Research note (no link, unverified):** USER-bge-m3 is the most downloaded of the three and is a common Russian baseline.
- **Links:** [Hugging Face](https://huggingface.co/deepvk/USER-bge-m3)
- **Popularity:** 88 Hugging Face likes · 524,246 recent downloads · licence on record: apache-2.0

### USER2 (small / base)

**neural-model** · by deepvk · 34M and 149M params · needs about 0.15 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-02 · active

- **What it does:** Russian sentence encoders on RuModernBERT with 8192-token context, Matryoshka truncation from 768 down to 32 dimensions, and prefixes for classification, clustering and retrieval.
- **Good at:** Small, fast Russian retrieval and clustering with ONNX files available.
- **Weak at:** Russian only; one user reported a Triton import error when loading.
- **What people say:** USER2-base has over a million downloads; its threads are an ONNX contribution and a Triton import error.
- **Links:** [Hugging Face](https://huggingface.co/deepvk/USER2-base)
- **Family** (as declared on Hugging Face): quantized from [deepvk/RuModernBERT-base](https://huggingface.co/deepvk/RuModernBERT-base)
- **Discussion:** [1](https://huggingface.co/deepvk/USER2-base/discussions)
- **Popularity:** 31 Hugging Face likes · 1,128,722 recent downloads · licence on record: apache-2.0

### vietnamese-document-embedding

**neural-model** · by dangvantuan · 305M params · needs about 0.65 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-08 · maintained

- **What it does:** Vietnamese long-document embedding model, the most downloaded Vietnamese embedder when checked.
- **Good at:** Vietnamese documents longer than a sentence.
- **Weak at:** Older than the BGE-M3 fine-tunes.
- **Research note (no link, unverified):** Widely downloaded.
- **Links:** [Hugging Face](https://huggingface.co/dangvantuan/vietnamese-document-embedding)
- **Popularity:** 30 Hugging Face likes · 114,355 recent downloads · licence on record: apache-2.0

### Vietnamese_Embedding_v2

**neural-model** · by AITeamVN · 0.57B params · needs about 1.2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2025-04 · maintained

- **What it does:** Vietnamese retrieval embedder fine-tuned from BGE-M3 on about 1.1 million query-positive-negative triplets, with 2048-token inputs and 1024-dimension vectors.
- **Good at:** Vietnamese retrieval including legal-style text.
- **Weak at:** The card's evaluation covers one legal dataset, its base-model description is inconsistent, and legal performance is somewhat below the earlier phase.
- **Research note (no link, unverified):** Several Vietnamese BGE-M3 fine-tunes exist; this one has the most likes among them.
- **Links:** [Hugging Face](https://huggingface.co/AITeamVN/Vietnamese_Embedding_v2)
- **Family** (as declared on Hugging Face): quantized from [bge-m3](../ecosystems-hubs-catalogs/ollama-library.md#bge-m3)
- **Popularity:** 14 Hugging Face likes · 3,023 recent downloads · licence on record: apache-2.0

### bge-large-zh-v1.5 (and the BGE Chinese line)

**neural-model** · by BAAI · about 330M params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2023-09 · superseded

- **What it does:** Chinese text embedding model with GGUF and ONNX community builds; the multilingual BGE-M3 has largely replaced it.
- **Good at:** Long-standing Chinese retrieval baseline with many conversions.
- **Weak at:** Superseded by BGE-M3 and Qwen3-Embedding for new projects.
- **Research note (no link, unverified):** Still downloaded in the hundreds of thousands, mostly by existing pipelines.
- **Links:** [Hugging Face](https://huggingface.co/BAAI/bge-large-zh-v1.5) · [Paper](https://arxiv.org/abs/2401.03462)
- **Popularity:** 651 Hugging Face likes · 383,341 recent downloads · licence on record: mit

### IndicSBERT (L3Cube MahaNLP)

**neural-model** · by L3Cube Pune · about 240M (Hindi variant) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-4.0 · released 2023-03 · stale

- **What it does:** Sentence-similarity encoders for ten Indian languages plus English, trained on STS and NLI data, with monolingual variants such as Hindi.
- **Good at:** Indian-language similarity and cross-lingual matching with a simple SBERT interface.
- **Weak at:** Built for similarity, not passage retrieval, and unchanged since 2023.
- **Research note (no link, unverified):** The Hindi-similarity model alone has over a hundred thousand downloads; the card has no limitations section and its snippets contain a placeholder model name.
- **Links:** [Hugging Face](https://huggingface.co/l3cube-pune/indic-sentence-similarity-sbert) · [Paper](https://arxiv.org/abs/2304.11434)
- **Popularity:** 8 Hugging Face likes · 21,060 recent downloads · licence on record: cc-by-4.0

## Where to watch

- huggingface.co/cl-nagoya and huggingface.co/hotchpotch
- huggingface.co/nlpai-lab
- huggingface.co/ai-forever and huggingface.co/deepvk
- huggingface.co/sdadas
- ai4bharat and L3Cube-Pune on Hugging Face
- MTEB language leaderboards
