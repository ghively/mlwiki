# Command-line embeddings

*Family: [Retrieval & embeddings](README.md) · 8 entries · maturity: early · researched 2026-12-02*

Embed shell and operating-system command lines so that commands doing the same thing but written differently land close together.

**Uses:** Threat hunting: find variants of a known-bad command; Clustering and de-duplicating EDR command-line logs; Alert triage and noise reduction; Shell history search

## State of play

There is essentially one dedicated open model family: CyCraft's CmdCaliper (small 33M, base 110M, large 335M, EMNLP 2024) plus its CyPHER synthetic dataset, built on gte-small and focused on Windows command lines; the Hub weights are auto-gated and the GitHub project is small and quiet. Security teams otherwise fall back on general small text embedders (gte-small, bge-small), security-text models such as Cisco's SecureBERT 2.0 bi-encoder, or classical similarity (character n-gram TF-IDF, edit distance, fuzzy hashes). Recent work uses embeddings to cluster obfuscated command-line detections and an LLM to filter clusters, and CyCraft's earlier Black Hat talk noted embeddings alone do not explain why two commands match. Linux and macOS shell command embeddings, and PowerShell-specific ones, are essentially absent.

## What's still missing

No open, ungated embedding model trained on Linux/macOS shell commands or PowerShell; no independent evaluation or user thread on CmdCaliper in production; the CLinker repo from CyCraft is gated with no documentation available.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Character n-gram TF-IDF (scikit-learn)](#character-n-gram-tf-idf-scikit-learn) | classical-method | 0.1 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [gte-small and bge-small-en-v1.5 (baselines)](#gte-small-and-bge-small-en-v15-baselines) | neural-model | 0.15 GB | ≤16 GB | cpu, nvidia, apple, browser, phone | MIT | maintained |
| [McFly (shell history ranking)](#mcfly-shell-history-ranking) | tool-app | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [RapidFuzz](#rapidfuzz) | library | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [SecureBERT 2.0 bi-encoder](#securebert-20-bi-encoder) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [TLSH and ssdeep (fuzzy hashes)](#tlsh-and-ssdeep-fuzzy-hashes) | classical-method | 0.1 GB | ≤16 GB | cpu, mcu | TLSH Apache-2.0 with BSD-3 dual option; ssdeep GPL-2.0 | maintained |
| [CmdCaliper-base / CmdCaliper-large](#cmdcaliper-base--cmdcaliper-large) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | BSD per the paper and GitHub project; HF repos auto-gated | stale |
| [CmdCaliper-small](#cmdcaliper-small) | neural-model | 0.15 GB | ≤16 GB | cpu, nvidia, apple | BSD per the paper and GitHub project; HF repo is auto-gated (contact-sharing form) | stale |

## Entries

### Character n-gram TF-IDF (scikit-learn)

**classical-method** · by scikit-learn community · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2010 · active

- **What it does:** Vectorise command lines as weighted character n-grams and compare with cosine similarity or nearest neighbours.
- **Good at:** No training, interpretable, surprisingly robust to small edits and flag reordering.
- **Weak at:** Fails on semantically equivalent but textually different commands, which is the whole point of embedding models.
- **Research note (no link, unverified):** The usual baseline the learned models are meant to beat.
- **Links:** [Repo](https://github.com/scikit-learn/scikit-learn)
- **Popularity:** 68,451 GitHub stars · licence on record: BSD-3-Clause

### gte-small and bge-small-en-v1.5 (baselines)

**neural-model** · by Alibaba DAMO; BAAI · 33.4M each params · needs about 0.15 GB of memory (estimate) · runs on cpu, nvidia, apple, browser, phone · licence: MIT · released 2023 · maintained

- **What it does:** General small text embedders that CmdCaliper-small started from; people use them directly on commands when they cannot get CmdCaliper.
- **Good at:** Fast, ONNX and Core ML builds, MIT.
- **Weak at:** Not aware of shell syntax, flags or obfuscation.
- **Research note (no link, unverified):** Used by the CmdCaliper authors as the comparison and starting point.
- **Links:** [Hugging Face](https://huggingface.co/thenlper/gte-small)
- **Family** (as declared on Hugging Face): others here built on it: [nyt-ingredient-tagger (napsternxg)](../long-tail-domains/ingredient-parsing.md#nyt-ingredient-tagger-napsternxg)
- **Popularity:** 194 Hugging Face likes · 4,344,410 recent downloads · licence on record: mit

### McFly (shell history ranking)

**tool-app** · by Andrew Cantino (community) · tiny neural network params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2018 · active

- **What it does:** Replaces Ctrl-R with a history search that ranks matches using a small neural network over context features such as directory and recent commands.
- **Good at:** Fast, local, no cloud.
- **Weak at:** Not an embedding model: the network is static and its maintainer says it does not add a lot.
- **What people say:** In an issue the author confirmed the network was trained once on his own data and never updates, calling it a way to tune a search algorithm that works fairly well.
- **Links:** [Repo](https://github.com/cantino/mcfly)
- **Discussion:** [1](https://github.com/cantino/mcfly/issues/418)
- **Popularity:** 7,832 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Augments your shell history to track command exit status, timestamp, and execution directory in a SQLite database.” [source](https://github.com/cantino/mcfly)
- **Discussions that name it:** [1](https://github.com/cantino/mcfly/pull/81) · [2](https://github.com/cantino/mcfly/pull/95)

### RapidFuzz

**library** · by Max Bachmann · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2020 · active

- **What it does:** Fast Levenshtein, Jaro-Winkler and token-set string similarity in Python.
- **Good at:** Cheap near-duplicate matching of command lines at log scale.
- **Weak at:** Pure string distance.
- **What people say:** Commenters describe it as a clean C and Python integration whose algorithms are easy to check against published pseudocode, and say it is a lot faster than fuzzywuzzy, which it can be swapped in for.
- **Links:** [Repo](https://github.com/rapidfuzz/RapidFuzz)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41187129) · [2](https://news.ycombinator.com/item?id=26259678)
- **Popularity:** 4,234 GitHub stars · licence on record: MIT

### SecureBERT 2.0 bi-encoder

**neural-model** · by Cisco AI · 149M (ModernBERT) params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-10 · active

- **What it does:** A cybersecurity-domain sentence embedder (with cross-encoder, NER and code-vulnerability siblings) for retrieving security documents and code.
- **Good at:** Open, Apache-2.0, security vocabulary, high download count.
- **Weak at:** Not trained specifically on command lines, so use it as a candidate to test, not a proven choice.
- **Research note (no link, unverified):** Heavily downloaded on the Hub (hundreds of thousands) but no threads about command-line use found.
- **Links:** [Hugging Face](https://huggingface.co/cisco-ai/SecureBERT2.0-biencoder) · [Paper](https://arxiv.org/abs/2510.00240)
- **Family** (as declared on Hugging Face): fine-tuned from [SecureBERT 2.0 base](../security-ops/threat-intel-extraction-security-ner-and-att-ck-mapping.md#securebert-20-base)
- **Popularity:** 8 Hugging Face likes · 17,301 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “It independently encodes queries and documents into a shared vector space for semantic search, information retrieval, and cybersecurity knowledge retrieval.” [source](https://huggingface.co/cisco-ai/SecureBERT2.0-biencoder)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It independently encodes queries and documents into a shared vector space for semantic search, information retrieval, and cybersecurity knowledge retrieval.” [source](https://huggingface.co/cisco-ai/SecureBERT2.0-biencoder)

### TLSH and ssdeep (fuzzy hashes)

**classical-method** · by Trend Micro; ssdeep project · needs about 0.1 GB of memory (estimate) · runs on cpu, mcu · licence: TLSH Apache-2.0 with BSD-3 dual option; ssdeep GPL-2.0 · released 2013 · maintained

- **What it does:** Locality-sensitive digests that give a distance between two byte strings, used for near-duplicate malware, scripts and long command lines.
- **Good at:** Compact fingerprints and instant comparison with no model.
- **Weak at:** Poor on very short strings; no semantics.
- **Research note (no link, unverified):** Standard in malware triage pipelines.
- **Links:** [Repo](https://github.com/trendmicro/tlsh)
- **Popularity:** 864 GitHub stars
- **Discussions that name it:** [1](https://github.com/trendmicro/tlsh/issues/94) · [2](https://github.com/trendmicro/tlsh/issues/65) · [3](https://github.com/trendmicro/tlsh/issues/66) · [4](https://github.com/trendmicro/tlsh/issues/150)

### CmdCaliper-base / CmdCaliper-large

**neural-model** · by CyCraft · 109.5M / 335.1M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: BSD per the paper and GitHub project; HF repos auto-gated · released 2024-11 · stale

- **What it does:** Larger variants of CmdCaliper; the base model is the most downloaded of the three.
- **Good at:** Slightly better matching than small; still fits any laptop.
- **Weak at:** Same gating and Windows focus; large is rarely used.
- **Research note (no link, unverified):** Base has several thousand downloads; the large model almost none.
- **Links:** [Hugging Face](https://huggingface.co/CyCraftAI/CmdCaliper-base) · [Repo](https://github.com/cycraft-corp/CmdCaliper)
- **Popularity:** 15 GitHub stars · 2 Hugging Face likes · 3,349 recent downloads
- **Discussions that name it:** [1](https://github.com/cycraft-corp/CmdCaliper/issues/2)

### CmdCaliper-small

**neural-model** · by CyCraft · 33.4M (gte-small based) params · needs about 0.15 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: BSD per the paper and GitHub project; HF repo is auto-gated (contact-sharing form) · released 2024-11 · stale

- **What it does:** A sentence-embedding model fine-tuned on LLM-generated pairs of equivalent command lines, so similar commands with different syntax embed close together.
- **Good at:** Retrieving similar or known-malicious command lines; tiny and CPU-friendly; works in Sentence Transformers.
- **Weak at:** Focused on Windows commands; gated download; last updated November 2024; authors only report their own evaluations.
- **What people say:** The authors and a CyCraft Black Hat 2023 talk say the same action can be written many ways so rules miss variants, and that embeddings alone do not explain why two commands match.
- **Links:** [Hugging Face](https://huggingface.co/CyCraftAI/CmdCaliper-small) · [Repo](https://github.com/cycraft-corp/CmdCaliper) · [Paper](https://arxiv.org/abs/2411.01176)
- **Discussion:** [1](https://i.blackhat.com/BH-US-23/Presentations/US-23-Huang-IRonMAN.pdf)
- **Popularity:** 15 GitHub stars · 2 Hugging Face likes · 6 recent downloads
- **How it works, from the project's page** (picked by a model, not rewritten): “In addition, we propose a command-line embedding model named CmdCaliper, enabling the computation of semantic similarity with command lines.” [source](https://github.com/cycraft-corp/CmdCaliper)
- **Discussions that name it:** [1](https://github.com/cycraft-corp/CmdCaliper/issues/2)

## Where to watch

- huggingface.co/CyCraftAI
- cycraft-corp/CmdCaliper on GitHub
- Cisco AI SecureBERT releases
- EMNLP, NLPAICS and RAID paper tracks
- Sigma and detection-engineering communities
