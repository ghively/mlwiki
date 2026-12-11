# Threat-intel extraction: security NER and ATT&CK mapping

*Family: [Security & ops](README.md) · 12 entries · maturity: moving-fast · researched 2026-12-02*

Reads threat reports and advisories to pull out entities (malware, actors, tools, vulnerabilities, indicators) and to map text to MITRE ATT&CK techniques or CWE and severity.

**Uses:** Tag entities in threat reports; Map report sentences to ATT&CK techniques; Predict severity or CWE for a new CVE description; Pull IOCs from text with rules; Semantic search over CTI corpora

## State of play

A family of small encoder models dominates: Cisco's SecureBERT 2.0 (ModernBERT, Apache-2.0, 150M) with NER, bi-encoder and cross-encoder variants has replaced the older SecureBERT 1.x, SecBERT and CTI-BERT for new work. ATT&CK mapping is still hard because of many labels and sparse data: MITRE's TRAM (SciBERT-based, Apache-2.0) is the reference platform but is stale and installation is a common complaint. CIRCL publishes small RoBERTa models for severity, CWE and attack technique from vulnerability descriptions. Regex and rule tools (ioc-finder, iocextract) still do indicator extraction better than any model. Licence traps include SecureBERT 1.x under OpenRAIL-M and SecureBERT+ under CC-BY-NC, and CTI-BERT shows no licence on the Hub.

## What's still missing

No maintained open ATT&CK mapper that covers the full technique set; TRAM covers about 50 techniques. NER label schemes are not standardised on STIX.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [CIRCL VLAI vulnerability models](#circl-vlai-vulnerability-models) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple | CC-BY-4.0 (severity, attack technique); MIT (CWE parent) | active |
| [ioc-finder and iocextract](#ioc-finder-and-iocextract) | library | 0.1 GB | ≤16 GB | cpu | LGPL-3.0 (ioc-finder); GPL-2.0 (iocextract) | maintained |
| [SecureBERT 2.0 base](#securebert-20-base) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, amd, apple, browser | Apache-2.0 | active |
| [SecureBERT 2.0 bi-encoder and cross-encoder](#securebert-20-bi-encoder-and-cross-encoder) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [SecureBERT 2.0 NER](#securebert-20-ner) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [SecureBERT-NER (CyberPeace Institute)](#securebert-ner-cyberpeace-institute) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | maintained |
| [TTPXHunter](#ttpxhunter) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | maintained |
| [CTI-BERT](#cti-bert) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple | no licence shown on the Hub card | stale |
| [rcATT](#rcatt) | classical-method | 1 GB | ≤16 GB | cpu | MIT | stale |
| [SecBERT and SecRoBERTa](#secbert-and-secroberta) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | stale |
| [SecureBERT (v1) and SecureBERT+](#securebert-v1-and-securebert) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple | BigScience OpenRAIL-M (v1); CC-BY-NC-4.0 (SecureBERT+, non-commercial) | superseded |
| [TRAM (Threat Report ATT&CK Mapper)](#tram-threat-report-attck-mapper) | tool-app | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |

## Entries

### CIRCL VLAI vulnerability models

**neural-model** · by CIRCL (Luxembourg) · 125M each params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: CC-BY-4.0 (severity, attack technique); MIT (CWE parent) · released 2025-02 · active

- **What it does:** RoBERTa classifiers that predict severity, parent CWE or ATT&CK technique from a vulnerability description, plus a bi-encoder for attack technique, from the same group that runs the Vulnerability-Lookup project.
- **Good at:** Severity model is genuinely used (about sixteen thousand downloads); open datasets behind them.
- **Weak at:** Text-only prediction; newer technique models have very few downloads.
- **Research note (no link, unverified):** The severity model is the heavily downloaded one, suggesting real pipeline use.
- **Links:** [Hugging Face](https://huggingface.co/CIRCL/vulnerability-severity-classification-roberta-base) · [Paper](https://arxiv.org/abs/2507.03607)
- **Family** (as declared on Hugging Face): fine-tuned from [RoBERTa (base, large)](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#roberta-base-large)
- **Popularity:** 16 Hugging Face likes · 15,467 recent downloads · licence on record: cc-by-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Abstract: VLAI is a transformer-based model that predicts software vulnerability severity levels directly from text descriptions.” [source](https://huggingface.co/CIRCL/vulnerability-severity-classification-roberta-base)

### ioc-finder and iocextract

**library** · by community (fhightower; pedramamini) · regex rules params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: LGPL-3.0 (ioc-finder); GPL-2.0 (iocextract) · released 2018-01 · maintained

- **What it does:** Rule-based extraction of indicators of compromise (IPs, domains, hashes, URLs, defanged forms) from text.
- **Good at:** Reliable and deterministic for indicators; handles defanging such as hxxp and \[.\].
- **Weak at:** Does not understand context or entity roles; no ATT&CK mapping.
- **Research note (no link, unverified):** The usual first step before any model.
- **Links:** [Repo](https://github.com/fhightower/ioc-finder)
- **Popularity:** 182 GitHub stars · licence on record: LGPL-3.0
- **Discussions that name it:** [1](https://github.com/fhightower/ioc-finder/issues/89) · [2](https://github.com/fhightower/ioc-finder/issues/267) · [3](https://github.com/fhightower/ioc-finder/pull/370)

### SecureBERT 2.0 base

**neural-model** · by Cisco AI · 150M params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, browser · licence: Apache-2.0 · released 2025-10 · active

- **What it does:** ModernBERT-base further pretrained on cybersecurity text and code; the encoder for the family's NER, retrieval and vulnerability tasks.
- **Good at:** Embeddings and fine-tuning on security text with long inputs; permissive licence.
- **Weak at:** English only; needs fine-tuning for most tasks; modest adoption so far.
- **Research note (no link, unverified):** A couple thousand downloads.
- **Links:** [Hugging Face](https://huggingface.co/cisco-ai/SecureBERT2.0-base) · [Paper](https://arxiv.org/abs/2510.00240)
- **Family** (as declared on Hugging Face): fine-tuned from [ModernBERT (base, large)](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#modernbert-base-large); others here built on it: [SecureBERT 2.0 NER](../security-ops/threat-intel-extraction-security-ner-and-att-ck-mapping.md#securebert-20-ner), [SecureBERT 2.0 bi-encoder and cross-encoder](../security-ops/threat-intel-extraction-security-ner-and-att-ck-mapping.md#securebert-20-bi-encoder-and-cross-encoder), [SecureBERT 2.0 code vulnerability detector](../security-ops/source-code-vulnerability-detection.md#securebert-20-code-vulnerability-detector)
- **Popularity:** 34 Hugging Face likes · 2,343 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “It extends the ModernBERT architecture with cybersecurity-focused pretraining to produce contextualized embeddings for both technical text and code.” “SecureBERT 2.0 Base is designed for deep contextual understanding of cybersecurity language and code.” [source](https://huggingface.co/cisco-ai/SecureBERT2.0-base)
- **When to use it, from the project's page** (picked by a model, not rewritten): “SecureBERT 2.0 supports tasks like masked language modeling, semantic search, named entity recognition, vulnerability detection, and code analysis.” [source](https://huggingface.co/cisco-ai/SecureBERT2.0-base)

### SecureBERT 2.0 bi-encoder and cross-encoder

**neural-model** · by Cisco AI · 150M each params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-10 · active

- **What it does:** Sentence-similarity models for retrieving and re-ranking security text such as CVEs, techniques or reports.
- **Good at:** The bi-encoder is the family's most downloaded model; good for semantic search over security corpora.
- **Weak at:** English only; not a general embedding model.
- **Research note (no link, unverified):** Over seventeen thousand downloads for the bi-encoder.
- **Links:** [Hugging Face](https://huggingface.co/cisco-ai/SecureBERT2.0-biencoder)
- **Family** (as declared on Hugging Face): fine-tuned from [SecureBERT 2.0 base](../security-ops/threat-intel-extraction-security-ner-and-att-ck-mapping.md#securebert-20-base)
- **Popularity:** 8 Hugging Face likes · 17,301 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “It independently encodes queries and documents into a shared vector space for semantic search, information retrieval, and cybersecurity knowledge retrieval.” [source](https://huggingface.co/cisco-ai/SecureBERT2.0-biencoder)

### SecureBERT 2.0 NER

**neural-model** · by Cisco AI · 150M params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-10 · active

- **What it does:** Token classifier that tags security entities in threat text.
- **Good at:** Out-of-the-box CTI entity tagging on CPU.
- **Weak at:** Entity label set follows the authors' scheme, not STIX exactly.
- **Research note (no link, unverified):** Hundreds of downloads; community re-uploads exist.
- **Links:** [Hugging Face](https://huggingface.co/cisco-ai/SecureBERT2.0-NER)
- **Family** (as declared on Hugging Face): fine-tuned from [SecureBERT 2.0 base](../security-ops/threat-intel-extraction-security-ner-and-att-ck-mapping.md#securebert-20-base)
- **Popularity:** 3 Hugging Face likes · 433 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “It extracts domain-specific entities such as Indicators, Malware, Organizations, Systems, and Vulnerabilities from unstructured data sources like threat reports, incident analyses, advisories, and blogs.” “Training focused on accurately classifying entity boundaries and types across five cybersecurity-specific categories: *Malware, Indicator, System, Organization,* and *Vulnerability*.” “The model was fine-tuned on a cybersecurity-specific NER corpus, containing annotated threat intelligence reports, advisories, and technical documentation.” [source](https://huggingface.co/cisco-ai/SecureBERT2.0-NER)

### SecureBERT-NER (CyberPeace Institute)

**neural-model** · by CyberPeace Institute · 124M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2023-06 · maintained

- **What it does:** SecureBERT fine-tuned for security entity recognition, used in the Institute's own cyber-incident work.
- **Good at:** MIT-licensed NER you can use commercially.
- **Weak at:** Based on SecureBERT 1.x; entity schema is the Institute's.
- **Research note (no link, unverified):** Tens of likes.
- **Links:** [Hugging Face](https://huggingface.co/CyberPeace-Institute/SecureBERT-NER)
- **Popularity:** 19 Hugging Face likes · 219 recent downloads · licence on record: mit

### TTPXHunter

**neural-model** · by community (nanda-rani) · 125M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2024-09 · maintained

- **What it does:** Classifier that spots tactics, techniques and procedures in narrative reports and filters by confidence before mapping to ATT&CK labels.
- **Good at:** Confidence-thresholded TTP extraction with a permissive licence.
- **Weak at:** Small label coverage; tiny adoption.
- **Research note (no link, unverified):** Dozens of downloads only.
- **Links:** [Hugging Face](https://huggingface.co/nanda-rani/TTPXHunter)
- **Popularity:** 4 Hugging Face likes · 48 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “The TTPXHunter model is designed to automate the extraction of actionable threat intelligence by identifying Tactics, Techniques, and Procedures (TTPs) from unstructured narrative threat reports.” “Using natural language processing (NLP) techniques, TTPXHunter processes text, identifying adversarial tactics and techniques in accordance with established frameworks like MITRE ATT&CK.” [source](https://huggingface.co/nanda-rani/TTPXHunter)

### CTI-BERT

**neural-model** · by IBM Research · BERT-base size with 50k vocabulary (about 110M) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: no licence shown on the Hub card · released 2025-01 (Hub upload; EMNLP 2023 industry paper) · stale

- **What it does:** BERT trained from scratch on about 1.2B tokens of security news, vulnerability text and papers with its own tokenizer, meant to be fine-tuned.
- **Good at:** Own vocabulary suits security text; basis for several downstream CTI models.
- **Weak at:** No licence stated; sequence length 256; older architecture.
- **Research note (no link, unverified):** A Hub discussion asks for a safetensors variant; downloads are in the hundreds.
- **Links:** [Hugging Face](https://huggingface.co/ibm-research/CTI-BERT)
- **Popularity:** 9 Hugging Face likes · 861 recent downloads
- **How it works, from the project's page** (picked by a model, not rewritten): “CTI-BERT is a pre-trained language model for the cybersecurity domain.” [source](https://huggingface.co/ibm-research/CTI-BERT)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “However, it is not designed to be used as the main model for general-domain text.” [source](https://huggingface.co/ibm-research/CTI-BERT)

### rcATT

**classical-method** · by community (vlegoy) · TF-IDF plus linear classifiers params · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2019-09 · stale

- **What it does:** Python app that predicts ATT&CK tactics and techniques from threat reports using TF-IDF features and classical classifiers.
- **Good at:** Light, no GPU, easy to retrain.
- **Weak at:** Limited by TF-IDF; last push 2023.
- **Links:** [Repo](https://github.com/vlegoy/rcATT)
- **Popularity:** 128 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “A python tool to predict Att&ck tactics and techniques from cyber threat reports.” [source](https://github.com/vlegoy/rcATT)
- **Discussions that name it:** [1](https://github.com/vlegoy/rcATT/issues/6) · [2](https://github.com/vlegoy/rcATT/issues/2)

### SecBERT and SecRoBERTa

**neural-model** · by community (jackaduma) · 84M (SecBERT) params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2022-03 · stale

- **What it does:** BERT and RoBERTa models pretrained on security text; fill-mask models that others fine-tune for NER or classification.
- **Good at:** Very widely used as a starting point; over ninety thousand downloads for SecBERT.
- **Weak at:** Old; no maintainer activity; superseded by SecureBERT 2.0.
- **Research note (no link, unverified):** Hub discussions are DOI requests and safetensors conversions.
- **Links:** [Hugging Face](https://huggingface.co/jackaduma/SecBERT)
- **Popularity:** 66 Hugging Face likes · 96,591 recent downloads · licence on record: apache-2.0

### SecureBERT (v1) and SecureBERT+

**neural-model** · by community (Ehsan Aghaei) · 125M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: BigScience OpenRAIL-M (v1); CC-BY-NC-4.0 (SecureBERT+, non-commercial) · released 2022-10 · superseded

- **What it does:** RoBERTa models for security text; the v1 card now points to SecureBERT 2.0 as the new version.
- **Good at:** Still downloaded widely as a baseline.
- **Weak at:** Licence traps: OpenRAIL-M carries behavioural restrictions and SecureBERT+ is non-commercial.
- **Research note (no link, unverified):** Over sixteen thousand downloads for v1, kept alive by older tutorials.
- **Links:** [Hugging Face](https://huggingface.co/ehsanaghaei/SecureBERT)
- **Family** (as declared on Hugging Face): fine-tuned from [RoBERTa (base, large)](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#roberta-base-large); superseded by [SecureBERT 2.0 base](../security-ops/threat-intel-extraction-security-ner-and-att-ck-mapping.md#securebert-20-base)
- **Popularity:** 71 Hugging Face likes · 15,451 recent downloads · licence on record: bigscience-openrail-m

### TRAM (Threat Report ATT&CK Mapper)

**tool-app** · by MITRE Center for Threat-Informed Defense · SciBERT fine-tune params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2020-09 · stale

- **What it does:** Web platform that maps sentences in threat reports to up to 50 common ATT&CK techniques and lets you annotate and retrain.
- **Good at:** Complete workflow with a UI for analysts to review and correct predictions.
- **Weak at:** Only about 50 techniques; install instructions are rough; last push May 2025.
- **What people say:** The issue tracker is full of install and queue-stuck problems and a user said the installation instructions need a significant overhaul.
- **Links:** [Repo](https://github.com/center-for-threat-informed-defense/tram)
- **Discussion:** [1](https://github.com/center-for-threat-informed-defense/tram/issues/169)
- **Popularity:** 593 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/center-for-threat-informed-defense/tram/issues/157) · [2](https://github.com/center-for-threat-informed-defense/tram/pull/167)

## Where to watch

- cisco-ai on the Hub
- CIRCL and the Vulnerability-Lookup project
- center-for-threat-informed-defense
- r/threatintel and r/blueteamsec
