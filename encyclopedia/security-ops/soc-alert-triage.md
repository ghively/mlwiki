# SOC alert triage

*Family: [Security & ops](README.md) · 13 entries · maturity: moving-fast · researched 2026-12-02*

Helps analysts sort security alerts and logs into real incidents versus noise, with rules, anomaly detection and increasingly small security-tuned language models.

**Uses:** Windows event and Sigma-based hunting; classifying WAF and network logs into incident categories; agentic investigation over a local SIEM; summarising alerts and mapping to MITRE ATT&CK

## State of play

Triage today is mostly deterministic detection (Sigma rules, Hayabusa and Chainsaw for Windows events, Wazuh, Suricata) with humans handling false positives. The new layer is small security LLMs that run locally: Cisco's Foundation-Sec-8B family (base, instruct and reasoning), Trend Micro's Primus, older Lily and ZySec fine-tunes, and niche ones such as a Thai WAF and Zeek triage model. Agent frameworks like Vigil and SecurityClaw wire such models to OpenSearch or MCP tools and can use a local Ollama model. Evidence of reliability is thin: community threads are about false-positive floods and rule noise rather than model quality, and the Foundation-Sec threads show models released as base without chat templates. Large detection-rule generators (26B class) sit at or beyond the 16 GB line.

## What's still missing

No small open model with a published, independent track record on real alert streams; most security fine-tunes are English chat or narrow log formats. Sigma-rule generators exist only at 26B class, which is borderline for 16 GB.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Chainsaw](#chainsaw) | tool-app | 0.5 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [Foundation-Sec-8B](#foundation-sec-8b) | neural-model | 5.5 GB | ≤16 GB | nvidia, apple, amd, cpu | Apache-2.0 | maintained |
| [Foundation-Sec-8B-Instruct and Reasoning](#foundation-sec-8b-instruct-and-reasoning) | neural-model | 5.5 GB | ≤16 GB | nvidia, apple, amd, cpu | Llama 3.1 Community License with Cisco changes under Apache-2.0 (see NOTICE.md) | active |
| [Hayabusa](#hayabusa) | tool-app | 0.5 GB | ≤16 GB | cpu | AGPL-3.0 | active |
| [Llama-Primus-Merged](#llama-primus-merged) | neural-model | 5.5 GB | ≤16 GB | nvidia, apple, cpu | MIT on the Hub (built on Llama 3.1, so Llama terms may also apply) | maintained |
| [OpenSearch Anomaly Detection](#opensearch-anomaly-detection) | classical-method | 1 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [SecureBERT 2.0 (base, NER, bi-encoder, cross-encoder)](#securebert-20-base-ner-bi-encoder-cross-encoder) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [SecurityClaw](#securityclaw) | tool-app | 8 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [siem-triage (4B, 9B, 35B)](#siem-triage-4b-9b-35b) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [Sigma rules and pySigma](#sigma-rules-and-pysigma) | classical-method | 50 MB | ≤16 GB | cpu | Detection Rule License 1.1 for rules; pySigma LGPL-2.1 | active |
| [Vigil](#vigil) | tool-app | 8 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Wazuh](#wazuh) | tool-app | 4 GB | ≤16 GB | cpu | GPL-2.0 per the project (GitHub licence field shows NOASSERTION) | active |
| [Lily-Cybersecurity-7B and ZySec-7B](#lily-cybersecurity-7b-and-zysec-7b) | neural-model | 5 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | stale |

## Entries

### Chainsaw

**tool-app** · by WithSecure · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2021-08 · active

- **What it does:** Rust tool for fast searching and hunting through Windows forensic artefacts with Sigma and built-in rules.
- **Good at:** Quick first-response hunting on event logs.
- **Weak at:** Windows-focused.
- **Links:** [Repo](https://github.com/WithSecureLabs/chainsaw)
- **Popularity:** 3,747 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Chainsaw provides a powerful ‘first-response’ capability to quickly identify threats within Windows forensic artefacts such as Event Logs and the MFT file.” “Chainsaw offers a generic and fast method of searching through event logs for keywords, and by identifying threats using built-in support for Sigma detection rules, and via custom Chainsaw detection rules.” [source](https://github.com/WithSecureLabs/chainsaw)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Chainsaw was created to provide our threat hunters and incident response consultants with a tool to perform rapid triage of forensic artefacts in these circumstances.” [source](https://github.com/WithSecureLabs/chainsaw)
- **Discussions that name it:** [1](https://github.com/WithSecureOpenSource/chainsaw/pull/116) · [2](https://github.com/WithSecureOpenSource/chainsaw/pull/212) · [3](https://github.com/WithSecureOpenSource/chainsaw/issues/198)

### Foundation-Sec-8B

**neural-model** · by Cisco Foundation AI · 8B params · needs about 5.5 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-04 · maintained

- **What it does:** A Llama-3.1-8B continued-pretrained on security text (CVE, ATT&CK, threat reports) as a base model for building security assistants; Q4 GGUF builds are about 5 GB.
- **Good at:** Base for fine-tuning in security workflows; widely mirrored in GGUF and MLX.
- **Weak at:** No chat template as released, so chat APIs and leaderboards need an instruct variant.
- **What people say:** Users asked for a chat template and chat completion support; the Cisco team replied that it is a base model and instruction-tuned releases were coming.
- **Links:** [Hugging Face](https://huggingface.co/fdtn-ai/Foundation-Sec-8B)
- **Family** (as declared on Hugging Face): fine-tuned from [meta-llama/Llama-3.1-8B](https://huggingface.co/meta-llama/Llama-3.1-8B); others here built on it: [Foundation-Sec-8B-Instruct and 1.1-8B-Instruct](../security-ops/security-domain-and-offensive-security-llms.md#foundation-sec-8b-instruct-and-11-8b-instruct), [Foundation-Sec-8B-Reasoning](../security-ops/security-domain-and-offensive-security-llms.md#foundation-sec-8b-reasoning)
- **Discussion:** [1](https://huggingface.co/fdtn-ai/Foundation-Sec-8B/discussions/1) · [2](https://huggingface.co/fdtn-ai/Foundation-Sec-8B/discussions/4)
- **Popularity:** 340 Hugging Face likes · 12,159 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Foundation-Sec-8B (Llama-3.1-FoundationAI-SecurityLLM-base-8B) is an open-weight, 8-billion parameter base language model specialized for cybersecurity applications.” “It extends Llama-3.1-8B model through continued pretraining on a curated corpus of cybersecurity-specific text, including threat intelligence reports, vulnerability databases, incident response documentation, and security standards.” [source](https://huggingface.co/fdtn-ai/Foundation-Sec-8B)
- **When to use it, from the project's page** (picked by a model, not rewritten): “The model is designed to serve as a domain-adapted base model for use in applications such as threat detection, vulnerability assessment, security automation, and attack simulation.” [source](https://huggingface.co/fdtn-ai/Foundation-Sec-8B)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Non-security use cases - The model is specifically optimized for cybersecurity and may not perform as well on general tasks as models trained for broader applications.” [source](https://huggingface.co/fdtn-ai/Foundation-Sec-8B)

### Foundation-Sec-8B-Instruct and Reasoning

**neural-model** · by Cisco Foundation AI · 8B params · needs about 5.5 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Llama 3.1 Community License with Cisco changes under Apache-2.0 (see NOTICE.md) · released 2026-01 · active

- **What it does:** Instruction-tuned and reasoning versions of Foundation-Sec aimed at SOC acceleration (triage, summaries, case notes), threat defence and engineering enablement, with official Q4 and Q8 GGUF builds.
- **Good at:** Local deployment where security data cannot leave the network; intended for alert summarisation and TTP mapping.
- **Weak at:** Hub licence field is just other, so check NOTICE.md; static training data; English only.
- **Research note (no link, unverified):** The Instruct card says it is intended for local deployment in data-sensitive environments.
- **Links:** [Hugging Face](https://huggingface.co/fdtn-ai/Foundation-Sec-8B-Reasoning) · [Paper](https://huggingface.co/papers/2601.21051)
- **Family** (as declared on Hugging Face): fine-tuned from [Foundation-Sec-8B (base)](../security-ops/security-domain-and-offensive-security-llms.md#foundation-sec-8b-base)
- **Popularity:** 93 Hugging Face likes · 2,403 recent downloads · licence on record: other
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The model may struggle to understand the complex interrelationships between systems, users, and data in order to provide accurate context.” [source](https://huggingface.co/fdtn-ai/Foundation-Sec-8B-Reasoning)

### Hayabusa

**tool-app** · by Yamato Security · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 · released 2020-09 · active

- **What it does:** Rust tool that applies Sigma-based and native rules to Windows event logs to build a fast forensic timeline and threat hunt.
- **Good at:** Fast triage of EVTX files without a SIEM.
- **Weak at:** Windows event logs only; rule files trip antivirus.
- **What people say:** A maintainer thread describes shipping XOR-encoded rules in a single file because Windows Defender flags the YAML rules as malware.
- **Links:** [Repo](https://github.com/Yamato-Security/hayabusa)
- **Discussion:** [1](https://github.com/Yamato-Security/hayabusa/issues/1369)
- **Popularity:** 3,530 GitHub stars · licence on record: AGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Hayabusa is a Windows event log fast forensics timeline generator and threat hunting tool.” [source](https://github.com/Yamato-Security/hayabusa)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Windows event log fast forensics timeline generator and threat hunting tool.” [source](https://github.com/Yamato-Security/hayabusa)
- **Discussions that name it:** [1](https://github.com/Yamato-Security/hayabusa/pull/412) · [2](https://github.com/Yamato-Security/hayabusa/pull/832) · [3](https://github.com/Yamato-Security/hayabusa/pull/281)

### Llama-Primus-Merged

**neural-model** · by Trend Micro AI Lab · 8B params · needs about 5.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT on the Hub (built on Llama 3.1, so Llama terms may also apply) · released 2025-02 · maintained

- **What it does:** A Llama-based cybersecurity model with continued pretraining on security text plus instruction tuning, with community GGUF builds and a reasoning variant.
- **Good at:** General security Q and A and log or alert explanation.
- **Weak at:** Less activity than Foundation-Sec; licence stacking is ambiguous.
- **What people say:** One thread reports about 30 minutes to load and about 40 minutes per response, much slower than Llama 3.1 8B. A maintainer asks for reproducible code and environment details.
- **Links:** [Hugging Face](https://huggingface.co/trendmicro-ailab/Llama-Primus-Merged)
- **Family** (as declared on Hugging Face): fine-tuned from [trendmicro-ailab/Llama-Primus-Base](https://huggingface.co/trendmicro-ailab/Llama-Primus-Base)
- **Discussion:** [1](https://huggingface.co/trendmicro-ailab/Llama-Primus-Merged/discussions/1)
- **Popularity:** 16 Hugging Face likes · 699 recent downloads · licence on record: mit

### OpenSearch Anomaly Detection

**classical-method** · by OpenSearch Project · n/a (random cut forest) params · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2021-04 · maintained

- **What it does:** OpenSearch plugin that runs streaming anomaly detection (random cut forest) on indexed metrics and logs with alerting.
- **Good at:** Unsupervised anomaly flags inside an existing OpenSearch SIEM.
- **Weak at:** Not alert triage logic; tuning is manual.
- **Links:** [Repo](https://github.com/opensearch-project/anomaly-detection)
- **Popularity:** 97 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The OpenSearch Anomaly Detection plugin enables you to leverage Machine Learning based algorithms to automatically detect anomalies as your log data is ingested.” “Anomaly detection is using the Random Cut Forest (RCF) algorithm for detecting anomalous data points.” [source](https://github.com/opensearch-project/anomaly-detection)
- **Discussions that name it:** [1](https://github.com/opensearch-project/anomaly-detection/issues/990) · [2](https://github.com/opensearch-project/anomaly-detection/pull/170) · [3](https://github.com/opensearch-project/anomaly-detection/issues/1002) · [4](https://github.com/opensearch-project/anomaly-detection/pull/1610) · [5](https://github.com/opensearch-project/anomaly-detection/pull/268)

### SecureBERT 2.0 (base, NER, bi-encoder, cross-encoder)

**neural-model** · by Cisco AI · 150M params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-10 · maintained

- **What it does:** ModernBERT encoders pretrained on threat reports and code, with variants for masked language modeling, named-entity recognition of security terms and semantic search of threat text.
- **Good at:** Embedding and retrieving threat intel and tagging entities on CPU.
- **Weak at:** Not a generator; needs task heads.
- **Research note (no link, unverified):** The original SecureBERT from 2022 (ehsanaghaei, OpenRAIL-M licence) is the superseded predecessor.
- **Links:** [Hugging Face](https://huggingface.co/cisco-ai/SecureBERT2.0-base) · [Paper](https://arxiv.org/abs/2510.00240)
- **Family** (as declared on Hugging Face): fine-tuned from [ModernBERT (base, large)](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#modernbert-base-large); others here built on it: [SecureBERT 2.0 NER](../security-ops/threat-intel-extraction-security-ner-and-att-ck-mapping.md#securebert-20-ner), [SecureBERT 2.0 bi-encoder and cross-encoder](../security-ops/threat-intel-extraction-security-ner-and-att-ck-mapping.md#securebert-20-bi-encoder-and-cross-encoder), [SecureBERT 2.0 code vulnerability detector](../security-ops/source-code-vulnerability-detection.md#securebert-20-code-vulnerability-detector)
- **Popularity:** 34 Hugging Face likes · 2,343 recent downloads · licence on record: apache-2.0

### SecurityClaw

**tool-app** · by SecurityClaw · n/a (uses an LLM you provide) params · needs about 8 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2026-03 · active

- **What it does:** Skill-based autonomous SOC agent that watches OpenSearch or Elasticsearch data, builds RAG behaviour memory and validates anomalies with an LLM, with local launchers.
- **Good at:** Quick way to try an LLM over an existing log index.
- **Weak at:** Very young; correctness depends on prompts and model.
- **Links:** [Repo](https://github.com/SecurityClaw/SecurityClaw)
- **Popularity:** 281 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “A modular, skill-based autonomous Security Operations Center (SOC) agent that monitors OpenSearch/Elasticsearch data, builds RAG-based behavioral memory, and validates real-time anomalies using LLMs.” [source](https://github.com/SecurityClaw/SecurityClaw)
- **Discussions that name it:** [1](https://github.com/SecurityClaw/SecurityClaw/pull/12) · [2](https://github.com/SecurityClaw/SecurityClaw/pull/5) · [3](https://github.com/SecurityClaw/SecurityClaw/pull/4)

### siem-triage (4B, 9B, 35B)

**neural-model** · by srandev · 4B / 9B / 35B params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** Thai-language LoRA fine-tunes of Qwen3.5 that read raw WAF (nginx plus ModSecurity) and Zeek logs and return JSON with an incident category, severity, evidence, summary and action.
- **Good at:** Separating admin, crawler and CDN false alerts from real attacks; clear structured output.
- **Weak at:** Thai-focused; only the 4B (about 8 GB with FP8) and 9B fit the 16 GB line; the card says deep SOC work should go to the larger model and prompt-injection defence stays outside the model.
- **Research note (no link, unverified):** The model card is candid: a further round of training for prompt-injection resistance did not help at this size and is not recommended.
- **Links:** [Hugging Face](https://huggingface.co/srandev/siem-triage-4b-th)
- **Family** (as declared on Hugging Face): adapter on [Small instruct LLM with constrained decoding (Qwen3.5, Gemma 4 E2B/E4B)](../documents-text/zero-shot-and-few-shot-text-classification.md#small-instruct-llm-with-constrained-decoding-qwen35-gemma-4-e2be4b)
- **Popularity:** 126 recent downloads · licence on record: apache-2.0

### Sigma rules and pySigma

**classical-method** · by SigmaHQ · needs about 50 MB of memory (estimate) · runs on cpu · licence: Detection Rule License 1.1 for rules; pySigma LGPL-2.1 · released 2016-12 · active

- **What it does:** A vendor-neutral YAML detection rule format and a huge community rule set, with pySigma converting rules into queries for many SIEMs.
- **Good at:** Portable detections; community maintenance; feeds Hayabusa and Chainsaw.
- **Weak at:** Rules produce false positives on legitimate tools and renamed binaries.
- **What people say:** Issues show a renamed Zoho binary generating tens of thousands of alerts an hour in Security Onion and people reporting beta software tripping many rules.
- **Links:** [Repo](https://github.com/SigmaHQ/sigma)
- **Discussion:** [1](https://github.com/SigmaHQ/sigma/issues/4979) · [2](https://github.com/SigmaHQ/sigma/issues/2949)
- **Popularity:** 11,628 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Sigma is a generic and open signature format that allows you to describe relevant log events in a straightforward manner.” [source](https://github.com/SigmaHQ/sigma)
- **Discussions that name it:** [1](https://github.com/SigmaHQ/sigma/pull/1193) · [2](https://github.com/SigmaHQ/sigma/issues/382)

### Vigil

**tool-app** · by Vigil-SOC · n/a (uses an LLM you provide) params · needs about 8 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-03 · active

- **What it does:** Open-source agentic SOC where playbooks are Markdown, integrations use MCP, and agents triage, investigate and hunt with a human on the loop; a local Ollama model works, and DeepTempo's LogLM is optional.
- **Good at:** Own-your-stack agent workflow with readable playbooks.
- **Weak at:** Quality depends on the LLM you attach; young project.
- **Research note (no link, unverified):** Mostly roadmap and role-based access discussion in epics.
- **Links:** [Repo](https://github.com/Vigil-SOC/vigil) · [Home](https://vigilsoc.org)
- **Popularity:** 547 GitHub stars · licence on record: Apache-2.0

### Wazuh

**tool-app** · by Wazuh · needs about 4 GB of memory (estimate) · runs on cpu · licence: GPL-2.0 per the project (GitHub licence field shows NOASSERTION) · released 2015-08 · active

- **What it does:** Open SIEM and XDR platform whose rules and decoders raise alerts from endpoint agents, logs, file integrity, vulnerability and configuration checks.
- **Good at:** Complete self-hosted stack; huge rule library.
- **Weak at:** Alert noise; server needs real resources.
- **What people say:** A long thread shows rootcheck falsely reporting a trojaned diff binary on several Ubuntu and Arch hosts across versions, a classic false-positive complaint.
- **Links:** [Repo](https://github.com/wazuh/wazuh)
- **Discussion:** [1](https://github.com/wazuh/wazuh/issues/19346)
- **Popularity:** 18,041 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Wazuh is a free and open source platform used for threat prevention, detection, and response.” “Wazuh solution consists of an endpoint security agent, deployed to the monitored systems, and a management server, which collects and analyzes data gathered by the agents.” “Wazuh agents read operating system and application logs, and securely forward them to a central manager for rule-based analysis and storage.” [source](https://github.com/wazuh/wazuh)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It is capable of protecting workloads across on-premises, virtualized, containerized, and cloud-based environments.” “Wazuh agents scan the monitored systems looking for malware, rootkits and suspicious anomalies.” “Wazuh agents pull software inventory data and send this information to the server, where it is correlated with continuously updated CVE (Common Vulnerabilities and Exposure) databases, in order to identify well-known vulnerable software.” [source](https://github.com/wazuh/wazuh)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50663336) · [2](https://news.ycombinator.com/item?id=50662655) · [3](https://news.ycombinator.com/item?id=50397091)

### Lily-Cybersecurity-7B and ZySec-7B

**neural-model** · by SegoLily Labs; ZySec AI · 7.2B params · needs about 5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2024-01 · stale

- **What it does:** Mistral-based cybersecurity chat fine-tunes from early 2024 that remain popular in local GGUF form.
- **Good at:** Free-form security explanations on modest hardware.
- **Weak at:** Older bases are weaker than 2025-26 releases; training data is mostly synthetic Q and A.
- **Research note (no link, unverified):** High like counts relative to downloads suggest curiosity more than production use.
- **Links:** [Hugging Face](https://huggingface.co/segolilylabs/Lily-Cybersecurity-7B-v0.2)
- **Family** (as declared on Hugging Face): fine-tuned from [mistralai/Mistral-7B-Instruct-v0.2](https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2)
- **Popularity:** 167 Hugging Face likes · 508 recent downloads · licence on record: apache-2.0

## Where to watch

- huggingface.co/fdtn-ai
- github.com/SigmaHQ/sigma
- github.com/Yamato-Security
- r/cybersecurity, r/blueteamsec and r/netsec
