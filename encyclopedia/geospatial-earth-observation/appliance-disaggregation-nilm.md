# Appliance disaggregation (NILM)

*Family: [Geospatial & earth observation](README.md) · 12 entries · maturity: early · researched 2026-12-02*

Works out which appliances are running, and how much power each draws, from a single whole-house meter reading (non-intrusive load monitoring), or recognises a washer or dishwasher cycle from one smart-plug.

**Uses:** Is the dryer or dishwasher done; Energy audits: what is my fridge costing me; Finding standby and always-on loads; Appliance-level billing feedback; Detecting a failing appliance from its power signature

## State of play

The earlier note that nothing maintained exists is out of date: NILMTK (Apache-2.0) and its nilmtk-contrib model collection have been rebuilt on PyTorch (Python 3.11 only, TensorFlow removed) with commits through late November 2026, covering classical combinatorial and HMM methods as well as sequence-to-point, denoising autoencoders, WindowGRU, BERT-style models and NILMFormer. There are also several research baselines (BaseNILM, NILMFormer, DeviceScope). What is missing is a polished, pretrained, plug-in model: the research toolkits expect you to convert datasets such as REDD, UK-DALE and REFIT and train yourself, and a real-home prototype on a Raspberry Pi (goruck/nilm) reports that untuned models do poorly in a new house and need fine-tuning on local data. The practical home answers are different: Home Assistant integrations such as HA WashData (smart-plug cycle detection and program matching, 1.5k stars) and the young Empreinte (whole-house event detection above about 350 W that learns from your labels) sidestep deep learning with signatures and rules. Generalising across homes and separating similar loads running together remain unsolved.

## What's still missing

No open, pretrained NILM model that works on an unseen home without local fine-tuning, no quantized phone or MCU-ready weights, and no maintained plug-in for whole-house meters beyond the very young Empreinte. The old note that nothing maintained exists is wrong for research toolkits but still true for turnkey home use.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [BaseNILM](#basenilm) | library | 2 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [Classical NILM baselines (edge detection, combinatorial optimisation, factorial HMM)](#classical-nilm-baselines-edge-detection-combinatorial-optimisation-factorial-hmm) | classical-method | 1 GB | ≤16 GB | cpu | NILMTK Apache-2.0; SparseNILM MPL-2.0 | maintained |
| [DeviceScope](#devicescope) | tool-app | 1 GB | ≤16 GB | cpu | 'other' per GitHub; a LICENSE file exists but was not read | maintained |
| [Empreinte (NILM for Home Assistant)](#empreinte-nilm-for-home-assistant) | tool-app | 0.5 GB | ≤16 GB | cpu | MIT | active |
| [HA WashData](#ha-washdata) | tool-app | 0.5 GB | ≤16 GB | cpu | AGPL-3.0-or-later | active |
| [NILM on a Raspberry Pi (goruck/nilm)](#nilm-on-a-raspberry-pi-gorucknilm) | neural-model | 1 GB | ≤16 GB | cpu | MIT | maintained |
| [NILMFormer](#nilmformer) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | not clearly stated (a LICENSE file exists; GitHub does not classify it) | maintained |
| [NILMTK](#nilmtk) | library | 2 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [nilmtk-contrib](#nilmtk-contrib) | library | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [BERT4NILM](#bert4nilm) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | not stated on the repo list | stale |
| [Neural NILM (neuralnilm)](#neural-nilm-neuralnilm) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | superseded |
| [Sequence-to-point NILM (seq2point-nilm)](#sequence-to-point-nilm-seq2point-nilm) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | no licence stated | stale |

## Entries

### BaseNILM

**library** · by pascme05 · NMF, DSC, SVM, CNN, LSTM, DNN, Transformer, Informer, DAE and DTW-style pattern matching params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024-05 · maintained

- **What it does:** A baseline toolkit for energy disaggregation with preprocessed REFIT, UK-DALE, REDD, AMPds2 and ECO data, hyper-parameter search and a Streamlit GUI.
- **Good at:** Easy comparison of classical, machine-learning and deep baselines; own data in csv, xlsx, mat or pkl.
- **Weak at:** Still under development; PyTorch models less reviewed than TensorFlow; limited nilmtk h5 support.
- **Research note (no link, unverified):** No forum thread read for this entry.
- **Links:** [Repo](https://github.com/pascme05/BaseNILM)
- **Popularity:** 31 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “BaseNILM is a tool for solving the energy disaggregation problem.” [source](https://github.com/pascme05/BaseNILM)

### Classical NILM baselines (edge detection, combinatorial optimisation, factorial HMM)

**classical-method** · by community (Hart 1992 and successors; implementations in NILMTK and SparseNILM) · needs about 1 GB of memory (estimate) · runs on cpu · licence: NILMTK Apache-2.0; SparseNILM MPL-2.0 · released unknown · maintained

- **What it does:** Signal-processing and statistical approaches: detect step changes in power, cluster them into appliance signatures, or fit combinations of appliance states with HMMs (SparseNILM is a super-state HMM with a sparse Viterbi).
- **Good at:** No training data volume needed; runs on tiny hardware; interpretable.
- **Weak at:** Weak when appliances overlap or draw similar power; struggles with variable-load devices.
- **What people say:** NILMTK users hit Windows install errors around its HMM dependency and ask how to plot apparent and reactive power together; a proposal would move its docs from Sphinx to notebooks.
- **Links:** [Repo](https://github.com/nilmtk/nilmtk)
- **Discussion:** [1](https://github.com/nilmtk/nilmtk/issues/387) · [2](https://github.com/nilmtk/nilmtk/issues/405) · [3](https://github.com/nilmtk/nilmtk/issues/368)
- **Popularity:** 964 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/nilmtk/nilmtk/issues/129)

### DeviceScope

**tool-app** · by Adrien Petralia et al. (ICDE 2025) · weakly supervised detector (model not named on the README) params · needs about 1 GB of memory (estimate) · runs on cpu · licence: 'other' per GitHub; a LICENSE file exists but was not read · released 2025-04 · maintained

- **What it does:** Interactive Streamlit app that detects and localises appliance patterns in smart-meter series, trained only from knowing whether an appliance exists in a home (weak supervision).
- **Good at:** Needs far less labelling than sequence-to-point; hosted demo plus local run.
- **Weak at:** Research demo; conda Python 3.8 environment; models and data not described on the page.
- **Research note (no link, unverified):** No forum thread read for this entry.
- **Links:** [Repo](https://github.com/adrienpetralia/DeviceScope)
- **Popularity:** 2 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “DeviceScope is a Python web interactive application that facilitates the understanding of aggregate smart meter data (i.e., time series of electricity consumption).” “It enables the detection and localization of individual appliance patterns within a given time period using a weakly supervised approach: the solutions used inside our system required only the knowledge of the existence of an appliance in a household to be trained.” [source](https://github.com/adrienpetralia/DeviceScope)

### Empreinte (NILM for Home Assistant)

**tool-app** · by nodyxstudio (community) · event detection and signature learning; algorithm not named on the README params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · active

- **What it does:** Home Assistant integration that estimates which large appliances are running from one whole-house meter (Linky, Shelly EM, clamp, Zigbee or Modbus) by flagging power rises above about 350 W, grouping similar events into 'discoveries' you name, and learning with a confidence percentage; fully local.
- **Good at:** True whole-house disaggregation with no cloud; learns from labels; stores to a single SQLite file.
- **Weak at:** Very new (a handful of stars); ignores loads under about 350 W and events under about 30 seconds; needs several uses per device; similar simultaneous loads hard to separate.
- **Research note (no link, unverified):** No forum thread read for this entry; the README lists its own limits plainly.
- **Links:** [Repo](https://github.com/nodyxstudio/empreinte-nilm-home-assistant)
- **Popularity:** 5 GitHub stars · licence on record: MIT

### HA WashData

**tool-app** · by 3dg1luk43 (community) · rules and power-curve profile matching; no neural net named params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0-or-later · released unknown · active

- **What it does:** Home Assistant integration that watches one appliance's smart plug, detects start, pause and end, matches the power curve against profiles you record or label, and estimates time remaining and phase; it learns from a few corrections.
- **Good at:** Practical: washers, dryers, dishwashers and pumps; review queue for uncertain matches; very popular; multilingual.
- **Weak at:** Needs a smart plug per appliance (not whole-house); similar programs can be confused at first; standby blips can start false cycles; plugs must be rated for the appliance.
- **What people say:** Heavily discussed issues include the reported power not matching the plug mid-cycle (cycle ends early), the 'Playground' view slowing Home Assistant on large cycles, and long idle phases in dishwasher eco cycles being trimmed from recorded profiles.
- **Links:** [Repo](https://github.com/3dg1luk43/ha_washdata)
- **Discussion:** [1](https://github.com/3dg1luk43/ha_washdata/issues/43) · [2](https://github.com/3dg1luk43/ha_washdata/issues/311) · [3](https://github.com/3dg1luk43/ha_washdata/issues/122)
- **Popularity:** 1,523 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://github.com/3dg1luk43/ha_washdata/pull/529) · [2](https://github.com/3dg1luk43/ha_washdata/pull/519)

### NILM on a Raspberry Pi (goruck/nilm)

**neural-model** · by Lindo St. Angel (goruck) · seq2point CNN about 40M and a BERT-style transformer about 6M, quantized to TFLite params · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · maintained

- **What it does:** A real-time, local NILM prototype: an Arduino measures current and voltage, a Raspberry Pi 4 runs quantized TFLite models for kettle, microwave, fridge, dishwasher and washing machine; a Coral Edge TPU was benchmarked.
- **Good at:** End-to-end hardware plus software on commodity parts; honest evaluation with imbalance-aware metrics.
- **Weak at:** Personal prototype; untuned models did badly on real home data and needed fine-tuning; int8 activation quantization hurt accuracy; five appliances only.
- **What people say:** The author's own write-up is the community evidence: out-of-the-box accuracy was weak on real data (the kettle was missed completely), and local fine-tuning improved it a lot.
- **Links:** [Repo](https://github.com/goruck/nilm)
- **Discussion:** [1](https://github.com/goruck/nilm)
- **Popularity:** 108 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/goruck/nilm/issues/2) · [2](https://github.com/goruck/nilm/issues/5) · [3](https://github.com/goruck/nilm/issues/3)

### NILMFormer

**neural-model** · by Adrien Petralia et al. (KDD 2025) · sequence-to-sequence transformer (size not stated) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: not clearly stated (a LICENSE file exists; GitHub does not classify it) · released unknown · maintained

- **What it does:** A transformer for NILM that adapts to non-stationary smart-meter data, with ten re-implemented baselines and scripts to reproduce the paper on UK-DALE and other sets.
- **Good at:** Handles drifting consumption patterns; reproducible experiment scripts.
- **Weak at:** No pretrained weights mentioned; licence unclear; CPU support not described.
- **What people say:** Users report trouble reproducing results: one got a different MAE than the published allresults, another could not match the UKDALE folder layout the README describes, and others asked about very low precision values and where to find the paper.
- **Links:** [Repo](https://github.com/adrienpetralia/NILMFormer)
- **Discussion:** [1](https://github.com/adrienpetralia/NILMFormer/issues/8) · [2](https://github.com/adrienpetralia/NILMFormer/issues/9) · [3](https://github.com/adrienpetralia/NILMFormer/issues/3) · [4](https://github.com/adrienpetralia/NILMFormer/issues/1)
- **Popularity:** 57 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “It tackles the non-stationary nature of smart meter data by splitting and separately encoding the shape, temporal dynamics, and intrinsic statistics of each subsequence.” [source](https://github.com/adrienpetralia/NILMFormer)
- **Discussions that name it:** [1](https://github.com/adrienpetralia/NILMFormer/issues/7)

### NILMTK

**library** · by NILMTK community · needs about 2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released unknown · maintained

- **What it does:** The reference toolkit for NILM research: dataset converters (REDD, UK-DALE, REFIT, DEDDIAG), classical reference disaggregators, evaluation metrics and utilities; model collections live in nilmtk-contrib.
- **Good at:** Standard data format and metrics; the shared language of NILM papers; Python 3.11 and CI now in place.
- **Weak at:** Old tutorials for Python 3.6 and conda no longer work; historical regression tests are not in the default test gate; many open issues.
- **What people say:** The long-running issue threads are about on-disk data format design, handling apparent and reactive power, and install trouble on Windows; the README itself warns against old Python 3.6 tutorials.
- **Links:** [Repo](https://github.com/nilmtk/nilmtk)
- **Discussion:** [1](https://github.com/nilmtk/nilmtk/issues/405) · [2](https://github.com/nilmtk/nilmtk/issues/387)
- **Popularity:** 964 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/nilmtk/nilmtk/issues/129)

### nilmtk-contrib

**library** · by NILMTK community · DAE, Seq2Point, Seq2Seq, WindowGRU, RNN with attention, ResNet, TCN, BERT, TSMixer, TimesNet, PatchTST, NILMFormer and more params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released unknown · active

- **What it does:** Collection of disaggregation algorithms for NILMTK, now on a maintained PyTorch backend (TensorFlow removed), with classical AFHMM and HSMM methods alongside neural ones; uv, Docker and CI included.
- **Good at:** Largest open menu of NILM models in one place; CPU-only PyTorch supported; active development.
- **Weak at:** Python 3.11 only; a bare install trains nothing until you add an extra; no pretrained weights; GHCR image not anonymously pullable; CPU-heavy classical methods.
- **What people say:** Issues mention UK-DALE errors with the autoencoder models, the AFHMM methods saturating every CPU core, and questions about which metrics are available.
- **Links:** [Repo](https://github.com/nilmtk/nilmtk-contrib)
- **Discussion:** [1](https://github.com/nilmtk/nilmtk-contrib/issues/16) · [2](https://github.com/nilmtk/nilmtk-contrib/issues/27) · [3](https://github.com/nilmtk/nilmtk-contrib/issues/21)
- **Popularity:** 145 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/nilmtk/nilmtk-contrib/issues/22) · [2](https://github.com/nilmtk/nilmtk-contrib/issues/68)

### BERT4NILM

**neural-model** · by Yueeeeeeee et al. · small bidirectional transformer params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: not stated on the repo list · released 2020 · stale

- **What it does:** PyTorch bidirectional-transformer NILM (SenSys NILM workshop) predicting appliance state and power from aggregate readings.
- **Good at:** Compact; reimplemented in nilmtk-contrib.
- **Weak at:** Not updated since 2020.
- **Research note (no link, unverified):** No forum thread read for this entry.
- **Links:** [Repo](https://github.com/Yueeeeeeee/BERT4NILM)
- **Popularity:** 81 GitHub stars

### Neural NILM (neuralnilm)

**neural-model** · by Jack Kelly · denoising autoencoder, LSTM and rectangle networks params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released unknown · superseded

- **What it does:** The original deep-learning NILM code from the UK-DALE author, Theano and Lasagne based.
- **Good at:** Historical reference.
- **Weak at:** Abandoned in 2019 on a dead framework.
- **Research note (no link, unverified):** No forum thread read for this entry.
- **Links:** [Repo](https://github.com/JackKelly/neuralnilm)
- **Popularity:** 162 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/JackKelly/neuralnilm/issues/7) · [2](https://github.com/JackKelly/neuralnilm/issues/3) · [3](https://github.com/JackKelly/neuralnilm/issues/1) · [4](https://github.com/JackKelly/neuralnilm/issues/2)

### Sequence-to-point NILM (seq2point-nilm)

**neural-model** · by Mingjun Zhong et al. · CNN with a 599-sample window (about 40M in the Pi prototype) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: no licence stated · released unknown · stale

- **What it does:** The sequence-to-point idea: predict one appliance's power at the middle of a window of whole-house power; the template for most later deep NILM.
- **Good at:** Simple, widely re-implemented baseline; basis of the Raspberry Pi TFLite prototype.
- **Weak at:** Original code last updated 2020; large model for what it does; weak transfer to unseen homes.
- **What people say:** A Raspberry Pi 4 prototype reports that untuned float32 seq2point models did poorly on real home data and that fine-tuning on local data helped greatly.
- **Links:** [Repo](https://github.com/MingjunZhong/seq2point-nilm)
- **Discussion:** [1](https://github.com/goruck/nilm)
- **Popularity:** 120 GitHub stars

## Where to watch

- nilmtk/nilmtk and nilmtk-contrib commits
- adrienpetralia (NILMFormer, DeviceScope)
- ha_washdata and Home Assistant energy-monitoring threads on the HA community forum
- awesome-NILM-with-code (zhgqcn)
- klemenjak/nilm-papers-with-code
- datasets: REDD, UK-DALE, REFIT, AMPds2
