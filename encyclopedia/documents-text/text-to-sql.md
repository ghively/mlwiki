# Text-to-SQL

*Family: [Documents & text](README.md) · 25 entries · maturity: moving-fast · researched 2026-12-02*

Turns a plain-language question plus a database schema into an executable SQL query.

**Uses:** chat with your database; analyst SQL assistants and IDE helpers; BI and dashboard question boxes; on-device or private data querying; synthetic training data for other models

## State of play

Open 7B models trained with execution feedback (Arctic-Text2SQL-R1, SQL-R1, OmniSQL, XiYanSQL-QwenCoder, Think2SQL) reached 2025 as the strongest things that fit on a single consumer GPU, with 3B and even 0.5B variants for phones and CPUs. The older purpose-built models (SQLCoder, NSQL, DuckDB-NSQL, CodeS) are still widely downloaded and sit in Ollama, but have not been updated since 2024. Small fine-tunes of Qwen2.5-Coder and the Qwen3.5 small series are now the common homemade route, and a 2026 HN experiment found a fine-tuned 2B beating an untuned 12B on a structured-output task. The surrounding tool layer is shifting: Vanna was archived in 2026-02 while semantic-layer products such as WrenAI grew. Open problems are large real schemas, dialect-specific SQL and trusting generated queries without execution checks. A 2025 self-hosting write-up found 14B-class quantised models usable on a 16 GB GPU for easy and moderate questions but weaker on hard ones; secondary 2026 summaries report that retry loops around 1B-8B models fix syntax errors but not schema linking (not verified against a primary study).

## What's still missing

No small open model reliably handles large enterprise schemas or non-SQLite dialects without a retrieval layer. The 32B OmniSQL and XiYan variants do not fit in 16 GB even quantised.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Arctic-Text2SQL-R1-7B](#arctic-text2sql-r1-7b) | neural-model | 5 GB | ≤16 GB | nvidia, apple, cpu, amd | Apache-2.0 | maintained |
| [distil-qwen3-4b-text2sql](#distil-qwen3-4b-text2sql) | neural-model | 2.8 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | maintained |
| [FINER-SQL (0.5B, 3B, 4B)](#finer-sql-05b-3b-4b) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, phone | not declared on the original repos (GGUF quants list Apache-2.0) | active |
| [Gemma-3-1B text-to-SQL (LiteRT) and MNN-Pocket-0.3B-Text2SQL](#gemma-3-1b-text-to-sql-litert-and-mnn-pocket-03b-text2sql) | neural-model | 0.5 GB | ≤16 GB | phone, cpu, npu | Gemma terms (gated) and Apache-2.0 | active |
| [OmniSQL (7B and 14B)](#omnisql-7b-and-14b) | neural-model | 5 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | maintained |
| [OmniSQL-32B (Q4_K_M)](#omnisql-32b-q4_k_m) | neural-model | 22 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Outlines and XGrammar (grammar-constrained decoding)](#outlines-and-xgrammar-grammar-constrained-decoding) | library | 0.1 GB | ≤16 GB | nvidia, cpu, apple, amd | Apache-2.0 | active |
| [Qwen2.5-Coder (7B and 14B Instruct) as general SQL generator](#qwen25-coder-7b-and-14b-instruct-as-general-sql-generator) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 (7B, 14B) | maintained |
| [Qwen3-Coder-30B-A3B-Instruct (Q4_K_M)](#qwen3-coder-30b-a3b-instruct-q4_k_m) | neural-model | 20 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Qwen3.5 small models as fine-tune targets (0.8B, 2B, 4B)](#qwen35-small-models-as-fine-tune-targets-08b-2b-4b) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 | active |
| [SQL-R1 (3B, 7B, 14B)](#sql-r1-3b-7b-14b) | neural-model | 2.5 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | maintained |
| [sqlglot](#sqlglot) | library | 0.1 GB | ≤16 GB | cpu, browser | MIT | active |
| [Think2SQL (3B, 4B, 7B)](#think2sql-3b-4b-7b) | neural-model | 2.5 GB | ≤16 GB | nvidia, apple, cpu | 3B Apache-2.0; 7B repo declares none | maintained |
| [Vanna and WrenAI (open text-to-SQL frameworks)](#vanna-and-wrenai-open-text-to-sql-frameworks) | tool-app | 4.5 GB | ≤16 GB | cpu, nvidia, apple | Vanna MIT (archived 2026-02); WrenAI see repo (GitHub reports no single SPDX id) | maintained |
| [XiYanSQL-QwenCoder (3B, 7B, 14B)](#xiyansql-qwencoder-3b-7b-14b) | neural-model | 2.5 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | maintained |
| [Chat2DB-SQL-7B](#chat2db-sql-7b) | neural-model | 4.5 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | stale |
| [CodeS (1B, 3B, 7B)](#codes-1b-3b-7b) | neural-model | 1 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | stale |
| [DuckDB-NSQL-7B](#duckdb-nsql-7b) | neural-model | 4.5 GB | ≤16 GB | nvidia, apple, cpu | Llama 2 community licence | stale |
| [natural-sql-7b](#natural-sql-7b) | neural-model | 4.5 GB | ≤16 GB | nvidia, apple, cpu | CC-BY-SA-4.0 | stale |
| [NSQL (350M and Llama-2 7B)](#nsql-350m-and-llama-2-7b) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple | BSD-3-Clause (350M); Llama 2 licence (7B) | stale |
| [PICARD with T5 (Spider checkpoints)](#picard-with-t5-spider-checkpoints) | neural-model | 3 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | superseded |
| [pip-sql-1.3b and prem-1B-SQL](#pip-sql-13b-and-prem-1b-sql) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 | stale |
| [SQLCoder 34B alpha (Q4_K_M)](#sqlcoder-34b-alpha-q4_k_m) | neural-model | 21 GB | 32 GB class | nvidia, apple, amd, cpu | CC-BY-SA-4.0 | superseded |
| [SQLCoder-7b-2 and llama-3-sqlcoder-8b](#sqlcoder-7b-2-and-llama-3-sqlcoder-8b) | neural-model | 4.5 GB | ≤16 GB | nvidia, apple, cpu | CC-BY-SA-4.0 (Llama 3 base terms may also apply to the 8B) | stale |
| [t5-small-awesome-text-to-sql](#t5-small-awesome-text-to-sql) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | stale |

## Entries

### Arctic-Text2SQL-R1-7B

**neural-model** · by Snowflake · 7.6B params · needs about 5 GB of memory (estimate) · runs on nvidia, apple, cpu, amd · licence: Apache-2.0 · released 2025-05 · maintained

- **What it does:** Qwen2.5-Coder based model tuned with GRPO using only execution correctness and syntax validity as reward; the card positions it as outperforming many much larger models on standard text-to-SQL suites.
- **Good at:** Reasoning-style SQL generation on one GPU; GGUF quants (mradermacher) available for llama.cpp.
- **Weak at:** Card says not for production without validation; weaker on enterprise-style benchmarks than on classic ones; longer outputs because of reasoning.
- **Research note (no link, unverified):** Most downloaded of the 2025 reasoning text-to-SQL models on the Hub; community GGUF and fine-tune derivatives appeared quickly.
- **Links:** [Hugging Face](https://huggingface.co/Snowflake/Arctic-Text2SQL-R1-7B) · [Repo](https://github.com/snowflakedb/ArcticTraining) · [Paper](https://arxiv.org/abs/2505.20315)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen2.5-Coder-7B-Instruct](../documents-text/table-question-answering-legacy.md#qwen25-coder-7b-instruct)
- **Popularity:** 294 GitHub stars · 85 Hugging Face likes · 5,607 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Arctic-Text2SQL-R1-7B is a 7-billion-parameter Text-to-SQL model fine-tuned using Group Relative Policy Optimization (GRPO) with a simple execution-based reward signal.” [source](https://huggingface.co/Snowflake/Arctic-Text2SQL-R1-7B)
- **Discussions that name it:** [1](https://github.com/snowflakedb/ArcticTraining/pull/186)

### distil-qwen3-4b-text2sql

**neural-model** · by Distil Labs · 4B params · needs about 2.8 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-01 · maintained

- **What it does:** Qwen3-4B distilled from a very large teacher for SQLite-style single or two-table schemas, with a 4-bit GGUF.
- **Good at:** Compact model for simple schemas where the prompt supplies the DDL.
- **Weak at:** Trained on a narrow task format (one or two tables); the headline comparison is the company's own.
- **Research note (no link, unverified):** Small download counts; part of a wider trend of per-task distilled small models.
- **Links:** [Hugging Face](https://huggingface.co/distil-labs/distil-qwen3-4b-text2sql)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-4B](../general-purpose-local-llms/general-purpose-small-chat-and-reasoning-llms-1-14b.md#qwen3-4b)
- **Popularity:** 13 Hugging Face likes · 42 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “A fine-tuned Qwen3-4B model for converting natural language questions into SQL queries.” [source](https://huggingface.co/distil-labs/distil-qwen3-4b-text2sql)

### FINER-SQL (0.5B, 3B, 4B)

**neural-model** · by Griffith University big-data group · 0.5B, 3.1B, 4B params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: not declared on the original repos (GGUF quants list Apache-2.0) · released 2025-11 · active

- **What it does:** Very small text-to-SQL models tuned on BIRD, with a companion 0.6B schema reranker (GRAST-SQL).
- **Good at:** Smallest dedicated SQL models with research backing; the 0.5B runs on a phone or CPU.
- **Weak at:** Tuned on BIRD-style questions, so general schemas may need more tuning; licence unclear.
- **Research note (no link, unverified):** A few hundred monthly downloads.
- **Links:** [Hugging Face](https://huggingface.co/griffith-bigdata/FINER-SQL-3B-BIRD)
- **Popularity:** 2 Hugging Face likes · 687 recent downloads

### Gemma-3-1B text-to-SQL (LiteRT) and MNN-Pocket-0.3B-Text2SQL

**neural-model** · by Google AI Edge (litert-community) and community · 1B and 0.3B params · needs about 0.5 GB of memory (estimate) · runs on phone, cpu, npu · licence: Gemma terms (gated) and Apache-2.0 · released 2025-06 · active

- **What it does:** Phone-targeted text-to-SQL fine-tunes: a Gemma 3 1B LiteRT build and a 0.3B model tuned on Gretel synthetic SQL for the MNN runtime.
- **Good at:** On-device SQL generation under a gigabyte.
- **Weak at:** Simple SQLite-style queries only; the Gemma build is gated.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/litert-community/gemma3-1b-ft-text-to-sql)
- **Family** (as declared on Hugging Face): fine-tuned from [google/gemma-3-1b-pt](https://huggingface.co/google/gemma-3-1b-pt)
- **Popularity:** 12 Hugging Face likes · licence on record: gemma

### OmniSQL (7B and 14B)

**neural-model** · by RUC KB Reasoning group (Renmin University) · 7.6B and 14.8B (a 32B exists but exceeds 16 GB) params · needs about 5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2025-03 · maintained

- **What it does:** Family trained on SynSQL-2.5M, a 2.5-million-sample synthetic text-to-SQL dataset with chain-of-thought solutions spanning over sixteen thousand databases; released under Apache-2.0 with the data.
- **Good at:** Strong general SQL across dialect styles for its size; open data lets you fine-tune on your own schema; 14B runs in about 9 GB at 4-bit.
- **Weak at:** Chain-of-thought output is long; synthetic data can miss odd real-world schemas.
- **What people say:** The only relevant reports are GitHub issues, where users trying OmniSQL-7B and the larger variants say they could not reproduce the published BIRD dev results with the provided scripts and ended up with lower scores. Others hit data-quality snags in SynSQL-2.5M, such as gold SQL returning empty results on complex queries and a malformed database name in tables.json that breaks the processing script.
- **Links:** [Hugging Face](https://huggingface.co/seeklhy/OmniSQL-7B) · [Repo](https://github.com/RUCKBReasoning/OmniSQL) · [Paper](https://arxiv.org/abs/2503.02240)
- **Discussion:** [1](https://github.com/RUCKBReasoning/OmniSQL/issues/35) · [2](https://github.com/RUCKBReasoning/OmniSQL/issues/26) · [3](https://github.com/RUCKBReasoning/OmniSQL/issues/16) · [4](https://github.com/RUCKBReasoning/OmniSQL/issues/11) · [5](https://github.com/RUCKBReasoning/OmniSQL/issues/6)
- **Popularity:** 456 GitHub stars · 20 Hugging Face likes · 2,215 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/RUCKBReasoning/OmniSQL/issues/12)

### OmniSQL-32B (Q4_K_M)

**neural-model** · by Renmin University / seeklhy · 32B params · needs about 22 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-03 · active

- **What it does:** Qwen2.5-Coder-based model trained specifically for text-to-SQL.
- **Good at:** Complex multi-table SQL generation.
- **Weak at:** Single-purpose; GGUF community-made (mradermacher).
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/seeklhy/OmniSQL-32B)
- **Popularity:** 15 Hugging Face likes · 144 recent downloads · licence on record: apache-2.0

### Outlines and XGrammar (grammar-constrained decoding)

**library** · by dottxt and the MLC team · needs about 0.1 GB of memory (estimate) · runs on nvidia, cpu, apple, amd · licence: Apache-2.0 · released 2023-03 · active

- **What it does:** Force a local model to emit only text that matches a grammar or schema, so generated SQL or JSON is always syntactically valid.
- **Good at:** Makes tiny models safer for SQL by banning invalid tokens.
- **Weak at:** Guarantees syntax, not correctness or safety of the query.
- **What people say:** Practitioners say open-weight models served with Outlines or XGrammar can enforce schemas that hosted APIs restrict, such as recursive schemas, complex enums and numeric constraints. One commenter calls them mature and widely used by open-source tools, while another warns that results differ between backends.
- **Links:** [Repo](https://github.com/dottxt-ai/outlines) · [Home](https://github.com/mlc-ai/xgrammar)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44390449) · [2](https://news.ycombinator.com/item?id=45931870) · [3](https://news.ycombinator.com/item?id=48836284) · [4](https://news.ycombinator.com/item?id=46346739)
- **Popularity:** 16,032 GitHub stars · licence on record: Apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “This example shows how to convert a free-form customer email into a structured service ticket.” [source](https://github.com/dottxt-ai/outlines)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46654094)

### Qwen2.5-Coder (7B and 14B Instruct) as general SQL generator

**neural-model** · by Alibaba Qwen · 7.6B and 14.8B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 (7B, 14B) · released 2024-11 · maintained

- **What it does:** General coding models that people widely run for text-to-SQL without any SQL-specific tuning; the 14B at 4-bit fits a 16 GB GPU.
- **Good at:** Solid default for easy and moderate questions; easy to serve with Ollama or llama.cpp; long context for bigger schemas.
- **Weak at:** Falls behind on hard multi-join questions and schema linking; 4-bit loses some accuracy.
- **What people say:** A self-hosting write-up testing 14B and 32B quantised Qwen2.5-Coder found them comparable to frontier models on easy and moderate questions but clearly behind on hard ones, and that 4-bit was responsive but less accurate; minimal prompts with a JSON reply helped.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen2.5-Coder 7B (base)](../mid-size-single-job-llms/fill-in-the-middle-code-completion.md#qwen25-coder-7b-base); others here built on it: [VeriPrefer (preference-tuned Verilog coders)](../mid-size-single-job-llms/hardware-description-verilog-rtl-coders.md#veriprefer-preference-tuned-verilog-coders), [SWE-agent-LM-7B](../mid-size-single-job-llms/small-coding-agents.md#swe-agent-lm-7b), [Arctic-Text2SQL-R1-7B](../documents-text/table-question-answering-legacy.md#arctic-text2sql-r1-7b), [NextCoder (7B, 14B)](../mid-size-single-job-llms/small-coding-agents.md#nextcoder-7b-14b), [nomic-embed-code](../retrieval-embeddings/code-embeddings-and-code-search.md#nomic-embed-code), [ChiseLLM (7B, 32B)](../mid-size-single-job-llms/hardware-description-verilog-rtl-coders.md#chisellm-7b-32b) and 6 more
- **Discussion:** [1](https://blog.nilenso.com/blog/2025/05/27/experimenting-with-self-hosted-llms-for-text-to-sql/)
- **Popularity:** 870 Hugging Face likes · 1,640,323 recent downloads · licence on record: apache-2.0

### Qwen3-Coder-30B-A3B-Instruct (Q4_K_M)

**neural-model** · by Alibaba Qwen · 30B (3B active) params · needs about 20 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-07 · active

- **What it does:** MoE code model that also writes SQL and regex/spreadsheet formulas.
- **Good at:** Fast SQL, regex and formula generation.
- **Weak at:** General-purpose coder, not SQL-specialised.
- **What people say:** One commenter calls Qwen3-Coder-30B-A3B an outdated non-reasoning model that newer models from the same family beat at a smaller size. Others use it as a coding agent: one plans to keep running it under llama-server, and another pairs it with a planner model under vLLM and OpenCode.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen3-Coder-30B-A3B-Instruct](../mid-size-single-job-llms/fill-in-the-middle-code-completion.md#qwen3-coder-30b-a3b-instruct)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50181243) · [2](https://news.ycombinator.com/item?id=50178271) · [3](https://news.ycombinator.com/item?id=48522459)
- **Popularity:** 1,214 Hugging Face likes · 1,225,804 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49918498)

### Qwen3.5 small models as fine-tune targets (0.8B, 2B, 4B)

**neural-model** · by Alibaba Qwen (fine-tunes by many community authors) · 0.8B, 2B, 4B params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 · released 2026-03 · active

- **What it does:** General small models that people LoRA-tune for text-to-SQL; Hub has Qwen3.5 0.8B to 9B text2sql fine-tunes from several authors.
- **Good at:** Cheap to tune on a Mac or one GPU for your own schema.
- **Weak at:** Out-of-the-box they do not follow SQL-only output formats reliably.
- **What people say:** An HN poster fine-tuned 0.8B, 2B and 4B on text-to-SQL with LoRA on a 64 GB Mac and reported the 2B beating an untuned Mistral-Nemo 12B on semantic accuracy; larger models often computed the answer and returned a number instead of SQL.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3.5-0.8B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3.5-0.8B-Base](https://huggingface.co/Qwen/Qwen3.5-0.8B-Base); others here built on it: [OvisOCR3](../documents-text/document-ocr-and-parsing-small-vlms.md#ovisocr3), [Holo3.1 (0.8B, 4B, 9B)](../agents-safety/gui-action-and-computer-use-agent-models-ui-tars-fara-holo-ui-venus-ma.md#holo31-08b-4b-9b), [Hindsight (agent memory system) and hs-decide-1-flash](../agents-safety/memory-extraction-and-query-expansion.md#hindsight-agent-memory-system-and-hs-decide-1-flash), [Umless-Lite-0.8B (and Umless app)](../how-people-use-them-app-level-categories/dictation-transcript-clean-up-and-rewrite-models.md#umless-lite-08b-and-umless-app), [ColQwen3.5-0.8B / 2B Embedding (leo-vnuuet)](../retrieval-embeddings/visual-document-retrieval.md#colqwen35-08b--2b-embedding-leo-vnuuet), [vLLM Semantic Router d3 decision models (d3-edge, d3-lite, d3-nano, d3-mini)](../documents-text/zero-shot-and-few-shot-text-classification.md#vllm-semantic-router-d3-decision-models-d3-edge-d3-lite-d3-nano-d3-mini)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47261700)
- **Popularity:** 861 Hugging Face likes · 1,811,347 recent downloads · licence on record: apache-2.0

### SQL-R1 (3B, 7B, 14B)

**neural-model** · by SQL-R1 authors (HF mirror by MPX0222forHF) · 3B, 7.6B, 14.8B params · needs about 2.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2025-05 · maintained

- **What it does:** Reinforcement-learning trained text-to-SQL models in three sizes that reason before writing SQL.
- **Good at:** Small RL-tuned options down to 3B with community GGUF quants.
- **Weak at:** Mirror repos only; sparse documentation; slower because of reasoning traces.
- **Research note (no link, unverified):** GGUF quants by mradermacher exist for all three sizes.
- **Links:** [Hugging Face](https://huggingface.co/MPX0222forHF/SQL-R1-7B)
- **Popularity:** 7 Hugging Face likes · 51 recent downloads · licence on record: apache-2.0

### sqlglot

**library** · by Toby Mao (community) · needs about 0.1 GB of memory (estimate) · runs on cpu, browser · licence: MIT · released 2021-03 · active

- **What it does:** Pure-Python SQL parser, transpiler and optimiser for many dialects; the standard way to validate, normalise and translate model-generated SQL.
- **Good at:** Checking that generated SQL parses, rewriting between dialects, and pulling out table and column references for guardrails.
- **Weak at:** Cannot tell whether the query answers the question.
- **What people say:** Practitioners use sqlglot to parse and check model-written SQL; the QWED verification layer uses it to flag injection and dangerous queries. One user porting BigQuery to Postgres with Opus found the agent built a bespoke query builder on top of sqlglot despite passing unit tests, and another team skipped it because it is Python and their codebase is Go.
- **Links:** [Repo](https://github.com/tobymao/sqlglot)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46666485) · [2](https://news.ycombinator.com/item?id=48675609) · [3](https://news.ycombinator.com/item?id=46910680)
- **Popularity:** 9,840 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “SQLGlot is a no-dependency SQL parser, transpiler, optimizer, and engine.” “It aims to read a wide variety of SQL inputs and output syntactically and semantically correct SQL in the targeted dialects.” [source](https://github.com/tobymao/sqlglot)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It can be used to format SQL or translate between over 30 dialects like DuckDB, Presto / Trino, Spark / Databricks, Snowflake, and BigQuery.” [source](https://github.com/tobymao/sqlglot)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48815356) · [2](https://news.ycombinator.com/item?id=48665872)

### Think2SQL (3B, 4B, 7B)

**neural-model** · by Simone Papicchio et al. · 3B, 4B, 7B (plus 8B and 14B variants) params · needs about 2.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: 3B Apache-2.0; 7B repo declares none · released 2025-04 · maintained

- **What it does:** Qwen-based models trained to reason about schema and question before emitting SQL, with versions refreshed in 2026-02.
- **Good at:** Open research code and several small sizes.
- **Weak at:** Licence inconsistent across checkpoints; small user base.
- **Research note (no link, unverified):** Community GGUF builds exist for 3B, 4B, 8B and 14B.
- **Links:** [Hugging Face](https://huggingface.co/simone-papicchio/Think2SQL-7B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen2.5-Coder-7B-Instruct](../documents-text/table-question-answering-legacy.md#qwen25-coder-7b-instruct)
- **Popularity:** 10 Hugging Face likes · 39 recent downloads

### Vanna and WrenAI (open text-to-SQL frameworks)

**tool-app** · by Vanna AI and Canner · n/a (bring your own model) params · needs about 4.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Vanna MIT (archived 2026-02); WrenAI see repo (GitHub reports no single SPDX id) · released 2023-05 · maintained

- **What it does:** Retrieval and semantic-layer frameworks that wrap a model with schema context, example queries and a UI for chatting with a database. Vanna is archived; WrenAI is still active.
- **Good at:** Handles the schema retrieval and business-definition work that raw models skip.
- **Weak at:** Quality depends on the LLM underneath; Vanna no longer receives updates.
- **What people say:** The MotherDuck engineer in the HN thread pointed to Vanna, Dataherald and similar as the common stack built around foundation models with schema filtering and example retrieval.
- **Links:** [Repo](https://github.com/Canner/WrenAI) · [Home](https://github.com/vanna-ai/vanna)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39133690)
- **Popularity:** 18,467 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Wren is a governed semantic layer expressed in MDL (models, metrics, relationships), paired with an AI context layer (memory, examples, unstructured knowledge) and a governed execution engine that runs those definitions across 22+ sources.” [source](https://github.com/Canner/WrenAI)

### XiYanSQL-QwenCoder (3B, 7B, 14B)

**neural-model** · by Alibaba XGenerationLab · 3.1B, 7.6B, 14.8B (32B exceeds budget) params · needs about 2.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2025-04 · maintained

- **What it does:** Text-to-SQL fine-tunes of Qwen2.5-Coder that power the XiYan-SQL multi-generator framework; the 3B is one of the few strong options small enough for laptops.
- **Good at:** A sensible 3B choice and a whole size ladder under one licence; multi-dialect training.
- **Weak at:** Best results come from the full XiYan-SQL ensemble pipeline, not the single model.
- **What people say:** The GitHub comments are mostly questions rather than reviews: people ask how well the model generalizes across databases, Chinese and English prompts, and varied instruction phrasing, and they ask for the framework's source code to be released. One user of the MCP setup with the 32B variant reports that listing the first 20 rows of a table takes 6-10 seconds, much slower than querying the database directly. There is little firsthand praise or comparison in these comments.
- **Links:** [Hugging Face](https://huggingface.co/XGenerationLab/XiYanSQL-QwenCoder-3B-2504) · [Repo](https://github.com/XGenerationLab/XiYan-SQL)
- **Family** (as declared on Hugging Face): fine-tuned from [XGenerationLab/XiYanSQL-QwenCoder-3B-2502](https://huggingface.co/XGenerationLab/XiYanSQL-QwenCoder-3B-2502)
- **Discussion:** [1](https://github.com/XGenerationLab/XiYan-SQL/issues/14) · [2](https://github.com/XGenerationLab/XiYan-SQL/issues/40) · [3](https://github.com/XGenerationLab/XiYan-SQL/issues/35) · [4](https://github.com/XGenerationLab/XiYan-SQL/issues/8)
- **Popularity:** 1,016 GitHub stars · 11 Hugging Face likes · 685 recent downloads · licence on record: apache-2.0

### Chat2DB-SQL-7B

**neural-model** · by Chat2DB · about 7B params · needs about 4.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2024-04 · stale

- **What it does:** 7B multi-dialect SQL model from the Chat2DB database client project.
- **Good at:** Multi-dialect training for MySQL, PostgreSQL and similar.
- **Weak at:** No updates since 2024.
- **What people say:** One thread reports that the sample code needed several fixes before it ran: a stray blank line caused a syntax error, the pipeline call needed a pad_token_id argument, and the example's table schema had to be edited before it generated SQL. A commenter also criticizes the sample code as rushed, and a later reply reports success after the changes.
- **Links:** [Hugging Face](https://huggingface.co/Chat2DB/Chat2DB-SQL-7B)
- **Discussion:** [1](https://huggingface.co/Chat2DB/Chat2DB-SQL-7B/discussions/1)
- **Popularity:** 56 Hugging Face likes · 62 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Chat2DB-GLM is a part of the open-source project Chat2DB, aimed at providing an efficient way to convert natural language queries into structured SQL statements.” [source](https://huggingface.co/Chat2DB/Chat2DB-SQL-7B)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Although the model can provide basic conversion capabilities for other SQL dialects, inaccuracies may occur when dealing with special functions of specific dialects (such as date functions, string functions, etc.).” [source](https://huggingface.co/Chat2DB/Chat2DB-SQL-7B)

### CodeS (1B, 3B, 7B)

**neural-model** · by RUC KB Reasoning group · 1B, 3B, 7B (15B exceeds comfort budget) params · needs about 1 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2023-08 · stale

- **What it does:** StarCoder-based incrementally pretrained SQL models with Spider and BIRD fine-tunes (SIGMOD 2024).
- **Good at:** Historical small-model baseline with open code and schema-filtering pipeline.
- **Weak at:** Superseded by OmniSQL from the same lab; repo last pushed 2024-11.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/seeklhy/codes-3b) · [Repo](https://github.com/RUCKBReasoning/codes)
- **Popularity:** 196 GitHub stars · 1 Hugging Face likes · 113 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “CodeS is a series of Code LLMs specifically optimized for SQL generation.” [source](https://huggingface.co/seeklhy/codes-3b)

### DuckDB-NSQL-7B

**neural-model** · by MotherDuck and Numbers Station · 6.7B (Llama-2 base) params · needs about 4.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Llama 2 community licence · released 2024-01 · stale

- **What it does:** 7B model tuned for DuckDB-flavoured SQL including its extra functions and statements, framed by its authors as a documentation oracle for SQL users.
- **Good at:** DuckDB-specific syntax and functions; runs in Ollama; used in a browser SQL workbench with a local model.
- **Weak at:** Based on Llama 2 and not refreshed since early 2024; DuckDB dialect only.
- **What people say:** A MotherDuck engineer said training data mattered most and that general 'ask anything' text-to-SQL is the wrong goal compared with helping analysts remember syntax. A commenter pointed to the Ollama library build for local use.
- **Links:** [Hugging Face](https://huggingface.co/motherduckdb/DuckDB-NSQL-7B-v0.1) · [Repo](https://github.com/NumbersStationAI/DuckDB-NSQL) · [Home](https://ollama.com/library/duckdb-nsql)
- **Family** (as declared on Hugging Face): fine-tuned from [meta-llama/Llama-2-7b](https://huggingface.co/meta-llama/Llama-2-7b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39133155) · [2](https://news.ycombinator.com/item?id=39133690) · [3](https://news.ycombinator.com/item?id=43344462)
- **Popularity:** 337 GitHub stars · 106 Hugging Face likes · 94 recent downloads · licence on record: llama2
- **When to use it, from the project's page** (picked by a model, not rewritten): “The model was designed for text-to-SQL generation tasks from given table schema and natural language prompts.” [source](https://huggingface.co/motherduckdb/DuckDB-NSQL-7B-v0.1)

### natural-sql-7b

**neural-model** · by ChatDB · 6.9B params · needs about 4.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: CC-BY-SA-4.0 · released 2024-02 · stale

- **What it does:** DeepSeek-Coder based 7B tuned on complex joins and nested queries.
- **Good at:** Joins and nested queries at 7B.
- **Weak at:** Not updated since 2024.
- **What people say:** A 2024 HN commenter noted the licence was not quite standard but looked open; the model is also referred to as NaturalSQL-6.7B.
- **Links:** [Hugging Face](https://huggingface.co/chatdb/natural-sql-7b)
- **Family** (as declared on Hugging Face): fine-tuned from [deepseek-ai/deepseek-coder-6.7b-instruct](https://huggingface.co/deepseek-ai/deepseek-coder-6.7b-instruct)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39262130)
- **Popularity:** 135 Hugging Face likes · 903 recent downloads · licence on record: cc-by-sa-4.0

### NSQL (350M and Llama-2 7B)

**neural-model** · by Numbers Station · 350M and 6.7B params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: BSD-3-Clause (350M); Llama 2 licence (7B) · released 2023-07 · stale

- **What it does:** Early open text-to-SQL family; the 350M CodeGen-based model is among the smallest dedicated SQL generators.
- **Good at:** Tiny size for experiments and CPU-only boxes.
- **Weak at:** 2023 quality; limited to simple queries.
- **Research note (no link, unverified):** DuckDB-NSQL grew out of this line.
- **Links:** [Hugging Face](https://huggingface.co/NumbersStation/nsql-350M)
- **Popularity:** 33 Hugging Face likes · 101 recent downloads · licence on record: bsd-3-clause
- **How it works, from the project's page** (picked by a model, not rewritten): “NSQL is a family of autoregressive open-source large foundation models (FMs) designed specifically for SQL generation tasks.” [source](https://huggingface.co/NumbersStation/nsql-350M)
- **When to use it, from the project's page** (picked by a model, not rewritten): “The model was designed for text-to-SQL generation tasks from given table schema and natural language prompts.” [source](https://huggingface.co/NumbersStation/nsql-350M)

### PICARD with T5 (Spider checkpoints)

**neural-model** · by ServiceNow Research (Torsten Scholak) · T5-large to 3B class params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2021-08 · superseded

- **What it does:** Constrained decoding that rejects invalid SQL tokens while a T5 model generates, producing valid SQL by construction.
- **Good at:** Historical proof of grammar-constrained SQL decoding.
- **Weak at:** Spider-era only; repo last pushed 2023-10; replaced by instruction-tuned code LLMs and library-based constrained decoding.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/ServiceNow/picard)
- **Popularity:** 377 GitHub stars · licence on record: Apache-2.0

### pip-sql-1.3b and prem-1B-SQL

**neural-model** · by PipableAI and Prem Labs · 1.35B each params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 · released 2024-02 · stale

- **What it does:** Two 1.3B text-to-SQL models for edge use: pip-sql on a DeepSeek-Coder base and Prem-1B-SQL tuned with execution-guided data.
- **Good at:** Small enough for CPU, phones and browsers while staying plain Apache-2.0.
- **Weak at:** Weaker than 3B and above on joins; one-schema-at-a-time prompts.
- **Research note (no link, unverified):** Both carry dozens of likes; community GGUFs exist.
- **Links:** [Hugging Face](https://huggingface.co/PipableAI/pip-sql-1.3b)
- **Popularity:** 91 Hugging Face likes · 954 recent downloads · licence on record: apache-2.0

### SQLCoder 34B alpha (Q4_K_M)

**neural-model** · by Defog · 34B params · needs about 21 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: CC-BY-SA-4.0 · released 2023-11 · superseded

- **What it does:** CodeLlama-34B fine-tuned for text-to-SQL.
- **Good at:** Legacy SQL generation.
- **Weak at:** Old; superseded by OmniSQL.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/TheBloke/sqlcoder-34b-alpha-GGUF)
- **Family** (as declared on Hugging Face): quantized from [defog/sqlcoder-34b-alpha](https://huggingface.co/defog/sqlcoder-34b-alpha)
- **Popularity:** 12 Hugging Face likes · 805 recent downloads · licence on record: cc-by-4.0

### SQLCoder-7b-2 and llama-3-sqlcoder-8b

**neural-model** · by Defog · 6.7B and 8B params · needs about 4.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: CC-BY-SA-4.0 (Llama 3 base terms may also apply to the 8B) · released 2024-02 · stale

- **What it does:** Purpose-built text-to-SQL models fine-tuned on hand-curated schemas; available in Ollama and as many GGUF quants.
- **Good at:** Reliable plain SELECT generation from a schema prompt; huge installed base and tooling support.
- **Weak at:** No new release since 2024; weaker than 2025 reasoning models on hard joins; share-alike licence.
- **What people say:** The 7b-2 build has by far the most Hub downloads of any text-to-SQL model (tens of thousands a month), and HN threads from 2023 to 2026 keep citing SQLCoder as the open baseline.
- **Links:** [Hugging Face](https://huggingface.co/defog/sqlcoder-7b-2) · [Repo](https://github.com/defog-ai/sqlcoder) · [Home](https://ollama.com/library/sqlcoder)
- **Discussion:** [1](https://news.ycombinator.com/item?id=37209540)
- **Popularity:** 4,046 GitHub stars · 453 Hugging Face likes · 71,406 recent downloads · licence on record: cc-by-sa-4.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “It is meant as an analytics tool, and not as a database admin tool.” [source](https://huggingface.co/defog/sqlcoder-7b-2)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “This model has not been trained to reject malicious requests from users with write access to databases, and should only be used by users with read-only access.” [source](https://huggingface.co/defog/sqlcoder-7b-2)

### t5-small-awesome-text-to-sql

**neural-model** · by cssupport (community) · ~60M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2023-08 · stale

- **What it does:** A T5-small fine-tune that turns a question plus table schema into a SQL string; also exported for the browser (Xenova build).
- **Good at:** Tiny and fast on CPU; good for simple single-table lookups and demos.
- **Weak at:** Weak on joins, nested queries and unfamiliar schemas.
- **Research note (no link, unverified):** Most-liked small text-to-SQL repo on the Hub by likes, but usage is modest; treated as a starter rather than a production tool.
- **Links:** [Hugging Face](https://huggingface.co/cssupport/t5-small-awesome-text-to-sql)
- **Popularity:** 76 Hugging Face likes · 246 recent downloads · licence on record: apache-2.0

## Where to watch

- huggingface.co/seeklhy, XGenerationLab, Snowflake text2sql releases
- BIRD and Spider leaderboards (for new submissions only, not scores)
- github.com/RUCKBReasoning
- motherduck.com blog
- r/LocalLLaMA and r/SQL (not directly readable by)
- Ollama library sqlcoder and duckdb-nsql
