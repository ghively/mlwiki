# Biosignals: sleep, ECG, PPG

*Family: [Science, bio & medical](README.md) · 20 entries · maturity: moving-fast · researched 2026-12-02*

Methods that clean, segment and classify physiological waveforms (ECG, PPG, EEG, EDA) to get heart rate, HRV, arrhythmia labels or sleep stages.

**Uses:** Heart rate and HRV from wearables; Sleep staging from EEG or ECG; ECG arrhythmia screening research; Feature embeddings for small clinical classifiers

## State of play

The working core is classical signal processing in Python: NeuroKit2, HeartPy, wfdb, MNE and YASA for sleep staging, plus SleepECG for ECG-only staging. Neural foundation models arrived recently for each signal: ECG (ECGFounder, ECG-FM, HuBERT-ECG), PPG (PaPaGei), EEG (CBraMod) and polysomnography (SleepFM). Many carry non-commercial licences. Issue trackers show that peak detection and HRV details (sampling-rate handling, artifact correction) are where users get bitten. Open problems are noisy wrist PPG, domain shift between hospital and consumer devices and the shortage of commercially usable weights. EEG foundation models have multiplied (LaBraM, REVE, EEGPT) and now come in Braindecode-ready packaging; licences vary from MIT to custom responsible-use terms. Language models that read time series (OpenTSLM) are early.

## What's still missing

No well-documented, commercially usable foundation model for wrist PPG on consumer hardware; most ECG and sleep foundation models are non-commercial or hospital-trained. Independent comparisons against plain signal processing are rare.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Braindecode](#braindecode) | library | 2 GB | ≤16 GB | cpu, nvidia | mostly BSD-3-Clause with some CC BY-NC components | active |
| [CBraMod](#cbramod) | neural-model | ? | ? | cpu, nvidia | MIT (repo) and Apache-2.0 (Hub weights card) | maintained |
| [ECG-FM](#ecg-fm) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [ECGFounder](#ecgfounder) | neural-model | 0.9 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [EEGPT (Braindecode port)](#eegpt-braindecode-port) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | BSD-3-Clause | active |
| [HuBERT-ECG (base and small)](#hubert-ecg-base-and-small) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia | CC-BY-NC-4.0 (non-commercial) | maintained |
| [LaBraM](#labram) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | MIT (repo) | maintained |
| [MNE-Python](#mne-python) | library | 1 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [MOMENT-1-large](#moment-1-large) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [NeuroKit2](#neurokit2) | library | 0.5 GB | ≤16 GB | cpu, browser | MIT | active |
| [OpenTSLM](#opentslm) | neural-model | 3 GB | ≤16 GB | nvidia, apple | MIT (code); Hub checkpoints tagged other | active |
| [PaPaGei (PPG foundation model)](#papagei-ppg-foundation-model) | neural-model | ? | ? | cpu, nvidia | BSD-3-Clause for the repo; weights licence not stated | maintained |
| [REVE (base 69M, large 390M)](#reve-base-69m-large-390m) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | REVE Responsible Use License v1.0 (not OSI) | active |
| [SleepECG](#sleepecg) | library | 1 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [SleepFM](#sleepfm) | neural-model | ? | ? | nvidia | CC-BY-NC-4.0 (non-commercial) | maintained |
| [wfdb-python](#wfdb-python) | library | 0.3 GB | ≤16 GB | cpu | MIT | active |
| [YASA](#yasa) | library | 1 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [BIOT](#biot) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | MIT | stale |
| [HeartPy](#heartpy) | library | 0.3 GB | ≤16 GB | cpu, mcu | MIT | stale |
| [PULSE-7B](#pulse-7b) | neural-model | 5 GB | ≤16 GB | nvidia, apple | Apache-2.0 | stale |

## Entries

### Braindecode

**library** · by Braindecode community · small EEG networks params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: mostly BSD-3-Clause with some CC BY-NC components · released 2017 · active

- **What it does:** PyTorch toolbox for deep learning on EEG, ECoG, MEG and ECG with datasets, augmentations and standard architectures.
- **Good at:** Reference implementations of EEG decoders.
- **Weak at:** Mixed per-file licences; README does not list pretrained foundation models.
- **Links:** [Repo](https://github.com/braindecode/braindecode)
- **Popularity:** 1,346 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/braindecode/braindecode/pull/820) · [2](https://github.com/braindecode/braindecode/pull/796)

### CBraMod

**neural-model** · by Wang et al. · not stated params · memory need unknown · runs on cpu, nvidia · licence: MIT (repo) and Apache-2.0 (Hub weights card) · released 2024-12 · maintained

- **What it does:** EEG foundation model (ICLR 2025) for clinical and brain-computer-interface decoding with a pretrained checkpoint.
- **Good at:** Open weights for EEG decoding; CPU fallback in the quick start.
- **Weak at:** Size not stated; few independent reports.
- **Links:** [Hugging Face](https://hf.co/weighting666/CBraMod) · [Repo](https://github.com/wjq-learning/CBraMod)
- **Popularity:** 391 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/wjq-learning/CBraMod/issues/2) · [2](https://github.com/wjq-learning/CBraMod/issues/12) · [3](https://github.com/wjq-learning/CBraMod/issues/13) · [4](https://github.com/wjq-learning/CBraMod/issues/18) · [5](https://github.com/wjq-learning/CBraMod/issues/1)

### ECG-FM

**neural-model** · by Bo Wang Lab (Toronto) · 90.9M params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024 · maintained

- **What it does:** wav2vec 2.0 style ECG foundation model pretrained on MIMIC-IV-ECG and PhysioNet 2021, with a finetuned checkpoint.
- **Good at:** Small and MIT-licensed; weights on Hugging Face (wanglab/ecg-fm).
- **Weak at:** Training recipes assume multi-GPU; hospital data only.
- **What people say:** Users report that installation is hard, with dependency clashes between hydra-core and fairseq-signals and questions about which Python version to use. Others ask how to load the PhysioNet-finetuned checkpoint for inference, and one reports that the fairseq-signals repository it depends on cannot be found.
- **Links:** [Repo](https://github.com/bowang-lab/ECG-FM)
- **Discussion:** [1](https://github.com/bowang-lab/ecg-fm/issues/7) · [2](https://github.com/bowang-lab/ecg-fm/issues/1) · [3](https://github.com/bowang-lab/ecg-fm/issues/14) · [4](https://github.com/bowang-lab/ecg-fm/issues/2) · [5](https://github.com/bowang-lab/ecg-fm/issues/13)
- **Popularity:** 330 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “ECG-FM is a foundation model for electrocardiogram (ECG) analysis.” “ECG-FM has 90.9 million parameters, adopts the wav2vec 2.0 architecture, and was pretrained using the W2V+CMSC+RLM (WCR) method.” [source](https://github.com/bowang-lab/ECG-FM)

### ECGFounder

**neural-model** · by Peking University Digital Health · not stated in README params · needs about 0.9 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024-10 · maintained

- **What it does:** ECG foundation model trained on more than 10 million recordings with a 150-class classification head and fine-tuning examples.
- **Good at:** Permissive licence; checkpoint on Hugging Face.
- **Weak at:** Lead configuration and size not stated in the README.
- **Research note (no link, unverified):** The Hub shows only a few thousand downloads.
- **Links:** [Hugging Face](https://hf.co/PKUDigitalHealth/ECGFounder) · [Repo](https://github.com/PKUDigitalHealth/ECGFounder) · [Paper](https://arxiv.org/abs/2410.04133)
- **Popularity:** 173 GitHub stars · licence on record: MIT

### EEGPT (Braindecode port)

**neural-model** · by braindecode · 25M params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: BSD-3-Clause · released 2026-01 · active

- **What it does:** Pretrained EEG transformer packaged for the Braindecode library.
- **Good at:** Plug into Braindecode training loops.
- **Weak at:** Port of an existing model.
- **Research note (no link, unverified):** About 6,000 downloads.
- **Links:** [Hugging Face](https://huggingface.co/braindecode/eegpt-pretrained)
- **Popularity:** 3 Hugging Face likes · 5,984 recent downloads · licence on record: bsd-3-clause

### HuBERT-ECG (base and small)

**neural-model** · by Edoardo Coppola et al. · 93.1M base params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-NC-4.0 (non-commercial) · released 2024 · maintained

- **What it does:** HuBERT-style self-supervised ECG encoder with transformers loading and fine-tuned CardioLearning variants.
- **Good at:** Plain transformers loading; base and small sizes.
- **Weak at:** Non-commercial licence; custom code.
- **Research note (no link, unverified):** About 30K downloads for the base model.
- **Links:** [Hugging Face](https://hf.co/Edoardo-Coppola/hubert-ecg-base)

### LaBraM

**neural-model** · by Wei-Bang Jiang et al. (ICLR 2024) · about 5M to 369M by size params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT (repo) · released 2024-01 · maintained

- **What it does:** Large EEG foundation model that tokenises signal patches and is pre-trained on thousands of hours of EEG.
- **Good at:** Transfer to new EEG tasks with small labelled sets.
- **Weak at:** Needs matching channel layouts; last repo push was in 2025.
- **What people say:** Users trying to reproduce LaBraM report trouble getting the toy example and fine-tuning to run, including NaN or Inf warnings during finetuning. Common questions cover preprocessing: handling datasets whose channel count varies from 19 to 23, and missing preprocessing code for SEED-V and MoBI.
- **Links:** [Repo](https://github.com/935963004/LaBraM)
- **Discussion:** [1](https://github.com/935963004/LaBraM/issues/1) · [2](https://github.com/935963004/LaBraM/issues/45) · [3](https://github.com/935963004/LaBraM/issues/8) · [4](https://github.com/935963004/LaBraM/issues/48)
- **Popularity:** 695 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “LaBraM enables cross-dataset learning by segmenting the EEG signals into EEG channel patches.” “Vector-quantized neural spectrum prediction is used to train a semantically rich neural tokenizer that encodes continuous raw EEG channel patches into compact neural codes.” [source](https://github.com/935963004/LaBraM)
- **Discussions that name it:** [1](https://github.com/935963004/LaBraM/issues/22)

### MNE-Python

**library** · by MNE community · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2011 · active

- **What it does:** Standard Python package for EEG, MEG, sEEG and ECoG: loading, preprocessing, source estimation, time-frequency analysis and decoding.
- **Good at:** De facto base layer for EEG; large documentation.
- **Weak at:** Needs Python 3.11 or newer; steep learning curve.
- **What people say:** One thread asks whether a 3D NumPy array of epochs should be loaded as RawArray or EpochsArray in MNE.
- **Links:** [Repo](https://github.com/mne-tools/mne-python)
- **Discussion:** [1](https://stackoverflow.com/questions/31954245)
- **Popularity:** 3,624 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/mne-tools/mne-python/pull/3310) · [2](https://github.com/mne-tools/mne-python/pull/2710) · [3](https://github.com/mne-tools/mne-python/pull/2154) · [4](https://github.com/mne-tools/mne-python/pull/3728) · [5](https://github.com/mne-tools/mne-python/pull/3205)

### MOMENT-1-large

**neural-model** · by Carnegie Mellon Auton Lab · 346M params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2024-02 · maintained

- **What it does:** General time-series foundation model for forecasting, classification, anomaly detection and imputation, often tried on ECG and other biosignals.
- **Good at:** One model for several time-series tasks; works on any sensor signal without signal-specific setup.
- **Weak at:** Not trained specifically on physiology; specialised ECG and PPG models are usually better.
- **Research note (no link, unverified):** Over 3 million Hub downloads.
- **Links:** [Hugging Face](https://hf.co/AutonLab/MOMENT-1-large) · [Paper](https://arxiv.org/abs/2402.03885)

### NeuroKit2

**library** · by neuropsychology community · needs about 0.5 GB of memory (estimate) · runs on cpu, browser · licence: MIT · released 2019 · active

- **What it does:** Python toolbox for ECG, PPG, EDA, RSP, EMG and EOG processing, peak and wave delineation, HRV indices and simulation, with two-line pipelines.
- **Good at:** Broad coverage and friendly API; includes signal simulators for testing.
- **Weak at:** Issue tracker shows sampling-rate-dependent parameters, HRV edge cases and artifact correction that differs from Kubios.
- **What people say:** Open issues include PPG peak correction shrinking as sampling rate rises, implausible LF and HF values, a TINN HRV bug and artifact detection that differs from Kubios HRV.
- **Links:** [Repo](https://github.com/neuropsychology/NeuroKit)
- **Discussion:** [1](https://github.com/neuropsychology/NeuroKit/issues/1275) · [2](https://github.com/neuropsychology/NeuroKit/issues/1218) · [3](https://github.com/neuropsychology/NeuroKit/issues/1261)
- **Popularity:** 2,446 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “NeuroKit2 is a user-friendly package providing easy access to advanced biosignal processing routines.” “NeuroKit2: A Python toolbox for neurophysiological signal processing.” [source](https://github.com/neuropsychology/NeuroKit)
- **Discussions that name it:** [1](https://github.com/neuropsychology/NeuroKit/issues/364) · [2](https://github.com/neuropsychology/NeuroKit/pull/892)

### OpenTSLM

**neural-model** · by Stanford BDHG and ETH collaborators · 1.7B to 3B-class (Llama 3.2 1B default) params · needs about 3 GB of memory (estimate) · runs on nvidia, apple · licence: MIT (code); Hub checkpoints tagged other · released 2025-05 · active

- **What it does:** Time-series language models that treat sensor streams as a native input next to text, aimed at questions about ECG and activity data.
- **Good at:** Natural-language questions over vitals and wearable data.
- **Weak at:** Needs access to gated Llama or Gemma base models; early.
- **What people say:** A 2025 Hacker News thread questioned whether baking time series into the model beats letting an LLM call a time-series library from a script, and a commenter noted the exciting medical work is disease signals humans cannot see.
- **Links:** [Repo](https://github.com/StanfordBDHG/OpenTSLM) · [Home](https://www.opentslm.com/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45440431)
- **Popularity:** 1,280 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “OpenTSLM models can reason over multiple time series of any length at once, generating findings, captions, and rationales in natural language.” [source](https://github.com/StanfordBDHG/OpenTSLM)
- **When to use it, from the project's page** (picked by a model, not rewritten): “We tested these models across a wide range of tasks spanning Human Activity Recognition (HAR) from 3-axis acceleration data, sleep staging from EEG readings, 12-lead ECG question answering, and time series captioning.” [source](https://github.com/StanfordBDHG/OpenTSLM)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45449346) · [2](https://news.ycombinator.com/item?id=50456682) · [3](https://news.ycombinator.com/item?id=45443929) · [4](https://news.ycombinator.com/item?id=45443821)

### PaPaGei (PPG foundation model)

**neural-model** · by Nokia Bell Labs · small ResNet with mixture of experts (exact size not stated) params · memory need unknown · runs on cpu, nvidia · licence: BSD-3-Clause for the repo; weights licence not stated · released 2024-10 · maintained

- **What it does:** Open PPG foundation model pretrained on about 20 million public PPG segments; outputs 512-dimension embeddings for cardiovascular, sleep and wellbeing tasks.
- **Good at:** Tiny and open; runs on CPU for inference.
- **Weak at:** Weights are on Zenodo, not the Hub; weights licence unspecified.
- **Research note (no link, unverified):** The makers claim it beats larger time-series foundation models.
- **Links:** [Repo](https://github.com/Nokia-Bell-Labs/papagei-foundation-model)
- **Popularity:** 180 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/Nokia-Bell-Labs/papagei-foundation-model/issues/9)

### REVE (base 69M, large 390M)

**neural-model** · by brain-bzh · 69M and 390M params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: REVE Responsible Use License v1.0 (not OSI) · released 2025-11 · active

- **What it does:** EEG foundation model designed to work across electrode layouts and recording setups.
- **Good at:** Flexible electrode positions; ungated download.
- **Weak at:** Custom licence with use restrictions.
- **Research note (no link, unverified):** The base model has over 70,000 downloads, far more than other EEG checkpoints.
- **Links:** [Hugging Face](https://huggingface.co/brain-bzh/reve-base)
- **Popularity:** 62 Hugging Face likes · 70,163 recent downloads · licence on record: other

### SleepECG

**library** · by Clemens Brunner and contributors · small classical or neural stagers params · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2022 · active

- **What it does:** Sleep-stage classification from ECG alone, with heartbeat detection, feature extraction and loaders for open polysomnography datasets.
- **Good at:** Staging when no EEG is available; JOSS-published and installable from pip.
- **Weak at:** Coarser than EEG staging; README does not state whether pretrained models ship.
- **Links:** [Repo](https://github.com/cbrnr/sleepecg)
- **Popularity:** 143 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “SleepECG provides tools for sleep stage classification when EEG signals are not available.” [source](https://github.com/cbrnr/sleepecg)
- **When to use it, from the project's page** (picked by a model, not rewritten): “SleepECG provides tools for sleep stage classification when EEG signals are not available.” [source](https://github.com/cbrnr/sleepecg)
- **Discussions that name it:** [1](https://github.com/cbrnr/sleepecg/pull/22) · [2](https://github.com/cbrnr/sleepecg/pull/28) · [3](https://github.com/cbrnr/sleepecg/pull/116) · [4](https://github.com/cbrnr/sleepecg/pull/78) · [5](https://github.com/cbrnr/sleepecg/pull/249)

### SleepFM

**neural-model** · by Stanford (Zou group) · not stated params · memory need unknown · runs on nvidia · licence: CC-BY-NC-4.0 (non-commercial) · released 2024 · maintained

- **What it does:** Multimodal sleep foundation model trained on polysomnography with checkpoints for sleep staging and disease-risk prediction.
- **Good at:** Reads multiple PSG montages; staging and diagnosis checkpoints released.
- **Weak at:** README recommends 32 GB RAM and 8 CPU cores for the pipeline; whether inference fits in 16 GB with small batches is not stated.
- **Research note (no link, unverified):** The README says smaller GPUs can work by reducing batch size.
- **Links:** [Repo](https://github.com/zou-group/sleepfm-clinical)
- **Popularity:** 745 GitHub stars
- **Discussions that name it:** [1](https://github.com/zou-group/sleepfm-clinical/issues/11) · [2](https://github.com/zou-group/sleepfm-clinical/issues/10)

### wfdb-python

**library** · by MIT Laboratory for Computational Physiology (PhysioNet) · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: MIT · released 2016 · active

- **What it does:** Reads, writes and plots PhysioNet waveform and annotation files and offers resampling and QRS detection.
- **Good at:** Direct physionet:// reads of public ECG datasets such as MIT-BIH.
- **Weak at:** Data I/O, not modelling.
- **What people say:** Users report a Python 2.7 'non-ASCII character' SyntaxError when importing wfdb's processing module on macOS. Another asks how to read an EEG .rec file that has no .hea header.
- **Links:** [Repo](https://github.com/MIT-LCP/wfdb-python)
- **Discussion:** [1](https://stackoverflow.com/questions/54388973) · [2](https://stackoverflow.com/questions/75663099)
- **Popularity:** 864 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/MIT-LCP/wfdb-python/pull/511) · [2](https://github.com/MIT-LCP/wfdb-python/issues/452)

### YASA

**library** · by Raphael Vallat · gradient-boosted classifiers params · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2019 · active

- **What it does:** Open-source sleep toolbox: automatic sleep staging, spindle, slow-wave and REM detection, spectral analysis and hypnogram tools.
- **Good at:** Runs on a CPU; widely used in sleep research; compares wearables against polysomnography.
- **Weak at:** Human-tuned defaults struggle with mice or short epochs; loading a user-supplied classifier file can run arbitrary code (open security issue).
- **What people say:** Open issues cover arbitrary code execution when loading a classifier, persisting trained LightGBM models, epoch fragmentation on short epochs and adapting it to mice.
- **Links:** [Repo](https://github.com/raphaelvallat/yasa)
- **Discussion:** [1](https://github.com/raphaelvallat/yasa/issues/287) · [2](https://github.com/raphaelvallat/yasa/issues/139) · [3](https://github.com/raphaelvallat/yasa/issues/189)
- **Popularity:** 604 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/raphaelvallat/yasa/pull/130) · [2](https://github.com/raphaelvallat/yasa/pull/116) · [3](https://github.com/raphaelvallat/yasa/pull/187)

### BIOT

**neural-model** · by Yang et al. · small params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2023-05 · stale

- **What it does:** Cross-data biosignal transformer for EEG and ECG with variable channel counts.
- **Good at:** Handles mismatched channel sets.
- **Weak at:** No push since late 2023.
- **Research note (no link, unverified):** Used as an older baseline.
- **Links:** [Repo](https://github.com/ycq091044/BIOT)
- **Popularity:** 218 GitHub stars · licence on record: MIT

### HeartPy

**library** · by Paul van Gent · needs about 0.3 GB of memory (estimate) · runs on cpu, mcu · licence: MIT · released 2018 · stale

- **What it does:** Heart rate and HRV analysis for PPG and ECG with time and frequency measures, built for noisy field recordings.
- **Good at:** Simple and aimed at noisy wearable data.
- **Weak at:** The to-do list calls PPG morphology unstable; no automatic NaN handling; little recent activity.
- **Research note (no link, unverified):** The author's own to-do list flags PPG as unstable.
- **Links:** [Repo](https://github.com/paulvangentcom/heartrate_analysis_python)
- **Popularity:** 1,156 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/paulvangentcom/heartrate_analysis_python/issues/7) · [2](https://github.com/paulvangentcom/heartrate_analysis_python/issues/63) · [3](https://github.com/paulvangentcom/heartrate_analysis_python/issues/2) · [4](https://github.com/paulvangentcom/heartrate_analysis_python/issues/33) · [5](https://github.com/paulvangentcom/heartrate_analysis_python/issues/19)

### PULSE-7B

**neural-model** · by PULSE-ECG · 7.06B params · needs about 5 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2024-10 · stale

- **What it does:** LLaVA-style vision-language model that reads ECG images and answers questions about them.
- **Good at:** Reads ECG photos and printouts, not just raw signals.
- **Weak at:** Fine-tune of a 7B model; quantised it fits 16 GB; not a clinical tool.
- **Research note (no link, unverified):** Few hundred downloads.
- **Links:** [Hugging Face](https://huggingface.co/PULSE-ECG/PULSE-7B)
- **Popularity:** 42 Hugging Face likes · 682 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “We introduce PULSE-7B, a multimodal large language model (MLLM) specifically designed for ECG image interpretation.” [source](https://huggingface.co/PULSE-ECG/PULSE-7B)
- **When to use it, from the project's page** (picked by a model, not rewritten): “While traditional ECG interpretation methods are often constrained by their reliance on raw physiological signals and limited to specific cardiac conditions, PULSE-7B addresses these limitations by enabling robust interpretation of both printed and digital ECG images, making it especially valuable in resource-limited settings where access to raw signals may be restricted.” [source](https://huggingface.co/PULSE-ECG/PULSE-7B)

## Where to watch

- PhysioNet challenges and datasets
- neuropsychology/NeuroKit and mne-tools
- Nokia Bell Labs, bowang-lab, PKUDigitalHealth, zou-group on GitHub
- r/biosignals and r/QuantifiedSelf
- Sleep Research Society and arXiv eess.SP
