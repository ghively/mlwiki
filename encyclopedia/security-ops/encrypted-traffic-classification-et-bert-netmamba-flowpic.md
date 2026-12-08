# Encrypted traffic classification (ET-BERT, NetMamba, FlowPic)

*Family: [Security & ops](README.md) · 9 entries · maturity: moving-fast · researched 2026-12-02*

Identifies the application, service or traffic type inside encrypted flows (VPN, Tor, QUIC, TLS) from packet sizes, timings and a few header bytes, without decrypting anything.

**Uses:** Labelling apps on an encrypted home or campus network for QoS; Spotting VPN or Tor use; Triage of unknown encrypted flows before deeper inspection; Research baselines for traffic foundation models

## State of play

The research line runs from hand-built flow statistics with random forests, through image-style inputs (FlowPic) and CNNs (Deep Packet), to self-supervised transformers and state-space models pre-trained on raw packet bytes (ET-BERT, YaTC, netFound, NetMamba and its January 2026 follow-up NetMamba+). Pre-trained checkpoints are small enough for one consumer GPU, but most repos ship only research scripts, pin old PyTorch versions and host weights on Google Drive. Several 2026 papers argue that published accuracy is inflated by shortcuts such as shared source IPs across train and test splits, mismatched preprocessing and sensitivity to model size, so practitioners treat headline numbers with suspicion. For production, rule-based DPI (nDPI) and plain gradient boosting on flow statistics remain the practical baselines, and large labelled datasets are mostly gated behind academic tooling such as CESNET DataZoo and tcbench. There is no drop-in, maintained, packaged classifier for a home network.

## What's still missing

No maintained, packaged, licence-clear pre-trained classifier that a home user can drop in; no standard cross-network evaluation that the community trusts; web search was exhausted during this sweep so FlowPic's original repository, TrafficFormer and FS-Net were not verified.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [CESNET DataZoo](#cesnet-datazoo) | library | 8 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [ET-BERT](#et-bert) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [FlowPic and tcbench](#flowpic-and-tcbench) | library | 2 GB | ≤16 GB | cpu, nvidia | MIT (tcbench) | maintained |
| [nDPI (rule-based encrypted application identification)](#ndpi-rule-based-encrypted-application-identification) | library | 0.1 GB | ≤16 GB | cpu, mcu | LGPL-3.0 historically; release 6.0 notes mention updated terms separating for-profit and not-for-profit use, so check the repo licence before commercial use | active |
| [netFound](#netfound) | neural-model | 6 GB | ≤16 GB | nvidia | MIT | active |
| [NetMamba and NetMamba+](#netmamba-and-netmamba) | neural-model | 4 GB | ≤16 GB | nvidia | not stated on the repo or model card | active |
| [Random forest or gradient boosting on flow statistics](#random-forest-or-gradient-boosting-on-flow-statistics) | classical-method | 1 GB | ≤16 GB | cpu, phone, browser | BSD or Apache-2.0 depending on library | active |
| [Deep Packet](#deep-packet) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | no official code released by the authors | superseded |
| [YaTC (Yet Another Traffic Classifier)](#yatc-yet-another-traffic-classifier) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | not stated on the repo | stale |

## Entries

### CESNET DataZoo

**library** · by CESNET · n/a (datasets and toolset) params · needs about 8 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2023 · active

- **What it does:** Python API to download and configure large public encrypted-traffic datasets (CESNET-TLS22, CESNET-QUIC22, CESNET-TLS-Year22, CESNET-QUICEXT-25) with train, validation and test periods and known-versus-unknown class splits; related CESNET Models provides pretrained networks.
- **Good at:** Long-period backbone captures that make drift and open-set evaluation possible; reproducible splits.
- **Weak at:** Data is large (default S size is 25 million samples) and carries flow metadata rather than payload; fits research more than a home lab.
- **Research note (no link, unverified):** Seen as one of the few datasets that lets you test how a classifier ages over weeks or a year.
- **Links:** [Repo](https://github.com/CESNET/cesnet-datazoo)
- **Popularity:** 57 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “The goal of this project is to provide tools for working with large network traffic datasets and to facilitate research in the traffic classification area.” [source](https://github.com/CESNET/cesnet-datazoo)
- **Discussions that name it:** [1](https://github.com/CESNET/cesnet-datazoo/issues/13) · [2](https://github.com/CESNET/cesnet-datazoo/issues/3) · [3](https://github.com/CESNET/cesnet-datazoo/issues/5) · [4](https://github.com/CESNET/cesnet-datazoo/issues/4)

### ET-BERT

**neural-model** · by linwhitehat (academic, WWW 2022) · BERT-base class (count not stated in README) params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2022 · maintained

- **What it does:** BERT-style transformer pre-trained on large unlabelled corpora of encrypted datagram bytes, then fine-tuned per task (app ID, VPN, Tor, TLS service). It is the model most newer papers compare against.
- **Good at:** Packet-level fine-tuning for app and service identification once you have labelled pcaps; a well-known, citable baseline.
- **Weak at:** Setup is dated (CUDA 11.4, torch 1.1+, apex, SplitCap, tshark); weights are on Google Drive and the README filenames do not match; heavier than flow-statistics methods; generalises poorly if your capture differs from the training data.
- **What people say:** The repo is widely forked and cited, with 687 stars. A 2026 paper on encrypted traffic evaluation argues that shared source IPs across splits and mismatched preprocessing inflate reported accuracy, which affects results from this whole model family.
- **Links:** [Repo](https://github.com/linwhitehat/ET-BERT) · [Paper](https://arxiv.org/abs/2202.06335)
- **Discussion:** [1](https://arxiv.org/abs/2610.17961)
- **Popularity:** 687 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “ET-BERT is a method for learning datagram contextual relationships from encrypted traffic, which could be directly applied to different encrypted traffic scenarios and accurately identify classes of traffic.” “First, ET-BERT employs multi-layer attention in large scale unlabelled traffic to learn both inter-datagram contextual and inter-traffic transport relationships.” “ET-BERT: A Contextualized Datagram Representation with Pre-training Transformers for Encrypted Traffic Classification.” [source](https://github.com/linwhitehat/ET-BERT)
- **Discussions that name it:** [1](https://github.com/linwhitehat/ET-BERT/issues/28) · [2](https://github.com/linwhitehat/ET-BERT/issues/38) · [3](https://github.com/linwhitehat/ET-BERT/issues/108) · [4](https://github.com/linwhitehat/ET-BERT/issues/100) · [5](https://github.com/linwhitehat/ET-BERT/issues/134)

### FlowPic and tcbench

**library** · by community and academic (tcbench: IMC 2023 replication) · small CNNs params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT (tcbench) · released 2023 · maintained

- **What it does:** FlowPic turns a flow's packet sizes and arrival times into a 2D histogram image that a small CNN classifies. tcbench is a replicable framework with FlowPic input, XGBoost, supervised deep learning and SimCLR or SupCon contrastive learning, and integrated datasets (ucdavis-icdm19, mirage19, mirage22, utmobilenet21).
- **Good at:** Reproducible experiments and dataset handling; the replication paper found most contrastive-learning results hold.
- **Weak at:** The replication also found some scenarios lose about 20 percent accuracy under data shift; the project says it is still under development; tiny community (33 stars).
- **Research note (no link, unverified):** The replication paper is the most useful reality check on FlowPic-style results; it reports most claims reproduce but data shift hurts in some cases.
- **Links:** [Repo](https://github.com/tcbenchstack/tcbench) · [Paper](https://arxiv.org/abs/2309.09733)
- **Popularity:** 33 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/tcbenchstack/tcbench/issues/1) · [2](https://github.com/tcbenchstack/tcbench/issues/2)

### nDPI (rule-based encrypted application identification)

**library** · by ntop · needs about 0.1 GB of memory (estimate) · runs on cpu, mcu · licence: LGPL-3.0 historically; release 6.0 notes mention updated terms separating for-profit and not-for-profit use, so check the repo licence before commercial use · released 2011 · active

- **What it does:** C library that classifies flows by protocol and application using handshake metadata, SNI, certificates and heuristics rather than learned models; the usual practical answer when someone needs encrypted-app labels today.
- **Good at:** Fast, tiny, no training; embedded in ntopng, NFStream, Suricata integrations and others.
- **Weak at:** Rules lag new apps and can misclassify after app updates.
- **What people say:** GitHub issues show recurring misclassification regressions between versions, for example an Instagram flow labelled as a Facebook sub-service in nDPI 5.0, and Suricata integration trouble with nDPI 5.
- **Links:** [Repo](https://github.com/ntop/nDPI)
- **Discussion:** [1](https://github.com/ntop/nDPI/issues/3089) · [2](https://github.com/ntop/nDPI/issues/3148)
- **Popularity:** 4,686 GitHub stars · licence on record: LGPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9037570) · [2](https://news.ycombinator.com/item?id=46405411) · [3](https://github.com/ntop/nDPI/issues/1610)

### netFound

**neural-model** · by UC Santa Barbara Systems & Networking Lab · small, base and large checkpoints (counts not stated) params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2023 · active

- **What it does:** Hierarchical transformer foundation model for raw PCAP data, pre-trained on about 10 billion tokens from campus traffic; handles classification, anomaly detection and traffic prediction after fine-tuning.
- **Good at:** Three published checkpoint sizes on Hugging Face (snlucsb/netFound-small, -base, -large) and an open pre-training corpus with a 16 GB Zenodo sample.
- **Weak at:** Docker-based setup with no stated hardware needs; pre-trained on one campus network, so transfer to other environments is unproven; small community (43 stars).
- **What people say:** A user asked for clarification on class categories and configuration for the ISCXVPN2016 dataset when trying to reproduce the results.
- **Links:** [Repo](https://github.com/SNL-UCSB/netFound) · [Paper](https://arxiv.org/abs/2310.17025)
- **Discussion:** [1](https://github.com/SNL-UCSB/netFound/issues/1)
- **Popularity:** 43 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/SNL-UCSB/netFound/issues/3)

### NetMamba and NetMamba+

**neural-model** · by Tsinghua University (wangtz19) · not stated params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: not stated on the repo or model card · released 2024-05 · active

- **What it does:** Masked-autoencoder pre-trained unidirectional Mamba (state-space) model that reads a stride sequence of hierarchical flow information. NetMamba+ (January 2026) adds Flash-Attention blocks, a multimodal representation and a label-distribution-aware fine-tuning scheme.
- **Good at:** Linear-time sequence handling, so it is cheaper than transformer baselines on long flows; pre-trained checkpoint is on Hugging Face.
- **Weak at:** Repo has no stated licence; needs NVIDIA CUDA 12.1 and PyTorch 2.1.1 as tested; other checkpoints are by email only; Mamba kernels are awkward on non-NVIDIA hardware.
- **What people say:** Users reproducing NetMamba report dead links to the Cross-Platform pcap dataset, a TypeError from the init_layer_scale argument in models_mamba.py, and a processed CICIoT2022 set smaller than the uploaded one. Others asked why NetMamba+ reports different numbers than the original NetMamba paper.
- **Links:** [Hugging Face](https://huggingface.co/wangtz/NetMamba) · [Repo](https://github.com/wangtz19/NetMamba) · [Paper](https://arxiv.org/abs/2601.21792)
- **Discussion:** [1](https://github.com/wangtz19/NetMamba/issues/21) · [2](https://github.com/wangtz19/NetMamba/issues/8) · [3](https://github.com/wangtz19/NetMamba/issues/14) · [4](https://github.com/wangtz19/NetMamba/issues/27)
- **Popularity:** 190 GitHub stars · 4 Hugging Face likes

### Random forest or gradient boosting on flow statistics

**classical-method** · by community (scikit-learn, XGBoost; NFStream examples) · needs about 1 GB of memory (estimate) · runs on cpu, phone, browser · licence: BSD or Apache-2.0 depending on library · released ongoing · active

- **What it does:** Trains a tree ensemble on per-flow packet and byte counts, size and inter-arrival statistics produced by tools such as NFStream. tcbench lists XGBoost as a baseline alongside deep models.
- **Good at:** Fast, small, easy to retrain, strong baseline that new deep models are measured against.
- **Weak at:** Depends on consistent feature extraction; accuracy drops when network conditions or protocol versions change.
- **Research note (no link, unverified):** NFStream's own README demonstrates a random forest on flow packet and byte counts as the default workflow, and its stated aim is reproducible features so models can be compared fairly.
- **Links:** [Repo](https://github.com/nfstream/nfstream)
- **Popularity:** 1,224 GitHub stars · licence on record: LGPL-3.0
- **Discussions that name it:** [1](https://github.com/nfstream/nfstream/issues/37)

### Deep Packet

**neural-model** · by Lotfollahi et al. (Sharif University) · small CNN or stacked autoencoder params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: no official code released by the authors · released 2017-09 · superseded

- **What it does:** Early CNN and stacked-autoencoder classifier of raw packet bytes for traffic characterisation (FTP, P2P) and application identification on the ISCX VPN-nonVPN data.
- **Good at:** Historical reference for byte-level deep classification; trivial to retrain.
- **Weak at:** Dataset is old; no official implementation; superseded by pre-trained transformers and by newer evaluation protocols.
- **Research note (no link, unverified):** Cited as the starting point of deep encrypted-traffic classification; third-party re-implementations circulate.
- **Links:** [Paper](https://arxiv.org/abs/1709.02656)

### YaTC (Yet Another Traffic Classifier)

**neural-model** · by NSSL-SJTU (AAAI 2023) · ViT-style masked autoencoder (count not stated) params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: not stated on the repo · released 2023 · stale

- **What it does:** Masked-autoencoder traffic transformer working on a multi-level flow representation (MFR) matrix, with scripts to turn pcaps into MFR and datasets for ISCX VPN, Tor, USTC-TFC and CICIoT.
- **Good at:** Compact pipeline from pcap to image-like matrices; good for few-label fine-tuning experiments.
- **Weak at:** Pinned to torch 1.9 and timm 0.3.2; weights and data on Google Drive; no licence; only 13 commits.
- **Research note (no link, unverified):** Used mainly as a baseline in later traffic-foundation-model papers; the repo has 160 stars and no visible deployment stories.
- **Links:** [Repo](https://github.com/NSSL-SJTU/YaTC)
- **Popularity:** 160 GitHub stars
- **Discussions that name it:** [1](https://github.com/NSSL-SJTU/YaTC/pull/3)

## Where to watch

- arXiv cs.NI and cs.CR for traffic foundation models
- github.com/linwhitehat, wangtz19, SNL-UCSB, CESNET
- tcbench documentation
- r/networking and r/netsec
