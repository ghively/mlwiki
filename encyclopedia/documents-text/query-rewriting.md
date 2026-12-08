# Query rewriting

*Family: [Documents & text](README.md) · 15 entries · maturity: moving-fast · researched 2026-12-02*

Rewrites or expands a user's search query (resolving conversation context, fixing spelling, adding synonyms or hypothetical answers) so a retriever finds better results.

**Uses:** RAG pipelines and hybrid search (BM25 plus vectors); conversational search that must resolve pronouns; local note and document search tools; e-commerce and site search; spelling and synonym correction

## State of play

The most visible small model is the query-expansion fine-tune from the QMD local search tool: a Qwen3-1.7B based model emitting typed lex, vec and hyde lines that feed BM25, vector and HyDE search, with ninety-five thousand GGUF downloads and language-specific forks. Around it are generic small LLMs fine-tuned for rewriting (Qwen2.5 3B and 7B variants, SlimPLM, e-commerce rewriters) and older T5 models for conversational rewriting (CANARD) and query reformulation. Classic techniques remain in daily use: pseudo-relevance feedback (RM3) in Lucene-based toolkits, synonym lists, SymSpell spelling correction, and learned sparse expansion such as SPLADE. There is no shared standard small model; most teams fine-tune a 0.5B to 4B model on their own query logs. Open problems are knowing when not to rewrite, drift from the user's intent and cheap evaluation.

## What's still missing

No standard small query-rewriting model with a published evaluation and a permissive licence; conversational rewriting (CANARD) checkpoints are from 2021. HyDE is a method rather than a model, so there is nothing to catalogue beyond QMD's tuned version. Reddit threads could not be read in this run.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [E-commerce and domain query-rewriters (Hub community fine-tunes)](#e-commerce-and-domain-query-rewriters-hub-community-fine-tunes) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | mostly Apache-2.0 or MIT | active |
| [IBM Granite 3.2 8B aLoRA RAG query-rewrite](#ibm-granite-32-8b-alora-rag-query-rewrite) | neural-model | 5.5 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | maintained |
| [Mozilla query-intent-detection (MobileBERT)](#mozilla-query-intent-detection-mobilebert) | neural-model | 0.2 GB | ≤16 GB | cpu, phone, browser | Apache-2.0 | active |
| [QMD query-expansion models (tobil)](#qmd-query-expansion-models-tobil) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, apple, amd | MIT (GGUF repo); QMD tool MIT | active |
| [qmd-query-expansion language variants (Japanese, Russian, Qwen3.5-2B, LFM2.5)](#qmd-query-expansion-language-variants-japanese-russian-qwen35-2b-lfm25) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 (Russian); varies | moving-fast |
| [Qwen2.5-7B query rewriters (caraman)](#qwen25-7b-query-rewriters-caraman) | neural-model | 5 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [RM3 pseudo-relevance feedback (Anserini and Pyserini)](#rm3-pseudo-relevance-feedback-anserini-and-pyserini) | classical-method | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [SPLADE and Splade_PP (learned sparse expansion)](#splade-and-splade_pp-learned-sparse-expansion) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-NC-SA-4.0 (Naver, non-commercial); Qdrant/Splade_PP_en_v1 Apache-2.0 | maintained |
| [SymSpell](#symspell) | classical-method | 0.1 GB | ≤16 GB | cpu, browser, phone | MIT | maintained |
| [Synonym, stemming and WordNet expansion (Lucene, Elasticsearch, NLTK)](#synonym-stemming-and-wordnet-expansion-lucene-elasticsearch-nltk) | classical-method | 50 MB | ≤16 GB | cpu | Apache-2.0 (Lucene); WordNet licence for the data | active |
| [castorini t5-base-canard](#castorini-t5-base-canard) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | not declared on the Hub | superseded |
| [doc2query / docT5query and BeIR query-gen](#doc2query--doct5query-and-beir-query-gen) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 for the doc2query org checkpoints; others undeclared | stale |
| [query-expansion Qwen2.5 and Llama-3.2 GGUFs (s-emanuilov)](#query-expansion-qwen25-and-llama-32-ggufs-s-emanuilov) | neural-model | 2.2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 on Qwen builds; Llama 3.2 licence on the 3B Llama build | stale |
| [SlimPLM query rewriting](#slimplm-query-rewriting) | neural-model | 4.5 GB | ≤16 GB | nvidia, apple, cpu | Llama 2 licence | stale |
| [t5-query-reformulation-RL](#t5-query-reformulation-rl) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | stale |

## Entries

### E-commerce and domain query-rewriters (Hub community fine-tunes)

**neural-model** · by community (mudasir13cs, alexdong, rohanawhad and others) · 0.08B to 4B params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: mostly Apache-2.0 or MIT · released 2025-03 · active

- **What it does:** A long tail of T5, Qwen2.5-0.5B and Qwen3.5 fine-tunes for product search, news and knowledge-base query reformulation, some with GGUF.
- **Good at:** Shows the 0.1B to 1B range is enough for narrow domains.
- **Weak at:** Mostly undocumented one-person repos with tiny download counts.
- **Research note (no link, unverified):** No practitioner thread read.
- **Links:** [Hugging Face](https://huggingface.co/alexdong/query-reformulation-knowledge-base-t5-small)
- **Family** (as declared on Hugging Face): fine-tuned from [google-t5/t5-small](https://huggingface.co/google-t5/t5-small)
- **Popularity:** 35 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “The model is designed to transform natural language queries into a set of structured subqueries suitable for retrieval from knowledge graphs like DBpedia and Wikidata.” [source](https://huggingface.co/alexdong/query-reformulation-knowledge-base-t5-small)

### IBM Granite 3.2 8B aLoRA RAG query-rewrite

**neural-model** · by IBM · 8B base plus adapter params · needs about 5.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2025-04 · maintained

- **What it does:** Activated LoRA adapter that rewrites a last chat turn into a standalone search query for RAG; pairs with Granite 3.2 8B.
- **Good at:** Cheap to switch on mid-conversation because the adapter reuses cached context.
- **Weak at:** Needs the 8B base model loaded; limited to what Granite sees.
- **Research note (no link, unverified):** Few likes and almost no downloads recorded; niche, IBM-ecosystem tool.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-3.2-8b-alora-rag-query-rewrite)
- **Popularity:** 4 Hugging Face likes · licence on record: apache-2.0

### Mozilla query-intent-detection (MobileBERT)

**neural-model** · by Mozilla · about 25M (MobileBERT) params · needs about 0.2 GB of memory (estimate) · runs on cpu, phone, browser · licence: Apache-2.0 · released 2025-09 · active

- **What it does:** Small on-device classifier for the intent of a search query (English plus an English-French build) from Mozilla's Firefox AI work; adjacent to rewriting because it decides how to treat a query.
- **Good at:** Fast on-device query understanding.
- **Weak at:** Classification only; very few downloads.
- **Research note (no link, unverified):** No practitioner thread read.
- **Links:** [Hugging Face](https://huggingface.co/Mozilla/mobilebert-query-intent-detection)
- **Popularity:** 29 recent downloads · licence on record: apache-2.0

### QMD query-expansion models (tobil)

**neural-model** · by tobi (QMD project) and community · 1.7B (Qwen3-1.7B base); 2B Qwen3.5 variant params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: MIT (GGUF repo); QMD tool MIT · released 2026-01 · active

- **What it does:** Takes a short query and emits typed expansions: lex lines for BM25, vec lines for dense retrieval and a hyde line with a hypothetical answer passage. Trained with SFT then GRPO and shipped as GGUF for node-llama-cpp.
- **Good at:** Local hybrid search over notes and docs; tiny enough to run next to an embedding model and reranker; typed output maps directly onto separate backends.
- **Weak at:** Tied to a fixed prompt format with a no-think directive; English-first (Japanese, Russian and Vietnamese forks exist).
- **What people say:** The GGUF repo has about ninety-five thousand downloads. The QMD author said on HN that it implements best practices from search teams while staying local and that he was working on better query-expansion fine-tunes. Issues in the QMD repo show users running it on WSL2 and wanting remote Ollama or OpenAI-compatible endpoints.
- **Links:** [Hugging Face](https://huggingface.co/tobil/qmd-query-expansion-1.7B-gguf) · [Repo](https://github.com/tobi/qmd)
- **Family** (as declared on Hugging Face): quantized from [Qwen3-1.7B](../tiny-tinyml-on-device/tiny-language-models-100-600m.md#qwen3-17b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46767190) · [2](https://github.com/tobi/qmd/issues/141) · [3](https://github.com/tobi/qmd/issues/489)
- **Popularity:** 31,820 GitHub stars · 25 Hugging Face likes · 94,557 recent downloads · licence on record: mit

### qmd-query-expansion language variants (Japanese, Russian, Qwen3.5-2B, LFM2.5)

**neural-model** · by community · 1.2B to 2B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 (Russian); varies · released 2026-04 · moving-fast

- **What it does:** Community re-trainings of the QMD query-expansion recipe for other languages and bases (adsholoko ja, AGmind ru, Qwen3.5-2B GGUF, LFM2.5-1.2B).
- **Good at:** Show the recipe is being cloned; small and local.
- **Weak at:** Per-language quality unreviewed.
- **Research note (no link, unverified):** The original tobil GGUF has by far the most downloads in the category, which explains the forks.
- **Links:** [Hugging Face](https://huggingface.co/AGmind/qmd-query-expansion-ru)
- **Family** (as declared on Hugging Face): quantized from [Qwen3-1.7B](../tiny-tinyml-on-device/tiny-language-models-100-600m.md#qwen3-17b)
- **Popularity:** 2 Hugging Face likes · 139 recent downloads · licence on record: apache-2.0

### Qwen2.5-7B query rewriters (caraman)

**neural-model** · by caraman (community) · 7.6B params · needs about 5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** 7B rewriter plus an MTRAG conversational-RAG variant that rewrites the last turn into a standalone query.
- **Good at:** Multi-turn rewriting for conversational RAG.
- **Weak at:** Large for such a small task; one-person project.
- **What people say:** One practitioner running Qwen2.5-7B-AWQ on an RTX 4000 Ada for query routing, analysis and rewriting in a RAG pipeline reports only modest generation speed, and plans to merge the separate LLM calls into one to cut latency. The comment is about a general Qwen2.5-7B setup, not the caraman rewriter models specifically.
- **Links:** [Hugging Face](https://huggingface.co/caraman/Qwen2.5-7B-query-rewriter)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47161787)
- **Popularity:** 3 Hugging Face likes · 299 recent downloads · licence on record: apache-2.0

### RM3 pseudo-relevance feedback (Anserini and Pyserini)

**classical-method** · by Castorini / Waterloo · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2015-10 · active

- **What it does:** Classical query expansion: run the query, take terms from the top results and add them to the query with weights.
- **Good at:** Strong, model-free expansion for BM25 that needs no GPU or training.
- **Weak at:** Can drift when the first results are poor; adds latency from a second search.
- **Research note (no link, unverified):** Anserini and Pyserini are both still pushed daily; RM3 is the standard thing new neural rewriters are compared against.
- **Links:** [Repo](https://github.com/castorini/pyserini) · [Home](https://github.com/castorini/anserini)
- **Popularity:** 2,243 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Pyserini is a Python toolkit for reproducible information retrieval research with sparse and dense representations.” [source](https://github.com/castorini/pyserini)

### SPLADE and Splade_PP (learned sparse expansion)

**neural-model** · by Naver Labs Europe; Qdrant mirror · about 110M (BERT-base) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-NC-SA-4.0 (Naver, non-commercial); Qdrant/Splade_PP_en_v1 Apache-2.0 · released 2021-07 · maintained

- **What it does:** Expands both queries and documents into weighted sparse term vectors including related words, so a keyword index can match meaning.
- **Good at:** Query expansion inside an inverted index with no separate rewriter step.
- **Weak at:** Naver weights are non-commercial; needs a sparse-capable index.
- **What people say:** Users on the SPLADE GitHub call it a very good, well-tested sparse encoder and an alternative to BM25, and one startup wants to put it in a commercial search product but asked about licensing. The main complaints are that it is trained on English only, so people ask for multilingual versions and report unsatisfying results when adapting it to Chinese. Others report practical friction such as slow evaluation on MSMARCO and trouble exporting a trained model to ONNX.
- **Links:** [Hugging Face](https://huggingface.co/naver/splade-v3) · [Repo](https://github.com/naver/splade)
- **Discussion:** [1](https://github.com/naver/splade/issues/28) · [2](https://github.com/naver/splade/issues/52) · [3](https://github.com/naver/splade/issues/44) · [4](https://github.com/naver/splade/issues/9) · [5](https://github.com/naver/splade/issues/47)
- **Popularity:** 1,021 GitHub stars · 122 Hugging Face likes · 80,881 recent downloads · licence on record: cc-by-nc-sa-4.0

### SymSpell

**classical-method** · by Wolf Garbe · needs about 0.1 GB of memory (estimate) · runs on cpu, browser, phone · licence: MIT · released 2014-03 · maintained

- **What it does:** Spelling correction and fuzzy matching using symmetric-delete lookup, claimed to be orders of magnitude faster than edit-distance scans.
- **Good at:** Fixing typos in search queries in microseconds with a frequency dictionary.
- **Weak at:** No context awareness; needs a dictionary per language.
- **What people say:** Developers use SymSpell for on-device spell checking, for example in an Android keyboard and a local proofreading tool. Its author notes the maximum edit distance can be raised above the default of 2 to catch more errors, and disputes a comparison that used a WebAssembly port.
- **Links:** [Repo](https://github.com/wolfgarbe/SymSpell)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46221227) · [2](https://news.ycombinator.com/item?id=50487403) · [3](https://news.ycombinator.com/item?id=46910564) · [4](https://news.ycombinator.com/item?id=46914198)
- **Popularity:** 3,497 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “The Symmetric Delete spelling correction algorithm reduces the complexity of edit candidate generation and dictionary lookup for a given Damerau-Levenshtein distance.” [source](https://github.com/wolfgarbe/SymSpell)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Lookup provides a very fast spelling correction of single words.” [source](https://github.com/wolfgarbe/SymSpell)

### Synonym, stemming and WordNet expansion (Lucene, Elasticsearch, NLTK)

**classical-method** · by community · needs about 50 MB of memory (estimate) · runs on cpu · licence: Apache-2.0 (Lucene); WordNet licence for the data · released 2000 · active

- **What it does:** Rule and dictionary based rewriting at index or query time: stemmers, synonym filters, stopword lists, phrase detection.
- **Good at:** Predictable, auditable query behaviour with no model.
- **Weak at:** Manual curation, domain drift, no context.
- **Research note (no link, unverified):** No specific thread read; kept as the baseline every neural rewriter has to beat.
- **Links:** [Home](https://github.com/castorini/anserini)
- **Popularity:** 1,265 GitHub stars · licence on record: Apache-2.0

### castorini t5-base-canard

**neural-model** · by Waterloo Castorini lab · 0.22B params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: not declared on the Hub · released 2021-06 · superseded

- **What it does:** T5-base trained on the CANARD dataset to turn a follow-up question into a self-contained one given the conversation history.
- **Good at:** Classic conversational query rewriting baseline.
- **Weak at:** 2021 model, small training set, no maintained successor from the same group.
- **Research note (no link, unverified):** No practitioner thread read.
- **Links:** [Hugging Face](https://huggingface.co/castorini/t5-base-canard)
- **Popularity:** 4 Hugging Face likes · 669 recent downloads
- **When to use it, from the project's page** (picked by a model, not rewritten): “This model is trained for conversational question rewriting.” [source](https://huggingface.co/castorini/t5-base-canard)

### doc2query / docT5query and BeIR query-gen

**neural-model** · by Castorini, BeIR and doc2query contributors · 60M to 770M (T5 small to large) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 for the doc2query org checkpoints; others undeclared · released 2019-11 · stale

- **What it does:** T5 models that generate likely queries for a document; used to expand documents at index time or to create synthetic training queries.
- **Good at:** Index-time expansion that costs nothing at query time.
- **Weak at:** Expands documents rather than rewriting user queries; MS MARCO-era.
- **Research note (no link, unverified):** Widely referenced baseline; the Anserini and Pyserini toolkits still ship the docTTTTTquery reference.
- **Links:** [Hugging Face](https://huggingface.co/doc2query/msmarco-t5-base-v1) · [Repo](https://github.com/castorini/docTTTTTquery)
- **Popularity:** 378 GitHub stars · 6 Hugging Face likes · 782 recent downloads · licence on record: apache-2.0

### query-expansion Qwen2.5 and Llama-3.2 GGUFs (s-emanuilov)

**neural-model** · by s-emanuilov (community) · 3B and 7B params · needs about 2.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 on Qwen builds; Llama 3.2 licence on the 3B Llama build · released 2025-01 · stale

- **What it does:** Instruction-tuned small LLMs that expand a query into several variants for retrieval, packaged as GGUF.
- **Good at:** Drop-in expansion for RAG without training anything.
- **Weak at:** Unmaintained since early 2025; no published evaluation.
- **Links:** [Hugging Face](https://huggingface.co/s-emanuilov/query-expansion-Qwen2.5-3B-GGUF)
- **Popularity:** 1 Hugging Face likes · 248 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “This model is designed for enhancing search and retrieval systems by generating semantically relevant query expansions.” [source](https://huggingface.co/s-emanuilov/query-expansion-Qwen2.5-3B-GGUF)

### SlimPLM query rewriting

**neural-model** · by SlimPLM authors (zstanjj) · 6.7B params · needs about 4.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Llama 2 licence · released 2024-02 · stale

- **What it does:** Rewriting model from a paper on using a small proxy model to decide when retrieval is needed and to craft the retrieval query.
- **Good at:** Research reference for query rewriting driven by a small model's draft answer.
- **Weak at:** Llama 2 base, little uptake.
- **Research note (no link, unverified):** No practitioner thread read.
- **Links:** [Hugging Face](https://huggingface.co/zstanjj/SlimPLM-Query-Rewriting)
- **Popularity:** 9 Hugging Face likes · 23 recent downloads · licence on record: llama2

### t5-query-reformulation-RL

**neural-model** · by prhegde (community) · 0.22B (T5-base) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-04 · stale

- **What it does:** T5 trained with reinforcement learning to reformulate queries toward better retrieval; GGUF conversion available.
- **Good at:** A real CPU-sized rewriter you can fine-tune.
- **Weak at:** Small demo-scale repo with few users.
- **Research note (no link, unverified):** No practitioner thread read.
- **Links:** [Hugging Face](https://huggingface.co/prhegde/t5-query-reformulation-RL)
- **Popularity:** 7 Hugging Face likes · 52 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “This is a generative model designed specifically for search query rewriting, employing a sequence-to-sequence architecture for generating reformulated queries.” [source](https://huggingface.co/prhegde/t5-query-reformulation-RL)

## Where to watch

- github.com/tobi/qmd and huggingface.co/tobil
- github.com/castorini (Anserini, Pyserini)
- huggingface.co/Mozilla
- arxiv searches for query rewriting for RAG and HyDE
- r/LocalLLaMA and r/Rag (not directly readable by this run)
