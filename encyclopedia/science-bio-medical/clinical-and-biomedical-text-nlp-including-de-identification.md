# Clinical and biomedical text NLP, including de-identification

*Family: [Science, bio & medical](README.md) · 18 entries · maturity: mature · researched 2026-12-02*

Tag medical entities (diseases, drugs, genes), remove personal identifiers from clinical notes, and encode biomedical text for search and classification, with models small enough to run locally.

**Uses:** de-identifying clinical notes before sharing or analysis; extracting diseases, chemicals and drugs from papers and records; negation and section detection in notes; biomedical entity linking to UMLS or SNOMED; domain embeddings for medical search

## State of play

Encoder models in the 66M to 435M range remain the practical choice for entity tagging and de-identification because they are accurate, fast on CPU and keep data local. The open BERT family (BiomedBERT, formerly PubMedBERT, Bio_ClinicalBERT, BioClinical-ModernBERT) is the base for most fine-tunes. OpenMed released a large Apache-2.0 set of NER and multilingual PII models, including an ONNX build for Android. Rule-based and classical tools (scispaCy, medspaCy, Presidio) are still in everyday use, and spaCy version pinning is a frequent pain. John Snow Labs' Spark NLP is open source, but its clinical de-identification models are in the paid Healthcare edition, which is not open weights. De-identification remains a risk area: no automated tool is guaranteed to catch every identifier.

## What's still missing

Clinical de-identification models that are open, small, validated on non-US and non-radiology notes, and trustworthy enough for production are still scarce; accuracy claims are mostly from the authors.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Baichuan-M2-32B (Q4_K_M)](#baichuan-m2-32b-q4_k_m) | neural-model | 22 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 (check card) | active |
| [Bio_ClinicalBERT](#bio_clinicalbert) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [BioClinical-ModernBERT (base and large)](#bioclinical-modernbert-base-and-large) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [BiomedBERT (PubMedBERT) base](#biomedbert-pubmedbert-base) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, browser | MIT | maintained |
| [d4data biomedical-ner-all](#d4data-biomedical-ner-all) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, browser | Apache-2.0 | maintained |
| [GLiNER-biomed](#gliner-biomed) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [II-Medical-32B-Preview (Q4_K_M)](#ii-medical-32b-preview-q4_k_m) | neural-model | 22 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 (check card) | maintained |
| [MedGemma 27B text-it (Q4_K_M)](#medgemma-27b-text-it-q4_k_m) | neural-model | 18 GB | 32 GB class | nvidia, apple, amd, cpu | Health AI Developer Foundations terms (Gemma-derived, gated) | active |
| [medspaCy](#medspacy) | library | 0.5 GB | ≤16 GB | cpu | MIT | maintained |
| [Microsoft Presidio](#microsoft-presidio) | library | 1 GB | ≤16 GB | cpu | MIT | active |
| [OpenMed NER models (Disease, Chemical, Pharma, Anatomy, Oncology, Genomic and more)](#openmed-ner-models-disease-chemical-pharma-anatomy-oncology-genomic-and-more) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [OpenMed PII and privacy-filter models](#openmed-pii-and-privacy-filter-models) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, phone, browser | Apache-2.0 | active |
| [SapBERT and PubMedBERT embeddings](#sapbert-and-pubmedbert-embeddings) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [scispaCy](#scispacy) | library | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [Spark NLP (open source library)](#spark-nlp-open-source-library) | library | 4 GB | ≤16 GB | cpu, nvidia | Apache-2.0 for the library; the clinical de-identification models are in the paid Healthcare edition | active |
| [Stanford deidentifier (base, v2, radiology and i2b2)](#stanford-deidentifier-base-v2-radiology-and-i2b2) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, browser | MIT | maintained |
| [BioGPT](#biogpt) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | MIT | superseded |
| [MedCAT](#medcat) | library | 2 GB | ≤16 GB | cpu | Apache-2.0 | stale |

## Entries

### Baichuan-M2-32B (Q4_K_M)

**neural-model** · by Baichuan · 32B params · needs about 22 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 (check card) · released 2025-08 · active

- **What it does:** Qwen2.5-32B-based medical reasoning LLM with patient-simulation RL training.
- **Good at:** Medical reasoning and consultation-style dialogue; Q4_K_M 19.9 GB (bartowski).
- **Weak at:** Large for 24 GB GPUs with long context; weaker outside medicine.
- **What people say:** One thread reports irrelevant output after deployment, which the authors attribute to a wrong chat-template concatenation. Users ask which prompt format and sampling parameters to use.
- **Links:** [Hugging Face](https://huggingface.co/baichuan-inc/Baichuan-M2-32B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-32B](https://huggingface.co/Qwen/Qwen2.5-32B)
- **Discussion:** [1](https://huggingface.co/baichuan-inc/Baichuan-M2-32B/discussions/1) · [2](https://huggingface.co/baichuan-inc/Baichuan-M2-32B/discussions/2)
- **Popularity:** 128 Hugging Face likes · 3,864 recent downloads · licence on record: apache-2.0

### Bio_ClinicalBERT

**neural-model** · by Alsentzer et al. (MIT / Harvard) · 110M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2019 · maintained

- **What it does:** BioBERT further trained on MIMIC-III clinical notes, the long-time default for clinical-note tasks.
- **Good at:** Clinical style text; simple to fine-tune; heavily used as a baseline.
- **Weak at:** Dated; short context; trained on one US ICU dataset.
- **Research note (no link, unverified):** Over 2 million Hub downloads, making it one of the most downloaded clinical models.
- **Links:** [Hugging Face](https://huggingface.co/emilyalsentzer/Bio_ClinicalBERT)
- **Popularity:** 443 Hugging Face likes · 2,551,502 recent downloads · licence on record: mit

### BioClinical-ModernBERT (base and large)

**neural-model** · by Sounack et al. · base about 150M; large also released params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2025-05 · active

- **What it does:** ModernBERT encoder continued-pretrained on biomedical and clinical text, with a long context window and fast inference; embedding and ONNX derivatives exist.
- **Good at:** Long inputs (thousands of tokens) for full notes; faster than older BERT variants.
- **Weak at:** Newer, fewer ready-made task heads; needs fine-tuning.
- **Research note (no link, unverified):** Community embedding and GGUF conversions have appeared on the Hub, a sign of uptake.
- **Links:** [Hugging Face](https://huggingface.co/thomas-sounack/BioClinical-ModernBERT-base)
- **Family** (as declared on Hugging Face): fine-tuned from [ModernBERT (base, large)](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#modernbert-base-large)
- **Popularity:** 37 Hugging Face likes · 7,420 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “BioClinical ModernBERT is a domain-adapted encoder that builds on ModernBERT base and large, incorporating long-context processing and substantial improvements in speed and performance for biomedical and clinical NLP.” [source](https://huggingface.co/thomas-sounack/BioClinical-ModernBERT-base)

### BiomedBERT (PubMedBERT) base

**neural-model** · by Microsoft Research · 110M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: MIT · released 2020 · maintained

- **What it does:** BERT trained from scratch on PubMed abstracts and full texts with a domain vocabulary; the standard base for biomedical NER, relation extraction and classification.
- **Good at:** Strong biomedical base with domain vocabulary; feeds Stanford's deidentifier and many OpenMed models.
- **Weak at:** 512-token window; no clinical-note pretraining; older architecture.
- **Research note (no link, unverified):** Millions of Hub downloads; most community models in this category list it as the backbone.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext)
- **Family** (as declared on Hugging Face): others here built on it: [NeuML pubmedbert-base-splade](../retrieval-embeddings/sparse-retrieval-encoders.md#neuml-pubmedbert-base-splade)
- **Popularity:** 337 Hugging Face likes · 3,310,344 recent downloads · licence on record: mit

### d4data biomedical-ner-all

**neural-model** · by d4data (community) · 66M (DistilBERT) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: Apache-2.0 · released 2022-06 · maintained

- **What it does:** One compact model that tags many biomedical entity types (diseases, drugs, signs, dosages, body parts and more) in case reports.
- **Good at:** One small model for broad coverage; ONNX export on the Hub for browser use.
- **Weak at:** Trained on one case-report corpus; entity naming quirks; no published evaluation table.
- **What people say:** Hub threads ask whether it is commercially usable (answer: open source, cite the authors) and ask for evaluation metrics.
- **Links:** [Hugging Face](https://huggingface.co/d4data/biomedical-ner-all)
- **Discussion:** [1](https://huggingface.co/d4data/biomedical-ner-all/discussions/6)
- **Popularity:** 198 Hugging Face likes · 95,155 recent downloads · licence on record: apache-2.0

### GLiNER-biomed

**neural-model** · by Ihor Stepanov (Knowledgator) and collaborators · small, base and large (up to a few hundred million) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-02 · maintained

- **What it does:** Zero-shot named-entity recognition: you give any entity label in plain text and it tags matching spans, tuned for biomedical text.
- **Good at:** No fine-tuning for new labels; bi-encoder variants for many labels.
- **Weak at:** Generally less accurate than a fine-tuned single-type model; handling of long text is limited.
- **What people say:** One thread asks whether bi-encoder variants are planned; a reply points to a collection that already includes bi-encoder models in small, base and large sizes.
- **Links:** [Hugging Face](https://huggingface.co/Ihor/gliner-biomed-large-v1.0)
- **Family** (as declared on Hugging Face): fine-tuned from [microsoft/deberta-v3-large](https://huggingface.co/microsoft/deberta-v3-large)
- **Discussion:** [1](https://huggingface.co/Ihor/gliner-biomed-large-v1.0/discussions/3)
- **Popularity:** 19 Hugging Face likes · 3,391 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “GLiNER is a Named Entity Recognition (NER) model capable of identifying any entity type using a bidirectional transformer encoders (BERT-like).” “GLiNER-biomed, developed in collaboration with DS4DH from the University of Geneva, introduces a specialized suite of efficient open biomedical NER models based on the GLiNER framework.” [source](https://huggingface.co/Ihor/gliner-biomed-large-v1.0)

### II-Medical-32B-Preview (Q4_K_M)

**neural-model** · by Intelligent Internet · 32B params · needs about 22 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 (check card) · released 2025-06 · maintained

- **What it does:** Qwen3-32B-based medical reasoning model with long chain of thought.
- **Good at:** Medical QA with explicit reasoning traces; Q4_K_M 19.8 GB (mradermacher).
- **Weak at:** Preview release; long thinking output inflates context memory.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/Intelligent-Internet/II-Medical-32B-Preview)
- **Popularity:** 53 Hugging Face likes · 520 recent downloads · licence on record: apache-2.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Please note that It’s not suitable for medical use.” [source](https://huggingface.co/Intelligent-Internet/II-Medical-32B-Preview)

### MedGemma 27B text-it (Q4_K_M)

**neural-model** · by Google · 27B params · needs about 18 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Health AI Developer Foundations terms (Gemma-derived, gated) · released 2025-07 · active

- **What it does:** Medical-tuned Gemma 3 text model for clinical question answering, summarisation and reasoning.
- **Good at:** Medical QA and clinical text reasoning; Q4_K_M GGUF is 16.5 GB (unsloth), Q5_K_M 19.3 GB.
- **Weak at:** Not a clinical device; gated licence; hallucination risk on dosing and diagnosis.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/google/medgemma-27b-text-it)
- **Family** (as declared on Hugging Face): fine-tuned from [google/gemma-3-27b-pt](https://huggingface.co/google/gemma-3-27b-pt)
- **Popularity:** 524 Hugging Face likes · 15,649 recent downloads · licence on record: other

### medspaCy

**library** · by medspaCy community (Utah and VA groups) · n/a (rules) params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released 2020-06 · maintained

- **What it does:** Clinical NLP toolkit on spaCy with rule-based components for negation and context (ConText), section detection, and target matching.
- **Good at:** Transparent rules for negation, family history and uncertainty in notes; no GPU.
- **Weak at:** Rule maintenance burden; needs spaCy compatibility attention.
- **What people say:** Users ask how to extract symptoms from a live transcript, noting that the rules need the terms defined in advance. Other questions cover pulling patient names from clinical reports, a ModuleNotFoundError when installing medspaCy on Colab, and a default pipeline that finds no entities in a simple sentence.
- **Links:** [Repo](https://github.com/medspacy/medspacy)
- **Discussion:** [1](https://stackoverflow.com/questions/79768147) · [2](https://stackoverflow.com/questions/74042169) · [3](https://stackoverflow.com/questions/74567295) · [4](https://stackoverflow.com/questions/79028498)
- **Popularity:** 690 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/medspacy/medspacy/issues/320) · [2](https://github.com/medspacy/medspacy/issues/261) · [3](https://github.com/medspacy/medspacy/issues/167) · [4](https://github.com/medspacy/medspacy/issues/136) · [5](https://github.com/medspacy/medspacy/issues/115)

### Microsoft Presidio

**library** · by Microsoft · n/a (rules plus spaCy or transformer recognisers) params · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2018-05 · active

- **What it does:** Framework for detecting and masking personal data in text and images using regex rules, checksums, context words and pluggable NER models (spaCy or Hugging Face).
- **Good at:** Mixes classical rules with ML; easy to add custom recognisers; runs locally with no network.
- **Weak at:** Out of the box tuned for general PII, not clinical notes; accuracy depends on the NER model you plug in.
- **Research note (no link, unverified):** Hub has many community Presidio-style token models.
- **Links:** [Repo](https://github.com/microsoft/presidio)
- **Popularity:** 12,168 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46231391) · [2](https://news.ycombinator.com/item?id=46623176)

### OpenMed NER models (Disease, Chemical, Pharma, Anatomy, Oncology, Genomic and more)

**neural-model** · by OpenMed · from about 66M (TinyMed) to 434M (SuperClinical) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-07 · active

- **What it does:** A large set of token-classification models, each tuned for one biomedical entity type, built on BiomedBERT, ELECTRA and similar backbones, in tiny to large sizes.
- **Good at:** One model per entity type keeps outputs clean; Apache-2.0; several size tiers so you can trade accuracy for speed; very high download counts on the Hub.
- **Weak at:** Many narrowly scoped models to pick between; multiple models needed for full coverage; no Hub discussion to learn from yet.
- **Research note (no link, unverified):** Several of these checkpoints each have hundreds of thousands of Hub downloads, but there are no discussion threads, so practitioner feedback is thin.
- **Links:** [Hugging Face](https://huggingface.co/OpenMed/OpenMed-NER-DiseaseDetect-SuperClinical-434M)
- **Popularity:** 12 Hugging Face likes · 349,228 recent downloads · licence on record: apache-2.0

### OpenMed PII and privacy-filter models

**neural-model** · by OpenMed · 44M to 1.4B (ClinicalE5 109M; BioClinicalBERT 110M; privacy-filter-multilingual 1.4B) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, browser · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** Clinical PII de-identification models in English, French, German, Italian and Spanish across several backbones, including ONNX int8 and fp16 builds for Android and a 1.4B multilingual privacy filter.
- **Good at:** Runs on a phone or in a browser (the int8 ONNX file is 181 MB); multilingual coverage; permissive licence.
- **Weak at:** New and little independently tested; a de-identifier is not guaranteed to catch every identifier.
- **Research note (no link, unverified):** Italian, French and German variants have tens of thousands of downloads each.
- **Links:** [Hugging Face](https://huggingface.co/OpenMed/OpenMed-PII-ClinicalE5-Base-109M-v1-onnx-android)
- **Family** (as declared on Hugging Face): quantized from [OpenMed/OpenMed-PII-ClinicalE5-Base-109M-v1](https://huggingface.co/OpenMed/OpenMed-PII-ClinicalE5-Base-109M-v1)
- **Popularity:** 18,531 recent downloads · licence on record: apache-2.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “It does not diagnose conditions or make clinical decisions.” [source](https://huggingface.co/OpenMed/OpenMed-PII-ClinicalE5-Base-109M-v1-onnx-android)

### SapBERT and PubMedBERT embeddings

**neural-model** · by Cambridge LTL (SapBERT); NeuML (pubmedbert-base-embeddings) · 109M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2022-03 · maintained

- **What it does:** SapBERT aligns biomedical entity names to UMLS concepts for entity linking; NeuML's PubMedBERT embeddings are a sentence-embedding model for medical search.
- **Good at:** Entity linking by nearest-neighbour; local medical semantic search.
- **Weak at:** SapBERT is a name-level linker, not a sentence encoder.
- **Research note (no link, unverified):** SapBERT passes a million Hub downloads, mostly via entity-linking pipelines.
- **Links:** [Hugging Face](https://huggingface.co/cambridgeltl/SapBERT-from-PubMedBERT-fulltext)
- **Popularity:** 81 Hugging Face likes · 1,382,260 recent downloads · licence on record: apache-2.0

### scispaCy

**library** · by Allen Institute for AI · models from small (about 50 MB) to large pipelines params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2018-09 · maintained

- **What it does:** spaCy pipelines and models for scientific and biomedical text: tagging, parsing, abbreviation detection, and entity linking to UMLS and other ontologies.
- **Good at:** Fast CPU pipelines; standard in academic text mining; entity linker to UMLS.
- **Weak at:** Locked to specific spaCy versions; its entity linker needs a large downloaded index.
- **What people say:** The most commented issues are pip install failures from the nmslib dependency (a C++ build needing pybind11) and spaCy version mismatches, a common theme across its tracker.
- **Links:** [Repo](https://github.com/allenai/scispacy)
- **Discussion:** [1](https://github.com/allenai/scispacy/issues/137)
- **Popularity:** 2,004 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The EntityLinker is a SpaCy component which performs linking to a knowledge base.” [source](https://github.com/allenai/scispacy)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=35904062)

### Spark NLP (open source library)

**library** · by John Snow Labs · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 for the library; the clinical de-identification models are in the paid Healthcare edition · released 2017-09 · active

- **What it does:** Distributed NLP library on Spark with open models; its clinical NER and de-identification pipelines sit in the commercial Healthcare edition.
- **Good at:** Scales over large note collections; many general pipelines open.
- **Weak at:** JVM and Spark overhead; the clinical models are not open.
- **Research note (no link, unverified):** The open/paid split is the point to know.
- **Links:** [Repo](https://github.com/JohnSnowLabs/spark-nlp)
- **Popularity:** 4,159 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=35191688) · [2](https://github.com/JohnSnowLabs/spark-nlp/issues/5676) · [3](https://github.com/JohnSnowLabs/spark-nlp/issues/232)

### Stanford deidentifier (base, v2, radiology and i2b2)

**neural-model** · by Stanford AIMI · about 110M (BiomedBERT base) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: MIT · released 2022-06 · maintained

- **What it does:** Transformer de-identifier fine-tuned from BiomedBERT on radiology reports and i2b2 notes to mask names, dates, IDs and other PHI.
- **Good at:** Very widely downloaded; MIT licence; ONNX export exists; works with the standard token-classification pipeline.
- **Weak at:** Trained on radiology-style and i2b2 text, so other note types or non-US formats may leak; first version dates from 2022.
- **What people say:** A Hub thread asks which datasets it was trained on; the answer pointed to a fine-tune of PubMedBERT (now BiomedBERT) as described in the paper. It sees over a million downloads per month on the Hub.
- **Links:** [Hugging Face](https://huggingface.co/StanfordAIMI/stanford-deidentifier-base)
- **Discussion:** [1](https://huggingface.co/StanfordAIMI/stanford-deidentifier-base/discussions/4)
- **Popularity:** 85 Hugging Face likes · 1,473,105 recent downloads · licence on record: mit
- **When to use it, from the project's page** (picked by a model, not rewritten): “Stanford de-identifier was trained on a variety of radiology and biomedical documents with the goal of automatising the de-identification process while reaching satisfactory accuracy for use in production.” [source](https://huggingface.co/StanfordAIMI/stanford-deidentifier-base)

### BioGPT

**neural-model** · by Microsoft Research · 347M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022-08 · superseded

- **What it does:** GPT-style language model pretrained on PubMed text for biomedical generation and relation extraction.
- **Good at:** Small enough for CPU; an early open biomedical generator.
- **Weak at:** Repo archived (2024-07); far behind modern small instruction models.
- **Research note (no link, unverified):** The GitHub repo is archived.
- **Links:** [Repo](https://github.com/microsoft/BioGPT)
- **Popularity:** 4,474 GitHub stars · licence on record: MIT

### MedCAT

**library** · by CogStack (King's College London) · n/a (small linking models) params · needs about 2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2019-03 · stale

- **What it does:** Medical Concept Annotation Tool: extracts entities from clinical notes and links them to UMLS or SNOMED using unsupervised training on local text.
- **Good at:** Trains on a hospital's own text; produces coded concepts.
- **Weak at:** The GitHub repository is archived (last push 2025-07); look for the maintained successor before starting new work.
- **Research note (no link, unverified):** The repo's archived status is the main fact to note.
- **Links:** [Repo](https://github.com/CogStack/MedCAT)
- **Popularity:** 531 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “MedCAT can be used to extract information from Electronic Health Records (EHRs) and link it to biomedical ontologies like SNOMED-CT and UMLS.” [source](https://github.com/CogStack/MedCAT)
- **Discussions that name it:** [1](https://github.com/CogStack/MedCAT/pull/173) · [2](https://github.com/CogStack/MedCAT/pull/419) · [3](https://github.com/CogStack/MedCAT/pull/522) · [4](https://github.com/CogStack/MedCAT/pull/373)

## Where to watch

- huggingface.co/OpenMed
- huggingface.co/StanfordAIMI
- github.com/allenai/scispacy
- github.com/medspacy
- r/LanguageTechnology
- r/healthIT
- Baichuan-M3 is 235B, out of the band
