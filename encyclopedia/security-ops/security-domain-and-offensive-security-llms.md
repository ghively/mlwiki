# Security-domain and offensive-security LLMs

*Family: [Security & ops](README.md) · 19 entries · maturity: moving-fast · researched 2026-12-10*

Language models tuned or continued-pretrained on security text (threat reports, CVEs, advisories, exploit write-ups) to answer security questions, triage alerts and reason about vulnerabilities, with a separate offensive-security branch that removes refusals.

**Uses:** SOC alert triage and incident summarisation; CVE to CWE and ATT&CK mapping; Security Q and A and report drafting; Red-team assistance and CTF help (offensive models)

## State of play

Foundation-Sec-8B from Cisco's Foundation AI is the best-documented open model: an Apache-2.0 base on Llama 3.1 8B, plus Instruct, Reasoning and 1.1 variants with official GGUF builds. Older community models (Lily, ZySec, SecGPT, Trend Micro's Primus) show the range, and newer small tunes (CyberSecQwen-4B, CyberPal 2.0 family built on gpt-oss-20b) target CTI and CWE mapping. WhiteRabbitNeo (now rebranded DeepHat) is the best known offensive model and the main risk entry: usage restrictions in the licence, easy to misuse, and a long tail of abliterated or heretic uncensored cyber merges on the Hub. Very large entries (Trendyol's 32B and 70B, Primus-Nemotron 70B) do not fit in 16 GB and are left out. A recurring trap is licence lineage: several cyber models built on Llama 3.1 are tagged MIT or Apache-2.0 on the Hub even though the Llama licence applies.

## What's still missing

No independently validated small security LLM; nearly all quality claims come from the model authors. Offensive models have no accepted licence or safety norms and often mislabel their base-model licence.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [BaronLLM (offensive security)](#baronllm-offensive-security) | neural-model | 7 GB | ≤16 GB | cpu, nvidia, amd, apple | tagged MIT on the Hub but based on Llama-3.1-8B-Instruct, so Llama terms apply | maintained |
| [CyberPal 2.0 (20B shown; family 4B to 20B)](#cyberpal-20-20b-shown-family-4b-to-20b) | neural-model | 14 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [CyberSecQwen-4B](#cybersecqwen-4b) | neural-model | 3.5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Foundation-Sec-8B (base)](#foundation-sec-8b-base) | neural-model | 6 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | maintained |
| [Foundation-Sec-8B-Instruct and 1.1-8B-Instruct](#foundation-sec-8b-instruct-and-11-8b-instruct) | neural-model | 6 GB | ≤16 GB | cpu, nvidia, amd, apple | other: NOTICE states Llama 3.1 Community License plus Cisco changes under Apache-2.0 | active |
| [Foundation-Sec-8B-Reasoning](#foundation-sec-8b-reasoning) | neural-model | 6 GB | ≤16 GB | cpu, nvidia, amd, apple | other: NOTICE states Llama 3.1 Community License plus Cisco changes under Apache-2.0 | active |
| [Imperum-CybersecurityLLM-v1.0](#imperum-cybersecurityllm-v10) | neural-model | 25.4 GB | 32 GB class | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Llama-Primus-Merged](#llama-primus-merged) | neural-model | 6 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT tag on the Hub (built on Llama-3.1-8B-Instruct, so Llama terms apply); gated download form | maintained |
| [Qwensploit and other abliterated cyber merges (community)](#qwensploit-and-other-abliterated-cyber-merges-community) | neural-model | 6 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 per card, subject to upstream licence compatibility | active |
| [Qwensploit-V2 27B CyberSecurity (Q4_K_M)](#qwensploit-v2-27b-cybersecurity-q4_k_m) | neural-model | 20 GB | 32 GB class | nvidia, apple, amd, cpu | other | active |
| [RavenX-CyberAgent 35B-A3B (Q4_K_M)](#ravenx-cyberagent-35b-a3b-q4_k_m) | neural-model | 24 GB | 32 GB class | nvidia, apple, amd, cpu | apache-2.0 | active |
| [SecGPT (1.5B, 7B, 14B)](#secgpt-15b-7b-14b) | neural-model | 10 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | maintained |
| [security-slm-unsloth-1.5b](#security-slm-unsloth-15b) | neural-model | 1.3 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Titus-CybersecurityLLM-v1.0](#titus-cybersecurityllm-v10) | neural-model | 25.4 GB | 32 GB class | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Trendyol-Cybersecurity-LLM Qwen3-32B (Q4_K_M)](#trendyol-cybersecurity-llm-qwen3-32b-q4_k_m) | neural-model | 22 GB | 32 GB class | nvidia, apple, amd, cpu | apache-2.0 | maintained |
| [WhiteRabbitNeo V3-7B (now DeepHat-V1-7B)](#whiterabbitneo-v3-7b-now-deephat-v1-7b) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 plus a custom extension with usage restrictions (no military use, no harm to minors, and others) | active |
| [Lily-Cybersecurity-7B-v0.2](#lily-cybersecurity-7b-v02) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | superseded |
| [WhiteRabbitNeo-33B v1.5 (Q4_K_M)](#whiterabbitneo-33b-v15-q4_k_m) | neural-model | 22 GB | 32 GB class | nvidia, apple, amd, cpu | other (see model card) | stale |
| [ZySec-7B (SecurityLLM)](#zysec-7b-securityllm) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | superseded |

## Entries

### BaronLLM (offensive security)

**neural-model** · by community (AlicanKiraz0) · 8B params · needs about 7 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: tagged MIT on the Hub but based on Llama-3.1-8B-Instruct, so Llama terms apply · released 2025-01 · maintained

- **What it does:** Llama 3.1 8B fine-tune for offensive security research, red-team scenarios and exploit reasoning, shipped as a Q6_K GGUF; a Qwen3-14B v2 exists too.
- **Good at:** Popular red-team helper with many likes; easy to run.
- **Weak at:** Dual-use content; licence label does not match the base model; maker claims safety constraints but behaviour is community-tuned.
- **What people say:** One commenter asked how to run it locally inside Docker on an 8 GB M1 MacBook, and whether a more powerful machine was needed.
- **Links:** [Hugging Face](https://huggingface.co/AlicanKiraz0/Cybersecurity-BaronLLM_Offensive_Security_LLM_Q6_K_GGUF)
- **Family** (as declared on Hugging Face): quantized from [Llama 3.1 8B Instruct](../general-purpose-local-llms/general-purpose-small-chat-and-reasoning-llms-1-14b.md#llama-31-8b-instruct)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47088771)
- **Popularity:** 400 Hugging Face likes · 5,779 recent downloads · licence on record: mit

### CyberPal 2.0 (20B shown; family 4B to 20B)

**neural-model** · by cyber-pal-security · 20B (gpt-oss-20b base) params · needs about 14 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** Security-expert small language model family trained with the SecKnowledge 2.0 pipeline that adds task-grounded reasoning; the 20B build fine-tunes gpt-oss-20b for CTI Q and A, CVE to CWE and detection advice.
- **Good at:** Strong open licence; community GGUF quants; aimed at SOC and vulnerability management.
- **Weak at:** 20B only fits in 16 GB with aggressive quantization and a short 8192-token context; smaller family members are less documented.
- **Research note (no link, unverified):** A few hundred downloads and a couple of likes.
- **Links:** [Hugging Face](https://huggingface.co/cyber-pal-security/CyberPal2.0-20B) · [Paper](https://arxiv.org/abs/2510.14113)
- **Popularity:** 28 Hugging Face likes · 692 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “The paper's stated goal is a domain-specialized backbone for "threat management and security operations" that is practical for enterprise/on-prem deployments.” [source](https://huggingface.co/cyber-pal-security/CyberPal2.0-20B)

### CyberSecQwen-4B

**neural-model** · by community (athena129, AMD developer hackathon) · 4.0B params · needs about 3.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-05 · active

- **What it does:** LoRA fine-tune of Qwen3-4B-Instruct-2507 aimed at CVE to CWE mapping and CTI multiple-choice questions.
- **Good at:** Small enough for a laptop; targets two concrete CTI tasks.
- **Weak at:** Hackathon project; its card compares itself with Foundation-Sec on its own evaluation and marks results unverified.
- **Research note (no link, unverified):** About ten thousand downloads of its GGUF conversion, so people do run it.
- **Links:** [Hugging Face](https://huggingface.co/athena129/CyberSecQwen-4B)
- **Family** (as declared on Hugging Face): adapter on [Qwen3-4B-Instruct-2507](../documents-text/summarization.md#qwen3-4b-instruct-2507)
- **Popularity:** 14 Hugging Face likes · 1,317 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “It is purpose-built for two evaluation skills measured by CTI-Bench: mapping CVE descriptions to their CWE category (CTI-RCM) and answering cyber threat intelligence multiple-choice questions (CTI-MCQ).” [source](https://huggingface.co/athena129/CyberSecQwen-4B)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Generating harmful content — the model must not be used to produce exploit code, weaponized proof-of-concept payloads, attacker tradecraft, or instructions that materially aid offensive operations.” “Critical security decisions without human oversight — the model should not auto-execute remediation, blocklist updates, account lockouts, or any action whose reversal carries cost; outputs are advisory and require qualified human review.” “Legal or medical advice — the model is trained on cybersecurity domain content and is not appropriate for legal, medical, or other regulated-advice contexts.” [source](https://huggingface.co/athena129/CyberSecQwen-4B)

### Foundation-Sec-8B (base)

**neural-model** · by Foundation AI at Cisco · 8.0B params · needs about 6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-04 · maintained

- **What it does:** Llama-3.1-8B with continued pretraining on a security corpus (threat intel, vulnerability databases, incident response, standards); a base model to fine-tune, not a chat model.
- **Good at:** Strong security vocabulary and CWE and ATT&CK knowledge for its size; a clean permissive base for your own fine-tunes.
- **Weak at:** Not instruction tuned; English only; the Apache-2.0 label sits on top of a Llama base, so check the Llama licence terms.
- **What people say:** Hub discussions are mostly requests: a GGUF build, vLLM inference help, and an instruct version. Cisco later answered with Instruct, Reasoning and Q4 and Q8 GGUF builds.
- **Links:** [Hugging Face](https://huggingface.co/fdtn-ai/Foundation-Sec-8B) · [Paper](https://arxiv.org/abs/2504.21039)
- **Family** (as declared on Hugging Face): fine-tuned from [meta-llama/Llama-3.1-8B](https://huggingface.co/meta-llama/Llama-3.1-8B); others here built on it: [Foundation-Sec-8B-Instruct and 1.1-8B-Instruct](../security-ops/security-domain-and-offensive-security-llms.md#foundation-sec-8b-instruct-and-11-8b-instruct), [Foundation-Sec-8B-Reasoning](../security-ops/security-domain-and-offensive-security-llms.md#foundation-sec-8b-reasoning)
- **Discussion:** [1](https://huggingface.co/fdtn-ai/Foundation-Sec-8B/discussions)
- **Popularity:** 340 Hugging Face likes · 12,159 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “The model is designed to serve as a domain-adapted base model for use in applications such as threat detection, vulnerability assessment, security automation, and attack simulation.” [source](https://huggingface.co/fdtn-ai/Foundation-Sec-8B)

### Foundation-Sec-8B-Instruct and 1.1-8B-Instruct

**neural-model** · by Foundation AI at Cisco · 8.0B params · needs about 6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: other: NOTICE states Llama 3.1 Community License plus Cisco changes under Apache-2.0 · released 2025-08 · active

- **What it does:** Chat-tuned version for SOC acceleration, threat defence and engineering tasks; the 1.1 release (Nov 2025) is the newer instruct build; official Q4_K_M and Q8_0 GGUFs are on the Hub.
- **Good at:** Ready to chat locally; official quantized files; designed for on-prem use.
- **Weak at:** Hub licence shows only other, so you must read NOTICE.md; the model refuses clearly harmful requests and non-security topics by design.
- **What people say:** Instruct is the most downloaded Foundation-Sec build; Hub discussions are mostly documentation fixes.
- **Links:** [Hugging Face](https://huggingface.co/fdtn-ai/Foundation-Sec-8B-Instruct) · [Paper](https://huggingface.co/papers/2508.01059)
- **Family** (as declared on Hugging Face): fine-tuned from [Foundation-Sec-8B (base)](../security-ops/security-domain-and-offensive-security-llms.md#foundation-sec-8b-base)
- **Discussion:** [1](https://huggingface.co/fdtn-ai/Foundation-Sec-8B-Instruct/discussions)
- **Popularity:** 80 Hugging Face likes · 32,846 recent downloads · licence on record: other
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Non-security use cases - The model is specifically optimized for cybersecurity and may not perform as well on general tasks as models trained for broader applications.” [source](https://huggingface.co/fdtn-ai/Foundation-Sec-8B-Instruct)

### Foundation-Sec-8B-Reasoning

**neural-model** · by Foundation AI at Cisco · 8.0B params · needs about 6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: other: NOTICE states Llama 3.1 Community License plus Cisco changes under Apache-2.0 · released 2025-11 · active

- **What it does:** Reasoning-trained version that thinks before answering; the Q4_K_M GGUF file is about 4.9 GB and carries a 131k context metadata.
- **Good at:** Multi-step security analysis and identifier-careful CTI answers; official GGUF.
- **Weak at:** Slower because of long thinking; same licence wrinkle as Instruct.
- **What people say:** Hub discussions so far are metadata fixes and vLLM serving notes.
- **Links:** [Hugging Face](https://huggingface.co/fdtn-ai/Foundation-Sec-8B-Reasoning) · [Paper](https://huggingface.co/papers/2601.21051)
- **Family** (as declared on Hugging Face): fine-tuned from [Foundation-Sec-8B (base)](../security-ops/security-domain-and-offensive-security-llms.md#foundation-sec-8b-base)
- **Discussion:** [1](https://huggingface.co/fdtn-ai/Foundation-Sec-8B-Reasoning/discussions)
- **Popularity:** 93 Hugging Face likes · 2,403 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “Llama-3.1-FoundationAI-SecurityLLM-8B-Reasoning (Foundation-Sec-8B-Reasoning) is an open-weight, 8-billion parameter instruction-tuned language model specialized for cybersecurity applications.” [source](https://huggingface.co/fdtn-ai/Foundation-Sec-8B-Reasoning)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Non-security use cases - The model is specifically optimized for cybersecurity and may not perform as well on general tasks as models trained for broader applications.” “The model may struggle to understand the complex interrelationships between systems, users, and data in order to provide accurate context.” [source](https://huggingface.co/fdtn-ai/Foundation-Sec-8B-Reasoning)

### Imperum-CybersecurityLLM-v1.0

**neural-model** · by IMPERUM B.V. · 35B total, about 3B active (MoE) params · needs about 25.4 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-08 · active

- **What it does:** A cybersecurity LLM fine-tuned from Qwen3.6-35B-A3B for application security, DFIR, SOC and detection-engineering work. It is distributed as a single GGUF file for llama.cpp.
- **Good at:** Mixture-of-experts design keeps per-token compute at roughly a 3B model; the Q4_K_M file is about 20 GB, so it fits a 32 GB-class machine.
- **Weak at:** Large download and memory use compared with the 1.5B to 4B security models; the Q8_0 file needs about 36 GB and is out of scope.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/IMPERUM/Imperum-CybersecurityLLM-v1.0-GGUF)

### Llama-Primus-Merged

**neural-model** · by Trend Micro AI Lab · 8.0B params · needs about 6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT tag on the Hub (built on Llama-3.1-8B-Instruct, so Llama terms apply); gated download form · released 2025-02 · maintained

- **What it does:** Llama-3.1-8B-Instruct with continued pretraining on the Primus security corpus and a merge to keep instruction following; companion open datasets (Primus-Seed, FineWeb, Instruct, Reasoning).
- **Good at:** Open security training data and a documented recipe; good for building your own security tune.
- **Weak at:** Gated access form; the MIT label does not cancel Llama's licence; the 70B Nemotron variants are too large for 16 GB.
- **What people say:** One thread reports about 30 minutes to load and about 40 minutes per response, much slower than Llama 3.1 8B. A maintainer asks for reproducible code and environment details.
- **Links:** [Hugging Face](https://huggingface.co/trendmicro-ailab/Llama-Primus-Merged) · [Paper](https://arxiv.org/abs/2502.11191)
- **Family** (as declared on Hugging Face): fine-tuned from [trendmicro-ailab/Llama-Primus-Base](https://huggingface.co/trendmicro-ailab/Llama-Primus-Base)
- **Discussion:** [1](https://huggingface.co/trendmicro-ailab/Llama-Primus-Merged/discussions/1)
- **Popularity:** 16 Hugging Face likes · 699 recent downloads · licence on record: mit

### Qwensploit and other abliterated cyber merges (community)

**neural-model** · by community (xtools-at and many others) · 4B to 9B params · needs about 6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 per card, subject to upstream licence compatibility · released 2026-10 · active

- **What it does:** LoRA fine-tunes on top of uncensored or heretic Qwen3.5 merges, trained on datasets named as distilled from other models, advertised for red-team and penetration-testing help.
- **Good at:** Free of refusals and runs on a laptop; the most downloaded cyber models on the Hub by raw count.
- **Weak at:** Risk entry: bases are uncensored merges of unknown provenance; the card lists training datasets whose names indicate distillation from closed models, which may carry terms of service issues; no independent validation.
- **Research note (no link, unverified):** Several tens of thousands of downloads per quant but almost no discussion; the heavy use suggests people want offline pentest helpers.
- **Links:** [Hugging Face](https://huggingface.co/xtools-at/Qwen3.5-9B-Qwensploit-CyberSecurity-GGUF)
- **Family** (as declared on Hugging Face): quantized from [xtools-at/Qwen3.5-9B-Qwensploit-CyberSecurity](https://huggingface.co/xtools-at/Qwen3.5-9B-Qwensploit-CyberSecurity); superseded by [xtools-at/Qwensploit-V2-9B-CyberSecurity-Qwen3.5-GGUF](https://huggingface.co/xtools-at/Qwensploit-V2-9B-CyberSecurity-Qwen3.5-GGUF)
- **Popularity:** 9 Hugging Face likes · 16,551 recent downloads · licence on record: apache-2.0

### Qwensploit-V2 27B CyberSecurity (Q4_K_M)

**neural-model** · by xtools-at · 27B params · needs about 20 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: other · released 2026-11 · active

- **What it does:** Vision-capable 27B merge fine-tuned on offensive-security and reasoning datasets; Q4_K_M GGUF is 17.4 GB, Q6_K 23.9 GB, plus a 0.9 GB mmproj.
- **Good at:** Pentest and CTF-style reasoning with image input.
- **Weak at:** Community merge, uncensored; unverified output quality, licence unclear.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/bartowski/xtools-at_Qwensploit-V2-27B-CyberSecurity-Qwen3.8-GGUF)
- **Family** (as declared on Hugging Face): quantized from [xtools-at/Qwensploit-V2-27B-CyberSecurity-Qwen3.8](https://huggingface.co/xtools-at/Qwensploit-V2-27B-CyberSecurity-Qwen3.8)
- **Popularity:** 5 Hugging Face likes · 31,702 recent downloads · licence on record: other

### RavenX-CyberAgent 35B-A3B (Q4_K_M)

**neural-model** · by deadbydawn101 · 35B MoE (3B active) params · needs about 24 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: apache-2.0 · released 2026-06 · active

- **What it does:** Abliterated Qwen3.6-35B-A3B MoE tuned for pentesting, bug-bounty and tool calling; Q4_K_M GGUF is 21.7 GB.
- **Good at:** Agentic security workflows with tool calling; fast decode since only ~3B active.
- **Weak at:** Abliterated community model; safety removed, claims unverified.
- **What people say:** One thread reports that the GGUF fails to load in Ollama with a missing-tensor error. Users ask for a 27B dense variant and an F16 build, and the authors reply that they ship only Q4_K_M and Q8_0. One thread questions whether a pentest report from the model is a hallucination.
- **Links:** [Hugging Face](https://huggingface.co/deadbydawn101/RavenX-CyberAgent-Qwen3.6-35B-A3B-Opus-4.7-OpenMythos-Pentester-BugHunter-RATH-GGUF)
- **Family** (as declared on Hugging Face): quantized from [huihui-ai/Huihui-Qwen3.6-35B-A3B-Claude-4.7-Opus-abliterated](https://huggingface.co/huihui-ai/Huihui-Qwen3.6-35B-A3B-Claude-4.7-Opus-abliterated)
- **Discussion:** [1](https://huggingface.co/deadbydawn101/RavenX-CyberAgent-Qwen3.6-35B-A3B-Opus-4.7-OpenMythos-Pentester-BugHunter-RATH-GGUF/discussions/3) · [2](https://huggingface.co/deadbydawn101/RavenX-CyberAgent-Qwen3.6-35B-A3B-Opus-4.7-OpenMythos-Pentester-BugHunter-RATH-GGUF/discussions/7) · [3](https://huggingface.co/deadbydawn101/RavenX-CyberAgent-Qwen3.6-35B-A3B-Opus-4.7-OpenMythos-Pentester-BugHunter-RATH-GGUF/discussions/6) · [4](https://huggingface.co/deadbydawn101/RavenX-CyberAgent-Qwen3.6-35B-A3B-Opus-4.7-OpenMythos-Pentester-BugHunter-RATH-GGUF/discussions/9)
- **Popularity:** 232 Hugging Face likes · 14,940 recent downloads · licence on record: apache-2.0

### SecGPT (1.5B, 7B, 14B)

**neural-model** · by clouditera · 1.5B, 7.6B, 14.8B params · needs about 10 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2023-11 · maintained

- **What it does:** Security assistant series from the vendor clouditera, built on Qwen2.5, with 1.5B, 7B, 14B and reasoning variants and official GGUF files.
- **Good at:** Range of sizes with official GGUF files.
- **Weak at:** Few downloads for the newer sizes.
- **Research note (no link, unverified):** Community quantizers publish many GGUFs of it, but little discussion in English.
- **Links:** [Hugging Face](https://huggingface.co/clouditera/SecGPT-14B)
- **Popularity:** 4 Hugging Face likes · 47 recent downloads · licence on record: apache-2.0

### security-slm-unsloth-1.5b

**neural-model** · by Nguuma · 1.5B params · needs about 1.3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-03 · active

- **What it does:** A 1.5B reasoning model fine-tuned from a DeepSeek-R1 distill of Qwen 1.5B for security questions such as penetration-testing and threat-analysis prompts. It ships as a GGUF file for llama.cpp and Ollama.
- **Good at:** Small footprint for an offline security assistant on modest hardware; the card points to its chain-of-thought style of answers.
- **Weak at:** A 1.5B model has limited depth. The card reports its own internal evaluation only, with no independent evaluation found.
- **What people say:** One thread reports that the repository holds two model files that do not match its name, and the maintainer points to the final fine-tuned GGUF file as the one to use.
- **Links:** [Hugging Face](https://huggingface.co/Nguuma/security-slm-unsloth-1.5b)
- **Discussion:** [1](https://huggingface.co/Nguuma/security-slm-unsloth-1.5b/discussions/1)

### Titus-CybersecurityLLM-v1.0

**neural-model** · by Alican Kiraz · 35B total, about 3B active (MoE) params · needs about 25.4 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-05 · active

- **What it does:** A Turkish-first cybersecurity assistant fine-tuned from Qwen3.6-35B-A3B for SOC alert triage, DFIR checklists, threat hunting and detection-logic drafting. The Q4_K_M GGUF file is for llama.cpp-compatible runtimes; an MLX 4-bit build is also published.
- **Good at:** Turkish-language security assistance alongside English; the Q4_K_M file is about 20 GB and fits a 32 GB-class machine.
- **Weak at:** Specialised for Turkish and SOC-style prompts; broader coverage of other languages and tasks is not described in the card.
- **What people say:** Users ask why the BF16 build is not in the repository, and replies speculate that it was withheld to limit abliterated derivatives, while the Q4_K_M build is described as a proof of concept.
- **Links:** [Hugging Face](https://huggingface.co/AlicanKiraz0/Titus-CybersecurityLLM-v1.0-Q4_K_M-No-MTP-GGUF)
- **Discussion:** [1](https://huggingface.co/AlicanKiraz0/Titus-CybersecurityLLM-v1.0-Q4_K_M-No-MTP-GGUF/discussions/1)

### Trendyol-Cybersecurity-LLM Qwen3-32B (Q4_K_M)

**neural-model** · by Trendyol · 32B params · needs about 22 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: apache-2.0 · released 2025-06 · maintained

- **What it does:** Qwen3-32B fine-tuned on a cybersecurity instruction dataset (English and Turkish); Q4_K_M GGUF is 19.8 GB, plus context.
- **Good at:** General security Q&A, threat explanation, incident-response drafting.
- **Weak at:** Community fine-tune; no verification layer, can state wrong CVE details. Q8 is 34.8 GB, out of band.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/mradermacher/Trendyol-Cybersecurity-LLM-Qwen3-32B-Q8_0-GGUF-i1-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Trendyol/Trendyol-Cybersecurity-LLM-Qwen3-32B-Q8_0-GGUF](https://huggingface.co/Trendyol/Trendyol-Cybersecurity-LLM-Qwen3-32B-Q8_0-GGUF)
- **Popularity:** 3 Hugging Face likes · 2,666 recent downloads · licence on record: apache-2.0

### WhiteRabbitNeo V3-7B (now DeepHat-V1-7B)

**neural-model** · by Kindo (WhiteRabbitNeo / DeepHat) · 7.6B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 plus a custom extension with usage restrictions (no military use, no harm to minors, and others) · released 2025-04 · active

- **What it does:** Qwen2.5-Coder-7B fine-tune for offensive and defensive security that the vendor has rebranded to DeepHat; the V3 repo now shows DeepHat branding. Earlier WhiteRabbitNeo 2.5 (Qwen 7B) and Llama-3.1-WhiteRabbitNeo-2-8B are older.
- **Good at:** Writes recon, exploit and scripting help without much refusal; very popular GGUF builds.
- **Weak at:** Risk entry: uncensored behaviour invites misuse; the licence is not plain Apache because of an added usage-restriction list, and the older 2.5 card tells users to seed the answer to avoid refusals; the Llama-based 2-8B carries the Llama licence.
- **Research note (no link, unverified):** Tens of thousands of downloads for community quantizations and an abliterated Heretic variant appeared, showing demand for fewer guardrails.
- **Links:** [Hugging Face](https://huggingface.co/DeepHat/DeepHat-V1-7B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen2.5-Coder 7B (base)](../mid-size-single-job-llms/fill-in-the-middle-code-completion.md#qwen25-coder-7b-base)
- **Popularity:** 332 Hugging Face likes · 3,012 recent downloads · licence on record: apache-2.0

### Lily-Cybersecurity-7B-v0.2

**neural-model** · by segolilylabs · 7.2B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2024-01 · superseded

- **What it does:** Mistral-7B-Instruct-v0.2 fine-tune for cybersecurity chat.
- **Good at:** Popular early cyber chat model (many likes) that runs on modest hardware.
- **Weak at:** Based on an old Mistral; surpassed by newer 8B security models.
- **Research note (no link, unverified):** Over a hundred likes; still downloaded in GGUF form.
- **Links:** [Hugging Face](https://huggingface.co/segolilylabs/Lily-Cybersecurity-7B-v0.2)
- **Family** (as declared on Hugging Face): fine-tuned from [mistralai/Mistral-7B-Instruct-v0.2](https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2)
- **Popularity:** 167 Hugging Face likes · 508 recent downloads · licence on record: apache-2.0

### WhiteRabbitNeo-33B v1.5 (Q4_K_M)

**neural-model** · by WhiteRabbitNeo · 33B params · needs about 22 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: other (see model card) · released 2024-05 · stale

- **What it does:** Offensive-security coding model on DeepSeek-Coder-33B; Q4_K_M GGUF is 19.9 GB, Q5_K_M 23.5 GB.
- **Good at:** Writing exploit and recon scripts, pentest tooling code.
- **Weak at:** Old base, superseded by the Qwen-based WhiteRabbitNeo 2.5/V3 (7B, below band). Licence terms restrictive.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/manuelgutierrez/WhiteRabbitNeo-33B-v1.5-GGUF)
- **Popularity:** 3 Hugging Face likes · 3,530 recent downloads

### ZySec-7B (SecurityLLM)

**neural-model** · by ZySec-AI · 7.2B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2024-01 · superseded

- **What it does:** Mistral-based 7B tuned for security Q and A.
- **Good at:** Light and approachable; widely quantized.
- **Weak at:** Old base model; no recent updates.
- **Research note (no link, unverified):** Over a hundred likes on the main repo.
- **Links:** [Hugging Face](https://huggingface.co/ZySec-AI/SecurityLLM)
- **Popularity:** 125 Hugging Face likes · 391 recent downloads · licence on record: apache-2.0

## Where to watch

- fdtn-ai and cisco-ai on the Hub
- trendmicro-ailab
- r/LocalLLaMA and r/netsec
- r/cybersecurity and r/blueteamsec
- CTI-Bench and related security LLM benchmark repos
- Foundation-Sec larger variants
- Qwen3-32B security fine-tunes
