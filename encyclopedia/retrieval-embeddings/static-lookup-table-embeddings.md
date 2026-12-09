# Static (lookup-table) embeddings

*Family: [Retrieval & embeddings](README.md) · 12 entries · maturity: moving-fast · researched 2026-12-02*

Produces text vectors by looking up and averaging pre-computed token vectors, with no transformer run at inference, so it is hundreds of times faster than a normal embedder.

**Uses:** Browser and edge semantic search; Billion-scale dedupe and clustering; Intent matching in voice assistants; Fast first-stage retrieval before a reranker; Code search for coding agents

## State of play

Static embeddings came back in 2024-2025 through Model2Vec (distill any sentence-transformer into a lookup table) and Hugging Face's sentence-transformers StaticEmbedding trainers. MinishLab's potion family (2M to 128M) became the standard choice, and in November 2026 the 'blink' series superseded potion-base-8M and the multilingual and code models at the same sizes. Practitioners describe the trade-off as a real quality loss versus a transformer but a very large speed and size win, good enough for first-stage retrieval, deduplication, intent routing and on-device use. Known limits: weak on word order and long documents, quality of distilled instruction-tuned models (e.g. Qwen3) is poor, and quantized ONNX exports are still ad hoc. Classical word vectors (GloVe, fastText) are the non-neural ancestor and remain in use for tiny classifiers.

## What's still missing

No open static model has been shown to handle long documents or negation well. Static multilingual models above 100M are the only multilingual choices; there is no small static model for low-resource languages. Quantized ONNX and browser builds exist but are ad hoc and under-documented.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [blink-8M](#blink-8m) | neural-model | 30 MB | ≤16 GB | cpu, nvidia, apple, browser, phone, mcu | MIT | active |
| [blink-multilingual-64M](#blink-multilingual-64m) | neural-model | 0.25 GB | ≤16 GB | cpu, nvidia, apple, browser | MIT | active |
| [Model2Vec (library)](#model2vec-library) | library | ? | ? | cpu, nvidia, apple, browser | MIT | active |
| [model2vec-rs](#model2vec-rs) | library | ? | ? | cpu, apple, nvidia | MIT | active |
| [potion-retrieval-32M](#potion-retrieval-32m) | neural-model | 0.13 GB | ≤16 GB | cpu, nvidia, apple, browser | MIT | maintained |
| [potion-science-8M / 32M](#potion-science-8m--32m) | neural-model | 30 MB | ≤16 GB | cpu, nvidia, apple, browser | MIT | maintained |
| [static-retrieval-mrl-en-v1 and static-similarity-mrl-multilingual-v1](#static-retrieval-mrl-en-v1-and-static-similarity-mrl-multilingual-v1) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | maintained |
| [Tokenlearn](#tokenlearn) | library | ? | ? | cpu, nvidia | MIT | active |
| [fastText](#fasttext) | classical-method | 0.1 GB | ≤16 GB | cpu, mcu, phone | MIT | stale |
| [GloVe](#glove) | classical-method | 1 GB | ≤16 GB | cpu | Apache-2.0 (code); vector data under PDDL | stale |
| [potion-base-8M (and 2M / 4M / 32M)](#potion-base-8m-and-2m--4m--32m) | neural-model | 30 MB | ≤16 GB | cpu, nvidia, apple, browser, phone, mcu | MIT | superseded |
| [potion-multilingual-128M](#potion-multilingual-128m) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, browser | MIT | superseded |

## Entries

### blink-8M

**neural-model** · by MinishLab (Minish) · 7.7M params · needs about 30 MB of memory (estimate) · runs on cpu, nvidia, apple, browser, phone, mcu · licence: MIT · released 2026-11 · active

- **What it does:** A 30,000 x 256 token embedding table with mean pooling; the successor to potion-base-8M, same size, English.
- **Good at:** Smallest practical English embedder (31 MB fp32, int8 build available); encodes at CPU speed that a transformer cannot match.
- **Weak at:** No context mixing, so poor at word order and negation; English only.
- **What people say:** Launched this month; the maker states it supersedes potion-base-8M at the same size. Older Model2Vec threads praised fast encoding (10k embeddings in under a second) and asked about the quality gap.
- **Links:** [Hugging Face](https://huggingface.co/minishlab/blink-8M) · [Repo](https://github.com/MinishLab/model2vec)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42164071)
- **Popularity:** 2,300 GitHub stars · 33 Hugging Face likes · 4,161 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/MinishLab/model2vec/issues/209) · [2](https://github.com/MinishLab/model2vec/pull/206)

### blink-multilingual-64M

**neural-model** · by MinishLab (Minish) · 64M params · needs about 0.25 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: MIT · released 2026-11 · active

- **What it does:** A multilingual static embedding table intended to replace potion-multilingual-128M at half the size, with an int8 build.
- **Good at:** Multilingual search on CPU or in the browser without running a transformer.
- **Weak at:** Same static-model limits as above; brand new.
- **Research note (no link, unverified):** Launched this month.
- **Links:** [Hugging Face](https://huggingface.co/minishlab/blink-multilingual-64M)
- **Popularity:** 16 Hugging Face likes · 1,928 recent downloads · licence on record: mit

### Model2Vec (library)

**library** · by MinishLab · memory need unknown · runs on cpu, nvidia, apple, browser · licence: MIT · released 2024-09 · active

- **What it does:** Python library that distills any sentence-transformer into a static model in seconds on CPU, loads potion/blink models and offers training for classification.
- **Good at:** Turn a domain-specific embedder into a tiny fast one; Sentence Transformers and Rust (model2vec-rs) support; ONNX export for browsers.
- **Weak at:** Distilling decoder-LLM embedders (Qwen3) gave disappointing quality; vocabulary customisation edge cases.
- **What people say:** On HN readers asked how large the quality gap really is versus attention models and praised the speed; on GitHub users report disappointing Qwen3 distillations and Windows regressions in 0.8.0.
- **Links:** [Repo](https://github.com/MinishLab/model2vec)
- **Discussion:** [1](https://github.com/MinishLab/model2vec/issues/261) · [2](https://github.com/MinishLab/model2vec/issues/177) · [3](https://news.ycombinator.com/item?id=44021883)
- **Popularity:** 2,300 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Model2Vec is a library for static models: dense embeddings, sparse retrieval and classifiers that look up a vector per token instead of running a transformer.” [source](https://github.com/MinishLab/model2vec)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Dense and sparse models: dense embeddings for semantic search, classification and clustering, and sparse models for inverted-index retrieval as a replacement for BM25.” [source](https://github.com/MinishLab/model2vec)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49151149) · [2](https://news.ycombinator.com/item?id=49946839)

### model2vec-rs

**library** · by MinishLab · memory need unknown · runs on cpu, apple, nvidia · licence: MIT · released 2025-05 · active

- **What it does:** Rust inference crate for Model2Vec static models, much faster than the Python loader.
- **Good at:** Embedding thousands of strings per second in a single binary; used in Rust search tools.
- **Weak at:** Sentence splitting and long-document handling are basic according to HN review of the code.
- **What people say:** HN readers asked how it handles documents longer than the context window and noted the code simply splits into sentences and truncates.
- **Links:** [Repo](https://github.com/MinishLab/model2vec-rs)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44021883)
- **Popularity:** 243 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/MinishLab/model2vec-rs/pull/12) · [2](https://news.ycombinator.com/item?id=44038711)

### potion-retrieval-32M

**neural-model** · by MinishLab · 32M params · needs about 0.13 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: MIT · released 2025-01 · maintained

- **What it does:** A static English embedder fine-tuned specifically for retrieval rather than general similarity, with an official ONNX export.
- **Good at:** Fast first-stage retrieval on CPU for English corpora.
- **Weak at:** Same limits as other static models; 175k monthly downloads suggest solid use but not a flagship.
- **What people say:** Practitioners pick potion-retrieval-32M for retrieval tasks, while potion-base-8M is their go-to for classification and clustering. The trade-off noted is quality versus size.
- **Links:** [Hugging Face](https://huggingface.co/minishlab/potion-retrieval-32M)
- **Family** (as declared on Hugging Face): fine-tuned from [minishlab/potion-base-32M](https://huggingface.co/minishlab/potion-base-32M)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44023356)
- **Popularity:** 34 Hugging Face likes · 167,206 recent downloads · licence on record: mit

### potion-science-8M / 32M

**neural-model** · by MinishLab · 8M / 32M params · needs about 30 MB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: MIT · released 2024-11 · maintained

- **What it does:** Static embedders specialised for scientific text.
- **Good at:** Abstract and paper similarity at near-zero cost.
- **Weak at:** Niche domain; low usage (hundreds of downloads a month).
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/minishlab/potion-science-32M)
- **Popularity:** 2 Hugging Face likes · 448 recent downloads · licence on record: mit

### static-retrieval-mrl-en-v1 and static-similarity-mrl-multilingual-v1

**neural-model** · by sentence-transformers · tens of millions (large lookup tables) params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2024-10 · maintained

- **What it does:** Official Sentence Transformers StaticEmbedding models trained end-to-end with Matryoshka loss, one for English retrieval and one for multilingual similarity.
- **Good at:** Truncatable 1024-d static vectors; many community fine-tunes and a sqlite-vec build exist.
- **Weak at:** The lookup-only approach loses compared to transformers; the Hub download counters are near zero because the weights are mostly consumed by mirrors.
- **What people say:** Qdrant tested static-retrieval-mrl-en-v1 and concluded static embeddings suit mobile, browser extension and offline use where hosting a transformer is impractical, but that you should check quality on your own data.
- **Links:** [Hugging Face](https://huggingface.co/sentence-transformers/static-retrieval-mrl-en-v1) · [Home](https://huggingface.co/blog/static-embeddings)
- **Discussion:** [1](https://qdrant.tech/blog/static-embeddings/)
- **Popularity:** 62 Hugging Face likes · licence on record: apache-2.0

### Tokenlearn

**library** · by MinishLab · memory need unknown · runs on cpu, nvidia · licence: MIT · released 2024 · active

- **What it does:** A training tool that fine-tunes the token table of a distilled static model against a transformer teacher's outputs; it was used to build potion-code-16M-v2.
- **Good at:** Recovering quality after distillation.
- **Weak at:** Little documentation outside the Model2Vec cards.
- **Research note (no link, unverified):** Mentioned only in model cards.
- **Links:** [Repo](https://github.com/MinishLab/tokenlearn)
- **Popularity:** 113 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/MinishLab/tokenlearn/issues/25)

### fastText

**classical-method** · by Meta (Facebook Research) · needs about 0.1 GB of memory (estimate) · runs on cpu, mcu, phone · licence: MIT · released 2016 · stale

- **What it does:** Classical word and subword vector training plus very fast linear text classifiers; trains in minutes on CPU.
- **Good at:** Language identification, topic classification and tiny embedding tables with subword robustness.
- **Weak at:** Archived-style repo (last push 2024-03); word-order-free; replaced by static transformer-distilled tables for retrieval.
- **Research note (no link, unverified):** MinishLab published a blog post titled 'Model2Vec as a fastText alternative' (listed on HN), framing static distillation as the successor.
- **Links:** [Repo](https://github.com/facebookresearch/fastText)
- **Popularity:** 26,494 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/facebookresearch/fastText/issues/276) · [2](https://github.com/facebookresearch/fastText/issues/512) · [3](https://github.com/facebookresearch/fastText/issues/474)

### GloVe

**classical-method** · by Stanford NLP · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 (code); vector data under PDDL · released 2014 · stale

- **What it does:** The classic word vectors from co-occurrence statistics, still used as a teaching baseline and as input features for small classifiers.
- **Good at:** Lightweight word similarity and analogy with no neural network at inference.
- **Weak at:** Out-of-vocabulary words and no context; superseded for retrieval.
- **Research note (no link, unverified):** It is cited as the historical baseline that Model2Vec-style static tables improve on.
- **Links:** [Repo](https://github.com/stanfordnlp/GloVe)
- **Popularity:** 7,240 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/stanfordnlp/GloVe/pull/160) · [2](https://github.com/stanfordnlp/GloVe/issues/15)

### potion-base-8M (and 2M / 4M / 32M)

**neural-model** · by MinishLab · 2M / 4M / 7.6M / 32M params · needs about 30 MB of memory (estimate) · runs on cpu, nvidia, apple, browser, phone, mcu · licence: MIT · released 2024-10 · superseded

- **What it does:** The original Model2Vec 'potion' static embedders distilled from BGE; potion-base-4M is only about 15 MB.
- **Good at:** Tiny downloads for browser components (a user needing a small client-side model was pointed at potion-base-4M); the 8M has over 1M monthly downloads.
- **Weak at:** English only; blink-8M now replaces it; no word-order awareness.
- **What people say:** A user asked for a quantized ONNX to cut download size and was told to use the 4M model instead; another asked about multilingual use and was pointed to the multilingual model.
- **Links:** [Hugging Face](https://huggingface.co/minishlab/potion-base-8M)
- **Discussion:** [1](https://github.com/MinishLab/model2vec/issues/177) · [2](https://huggingface.co/minishlab/potion-base-8M/discussions/5)
- **Popularity:** 87 Hugging Face likes · 1,154,026 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44023356) · [2](https://news.ycombinator.com/item?id=47203790)

### potion-multilingual-128M

**neural-model** · by MinishLab · 128M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: MIT · released 2025-05 · superseded

- **What it does:** A 101-language static embedding table (the largest potion model), with int8 and NF4 community builds.
- **Good at:** Cheap multilingual search and deduplication; 227k monthly downloads.
- **Weak at:** Large for a static model; blink-multilingual-64M now supersedes it.
- **What people say:** A user in the potion-base-8M thread was directed to the multilingual model for non-English RAG.
- **Links:** [Hugging Face](https://huggingface.co/minishlab/potion-multilingual-128M)
- **Discussion:** [1](https://huggingface.co/minishlab/potion-base-8M/discussions/5)
- **Popularity:** 68 Hugging Face likes · 225,465 recent downloads · licence on record: mit

## Where to watch

- github.com/MinishLab (model2vec, tokenlearn, semble)
- huggingface.co/minishlab
- sentence-transformers static-embeddings blog
- HN Show HN posts for 'static embeddings'
