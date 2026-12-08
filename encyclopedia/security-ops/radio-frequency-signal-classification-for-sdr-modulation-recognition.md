# Radio-frequency signal classification for SDR (modulation recognition)

*Family: [Security & ops](README.md) · 12 entries · maturity: moving-fast · researched 2026-12-02*

Classifies what modulation or signal type a stretch of I/Q radio samples contains, from classic higher-order-statistics rules to small neural networks.

**Uses:** Automatic modulation classification for spectrum monitoring; SDR receivers that adapt to unknown signals; Wireless research benchmarks; RF device fingerprinting (specific emitter identification)

## State of play

A large academic literature trains small CNN, LSTM and transformer models on the RadioML datasets (2016.10a and 10b, 2018.01a, RML22, HisarMod). Most repos are paper code with MIT licences, old PyTorch pins and no pre-trained weights beyond Google Drive links. The datasets themselves are CC BY-NC-SA 4.0 and DeepSig says it does not support them and recommends building your own. TorchSig (MIT) generates synthetic wideband signals with 60-plus types and impairments. Research has moved into very small models running on microcontrollers (a 6,699-parameter network on a Cortex-M7) and into the sim-to-real gap, which remains the main open problem.

## What's still missing

No pretrained, widely adopted open modulation classifier that works on real over-the-air captures; most use the synthetic RadioML data and cannot be shipped commercially because of the dataset licence. Web search was exhausted, so GNU Radio out-of-tree modules, SigMF tooling and classical cumulant-based methods were not verified.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AMCLab](#amclab) | library | 4 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [DSC-AMCNet (Cortex-M7 deployment)](#dsc-amcnet-cortex-m7-deployment) | neural-model | 1 MB | ≤16 GB | mcu | MIT code; ST X-CUBE-AI parts under ST SLA0044; RadioML data CC BY-NC-SA 4.0 | active |
| [IQFormer](#iqformer) | neural-model | 4 GB | ≤16 GB | nvidia | not shown | maintained |
| [SignalIQ radio-modulation-classifier](#signaliq-radio-modulation-classifier) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [TorchSig](#torchsig) | library | 16 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [AWN (adaptive wavelet network) and AMC-Net](#awn-adaptive-wavelet-network-and-amc-net) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | MIT (AWN) | stale |
| [MCLDNN](#mcldnn) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | not stated | stale |
| [Pythagore (mod-reco)](#pythagore-mod-reco) | library | 2 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [Radio-Modulation-Recognition-Networks](#radio-modulation-recognition-networks) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | not shown | stale |
| [RadioML datasets (2016.10A, 2018.01A)](#radioml-datasets-201610a-201801a) | library | 20 GB | 32 GB class | cpu | CC BY-NC-SA 4.0 (non-commercial); contact DeepSig for alternatives | stale |
| [rfmap (RF fingerprinting)](#rfmap-rf-fingerprinting) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | not shown | stale |
| [SpectrumAlert](#spectrumalert) | tool-app | 1 GB | ≤16 GB | cpu | not shown | stale |

## Entries

### AMCLab

**library** · by IvanDai (community) · 16 baseline families params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2026 · active

- **What it does:** PyTorch toolkit with 16 baseline model families (CNN, recurrent, residual, hybrid), loaders for RadioML 2016, 2018, RML22 and HisarMod 2019, plus synthetic I/Q data.
- **Good at:** Compare models under identical settings; auto-selects CUDA, MPS or CPU.
- **Weak at:** Small project (35 stars); needs PyTorch 2.0 or later.
- **Research note (no link, unverified):** No discussion found.
- **Links:** [Repo](https://github.com/IvanDai/AMCLab)
- **Popularity:** 35 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “AMCLab is an open-source Python toolkit for signal modulation classification research.” [source](https://github.com/IvanDai/AMCLab)

### DSC-AMCNet (Cortex-M7 deployment)

**neural-model** · by suryachiku (research code) · 6,699 (4,643 for the S variant) params · needs about 1 MB of memory (estimate) · runs on mcu · licence: MIT code; ST X-CUBE-AI parts under ST SLA0044; RadioML data CC BY-NC-SA 4.0 · released 2026 · active

- **What it does:** Depthwise-separable CNN for modulation classification quantised to INT8 and run bare-metal on an STM32H723ZG at 544 MHz in about 2.16 ms and 0.155 mJ per inference on RadioML 2016.10a.
- **Good at:** Shows a full-signal-chain classifier fitting a microcontroller; matches PC INT8 predictions on 44,000 test windows.
- **Weak at:** Paper under submission; earlier version numbers are superseded; needs ST's proprietary runtime and RadioML download; tiny repo (1 star).
- **Research note (no link, unverified):** No third-party discussion yet.
- **Links:** [Repo](https://github.com/suryachiku/dsc-amcnet-cortex-m7-amc)
- **Popularity:** 1 GitHub stars · licence on record: MIT

### IQFormer

**neural-model** · by WestdoorSad · transformer (not stated) params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: not shown · released 2025 · maintained

- **What it does:** Transformer with multi-modality fusion for automatic modulation recognition, updated June 2025.
- **Good at:** More recent transformer-style baseline.
- **Weak at:** Research code; licence not shown.
- **What people say:** One GitHub issue, written in Chinese, asks whether the code that builds the HISARMOD2019 .h5 dataset files can be released.
- **Links:** [Repo](https://github.com/WestdoorSad/IQFormer)
- **Discussion:** [1](https://github.com/WestdoorSad/IQFormer/issues/1)
- **Popularity:** 113 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/WestdoorSad/IQFormer/issues/2)

### SignalIQ radio-modulation-classifier

**neural-model** · by alirezaaminzadeh (community) · CLDNN (count not stated) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2026-02 · maintained

- **What it does:** CLDNN classifier of 11 modulations (AM-DSB, AM-SSB, WBFM, QPSK, QAM16, QAM64, 8PSK, BPSK, CPFSK, GFSK, PAM4) from 2 by 1024 I/Q input, on the RadioML 2018.01A taxonomy.
- **Good at:** One of the few RF classifiers on the Hugging Face Hub (49 downloads).
- **Weak at:** Weak below -10 dB SNR, hardest on QPSK and QAM classes; card says it was trained on synthetic channel models and recommends retraining on the real dataset; fixed input length; card flags dual-use risk.
- **Research note (no link, unverified):** The card itself warns real-world performance may differ.
- **Links:** [Hugging Face](https://huggingface.co/alirezaaminzadeh/radio-modulation-classifier)
- **Popularity:** 1 Hugging Face likes · 49 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “Convolutional LSTM Deep Network (CLDNN) for automatic radio modulation recognition from I/Q samples.” [source](https://huggingface.co/alirezaaminzadeh/radio-modulation-classifier)

### TorchSig

**library** · by TorchDSP · needs about 16 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022 · active

- **What it does:** PyTorch toolkit for signal processing ML that generates synthetic datasets of more than 60 signal types (FSK, QAM, PSK, ASK, OFDM, analog) with channel impairments for classification and detection, with docs on Read the Docs and a 2.0 release in 2025.
- **Good at:** Large, configurable synthetic data; both classification and wideband detection.
- **Weak at:** Dataset generation is storage hungry (page recommends 1 TB, a 4-core CPU and a 16 GB GPU); no pretrained models mentioned.
- **Links:** [Repo](https://github.com/TorchDSP/torchsig)
- **Popularity:** 392 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “TorchSig is an open-source signal processing machine learning toolkit based on the PyTorch data handling pipeline.” “Unified Dataset Architecture: TorchSig features a single, flexible dataset system that supports both signal classification (single signal) and signal detection (multiple signals) tasks through configuration.” [source](https://github.com/TorchDSP/torchsig)
- **Discussions that name it:** [1](https://github.com/TorchDSP/torchsig/issues/239) · [2](https://github.com/TorchDSP/torchsig/issues/394) · [3](https://github.com/TorchDSP/torchsig/issues/376)

### AWN (adaptive wavelet network) and AMC-Net

**neural-model** · by zjwfufu (Xidian University) · small (not stated) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT (AWN) · released 2023 · stale

- **What it does:** Wavelet-based adaptive lifting classifier (IEEE TCCN 2023) evaluated on RML2016.10a, 10b and 2018.01a; sibling repo AMC-Net (ICASSP 2023).
- **Good at:** Pretrained checkpoints (Google Drive and Baidu) and training, evaluation and feature-map visualisation scripts.
- **Weak at:** Python 3.6 era requirements; last updated May 2024.
- **Research note (no link, unverified):** 87 stars for AWN and 77 for AMC-Net.
- **Links:** [Repo](https://github.com/zjwfufu/AWN)
- **Popularity:** 87 GitHub stars · licence on record: MIT

### MCLDNN

**neural-model** · by wzjialang (academic, IEEE WCL) · small (count not stated) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: not stated · released 2020 · stale

- **What it does:** Three-stream network of 1D conv, 2D conv and LSTM layers over I/Q samples; the model many AMR benchmarks start from.
- **Good at:** Well-known baseline with training scripts for RadioML 2016.10a and 10b.
- **Weak at:** No licence stated; last updated June 2024.
- **Research note (no link, unverified):** 144 stars; the most-starred repo on the automatic-modulation-classification topic.
- **Links:** [Repo](https://github.com/wzjialang/MCLDNN)
- **Popularity:** 144 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “The proposed framework integrates one-dimensional (1D) convolutional, two-dimensional (2D) convolutional and long short-term memory (LSTM) layers to extract features more effectively from a time and space perspective.” [source](https://github.com/wzjialang/MCLDNN)

### Pythagore (mod-reco)

**library** · by Thales Group · Mod-LCNN and Mod-LRCNN (light) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2021 · stale

- **What it does:** Python package to train and run modulation recognition on raw I/Q with the authors' light networks plus RML-ConvNet, VGG and ResNet variants, using AugMod and RadioML data (ISNCC 2021 paper).
- **Good at:** Emphasis on a light network under impairments; benchmark notebook.
- **Weak at:** Tested on CUDA 10.2 and Python 3.7; no release published.
- **Research note (no link, unverified):** 30 stars.
- **Links:** [Repo](https://github.com/ThalesGroup/pythagore-mod-reco)
- **Popularity:** 30 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/ThalesGroup/pythagore-mod-reco/issues/11)

### Radio-Modulation-Recognition-Networks

**neural-model** · by KristynaPijackova · small CNN, CLDNN, CGDNN and a transformer params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: not shown · released 2021 · stale

- **What it does:** Notebook implementations of CNN, CLDNN, CGDNN and MCTransformer models for radio modulation recognition.
- **Good at:** Readable comparison of architectures.
- **Weak at:** Last updated August 2021.
- **Research note (no link, unverified):** 113 stars.
- **Links:** [Repo](https://github.com/KristynaPijackova/Radio-Modulation-Recognition-Networks)
- **Popularity:** 113 GitHub stars · licence on record: MIT

### RadioML datasets (2016.10A, 2018.01A)

**library** · by DeepSig · dataset params · needs about 20 GB of memory (estimate) · runs on cpu · licence: CC BY-NC-SA 4.0 (non-commercial); contact DeepSig for alternatives · released 2016 · stale

- **What it does:** Synthetic GNU Radio datasets: 2016.10A has 11 modulations at varying SNR; 2018.01A has 24 modulations with channel effects, about 2 million examples of 1024 samples.
- **Good at:** The common benchmark everyone compares to.
- **Weak at:** Synthetic; DeepSig says it does not support them and recommends making your own from real data.
- **Research note (no link, unverified):** The vendor itself steers new work toward fresh, real data; a 2025 review replicated models on 2016A to build a consistent benchmark.
- **Links:** [Paper](https://arxiv.org/abs/2502.05315) · [Home](https://www.deepsig.ai/datasets/)

### rfmap (RF fingerprinting)

**neural-model** · by thesunRider · varies params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: not shown · released 2022 · stale

- **What it does:** RF signal fingerprinting with several research-paper implementations (identifying individual emitters rather than modulation).
- **Good at:** Gathers emitter-identification methods in one notebook repo.
- **Weak at:** Last updated December 2022; 20 stars.
- **Research note (no link, unverified):** No discussion found.
- **Links:** [Repo](https://github.com/thesunRider/rfmap)
- **Popularity:** 20 GitHub stars · licence on record: MIT

### SpectrumAlert

**tool-app** · by Slayingripper · small params · needs about 1 GB of memory (estimate) · runs on cpu · licence: not shown · released 2024 · stale

- **What it does:** Real-time ham radio monitoring that detects signal anomalies and identifies modulation types (listed as paused).
- **Good at:** A practical SDR-facing attempt rather than a benchmark repo.
- **Weak at:** Project is paused; 22 stars.
- **Research note (no link, unverified):** No discussion found.
- **Links:** [Repo](https://github.com/Slayingripper/SpectrumAlert)
- **Popularity:** 22 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “RF spectrum monitoring, anomaly detection, transmitter geolocation and device identification — from one receiver to a multi-receiver deployment.” [source](https://github.com/Slayingripper/SpectrumAlert)
- **Discussions that name it:** [1](https://github.com/Slayingripper/SpectrumAlert/issues/1)

## Where to watch

- arXiv eess.SP and cs.LG
- github.com/TorchDSP
- github.com/topics/automatic-modulation-classification
- r/RTLSDR and r/amateurradio
- GNU Radio community
