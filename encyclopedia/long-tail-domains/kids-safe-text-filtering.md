# Kids-safe text filtering

*Family: [Long-tail domains](README.md) · 26 entries · maturity: moving-fast · researched 2026-12-02*

Flags toxic, sexual, hateful, self-harm or personal-information text in chat and prompts so it can be blocked or rewritten before a child sees it.

**Uses:** Children's chat and game messaging; Filtering inputs and outputs of a kids' tutor or story bot; Classroom and library tools; Screening for grooming risk and personal data; Filtering user-generated content

## State of play

Filtering has three tiers. Rule-based word lists and regex (better-profanity, LDNOOBW lists) are cheap but fail in the familiar ways: they block innocent words (the Scunthorpe problem) and are bypassed with slang and leetspeak. Small encoder classifiers (Detoxify, IBM Granite Guardian HAP at 125M, DistilBERT NSFW and toxicity models) run on a CPU and are the practical first line. Guard LLMs (Qwen3Guard 0.6B to 8B, Llama Guard 3 1B, ShieldGemma, Granite Guardian, gpt-oss-safeguard-20b and NVIDIA's Nemotron safety guard) understand context and many accept custom policies, which is how you build an age-appropriate rule set. Child-specific releases are appearing from platforms: Roblox's RobloxGuard text guard and PII classifier and Sony's grooming-risk classifier. Open problems: nothing is tuned to age bands (a 6-year-old versus a 15-year-old), most categories were written for adult moderation, and evasion (for example 'unalive' or 'commit die') beats static classifiers. Personal-information detection (Presidio, Roblox PII) matters as much for children as toxicity, and non-English coverage is thin outside Russian and a few multilingual guards.

## What's still missing

No open model tuned to age bands or to child-appropriate (rather than adult-moderation) policies; no open reading-level or age-rating classifier for text; evasion slang is not tracked by any open model. The best path today is a small classifier front-line plus a policy-following guard LLM.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [alt-profanity-check](#alt-profanity-check) | library | 50 MB | ≤16 GB | cpu, phone, browser | MIT | maintained |
| [Detoxify](#detoxify) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [DistilBERT NSFW text classifier](#distilbert-nsfw-text-classifier) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | maintained |
| [gpt-oss-safeguard-20b](#gpt-oss-safeguard-20b) | neural-model | 13 GB | ≤16 GB | nvidia, apple, amd | Apache-2.0 | active |
| [Granite Guardian 3.2 3B-A800M and 4.1 8B](#granite-guardian-32-3b-a800m-and-41-8b) | neural-model | 2.5 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 | active |
| [Granite Guardian HAP 125M](#granite-guardian-hap-125m) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [Llama Guard 3 1B](#llama-guard-3-1b) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, apple, phone | Llama 3.2 community licence (gated, manual approval) | maintained |
| [Llama Guard 3 8B](#llama-guard-3-8b) | neural-model | 5 GB | ≤16 GB | nvidia, apple, cpu | Llama 3.1 community licence (gated, manual approval) | maintained |
| [Llama Guard 4 12B](#llama-guard-4-12b) | neural-model | 8 GB | ≤16 GB | nvidia, apple, amd | Llama 4 community licence (gated) | maintained |
| [Llama Guard 4 12B (bf16)](#llama-guard-4-12b-bf16) | neural-model | 25 GB | 32 GB class | nvidia, apple, cpu | Llama 4 community licence | active |
| [Microsoft Presidio](#microsoft-presidio) | library | 0.5 GB | ≤16 GB | cpu | MIT | active |
| [Nemotron Content Safety Reasoning 4B](#nemotron-content-safety-reasoning-4b) | neural-model | 3 GB | ≤16 GB | nvidia, apple, cpu | NVIDIA Open Model License | active |
| [Nemotron Safety Guard 8B v3 (CultureGuard)](#nemotron-safety-guard-8b-v3-cultureguard) | neural-model | 5 GB | ≤16 GB | nvidia | NVIDIA Open Model License | maintained |
| [PolyGuard (Qwen-Smol 0.5B and larger)](#polyguard-qwen-smol-05b-and-larger) | neural-model | 1.2 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-4.0 | active |
| [Qwen3Guard-Gen (0.6B, 4B, 8B) and Qwen3Guard-Stream-0.6B](#qwen3guard-gen-06b-4b-8b-and-qwen3guard-stream-06b) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, apple, amd | Apache-2.0 | active |
| [Roblox PII Classifier v2](#roblox-pii-classifier-v2) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [RobloxGuard 1.0](#robloxguard-10) | neural-model | 5 GB | ≤16 GB | nvidia, apple | RAIL-MS model licence (data under CC BY-NC) | maintained |
| [rubert-tiny-toxicity](#rubert-tiny-toxicity) | neural-model | 0.1 GB | ≤16 GB | cpu, phone, browser | MIT | maintained |
| [ShieldGemma 2B and 9B](#shieldgemma-2b-and-9b) | neural-model | 3 GB | ≤16 GB | nvidia, apple, cpu | Gemma terms of use (gated, manual approval) | maintained |
| [Sony grooming-risk classifier](#sony-grooming-risk-classifier) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 per the card (built on a Gemma embedding model, so check Gemma terms) | active |
| [textdetox and s-nlp toxicity classifiers](#textdetox-and-s-nlp-toxicity-classifiers) | neural-model | 1.2 GB | ≤16 GB | cpu, nvidia, apple | OpenRAIL++ | maintained |
| [WildGuard 7B](#wildguard-7b) | neural-model | 5 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 (gated, accept terms on the Hub) | maintained |
| [better-profanity and word lists (LDNOOBW)](#better-profanity-and-word-lists-ldnoobw) | classical-method | 10 MB | ≤16 GB | cpu, phone, browser, mcu | MIT (better-profanity); CC-BY-4.0 (LDNOOBW lists) | stale |
| [KoalaAI Text-Moderation](#koalaai-text-moderation) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple | OpenRAIL | stale |
| [ToxiGen RoBERTa and Facebook Dynabench hate-speech RoBERTa](#toxigen-roberta-and-facebook-dynabench-hate-speech-roberta) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple | not declared in Hugging Face metadata; check dataset terms | stale |
| [unitary multilingual-toxic-xlm-roberta](#unitary-multilingual-toxic-xlm-roberta) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |

## Entries

### alt-profanity-check

**library** · by community (dimitrismistriotis) · small classical classifier params · needs about 50 MB of memory (estimate) · runs on cpu, phone, browser · licence: MIT · released 2020 · maintained

- **What it does:** A drop-in replacement for the older profanity-check library that scores text for offensive language, described by its author as fast and robust.
- **Good at:** Near-instant, tiny, no-GPU screening that is more tolerant of spelling variants than a plain list.
- **Weak at:** Weaker context handling than transformer classifiers.
- **What people say:** Users say the bundled training data is poor, flagging polite disagreement and words like 'lame' or 'slow' as profanity. Installs and scripts have broken on scikit-learn import changes and on a hashlib call in the retrain script.
- **Links:** [Repo](https://github.com/dimitrismistriotis/alt-profanity-check)
- **Discussion:** [1](https://github.com/dimitrismistriotis/alt-profanity-check/issues/12) · [2](https://github.com/dimitrismistriotis/alt-profanity-check/issues/35) · [3](https://github.com/dimitrismistriotis/alt-profanity-check/pull/27)
- **Popularity:** 93 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/dimitrismistriotis/alt-profanity-check/pull/36)

### Detoxify

**neural-model** · by Unitary · 109M (BERT original) down to a small ALBERT version params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2020 · maintained

- **What it does:** Toxic-comment classifiers trained on the three Jigsaw challenges, in original, unbiased and multilingual versions plus small ALBERT variants, with category outputs for toxicity, obscenity, threat, insult and identity attack.
- **Good at:** Drop-in CPU toxicity scores with category breakdown; the unbiased version tries to reduce false flags on identity terms.
- **Weak at:** English-centric training data from Wikipedia and Civil Comments; not tuned for kid-specific topics such as grooming or self-harm.
- **What people say:** Widely used as the default open toxicity scorer; the repo keeps getting maintenance in 2026. The unbiased variant exists because earlier models over-flagged identity terms.
- **Links:** [Hugging Face](https://huggingface.co/unitary/toxic-bert) · [Repo](https://github.com/unitaryai/detoxify)
- **Discussion:** [1](https://huggingface.co/unitary/toxic-bert/discussions/6)
- **Popularity:** 1,322 GitHub stars · 231 Hugging Face likes · 87,555 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/unitaryai/detoxify/pull/39) · [2](https://github.com/unitaryai/detoxify/pull/35)

### DistilBERT NSFW text classifier

**neural-model** · by community (eliasalbouzidi) · 67M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2024-04 · maintained

- **What it does:** A two-class safe versus NSFW text classifier trained on about 190,000 labelled samples, written for filtering image-generation prompts.
- **Good at:** Tiny and fast sexual-content and violence screening for short prompts.
- **Weak at:** Short-text, binary, English; not designed for chat context or grooming.
- **Research note (no link, unverified):** A modest community model with a few thousand downloads.
- **Links:** [Hugging Face](https://huggingface.co/eliasalbouzidi/distilbert-nsfw-text-classifier)
- **Family** (as declared on Hugging Face): fine-tuned from [DistilBERT and DistilRoBERTa](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#distilbert-and-distilroberta)
- **Popularity:** 25 Hugging Face likes · 3,821 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “This model is designed to categorize text into two classes: "safe", or "nsfw" (not safe for work), which makes it suitable for content moderation and filtering applications.” “The model can be integrated into larger systems for content moderation or filtering.” [source](https://huggingface.co/eliasalbouzidi/distilbert-nsfw-text-classifier)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “It may not perform well on text that is written in languages other than English.” “It may also struggle with sarcasm, irony, or other forms of figurative language.” “The model may produce false positives or false negatives, which could lead to incorrect categorization of text.” [source](https://huggingface.co/eliasalbouzidi/distilbert-nsfw-text-classifier)

### gpt-oss-safeguard-20b

**neural-model** · by OpenAI · 20.9B (MoE) params · needs about 13 GB of memory (estimate) · runs on nvidia, apple, amd · licence: Apache-2.0 · released 2025-10 · active

- **What it does:** An open-weight reasoning model that classifies content against a policy you write in plain language, returning its reasoning, so you can state your own kid-safe rules without retraining.
- **Good at:** Custom, auditable policies (for example under-10 chat rules) and written reasons for each decision; Apache-2.0.
- **Weak at:** Large for a filter and slow; the output has no simple true or false field so you must parse the reply.
- **What people say:** A Hub thread asks how to read a deterministic allow or reject decision from the response because the visible reasoning is helpful for debugging but awkward to branch on.
- **Links:** [Hugging Face](https://huggingface.co/openai/gpt-oss-safeguard-20b)
- **Family** (as declared on Hugging Face): fine-tuned from [gpt-oss-20b as a local agent model](../agents-safety/local-coding-agent-harnesses-and-chat-template-compatibility-openhands.md#gpt-oss-20b-as-a-local-agent-model)
- **Discussion:** [1](https://huggingface.co/openai/gpt-oss-safeguard-20b/discussions/4) · [2](https://news.ycombinator.com/item?id=45747155)
- **Popularity:** 284 Hugging Face likes · 49,316 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49819683) · [2](https://news.ycombinator.com/item?id=48366696)

### Granite Guardian 3.2 3B-A800M and 4.1 8B

**neural-model** · by IBM Research · 3.3B MoE (0.8B active) / 8.4B params · needs about 2.5 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 · released 2025-02 · active

- **What it does:** Guard LLMs for harm, jailbreak, groundedness and other risks in prompts and replies; the 4.1 version arrived in April 2026 with a GGUF build.
- **Good at:** Apache-2.0 guards with RAG-risk checks and a small MoE option.
- **Weak at:** General enterprise risk taxonomy rather than child-specific.
- **Research note (no link, unverified):** Modest community discussion on the Hub; adopted mostly in enterprise guardrail stacks.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-guardian-3.2-3b-a800m)
- **Family** (as declared on Hugging Face): superseded by [Granite Guardian 3.3 8B](../tiny-tinyml-on-device/tiny-jailbreak-guard-classifiers.md#granite-guardian-33-8b)
- **Popularity:** 9 Hugging Face likes · 3,820 recent downloads · licence on record: apache-2.0

### Granite Guardian HAP 125M

**neural-model** · by IBM Research · 125M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-09 · maintained

- **What it does:** A 12-layer English binary classifier for hateful, abusive, profane and other toxic text, built as a guardrail for LLM inputs and outputs.
- **Good at:** Very fast CPU profanity and abuse screening with a clear Apache licence.
- **Weak at:** English only and binary, so no category breakdown; community threads show people struggling to convert it to GGUF.
- **What people say:** Hub discussions are practical: how to fine-tune it and why a GGUF conversion would not load, showing it is used as an encoder classifier and not an LLM.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-guardian-hap-125m)
- **Discussion:** [1](https://huggingface.co/ibm-granite/granite-guardian-hap-125m/discussions/3)
- **Popularity:** 29 Hugging Face likes · 3,528 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “This model operates on chunks of texts and provides a score indicating the presence of hate speech, abuse, or profanity.” [source](https://huggingface.co/ibm-granite/granite-guardian-hap-125m)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It has been trained on several benchmark datasets in English, specifically for detecting hateful, abusive, profane and other toxic content in plain text.” [source](https://huggingface.co/ibm-granite/granite-guardian-hap-125m)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “However, the efficacy of the model can be limited by several factors: the potential inability to capture nuanced meanings or the risk of false positives or negatives on text that is dissimilar to the training data.” [source](https://huggingface.co/ibm-granite/granite-guardian-hap-125m)

### Llama Guard 3 1B

**neural-model** · by Meta · 1.5B params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Llama 3.2 community licence (gated, manual approval) · released 2024-09 · maintained

- **What it does:** A small safety classifier for prompts and replies using the MLCommons hazard taxonomy; Meta also published an INT4-compressed version for phones.
- **Good at:** Small enough for on-device guarding; heavily downloaded.
- **Weak at:** Gated access with licence terms; users report rejected access requests; English-centric.
- **What people say:** Hub discussions are mostly access-request disputes and template or rope-parameter confusion; practitioners use it as a lightweight first guard.
- **Links:** [Hugging Face](https://huggingface.co/meta-llama/Llama-Guard-3-1B)
- **Discussion:** [1](https://huggingface.co/meta-llama/Llama-Guard-3-1B/discussions/23) · [2](https://huggingface.co/meta-llama/Llama-Guard-3-1B/discussions/21)
- **Popularity:** 158 Hugging Face likes · 147,686 recent downloads · licence on record: llama3.2

### Llama Guard 3 8B

**neural-model** · by Meta · 8.0B params · needs about 5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Llama 3.1 community licence (gated, manual approval) · released 2024-07 · maintained

- **What it does:** Meta's 8B safety classifier that labels prompts or responses against a fixed hazard list including child sexual exploitation.
- **Good at:** Well-known baseline with broad runtime support (GGUF, vLLM, Ollama).
- **Weak at:** Fixed hazard taxonomy; the lighter 1B and newer 4 12B models partly supersede it.
- **Research note (no link, unverified):** Over 100k monthly Hub downloads; the standard comparison point other guards are measured against.
- **Links:** [Hugging Face](https://huggingface.co/meta-llama/Llama-Guard-3-8B)
- **Family** (as declared on Hugging Face): fine-tuned from [meta-llama/Llama-3.1-8B](https://huggingface.co/meta-llama/Llama-3.1-8B)
- **Popularity:** 376 Hugging Face likes · 103,379 recent downloads · licence on record: llama3.1

### Llama Guard 4 12B

**neural-model** · by Meta · 12B params · needs about 8 GB of memory (estimate) · runs on nvidia, apple, amd · licence: Llama 4 community licence (gated) · released 2025-04 · maintained

- **What it does:** A multimodal guard model that moderates text and images in prompts and replies; needs quantisation to fit 16 GB.
- **Good at:** Image and text moderation in one model.
- **Weak at:** Heavy for a filter; gated licence.
- **Research note (no link, unverified):** Heavily downloaded on the Hub.
- **Links:** [Hugging Face](https://huggingface.co/meta-llama/Llama-Guard-4-12B)
- **Popularity:** 141 Hugging Face likes · 169,163 recent downloads · licence on record: other

### Llama Guard 4 12B (bf16)

**neural-model** · by Meta · 12B params · needs about 25 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Llama 4 community licence · released 2025-04 · active

- **What it does:** Multimodal safety classifier that labels prompts and replies against a hazard taxonomy.
- **Good at:** Moderating text and images against a configurable policy.
- **Weak at:** Policy is adult-oriented, not tuned for children; heavy next to 1-4B filters.
- **What people say:** Several threads report errors running Llama Guard 4 with vLLM and with transformers, including a ZeroDivisionError and a TypeError in the cache code, and one thread says a specific preview build of transformers got the example running. Users ask how to apply custom safety categories, since the category-passing method used with the earlier Llama Guard 3 appears to no longer work as expected. One thread asks whether it can classify image-only inputs, and maintainers say it is not meant for that.
- **Links:** [Hugging Face](https://huggingface.co/meta-llama/Llama-Guard-4-12B)
- **Discussion:** [1](https://huggingface.co/meta-llama/Llama-Guard-4-12B/discussions/14) · [2](https://huggingface.co/meta-llama/Llama-Guard-4-12B/discussions/17) · [3](https://huggingface.co/meta-llama/Llama-Guard-4-12B/discussions/21) · [4](https://huggingface.co/meta-llama/Llama-Guard-4-12B/discussions/15)
- **Popularity:** 141 Hugging Face likes · 169,163 recent downloads · licence on record: other

### Microsoft Presidio

**library** · by Microsoft · n/a (regex, rules and spaCy or transformer NER) params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released 2018-05 · active

- **What it does:** Detects and anonymises personal information (names, phone numbers, emails, IDs, card numbers) with pluggable recognisers, as a Python library or a local REST service.
- **Good at:** Spotting personal details in text a child is about to send, entirely on your own machine.
- **Weak at:** Microsoft's FAQ itself says it can flag non-PII and that vendor services often have better coverage; thresholds need tuning per use.
- **What people say:** Practitioner guides recommend a high score threshold (0.7+) when false positives are costly and a low one (0.3-0.5) for review queues, and NeMo Guardrails and LiteLLM ship integrations; about 12k GitHub stars.
- **Links:** [Repo](https://github.com/microsoft/presidio) · [Home](https://microsoft.github.io/presidio/faq/)
- **Discussion:** [1](https://microsoft.github.io/presidio/faq/)
- **Popularity:** 12,168 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46231391) · [2](https://news.ycombinator.com/item?id=46623176)

### Nemotron Content Safety Reasoning 4B

**neural-model** · by NVIDIA · 4.3B params · needs about 3 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: NVIDIA Open Model License · released 2025-11 · active

- **What it does:** Compact safety classifier that can follow a custom policy you write and reason about it before giving a verdict.
- **Good at:** Bring-your-own-policy filtering, such as a stricter children's policy, on a 4B model.
- **Weak at:** Reasoning mode adds latency; licence is NVIDIA's, not OSI.
- **Research note (no link, unverified):** Under two thousand monthly downloads; used in NeMo Guardrails style stacks, little forum talk.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/Nemotron-Content-Safety-Reasoning-4B)
- **Family** (as declared on Hugging Face): fine-tuned from [Gemma 3 4B-it](../general-purpose-local-llms/general-purpose-small-chat-and-reasoning-llms-1-14b.md#gemma-3-4b-it)
- **Popularity:** 31 Hugging Face likes · 1,768 recent downloads · licence on record: other
- **When to use it, from the project's page** (picked by a model, not rewritten): “Its primary use case is to serve as a customizable, high-performance classifier to enforce content safety and adherence to specific guidelines.” [source](https://huggingface.co/nvidia/Nemotron-Content-Safety-Reasoning-4B)

### Nemotron Safety Guard 8B v3 (CultureGuard)

**neural-model** · by NVIDIA · 8B params · needs about 5 GB of memory (estimate) · runs on nvidia · licence: NVIDIA Open Model License · released 2025-08 · maintained

- **What it does:** A Llama-3.1-8B-based multilingual content-safety classifier covering nine languages with culturally adapted data.
- **Good at:** Multilingual safety classification with a published taxonomy.
- **Weak at:** Custom NVIDIA licence and Llama base; heavier than encoder classifiers.
- **Research note (no link, unverified):** Used mainly in NVIDIA NeMo Guardrails stacks.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/Llama-3.1-Nemotron-Safety-Guard-8B-v3)
- **Family** (as declared on Hugging Face): fine-tuned from [Llama 3.1 8B Instruct](../general-purpose-local-llms/general-purpose-small-chat-and-reasoning-llms-1-14b.md#llama-31-8b-instruct)
- **Popularity:** 27 Hugging Face likes · 9,188 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “Llama-3.1-Nemotron-Safety-Guard-8B-v3 is a multilingual content safety model that moderates human-LLM interaction content and classifies user prompts and LLM responses as safe or unsafe.” [source](https://huggingface.co/nvidia/Llama-3.1-Nemotron-Safety-Guard-8B-v3)

### PolyGuard (Qwen-Smol 0.5B and larger)

**neural-model** · by ToxicityPrompts (Kumar et al.) · 0.5B params · needs about 1.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-4.0 · released 2025-02 · active

- **What it does:** Multilingual safety guard family fine-tuned from Qwen models that labels prompt and response harm across many languages and risk categories.
- **Good at:** A half-billion-parameter multilingual guard that runs on a CPU.
- **Weak at:** Smallest variant is less careful on subtle cases; categories follow an adult-platform taxonomy.
- **Research note (no link, unverified):** A few thousand monthly downloads; little community discussion yet.
- **Links:** [Hugging Face](https://huggingface.co/ToxicityPrompts/PolyGuard-Qwen-Smol)
- **Popularity:** 6 Hugging Face likes · 2,255 recent downloads · licence on record: cc-by-4.0

### Qwen3Guard-Gen (0.6B, 4B, 8B) and Qwen3Guard-Stream-0.6B

**neural-model** · by Alibaba Qwen · 0.6B / 4B / 8B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: Apache-2.0 · released 2025-09 · active

- **What it does:** Guard LLMs that label prompts and replies safe, controversial or unsafe with categories in 119 languages; the Stream variant checks text token by token as it is generated.
- **Good at:** Three-level severity (useful for strict kid policies), multilingual coverage, small sizes; GGUF builds exist.
- **Weak at:** Fixed taxonomy; flags personal-information questions as unsafe or controversial which can be noisy for tutors.
- **What people say:** A user asked whether personal-information questions such as asking who someone is could be marked safe because they were being flagged unsafe or controversial; others hit chat-template and context-length quirks on vLLM.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3Guard-Gen-0.6B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3 0.6B and 1.7B](../how-people-use-them-app-level-categories/background-task-models-for-chat-apps.md#qwen3-06b-and-17b)
- **Discussion:** [1](https://huggingface.co/Qwen/Qwen3Guard-Gen-0.6B/discussions/7) · [2](https://huggingface.co/Qwen/Qwen3Guard-Gen-0.6B/discussions/8)
- **Popularity:** 97 Hugging Face likes · 90,442 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The series includes models of three sizes (0.6B, 4B, and 8B) and features two specialized variants: Qwen3Guard-Gen, a generative model that frames safety classification as an instruction-following task, and Qwen3Guard-Stream, which incorporates a token-level classification head for real-time safety monitoring during incremental text generation.” [source](https://huggingface.co/Qwen/Qwen3Guard-Gen-0.6B)

### Roblox PII Classifier v2

**neural-model** · by Roblox · 560M (XLM-RoBERTa-large) params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-08 · active

- **What it does:** A multilingual classifier that reads a chat in context and flags attempts to share or ask for personal information, including phonetic spellings and indirect references.
- **Good at:** Catching kids sharing addresses and handles, and adults soliciting them, including bypass attempts.
- **Weak at:** Large for an encoder; detects personal-information exchange, not toxicity or grooming as such.
- **Research note (no link, unverified):** A newer release with a few hundred downloads.
- **Links:** [Hugging Face](https://huggingface.co/Roblox/roblox-pii-classifier-v2)
- **Family** (as declared on Hugging Face): quantized from [FacebookAI/xlm-roberta-large](https://huggingface.co/FacebookAI/xlm-roberta-large)
- **Popularity:** 10 Hugging Face likes · 406 recent downloads · licence on record: apache-2.0

### RobloxGuard 1.0

**neural-model** · by Roblox · 8B (Llama-3.1-8B-Instruct base) params · needs about 5 GB of memory (estimate) · runs on nvidia, apple · licence: RAIL-MS model licence (data under CC BY-NC) · released 2025-07 · maintained

- **What it does:** An instruction-tuned guard that classifies prompts and responses against Roblox's policy, built for a platform with many young users; released with an evaluation set and paper.
- **Good at:** A rare guard built by a child-heavy platform with prompt-level and response-level checks.
- **Weak at:** Responsible-AI licence with use restrictions; 8B for a filter.
- **What people say:** This text guard has no thread of its own; Hacker News reaction to Roblox's earlier open-sourced voice safety model split between interest and discomfort with always-on moderation of private speech, and commenters noted players invent evasion slang like 'go commit die'.
- **Links:** [Hugging Face](https://huggingface.co/Roblox/Llama-3.1-8B-Instruct-RobloxGuard-1.0) · [Paper](https://arxiv.org/abs/2512.05339)
- **Family** (as declared on Hugging Face): fine-tuned from [Llama 3.1 8B Instruct](../general-purpose-local-llms/general-purpose-small-chat-and-reasoning-llms-1-14b.md#llama-31-8b-instruct)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40910304)
- **Popularity:** 21 Hugging Face likes · 82 recent downloads · licence on record: openrail

### rubert-tiny-toxicity

**neural-model** · by cointegrated (David Dale) · 12M params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser · licence: MIT · released 2022-03 · maintained

- **What it does:** Tiny Russian and English toxicity and insult classifier distilled from BERT, small enough to run in a browser or on a phone.
- **Good at:** Extremely cheap non-English toxicity filtering, a rare small option for Russian.
- **Weak at:** Short-text focus; accuracy on slang and rare words is limited.
- **Research note (no link, unverified):** Over 130k monthly downloads, one of the most used tiny toxicity models on the Hub.
- **Links:** [Hugging Face](https://huggingface.co/cointegrated/rubert-tiny-toxicity)
- **Family** (as declared on Hugging Face): fine-tuned from [cointegrated/rubert-tiny](https://huggingface.co/cointegrated/rubert-tiny)
- **Popularity:** 50 Hugging Face likes · 132,387 recent downloads · licence on record: mit

### ShieldGemma 2B and 9B

**neural-model** · by Google · 2.6B / 9B params · needs about 3 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Gemma terms of use (gated, manual approval) · released 2024-07 · maintained

- **What it does:** Gemma-based classifiers that score text against four harm types (sexually explicit, dangerous content, hate, harassment) with a policy you supply in the prompt.
- **Good at:** Probability-style score per policy and an ONNX path from the community.
- **Weak at:** Gated licence; NaN logits reported when padding is used; not specific to children.
- **What people say:** Hub issues report NaN logits with padding and ask to pass the guideline as a system message and for reasoning outputs.
- **Links:** [Hugging Face](https://huggingface.co/google/shieldgemma-2b)
- **Discussion:** [1](https://huggingface.co/google/shieldgemma-2b/discussions/20) · [2](https://huggingface.co/google/shieldgemma-2b/discussions/19)
- **Popularity:** 145 Hugging Face likes · 2,443 recent downloads · licence on record: gemma

### Sony grooming-risk classifier

**neural-model** · by Sony Interactive Entertainment · 303M (EmbeddingGemma-300M base) params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 per the card (built on a Gemma embedding model, so check Gemma terms) · released 2026-09 · active

- **What it does:** Scores an English conversation (up to 2,048 tokens) for online-grooming risk as a high-recall triage stage before a policy LLM and human review.
- **Good at:** A purpose-built child-safety model that is explicitly designed to sit in front of human review.
- **Weak at:** English only; the card stresses it is not a final decision maker and ships no training code or data.
- **Research note (no link, unverified):** Very new with a handful of downloads; the card's own guidance is to pair it with an LLM and human reviewers and to strip usernames and contact details first.
- **Links:** [Hugging Face](https://huggingface.co/sonyinteractive/grooming-risk-classifier)
- **Family** (as declared on Hugging Face): fine-tuned from [embeddinggemma and Qwen3-VL-Embedding (Frigate semantic search)](../how-people-use-them-app-level-categories/nvr-camera-ai-descriptions.md#embeddinggemma-and-qwen3-vl-embedding-frigate-semantic-search)
- **Popularity:** 3 Hugging Face likes · 33 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The model pairs a sentence encoder with a lightweight classification head, producing a single grooming-risk score in \[0, 1\] for each conversation, where higher values indicate greater risk.” [source](https://huggingface.co/sonyinteractive/grooming-risk-classifier)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Very short, single-message inputs are out of distribution and should not be expected to score reliably.” “The underlying sentence encoder is multilingual, but this classifier's grooming-risk performance has not been validated in other languages.” [source](https://huggingface.co/sonyinteractive/grooming-risk-classifier)

### textdetox and s-nlp toxicity classifiers

**neural-model** · by s-nlp and TextDetox · 125M (RoBERTa) to 560M (XLM-R large) params · needs about 1.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: OpenRAIL++ · released 2022 · maintained

- **What it does:** RoBERTa and multilingual XLM-R toxicity classifiers from the text detoxification community, with a large-scale multilingual v2.
- **Good at:** Multilingual toxicity screening with strong download numbers.
- **Weak at:** OpenRAIL++ use restrictions; not child-specific.
- **Research note (no link, unverified):** The s-nlp RoBERTa classifier has roughly fifty thousand monthly downloads, one of the most used open toxicity checkpoints.
- **Links:** [Hugging Face](https://huggingface.co/s-nlp/roberta_toxicity_classifier)
- **Family** (as declared on Hugging Face): fine-tuned from [FacebookAI/roberta-large](https://huggingface.co/FacebookAI/roberta-large)
- **Popularity:** 76 Hugging Face likes · 46,985 recent downloads · licence on record: openrail++

### WildGuard 7B

**neural-model** · by Allen Institute for AI · 7.2B params · needs about 5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 (gated, accept terms on the Hub) · released 2024-06 · maintained

- **What it does:** Single open moderation model that classifies a prompt as harmful, whether a response is harmful, and whether the response refused.
- **Good at:** Checking both a user request and a model answer, including adversarial jailbreak-style prompts, in one pass.
- **Weak at:** Not tuned for children; English-first; 7B is heavy for a chat sidecar compared with the small guards.
- **Research note (no link, unverified):** Over 200k monthly Hub downloads, a sign it is a common open baseline for safety classification.
- **Links:** [Hugging Face](https://huggingface.co/allenai/wildguard)
- **Popularity:** 79 Hugging Face likes · 207,388 recent downloads · licence on record: apache-2.0

### better-profanity and word lists (LDNOOBW)

**classical-method** · by community · needs about 10 MB of memory (estimate) · runs on cpu, phone, browser, mcu · licence: MIT (better-profanity); CC-BY-4.0 (LDNOOBW lists) · released 2018 · stale

- **What it does:** Rule-based swear-word censoring with leetspeak handling and shared bad-word lists in many languages.
- **Good at:** Microsecond blocking of obvious words with zero model cost; auditable.
- **Weak at:** The Scunthorpe problem (blocking innocent words and names), misses slang and creative evasion, and has no context.
- **What people say:** Hacker News threads on the Scunthorpe problem collect stories of innocent names and places blocked by filters, and on evasion a commenter notes that creative spellings simply replace banned words.
- **Links:** [Repo](https://github.com/snguyenthanh/better_profanity) · [Home](https://github.com/LDNOOBW/List-of-Dirty-Naughty-Obscene-and-Otherwise-Bad-Words)
- **Discussion:** [1](https://news.ycombinator.com/item?id=35553514) · [2](https://news.ycombinator.com/item?id=23929051)
- **Popularity:** 235 GitHub stars · licence on record: MIT
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Any word in wordlist that have non-space separators cannot be recognised, such as s & m, and therefore, it won't be filtered out.” [source](https://github.com/snguyenthanh/better_profanity)
- **Discussions that name it:** [1](https://github.com/snguyenthanh/better_profanity/issues/19) · [2](https://github.com/snguyenthanh/better_profanity/issues/50)

### KoalaAI Text-Moderation

**neural-model** · by KoalaAI · 139M (DeBERTa-v3-small) params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: OpenRAIL · released 2023-10 · stale

- **What it does:** A multi-label classifier over the OpenAI moderation categories (sexual, hate, violence, harassment, self-harm and minors) that you can run locally.
- **Good at:** Category breakdown including sexual content involving minors, small enough for CPU.
- **Weak at:** Score calibration is odd and a security study found derived prompts slipped past it.
- **What people say:** Users say scores sit well below 0.5 even for plainly harmful text and ask how to set a threshold; a researcher reported that systematically rephrased malicious prompts passed more often than the originals.
- **Links:** [Hugging Face](https://huggingface.co/KoalaAI/Text-Moderation)
- **Discussion:** [1](https://huggingface.co/KoalaAI/Text-Moderation/discussions/10) · [2](https://huggingface.co/KoalaAI/Text-Moderation/discussions/11)
- **Popularity:** 99 Hugging Face likes · 22,557 recent downloads · licence on record: openrail
- **How it works, from the project's page** (picked by a model, not rewritten): “This model is a text classification model based on Deberta-v3 that predicts whether a text contains text that could be considered offensive.” [source](https://huggingface.co/KoalaAI/Text-Moderation)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “It's important to remember that this model was only trained on English texts, and may not perform well on non-English inputs.” [source](https://huggingface.co/KoalaAI/Text-Moderation)

### ToxiGen RoBERTa and Facebook Dynabench hate-speech RoBERTa

**neural-model** · by Microsoft (ToxiGen); Meta (Dynabench) · 125M params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: not declared in Hugging Face metadata; check dataset terms · released 2022 · stale

- **What it does:** RoBERTa classifiers aimed at implicit and adversarial hate (ToxiGen) and at adversarially collected hate speech (Dynabench round 4).
- **Good at:** Subtle hate that keyword lists miss.
- **Weak at:** 2022 data and no stated licence; no child-specific coverage.
- **Research note (no link, unverified):** Dynabench's model has tens of thousands of monthly downloads, showing steady use as a hate-speech check.
- **Links:** [Hugging Face](https://huggingface.co/facebook/roberta-hate-speech-dynabench-r4-target)
- **Popularity:** 102 Hugging Face likes · 49,969 recent downloads

### unitary multilingual-toxic-xlm-roberta

**neural-model** · by Unitary AI · ~280M (XLM-RoBERTa base) params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2022-03 · stale

- **What it does:** Multilingual version of the Detoxify classifiers covering several languages with the Jigsaw toxicity labels.
- **Good at:** Toxicity filtering beyond English with a familiar label set.
- **Weak at:** Trained on Jigsaw comments, so it is weak on children's text and newer slang.
- **Research note (no link, unverified):** Around 9k monthly downloads; used as the multilingual extension of Detoxify.
- **Links:** [Hugging Face](https://huggingface.co/unitary/multilingual-toxic-xlm-roberta)
- **Popularity:** 31 Hugging Face likes · 8,506 recent downloads · licence on record: apache-2.0

## Where to watch

- huggingface.co/Roblox
- huggingface.co/ibm-granite
- huggingface.co/Qwen (Qwen3Guard)
- github.com/unitaryai/detoxify
- r/LocalLLaMA and r/MachineLearning moderation threads
- Roblox research tech blog
