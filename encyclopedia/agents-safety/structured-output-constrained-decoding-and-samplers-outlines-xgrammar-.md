# Structured output, constrained decoding and samplers (Outlines, XGrammar, llama.cpp GBNF, antislop sampler, DRY/XTC)

*Family: [Agents & safety](README.md) · 18 entries · maturity: mature · researched 2026-12-02*

Methods that steer or restrict token choice during generation so the model emits valid JSON, matches a grammar or regex, avoids banned phrases, or repeats itself less.

**Uses:** Reliable JSON or tool-call arguments from small local models; Force one of N choices for classification or routing; Reduce repetition and 'slop' phrases in creative writing; Grammar-bound outputs such as SQL, config files or domain languages

## State of play

Grammar-constrained decoding is a standard feature: llama.cpp has had GBNF and JSON-schema grammars for years and has added the LLGuidance engine as an option, while vLLM and SGLang ship XGrammar, Outlines or LLGuidance backends. The Rust cores (outlines-core, XGrammar, llguidance) made mask computation fast enough that overhead is small for ordinary schemas. Known weak spots are pathological schemas (nested lists with length constraints, big enums) that can stall batched servers, and subtle integration bugs between grammars, tokenizers and reasoning or chat-template parsers. On the creative side, DRY (anti-repetition) and XTC (exclude top choices) from the same author landed in llama.cpp in October 2024 and are standard in KoboldCpp and the text-generation UIs, while antislop-style backtracking and phrase banning handle overused phrases. Validate-and-retry libraries (Instructor, PydanticAI) and schema-aligned parsing (BAML) are alternatives that need no decoder access.

## What's still missing

Constrained decoding and reasoning/thinking output still collide in several servers (grammar applies to thinking text or parsers discard it); there is no widely adopted way to constrain only the final answer after free reasoning across engines.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [antislop-sampler](#antislop-sampler) | library | ? | ? | cpu, nvidia | Apache-2.0 | maintained |
| [BAML (schema-aligned parsing)](#baml-schema-aligned-parsing) | library | ? | ? | cpu | Apache-2.0 | active |
| [DRY sampler (Do not Repeat Yourself)](#dry-sampler-do-not-repeat-yourself) | classical-method | ? | ? | cpu, nvidia, amd, apple | MIT (as part of llama.cpp) | maintained |
| [Guidance](#guidance) | library | ? | ? | cpu, nvidia, amd, apple | MIT | maintained |
| [Instructor and PydanticAI](#instructor-and-pydanticai) | library | ? | ? | cpu | MIT | active |
| [llama.cpp GBNF grammars and JSON-schema mode](#llamacpp-gbnf-grammars-and-json-schema-mode) | library | ? | ? | cpu, nvidia, amd, apple, phone | MIT | active |
| [llguidance (LLGuidance)](#llguidance-llguidance) | library | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [lm-format-enforcer](#lm-format-enforcer) | library | ? | ? | cpu, nvidia, amd | MIT | maintained |
| [Min-P, top-n-sigma and other truncation samplers](#min-p-top-n-sigma-and-other-truncation-samplers) | classical-method | ? | ? | cpu, nvidia, amd, apple | MIT (as part of llama.cpp) | active |
| [Ollama structured outputs (format parameter)](#ollama-structured-outputs-format-parameter) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [Outlines](#outlines) | library | ? | ? | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [outlines-core](#outlines-core) | library | ? | ? | cpu | Apache-2.0 | active |
| [transformers-CFG](#transformers-cfg) | library | ? | ? | cpu, nvidia | MIT | maintained |
| [vLLM and SGLang structured-output backends](#vllm-and-sglang-structured-output-backends) | library | ? | ? | nvidia, amd, cpu | Apache-2.0 | active |
| [XGrammar](#xgrammar) | library | ? | ? | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [XTC sampler (Exclude Top Choices)](#xtc-sampler-exclude-top-choices) | classical-method | ? | ? | cpu, nvidia, amd, apple | MIT (as part of llama.cpp) | maintained |
| [Formatron](#formatron) | library | ? | ? | cpu, nvidia | MIT | stale |
| [jsonformer](#jsonformer) | library | ? | ? | cpu, nvidia | MIT | stale |

## Entries

### antislop-sampler

**library** · by sam-paech · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-09 · maintained

- **What it does:** Backtracking sampler that detects banned words or phrases during generation, rewinds and re-samples with adjusted probabilities; its idea was ported to KoboldCpp as phrase banning.
- **Good at:** Removes overused 'slop' phrases without retraining; OpenAI-compatible server for open-webui.
- **Weak at:** Python reference implementation is slower than native engines; last release March 2026.
- **Research note (no link, unverified):** The author reports koboldcpp adopted the feature in v1.76.
- **Links:** [Repo](https://github.com/sam-paech/antislop-sampler)
- **Popularity:** 361 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The AntiSlop sampler uses a backtracking mechanism to go back and retry with adjusted token probabilities when it encounters a disallowed word or phrase.” [source](https://github.com/sam-paech/antislop-sampler)
- **Discussions that name it:** [1](https://github.com/sam-paech/antislop-sampler/issues/4) · [2](https://github.com/sam-paech/antislop-sampler/pull/2) · [3](https://github.com/sam-paech/antislop-sampler/pull/12) · [4](https://github.com/sam-paech/antislop-sampler/issues/8)

### BAML (schema-aligned parsing)

**library** · by BoundaryML · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2023-10 · active

- **What it does:** A prompt-and-schema language whose runtime tolerantly parses messy model output into typed objects rather than constraining the decoder, so it works with any API or local model.
- **Good at:** No decoder access needed; works with small models that cannot do native JSON mode.
- **Weak at:** A separate DSL and toolchain to learn.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Often cited as the way to get structure out of models that lack tool calling.
- **Links:** [Repo](https://github.com/BoundaryML/baml)
- **Popularity:** 9,615 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9256528) · [2](https://github.com/BoundaryML/baml/pull/1465) · [3](https://github.com/BoundaryML/baml/pull/857) · [4](https://github.com/BoundaryML/baml/pull/3229)

### DRY sampler (Do not Repeat Yourself)

**classical-method** · by p-e-w (llama.cpp PR by community) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT (as part of llama.cpp) · released 2024-10 · maintained

- **What it does:** A repetition penalty that penalises tokens that would extend a sequence already seen in context, so it breaks loops without suppressing normal word reuse. Merged into llama.cpp in October 2024 and present in KoboldCpp and text-generation UIs.
- **Good at:** Stops looping in roleplay and long-form writing with much less damage than classic repeat penalty.
- **Weak at:** Needs tuning of multiplier and sequence breakers; large last-n windows have caused big buffer allocations.
- **What people say:** A llama.cpp bug report notes repeat_last_n and dry_penalty_last_n were unbounded and could allocate multi-GB buffers.
- **Links:** [Repo](https://github.com/ggml-org/llama.cpp/pull/9702)
- **Discussion:** [1](https://github.com/ggml-org/llama.cpp/issues/29494)
- **Popularity:** 137,067 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48780599)

### Guidance

**library** · by Microsoft · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2022-11 · maintained

- **What it does:** A programming-style library that interleaves text, control flow and constrained generation, now built on llguidance.
- **Good at:** Mix of fixed text and constrained gaps; token healing.
- **Weak at:** Heavier abstraction; moved faster than its docs at times.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: About 22k GitHub stars; widely used in research code.
- **Links:** [Repo](https://github.com/guidance-ai/guidance)
- **Popularity:** 21,832 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/guidance-ai/guidance/pull/70) · [2](https://github.com/guidance-ai/guidance/pull/738) · [3](https://github.com/guidance-ai/guidance/pull/820)

### Instructor and PydanticAI

**library** · by 567-labs; Pydantic · memory need unknown · runs on cpu · licence: MIT · released 2023-06 · active

- **What it does:** Validate-and-retry layers that turn model output into Pydantic objects, reasking the model when validation fails; they do not touch decoding.
- **Good at:** Work with any provider including local OpenAI-compatible servers.
- **Weak at:** Retries cost tokens and time with small models.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Common first choice for typed outputs.
- **Links:** [Repo](https://github.com/pydantic/pydantic-ai)
- **Popularity:** 21,514 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45256775)

### llama.cpp GBNF grammars and JSON-schema mode

**library** · by ggml-org (llama.cpp) · memory need unknown · runs on cpu, nvidia, amd, apple, phone · licence: MIT · released 2023-03 · active

- **What it does:** GBNF is llama.cpp's grammar format (BNF with regex-like features) used through --grammar, --json-schema and the OpenAI-compatible server's response_format; also the base for Ollama's structured outputs.
- **Good at:** Works on every backend and with any GGUF; also drives tool-call argument constraints; huge user base.
- **Weak at:** Slower than newer engines on complex grammars; very large grammars can stall; interactions with reasoning/thinking parsers have produced server errors in recent builds.
- **What people say:** A recent llama.cpp issue reports generation stopping mid-object and a 500 error from the peg-native parser when response_format.json_schema is combined with reasoning output, showing the integration surface is still moving.
- **Links:** [Repo](https://github.com/ggml-org/llama.cpp) · [Home](https://github.com/ggml-org/llama.cpp/blob/master/grammars/README.md)
- **Discussion:** [1](https://github.com/ggml-org/llama.cpp/issues/32964)
- **Popularity:** 137,067 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=38428789) · [2](https://news.ycombinator.com/item?id=39650004)

### llguidance (LLGuidance)

**library** · by Microsoft Guidance team · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2024-07 · active

- **What it does:** Rust constrained-decoding engine from the Guidance project, with Earley-based parsing and lazy lexing; integrated into llama.cpp (as an optional sampler), vLLM and SGLang.
- **Good at:** Fast on large and recursive grammars; supports JSON schema, regex and Lark-style grammars; often faster than GBNF in llama.cpp according to its users.
- **Weak at:** It needed special treatment in llama.cpp's server sampling path and is not always in published builds; the developers say tokenizer details can cause oddities.
- **What people say:** A llama.cpp issue records that the server had to treat the LLGuidance sampler differently from other samplers; a contributor said LLGuidance is faster and extends grammars further than GBNF.
- **Links:** [Repo](https://github.com/guidance-ai/llguidance)
- **Discussion:** [1](https://github.com/ggml-org/llama.cpp/issues/12474)
- **Popularity:** 928 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Given a context-free grammar, a tokenizer, and a prefix of tokens, llguidance computes a token mask - a set of tokens from the tokenizer - that, when added to the current token prefix, can lead to a valid string in the language defined by the grammar.” “The library implements a context-free grammar parser using Earley’s algorithm on top of a lexer based on derivatives of regular expressions.” [source](https://github.com/guidance-ai/llguidance)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46332750) · [2](https://news.ycombinator.com/item?id=45937474) · [3](https://news.ycombinator.com/item?id=45932866) · [4](https://github.com/guidance-ai/llguidance/pull/305)

### lm-format-enforcer

**library** · by community (noamgat) · memory need unknown · runs on cpu, nvidia, amd · licence: MIT · released 2023-09 · maintained

- **What it does:** Character-level format enforcement for JSON schema, regex and JSON-without-schema across transformers, vLLM, llama.cpp-python and ExLlama.
- **Good at:** Works with many Python engines; allows the model more freedom within the schema.
- **Weak at:** Slower than Rust-based engines; development has slowed since early 2026.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Historically popular in the vLLM and transformers ecosystem before XGrammar.
- **Links:** [Repo](https://github.com/noamgat/lm-format-enforcer)
- **Popularity:** 2,044 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “The library works by combining a character level parser and a tokenizer prefix tree into a smart token filtering mechanism.” [source](https://github.com/noamgat/lm-format-enforcer)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45561347) · [2](https://github.com/noamgat/lm-format-enforcer/issues/94) · [3](https://github.com/noamgat/lm-format-enforcer/issues/34)

### Min-P, top-n-sigma and other truncation samplers

**classical-method** · by community · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT (as part of llama.cpp) · released 2023 · active

- **What it does:** Probability-truncation samplers that keep or drop tokens relative to the top choice, replacing top-k and top-p in many local setups.
- **Good at:** Better quality at high temperature than top-p.
- **Weak at:** Settings are model-specific.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Standard advice in local-LLM communities.
- **Links:** [Repo](https://github.com/ggml-org/llama.cpp)
- **Popularity:** 137,067 GitHub stars · licence on record: MIT

### Ollama structured outputs (format parameter)

**tool-app** · by Ollama · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2024-12 · active

- **What it does:** Accepts a JSON schema in the format field of the chat API and constrains the model's output to it using the llama.cpp grammar machinery.
- **Good at:** Simplest path to schema-valid JSON on a laptop.
- **Weak at:** Inherits grammar slowness and model-template quirks; behaviour with reasoning models can differ between versions.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Common default for hobbyist agents; I did not read a specific thread.
- **Links:** [Repo](https://github.com/ollama/ollama)
- **Popularity:** 188,919 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49628636) · [2](https://news.ycombinator.com/item?id=44871641) · [3](https://news.ycombinator.com/item?id=44651850) · [4](https://news.ycombinator.com/item?id=43111708)

### Outlines

**library** · by dottxt · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2023-03 · active

- **What it does:** Python library for structured generation that compiles a JSON schema, regex or CFG into a token mask; works with transformers, vLLM, llama.cpp and others, with a Rust core (outlines-core) for speed.
- **Good at:** Most widely adopted structured-generation library (16k stars); regex and choice constraints; clean API.
- **Weak at:** Compile time and memory on big schemas; the project has reorganised its API more than once.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Widely referenced as the reference approach; I did not read a specific local-model thread.
- **Links:** [Repo](https://github.com/dottxt-ai/outlines)
- **Popularity:** 16,032 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Outlines guarantees structured outputs during generation — directly from any LLM.” [source](https://github.com/dottxt-ai/outlines)

### outlines-core

**library** · by dottxt · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2024-08 · active

- **What it does:** The Rust engine behind Outlines, reusable by other servers for building token masks from regexes and schemas.
- **Good at:** Speed and embedding in other runtimes.
- **Weak at:** Low-level; no user-facing features.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Mostly discussed as a dependency.
- **Links:** [Repo](https://github.com/dottxt-ai/outlines-core)
- **Popularity:** 322 GitHub stars · licence on record: Apache-2.0

### transformers-CFG

**library** · by EPFL DLAB · memory need unknown · runs on cpu, nvidia · licence: MIT · released 2023-12 · maintained

- **What it does:** Adds EBNF grammar-constrained decoding to Hugging Face Transformers generation.
- **Good at:** Plain Transformers workflow with GBNF-style grammars.
- **Weak at:** Smaller community; slower than compiled engines.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Niche but steady.
- **Links:** [Repo](https://github.com/epfl-dlab/transformers-CFG)
- **Popularity:** 140 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Initially developed as a pull request to the Hugging Face Transformers library (PR), transformers-cfg extends the Hugging Face Transformers library to support constrained decoding through context-free grammars (CFG), offering a Transformers parellel for LlamaCPP's GBNF support, but with stricter generation rules.” “The transformers-cfg-cli tool enables text generation using a model and a specified grammar.” [source](https://github.com/epfl-dlab/transformers-CFG)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=39674067) · [2](https://github.com/epfl-dlab/transformers-CFG/issues/72)

### vLLM and SGLang structured-output backends

**library** · by vLLM project / LMSYS SGLang · memory need unknown · runs on nvidia, amd, cpu · licence: Apache-2.0 · released 2024 · active

- **What it does:** Server-side guided decoding using XGrammar, Outlines or LLGuidance, exposed through response_format, guided_json and tool-call enforcement in the OpenAI-compatible API.
- **Good at:** Batched serving with constrained output; same API as unconstrained calls.
- **Weak at:** Per-request grammar compile cost; the exotic-schema stall problem; choice of backend changes supported features.
- **What people say:** Ops-focused threads, such as the XGrammar batching issue, are where limits show up.
- **Links:** [Repo](https://github.com/vllm-project/vllm)
- **Discussion:** [1](https://github.com/mlc-ai/xgrammar/issues/339)
- **Popularity:** 98,121 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45350436) · [2](https://github.com/vllm-project/vllm/pull/12388)

### XGrammar

**library** · by MLC / CMU · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2024-06 · active

- **What it does:** Fast structured-generation engine (grammar-constrained decoding with a pushdown automaton and a precomputed token-mask cache) used as a backend by vLLM, SGLang, TensorRT-LLM and MLC.
- **Good at:** Very low per-token overhead for typical JSON schemas; the default backend in several servers.
- **Weak at:** A vLLM user reported batched requests for nested lists with min and max length hanging mask filling and dropping throughput below 3 tokens per second; maintainers pointed to an Earley-parser rewrite.
- **What people say:** The same issue shows the failure mode practitioners worry about: schema constructs that blow up mask computation inside a batch.
- **Links:** [Repo](https://github.com/mlc-ai/xgrammar)
- **Discussion:** [1](https://github.com/mlc-ai/xgrammar/issues/339)
- **Popularity:** 2,036 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “XGrammar is an open-source library for efficient, flexible, and portable structured generation.” [source](https://github.com/mlc-ai/xgrammar)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46654094) · [2](https://news.ycombinator.com/item?id=46715740)

### XTC sampler (Exclude Top Choices)

**classical-method** · by p-e-w (llama.cpp PR by community) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT (as part of llama.cpp) · released 2024-10 · maintained

- **What it does:** A sampler that, with some probability, removes the most likely tokens when several are plausible, pushing output away from clichés.
- **Good at:** More creative variety without raising temperature.
- **Weak at:** Can hurt factual or structured output; documented to be skipped at temperature zero in some builds.
- **What people say:** A llama.cpp issue reports XTC not being applied when temperature is 0 even if the sampler is listed; it is usually combined with DRY for creative writing.
- **Links:** [Repo](https://github.com/ggml-org/llama.cpp/pull/9742)
- **Discussion:** [1](https://github.com/ggml-org/llama.cpp/issues/9904)
- **Popularity:** 137,067 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49311069) · [2](https://news.ycombinator.com/item?id=48780599)

### Formatron

**library** · by community (Dan-wanna-M) · memory need unknown · runs on cpu, nvidia · licence: MIT · released 2023-12 · stale

- **What it does:** Constrained decoding library with a Python DSL and support for transformers, vLLM and ExLlamaV2.
- **Good at:** Low overhead design.
- **Weak at:** Last push mid-2025.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Small following.
- **Links:** [Repo](https://github.com/Dan-wanna-M/formatron)
- **Popularity:** 238 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/Dan-wanna-M/formatron/issues/12) · [2](https://github.com/Dan-wanna-M/formatron/pull/21) · [3](https://github.com/Dan-wanna-M/formatron/issues/17) · [4](https://github.com/Dan-wanna-M/formatron/issues/11) · [5](https://github.com/Dan-wanna-M/formatron/issues/3)

### jsonformer

**library** · by community (1rgs) · memory need unknown · runs on cpu, nvidia · licence: MIT · released 2023-04 · stale

- **What it does:** Early approach that fills in only the value tokens of a JSON schema while the library writes the structure itself.
- **Good at:** Simple idea that influenced later tools.
- **Weak at:** Unmaintained since 2024.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Superseded by grammar-based engines.
- **Links:** [Repo](https://github.com/1rgs/jsonformer)
- **Popularity:** 4,935 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Jsonformer is a wrapper around Hugging Face models that fills in the fixed tokens during the generation process, and only delegates the generation of content tokens to the language model.” [source](https://github.com/1rgs/jsonformer)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41174420) · [2](https://github.com/1rgs/jsonformer/issues/45) · [3](https://github.com/1rgs/jsonformer/pull/16)

## Where to watch

- github.com/ggml-org/llama.cpp (grammars, sampling, peg parser)
- github.com/guidance-ai/llguidance
- github.com/mlc-ai/xgrammar
- github.com/dottxt-ai/outlines
- KoboldCpp release notes
- r/LocalLLaMA
