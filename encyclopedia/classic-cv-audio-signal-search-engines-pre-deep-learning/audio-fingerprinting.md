# Audio fingerprinting

*Family: [Classic CV, audio signal & search engines (pre-deep-learning)](README.md) · 12 entries · maturity: mature · researched 2026-12-02*

Turns audio into compact fingerprints so a short or degraded clip can be matched against a database of known recordings.

**Uses:** identifying songs from a short clip; finding duplicate files in a music library; tagging music with MusicBrainz and AcoustID; monitoring broadcast streams; finding repeated intros in TV episodes

## State of play

Two classical families dominate: landmark or constellation methods in the style of Shazam (Dejavu, Olaf, Panako, audfprint, SoundFingerprinting) that survive noise and clipping, and Chromaprint, a compact chroma-based fingerprint built for near-identical files and used by AcoustID, MusicBrainz Picard, beets and Jellyfin's intro detection. Neural fingerprints (Neural Audio Fingerprint, the 2025 NMFP work) add robustness to heavy distortion and use FAISS search, but are research code. Shazam-style patents are a recurring caution in READMEs and forum threads. Everything useful runs far inside 16 GB; storage and index design matter more than compute. The big missing piece is an open, large reference database: AcoustID covers released music but live-audio identification of arbitrary tracks remains a cloud service.

## What's still missing

There is no open, locally runnable equivalent of Shazam's database: open tools match against a catalogue you build yourself, and AcoustID covers file tagging rather than microphone recognition. No permissively licensed, well-supported neural fingerprinter with a ready index exists.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [audiofp (Rust)](#audiofp-rust) | library | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [Chromaprint and AcoustID (fpcalc)](#chromaprint-and-acoustid-fpcalc) | library | 50 MB | ≤16 GB | cpu, phone, browser | MIT for its own code, but it includes FFmpeg LGPL-2.1 parts; building with FFTW3 makes the binary GPL | maintained |
| [Neural Audio Fingerprint (NAFP)](#neural-audio-fingerprint-nafp) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [NMFP (neural music fingerprinting)](#nmfp-neural-music-fingerprinting) | neural-model | ? | ? | nvidia, cpu | GPL-3.0 | active |
| [Olaf (Overly Lightweight Acoustic Fingerprinting)](#olaf-overly-lightweight-acoustic-fingerprinting) | library | 50 MB | ≤16 GB | cpu, mcu, browser, phone | AGPL-3.0; README warns of patents US7627477 and US6990453 and others | active |
| [Panako](#panako) | library | 1 GB | ≤16 GB | cpu | AGPL-3.0 | maintained |
| [seek-tune (Go Shazam-style)](#seek-tune-go-shazam-style) | tool-app | 0.5 GB | ≤16 GB | cpu | MIT | maintained |
| [SoundFingerprinting (.NET)](#soundfingerprinting-net) | library | 0.5 GB | ≤16 GB | cpu | MIT | active |
| [audfprint](#audfprint) | library | 0.5 GB | ≤16 GB | cpu | MIT | stale |
| [audiomatch](#audiomatch) | library | 50 MB | ≤16 GB | cpu | MIT | stale |
| [Dejavu](#dejavu) | library | 1 GB | ≤16 GB | cpu | MIT | stale |
| [Echoprint](#echoprint) | library | 0.5 GB | ≤16 GB | cpu | Apache-2.0 for the server; codegen has its own terms | superseded |

## Entries

### audiofp (Rust)

**library** · by themankindproject · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2026-04 · active

- **What it does:** A Rust crate with Wang landmarks, Panako triplets and Haitsma-Kalker fingerprints, streaming extraction, in-memory matching and watermark detection.
- **Good at:** One crate with three classical algorithms and streaming support.
- **Weak at:** Very new, few users, no independent evaluation.
- **What people say:** The maintainer's issue tracker describes an in-memory matching layer for Wang, Haitsma-Kalker and Panako fingerprints, with planned work on scaling beyond memory, mutable catalog indexes and zero-allocation streaming. One reported limitation is that the crate cannot be fully no_std because its realfft dependency pulls in std.
- **Links:** [Repo](https://github.com/themankindproject/audiofp)
- **Discussion:** [1](https://github.com/themankindproject/audiofp/issues/99) · [2](https://github.com/themankindproject/audiofp/issues/152)
- **Popularity:** 16 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Audio fingerprinting library for Rust with classical landmark and band-power algorithms, in-memory matching, streaming extraction, file decoding, keyed classical watermarking, and AudioSeal-compatible watermark detection.” [source](https://github.com/themankindproject/audiofp)
- **Discussions that name it:** [1](https://github.com/themankindproject/audiofp/pull/139) · [2](https://github.com/themankindproject/audiofp/pull/137) · [3](https://github.com/themankindproject/audiofp/issues/134) · [4](https://github.com/themankindproject/audiofp/issues/85)

### Chromaprint and AcoustID (fpcalc)

**library** · by Lukas Lalinsky / AcoustID · needs about 50 MB of memory (estimate) · runs on cpu, phone, browser · licence: MIT for its own code, but it includes FFmpeg LGPL-2.1 parts; building with FFTW3 makes the binary GPL · released 2010 · maintained

- **What it does:** Generates compact chroma-based fingerprints of audio, designed for full-file identification, duplicate detection and long stream monitoring; the fpcalc tool feeds the AcoustID lookup service used by MusicBrainz Picard and beets, and an FFmpeg muxer wraps it.
- **Good at:** Tiny fingerprints, very fast search, the ecosystem standard for tagging and de-duplicating music; also the engine behind Jellyfin Intro Skipper's repeated-audio detection.
- **Weak at:** The README says it is not a general-purpose fingerprinting solution and trades robustness for speed; it cannot match cover versions or low-quality microphone recordings.
- **What people say:** The author answered in GitHub issues that it can only detect nearly-identical recordings and that fingerprints are not detailed enough to match music captured by low-quality microphones, and a user building an anti-piracy tool explained why codec and bitrate differences defeat byte hashing but not Chromaprint. A Hacker News reader joked the name sounds like image fingerprinting.
- **Links:** [Repo](https://github.com/acoustid/chromaprint) · [Home](https://acoustid.org/)
- **Discussion:** [1](https://github.com/acoustid/chromaprint/issues/68) · [2](https://github.com/acoustid/chromaprint/issues/47) · [3](https://news.ycombinator.com/item?id=20045695)
- **Popularity:** 1,439 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=33295957) · [2](https://news.ycombinator.com/item?id=18793747)

### Neural Audio Fingerprint (NAFP)

**neural-model** · by Sungkyun Chang et al. (mimbres) · small CNN encoder params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2021-02 · maintained

- **What it does:** A contrastive-learning fingerprinter (ICASSP 2021) that maps short audio segments to embeddings compared by nearest-neighbour search.
- **Good at:** More tolerant of noise, reverb and mic distortion than hand-crafted landmark hashes.
- **Weak at:** Research TensorFlow code; needs training or pretrained weights and a vector index.
- **What people say:** The GitHub issues show people find the Dataset-mini easy to train on (even on Colab) but struggle to reproduce the paper's full-dataset results, so they ask for a pretrained model. Several users report NaN training loss with the default setup, including on an RTX A5000 with an old CUDA stack. One user found fingerprint generation from a custom source very slow (about 1629 seconds for 2 queries), and another asks about how the paper's 500 test queries were selected and evaluated.
- **Links:** [Repo](https://github.com/mimbres/neural-audio-fp)
- **Discussion:** [1](https://github.com/mimbres/neural-audio-fp/issues/10) · [2](https://github.com/mimbres/neural-audio-fp/issues/26) · [3](https://github.com/mimbres/neural-audio-fp/issues/33) · [4](https://github.com/mimbres/neural-audio-fp/issues/23) · [5](https://github.com/mimbres/neural-audio-fp/issues/24)
- **Popularity:** 214 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/mimbres/neural-audio-fp/issues/25)

### NMFP (neural music fingerprinting)

**neural-model** · by Pompeu Fabra University (raraz15) · small CNN encoder params · memory need unknown · runs on nvidia, cpu · licence: GPL-3.0 · released 2025-06 · active

- **What it does:** An ISMIR 2025 upgrade of NAFP trained for robustness to audio degradation, with FAISS database management tools, Docker images with GPU support and pretrained models on Zenodo.
- **Good at:** Resumable FAISS extraction and fast database updates; trains in under a day on a 24 GB GPU and an independent evaluation found it among the most scalable systems tested.
- **Weak at:** GPL; only 8 kHz audio for training and evaluation; TensorFlow multiprocessing can hang after extraction.
- **Research note (no link, unverified):** The README quotes a 2026 independent evaluation and an ISMIR 2026 paper that treat it as a strong track-identification baseline, and lists the hanging-process caveat openly.
- **Links:** [Repo](https://github.com/raraz15/neural-music-fp) · [Paper](https://arxiv.org/abs/2506.22661)
- **Popularity:** 48 GitHub stars · licence on record: GPL-3.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “We only support 8000 Hz audio for training and evaluation.” [source](https://github.com/raraz15/neural-music-fp)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45629090) · [2](https://news.ycombinator.com/item?id=27538261)

### Olaf (Overly Lightweight Acoustic Fingerprinting)

**library** · by Joren Six (IPEM, Ghent University) · needs about 50 MB of memory (estimate) · runs on cpu, mcu, browser, phone · licence: AGPL-3.0; README warns of patents US7627477 and US6990453 and others · released 2020-08 · active

- **What it does:** A portable C library and CLI for landmark-style audio search that runs on embedded boards (ESP32), regular computers and in the browser via WebAssembly, storing fingerprints in LMDB.
- **Good at:** Runs where nothing else does (microcontrollers, browser), fast, indexed a 100,000-track music archive on one machine, actively developed through 2026.
- **Weak at:** Single writer process (LMDB), external decoding with ffmpeg, AGPL and patent warnings; short noisy queries need a big fingerprint set.
- **What people say:** A user trying a huge movie collection asked how to tune it, and the author explained how configuration changes with query length and noise and said he had only tested around 800 GB of music, not larger or non-music sets; a later reply points to improved parameter documentation.
- **Links:** [Repo](https://github.com/JorenSix/Olaf)
- **Discussion:** [1](https://github.com/JorenSix/Olaf/issues/48)
- **Popularity:** 428 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://github.com/JorenSix/Olaf/issues/50) · [2](https://github.com/JorenSix/Olaf/issues/34)

### Panako

**library** · by Joren Six · needs about 1 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 · released 2014 · maintained

- **What it does:** A research-oriented Java acoustic fingerprinting system that stays reliable under tempo change, time-stretching and pitch shifting; its repo also bundles an Olaf implementation.
- **Good at:** Robust to speed and pitch changes where plain constellation methods fail, with a published JOSS paper.
- **Weak at:** Java and AGPL, heavier and slower than Olaf, patent caveats.
- **What people say:** Described as the only fully open-source implementation of the Shazam algorithm the author knew of, and as a framework for comparing fingerprinting techniques. One user running it in Docker hit a missing fingerprint database file, and another asked for matches ranked by similarity instead of exact lookup.
- **Links:** [Repo](https://github.com/JorenSix/Panako)
- **Discussion:** [1](https://news.ycombinator.com/item?id=12617791) · [2](https://github.com/JorenSix/Panako/issues/4)
- **Popularity:** 279 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://github.com/JorenSix/Panako/issues/11) · [2](https://github.com/JorenSix/Panako/issues/41) · [3](https://github.com/JorenSix/Panako/issues/28)

### seek-tune (Go Shazam-style)

**tool-app** · by cgzirim · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released 2024-03 · maintained

- **What it does:** A Go implementation of Shazam's recognition algorithm with a database, client and Spotify-link song import.
- **Good at:** A compact, hackable modern reference for building your own recogniser.
- **Weak at:** Needs MongoDB; no push since late 2025; patents apply to the algorithm.
- **What people say:** On the Hacker News launch thread a commenter noted the Shazam algorithm is covered by an Apple patent, another asked why a Spotify link is needed when the point is identifying unknown songs, and a reviewer said it was nice code but not ready to post because setup instructions were incomplete and MongoDB was required.
- **Links:** [Repo](https://github.com/cgzirim/seek-tune)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41127726)
- **Popularity:** 5,605 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41140739) · [2](https://github.com/cgzirim/seek-tune/issues/34)

### SoundFingerprinting (.NET)

**library** · by Sergiu Ciumac (AddictedCS) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released 2011 · active

- **What it does:** An audio (and video) fingerprinting library in C# with in-memory storage by default and an Emy server option for persistent storage, using FFmpeg for decoding.
- **Good at:** The mature option for .NET and Windows stacks, still updated in 2026, MIT licence.
- **Weak at:** Persistent storage pushes you to the Emy companion; .NET only.
- **What people say:** The author's blog on how audio fingerprinting works drew a large Hacker News discussion with readers calling it an excellent introduction.
- **Links:** [Repo](https://github.com/AddictedCS/soundfingerprinting)
- **Discussion:** [1](https://news.ycombinator.com/item?id=29749817)
- **Popularity:** 1,047 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “It implements an efficient algorithm which provides fast insert and retrieval of acoustic and video fingerprints with high precision and recall rate.” [source](https://github.com/AddictedCS/soundfingerprinting)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Can I use SoundFingerprinting to detect ads in radio streams?” [source](https://github.com/AddictedCS/soundfingerprinting)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=38634292) · [2](https://github.com/AddictedCS/soundfingerprinting/issues/74) · [3](https://github.com/AddictedCS/soundfingerprinting/issues/162)

### audfprint

**library** · by Dan Ellis (Columbia / Google) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released 2014 · stale

- **What it does:** A Python landmark-based fingerprinter and matcher from an academic signal-processing lab, a common baseline in papers.
- **Good at:** Clear reference for landmark matching, used by other projects as a base.
- **Weak at:** No code push since 2019.
- **Research note (no link, unverified):** It appears in Panako's list of related open systems.
- **Links:** [Repo](https://github.com/dpwe/audfprint)
- **Popularity:** 624 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=8804426) · [2](https://news.ycombinator.com/item?id=11686567) · [3](https://github.com/dpwe/audfprint/issues/86) · [4](https://github.com/dpwe/audfprint/issues/50)

### audiomatch

**library** · by Aleksei Maslakov (unmade) · needs about 50 MB of memory (estimate) · runs on cpu · licence: MIT · released 2020 · stale

- **What it does:** Compares two Chromaprint fingerprints and decides whether the audio is similar, to find duplicates or related recordings.
- **Good at:** Small helper to find similar files from existing Chromaprint output.
- **Weak at:** No code since 2024; inherits Chromaprint's limits.
- **What people say:** In a Chromaprint issue its author explained it was written to find similar voice memos of the same song, and the Chromaprint author reminded that the library only detects near-identical recordings.
- **Links:** [Repo](https://github.com/unmade/audiomatch)
- **Discussion:** [1](https://github.com/acoustid/chromaprint/issues/68)
- **Popularity:** 165 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/unmade/audiomatch/issues/20) · [2](https://github.com/unmade/audiomatch/issues/17) · [3](https://github.com/unmade/audiomatch/issues/16) · [4](https://github.com/unmade/audiomatch/issues/23)

### Dejavu

**library** · by Will Drevo · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2013 · stale

- **What it does:** A Python implementation of Shazam-style landmark fingerprinting using spectrogram peaks hashed into a MySQL or Postgres database.
- **Good at:** The most readable open example of the technique, MIT licence, good for learning and small private catalogues.
- **Weak at:** No code push since April 2024; decodes whole files in memory so long recordings eat RAM; patent worries; slows as the database grows.
- **What people say:** On the 2014 Hacker News thread one commenter who built a TV-recognition prototype warned of a patent minefield and that the approach got confused as the database grew; GitHub issues from 2014 report memory blow-ups on a 2-hour mp3 and slow queries past 500 songs.
- **Links:** [Repo](https://github.com/worldveil/dejavu)
- **Discussion:** [1](https://news.ycombinator.com/item?id=8303713) · [2](https://github.com/worldveil/dejavu/issues/18)
- **Popularity:** 6,791 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Dejavu can memorize audio by listening to it once and fingerprinting it.” [source](https://github.com/worldveil/dejavu)

### Echoprint

**library** · by The Echo Nest / Spotify · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 for the server; codegen has its own terms · released 2011 · superseded

- **What it does:** An open fingerprinting system with a code generator and a server, once the main open alternative to Shazam.
- **Good at:** Historical reference with a complete client-server design.
- **Weak at:** Both repositories archived in 2022.
- **Research note (no link, unverified):** The Panako documentation still lists it among related systems.
- **Links:** [Repo](https://github.com/spotify/echoprint-server)
- **Popularity:** 397 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/spotify/echoprint-server/issues/22) · [2](https://github.com/spotify/echoprint-server/issues/5) · [3](https://github.com/spotify/echoprint-server/issues/8) · [4](https://news.ycombinator.com/item?id=9170470) · [5](https://news.ycombinator.com/item?id=9170729) · [6](https://news.ycombinator.com/item?id=9171905)

## Where to watch

- github.com/acoustid and community.metabrainz.org
- github.com/JorenSix (Olaf, Panako)
- github.com/raraz15/neural-music-fp and chymaera96
- ISMIR proceedings
- r/musicbrainz
- r/DataHoarder
- r/selfhosted
