# Intent classification (voice assistants)

*Family: [Tiny, TinyML & on-device](README.md) · 19 entries · maturity: mature · researched 2026-12-02*

Maps a short spoken or typed command ('turn off the kitchen light') to an intent label and slot values so a voice assistant knows which skill or device action to run.

**Uses:** smart-home voice control (Home Assistant Assist); open voice assistant skill routing (OpenVoiceOS); customer-support and chatbot intent routing; command parsing on phones and Raspberry Pis; pre-filter before an LLM agent

## State of play

Two very different families coexist. Rule and template engines (Home Assistant's hassil with its community sentence collection, OVOS's Padacioso and Adapt, Rhasspy's lineage) are deterministic, instant, run on a Pi, and are what most voice setups actually use; their weakness is paraphrase. Small learned classifiers fill that gap: static-embedding classifiers (Model2Vec-based OVOS and Thalovant models in the tens of MB), few-shot SetFit, tiny fine-tuned BERTs, GLiClass zero-shot encoders, and, since late 2025, fine-tuned 270M function-calling models like Home-FunctionGemma. Practitioners say you can often get 'good enough' from sentence embeddings plus a logistic regression, and that a classifier needs a 'none of the above' class or threshold, because most Home Assistant failures are either a missed phrase or a confident wrong match. Classic open-source NLU stacks are fading (Snips NLU frozen, Rasa Open Source in maintenance mode, fastText archived) while a new 2026 genre of 'decision models' (see new categories) targets the same job. Benchmarks like CLINC150, Banking77 and MASSIVE are the usual public datasets but are far from real smart-home phrasing.

## What's still missing

No small open model reliably says 'I do not know that command'; every open intent classifier either lacks an out-of-scope class or needs hand-tuned thresholds, and smart-home paraphrase data across languages is scarce.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Duckling](#duckling) | library | 0.1 GB | ≤16 GB | cpu | BSD | maintained |
| [Fine-tuned small BERTs (CLINC150 / Banking77 / MASSIVE)](#fine-tuned-small-berts-clinc150--banking77--massive) | neural-model | 0.2 GB | ≤16 GB | cpu, phone, browser | mostly Apache-2.0 or MIT (per card) | maintained |
| [GLiClass v4 edge (and family)](#gliclass-v4-edge-and-family) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [GLiNER / GLiNER2 (small and tiny)](#gliner--gliner2-small-and-tiny) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | active |
| [Home Assistant Assist intents (hassil + home-assistant/intents)](#home-assistant-assist-intents-hassil--home-assistantintents) | classical-method | 50 MB | ≤16 GB | cpu, phone, mcu | Apache-2.0 (hassil parser); CC-BY-4.0 (community sentence and intent collection) | active |
| [Home-LLM (Home models and integration)](#home-llm-home-models-and-integration) | tool-app | 0.5 GB | ≤16 GB | cpu, nvidia, apple | see repository (models inherit their base licences, e.g. Gemma terms for Home-FunctionGemma) | active |
| [Model2Vec classifier](#model2vec-classifier) | library | 50 MB | ≤16 GB | cpu, phone, browser | MIT | active |
| [NeuML gliner-bert-tiny](#neuml-gliner-bert-tiny) | neural-model | 0.1 GB | ≤16 GB | cpu, browser | Apache-2.0 | maintained |
| [nlp.js](#nlpjs) | library | 50 MB | ≤16 GB | cpu, browser, phone | MIT | maintained |
| [OVOS m2v intents (ovos-m2v-pipeline)](#ovos-m2v-intents-ovos-m2v-pipeline) | neural-model | 50 MB | ≤16 GB | cpu, phone | MIT (some Apache-2.0) | active |
| [Padatious / Padacioso / Adapt (OVOS and Mycroft intent parsers)](#padatious--padacioso--adapt-ovos-and-mycroft-intent-parsers) | library | 20 MB | ≤16 GB | cpu, phone | Apache-2.0 | maintained |
| [Sentence embeddings + logistic regression (scikit-learn)](#sentence-embeddings--logistic-regression-scikit-learn) | classical-method | 0.2 GB | ≤16 GB | cpu, phone | BSD-3-Clause (scikit-learn) / Apache-2.0 (sentence-transformers) | active |
| [SetFit](#setfit) | library | 0.3 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [Speech-to-Phrase](#speech-to-phrase) | tool-app | 1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [thalovant-m2v-intents](#thalovant-m2v-intents) | neural-model | 0.1 GB | ≤16 GB | cpu, phone | Apache-2.0 | active |
| [fastText supervised classifier](#fasttext-supervised-classifier) | library | 50 MB | ≤16 GB | cpu, phone | MIT | stale |
| [Rasa Open Source (NLU)](#rasa-open-source-nlu) | library | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | stale |
| [Rhasspy (2.5 and 3)](#rhasspy-25-and-3) | tool-app | 0.5 GB | ≤16 GB | cpu | MIT | superseded |
| [Snips NLU](#snips-nlu) | library | 0.1 GB | ≤16 GB | cpu, phone | Apache-2.0 | stale |

## Entries

### Duckling

**library** · by Meta (Facebook) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: BSD · released 2017 · maintained

- **What it does:** A Haskell rule-based parser that turns phrases like 'the first Tuesday of October' into structured dates, durations, quantities and amounts; runs as an HTTP server and is the classic slot-value extractor behind Rasa and others.
- **Good at:** Deterministic date, number and unit extraction in many languages, no training.
- **Weak at:** Haskell build chain; coverage of dimensions varies per language.
- **Research note (no link, unverified):** Repo shows 763 commits and 125 open issues; activity could not be dated from the page.
- **Links:** [Repo](https://github.com/facebook/duckling)
- **Popularity:** 4,331 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Duckling is a Haskell library that parses text into structured data.” [source](https://github.com/facebook/duckling)

### Fine-tuned small BERTs (CLINC150 / Banking77 / MASSIVE)

**neural-model** · by community (cartesinus, SetFit, distil-labs and others) · 30M-120M params · needs about 0.2 GB of memory (estimate) · runs on cpu, phone, browser · licence: mostly Apache-2.0 or MIT (per card) · released 2022 · maintained

- **What it does:** Many ready-made small encoders fine-tuned on public intent datasets (multilingual MiniLM on Amazon MASSIVE, MiniLM L3 distilled on CLINC150, ModernBERT on Banking77), good as starting points or demos.
- **Good at:** Drop-in baselines in 51 languages for MASSIVE-type intents.
- **Weak at:** Trained on e-commerce and banking phrasing, not smart-home speech; wrong label sets for your assistant.
- **What people say:** Commenters say small encoders fine-tuned on a narrow task often beat prompting larger LLMs for classification and extraction, and one says game engines use BERT-sized classifiers for latency. Others argue small models generalise less well than large ones.
- **Links:** [Hugging Face](https://huggingface.co/cartesinus/multilingual_minilm-amazon-massive-intent)
- **Family** (as declared on Hugging Face): fine-tuned from [microsoft/Multilingual-MiniLM-L12-H384](https://huggingface.co/microsoft/Multilingual-MiniLM-L12-H384)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40844225) · [2](https://news.ycombinator.com/item?id=49840744) · [3](https://news.ycombinator.com/item?id=49805551) · [4](https://news.ycombinator.com/item?id=34958272)
- **Popularity:** 5 Hugging Face likes · 49 recent downloads · licence on record: mit

### GLiClass v4 edge (and family)

**neural-model** · by Knowledgator · 0.4B (edge); family from small to large params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** Instruction-following zero-shot classification in an encoder: you pass labels and an optional instruction and get a score per label in one forward pass with no text generation. Edge, multilingual-mini and modern-base variants exist.
- **Good at:** Zero-shot intent and topic routing on CPU without training data.
- **Weak at:** Zero-shot accuracy trails a supervised classifier on your own data; the larger versions are heavier.
- **What people say:** Users ask for LoRA fine-tuning guidance and an ONNX build for browser use. One reported that every label came back with a near-maximal score, which they questioned, and another reported breakage on transformers v5.
- **Links:** [Hugging Face](https://huggingface.co/knowledgator/gliclass-v4-edge) · [Repo](https://github.com/Knowledgator/GLiClass)
- **Family** (as declared on Hugging Face): quantized from [microsoft/deberta-v3-large](https://huggingface.co/microsoft/deberta-v3-large)
- **Discussion:** [1](https://github.com/Knowledgator/GLiClass/issues/28) · [2](https://github.com/Knowledgator/GLiClass/issues/8) · [3](https://github.com/Knowledgator/GLiClass/issues/12) · [4](https://github.com/Knowledgator/GLiClass/issues/44)
- **Popularity:** 594 GitHub stars · 32 Hugging Face likes · 3,661 recent downloads · licence on record: apache-2.0

### GLiNER / GLiNER2 (small and tiny)

**neural-model** · by urchade, fastino, NeuML · gliner-bert-tiny (tiny), gliner_small-v2.1 (small), gliner2-base 208M params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2024-04 · active

- **What it does:** Zero-shot span extraction encoders: you give label names and get matching entities. GLiNER2 adds text classification, intent, sentiment, relation and JSON extraction in one 208M model.
- **Good at:** Slot filling and entity extraction on CPU without a generative model; one model for several extraction jobs.
- **Weak at:** Quality depends on label wording; small variants miss unusual entities.
- **What people say:** Commenters describe GLiNER2 as an upgrade to GLiNER that adds relation extraction and classification. One pointed to the gline-rs Rust port as a practical route to running GLiNER models in production, and another asked how it compares with GLiNER for classification-only work.
- **Links:** [Hugging Face](https://huggingface.co/fastino/gliner2-base-v1) · [Paper](https://arxiv.org/abs/2507.18546)
- **Family** (as declared on Hugging Face): others here built on it: [GLiNER2-Guardrails-PII-Multi](../documents-text/pii-detection-and-scrubbing.md#gliner2-guardrails-pii-multi), [GLiGuard-300M](../documents-text/toxicity-and-profanity-detection.md#gliguard-300m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47284370) · [2](https://news.ycombinator.com/item?id=47273334) · [3](https://news.ycombinator.com/item?id=49788167)
- **Popularity:** 107 Hugging Face likes · 168,006 recent downloads · licence on record: apache-2.0

### Home Assistant Assist intents (hassil + home-assistant/intents)

**classical-method** · by Home Assistant / Open Home Foundation · n/a (rule engine) params · needs about 50 MB of memory (estimate) · runs on cpu, phone, mcu · licence: Apache-2.0 (hassil parser); CC-BY-4.0 (community sentence and intent collection) · released 2023-01 · active

- **What it does:** A sentence-template matcher: community-written templates with optional words, alternatives, slot lists and the home's own area, floor and device names. It is the default local intent engine for Assist across dozens of languages, with an option to fall back to an LLM agent.
- **Good at:** Instant, deterministic, private matching of known phrasings in many languages with no GPU.
- **Weak at:** Misses paraphrases and anything off-template; custom sentences need a reload and intent scripts a restart; a forum thread reports custom local intents still being forwarded to a cloud LLM despite 'prefer local'.
- **What people say:** Voice users on HN say speech-to-intent is the weak link of commercial assistants and cheer local Assist; forum posts describe custom sentence files that were ignored in favour of the cloud agent, and some HN users just want 'lights on/off' reliably.
- **Links:** [Repo](https://github.com/home-assistant/hassil) · [Home](https://developers.home-assistant.io/docs/voice/intent-recognition/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42467194) · [2](https://community.home-assistant.io/t/local-custom-intent-sentences-ini-custom-sentences-not-being-processed-falls-back-to-primary-agent-google-generative-ai-despite-prefer-local-intents-true/886962)
- **Popularity:** 123 GitHub stars · licence on record: Apache-2.0

### Home-LLM (Home models and integration)

**tool-app** · by acon96 · 270M-3B fine-tunes params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: see repository (models inherit their base licences, e.g. Gemma terms for Home-FunctionGemma) · released unknown · active

- **What it does:** A Home Assistant custom component plus small fine-tuned models that turn voice or chat requests into Home Assistant service calls locally; needs Home Assistant 2026.5 or newer and supports English, German, French, Spanish and Polish.
- **Good at:** A mature, community-run way to put a small local LLM into Assist with Raspberry Pi-scale models.
- **Weak at:** Quality depends on the model chosen and on how your devices are named; small models can still pick the wrong device.
- **What people say:** Frequently the answer to 'how do I run a local model for Assist'; the Needle and FunctionGemma threads on HN mention it as the target use.
- **Links:** [Hugging Face](https://huggingface.co/acon96/Home-FunctionGemma-270m) · [Repo](https://github.com/acon96/home-llm)
- **Family** (as declared on Hugging Face): fine-tuned from [FunctionGemma 270M](../agents-safety/tool-function-calling-small-llms.md#functiongemma-270m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48111896)
- **Popularity:** 1,509 GitHub stars · 12 Hugging Face likes · 1,935 recent downloads · licence on record: gemma
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49451663)

### Model2Vec classifier

**library** · by MinishLab · n/a (static embeddings 2M-32M plus head) params · needs about 50 MB of memory (estimate) · runs on cpu, phone, browser · licence: MIT · released 2024-09 · active

- **What it does:** Trains a classifier head on top of a distilled static embedding model, producing intent classifiers that are tens of MB and run in microseconds on CPU; the basis of the OVOS, Thalovant and enguard models.
- **Good at:** Speed, size and ease; very high throughput on a CPU.
- **Weak at:** Static embeddings cannot disambiguate word senses by context; lower ceiling than a fine-tuned transformer.
- **What people say:** The HN threads on Model2Vec focus on speed and 'good enough vs BM25' questions and note it suits on-device RAG.
- **Links:** [Hugging Face](https://huggingface.co/minishlab/potion-base-8M) · [Repo](https://github.com/MinishLab/model2vec)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42164071) · [2](https://news.ycombinator.com/item?id=41685821)
- **Popularity:** 2,300 GitHub stars · 87 Hugging Face likes · 1,154,026 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49946839)

### NeuML gliner-bert-tiny

**neural-model** · by NeuML · tiny BERT params · needs about 0.1 GB of memory (estimate) · runs on cpu, browser · licence: Apache-2.0 · released 2025-02 · maintained

- **What it does:** A BERT-tiny-sized GLiNER trained on a synthetic PII dataset, six languages.
- **Good at:** Very small PII and entity tagging.
- **Weak at:** Trained on PII data only; low adoption.
- **Research note (no link, unverified):** About 19K downloads, 1 like.
- **Links:** [Hugging Face](https://huggingface.co/NeuML/gliner-bert-tiny)
- **Popularity:** 1 Hugging Face likes · 2,534 recent downloads · licence on record: apache-2.0

### nlp.js

**library** · by AXA Group · needs about 50 MB of memory (estimate) · runs on cpu, browser, phone · licence: MIT · released 2018 · maintained

- **What it does:** A JavaScript NLP library with a small neural intent classifier, entity extraction, sentiment and slot filling, 40 languages natively and 104 with BERT integration; runs in Node and the browser.
- **Good at:** Offline chatbot intent routing with no Python and no GPU.
- **Weak at:** Small neural net, limited to trained intents; JS-only.
- **Research note (no link, unverified):** About 6.6k GitHub stars and 80 open issues at last look; the README announces no deprecation.
- **Links:** [Repo](https://github.com/axa-group/nlp.js)
- **Popularity:** 6,585 GitHub stars · licence on record: MIT
- **When to use it, from the project's page** (picked by a model, not rewritten): “Sentiment Analysis for phrases (with negation support).” “Natural Language Processing Classifier, to classify an utterance into intents.” [source](https://github.com/axa-group/nlp.js)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=24965605)

### OVOS m2v intents (ovos-m2v-pipeline)

**neural-model** · by OpenVoiceOS / Jarbas · 8M-128M (static Model2Vec base plus classifier head) params · needs about 50 MB of memory (estimate) · runs on cpu, phone · licence: MIT (some Apache-2.0) · released 2025-05 · active

- **What it does:** Intent classifiers for the OpenVoiceOS assistant built by fine-tuning a Model2Vec static embedding with a classifier head; many language and base-model variants (potion-8M/32M, LaBSE, multilingual MiniLM, English-only, Spanish, Portuguese, Galician).
- **Good at:** Fast CPU intent matching in many languages; OVOS now recommends it for new deployments over Padatious.
- **Weak at:** No 'none of these' by default; model cards are thin and per-fleet.
- **Research note (no link, unverified):** Covered in the OVOS docs more than in forums; the Padatious plugin README now points new users to this pipeline.
- **Links:** [Hugging Face](https://huggingface.co/OpenVoiceOS/ovos-m2v-intents-multi-128M-v5) · [Repo](https://github.com/OpenVoiceOS/ovos-padatious-pipeline-plugin)
- **Popularity:** 3,528 recent downloads · licence on record: mit

### Padatious / Padacioso / Adapt (OVOS and Mycroft intent parsers)

**library** · by OpenVoiceOS / Mycroft community · needs about 20 MB of memory (estimate) · runs on cpu, phone · licence: Apache-2.0 · released unknown · maintained

- **What it does:** Padatious is a pure-numpy neural parser trained from example sentences per intent; Padacioso is a dependency-light regex-style drop-in for the same file format with fuzzy fallback; Adapt is Mycroft's keyword-and-rule engine. The Padatious plugin is flagged legacy and maintained in a limited capacity.
- **Good at:** Zero-GPU, tiny, drop-in intent matching for OVOS and Mycroft-derived assistants.
- **Weak at:** Padatious memorises its sentences, so it needs many varied examples and its compile time and memory grow with them; weak on paraphrase.
- **Research note (no link, unverified):** OVOS itself now points new users to ovos-m2v-pipeline or nebulento rather than Padatious.
- **Links:** [Repo](https://github.com/OpenVoiceOS/padacioso) · [Home](https://github.com/OpenVoiceOS/ovos-padatious-pipeline-plugin)
- **Popularity:** 1 GitHub stars · licence on record: Apache-2.0

### Sentence embeddings + logistic regression (scikit-learn)

**classical-method** · by community (scikit-learn, sentence-transformers) · needs about 0.2 GB of memory (estimate) · runs on cpu, phone · licence: BSD-3-Clause (scikit-learn) / Apache-2.0 (sentence-transformers) · released unknown · active

- **What it does:** Encode utterances with any small sentence-embedding model and fit a logistic regression or SVM on top, or compare against stored category embeddings by cosine similarity.
- **Good at:** A strong, debuggable baseline that practitioners recommend before reaching for an LLM.
- **Weak at:** Needs labelled data and a reject threshold.
- **What people say:** In the Qwen3-0.6B classification thread, several HN users say embedding+classifier head or ModernBERT beats LLM fine-tuning for categorisation, and one says scikit-learn SGD on 2-grams would do about as well in under 1 MB.
- **Links:** [Home](https://scikit-learn.org/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48623434)

### SetFit

**library** · by Hugging Face · n/a (fine-tunes a sentence-transformer; 22M-110M) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2022-09 · maintained

- **What it does:** Few-shot text classification: contrastively fine-tunes a sentence-transformer on a handful of examples per intent, then fits a logistic head. A common way to build intent classifiers for new domains.
- **Good at:** A good intent classifier from 8-16 examples per class; works across languages when the base model is multilingual.
- **Weak at:** Needs a thresholding or 'other' class for out-of-scope input; slower than static-embedding classifiers.
- **What people say:** An HN user says they used SetFit for intent matching and were surprised that Polish and German paraphrases worked 'for free' when trained on English data; another recommends it for text classification with few examples.
- **Links:** [Repo](https://github.com/huggingface/setfit) · [Paper](https://arxiv.org/abs/2209.11055)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48673527) · [2](https://news.ycombinator.com/item?id=35503456)
- **Popularity:** 2,874 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “SetFit is an efficient and prompt-free framework for few-shot fine-tuning of Sentence Transformers.” “SetFit dispenses with prompts altogether by generating rich embeddings directly from text examples.” [source](https://github.com/huggingface/setfit)

### Speech-to-Phrase

**tool-app** · by Open Home Foundation (OHF-Voice) · n/a (Kaldi-based; moving to a constrained CTC decoder) params · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released unknown · active

- **What it does:** A speech recogniser that only recognises the phrases generated from Home Assistant's sentence templates and your exposed entity names, so voice-to-intent is fast and accurate on a Raspberry Pi. Development moved to OHF-Voice/apps and is being rewritten around a constrained CTC decoder.
- **Good at:** Reliable command recognition on weak hardware, tied directly to your devices.
- **Weak at:** Only understands phrases that match templates; limited languages (English and French at launch).
- **Research note (no link, unverified):** Search results describe it as the low-power alternative to Whisper for Assist.
- **Links:** [Repo](https://github.com/OHF-Voice/speech-to-phrase)
- **Popularity:** 364 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50013475)

### thalovant-m2v-intents

**neural-model** · by Thalovant · 31M params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone · licence: Apache-2.0 · released 2026-09 · active

- **What it does:** A multilingual (68 languages) static-embedding classifier over 391 OVOS skill and intent labels, fine-tuned from a Model2Vec distiluse model with the Model2Vec classifier trainer.
- **Good at:** High held-out accuracy across languages according to its own card (scored on sentences never seen in training, with text and intent both excluded), at CPU speed.
- **Weak at:** No 'none of these' label, so out-of-scope sentences still get a confident nearest skill; some languages are weaker and the card lists per-language confidence thresholds.
- **Research note (no link, unverified):** The card itself documents the lack of an out-of-scope class and per-language thresholds, which matches practitioner advice to always add a reject threshold.
- **Links:** [Hugging Face](https://huggingface.co/thalovant/thalovant-m2v-intents)
- **Family** (as declared on Hugging Face): fine-tuned from [Jarbas/m2v-256-distiluse-base-multilingual-cased-v2](https://huggingface.co/Jarbas/m2v-256-distiluse-base-multilingual-cased-v2)
- **Popularity:** 2,391 recent downloads · licence on record: apache-2.0

### fastText supervised classifier

**library** · by Meta (Facebook AI Research) · n/a (hashed n-gram bag; a few MB) params · needs about 50 MB of memory (estimate) · runs on cpu, phone · licence: MIT · released 2016-08 · stale

- **What it does:** A very fast linear text classifier over hashed word and character n-grams that trains in seconds, once the default for production intent and language-ID tasks. The repository was archived by Meta in March 2024.
- **Good at:** Tiny, trainable-in-seconds, handles misspellings via subword hashing; works on a Pi.
- **Weak at:** Archived; weaker than modern sentence-embedding classifiers on paraphrase.
- **What people say:** The 2016 HN thread asked how it differs from existing tools; today it is mostly used in pipelines and language-ID, and people migrate to Model2Vec or SetFit.
- **Links:** [Repo](https://github.com/facebookresearch/fastText)
- **Discussion:** [1](https://news.ycombinator.com/item?id=12226988)
- **Popularity:** 26,494 GitHub stars · licence on record: MIT
- **When to use it, from the project's page** (picked by a model, not rewritten): “This library can also be used to train supervised text classifiers, for instance for sentiment analysis.” [source](https://github.com/facebookresearch/fastText)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=16224727) · [2](https://news.ycombinator.com/item?id=16501760)

### Rasa Open Source (NLU)

**library** · by Rasa · n/a (DIET classifier) params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2016 · stale

- **What it does:** The classic open-source conversational-AI framework with an intent and entity classifier (DIET) trained from examples; the repository says Rasa Open Source is now in maintenance mode in favour of the CALM product.
- **Good at:** A well-known trainable intent-and-entity pipeline with strong documentation.
- **Weak at:** Maintenance mode; heavy install for a simple intent job.
- **What people say:** The original 2016 HN reception was positive; today people steer toward lighter alternatives.
- **Links:** [Repo](https://github.com/RasaHQ/rasa)
- **Discussion:** [1](https://news.ycombinator.com/item?id=13205039)
- **Popularity:** 21,406 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Rasa is an open source machine learning framework for automating text and voice-based conversations.” [source](https://github.com/RasaHQ/rasa)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44328108) · [2](https://news.ycombinator.com/item?id=35860122) · [3](https://news.ycombinator.com/item?id=13315708)

### Rhasspy (2.5 and 3)

**tool-app** · by Rhasspy / Michael Hansen (now at Nabu Casa) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · superseded

- **What it does:** An offline voice assistant toolkit with wake word, ASR and template-based intent recognition; its author joined Nabu Casa in 2022 and the ideas moved into Home Assistant's Assist, Wyoming protocol and hassil.
- **Good at:** Historic reference for fully offline, template-driven voice control.
- **Weak at:** Superseded for most users by Home Assistant Assist; Rhasspy 3 is a developer preview.
- **What people say:** In the 2022 HN thread the author announced the Nabu Casa move so that Rhasspy would be revived within Home Assistant's 'Year of Voice'.
- **Links:** [Repo](https://github.com/rhasspy/rhasspy3) · [Home](https://github.com/rhasspy/rhasspy)
- **Discussion:** [1](https://news.ycombinator.com/item?id=33705938)
- **Popularity:** 384 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44382292) · [2](https://news.ycombinator.com/item?id=44806892) · [3](https://news.ycombinator.com/item?id=44814995)

### Snips NLU

**library** · by Snips (now Sonos) · needs about 0.1 GB of memory (estimate) · runs on cpu, phone · licence: Apache-2.0 · released 2018-03 · stale

- **What it does:** A Python (with Rust core) library that detects intents and slots and resolves entities such as dates, trained from a small annotated dataset, designed for embedded voice assistants.
- **Good at:** Offline intent and slot extraction with entity resolution that still works on small devices.
- **Weak at:** No releases listed; Python 2.7/3.5 era; language resources are separate downloads.
- **What people say:** The 2018 launch got a polite HN reception; it is now mostly seen as a legacy option.
- **Links:** [Repo](https://github.com/snipsco/snips-nlu)
- **Discussion:** [1](https://news.ycombinator.com/item?id=16543170)
- **Popularity:** 3,971 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Snips NLU _ (Natural Language Understanding) is a Python library that allows to extract structured information from sentences written in natural language.” [source](https://github.com/snipsco/snips-nlu)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=16696090) · [2](https://news.ycombinator.com/item?id=17180223) · [3](https://news.ycombinator.com/item?id=17704628) · [4](https://news.ycombinator.com/item?id=17883568) · [5](https://news.ycombinator.com/item?id=18553298)

## Where to watch

- home-assistant/intents and OHF-Voice repositories
- OpenVoiceOS and Jarbas on Hugging Face
- MinishLab (Model2Vec)
- Knowledgator (GLiClass)
- Home Assistant community forum, r/homeassistant
- r/selfhosted voice assistant threads
