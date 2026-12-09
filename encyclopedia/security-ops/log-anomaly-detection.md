# Log anomaly detection

*Family: [Security & ops](README.md) · 15 entries · maturity: unsolved · researched 2026-12-02*

Flags unusual log activity: a message type never seen before, a sequence of events in the wrong order, or a burst of messages that does not match the usual rhythm.

**Uses:** Ops alerting without hand-written rules; Spotting failures in HDFS/Hadoop-style distributed systems; Intrusion hints in auth and system logs; Daily 'what changed' reports from a homelab or small fleet

## State of play

The academic side is crowded: DeepLog (LSTM next-event prediction), LogBERT, NeuralLog, LogFormer and, since 2024, LLM hybrids such as LogLLM and RAG-based LogRAG, nearly all evaluated on the same Loghub datasets. What practitioners actually run is far simpler: Drain templates plus count or novelty statistics, or an isolation forest over windowed template counts. The research repos are hard to use on your own logs, and the issue trackers for LogBERT and LogLLM are full of people who could not reproduce the published numbers. There is no small, maintained, drop-in model you can point at a new system; OpenSearch's anomaly-detection plugin (random cut forest on aggregated log metrics) is the closest packaged option, and LogLead is a newer, actively maintained benchmark-and-toolkit with an MCP server. Labelled anomalies are scarce, systems change wording on every release, and models trained on one system do not transfer.

## What's still missing

No maintained, small, pretrained model that works on an unseen system's logs out of the box; the published models are research code with reproduction problems, and the practical answer is still Drain templates plus statistics.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [DeepLog (PyTorch implementation)](#deeplog-pytorch-implementation) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [Hub community log-anomaly classifiers (BERT-family fine-tunes)](#hub-community-log-anomaly-classifiers-bert-family-fine-tunes) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | not stated on most cards | maintained |
| [LogLead](#loglead) | library | 1 GB | ≤16 GB | cpu | MIT | active |
| [LogLLM](#logllm) | neural-model | ? | ? | nvidia | MIT (Llama 3 licence applies to the base model) | maintained |
| [OpenSearch Anomaly Detection plugin (Random Cut Forest)](#opensearch-anomaly-detection-plugin-random-cut-forest) | tool-app | ? | ? | cpu | Apache-2.0 | active |
| [Qwen3.5-4B-Wazuh-Triage-LoRA](#qwen35-4b-wazuh-triage-lora) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | Apache-2.0 (card notes DEDALE data CC-BY-4.0 and Wazuh rule text GPLv2) | active |
| [Template novelty and rate on Drain output](#template-novelty-and-rate-on-drain-output) | classical-method | 0.1 GB | ≤16 GB | cpu | n/a (method; Drain3 is MIT) | active |
| [AICoE log-anomaly-detector](#aicoe-log-anomaly-detector) | library | 1 GB | ≤16 GB | cpu | GPL-3.0 | superseded |
| [deep-loglizer](#deep-loglizer) | library | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |
| [LightLog](#lightlog) | neural-model | 0.5 GB | ≤16 GB | cpu | MIT | stale |
| [LogBERT](#logbert) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [LogFormer](#logformer) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | none declared | stale |
| [Loglizer](#loglizer) | library | 0.5 GB | ≤16 GB | cpu | MIT | stale |
| [LogRAG](#lograg) | neural-model | ? | ? | nvidia | Apache-2.0 | stale |
| [NeuralLog](#neurallog) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | MIT | stale |

## Entries

### DeepLog (PyTorch implementation)

**neural-model** · by Thijs van Ede (original paper: Du et al., CCS 2017) · tiny LSTM (well under 10M) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2020-01 · maintained

- **What it does:** Learns the normal order of log event types with an LSTM and flags a sequence when the next event is not among the top predictions.
- **Good at:** Small enough to train on a CPU; the classic sequence-based approach to log anomalies.
- **Weak at:** Needs parsed template IDs and mostly-normal training data; not a service.
- **What people say:** Users of this repo mostly ask about input format, how predict() passes its input, and how to set model parameters.
- **Links:** [Repo](https://github.com/Thijsvanede/DeepLog)
- **Discussion:** [1](https://github.com/Thijsvanede/DeepLog/issues/2) · [2](https://github.com/Thijsvanede/DeepLog/issues/12)
- **Popularity:** 290 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Du et al. propose DeepLog, a deep neural network model utilizing Long Short-Term Memory (LSTM), to model a system log as a natural language sequence.” [source](https://github.com/Thijsvanede/DeepLog)
- **Discussions that name it:** [1](https://github.com/Thijsvanede/DeepLog/issues/10) · [2](https://github.com/Thijsvanede/DeepLog/issues/4) · [3](https://github.com/Thijsvanede/DeepLog/issues/18)

### Hub community log-anomaly classifiers (BERT-family fine-tunes)

**neural-model** · by community (e.g. Dumi2025, AungMoonLord) · 66M-125M (DistilBERT, BERT, RoBERTa, DeBERTa fine-tunes) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: not stated on most cards · released 2025 · maintained

- **What it does:** Text-classification fine-tunes that label a single log line as anomalous or normal; there are dozens of near-identical uploads.
- **Good at:** Easy to load with transformers for a quick experiment.
- **Weak at:** Trained on one dataset's wording, no evaluation you can trust on your own logs; downloads are in the tens to hundreds.
- **Research note (no link, unverified):** Hub search for 'log anomaly' sorted by downloads shows nothing above a few hundred downloads, which says how little real adoption there is.
- **Links:** [Hugging Face](https://huggingface.co/Dumi2025/log-anomaly-detection-bert-base-uncased)
- **Family** (as declared on Hugging Face): fine-tuned from [BERT (base uncased/cased, large, multilingual)](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#bert-base-uncasedcased-large-multilingual)
- **Popularity:** 50 recent downloads

### LogLead

**library** · by EvoTestOps (Univ. of Oulu) · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2023-09 · active

- **What it does:** A toolkit for loading logs, building features and benchmarking anomaly-detection algorithms and log representations; includes an MCP server so an AI agent can run log analysis with it, and is the backend of LogDelta and VisualLogAnalyzer.
- **Good at:** Actively maintained, installable from PyPI with uv or pip, and aimed at practical comparison across detectors.
- **Weak at:** Small community and research-flavoured.
- **Research note (no link, unverified):** Its repo was updated in late November 2026, which sets it apart from the stale research code around it.
- **Links:** [Repo](https://github.com/EvoTestOps/LogLead)
- **Popularity:** 33 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “LogLead is designed to efficiently benchmark log anomaly detection algorithms and log representations.” [source](https://github.com/EvoTestOps/LogLead)
- **Discussions that name it:** [1](https://github.com/EvoTestOps/LogLead/issues/28) · [2](https://github.com/EvoTestOps/LogLead/pull/30)

### LogLLM

**neural-model** · by Wei Guan et al. (guanwei49) · BERT plus Llama-3 8B params · memory need unknown · runs on nvidia · licence: MIT (Llama 3 licence applies to the base model) · released 2024-10 · maintained

- **What it does:** Uses BERT to embed each log message and a fine-tuned Llama-3 8B to classify the sequence as normal or anomalous.
- **Good at:** The newest LLM-based approach with released fine-tuned checkpoints and a repo updated at the end of 2025.
- **Weak at:** Training was done on a 48 GB A6000; users with smaller GPUs report running out of memory, and inference footprint on 16 GB is not verified (a 4-bit 8B alone would be roughly 6 GB).
- **What people say:** A BGL user could not match the paper with the released checkpoint until the author supplied a test file; others ask which GPU and how long training takes (about three hours for Liberty on a 48 GB card).
- **Links:** [Repo](https://github.com/guanwei49/LogLLM)
- **Discussion:** [1](https://github.com/guanwei49/LogLLM/issues/2) · [2](https://github.com/guanwei49/LogLLM/issues/6)
- **Popularity:** 204 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/guanwei49/LogLLM/issues/5) · [2](https://github.com/guanwei49/LogLLM/issues/7) · [3](https://github.com/guanwei49/LogLLM/issues/1)

### OpenSearch Anomaly Detection plugin (Random Cut Forest)

**tool-app** · by OpenSearch Project / AWS · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2021-04 · active

- **What it does:** Runs random cut forest detectors on numeric aggregations of data as it is ingested into OpenSearch (error counts, rates), with alerting and a dashboards UI.
- **Good at:** Real-time anomaly scores on log-derived metrics inside a stack many teams already run; the RCF library itself is also Apache-2.0.
- **Weak at:** Needs an OpenSearch cluster; looks at numeric aggregates, not message text or event order.
- **Research note (no link, unverified):** It is the packaged route most often named when people ask for a no-code option inside a log store.
- **Links:** [Repo](https://github.com/opensearch-project/anomaly-detection)
- **Popularity:** 97 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The OpenSearch Anomaly Detection plugin enables you to leverage Machine Learning based algorithms to automatically detect anomalies as your log data is ingested.” “Anomaly detection is using the Random Cut Forest (RCF) algorithm for detecting anomalous data points.” [source](https://github.com/opensearch-project/anomaly-detection)
- **Discussions that name it:** [1](https://github.com/opensearch-project/anomaly-detection/issues/990) · [2](https://github.com/opensearch-project/anomaly-detection/pull/170) · [3](https://github.com/opensearch-project/anomaly-detection/issues/1002) · [4](https://github.com/opensearch-project/anomaly-detection/pull/1610) · [5](https://github.com/opensearch-project/anomaly-detection/pull/268)

### Qwen3.5-4B-Wazuh-Triage-LoRA

**neural-model** · by RAGraph.ai · 4B base + 3 LoRA adapters (about 32.5M trainable each) params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 (card notes DEDALE data CC-BY-4.0 and Wazuh rule text GPLv2) · released 2026-10 · active

- **What it does:** Scores each Wazuh alert line in a 10-minute per-host window as likely benign or malicious using a Qwen3.5-4B model with LoRA adapters, in one forward pass with no text generation.
- **Good at:** Ranking and filtering Windows alerts for an analyst at a site whose routine admin activity it was tuned on.
- **Weak at:** Transferring to a new site without fine-tuning; seeing anything Wazuh rules do not already fire on; the window-level verdict is weaker than the per-line score. Not for autonomous blocking.
- **Research note (no link, unverified):** The model card itself is candid: most of the gain comes from knowing the site's routine activity, tests are small and synthetic, seed variance is high, and a plain text logistic-regression baseline ranked windows better on one APT test.
- **Links:** [Hugging Face](https://huggingface.co/ragraph-ai/Qwen3.5-4B-Wazuh-Triage-LoRA)
- **Family** (as declared on Hugging Face): adapter on [Small instruct LLM with constrained decoding (Qwen3.5, Gemma 4 E2B/E4B)](../documents-text/zero-shot-and-few-shot-text-classification.md#small-instruct-llm-with-constrained-decoding-qwen35-gemma-4-e2be4b)
- **Popularity:** 1 Hugging Face likes · licence on record: apache-2.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “It is not a general-purpose detector.” “Not for: autonomous response, blocking, or any decision without an analyst.” [source](https://huggingface.co/ragraph-ai/Qwen3.5-4B-Wazuh-Triage-LoRA)

### Template novelty and rate on Drain output

**classical-method** · by community · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: n/a (method; Drain3 is MIT) · released 2017 · active

- **What it does:** Mine templates with Drain, then alert when a never-before-seen template appears or when a template's count per window jumps or drops beyond a robust baseline.
- **Good at:** Cheap, explainable, needs no labels or GPU; catches new error messages and silent services.
- **Weak at:** Cannot judge whether a new message is actually bad; noisy after deployments; ignores order of events.
- **Research note (no link, unverified):** This is the pattern most small projects land on: several recent hobby repos pair Drain templates with an isolation forest or robust z-scores, which makes it the practical baseline.
- **Links:** [Repo](https://github.com/logpai/Drain3)
- **Popularity:** 914 GitHub stars
- **Discussions that name it:** [1](https://github.com/logpai/Drain3/pull/21) · [2](https://github.com/logpai/Drain3/pull/52)

### AICoE log-anomaly-detector

**library** · by Red Hat AI Center of Excellence · needs about 1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2018-09 · superseded

- **What it does:** A service that trains ML models on streamed logs and scores new lines as normal or anomalous, designed for Kubernetes-style deployments.
- **Good at:** An early attempt at a complete deployable service.
- **Weak at:** Archived and last pushed in 2023; GPL licence.
- **Research note (no link, unverified):** The repo is marked archived.
- **Links:** [Repo](https://github.com/AICoE/log-anomaly-detector)
- **Popularity:** 345 GitHub stars · licence on record: GPL-3.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “The original goal for this project was to develop an automated means of notifying users when problems occur with their applications based on the information contained in their application logs.” [source](https://github.com/AICoE/log-anomaly-detector)
- **Discussions that name it:** [1](https://github.com/AICoE/log-anomaly-detector/pull/104) · [2](https://github.com/AICoE/log-anomaly-detector/pull/131) · [3](https://github.com/AICoE/log-anomaly-detector/pull/124)

### deep-loglizer

**library** · by LogPAI · n/a (several small nets) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2021-07 · stale

- **What it does:** A deep-learning companion to Loglizer that reimplements several neural log anomaly detectors behind one training and evaluation harness.
- **Good at:** Comparing LSTM-style detectors on the same data.
- **Weak at:** Not updated since 2023; research harness, not a deployable detector.
- **Links:** [Repo](https://github.com/logpai/deep-loglizer)
- **Popularity:** 270 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Deep-loglizer is a deep learning-based log analysis toolkit for automated anomaly detection.” [source](https://github.com/logpai/deep-loglizer)
- **Discussions that name it:** [1](https://github.com/logpai/deep-loglizer/issues/1) · [2](https://github.com/logpai/deep-loglizer/issues/7) · [3](https://github.com/logpai/deep-loglizer/issues/21) · [4](https://github.com/logpai/deep-loglizer/issues/3)

### LightLog

**neural-model** · by Aquariuaa · tiny TCN params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released 2021-10 · stale

- **What it does:** A lightweight temporal convolutional network for log anomaly detection aimed at low resource use.
- **Good at:** Very small model.
- **Weak at:** Single-author repo untouched since 2021.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/Aquariuaa/LightLog)
- **Popularity:** 40 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “LightLog is an open source deep learning based lightweight log analysis tool for log anomaly detection.” [source](https://github.com/Aquariuaa/LightLog)

### LogBERT

**neural-model** · by Haixuan Guo et al. (community repo) · small BERT (tens of millions) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2021 · stale

- **What it does:** Trains a small BERT on normal log-key sequences with masked prediction so abnormal sequences score badly.
- **Good at:** A readable example of self-supervised log anomaly detection.
- **Weak at:** Results are hard to reproduce; the author told users the public repo is modified code.
- **What people say:** The most-discussed issues are users reporting results far from the paper on HDFS and BGL; the author replied that the released repo is a modified version of the original code and promised to check it. Not a safe base for production.
- **Links:** [Repo](https://github.com/HelenGuohx/logbert)
- **Discussion:** [1](https://github.com/HelenGuohx/logbert/issues/24) · [2](https://github.com/HelenGuohx/logbert/issues/9)
- **Popularity:** 366 GitHub stars · licence on record: MIT
- **When to use it, from the project's page** (picked by a model, not rewritten): “This repository provides the implementation of Logbert for log anomaly detection.” [source](https://github.com/HelenGuohx/logbert)
- **Discussions that name it:** [1](https://github.com/HelenGuohx/logbert/issues/39) · [2](https://github.com/HelenGuohx/logbert/issues/37) · [3](https://github.com/HelenGuohx/logbert/issues/49)

### LogFormer

**neural-model** · by HC-Guo (AAAI 2024) · small transformer params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: none declared · released 2024-01 · stale

- **What it does:** A pre-train-then-tune pipeline for log anomaly detection meant to transfer from one system's logs to another.
- **Good at:** Addresses the transfer problem directly in design.
- **Weak at:** Base code only; no licence; last pushed May 2024.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/HC-Guo/LogFormer)
- **Popularity:** 53 GitHub stars

### Loglizer

**library** · by LogPAI · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released 2016-05 · stale

- **What it does:** A toolkit of classic machine-learning log anomaly detectors (for example PCA, invariant mining, log clustering, isolation forest) that work on event-count vectors built from parsed logs; accompanies the 2016 'Experience Report' paper.
- **Good at:** Transparent baselines that run on a laptop; a good starting point to learn the pipeline of parse, window, vectorise, detect.
- **Weak at:** Last pushed in 2024; built around the benchmark datasets, so applying it to your own logs means writing your own loaders.
- **What people say:** The busiest issues ask how to find where in the log file the anomaly is, how to report the anomalous sequence, and what the benchmark file formats are; some demos break with unpacking errors.
- **Links:** [Repo](https://github.com/logpai/loglizer)
- **Discussion:** [1](https://github.com/logpai/loglizer/issues/32) · [2](https://github.com/logpai/loglizer/issues/55) · [3](https://github.com/logpai/loglizer/issues/72)
- **Popularity:** 1,432 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Loglizer is a machine learning-based log analysis toolkit for automated anomaly detection.” “Loglizer provides a toolkit that implements a number of machine-learning based log analysis techniques for automated anomaly detection.” [source](https://github.com/logpai/loglizer)
- **Discussions that name it:** [1](https://github.com/logpai/loglizer/issues/31) · [2](https://github.com/logpai/loglizer/issues/43)

### LogRAG

**neural-model** · by Wanhao Zhang et al. · n/a (uses an LLM) params · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2024-08 · stale

- **What it does:** Semi-supervised detection that retrieves similar known logs and has an LLM judge whether a new sequence is anomalous.
- **Good at:** Needs little labelled data.
- **Weak at:** Depends on an LLM; research implementation from the ISSRE 2024 paper.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/WanhaoZhang/LogRAG)
- **Popularity:** 33 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “This framework conducts phased detection using both Log Tokens and Log Templates to mitigate the impact of log parsing errors.” [source](https://github.com/WanhaoZhang/LogRAG)

### NeuralLog

**neural-model** · by LogIntelligence · small transformer on BERT embeddings params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2021 · stale

- **What it does:** Log anomaly detection without a parsing step: embeds raw log messages with a BERT-style encoder and classifies sequences with a transformer, avoiding parser errors.
- **Good at:** Skips template mining and copes with out-of-vocabulary words.
- **Weak at:** Supervised (needs labelled anomalies); last pushed mid-2023.
- **Research note (no link, unverified):** It is a regular comparison baseline in later papers.
- **Links:** [Repo](https://github.com/LogIntelligence/NeuralLog)
- **Popularity:** 145 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “NeuralLog extracts the semantic meaning of raw log messages and represents them as semantic vectors.” [source](https://github.com/LogIntelligence/NeuralLog)

## Where to watch

- github.com/logpai
- github.com/EvoTestOps/LogLead
- opensearch-project/anomaly-detection
- arXiv cs.SE and cs.LG 'log anomaly detection' (ISSRE, ICSE, FSE)
- Hugging Face task text-classification with the log-anomaly query
