# Child-safety grooming and personal-information detection (Roblox PII classifier, grooming-risk classifiers)

*Family: [Agents & safety](README.md) · 13 entries · maturity: early · researched 2026-12-10*

Classifiers that flag chat messages asking for or giving personal information, moving a child off-platform, or showing patterns of grooming, so a human moderator can review them.

**Uses:** Moderation triage in game, social and kids' chat; Blocking phone numbers, handles and addresses in text chat; Candidate generation for human review of child-safety risk; Voice chat safety scoring

## State of play

In 2025-26 trust-and-safety teams started releasing real production classifiers: Roblox open-sourced its multilingual PII classifier (October 2025) and a context-aware v2 (August 2026), its Sentinel library for rare-class detection, a Llama-based RobloxGuard and a voice-safety model; Sony Interactive published a grooming-risk classifier (September 2026). Roblox and Sony frame these as high-recall first stages to feed LLM and human review, not final judges. Beneath them sit general-purpose PII detectors (GLiNER-based PII models, Microsoft Presidio) and academic grooming detectors trained on the old PAN12 predator-identification corpus, which are small but dated. Perceptual hashing (Meta's PDQ) handles known images. Open problems: adversarial evasion (phonetic spelling, spacing, code words), low-resource languages, privacy and legal handling of the training data (none of it is released), and the high stakes of false positives, as one Hub thread complaining about RobloxGuard illustrates.

## What's still missing

There are no open, multilingual grooming classifiers with released training data or independent evaluation; Sony's English-only model and Roblox's PII models are the main open options, and labelled data for child safety cannot be shared openly, so the area depends on a few company releases.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [GLiNER PII models (urchade multi_pii-v1, knowledgator gliner-pii, nvidia/gliner-PII, fastino privacy filter)](#gliner-pii-models-urchade-multi_pii-v1-knowledgator-gliner-pii-nvidiagliner-pii-fastino-privacy-filter) | neural-model | 0.6 GB | ≤16 GB | nvidia, amd, apple, cpu, browser | Apache-2.0 for urchade, knowledgator and fastino; NVIDIA model listed as 'other' (check) | active |
| [hansen-grooming-distilbert and PAN12-style detectors](#hansen-grooming-distilbert-and-pan12-style-detectors) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [LFM2.5-Encoder-350M-PII-Detector](#lfm25-encoder-350m-pii-detector) | neural-model | 0.9 GB | ≤16 GB | cpu, nvidia, apple | LFM 1.0 (Liquid AI custom licence, open weights) | active |
| [Meta PDQ perceptual hashing (ThreatExchange)](#meta-pdq-perceptual-hashing-threatexchange) | classical-method | 50 MB | ≤16 GB | cpu, phone | Not a single SPDX (GitHub reports NOASSERTION); check repo | maintained |
| [Microsoft Presidio](#microsoft-presidio) | library | 0.5 GB | ≤16 GB | cpu | MIT | active |
| [PII-Tracer](#pii-tracer) | neural-model | 1.4 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [Roblox PII Classifier v2](#roblox-pii-classifier-v2) | neural-model | 1.5 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 | active |
| [Roblox Sentinel](#roblox-sentinel) | library | 0.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Roblox voice-safety-classifier v3](#roblox-voice-safety-classifier-v3) | neural-model | 1.2 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 | active |
| [RobloxGuard 1.0 (Llama-3.1-8B-Instruct)](#robloxguard-10-llama-31-8b-instruct) | neural-model | 5.5 GB | ≤16 GB | nvidia, amd, apple, cpu | OpenRAIL (per Hub metadata) plus Llama 3.1 terms; check | maintained |
| [Sony Interactive grooming-risk-classifier](#sony-interactive-grooming-risk-classifier) | neural-model | 1 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 | active |
| [TF-IDF plus linear classifiers and regex for contact-info detection](#tf-idf-plus-linear-classifiers-and-regex-for-contact-info-detection) | classical-method | ? | ? | cpu, mcu | n/a | active |
| [Roblox PII Classifier (v1)](#roblox-pii-classifier-v1) | neural-model | 1.5 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 | superseded |

## Entries

### GLiNER PII models (urchade multi_pii-v1, knowledgator gliner-pii, nvidia/gliner-PII, fastino privacy filter)

**neural-model** · by urchade; knowledgator; NVIDIA; Fastino · about 150M to 560M params · needs about 0.6 GB of memory (estimate) · runs on nvidia, amd, apple, cpu, browser · licence: Apache-2.0 for urchade, knowledgator and fastino; NVIDIA model listed as 'other' (check) · released 2024-04 · active

- **What it does:** Zero-shot named-entity models that tag personal-information spans (names, emails, phone numbers, IDs, addresses) for any label list you pass in; fast on CPU, with ONNX copies.
- **Good at:** Span-level detection and redaction; flexible labels; fastino's GLiNER2 privacy filter is the most downloaded.
- **Weak at:** Label-list sensitivity is a known weakness: NVIDIA's model changed detections when a duplicate or unrelated label was added; no conversation context, unlike Roblox's classifier.
- **What people say:** A Hub user reported that adding labels such as 'First name' or a lower-case duplicate 'email' made the email entity vanish from NVIDIA's gliner-PII output, and asked why the model was so brittle; no answer was posted.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/gliner-PII)
- **Discussion:** [1](https://huggingface.co/nvidia/gliner-PII/discussions/10)
- **Popularity:** 172 Hugging Face likes · 15,598 recent downloads · licence on record: other
- **When to use it, from the project's page** (picked by a model, not rewritten): “GLiNER-PII supports detection and redaction of sensitive information across regulated and enterprise scenarios.” [source](https://huggingface.co/nvidia/gliner-PII)

### hansen-grooming-distilbert and PAN12-style detectors

**neural-model** · by community (erikaecl and others) · 67M (DistilBERT) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-05 · active

- **What it does:** Small community classifiers fine-tuned on the PAN12 predator-identification corpus plus NPS Chat for binary safe vs grooming labelling.
- **Good at:** Tiny and easy to run; fine for experiments and baselines.
- **Weak at:** PAN12 is a 2012 dataset of predator-bait chats; models trained on it are unlikely to match current slang or platforms and have no stated evaluation for moderation use.
- **Research note (no link, unverified):** Low download counts; treat as research baselines.
- **Links:** [Hugging Face](https://huggingface.co/erikaecl/hansen-grooming-distilbert)
- **Family** (as declared on Hugging Face): fine-tuned from [DistilBERT and DistilRoBERTa](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#distilbert-and-distilroberta)
- **Popularity:** 1 Hugging Face likes · 23 recent downloads · licence on record: apache-2.0

### LFM2.5-Encoder-350M-PII-Detector

**neural-model** · by Liquid AI · 350M params · needs about 0.9 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: LFM 1.0 (Liquid AI custom licence, open weights) · released 2026-06 · active

- **What it does:** A token-classification fine-tune of LFM2.5-Encoder-350M that finds personal information across 40 PII types and 16 languages, for spotting and removing such data in text.
- **Good at:** Covering many PII types and several languages in one small encoder that runs on a CPU.
- **Weak at:** Labels are fixed by its training set, so unusual identifiers may be missed, and its custom licence has terms to read before commercial use.
- **What people say:** One thread reports that the author's PII benchmark results could not be reproduced, and asks what the 18-locale filter and the source datasets are. The authors reply that the card does not say enough to reproduce them and promise details.
- **Links:** [Hugging Face](https://huggingface.co/LiquidAI/LFM2.5-Encoder-350M-PII-Detector) · [Home](https://docs.liquid.ai/lfm/getting-started/welcome)
- **Family** (as declared on Hugging Face): fine-tuned from [LFM2.5-Encoder (230M, 350M)](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#lfm25-encoder-230m-350m)
- **Discussion:** [1](https://huggingface.co/LiquidAI/LFM2.5-Encoder-350M-PII-Detector/discussions/2)
- **Popularity:** 48 Hugging Face likes · 4,050 recent downloads · licence on record: other

### Meta PDQ perceptual hashing (ThreatExchange)

**classical-method** · by Meta · needs about 50 MB of memory (estimate) · runs on cpu, phone · licence: Not a single SPDX (GitHub reports NOASSERTION); check repo · released 2019 · maintained

- **What it does:** Open-source 256-bit perceptual image hash with a matching ecosystem used by trust-and-safety teams to match known harmful images without ML inference.
- **Good at:** Very cheap and well established for known content.
- **Weak at:** Only finds near-duplicates of known images; hash lists are not public and need partner access.
- **What people say:** Maintainers have added VPDQ, the video extension of PDQ, with brute-force and FAISS-indexed matching to the Python ThreatExchange client, returning match percentages and matched features.
- **Links:** [Repo](https://github.com/facebook/ThreatExchange)
- **Discussion:** [1](https://github.com/meta/ThreatExchange/pull/1074) · [2](https://github.com/meta/ThreatExchange/pull/1070)
- **Popularity:** 1,418 GitHub stars
- **Discussions that name it:** [1](https://github.com/meta/ThreatExchange/pull/944)

### Microsoft Presidio

**library** · by Microsoft (now data-privacy-stack) · n/a (rules plus spaCy or transformers NER) params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released 2018-05 · active

- **What it does:** Framework for detecting, redacting and anonymising PII in text, images and structured data with regex recognisers, checksum validators and pluggable NER models.
- **Good at:** Deterministic recognisers for structured IDs (cards, IBAN); extensible; can host GLiNER models.
- **Weak at:** Rules miss conversational evasion; language coverage varies.
- **What people say:** Users describe Presidio as heavy but well regarded, and one notes that a lite version exists. Maintainers say it is easy to extend and works at scale, and some builders layer PII masking for LLM APIs on top of it with spaCy NER.
- **Links:** [Repo](https://github.com/data-privacy-stack/presidio)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46231391) · [2](https://news.ycombinator.com/item?id=20818201) · [3](https://news.ycombinator.com/item?id=46692601) · [4](https://news.ycombinator.com/item?id=26599662)
- **Popularity:** 12,168 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46623176)

### PII-Tracer

**neural-model** · by Perplexity AI · 0.6B params · needs about 1.4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2026-07 · active

- **What it does:** A bidirectional Qwen3-based encoder that marks personal-information spans in conversational text across nine categories, such as person names, emails, phone numbers, addresses and secrets, and masks them. It also has a conversation-level sensitivity output.
- **Good at:** Masking personal data in chat transcripts with token-level spans, and a single model that does both span detection and a document-level sensitivity score.
- **Weak at:** Only the nine listed categories are covered, and it is a detector that can miss or over-flag spans, so it does not guarantee that no personal data remains.
- **What people say:** One thread asks whether it can be served with vLLM or SGLang in production, and the authors say further versions will follow.
- **Links:** [Hugging Face](https://huggingface.co/perplexity-ai/PII-Tracer) · [Paper](https://arxiv.org/abs/2609.22200)
- **Discussion:** [1](https://huggingface.co/perplexity-ai/PII-Tracer/discussions/2)
- **Popularity:** 98 Hugging Face likes · 8,236 recent downloads · licence on record: mit

### Roblox PII Classifier v2

**neural-model** · by Roblox · 560M (XLM-RoBERTa-Large) params · needs about 1.5 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 · released 2026-08 · active

- **What it does:** A context-aware multilabel classifier that reads a target chat message with its surrounding multi-user conversation and scores asking for PII, giving PII and directing users off-platform; covers 189 languages.
- **Good at:** Handles obfuscated or collaborative PII exchange better than NER; per-label thresholds supplied; Apache-2.0.
- **Weak at:** Fixed 512-token window with left truncation; needs the exact chat-format prefix; scores are uncalibrated and thresholds must be tuned.
- **Research note (no link, unverified):** The card says the v1-to-v2 jump was large on Roblox's own evaluation sets, but these figures are self-reported; the Hub shows only a handful of discussions, mostly about licence and ONNX export.
- **Links:** [Hugging Face](https://huggingface.co/Roblox/roblox-pii-classifier-v2) · [Home](https://corp.roblox.com/newsroom/2025/11/open-sourcing-roblox-pii-classifier-ai-pii-detection-chat)
- **Family** (as declared on Hugging Face): quantized from [FacebookAI/xlm-roberta-large](https://huggingface.co/FacebookAI/xlm-roberta-large)
- **Popularity:** 10 Hugging Face likes · 406 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Built on the XLM-RoBERTa-Large architecture, v2 is designed to identify attempts to share or solicit personal information across complex, multi-user conversations.” [source](https://huggingface.co/Roblox/roblox-pii-classifier-v2)

### Roblox Sentinel

**library** · by Roblox · n/a (uses a sentence encoder) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-07 · active

- **What it does:** Python library for real-time detection of extremely rare text classes: it scores recent messages from a source against contrastive positive and negative examples using embedding similarity and aggregates the scores (for example by skewness) over many messages.
- **Good at:** Works with few positive examples; explainable matches; high recall by design; v2 adds one-call index building and simulation-based tuning.
- **Weak at:** Deliberately a candidate generator, not a decision maker; you need your own examples.
- **What people say:** Roblox says its production system runs with about 13,000 negative exemplars, which it cites as an advantage since few examples are needed. Commenters doubt it would catch grooming that moves to other platforms such as Discord, and one asked for a Rust rewrite.
- **Links:** [Repo](https://github.com/Roblox/Sentinel)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44823500) · [2](https://github.com/Roblox/Sentinel/issues/20) · [3](https://github.com/Roblox/Sentinel/issues/6) · [4](https://github.com/Roblox/Sentinel/pull/7)
- **Popularity:** 121 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Roblox Sentinel, part of the Roblox Safety Toolkit, is a Python library designed specifically for realtime detection of extremely rare classes of text by using contrastive learning principles.” “Rather than treating each message in isolation, Sentinel analyzes patterns across messages to identify concerning behavior.” [source](https://github.com/Roblox/Sentinel)

### Roblox voice-safety-classifier v3

**neural-model** · by Roblox · 320M audio transformer params · needs about 1.2 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 · released 2026-05 · active

- **What it does:** Scores 16 kHz mono speech segments (up to 15 s) for eight abuse types, including asking for PII, harassment, sexual and dating content, across 30 languages; distilled from a larger teacher.
- **Good at:** Voice safety without transcription; multi-head sigmoid scores.
- **Weak at:** Short windows; trained on Roblox voice chat only.
- **Research note (no link, unverified):** A Hub thread on earlier versions asked about model versions and performance; there is no deeper community discussion found.
- **Links:** [Hugging Face](https://huggingface.co/Roblox/voice-safety-classifier-v3)
- **Popularity:** 7 Hugging Face likes · 159 recent downloads · licence on record: apache-2.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The maximum supported audio duration is 30s.” [source](https://huggingface.co/Roblox/voice-safety-classifier-v3)

### RobloxGuard 1.0 (Llama-3.1-8B-Instruct)

**neural-model** · by Roblox · 8B (LoRA on Llama-3.1-8B-Instruct) params · needs about 5.5 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: OpenRAIL (per Hub metadata) plus Llama 3.1 terms; check · released 2025-07 · maintained

- **What it does:** A Llama-based safety classifier released by Roblox for chat moderation across policy categories.
- **Good at:** Run locally as a Q4 GGUF; open weights for a production safety guard.
- **Weak at:** A Hub discussion alleges it can be bypassed with Morse code or Unicode tricks and flags harmless messages such as greetings; another thread raises licensing and naming concerns.
- **What people say:** One user claims they were banned on Roblox after a benign message and calls the model low quality; a reply noted it is just a LoRA. This is a single unverified account, but it shows the false-positive worry.
- **Links:** [Hugging Face](https://huggingface.co/Roblox/Llama-3.1-8B-Instruct-RobloxGuard-1.0) · [Repo](https://github.com/Roblox/RobloxGuard-1.0)
- **Family** (as declared on Hugging Face): fine-tuned from [Llama 3.1 8B Instruct](../general-purpose-local-llms/general-purpose-small-chat-and-reasoning-llms-1-14b.md#llama-31-8b-instruct)
- **Discussion:** [1](https://huggingface.co/Roblox/Llama-3.1-8B-Instruct-RobloxGuard-1.0/discussions/2)
- **Popularity:** 68 GitHub stars · 21 Hugging Face likes · 82 recent downloads · licence on record: openrail
- **Discussions that name it:** [1](https://github.com/Roblox/RobloxGuard-1.0/issues/10)

### Sony Interactive grooming-risk-classifier

**neural-model** · by Sony Interactive Entertainment · 303M (EmbeddingGemma-300m with a classification head) params · needs about 1 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 · released 2026-09 · active

- **What it does:** A high-recall text classifier that scores a whole English conversation for grooming risk (0 to 1) to help moderators prioritise review; intended to be used with a policy-based LLM agent and human review, and the release contains only weights and docs.
- **Good at:** Small enough for CPU; 2048-token window; clear guidance on a classifier, LLM, human pipeline and on sanitising text before it reaches an LLM.
- **Weak at:** English only; no training code or data released; the card states it should not be a final decision maker.
- **Research note (no link, unverified):** Very new with few downloads.
- **Links:** [Hugging Face](https://huggingface.co/sonyinteractive/grooming-risk-classifier)
- **Family** (as declared on Hugging Face): fine-tuned from [embeddinggemma and Qwen3-VL-Embedding (Frigate semantic search)](../how-people-use-them-app-level-categories/nvr-camera-ai-descriptions.md#embeddinggemma-and-qwen3-vl-embedding-frigate-semantic-search)
- **Popularity:** 3 Hugging Face likes · 33 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The model pairs a sentence encoder with a lightweight classification head, producing a single grooming-risk score in \[0, 1\] for each conversation, where higher values indicate greater risk.” [source](https://huggingface.co/sonyinteractive/grooming-risk-classifier)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Very short, single-message inputs are out of distribution and should not be expected to score reliably.” “The underlying sentence encoder is multilingual, but this classifier's grooming-risk performance has not been validated in other languages.” [source](https://huggingface.co/sonyinteractive/grooming-risk-classifier)

### TF-IDF plus linear classifiers and regex for contact-info detection

**classical-method** · by community · memory need unknown · runs on cpu, mcu · licence: n/a · released n/a · active

- **What it does:** Classical baselines: regexes for phone numbers, emails and handles and TF-IDF with logistic regression or SVM for grooming-style conversations, used as a first filter before neural models.
- **Good at:** Cheap, interpretable and fast; the PAN12 competition entries used this family.
- **Weak at:** Easily evaded by spacing, homophones and symbols; poor on context.
- **Research note (no link, unverified):** Roblox's own v2 notes list phonetic spelling and implicit references as the cases that defeat simple matching.

### Roblox PII Classifier (v1)

**neural-model** · by Roblox · 560M (XLM-RoBERTa-Large) params · needs about 1.5 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 · released 2025-10 · superseded

- **What it does:** The original open Roblox classifier that flags asking for and giving personal information in text, trained on anonymised internal chat and AI-generated conversations.
- **Good at:** Multilingual, single-message input.
- **Weak at:** Context-free, so more false positives; superseded by v2.
- **Research note (no link, unverified):** A Hub discussion asked Roblox to change the licence to Apache-2.0; others requested ONNX export.
- **Links:** [Hugging Face](https://huggingface.co/Roblox/roblox-pii-classifier)
- **Family** (as declared on Hugging Face): quantized from [FacebookAI/xlm-roberta-large](https://huggingface.co/FacebookAI/xlm-roberta-large)
- **Popularity:** 31 Hugging Face likes · 102 recent downloads · licence on record: apache-2.0

## Where to watch

- huggingface.co/Roblox and github.com/Roblox (Sentinel, RobloxGuard)
- huggingface.co/sonyinteractive
- Tech Coalition and ROOST announcements
- knowledgator and fastino for GLiNER PII
- r/trustandsafety and Hub discussions on these models
