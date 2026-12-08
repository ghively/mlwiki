# Embedding fine-tuning and distillation toolkits

*Family: [Retrieval & embeddings](README.md) · 10 entries · maturity: moving-fast · researched 2026-12-02*

Train, adapt or shrink embedding, reranker and late-interaction models on your own domain or language, including distilling them into tiny lookup-table models.

**Uses:** domain-specific search; new-language retrievers; CPU-only or browser embedding; teaching a general model your jargon

## State of play

Sentence Transformers is the hub: one trainer interface for dense, sparse and cross-encoder models, with contrastive, cached and Matryoshka losses and distillation examples. Specialist trainers sit beside it: PyLate for ColBERT-style models, FlagEmbedding and Tevatron for embedder, reranker and LLM-based retrievers, and Model2Vec with Tokenlearn for static embeddings that run on a CPU without PyTorch. Language-specific models in this catalog follow a repeatable recipe: start from a strong multilingual or English base, distil or fine-tune with large synthetic or mined query-document pairs, and use a stronger reranker to pick positives and negatives. Open problems are hard-negative mining quality, small-data domains, and cheap evaluation.

## What's still missing

No single toolkit gives an easy, well-supported path to fine-tune embedder, reranker and late-interaction models together on a 16 GB card with automatic hard-negative mining and a small evaluation set.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Distil-then-contrastive recipe (MMLW, stella-pl, KURE)](#distil-then-contrastive-recipe-mmlw-stella-pl-kure) | classical-method | <1 MB | ≤16 GB | nvidia | n/a (training recipe) | active |
| [FlagEmbedding](#flagembedding) | library | 8 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [LEAF and mdbr-leaf-ir / mdbr-leaf-mt](#leaf-and-mdbr-leaf-ir--mdbr-leaf-mt) | neural-model | 0.1 GB | ≤16 GB | cpu, phone, browser | Apache-2.0 | active |
| [Model2Vec](#model2vec) | library | 50 MB | ≤16 GB | cpu, phone, browser | MIT | active |
| [MTEB (evaluation harness)](#mteb-evaluation-harness) | library | 2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [PyLate](#pylate) | library | 4 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [sentence-transformers](#sentence-transformers) | library | 2 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Tevatron](#tevatron) | library | 16 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [Tokenlearn](#tokenlearn) | library | 2 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [contrastors](#contrastors) | library | 16 GB | ≤16 GB | nvidia | Apache-2.0 | stale |

## Entries

### Distil-then-contrastive recipe (MMLW, stella-pl, KURE)

**classical-method** · by sdadas (Polish); Korea University NLP&AI Lab · needs about <1 MB of memory (estimate) · runs on nvidia · licence: n/a (training recipe) · released 2023 · active

- **What it does:** Adapt an English or multilingual teacher to a language by multilingual knowledge distillation on millions of translated pairs, then contrastive fine-tuning on mined queries with positives and negatives chosen by a strong reranker.
- **Good at:** Produces small local-language retrievers that beat generic multilingual ones on that language's tasks.
- **Weak at:** Depends on a licensed or encumbered teacher or reranker (several Polish models carry the Gemma licence) and on good translated data.
- **What people say:** Documented on the MMLW, stella-pl and KURE model cards; Korean users have asked on the KURE page how the guide model for CachedGISTEmbedLoss was chosen.
- **Links:** [Hugging Face](https://huggingface.co/sdadas/mmlw-retrieval-roberta-large-v2)
- **Discussion:** [1](https://huggingface.co/nlpai-lab/KURE-v1/discussions)
- **Popularity:** 3 Hugging Face likes · 6,048 recent downloads · licence on record: gemma

### FlagEmbedding

**library** · by BAAI · needs about 8 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2023-08 · maintained

- **What it does:** Toolkit for the BGE family: fine-tuning scripts for embedders and rerankers (including hard-negative mining and instruction support), BGE-M3 dense, sparse and multi-vector retrieval, and LLM-based rerankers.
- **Good at:** End-to-end recipe from mining negatives to training and evaluating, and the toolkit ToolRet used to train its tool-retrieval models.
- **Weak at:** Large open-issue backlog and repository activity is slower than Sentence Transformers.
- **Research note (no link, unverified):** KURE-v1 and several Vietnamese and Indic models start from BGE-M3 and train it with sentence-transformers or FlagEmbedding-style pipelines.
- **Links:** [Repo](https://github.com/FlagOpen/FlagEmbedding)
- **Popularity:** 12,384 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40318781) · [2](https://news.ycombinator.com/item?id=39961556) · [3](https://github.com/FlagOpen/FlagEmbedding/issues/21)

### LEAF and mdbr-leaf-ir / mdbr-leaf-mt

**neural-model** · by MongoDB Research · 23M params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser · licence: Apache-2.0 · released 2025-08 · active

- **What it does:** A distillation framework that keeps a small student aligned with its larger teacher so documents can be embedded by the teacher and queries by the student; leaf-ir and leaf-mt are the 23M models, Matryoshka-trained.
- **Good at:** CPU-friendly query-side embedding, interchangeable with the teacher's document vectors, ONNX builds available.
- **Weak at:** English-focused and trained for retrieval or multi-task respectively; the LEAF paper's size ranking is the authors' own claim.
- **What people say:** MongoDB staff pitched it in the Ask HN local-RAG thread as a CPU-only-friendly retrieval embedder.
- **Links:** [Hugging Face](https://huggingface.co/MongoDB/mdbr-leaf-ir) · [Paper](https://arxiv.org/abs/2509.12539)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46616529)
- **Popularity:** 68 Hugging Face likes · 12,590 recent downloads · licence on record: apache-2.0

### Model2Vec

**library** · by MinishLab · 2M to 128M (static) params · needs about 50 MB of memory (estimate) · runs on cpu, phone, browser · licence: MIT · released 2024-07 · active

- **What it does:** Distils a sentence-transformer into a static token-embedding table by passing the vocabulary through it, with no training data needed, then optionally fine-tunes for classification, similarity or regression.
- **Good at:** Distillation in about thirty seconds on CPU, models of about 8 to 30 MB, and inference that needs little more than NumPy.
- **Weak at:** Static vectors cannot model word order or context, so they trail the source transformer on hard retrieval.
- **What people say:** HN commenters say static embedding models are fast and a good middle ground between BM25 and full transformers, but would need code-specific training.
- **Links:** [Repo](https://github.com/MinishLab/model2vec)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46616529)
- **Popularity:** 2,300 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Model2Vec is a library for static models: dense embeddings, sparse retrieval and classifiers that look up a vector per token instead of running a transformer.” [source](https://github.com/MinishLab/model2vec)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49151149) · [2](https://news.ycombinator.com/item?id=49946839)

### MTEB (evaluation harness)

**library** · by Embedding Benchmark community · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2022-04 · active

- **What it does:** Evaluation framework for embedding models across tasks, languages and modalities; used to check a fine-tune did not break general ability.
- **Good at:** Standard way to test your own tuned model on a held-out retrieval or classification suite.
- **Weak at:** Public tasks may not resemble your data; do not rely on them as a substitute for a domain eval set.
- **Research note (no link, unverified):** Used on nearly every model card here, though cards' own claims vary in care.
- **Links:** [Repo](https://github.com/embeddings-benchmark/mteb)
- **Popularity:** 3,528 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48018649) · [2](https://news.ycombinator.com/item?id=48812082)

### PyLate

**library** · by LightOn (Antoine Chaffin, Raphael Sourty) · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024-05 · active

- **What it does:** Library on top of sentence-transformers for training and running ColBERT-style late-interaction models, with contrastive, cached and distillation training, PLAID, WARP and other retrieval backends, and a reranking function; published at CIKM 2025.
- **Good at:** Adds a ColBERT projection to most pre-trained models, multi-GPU training with large effective batches, and indexless reranking.
- **Weak at:** Late-interaction indexes are bigger than single-vector ones, and the page does not list which models were trained with it.
- **Research note (no link, unverified):** Behind GTE-ModernColBERT and other small ColBERT releases in the catalog; few forum threads read.
- **Links:** [Repo](https://github.com/lightonai/pylate)
- **Popularity:** 918 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/lightonai/pylate/issues/142) · [2](https://github.com/lightonai/pylate/pull/223) · [3](https://news.ycombinator.com/item?id=44499863)

### sentence-transformers

**library** · by Hugging Face (Tom Aarsen, maintained for UKP Lab) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2019-07 · active

- **What it does:** Python library to use and train SentenceTransformer, SparseEncoder and CrossEncoder models, with a trainer, many losses (MultipleNegativesRanking, cached, Matryoshka, SPLADE/CSR), distillation examples and embedding quantisation helpers.
- **Good at:** One interface for fine-tuning dense, sparse and reranking models, strong docs and examples, and a de facto standard that other toolkits build on.
- **Weak at:** Training large LLM-based embedders needs bigger GPUs and tuning; major versions bring migration work.
- **Research note (no link, unverified):** The Korean KURE and Polish MMLW authors both document training with its losses and pipelines.
- **Links:** [Repo](https://github.com/huggingface/sentence-transformers) · [Home](https://www.sbert.net/docs/sentence_transformer/training_overview.html)
- **Popularity:** 19,334 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/huggingface/sentence-transformers/issues/695) · [2](https://github.com/huggingface/sentence-transformers/issues/75)

### Tevatron

**library** · by Tevatron (Luyu Gao, Xueguang Ma and community) · needs about 16 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2021-09 · active

- **What it does:** Unified toolkit to train dense retrievers, including multimodal and billion-parameter LLM retrievers, with LoRA, DeepSpeed, FlashAttention and vLLM encoding.
- **Good at:** Fine-tuning LLM-backbone embedders with parameter-efficient methods and multilingual or multimodal data.
- **Weak at:** Aimed at researchers; 16 GB is a floor for LoRA on mid-size backbones, not a guarantee.
- **Research note (no link, unverified):** Linked from the LACONIC sparse retrieval work; no forum threads read.
- **Links:** [Repo](https://github.com/texttron/tevatron)
- **Popularity:** 753 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/texttron/tevatron/issues/103) · [2](https://github.com/texttron/tevatron/issues/129)

### Tokenlearn

**library** · by MinishLab · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024-10 · maintained

- **What it does:** Two-step pre-training for Model2Vec: featurise a dataset into mean token embeddings from a sentence transformer, then train a static model to reproduce them; it produced the potion models, and v2 produced potion-multilingual-128M.
- **Good at:** Better static models than distillation alone and a path to train your own domain or language table.
- **Weak at:** Small project (about a hundred stars) with assumptions about the tokenizer's padding id.
- **Research note (no link, unverified):** Used by MinishLab for its public model releases; few independent reports.
- **Links:** [Repo](https://github.com/MinishLab/tokenlearn)
- **Popularity:** 113 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/MinishLab/tokenlearn/issues/25)

### contrastors

**library** · by Nomic AI · needs about 16 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-01 · stale

- **What it does:** PyTorch toolkit for contrastive pre-training and fine-tuning of embedding models, the code behind Nomic's embedding releases.
- **Good at:** A transparent recipe for contrastive training from scratch.
- **Weak at:** Last push in March 2025 and narrower docs than Sentence Transformers.
- **Research note (no link, unverified):** Referenced for reproducing nomic-embed; little recent discussion.
- **Links:** [Repo](https://github.com/nomic-ai/contrastors)
- **Popularity:** 807 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/nomic-ai/contrastors/issues/79) · [2](https://github.com/nomic-ai/contrastors/issues/52) · [3](https://github.com/nomic-ai/contrastors/issues/47)

## Where to watch

- github.com/huggingface/sentence-transformers releases
- github.com/MinishLab
- github.com/lightonai/pylate
- huggingface.co/blog (Tom Aarsen)
- r/LocalLLaMA fine-tuning threads
