# Chord recognition

*Family: [Long-tail domains](README.md) · 15 entries · maturity: mature · researched 2026-12-02*

Estimates the chord progression (root, quality and sometimes bass note) of a recording over time.

**Uses:** Learning songs and making chord charts; Practice apps and backing-track tools; Music analysis and key tracking; Pre-labelling datasets for lead sheets

## State of play

Classical pipelines (chroma features plus template matching or HMM smoothing, as in Chordino and madmom's deep-chroma CRF) are still shipped in tools. Neural models such as BTC (bidirectional transformer, ISMIR 2019), the large-vocabulary Chord-CNN-LSTM line (lv-chordia) and the newer ChordMini ChordNet predict 25 to 170 chord classes and run comfortably on CPU or in the browser. In 2026 hobby projects add bass notes and tension chords (Tsumugi-Chords, 62 qualities) and repackage models as ONNX or GGUF. Licences are messy: BTC's pretrained weights have no explicit licence discussion, madmom's model files are non-commercial, Tsumugi weights are CC BY-NC, and Essentia is AGPL. Chords are subjective, so any model will disagree with a human chart on jazz or dense harmony. Second pass: GitHub chord-recognition topic (82 repos) is dominated by hobby apps that wrap stem splitting plus chroma or a CRNN with Viterbi/HMM decoding; no new strong open research model beyond BTC, ChordMini and Tsumugi was found. Note that Hub models called "chord" from Ubisoft are texture-material generators, not music.

## What's still missing

No open model with clear commercial-use weights that handles bass, inversions and extended jazz chords reliably; no shared open benchmark with consistent vocabulary; most 2026 models are non-commercial research releases.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [alberto-chord-crnn](#alberto-chord-crnn) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia | CC-BY-4.0 | active |
| [btc-chords GGUF (cstr)](#btc-chords-gguf-cstr) | neural-model | 0.1 GB | ≤16 GB | cpu | cc-by-nc-sa-4.0 (non-commercial) | active |
| [chord_detector (Rust)](#chord_detector-rust) | classical-method | 50 MB | ≤16 GB | cpu, mcu | GPL-3.0 | maintained |
| [ChordMini (ChordNet and app)](#chordmini-chordnet-and-app) | tool-app | 1 GB | ≤16 GB | cpu, nvidia, browser | MIT | active |
| [ChordMini ONNX (musetric)](#chordmini-onnx-musetric) | neural-model | 0.2 GB | ≤16 GB | cpu, browser | MIT | active |
| [Essentia and librosa chroma tools](#essentia-and-librosa-chroma-tools) | library | 0.2 GB | ≤16 GB | cpu | Essentia AGPL-3.0; librosa ISC | active |
| [lv-chordia](#lv-chordia) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [madmom](#madmom) | library | 0.2 GB | ≤16 GB | cpu | BSD-style code, separate non-commercial licence for model files | maintained |
| [Omnizart](#omnizart) | library | 2 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [Sheet Sage](#sheet-sage) | neural-model | ? | ? | nvidia, cpu | not detected by GitHub (check repo) | maintained |
| [Tsumugi-Chords](#tsumugi-chords) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple | weights CC-BY-NC-4.0 (non-commercial); code MIT | active |
| [autochord](#autochord) | neural-model | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | stale |
| [BTC (Bi-directional Transformer for Chord recognition)](#btc-bi-directional-transformer-for-chord-recognition) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia | MIT (code); weights licence unstated upstream, a third-party GGUF conversion is tagged cc-by-nc-sa-4.0, so treat the weights as non-commercial until confirmed | stale |
| [Chordino and NNLS-Chroma](#chordino-and-nnls-chroma) | classical-method | 0.1 GB | ≤16 GB | cpu | GPL-2.0 | stale |
| [crema](#crema) | neural-model | 0.3 GB | ≤16 GB | cpu | BSD-2-Clause | stale |

## Entries

### alberto-chord-crnn

**neural-model** · by shawon · small CRNN params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-4.0 · released 2026-09 · active

- **What it does:** Small CRNN chord recogniser uploaded to the Hub with a permissive licence.
- **Good at:** Permissive weights for hobby apps.
- **Weak at:** No card detail read; unproven versus BTC or ChordMini.
- **What people say:** No threads found.
- **Links:** [Hugging Face](https://huggingface.co/shawon/alberto-chord-crnn)
- **Discussion:** [1](https://huggingface.co/shawon/alberto-chord-crnn)
- **Popularity:** 1 Hugging Face likes · 28 recent downloads · licence on record: cc-by-4.0

### btc-chords GGUF (cstr)

**neural-model** · by cstr · BTC transformer (a few million) params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: cc-by-nc-sa-4.0 (non-commercial) · released 2026-07 · active

- **What it does:** GGUF conversion of the BTC chord model for ggml-based runtimes.
- **Good at:** Dependency-light CPU inference.
- **Weak at:** Non-commercial licence tag on the conversion, which also sheds light on the unstated BTC weights licence.
- **What people say:** No threads found.
- **Links:** [Hugging Face](https://huggingface.co/cstr/btc-chords-GGUF)
- **Discussion:** [1](https://huggingface.co/cstr/btc-chords-GGUF)
- **Popularity:** 987 recent downloads · licence on record: cc-by-nc-sa-4.0

### chord_detector (Rust)

**classical-method** · by community (VannRR) · needs about 50 MB of memory (estimate) · runs on cpu, mcu · licence: GPL-3.0 · released 2025-07 · maintained

- **What it does:** Rust port of Adam Stark's real-time chord recognition algorithm from his PhD thesis (chromagram plus template matching).
- **Good at:** Real-time, tiny, embeddable.
- **Weak at:** Limited chord types; GPL.
- **Research note (no link, unverified):** No forum threads read.
- **Links:** [Repo](https://github.com/VannRR/chord_detector)
- **Popularity:** 5 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “A Rust crate for real-time audio analysis: compute 12-bin chromagrams and detect musical chords with minimal latency.” [source](https://github.com/VannRR/chord_detector)

### ChordMini (ChordNet and app)

**tool-app** · by community (Nghia Phan et al.) · ChordNet 2E1D classifier, 170 classes params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: MIT · released 2025-04 · active

- **What it does:** Open-source app that combines chord recognition, beat tracking (Beat-Transformer), song segmentation, guitar chord diagrams, a piano visualiser and lyric sync; the ChordNet classifier is also exported to ONNX and WebGPU. Based on a 2026 paper on pseudo-labelling and distillation.
- **Good at:** One of the few full open apps around chord charts, with guitar fingering diagrams.
- **Weak at:** Local setup needs a Python backend plus a Firebase free-tier account; the ONNX export takes CQT features rather than audio.
- **What people say:** A Show HN introduced the hosted version; the README notes Firebase and a Python 3.10 backend as setup requirements.
- **Links:** [Hugging Face](https://huggingface.co/musetric/chordmini-onnx) · [Repo](https://github.com/ptnghia-j/ChordMiniApp) · [Home](https://www.chordmini.me)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44694982)
- **Popularity:** 444 GitHub stars · 2,139 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44694983) · [2](https://news.ycombinator.com/item?id=47652523)

### ChordMini ONNX (musetric)

**neural-model** · by musetric · ChordNet (small) params · needs about 0.2 GB of memory (estimate) · runs on cpu, browser · licence: MIT · released 2026-07 · active

- **What it does:** ONNX export of the ChordMini chord classifier for use without PyTorch.
- **Good at:** Runs on CPU or in a browser/Node app.
- **Weak at:** Mirror only; accuracy tracks upstream ChordMini; no card prose.
- **What people say:** No threads found.
- **Links:** [Hugging Face](https://huggingface.co/musetric/chordmini-onnx)
- **Discussion:** [1](https://huggingface.co/musetric/chordmini-onnx)
- **Popularity:** 2,139 recent downloads · licence on record: mit

### Essentia and librosa chroma tools

**library** · by MTG Barcelona / librosa team · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: Essentia AGPL-3.0; librosa ISC · released 2013 · active

- **What it does:** General audio libraries that provide the classical ingredients (chroma and HPCP features, key detection, template chord matching) for building your own chord recogniser; Essentia also bundles TensorFlow models.
- **Good at:** Building light, explainable chord detectors on CPU.
- **Weak at:** You assemble the recogniser yourself; Essentia is AGPL.
- **What people say:** Users find Essentia hard to start with: one could not get Loudness working with EasyLoader or MonoLoader and asked for a how-to, and another wanted a native Visual Studio build on Windows. Contributors keep adding algorithms such as pYIN.
- **Links:** [Repo](https://github.com/MTG/essentia) · [Home](https://librosa.org/)
- **Discussion:** [1](https://github.com/MTG/essentia/issues/1329) · [2](https://github.com/MTG/essentia/issues/330) · [3](https://github.com/MTG/essentia/pull/809)
- **Popularity:** 3,827 GitHub stars · licence on record: AGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Essentia is an open-source C++ library for audio analysis and audio-based music information retrieval released under the Affero GPLv3 license.” [source](https://github.com/MTG/essentia)
- **Discussions that name it:** [1](https://github.com/MTG/essentia/pull/1088) · [2](https://github.com/MTG/essentia/pull/1142)

### lv-chordia

**neural-model** · by OpenMIRLab · CNN-LSTM family params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2025-11 · active

- **What it does:** Implementation of the ISMIR 2019 large-vocabulary chord transcription via chord structure decomposition, packaged as a Python library you install from GitHub.
- **Good at:** Complex chord vocabularies; maintained MIT packaging of an older research model.
- **Weak at:** No longer published on PyPI; weight terms inherit from the research release.
- **Research note (no link, unverified):** No forum threads read.
- **Links:** [Repo](https://github.com/openmirlab/lv-chordia)
- **Popularity:** 22 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “A high-quality chord recognition system capable of transcribing complex chord progressions from audio recordings using deep learning.” [source](https://github.com/openmirlab/lv-chordia)

### madmom

**library** · by JKU Linz (CPJKU) · small RNN and CNN models params · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: BSD-style code, separate non-commercial licence for model files · released 2015-09 · maintained

- **What it does:** Python audio and MIR library containing deep-chroma and CRF chord recognisers alongside beat, onset and key tracking.
- **Good at:** Reliable older chord, beat and key processors from the reference MIR group.
- **Weak at:** Install problems on modern Python and Docker; model files restricted to non-commercial use.
- **What people say:** Open issues are dominated by installation failures and command-line argument errors rather than chord quality.
- **Links:** [Repo](https://github.com/CPJKU/madmom) · [Home](https://madmom.readthedocs.io)
- **Discussion:** [1](https://github.com/CPJKU/madmom/issues/390)
- **Popularity:** 1,748 GitHub stars
- **Discussions that name it:** [1](https://github.com/CPJKU/madmom/issues/426)

### Omnizart

**library** · by Music and Culture Technology Lab · multiple models (chord, beat, vocal, drum, instruments) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2020-08 · maintained

- **What it does:** Music transcription toolkit with a chord module alongside vocal, drum and beat transcription; published on PyPI and Docker.
- **Good at:** One install covering several transcription tasks with documentation.
- **Weak at:** Older TensorFlow stack; heavier install.
- **What people say:** Practitioners mention Omnizart as an open-source option for multitrack transcription, and one uses it for drum transcription. Reported problems include drum transcription failing on macOS and errors from the Colab route with YouTube links, and one note says its models are likely trained on Western pop music.
- **Links:** [Repo](https://github.com/Music-and-Culture-Technology-Lab/omnizart) · [Home](https://music-and-culture-technology-lab.github.io/omnizart-doc/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=29619841) · [2](https://news.ycombinator.com/item?id=29608228) · [3](https://news.ycombinator.com/item?id=36262028) · [4](https://github.com/Music-and-Culture-Technology-Lab/omnizart/issues/38)
- **Popularity:** 2,005 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Omnizart is a Python library that aims for democratizing automatic music transcription.” [source](https://github.com/Music-and-Culture-Technology-Lab/omnizart)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41240017)

### Sheet Sage

**neural-model** · by Chris Donahue et al. · not verified in this pass params · memory need unknown · runs on nvidia, cpu · licence: not detected by GitHub (check repo) · released 2022-06 · maintained

- **What it does:** Transcribes pop songs to lead sheets containing melody and chords; runs via Docker on Linux. SheetSage2 variants appeared on Hugging Face in 2026.
- **Good at:** Full lead-sheet output, not just chord labels.
- **Weak at:** Docker and Linux requirement; hardware needs were not confirmed here.
- **What people say:** An Ask HN asked for audio-to-sheet-music tools and answers pointed to Basic Pitch and stem splitters rather than a single model; Sheet Sage is a heavier all-in-one option.
- **Links:** [Repo](https://github.com/chrisdonahue/sheetsage) · [Home](https://chrisdonahue.com/sheetsage)
- **Discussion:** [1](https://news.ycombinator.com/item?id=36229990)
- **Popularity:** 478 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Sheet Sage transcribes your favorite pop song into a lead sheet containing the melody and chords!” [source](https://github.com/chrisdonahue/sheetsage)
- **Discussions that name it:** [1](https://github.com/chrisdonahue/sheetsage/issues/9) · [2](https://github.com/chrisdonahue/sheetsage/issues/27) · [3](https://github.com/chrisdonahue/sheetsage/issues/46) · [4](https://github.com/chrisdonahue/sheetsage/issues/15)

### Tsumugi-Chords

**neural-model** · by community (anime-song) · 16.9M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: weights CC-BY-NC-4.0 (non-commercial); code MIT · released 2026-11 · active

- **What it does:** Whole-song chord model that outputs root, 62 chord qualities (triads to 13ths, sus, power chords) and bass note on the beat grid, with a semi-Markov decoder; uses beats and keys from SheetSage2-Refined.
- **Good at:** Slash chords and tension chords written as played, beat-aligned.
- **Weak at:** Non-commercial weights, new and small user base; depends on SheetSage2-Refined for beats.
- **Research note (no link, unverified):** Released only weeks before this survey; around 1.8k downloads in its first month.
- **Links:** [Hugging Face](https://huggingface.co/anime-song/Tsumugi-Chords) · [Repo](https://github.com/anime-song/Tsumugi-Chords)
- **Popularity:** 5 GitHub stars · 1,713 recent downloads · licence on record: cc-by-nc-4.0

### autochord

**neural-model** · by community (cjbayron) · Bi-LSTM-CRF on NNLS chroma params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2021-04 · stale

- **What it does:** Python library (TensorFlow) and JavaScript viewer for recognising chords in songs, from an ISMIR 2021 late-breaking demo.
- **Good at:** Simple chord charts; permissive licence.
- **Weak at:** Only simplified chords; needs the Vamp NNLS plugin; Linux-first.
- **What people say:** Users ask about aligning to bars, training the model and complex chords; it does only simplified chords according to issue replies.
- **Links:** [Repo](https://github.com/cjbayron/autochord) · [Home](https://cjbayron.github.io/autochord/)
- **Discussion:** [1](https://github.com/cjbayron/autochord/issues/8) · [2](https://github.com/cjbayron/autochord/issues/5)
- **Popularity:** 166 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Under the hood autochord.recognize() runs the NNLS-Chroma VAMP plugin to extract chroma features from the audio, and feeds it to a Bi-LSTM-CRF model in TensorFlow to recognize the chords.” [source](https://github.com/cjbayron/autochord)

### BTC (Bi-directional Transformer for Chord recognition)

**neural-model** · by Jonggwon Park et al. · small transformer (a few million) params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT (code); weights licence unstated upstream, a third-party GGUF conversion is tagged cc-by-nc-sa-4.0, so treat the weights as non-commercial until confirmed · released 2019-06 · stale

- **What it does:** ISMIR 2019 model that labels chords with 25 (major/minor) or 170 (large vocabulary) classes. A Hugging Face repack by puar-playground adds a from_pretrained and predict interface and trims dependencies; GGUF and other conversions exist.
- **Good at:** A well-known, compact baseline that runs on CPU and is easy to repackage.
- **Weak at:** Original repo untouched since 2020; setup errors on new Python; the large-vocabulary checkpoint output width puzzled a user.
- **What people say:** Issues ask about training-data layout, running on CPU-only machines, and whether the pretrained weights can be used in a commercial desktop app; a developer thanked the authors for BTC in a chord project called HeyChord.
- **Links:** [Hugging Face](https://huggingface.co/puar-playground/btc-chord) · [Repo](https://github.com/jayg996/BTC-ISMIR19)
- **Discussion:** [1](https://github.com/jayg996/BTC-ISMIR19/issues/14) · [2](https://github.com/jayg996/BTC-ISMIR19/issues/9)
- **Popularity:** 222 GitHub stars · 1 Hugging Face likes · 2,367 recent downloads · licence on record: mit

### Chordino and NNLS-Chroma

**classical-method** · by Queen Mary C4DM (Matthias Mauch) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: GPL-2.0 · released 2010 · stale

- **What it does:** Vamp plugin that extracts an NNLS-enhanced chromagram and decodes chords with an HMM, usable from Sonic Visualiser and Sonic Annotator.
- **Good at:** No training, CPU-only, transparent and long-standing; many tools wrap it.
- **Weak at:** Smaller chord vocabulary than neural models; mistakes on dense harmony.
- **What people say:** autochord issues show people struggling to install the bundled Vamp plugin on Windows and Mac; it remains a plugin people reuse.
- **Links:** [Repo](https://github.com/c4dm/nnls-chroma) · [Home](https://code.soundsoftware.ac.uk/projects/nnls-chroma/)
- **Discussion:** [1](https://github.com/cjbayron/autochord/issues/1)
- **Popularity:** 17 GitHub stars · licence on record: GPL-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=29462914) · [2](https://news.ycombinator.com/item?id=7430568)

### crema

**neural-model** · by Brian McFee · small CNN-RNN params · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: BSD-2-Clause · released 2017-04 · stale

- **What it does:** Convolutional and recurrent estimators for music analysis, including chord estimation.
- **Good at:** Permissive, clean API from a librosa maintainer.
- **Weak at:** Last push May 2024; TensorFlow-era stack.
- **Research note (no link, unverified):** No forum threads read.
- **Links:** [Repo](https://github.com/bmcfee/crema)
- **Popularity:** 99 GitHub stars · licence on record: BSD-2-Clause

## Where to watch

- ISMIR proceedings (chord estimation sessions)
- huggingface.co tag chord-recognition
- openmirlab and MTG GitHub
- r/musictheory and r/WeAreTheMusicMakers threads on chord detection apps
- Vamp plugin directory
