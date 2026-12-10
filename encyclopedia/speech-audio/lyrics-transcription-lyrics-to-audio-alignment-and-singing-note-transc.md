# Lyrics transcription, lyrics-to-audio alignment and singing note transcription

*Family: [Speech & audio](README.md) · 9 entries · maturity: early · researched 2026-12-02*

Turns sung audio into text (lyrics), times the words of known lyrics against the audio, or converts a sung line into notes.

**Uses:** Karaoke and lyric-video generation; Building singing-voice synthesis datasets; Searching a library by lyrics; Turning a sung idea into MIDI

## State of play

General speech models struggle with singing, so most open pipelines first isolate the vocal with a separator such as Demucs or a Roformer, then run Whisper or a CTC aligner. HeartTranscriptor (2026) is a Whisper-based model tuned for lyrics, released alongside the HeartMuLa song generator. For alignment, SOFA and MFA-style tools come from the singing-synthesis (DiffSinger) community, and wav2vec2 or MMS CTC fine-tunes now appear for karaoke timing in several languages. Note transcription for singing has research models (ROSVOT) and Basic Pitch-style general tools, but few polished, packaged open options. Language coverage, backing vocals and rap remain weak.

## What's still missing

No widely packaged open model gives word-level timed lyrics from a full mix across languages in one step; most workflows chain a separator and an aligner. A public code repository for ROSVOT was not found.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Basic Pitch (as a sung-note transcriber)](#basic-pitch-as-a-sung-note-transcriber) | neural-model | 0.1 GB | ≤16 GB | cpu, browser, phone | Apache-2.0 | maintained |
| [HeartTranscriptor-oss](#hearttranscriptor-oss) | neural-model | 3.7 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 (card) | active |
| [MakeDiffSinger (dataset pipelines)](#makediffsinger-dataset-pipelines) | tool-app | 1 GB | ≤16 GB | cpu, nvidia | BSD-3-Clause | active |
| [MMS CTC lyrics aligners (torchaudio forced_align and karaoke fine-tunes)](#mms-ctc-lyrics-aligners-torchaudio-forced_align-and-karaoke-fine-tunes) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-NC-SA-4.0 (NextFire Japanese karaoke fine-tune); 'other' (Echora multilingual) | active |
| [NextFire MMS karaoke aligner (Japanese romaji)](#nextfire-mms-karaoke-aligner-japanese-romaji) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia | CC-BY-NC-SA-4.0 | maintained |
| [ROSVOT](#rosvot) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | unknown (paper page lists no code repository) | active |
| [SOFA (Singing-Oriented Forced Aligner)](#sofa-singing-oriented-forced-aligner) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [Vocal separation then Whisper (stem-then-transcribe recipe)](#vocal-separation-then-whisper-stem-then-transcribe-recipe) | classical-method | 4 GB | ≤16 GB | nvidia, cpu, apple | depends on parts (Demucs MIT; Whisper MIT) | active |
| [Tony (pYIN note transcription)](#tony-pyin-note-transcription) | tool-app | 0.2 GB | ≤16 GB | cpu | GPL-2.0 (Sonic Visualiser family and pYIN plugin) | stale |

## Entries

### Basic Pitch (as a sung-note transcriber)

**neural-model** · by Spotify · about 17k (small) params · needs about 0.1 GB of memory (estimate) · runs on cpu, browser, phone · licence: Apache-2.0 · released 2022 · maintained

- **What it does:** Lightweight audio-to-MIDI converter with pitch-bend detection, often used on isolated vocals to get a rough note sequence.
- **Good at:** Very small, runs in browser or on CPU, handles pitch bends.
- **Weak at:** General instrument model, not tuned to singing; no lyrics.
- **What people say:** One user on an M1 Mac reported an illegal hardware instruction when the tool imported TensorFlow on first run after a pip install.
- **Links:** [Repo](https://github.com/spotify/basic-pitch)
- **Discussion:** [1](https://github.com/spotify/basic-pitch/issues/52)
- **Popularity:** 6,163 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Basic Pitch is a Python library for Automatic Music Transcription (AMT), using lightweight neural network developed by Spotify's Audio Intelligence Lab.” [source](https://github.com/spotify/basic-pitch)

### HeartTranscriptor-oss

**neural-model** · by MuLa Labs (HeartMuLa) · Whisper-based (size not stated on the card) params · needs about 3.7 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 (card) · released 2026-01 · active

- **What it does:** A Whisper-based model specifically tuned to transcribe lyrics from songs, released with the HeartMuLa song generator and codec; covers Chinese, English, Japanese, Korean and Spanish. A Core ML conversion exists.
- **Good at:** Lyrics from full songs in five languages, with an openly licensed checkpoint.
- **Weak at:** Card gives little detail on size, timing output or limits; no word-level alignment promised.
- **What people say:** The parent project drew a licence thread early on: users complained the first release was CC-BY-NC while described as open source. The card now states Apache-2.0.
- **Links:** [Hugging Face](https://huggingface.co/HeartMuLa/HeartTranscriptor-oss) · [Repo](https://github.com/HeartMuLa/heartlib) · [Paper](https://arxiv.org/abs/2601.10547)
- **Discussion:** [1](https://github.com/HeartMuLa/heartlib/issues/2)
- **Popularity:** 3,847 GitHub stars · 24 Hugging Face likes · 3,518 recent downloads · licence on record: apache-2.0

### MakeDiffSinger (dataset pipelines)

**tool-app** · by OpenVPI · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-3-Clause · released 2023 · active

- **What it does:** Scripts that chain alignment, note estimation and labelling to build a DiffSinger dataset from raw sung recordings.
- **Good at:** Documented end-to-end flow from audio to note and phoneme labels.
- **Weak at:** Aimed at synthesis-training use, not a general lyrics tool.
- **What people say:** Users on Windows hit an error in the MIDI estimation step, and a path bug in convert_ds.py needed a one-line fix. A pull request made add_ph_num accept transcription CSVs with extra columns such as SOFA word_seq, and a user asked how to automate the manual steps of the English dataset workflow.
- **Links:** [Repo](https://github.com/openvpi/MakeDiffSinger)
- **Discussion:** [1](https://github.com/openvpi/MakeDiffSinger/issues/5) · [2](https://github.com/openvpi/MakeDiffSinger/pull/14) · [3](https://github.com/openvpi/MakeDiffSinger/issues/2) · [4](https://github.com/openvpi/MakeDiffSinger/issues/4)
- **Popularity:** 159 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/openvpi/MakeDiffSinger/pull/1)

### MMS CTC lyrics aligners (torchaudio forced_align and karaoke fine-tunes)

**neural-model** · by Meta (base); community fine-tunes (NextFire, hcX02 Echora) · 300M params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-NC-SA-4.0 (NextFire Japanese karaoke fine-tune); 'other' (Echora multilingual) · released 2025 · active

- **What it does:** wav2vec2-style MMS 300M CTC models fine-tuned on karaoke timing so that known lyrics can be aligned to audio line by line; one covers Japanese romaji, another English, Japanese, Korean, Spanish, Indonesian, Urdu and Hindi.
- **Good at:** Timing known lyrics for karaoke across several languages; the Echora card recommends running it on a separated vocal stem.
- **Weak at:** Licences are restrictive; works best after vocal separation; expects romanised or reading-based text for some languages.
- **Research note (no link, unverified):** The Echora model card documents versions trained on separated stems and handling of background vocals.
- **Links:** [Hugging Face](https://huggingface.co/hcX02/echora-mms-300m-multilingual-lyrics-forced-aligner)
- **Family** (as declared on Hugging Face): fine-tuned from [facebook/mms-300m](https://huggingface.co/facebook/mms-300m)
- **Popularity:** 1 Hugging Face likes · 609 recent downloads · licence on record: other

### NextFire MMS karaoke aligner (Japanese romaji)

**neural-model** · by NextFire (community) · 300M params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-NC-SA-4.0 · released 2025 · maintained

- **What it does:** facebook/mms-300m fine-tuned on Karaoke Mugen timings for Japanese romaji lyric forced alignment.
- **Good at:** Anime-style karaoke timing for Japanese songs.
- **Weak at:** One language, non-commercial.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/NextFire/mms-300m-ForcedAligner-karaoke-ja-Latn)
- **Family** (as declared on Hugging Face): fine-tuned from [facebook/mms-300m](https://huggingface.co/facebook/mms-300m)
- **Popularity:** 3 Hugging Face likes · 1,662 recent downloads · licence on record: cc-by-nc-sa-4.0

### ROSVOT

**neural-model** · by Zhejiang University (Ruiqi Li, Zhou Zhao and colleagues) · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: unknown (paper page lists no code repository) · released 2024-05 · active

- **What it does:** Robust singing voice transcription model that turns a recording into note sequences, built to auto-annotate datasets for singing synthesis, using multi-scale segmentation and an attention pitch decoder (ACL 2024).
- **Good at:** Notes from noisy or clean singing as training labels for synthesis.
- **Weak at:** The research could not confirm a public code repository from the paper page, so availability is uncertain.
- **Research note (no link, unverified):** Sample pages exist but the research did not find a repo.
- **Links:** [Paper](https://arxiv.org/abs/2405.09940)

### SOFA (Singing-Oriented Forced Aligner)

**neural-model** · by qiuqiao (OpenVPI community) · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023 · maintained

- **What it does:** Forced aligner for sung audio that places phoneme boundaries given a phoneme sequence, used to prepare singing-synthesis datasets.
- **Good at:** Fast, singing-friendly alignment; supports several languages through dictionaries.
- **Weak at:** No technical documentation; the author says the algorithm is still changing and has been paused for time reasons.
- **What people say:** A user said usable forced-alignment tools are rare beyond MFA's HMM-GMM approach; the author replied that there is no write-up yet because the method is still being iterated.
- **Links:** [Repo](https://github.com/qiuqiao/SOFA)
- **Discussion:** [1](https://github.com/qiuqiao/SOFA/issues/15)
- **Popularity:** 254 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/qiuqiao/SOFA/issues/29)

### Vocal separation then Whisper (stem-then-transcribe recipe)

**classical-method** · by community · needs about 4 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: depends on parts (Demucs MIT; Whisper MIT) · released 2023 · active

- **What it does:** The common DIY pipeline: separate the vocal with Demucs or a Roformer checkpoint, then run Whisper (often via faster-whisper or WhisperX) on the stem to get lyrics and timestamps.
- **Good at:** Uses commodity tools and gives usable lyrics for many English songs.
- **Weak at:** Hallucinated lines in instrumental gaps, poor accuracy on fast rap and backing vocals.
- **What people say:** The vocal stem comes from Demucs, and Demucs users report friction: its save_audio example needed an existing output folder, a CUDA model left tensors on the wrong device, and a NumPy 2 incompatibility broke conda installs.
- **Links:** [Repo](https://github.com/adefossez/demucs)
- **Discussion:** [1](https://github.com/adefossez/demucs/pull/5) · [2](https://github.com/adefossez/demucs/pull/6) · [3](https://github.com/adefossez/demucs/pull/8)
- **Popularity:** 3,634 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/adefossez/demucs/pull/9) · [2](https://github.com/adefossez/demucs/pull/7)

### Tony (pYIN note transcription)

**tool-app** · by Queen Mary University of London, Centre for Digital Music · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: GPL-2.0 (Sonic Visualiser family and pYIN plugin) · released 2015 · stale

- **What it does:** Desktop app for correcting pitch tracks and notes of monophonic singing, built on the pYIN note transcriber with manual editing.
- **Good at:** Human-in-the-loop singing note annotation.
- **Weak at:** Single voice only; the standalone Tony repo was not confirmed here, only the related pYIN plugin.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/c4dm/pyin) · [Home](https://github.com/sonic-visualiser/sonic-visualiser)
- **Popularity:** 3 GitHub stars · licence on record: GPL-2.0

## Where to watch

- OpenVPI (DiffSinger community)
- HeartMuLa / MuLa Labs
- Hugging Face karaoke and lyrics-alignment uploads
- ISMIR lyrics alignment papers
