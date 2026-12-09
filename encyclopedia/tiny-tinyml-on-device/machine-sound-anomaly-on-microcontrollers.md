# Machine sound anomaly on microcontrollers

*Family: [Tiny, TinyML & on-device](README.md) · 17 entries · maturity: moving-fast · researched 2026-12-02*

Learns what a healthy machine sounds like (or vibrates like) and flags when the sound or vibration drifts, often with only normal data to train on.

**Uses:** predictive maintenance on pumps, fans, bearings and motors; factory line condition monitoring; appliance fault detection; vibration alarms on cheap sensor nodes

## State of play

The research baseline is the yearly DCASE Task 2 challenge on unsupervised anomalous sound detection; the official autoencoder baseline now supports the 2026 edition, which is noise-aware with a near and a far microphone channel. For microcontrollers, the MLCommons MLPerf Tiny anomaly benchmark uses a small ToyADMOS autoencoder with ready TFLite and quantised versions, and vendor AutoML tools (NanoEdge AI Studio, Edge Impulse) generate unsupervised detectors from a few minutes of normal data. Stronger research systems use self-supervised or generic audio embeddings such as BEATs, which are too large for MCUs but fit a Raspberry Pi. Practitioners struggle with domain shift (new noise, a new machine) and with choosing a threshold without any anomalies to test on. Open end-to-end MCU examples exist but are mostly small hobby repos.

## What's still missing

No pretrained, permissively licensed, microcontroller-sized machine-sound anomaly model that generalises to unseen machines. Hugging Face has almost nothing here (a handful of dataset mirrors and one student CNN). No standard threshold-selection method without labelled anomalies.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [1D-CNN vibration predictive maintenance on ESP32](#1d-cnn-vibration-predictive-maintenance-on-esp32) | neural-model | 0 MB | ≤16 GB | mcu | no licence file detected | active |
| [BEATs audio embeddings](#beats-audio-embeddings) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia | MIT (unilm repo); weights are distributed through OneDrive links | maintained |
| [DCASE Task 2 baseline autoencoder (2023 to 2026)](#dcase-task-2-baseline-autoencoder-2023-to-2026) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | custom NTT licence (LICENSEv2.1.pdf in repo); read before commercial use | active |
| [Edge Impulse anomaly detection blocks](#edge-impulse-anomaly-detection-blocks) | tool-app | 0 MB | ≤16 GB | mcu, cpu | Hosted platform; free Developer plan for prototyping, paid for production; exported library BSD | active |
| [emlearn outlier detection on microcontrollers](#emlearn-outlier-detection-on-microcontrollers) | library | 0 MB | ≤16 GB | mcu | MIT | active |
| [GenRepASD (BEATs generic representations for ASD)](#genrepasd-beats-generic-representations-for-asd) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [Isolation Forest, One-Class SVM and PyOD (classical outlier detection)](#isolation-forest-one-class-svm-and-pyod-classical-outlier-detection) | classical-method | 0.2 GB | ≤16 GB | cpu | BSD-3-Clause (scikit-learn); BSD (PyOD) | active |
| [MLPerf Tiny anomaly detection reference (ToyADMOS autoencoder)](#mlperf-tiny-anomaly-detection-reference-toyadmos-autoencoder) | neural-model | 0 MB | ≤16 GB | mcu | Apache-2.0 | maintained |
| [MOMENT anomaly detection mode](#moment-anomaly-detection-mode) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [NanoEdge AI Studio (anomaly detection)](#nanoedge-ai-studio-anomaly-detection) | tool-app | 0 MB | ≤16 GB | mcu | ST proprietary freeware desktop tool (closed source, generates a static library) | active |
| [ST FP-AI-MONITOR1 condition monitoring function pack](#st-fp-ai-monitor1-condition-monitoring-function-pack) | library | 0 MB | ≤16 GB | mcu | ST software licence (not verified) | maintained |
| [STUMPY (matrix profile)](#stumpy-matrix-profile) | library | 0.1 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [AE-ASD (autoencoder and IDNN methods)](#ae-asd-autoencoder-and-idnn-methods) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [Noisy-ArcMix / TASTgram-MFN](#noisy-arcmix--tastgram-mfn) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [ssl4asd (self-supervised ASD)](#ssl4asd-self-supervised-asd) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | GPL-3.0 | stale |
| [STgram-MFN](#stgram-mfn) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | no licence file detected | stale |
| [TWFR-GMM (time-weighted frequency features + Gaussian mixture)](#twfr-gmm-time-weighted-frequency-features--gaussian-mixture) | classical-method | 0.1 GB | ≤16 GB | cpu, mcu | MIT | stale |

## Entries

### 1D-CNN vibration predictive maintenance on ESP32

**neural-model** · by community (Hemanth-M-1806) · needs about 0 MB of memory (estimate) · runs on mcu · licence: no licence file detected · released 2026-10 · active

- **What it does:** A complete example: MPU6050 vibration data logging, a small 1D CNN that detects misalignment and imbalance in rotating machinery, and an ESP32 that triggers a braking routine.
- **Good at:** End-to-end data to device example that you can read in an afternoon.
- **Weak at:** Hobby scale with no licence; trained on a lab rig.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/Hemanth-M-1806/predictive-maintance-1dcnn)
- **How it works, from the project's page** (picked by a model, not rewritten): “An end-to-end TinyML application that utilizes a 1D Convolutional Neural Network (1D-CNN) to analyze real-time multi-axis vibration signals (MPU6050) and detect mechanical anomalies (misalignment and imbalance) on rotating machinery.” [source](https://github.com/Hemanth-M-1806/predictive-maintance-1dcnn)

### BEATs audio embeddings

**neural-model** · by Microsoft · about 90M params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT (unilm repo); weights are distributed through OneDrive links · released 2022-12 · maintained

- **What it does:** Self-supervised audio pretraining with acoustic tokenizers; its frozen embeddings are a common feature extractor for sound-event and anomaly tasks.
- **Good at:** A strong general audio feature extractor that is easy to use frozen.
- **Weak at:** Weights are on OneDrive rather than a hub; far above microcontroller scale.
- **Research note (no link, unverified):** Used heavily in DCASE-style papers; the research read no forum threads.
- **Links:** [Repo](https://github.com/microsoft/unilm) · [Paper](https://arxiv.org/abs/2212.09058)
- **Popularity:** 22,254 GitHub stars · licence on record: MIT

### DCASE Task 2 baseline autoencoder (2023 to 2026)

**neural-model** · by NTT (DCASE organisers) · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: custom NTT licence (LICENSEv2.1.pdf in repo); read before commercial use · released 2023 · active

- **What it does:** PyTorch autoencoder baseline for first-shot and noise-aware anomalous sound detection with two scoring modes (reconstruction error, or a Mahalanobis distance). The 2026 version takes a two-channel near-mic and far-mic input.
- **Good at:** The reference everyone compares to, with download scripts for each year's data.
- **Weak at:** Per machine-type models, sensitive to background noise; a user asked about adapting it to a machine in real, windy and rainy conditions and was pointed to research papers rather than a recipe.
- **What people say:** A GitHub issue asks whether it can classify a real rotating machine under outdoor noise and the maintainers refer to challenge papers, which tells you the baseline is a starting point, not a deployable product.
- **Links:** [Repo](https://github.com/nttcslab/dcase2023_task2_baseline_ae) · [Home](https://dcase.community/challenge2026/)
- **Discussion:** [1](https://github.com/nttcslab/dcase2023_task2_baseline_ae/issues/26)
- **Popularity:** 106 GitHub stars

### Edge Impulse anomaly detection blocks

**tool-app** · by Edge Impulse (Qualcomm) · needs about 0 MB of memory (estimate) · runs on mcu, cpu · licence: Hosted platform; free Developer plan for prototyping, paid for production; exported library BSD · released 2021 · active

- **What it does:** Record normal vibration or audio, pick spectral features, and train an unsupervised K-means or Gaussian-mixture style anomaly block or a small autoencoder, then export C++ for a board.
- **Good at:** No-code path to a working on-device anomaly detector with visual score thresholds.
- **Weak at:** Closed hosted service; free tier limits.
- **What people say:** A community thread on Hacker News in 2020 asked for open-source projects on sound-based predictive maintenance and got few answers, which is why hosted tools dominate.
- **Links:** [Home](https://edgeimpulse.com/pricing)
- **Discussion:** [1](https://news.ycombinator.com/item?id=25491386)

### emlearn outlier detection on microcontrollers

**library** · by community (emlearn) · needs about 0 MB of memory (estimate) · runs on mcu · licence: MIT · released 2018 · active

- **What it does:** Converts scikit-learn anomaly and outlier detectors to portable C99 code with no dynamic allocation, usable from about 2 kB of flash.
- **Good at:** Gets a classical anomaly model onto any chip with a C compiler.
- **Weak at:** Fixed-point support is mainly for tree-based models and was under-documented.
- **What people say:** Issue threads show users hitting fixed-point and tree-size limits, which the maintainer addressed with documentation.
- **Links:** [Repo](https://github.com/emlearn/emlearn) · [Home](https://emlearn.readthedocs.io/en/latest/anomaly_detection.html)
- **Discussion:** [1](https://github.com/emlearn/emlearn/issues/75)
- **Popularity:** 777 GitHub stars · licence on record: MIT

### GenRepASD (BEATs generic representations for ASD)

**neural-model** · by community (Phuriches) · about 90M (BEATs backbone) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2025-03 · maintained

- **What it does:** ICASSP 2025 code that uses a generic pretrained audio model (BEATs) and a simple scorer for domain-generalised anomalous sound detection across DCASE 2020 and 2023 data.
- **Good at:** Strong, simple approach that avoids training a new deep model per machine.
- **Weak at:** BEATs is far too large for an MCU; needs a Pi-class device or PC.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/Phuriches/GenRepASD) · [Paper](https://arxiv.org/abs/2409.05035)
- **Popularity:** 30 GitHub stars · licence on record: MIT

### Isolation Forest, One-Class SVM and PyOD (classical outlier detection)

**classical-method** · by scikit-learn and PyOD community · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause (scikit-learn); BSD (PyOD) · released 2007 · active

- **What it does:** General-purpose outlier detectors trained on 'normal' feature vectors (spectral bands, RMS, crest factor); PyOD 3 bundles dozens of algorithms and now ships agentic helpers.
- **Good at:** Strong baseline for vibration features on a cheap gateway; trivial to run and explain.
- **Weak at:** Needs sensible features; not directly an MCU deployment.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/yzhao062/pyod) · [Home](https://github.com/scikit-learn/scikit-learn)
- **Popularity:** 10,112 GitHub stars · licence on record: BSD-2-Clause

### MLPerf Tiny anomaly detection reference (ToyADMOS autoencoder)

**neural-model** · by MLCommons · needs about 0 MB of memory (estimate) · runs on mcu · licence: Apache-2.0 · released 2021 · maintained

- **What it does:** A small dense autoencoder derived from the DCASE 2020 baseline, shipped with pretrained, TFLite and quantised versions plus scripts to verify the quantised model, as the anomaly benchmark for microcontroller hardware.
- **Good at:** A known microcontroller-sized anomaly model with a reproducible quantisation path.
- **Weak at:** Trained on one benchmark data set of toy machines; thresholds are not portable to your machine.
- **What people say:** Users porting the reference to microcontrollers asked how the EEMBC runner interfaces with it, and one found the anomaly submitter's addQuantize and addDequantize calls confusing and had trouble importing the files they need.
- **Links:** [Repo](https://github.com/mlcommons/tiny)
- **Discussion:** [1](https://github.com/mlcommons/tiny/issues/60) · [2](https://github.com/mlcommons/tiny/issues/101)
- **Popularity:** 493 GitHub stars · licence on record: Apache-2.0

### MOMENT anomaly detection mode

**neural-model** · by CMU Auton Lab · 38M to 346M params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024-05 · maintained

- **What it does:** The MOMENT time-series foundation model can reconstruct a vibration or sensor series and flag points with large reconstruction error.
- **Good at:** Pretrained, zero-training baseline for gateway-side vibration monitoring.
- **Weak at:** Not for audio waveforms at 16 kHz and not for microcontrollers.
- **What people say:** A GitHub user found the docs unclear on whether MOMENT forecast generation can run on one GPU, several GPUs or several nodes, and asked for guidance.
- **Links:** [Hugging Face](https://huggingface.co/AutonLab/MOMENT-1-small) · [Repo](https://github.com/moment-timeseries-foundation-model/moment)
- **Discussion:** [1](https://github.com/moment-timeseries-foundation-model/moment/issues/24)
- **Popularity:** 886 GitHub stars · 11 Hugging Face likes · 37,611 recent downloads · licence on record: mit

### NanoEdge AI Studio (anomaly detection)

**tool-app** · by STMicroelectronics · needs about 0 MB of memory (estimate) · runs on mcu · licence: ST proprietary freeware desktop tool (closed source, generates a static library) · released unknown · active

- **What it does:** Desktop AutoML that tests many small unsupervised detectors on your normal data and exports the best as a compact library that can keep learning on the device.
- **Good at:** Very small generated code and a no-ML-expert workflow for vibration and sound.
- **Weak at:** Closed; the research could not open ST's pages, so licence and feature details should be verified.
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=39026247) · [2](https://news.ycombinator.com/item?id=22412951)

### ST FP-AI-MONITOR1 condition monitoring function pack

**library** · by STMicroelectronics · needs about 0 MB of memory (estimate) · runs on mcu · licence: ST software licence (not verified) · released unknown · maintained

- **What it does:** STM32 firmware package demonstrating on-sensor condition monitoring (anomaly detection and classification) on a vibration sensor node.
- **Good at:** A ready STM32 reference design for vibration monitoring.
- **Weak at:** ST pages timed out so details are from general knowledge; the GitHub mirror README could not be fetched.
- **What people say:** No community discussion linked yet.

### STUMPY (matrix profile)

**library** · by TD Ameritrade / community · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2019 · active

- **What it does:** A Python library that computes the matrix profile of a time series, finding repeated patterns (motifs) and the most unusual subsequences (discords) with no training step.
- **Good at:** Training-free anomaly and motif discovery on vibration or sensor streams.
- **Weak at:** Works on windows of data on a PC or Pi-class board, not on microcontrollers; sensitive to window length choice.
- **Research note (no link, unverified):** The repo tags anomaly-detection and lists motif discovery, segmentation and time series chains as supported tasks.
- **Links:** [Repo](https://github.com/TDAmeritrade/stumpy)
- **Popularity:** 4,179 GitHub stars

### AE-ASD (autoencoder and IDNN methods)

**neural-model** · by community (liuyoude) · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022 · stale

- **What it does:** Reimplements the DCASE 2020 autoencoder baseline and an interpolation-deep-neural-network (IDNN) variant for anomalous sound detection.
- **Good at:** Small models that are quick to retrain.
- **Weak at:** Not updated since January 2023.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/liuyoude/AE-ASD)
- **Popularity:** 13 GitHub stars · licence on record: MIT

### Noisy-ArcMix / TASTgram-MFN

**neural-model** · by KAIST (soonhyeon) · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024 · stale

- **What it does:** Adds a noisy angular-margin loss with mixup to the STgram family so the normal-sound cluster is more compact and easier to separate from anomalies.
- **Good at:** MIT-licensed training recipe that improves a familiar baseline.
- **Weak at:** Research code last touched in August 2024.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/soonhyeon/Noisy-ArcMix)
- **Popularity:** 33 GitHub stars · licence on record: MIT

### ssl4asd (self-supervised ASD)

**neural-model** · by community (wilkinghoff) · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: GPL-3.0 · released 2023 · stale

- **What it does:** A DCASE 2023 first-shot system combining supervised and self-supervised learning of machine and attribute labels, from a researcher who has run a long series of DCASE entries.
- **Good at:** A well-regarded research recipe for domain-shifted anomaly detection.
- **Weak at:** GPL-3.0 copyleft; research repo.
- **Research note (no link, unverified):** Mainly used by challenge participants.
- **Links:** [Repo](https://github.com/wilkinghoff/ssl4asd)
- **Popularity:** 44 GitHub stars · licence on record: GPL-3.0

### STgram-MFN

**neural-model** · by community (liuyoude) · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: no licence file detected · released 2022 · stale

- **What it does:** Anomalous sound detection that fuses spectral and temporal-gram features and uses a MobileFaceNet to classify machine IDs for self-supervised training on DCASE 2020 data.
- **Good at:** A popular, simple stable baseline for the 2020 challenge.
- **Weak at:** Last updated 2023, no licence, config tied to the 2020 machine IDs.
- **What people say:** GitHub issues are mostly about setting the number of ID classes and dataset layout, which is typical of research code.
- **Links:** [Repo](https://github.com/liuyoude/STgram-MFN)
- **Discussion:** [1](https://github.com/liuyoude/STgram-MFN/issues/8)
- **Popularity:** 109 GitHub stars

### TWFR-GMM (time-weighted frequency features + Gaussian mixture)

**classical-method** · by community (liuyoude) · needs about 0.1 GB of memory (estimate) · runs on cpu, mcu · licence: MIT · released 2023 · stale

- **What it does:** A non-neural pipeline: a weighted frequency-domain audio representation fed to a Gaussian mixture model estimator for anomaly scoring on DCASE data.
- **Good at:** Tiny, trains in seconds, easy to port to C.
- **Weak at:** Needs hand-set features and per-machine tuning.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/liuyoude/TWFR-GMM)
- **Popularity:** 28 GitHub stars · licence on record: MIT

## Where to watch

- DCASE community Task 2 pages and workshop proceedings
- MLCommons Tiny benchmark repo
- Awesome-Anomalous-Sound-Detection-Methods list
- Hitachi MIMII and NTT ToyADMOS2 datasets on Zenodo
- Edge Impulse and ST NanoEdge blogs
- Hugging Face audio-classification and tabular tags
