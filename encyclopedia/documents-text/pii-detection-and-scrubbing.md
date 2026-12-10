# PII detection and scrubbing

*Family: [Documents & text](README.md) · 29 entries · maturity: moving-fast · researched 2026-12-02*

Finds personal data (names, emails, phone numbers, IDs, addresses, secrets) in text so it can be masked or replaced before the text leaves your control.

**Uses:** Sanitising prompts before they go to a cloud LLM; Log and ticket redaction; De-identifying clinical notes and transcripts; Cleaning training data and datasets before sharing; Chat and call-centre moderation; Screen-capture and agent-trace scrubbing

## State of play

This is the busiest category in the family. Since April 2026 there are three families of small token-classifier or span models you can run locally: OpenAI's Privacy Filter (a 1.5B mixture-of-experts encoder that only uses about 50M parameters per token) and its many fine-tunes, GLiNER-style zero-shot span models (fastino GLiNER2-PII, knowledgator, NVIDIA, Horizon-Labs on mmBERT), and Perplexity's 0.6B PII-Tracer built for on-device gating. Tiny ONNX models (Mozilla's 15 MB chat redactor, gravitee's 28M BERT, OpenMed's 33-44M clinical models) cover browsers and phones. Practitioners keep pairing a model with deterministic rules: regex and checksum validation for card numbers, IBANs and national IDs (Presidio, DataFog), and a model for names, addresses and free-text identifiers. Open problems are over-redaction of dates, organisations and ordinary words, weak non-Latin and CJK coverage, boundary errors on addresses, and the fact that a probabilistic filter is a data-minimisation aid, not legal anonymisation. Many headline models are trained on synthetic data (ai4privacy, Nemotron-PII, Gretel), so real-world recall is the thing to test yourself. Reversible redaction (swapping back after the LLM replies) is where several commenters say the real engineering effort sits. A second wave of encoder-based detectors appeared in mid-2026 (Liquid's LFM2.5 encoder, Fastino's combined PII-plus-guardrail GLiNER2, many fine-tunes of OpenAI's Privacy Filter), and several of them carry custom or trial-style licences, so check the licence file, not just the Hub tag.

## What's still missing

No open model is trusted as a complete anonymiser; recall on real (non-synthetic) text, non-Latin scripts, addresses and quasi-identifiers is unproven, and there is no widely accepted open real-data benchmark. Reversible redaction proxies are mostly home-built.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ai4privacy / OpenPII models](#ai4privacy--openpii-models) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, browser | MIT (ai4privacy models); CC-BY-NC-4.0 for Isotonic DeBERTa/DistilBERT fine-tunes | maintained |
| [bardsai EU PII anonymisation v3](#bardsai-eu-pii-anonymisation-v3) | neural-model | 0.7 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [DataFog](#datafog) | library | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [fuseji-ja-pii-310m](#fuseji-ja-pii-310m) | neural-model | 0.7 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [gliner-stream-pii-v1.0](#gliner-stream-pii-v10) | neural-model | 1.3 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [GLiNER2-Guardrails-PII-Multi](#gliner2-guardrails-pii-multi) | neural-model | 0.7 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [GLiNER2-PII (privacy-filter-PII-multi)](#gliner2-pii-privacy-filter-pii-multi) | neural-model | 0.7 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [gliner_multi_pii-v1](#gliner_multi_pii-v1) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | maintained |
| [gravitee bert-small-pii-detection](#gravitee-bert-small-pii-detection) | neural-model | 0.1 GB | ≤16 GB | cpu, browser | Apache-2.0 | maintained |
| [Horizon-Labs pii-redactor (small/base)](#horizon-labs-pii-redactor-smallbase) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, browser | Apache-2.0 | active |
| [Kavach-PII-270M](#kavach-pii-270m) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple, phone | Gemma Terms of Use (pass-through restrictions) | active |
| [knowledgator GLiNER-PII (large/base/small/edge v1.0)](#knowledgator-gliner-pii-largebasesmalledge-v10) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, browser | Apache-2.0 | maintained |
| [LFM2-350M-PII-Extract-JP](#lfm2-350m-pii-extract-jp) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple, phone | LFM Open License (custom; check commercial terms) | maintained |
| [LFM2.5-Encoder-350M-PII-Detector](#lfm25-encoder-350m-pii-detector) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia, apple | LFM Open License 1.0 (custom, Hub licence 'other') | active |
| [Microsoft Presidio](#microsoft-presidio) | library | 1 GB | ≤16 GB | cpu | MIT | active |
| [Mozilla smart-pii-redactor v1](#mozilla-smart-pii-redactor-v1) | neural-model | 50 MB | ≤16 GB | cpu, browser, phone | Apache-2.0 | active |
| [NVIDIA gliner-PII](#nvidia-gliner-pii) | neural-model | 1.3 GB | ≤16 GB | cpu, nvidia | NVIDIA Open Model License (not OSI open source) | maintained |
| [OpenAI Privacy Filter](#openai-privacy-filter) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | active |
| [OpenMed PII clinical models (SuperClinical, ClinicalE5, language-specific)](#openmed-pii-clinical-models-superclinical-clinicale5-language-specific) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, phone, browser | Apache-2.0 | active |
| [OpenMed privacy-filter fine-tunes (multilingual-v2, nemotron-v2)](#openmed-privacy-filter-fine-tunes-multilingual-v2-nemotron-v2) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [PII-Tracer](#pii-tracer) | neural-model | 0.7 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [Regex and checksum recognisers](#regex-and-checksum-recognisers) | classical-method | <1 MB | ≤16 GB | cpu, mcu, browser, phone | n/a (patterns and algorithms; check each library) | active |
| [Roblox PII classifier v2](#roblox-pii-classifier-v2) | neural-model | 1.2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [screenpipe pii-redactor](#screenpipe-pii-redactor) | neural-model | 0.4 GB | ≤16 GB | cpu | CC-BY-NC-4.0 (non-commercial; commercial licence by contact) | active |
| [Sentinel PII Redaction (Granite 4.0 Micro)](#sentinel-pii-redaction-granite-40-micro) | neural-model | 2.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [tabularisai eu-pii-safeguard](#tabularisai-eu-pii-safeguard) | neural-model | 1.2 GB | ≤16 GB | cpu, nvidia, apple | Gated; Hub tag Apache-2.0 but licence name 'commercial-evaluation' (30-day commercial trial, then paid licence; academic use free). Read LICENSE.md before use. | maintained |
| [LLM Guard Anonymize scanner](#llm-guard-anonymize-scanner) | library | 1.5 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [Piiranha v1](#piiranha-v1) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, browser | CC-BY-NC-ND-4.0 (non-commercial, no derivatives) | stale |
| [scrubadub](#scrubadub) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | stale |

## Entries

### ai4privacy / OpenPII models

**neural-model** · by ai4privacy (and community fine-tunes) · 150M (ai4privacy builds) and 66-278M DeBERTa/DistilBERT fine-tunes by others params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: MIT (ai4privacy models); CC-BY-NC-4.0 for Isotonic DeBERTa/DistilBERT fine-tunes · released 2025-02 · maintained

- **What it does:** Token classifiers trained on the ai4privacy PII-masking datasets (the same data behind many other models), including multilingual categorical anonymisers with ONNX builds.
- **Good at:** Open data lineage; many small multilingual builds.
- **Weak at:** Synthetic data; the popular Isotonic variants are non-commercial; label taxonomies differ between releases.
- **Research note (no link, unverified):** The dataset is the common training source for dozens of other redactors listed on the Hub.
- **Links:** [Hugging Face](https://huggingface.co/ai4privacy/llama-ai4privacy-multilingual-categorical-anonymiser-openpii)
- **Family** (as declared on Hugging Face): quantized from [ModernBERT (base, large)](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#modernbert-base-large)
- **Popularity:** 24 Hugging Face likes · 1,417 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “This model is designed to redact and classify Personally Identifiable Information (PII) from multilingual text.” “This model both redacts and classifies PII into specific categories (e.g., GIVENNAME, EMAIL).” [source](https://huggingface.co/ai4privacy/llama-ai4privacy-multilingual-categorical-anonymiser-openpii)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It is intended for both redaction and PII classification purposes.” [source](https://huggingface.co/ai4privacy/llama-ai4privacy-multilingual-categorical-anonymiser-openpii)

### bardsai EU PII anonymisation v3

**neural-model** · by bards.ai · 0.31B (mmBERT-base, ModernBERT-style) params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** A token classifier with 37 PII types for all 24 official EU languages and an 8,192-token context; v3 adds date/time and URL labels and lowers the 'outside' bias to raise recall.
- **Good at:** European-language coverage and long context in a small model.
- **Weak at:** DATE_TIME masks ordinary dates; multi-line addresses, glued labels and venue names tagged as locations; heavy OCR noise lowers recall.
- **Research note (no link, unverified):** The model card lists its own error patterns candidly.
- **Links:** [Hugging Face](https://huggingface.co/bardsai/eu-pii-anonimization-multilang-v3)
- **Family** (as declared on Hugging Face): quantized from [mmBERT (small, base)](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#mmbert-small-base)
- **Popularity:** 11 Hugging Face likes · 2,802 recent downloads · licence on record: apache-2.0

### DataFog

**library** · by DataFog · n/a (regex default; optional spaCy/GLiNER/OCR) params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · active

- **What it does:** A lightweight Python SDK for PII detection and redaction with a regex-only base install that runs fully offline, plus optional NER and OCR extras.
- **Good at:** Tiny install and fast on pattern-type data.
- **Weak at:** Regex-only mode misses names and free text; its speed claims are the vendor's own.
- **What people say:** Comparison blogs are mostly vendor-written.
- **Links:** [Repo](https://github.com/datafog/datafog-python)
- **Discussion:** [1](https://dev.to/gunxueqiu6/open-source-vs-commercial-ai-privacy-tools-5-options-compared-4o7c)
- **Popularity:** 80 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “DataFog is a Python library for detecting and redacting personally identifiable information (PII).” [source](https://github.com/datafog/datafog-python)
- **Discussions that name it:** [1](https://github.com/DataFog/datafog-python/pull/162)

### fuseji-ja-pii-310m

**neural-model** · by s-zaizen · ~310M params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-12 · active

- **What it does:** A Japanese-focused PII token classifier published on 2026-12-01; the model card was not read, so labels and training data are unverified.
- **Good at:** Fills the Japanese gap next to LFM2-350M-PII-Extract-JP, with a permissive licence.
- **Weak at:** Brand new and unproven; documentation not reviewed.
- **Research note (no link, unverified):** Hub shows 34 downloads and 0 likes (days old). Treat as a lead to watch, not a recommendation.
- **Links:** [Hugging Face](https://huggingface.co/s-zaizen/fuseji-ja-pii-310m)
- **Family** (as declared on Hugging Face): fine-tuned from [Language-specific BERTs (CamemBERT, BERTimbau, BETO, Japanese BERT, ModernBERT-ja)](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#language-specific-berts-camembert-bertimbau-beto-japanese-bert-modernbert-ja)
- **Popularity:** 36 recent downloads · licence on record: apache-2.0

### gliner-stream-pii-v1.0

**neural-model** · by Knowledgator / Wordcab · 0.6B (Qwen3-0.6B base) params · needs about 1.3 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2026-07 · active

- **What it does:** Streaming PII detection: you feed text in chunks (live chat, speech transcripts, logs) and each call returns the full current session snapshot of entities, with open labels.
- **Good at:** Incremental detection on partial text without re-sending everything.
- **Weak at:** Multilingual quality well behind English, especially legal and administrative text; chunk boundaries must be preserved verbatim; sessions must be cleared.
- **Research note (no link, unverified):** The card is candid that multilingual legal text is the main weak spot and tells users to validate on their own languages and thresholds.
- **Links:** [Hugging Face](https://huggingface.co/knowledgator/gliner-stream-pii-v1.0)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3 0.6B and 1.7B](../how-people-use-them-app-level-categories/background-task-models-for-chat-apps.md#qwen3-06b-and-17b)
- **Popularity:** 26 Hugging Face likes · 112 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “An open-label PII detector built with the GLiNER streaming-span architecture and a Qwen3-0.6B causal backbone.” [source](https://huggingface.co/knowledgator/gliner-stream-pii-v1.0)

### GLiNER2-Guardrails-PII-Multi

**neural-model** · by Fastino · ~307M params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-06 · active

- **What it does:** One GLiNER2 checkpoint that does both PII span extraction (42 entity types) and safety moderation (prompt/response safety, toxicity, jailbreak, refusal), so a pipeline can drop two models for one. Seven European languages.
- **Good at:** Replaces separate PII and guard models; Apache licence; small and CPU-friendly.
- **Weak at:** Training PII data is synthetic and not human-validated; can over-predict 'person'; non-European scripts untested; safety outputs need per-deployment threshold calibration.
- **Research note (no link, unverified):** Hub shows about 2.5k downloads and 43 likes. The card warns it is a classifier and extractor, not a full safety policy, and may miss novel attack patterns.
- **Links:** [Hugging Face](https://huggingface.co/fastino/GLiNER2-Guardrails-PII-Multi)
- **Family** (as declared on Hugging Face): fine-tuned from [GLiNER2 and GLiNER2.5](../documents-text/keyword-and-keyphrase-extraction.md#gliner2-and-gliner25)
- **Popularity:** 43 Hugging Face likes · 2,495 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Multilingual: supports EN, FR, ES, DE, IT, PT, NL for both tasks.” [source](https://huggingface.co/fastino/GLiNER2-Guardrails-PII-Multi)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “PII training data is fully synthetic and not human-validated; precision leaves room for improvement and the model can over-predict person entities.” [source](https://huggingface.co/fastino/GLiNER2-Guardrails-PII-Multi)

### GLiNER2-PII (privacy-filter-PII-multi)

**neural-model** · by Fastino (Pioneer) · 0.3B params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-05 · active

- **What it does:** A GLiNER2 fine-tune with 42 PII types in 7 groups across English, French, Spanish, German, Italian, Portuguese and Dutch; you can pass any subset of labels at inference time, so the label policy is configurable without retraining.
- **Good at:** Small and CPU-friendly; adjustable labels per call; handles schema-based extraction in the same package.
- **Weak at:** Trained on a few thousand synthetic texts; the card admits it over-predicts names and that non-European locales and scripts are unmeasured; one benchmark only.
- **What people say:** In the GLiNER2 launch thread on HN, readers liked the CPU-first design but complained about packaging: a dependency on the original gliner package, emoji printing to stdout, and a network call to Hugging Face on every import. Pioneer markets it as beating OpenAI's filter; Tonic's comparison of a rival product is vendor-authored, so treat head-to-head claims cautiously.
- **Links:** [Hugging Face](https://huggingface.co/fastino/gliner2-privacy-filter-PII-multi) · [Repo](https://github.com/fastino-ai/GLiNER2) · [Home](https://pioneer.ai/research/gliner2-pii-a-multilingual-model-for-personally-identifiable-information-extraction)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47266736) · [2](https://news.ycombinator.com/item?id=48137495)
- **Popularity:** 2,516 GitHub stars · 123 Hugging Face likes · 113,498 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “GLiNER2-PII is a fine-tune of the GLiNER2 model (205M parameters) for detecting and masking personally identifiable information across 42 entity types and 7 languages.” [source](https://huggingface.co/fastino/gliner2-privacy-filter-PII-multi)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Precision (0.35–0.37 on SPY) leaves room for improvement; the model tends to over-predict name entities, sometimes confusing common nouns, organisation names, and product names with personal names.” [source](https://huggingface.co/fastino/gliner2-privacy-filter-PII-multi)
- **Discussions that name it:** [1](https://github.com/fastino-ai/GLiNER2/issues/17) · [2](https://github.com/fastino-ai/GLiNER2/issues/42)

### gliner_multi_pii-v1

**neural-model** · by urchade (GLiNER author) · ~0.3B (not stated on card) params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2024-04 · maintained

- **What it does:** The original GLiNER PII checkpoint: zero-shot span extraction where you list the entity labels you want. Has ONNX builds (onnx-community) and is the model Presidio's GLiNER sample uses.
- **Good at:** Flexible labels, strong on names and free-text identifiers, easy Presidio and spaCy integration through gliner-spacy.
- **Weak at:** No checksum or format validation; address boundaries and fixed-format IDs (SSN, PAN, bank accounts) give false positives and negatives; label wording changes results; checkpoint is limited to six Latin-script languages.
- **What people say:** A blog test on German company names found GLiNER the best option, while Presidio defaults did poorly. Hub users ask how to cut false positives on SSN, PAN and state IDs without fine-tuning, and were told it loads only through GLiNER, not AutoModelForTokenClassification.
- **Links:** [Hugging Face](https://huggingface.co/urchade/gliner_multi_pii-v1) · [Repo](https://github.com/urchade/GLiNER)
- **Discussion:** [1](https://ndurner.github.io/ner) · [2](https://huggingface.co/urchade/gliner_multi_pii-v1/discussions/7) · [3](https://huggingface.co/urchade/gliner_multi_pii-v1/discussions/6) · [4](https://particula.tech/blog/presidio-vs-gliner-pii-redaction-llm)
- **Popularity:** 4,328 GitHub stars · 180 Hugging Face likes · 91,522 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “GLiNER is a Named Entity Recognition (NER) model capable of identifying any entity type using a bidirectional transformer encoder (BERT-like).” [source](https://huggingface.co/urchade/gliner_multi_pii-v1)

### gravitee bert-small-pii-detection

**neural-model** · by Gravitee · 28.5M params · needs about 0.1 GB of memory (estimate) · runs on cpu, browser · licence: Apache-2.0 · released 2025-09 · maintained

- **What it does:** A small BERT token classifier for PII with an ONNX build in onnx-community.
- **Good at:** Very small and fast; trivial to embed.
- **Weak at:** English-centric and limited label detail compared with the larger families.
- **Research note (no link, unverified):** Download counts suggest it is a popular lightweight choice.
- **Links:** [Hugging Face](https://huggingface.co/gravitee-io/bert-small-pii-detection)
- **Family** (as declared on Hugging Face): quantized from [prajjwal1/bert-small](https://huggingface.co/prajjwal1/bert-small)
- **Popularity:** 8 Hugging Face likes · 20,617 recent downloads · licence on record: apache-2.0

### Horizon-Labs pii-redactor (small/base)

**neural-model** · by Horizon-Labs · 141M (small) / 308M (base), mmBERT params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: Apache-2.0 · released 2026-09 · active

- **What it does:** mmBERT token classifiers over 29 entity types (including SECRET for API keys, tokens and connection strings) in 30+ languages, with ONNX and Transformers.js support; sister variants exist for Indic languages.
- **Good at:** Secrets plus PII in one model; broad scripts; browser and edge ready.
- **Weak at:** Mostly synthetic training data; dates over-tagged; no health or religion labels; quasi-identifiers remain.
- **Research note (no link, unverified):** A very new release.
- **Links:** [Hugging Face](https://huggingface.co/Horizon-Labs/pii-redactor-small)
- **Family** (as declared on Hugging Face): quantized from [jhu-clsp/mmBERT-small](https://huggingface.co/jhu-clsp/mmBERT-small)
- **Popularity:** 5 Hugging Face likes · 1,687 recent downloads · licence on record: apache-2.0

### Kavach-PII-270M

**neural-model** · by inboxpraveen · 0.27B (Gemma-3-270M fine-tune) params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Gemma Terms of Use (pass-through restrictions) · released 2026-09 · active

- **What it does:** A generative PII extractor: you give it a fixed instruction with 52 labels and it returns a JSON list of label/value pairs in 29 languages; a helper script locates values in the source and windows long text.
- **Good at:** Runs in llama.cpp, Ollama or LM Studio at a 249 MB Q4_K_M; very broad label list.
- **Weak at:** Returns values, not offsets; needs greedy decoding; some predicted values never appear in the source; mixed random capitalisation hurts; Q2 quantisation is not recommended.
- **Research note (no link, unverified):** The card documents its own failure modes (hallucinated values, case sensitivity).
- **Links:** [Hugging Face](https://huggingface.co/inboxpraveen/Kavach-PII-270M-GGUF)
- **Family** (as declared on Hugging Face): quantized from [inboxpraveen/Kavach-PII-270M](https://huggingface.co/inboxpraveen/Kavach-PII-270M)
- **Popularity:** 3 Hugging Face likes · 823 recent downloads · licence on record: gemma
- **How it works, from the project's page** (picked by a model, not rewritten): “GGUF builds of Kavach PII 270M v2, a 270M parameter model that extracts 52 kinds of personal data from text in 29 languages.” [source](https://huggingface.co/inboxpraveen/Kavach-PII-270M-GGUF)

### knowledgator GLiNER-PII (large/base/small/edge v1.0)

**neural-model** · by Knowledgator / Wordcab · four sizes; ONNX files 0.2-0.33 GB params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: Apache-2.0 · released 2025-09 · maintained

- **What it does:** A family of GLiNER PII models with 60+ predefined categories plus any custom label; ONNX FP16 and UINT8 builds, and community Rust (gline-rs), C++ and JavaScript runtimes.
- **Good at:** Size ladder from edge to large; Rust and JS inference make it easy to ship inside apps.
- **Weak at:** Recall lower than precision at default threshold; multilingual quality is a recurring question; zero-shot labels outside the predefined set are not benchmarked.
- **What people say:** Hub users ask about multilingual performance and C++/Rust inference, which suggests people try to embed it in non-Python stacks; the HN GLiNER2 thread mentions gline-rs as the production-minded Rust option.
- **Links:** [Hugging Face](https://huggingface.co/knowledgator/gliner-pii-large-v1.0) · [Repo](https://github.com/fbilhaut/gline-rs)
- **Discussion:** [1](https://huggingface.co/knowledgator/gliner-pii-large-v1.0/discussions/2) · [2](https://huggingface.co/knowledgator/gliner-pii-large-v1.0/discussions/4)
- **Popularity:** 173 GitHub stars · 47 Hugging Face likes · 31,076 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “GLiNER (Generalist and Lightweight Named Entity Recognition) is a bidirectional transformer model that can identify any entity type without predefined categories.” [source](https://huggingface.co/knowledgator/gliner-pii-large-v1.0)
- **Discussions that name it:** [1](https://github.com/fbilhaut/gline-rs/issues/12) · [2](https://github.com/fbilhaut/gline-rs/issues/15)

### LFM2-350M-PII-Extract-JP

**neural-model** · by Liquid AI · 0.35B params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: LFM Open License (custom; check commercial terms) · released 2025-09 · maintained

- **What it does:** A small LFM2 model tuned for Japanese PII extraction to JSON, with GGUF builds, aimed at on-device redaction.
- **Good at:** Japanese text, where most English-trained filters are weakest.
- **Weak at:** Single-language; generative output format needs validation; custom licence.
- **Research note (no link, unverified):** The Hub shows steady interest (dozens of likes).
- **Links:** [Hugging Face](https://huggingface.co/LiquidAI/LFM2-350M-PII-Extract-JP)
- **Family** (as declared on Hugging Face): fine-tuned from [LFM2-350M / LFM2-700M](../tiny-tinyml-on-device/tiny-language-models-100-600m.md#lfm2-350m--lfm2-700m)
- **Popularity:** 62 Hugging Face likes · 2,333 recent downloads · licence on record: other

### LFM2.5-Encoder-350M-PII-Detector

**neural-model** · by Liquid AI · 350M params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: LFM Open License 1.0 (custom, Hub licence 'other') · released 2026-06 · active

- **What it does:** A full fine-tune of Liquid's 350M encoder that tags 40 PII types across 16 languages, including credentials (API keys, JWTs, private keys), IBANs, health fields and special-category data. Needs trust_remote_code and helper decoding scripts.
- **Good at:** Wide label set including secrets and special-category data; small enough for CPU; 16 languages including CJK, Arabic, Hindi and Thai.
- **Weak at:** Custom licence rather than Apache; type confusion between similar labels (the card notes span detection scores higher than exact-type scores); needs custom decode code; the card concedes rivals win on some in-distribution benchmarks.
- **Research note (no link, unverified):** Hub shows about 4k downloads and 47 likes. The card itself is candid that scores vary widely by dataset and that date-of-birth labelling conventions penalise correct predictions.
- **Links:** [Hugging Face](https://huggingface.co/LiquidAI/LFM2.5-Encoder-350M-PII-Detector)
- **Family** (as declared on Hugging Face): fine-tuned from [LFM2.5-Encoder (230M, 350M)](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#lfm25-encoder-230m-350m)
- **Popularity:** 48 Hugging Face likes · 4,050 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “A full fine-tune of LFM2.5-Encoder-350M with a token-classification head, covering 40 PII types across 16 languages.” [source](https://huggingface.co/LiquidAI/LFM2.5-Encoder-350M-PII-Detector)

### Microsoft Presidio

**library** · by Microsoft (now community-run) · n/a (regex, checksums, spaCy/transformers/GLiNER backends) params · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2019 · active

- **What it does:** A pluggable analyzer plus anonymizer: recognisers (regex with checksums and context words, spaCy, Stanza, transformers, GLiNER, deny lists) find PII, and configurable operators mask, hash, replace or encrypt it.
- **Good at:** Validated structured identifiers (cards, IBANs, national IDs), explainable detections, custom recognisers, image redaction; the default glue layer for most pipelines.
- **Weak at:** English-first and needs per-language config and rewritten context words; recall falls on partial or obfuscated identifiers; default spaCy ORGANIZATION false positives (ignored by default); reversible redaction is DIY.
- **What people say:** A practitioner write-up calls it a pattern engine with a name detector bolted on and recommends it as the base, adding GLiNER in series for names and addresses; HN commenters asked how the OpenAI filter compares and suggested plugging models into Presidio.
- **Links:** [Repo](https://github.com/microsoft/presidio) · [Home](https://microsoft.github.io/presidio/)
- **Discussion:** [1](https://particula.tech/blog/presidio-vs-gliner-pii-redaction-llm) · [2](https://github.com/microsoft/presidio/issues/822) · [3](https://news.ycombinator.com/item?id=47870901)
- **Popularity:** 12,168 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46231391) · [2](https://news.ycombinator.com/item?id=46623176)

### Mozilla smart-pii-redactor v1

**neural-model** · by Mozilla · XLM-R MiniLM, 6 layers (about 15 MB at q4) params · needs about 50 MB of memory (estimate) · runs on cpu, browser, phone · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** A tiny ONNX token classifier that redacts PERSON, STREET_ADDRESS, DOB, in-context IDs, secrets and usernames from chat messages while keeping orgs, places and public names; fixed-format items like emails and cards are left to rules.
- **Good at:** Smallest serious option; runs client-side through Transformers.js.
- **Weak at:** 256-token windows (caller must split); the q8 file needs a recent ONNX Runtime and fails in onnxruntime-web 1.22; the uint8 fallback loses recall.
- **Research note (no link, unverified):** A new Mozilla release.
- **Links:** [Hugging Face](https://huggingface.co/Mozilla/smart-pii-redactor-v1-onnx)
- **Family** (as declared on Hugging Face): quantized from [nreimers/mMiniLMv2-L6-H384-distilled-from-XLMR-Large](https://huggingface.co/nreimers/mMiniLMv2-L6-H384-distilled-from-XLMR-Large)
- **Popularity:** 1 Hugging Face likes · 1,428 recent downloads · licence on record: apache-2.0

### NVIDIA gliner-PII

**neural-model** · by NVIDIA · 0.57B params · needs about 1.3 GB of memory (estimate) · runs on cpu, nvidia · licence: NVIDIA Open Model License (not OSI open source) · released 2025-08 · maintained

- **What it does:** A GLiNER large fine-tune over 55+ PII/PHI categories, trained on the Nemotron-PII data, English only, aimed at healthcare, finance and legal redaction.
- **Good at:** Broad English label coverage with zero-shot label flexibility.
- **Weak at:** English only; card lists Linux as the supported OS and recommends validation and human review; licence is NVIDIA's own terms, not Apache.
- **Research note (no link, unverified):** It mostly appears as a baseline in other vendors' PII posts, and the card itself stresses domain, format and threshold sensitivity.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/gliner-PII)
- **Popularity:** 172 Hugging Face likes · 15,598 recent downloads · licence on record: other

### OpenAI Privacy Filter

**neural-model** · by OpenAI · 1.5B total / ~50M active (sparse MoE token classifier) params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** A bidirectional token classifier that labels every token in one pass over 8 PII categories (account number, address, email, person, phone, URL, date, secret) with a 128k-token context, so long documents need no chunking. Runs through Transformers or Transformers.js.
- **Good at:** Fast single-pass redaction of long English text; runs on a laptop or in a browser; clean Apache licence and easy fine-tuning for a changed label policy.
- **Weak at:** Label set is fixed (8 categories, no given/family name split); mostly English; misses uncommon names, initials, regional formats and novel credential formats; over-tags public organisations and ordinary nouns.
- **What people say:** Hacker News readers found it useful for locating typed spans, but one tester saw words like 'matter' and 'end' tagged as organisations and others report over-redaction of dates and weak non-English names. Several argued regex already covers card numbers and that a probabilistic filter is risky for compliance; the hard part was said to be the reversible mapping layer, not detection.
- **Links:** [Hugging Face](https://huggingface.co/openai/privacy-filter) · [Repo](https://github.com/openai/privacy-filter) · [Home](https://openai.com/index/introducing-openai-privacy-filter/)
- **Family** (as declared on Hugging Face): others here built on it: [OpenMed privacy-filter fine-tunes (multilingual-v2, nemotron-v2)](../documents-text/pii-detection-and-scrubbing.md#openmed-privacy-filter-fine-tunes-multilingual-v2-nemotron-v2)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47870901) · [2](https://community.openai.com/t/openai-privacy-filter-for-detecting-and-masking-pii-in-text/1379537)
- **Popularity:** 2,824 GitHub stars · 1,837 Hugging Face likes · 150,689 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48886326) · [2](https://news.ycombinator.com/item?id=48586220) · [3](https://github.com/openai/privacy-filter/issues/29)

### OpenMed PII clinical models (SuperClinical, ClinicalE5, language-specific)

**neural-model** · by OpenMed · 33M to 568M (DeBERTa-v3-small, BiomedBERT, ClinicalE5, Longformer variants) params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, phone, browser · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** A large family of token classifiers for 54 PII types, tuned for clinical notes and de-identification, with separate German, Italian, French, Spanish and Portuguese models and ONNX-for-Android builds of the small ones.
- **Good at:** Many sizes and languages under Apache-2.0; small ones fit a phone.
- **Weak at:** Short context (384 tokens on the small model); lower reliability on occupation, time and sexuality labels; domain terms can confuse it; assistive tool, not a replacement for review.
- **Research note (no link, unverified):** Heavy download counts on the Hub suggest wide use as a drop-in de-identifier.
- **Links:** [Hugging Face](https://huggingface.co/OpenMed/OpenMed-PII-SuperClinical-Small-44M-v1) · [Home](https://huggingface.co/OpenMed)
- **Family** (as declared on Hugging Face): fine-tuned from [microsoft/deberta-v3-small](https://huggingface.co/microsoft/deberta-v3-small)
- **Popularity:** 11 Hugging Face likes · 101,014 recent downloads · licence on record: apache-2.0

### OpenMed privacy-filter fine-tunes (multilingual-v2, nemotron-v2)

**neural-model** · by OpenMed · 1.4B (OpenAI Privacy Filter architecture) params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-05 · active

- **What it does:** Full fine-tunes of openai/privacy-filter that expand the label set to 54 PII categories and add 16 languages (Arabic, Bengali, Chinese, Dutch, English, French, German, Hindi, Italian, Japanese, Korean, Portuguese, Spanish, Telugu, Turkish, Vietnamese). First-generation builds also exist as MLX 8-bit and as community GGUF.
- **Good at:** Finer-grained labels and multilingual coverage on the same cheap sparse architecture; Apache licence.
- **Weak at:** Uneven across languages, with Japanese, Korean and Chinese the stated bottlenecks; training data is largely synthetic; not a clinical PHI model; GGUF needs the separate privacy-filter.cpp runtime because llama.cpp, Ollama and LM Studio cannot load the architecture.
- **What people say:** Adoption shows in download counts (the nemotron and multilingual variants are among the most downloaded PII repos on the Hub). The cards themselves warn about CJK weakness and synthetic training data.
- **Links:** [Hugging Face](https://huggingface.co/OpenMed/privacy-filter-multilingual-v2)
- **Family** (as declared on Hugging Face): fine-tuned from [OpenAI Privacy Filter](../documents-text/named-entity-and-relation-extraction.md#openai-privacy-filter)
- **Discussion:** [1](https://huggingface.co/LocalAI-io/privacy-filter-GGUF)
- **Popularity:** 21 Hugging Face likes · 119,887 recent downloads · licence on record: apache-2.0

### PII-Tracer

**neural-model** · by Perplexity · 0.6B (Qwen3 backbone turned bidirectional) params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2026-07 · active

- **What it does:** A 0.6B bidirectional encoder with a 9-type BIOES tagging head and a Viterbi decoder, built as a local gate that decides whether text may leave the Mac. Comes with the PII-TRACE benchmark of synthetic multi-turn conversations in 13 languages and a GGUF build.
- **Good at:** Conversation-shaped text; consistently finding every mention of a recurring identifier; on-device use; an auxiliary head flags conversations with sensitive material.
- **Weak at:** 4,096-token window, with recall dropping on very long conversations unless you use overlapping windows; benchmark is synthetic and vendor-reported.
- **What people say:** Early community questions on the Hub are about serving (vLLM/SGLang) and custom-code loading rather than quality. Coverage by trade sites repeats Perplexity's own figures, which are not independently verified.
- **Links:** [Hugging Face](https://huggingface.co/perplexity-ai/PII-Tracer) · [Home](https://perplexity.ai/hub/blog/pii-trace-detecting-personal-data-before-it-leaves-the-device)
- **Discussion:** [1](https://huggingface.co/perplexity-ai/PII-Tracer/discussions/2) · [2](https://huggingface.co/perplexity-ai/PII-Tracer-GGUF)
- **Popularity:** 98 Hugging Face likes · 8,236 recent downloads · licence on record: mit

### Regex and checksum recognisers

**classical-method** · by community · needs about <1 MB of memory (estimate) · runs on cpu, mcu, browser, phone · licence: n/a (patterns and algorithms; check each library) · released n/a · active

- **What it does:** Deterministic detection of fixed-format identifiers: card numbers with Luhn, IBAN, email, phone, IP, national IDs with check digits, and API-key shapes.
- **Good at:** Exact, explainable, microsecond-fast; never hallucinates; the right first layer for structured IDs.
- **Weak at:** Cannot find names, free-text addresses or context-dependent identifiers; breaks on partial or obfuscated values.
- **What people say:** HN commenters on the OpenAI filter note a five-year-old could write the card-number script and that the model's examples were mostly regex-catchable; the practitioner consensus is regex first, model second.
- **Links:** [Home](https://microsoft.github.io/presidio/analyzer/developing_recognizers)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47870901)

### Roblox PII classifier v2

**neural-model** · by Roblox · 0.56B (XLM-RoBERTa-large) params · needs about 1.2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2026-08 · active

- **What it does:** Not a span tagger: it scores a chat message for asking for PII, giving PII, or steering users off-platform, using surrounding conversation, across 189 languages.
- **Good at:** Conversation-level moderation of PII sharing in games and chat.
- **Weak at:** 512-token fixed input, oldest turns dropped; target speaker must be labelled; no span output.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/Roblox/roblox-pii-classifier-v2)
- **Family** (as declared on Hugging Face): quantized from [FacebookAI/xlm-roberta-large](https://huggingface.co/FacebookAI/xlm-roberta-large)
- **Popularity:** 10 Hugging Face likes · 406 recent downloads · licence on record: apache-2.0

### screenpipe pii-redactor

**neural-model** · by screenpipe · XLM-R architecture, 278 MB INT8 ONNX params · needs about 0.4 GB of memory (estimate) · runs on cpu · licence: CC-BY-NC-4.0 (non-commercial; commercial licence by contact) · released 2026-05 · active

- **What it does:** A multilingual (en, fr, de, it, es, nl) redactor built for what an AI agent sees: accessibility-tree dumps, OCR'd screen text and computer-use traces; about 9 ms on CPU in the author's description. An image-redaction sibling exists.
- **Good at:** Screen and OCR text; fast CPU inference; over-redacts by design.
- **Weak at:** Non-commercial licence; Dutch weakest; password prompts can leak while the username is redacted; recall drops on big multi-entity blobs; synthetic training data.
- **Research note (no link, unverified):** Surfaced in an HN search on PII redaction tools.
- **Links:** [Hugging Face](https://huggingface.co/screenpipe/pii-redactor)
- **Popularity:** 2 Hugging Face likes · 64 recent downloads · licence on record: cc-by-nc-4.0

### Sentinel PII Redaction (Granite 4.0 Micro)

**neural-model** · by cernis-intelligence · 3.2B (LoRA on IBM Granite 4.0 Micro) params · needs about 2.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-10 · active

- **What it does:** A prompted generative tagger over 30 PII categories with quantised builds for llama.cpp, Ollama and LM Studio.
- **Good at:** Fits existing local-LLM tooling; includes medical-condition and credential labels.
- **Weak at:** Trained on only 1,500 examples for one epoch; output format depends on the prompt; model-id inconsistencies in the card.
- **Research note (no link, unverified):** Appeared in a search for local redaction models.
- **Links:** [Hugging Face](https://huggingface.co/cernis-intelligence/sentinel)
- **Family** (as declared on Hugging Face): fine-tuned from [Granite 4.0 H Micro](../general-purpose-local-llms/general-purpose-small-chat-and-reasoning-llms-1-14b.md#granite-40-h-micro)
- **Popularity:** 19 recent downloads · licence on record: apache-2.0

### tabularisai eu-pii-safeguard

**neural-model** · by tabularis.ai · ~558M (XLM-RoBERTa-large) params · needs about 1.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Gated; Hub tag Apache-2.0 but licence name 'commercial-evaluation' (30-day commercial trial, then paid licence; academic use free). Read LICENSE.md before use. · released 2025-08 · maintained

- **What it does:** XLM-RoBERTa-large token classifier for 42 PII types (names, IDs, IBANs, health insurance, IP/MAC, passwords) across 26 European-region languages, aimed at GDPR use.
- **Good at:** Broad European language coverage and a rich label set; large base model gives sturdy multilingual behaviour.
- **Weak at:** Licence terms conflict and commercial use needs a paid licence after a trial; 256-token input limit; metrics are self-reported with no stated evaluation set; language list includes non-EU languages despite the 'EU' name.
- **Research note (no link, unverified):** Hub shows about 5.9k downloads and 26 likes. The licence ambiguity is the main caution in the card itself.
- **Links:** [Hugging Face](https://huggingface.co/tabularisai/eu-pii-safeguard)
- **Family** (as declared on Hugging Face): fine-tuned from [FacebookAI/xlm-roberta-large](https://huggingface.co/FacebookAI/xlm-roberta-large)
- **Popularity:** 26 Hugging Face likes · 6,013 recent downloads · licence on record: apache-2.0

### LLM Guard Anonymize scanner

**library** · by Protect AI · n/a (Presidio-style detection plus model-based NER) params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released unknown · stale

- **What it does:** An LLM-input scanner suite whose Anonymize scanner replaces PII with placeholders and can restore it after the response; the GitHub repo is archived.
- **Good at:** Ready-made prompt/response guard pattern including de-anonymising replies.
- **Weak at:** Archived upstream; broader than PII; relies on Presidio-style detection and older NER models.
- **What people say:** Appears in vendor comparison posts as the broadest toolkit.
- **Links:** [Repo](https://github.com/protectai/llm-guard)
- **Discussion:** [1](https://dev.to/gunxueqiu6/open-source-vs-commercial-ai-privacy-tools-5-options-compared-4o7c)
- **Popularity:** 3,225 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/protectai/llm-guard/issues/104) · [2](https://github.com/protectai/llm-guard/issues/49) · [3](https://github.com/protectai/llm-guard/issues/36)

### Piiranha v1

**neural-model** · by iiiorg (Internet Integrity Initiative) · 0.28B (mDeBERTa-v3-base) params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: CC-BY-NC-ND-4.0 (non-commercial, no derivatives) · released 2024-09 · stale

- **What it does:** An mDeBERTa token classifier for personal-information detection in several languages, long one of the most downloaded PII models on the Hub; an ONNX build exists via onnx-community.
- **Good at:** Drop-in multilingual NER for personal use and research.
- **Weak at:** Non-commercial no-derivatives licence rules out most real use and fine-tuning; users report heavy false positives; 256/512 context confusion.
- **What people say:** Hub threads include 'Incredible amount of false positives' (even timestamps scored as PII), 'Jane Doe not detected', and a request for a commercial licence that got no commercial answer.
- **Links:** [Hugging Face](https://huggingface.co/iiiorg/piiranha-v1-detect-personal-information)
- **Family** (as declared on Hugging Face): fine-tuned from [microsoft/mdeberta-v3-base](https://huggingface.co/microsoft/mdeberta-v3-base)
- **Discussion:** [1](https://huggingface.co/iiiorg/piiranha-v1-detect-personal-information/discussions/10) · [2](https://huggingface.co/iiiorg/piiranha-v1-detect-personal-information/discussions/6)
- **Popularity:** 251 Hugging Face likes · 231,784 recent downloads · licence on record: cc-by-nc-nd-4.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Piiranha can be used to assist with redacting PII from texts.” [source](https://huggingface.co/iiiorg/piiranha-v1-detect-personal-information)

### scrubadub

**library** · by LeapBeyond · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released unknown · stale

- **What it does:** A Python library that removes PII with pluggable detectors (regex, spaCy, address parsers) and filth replacement; last pushed to GitHub in 2023.
- **Good at:** Simple API for scripted log and text cleanup.
- **Weak at:** No longer actively developed; no modern transformer detectors built in.
- **Research note (no link, unverified):** Search results gave no recent practitioner threads, which fits its stale status.
- **Links:** [Repo](https://github.com/LeapBeyond/scrubadub)
- **Popularity:** 433 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/LeapBeyond/scrubadub/pull/64) · [2](https://github.com/LeapBeyond/scrubadub/pull/31) · [3](https://github.com/LeapBeyond/scrubadub/issues/18) · [4](https://github.com/LeapBeyond/scrubadub/pull/143)

## Where to watch

- huggingface.co/OpenMed (PII & De-Identification collection)
- openai/privacy-filter and fastino-ai/GLiNER2 repos
- knowledgator and Wordcab on the Hub
- microsoft/presidio releases
- ai4privacy and nvidia Nemotron-PII datasets (training lineage)
- Hacker News threads on PII redaction proxies
