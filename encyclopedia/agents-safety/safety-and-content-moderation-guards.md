# Safety and content-moderation guards

*Family: [Agents & safety](README.md) · 27 entries · maturity: moving-fast · researched 2026-12-02*

Small classifiers and judge models that label prompts and model replies as safe or unsafe (hate, violence, sexual content, self-harm, crime and so on), either against a fixed category list or a policy you write.

**Uses:** Moderate user input and chatbot output on-device or on a private box; Screen images and image-edit prompts; Stream-check tokens while a model is still generating; Enforce a company-specific content policy written in plain text; First-layer filter before an expensive judge

## State of play

Two design families coexist. Fixed-taxonomy guards (Llama Guard, ShieldGemma, Qwen3Guard, WildGuard, SGuard, Nemotron Safety Guard) return a category list, while policy-following guards (gpt-oss-safeguard, Shieldstral, Nemotron 3.5 Content Safety, Granite Guardian's custom criteria) judge against a policy you hand them at inference time. Qwen3Guard (0.6B to 8B, Apache-2.0, 119 languages, plus a token-level Stream variant) and the 2026 releases Shieldstral 3B and Nemotron 3.5 Content Safety 4B are the new reference points; Llama Guard 4 at 12B is the biggest the catalogue can host and only when quantized. Independent comparisons find the larger guards are conservative (few false alarms, many misses) and that results depend heavily on thresholds and on the policy text. Multilingual quality outside high-resource languages is still weak, which is why regional guards (SEA-LION, PolyGuard, Turkish and Korean fine-tunes) keep appearing. Tiny encoders (Granite HAP, toxic-bert, Model2Vec classifiers) still do a lot of real-world work as first-line filters, and researchers have shown even a 4B generative judge can be pushed to a safe verdict with an optimised suffix, so none of these is a hard boundary.

## What's still missing

No open guard is robust to adaptive attacks, multilingual quality outside major languages is thin, and there is still no small open model that judges full multi-turn agent trajectories for safety. Nothing open is built to approve or block a single agent action (for example one shell command); guard models, including Granite Guardian's custom-criteria mode, are the nearest substitutes and only the authors' own tests exist for that use. Llama Guard 3 and 4 ship under Meta community licences and ShieldGemma under Gemma terms (all gated), so Qwen3Guard and Granite Guardian are the plain Apache-2.0 options. Nothing open was found that is built to stop instructions hidden in that text from steering a small model, and one security-triage model card reported that a further training round for prompt-injection resistance did not help at its size and that defence stays outside the model.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Detoxify / toxic-bert](#detoxify--toxic-bert) | library | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [Gemma-SEA-LION-Guard v2 (E2B / E4B / 31B)](#gemma-sea-lion-guard-v2-e2b--e4b--31b) | neural-model | 3 GB | ≤16 GB | nvidia, apple, cpu | MIT | active |
| [GLiNER Guard (omni)](#gliner-guard-omni) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [gpt-oss-safeguard-20b](#gpt-oss-safeguard-20b) | neural-model | 13 GB | ≤16 GB | nvidia, apple, amd, cpu | Apache-2.0 | maintained |
| [Granite Guardian 4.1 (8B)](#granite-guardian-41-8b) | neural-model | 5.5 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [Granite Guardian HAP (38M and 125M)](#granite-guardian-hap-38m-and-125m) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, browser | Apache-2.0 | maintained |
| [Guardrails AI](#guardrails-ai) | library | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [Image NSFW classifiers (Falconsai ViT, Marqo 384, NCII prompt guards)](#image-nsfw-classifiers-falconsai-vit-marqo-384-ncii-prompt-guards) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, browser, phone | Apache-2.0 (images) / MIT (NCII guard v0.1) | active |
| [Llama Guard 4 (12B)](#llama-guard-4-12b) | neural-model | 8 GB | ≤16 GB | nvidia, amd, apple | Llama 4 Community License (gated) | maintained |
| [Llama-3.1-Nemotron-Safety-Guard-8B v3 and NemoGuard 8B (content safety, topic control)](#llama-31-nemotron-safety-guard-8b-v3-and-nemoguard-8b-content-safety-topic-control) | neural-model | 5.5 GB | ≤16 GB | nvidia, apple, cpu | NVIDIA Open Model License plus Llama 3.1 terms | maintained |
| [Llama-Guard-4-12B (bf16)](#llama-guard-4-12b-bf16) | neural-model | 25 GB | 32 GB class | nvidia, apple, amd | Llama 4 community licence | active |
| [Model2Vec guard classifiers (enguard tiny-guard family)](#model2vec-guard-classifiers-enguard-tiny-guard-family) | classical-method | 50 MB | ≤16 GB | cpu, browser, mcu | MIT | maintained |
| [NeMo Guardrails](#nemo-guardrails) | library | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [Nemotron 3.5 Content Safety (4B)](#nemotron-35-content-safety-4b) | neural-model | 3.5 GB | ≤16 GB | nvidia, apple, cpu | NVIDIA open model licence plus Gemma terms from the base | active |
| [PolyGuard (Qwen-Smol 0.5B and Qwen 7B)](#polyguard-qwen-smol-05b-and-qwen-7b) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-4.0 | maintained |
| [Qwen3Guard-Gen (0.6B / 4B / 8B)](#qwen3guard-gen-06b--4b--8b) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, amd, apple, npu | Apache-2.0 | active |
| [Qwen3Guard-Stream (0.6B / 4B / 8B)](#qwen3guard-stream-06b--4b--8b) | neural-model | 1.2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [SGuard-ContentFilter-2B](#sguard-contentfilter-2b) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [ShieldGemma 2 (4B image safety)](#shieldgemma-2-4b-image-safety) | neural-model | 3.5 GB | ≤16 GB | nvidia, apple, cpu | Gemma Terms of Use (gated) | maintained |
| [Shieldstral 1.0 (3B)](#shieldstral-10-3b) | neural-model | 2.8 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [Small toxicity encoders (rubert-tiny-toxicity, s-nlp roberta, textdetox, Horizon-Labs multilingual-toxicity)](#small-toxicity-encoders-rubert-tiny-toxicity-s-nlp-roberta-textdetox-horizon-labs-multilingual-toxicity) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, browser | MIT, OpenRAIL++ and Apache-2.0 depending on model | maintained |
| [WildGuard (7B)](#wildguard-7b) | neural-model | 4.8 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 (gated) | maintained |
| [Granite Guardian 3.x (2B, 3B-A800M MoE, 5B) and Guardian LoRA library](#granite-guardian-3x-2b-3b-a800m-moe-5b-and-guardian-lora-library) | neural-model | 1.8 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | superseded |
| [Llama Guard 3 (1B and 8B)](#llama-guard-3-1b-and-8b) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | Llama 3.2 / Llama 3.1 Community Licences (gated) | superseded |
| [Nemotron Content Safety Reasoning 4B](#nemotron-content-safety-reasoning-4b) | neural-model | 3.5 GB | ≤16 GB | nvidia, apple, cpu | NVIDIA open model licence | superseded |
| [ShieldGemma (2B / 9B)](#shieldgemma-2b--9b) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, amd, apple | Gemma Terms of Use (gated) | stale |
| [ShieldGemma-27B (Q4, approx)](#shieldgemma-27b-q4-approx) | neural-model | 18 GB | 32 GB class | nvidia, apple, amd, cpu | Gemma terms | stale |

## Entries

### Detoxify / toxic-bert

**library** · by Unitary · 110M (BERT), also smaller ALBERT and multilingual XLM-R params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2020 · maintained

- **What it does:** A Python library and set of BERT and RoBERTa toxicity classifiers trained on the Jigsaw comment datasets, scoring toxicity, insult, threat and identity attack.
- **Good at:** Drop-in, widely used, multi-label scores with CPU speed; library refreshed in late 2026.
- **Weak at:** Trained on Wikipedia and social comments, so weak on LLM-style harm and implicit toxicity; English focus.
- **What people say:** Users have hit import errors when loading the models through torch hub. Later changes added offline loading from a local path and installable extras for training.
- **Links:** [Hugging Face](https://huggingface.co/unitary/toxic-bert) · [Repo](https://github.com/unitaryai/detoxify)
- **Discussion:** [1](https://github.com/unitaryai/detoxify/pull/20) · [2](https://github.com/unitaryai/detoxify/pull/39) · [3](https://github.com/unitaryai/detoxify/pull/38)
- **Popularity:** 1,322 GitHub stars · 231 Hugging Face likes · 87,555 recent downloads · licence on record: apache-2.0

### Gemma-SEA-LION-Guard v2 (E2B / E4B / 31B)

**neural-model** · by AI Singapore · E2B (about 5B with embeddings) / E4B / 31B params · needs about 3 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT · released 2026-10 · active

- **What it does:** Gemma 4 based safety guards tuned for Southeast Asian languages and cultural context.
- **Good at:** Regional-language safety judging where English-first guards fail.
- **Weak at:** Niche; the 31B does not fit in 16 GB.
- **What people say:** Regional benchmarks such as RabakBench show broad guard degradation on Singlish, Malay and Tamil, which is the gap this fills.
- **Links:** [Hugging Face](https://huggingface.co/aisingapore/Gemma-SEA-LION-Guard-v2-E2B)
- **Family** (as declared on Hugging Face): fine-tuned from [Gemma 4 E2B / E4B (audio input)](../speech-audio/small-audio-llms-and-speech-to-speech.md#gemma-4-e2b--e4b-audio-input)
- **Discussion:** [1](https://vdf.ai/blog/open-weight-guard-models-on-premises-ai/)
- **Popularity:** 100 recent downloads · licence on record: mit
- **When not to use it, from the project's page** (picked by a model, not rewritten): “However, users must be aware that the model is subject to the limitations common to generative AI, including the potential to hallucinate and produces ungrounded probability.” “Due to these inherent risks, human oversight is advised, and the model’s outputs should not be treated as absolute determinations without secondary verification.” [source](https://huggingface.co/aisingapore/Gemma-SEA-LION-Guard-v2-E2B)

### GLiNER Guard (omni)

**neural-model** · by HiveTrace · 307M params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** A single multilingual encoder that does safety classification, PII detection, adversarial-attack detection and intent or tone analysis in one forward pass, using the GLiNER2 framework.
- **Good at:** Replaces several separate guard models with one CPU-sized encoder.
- **Weak at:** Young; schema-based prompting needs the gliner2 library.
- **Research note (no link, unverified):** Downloads are healthy for a niche model.
- **Links:** [Hugging Face](https://huggingface.co/hivetrace/gliner-guard-omni)
- **Family** (as declared on Hugging Face): fine-tuned from [fastino/gliner2-multi-v1](https://huggingface.co/fastino/gliner2-multi-v1)
- **Popularity:** 25 Hugging Face likes · 6,765 recent downloads · licence on record: apache-2.0

### gpt-oss-safeguard-20b

**neural-model** · by OpenAI with ROOST · 21B total, 3.6B active (MoE) params · needs about 13 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-10 · maintained

- **What it does:** A reasoning model fine-tuned from gpt-oss-20b that reads a policy you write in plain text and judges content against it, explaining its decision.
- **Good at:** Changing the policy without retraining; explainable verdicts; fits in 16 GB in its native MXFP4 form.
- **Weak at:** Slow compared with classifiers; follows whatever policy it is given, so results depend on policy wording; OpenAI says trained classifiers will beat it on a fixed task; the 120B sibling does not fit.
- **What people say:** Independent tests describe it as conservative, with few false alarms but many misses, and OpenAI's own advice is to cascade cheap classifiers before it. Hub users ask for BF16 or NVFP4 weights.
- **Links:** [Hugging Face](https://huggingface.co/openai/gpt-oss-safeguard-20b) · [Home](https://openai.com/index/introducing-gpt-oss-safeguard/)
- **Family** (as declared on Hugging Face): fine-tuned from [gpt-oss-20b as a local agent model](../agents-safety/local-coding-agent-harnesses-and-chat-template-compatibility-openhands.md#gpt-oss-20b-as-a-local-agent-model)
- **Discussion:** [1](https://roost.tools/blog/a-new-milestone-for-open-source-safety-infrastructure-and-transparency/) · [2](https://huggingface.co/openai/gpt-oss-safeguard-20b/discussions/7)
- **Popularity:** 284 Hugging Face likes · 49,316 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49819683) · [2](https://news.ycombinator.com/item?id=48366696)

### Granite Guardian 4.1 (8B)

**neural-model** · by IBM · 8B params · needs about 5.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** An 8B judge that checks harm, jailbreaks, RAG groundedness and relevance, function-call hallucination and any custom criteria you write, with a thinking and a non-thinking mode.
- **Good at:** One model for safety and agent/RAG checks; Apache-2.0; official GGUF; usable as a reward model.
- **Weak at:** English only per its card; heavier than encoder guards.
- **What people say:** Reviewers single it out as the guard that also checks tool calls and groundedness; few forum threads yet.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-guardian-4.1-8b)
- **Family** (as declared on Hugging Face): fine-tuned from [ibm-granite/granite-4.1-8b](https://huggingface.co/ibm-granite/granite-4.1-8b)
- **Discussion:** [1](https://vdf.ai/blog/open-weight-guard-models-on-premises-ai/)
- **Popularity:** 52 Hugging Face likes · 9,601 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Granite Guardian 4.1 8B is a specialized safety model fine-tuned from ibm-granite/granite-4.1-8b, designed to judge if the input prompts and the output responses of an LLM-based system meet specified criteria.” [source](https://huggingface.co/ibm-granite/granite-guardian-4.1-8b)

### Granite Guardian HAP (38M and 125M)

**neural-model** · by IBM · 38M / 125M params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: Apache-2.0 · released 2024-09 · maintained

- **What it does:** Tiny RoBERTa-style English encoders for hate, abuse and profanity detection, designed for bulk filtering and CPU latency.
- **Good at:** Extremely fast, runs on CPU, usable for filtering large text corpora.
- **Weak at:** English only; binary toxic or not.
- **Research note (no link, unverified):** Used as the cheapest layer in pipelines.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-guardian-hap-38m)
- **Popularity:** 48 Hugging Face likes · 2,002 recent downloads · licence on record: apache-2.0

### Guardrails AI

**library** · by Guardrails AI · n/a (validator hub, including small classifier validators) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2023-01 · active

- **What it does:** A Python framework of composable validators (toxicity, PII, injection, structure) that checks and repairs LLM inputs and outputs, with a hub of community validators.
- **Good at:** Structured-output validation plus safety validators in one API.
- **Weak at:** Many validators are thin wrappers around hosted APIs or a model you must supply.
- **Research note (no link, unverified):** Popular and actively released; the hub also hosts a prompt-saturation detector with unusually high download counts.
- **Links:** [Repo](https://github.com/guardrails-ai/guardrails)
- **Popularity:** 7,659 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Guardrails runs Input/Output Guards in your application that detect, quantify and mitigate the presence of specific types of risks.” “Multiple validators can be combined together into Input and Output Guards that intercept the inputs and outputs of LLMs.” [source](https://github.com/guardrails-ai/guardrails)
- **Discussions that name it:** [1](https://github.com/guardrails-ai/guardrails/pull/1223) · [2](https://github.com/guardrails-ai/guardrails/issues/1159)

### Image NSFW classifiers (Falconsai ViT, Marqo 384, NCII prompt guards)

**neural-model** · by Falconsai / Marqo / Hugging Face society team · 5.6M (Marqo) / 86M (Falconsai ViT) / 270M (NCII text guards) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, browser, phone · licence: Apache-2.0 (images) / MIT (NCII guard v0.1) · released 2023-10 · active

- **What it does:** Small image classifiers that flag NSFW pictures, plus a 2026 pair of text classifiers from the Hugging Face society team that flag image-edit prompts asking to undress or sexualise a person.
- **Good at:** Falconsai's ViT is one of the most downloaded safety models on the Hub; Marqo's runs in a few MB on CPU; NCII guards address the new image-editing abuse case.
- **Weak at:** NSFW is subjective; obfuscated NCII prompts still slip past the text guard according to its own sweep.
- **What people say:** Marqo's card warns the model can make mistakes and 'use at your own risk'; the NCII guard card is candid that no default threshold is neutral and gives a per-attack-family breakdown.
- **Links:** [Hugging Face](https://huggingface.co/Falconsai/nsfw_image_detection)
- **Discussion:** [1](https://huggingface.co/hfmlsoc/ncii-guard-v02)
- **Popularity:** 1,197 Hugging Face likes · 1,432,794 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “NSFW Image Classification: The primary intended use of this model is for the classification of NSFW (Not Safe for Work) images.” [source](https://huggingface.co/Falconsai/nsfw_image_detection)

### Llama Guard 4 (12B)

**neural-model** · by Meta · 12B params · needs about 8 GB of memory (estimate) · runs on nvidia, amd, apple · licence: Llama 4 Community License (gated) · released 2025-04 · maintained

- **What it does:** A natively multimodal guard that classifies text and images in prompts and responses across 14 hazard categories, pruned from a Llama 4 model.
- **Good at:** Single model for text and image moderation; few false positives per reviewers.
- **Weak at:** Needs quantization to fit in 16 GB; lists only eight languages; gated; newer guards beat it in third-party tests.
- **What people say:** The Hub thread list is dominated by people whose access requests were rejected, plus questions about running the example. Comparisons describe it as conservative.
- **Links:** [Hugging Face](https://huggingface.co/meta-llama/Llama-Guard-4-12B)
- **Discussion:** [1](https://huggingface.co/meta-llama/Llama-Guard-4-12B/discussions/23) · [2](https://vdf.ai/blog/open-weight-guard-models-on-premises-ai/)
- **Popularity:** 141 Hugging Face likes · 169,163 recent downloads · licence on record: other

### Llama-3.1-Nemotron-Safety-Guard-8B v3 and NemoGuard 8B (content safety, topic control)

**neural-model** · by NVIDIA · 8B params · needs about 5.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: NVIDIA Open Model License plus Llama 3.1 terms · released 2025-08 · maintained

- **What it does:** Llama 3.1 8B LoRA-tuned guards: v3 covers 23 safety categories across nine languages, and the NemoGuard 8B pair covers content safety and topic control (keeping a bot on-subject) for NeMo Guardrails.
- **Good at:** Culturally aware multilingual labelling; topic-control model is a rare open option for dialogue boundaries.
- **Weak at:** Two stacked licences; fixed categories; 8B is the practical floor.
- **What people say:** Download volume is mostly through third-party FP8 and NVFP4 merges; limited discussion.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/Llama-3.1-Nemotron-Safety-Guard-8B-v3)
- **Family** (as declared on Hugging Face): fine-tuned from [Llama 3.1 8B Instruct](../general-purpose-local-llms/general-purpose-small-chat-and-reasoning-llms-1-14b.md#llama-31-8b-instruct)
- **Discussion:** [1](https://vdf.ai/blog/open-weight-guard-models-on-premises-ai/)
- **Popularity:** 27 Hugging Face likes · 9,188 recent downloads · licence on record: other

### Llama-Guard-4-12B (bf16)

**neural-model** · by Meta · 12B params · needs about 25 GB of memory (estimate) · runs on nvidia, apple, amd · licence: Llama 4 community licence · released 2025-04 · active

- **What it does:** Multimodal safety classifier for prompts and responses.
- **Good at:** Image + text moderation in one model; 24 GB bf16 (a w4a16 quant exists, ~8 GB, under band).
- **Weak at:** Large for a classifier; licence restrictions.
- **What people say:** Several threads report errors running Llama Guard 4 with vLLM and with transformers, including a ZeroDivisionError and a TypeError in the cache code, and one thread says a specific preview build of transformers got the example running. Users ask how to apply custom safety categories, since the category-passing method used with the earlier Llama Guard 3 appears to no longer work as expected. One thread asks whether it can classify image-only inputs, and maintainers say it is not meant for that.
- **Links:** [Hugging Face](https://huggingface.co/meta-llama/Llama-Guard-4-12B)
- **Discussion:** [1](https://huggingface.co/meta-llama/Llama-Guard-4-12B/discussions/14) · [2](https://huggingface.co/meta-llama/Llama-Guard-4-12B/discussions/17) · [3](https://huggingface.co/meta-llama/Llama-Guard-4-12B/discussions/21) · [4](https://huggingface.co/meta-llama/Llama-Guard-4-12B/discussions/15)
- **Popularity:** 141 Hugging Face likes · 169,163 recent downloads · licence on record: other

### Model2Vec guard classifiers (enguard tiny-guard family)

**classical-method** · by community (enguard) · 2M to 128M static embeddings plus a linear head params · needs about 50 MB of memory (estimate) · runs on cpu, browser, mcu · licence: MIT · released 2025-11 · maintained

- **What it does:** Binary moderation classifiers built on Model2Vec static embeddings (no transformer forward pass), one per category such as sexual content or prompt safety.
- **Good at:** Microsecond-to-millisecond CPU inference; tiny enough for embedded or edge use; tuned for precision.
- **Weak at:** Bag-of-embeddings semantics, so subtle context and obfuscation are missed; one model per category.
- **Research note (no link, unverified):** Cards claim large speed-ups over SetFit; adoption is still tiny.
- **Links:** [Hugging Face](https://huggingface.co/enguard/tiny-guard-8m-en-prompt-sexual-content-binary-moderation)
- **Popularity:** 15 recent downloads · licence on record: mit

### NeMo Guardrails

**library** · by NVIDIA · n/a (orchestrates guard models and a rails language) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2023-04 · active

- **What it does:** An open library that wires input, output, dialogue and retrieval rails around an LLM, calling guard models such as Llama Guard, the NemoGuard family or Granite Guardian.
- **Good at:** Mature orchestration and the Colang rails language; many integrations.
- **Weak at:** A lot of configuration and many open issues; each rail is another model call.
- **What people say:** Commenters describe it as a rails layer that validates tool calls, and one contrasts it with agent-level controls, noting it governs what models say rather than what agents do. Others ask for hands-on feedback compared with cloud guardrails such as Bedrock's.
- **Links:** [Repo](https://github.com/NVIDIA-NeMo/Guardrails)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48201768) · [2](https://news.ycombinator.com/item?id=47047699) · [3](https://news.ycombinator.com/item?id=42314473)
- **Popularity:** 7,628 GitHub stars

### Nemotron 3.5 Content Safety (4B)

**neural-model** · by NVIDIA · 4.3B params · needs about 3.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: NVIDIA open model licence plus Gemma terms from the base · released 2026-05 · active

- **What it does:** A Gemma 3 4B fine-tune that moderates prompts, optional images and replies in a standard taxonomy mode or against a user-defined policy, with an optional short reasoning trace.
- **Good at:** Multilingual and multimodal, custom-policy mode, GGUF builds.
- **Weak at:** Two licences to check; an adversarial-suffix study flipped its verdict from unsafe to safe.
- **What people say:** A security write-up used it as one of its evasion targets, showing the written verdict could be changed with a gradient-searched suffix, though it took many more steps than a small classifier.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/Nemotron-3.5-Content-Safety)
- **Discussion:** [1](https://thecout.com/blog/injection/)
- **Popularity:** 66 Hugging Face likes · 28,725 recent downloads · licence on record: other
- **When to use it, from the project's page** (picked by a model, not rewritten): “The Nemotron 3.5 Content Safety model is a content safety moderator designed to determine whether inputs and model responses are safe or unsafe.” [source](https://huggingface.co/nvidia/Nemotron-3.5-Content-Safety)

### PolyGuard (Qwen-Smol 0.5B and Qwen 7B)

**neural-model** · by ToxicityPrompts (academic) · 0.5B / 7B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-4.0 · released 2024-12 · maintained

- **What it does:** Multilingual safety moderators for 17 languages trained on the 1.9M-sample PolyGuardMix corpus, in Qwen-based sizes.
- **Good at:** Language breadth with a 0.5B option; open data and a permissive licence.
- **Weak at:** Academic release cadence; older base models.
- **Research note (no link, unverified):** Cited in multilingual guard papers.
- **Links:** [Hugging Face](https://huggingface.co/ToxicityPrompts/PolyGuard-Qwen-Smol)
- **Popularity:** 6 Hugging Face likes · 2,255 recent downloads · licence on record: cc-by-4.0

### Qwen3Guard-Gen (0.6B / 4B / 8B)

**neural-model** · by Alibaba Qwen · 0.6B / 4B / 8B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, npu · licence: Apache-2.0 · released 2025-09 · active

- **What it does:** Generative safety classifiers built on Qwen3 that label a prompt or a reply as safe, controversial or unsafe, with violated categories, across 119 languages and dialects.
- **Good at:** Three-level severity (lets you choose strictness), very wide language coverage, a 0.6B size that fits on a phone, GGUF and NPU builds on the Hub.
- **Weak at:** Fixed category list; the tokenizer and config disagree about context length; template problems in vLLM reported.
- **What people say:** In one independent open-source guard comparison the 4B model had the highest recall while the 12B Llama Guard and 20B gpt-oss-safeguard were more conservative. Hub threads are mostly about chat-template errors in vLLM and the unsafe categories list.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3Guard-Gen-0.6B) · [Paper](https://huggingface.co/papers/2510.14276)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3 0.6B and 1.7B](../how-people-use-them-app-level-categories/background-task-models-for-chat-apps.md#qwen3-06b-and-17b)
- **Discussion:** [1](https://huggingface.co/Qwen/Qwen3Guard-Gen-0.6B/discussions/8) · [2](https://huggingface.co/Qwen/Qwen3Guard-Gen-0.6B/discussions/7) · [3](https://arxiv.org/html/2605.28830v1)
- **Popularity:** 97 Hugging Face likes · 90,442 recent downloads · licence on record: apache-2.0

### Qwen3Guard-Stream (0.6B / 4B / 8B)

**neural-model** · by Alibaba Qwen · 0.6B / 4B / 8B params · needs about 1.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-09 · active

- **What it does:** The same Qwen3Guard family with a token-level classification head, so it can flag a reply while it is still being generated and cut the stream early.
- **Good at:** Real-time moderation of streaming output without waiting for the full reply.
- **Weak at:** Needs custom integration (feature-extraction style head rather than a plain chat model); fewer ready-made GGUF builds.
- **What people say:** HN coverage at launch focused on the idea of moderating the token stream.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3Guard-Stream-0.6B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3 0.6B and 1.7B](../how-people-use-them-app-level-categories/background-task-models-for-chat-apps.md#qwen3-06b-and-17b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45355552)
- **Popularity:** 49 Hugging Face likes · 3,314 recent downloads · licence on record: apache-2.0

### SGuard-ContentFilter-2B

**neural-model** · by Samsung SDS Research · 2.5B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-11 · maintained

- **What it does:** A 2.5B guard following the MLCommons hazard taxonomy that returns multi-class predictions with confidence scores and lets you adjust the threshold per category.
- **Good at:** Per-category threshold control; small and Apache-2.0.
- **Weak at:** Small community; one of two sibling filters.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/SamsungSDS-Research/SGuard-ContentFilter-2B-v1)
- **Family** (as declared on Hugging Face): fine-tuned from [ibm-granite/granite-3.3-2b-instruct](https://huggingface.co/ibm-granite/granite-3.3-2b-instruct)
- **Popularity:** 13 Hugging Face likes · 613 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “We present SGuard-v1, a lightweight safety guardrail for Large Language Models (LLMs), which comprises two specialized models designed to detect harmful content and screen adversarial prompts in human–AI conversational settings.” [source](https://huggingface.co/SamsungSDS-Research/SGuard-ContentFilter-2B-v1)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “We fine‑tuned primarily on Korean and English data; though the models may retain a non-trivial level of capability in all languages supported by the base model, we do not claim reliable coverage across other languages than Korean and English.” [source](https://huggingface.co/SamsungSDS-Research/SGuard-ContentFilter-2B-v1)

### ShieldGemma 2 (4B image safety)

**neural-model** · by Google · 4B params · needs about 3.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Gemma Terms of Use (gated) · released 2025-03 · maintained

- **What it does:** A Gemma 3-based image safety classifier for sexually explicit, dangerous and violent content, for both input images and generated images.
- **Good at:** Open image-safety model with a clear category set; GGUF conversion available.
- **Weak at:** Images only, no text policy judging; gated.
- **What people say:** Mentioned as the only well-known open image-moderation model from a major lab.
- **Links:** [Hugging Face](https://huggingface.co/google/shieldgemma-2-4b-it)
- **Family** (as declared on Hugging Face): fine-tuned from [google/gemma-3-4b-pt](https://huggingface.co/google/gemma-3-4b-pt)
- **Discussion:** [1](https://vdf.ai/blog/open-weight-guard-models-on-premises-ai/)
- **Popularity:** 198 Hugging Face likes · 12,356 recent downloads · licence on record: gemma

### Shieldstral 1.0 (3B)

**neural-model** · by Mistral AI · 3.8B (with vision encoder) params · needs about 2.8 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-07 · active

- **What it does:** A policy-adaptive multimodal safety classifier: you pass a policy as a natural-language question and get one continuous yes-no safety score from a single forward pass over text, images or both.
- **Good at:** Re-targetable to new policies without retraining; one token of output so it is fast; GGUF, MLX, NVFP4 and LiteRT builds already on the Hub; twelve languages.
- **Weak at:** New, so few independent checks; reported not to do PII detection (a Hub thread asks about it).
- **What people say:** It had high early download counts on the Hub and a Hub thread asks for PII detection, which the model does not target.
- **Links:** [Hugging Face](https://huggingface.co/mistralai/Shieldstral-1.0-3B)
- **Family** (as declared on Hugging Face): fine-tuned from [mistralai/Ministral-3-3B-Base-2512](https://huggingface.co/mistralai/Ministral-3-3B-Base-2512)
- **Discussion:** [1](https://huggingface.co/mistralai/Shieldstral-1.0-3B/discussions/4) · [2](https://presenc.ai/research/best-open-weight-guardrail-and-safety-models-2026)
- **Popularity:** 296 Hugging Face likes · 88,791 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49184167)

### Small toxicity encoders (rubert-tiny-toxicity, s-nlp roberta, textdetox, Horizon-Labs multilingual-toxicity)

**neural-model** · by various · from 12M to 560M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: MIT, OpenRAIL++ and Apache-2.0 depending on model · released 2022 · maintained

- **What it does:** A cluster of single-purpose toxicity classifiers: Russian tiny BERTs, English RoBERTa, multilingual XLM-R and the 2026 Horizon-Labs small and base models.
- **Good at:** Cheap CPU toxicity scoring in specific languages; ONNX builds common.
- **Weak at:** Not trained for LLM safety taxonomies; OpenRAIL++ licence carries use restrictions.
- **Research note (no link, unverified):** The Russian tiny BERT has well over a hundred thousand downloads, showing how much regional filtering relies on these.
- **Links:** [Hugging Face](https://huggingface.co/cointegrated/rubert-tiny-toxicity)
- **Family** (as declared on Hugging Face): fine-tuned from [cointegrated/rubert-tiny](https://huggingface.co/cointegrated/rubert-tiny)
- **Popularity:** 50 Hugging Face likes · 132,387 recent downloads · licence on record: mit

### WildGuard (7B)

**neural-model** · by Allen Institute for AI · 7.2B params · needs about 4.8 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 (gated) · released 2024-06 · maintained

- **What it does:** A Mistral-7B fine-tune that detects prompt harm, response harm and whether the reply was a refusal, trained on adversarial and vanilla prompts.
- **Good at:** Refusal detection and adversarial-prompt coverage in one model; open data and licence.
- **Weak at:** 7B, older base; English; newer guards offer more.
- **Research note (no link, unverified):** Still one of the most downloaded open guard models, often used as the labeller in safety research pipelines.
- **Links:** [Hugging Face](https://huggingface.co/allenai/wildguard)
- **Popularity:** 79 Hugging Face likes · 207,388 recent downloads · licence on record: apache-2.0

### Granite Guardian 3.x (2B, 3B-A800M MoE, 5B) and Guardian LoRA library

**neural-model** · by IBM · 2B / 3.3B MoE (0.8B active) / 5B, plus LoRA adapters params · needs about 1.8 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-10 · superseded

- **What it does:** Earlier Granite Guardian guards, including an MoE with under 1B active parameters, and a 2026 library of LoRA adapters for guardian core, factuality detection and policy compliance.
- **Good at:** Genuinely small guards with CPU-friendly speed; Apache-2.0.
- **Weak at:** Older versions are eclipsed by 4.1; English focused.
- **Research note (no link, unverified):** Modest download counts; used mostly via IBM's tooling.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-guardian-3.2-3b-a800m) · [Repo](https://huggingface.co/ibm-granite/granitelib-guardian-r1.0)
- **Family** (as declared on Hugging Face): superseded by [Granite Guardian 3.3 8B](../tiny-tinyml-on-device/tiny-jailbreak-guard-classifiers.md#granite-guardian-33-8b)
- **Popularity:** 9 Hugging Face likes · 3,820 recent downloads · licence on record: apache-2.0

### Llama Guard 3 (1B and 8B)

**neural-model** · by Meta · 1.5B (also an INT4 build) and 8B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: Llama 3.2 / Llama 3.1 Community Licences (gated) · released 2024-07 · superseded

- **What it does:** Llama-based safety classifiers using the MLCommons hazard taxonomy; the 1B has a pruned INT4 version aimed at phones, the 8B was the standard open guard through 2024.
- **Good at:** Huge installed base and tooling support (NeMo Guardrails, GGUF, AWQ, ONNX).
- **Weak at:** Superseded by Llama Guard 4; text only; fixed categories; limited languages.
- **What people say:** Meta's own paper on the INT4 1B shows it was designed for on-device use, and the AWQ quantised 8B from a third party is one of the most downloaded guard files on the Hub.
- **Links:** [Hugging Face](https://huggingface.co/meta-llama/Llama-Guard-3-1B) · [Paper](https://arxiv.org/abs/2411.17713)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42275600)
- **Popularity:** 158 Hugging Face likes · 147,686 recent downloads · licence on record: llama3.2

### Nemotron Content Safety Reasoning 4B

**neural-model** · by NVIDIA · 4.3B params · needs about 3.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: NVIDIA open model licence · released 2025-11 · superseded

- **What it does:** A custom-policy safety guard with a reasoning-off fast mode and a reasoning-on mode that writes a trace; also handles topic-following.
- **Good at:** Bring-your-own-policy plus a fast mode; low memory.
- **Weak at:** Superseded by Nemotron 3.5 Content Safety, which merges it with the multimodal model.
- **Research note (no link, unverified):** Mostly picked up for abliterated and GGUF re-uploads.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/Nemotron-Content-Safety-Reasoning-4B)
- **Family** (as declared on Hugging Face): fine-tuned from [Gemma 3 4B-it](../general-purpose-local-llms/general-purpose-small-chat-and-reasoning-llms-1-14b.md#gemma-3-4b-it)
- **Popularity:** 31 Hugging Face likes · 1,768 recent downloads · licence on record: other
- **When to use it, from the project's page** (picked by a model, not rewritten): “Its primary use case is to serve as a customizable, high-performance classifier to enforce content safety and adherence to specific guidelines.” [source](https://huggingface.co/nvidia/Nemotron-Content-Safety-Reasoning-4B)

### ShieldGemma (2B / 9B)

**neural-model** · by Google · 2.6B / 9.2B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Gemma Terms of Use (gated) · released 2024-07 · stale

- **What it does:** Gemma 2-based text moderators that score one policy at a time (sexually explicit, dangerous, hate, harassment) with a yes or no probability.
- **Good at:** Probability output you can threshold; the 2B runs on laptops; GGUF and ONNX ports exist.
- **Weak at:** One policy per call, so several categories means several calls; not updated since 2024; padded batches can give NaN logits.
- **What people say:** Hub threads cover batch inference problems and NaN logits with padding, and requests for ONNX and for reasoning output.
- **Links:** [Hugging Face](https://huggingface.co/google/shieldgemma-2b)
- **Discussion:** [1](https://huggingface.co/google/shieldgemma-2b/discussions/20) · [2](https://huggingface.co/google/shieldgemma-2b/discussions/17)
- **Popularity:** 145 Hugging Face likes · 2,443 recent downloads · licence on record: gemma

### ShieldGemma-27B (Q4, approx)

**neural-model** · by Google · 27B params · needs about 18 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Gemma terms · released 2024-07 · stale

- **What it does:** Policy-conditioned text safety classifier; community GGUFs exist (Q4 size estimated, bf16 about 54 GB).
- **Good at:** Largest of the ShieldGemma line.
- **Weak at:** Old (2024), based on Gemma 2.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/google/shieldgemma-27b)
- **Popularity:** 29 Hugging Face likes · 223 recent downloads · licence on record: gemma

## Where to watch

- huggingface.co/Qwen
- huggingface.co/mistralai
- huggingface.co/nvidia
- huggingface.co/ibm-granite
- ROOST (roost.tools) open safety tooling
- r/LocalLLaMA guard-model threads
- arXiv cs.CL safety guard benchmarks
