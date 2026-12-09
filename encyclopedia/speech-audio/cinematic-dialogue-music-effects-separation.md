# Cinematic dialogue / music / effects separation

*Family: [Speech & audio](README.md) · 6 entries · maturity: early · researched 2026-12-02*

Splits a film or video soundtrack into three stems: speech, music and sound effects.

**Uses:** Dubbing and localisation (keep music and effects, replace dialogue); Cleaning dialogue for editing; Remixing archive film audio; Training-data preparation for speech models

## State of play

The Divide and Remaster (DnR) dataset and the Cocktail Fork problem defined the task. BandIt (a band-split RNN, 2023-24) is the open reference and ships with checkpoints on Zenodo. Newer open models include TIGER-DnR and its Dynamic Band Splitting (DBS) variants from Tsinghua, with a LiteRT build for phones. General music stem separators and the ZFTurbo training toolkit can also be trained on DnR but few ready-made community checkpoints exist. Real film mixes with heavy reverb, mono 44.1 kHz limits and overlapping music and speech remain the hard cases.

## What's still missing

Few polished, packaged apps exist; most options are research repos. Film audio with reverb and overlapping music and speech is still unsolved. Open models for stereo or 5.1 input are not available.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [BandIt and BandIt Plus](#bandit-and-bandit-plus) | neural-model | 2 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 | maintained |
| [Bandit v2 (Remastering Divide and Remaster)](#bandit-v2-remastering-divide-and-remaster) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [DBS-TIGER and DBS-BSRNN (Dynamic Band Splitting, DnR v2)](#dbs-tiger-and-dbs-bsrnn-dynamic-band-splitting-dnr-v2) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [Music-Source-Separation-Training (ZFTurbo)](#music-source-separation-training-zfturbo) | library | 4 GB | ≤16 GB | nvidia, cpu | MIT | active |
| [TIGER-DnR](#tiger-dnr) | neural-model | 1 GB | ≤16 GB | nvidia, cpu, phone | Apache-2.0 | active |
| [DnR dataset utilities](#dnr-dataset-utilities) | library | 0.1 GB | ≤16 GB | cpu | MIT | stale |

## Entries

### BandIt and BandIt Plus

**neural-model** · by Karn Watcharasupat et al. · tens of millions (varies by variant) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 · released 2023 · maintained

- **What it does:** Band-split RNN family for cinematic audio source separation into dialogue, music and effects, with checkpoints on Zenodo.
- **Good at:** The reference open dialogue/music/effects separator; handles speech out of film mixes.
- **Weak at:** Slow on big datasets; high GPU memory unless the inference batch size is lowered; set-up needs a renamed hparams file.
- **What people say:** An issue reported out-of-memory on a 25 MB file and the maintainer advised lowering batch size or resampling to 44.1 kHz first; another user processing 100 hours of short clips found it slow and was told to resample with ffmpeg and avoid many tiny files.
- **Links:** [Repo](https://github.com/kwatcharasupat/bandit)
- **Discussion:** [1](https://github.com/kwatcharasupat/bandit/issues/5) · [2](https://github.com/kwatcharasupat/bandit/issues/10)
- **Popularity:** 187 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/kwatcharasupat/bandit/issues/8)

### Bandit v2 (Remastering Divide and Remaster)

**neural-model** · by Karn Watcharasupat et al. · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2024 · maintained

- **What it does:** Reimplementation of Bandit trained on the remastered DnR dataset, targeting the same dialogue, music and effects split.
- **Good at:** Updated recipe and data.
- **Weak at:** Small community; same memory profile as Bandit.
- **What people say:** A user reports that external use is blocked by Netflix-internal dependencies, and that long audio files hit CUDA out-of-memory errors on consumer GPUs. They also describe config path problems, with workarounds offered until the refactor is finished.
- **Links:** [Repo](https://github.com/kwatcharasupat/bandit-v2)
- **Discussion:** [1](https://github.com/kwatcharasupat/bandit-v2/issues/3)
- **Popularity:** 92 GitHub stars · licence on record: Apache-2.0

### DBS-TIGER and DBS-BSRNN (Dynamic Band Splitting, DnR v2)

**neural-model** · by Tsinghua University (Kai Li et al.) · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2026 · active

- **What it does:** TIGER and BSRNN separators whose frequency band boundaries are predicted per mixture, separating a 44.1 kHz mono soundtrack into music, effects and speech.
- **Good at:** Newer variant tuned for the cinematic task; demo Space available.
- **Weak at:** Very new; mono input only.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/JusperLee/DBS-TIGER-DnR)
- **Popularity:** 3 Hugging Face likes · 9,389 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “DBS-TIGER separates a 44.1 kHz mono soundtrack into music, sound effects and speech.” [source](https://huggingface.co/JusperLee/DBS-TIGER-DnR)

### Music-Source-Separation-Training (ZFTurbo)

**library** · by ZFTurbo (community) · varies by model params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2023 · active

- **What it does:** General separation training and inference toolkit that supports Bandit and Bandit v2 as selectable architectures, so DnR-style models can be trained or run from one codebase.
- **Good at:** One toolkit for many separator architectures.
- **Weak at:** Not a ready-to-use film separator by itself.
- **What people say:** Users report that multi-GPU training froze while a single GPU ran fine on an RTX 6000 Ada, that errors occur in the ensemble script's fft mode, and that AMD and integrated-graphics users want ROCm or OpenCL support.
- **Links:** [Repo](https://github.com/ZFTurbo/Music-Source-Separation-Training)
- **Discussion:** [1](https://github.com/ZFTurbo/Music-Source-Separation-Training/issues/42) · [2](https://github.com/ZFTurbo/Music-Source-Separation-Training/issues/32) · [3](https://github.com/ZFTurbo/Music-Source-Separation-Training/issues/107)
- **Popularity:** 1,664 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/ZFTurbo/Music-Source-Separation-Training/issues/63) · [2](https://github.com/ZFTurbo/Music-Source-Separation-Training/issues/16)

### TIGER-DnR

**neural-model** · by Tsinghua University (Kai Li et al.) · small (TIGER is described as lightweight; DnR size not stated) params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu, phone · licence: Apache-2.0 · released 2025 · active

- **What it does:** A lightweight TIGER separator trained on DnR for speech, music and effects separation, with a LiteRT conversion for on-device use.
- **Good at:** Small enough for CPU and phone; around 70,000 monthly downloads on the Hub.
- **Weak at:** Hub card is partly copied from a different project, so documentation is thin.
- **What people say:** Users have hit install and runtime errors, including torchaudio save failures in Colab and a ctranslate2 version conflict on Python 3.13. Others could not find the pretrained weights, and asked for the training code for the dialogue, effects and music split.
- **Links:** [Hugging Face](https://huggingface.co/JusperLee/TIGER-DnR) · [Repo](https://github.com/JusperLee/TIGER) · [Home](https://huggingface.co/litert-community/TIGER-DnR-LiteRT)
- **Discussion:** [1](https://github.com/JusperLee/TIGER/issues/5) · [2](https://github.com/JusperLee/TIGER/issues/13) · [3](https://github.com/JusperLee/TIGER/issues/12) · [4](https://github.com/JusperLee/TIGER/issues/33)
- **Popularity:** 454 GitHub stars · 28 Hugging Face likes · 64,375 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “We employ a multi-scale selective attention (MSA) module to extract contextual features, while introducing a full-frequency-frame attention (F^3A) module to capture both temporal and frequency contextual information.” [source](https://huggingface.co/JusperLee/TIGER-DnR)
- **Discussions that name it:** [1](https://github.com/JusperLee/TIGER/issues/16) · [2](https://github.com/JusperLee/TIGER/issues/30)

### DnR dataset utilities

**library** · by Darius Petermann et al. · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2021 · stale

- **What it does:** Tools for the Divide and Remaster dataset that defined the dialogue/music/effects separation task.
- **Good at:** Rebuilding and inspecting the standard training data.
- **Weak at:** Data tooling, not a separator; last push 2023.
- **Links:** [Repo](https://github.com/darius522/dnr-utils)
- **Popularity:** 74 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/darius522/dnr-utils/issues/1) · [2](https://github.com/darius522/dnr-utils/issues/3) · [3](https://github.com/darius522/dnr-utils/issues/2)

## Where to watch

- kwatcharasupat (BandIt)
- JusperLee on Hugging Face
- ZFTurbo MSST
- DnR / cinematic separation challenge entries
