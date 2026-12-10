# Tiny jailbreak / guard classifiers

*Family: [Tiny, TinyML & on-device](README.md) · 26 entries · maturity: moving-fast · researched 2026-12-02*

Small classifiers that read a prompt, a tool output or a model response and flag prompt injection, jailbreaks, toxicity or unsafe content before it reaches (or leaves) an LLM.

**Uses:** screen user input before an agent; scan tool results, emails and web pages for hidden instructions; toxicity and hate/abuse filtering; response moderation for local chatbots; cheap first-pass filter before a bigger safety model

## State of play

There are three tiers. At the very bottom, static-embedding classifiers (enguard's tiny-guard at 2M-8M and 32M/128M parameters) and a 22 MB MiniLM defender are cheap enough to run inline on every request, with a precision-over-recall tuning: they rarely cry wolf but miss a meaningful share of attacks. In the middle sit 22M-600M encoder classifiers (Meta's Llama Prompt Guard 2, ProtectAI's DeBERTa v2, PIGuard, Horizon-Labs' and Patronus's multilingual guards, a vLLM mmBERT jailbreak detector) that are easier to adapt but each have caveats: ProtectAI's does not catch jailbreaks and is English-only; Prompt Guard 2's names '22M/86M' refer to backbone sizes and the real files are larger; Meta's first Prompt Guard was bypassed with simple letter spacing. At the top, generative guards (Qwen3Guard-Gen 0.6B/4B/8B, Llama Guard 3 1B, IBM Granite Guardian, ShieldGemma 2B) judge content with categories and severity but cost a full LLM pass. The consistent practitioner warning is that classifiers are not a security boundary: a 2026 blog post (thecout.com/blog/injection, via Hacker News item 50056871) shows gradient-based suffix attacks defeating three open detectors, while deterministic permission systems are suggested for high stakes. Over-defense (false positives on benign text with trigger words) is the other known failure, and the licences of the Meta and NVIDIA models are custom. The size range stretches from 22M classifier heads to policy-reading 8B-20B guards (gpt-oss-safeguard-20b is the one open guard that fits 16 GB only in its native 4-bit form). Protect AI's LLM Guard toolkit was archived in July 2026, so new pipelines are using Prompt Guard 2, Qwen3Guard and custom classifiers.

## What's still missing

No small open guard is robust to adaptive attacks: every open detector tested in public write-ups can be bypassed with letter spacing or optimised suffixes, indirect-injection coverage for tool outputs is thin, and there is no trustworthy tiny multilingual guard with a permissive licence and independent evaluation.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [deberta-v3-base-prompt-injection-v2 (and small)](#deberta-v3-base-prompt-injection-v2-and-small) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 (the small variant is access-gated on the Hub as of 2026-12) | maintained |
| [Detoxify](#detoxify) | library | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [enguard tiny-guard / small-guard / medium-guard](#enguard-tiny-guard--small-guard--medium-guard) | neural-model | 10 MB | ≤16 GB | cpu, phone, browser | MIT | active |
| [gpt-oss-safeguard-20b](#gpt-oss-safeguard-20b) | neural-model | 14 GB | ≤16 GB | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Granite Guardian 3.3 8B](#granite-guardian-33-8b) | neural-model | 5 GB | ≤16 GB | nvidia, apple, amd, cpu | Apache-2.0 | maintained |
| [Granite Guardian HAP 38M / 125M](#granite-guardian-hap-38m--125m) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, browser | Apache-2.0 | maintained |
| [Horizon-Labs prompt-injection-guard (small 141M / base)](#horizon-labs-prompt-injection-guard-small-141m--base) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, browser | Apache-2.0 | active |
| [Interlock (shell command safety classifier)](#interlock-shell-command-safety-classifier) | neural-model | ? | ? | cpu | unknown (HN commenters asked for code and licence) | active |
| [Llama 3.1 Nemotron Safety Guard 8B v3](#llama-31-nemotron-safety-guard-8b-v3) | neural-model | 5 GB | ≤16 GB | nvidia, apple, cpu | NVIDIA custom licence (Hub tag 'other') | maintained |
| [Llama Guard 3 1B (and INT4)](#llama-guard-3-1b-and-int4) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple, phone | Llama 3.2 community licence (gated) | maintained |
| [Llama Guard 4 12B](#llama-guard-4-12b) | neural-model | 7.5 GB | ≤16 GB | nvidia, apple, amd, cpu | Llama 4 Community Licence (custom; gated) | maintained |
| [Llama Prompt Guard 2 (22M / 86M)](#llama-prompt-guard-2-22m--86m) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple, browser | Llama community licence (custom; gated, manual approval) | maintained |
| [LlamaFirewall](#llamafirewall) | library | ? | ? | cpu, nvidia | see repository LICENSE (not confirmed) | maintained |
| [NeMo Guardrails](#nemo-guardrails) | library | ? | ? | cpu, nvidia | Apache-2.0 | active |
| [NemoGuard JailbreakDetect](#nemoguard-jailbreakdetect) | classical-method | 0.5 GB | ≤16 GB | cpu | NVIDIA Open Model License | maintained |
| [PIGuard (formerly InjecGuard)](#piguard-formerly-injecguard) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [Qwen3Guard-Gen-0.6B and Qwen3Guard-Stream-0.6B](#qwen3guard-gen-06b-and-qwen3guard-stream-06b) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [rogue-security prompt-injection-jailbreak-sentinel-v2](#rogue-security-prompt-injection-jailbreak-sentinel-v2) | neural-model | 1.3 GB | ≤16 GB | cpu, nvidia | custom (gated, auto-approval) | maintained |
| [ShieldGemma 2B](#shieldgemma-2b) | neural-model | 1.7 GB | ≤16 GB | cpu, nvidia, apple | Gemma Terms of Use (gated) | maintained |
| [StackOne Defender (22MB prompt-injection classifier)](#stackone-defender-22mb-prompt-injection-classifier) | neural-model | 30 MB | ≤16 GB | cpu, browser | open source (@stackone/defender package; verify licence in the repo) | active |
| [unitary/toxic-bert](#unitarytoxic-bert) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, browser | Apache-2.0 | maintained |
| [vLLM Semantic Router mmBERT jailbreak detector](#vllm-semantic-router-mmbert-jailbreak-detector) | neural-model | 0.7 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [Wolf Defender prompt-injection (small / base)](#wolf-defender-prompt-injection-small--base) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [jailbreak-classifier and Jailbreak-Detector (older community models)](#jailbreak-classifier-and-jailbreak-detector-older-community-models) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia | Apache-2.0 (jackhhao), MIT (madhurjindal) | stale |
| [LLM Guard](#llm-guard) | library | ? | ? | cpu, nvidia | MIT | stale |
| [Prompt-Guard-86M (v1)](#prompt-guard-86m-v1) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, browser | Llama 3.1 community licence (gated) | superseded |

## Entries

### deberta-v3-base-prompt-injection-v2 (and small)

**neural-model** · by ProtectAI · 184M (base), 142M (small) params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 (the small variant is access-gated on the Hub as of 2026-12) · released 2024-04 · maintained

- **What it does:** English prompt-injection classifiers fine-tuned from DeBERTa-v3; the base one has hundreds of thousands of downloads and is the default scanner in the LLM Guard toolkit.
- **Good at:** Clean Apache-2.0 licence; solid on classic injection phrasing in English.
- **Weak at:** The card says it does not detect jailbreak attacks, does not handle non-English, and gives false positives on system prompts; StackOne found it several times larger than needed.
- **What people say:** Most-downloaded open prompt-injection model; the 2026 StackOne write-up uses it as one of the larger comparisons.
- **Links:** [Hugging Face](https://huggingface.co/protectai/deberta-v3-base-prompt-injection-v2)
- **Family** (as declared on Hugging Face): quantized from [DeBERTa-v3 (xsmall to large) and mDeBERTa-v3](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#deberta-v3-xsmall-to-large-and-mdeberta-v3)
- **Discussion:** [1](https://www.stackone.com/blog/training-22mb-prompt-injection-classifier/)
- **Popularity:** 131 Hugging Face likes · 354,261 recent downloads · licence on record: apache-2.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “It does not detect jailbreak attacks or handle non-English prompts, which may limit its applicability in diverse linguistic environments or against advanced adversarial techniques.” “Additionally, we do not recommend using this scanner for system prompts, as it produces false-positives.” [source](https://huggingface.co/protectai/deberta-v3-base-prompt-injection-v2)

### Detoxify

**library** · by Unitary · BERT/RoBERTa/XLM-R base; ALBERT small variants params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2020 · maintained

- **What it does:** A Python package of toxic-comment classifiers (original, unbiased, multilingual in seven languages), still updated in Oct 2026 with ModernBERT training configs.
- **Good at:** Quick local toxicity scoring for comments.
- **Weak at:** Trained on Jigsaw-era data; no prompt-injection detection.
- **Research note (no link, unverified):** Repo remains maintained; the README advertises newer Python and PyTorch support.
- **Links:** [Repo](https://github.com/unitaryai/detoxify)
- **Popularity:** 1,322 GitHub stars · licence on record: Apache-2.0

### enguard tiny-guard / small-guard / medium-guard

**neural-model** · by enguard (community) · 2M, 4M, 8M, 32M and 128M (Model2Vec static embeddings plus head) params · needs about 10 MB of memory (estimate) · runs on cpu, phone, browser · licence: MIT · released 2025-11 · active

- **What it does:** A set of Model2Vec classifiers over public safety datasets: jailbreak-in-the-wild, toxicity (Jigsaw), politeness, prompt and response safety (NVIDIA Aegis, GuardSet) and multilingual moderation.
- **Good at:** Microsecond CPU latency in a few MB; tuned for high precision so it rarely flags benign text.
- **Weak at:** Misses a large share of attacks (card shows high precision but modest recall), so it is a pre-filter, not a defence; static embeddings do not understand context.
- **Research note (no link, unverified):** Downloads are in the tens, so it is very early adopter.
- **Links:** [Hugging Face](https://huggingface.co/enguard/tiny-guard-2m-en-prompt-jailbreak-binary-in-the-wild)
- **Popularity:** 29 recent downloads · licence on record: mit

### gpt-oss-safeguard-20b

**neural-model** · by OpenAI · 21B total MoE (MXFP4) params · needs about 14 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-10 · active

- **What it does:** An open-weight reasoning safety classifier that applies a policy you write at inference time, a fine-tune of gpt-oss-20b. Just fits 16 GB in its native MXFP4 form.
- **Good at:** Bring-your-own-policy content classification with an explanation.
- **Weak at:** Right at the 16 GB ceiling and far heavier than classifier-head guards.
- **What people say:** A practitioner says they use gpt-oss-safeguard-20b for some moderation work and expects it to see wider use for that kind of policy classification.
- **Links:** [Hugging Face](https://huggingface.co/openai/gpt-oss-safeguard-20b) · [Paper](https://arxiv.org/abs/2508.10925)
- **Family** (as declared on Hugging Face): fine-tuned from [gpt-oss-20b as a local agent model](../agents-safety/local-coding-agent-harnesses-and-chat-template-compatibility-openhands.md#gpt-oss-20b-as-a-local-agent-model)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49819683)
- **Popularity:** 284 Hugging Face likes · 49,316 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48366696)

### Granite Guardian 3.3 8B

**neural-model** · by IBM · 8B params · needs about 5 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-08 · maintained

- **What it does:** IBM's risk-detection model for prompts and responses (harm, bias, jailbreak, hallucination and RAG groundedness checks), with 5B and smaller siblings.
- **Good at:** Permissive licence and a broad risk taxonomy including RAG checks.
- **Weak at:** 8B is heavy compared with classifier guards.
- **Research note (no link, unverified):** About 297K downloads; modest mindshare.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-guardian-3.3-8b) · [Paper](https://arxiv.org/abs/2412.07724)
- **Popularity:** 36 Hugging Face likes · 5,006 recent downloads · licence on record: apache-2.0

### Granite Guardian HAP 38M / 125M

**neural-model** · by IBM · 38M and 125M params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: Apache-2.0 · released 2024-09 · maintained

- **What it does:** Encoder classifiers for hate, abuse and profanity (HAP) in text, from IBM's Granite Guardian family (which also has 2B-8B generative guards).
- **Good at:** Tiny, Apache-licensed toxicity filtering with enterprise backing.
- **Weak at:** Narrow: HAP only, English-focused.
- **What people say:** Moderate use in enterprise stacks.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-guardian-hap-38m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42387991)
- **Popularity:** 48 Hugging Face likes · 2,002 recent downloads · licence on record: apache-2.0

### Horizon-Labs prompt-injection-guard (small 141M / base)

**neural-model** · by Horizon Labs · 141M (small), larger (base) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: Apache-2.0 · released 2026-09 · active

- **What it does:** A multilingual (30 synthetic languages, mmBERT-small backbone) classifier for direct prompt injection and for indirect injections inside emails, web pages and tool outputs, trained on permissively licensed data with an 8k context and ONNX int8 export.
- **Good at:** Agent-oriented training on documents with planted injections; low false alarms on trigger-word-heavy benign text per its own card.
- **Weak at:** New and self-evaluated; larger than the static-embedding options.
- **Research note (no link, unverified):** Downloads in the thousands.
- **Links:** [Hugging Face](https://huggingface.co/Horizon-Labs/prompt-injection-guard-small)
- **Family** (as declared on Hugging Face): quantized from [jhu-clsp/mmBERT-small](https://huggingface.co/jhu-clsp/mmBERT-small); others here built on it: [Galvanize 3](../agents-safety/prompt-injection-detection.md#galvanize-3)
- **Popularity:** 5 Hugging Face likes · 8,371 recent downloads · licence on record: apache-2.0

### Interlock (shell command safety classifier)

**neural-model** · by Motor (gauss.motor.dev) · tiny embedded model (size not stated) params · memory need unknown · runs on cpu · licence: unknown (HN commenters asked for code and licence) · released 2026-12 · active

- **What it does:** A small embedded classifier that rates whether an agent's shell command is safe to run; a December 2026 Show HN.
- **Good at:** Guarding agent actions with a model small enough to embed.
- **Weak at:** Distribution and code hosting drew suspicion from commenters.
- **What people say:** One commenter liked a real tiny embedded model for a change; another asked to see the code before installing a random binary.
- **Links:** [Home](https://gauss.motor.dev/motor/interlock)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50730767)

### Llama 3.1 Nemotron Safety Guard 8B v3

**neural-model** · by NVIDIA · 8B params · needs about 5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: NVIDIA custom licence (Hub tag 'other') · released 2025-10 · maintained

- **What it does:** A multilingual content-safety classifier covering nine languages, trained on the CultureGuard dataset.
- **Good at:** Multilingual moderation of prompts and responses.
- **Weak at:** Custom licence; large.
- **Research note (no link, unverified):** About 145K downloads.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/Llama-3.1-Nemotron-Safety-Guard-8B-v3) · [Paper](https://arxiv.org/abs/2508.01710)
- **Family** (as declared on Hugging Face): fine-tuned from [Llama 3.1 8B Instruct](../general-purpose-local-llms/general-purpose-small-chat-and-reasoning-llms-1-14b.md#llama-31-8b-instruct)
- **Popularity:** 27 Hugging Face likes · 9,188 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “Llama-3.1-Nemotron-Safety-Guard-8B-v3 is a multilingual content safety model that moderates human-LLM interaction content and classifies user prompts and LLM responses as safe or unsafe.” [source](https://huggingface.co/nvidia/Llama-3.1-Nemotron-Safety-Guard-8B-v3)

### Llama Guard 3 1B (and INT4)

**neural-model** · by Meta · 1.5B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Llama 3.2 community licence (gated) · released 2024-09 · maintained

- **What it does:** A small generative moderation model for prompts and responses following Meta's hazard taxonomy; Meta also published an INT4 compact version for phones.
- **Good at:** On-device content moderation with a known taxonomy.
- **Weak at:** Custom gated licence; limited language coverage; not an injection detector.
- **What people say:** Mostly discussed in the research paper context; HN posted the INT4 paper.
- **Links:** [Hugging Face](https://huggingface.co/meta-llama/Llama-Guard-3-1B) · [Paper](https://arxiv.org/abs/2411.17713)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42275600)
- **Popularity:** 158 Hugging Face likes · 147,686 recent downloads · licence on record: llama3.2

### Llama Guard 4 12B

**neural-model** · by Meta · 12B (multimodal) params · needs about 7.5 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Llama 4 Community Licence (custom; gated) · released 2025-04 · maintained

- **What it does:** Meta's multimodal safety classifier for prompts and responses; fits 16 GB with 4-bit quantisation.
- **Good at:** Text and image safety classification.
- **Weak at:** Gated custom licence; big for a guard.
- **Research note (no link, unverified):** About 1.8M downloads, 141 likes.
- **Links:** [Hugging Face](https://huggingface.co/meta-llama/Llama-Guard-4-12B) · [Paper](https://arxiv.org/abs/2503.05731)
- **Popularity:** 141 Hugging Face likes · 169,163 recent downloads · licence on record: other

### Llama Prompt Guard 2 (22M / 86M)

**neural-model** · by Meta · 22M and 86M names (about 71M and 279M parameters on disk) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Llama community licence (custom; gated, manual approval) · released 2025-04 · maintained

- **What it does:** Multi-class prompt-injection and jailbreak classifiers (the 22M name is a smaller backbone) replacing the 2024 Prompt Guard; ONNX exports exist for both sizes, and Meta's LlamaFirewall library is the inference toolchain mentioned in the v1 issue thread.
- **Good at:** Fast, widely integrated first filter for jailbreak and injection strings in chat prompts.
- **Weak at:** Gated custom licence; a StackOne write-up says it barely catches agentic tool-output attacks and that the '22M' variant is much larger than its name suggests.
- **What people say:** The earlier Prompt-Guard-86M was bypassed by spacing out letters (a reported GitHub issue closed after Meta added a preprocessor), and the vendor blog on 22MB classifiers describes Prompt Guard 2 as weak on agentic attacks.
- **Links:** [Hugging Face](https://huggingface.co/meta-llama/Llama-Prompt-Guard-2-22M)
- **Discussion:** [1](https://github.com/meta-llama/llama-models/issues/50) · [2](https://www.stackone.com/blog/training-22mb-prompt-injection-classifier/)
- **Popularity:** 101 Hugging Face likes · 8,812 recent downloads · licence on record: other

### LlamaFirewall

**library** · by Meta (PurpleLlama) · memory need unknown · runs on cpu, nvidia · licence: see repository LICENSE (not confirmed) · released 2025 · maintained

- **What it does:** A scanner framework combining PromptGuard 2, an AlignmentCheck chain-of-thought audit, regex scanners and CodeShield static analysis of generated code.
- **Good at:** Layered guard pipeline for agents.
- **Weak at:** AlignmentCheck needs a hosted Together API key, so it is not fully local.
- **Research note (no link, unverified):** Described in the repo.
- **Links:** [Repo](https://github.com/meta-llama/PurpleLlama/tree/main/LlamaFirewall)
- **Popularity:** 4,500 GitHub stars

### NeMo Guardrails

**library** · by NVIDIA · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 · released 2023-04 · active

- **What it does:** An open-source toolkit that wraps rails (input, output, retrieval, dialogue) around an LLM and can call classifiers like NemoGuard.
- **Good at:** A structured framework for chaining guard checks and policies.
- **Weak at:** Heavy framework; rules are only as good as the classifiers plugged in.
- **What people say:** Introduced to HN in 2023 and covered in Pinecone's 'missing manual' (title seen; thread not read in depth).
- **Links:** [Repo](https://github.com/NVIDIA/NeMo-Guardrails)
- **Discussion:** [1](https://news.ycombinator.com/item?id=35701260) · [2](https://news.ycombinator.com/item?id=37091674)
- **Popularity:** 7,628 GitHub stars

### NemoGuard JailbreakDetect

**classical-method** · by NVIDIA · random forest on 768-d embeddings params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: NVIDIA Open Model License · released 2025-01 · maintained

- **What it does:** A random-forest classifier over Snowflake arctic-embed-m-long embeddings for detecting LLM jailbreaks, described in an NVIDIA paper and used by NeMo Guardrails.
- **Good at:** A non-neural classifier head that is cheap and ready for commercial use under NVIDIA's open licence.
- **Weak at:** Needs its specific embedding model alongside it; limited to jailbreak detection.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/NemoGuard-JailbreakDetect) · [Paper](https://arxiv.org/abs/2412.01547)
- **Popularity:** 29 Hugging Face likes · 304 recent downloads

### PIGuard (formerly InjecGuard)

**neural-model** · by Academic (Hao Li et al.) · 184M params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2025-04 · maintained

- **What it does:** A DeBERTa-based injection guard trained to reduce over-defense, the habit of flagging benign text that contains trigger words; published at ACL 2025.
- **Good at:** Fewer false positives on trigger-word-heavy benign text.
- **Weak at:** English; academic project; renamed from InjecGuard after licensing issues.
- **What people say:** A GitHub user asked which output score threshold to use to separate safe from unsafe input, since the paper does not give one.
- **Links:** [Hugging Face](https://huggingface.co/leolee99/PIGuard) · [Repo](https://github.com/leolee99/PIGuard)
- **Family** (as declared on Hugging Face): fine-tuned from [DeBERTa-v3 (xsmall to large) and mDeBERTa-v3](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#deberta-v3-xsmall-to-large-and-mdeberta-v3)
- **Discussion:** [1](https://github.com/leolee99/PIGuard/issues/2)
- **Popularity:** 93 GitHub stars · 13 Hugging Face likes · 30,949 recent downloads · licence on record: mit

### Qwen3Guard-Gen-0.6B and Qwen3Guard-Stream-0.6B

**neural-model** · by Alibaba Qwen · 0.6B (0.75B with embeddings) params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-09 · active

- **What it does:** Generative safety moderators in 119 languages that label prompts and responses safe, controversial or unsafe with categories; the Stream variant classifies tokens as they are generated so a response can be cut off mid-stream. 4B and 8B siblings and GGUFs exist.
- **Good at:** Severity-tiered moderation in many languages in under 1 GB; real-time streaming checks.
- **Weak at:** Content-safety focused rather than agent-injection; a full LLM pass per check; small size limits nuance on borderline cases.
- **What people say:** The most downloaded tiny generative guard (about 90k downloads for 0.6B); only light HN notice.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3Guard-Gen-0.6B) · [Paper](https://huggingface.co/papers/2510.14276)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3 0.6B and 1.7B](../how-people-use-them-app-level-categories/background-task-models-for-chat-apps.md#qwen3-06b-and-17b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45355552)
- **Popularity:** 97 Hugging Face likes · 90,442 recent downloads · licence on record: apache-2.0

### rogue-security prompt-injection-jailbreak-sentinel-v2

**neural-model** · by Rogue Security · 596M params · needs about 1.3 GB of memory (estimate) · runs on cpu, nvidia · licence: custom (gated, auto-approval) · released 2025-08 · maintained

- **What it does:** A ModernBERT-large-class classifier for combined prompt injection and jailbreak detection.
- **Good at:** Covers both injection and jailbreak in one model.
- **Weak at:** Custom gated licence and a heavier footprint.
- **Research note (no link, unverified):** Moderate adoption.
- **Links:** [Hugging Face](https://huggingface.co/rogue-security/prompt-injection-jailbreak-sentinel-v2)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3 0.6B and 1.7B](../how-people-use-them-app-level-categories/background-task-models-for-chat-apps.md#qwen3-06b-and-17b)
- **Popularity:** 53 Hugging Face likes · 7,410 recent downloads · licence on record: other

### ShieldGemma 2B

**neural-model** · by Google · 2B (2.6B) params · needs about 1.7 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Gemma Terms of Use (gated) · released 2024-07 · maintained

- **What it does:** A Gemma-2-based safety classifier for four harm types, with GGUF builds; a 4B image-safety sibling (ShieldGemma 2) followed.
- **Good at:** Policy-conditioned moderation for small local deployments.
- **Weak at:** Larger than the encoder classifiers; custom licence.
- **What people say:** Briefly noted on release.
- **Links:** [Hugging Face](https://huggingface.co/google/shieldgemma-2b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41129685)
- **Popularity:** 145 Hugging Face likes · 2,443 recent downloads · licence on record: gemma

### StackOne Defender (22MB prompt-injection classifier)

**neural-model** · by StackOne · about 22M (all-MiniLM-L6-v2 fine-tune, int8) params · needs about 30 MB of memory (estimate) · runs on cpu, browser · licence: open source (@stackone/defender package; verify licence in the repo) · released 2026-05 · active

- **What it does:** A MiniLM-L6 fine-tune exported to ONNX int8 that scans text pulled from tool results (emails, CRM notes, calendar invites) for direct and indirect injection, run inline in a Lambda with a density adjustment to cut false positives.
- **Good at:** Agentic indirect-injection detection at 22 MB, built with hard-negative data from real connector payloads.
- **Weak at:** English-first (a multilingual one is bigger); unseen tool types remain an open problem; the authors' own benchmark.
- **What people say:** HN users liked the practical engineering write-up; the authors argue LLM-based classifiers are rejected for latency, cost and being themselves injectable.
- **Links:** [Home](https://www.stackone.com/blog/training-22mb-prompt-injection-classifier/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48209184) · [2](https://news.ycombinator.com/item?id=48296916)

### unitary/toxic-bert

**neural-model** · by Unitary · 110M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: Apache-2.0 · released 2022-03 · maintained

- **What it does:** A BERT multi-label toxicity classifier (Jigsaw categories), still widely downloaded for comment moderation.
- **Good at:** Small, easy, Apache-licensed toxicity scoring.
- **Weak at:** English only; dated; not a jailbreak or injection detector.
- **Research note (no link, unverified):** Heavily downloaded in moderation pipelines.
- **Links:** [Hugging Face](https://huggingface.co/unitary/toxic-bert)
- **Popularity:** 231 Hugging Face likes · 87,555 recent downloads · licence on record: apache-2.0

### vLLM Semantic Router mmBERT jailbreak detector

**neural-model** · by vllm-sr · 308M params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** A LoRA-merged mmBERT-32K jailbreak and prompt-injection detector (32k context) used by the vLLM Semantic Router project.
- **Good at:** Very long input window for a classifier; multilingual backbone.
- **Weak at:** Large for a 'tiny' pre-filter; thin documentation.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/vllm-sr/mmbert32k-jailbreak-detector-merged)
- **Family** (as declared on Hugging Face): quantized from [vllm-sr/mmbert-32k-yarn](https://huggingface.co/vllm-sr/mmbert-32k-yarn)
- **Popularity:** 2 Hugging Face likes · 2,612 recent downloads · licence on record: apache-2.0

### Wolf Defender prompt-injection (small / base)

**neural-model** · by Patronus Studio · 141M (small), larger (base) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2026-03 · active

- **What it does:** A prompt-injection classifier family whose v2 (August 2026) focuses on cutting false positives.
- **Good at:** Direct attention to the over-defense problem; Apache licence.
- **Weak at:** Little independent testing.
- **What people say:** An HN post about v2 had no comments; downloads are in the thousands to tens of thousands.
- **Links:** [Hugging Face](https://huggingface.co/patronus-studio/wolf-defender-prompt-injection)
- **Family** (as declared on Hugging Face): quantized from [mmBERT (small, base)](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#mmbert-small-base)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49440151)
- **Popularity:** 33 Hugging Face likes · 11,001 recent downloads · licence on record: apache-2.0

### jailbreak-classifier and Jailbreak-Detector (older community models)

**neural-model** · by community (jackhhao, madhurjindal) · about 110M-400M params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 (jackhhao), MIT (madhurjindal) · released 2023-09 · stale

- **What it does:** Early BERT-style jailbreak classifiers still used in tutorials.
- **Good at:** Simple baselines.
- **Weak at:** Dated attack coverage.
- **Research note (no link, unverified):** Used mostly in tutorials.
- **Links:** [Hugging Face](https://huggingface.co/jackhhao/jailbreak-classifier)
- **Popularity:** 24 Hugging Face likes · 1,808 recent downloads · licence on record: apache-2.0

### LLM Guard

**library** · by Protect AI · memory need unknown · runs on cpu, nvidia · licence: MIT · released 2023 · stale

- **What it does:** A scanner toolkit with many input/output scanners (prompt injection, PII anonymisation, secrets, toxicity, URLs) backed by protectai Hub models.
- **Good at:** Drop-in pre- and post-processing around any local LLM.
- **Weak at:** The repository was archived on 2026-07-09 and says it is no longer maintained.
- **Research note (no link, unverified):** Read-only since July 2026; fork or replace before relying on it.
- **Links:** [Repo](https://github.com/protectai/llm-guard)
- **Popularity:** 3,225 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49856151) · [2](https://news.ycombinator.com/item?id=49494457)

### Prompt-Guard-86M (v1)

**neural-model** · by Meta · 86M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: Llama 3.1 community licence (gated) · released 2024-07 · superseded

- **What it does:** The first Prompt Guard classifier for injection and jailbreak detection.
- **Good at:** A well-known baseline and the origin of the 'guard classifier' pattern.
- **Weak at:** Robust Intelligence showed that inserting spaces between letters made it classify harmful prompts as benign; superseded by Prompt Guard 2.
- **What people say:** The bypass issue became the standard example of how fragile small guard classifiers are.
- **Links:** [Hugging Face](https://huggingface.co/meta-llama/Prompt-Guard-86M)
- **Family** (as declared on Hugging Face): others here built on it: [Arch-Guard](../agents-safety/prompt-injection-detection.md#arch-guard)
- **Discussion:** [1](https://github.com/meta-llama/llama-models/issues/50)
- **Popularity:** 436 Hugging Face likes · 18,996 recent downloads · licence on record: llama3.1

## Where to watch

- meta-llama, protectai, enguard, Horizon-Labs, patronus-studio, Qwen on Hugging Face
- OWASP LLM Top 10 and LlamaFirewall
- r/LocalLLaMA and r/netsec threads on prompt injection
- Hacker News security posts
