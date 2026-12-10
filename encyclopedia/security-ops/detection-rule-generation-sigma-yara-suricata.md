# Detection-rule generation (Sigma, YARA, Suricata)

*Family: [Security & ops](README.md) · 13 entries · maturity: early · researched 2026-12-02*

Drafts or derives detection rules (Sigma for logs, YARA for files, Suricata or Snort for network traffic) from samples, threat reports or descriptions, using statistics, clustering or language models.

**Uses:** Generate YARA rules from a set of malware samples; Draft a Sigma rule from an ATT&CK description or a log sample; Convert Sigma rules into SIEM queries; Draft Suricata rules from a CVE write-up

## State of play

The solid, widely used parts are rule engines and rule sets, not generators: YARA and its Rust successor YARA-X, Sigma with pySigma converters, and Suricata. Classical automatic YARA generators (yarGen, AutoYara, yara-signator) work from samples and statistics. LLM rule generators are a thin layer of hobby fine-tunes (a 7B YARA writer on Qwen2.5-Coder, a 1.5B Sigma generator, a 7B Suricata generator) with almost no community validation, while most agent approaches call out to cloud models. Rule licences matter: SigmaHQ rules use the Detection Rule License 1.1, as do Florian Roth's signature-base rules since 2021. Semantic extensions such as SYARA add embedding and LLM matching to YARA syntax.

## What's still missing

No validated open model that generates correct, low-false-positive rules; existing LLM rule generators are single-author fine-tunes with self-reported checks only. Suricata and Snort generation is nearly absent.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AutoYara](#autoyara) | classical-method | 2 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [Gemma-4-26B-A4B sigma-rules (Q4_K_M)](#gemma-4-26b-a4b-sigma-rules-q4_k_m) | neural-model | 18 GB | 32 GB class | nvidia, apple, amd, cpu | unspecified | active |
| [Sigma, SigmaHQ rules, pySigma and sigma-cli](#sigma-sigmahq-rules-pysigma-and-sigma-cli) | library | 0.3 GB | ≤16 GB | cpu | pySigma LGPL-2.1; the Sigma specification is public domain; the SigmaHQ rules use Detection Rule License 1.1 | active |
| [SigmaForge rule generator](#sigmaforge-rule-generator) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | active |
| [SigmaShift Suricata Rule Generator v1](#sigmashift-suricata-rule-generator-v1) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Suricata and suricata-update](#suricata-and-suricata-update) | tool-app | 2 GB | ≤16 GB | cpu | GPL-2.0 | active |
| [SYARA (Super YARA)](#syara-super-yara) | library | 2 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [YARA](#yara) | tool-app | 0.2 GB | ≤16 GB | cpu | BSD-3-Clause | maintained |
| [YARA-X](#yara-x) | tool-app | 0.3 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [yarGen](#yargen) | classical-method | 2 GB | ≤16 GB | cpu | BSD-3-Clause style (repo licence file) | maintained |
| [SigmAIQ](#sigmaiq) | library | 1 GB | ≤16 GB | cpu | LGPL-2.1 | stale |
| [ThreatFlux Qwen2.5-7B (YARA writer)](#threatflux-qwen25-7b-yara-writer) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | stale |
| [yara-signator](#yara-signator) | classical-method | 4 GB | ≤16 GB | cpu | Apache-2.0 | stale |

## Entries

### AutoYara

**classical-method** · by FutureComputing4AI · biclustering params · needs about 2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2020-09 · maintained

- **What it does:** Java tool that builds YARA rules from a set of family samples via biclustering of byte sequences; reported to work with as few as two files.
- **Good at:** Rules with estimated false-positive notes per string; helps triage easy families.
- **Weak at:** Research code with no support; Java 11 needed.
- **Links:** [Repo](https://github.com/FutureComputing4AI/AutoYara) · [Paper](https://arxiv.org/abs/2009.03779)
- **Popularity:** 79 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/FutureComputing4AI/AutoYara/issues/3) · [2](https://github.com/FutureComputing4AI/AutoYara/issues/2)

### Gemma-4-26B-A4B sigma-rules (Q4_K_M)

**neural-model** · by SASVAAI · 26B MoE (4B active) params · needs about 18 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: unspecified · released 2026-10 · active

- **What it does:** Gemma 4 26B-A4B fine-tuned to write Sigma detection rules; Q4_K_M GGUF is 16.8 GB, Q6_K 22.6 GB.
- **Good at:** Drafting Sigma YAML from threat descriptions.
- **Weak at:** Small community project; rules need validation against a Sigma linter and real logs.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/SASVAAI/Gemma-4-26B-A4B-sigma-rules)
- **Family** (as declared on Hugging Face): merged from [Gemma 4 26B-A4B-it (UD-Q4_K_M)](../mid-size-single-job-llms/small-coding-agents.md#gemma-4-26b-a4b-it-ud-q4_k_m)
- **Popularity:** 2 Hugging Face likes · 42 recent downloads · licence on record: apache-2.0

### Sigma, SigmaHQ rules, pySigma and sigma-cli

**library** · by SigmaHQ · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: pySigma LGPL-2.1; the Sigma specification is public domain; the SigmaHQ rules use Detection Rule License 1.1 · released 2016-12 · active

- **What it does:** The open rule format for log detections, the large community rule set and the converters that translate rules into SIEM queries.
- **Good at:** Vendor-neutral detections and a huge maintained rule set; the target format for LLM generators.
- **Weak at:** Rule quality varies; conversion to a SIEM needs matching field pipelines.
- **Research note (no link, unverified):** Most LLM and agent experiments in detection engineering target Sigma as the output.
- **Links:** [Repo](https://github.com/SigmaHQ/sigma)
- **Popularity:** 11,628 GitHub stars
- **Discussions that name it:** [1](https://github.com/SigmaHQ/sigma/pull/1193) · [2](https://github.com/SigmaHQ/sigma/issues/382)

### SigmaForge rule generator

**neural-model** · by community (Aria AI Security Research Team) · 1.5B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2026-08 · active

- **What it does:** LoRA on Qwen2.5-Coder-1.5B-Instruct that drafts Sigma YAML from a description, sample events or a broken rule, then compiles to Splunk, Elastic and Sentinel queries downstream.
- **Good at:** Tiny model that fits anywhere; designed around Sigma schema checks.
- **Weak at:** ATT&CK tag mapping is weak on its own report; very new with almost no uptake.
- **Research note (no link, unverified):** Under twenty downloads.
- **Links:** [Hugging Face](https://huggingface.co/alirezaaminzadeh/sigmaforge-rule-generator)
- **Family** (as declared on Hugging Face): adapter on [Qwen/Qwen2.5-Coder-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct)
- **Popularity:** 19 recent downloads · licence on record: mit

### SigmaShift Suricata Rule Generator v1

**neural-model** · by community (wagonbomb) · 7B (Mistral-7B-Instruct-v0.3 QLoRA, Q4_K_M about 4.1 GB) params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-03 · active

- **What it does:** Mistral-7B fine-tune that writes Suricata rules and Zeek scripts from a CVE or threat description, with a GGUF and an Ollama modelfile.
- **Good at:** The only open Suricata-rule LLM found, small enough for a laptop.
- **Weak at:** Author tested on 20 held-out CVEs with a custom structural score; no outside validation; almost no downloads.
- **Research note (no link, unverified):** Single-digit downloads.
- **Links:** [Hugging Face](https://huggingface.co/wagonbomb/sigmashift-suricata-v1)
- **Family** (as declared on Hugging Face): quantized from [mistralai/Mistral-7B-Instruct-v0.3](https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3)
- **Popularity:** 8 recent downloads · licence on record: apache-2.0

### Suricata and suricata-update

**tool-app** · by OISF · needs about 2 GB of memory (estimate) · runs on cpu · licence: GPL-2.0 · released 2012-08 · active

- **What it does:** Open network IDS and IPS engine with its own rule language, and the tool that pulls rule sets.
- **Good at:** The engine every network rule generator targets; mature rule feeds.
- **Weak at:** Writing correct rules is hard; no official generator.
- **Links:** [Repo](https://github.com/OISF/suricata)
- **Popularity:** 6,965 GitHub stars · licence on record: GPL-2.0
- **Discussions that name it:** [1](https://github.com/OISF/suricata/pull/6272) · [2](https://github.com/OISF/suricata/pull/6317) · [3](https://github.com/OISF/suricata/pull/5186) · [4](https://github.com/OISF/suricata/pull/5292) · [5](https://github.com/OISF/suricata/pull/5121)

### SYARA (Super YARA)

**library** · by community (nabeelxy) · n/a (uses embeddings, classifiers or an LLM) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2025-12 · active

- **What it does:** YARA-compatible rule language that adds semantic rules matched with embeddings, classifiers and LLMs for natural-language content.
- **Good at:** Lets you write intent rules in plain language instead of regexes, still next to normal YARA.
- **Weak at:** Very new and small; matching needs a model at scan time.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/nabeelxy/syara)
- **Popularity:** 21 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “SYARA helps to write rules in natural language so that they can match similar intents semantically.” [source](https://github.com/nabeelxy/syara)

### YARA

**tool-app** · by VirusTotal · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2012-12 · maintained

- **What it does:** The pattern-matching engine for files and memory used throughout malware research; rules are text with strings and conditions.
- **Good at:** Universal, fast, and every tool in this category emits or consumes YARA.
- **Weak at:** Syntax-level only; writing good rules is skilled work; the original C engine is being succeeded by YARA-X.
- **What people say:** One commenter notes that VirusTotal's paid tier lets users hunt for malware with YARA rules across its search index.
- **Links:** [Repo](https://github.com/VirusTotal/yara)
- **Discussion:** [1](https://news.ycombinator.com/item?id=17459203)
- **Popularity:** 10,083 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9135283) · [2](https://github.com/VirusTotal/yara/issues/1299)

### YARA-X

**tool-app** · by VirusTotal · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2022-10 · active

- **What it does:** Rust rewrite of YARA with a stricter compiler, better diagnostics and bindings for Python, Go and C.
- **Good at:** Memory safety, parallel scanning and a formatter; becoming the default for new tools.
- **Weak at:** Still rapidly changing; a performance regression of several times on large rule sets with many small files was reported after one release.
- **What people say:** Users track performance and build issues closely: a regression after v1.18.0 on big rule sets, crashes in language bindings after releases, and cross-compile problems.
- **Links:** [Repo](https://github.com/VirusTotal/yara-x)
- **Discussion:** [1](https://github.com/VirusTotal/yara-x/issues/737)
- **Popularity:** 1,395 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40408186) · [2](https://news.ycombinator.com/item?id=40406826) · [3](https://news.ycombinator.com/item?id=40406824) · [4](https://news.ycombinator.com/item?id=40406132)

### yarGen

**classical-method** · by Florian Roth (Neo23x0) · needs about 2 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause style (repo licence file) · released 2013-12 · maintained

- **What it does:** Generates YARA rules from malware strings by removing strings found in a large goodware database.
- **Good at:** Fast first-draft rules for one sample or a small family.
- **Weak at:** Rules need manual cleanup to avoid false positives; the goodware database is large.
- **Research note (no link, unverified):** Common recommendation in blue-team guides as the starting point for hand-tuned rules.
- **Links:** [Repo](https://github.com/Neo23x0/yarGen)
- **Popularity:** 1,828 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “The main principle is the creation of yara rules from strings found in malware files while removing all strings that also appear in goodware files.” [source](https://github.com/Neo23x0/yarGen)
- **Discussions that name it:** [1](https://github.com/Neo23x0/yarGen/issues/5) · [2](https://github.com/Neo23x0/yarGen/issues/47) · [3](https://github.com/Neo23x0/yarGen/issues/26) · [4](https://github.com/Neo23x0/yarGen/issues/25) · [5](https://github.com/Neo23x0/yarGen/issues/6)

### SigmAIQ

**library** · by AttackIQ · needs about 1 GB of memory (estimate) · runs on cpu · licence: LGPL-2.1 · released 2023-06 · stale

- **What it does:** pySigma wrapper with pipelines for many backends plus LangChain tools so an LLM can search and translate Sigma rules.
- **Good at:** One call to convert Sigma into several SIEM syntaxes; ties LLM agents to a rule corpus.
- **Weak at:** Still labelled pre-release; last push November 2025; LLM features lean on external models.
- **Links:** [Repo](https://github.com/AttackIQ/SigmAIQ)
- **Popularity:** 95 GitHub stars · licence on record: LGPL-2.1
- **Discussions that name it:** [1](https://github.com/AttackIQ/SigmAIQ/issues/8)

### ThreatFlux Qwen2.5-7B (YARA writer)

**neural-model** · by community (vtriple, ThreatFlux) · 7.6B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-01 · stale

- **What it does:** Fine-tune of Qwen2.5-Coder-7B-Instruct for writing and explaining YARA rules, with GGUF files for Ollama and llama.cpp. The same author also published a Llama-3.1-8B YARA LoRA.
- **Good at:** Local YARA drafting that runs on a laptop.
- **Weak at:** Single-author fine-tune with no published validation; the Llama variant has no licence stated on its card.
- **Research note (no link, unverified):** Tens of downloads for the model itself, thousands for the community GGUF conversions.
- **Links:** [Hugging Face](https://huggingface.co/vtriple/Qwen-2.5-7B-Threatflux)
- **Family** (as declared on Hugging Face): quantized from [Qwen2.5-Coder-7B-Instruct](../documents-text/table-question-answering-legacy.md#qwen25-coder-7b-instruct)
- **Popularity:** 6 Hugging Face likes · 65 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “This model is a specialized fine-tuned version of Qwen2.5-Coder-7B-Instruct optimized for YARA rule generation and analysis.” [source](https://huggingface.co/vtriple/Qwen-2.5-7B-Threatflux)

### yara-signator

**classical-method** · by fxb-cocacoding · needs about 4 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2018-11 · stale

- **What it does:** Automatic YARA rule generation for Malpedia families from disassembled code.
- **Good at:** Produces rules for named families from a curated corpus.
- **Weak at:** Tied to Malpedia; last push 2022.
- **Links:** [Repo](https://github.com/fxb-cocacoding/yara-signator)
- **Popularity:** 170 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/fxb-cocacoding/yara-signator/issues/6) · [2](https://github.com/fxb-cocacoding/yara-signator/issues/4)

## Where to watch

- SigmaHQ and VirusTotal GitHub orgs
- Neo23x0 (signature-base, yarGen)
- OISF and Emerging Threats rule feeds
- r/blueteamsec and r/threatintel
