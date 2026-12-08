# Audio-to-MIDI transcription

*Family: [Speech & audio](README.md) · 15 entries · maturity: moving-fast · researched 2026-12-02*

Converts a recording into note events (MIDI), ranging from single melodies to multi-instrument polyphonic music with drums.

**Uses:** Turning a hummed or played riff into MIDI for a DAW; Transcribing piano recordings for sheet music or study; Learning songs by getting notes for each instrument; Building datasets for symbolic music models; Pitch tracking for singing and tuning tools

## State of play

Spotify's Basic Pitch (about 17K parameters, Apache-2.0, instrument-agnostic with pitch bends) remains the practical lightweight default. 2026 changed the multi-instrument picture: Kyutai and Mirelo released MuScriptor (small 103M, medium, large 1.37B parameters, CC-BY-NC-4.0) and then a solo developer's Dettato (20M parameters in a four-model chain, Apache-2.0, trained without copyrighted recordings) claimed to beat it in a Show HN with 300+ points. Older multi-instrument options are Magenta's MT3 and YourMT3+ (GPL-3.0). Piano has dedicated, higher-quality systems: ByteDance piano transcription, Transkun, and EleutherAI's Aria-AMT. Monophonic pitch tracking is handled by classical algorithms (pYIN, aubio, YIN) and the CREPE neural network. Closed commercial services (Klangio, Songscription) are mentioned by users as the polished alternatives. Open problems: assigning notes to the correct instrument, quantized sheet music rather than performance MIDI, velocity and expressive detail, and clear training-data rights.

## What's still missing

No open model transcribes multi-instrument music into correctly quantized, instrument-assigned notation that a musician can play from; the best performance-MIDI models are either non-commercial or cannot reliably assign notes to instruments.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [A2M and Pianoscribe](#a2m-and-pianoscribe) | tool-app | 1 GB | ≤16 GB | cpu | GPL-3.0 | maintained |
| [ADTOF (automatic drum transcription)](#adtof-automatic-drum-transcription) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | CC-BY-NC-SA-4.0 | maintained |
| [Aria-AMT](#aria-amt) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [Basic Pitch](#basic-pitch) | neural-model | 50 MB | ≤16 GB | cpu, browser, phone, nvidia | Apache-2.0 | maintained |
| [Dettato](#dettato) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 (commercial use allowed) | active |
| [MT3 (Music Transformer 3)](#mt3-music-transformer-3) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [MuScriptor (small / medium / large)](#muscriptor-small--medium--large) | neural-model | 3 GB | ≤16 GB | nvidia, cpu, apple | CC-BY-NC-4.0 (non-commercial); gated, auto-approved | active |
| [NeuralNote (v2 with MuScriptor)](#neuralnote-v2-with-muscriptor) | tool-app | 3 GB | ≤16 GB | cpu, nvidia, apple | Plugin Apache-2.0; MuScriptor weights CC-BY-NC-4.0 | active |
| [Omnizart](#omnizart) | library | 1 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [pYIN, YIN and aubio (classical pitch and onset)](#pyin-yin-and-aubio-classical-pitch-and-onset) | classical-method | 50 MB | ≤16 GB | cpu, phone, mcu | ISC (librosa); GPL-3.0 (aubio); AGPL-3.0 (Essentia) | maintained |
| [Transkun](#transkun) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [ByteDance piano transcription (high-resolution)](#bytedance-piano-transcription-high-resolution) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0; inference package MIT | stale |
| [CREPE (monophonic pitch tracker)](#crepe-monophonic-pitch-tracker) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [Onsets and Frames (Magenta piano and drum transcription)](#onsets-and-frames-magenta-piano-and-drum-transcription) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | unknown (not shown in README) | superseded |
| [YourMT3+](#yourmt3) | neural-model | 3 GB | ≤16 GB | nvidia, cpu | GPL-3.0 | stale |

## Entries

### A2M and Pianoscribe

**tool-app** · by independent developer · needs about 1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released unknown · maintained

- **What it does:** Local Windows apps that turn solo piano recordings into MIDI with timing, dynamics and optional pedals, without uploading audio.
- **Good at:** Clean solo piano.
- **Weak at:** Poor on mixed ensembles; Windows oriented.
- **Research note (no link, unverified):** SourceForge listing says best results come from clean solo piano.
- **Links:** [Home](https://sourceforge.net/projects/a2m/)

### ADTOF (automatic drum transcription)

**neural-model** · by M. Zehren et al. · n/a (small CNN) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-NC-SA-4.0 · released 2021 · maintained

- **What it does:** CNN drum transcriber trained on rhythm-game charts, outputting five drum classes; includes a notebook and a PyTorch port exists.
- **Good at:** Drum onsets in full mixes.
- **Weak at:** Only five drum classes; non-commercial licence.
- **What people say:** One user thanked the authors for the dataset but could not install an automix module that the alignment converter script imports.
- **Links:** [Repo](https://github.com/MZehren/ADTOF)
- **Discussion:** [1](https://github.com/MZehren/ADTOF/issues/15)
- **Popularity:** 112 GitHub stars
- **Discussions that name it:** [1](https://github.com/MZehren/ADTOF/issues/18) · [2](https://github.com/MZehren/ADTOF/issues/17)

### Aria-AMT

**neural-model** · by EleutherAI · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2024 · maintained

- **What it does:** Sequence-to-sequence piano transcription tuned for robustness to real recordings; created for building the Aria piano MIDI dataset.
- **Good at:** Handles noisy, real-world piano audio; efficient implementation.
- **Weak at:** Piano only; small user base.
- **What people say:** A user reported numerous errors when installing from a fresh clone with pip install -e and running it on a new instance.
- **Links:** [Repo](https://github.com/EleutherAI/aria-amt)
- **Discussion:** [1](https://github.com/EleutherAI/aria-amt/issues/62)
- **Popularity:** 79 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Efficient and robust implementation of seq-to-seq automatic piano transcription.” [source](https://github.com/EleutherAI/aria-amt)
- **Discussions that name it:** [1](https://github.com/EleutherAI/aria-amt/issues/42) · [2](https://github.com/EleutherAI/aria-amt/issues/40)

### Basic Pitch

**neural-model** · by Spotify Audio Intelligence Lab · ~17K params · needs about 50 MB of memory (estimate) · runs on cpu, browser, phone, nvidia · licence: Apache-2.0 · released 2022-06 · maintained

- **What it does:** Lightweight polyphonic note transcriber that works on any instrument or voice and detects pitch bends. Python, command line and web versions; LiteRT, ONNX and GGUF ports exist.
- **Good at:** Tiny and fast, no GPU; handles voice, guitar and piano reasonably; easy install and a free web demo.
- **Weak at:** Accuracy is below newer heavy models on dense polyphony; no instrument separation; occasional TensorFlow install issues (Apple Silicon crash reports).
- **What people say:** The 2022 launch drew a mix of musician enthusiasm and questions about whether it beats Ableton's converter on fast chords; HN commenters worried about ownership of outputs. Still the first thing people recommend for quick audio-to-MIDI.
- **Links:** [Repo](https://github.com/spotify/basic-pitch) · [Home](https://basicpitch.spotify.com/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=31595188) · [2](https://news.ycombinator.com/item?id=35955934) · [3](https://github.com/spotify/basic-pitch/issues/52)
- **Popularity:** 6,163 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Basic Pitch is a Python library for Automatic Music Transcription (AMT), using lightweight neural network developed by Spotify's Audio Intelligence Lab.” [source](https://github.com/spotify/basic-pitch)

### Dettato

**neural-model** · by KobiMusic (solo developer) · 20M total (15.3M transcriber, 4.9M evidence repairer, 2.9M grouper, 5.0M drums) params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 (commercial use allowed) · released 2026-10 · active

- **What it does:** Four small models in a chain that output a multi-track performance MIDI file with beat alignment and a drum track, trained on synthetic audio, CC solo instrument recordings and soundfont-derived timbres only.
- **Good at:** Tiny, permissive, trained on clean-rights data; the author claims it beats much larger multi-instrument models on public sets.
- **Weak at:** The grouper step assigns notes to the wrong instrument track at times (the author gives a jazz saxophone-in-piano example); outputs performance MIDI, not quantized sheet music; the four-model chain has not been scored end to end.
- **What people say:** The Show HN hit over 300 points. Commenters asked about overlapping instruments, offsets and velocity and praised training on open or public domain recordings; one said a 20M model beating a 1.3B one was crazy.
- **Links:** [Hugging Face](https://huggingface.co/kobimusic/dettato) · [Repo](https://github.com/kobimusic/dettato) · [Home](https://kobi.music/research/dettato)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50526023)
- **Popularity:** 395 GitHub stars · 26 Hugging Face likes · 23,499 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/kobimusic/dettato/issues/6) · [2](https://news.ycombinator.com/item?id=50741088)

### MT3 (Music Transformer 3)

**neural-model** · by Google Magenta · T5-small-scale (tens of millions) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2021 · maintained

- **What it does:** Sequence-to-sequence transformer that turns spectrograms into multi-instrument MIDI tokens.
- **Good at:** First widely usable multi-instrument transcriber; open training pipeline.
- **Weak at:** JAX/T5X stack is awkward to install; accuracy is behind 2026 models.
- **What people say:** Dettato's Show HN commenter said they had been out of the loop since MT3 and found the new model much better and smaller.
- **Links:** [Repo](https://github.com/magenta/mt3)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50526023)
- **Popularity:** 1,782 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “MT3 is a multi-instrument automatic music transcription model that uses the T5X framework.” [source](https://github.com/magenta/mt3)
- **Discussions that name it:** [1](https://github.com/magenta/mt3/issues/134) · [2](https://github.com/magenta/mt3/issues/117) · [3](https://github.com/magenta/mt3/issues/1)

### MuScriptor (small / medium / large)

**neural-model** · by Kyutai with Mirelo · 103M / ~0.6B / 1.37B params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: CC-BY-NC-4.0 (non-commercial); gated, auto-approved · released 2026-06 · active

- **What it does:** Multi-instrument transcription: give it any recording and it writes MIDI for every instrument without being told which are present. Three sizes plus a GGUF build.
- **Good at:** Handles pop, jazz, classical and metal in one model; users say transcriptions of guitar riffs were close to perfect where chord apps struggle.
- **Weak at:** Non-commercial licence; large model is 1.4B parameters; a public demo wrapper limits clips to 10 s.
- **What people say:** A Show HN of a public instance drew about 58 points; one commenter said it 'works way better than I expected' on a guitar triad riff. A later Dettato thread says a 20M model beats the 1.3B version.
- **Links:** [Hugging Face](https://huggingface.co/MuScriptor/muscriptor-large) · [Home](https://kyutai.org/blog/2026-07-10-muscriptor/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49389846) · [2](https://news.ycombinator.com/item?id=50526023)
- **Popularity:** 711 Hugging Face likes · 7,862 recent downloads · licence on record: cc-by-nc-4.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50575463) · [2](https://news.ycombinator.com/item?id=50581445) · [3](https://news.ycombinator.com/item?id=50575048) · [4](https://news.ycombinator.com/item?id=50582652)

### NeuralNote (v2 with MuScriptor)

**tool-app** · by Damien Ronssin (community) · 103M-1.4B (MuScriptor) params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Plugin Apache-2.0; MuScriptor weights CC-BY-NC-4.0 · released 2023 · active

- **What it does:** DAW plugin (VST3, AU, standalone) that transcribes audio to MIDI locally; v2 swaps in MuScriptor for full mixes grouped by instrument.
- **Good at:** Drop-in use inside a DAW; downloads of about 210 MB, 620 MB or 2.7 GB by model size.
- **Weak at:** Large model is about half real time even on GPU and not advised on CPU; model weights are non-commercial.
- **Research note (no link, unverified):** v2 replaced Spotify Basic Pitch with MuScriptor; Linux binaries were listed as pending.
- **Links:** [Repo](https://github.com/DamRsn/NeuralNote)
- **Popularity:** 3,584 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/DamRsn/NeuralNote/issues/201) · [2](https://github.com/DamRsn/NeuralNote/issues/205) · [3](https://github.com/DamRsn/NeuralNote/issues/218)

### Omnizart

**library** · by Music and Culture Technology Lab (Taiwan) · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2020 · maintained

- **What it does:** Toolkit offering transcription of music, drums, chords, beats, vocals and note-level pitch with a unified CLI.
- **Good at:** Many music-analysis tasks in one package.
- **Weak at:** Dependency-heavy; accuracy trails newer models.
- **Research note (no link, unverified):** Last pushed May 2026; broad but shallow coverage compared with dedicated models.
- **Links:** [Repo](https://github.com/Music-and-Culture-Technology-Lab/omnizart)
- **Popularity:** 2,005 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Omnizart is a Python library that aims for democratizing automatic music transcription.” [source](https://github.com/Music-and-Culture-Technology-Lab/omnizart)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41240017) · [2](https://news.ycombinator.com/item?id=29619841) · [3](https://github.com/Music-and-Culture-Technology-Lab/omnizart/issues/38)

### pYIN, YIN and aubio (classical pitch and onset)

**classical-method** · by librosa; aubio; Essentia · needs about 50 MB of memory (estimate) · runs on cpu, phone, mcu · licence: ISC (librosa); GPL-3.0 (aubio); AGPL-3.0 (Essentia) · released 2002 · maintained

- **What it does:** Signal-processing algorithms for monophonic pitch (YIN, pYIN) and onset detection with no neural network.
- **Good at:** Zero model size, real time on microcontrollers; the baseline for tuners and simple melody capture.
- **Weak at:** Fail on polyphony and noisy mixes; copyleft licences for aubio and Essentia.
- **Research note (no link, unverified):** The conventional baseline when only one note sounds at a time.
- **Links:** [Repo](https://github.com/librosa/librosa) · [Home](https://github.com/aubio/aubio)
- **Popularity:** 9,369 GitHub stars · licence on record: ISC
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50741088) · [2](https://github.com/librosa/librosa/pull/1063)

### Transkun

**neural-model** · by Yujia Yan · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2023 · maintained

- **What it does:** Piano-only transcription system with a neural semi-CRF approach, shipped as a pip-installable package.
- **Good at:** High-quality solo piano MIDI including pedal.
- **Weak at:** Piano only; no new weights since 2024.
- **What people say:** On an M1 Mac, users hit an NNPACK 'Unsupported hardware' warning and a missing ffmpeg warning when running the script.
- **Links:** [Repo](https://github.com/Yujia-Yan/Transkun)
- **Discussion:** [1](https://github.com/Yujia-Yan/Transkun/issues/7)
- **Popularity:** 541 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/Yujia-Yan/Transkun/issues/20) · [2](https://github.com/Yujia-Yan/Transkun/issues/13) · [3](https://github.com/Yujia-Yan/Transkun/issues/23) · [4](https://github.com/Yujia-Yan/Transkun/issues/26)

### ByteDance piano transcription (high-resolution)

**neural-model** · by Qiuqiang Kong / ByteDance · ~20M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0; inference package MIT · released 2020 · stale

- **What it does:** CRNN piano transcriber with onset, offset, velocity and pedal prediction; the original repo is archived, a maintained inference package continues.
- **Good at:** Widely used for dataset annotation; works on CPU.
- **Weak at:** Dated; piano only.
- **Research note (no link, unverified):** A long-standing baseline for piano transcription and dataset annotation.
- **Links:** [Repo](https://github.com/qiuqiangkong/piano_transcription_inference)
- **Popularity:** 507 GitHub stars · licence on record: MIT

### CREPE (monophonic pitch tracker)

**neural-model** · by NYU MARL · ~22M (full) down to ~0.5M (tiny) params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2018 · stale

- **What it does:** Convolutional network that estimates fundamental frequency from raw audio for monophonic sources like voice, flute and lead lines.
- **Good at:** Robust pitch curves on single voices; multiple model sizes.
- **Weak at:** Monophonic only; the repo has not been updated since 2024.
- **What people say:** A 2026 HN karaoke-game project combined Demucs, RMVPE (a neural vocal pitch tracker) and forced alignment, showing the usual toolchain around pitch trackers.
- **Links:** [Repo](https://github.com/marl/crepe)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48584840)
- **Popularity:** 1,428 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “CREPE is a monophonic pitch tracker based on a deep convolutional neural network operating directly on the time-domain waveform input.” [source](https://github.com/marl/crepe)

### Onsets and Frames (Magenta piano and drum transcription)

**neural-model** · by Google Magenta · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: unknown (not shown in README) · released 2018 · superseded

- **What it does:** Original piano and drum (E-GMD) transcription models with velocity estimation.
- **Good at:** Historic reference; velocity-aware piano notes.
- **Weak at:** Repo archived Jan 2026 and points users to MT3.
- **Research note (no link, unverified):** Treated as legacy; MT3 and Transkun are used now.
- **Links:** [Repo](https://github.com/magenta/magenta/tree/main/magenta/models/onsets_frames_transcription)
- **Popularity:** 19,775 GitHub stars · licence on record: Apache-2.0

### YourMT3+

**neural-model** · by Sungkyun Chang et al. (mimbres) · n/a (T5-style with mixture-of-experts variants) params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: GPL-3.0 · released 2024-07 · stale

- **What it does:** Multi-task multi-track transcription model with instrument-aware tokens; ONNX and vocal-enhanced community variants exist.
- **Good at:** Strong open multi-instrument baseline before MuScriptor; includes a pretrained demo space.
- **Weak at:** GPL-3.0; repo idle since November 2024.
- **Research note (no link, unverified):** Used as the comparison baseline in the MuScriptor and Dettato write-ups.
- **Links:** [Repo](https://github.com/mimbres/YourMT3)
- **Popularity:** 260 GitHub stars · licence on record: GPL-3.0

## Where to watch

- kyutai-labs and MuScriptor on the Hub
- kobimusic (Dettato) repos
- spotify/basic-pitch
- EleutherAI and Magenta repos
- ISMIR proceedings
- HN 'audio to midi' threads
