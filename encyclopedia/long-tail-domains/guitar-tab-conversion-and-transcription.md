# Guitar tab conversion and transcription

*Family: [Long-tail domains](README.md) · 12 entries · maturity: early · researched 2026-12-02*

Turns guitar audio or MIDI into tablature (string and fret per note), or reads tablature images and files into editable tab formats.

**Uses:** Learning a song from a recording; Converting MIDI to playable fingering; Digitising tab PDFs or screenshots into Guitar Pro; Practice tools with notes lit on the fretboard

## State of play

Audio-to-tab is split in two: note transcription (Spotify's Basic Pitch is the usual open backbone) followed by choosing a string and fret for each note with a playability-aware decoder. Research models that go straight from guitar audio to tab (TabCNN, FretNet and CRNN variants trained on GuitarSet and the 2 TB synthetic SynthTab) are small, but they emit per-string fret scores that still need a constrained decoder, and tiny training data limits them. Hobby tools in 2026 wrap this stack: TabSampler (Basic Pitch plus fingering decoder with confidence), taBello (offline desktop app with Demucs isolation and hand-video checking), gtrsnipe (MIDI to ASCII tab with a fingering scorer). Reading existing tabs from images is new: guitar-tab-omr and PDF-to-GP5. Pro tools (Guitar Pro, Songsterr) are closed and excluded here.

## What's still missing

No open, permissively licensed end-to-end audio-to-tab model that is accurate on full-band recordings and handles bends, slides and tunings; tab OCR from photos of real tab books is unsolved; most tools lean on Basic Pitch plus heuristics.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Basic Pitch](#basic-pitch) | neural-model | 0.1 GB | ≤16 GB | cpu, browser, phone | Apache-2.0 | maintained |
| [gtrsnipe](#gtrsnipe) | classical-method | 0.1 GB | ≤16 GB | cpu | open source (GitHub shows no SPDX id) | active |
| [Guitar tablature CRNN (trimplexx)](#guitar-tablature-crnn-trimplexx) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia | no licence stated | maintained |
| [guitar-tab-omr (Tabbox)](#guitar-tab-omr-tabbox) | neural-model | 0.5 GB | ≤16 GB | nvidia, cpu | other (see card) | active |
| [MT3](#mt3) | neural-model | ? | ? | nvidia, cpu | Apache-2.0 | maintained |
| [PDF-to-GP5](#pdf-to-gp5) | tool-app | 1 GB | ≤16 GB | cpu, browser | MIT, reported (GitHub shows no SPDX id) | active |
| [SynthTab](#synthtab) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia | CC-BY-NC-4.0 (non-commercial) | maintained |
| [taBello](#tabello) | tool-app | 4 GB | ≤16 GB | cpu, nvidia | GPL-3.0 | active |
| [TabSampler](#tabsampler) | tool-app | 2 GB | ≤16 GB | cpu | MIT | active |
| [TuxGuitar and alphaTab](#tuxguitar-and-alphatab) | tool-app | 0.5 GB | ≤16 GB | cpu, browser | open source (GitHub shows no SPDX id for either; check each repo) | active |
| [FretNet](#fretnet) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [TabCNN](#tabcnn) | neural-model | 50 MB | ≤16 GB | cpu, nvidia, apple | CC-BY-4.0 (Zenodo record for the trained weights) | stale |

## Entries

### Basic Pitch

**neural-model** · by Spotify Audio Intelligence Lab · very small (under 1M) params · needs about 0.1 GB of memory (estimate) · runs on cpu, browser, phone · licence: Apache-2.0 · released 2022-05 · maintained

- **What it does:** Lightweight audio-to-MIDI note transcriber with pitch bend detection; the common note-event front end for guitar tab tools.
- **Good at:** Fast, CPU-only, instrument-agnostic notes with pitch bends.
- **Weak at:** Gives notes, not string and fret; weaker on dense polyphony and mixed bands.
- **What people say:** On Hacker News it was the first answer to 'is there a model that goes from audio to sheet music'; the asker needed multi-instrument handling, so commenters suggested Demucs stem splitting first.
- **Links:** [Repo](https://github.com/spotify/basic-pitch) · [Home](https://basicpitch.io)
- **Discussion:** [1](https://news.ycombinator.com/item?id=36229990)
- **Popularity:** 6,163 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Basic Pitch is a Python library for Automatic Music Transcription (AMT), using lightweight neural network developed by Spotify's Audio Intelligence Lab.” [source](https://github.com/spotify/basic-pitch)
- **Discussions that name it:** [1](https://github.com/spotify/basic-pitch/issues/52)

### gtrsnipe

**classical-method** · by community (scottvr) · n/a (fretboard mapper with fingering score) params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: open source (GitHub shows no SPDX id) · released 2024-12 · active

- **What it does:** Converts between MIDI, ASCII tab, ABC and VexTab, choosing a playable neck position with a tunable fingering scorer (stretch, string hopping, same-string runs); supports four to seven strings and many tunings.
- **Good at:** MIDI to readable ASCII tab with sensible fingering and no ML.
- **Weak at:** Does not read audio; repeat markings not handled in the original version.
- **What people say:** On Hacker News commenters asked about barre-chord avoidance, capo support and handling repeats; the author said the scoring covers more than stretch and later added alternate tunings.
- **Links:** [Repo](https://github.com/scottvr/gtrsnipe) · [Home](https://scottvr.github.io/gtrsnipe/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44698007)
- **Popularity:** 53 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Its primary function is to create playable guitar tablature from a variety of sources.” “It now features a fledgling audio-to-tab pipeline that can take a mixed audio track, isolate the guitar part, and transcribe it into a tab.” [source](https://github.com/scottvr/gtrsnipe)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44764191) · [2](https://news.ycombinator.com/item?id=44736478) · [3](https://github.com/scottvr/gtrsnipe/issues/3) · [4](https://github.com/scottvr/gtrsnipe/issues/4)

### Guitar tablature CRNN (trimplexx)

**neural-model** · by community (trimplexx) · CRNN with multi-task learning params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia · licence: no licence stated · released 2025-03 · maintained

- **What it does:** Deep learning system converting polyphonic guitar recordings to tablature with a convolutional recurrent network trained on GuitarSet.
- **Good at:** A readable modern reference implementation.
- **Weak at:** No licence stated; solo guitar data only.
- **What people say:** A GitHub issue asks whether the trained weights will be released, perhaps via Hugging Face, and whether the model is fast enough for near-real-time transcription.
- **Links:** [Repo](https://github.com/trimplexx/music-transcription)
- **Discussion:** [1](https://github.com/trimplexx/music-transcription/issues/1)
- **Popularity:** 20 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “A deep learning system for Automatic Guitar Tablature Transcription (GTT) that converts polyphonic guitar audio recordings into tablature notation.” “This project uses a Convolutional Recurrent Neural Network (CRNN) architecture with multi-task learning to simultaneously predict note onsets and fret positions.” [source](https://github.com/trimplexx/music-transcription)
- **When to use it, from the project's page** (picked by a model, not rewritten): “This project addresses the challenging problem of transforming audio recordings into musical notation, specifically focusing on polyphonic guitar tablature transcription.” [source](https://github.com/trimplexx/music-transcription)

### guitar-tab-omr (Tabbox)

**neural-model** · by community (kk9293 / LIU9293) · PyTorch image-to-token model params · needs about 0.5 GB of memory (estimate) · runs on nvidia, cpu · licence: other (see card) · released 2026-05 · active

- **What it does:** Reads cropped single-system images of rendered guitar tablature (Guitar Pro, alphaTab, MuseScore-style) into Tabbox tokens covering bars, durations, tuplets, tuning, capo and techniques. Has a Space demo.
- **Good at:** Clean digital tab renders.
- **Weak at:** Not a general OCR; photos and hand-drawn tab are out of scope.
- **What people say:** One thread asks about licence terms, since the page lists 'other' and no licence file is in the GitHub repo, and the maintainer says it can be used for side projects. The maintainer also notes the model is less accurate on arbitrary photos than on rendered PDF tabs.
- **Links:** [Hugging Face](https://huggingface.co/kk9293/guitar-tab-omr) · [Repo](https://github.com/LIU9293/guitar-tab-omr)
- **Discussion:** [1](https://huggingface.co/kk9293/guitar-tab-omr/discussions/1)
- **Popularity:** 10 GitHub stars · 3 Hugging Face likes · 67 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “Guitar Tab OMR is a PyTorch optical music recognition model for converting rendered guitar tablature system images into Tabbox guitar OMR tokens.” [source](https://huggingface.co/kk9293/guitar-tab-omr)
- **When to use it, from the project's page** (picked by a model, not rewritten): “The model is designed for cropped single-system guitar tablature images, especially digital score exports from Guitar Pro, alphaTab, MuseScore-style renderers, and similar notation tools.” [source](https://huggingface.co/kk9293/guitar-tab-omr)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “It is not intended as a general OCR model, a full score editor, or a reliable parser for arbitrary scanned sheet music.” “Training data is still biased toward clean digital exports.” “Some uncommon notation layouts, handwritten scans, dense multi-voice notation, and unusual renderer styles may degrade token quality.” [source](https://huggingface.co/kk9293/guitar-tab-omr)

### MT3

**neural-model** · by Google Magenta · T5-style transformer (not verified) params · memory need unknown · runs on nvidia, cpu · licence: Apache-2.0 · released 2021-11 · maintained

- **What it does:** Multi-task multitrack transcription that produces MIDI for several instruments from one recording.
- **Good at:** Multi-instrument transcription as a starting point before assigning guitar notes to frets.
- **Weak at:** Not guitar specific; T5X stack.
- **What people say:** One commenter calls MT3 a fantastic model. The comments are brief and give no further detail.
- **Links:** [Repo](https://github.com/magenta/mt3)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47722360)
- **Popularity:** 1,782 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “MT3 is a multi-instrument automatic music transcription model that uses the T5X framework.” [source](https://github.com/magenta/mt3)
- **Discussions that name it:** [1](https://github.com/magenta/mt3/issues/134) · [2](https://github.com/magenta/mt3/issues/117)

### PDF-to-GP5

**tool-app** · by community (F100Pilot) · needs about 1 GB of memory (estimate) · runs on cpu, browser · licence: MIT, reported (GitHub shows no SPDX id) · released 2026-09 · active

- **What it does:** Local app that converts guitar and bass tab PDFs or screenshots into Guitar Pro (.gp5) files and offers browser practice mode with a note highway.
- **Good at:** Getting tab PDFs into an editable format.
- **Weak at:** Reads written tab only, not audio.
- **What people say:** A macOS user reported conversion failing on every PDF and PNG they tried, with a traceback from the app's sandbox resource-limit code.
- **Links:** [Repo](https://github.com/F100Pilot/PDF-to-GP5)
- **Discussion:** [1](https://github.com/F100Pilot/PDF-to-GP5/issues/3)
- **Popularity:** 23 GitHub stars

### SynthTab

**neural-model** · by Yongyi Zang, Yi Zhong, Frank Cwitkowitz, Zhiyao Duan · TabCNN and TabCNNx4 baselines params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-NC-4.0 (non-commercial) · released 2023-02 · maintained

- **What it does:** Large synthesised guitar tablature dataset (close to 2 TB, acoustic and electric timbres) with a rendering pipeline and baseline models, built to ease the low-resource problem in tab transcription.
- **Good at:** Pre-training data for new tab models; rendering code is open.
- **Weak at:** Non-commercial; the full dataset is huge.
- **What people say:** A user reported that SynthTab's JAMS annotations use time values that look like milliseconds rather than the seconds the JAMS spec requires, and asked whether this is intended.
- **Links:** [Repo](https://github.com/yongyizang/SynthTab) · [Home](https://synthtab.dev/)
- **Discussion:** [1](https://github.com/yongyizang/SynthTab/issues/3)
- **Popularity:** 35 GitHub stars

### taBello

**tool-app** · by community (JackF007) · pipeline (Demucs, Basic Pitch style transcriber, hand-video analysis) params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: GPL-3.0 · released 2026-11 · active

- **What it does:** Offline desktop app that turns a recording (up to 15 minutes, audio or video) into guitar, bass or ukulele notation and tab, detects tempo, key, tuning and capo, can isolate an instrument from a band, can watch the hand in video, and exports Guitar Pro, MIDI or alphaTex.
- **Good at:** Full editor and practice loop with notes lit on the neck; no account or upload.
- **Weak at:** Public beta; solo recordings give the best results; Mac build still pending.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/JackF007/taBello)
- **Popularity:** 2 GitHub stars · licence on record: GPL-3.0

### TabSampler

**tool-app** · by community (Afillex) · pipeline over Basic Pitch params · needs about 2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2026-09 · active

- **What it does:** Local web app: audio to note events (Basic Pitch) to string and fret candidates to a probabilistic fingering decoder to tab, showing how sure it is of each note. Optional 193 KB clean-electric classifier, weights under CC BY 4.0; can separate guitar from a band with Demucs.
- **Good at:** Shows per-note confidence and playability-aware decoding; trained only on openly licensed data.
- **Weak at:** Solo recordings work best; very new.
- **What people say:** One user likes the idea and look of TabSampler but will only install browser extensions from source because of marketplace risks.
- **Links:** [Repo](https://github.com/Afillex/TabSampler)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48327148)
- **Popularity:** 6 GitHub stars · licence on record: MIT

### TuxGuitar and alphaTab

**tool-app** · by TuxGuitar project / CoderLine · needs about 0.5 GB of memory (estimate) · runs on cpu, browser · licence: open source (GitHub shows no SPDX id for either; check each repo) · released 2011 · active

- **What it does:** TuxGuitar is an open multitrack tablature editor and player in Java; alphaTab renders and plays Guitar Pro, MusicXML and alphaTex in the browser. Both are where machine-made tabs get cleaned up and shared.
- **Good at:** Editing, playback and rendering of tabs that other tools output.
- **Weak at:** Editors, not transcribers.
- **What people say:** Users run TuxGuitar to view and edit Guitar Pro tabs, but report that MusicXML export drops many notation symbols, which hampers importing into Rocksmith+ Workshop. Other reports include double-clicked files not opening on macOS and the Player dialog being truncated there.
- **Links:** [Repo](https://github.com/helge17/tuxguitar) · [Home](http://www.alphatab.net)
- **Discussion:** [1](https://github.com/helge17/tuxguitar/issues/289) · [2](https://github.com/helge17/tuxguitar/issues/99) · [3](https://github.com/helge17/tuxguitar/issues/361)
- **Popularity:** 1,671 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “TuxGuitar is an open source multitrack tablature editor and player written in Java.” [source](https://github.com/helge17/tuxguitar)

### FretNet

**neural-model** · by Frank Cwitkowitz et al. (University of Rochester) · small CNN params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022-12 · stale

- **What it does:** Polyphonic guitar tablature transcription with continuous-valued pitch contour streaming; code also covers an inhibition-based feasibility model.
- **Good at:** Research baseline that handles pitch bends.
- **Weak at:** No commits since 2023; GuitarSet-scale data.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/cwitkowitz/guitar-transcription-continuous) · [Paper](https://arxiv.org/abs/2212.03023)
- **Popularity:** 41 GitHub stars · licence on record: MIT

### TabCNN

**neural-model** · by Andrew Wiggins and Youngmoo Kim (weights on Zenodo) · 834K params · needs about 50 MB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-4.0 (Zenodo record for the trained weights) · released 2019 · stale

- **What it does:** Convolutional net that outputs, for every audio frame, six distributions over 21 fret classes (one per string). GGUF conversions run it in the CrispASR runtime; it emits scores, not a decided tab.
- **Good at:** The classic tiny baseline for guitar tab transcription; fast on any CPU.
- **Weak at:** No playability constraints or temporal model; argmax of the grid gives impossible fingerings; trained mainly on GuitarSet.
- **What people say:** The GGUF card warns explicitly that argmax over the grid ignores one note per string, fret range, capo and hand span, so a constrained decoder is required.
- **Links:** [Hugging Face](https://huggingface.co/cstr/tabcnn-GGUF)
- **Discussion:** [1](https://huggingface.co/cstr/tabcnn-GGUF)
- **Popularity:** 600 recent downloads · licence on record: cc-by-4.0

## Where to watch

- GuitarSet, GuitarSet-TECHS and SynthTab dataset pages
- ISMIR guitar transcription papers (Cwitkowitz, Zang)
- huggingface.co tag guitar-tab
- github.com/spotify/basic-pitch issues
- r/Guitar and r/guitarlessons threads on tab apps
