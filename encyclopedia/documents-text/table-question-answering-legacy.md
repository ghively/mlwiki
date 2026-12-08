# Table question answering (legacy)

*Family: [Documents & text](README.md) · 21 entries · maturity: moving-fast · researched 2026-12-02*

Answers a natural-language question about a table, either by selecting cells and an aggregation (TAPAS-style) or by generating the answer, a SQL query or pandas code.

**Uses:** asking questions of a CSV or spreadsheet; business-intelligence chat over tables; pulling values or totals from small tables in documents; text-to-SQL over a local database

## State of play

The BERT-era table models (TAPAS, TAPEX, OmniTab, TaBERT) were built around a fixed token window and cell-selection or SQL-execution tricks; their Hugging Face threads show the same pain points years on: tables with thousands of rows fail, and they return lists of cells rather than computing aggregates. Google's TAPAS repo is archived. The working pattern now is to let an LLM write SQL or pandas and execute it locally, which sidesteps table size, and the open 7B-8B specialists (TableGPT2 and TableGPT-R1, OmniSQL, Arctic-Text2SQL-R1, plus older TableLLM, StructLM, SQLCoder and DuckDB-NSQL) fit a 16 GB machine when quantised. Practitioners warn that feeding a whole dataframe to a model each call does not scale and that free-form answers are not repeatable, so generated code that you can re-run is preferred. Open problems are messy real-world spreadsheets (merged cells, multi-row headers), very large tables, and trust in the produced numbers. New Hub uploads under the table-question-answering tag are mostly small Qwen fine-tunes or LoRAs, and distillation shops now publish 0.6B-4B text-to-SQL models; in practice sqlglot-style validation plus read-only execution matters as much as the model.

## What's still missing

No small open model reliably handles messy real-world spreadsheets (merged cells, multi-row headers, notes in cells) or large tables without code execution; TAPAS-class models are not being updated.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Arctic-Text2SQL-R1-7B](#arctic-text2sql-r1-7b) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [distil-qwen3 text2sql (0.6B, 4B)](#distil-qwen3-text2sql-06b-4b) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [LLM writes pandas or SQL, you execute it (method)](#llm-writes-pandas-or-sql-you-execute-it-method) | classical-method | 3 GB | ≤16 GB | cpu, nvidia, apple | n/a (technique) | active |
| [OmniSQL (7B, 14B)](#omnisql-7b-14b) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [PandasAI](#pandasai) | library | 0.2 GB | ≤16 GB | cpu, nvidia, apple | Not machine-detected (repo ships a custom licence; check before use) | maintained |
| [Qwen2.5-Coder-7B-Instruct](#qwen25-coder-7b-instruct) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | maintained |
| [sqlglot](#sqlglot) | library | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [tablegpt-agent](#tablegpt-agent) | library | 0.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [TableGPT-R1](#tablegpt-r1) | neural-model | 5.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [TableGPT2-7B](#tablegpt2-7b) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | maintained |
| [DuckDB-NSQL-7B](#duckdb-nsql-7b) | neural-model | 4.5 GB | ≤16 GB | cpu, nvidia, apple | Llama 2 community licence | stale |
| [llama-3-sqlcoder-8b](#llama-3-sqlcoder-8b) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-SA-4.0 | stale |
| [OmniTab](#omnitab) | neural-model | 0.9 GB | ≤16 GB | cpu, nvidia | Not stated on the Hub card | stale |
| [SQLCoder-7b-2](#sqlcoder-7b-2) | neural-model | 4.5 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-SA-4.0 | stale |
| [StructLM (7B, 13B)](#structlm-7b-13b) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, apple | MIT code; model licence follows the base (Llama / Mistral) | stale |
| [TaBERT](#tabert) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Not machine-detected (research, archived) | superseded |
| [TableLlama](#tablellama) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-4.0 on the card, over a Llama-2 base (code MIT) | stale |
| [TableLLM (7B, 13B)](#tablellm-7b-13b) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, apple | Llama 2 community licence (repo has no licence file) | stale |
| [TAPAS (base, large, small, tiny; WTQ and SQA)](#tapas-base-large-small-tiny-wtq-and-sqa) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | superseded |
| [TAPEX](#tapex) | neural-model | 0.9 GB | ≤16 GB | cpu, nvidia | MIT | superseded |
| [Vanna (archived)](#vanna-archived) | library | 0.1 GB | ≤16 GB | cpu | MIT | stale |

## Entries

### Arctic-Text2SQL-R1-7B

**neural-model** · by Snowflake · 7.6B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-05 · maintained

- **What it does:** A Qwen2.5-Coder-class 7B model tuned with reinforcement learning against execution results for text-to-SQL.
- **Good at:** Generating SQL that actually executes, on a single consumer GPU.
- **Weak at:** Single-turn SQL only; no table QA outside a SQL database.
- **What people say:** A beginner asked about slow performance on a 16 GB T4 Space and got no reply; community GGUFs exist for Ollama-style use.
- **Links:** [Hugging Face](https://huggingface.co/Snowflake/Arctic-Text2SQL-R1-7B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen2.5-Coder-7B-Instruct](../documents-text/table-question-answering-legacy.md#qwen25-coder-7b-instruct)
- **Discussion:** [1](https://huggingface.co/Snowflake/Arctic-Text2SQL-R1-7B/discussions/4)
- **Popularity:** 85 Hugging Face likes · 5,607 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Arctic-Text2SQL-R1-7B is a 7-billion-parameter Text-to-SQL model fine-tuned using Group Relative Policy Optimization (GRPO) with a simple execution-based reward signal.” [source](https://huggingface.co/Snowflake/Arctic-Text2SQL-R1-7B)

### distil-qwen3 text2sql (0.6B, 4B)

**neural-model** · by Distil Labs · 0.6B, 4B params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** Qwen3 models distilled from a large teacher model on one narrow task: natural-language question to SQL; the 0.6B runs almost anywhere and the 4B is the practical local option.
- **Good at:** A tiny dedicated text-to-SQL model for a known schema when a 7B is too heavy.
- **Weak at:** Trained on a single fixed task and data distribution; check new schemas carefully and execute SQL in a read-only sandbox.
- **Research note (no link, unverified):** Small but real interest (the 4B has double-digit likes); vendor-authored evaluation only, no independent threads found.
- **Links:** [Hugging Face](https://huggingface.co/distil-labs/distil-qwen3-4b-text2sql)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3-4B](https://huggingface.co/Qwen/Qwen3-4B)
- **Popularity:** 13 Hugging Face likes · 42 recent downloads · licence on record: apache-2.0

### LLM writes pandas or SQL, you execute it (method)

**classical-method** · by community · n/a (any 4B-12B coder or instruct model) params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: n/a (technique) · released 2023 · active

- **What it does:** Show the model the schema and a few rows, have it write pandas or SQL, run that locally and return the result; add a retry loop when execution fails.
- **Good at:** Scales to any table size, gives repeatable and auditable answers, and works with general Qwen or Gemma models.
- **Weak at:** Messy tables and null-heavy data cause failures that need an error-correction loop; schema sampling hides rare values.
- **What people say:** A 2025 competition entry reports generated pandas code beat other open-model approaches, and teams add error-correction loops; HN readers of an early pandas-with-LLM tool objected that answers without code are not repeatable and that sending the whole dataframe each call does not scale.
- **Links:** [Paper](https://arxiv.org/abs/2508.00762)
- **Discussion:** [1](https://news.ycombinator.com/item?id=35973265)

### OmniSQL (7B, 14B)

**neural-model** · by RUC (seeklhy) · 7B / 14B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-03 · maintained

- **What it does:** Qwen2.5-Coder-based text-to-SQL models trained on a large synthetic multi-database corpus; the 7B and 14B fit 16 GB quantised.
- **Good at:** Turning questions plus a schema into executable SQL, the dependable route for table QA over databases.
- **Weak at:** Needs the schema and a database to run against; spreadsheets must be loaded into SQL first.
- **Research note (no link, unverified):** Appears mostly in GGUF uploads; no forum thread read.
- **Links:** [Hugging Face](https://huggingface.co/seeklhy/OmniSQL-7B)
- **Popularity:** 20 Hugging Face likes · 2,215 recent downloads · licence on record: apache-2.0

### PandasAI

**library** · by Sinaptik AI · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Not machine-detected (repo ships a custom licence; check before use) · released 2023 · maintained

- **What it does:** Chat-with-your-data library that turns questions into pandas or SQL and runs them over dataframes, SQL databases and lakes, with local-model support.
- **Good at:** Quick conversational analysis scaffolding around a local LLM.
- **Weak at:** Quality depends entirely on the model you wire in; licence needs checking.
- **What people say:** The 2023 launch thread was sceptical: concerns about non-repeatable answers when no code is shown and about sending a whole dataframe on every call.
- **Links:** [Repo](https://github.com/sinaptik-ai/pandas-ai)
- **Discussion:** [1](https://news.ycombinator.com/item?id=35973265)
- **Popularity:** 23,977 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “PandasAI is a Python library that makes it easy to ask questions to your data in natural language.” [source](https://github.com/sinaptik-ai/pandas-ai)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=38923254) · [2](https://news.ycombinator.com/item?id=46654088)

### Qwen2.5-Coder-7B-Instruct

**neural-model** · by Alibaba Qwen · 7.6B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2024-09 · maintained

- **What it does:** A general code model that many people use directly as the 'write SQL or pandas, then execute it' engine for spreadsheet questions.
- **Good at:** Writing SQL and pandas for CSV and Excel questions with a schema in the prompt; huge community support.
- **Weak at:** Not trained specifically for tables; needs the schema and sample rows in the prompt and a sandboxed executor.
- **What people say:** Practitioners mostly use Qwen2.5-Coder-7B-Instruct as a small local coding model, and it is described as strong for its size and a sweet spot for fast completions, though one person says not to expect more than glorified autocompletion. One user found its generated code ran but still gave a wrong answer on a puzzle, and another saw it refuse a question about Tiananmen Square. No comment discusses spreadsheet or table question answering specifically.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen2.5-Coder 7B (base)](../mid-size-single-job-llms/fill-in-the-middle-code-completion.md#qwen25-coder-7b-base); others here built on it: [VeriPrefer (preference-tuned Verilog coders)](../mid-size-single-job-llms/hardware-description-verilog-rtl-coders.md#veriprefer-preference-tuned-verilog-coders), [SWE-agent-LM-7B](../mid-size-single-job-llms/small-coding-agents.md#swe-agent-lm-7b), [Arctic-Text2SQL-R1-7B](../documents-text/table-question-answering-legacy.md#arctic-text2sql-r1-7b), [NextCoder (7B, 14B)](../mid-size-single-job-llms/small-coding-agents.md#nextcoder-7b-14b), [nomic-embed-code](../retrieval-embeddings/code-embeddings-and-code-search.md#nomic-embed-code), [ChiseLLM (7B, 32B)](../mid-size-single-job-llms/hardware-description-verilog-rtl-coders.md#chisellm-7b-32b) and 6 more
- **Discussion:** [1](https://news.ycombinator.com/item?id=42463483) · [2](https://news.ycombinator.com/item?id=45775708) · [3](https://news.ycombinator.com/item?id=44225190) · [4](https://news.ycombinator.com/item?id=42859730)
- **Popularity:** 870 Hugging Face likes · 1,640,323 recent downloads · licence on record: apache-2.0

### sqlglot

**library** · by Toby Mao (community) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2020 · active

- **What it does:** A pure-Python SQL parser, transpiler and optimiser for 20+ dialects; the standard way to validate, rewrite, qualify columns or block write statements in model-generated SQL before running it.
- **Good at:** Catching invented columns and unsafe statements in generated SQL; translating between DuckDB, Postgres, SQLite and others.
- **Weak at:** It checks structure, not whether the query answers the question.
- **What people say:** Users use sqlglot to check and rewrite model-generated SQL, such as flagging dangerous queries in an LLM verification layer and translating schemas between dialects. Some teams pass on it because it is Python only, and it is a dependency of Ibis.
- **Links:** [Repo](https://github.com/tobymao/sqlglot)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46666485) · [2](https://news.ycombinator.com/item?id=48524898) · [3](https://news.ycombinator.com/item?id=46910680) · [4](https://news.ycombinator.com/item?id=48665872)
- **Popularity:** 9,840 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “SQLGlot is a no-dependency SQL parser, transpiler, optimizer, and engine.” “It aims to read a wide variety of SQL inputs and output syntactically and semantically correct SQL in the targeted dialects.” [source](https://github.com/tobymao/sqlglot)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It can be used to format SQL or translate between over 30 dialects like DuckDB, Presto / Trino, Spark / Databricks, Snowflake, and BigQuery.” [source](https://github.com/tobymao/sqlglot)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48815356)

### tablegpt-agent

**library** · by Zhejiang University · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025 · active

- **What it does:** Pre-built LangGraph agent for TableGPT2 that loads files, plans, writes and executes data-analysis code.
- **Good at:** A ready agent loop for table analysis around the TableGPT models.
- **Weak at:** Built around one model family; LangGraph dependency.
- **What people say:** Users report that the official examples often fail: read_df is undefined in one run, LangChain core versions conflict with LangGraph, and the Excel normalisation example raises an exception. Outputs from the chat-on-tabular-data tutorial also differed from the documented results.
- **Links:** [Repo](https://github.com/tablegpt/tablegpt-agent)
- **Discussion:** [1](https://github.com/tablegpt/tablegpt-agent/issues/74) · [2](https://github.com/tablegpt/tablegpt-agent/issues/148) · [3](https://github.com/tablegpt/tablegpt-agent/issues/209) · [4](https://github.com/tablegpt/tablegpt-agent/issues/141)
- **Popularity:** 633 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/tablegpt/tablegpt-agent/issues/149)

### TableGPT-R1

**neural-model** · by Zhejiang University · 8.2B params · needs about 5.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-12 · active

- **What it does:** Qwen3-8B trained with reinforcement learning (GRPO-style) and a hybrid reward for multi-step table reasoning, SQL and code execution through a built-in interpreter; plans in think tags then calls tools.
- **Good at:** Multi-step data analysis where the model queries files and reads results back.
- **Weak at:** Chinese-heavy data; static knowledge; chat template quirks around the think tag; only community GGUFs.
- **Research note (no link, unverified):** Very new with little discussion; community GGUF quants have appeared.
- **Links:** [Hugging Face](https://huggingface.co/tablegpt/TableGPT-R1)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B)
- **Popularity:** 11 Hugging Face likes · 58 recent downloads · licence on record: apache-2.0

### TableGPT2-7B

**neural-model** · by Zhejiang University · 7.6B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2024-11 · maintained

- **What it does:** Qwen2.5-7B continually pre-trained and fine-tuned on table-and-query data for business intelligence, data analysis and database work; takes tables as df.head()-style text and mostly outputs code and analysis; 128K context.
- **Good at:** Writing analysis code and answers over dataframes and warehouse-style data; pairs with the tablegpt-agent toolkit.
- **Weak at:** Strong Chinese emphasis; the specialised table encoder is not released; official team has no plan for an Ollama/LM Studio quantised build (community GGUFs exist).
- **What people say:** A user asks for a quantised build for Ollama or LM Studio and the team answers that there is no plan; community GGUF uploads from QuantFactory and mradermacher fill the gap.
- **Links:** [Hugging Face](https://huggingface.co/tablegpt/TableGPT2-7B) · [Repo](https://github.com/tablegpt/tablegpt-agent)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-7B](https://huggingface.co/Qwen/Qwen2.5-7B)
- **Discussion:** [1](https://huggingface.co/tablegpt/TableGPT2-7B/discussions/7)
- **Popularity:** 633 GitHub stars · 233 Hugging Face likes · 1,197 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “We developed and released TableGPT2-7B, a large-scale decoder specifically tailored for data-intensive tasks, with a focus on interpreting and analyzing tabular data.” “TableGPT2-7B is built upon the Qwen2.5 architecture and includes specialized encoding for tabular data.” [source](https://huggingface.co/tablegpt/TableGPT2-7B)
- **When to use it, from the project's page** (picked by a model, not rewritten): “TableGPT2-7B produces text-based outputs, specifically optimized for coding tasks, data interpretation, and BI-focused question answering.” [source](https://huggingface.co/tablegpt/TableGPT2-7B)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Our model places a strong emphasis on Chinese corpora, and currently, queries in other languages may have limited support.” [source](https://huggingface.co/tablegpt/TableGPT2-7B)
- **Discussions that name it:** [1](https://github.com/tablegpt/tablegpt-agent/issues/209) · [2](https://github.com/tablegpt/tablegpt-agent/issues/74) · [3](https://github.com/tablegpt/tablegpt-agent/issues/148) · [4](https://github.com/tablegpt/tablegpt-agent/issues/141) · [5](https://github.com/tablegpt/tablegpt-agent/issues/149)

### DuckDB-NSQL-7B

**neural-model** · by MotherDuck / Numbers Station · 7B params · needs about 4.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Llama 2 community licence · released 2024 · stale

- **What it does:** Llama-2-7B fine-tuned on DuckDB SQL dialect questions, useful for querying local CSV and Parquet through DuckDB.
- **Good at:** DuckDB-flavoured SQL over local files.
- **Weak at:** Llama-2 base and a narrow dialect.
- **Research note (no link, unverified):** Only GGUF quants found; no forum thread read.
- **Links:** [Hugging Face](https://huggingface.co/QuantFactory/DuckDB-NSQL-7B-v0.1-GGUF)
- **Family** (as declared on Hugging Face): quantized from [meta-llama/Llama-2-7b](https://huggingface.co/meta-llama/Llama-2-7b)
- **Popularity:** 4 Hugging Face likes · 643 recent downloads · licence on record: llama2
- **When to use it, from the project's page** (picked by a model, not rewritten): “The model was designed for text-to-SQL generation tasks from given table schema and natural language prompts.” [source](https://huggingface.co/QuantFactory/DuckDB-NSQL-7B-v0.1-GGUF)

### llama-3-sqlcoder-8b

**neural-model** · by Defog · 8B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-SA-4.0 · released 2024-05 · stale

- **What it does:** Defog's successor to SQLCoder-7b-2, fine-tuned from Llama 3 8B for text-to-SQL.
- **Good at:** Schema-aware SQL generation for common warehouse dialects.
- **Weak at:** Not updated since 2024; later models (OmniSQL, Arctic-Text2SQL-R1) are newer.
- **What people say:** Hub discussions on the SQLCoder line are sparse and include a user asking what differs between the two Defog models.
- **Links:** [Hugging Face](https://huggingface.co/defog/llama-3-sqlcoder-8b) · [Repo](https://github.com/defog-ai/sqlcoder)
- **Discussion:** [1](https://huggingface.co/defog/sqlcoder-7b-2/discussions/47)
- **Popularity:** 4,046 GitHub stars · 276 Hugging Face likes · 1,024 recent downloads · licence on record: cc-by-sa-4.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “A capable language model for text to SQL generation for Postgres, Redshift and Snowflake that is on-par with the most capable generalist frontier models.” [source](https://huggingface.co/defog/llama-3-sqlcoder-8b)

### OmniTab

**neural-model** · by NeuLab (CMU) · 406M params · needs about 0.9 GB of memory (estimate) · runs on cpu, nvidia · licence: Not stated on the Hub card · released 2022 · stale

- **What it does:** BART-large pre-trained on both natural and synthetic table QA data to work with few labelled examples; checkpoints for WTQ and WikiSQL.
- **Good at:** Few-shot table QA research baselines.
- **Weak at:** Low adoption and no updates since 2022.
- **Research note (no link, unverified):** No community discussion found.
- **Links:** [Hugging Face](https://huggingface.co/neulab/omnitab-large-finetuned-wtq)
- **Popularity:** 7 Hugging Face likes · 63 recent downloads

### SQLCoder-7b-2

**neural-model** · by Defog · 6.7B params · needs about 4.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-SA-4.0 · released 2024-02 · stale

- **What it does:** Code-Llama-7B tuned for text-to-SQL with a schema-in-prompt format; also an 8B Llama-3 version.
- **Good at:** Schema-aware SQL generation that many local text-to-SQL tutorials were built on.
- **Weak at:** Dated compared with 2025 RL-trained text-to-SQL models; share-alike licence.
- **What people say:** Large download counts and several GGUF quants. Hub discussions are sparse: one reports the model inventing its own column names, and another asks how it differs from Defog's Llama-3 based SQLCoder.
- **Links:** [Hugging Face](https://huggingface.co/defog/sqlcoder-7b-2)
- **Discussion:** [1](https://huggingface.co/defog/sqlcoder-7b-2/discussions/50) · [2](https://huggingface.co/defog/sqlcoder-7b-2/discussions/47)
- **Popularity:** 453 Hugging Face likes · 71,406 recent downloads · licence on record: cc-by-sa-4.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “It is meant as an analytics tool, and not as a database admin tool.” [source](https://huggingface.co/defog/sqlcoder-7b-2)

### StructLM (7B, 13B)

**neural-model** · by TIGER-Lab · 7B / 13B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT code; model licence follows the base (Llama / Mistral) · released 2024 · stale

- **What it does:** Generalist structured-knowledge model (tables, knowledge graphs, databases) fine-tuned on Mistral and Code-Llama bases.
- **Good at:** Mixed structured-data question answering in one model.
- **Weak at:** No updates since 2024; a 34B variant is too big for 16 GB.
- **Research note (no link, unverified):** Only GGUF quant uploads were found.
- **Links:** [Repo](https://github.com/TIGER-AI-Lab/StructLM)
- **Popularity:** 75 GitHub stars · licence on record: MIT

### TaBERT

**neural-model** · by Meta AI / CMU · about 110M-340M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Not machine-detected (research, archived) · released 2020 · superseded

- **What it does:** BERT jointly pre-trained on text and table rows to produce table-aware representations for semantic parsing.
- **Good at:** Historical encoder for text-to-SQL parsers.
- **Weak at:** Archived since 2021; not an end-to-end QA model.
- **Research note (no link, unverified):** No recent discussion found.
- **Links:** [Repo](https://github.com/facebookresearch/TaBERT)
- **Popularity:** 612 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “This repository contains source code for the TaBERT model, a pre-trained language model for learning joint representations of natural language utterances and (semi-)structured tables for semantic parsing.” “TaBERT is pre-trained on a massive corpus of 26M Web tables and their associated natural language context, and could be used as a drop-in replacement of a semantic parsers original encoder to compute representations for utterances and table schemas (columns).” [source](https://github.com/facebookresearch/TaBERT)
- **When to use it, from the project's page** (picked by a model, not rewritten): “TaBERT could be used as a general-purpose representation learning layer for semantic parsing tasks over database tables.” [source](https://github.com/facebookresearch/TaBERT)

### TableLlama

**neural-model** · by OSU NLP · 7B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-4.0 on the card, over a Llama-2 base (code MIT) · released 2023-11 · stale

- **What it does:** Llama-2-7B instruction-tuned on a broad table-task collection (QA, fact verification, column typing) as a generalist table model.
- **Good at:** Research baseline for general table understanding.
- **Weak at:** Superseded by Qwen-based table models; community quants are few.
- **Research note (no link, unverified):** Follow-up fine-tunes on Phi-3-mini and Qwen3-8B appeared in 2025; little general discussion.
- **Links:** [Hugging Face](https://huggingface.co/osunlp/TableLlama) · [Repo](https://github.com/OSU-NLP-Group/TableLlama)
- **Popularity:** 138 GitHub stars · 35 Hugging Face likes · 132 recent downloads · licence on record: cc-by-4.0

### TableLLM (7B, 13B)

**neural-model** · by RUC KBReasoning · 7B / 13B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Llama 2 community licence (repo has no licence file) · released 2024-02 · stale

- **What it does:** Llama-2-based models for tabular manipulation in office scenarios, mixing code-execution answers for spreadsheets with text reasoning for document tables.
- **Good at:** Spreadsheet and document-table tasks with a generated-code path.
- **Weak at:** Llama-2 base is dated; licence terms are inherited.
- **Research note (no link, unverified):** GGUF quantisations of the 7B and 13B are on the Hub; no forum thread was read.
- **Links:** [Hugging Face](https://huggingface.co/RUCKBReasoning/TableLLM-7b) · [Repo](https://github.com/RUCKBReasoning/TableLLM)
- **Popularity:** 256 GitHub stars · 16 Hugging Face likes · 49 recent downloads · licence on record: llama2
- **When to use it, from the project's page** (picked by a model, not rewritten): “We evaluate the code solution generation ability of TableLLM on three benchmarks: WikiSQL, Spider and Self-created table operation benchmark.” [source](https://huggingface.co/RUCKBReasoning/TableLLM-7b)

### TAPAS (base, large, small, tiny; WTQ and SQA)

**neural-model** · by Google Research · about 110M (base) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2020 · superseded

- **What it does:** BERT extended with table-aware position embeddings that selects the answer cells and an aggregation operator (sum, count, average) in one pass, no SQL involved.
- **Good at:** Small, clean tables where the answer is one or a few cells, on CPU with no code execution.
- **Weak at:** Tight token window so big tables fail with 'too many rows'; returns values rather than computing aggregates for many questions; repo archived in 2024.
- **What people say:** A long HF thread asks how to run it over a million-row table; replies say it is built for roughly a thousand tokens, one user gets 'Too many rows' on a 4,000-row table, another notes it returns a list of values instead of an average, and the suggestion is to retrieve about 20 relevant rows first.
- **Links:** [Hugging Face](https://huggingface.co/google/tapas-base-finetuned-wtq) · [Repo](https://github.com/google-research/tapas)
- **Discussion:** [1](https://huggingface.co/google/tapas-base-finetuned-wtq/discussions/1)
- **Popularity:** 1,204 GitHub stars · 240 Hugging Face likes · 11,350 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “You can use this model for answering questions related to a table.” [source](https://huggingface.co/google/tapas-base-finetuned-wtq)

### TAPEX

**neural-model** · by Microsoft · 140M (base) / 406M (large) params · needs about 0.9 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2021 · superseded

- **What it does:** BART pre-trained to imitate a SQL executor over synthetic queries, then fine-tuned for WikiSQL, WTQ and related table QA tasks.
- **Good at:** Answer generation (not just cell selection) over small tables on CPU.
- **Weak at:** Short table context; repo archived; surpassed by code-generating LLMs.
- **Research note (no link, unverified):** No recent community discussion found; mostly appears in older pipeline examples.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/tapex-large-finetuned-wtq) · [Repo](https://github.com/microsoft/Table-Pretraining)
- **Popularity:** 300 GitHub stars · 80 Hugging Face likes · 904 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “TAPEX realizes table pre-training by learning a neural SQL executor over a synthetic corpus, which is obtained by automatically synthesizing executable SQL queries.” “TAPEX is based on the BART architecture, the transformer encoder-decoder (seq2seq) model with a bidirectional (BERT-like) encoder and an autoregressive (GPT-like) decoder.” [source](https://huggingface.co/microsoft/tapex-large-finetuned-wtq)

### Vanna (archived)

**library** · by Vanna AI · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2023 · stale

- **What it does:** A retrieval-augmented text-to-SQL framework that trains on your schema and example queries; the repository was archived on GitHub in 2026.
- **Good at:** Historically popular scaffolding for chat-with-your-database apps.
- **Weak at:** No longer maintained; use sqlglot plus a current model instead.
- **Research note (no link, unverified):** Large following (about 24k stars) but archived, so expect no fixes.
- **Links:** [Repo](https://github.com/vanna-ai/vanna)
- **Popularity:** 23,792 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/vanna-ai/vanna/issues/167) · [2](https://github.com/vanna-ai/vanna/issues/721)

## Where to watch

- huggingface.co/tablegpt
- SemEval tabular QA task papers
- Spider 2 and BIRD text-to-SQL leaderboards (as sources of new open models)
- r/LocalLLaMA and r/dataengineering for local text-to-SQL threads
