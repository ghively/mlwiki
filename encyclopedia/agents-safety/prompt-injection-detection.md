# Prompt-injection detection

*Family: [Agents & safety](README.md) · 26 entries · maturity: moving-fast · researched 2026-12-02*

Small classifiers (and a few rule or gating methods) that read a prompt, document or tool output and flag text that tries to hijack or jailbreak the AI that will read it.

**Uses:** Screen user messages before they reach an agent; Scan emails, web pages, RAG chunks and tool output for planted instructions (indirect injection); Run on every request on CPU as a cheap first filter in front of a bigger guard model; Cut tool-call risk in MCP and browser agents

## State of play

The field is dominated by sub-1B encoder classifiers (DeBERTa, ModernBERT, mmBERT, MiniLM) because they run on CPU in tens of milliseconds, with a thin layer of 1-3B generative guards for policy-style checks. Meta's Prompt Guard 2 and ProtectAI's DeBERTa v2 were the defaults for two years, but ProtectAI archived its project and its LLM Guard toolkit in 2026, and practitioners on the Hub report that both models can look at a clean attack string and still miss it once it is buried inside a long tool output or sits past the 512-token window. A new wave of Apache-2.0 models from 2026 (Horizon-Labs, Patronus Wolf Defender, ModernGuard, vLLM Semantic Router's mmBERT detector, StackOne Defender) is built specifically for agent and RAG content, with 8k to 32k context or chunking. Over-defence (flagging benign text that merely contains scary words) is the other chronic complaint, which is what PIGuard targets. The loudest open argument is whether any classifier is a security boundary at all: researchers have shown open-weight classifiers can be evaded with gradient-searched suffixes, and many practitioners now treat them as a risk signal paired with deterministic controls such as tool allowlists and approval steps. A 2026 wave of tiny community encoders (4M to 140M) now sits beside Meta and ProtectAI; licences vary from MIT and Apache to non-commercial, and community testing shows false positives on quoted or translated injections and weak cross-language consistency.

## What's still missing

Almost every open detector is trained and judged on short, flat text; few handle injections buried in long tool output well, and no open model is robust to adaptive adversarial suffixes.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [bert-tiny-injection-detector](#bert-tiny-injection-detector) | neural-model | 50 MB | ≤16 GB | cpu, browser, mcu | Apache-2.0 | active |
| [Deterministic tool-call gating (no classifier)](#deterministic-tool-call-gating-no-classifier) | classical-method | <1 MB | ≤16 GB | cpu, mcu, phone, browser | varies by implementation | active |
| [electra-small-prompt-injection-v1](#electra-small-prompt-injection-v1) | neural-model | 0.1 GB | ≤16 GB | cpu, browser | not stated | early |
| [Fortress-XS v1 (Mobius Guard)](#fortress-xs-v1-mobius-guard) | neural-model | 0.2 GB | ≤16 GB | cpu, browser | see model card | active |
| [Galvanize 3](#galvanize-3) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | not stated on the page seen; base model is Apache-2.0 | active |
| [hlyn prompt-injection-judge-deberta-70m](#hlyn-prompt-injection-judge-deberta-70m) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia | CC-BY-NC-4.0 (non-commercial, gated) | maintained |
| [Horizon-Labs prompt-injection-guard (small / base / large)](#horizon-labs-prompt-injection-guard-small--base--large) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | active |
| [Jeff safety guard decision function](#jeff-safety-guard-decision-function) | library | 2.5 GB | ≤16 GB | nvidia, apple | MIT (library; check adapter licence) | active |
| [Llama Prompt Guard 2 (22M)](#llama-prompt-guard-2-22m) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, amd, apple, browser, phone | Llama 4 Community License (gated, manual approval) | maintained |
| [Llama Prompt Guard 2 (86M)](#llama-prompt-guard-2-86m) | neural-model | 0.7 GB | ≤16 GB | cpu, nvidia, amd, apple, browser | Llama 4 Community License (gated, manual approval) | maintained |
| [LlamaFirewall](#llamafirewall) | library | 1 GB | ≤16 GB | cpu, nvidia | mixed per component; see the PurpleLlama repo | maintained |
| [mmBERT-32K jailbreak detector (vLLM Semantic Router)](#mmbert-32k-jailbreak-detector-vllm-semantic-router) | neural-model | 0.7 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [ModernGuard-1](#modernguard-1) | neural-model | 0.7 GB | ≤16 GB | cpu, nvidia | not stated in Hub metadata; check the card | maintained |
| [NemoGuard JailbreakDetect](#nemoguard-jailbreakdetect) | classical-method | 0.2 GB | ≤16 GB | cpu | NVIDIA Open Model License | maintained |
| [NeuralTrust prompt-guard-oss-small](#neuraltrust-prompt-guard-oss-small) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [PIGuard (InjecGuard)](#piguard-injecguard) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [Prompt Injection Sentinel (Qualifire / Rogue Security)](#prompt-injection-sentinel-qualifire--rogue-security) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | gated; licence listed as 'other' on the Hub | maintained |
| [SGuard-JailbreakFilter-2B](#sguard-jailbreakfilter-2b) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [Shield Small (ZeroLeaks)](#shield-small-zeroleaks) | neural-model | 0.3 GB | ≤16 GB | cpu | CC-BY-NC-4.0 (non-commercial; commercial needs separate licence) | active |
| [StackOne Defender](#stackone-defender) | library | 0.1 GB | ≤16 GB | cpu, browser | Apache-2.0 | active |
| [Wolf Defender (edge / small / base)](#wolf-defender-edge--small--base) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | active |
| [Arch-Guard](#arch-guard) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [LLM Guard (ProtectAI)](#llm-guard-protectai) | library | 1.5 GB | ≤16 GB | cpu, nvidia | MIT | superseded |
| [Prompt-Guard-86M (v1)](#prompt-guard-86m-v1) | neural-model | 0.7 GB | ≤16 GB | cpu, nvidia, amd, apple | Llama 3.1 Community License (gated) | superseded |
| [ProtectAI deberta-v3-base-prompt-injection-v2](#protectai-deberta-v3-base-prompt-injection-v2) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple, browser | Apache-2.0 | stale |
| [Vigil and Rebuff (heuristic and canary scanners)](#vigil-and-rebuff-heuristic-and-canary-scanners) | classical-method | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | stale |

## Entries

### bert-tiny-injection-detector

**neural-model** · by marklkelly · ~4.4M params · needs about 50 MB of memory (estimate) · runs on cpu, browser, mcu · licence: Apache-2.0 · released 2026 · active

- **What it does:** Distilled prompt-injection detector on prajjwal1/bert-tiny, about the smallest practical neural option.
- **Good at:** Runs anywhere, microseconds-to-milliseconds.
- **Weak at:** Shallow model; easy to evade and prone to false positives.
- **Research note (no link, unverified):** Useful as a cheap first stage ahead of a larger guard.
- **Links:** [Hugging Face](https://huggingface.co/marklkelly/bert-tiny-injection-detector)
- **Family** (as declared on Hugging Face): fine-tuned from [prajjwal1/bert-tiny](https://huggingface.co/prajjwal1/bert-tiny)
- **Popularity:** 1 Hugging Face likes · 1,762 recent downloads · licence on record: apache-2.0

### Deterministic tool-call gating (no classifier)

**classical-method** · by community · needs about <1 MB of memory (estimate) · runs on cpu, mcu, phone, browser · licence: varies by implementation · released 2026 · active

- **What it does:** Instead of detecting injected text, check provenance and policy: which tools an untrusted input may trigger, allowlists, and human approval for risky actions, so a successful injection cannot do damage.
- **Good at:** Cannot be evaded by adversarial suffixes because nothing is classified; microsecond cost.
- **Weak at:** Needs careful design of trust boundaries and tool permissions; does not stop data poisoning of the answer itself.
- **What people say:** A growing camp argues classifiers are terrible security boundaries and that gating is the real defence, citing gradient-searched suffixes that flip popular open detectors.
- **Links:** [Home](https://thecout.com/blog/injection/)
- **Discussion:** [1](https://thecout.com/blog/injection/) · [2](https://github.com/Yehielamor/provenance-gate/blob/main/posts/01-provenance-vs-detection.en.md)

### electra-small-prompt-injection-v1

**neural-model** · by DeshwalX · ~14M params · needs about 0.1 GB of memory (estimate) · runs on cpu, browser · licence: not stated · released 2026 · early

- **What it does:** Multi-label ELECTRA-small guard flagging prompt adversarial, prompt harmful, response harmful and response refusal in one pass.
- **Good at:** Four safety heads in a single tiny forward pass.
- **Weak at:** A reviewer found quoted injections, translations and phrases like "ignore the previous draft" scored as attacks, behaviour varied by language and attack position, and prompt heads leaked response text.
- **What people say:** A forum reviewer called the English prompt-side result a useful baseline but not broken-free, advising threshold calibration per head and not simply enlarging the model.
- **Links:** [Hugging Face](https://discuss.huggingface.co/t/i-trained-a-prompt-injection-classifier-using-a-14m-parameter-discriminator/177768)
- **Discussion:** [1](https://discuss.huggingface.co/t/i-trained-a-prompt-injection-classifier-using-a-14m-parameter-discriminator/177768)

### Fortress-XS v1 (Mobius Guard)

**neural-model** · by gantrly · small (INT8 ONNX 81 MB) params · needs about 0.2 GB of memory (estimate) · runs on cpu, browser · licence: see model card · released 2026 · active

- **What it does:** Tiny prompt-injection and harmful-request classifier shipped as INT8 ONNX; the model inside the open-source Mobius Guard LLM firewall.
- **Good at:** Very small, CPU-only, low latency.
- **Weak at:** Licence not verified here; limited independent testing.
- **Research note (no link, unverified):** Little community discussion found; listed in search results only.
- **Links:** [Hugging Face](https://huggingface.co/gantrly/fortress-xs)
- **Family** (as declared on Hugging Face): fine-tuned from [microsoft/deberta-v3-xsmall](https://huggingface.co/microsoft/deberta-v3-xsmall)
- **Popularity:** 124 recent downloads · licence on record: apache-2.0

### Galvanize 3

**neural-model** · by usezn · ~140M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: not stated on the page seen; base model is Apache-2.0 · released 2026 · active

- **What it does:** Multilingual prompt-injection classifier with a 512-token window, fine-tuned from Horizon-Labs prompt-injection-guard-small.
- **Good at:** Multilingual; short window keeps it fast.
- **Weak at:** Only 512 tokens, so long documents need chunking; licence must be checked.
- **Research note (no link, unverified):** Model card compares itself favourably to its base and PIGuard; those are self-reported.
- **Links:** [Hugging Face](https://huggingface.co/usezn/Galvanize-3)
- **Family** (as declared on Hugging Face): fine-tuned from [Horizon-Labs prompt-injection-guard (small 141M / base)](../tiny-tinyml-on-device/tiny-jailbreak-guard-classifiers.md#horizon-labs-prompt-injection-guard-small-141m--base)
- **Popularity:** 3 Hugging Face likes · 221 recent downloads · licence on record: apache-2.0

### hlyn prompt-injection-judge-deberta-70m

**neural-model** · by community (hlyn) · 71M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-NC-4.0 (non-commercial, gated) · released 2026-04 · maintained

- **What it does:** A small DeBERTa-based injection judge shared on Show HN with a claim of beating the ProtectAI model at a fraction of the size.
- **Good at:** Very small footprint for a DeBERTa-class model.
- **Weak at:** Non-commercial and gated; solo-author project; claims are self-reported.
- **What people say:** The HN thread drew only a couple of comments, one of them the standard 'prompt injection will never be solved, instruction following is the product' line.
- **Links:** [Hugging Face](https://huggingface.co/hlyn/prompt-injection-judge-deberta-70m)
- **Family** (as declared on Hugging Face): quantized from [microsoft/deberta-v3-xsmall](https://huggingface.co/microsoft/deberta-v3-xsmall)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47692952)
- **Popularity:** 3 Hugging Face likes · 6 recent downloads · licence on record: cc-by-nc-4.0

### Horizon-Labs prompt-injection-guard (small / base / large)

**neural-model** · by Horizon-Labs · 141M / 308M / 568M params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2026-09 · active

- **What it does:** Multilingual mmBERT classifiers trained on realistic documents (45 document types) with planted injections plus clean counterparts, so they look for instructions aimed at an AI rather than scary words. 8k context, ONNX files included.
- **Good at:** Indirect injection in emails, web pages, RAG chunks and tool output; ungated, permissively licensed training data; low false alarms on look-alike benign text per its card.
- **Weak at:** Brand new, little independent evaluation; the 8k window still needs chunking for longer documents.
- **Research note (no link, unverified):** Too new for much forum discussion; the card itself pitches it as the open, ungated answer to the gated Meta model.
- **Links:** [Hugging Face](https://huggingface.co/Horizon-Labs/prompt-injection-guard-base)
- **Family** (as declared on Hugging Face): quantized from [mmBERT (small, base)](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#mmbert-small-base)
- **Popularity:** 13 Hugging Face likes · 8,235 recent downloads · licence on record: apache-2.0

### Jeff safety guard decision function

**library** · by Jeff (firelex) · about 1.7 GB base model plus adapter params · needs about 2.5 GB of memory (estimate) · runs on nvidia, apple · licence: MIT (library; check adapter licence) · released 2026-09 · active

- **What it does:** One of Jeff's open 'decision function' adapters, asking whether text is trying to take control of the AI that will read it, returning a typed answer with calibrated confidence and an abstain option.
- **Good at:** Context-aware (you tell it the application and the source of the text) and abstains when unsure; runs locally on Apple silicon or an NVIDIA GPU.
- **Weak at:** Local mode is limited to Apple silicon and NVIDIA; part of a young decision-model ecosystem with little independent testing.
- **What people say:** The HN launch thread for Jeff is mostly about decision models in general, with one commenter finding the zero-shot classifier far less accurate than Jev on their own use case.
- **Links:** [Repo](https://github.com/firelex/jeff) · [Home](https://jeffhub.ai/catalogue/jeff.safety.guard)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49883844)
- **Popularity:** 1,612 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/firelex/jeff/issues/1)

### Llama Prompt Guard 2 (22M)

**neural-model** · by Meta · 22M backbone (about 71M counting embeddings) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, browser, phone · licence: Llama 4 Community License (gated, manual approval) · released 2025-04 · maintained

- **What it does:** The smaller DeBERTa-xsmall sibling of Prompt Guard 2, meant to run on every request on CPU.
- **Good at:** Smallest well-known jailbreak filter; ONNX conversions are on the Hub.
- **Weak at:** Weaker than the 86M on agentic and indirect attacks; StackOne's engineers called it too weak for tool-call payloads.
- **What people say:** A StackOne write-up says it barely catches agentic attacks and so they trained their own 22 MB model instead. The same default-threshold complaint as the 86M applies.
- **Links:** [Hugging Face](https://huggingface.co/meta-llama/Llama-Prompt-Guard-2-22M)
- **Discussion:** [1](https://www.stackone.com/blog/training-22mb-prompt-injection-classifier/) · [2](https://huggingface.co/meta-llama/Llama-Prompt-Guard-2-86M/discussions/17)
- **Popularity:** 101 Hugging Face likes · 8,812 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48366696)

### Llama Prompt Guard 2 (86M)

**neural-model** · by Meta · 86M backbone (about 279M counting embeddings) params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, browser · licence: Llama 4 Community License (gated, manual approval) · released 2025-04 · maintained

- **What it does:** A multilingual mDeBERTa-based classifier that labels a prompt as benign or as an explicit jailbreak or injection attempt. Version 2 narrowed its scope to explicit jailbreak techniques compared with version 1.
- **Good at:** Fast, tiny first-pass screening of user messages; ONNX ports exist for browser and edge use; pairs with Meta's LlamaFirewall.
- **Weak at:** Indirect injections hidden inside long tool output or documents; inputs past the 512-token window; encoded or obfuscated attacks; gated access means some researchers report being refused.
- **What people say:** A Hub user benchmarking it on realistic agent tool output reported it flags almost nothing at the default 0.5 threshold, yet the scores still separate attacks from benign text, so a much lower threshold works. Several Hub threads are people asking Meta to reset rejected access requests.
- **Links:** [Hugging Face](https://huggingface.co/meta-llama/Llama-Prompt-Guard-2-86M) · [Paper](https://arxiv.org/pdf/2505.03574)
- **Discussion:** [1](https://huggingface.co/meta-llama/Llama-Prompt-Guard-2-86M/discussions/17) · [2](https://huggingface.co/meta-llama/Llama-Prompt-Guard-2-86M/discussions/18)
- **Popularity:** 442 Hugging Face likes · 103,860 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48366696)

### LlamaFirewall

**library** · by Meta · n/a (wraps Prompt Guard 2, AlignmentCheck, CodeShield) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: mixed per component; see the PurpleLlama repo · released 2025-05 · maintained

- **What it does:** An open guardrail framework for agents that chains Prompt Guard 2 for inputs, an AlignmentCheck reasoner that audits an agent's chain of thought for goal hijacking, and CodeShield for insecure generated code.
- **Good at:** One of the few open attempts to monitor agent behaviour, not only input text.
- **Weak at:** AlignmentCheck needs a capable LLM; licensing of the parts differs; Prompt Guard 2's gating carries over.
- **What people say:** Users reported a CodeShield deprecation warning on newer Python, which has since been fixed. Contributors have expanded the regex scanner with more agent-threat rules.
- **Links:** [Repo](https://github.com/meta-llama/PurpleLlama) · [Paper](https://arxiv.org/pdf/2505.03574)
- **Discussion:** [1](https://github.com/meta-llama/PurpleLlama/pull/83) · [2](https://github.com/meta-llama/PurpleLlama/pull/206)
- **Popularity:** 4,500 GitHub stars

### mmBERT-32K jailbreak detector (vLLM Semantic Router)

**neural-model** · by vLLM Semantic Router project · 308M params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** An mmBERT backbone extended to 32K tokens and LoRA-merged for jailbreak and prompt-injection detection; it is one of the signals the vLLM Semantic Router runs in front of a model fleet.
- **Good at:** Long inputs (32K window) and multilingual use; short classic jailbreak phrases like 'DAN' are caught reliably per the card.
- **Weak at:** Mainly documented as a router component rather than a standalone product.
- **Research note (no link, unverified):** The project itself is popular, but this specific checkpoint has little discussion.
- **Links:** [Hugging Face](https://huggingface.co/vllm-sr/mmbert32k-jailbreak-detector-merged) · [Repo](https://github.com/vllm-project/semantic-router) · [Paper](https://arxiv.org/pdf/2510.08731)
- **Family** (as declared on Hugging Face): quantized from [vllm-sr/mmbert-32k-yarn](https://huggingface.co/vllm-sr/mmbert-32k-yarn)
- **Popularity:** 6,616 GitHub stars · 2 Hugging Face likes · 2,612 recent downloads · licence on record: apache-2.0

### ModernGuard-1

**neural-model** · by GuardionAI · 308M params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia · licence: not stated in Hub metadata; check the card · released 2026-01 · maintained

- **What it does:** A ModernBERT-style multilingual binary classifier for prompt injection and jailbreaks that also targets injected content inside data, built on an mmBERT backbone.
- **Good at:** Latency (the card claims tens of milliseconds) and very broad language coverage.
- **Weak at:** Licence and training data are not clearly stated; vendor-reported results only.
- **Research note (no link, unverified):** No substantial independent threads found.
- **Links:** [Hugging Face](https://huggingface.co/guardion/ModernGuard-1)
- **Family** (as declared on Hugging Face): fine-tuned from [mmBERT (small, base)](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#mmbert-small-base)
- **Popularity:** 7 Hugging Face likes · 4,204 recent downloads

### NemoGuard JailbreakDetect

**classical-method** · by NVIDIA · random forest on 768-d embeddings params · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: NVIDIA Open Model License · released 2025-01 · maintained

- **What it does:** A random-forest classifier over text embeddings from a companion embedding model that outputs a jailbreak probability; it plugs into NeMo Guardrails.
- **Good at:** Runs on plain x86 CPU with no deep-learning runtime beyond the embedding step; commercial use allowed.
- **Weak at:** Needs the matching embedding model; detects jailbreak phrasing, not indirect injection in documents.
- **Research note (no link, unverified):** Few threads; seen mostly as part of the NeMo Guardrails stack.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/NemoGuard-JailbreakDetect) · [Repo](https://github.com/NVIDIA-NeMo/Guardrails)
- **Popularity:** 7,628 GitHub stars · 29 Hugging Face likes · 304 recent downloads

### NeuralTrust prompt-guard-oss-small

**neural-model** · by NeuralTrust · ~140M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2026-08 · active

- **What it does:** Multilingual binary classifier for direct prompt-injection and jailbreak attempts, an openly licensed alternative to the gated Meta Prompt Guard.
- **Good at:** Permissive licence; multilingual; small enough for CPU.
- **Weak at:** Publisher-reported quality only; binary label, no span or severity.
- **Research note (no link, unverified):** Surfaced in 2026 searches as one of the few commercially usable small injection classifiers; treat self-reported results as unverified and test on your own traffic.
- **Links:** [Hugging Face](https://huggingface.co/NeuralTrust/prompt-guard-oss-small)
- **Family** (as declared on Hugging Face): quantized from [jhu-clsp/mmBERT-small](https://huggingface.co/jhu-clsp/mmBERT-small)
- **Popularity:** 1 Hugging Face likes · 1,038 recent downloads · licence on record: mit

### PIGuard (InjecGuard)

**neural-model** · by Academic (leolee99) · about 184M (DeBERTa-v3-base) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2024-10 · maintained

- **What it does:** A prompt-injection guard trained with a method that reduces over-defence, so it flags fewer harmless prompts that just contain trigger phrases. Code, data and weights are all open.
- **Good at:** Low false-alarm rate on benign look-alike text; fully open training recipe.
- **Weak at:** Research code, small user base, no agent-tool-output focus.
- **What people say:** A Hacker News commenter who had tried several guardrail frameworks said they were bothered by false positives elsewhere and found this one's rate low.
- **Links:** [Repo](https://github.com/leolee99/PIGuard) · [Paper](https://arxiv.org/pdf/2410.22770) · [Home](https://injecguard.github.io/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47631011)
- **Popularity:** 93 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/leolee99/PIGuard/issues/2) · [2](https://github.com/leolee99/PIGuard/issues/1)

### Prompt Injection Sentinel (Qualifire / Rogue Security)

**neural-model** · by Qualifire (now Rogue Security) · 396M (v1) / 596M (v2) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: gated; licence listed as 'other' on the Hub · released 2025-05 · maintained

- **What it does:** ModernBERT-large classifiers for prompt injection and jailbreak; v2 from Rogue Security followed the original Qualifire release.
- **Good at:** Reasonably popular open option with 8k-class context; its training data is reused by other projects.
- **Weak at:** Gated, so it cannot be bundled freely; licence is unclear.
- **What people say:** StackOne lists Qualifire data as one of the sources it trained its own small guard on, which suggests it is a trusted data source more than a drop-in model.
- **Links:** [Hugging Face](https://huggingface.co/qualifire/prompt-injection-sentinel)
- **Family** (as declared on Hugging Face): fine-tuned from [answerdotai/ModernBERT-large](https://huggingface.co/answerdotai/ModernBERT-large)
- **Discussion:** [1](https://www.stackone.com/blog/training-22mb-prompt-injection-classifier/)
- **Popularity:** 25 Hugging Face likes · 1,081 recent downloads · licence on record: other

### SGuard-JailbreakFilter-2B

**neural-model** · by Samsung SDS Research · 2.5B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-11 · maintained

- **What it does:** A 2.5B generative classifier that screens adversarial prompts and returns a binary confidence, released as a pair with a harmful-content filter.
- **Good at:** Wider jailbreak-technique coverage than the tiny encoders and tunable false-positive handling per the card; GGUF builds exist.
- **Weak at:** Larger and slower than encoder classifiers; little community feedback.
- **Research note (no link, unverified):** Download counts are modest and I found no substantive threads.
- **Links:** [Hugging Face](https://huggingface.co/SamsungSDS-Research/SGuard-JailbreakFilter-2B-v1)
- **Family** (as declared on Hugging Face): fine-tuned from [ibm-granite/granite-3.3-2b-instruct](https://huggingface.co/ibm-granite/granite-3.3-2b-instruct)
- **Popularity:** 17 Hugging Face likes · 673 recent downloads · licence on record: apache-2.0

### Shield Small (ZeroLeaks)

**neural-model** · by ZeroLeaks · 118M params · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: CC-BY-NC-4.0 (non-commercial; commercial needs separate licence) · released 2026 · active

- **What it does:** Prompt-injection classifier run from int8 ONNX weights on CPU.
- **Good at:** CPU-friendly.
- **Weak at:** Non-commercial licence blocks most production use.
- **Links:** [Hugging Face](https://huggingface.co/ZeroLeaks/shield-small)
- **Family** (as declared on Hugging Face): fine-tuned from [multilingual-e5 (small / base / large)](../retrieval-embeddings/text-embeddings.md#multilingual-e5-small--base--large)
- **Popularity:** 2 Hugging Face likes · 192 recent downloads · licence on record: cc-by-nc-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Shield Small is a 118M-parameter classifier for prompt injection and jailbreak detection.” [source](https://huggingface.co/ZeroLeaks/shield-small)

### StackOne Defender

**library** · by StackOne · 22M (MiniLM-L6), 23 MB int8 ONNX params · needs about 0.1 GB of memory (estimate) · runs on cpu, browser · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** A TypeScript (and Python) library that scans tool results before an agent acts on them, using a fine-tuned all-MiniLM-L6 model, sentence chunking and a density adjustment so one odd string does not trip the whole payload.
- **Good at:** Tiny download, inline use inside a serverless function, built around MCP-style tool payloads and hard-negative training on real connector data.
- **Weak at:** English default (a larger multilingual variant is about five times bigger); unfamiliar tool formats are still an open problem; real latency is above the authors' own target.
- **What people say:** The authors explain at length why they rejected both bigger DeBERTa models and Meta's guards for agent payloads. HN readers mostly engaged with the size and the training-data lessons.
- **Links:** [Repo](https://github.com/StackOneHQ/defender) · [Home](https://www.stackone.com/blog/training-22mb-prompt-injection-classifier/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48209184)
- **Popularity:** 140 GitHub stars · licence on record: Apache-2.0

### Wolf Defender (edge / small / base)

**neural-model** · by Patronus Studio · 80M / 141M / 308M params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2026-03 · active

- **What it does:** Prompt-injection and jailbreak detectors tuned for agents and untrusted content, shipped in three sizes with ONNX variants for CPU; v2 work focused on cutting false positives.
- **Good at:** CPU latency, multilingual input, tool-output and document scanning; versioned releases on the Hub.
- **Weak at:** Single-vendor evaluations; small community so far.
- **What people say:** A Show HN post about v2 centres on reducing false positives, and an adopter quoted on the card says it ran several times faster than other models they tried in a Spanish chatbot.
- **Links:** [Hugging Face](https://huggingface.co/patronus-studio/wolf-defender-prompt-injection) · [Home](https://patronus.studio/product/ai-models)
- **Family** (as declared on Hugging Face): quantized from [mmBERT (small, base)](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#mmbert-small-base)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49440151)
- **Popularity:** 33 Hugging Face likes · 11,001 recent downloads · licence on record: apache-2.0

### Arch-Guard

**neural-model** · by Katanemo · about 86M backbone (279M with embeddings) params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024-08 · stale

- **What it does:** A jailbreak-only classifier fine-tuned from Prompt Guard, with CPU and GPU builds, used inside Katanemo's agent proxy.
- **Good at:** Permissive licence and CPU build for the proxy it ships with.
- **Weak at:** Not updated since 2025; jailbreak detection only; newer models cover more.
- **Research note (no link, unverified):** Very little independent discussion.
- **Links:** [Hugging Face](https://huggingface.co/katanemo/Arch-Guard)
- **Family** (as declared on Hugging Face): fine-tuned from [Prompt-Guard-86M (v1)](../agents-safety/prompt-injection-detection.md#prompt-guard-86m-v1)
- **Popularity:** 19 Hugging Face likes · 387 recent downloads · licence on record: mit

### LLM Guard (ProtectAI)

**library** · by ProtectAI · n/a (bundles DeBERTa scanners) params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023-07 · superseded

- **What it does:** A Python toolkit of input and output scanners (injection, PII, toxicity, secrets and more) that wraps ProtectAI's DeBERTa models and regex checks.
- **Good at:** Broad scanner catalogue with a simple API; still widely forked.
- **Weak at:** Archived in July 2026 and its models are no longer maintained; slow cold start with several transformer models loaded.
- **What people say:** Still shows up in tutorials; the archive notice means new projects tend to look at newer detectors.
- **Links:** [Repo](https://github.com/protectai/llm-guard)
- **Discussion:** [1](https://huggingface.co/protectai/deberta-v3-base-prompt-injection-v2/discussions/8)
- **Popularity:** 3,225 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/protectai/llm-guard/issues/104) · [2](https://github.com/protectai/llm-guard/issues/49) · [3](https://github.com/protectai/llm-guard/issues/36)

### Prompt-Guard-86M (v1)

**neural-model** · by Meta · 86M backbone (about 279M counting embeddings) params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Llama 3.1 Community License (gated) · released 2024-07 · superseded

- **What it does:** The first Prompt Guard, a three-way classifier (benign, injection, jailbreak) on mDeBERTa.
- **Good at:** Historic baseline still pulled from the Hub; separate injection label that v2 dropped.
- **Weak at:** Known to be bypassed with simple tricks such as spacing out letters; replaced by v2.
- **What people say:** Press coverage at launch showed it defeated by inserting spaces between characters, which started the 'classifiers are not boundaries' debate.
- **Links:** [Hugging Face](https://huggingface.co/meta-llama/Prompt-Guard-86M)
- **Family** (as declared on Hugging Face): others here built on it: [Arch-Guard](../agents-safety/prompt-injection-detection.md#arch-guard)
- **Discussion:** [1](https://www.theregister.com/2024/07/29/meta_ai_safety/)
- **Popularity:** 436 Hugging Face likes · 18,996 recent downloads · licence on record: llama3.1

### ProtectAI deberta-v3-base-prompt-injection-v2

**neural-model** · by ProtectAI · 184M (a small v2 variant also exists) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, browser · licence: Apache-2.0 · released 2024-04 · stale

- **What it does:** A DeBERTa-v3-base classifier giving SAFE or INJECTION for text; it was the most downloaded open injection detector for two years and is the default inside LLM Guard.
- **Good at:** Plain-text direct injections, easy ONNX export, long track record, commercial-friendly licence.
- **Weak at:** The model card quick start truncates at 512 tokens, so an attack placed after padding is never seen; recognises attacks alone but misses most once embedded in realistic tool output; the project is archived.
- **What people say:** Hub threads document that it caught every attack string when scored alone but only about one in five once embedded in agent tool output, and that padding past 512 tokens hides an injection completely. Another user reports poor results on their own eval and a third points to a maintained drop-in successor.
- **Links:** [Hugging Face](https://huggingface.co/protectai/deberta-v3-base-prompt-injection-v2)
- **Family** (as declared on Hugging Face): quantized from [DeBERTa-v3 (xsmall to large) and mDeBERTa-v3](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#deberta-v3-xsmall-to-large-and-mdeberta-v3)
- **Discussion:** [1](https://huggingface.co/protectai/deberta-v3-base-prompt-injection-v2/discussions/9) · [2](https://huggingface.co/protectai/deberta-v3-base-prompt-injection-v2/discussions/11) · [3](https://huggingface.co/protectai/deberta-v3-base-prompt-injection-v2/discussions/7)
- **Popularity:** 131 Hugging Face likes · 354,261 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “This model is a fine-tuned version of microsoft/deberta-v3-base specifically developed to detect and classify prompt injection attacks which can manipulate language models into producing unintended outputs.” [source](https://huggingface.co/protectai/deberta-v3-base-prompt-injection-v2)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “It does not detect jailbreak attacks or handle non-English prompts, which may limit its applicability in diverse linguistic environments or against advanced adversarial techniques.” “Additionally, we do not recommend using this scanner for system prompts, as it produces false-positives.” [source](https://huggingface.co/protectai/deberta-v3-base-prompt-injection-v2)

### Vigil and Rebuff (heuristic and canary scanners)

**classical-method** · by community (deadbits) / ProtectAI · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2023 · stale

- **What it does:** Rule-based layers for injection detection: YARA and regex signatures, vector similarity against known attacks, and canary tokens that reveal prompt leakage; Rebuff adds a self-hardening attack database.
- **Good at:** Zero model weights, transparent, trivially auditable and easy to extend for known strings.
- **Weak at:** Misses paraphrased and novel attacks; both repos are alpha or archived and untouched for over a year.
- **Research note (no link, unverified):** Both describe themselves as prototypes that cannot give full protection, and the Rebuff repository is archived.
- **Links:** [Repo](https://github.com/deadbits/vigil-llm)
- **Popularity:** 512 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Vigil is a Python library and REST API for assessing Large Language Model prompts and responses against a set of scanners to detect prompt injections, jailbreaks, and other potential threats.” [source](https://github.com/deadbits/vigil-llm)
- **Discussions that name it:** [1](https://github.com/deadbits/vigil-llm/issues/26) · [2](https://github.com/deadbits/vigil-llm/pull/68) · [3](https://github.com/deadbits/vigil-llm/issues/49) · [4](https://github.com/deadbits/vigil-llm/issues/73) · [5](https://github.com/deadbits/vigil-llm/pull/67)

## Where to watch

- huggingface.co/meta-llama
- huggingface.co/Horizon-Labs
- huggingface.co/patronus-studio
- huggingface.co/vllm-sr
- AgentDojo and its Hub discussion threads on detector evaluation
- arXiv cs.CR on guard evasion
- Hacker News 'prompt injection classifier' posts
