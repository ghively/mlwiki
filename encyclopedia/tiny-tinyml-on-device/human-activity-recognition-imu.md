# Human activity recognition (IMU)

*Family: [Tiny, TinyML & on-device](README.md) · 16 entries · maturity: mature · researched 2026-12-02*

Classifies what a person is doing (walking, sitting, running, stairs, cycling and so on) from short windows of accelerometer and gyroscope data.

**Uses:** step and activity tracking on watches, bands and phones; gesture or exercise recognition on a microcontroller; free-living physical-activity research from wrist accelerometers; context signal for fall detection, gait analysis and sleep

## State of play

There are two practical camps. The first is microcontroller-ready tiny CNNs such as ST's GMP and IGN models (about 1.5K and 3K parameters, pretrained on WISDM and an ST dataset) plus vendor AutoML tools (Edge Impulse, NanoEdge) that turn your own labelled windows into a C library. The second is the open time-series classification stack (aeon and sktime with ROCKET-style kernels, tsai, tsfresh plus a random forest), which many practitioners treat as the strong default for small labelled datasets. Pretrained wearable foundation models exist but are few and often licence-limited: Oxford's HARNet/ssl-wearables and stepcount are academic-use only, LIMU-BERT is MIT, and general time-series models (MOMENT, Mantis) are permissive but not IMU-specific. Smartwatch-vendor models are closed, and Google's SensorLM paper had no downloadable weights that I could find. The open problems are domain shift between devices, wear positions and sampling rates, scarce labels, and old pinned environments that make pretrained checkpoints hard to load.

## What's still missing

No permissive, well-maintained, pretrained IMU activity foundation model with a clean licence (HARNet is academic-only, SensorLM has no weights). No standard cross-device benchmark for tiny models. Most HF 'human activity recognition' uploads are one-off student LSTMs with no licence and no downloads.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [aeon (time-series classification toolkit)](#aeon-time-series-classification-toolkit) | library | 0.5 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [Edge Impulse (motion classification)](#edge-impulse-motion-classification) | tool-app | 0 MB | ≤16 GB | mcu, cpu, phone | Hosted platform; free Developer plan for prototyping, paid Enterprise for production and distribution; exported C++ SDK is BSD | active |
| [GGIR](#ggir) | library | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Hand-crafted features + tree ensembles (tsfresh, scikit-learn)](#hand-crafted-features--tree-ensembles-tsfresh-scikit-learn) | classical-method | 0.3 GB | ≤16 GB | cpu, mcu | MIT (tsfresh) and BSD-3-Clause (scikit-learn) | active |
| [HARNet / ssl-wearables (Oxford)](#harnet--ssl-wearables-oxford) | neural-model | ? | ? | cpu, nvidia | Oxford Academic Use Licence (non-commercial research only) | maintained |
| [LIMU-BERT (and LIMU-BERT-X)](#limu-bert-and-limu-bert-x) | neural-model | ? | ? | cpu, nvidia, phone | MIT | maintained |
| [Mantis (8M) and MantisV2 (4M)](#mantis-8m-and-mantisv2-4m) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [MOMENT (small / base / large)](#moment-small--base--large) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [NanoEdge AI Studio](#nanoedge-ai-studio) | tool-app | 0 MB | ≤16 GB | mcu | ST proprietary freeware desktop tool (closed source, generates a static library) | active |
| [Scikit Digital Health (SKDH)](#scikit-digital-health-skdh) | library | 0.5 GB | ≤16 GB | cpu | MIT | maintained |
| [sktime](#sktime) | library | 0.5 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [ST GMP HAR (global-max-pooling CNN)](#st-gmp-har-global-max-pooling-cnn) | neural-model | 0 MB | ≤16 GB | mcu | ST custom licence SLA0044 (shown as 'other' on Hugging Face); read before shipping | active |
| [ST IGN HAR (Ignatov-style CNN)](#st-ign-har-ignatov-style-cnn) | neural-model | 0 MB | ≤16 GB | mcu | ST custom licence SLA0044 (shown as 'other' on Hugging Face); read before shipping | active |
| [stepcount (Oxford wrist step counter)](#stepcount-oxford-wrist-step-counter) | neural-model | ? | ? | cpu, nvidia | Oxford Academic Use Licence (non-commercial research only) | active |
| [tsai (timeseriesAI)](#tsai-timeseriesai) | library | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [Arduino TensorFlow Lite Micro motion tutorials](#arduino-tensorflow-lite-micro-motion-tutorials) | library | 0 MB | ≤16 GB | mcu | no licence file detected in the tutorial repo; check before reuse | stale |

## Entries

### aeon (time-series classification toolkit)

**library** · by aeon-toolkit community · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released unknown · active

- **What it does:** Scikit-learn-style library covering time-series classification, regression, clustering, forecasting and anomaly detection, with contributions from the researchers behind the algorithms (including the convolution-kernel ROCKET family and deep models).
- **Good at:** Quick, strong baselines for HAR windows on a plain CPU; maintained by algorithm authors.
- **Weak at:** Desktop Python only; the fastest classifiers are not trivially portable to a microcontroller.
- **Research note (no link, unverified):** No forum threads read; commit activity was within a day of this research.
- **Links:** [Repo](https://github.com/aeon-toolkit/aeon) · [Home](https://www.aeon-toolkit.org/)
- **Popularity:** 1,486 GitHub stars · licence on record: BSD-3-Clause

### Edge Impulse (motion classification)

**tool-app** · by Edge Impulse (owned by Qualcomm since 2025) · needs about 0 MB of memory (estimate) · runs on mcu, cpu, phone · licence: Hosted platform; free Developer plan for prototyping, paid Enterprise for production and distribution; exported C++ SDK is BSD · released 2019 · active

- **What it does:** A web studio where you record IMU data, pick DSP features plus a small NN or anomaly block, and export a C++ library or firmware. EON Tuner searches DSP and model combinations that fit your device.
- **Good at:** The fastest route from sensor to running firmware for a non-specialist, with many board targets.
- **Weak at:** Closed hosted service; free tier limits compute time, projects and production use; platform dependency.
- **What people say:** A Hacker News commenter says they 'cannot overstate how amazing Edge Impulse is' for getting started on small embedded devices. Qualcomm's March 2025 acquisition drew little comment.
- **Links:** [Repo](https://github.com/edgeimpulse/example-standalone-inferencing) · [Home](https://edgeimpulse.com/pricing)
- **Discussion:** [1](https://news.ycombinator.com/item?id=27324844) · [2](https://news.ycombinator.com/item?id=43318195)
- **Popularity:** 41 GitHub stars · licence on record: BSD-3-Clause-Clear

### GGIR

**library** · by community (Accelting / WADPAC) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released unknown · active

- **What it does:** R package that processes raw multi-day accelerometer files into sleep, physical-activity and non-wear metrics using rules and signal processing rather than a neural network.
- **Good at:** The standard open, transparent pipeline for research-grade accelerometer data; very active (commits within days of this research).
- **Weak at:** R-only and file-oriented; it outputs summary metrics rather than a per-window activity label you can run on a device.
- **Research note (no link, unverified):** No forum threads read this pass; documentation and the CRAN package page are its main presence.
- **Links:** [Repo](https://github.com/wadpac/GGIR) · [Home](https://wadpac.github.io/GGIR/)
- **Popularity:** 151 GitHub stars · licence on record: Apache-2.0

### Hand-crafted features + tree ensembles (tsfresh, scikit-learn)

**classical-method** · by community · needs about 0.3 GB of memory (estimate) · runs on cpu, mcu · licence: MIT (tsfresh) and BSD-3-Clause (scikit-learn) · released unknown · active

- **What it does:** The classic recipe: compute statistical and spectral features from each sensor window with tsfresh or by hand, then classify with a random forest or gradient-boosted trees. The trees can later be converted to C for a microcontroller (see emlearn).
- **Good at:** Small data, interpretable features, trivial to run and debug; often hard to beat on a few hundred labelled windows.
- **Weak at:** Feature design is manual work and feature extraction can be heavy on a device.
- **What people say:** An old but heavily upvoted Hacker News LSTM-for-HAR thread asked why HAR never became commercially popular, which reflects how often simple features plus trees end up being the shipped answer.
- **Links:** [Repo](https://github.com/blue-yonder/tsfresh) · [Home](https://github.com/scikit-learn/scikit-learn)
- **Discussion:** [1](https://news.ycombinator.com/item?id=13049143)
- **Popularity:** 9,497 GitHub stars · licence on record: MIT

### HARNet / ssl-wearables (Oxford)

**neural-model** · by University of Oxford (OxWearables) · memory need unknown · runs on cpu, nvidia · licence: Oxford Academic Use Licence (non-commercial research only) · released 2022-06 · maintained

- **What it does:** Self-supervised 1D CNN feature extractors (harnet5, harnet10, harnet30) pretrained on about 700,000 person-days of wrist accelerometer data; you attach and train a small classifier head for your own activity labels. Assumes 30 Hz input.
- **Good at:** Strong generic wrist-accelerometer features when you have few labels; loads in one torch.hub call.
- **Weak at:** Academic-use-only licence blocks products; the README pins Python 3.7 and an old Torch; the classifier head ships untrained.
- **What people say:** Recent GitHub issues show users on modern Python and Torch failing to load the pretrained checkpoint, and the maintainers advise dropping to Python 3.8 and Torch 2.0. People also ask how to reproduce the UK Biobank setup.
- **Links:** [Repo](https://github.com/OxWearables/ssl-wearables) · [Paper](https://arxiv.org/abs/2206.02909)
- **Discussion:** [1](https://github.com/OxWearables/ssl-wearables/issues/29)
- **Popularity:** 173 GitHub stars

### LIMU-BERT (and LIMU-BERT-X)

**neural-model** · by HKUST / WANDS lab · memory need unknown · runs on cpu, nvidia, phone · licence: MIT · released 2021-11 · maintained

- **What it does:** A lightweight BERT-style model pretrained on unlabelled phone IMU data that produces embeddings for a small GRU classifier. LIMU-BERT-X is a later release trained on about 1.43 million hours of real-world phone sensor data.
- **Good at:** Makes a good HAR classifier from few labels and was designed to be light enough for phones.
- **Weak at:** Shipped checkpoints are per-dataset and tied to a specific window layout; research-code ergonomics.
- **What people say:** A GitHub issue shows a user getting near-chance accuracy because they loaded the wrong dataset's checkpoint and then hit a sequence-length mismatch (classifier trained on 20-step sequences, embeddings made at 120). The authors point to a reshape fix.
- **Links:** [Repo](https://github.com/dapowan/LIMU-BERT-Public) · [Paper](https://dl.acm.org/doi/10.1145/3485730.3485937) · [Home](https://github.com/WANDS-HKUST/LIMU-BERT_Experience)
- **Discussion:** [1](https://github.com/dapowan/LIMU-BERT-Public/issues/14)
- **Popularity:** 144 GitHub stars · licence on record: MIT

### Mantis (8M) and MantisV2 (4M)

**neural-model** · by Huawei Noah's Ark (paris-noah) · 8.1M (Mantis), 4.2M (MantisV2) params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-10 · active

- **What it does:** A small open foundation model aimed specifically at time-series classification; use it frozen to extract features and train a classifier, or fine-tune it on one GPU or even a CPU. Published at ICML 2026 and updated to version 1.1.0.
- **Good at:** Small enough to fine-tune cheaply; designed for classification and for well-calibrated confidence.
- **Weak at:** Generic time series rather than IMU-specific; still too large for microcontrollers.
- **What people say:** A GitHub user asked which downstream classifier the paper used for its UCR-91 results, Random Forest or logistic regression with StandardScaler.
- **Links:** [Hugging Face](https://huggingface.co/paris-noah/Mantis-8M) · [Repo](https://github.com/vfeofanov/mantis) · [Paper](https://arxiv.org/abs/2502.15637)
- **Discussion:** [1](https://github.com/vfeofanov/mantis/issues/21)
- **Popularity:** 161 GitHub stars · 26 Hugging Face likes · 33,275 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/vfeofanov/mantis/issues/3) · [2](https://github.com/vfeofanov/mantis/issues/14)

### MOMENT (small / base / large)

**neural-model** · by CMU Auton Lab · 38M (small) to 346M (large) params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2024-05 · maintained

- **What it does:** Open time-series foundation model family usable for classification, forecasting, anomaly detection and imputation; the small variant is cheap enough to embed sensor windows on a laptop CPU.
- **Good at:** Zero-code embeddings plus a linear head for unseen sensor tasks; one model for several time-series jobs.
- **Weak at:** Not trained specifically on IMU activity data and far too big for a microcontroller.
- **What people say:** A user found the docs unclear on whether forecast generation runs on a GPU, multiple GPUs or across nodes, and asked for guidance.
- **Links:** [Hugging Face](https://huggingface.co/AutonLab/MOMENT-1-small) · [Repo](https://github.com/moment-timeseries-foundation-model/moment) · [Paper](https://arxiv.org/abs/2402.03885)
- **Discussion:** [1](https://github.com/moment-timeseries-foundation-model/moment/issues/24)
- **Popularity:** 886 GitHub stars · 11 Hugging Face likes · 37,611 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “MOMENT is a family of foundation models for general-purpose time-series analysis.” [source](https://huggingface.co/AutonLab/MOMENT-1-small)

### NanoEdge AI Studio

**tool-app** · by STMicroelectronics · needs about 0 MB of memory (estimate) · runs on mcu · licence: ST proprietary freeware desktop tool (closed source, generates a static library) · released unknown · active

- **What it does:** Desktop AutoML tool that benchmarks many small classical and neural models on your sensor data and emits a compact library for an STM32 or other MCU, with anomaly detection, classification and regression modes.
- **Good at:** Very small generated libraries and no-code workflow for vibration, motion and current signals.
- **Weak at:** Closed tool; I could not open ST's product page this pass, so licence details here come from general knowledge and should be checked.
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=39026247) · [2](https://news.ycombinator.com/item?id=22412951)

### Scikit Digital Health (SKDH)

**library** · by Pfizer open source · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · maintained

- **What it does:** Python package for reading wearable IMU files and running ready-made algorithms for gait, sit-to-stand, sleep and activity.
- **Good at:** Clinically oriented, interpretable algorithms with file readers for Axivity and GeneActiv.
- **Weak at:** Not a general activity classifier and not built for microcontrollers.
- **Links:** [Repo](https://github.com/PfizerRD/scikit-digital-health) · [Home](https://scikit-digital-health.readthedocs.io/en/latest/)
- **Popularity:** 113 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Scikit Digital Health (SKDH) is a Python package with methods for ingesting and analyzing wearable inertial sensor data.” [source](https://github.com/PfizerRD/scikit-digital-health)

### sktime

**library** · by community · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released unknown · active

- **What it does:** Unified Python interface to time-series classification, clustering, forecasting and anomaly or change-point detection, compatible with scikit-learn tools.
- **Good at:** Pipelines, tuning and validation across many time-series estimators.
- **Weak at:** Breadth over speed; not an embedded runtime.
- **Links:** [Repo](https://github.com/sktime/sktime) · [Home](https://www.sktime.net/en/stable/users.html)
- **Popularity:** 10,115 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “It provides a unified interface for multiple time series learning tasks.” “It comes with time series algorithms and \[scikit-learn\] compatible tools to build, tune, and validate time series models.” “Our objective is to enhance the interoperability and usability of the time series analysis ecosystem in its entirety. sktime provides a unified interface for distinct but related time series learning tasks.” [source](https://github.com/sktime/sktime)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Currently, this includes forecasting, time series classification, clustering, anomaly/changepoint detection, and other tasks.” [source](https://github.com/sktime/sktime)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=39344409) · [2](https://news.ycombinator.com/item?id=36436140) · [3](https://news.ycombinator.com/item?id=36436100) · [4](https://news.ycombinator.com/item?id=36435719) · [5](https://news.ycombinator.com/item?id=36435678)

### ST GMP HAR (global-max-pooling CNN)

**neural-model** · by STMicroelectronics · 1.5K params · needs about 0 MB of memory (estimate) · runs on mcu · licence: ST custom licence SLA0044 (shown as 'other' on Hugging Face); read before shipping · released 2024-12 · active

- **What it does:** A very small CNN that classifies activity from 3-axis accelerometer windows (24 or 48 samples) after gravity rotation and suppression filtering. Pretrained on the public WISDM dataset and an ST-collected 'mobility' dataset, aimed at STM32L4 and STM32U5 boards.
- **Good at:** Tiny flash and RAM use, a ready path through ST's STM32Cube AI toolchain, and a model you can retrain on your own windows from the same repo.
- **Weak at:** Accelerometer only, a fixed small set of classes, and tied to ST's toolchain and licence; no gyroscope or heart-rate fusion.
- **What people say:** I found no practitioner threads about this specific model; the ST model card and zoo docs are the main voice. The wider TinyML discussion on Hacker News says deployed TinyML mostly hides inside products rather than getting talked about.
- **Links:** [Hugging Face](https://huggingface.co/STMicroelectronics/GMP-HAR-model) · [Repo](https://github.com/STMicroelectronics/stm32ai-modelzoo-services) · [Home](https://edgeai.st.com/model-explorer/models)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39014866)
- **Popularity:** 174 GitHub stars · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “It is a convolutional neural network (CNN) based model that uses Global Max Pooling before feeding the data to the fully-connected (Dense) layer for performing the human activity recognition (HAR) task based on the accelerometer data.” [source](https://huggingface.co/STMicroelectronics/GMP-HAR-model)

### ST IGN HAR (Ignatov-style CNN)

**neural-model** · by STMicroelectronics · 3.1K params · needs about 0 MB of memory (estimate) · runs on mcu · licence: ST custom licence SLA0044 (shown as 'other' on Hugging Face); read before shipping · released 2024-12 · active

- **What it does:** A slightly larger convolutional HAR model than GMP (3,064 parameters) based on a published accelerometer CNN design, trained on WISDM and ST's mobility data with 24 or 48 sample windows.
- **Good at:** Small footprint with a bit more capacity than GMP; same ST deployment path and retraining workflow.
- **Weak at:** Same limits as GMP: 3-axis accelerometer, few classes, ST-specific tooling.
- **Research note (no link, unverified):** No dedicated forum discussion found; documentation and model cards are the only voice.
- **Links:** [Hugging Face](https://huggingface.co/STMicroelectronics/IGN-HAR-model) · [Repo](https://github.com/STMicroelectronics/stm32ai-modelzoo-services) · [Home](https://edgeai.st.com/model-explorer/models)
- **Popularity:** 174 GitHub stars · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “IGN is acronym of Ignatov, and is a convolutional neural network (CNN) based model for performing the human activity recognition (HAR) task based on the 3D accelerometer data.” [source](https://huggingface.co/STMicroelectronics/IGN-HAR-model)

### stepcount (Oxford wrist step counter)

**neural-model** · by University of Oxford (OxWearables) · memory need unknown · runs on cpu, nvidia · licence: Oxford Academic Use Licence (non-commercial research only) · released 2024 · active

- **What it does:** Command-line step counting and walking detection for wrist accelerometers, built on the self-supervised foundation model above and fine-tuned on the OxWalk dataset. Reads Axivity files directly and raw CSV from consumer watches.
- **Good at:** Free-living step and walking estimates from raw wrist data without writing your own pipeline.
- **Weak at:** Research-only licence; consumer-device data has to be converted to raw CSV first.
- **Research note (no link, unverified):** Little forum chatter; it is used mostly in epidemiology and digital-health research rather than discussed by hobbyists.
- **Links:** [Repo](https://github.com/OxWearables/stepcount)
- **Popularity:** 57 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Improved step counting based on a foundation model for wrist-worn accelerometers.” “By default, the stepcount tool employs a self-supervised Resnet18 model to detect walking periods.” [source](https://github.com/OxWearables/stepcount)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Estimates will be NaN where data is still missing after imputation.” [source](https://github.com/OxWearables/stepcount)

### tsai (timeseriesAI)

**library** · by community · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released unknown · maintained

- **What it does:** A PyTorch and fastai library of time-series deep-learning models (InceptionTime, ROCKET variants, transformers, PatchTST) for classification, regression and forecasting.
- **Good at:** Fast experiments with many architectures on sensor windows using one API.
- **Weak at:** Training-side only; you still have to export and shrink the result for a device.
- **Links:** [Repo](https://github.com/timeseriesAI/tsai)
- **Popularity:** 6,159 GitHub stars · licence on record: Apache-2.0

### Arduino TensorFlow Lite Micro motion tutorials

**library** · by Arduino · needs about 0 MB of memory (estimate) · runs on mcu · licence: no licence file detected in the tutorial repo; check before reuse · released 2020 · stale

- **What it does:** Worked examples that train a small Keras model on Nano 33 BLE Sense IMU data (for example gesture to emoji) and run it with TensorFlow Lite Micro.
- **Good at:** A friendly first end-to-end motion-classification project on a cheap board.
- **Weak at:** Not updated since 2021; toolchain steps have moved on.
- **What people say:** A Hacker News commenter on the TinyML discussion said they would love an Arduino that recognises gestures but found few people excited, reflecting how hobby gesture projects rarely cross into products.
- **Links:** [Repo](https://github.com/arduino/ArduinoTensorFlowLiteTutorials)
- **Discussion:** [1](https://news.ycombinator.com/item?id=35439326)
- **Popularity:** 269 GitHub stars

## Where to watch

- OxWearables GitHub org
- STMicroelectronics stm32ai-modelzoo-services and ST Edge AI Model Explorer
- UbiComp / IMWUT and SenSys paper tracks
- Awesome-Human-Activity-Recognition list (haoranD)
- aeon-toolkit and sktime releases
- Hugging Face paris-noah and AutonLab orgs
