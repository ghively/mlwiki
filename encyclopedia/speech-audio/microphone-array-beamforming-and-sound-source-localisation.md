# Microphone-array beamforming and sound source localisation

*Family: [Speech & audio](README.md) · 8 entries · maturity: mature · researched 2026-12-02*

Uses several microphones to steer toward a talker (beamforming), suppress noise and reverberation, and estimate which direction sounds come from.

**Uses:** Smart speakers and far-field voice assistants; Robots that turn toward a speaker (ODAS); Meeting-room capture; Sound event localisation for monitoring and robotics

## State of play

Classical signal processing still wins here: delay-and-sum, MVDR and GSC beamformers, WPE dereverberation and GCC-PHAT, SRP-PHAT and MUSIC direction estimators are implemented in free libraries such as pyroomacoustics, SpeechBrain, torchaudio and the embedded ODAS. On microcontrollers, Espressif's ESP-SR audio front end has added GSC beamforming and direction-of-arrival in 2026. Neural sound event localisation and detection (SELD) comes from the annual DCASE challenge baselines, which are research code. The practical pain points are hardware: ODAS on a Raspberry Pi with a ReSpeaker array can saturate the CPU, and array geometry and calibration matter more than the algorithm. There are few ready, pretrained neural SELD networks with friendly licences.

## What's still missing

No open, licence-clean pretrained SELD network that is a one-line install; neural beamformers (mask estimators) are mostly research checkpoints.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ESP-SR audio front end (AFE)](#esp-sr-audio-front-end-afe) | library | ? | ? | mcu | mixed; libraries distributed in binary form (see repo) | active |
| [GCC-PHAT, SRP-PHAT and MUSIC direction finding](#gcc-phat-srp-phat-and-music-direction-finding) | classical-method | 10 MB | ≤16 GB | cpu, mcu, phone | n/a (methods; implementations vary) | active |
| [nara_wpe (Weighted Prediction Error)](#nara_wpe-weighted-prediction-error) | library | 0.1 GB | ≤16 GB | cpu | MIT | maintained |
| [ODAS (Open embeddeD Audition System)](#odas-open-embedded-audition-system) | library | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [pyroomacoustics](#pyroomacoustics) | library | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [SELDnet and DCASE SELD baselines](#seldnet-and-dcase-seld-baselines) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | licence not stated or non-standard in the repos | maintained |
| [SpeechBrain multi-mic processing](#speechbrain-multi-mic-processing) | library | 0.1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [torchaudio MVDR beamformer](#torchaudio-mvdr-beamformer) | library | 0.1 GB | ≤16 GB | cpu, nvidia | BSD-2-Clause | maintained |

## Entries

### ESP-SR audio front end (AFE)

**library** · by Espressif · memory need unknown · runs on mcu · licence: mixed; libraries distributed in binary form (see repo) · released 2019-07 · active

- **What it does:** On-device speech front end for ESP32 chips including echo cancellation, noise suppression, wake word, and, since August 2026, GSC beamforming and direction-of-arrival.
- **Good at:** Runs on a microcontroller; end-to-end wake-word plus front end.
- **Weak at:** ESP32-specific and partly closed binaries.
- **Research note (no link, unverified):** The README's 2026 notes highlight new beamforming and DOA, so this is where embedded mic-array work is moving.
- **Links:** [Repo](https://github.com/espressif/esp-sr)
- **Popularity:** 1,599 GitHub stars
- **Discussions that name it:** [1](https://github.com/espressif/esp-sr/issues/88) · [2](https://github.com/espressif/esp-sr/issues/206)

### GCC-PHAT, SRP-PHAT and MUSIC direction finding

**classical-method** · by classical signal processing · needs about 10 MB of memory (estimate) · runs on cpu, mcu, phone · licence: n/a (methods; implementations vary) · released 1976 · active

- **What it does:** Time-delay and subspace methods that estimate the direction of arrival of a sound from microphone pair or array delays.
- **Good at:** Cheap, interpretable, work on tiny hardware; implemented in pyroomacoustics, SpeechBrain and ODAS.
- **Weak at:** Degrade with reverberation and several overlapping talkers; need calibrated array geometry.
- **What people say:** ODAS threads show most trouble comes from hardware setup and CPU load, not the algorithm.
- **Links:** [Repo](https://github.com/LCAV/pyroomacoustics)
- **Discussion:** [1](https://github.com/introlab/odas/issues/104)
- **Popularity:** 2,019 GitHub stars · licence on record: MIT

### nara_wpe (Weighted Prediction Error)

**library** · by Paderborn University (fgnt) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2017-10 · maintained

- **What it does:** NumPy and TensorFlow implementations of WPE dereverberation, the usual first step before multi-channel beamforming.
- **Good at:** Reliable reverberation removal that helps ASR and beamformer accuracy.
- **Weak at:** Batch and latency oriented; last updated 2025.
- **Research note (no link, unverified):** Standard in CHiME-style pipelines.
- **Links:** [Repo](https://github.com/fgnt/nara_wpe)
- **Popularity:** 578 GitHub stars · licence on record: MIT
- **When to use it, from the project's page** (picked by a model, not rewritten): “This work addresses signal dereverberation techniques based on WPE for speech recognition and other far-field applications.” [source](https://github.com/fgnt/nara_wpe)
- **Discussions that name it:** [1](https://github.com/fgnt/nara_wpe/issues/42) · [2](https://github.com/fgnt/nara_wpe/issues/66) · [3](https://github.com/fgnt/nara_wpe/issues/33) · [4](https://github.com/fgnt/nara_wpe/issues/62) · [5](https://github.com/fgnt/nara_wpe/issues/40)

### ODAS (Open embeddeD Audition System)

**library** · by IntRoLab, Universite de Sherbrooke · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2017-07 · active

- **What it does:** Portable C library for sound source localisation, tracking, separation and post-filtering, tuned for low-cost embedded boards and arrays like the ReSpeaker.
- **Good at:** Lightweight real-time localisation and tracking; published method with a paper.
- **Weak at:** Config-file driven and hard to adapt; the web visualiser is CPU heavy.
- **What people say:** A user with a ReSpeaker v2 on a Raspberry Pi 3 reports 95 to 100 percent CPU, and a regular says running odas_web on the same Pi does not work well; others ask how to get the separated speech out and how beamforming works.
- **Links:** [Repo](https://github.com/introlab/odas) · [Paper](https://arxiv.org/pdf/1812.00115)
- **Discussion:** [1](https://github.com/introlab/odas/issues/104) · [2](https://github.com/introlab/odas/issues/55) · [3](https://github.com/introlab/odas/issues/13)
- **Popularity:** 1,104 GitHub stars · licence on record: MIT

### pyroomacoustics

**library** · by EPFL LCAV · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2015-12 · active

- **What it does:** Python toolkit with reference implementations of beamforming (delay-and-sum, MVDR), direction-of-arrival algorithms (MUSIC, SRP-PHAT and others), source separation and a room simulator for testing arrays.
- **Good at:** Best single place to prototype and evaluate array algorithms with simulated rooms.
- **Weak at:** Offline and NumPy-speed, so real-time embedded use needs porting.
- **Research note (no link, unverified):** Active through 2026 with about 2,000 stars.
- **Links:** [Repo](https://github.com/LCAV/pyroomacoustics)
- **Popularity:** 2,019 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Reference implementations of popular algorithms for STFT, beamforming, direction finding, adaptive filtering, source separation, and single channel denoising.” [source](https://github.com/LCAV/pyroomacoustics)

### SELDnet and DCASE SELD baselines

**neural-model** · by Tampere University / DCASE organisers · small CRNN params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: licence not stated or non-standard in the repos · released 2018-04 · maintained

- **What it does:** Convolutional recurrent networks that detect sound event classes and estimate their direction of arrival from multi-channel audio; baselines updated yearly for the DCASE challenge.
- **Good at:** Standard starting point for neural SELD research; datasets and training code included.
- **Weak at:** Research code, no pretrained ready-to-use releases with friendly licences; no stated licence in some repos.
- **What people say:** Users report trouble running the code: a Windows path error when loading the data, a random index error during training on Colab, and training that only used the CPU. Others ask for a pretrained checkpoint because their GPU is limited, and ask how to train on a custom dataset.
- **Links:** [Repo](https://github.com/sharathadavanne/seld-net)
- **Discussion:** [1](https://github.com/sharathadavanne/seld-net/issues/5) · [2](https://github.com/sharathadavanne/seld-net/issues/1) · [3](https://github.com/sharathadavanne/seld-net/issues/13) · [4](https://github.com/sharathadavanne/seld-net/issues/32) · [5](https://github.com/sharathadavanne/seld-net/issues/10) · [6](https://github.com/sharathadavanne/seld-net/issues/6)
- **Popularity:** 414 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “The proposed method takes a sequence of consecutive spectrogram frames as input and predicts all the sound event classes active for each of the input frame along with their respective spatial location, producing the temporal activity and DOA trajectory for each sound event class.” [source](https://github.com/sharathadavanne/seld-net)

### SpeechBrain multi-mic processing

**library** · by SpeechBrain · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2020-04 · active

- **What it does:** Differentiable GCC-PHAT, delay-and-sum, MVDR, SRP-PHAT and MUSIC building blocks that can feed neural ASR and enhancement.
- **Good at:** Lets you train neural models end to end with classical beamformers in the loop.
- **Weak at:** Research toolkit; no ready-made real-time pipeline.
- **Research note (no link, unverified):** Actively developed (pushed November 2026).
- **Links:** [Repo](https://github.com/speechbrain/speechbrain)
- **Popularity:** 11,964 GitHub stars · licence on record: Apache-2.0

### torchaudio MVDR beamformer

**library** · by PyTorch · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-2-Clause · released 2021 · maintained

- **What it does:** GPU-friendly power-spectral-density estimation and MVDR beamforming transforms for use after a mask-estimating network.
- **Good at:** One-line MVDR in a PyTorch pipeline.
- **Weak at:** Needs masks from a separate model; not a localiser.
- **Research note (no link, unverified):** Used mostly as part of neural-mask beamformer recipes.
- **Links:** [Repo](https://github.com/pytorch/audio)
- **Popularity:** 2,974 GitHub stars · licence on record: BSD-2-Clause
- **Discussions that name it:** [1](https://github.com/pytorch/audio/pull/2181)

## Where to watch

- LCAV/pyroomacoustics
- introlab/odas
- DCASE challenge (SELD task)
- espressif/esp-sr
- r/DSP and r/embedded
