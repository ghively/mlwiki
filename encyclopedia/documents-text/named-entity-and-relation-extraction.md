# Named-entity and relation extraction

*Family: [Documents & text](README.md) · 28 entries · maturity: mature · researched 2026-12-02*

Finds and labels entities (people, organisations, places, products, genes, amounts) in text and optionally the relations between them, using trained taggers, zero-shot encoders or rule engines.

**Uses:** structuring contracts, news and clinical text; knowledge-graph construction for RAG; PII and sensitive-data tagging; search filters and metadata tagging; second stage after OCR to pull fields from text

## State of play

The classical stack (spaCy, Flair, Stanza, fine-tuned BERT taggers such as dslim/bert-base-NER) is stable and still heavily downloaded, and rule engines like spaCy's EntityRuler, gazetteer matchers and CRFs remain the cheapest answer when entity types are fixed. The big shift is zero-shot, label-on-demand extraction with small encoders: the GLiNER family (original GLiNER, Knowledgator's variants, then Fastino's GLiNER2 and 2.5, 74M to 340M parameters, CPU-first) lets you name entity types at run time and now also does relations, classification and structured records, with Rust and C++ ports. Domain suites (OpenMed's biomedical taggers) and PII models are derived from the same ideas. Relation extraction is thinner: REBEL and OpenNRE are old and mostly stale, ReLiK and GLiNER relation variants (Knowledgator relex, GLiREL, GLiNER2.5 joint IE) are the active options. Practitioners say GLiNER-style models are the fantastic non-LLM answer for entity extraction, but note messy packaging (several forks, eager network calls), 4K-token input limits and chunk-boundary misses, and licence traps such as non-commercial UniNER and WikiNEuRal weights.

## What's still missing

Relation extraction lacks a well-packaged, permissively licensed, multilingual open model with clear documentation; entity linking to a knowledge base is poorly covered by small open models; and chunk-boundary handling for long documents is still left to the user.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [dslim/bert-base-NER](#dslimbert-base-ner) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, browser | MIT | maintained |
| [Flair](#flair) | library | 1 GB | ≤16 GB | cpu, nvidia, apple | MIT (GitHub shows no SPDX id) | maintained |
| [GLiFormer Large v1](#gliformer-large-v1) | neural-model | 2.8 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [GLiNER (original v2.1 family)](#gliner-original-v21-family) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 (v2.1 models); the first gliner_base is CC-BY-NC | maintained |
| [GLiNER inference ports (gline-rs, GLiNER.cpp, ONNX)](#gliner-inference-ports-gline-rs-glinercpp-onnx) | library | 0.2 GB | ≤16 GB | cpu, browser | Apache-2.0 | active |
| [GLiNER medium news v2.1](#gliner-medium-news-v21) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [GLiNER-Guard Omni](#gliner-guard-omni) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [GLiNER2 (first generation)](#gliner2-first-generation) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [GLiNER2-PII (Fastino privacy filter)](#gliner2-pii-fastino-privacy-filter) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [GLiNER2.5 (small, base, multi)](#gliner25-small-base-multi) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [GLiREL](#glirel) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | none stated | maintained |
| [Knowledgator GLiNER variants (multitask, bi-encoder, X, relex)](#knowledgator-gliner-variants-multitask-bi-encoder-x-relex) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [LFM2.5-Encoder-350M-PII-Detector](#lfm25-encoder-350m-pii-detector) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | LFM 1.0 licence | active |
| [NuNER Zero and NuNER v2](#nuner-zero-and-nuner-v2) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [NVIDIA GLiNER-PII](#nvidia-gliner-pii) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia | NVIDIA Open Model License (commercial use allowed) | maintained |
| [OpenAI Privacy Filter](#openai-privacy-filter) | neural-model | 3.4 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | active |
| [OpenMed NER suite](#openmed-ner-suite) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [PII-Tracer](#pii-tracer) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu | MIT | active |
| [Regex, gazetteers and CRF taggers (FlashText, pyahocorasick, sklearn-crfsuite)](#regex-gazetteers-and-crf-taggers-flashtext-pyahocorasick-sklearn-crfsuite) | classical-method | 0.1 GB | ≤16 GB | cpu, browser, mcu | MIT (FlashText); BSD-3-Clause (pyahocorasick) | maintained |
| [ReLiK](#relik) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 (relation extraction models) | maintained |
| [spaCy](#spacy) | library | 0.1 GB | ≤16 GB | cpu, nvidia, apple | MIT (library); trained pipeline licences vary by language | active |
| [SpanMarker](#spanmarker) | library | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 (code); models range from Apache-2.0 to CC-BY-NC-SA | maintained |
| [Stanza](#stanza) | library | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 per project (GitHub shows no SPDX id) | active |
| [xlm-roberta-large-ner-hrl and WikiNEuRal](#xlm-roberta-large-ner-hrl-and-wikineural) | neural-model | 1.2 GB | ≤16 GB | cpu, nvidia | AFL-3.0 (Davlan); CC-BY-NC-SA-4.0 (WikiNEuRal, non-commercial) | maintained |
| [OpenNRE](#opennre) | library | 1 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [Piiranha-v1](#piiranha-v1) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia | CC-BY-NC-ND-4.0 (non-commercial, no derivatives) | stale |
| [REBEL](#rebel) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | CC-BY-NC-SA-4.0 (non-commercial) | stale |
| [UniversalNER (UniNER-7B)](#universalner-uniner-7b) | neural-model | 4.5 GB | ≤16 GB | nvidia, apple, cpu | CC-BY-NC-4.0 (non-commercial) | superseded |

## Entries

### dslim/bert-base-NER

**neural-model** · by David S. Lim · 108M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: MIT · released 2022-03 · maintained

- **What it does:** Fine-tuned BERT-base NER model for person, location, organisation and miscellaneous tags trained on CoNLL-2003.
- **Good at:** The default quick English NER in many tutorials, over a million monthly downloads, ONNX builds.
- **Weak at:** Only four entity types; English; short on domain text.
- **What people say:** Commenters mention it as a small option for named entity extraction, noting it has only about 108 million parameters. One person asks whether it is worth testing and what it would be most useful for, but the comments give no real hands-on results or comparisons.
- **Links:** [Hugging Face](https://huggingface.co/dslim/bert-base-NER)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44443934) · [2](https://news.ycombinator.com/item?id=44965167)
- **Popularity:** 743 Hugging Face likes · 1,029,895 recent downloads · licence on record: mit

### Flair

**library** · by Humboldt University Berlin (Flair NLP) · about 0.1B to 0.5B per tagger params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT (GitHub shows no SPDX id) · released 2018 · maintained

- **What it does:** PyTorch NLP framework with stacked embedding taggers; the flair/ner-english and ner-german-large models are some of the most downloaded NER checkpoints.
- **Good at:** Strong supervised NER for English, German and others with simple training.
- **Weak at:** Slower than spaCy on CPU; fixed labels.
- **What people say:** A pull request added k-Means, BIRCH and Expectation Maximization clustering to this NLP framework.
- **Links:** [Hugging Face](https://huggingface.co/flair/ner-english) · [Repo](https://github.com/flairNLP/flair)
- **Discussion:** [1](https://github.com/flairNLP/flair/pull/2573)
- **Popularity:** 14,400 GitHub stars · 36 Hugging Face likes · 187,300 recent downloads

### GLiFormer Large v1

**neural-model** · by Knowledgator · 575.6M params · needs about 2.8 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-09 · active

- **What it does:** One encoder with task heads for named entity recognition, text classification, relation extraction and structured record extraction. Entity types, labels and extraction schemas are supplied at inference time.
- **Good at:** Several extraction tasks from one checkpoint, with a layout-aware design that also accepts document-layout inputs.
- **Weak at:** The model card reports English results only, and quality on other languages and on document-layout inputs is not established there. The footprint assumes full-precision weights.
- **What people say:** One thread reports that the documented predict_relations call did not work because the open_relex head was missing from the checkpoint; the maintainers replied that the joint_relex head was meant for that method. Another user asks which license applies, and the maintainers say it is Apache 2.0.
- **Links:** [Hugging Face](https://huggingface.co/knowledgator/gliformer-large-v1) · [Home](https://pypi.org/project/gliformer/)
- **Discussion:** [1](https://huggingface.co/knowledgator/gliformer-large-v1/discussions/3) · [2](https://huggingface.co/knowledgator/gliformer-large-v1/discussions/1)

### GLiNER (original v2.1 family)

**neural-model** · by Urchade Zaratiana and community · about 166M (small) / 195M (medium) / about 460M (large) / 289M (multi) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 (v2.1 models); the first gliner_base is CC-BY-NC · released 2024-03 · maintained

- **What it does:** Bidirectional-encoder model that matches arbitrary entity-type prompts to text spans, letting small CPU models do zero-shot NER; library, models and many community fine-tunes (news, biomedical, PII).
- **Good at:** Run-time chosen labels, CPU speed, huge ecosystem including ONNX, Rust and C++ ports.
- **Weak at:** Labels must be phrased well; no relations in the base release; the base model carries a non-commercial licence.
- **What people say:** An HN commenter calls GLiNER (Python and Rust) fantastic non-LLM models for entity extraction and urges small models for small tasks; others note that both the urchade and Fastino repos are maintained.
- **Links:** [Hugging Face](https://huggingface.co/urchade/gliner_medium-v2.1) · [Repo](https://github.com/urchade/GLiNER)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46169876) · [2](https://news.ycombinator.com/item?id=47266736)
- **Popularity:** 4,328 GitHub stars · 54 Hugging Face likes · 36,137 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50264803) · [2](https://github.com/urchade/GLiNER/issues/54)

### GLiNER inference ports (gline-rs, GLiNER.cpp, ONNX)

**library** · by community (fbilhaut, Knowledgator and others) · needs about 0.2 GB of memory (estimate) · runs on cpu, browser · licence: Apache-2.0 · released 2025-01 · active

- **What it does:** Rust and C++ engines and ONNX exports that run GLiNER models without Python or PyTorch.
- **Good at:** Embedded and server-side deployment, high throughput, small binaries.
- **Weak at:** Model support lags the Python library; small communities.
- **What people say:** The gline-rs Show HN introduced it as an inference engine for GLiNER models in Rust.
- **Links:** [Repo](https://github.com/fbilhaut/gline-rs)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42629478)
- **Popularity:** 173 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/fbilhaut/gline-rs/issues/15) · [2](https://github.com/fbilhaut/gline-rs/issues/12) · [3](https://github.com/fbilhaut/gline-rs/issues/8) · [4](https://github.com/fbilhaut/gline-rs/issues/14) · [5](https://github.com/fbilhaut/gline-rs/issues/1)

### GLiNER medium news v2.1

**neural-model** · by Emergent Methods · 0.2B params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-04 · maintained

- **What it does:** GLiNER-medium fine-tuned on synthetic AskNews-NER data for long-context news entity extraction.
- **Good at:** News text and light production use.
- **Weak at:** Dataset biased toward western languages and countries, inherits Llama biases.
- **What people say:** Users ask for the fine-tuning code and data format, and a reply says the authors' own repo is not yet released and points to the GLiNER example fine-tune script.
- **Links:** [Hugging Face](https://huggingface.co/EmergentMethods/gliner_medium_news-v2.1)
- **Discussion:** [1](https://huggingface.co/EmergentMethods/gliner_medium_news-v2.1/discussions/2)
- **Popularity:** 85 Hugging Face likes · 16,479 recent downloads · licence on record: apache-2.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Although the goal of the dataset is to reduce bias, and improve diversity, it is still biased to western languages and countries.” [source](https://huggingface.co/EmergentMethods/gliner_medium_news-v2.1)

### GLiNER-Guard Omni

**neural-model** · by HiveTrace · 0.3B (gliner2-multi-v1 base) params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** One GLiNER2 encoder doing safety classification, 32-type PII extraction, 15 attack categories, harmful-content, intent and tone labels without an LLM.
- **Good at:** Cheap multi-task guardrail pass on an encoder.
- **Weak at:** English and Russian only; out-of-taxonomy labels unverified; no hosted inference.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/hivetrace/gliner-guard-omni)
- **Family** (as declared on Hugging Face): fine-tuned from [fastino/gliner2-multi-v1](https://huggingface.co/fastino/gliner2-multi-v1)
- **Popularity:** 25 Hugging Face likes · 6,765 recent downloads · licence on record: apache-2.0

### GLiNER2 (first generation)

**neural-model** · by Fastino · 205M (base, multi) / 340M (large) params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-07 · maintained

- **What it does:** Unified schema-based extractor for NER, text classification, structured extraction and relations with span checkpoints.
- **Good at:** Mature, widely downloaded span models.
- **Weak at:** Superseded by 2.5 for variable-length spans.
- **What people say:** The HN launch asked whether a PDF-to-text step is needed and compared it to the original urchade GLiNER repository.
- **Links:** [Hugging Face](https://huggingface.co/fastino/gliner2-large-v1) · [Repo](https://github.com/fastino-ai/GLiNER2)
- **Family** (as declared on Hugging Face): others here built on it: [Decision-model routers (GLiNER2.5-Decide, Kev, d1, Jeff)](../agents-safety/model-routers.md#decision-model-routers-gliner25-decide-kev-d1-jeff)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47266736)
- **Popularity:** 2,516 GitHub stars · 109 Hugging Face likes · 40,082 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/fastino-ai/GLiNER2/issues/17) · [2](https://news.ycombinator.com/item?id=49796048)

### GLiNER2-PII (Fastino privacy filter)

**neural-model** · by Fastino · about 0.2B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-05 · active

- **What it does:** GLiNER2 fine-tune for detecting and masking personally identifiable information across 42 entity types in seven languages. The entity labels are given in the schema at inference time.
- **Good at:** Covers many PII entity types and several European languages with one small encoder, and the label list can be changed without retraining.
- **Weak at:** The model card says it was trained on a synthetic corpus, so accuracy on real documents may differ. Stored weights are larger than the stated parameter count.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/fastino/gliner2-privacy-filter-PII-multi)
- **Popularity:** 123 Hugging Face likes · 113,498 recent downloads · licence on record: apache-2.0

### GLiNER2.5 (small, base, multi)

**neural-model** · by Fastino · 74M / 194M / 287M params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-08 · active

- **What it does:** Schema-driven encoder with a boundary architecture that extracts entities, relations, classifications and typed records, plus span attributes such as sentiment on a person, from the same model; multilingual variant on mDeBERTa.
- **Good at:** CPU-first, tiny, many tasks in one model, long documents through chunk helpers.
- **Weak at:** English-only except the multi model; spans split across chunks can be missed; must be loaded with AutoExtractor; joint IE can give infeasible results.
- **What people say:** HN readers like the CPU-first focus and asked for throughput numbers; one complained the packaging ignores Python engineering norms and connects to Hugging Face on every import.
- **Links:** [Hugging Face](https://huggingface.co/fastino/gliner2.5-base-v1) · [Repo](https://github.com/fastino-ai/GLiNER2) · [Paper](https://arxiv.org/pdf/2507.18546)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47266736)
- **Popularity:** 2,516 GitHub stars · 45 Hugging Face likes · 251,622 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50264803) · [2](https://github.com/fastino-ai/GLiNER2/issues/17) · [3](https://github.com/fastino-ai/GLiNER2/issues/42)

### GLiREL

**neural-model** · by community (jackboyla) · large (about 0.4B) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: none stated · released 2024-11 · maintained

- **What it does:** Zero-shot relation extraction in the GLiNER style: give relation types and entity pairs and it scores which relation holds.
- **Good at:** Open-vocabulary relations without an LLM.
- **Weak at:** No licence on the repository, pairs need entities from another model.
- **What people say:** The GitHub issues show people trying GLiREL mostly through its spaCy pipeline and running into practical snags: a tokenizer conversion error that also appears in the hosted demo, a missing config parameter when adding the pipe, and relations not being detected after swapping in a Romanian spaCy model. Users have also asked for multilingual training data and for help reproducing the paper's training setup.
- **Links:** [Hugging Face](https://huggingface.co/jackboyla/glirel-large-v0) · [Repo](https://github.com/jackboyla/GLiREL)
- **Discussion:** [1](https://github.com/jackboyla/GLiREL/issues/9) · [2](https://github.com/jackboyla/GLiREL/issues/24) · [3](https://github.com/jackboyla/GLiREL/issues/23) · [4](https://github.com/jackboyla/GLiREL/issues/15) · [5](https://github.com/jackboyla/GLiREL/issues/13)
- **Popularity:** 298 GitHub stars · 27 Hugging Face likes
- **How it works, from the project's page** (picked by a model, not rewritten): “GLiREL is a Relation Extraction model capable of classifying unseen relations given the entities within a text.” [source](https://huggingface.co/jackboyla/glirel-large-v0)

### Knowledgator GLiNER variants (multitask, bi-encoder, X, relex)

**neural-model** · by Knowledgator · about 50M to 470M params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-05 · active

- **What it does:** Family that extends GLiNER with multitask prompts (summarisation, QA, classification), bi-encoder variants for very many labels, multilingual X models, streaming PII and relation extraction (relex) with entities and relations in one pass.
- **Good at:** Relation extraction in a small encoder; many sizes down to edge; Apache licence; a C++ inference engine exists.
- **Weak at:** Fragmented naming and versions; relex models are young.
- **What people say:** The only feedback here is from GitHub issues on the GLiNER.cpp port, not on the models themselves. Users report trouble building it: one hit an onnxruntime build failure in the tokenizers dependency, and another got an undefined-reference linker error for the tokenizers library when running the inference example with their own ONNX GLiNER model.
- **Links:** [Hugging Face](https://huggingface.co/knowledgator/gliner-relex-large-v1.0) · [Repo](https://github.com/Knowledgator/GLiNER.cpp)
- **Discussion:** [1](https://github.com/Knowledgator/GLiNER.cpp/issues/3) · [2](https://github.com/Knowledgator/GLiNER.cpp/issues/4)
- **Popularity:** 58 GitHub stars · 13 Hugging Face likes · 3,107 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “GLiNER-relex is a unified model for zero-shot Named Entity Recognition (NER) and Relation Extraction (RE) that performs both tasks simultaneously in a single forward pass.” [source](https://huggingface.co/knowledgator/gliner-relex-large-v1.0)

### LFM2.5-Encoder-350M-PII-Detector

**neural-model** · by Liquid AI · 0.4B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: LFM 1.0 licence · released 2026-06 · active

- **What it does:** 40 PII types across 11 domains in 16 languages from a fine-tuned small encoder.
- **Good at:** Wide type taxonomy and multilingual coverage in a small model.
- **Weak at:** Needs custom decode helper code and trust_remote_code; exact-type labelling is weaker than detection alone; LFM licence terms.
- **What people say:** One thread reports that the author's PII benchmark results could not be reproduced, and asks what the 18-locale filter and the source datasets are. The authors reply that the card does not say enough to reproduce them and promise details.
- **Links:** [Hugging Face](https://huggingface.co/LiquidAI/LFM2.5-Encoder-350M-PII-Detector)
- **Family** (as declared on Hugging Face): fine-tuned from [LFM2.5-Encoder (230M, 350M)](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#lfm25-encoder-230m-350m)
- **Discussion:** [1](https://huggingface.co/LiquidAI/LFM2.5-Encoder-350M-PII-Detector/discussions/2)
- **Popularity:** 48 Hugging Face likes · 4,050 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “A full fine-tune of LFM2.5-Encoder-350M with a token-classification head, covering 40 PII types across 16 languages.” [source](https://huggingface.co/LiquidAI/LFM2.5-Encoder-350M-PII-Detector)
- **When to use it, from the project's page** (picked by a model, not rewritten): “A full fine-tune of LFM2.5-Encoder-350M with a token-classification head, covering 40 PII types across 16 languages.” [source](https://huggingface.co/LiquidAI/LFM2.5-Encoder-350M-PII-Detector)

### NuNER Zero and NuNER v2

**neural-model** · by NuMind · 449M (Zero) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024-04 · maintained

- **What it does:** Zero-shot NER encoders trained on LLM-annotated data, compatible with the GLiNER interface; token-classification NuNER v2 and BERT variants also exist.
- **Good at:** MIT licence, GLiNER-compatible, multilingual NuNER variant.
- **Weak at:** Older than GLiNER2.5; the largest of the small zero-shot options.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/numind/NuNER_Zero)
- **Popularity:** 118 Hugging Face likes · 14,043 recent downloads · licence on record: mit

### NVIDIA GLiNER-PII

**neural-model** · by NVIDIA · 570M (gliner_large-v2.1 base) params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: NVIDIA Open Model License (commercial use allowed) · released 2025-08 · maintained

- **What it does:** GLiNER fine-tune detecting 55+ PII and PHI types, trained on NVIDIA Nemotron-PII.
- **Good at:** Broad zero-shot-style PII label set, US and international formats.
- **Weak at:** English only; the card advises threshold tuning and human review for high-stakes use.
- **What people say:** Users ask which entity labels are supported, and a reply says the model takes labels at inference time, so there is no fixed list. Others ask for a fine-tuning script, which a reply points to in the GLiNER repo, and for an ONNX export, which the GLiNER conversion example covers.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/gliner-PII)
- **Discussion:** [1](https://huggingface.co/nvidia/gliner-PII/discussions/6) · [2](https://huggingface.co/nvidia/gliner-PII/discussions/9) · [3](https://huggingface.co/nvidia/gliner-PII/discussions/5) · [4](https://huggingface.co/nvidia/gliner-PII/discussions/4)
- **Popularity:** 172 Hugging Face likes · 15,598 recent downloads · licence on record: other

### OpenAI Privacy Filter

**neural-model** · by OpenAI · 1.5B total, 50M active params · needs about 3.4 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** Bidirectional token classifier that finds and labels personally identifiable information in text, then decodes spans with a constrained Viterbi step. Intended for on-premises data sanitisation and masking.
- **Good at:** Long inputs up to a 128,000-token window in one pass, runtime presets for the precision and recall trade-off, and fine-tuning on a custom label distribution.
- **Weak at:** Limited to its eight privacy label categories; other entity types need a different model. The model card describes it as trained for PII only.
- **What people say:** Commenters describe running it locally as a PII filter before sending requests to cloud LLM APIs. One is building an anonymising proxy that pairs it with regex detection.
- **Links:** [Hugging Face](https://huggingface.co/openai/privacy-filter) · [Home](https://huggingface.co/openai/privacy-filter)
- **Family** (as declared on Hugging Face): others here built on it: [OpenMed privacy-filter fine-tunes (multilingual-v2, nemotron-v2)](../documents-text/pii-detection-and-scrubbing.md#openmed-privacy-filter-fine-tunes-multilingual-v2-nemotron-v2)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47918832) · [2](https://news.ycombinator.com/item?id=47907836)
- **Popularity:** 1,837 Hugging Face likes · 150,689 recent downloads · licence on record: apache-2.0

### OpenMed NER suite

**neural-model** · by OpenMed · 65M to 568M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2025-07 · active

- **What it does:** Large set of biomedical taggers (disease, chemical, anatomy, DNA, species, oncology and more) in sizes from 65M TinyMed to 568M MultiMed.
- **Good at:** Free, small clinical and biomedical entity tagging with size choices.
- **Weak at:** Per-entity-type models, not a single general tagger; scarcely discussed.
- **Research note (no link, unverified):** Hundreds of thousands of downloads per model show wide pipeline use.
- **Links:** [Hugging Face](https://huggingface.co/OpenMed/OpenMed-NER-DiseaseDetect-TinyMed-65M)
- **Popularity:** 95,368 recent downloads · licence on record: apache-2.0

### PII-Tracer

**neural-model** · by Perplexity · 0.6B (pplx-embed-v1-0.6b backbone) params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2026-07 · active

- **What it does:** Bidirectional Qwen3 encoder that tags nine PII categories in conversational text with a constrained decoder and adds a conversation-level sensitivity score.
- **Good at:** Chat and prompt text, with a sensitivity head.
- **Weak at:** Needs transformers 5.2+ and trust_remote_code; 4,096-token limit; no MLX loader.
- **What people say:** One thread asks whether it can be served with vLLM or SGLang in production, and the authors say further versions will follow.
- **Links:** [Hugging Face](https://huggingface.co/perplexity-ai/PII-Tracer)
- **Discussion:** [1](https://huggingface.co/perplexity-ai/PII-Tracer/discussions/2)
- **Popularity:** 98 Hugging Face likes · 8,236 recent downloads · licence on record: mit

### Regex, gazetteers and CRF taggers (FlashText, pyahocorasick, sklearn-crfsuite)

**classical-method** · by community · needs about 0.1 GB of memory (estimate) · runs on cpu, browser, mcu · licence: MIT (FlashText); BSD-3-Clause (pyahocorasick) · released unknown · maintained

- **What it does:** Dictionary and automaton matching (Aho-Corasick, FlashText) and linear-chain CRF taggers (CRFsuite) that give deterministic, instant entity extraction when the label set and vocabulary are known.
- **Good at:** Millions of terms per second on a CPU, fully explainable, zero GPU.
- **Weak at:** No generalisation to unseen names; FlashText last pushed April 2025.
- **What people say:** Users report pyahocorasick installs failing on Windows with MSVC, and a large pickled automaton that could not be unpickled. Requests include a longest-match search method, support for bytes, and storing integer sequences.
- **Links:** [Repo](https://github.com/WojciechMula/pyahocorasick)
- **Discussion:** [1](https://github.com/WojciechMula/pyahocorasick/issues/50) · [2](https://github.com/WojciechMula/pyahocorasick/issues/51) · [3](https://github.com/WojciechMula/pyahocorasick/issues/21) · [4](https://github.com/WojciechMula/pyahocorasick/issues/11)
- **Popularity:** 1,139 GitHub stars · licence on record: BSD-3-Clause

### ReLiK

**neural-model** · by Sapienza NLP · small to large (up to about 0.5B) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 (relation extraction models) · released 2024-07 · maintained

- **What it does:** Retrieve-and-read framework for entity linking and relation extraction that runs on a single GPU or a laptop, with small and large relation-extraction checkpoints.
- **Good at:** Entity linking plus relations in one academic-budget model.
- **Weak at:** Last code push July 2025; very low download counts.
- **What people say:** The feedback comes mostly from GitHub issues, and it is mainly about problems. Users report crashes such as IndexError, ValueError on triple extraction, a README retriever example that fails, install and import errors on Windows and newer Python versions, and a Docker image error that doesn't occur in the demo. One user also says the provided relation-extraction model performs poorly on real-world text, extracting no triples from their crawled texts.
- **Links:** [Hugging Face](https://huggingface.co/relik-ie/relik-relation-extraction-large) · [Repo](https://github.com/SapienzaNLP/relik)
- **Discussion:** [1](https://github.com/SapienzaNLP/relik/issues/8) · [2](https://github.com/SapienzaNLP/relik/issues/7) · [3](https://github.com/SapienzaNLP/relik/issues/12) · [4](https://github.com/SapienzaNLP/relik/issues/15) · [5](https://github.com/SapienzaNLP/relik/issues/37) · [6](https://github.com/SapienzaNLP/relik/issues/21)
- **Popularity:** 521 GitHub stars · 5 Hugging Face likes · 87 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “A blazing fast and lightweight Information Extraction model for Entity Linking and Relation Extraction.” “ReLiK is a lightweight and fast model for Entity Linking and Relation Extraction.” [source](https://huggingface.co/relik-ie/relik-relation-extraction-large)

### spaCy

**library** · by Explosion · CNN pipelines about 10M to 500M; optional transformer models params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT (library); trained pipeline licences vary by language · released 2015 · active

- **What it does:** Industrial-strength NLP library with statistical NER, a rule-based EntityRuler and Matcher, optional transformer pipelines and easy training; version 3.8.20 shipped in November 2026.
- **Good at:** Fast, stable and reproducible, combines models with rules, huge ecosystem including gliner-spacy.
- **Weak at:** Fixed label sets in pretrained pipelines; accuracy below modern transformers or GLiNER on new types.
- **What people say:** HN posts about custom NER with spaCy and Label Studio show it as the default training route for small teams.
- **Links:** [Repo](https://github.com/explosion/spaCy)
- **Discussion:** [1](https://news.ycombinator.com/item?id=27038150)
- **Popularity:** 34,112 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9736154) · [2](https://news.ycombinator.com/item?id=9470772)

### SpanMarker

**library** · by Tom Aarsen · about 4M (tiny) to about 355M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 (code); models range from Apache-2.0 to CC-BY-NC-SA · released 2023 · maintained

- **What it does:** Framework and models for span-based NER with Hugging Face encoders, including FewNERD and OntoNotes checkpoints with fine-grained labels.
- **Good at:** Easy training and many fine-grained pretrained models.
- **Weak at:** Mostly superseded by zero-shot GLiNER; several checkpoints are share-alike.
- **What people say:** One recommendation for entity extraction names SpanMarker, and another suggests pairing it with entity-linking models to build knowledge-graph triples. Users have asked for ONNX export, which a draft pull request started, and an early fix addressed the last token being ignored in position IDs.
- **Links:** [Hugging Face](https://huggingface.co/tomaarsen/span-marker-roberta-large-ontonotes5) · [Repo](https://github.com/tomaarsen/SpanMarkerNER)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39030487) · [2](https://news.ycombinator.com/item?id=39030594) · [3](https://github.com/tomaarsen/SpanMarkerNER/issues/26) · [4](https://github.com/tomaarsen/SpanMarkerNER/pull/43) · [5](https://github.com/tomaarsen/SpanMarkerNER/pull/1)
- **Popularity:** 478 GitHub stars · 15 Hugging Face likes · 115 recent downloads · licence on record: apache-2.0

### Stanza

**library** · by Stanford NLP Group · tens of M per language params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 per project (GitHub shows no SPDX id) · released 2020 · active

- **What it does:** Neural NLP pipeline with NER, parsing and tokenisation for 70+ languages, with pretrained taggers for many domains.
- **Good at:** Broad language coverage with a consistent pipeline.
- **Weak at:** Heavier than spaCy for plain NER.
- **What people say:** A test suite across several languages found systematic morphological and UPOS tagging errors in Stanza. The reporter argues these could be fixed with deterministic post-processing.
- **Links:** [Repo](https://github.com/stanfordnlp/stanza)
- **Discussion:** [1](https://github.com/stanfordnlp/stanza/issues/1549)
- **Popularity:** 7,926 GitHub stars
- **Discussions that name it:** [1](https://github.com/stanfordnlp/stanza/issues/1654) · [2](https://github.com/stanfordnlp/stanza/issues/1523)

### xlm-roberta-large-ner-hrl and WikiNEuRal

**neural-model** · by Davlan; Babelscape · 559M (XLM-R large) params · needs about 1.2 GB of memory (estimate) · runs on cpu, nvidia · licence: AFL-3.0 (Davlan); CC-BY-NC-SA-4.0 (WikiNEuRal, non-commercial) · released 2022-03 · maintained

- **What it does:** Multilingual NER taggers for 10 high-resource languages (Davlan) and nine languages (WikiNEuRal).
- **Good at:** Multilingual supervised NER without prompts.
- **Weak at:** WikiNEuRal weights are non-commercial; large for CPU.
- **Research note (no link, unverified):** Heavily downloaded as defaults for multilingual pipelines.
- **Links:** [Hugging Face](https://huggingface.co/Davlan/xlm-roberta-large-ner-hrl)
- **Popularity:** 17 Hugging Face likes · 180,324 recent downloads · licence on record: afl-3.0

### OpenNRE

**library** · by Tsinghua NLP (THUNLP) · BERT-sized params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2019 · stale

- **What it does:** Open-source toolkit for neural relation extraction with sentence-level and bag-level models.
- **Good at:** Reference implementations and datasets for relation classification.
- **Weak at:** No code push since January 2024.
- **Research note (no link, unverified):** 4.4K GitHub stars from earlier years.
- **Links:** [Repo](https://github.com/thunlp/OpenNRE)
- **Popularity:** 4,464 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “OpenNRE is an open-source and extensible toolkit that provides a unified framework to implement relation extraction models.” [source](https://github.com/thunlp/OpenNRE)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=39030594) · [2](https://github.com/thunlp/OpenNRE/issues/307) · [3](https://github.com/thunlp/OpenNRE/issues/7)

### Piiranha-v1

**neural-model** · by Internet Integrity Initiative · 0.3B (mDeBERTa-v3-base) params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-NC-ND-4.0 (non-commercial, no derivatives) · released 2024-09 · stale

- **What it does:** Token classifier for 17 PII types across English, Spanish, French, German, Italian and Dutch.
- **Good at:** Popular, easy drop-in redaction model.
- **Weak at:** Licence blocks commercial use and derivatives; 256-token window; confuses first and last names.
- **Research note (no link, unverified):** Its 230k downloads show wide use.
- **Links:** [Hugging Face](https://huggingface.co/iiiorg/piiranha-v1-detect-personal-information)
- **Family** (as declared on Hugging Face): fine-tuned from [microsoft/mdeberta-v3-base](https://huggingface.co/microsoft/mdeberta-v3-base)
- **Popularity:** 251 Hugging Face likes · 231,784 recent downloads · licence on record: cc-by-nc-nd-4.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Piiranha can be used to assist with redacting PII from texts.” [source](https://huggingface.co/iiiorg/piiranha-v1-detect-personal-information)

### REBEL

**neural-model** · by Babelscape · 406M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-NC-SA-4.0 (non-commercial) · released 2021 · stale

- **What it does:** BART-large seq2seq model that outputs relation triples (subject, relation, object) from raw text.
- **Good at:** End-to-end triples without a separate NER step; long-time baseline for knowledge-graph building.
- **Weak at:** Non-commercial, last push November 2023, fixed Wikidata-style relation set.
- **Research note (no link, unverified):** Frequently cited baseline.
- **Links:** [Hugging Face](https://huggingface.co/Babelscape/rebel-large) · [Repo](https://github.com/Babelscape/rebel)
- **Popularity:** 580 GitHub stars · 241 Hugging Face likes · 5,227 recent downloads · licence on record: cc-by-nc-sa-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “In this paper, we show how Relation Extraction can be simplified by expressing triplets as a sequence of text and we present REBEL, a seq2seq model based on BART that performs end-to-end relation extraction for more than 200 different relation types.” [source](https://huggingface.co/Babelscape/rebel-large)
- **When to use it, from the project's page** (picked by a model, not rewritten): “In this paper, we show how Relation Extraction can be simplified by expressing triplets as a sequence of text and we present REBEL, a seq2seq model based on BART that performs end-to-end relation extraction for more than 200 different relation types.” [source](https://huggingface.co/Babelscape/rebel-large)

### UniversalNER (UniNER-7B)

**neural-model** · by Universal-NER (USC, Microsoft) · 7B params · needs about 4.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: CC-BY-NC-4.0 (non-commercial) · released 2023-08 · superseded

- **What it does:** LLaMA-based instruction-tuned model that extracts any entity type via prompts, distilled from ChatGPT annotations.
- **Good at:** Open-vocabulary NER without a custom encoder.
- **Weak at:** Non-commercial, 7B size and slow versus GLiNER-style encoders at similar accuracy.
- **Research note (no link, unverified):** GLiNER papers position the encoders as the lighter alternative.
- **Links:** [Hugging Face](https://huggingface.co/Universal-NER/UniNER-7B-all)
- **Popularity:** 94 Hugging Face likes · 2,660 recent downloads · licence on record: cc-by-nc-4.0

## Where to watch

- huggingface.co/fastino and github.com/fastino-ai/GLiNER2
- github.com/urchade/GLiNER
- huggingface.co/knowledgator
- huggingface.co/numind
- github.com/explosion/spaCy releases
- HN threads on GLiNER and PII models
