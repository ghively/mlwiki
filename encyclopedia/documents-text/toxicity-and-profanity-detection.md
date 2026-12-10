# Toxicity and profanity detection

*Family: [Documents & text](README.md) · 23 entries · maturity: mature · researched 2026-12-02*

Classifies text as toxic, hateful, obscene or threatening (neural classifiers) or matches profane words (word lists and fast matchers), to moderate comments, chats and LLM inputs and outputs.

**Uses:** comment and chat moderation; filtering training data; LLM input and output guardrails; profanity masking in forms and games; measuring toxicity in model outputs

## State of play

Detoxify (unitary toxic-bert and unbiased RoBERTa, trained on Jigsaw data) is still the default open local classifier even though it dates from 2020 to 2022, alongside OpenRAIL-licensed RoBERTa classifiers from the Skoltech group and multilingual XLM-R variants. Google's Perspective API, the de facto standard measurement service, will stop on 2026-12-31, which makes self-hosted models and a 2026 multilingual Detoxify-compatible small model (Horizon Labs) more important. The new centre of gravity is LLM guardrail models (Qwen3Guard, GLiGuard, Llama Guard 3 1B, ShieldGemma, IBM Granite Guardian), which are broader than toxicity and cost more to run. For plain profanity, small rule engines still win on speed and predictability: scikit-learn based alt-profanity-check, better-profanity, obscenity for JavaScript and rustrict for Rust. Open problems are identity-term bias, sarcasm and reclaimed slurs, non-English coverage and licence clarity.

## What's still missing

No permissively licensed, calibrated multilingual toxicity model with documented identity-bias behaviour that replaces Perspective's severity scores; most strong classifiers are OpenRAIL++ or gated, and Detoxify itself is from 2020 to 2022.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [alt-profanity-check and profanity-check](#alt-profanity-check-and-profanity-check) | library | 50 MB | ≤16 GB | cpu | MIT | maintained |
| [cointegrated rubert-tiny-toxicity](#cointegrated-rubert-tiny-toxicity) | neural-model | 50 MB | ≤16 GB | cpu, phone, browser | MIT | maintained |
| [Detoxify (toxic-bert, unbiased-toxic-roberta, multilingual)](#detoxify-toxic-bert-unbiased-toxic-roberta-multilingual) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | maintained |
| [GLiGuard-300M](#gliguard-300m) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | active |
| [gpt-oss-safeguard-20b](#gpt-oss-safeguard-20b) | neural-model | 25.1 GB | 32 GB class | nvidia, apple | Apache-2.0 | active |
| [Horizon-Labs multilingual-toxicity (small and base)](#horizon-labs-multilingual-toxicity-small-and-base) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | active |
| [IBM Granite Guardian 3.2 3B-A800M](#ibm-granite-guardian-32-3b-a800m) | neural-model | 2.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [IBM granite-guardian-hap-125m](#ibm-granite-guardian-hap-125m) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [IBM granite-guardian-hap-38m](#ibm-granite-guardian-hap-38m) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | maintained |
| [Japanese toxicity classifiers (tsubu-ai ModernBERT-ja 70m and 130m, japan-opendata ja-toxicity-guard)](#japanese-toxicity-classifiers-tsubu-ai-modernbert-ja-70m-and-130m-japan-opendata-ja-toxicity-guard) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple | OpenRAIL++ (tsubu-ai); Apache-2.0 (japan-opendata) | active |
| [KoalaAI Text-Moderation](#koalaai-text-moderation) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple | OpenRAIL | maintained |
| [LDNOOBW and Surge profanity word lists](#ldnoobw-and-surge-profanity-word-lists) | classical-method | 10 MB | ≤16 GB | cpu, mcu, browser | CC-BY-4.0 (LDNOOBW) | maintained |
| [Llama Guard 3 1B and ShieldGemma 2B](#llama-guard-3-1b-and-shieldgemma-2b) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, apple, phone | Llama 3.2 licence (gated) and Gemma terms (gated) | maintained |
| [obscenity (Node.js) and rustrict (Rust)](#obscenity-nodejs-and-rustrict-rust) | library | 50 MB | ≤16 GB | cpu, browser, phone | MIT | active |
| [Qwen3Guard (Gen 0.6B, 4B and Stream 0.6B)](#qwen3guard-gen-06b-4b-and-stream-06b) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia, apple, amd | Apache-2.0 | active |
| [Roblox voice-safety-classifier (v1 to v3)](#roblox-voice-safety-classifier-v1-to-v3) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu | Apache-2.0 (v3) | active |
| [s-nlp roberta_toxicity_classifier and textdetox classifiers](#s-nlp-roberta_toxicity_classifier-and-textdetox-classifiers) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple | OpenRAIL++ (use restrictions apply) | maintained |
| [Tamarillo toxicity-safety-guard (tiny-en, small, base)](#tamarillo-toxicity-safety-guard-tiny-en-small-base) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [unitary multilingual-toxic-xlm-roberta and citizenlab multilingual DistilBERT](#unitary-multilingual-toxic-xlm-roberta-and-citizenlab-multilingual-distilbert) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 (unitary); CitizenLab undeclared on the Hub | maintained |
| [better_profanity](#better_profanity) | library | 50 MB | ≤16 GB | cpu | MIT | stale |
| [Hate-speech and offensive-language classifiers (facebook, cardiffnlp, HateXplain, ToxiGen)](#hate-speech-and-offensive-language-classifiers-facebook-cardiffnlp-hatexplain-toxigen) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | varies: Apache-2.0 for HateXplain, others undeclared | stale |
| [Intel toxic-prompt-roberta and lmsys toxicchat-t5-large](#intel-toxic-prompt-roberta-and-lmsys-toxicchat-t5-large) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | MIT and Apache-2.0 | stale |
| [martin-ha toxic-comment-model and gravitee bert-tiny, mini, small toxicity](#martin-ha-toxic-comment-model-and-gravitee-bert-tiny-mini-small-toxicity) | neural-model | 0.1 GB | ≤16 GB | cpu, phone, browser | undeclared (martin-ha); OpenRAIL++ (gravitee) | stale |

## Entries

### alt-profanity-check and profanity-check

**library** · by community (dimitrismistriotis; Victor Zhou) · linear SVM on bag-of-words (under 1 MB) params · needs about 50 MB of memory (estimate) · runs on cpu · licence: MIT · released 2018-12 · maintained

- **What it does:** scikit-learn linear SVM trained on about 200k labelled offensive and clean strings to score whether text is offensive; alt-profanity-check is the maintained drop-in for the original.
- **Good at:** Thousands of checks per second on CPU, no GPU, easy install.
- **Weak at:** Word-level model, weak on context, obfuscation and non-English; the original is stale since 2024-07.
- **What people say:** Users say the built-in training data is poor, flagging mild words like 'lame' and 'slow' and polite disagreement as offensive. Others hit ImportError on sklearn.externals joblib and a hashlib.file_digest error when running the training script.
- **Links:** [Repo](https://github.com/dimitrismistriotis/alt-profanity-check) · [Home](https://github.com/vzhou842/profanity-check)
- **Discussion:** [1](https://github.com/dimitrismistriotis/alt-profanity-check/issues/12) · [2](https://github.com/dimitrismistriotis/alt-profanity-check/issues/35) · [3](https://github.com/dimitrismistriotis/alt-profanity-check/pull/27)
- **Popularity:** 93 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/dimitrismistriotis/alt-profanity-check/pull/36) · [2](https://github.com/dimitrismistriotis/alt-profanity-check/issues/28)

### cointegrated rubert-tiny-toxicity

**neural-model** · by David Dale (cointegrated) · 12M params · needs about 50 MB of memory (estimate) · runs on cpu, phone, browser · licence: MIT · released 2022-03 · maintained

- **What it does:** Tiny Russian toxicity classifier based on rubert-tiny.
- **Good at:** Extremely small and fast; one of the most downloaded toxicity models on the Hub.
- **Weak at:** Russian only.
- **Research note (no link, unverified):** Over a hundred thousand downloads, showing demand for tiny classifiers.
- **Links:** [Hugging Face](https://huggingface.co/cointegrated/rubert-tiny-toxicity)
- **Family** (as declared on Hugging Face): fine-tuned from [cointegrated/rubert-tiny](https://huggingface.co/cointegrated/rubert-tiny)
- **Popularity:** 50 Hugging Face likes · 132,387 recent downloads · licence on record: mit
- **When to use it, from the project's page** (picked by a model, not rewritten): “This is the cointegrated/rubert-tiny model fine-tuned for classification of toxicity and inappropriateness for short informal Russian texts, such as comments in social networks.” [source](https://huggingface.co/cointegrated/rubert-tiny-toxicity)

### Detoxify (toxic-bert, unbiased-toxic-roberta, multilingual)

**neural-model** · by Unitary · 110M to 280M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2020 · maintained

- **What it does:** Jigsaw-trained multi-label classifiers (toxicity, severe toxicity, obscene, threat, insult, identity attack, sexual explicit) with original, unbiased and multilingual variants.
- **Good at:** Drop-in local alternative to hosted toxicity scoring; many ONNX and Transformers.js ports.
- **Weak at:** Max 512 tokens so long text must be chunked; trained on English comment-section data; identity-term bias is documented.
- **What people say:** Issue threads show people asking how to handle long text (take the max score over chunks) and asking Unitary to state the Apache licence on the Hub card, which they confirmed. The repo is still pushed in 2026-11.
- **Links:** [Hugging Face](https://huggingface.co/unitary/toxic-bert) · [Repo](https://github.com/unitaryai/detoxify)
- **Discussion:** [1](https://github.com/unitaryai/detoxify/issues/46) · [2](https://github.com/unitaryai/detoxify/issues/87)
- **Popularity:** 1,322 GitHub stars · 231 Hugging Face likes · 87,555 recent downloads · licence on record: apache-2.0

### GLiGuard-300M

**neural-model** · by Fastino · 0.21B (GLiNER-style encoder) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2026-05 · active

- **What it does:** Compact schema-conditioned encoder for LLM guardrails: you give a policy or label schema and it classifies prompts and responses in one pass instead of generating reasons.
- **Good at:** Fast, small guardrail with user-defined categories; ONNX builds exist.
- **Weak at:** Classifies but does not explain; very new.
- **What people say:** Hacker News posted the launch blog as a much faster guardrail from the makers of GLiNER; community ONNX and Korean variants followed.
- **Links:** [Hugging Face](https://huggingface.co/fastino/gliguard-LLMGuardrails-300M)
- **Family** (as declared on Hugging Face): fine-tuned from [GLiNER2 and GLiNER2.5](../documents-text/keyword-and-keyphrase-extraction.md#gliner2-and-gliner25)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48112544)
- **Popularity:** 94 Hugging Face likes · 3,285 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “GLiGuard is a compact, encoder-based guardrail model for LLM safety moderation built on the GLiNER2 interface.” “Instead of generating moderation verdicts autoregressively, it treats safety as structured classification: you provide task names and candidate labels at inference time, and the model scores all requested moderation tasks in a single bidirectional encoder pass.” [source](https://huggingface.co/fastino/gliguard-LLMGuardrails-300M)
- **When to use it, from the project's page** (picked by a model, not rewritten): “The released checkpoint, fastino/gliguard-LLMGuardrails-300M, is a 0.3B-parameter model designed for fast local inference.” [source](https://huggingface.co/fastino/gliguard-LLMGuardrails-300M)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “This model is a classifier, not a replacement for a full safety policy.” “The model may still miss subtle, contextual, multilingual, or highly novel attack patterns.” [source](https://huggingface.co/fastino/gliguard-LLMGuardrails-300M)

### gpt-oss-safeguard-20b

**neural-model** · by OpenAI · 21B total, 3.6B active params · needs about 25.1 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2025-09 · active

- **What it does:** Safety reasoning model built on gpt-oss that classifies text against a written policy supplied in the prompt. It returns its reasoning along with the decision.
- **Good at:** Custom policies without retraining, so one model can cover different moderation rules. Reasoning effort can be set to low, medium or high.
- **Weak at:** Generation-based, so it is slower than a small encoder classifier. It only works with the harmony response format, and its reasoning output is meant for developers and safety practitioners.
- **What people say:** One commenter says they use it for some tasks, and expects it could see wide use given its low price.
- **Links:** [Hugging Face](https://huggingface.co/openai/gpt-oss-safeguard-20b) · [Paper](https://arxiv.org/abs/2508.10925)
- **Family** (as declared on Hugging Face): fine-tuned from [gpt-oss-20b as a local agent model](../agents-safety/local-coding-agent-harnesses-and-chat-template-compatibility-openhands.md#gpt-oss-20b-as-a-local-agent-model)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49819683)
- **Popularity:** 284 Hugging Face likes · 49,316 recent downloads · licence on record: apache-2.0

### Horizon-Labs multilingual-toxicity (small and base)

**neural-model** · by Horizon Labs · 141M and 310M (mmBERT) params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** Detoxify-style seven-label multi-label classifier covering English plus 33 languages, trained on Civil Comments (CC0) and translations, with ONNX for CPU and the browser.
- **Good at:** Multilingual Detoxify-compatible labels under a permissive licence.
- **Weak at:** Non-English scores run lower than English so thresholds need tuning; very new.
- **Research note (no link, unverified):** Card advises tuning thresholds per platform and lowering them for non-English content.
- **Links:** [Hugging Face](https://huggingface.co/Horizon-Labs/multilingual-toxicity-small)
- **Family** (as declared on Hugging Face): quantized from [jhu-clsp/mmBERT-small](https://huggingface.co/jhu-clsp/mmBERT-small)
- **Popularity:** 1,383 recent downloads · licence on record: apache-2.0

### IBM Granite Guardian 3.2 3B-A800M

**neural-model** · by IBM · 3B MoE (800M active) params · needs about 2.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-02 · maintained

- **What it does:** Mixture-of-experts guardrail model detecting harm, jailbreak and RAG risks in prompts and responses.
- **Good at:** Low active-parameter cost with a permissive licence.
- **Weak at:** Harm taxonomy rather than plain toxicity scores.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-guardian-3.2-3b-a800m)
- **Family** (as declared on Hugging Face): superseded by [Granite Guardian 3.3 8B](../tiny-tinyml-on-device/tiny-jailbreak-guard-classifiers.md#granite-guardian-33-8b)
- **Popularity:** 9 Hugging Face likes · 3,820 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Granite Guardian 3.2 3B-A800M is a fine-tuned Granite 3.2 3B-A800M instruct model designed to detect risks in prompts and responses.” [source](https://huggingface.co/ibm-granite/granite-guardian-3.2-3b-a800m)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The model is only trained and tested on English data.” [source](https://huggingface.co/ibm-granite/granite-guardian-3.2-3b-a800m)

### IBM granite-guardian-hap-125m

**neural-model** · by IBM · 125M params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-09 · maintained

- **What it does:** Small encoder that flags hate, abuse and profanity (HAP) in text, from IBM's Granite Guardian safety family.
- **Good at:** Permissive licence and enterprise-grade provenance for a tiny HAP filter.
- **Weak at:** English; encoder only, no reasons.
- **Research note (no link, unverified):** A few thousand downloads.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-guardian-hap-125m)
- **Popularity:** 29 Hugging Face likes · 3,528 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “This model operates on chunks of texts and provides a score indicating the presence of hate speech, abuse, or profanity.” [source](https://huggingface.co/ibm-granite/granite-guardian-hap-125m)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “However, the efficacy of the model can be limited by several factors: the potential inability to capture nuanced meanings or the risk of false positives or negatives on text that is dissimilar to the training data.” [source](https://huggingface.co/ibm-granite/granite-guardian-hap-125m)

### IBM granite-guardian-hap-38m

**neural-model** · by IBM · 38M params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2024-09 · maintained

- **What it does:** Smallest of IBM's hate, abuse and profanity (HAP) encoders; ONNX conversions exist for the browser.
- **Good at:** Very fast CPU filter for pre-filtering model inputs and outputs.
- **Weak at:** English focus; coarse binary decision.
- **Research note (no link, unverified):** Hub likes exceed the 125m sibling, suggesting people choose it when latency matters.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-guardian-hap-38m)
- **Popularity:** 48 Hugging Face likes · 2,002 recent downloads · licence on record: apache-2.0

### Japanese toxicity classifiers (tsubu-ai ModernBERT-ja 70m and 130m, japan-opendata ja-toxicity-guard)

**neural-model** · by community · 70M to 130M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: OpenRAIL++ (tsubu-ai); Apache-2.0 (japan-opendata) · released 2026-11 · active

- **What it does:** Fresh Japanese-language toxicity encoders fine-tuned from ModernBERT-ja and Tohoku BERT.
- **Good at:** Fills a gap for Japanese moderation on CPU.
- **Weak at:** Brand new, near-zero downloads, no independent reports.
- **Research note (no link, unverified):** Listed so the category is visibly covered for Japanese.
- **Links:** [Hugging Face](https://huggingface.co/tsubu-ai/modernbert-ja-130m-toxicity)
- **Family** (as declared on Hugging Face): quantized from [ModernBERT-ja (SB Intuitions)](../documents-text/encoder-base-models.md#modernbert-ja-sb-intuitions)
- **Popularity:** 157 recent downloads · licence on record: openrail++
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Expect errors on slang, sarcasm, and domains not in the data (gaming chat, code, etc.).” “Use human review for high-stakes moderation.” [source](https://huggingface.co/tsubu-ai/modernbert-ja-130m-toxicity)

### KoalaAI Text-Moderation

**neural-model** · by KoalaAI (community) · 139M params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: OpenRAIL · released 2023-10 · maintained

- **What it does:** DeBERTa-v3 classifier that labels text with OpenAI-moderation-style categories (sexual, hate, violence, harassment, self-harm, minors, graphic violence) or OK.
- **Good at:** Multi-category output rather than one toxic score; small enough for CPU.
- **Weak at:** English only per its card; trained on a limited moderation dataset.
- **Research note (no link, unverified):** Popular by Hub likes for a self-hosted moderation endpoint; the card itself warns it was trained on English only.
- **Links:** [Hugging Face](https://huggingface.co/KoalaAI/Text-Moderation)
- **Popularity:** 99 Hugging Face likes · 22,557 recent downloads · licence on record: openrail

### LDNOOBW and Surge profanity word lists

**classical-method** · by community and Surge AI · n/a (data) params · needs about 10 MB of memory (estimate) · runs on cpu, mcu, browser · licence: CC-BY-4.0 (LDNOOBW) · released 2012 · maintained

- **What it does:** Multilingual lists of dirty, naughty, obscene and otherwise bad words used by many profanity filters as their dictionary.
- **Good at:** Free, multilingual raw material for any filter.
- **Weak at:** Lists over-block and miss evolving slang; no context.
- **What people say:** Contributors keep adding words, including French and German entries, and one contributor reformatted the flat word files into a format that is easier to use. Some users asked for an explicit license file for the list.
- **Links:** [Repo](https://github.com/LDNOOBW/List-of-Dirty-Naughty-Obscene-and-Otherwise-Bad-Words)
- **Discussion:** [1](https://github.com/LDNOOBW/List-of-Dirty-Naughty-Obscene-and-Otherwise-Bad-Words/pull/22) · [2](https://github.com/LDNOOBW/List-of-Dirty-Naughty-Obscene-and-Otherwise-Bad-Words/issues/5) · [3](https://github.com/LDNOOBW/List-of-Dirty-Naughty-Obscene-and-Otherwise-Bad-Words/pull/115)
- **Popularity:** 3,488 GitHub stars · licence on record: CC-BY-4.0
- **Discussions that name it:** [1](https://github.com/LDNOOBW/List-of-Dirty-Naughty-Obscene-and-Otherwise-Bad-Words/pull/116) · [2](https://github.com/LDNOOBW/List-of-Dirty-Naughty-Obscene-and-Otherwise-Bad-Words/issues/156) · [3](https://github.com/LDNOOBW/List-of-Dirty-Naughty-Obscene-and-Otherwise-Bad-Words/pull/223)

### Llama Guard 3 1B and ShieldGemma 2B

**neural-model** · by Meta and Google · 1.5B and 2.6B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Llama 3.2 licence (gated) and Gemma terms (gated) · released 2024-07 · maintained

- **What it does:** Small safety classifiers that judge whether a conversation turn violates a configurable harm policy.
- **Good at:** Mainstream, well-tested guardrails that fit on small devices.
- **Weak at:** Gated and licence-restricted; categories are harm policies, not profanity.
- **Research note (no link, unverified):** Llama Guard 3 1B has over a hundred thousand downloads.
- **Links:** [Hugging Face](https://huggingface.co/meta-llama/Llama-Guard-3-1B)
- **Popularity:** 158 Hugging Face likes · 147,686 recent downloads · licence on record: llama3.2

### obscenity (Node.js) and rustrict (Rust)

**library** · by jo3-l and finnbear · n/a (rule engines) params · needs about 50 MB of memory (estimate) · runs on cpu, browser, phone · licence: MIT · released 2020 · active

- **What it does:** Robust profanity matchers with transformers for leetspeak, spacing tricks and confusables; rustrict adds context-aware severity.
- **Good at:** Fast, obfuscation-resistant matching in server or game code.
- **Weak at:** Primarily English; rules need maintenance.
- **What people say:** A GitHub issue reports that the Node obscenity matcher flagged a math expression as a bad word, a false positive from its matching rules.
- **Links:** [Repo](https://github.com/jo3-l/obscenity) · [Home](https://github.com/finnbear/rustrict)
- **Discussion:** [1](https://github.com/jo3-l/obscenity/issues/94)
- **Popularity:** 193 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/jo3-l/obscenity/pull/51)

### Qwen3Guard (Gen 0.6B, 4B and Stream 0.6B)

**neural-model** · by Alibaba Qwen · 0.6B, 4B and 8B (8B Q4 also fits) params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: Apache-2.0 · released 2025-09 · active

- **What it does:** Safety models that label prompts and responses with severity levels and categories; the Stream variant scores tokens as a response streams.
- **Good at:** Multilingual guardrail with GGUF builds and a streaming mode.
- **Weak at:** Broader harm taxonomy rather than a toxicity score; generative so slower than encoders.
- **What people say:** Commenters see Qwen3Guard as useful for enterprise and publicly facing AI applications, for example to stop users from jailbreaking a RAG app. One report notes it can be over-cautious: a deployment using Qwen3Guard-Gen-4B flagged a question about whether communism could succeed in China as "potentially inappropriate."
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3Guard-Gen-0.6B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3 0.6B and 1.7B](../how-people-use-them-app-level-categories/background-task-models-for-chat-apps.md#qwen3-06b-and-17b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45355553) · [2](https://news.ycombinator.com/item?id=47986922)
- **Popularity:** 97 Hugging Face likes · 90,442 recent downloads · licence on record: apache-2.0

### Roblox voice-safety-classifier (v1 to v3)

**neural-model** · by Roblox · ~320M (v3) params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 (v3) · released 2026-05 · active

- **What it does:** Audio classifier fine-tuned from WavLM that flags toxic speech in voice chat directly from audio; ONNX community conversions exist.
- **Good at:** Rare open model for spoken toxicity.
- **Weak at:** Needs audio pipeline; English-centred.
- **Research note (no link, unverified):** Adoption visible only through ONNX re-uploads.
- **Links:** [Hugging Face](https://huggingface.co/Roblox/voice-safety-classifier-v3)
- **Popularity:** 7 Hugging Face likes · 159 recent downloads · licence on record: apache-2.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The maximum supported audio duration is 30s.” [source](https://huggingface.co/Roblox/voice-safety-classifier-v3)

### s-nlp roberta_toxicity_classifier and textdetox classifiers

**neural-model** · by Skoltech NLP (s-nlp) and the TextDetox project · 125M to 560M params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: OpenRAIL++ (use restrictions apply) · released 2022-03 · maintained

- **What it does:** RoBERTa and XLM-R toxicity classifiers trained on Jigsaw-style and multilingual data; the XLM-R-large v2 covers many languages.
- **Good at:** Strong, widely used English and multilingual binary toxicity classification; used by garak for LLM red-teaming.
- **Weak at:** OpenRAIL++ licence restricts some uses; XLM-R-large is heavier.
- **Research note (no link, unverified):** The English RoBERTa has about fifty thousand downloads and a garak-hosted copy, meaning security tooling relies on it.
- **Links:** [Hugging Face](https://huggingface.co/s-nlp/roberta_toxicity_classifier)
- **Family** (as declared on Hugging Face): fine-tuned from [FacebookAI/roberta-large](https://huggingface.co/FacebookAI/roberta-large)
- **Popularity:** 76 Hugging Face likes · 46,985 recent downloads · licence on record: openrail++

### Tamarillo toxicity-safety-guard (tiny-en, small, base)

**neural-model** · by Tamarillo (community) · ~140M (small, on mmBERT-small) params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** Toxicity and safety classifiers in three sizes; the small one is built on the multilingual mmBERT-small encoder.
- **Good at:** Size ladder lets you pick CPU-friendly speed.
- **Weak at:** New and unreviewed.
- **Research note (no link, unverified):** early-stage.
- **Links:** [Hugging Face](https://huggingface.co/Tamarillo/toxicity-safety-guard-small)
- **Family** (as declared on Hugging Face): quantized from [jhu-clsp/mmBERT-small](https://huggingface.co/jhu-clsp/mmBERT-small)
- **Popularity:** 63 recent downloads · licence on record: apache-2.0

### unitary multilingual-toxic-xlm-roberta and citizenlab multilingual DistilBERT

**neural-model** · by Unitary / CitizenLab · ~280M (XLM-R base) and ~135M params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 (unitary); CitizenLab undeclared on the Hub · released 2022-03 · maintained

- **What it does:** Older multilingual toxicity classifiers; the DistilBERT one has ONNX exports (gravitee, onnx-community) for browser and edge use.
- **Good at:** Multilingual coverage on a small footprint.
- **Weak at:** Dated training data; newer small multilingual models (Horizon-Labs) exist.
- **Research note (no link, unverified):** Still downloaded in the thousands per month via ONNX re-uploads.
- **Links:** [Hugging Face](https://huggingface.co/unitary/multilingual-toxic-xlm-roberta)
- **Popularity:** 31 Hugging Face likes · 8,506 recent downloads · licence on record: apache-2.0

### better_profanity

**library** · by community (snguyenthanh) · n/a (word list) params · needs about 50 MB of memory (estimate) · runs on cpu · licence: MIT · released 2018-11 · stale

- **What it does:** Fast Python profanity censoring with leetspeak and unicode variant handling from a word list.
- **Good at:** Predictable word-list behaviour and masking.
- **Weak at:** List-based false positives (the Scunthorpe problem); last push 2024-05.
- **What people say:** Users ask for faster alternatives when checking very large datasets, since per-row checking took days on a million-row frame. Others ask how to change the library's internals, such as the replacement function, by monkeypatching it. One Discord bot thread reports an error when the library is used in an auto-moderation cog.
- **Links:** [Repo](https://github.com/snguyenthanh/better_profanity)
- **Discussion:** [1](https://stackoverflow.com/questions/73630207) · [2](https://stackoverflow.com/questions/75221569) · [3](https://stackoverflow.com/questions/68795507)
- **Popularity:** 235 GitHub stars · licence on record: MIT
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Any word in wordlist that have non-space separators cannot be recognised, such as s & m, and therefore, it won't be filtered out.” [source](https://github.com/snguyenthanh/better_profanity)
- **Discussions that name it:** [1](https://github.com/snguyenthanh/better_profanity/issues/19) · [2](https://github.com/snguyenthanh/better_profanity/issues/50)

### Hate-speech and offensive-language classifiers (facebook, cardiffnlp, HateXplain, ToxiGen)

**neural-model** · by Meta, Cardiff NLP, CNERG, Microsoft and others · 110M to 125M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: varies: Apache-2.0 for HateXplain, others undeclared · released 2022-03 · stale

- **What it does:** RoBERTa and BERT classifiers for hate speech (Dynabench), offensive tweets (TweetEval), explained hate speech (HateXplain with rationales) and implicit hate (ToxiGen).
- **Good at:** Covering hate and offensive categories that plain toxicity models miss; each has an open dataset behind it.
- **Weak at:** Trained on specific platforms and eras; mixed licences.
- **Research note (no link, unverified):** The Dynabench RoBERTa has about fifty thousand downloads.
- **Links:** [Hugging Face](https://huggingface.co/facebook/roberta-hate-speech-dynabench-r4-target)
- **Popularity:** 102 Hugging Face likes · 49,969 recent downloads

### Intel toxic-prompt-roberta and lmsys toxicchat-t5-large

**neural-model** · by Intel and LMSYS · 125M and 740M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT and Apache-2.0 · released 2024-01 · stale

- **What it does:** Classifiers trained on real user-to-LLM chats (ToxicChat) rather than comments, aimed at moderating prompts.
- **Good at:** Prompt-style toxicity and jailbreak-adjacent text, with open licences.
- **Weak at:** Small download counts; narrower than guard models.
- **What people say:** One thread reports that the model card rendered incorrectly, and the maintainers say a later pull request fixed it.
- **Links:** [Hugging Face](https://huggingface.co/Intel/toxic-prompt-roberta)
- **Family** (as declared on Hugging Face): quantized from [RoBERTa (base, large)](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#roberta-base-large)
- **Discussion:** [1](https://huggingface.co/Intel/toxic-prompt-roberta/discussions/3)
- **Popularity:** 12 Hugging Face likes · 179 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “Toxic Prompt RoBERTa 1.0 is a text classification model that can be used as a guardrail to protect against toxic prompts and responses in conversational AI systems.” [source](https://huggingface.co/Intel/toxic-prompt-roberta)

### martin-ha toxic-comment-model and gravitee bert-tiny, mini, small toxicity

**neural-model** · by community and Gravitee · 4M to 70M params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser · licence: undeclared (martin-ha); OpenRAIL++ (gravitee) · released 2022-03 · stale

- **What it does:** DistilBERT and tiny BERT variants for toxic comment detection, including Gravitee's size ladder for gateways.
- **Good at:** Very cheap CPU toxicity checks.
- **Weak at:** Lower accuracy and undocumented bias behaviour; martin-ha has no licence stated.
- **Research note (no link, unverified):** The martin-ha model has the most downloads of any toxicity classifier on the Hub, which suggests most people grab the first small model they find.
- **Links:** [Hugging Face](https://huggingface.co/martin-ha/toxic-comment-model)
- **Popularity:** 70 Hugging Face likes · 196,142 recent downloads

## Where to watch

- Google Jigsaw Perspective API shutdown notice (service ends 2026-12-31)
- huggingface.co/unitary, s-nlp, textdetox, Horizon-Labs
- github.com/fastino-ai (GLiGuard)
- garak-llm on the Hub
- r/MachineLearning and r/LocalLLaMA (not directly readable by)
