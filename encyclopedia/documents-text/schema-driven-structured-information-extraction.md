# Schema-driven structured information extraction

*Family: [Documents & text](README.md) · 20 entries · maturity: moving-fast · researched 2026-12-10*

Takes text (or a page image) and a schema or template and returns the fields in structured form such as JSON, with the right types.

**Uses:** Extracting invoice or contract fields as JSON; Zero-shot entity extraction with custom labels; PII detection and redaction; Pulling structured records from reports or clinical notes

## State of play

Three styles compete. Encoder models such as GLiNER, GLiNER2 and GLiNER2.5 (about 0.2-0.5B) do zero-shot entity, classification and structured extraction quickly on CPU. Generative extractors such as the NuExtract family (0.5B to 4B, text and vision) fill a JSON template and handle long documents and images. General LLMs with constrained decoding (Outlines, XGrammar, llama.cpp grammars, Instructor) or wrappers like LangExtract turn any local model into an extractor. Common problems are hallucinated values for missing fields, context-length limits (GLiNER2 reportedly caps around 2,048 tokens) and licence differences between model sizes.

## What's still missing

Small open extractors do not reliably report that a field is absent instead of inventing it on long scanned documents, and there is no standard open evaluation set for template-based extraction.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [GLiNER (v1 family)](#gliner-v1-family) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | active |
| [GLiNER multitask (Knowledgator)](#gliner-multitask-knowledgator) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [GLiNER2 (base, large)](#gliner2-base-large) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [GLiNER2 Python package](#gliner2-python-package) | library | ? | ? | cpu, nvidia, apple | Apache-2.0 | active |
| [GLiNER2.5 (base, multi)](#gliner25-base-multi) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Instructor](#instructor) | library | <1 MB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [LangExtract](#langextract) | library | 2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [llama.cpp grammars and JSON-schema mode](#llamacpp-grammars-and-json-schema-mode) | library | <1 MB | ≤16 GB | cpu, nvidia, amd, apple, phone | MIT | active |
| [Mistral Small 3.2 24B Instruct (Q8_0)](#mistral-small-32-24b-instruct-q8_0) | neural-model | 27 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [NuExtract-2.0 (2B, 4B, 8B)](#nuextract-20-2b-4b-8b) | neural-model | 3 GB | ≤16 GB | nvidia, apple, cpu | MIT (2B and 4B cards) | maintained |
| [NuExtract3](#nuextract3) | neural-model | 4 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [Outlines](#outlines) | library | <1 MB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Qwen3-30B-A3B-Instruct-2507 (Q4_K_M)](#qwen3-30b-a3b-instruct-2507-q4_k_m) | neural-model | 20 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Qwen3-32B (Q4_K_M)](#qwen3-32b-q4_k_m) | neural-model | 22 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [ReaderLM-v2](#readerlm-v2) | neural-model | 3 GB | ≤16 GB | nvidia, apple, cpu | CC-BY-NC-4.0 (non-commercial) | maintained |
| [Rules and gazetteers (spaCy EntityRuler, regular expressions)](#rules-and-gazetteers-spacy-entityruler-regular-expressions) | classical-method | 0.1 GB | ≤16 GB | cpu, phone, browser, mcu | MIT (spaCy) | maintained |
| [spacy-llm](#spacy-llm) | library | <1 MB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [XGrammar](#xgrammar) | library | <1 MB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [NuExtract-1.5 and NuExtract-1.5-tiny](#nuextract-15-and-nuextract-15-tiny) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | MIT | superseded |
| [NuExtract-tiny](#nuextract-tiny) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple, phone | MIT | superseded |

## Entries

### GLiNER (v1 family)

**neural-model** · by Urchade Zaratiana (Knowledgator and community) · about 0.1-0.5B params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2023-11 · active

- **What it does:** Generalist lightweight bidirectional-encoder NER that extracts any user-defined entity types zero-shot; many PII-redaction and multilingual fine-tunes exist.
- **Good at:** Fast, CPU-friendly and good for custom entity labels without LLM cost.
- **Weak at:** Entities and spans only, not nested schemas; accuracy drops on unusual entity types.
- **What people say:** Considered the practical alternative to prompting an LLM for NER; the GLiNER2 thread compares its GPU latency favourably.
- **Links:** [Hugging Face](https://huggingface.co/urchade/gliner_multi-v2.1) · [Repo](https://github.com/urchade/GLiNER)
- **Discussion:** [1](https://github.com/fastino-ai/GLiNER2/issues/17)
- **Popularity:** 4,328 GitHub stars · 175 Hugging Face likes · 30,450 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/urchade/GLiNER/issues/54) · [2](https://github.com/urchade/GLiNER/issues/184)

### GLiNER multitask (Knowledgator)

**neural-model** · by Knowledgator · about 0.4B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-05 · maintained

- **What it does:** GLiNER variant trained for multiple tasks (NER, relation extraction, summarisation-style spans) with one checkpoint.
- **Good at:** More tasks from one encoder than plain GLiNER.
- **Weak at:** Low download count; overlapped by GLiNER2.
- **What people say:** One thread reports an error running the relation-extraction snippet in token-level span mode, which the maintainers say needs a newer GLiNER package. Another reports a runtime error when fine-tuning with the project notebook. Users also ask for the synthetic training data, which was later published, and ask whether the model will be supported in transformers, given slow activity on the GLiNER repository.
- **Links:** [Hugging Face](https://huggingface.co/knowledgator/gliner-multitask-large-v0.5)
- **Discussion:** [1](https://huggingface.co/knowledgator/gliner-multitask-large-v0.5/discussions/2) · [2](https://huggingface.co/knowledgator/gliner-multitask-large-v0.5/discussions/5) · [3](https://huggingface.co/knowledgator/gliner-multitask-large-v0.5/discussions/1) · [4](https://huggingface.co/knowledgator/gliner-multitask-large-v0.5/discussions/9)
- **Popularity:** 142 Hugging Face likes · 680 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Named Entity Recognition (NER): Identifies and categorizes entities such as names, organizations, dates, and other specific items in the text.” [source](https://huggingface.co/knowledgator/gliner-multitask-large-v0.5)

### GLiNER2 (base, large)

**neural-model** · by Fastino · 0.21B (base) / 0.49B (large) params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-07 · active

- **What it does:** Unified schema-based extractor that does entity recognition, text classification, structured extraction and relation extraction with one small encoder model and a single API.
- **Good at:** Fast CPU extraction with custom labels and descriptions; multilingual checkpoint available.
- **Weak at:** A user thread reports about 2,048 token limit and degraded results when the text is chunked; GPU use needs the model moved to the device explicitly.
- **What people say:** One user measured about a second per call versus 30-50 ms for GLiNER v1 on a GPU server, and another asked about multilingual support, which the author later answered with the multilingual checkpoint.
- **Links:** [Hugging Face](https://huggingface.co/fastino/gliner2-base-v1) · [Repo](https://github.com/fastino-ai/GLiNER2) · [Paper](https://arxiv.org/abs/2507.18546)
- **Family** (as declared on Hugging Face): others here built on it: [GLiNER2-Guardrails-PII-Multi](../documents-text/pii-detection-and-scrubbing.md#gliner2-guardrails-pii-multi), [GLiGuard-300M](../documents-text/toxicity-and-profanity-detection.md#gliguard-300m)
- **Discussion:** [1](https://github.com/fastino-ai/GLiNER2/issues/17) · [2](https://github.com/fastino-ai/GLiNER2/issues/42) · [3](https://github.com/fastino-ai/GLiNER2/issues/6)
- **Popularity:** 2,516 GitHub stars · 107 Hugging Face likes · 168,006 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “GLiNER2 unifies Named Entity Recognition, Text Classification, Structured Data Extraction, and Relation Extraction into a single 205M parameter model.” [source](https://huggingface.co/fastino/gliner2-base-v1)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50264803) · [2](https://news.ycombinator.com/item?id=49796048)

### GLiNER2 Python package

**library** · by Fastino · memory need unknown · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-07 · active

- **What it does:** Python package for schema-based information extraction and text classification with GLiNER2 models. One model call handles several extraction tasks described in a schema.
- **Good at:** Runs the GLiNER2 model family from one interface, and the same schema style covers entities, classes and structures.
- **Weak at:** Tied to the GLiNER2 model family; other extraction models need other tools. The package is also on a fast release cycle, so pin the version.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://pypi.org/project/gliner2/)

### GLiNER2.5 (base, multi)

**neural-model** · by Fastino · 0.19B base / 0.29B multilingual params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-08 · active

- **What it does:** Newer GLiNER2 generation on a boundary-based architecture adding constrained classification, joint entity-relation extraction, span attributes and long-document helpers.
- **Good at:** Highest download counts among GLiNER2 releases; small enough for CPU; multilingual variant.
- **Weak at:** Needs the newer AutoExtractor loader; fewer community write-ups so far.
- **What people say:** Users report GLiNER2 not using the GPU through .to('cuda') and running slower than GLiNER v1, and ask about multilingual models and aspect-level sentiment. Contributors added multi-GPU DDP training and cleaner imports for vLLM serving.
- **Links:** [Hugging Face](https://huggingface.co/fastino/gliner2.5-base-v1) · [Repo](https://github.com/fastino-ai/GLiNER2)
- **Discussion:** [1](https://github.com/fastino-ai/GLiNER2/issues/17) · [2](https://github.com/fastino-ai/GLiNER2/issues/11) · [3](https://github.com/fastino-ai/GLiNER2/issues/6) · [4](https://github.com/fastino-ai/GLiNER2/pull/55) · [5](https://github.com/fastino-ai/GLiNER2/pull/144)
- **Popularity:** 2,516 GitHub stars · 45 Hugging Face likes · 251,622 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50264803) · [2](https://github.com/fastino-ai/GLiNER2/issues/42)

### Instructor

**library** · by 567 Labs (Jason Liu) · needs about <1 MB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2023-06 · active

- **What it does:** Python library that uses Pydantic models as the extraction schema and retries until the LLM's reply validates; works with local servers such as Ollama and llama.cpp.
- **Good at:** Very simple developer experience for typed extraction.
- **Weak at:** Retries cost tokens; relies on the model following the schema.
- **What people say:** One commenter reports using Instructor to force model output into a predefined Pydantic model, and says the output is guaranteed to fit that model.
- **Links:** [Repo](https://github.com/567-labs/instructor)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46349308)
- **Popularity:** 14,168 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/567-labs/instructor/pull/916) · [2](https://github.com/567-labs/instructor/pull/1392) · [3](https://github.com/567-labs/instructor/pull/135) · [4](https://github.com/567-labs/instructor/pull/439)

### LangExtract

**library** · by Google (not an officially supported product) · n/a (uses your LLM) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025 · active

- **What it does:** Python library that extracts structured data from long text with few-shot examples and maps each extraction back to its exact source span, with an interactive HTML review view. Supports local models through Ollama and cloud providers.
- **Good at:** Source grounding and visual review; works with small local models via Ollama.
- **Weak at:** Ollama does not support the library's schema constraint; the LLM can copy few-shot examples; heavy cloud use needs paid quotas.
- **What people say:** Users describe LangExtract as LLM-only, unlike a small local NER model, and note that its README covers local models through Ollama, with Gemini classes also in the code. One suggested it for indexing the questions a text can answer at ingest time.
- **Links:** [Repo](https://github.com/google/langextract)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46234442) · [2](https://news.ycombinator.com/item?id=44777793) · [3](https://news.ycombinator.com/item?id=45062258)
- **Popularity:** 39,450 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “LangExtract is a Python library that uses LLMs to extract structured information from unstructured text documents based on user-defined instructions.” [source](https://github.com/google/langextract)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Optimized for Long Documents: Overcomes the "needle-in-a-haystack" challenge of large document extraction by using an optimized strategy of text chunking, parallel processing, and multiple passes for higher recall.” [source](https://github.com/google/langextract)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45001544)

### llama.cpp grammars and JSON-schema mode

**library** · by ggml-org · needs about <1 MB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: MIT · released 2023-03 · active

- **What it does:** GBNF grammars and JSON-schema constraints that restrict a quantized local model's output to a schema.
- **Good at:** Runs with any GGUF model; no extra dependency.
- **Weak at:** Complex schemas can slow decoding.
- **What people say:** Users report that llama.cpp's BNF grammars can force a quantized model into a JSON schema, and that JSON Schema can be converted to its grammar format, including oneOf choices. One user found it much easier than controlling output token by token.
- **Links:** [Repo](https://github.com/ggml-org/llama.cpp)
- **Discussion:** [1](https://news.ycombinator.com/item?id=38428789) · [2](https://news.ycombinator.com/item?id=38786333) · [3](https://news.ycombinator.com/item?id=39672495)
- **Popularity:** 137,067 GitHub stars · licence on record: MIT

### Mistral Small 3.2 24B Instruct (Q8_0)

**neural-model** · by Mistral AI · 24B params · needs about 27 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-06 · active

- **What it does:** 24B vision-capable instruct model; Q8_0 is 25.1 GB, Q5_K_M 16.8 GB fits a 24 GB card with long context.
- **Good at:** Clean JSON/function-call output, document Q&A, summarisation.
- **Weak at:** Q8 leaves almost no context room on 32 GB.
- **What people say:** One commenter building a streaming voice pipeline says they use this model as the LLM and that it works well for their use case. Another comment says it works well as the LLM after switching from Nemotron 3.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Mistral-Small-3.2-24B-Instruct-2506-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Mistral Small 3.2 24B Instruct (vision)](../mid-size-single-job-llms/mid-size-vision-language-models.md#mistral-small-32-24b-instruct-vision)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46752256) · [2](https://news.ycombinator.com/item?id=46742667)
- **Popularity:** 201 Hugging Face likes · 87,583 recent downloads · licence on record: apache-2.0

### NuExtract-2.0 (2B, 4B, 8B)

**neural-model** · by NuMind · 2.2B / 3.8B / 8B params · needs about 3 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT (2B and 4B cards) · released 2025-05 · maintained

- **What it does:** Multimodal template-driven extraction models in three sizes; GGUF builds exist for the 2B and 4B.
- **Good at:** Mixed text and image input in a small size.
- **Weak at:** Superseded by NuExtract3 for new work.
- **Research note (no link, unverified):** GGUF quantized builds are used in LM Studio-style setups.
- **Links:** [Hugging Face](https://huggingface.co/numind/NuExtract-2.0-2B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2-VL-2B-Instruct](https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct); superseded by [NuExtract (tiny 0.5B, NuExtract3 4.5B)](../agents-safety/memory-extraction-and-query-expansion.md#nuextract-tiny-05b-nuextract3-45b)
- **Popularity:** 48 Hugging Face likes · 3,243 recent downloads · licence on record: mit

### NuExtract3

**neural-model** · by NuMind · 4.5B (card calls it 4B) params · needs about 4 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** Qwen3.5-4B-based extractor that fills a JSON template (typed fields, enums, arrays) from text, images or multi-page PDFs rendered as images; can also convert pages to Markdown. GGUF, FP8 and W4A16 builds are published.
- **Good at:** Typed extraction with null for missing values, image input, permissive licence and quantized builds that fit in about 4-5 GB.
- **Weak at:** No official VRAM figure; recommends reducing context and image count if memory runs out; vLLM-first serving.
- **What people say:** The model has the largest download count of the family and 400 likes; the GitHub repo's few issues are mostly template-definition and language-support questions.
- **Links:** [Hugging Face](https://huggingface.co/numind/NuExtract3) · [Repo](https://github.com/numindai/nuextract)
- **Family** (as declared on Hugging Face): fine-tuned from [Small instruct LLM with constrained decoding (Qwen3.5, Gemma 4 E2B/E4B)](../documents-text/zero-shot-and-few-shot-text-classification.md#small-instruct-llm-with-constrained-decoding-qwen35-gemma-4-e2be4b)
- **Discussion:** [1](https://github.com/numindai/nuextract/issues/5) · [2](https://github.com/numindai/nuextract/issues/1)
- **Popularity:** 276 GitHub stars · 402 Hugging Face likes · 25,837 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “NuExtract3 is a unified 4B vision-language reasoning model for document understanding.” [source](https://huggingface.co/numind/NuExtract3)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49290410)

### Outlines

**library** · by dottxt · needs about <1 MB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2023-03 · active

- **What it does:** Structured-generation library that forces any local model to emit valid JSON, regex or grammar-conforming output by masking tokens.
- **Good at:** Guarantees schema-valid JSON from small local models.
- **Weak at:** Valid format does not mean correct content; speed varies by backend.
- **What people say:** A pull request added a logits processor for llama-family models, which its author described as very early.
- **Links:** [Repo](https://github.com/dottxt-ai/outlines)
- **Discussion:** [1](https://github.com/dottxt-ai/outlines/pull/556)
- **Popularity:** 16,032 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Outlines guarantees structured outputs during generation — directly from any LLM.” [source](https://github.com/dottxt-ai/outlines)
- **Discussions that name it:** [1](https://github.com/dottxt-ai/outlines/pull/1010)

### Qwen3-30B-A3B-Instruct-2507 (Q4_K_M)

**neural-model** · by Alibaba Qwen · 30B (3B active) params · needs about 20 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-07 · active

- **What it does:** MoE general model; fast on Macs and 24 GB GPUs.
- **Good at:** Summarisation, schema extraction, query rewriting at speed.
- **Weak at:** Weaker reasoning than dense 32B.
- **What people say:** Commenters report it runs fast on consumer hardware, including a 24 GB GPU and a 16 GB mini PC at reduced quantisation. Quality reports are mixed: one found the Q4 quant not great for coding, while another says it is fast enough for coding work and a third finds a Q3 quant surprisingly sharp.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Qwen3-30B-A3B-Instruct-2507-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen3-30B-A3B-Instruct-2507 (Q4_K_M)](../mid-size-single-job-llms/small-coding-agents.md#qwen3-30b-a3b-instruct-2507-q4_k_m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48566516) · [2](https://news.ycombinator.com/item?id=47370701) · [3](https://news.ycombinator.com/item?id=46537097) · [4](https://news.ycombinator.com/item?id=46526698) · [5](https://news.ycombinator.com/item?id=46522661)
- **Popularity:** 327 Hugging Face likes · 250,136 recent downloads · licence on record: apache-2.0

### Qwen3-32B (Q4_K_M)

**neural-model** · by Alibaba Qwen · 32B params · needs about 22 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-04 · active

- **What it does:** Dense general model with thinking mode, usable for summarisation, extraction and rewriting.
- **Good at:** Long document summaries, JSON extraction.
- **Weak at:** Dense 32B is slower than the A3B MoE.
- **What people say:** One thread asks whether vLLM can load Qwen3 GGUF files and reports a validation error that the GGUF architecture is not supported in that vLLM version. The thread has no confirmed fix.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-32B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen3-32B](../general-purpose-local-llms/general-purpose-32-gb-class-llms-20-36b-quantized-to-fit-24-28-gb.md#qwen3-32b)
- **Discussion:** [1](https://huggingface.co/Qwen/Qwen3-32B-GGUF/discussions/3)
- **Popularity:** 80 Hugging Face likes · 123,282 recent downloads · licence on record: apache-2.0

### ReaderLM-v2

**neural-model** · by Jina AI · 1.5B params · needs about 3 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: CC-BY-NC-4.0 (non-commercial) · released 2025-01 · maintained

- **What it does:** Small language model that converts raw HTML to Markdown or to JSON following a given schema.
- **Good at:** HTML-to-structured conversion at 1.5B.
- **Weak at:** Non-commercial licence; HTML only.
- **Research note (no link, unverified):** Used for scraping workflows; licence limits business use.
- **Links:** [Hugging Face](https://huggingface.co/jinaai/ReaderLM-v2)
- **Popularity:** 823 Hugging Face likes · 1,542 recent downloads · licence on record: cc-by-nc-4.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43864473)

### Rules and gazetteers (spaCy EntityRuler, regular expressions)

**classical-method** · by community · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser, mcu · licence: MIT (spaCy) · released classic · maintained

- **What it does:** Pattern and dictionary matching for well-formatted fields such as dates, IDs and amounts, often used to validate or pre-fill LLM extraction.
- **Good at:** Deterministic, auditable, free.
- **Weak at:** Brittle on layout changes and free text.
- **What people say:** An ML engineer at a PDF extraction company says hand-written regexes and gazetteers remain the backbone of invoice and receipt extraction, with ML as a fallback. They also note that the regexes build up tech debt and maintenance cost.
- **Links:** [Repo](https://github.com/explosion/spaCy)
- **Discussion:** [1](https://news.ycombinator.com/item?id=22481895)
- **Popularity:** 34,112 GitHub stars · licence on record: MIT

### spacy-llm

**library** · by Explosion · needs about <1 MB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2023-03 · maintained

- **What it does:** Integrates local and hosted LLMs into spaCy pipelines for NER, text classification and other structured tasks with configurable prompts.
- **Good at:** Lets you mix cheap classical spaCy components with an LLM.
- **Weak at:** Slower than dedicated extractors like GLiNER.
- **What people say:** The Swirl search project said it uses spacy-llm for similarity matching, reranking merged results from several sources.
- **Links:** [Repo](https://github.com/explosion/spacy-llm)
- **Discussion:** [1](https://news.ycombinator.com/item?id=37587354)
- **Popularity:** 1,400 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “This package integrates Large Language Models (LLMs) into spaCy, featuring a modular system for fast prototyping and prompting, and turning unstructured responses into robust outputs for various NLP tasks, no training data required.” [source](https://github.com/explosion/spacy-llm)
- **Discussions that name it:** [1](https://github.com/explosion/spacy-llm/pull/242) · [2](https://github.com/explosion/spacy-llm/pull/176)

### XGrammar

**library** · by MLC / CMU · needs about <1 MB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-06 · active

- **What it does:** Fast portable structured-generation engine for grammar and JSON schema constraints, used in several inference servers.
- **Good at:** Low overhead constrained decoding.
- **Weak at:** Mostly consumed through other servers rather than directly.
- **What people say:** Users list XGrammar with Outlines and Guidance as mature open-source options for grammar and JSON-schema constrained decoding. One caveat raised is that constrained decoding guarantees valid syntax, not semantic correctness.
- **Links:** [Repo](https://github.com/mlc-ai/xgrammar)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46654094) · [2](https://news.ycombinator.com/item?id=45931870) · [3](https://news.ycombinator.com/item?id=46715740)
- **Popularity:** 2,036 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “XGrammar is an open-source library for efficient, flexible, and portable structured generation.” [source](https://github.com/mlc-ai/xgrammar)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50246299)

### NuExtract-1.5 and NuExtract-1.5-tiny

**neural-model** · by NuMind · 3.8B / 0.5B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2024-09 · superseded

- **What it does:** Text-only structured extraction models (Phi-3.5-mini based and a 0.5B tiny) that return JSON from a template; multilingual.
- **Good at:** The tiny version runs on CPU and phones; GGUF builds in widespread use.
- **Weak at:** Text only; small models miss fields on long documents.
- **Research note (no link, unverified):** Popular in LM Studio and bartowski GGUF form with several thousand downloads each.
- **Links:** [Hugging Face](https://huggingface.co/numind/NuExtract-1.5) · [Repo](https://github.com/numindai/nuextract)
- **Family** (as declared on Hugging Face): fine-tuned from [microsoft/Phi-3.5-mini-instruct](https://huggingface.co/microsoft/Phi-3.5-mini-instruct); superseded by [NuExtract (tiny 0.5B, NuExtract3 4.5B)](../agents-safety/memory-extraction-and-query-expansion.md#nuextract-tiny-05b-nuextract3-45b)
- **Popularity:** 276 GitHub stars · 252 Hugging Face likes · 1,300 recent downloads · licence on record: mit

### NuExtract-tiny

**neural-model** · by NuMind · 0.46B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: MIT · released 2024-05 · superseded

- **What it does:** First small NuExtract model, a Qwen-1.5-0.5B-sized extractor that fills JSON templates.
- **Good at:** Smallest template-driven extractor; runs on CPU.
- **Weak at:** English-centric and replaced by 1.5-tiny.
- **Research note (no link, unverified):** Still downloaded about 18,000 times a month, mostly in edge demos.
- **Links:** [Hugging Face](https://huggingface.co/numind/NuExtract-tiny)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen1.5-0.5B](https://huggingface.co/Qwen/Qwen1.5-0.5B); superseded by [NuExtract (tiny 0.5B, NuExtract3 4.5B)](../agents-safety/memory-extraction-and-query-expansion.md#nuextract-tiny-05b-nuextract3-45b)
- **Popularity:** 45 Hugging Face likes · 18,415 recent downloads · licence on record: mit

## Where to watch

- numind and fastino organisations on the Hub
- knowledgator
- google/langextract issues
- r/LocalLLaMA structured-output threads
- dottxt-ai and mlc-ai repos
