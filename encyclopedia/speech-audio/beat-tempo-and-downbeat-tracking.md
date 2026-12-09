# Beat, tempo and downbeat tracking

*Family: [Speech & audio](README.md) · 10 entries · maturity: moving-fast · researched 2026-12-02*

Finds beat positions, downbeats (bar starts) and the tempo of recorded music, and in some tools also the song sections.

**Uses:** DJ software and mashup tools; Syncing video cuts or lights to music; Quantising audio to a grid; Rhythm features for playlist and library analysis

## State of play

For years madmom's RNN plus dynamic Bayesian network was the open default, and librosa and aubio covered quick-and-light needs. Beat This! (2024) from JKU Linz showed a transformer model can beat tracking without the old DBN post-processing and shipped small checkpoints; ONNX and GGUF re-uploads of it already exist on the Hub. BeatNet adds real-time and joint downbeat output, and All-In-One adds song sections on top. Packaging is the day-to-day pain: madmom does not install cleanly on modern Python, which is the reason Beat This! tells people to install it from git. Odd meters, jazz and polyrhythm remain hard, and tempo octave errors (half or double time) are still the most-reported failure.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [All-In-One Music Structure Analyzer (allin1)](#all-in-one-music-structure-analyzer-allin1) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [Beat This!](#beat-this) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [Beat This! ONNX and GGUF ports](#beat-this-onnx-and-gguf-ports) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, browser | MIT | active |
| [BeatNet](#beatnet) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | CC-BY-4.0 | maintained |
| [Essentia RhythmExtractor2013 and TempoCNN](#essentia-rhythmextractor2013-and-tempocnn) | library | 0.2 GB | ≤16 GB | cpu, browser | AGPL-3.0 code; TempoCNN models CC-BY-NC-SA | active |
| [librosa beat_track and tempo](#librosa-beat_track-and-tempo) | library | 50 MB | ≤16 GB | cpu | ISC | active |
| [madmom](#madmom) | library | 0.5 GB | ≤16 GB | cpu | Code BSD-style, pretrained models CC-BY-NC-SA (non-commercial) | maintained |
| [aubio tempo and beat](#aubio-tempo-and-beat) | library | 20 MB | ≤16 GB | cpu, phone, mcu | GPL-3.0 | stale |
| [Beat-Transformer](#beat-transformer) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [tempo-cnn](#tempo-cnn) | neural-model | 0.2 GB | ≤16 GB | cpu | AGPL-3.0 | stale |

## Entries

### All-In-One Music Structure Analyzer (allin1)

**neural-model** · by Taejun Kim and Juhan Nam (KAIST MAC lab) · n/a (plus a Demucs stage) params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2023 · maintained

- **What it does:** Runs Demucs separation then a transformer to output beats, downbeats, tempo and labelled song sections (intro, verse, chorus and so on) together.
- **Good at:** Gives structure labels and beats in one command; handy for DJ and lyric-video tools.
- **Weak at:** Needs the NATTEN dependency, which is hard to build outside Linux; can output no beats at all when pulse is weak.
- **What people say:** Installation on macOS and Windows is a frequent complaint. A user reported about three failures in roughly 550 tracks; the maintainer found the model's thresholding detected no beats on a track without a strong pulse and said he would add handling.
- **Links:** [Repo](https://github.com/mir-aidj/all-in-one) · [Paper](https://arxiv.org/abs/2307.16425)
- **Discussion:** [1](https://github.com/mir-aidj/all-in-one/issues/4) · [2](https://github.com/mir-aidj/all-in-one/issues/28)
- **Popularity:** 897 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/mir-aidj/all-in-one/pull/1)

### Beat This!

**neural-model** · by Institute of Computational Perception, JKU Linz · about 20M (final, 78 MB file) and about 2M (small, 8 MB file) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2024-07 · active

- **What it does:** Transformer beat and downbeat tracker that needs no DBN post-processing step; ships a full model and a much smaller one, with an optional DBN flag.
- **Good at:** General beat and downbeat tracking across many genres, especially electronic music according to a user; very small small-model file.
- **Weak at:** Ambiguous meters such as 6/8 where datasets disagree on what a beat is; jazz and polyrhythm; the optional DBN needs madmom.
- **What people say:** A user wrote a Giant Steps benchmark script on top and said it scores excellent on electronic music while jazz and polyrhythmic material stays hard, then ported it to ONNX for a plugin. A separate thread covers the madmom Python version trap when using the DBN.
- **Links:** [Hugging Face](https://huggingface.co/musetric/beat-this-onnx) · [Repo](https://github.com/CPJKU/beat_this) · [Paper](https://arxiv.org/abs/2407.21658)
- **Discussion:** [1](https://github.com/CPJKU/beat_this/issues/13) · [2](https://github.com/CPJKU/beat_this/issues/9)
- **Popularity:** 509 GitHub stars · 1 Hugging Face likes · 6,068 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/CPJKU/beat_this/issues/5) · [2](https://github.com/CPJKU/beat_this/issues/20) · [3](https://github.com/CPJKU/beat_this/issues/6)

### Beat This! ONNX and GGUF ports

**neural-model** · by community (musetric, cstr, jenila-ai) · about 20M or about 2M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: MIT · released 2025 · active

- **What it does:** Third-party conversions of the Beat This! checkpoints to ONNX and GGUF for use outside PyTorch, including a small-model ONNX.
- **Good at:** Embedding the tracker in plugins, apps and C++ pipelines.
- **Weak at:** Unofficial; no guarantee the pre- and post-processing matches the reference code.
- **What people say:** The Beat This! issue thread shows a developer planning exactly this ONNX port for a plugin, and several ports have a few thousand downloads.
- **Links:** [Hugging Face](https://huggingface.co/musetric/beat-this-onnx)
- **Discussion:** [1](https://github.com/CPJKU/beat_this/issues/13)
- **Popularity:** 1 Hugging Face likes · 6,068 recent downloads · licence on record: mit

### BeatNet

**neural-model** · by Mojtaba Heydari et al. · small CRNN (size not stated in the README) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-4.0 · released 2021 · maintained

- **What it does:** CRNN plus particle filtering that does joint beat, downbeat, tempo and meter tracking in real time or offline.
- **Good at:** Streaming and online use; joint meter estimate.
- **Weak at:** Dependency pins (numpy, numba, llvm) make installs hard, especially on Apple silicon.
- **What people say:** An M1 Mac thread shows several users failing to install it and sharing Docker workarounds that drop the version pins.
- **Links:** [Repo](https://github.com/mjhydri/BeatNet) · [Paper](https://arxiv.org/abs/2108.03576)
- **Discussion:** [1](https://github.com/mjhydri/BeatNet/issues/14)
- **Popularity:** 540 GitHub stars · licence on record: CC-BY-4.0
- **Discussions that name it:** [1](https://github.com/mjhydri/BeatNet/issues/19) · [2](https://github.com/mjhydri/BeatNet/issues/13) · [3](https://github.com/mjhydri/BeatNet/issues/25)

### Essentia RhythmExtractor2013 and TempoCNN

**library** · by Music Technology Group, UPF · n/a (classical) and small CNN (TempoCNN) params · needs about 0.2 GB of memory (estimate) · runs on cpu, browser · licence: AGPL-3.0 code; TempoCNN models CC-BY-NC-SA · released 2013 · active

- **What it does:** A signal-processing beat tracker with confidence, plus neural TempoCNN models for global tempo, in a C++ library with Python and WebAssembly bindings.
- **Good at:** Fast on CPU; part of a large analysis toolbox including key and loudness.
- **Weak at:** AGPL and non-commercial model licence; tempo octave errors.
- **What people say:** The AudioMuse-AI project is improving beat and key detection at analysis time, which shows these classical extractors still need tuning for library-scale use.
- **Links:** [Repo](https://github.com/MTG/essentia) · [Home](https://essentia.upf.edu/models.html)
- **Discussion:** [1](https://github.com/NeptuneHub/AudioMuse-AI/pull/1045)
- **Popularity:** 3,827 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://github.com/MTG/essentia/pull/1088) · [2](https://github.com/MTG/essentia/issues/330) · [3](https://github.com/MTG/essentia/pull/1142) · [4](https://github.com/MTG/essentia/pull/809)

### librosa beat_track and tempo

**library** · by librosa team · needs about 50 MB of memory (estimate) · runs on cpu · licence: ISC · released 2013 · active

- **What it does:** Onset-strength plus dynamic-programming beat tracking and tempo estimate inside the standard Python music-analysis library.
- **Good at:** Zero model download; trivial to call; stable API.
- **Weak at:** No downbeats; weaker than neural trackers on hard material.
- **Research note (no link, unverified):** The repo is very active (push in 2026-12) and remains the default first try before reaching for a neural tracker.
- **Links:** [Repo](https://github.com/librosa/librosa)
- **Popularity:** 9,369 GitHub stars · licence on record: ISC

### madmom

**library** · by CP-JKU, Johannes Kepler University · n/a (small RNNs) params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Code BSD-style, pretrained models CC-BY-NC-SA (non-commercial) · released 2016 · maintained

- **What it does:** Python audio and music signal-processing library whose RNN-plus-DBN beat, downbeat, tempo, onset, chord and key trackers were the long-time open standard.
- **Good at:** Proven beat, downbeat and tempo pipeline with command-line tools.
- **Weak at:** Installation on current Python and numpy is broken on PyPI; model weights are non-commercial.
- **What people say:** Beat This! documents that the PyPI release only supports old Python and numpy and tells users to install from git. Long-running install issues (Docker, Python versions) top the tracker.
- **Links:** [Repo](https://github.com/CPJKU/madmom)
- **Discussion:** [1](https://github.com/CPJKU/beat_this/issues/9) · [2](https://github.com/CPJKU/madmom/issues/390)
- **Popularity:** 1,748 GitHub stars
- **Discussions that name it:** [1](https://github.com/CPJKU/madmom/issues/426)

### aubio tempo and beat

**library** · by Paul Brossier (community) · needs about 20 MB of memory (estimate) · runs on cpu, phone, mcu · licence: GPL-3.0 · released 2003 · stale

- **What it does:** Real-time tempo and beat tracking in a small C library.
- **Good at:** Tiny and fast enough for embedded use.
- **Weak at:** Less accurate than neural trackers; segfault and build issues in older threads.
- **What people say:** A demo_tempo segmentation fault issue is among its most-commented threads, with platform building the main theme.
- **Links:** [Repo](https://github.com/aubio/aubio)
- **Discussion:** [1](https://github.com/aubio/aubio/issues/102)
- **Popularity:** 3,793 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/aubio/aubio/issues/49) · [2](https://news.ycombinator.com/item?id=8446459) · [3](https://github.com/aubio/aubio/issues/114)

### Beat-Transformer

**neural-model** · by Jingwei Zhao and Gus Xia et al. · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022 · stale

- **What it does:** Dilated self-attention model that works on separated stems (demixed input) for beat and downbeat tracking, from ISMIR 2022.
- **Good at:** A research reference for stem-aware beat tracking.
- **Weak at:** Needs a separation step first; code not updated since 2024-04.
- **Research note (no link, unverified):** It is cited as a baseline in newer beat-tracking papers.
- **Links:** [Repo](https://github.com/zhaojw1998/Beat-Transformer)
- **Popularity:** 130 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/zhaojw1998/Beat-Transformer/issues/11) · [2](https://github.com/zhaojw1998/Beat-Transformer/issues/19) · [3](https://github.com/zhaojw1998/Beat-Transformer/issues/13)

### tempo-cnn

**neural-model** · by Hendrik Schreiber · small CNN params · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 · released 2018 · stale

- **What it does:** Convolutional models that estimate the global tempo of a track.
- **Good at:** Direct BPM estimate without beat positions.
- **Weak at:** Global tempo only; AGPL; last push 2024-10.
- **Links:** [Repo](https://github.com/hendriks73/tempo-cnn)
- **Popularity:** 111 GitHub stars · licence on record: AGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “First and foremost, Tempo-CNN is a tempo estimator.” [source](https://github.com/hendriks73/tempo-cnn)
- **Discussions that name it:** [1](https://github.com/hendriks73/tempo-cnn/issues/13) · [2](https://github.com/hendriks73/tempo-cnn/issues/19) · [3](https://github.com/hendriks73/tempo-cnn/pull/18)

## Where to watch

- CPJKU (JKU Linz)
- ISMIR and TISMIR
- MTG-UPF
- Mixxx and DJ-software communities
