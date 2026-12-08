# Classic speech recognition (Kaldi-era)

*Family: [Classic CV, audio signal & search engines (pre-deep-learning)](README.md) · 29 entries · maturity: mature · researched 2026-12-02*

Turns speech into text with pre-transformer pipelines (acoustic model + pronunciation lexicon + n-gram language model + decoder graph) that run in tens of megabytes and let you change the vocabulary or grammar.

**Uses:** Fixed voice commands for home automation and kiosks; Offline dictation on a Raspberry Pi, phone or old laptop; Voice coding and accessibility with per-application command grammars; Forced alignment of known transcripts to audio for subtitles and phonetics research; Training a recogniser for a language or domain that big end-to-end models handle badly

## State of play

The practical centre of gravity is Vosk, which packages Kaldi-trained models behind a small API with a ~50 MB small model per language and bigger server models; PocketSphinx and Julius are the older, even smaller engines. Kaldi itself is still the toolkit behind most of this ecosystem (Vosk, Montreal Forced Aligner, Gentle, Speech-to-Phrase v1, kaldi-active-grammar) but its repository is in slow maintenance: recent traffic is build fixes for new compilers, CUDA and ROCm rather than new recipes. The research energy moved to next-gen Kaldi (k2, icefall, sherpa-onnx), which trains small Zipformer transducers that run on Cortex-A7-class boards, and to compact end-to-end models. The classic stack survives where you need a closed vocabulary or a runtime-editable grammar: Home Assistant moved its Speech-to-Phrase from Kaldi to a constrained CTC decoder in late 2026, which is a signal that even the niche is migrating. Mozilla DeepSpeech and Coqui STT, the first open end-to-end attempts, are discontinued. Open problems: no one maintains modern open Kaldi-style recipes for many languages, model licences vary wildly (Vosk lists Apache, AGPL, GPL, LGPL and non-commercial models side by side), and accuracy on noisy, accented or far-field audio is clearly below current Whisper-class models.

## What's still missing

No maintained, permissively licensed, modern Kaldi-style recipes for most languages; Vosk's best models are server-sized or restrictively licensed; keyword spotting and constrained-grammar recognisers with a friendly toolchain are mostly archived (voice2json). Community discussion (Reddit, Hacker News) was not searched this session because the web-search quota ran out. Second pass: web search quota was also exhausted, so only GitHub primary data (licences, dates, issues) was checked.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Dragonfly2 (and Caster)](#dragonfly2-and-caster) | library | 0.2 GB | ≤16 GB | cpu | LGPL-3.0 (Dragonfly); Caster licence not detected by GitHub | maintained |
| [Gentle](#gentle) | tool-app | 2 GB | ≤16 GB | cpu | MIT | maintained |
| [HTK (Hidden Markov Model Toolkit)](#htk-hidden-markov-model-toolkit) | library | 0.2 GB | ≤16 GB | cpu | Cambridge HTK licence: source is free to download after registration, but redistribution and commercial terms are restricted; not an OSI open-source licence. Not verified this session (the HTK site returned 503). | maintained |
| [icefall and k2 (next-gen Kaldi)](#icefall-and-k2-next-gen-kaldi) | library | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [Julius](#julius) | library | 0.5 GB | ≤16 GB | cpu, phone | BSD-3-Clause | maintained |
| [Kaldi](#kaldi) | library | 0.5 GB | ≤16 GB | cpu, nvidia, amd, phone, browser | Apache-2.0 (per COPYING) | maintained |
| [kaldi-active-grammar](#kaldi-active-grammar) | library | 1 GB | ≤16 GB | cpu | AGPL-3.0 | active |
| [kaldi-gstreamer-server and PyKaldi](#kaldi-gstreamer-server-and-pykaldi) | library | 1 GB | ≤16 GB | cpu | BSD-2-Clause (kaldi-gstreamer-server); Apache-2.0 (PyKaldi) | maintained |
| [KenLM](#kenlm) | library | 1 GB | ≤16 GB | cpu | LGPL-2.1 (GitHub does not auto-detect; check the repo) | maintained |
| [Montreal Forced Aligner (MFA)](#montreal-forced-aligner-mfa) | tool-app | 2 GB | ≤16 GB | cpu | MIT | active |
| [OpenFst](#openfst) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [PocketSphinx](#pocketsphinx) | library | 0.1 GB | ≤16 GB | cpu, phone, mcu | BSD-style (CMU licence; see the repo LICENSE, GitHub shows no SPDX id) | active |
| [Praat](#praat) | tool-app | 0.1 GB | ≤16 GB | cpu, apple | GPL-3.0 | active |
| [sherpa-onnx](#sherpa-onnx) | library | 0.2 GB | ≤16 GB | cpu, nvidia, phone, browser, mcu, npu | Apache-2.0 | active |
| [Speech-to-Phrase](#speech-to-phrase) | tool-app | 1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [SphinxTrain and CMUdict](#sphinxtrain-and-cmudict) | library | 1 GB | ≤16 GB | cpu | BSD-style (see repo LICENSE files; GitHub shows no SPDX id) | maintained |
| [Talon Voice](#talon-voice) | tool-app | 0.5 GB | ≤16 GB | cpu | Proprietary freeware under an EULA; extra features and better support sold through the Talon+ Patreon tier. Not open source. | active |
| [Vosk (vosk-api)](#vosk-vosk-api) | library | 0.3 GB | ≤16 GB | cpu, phone, apple | Apache-2.0 | active |
| [Vosk models (small and big, 20+ languages)](#vosk-models-small-and-big-20-languages) | neural-model | 0.3 GB | ≤16 GB | cpu, phone, apple | Mostly Apache-2.0, but per model: some are AGPL, GPL-3.0, LGPL-3.0, MIT or CC-BY-NC-SA (non-commercial). Check each model. | maintained |
| [Vosk Server](#vosk-server) | library | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [WeNet](#wenet) | library | 0.5 GB | ≤16 GB | cpu, nvidia, phone | Apache-2.0 | active |
| [aeneas](#aeneas) | classical-method | 0.2 GB | ≤16 GB | cpu | AGPL-3.0 | stale |
| [Allosaurus](#allosaurus) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | GPL-3.0 | stale |
| [Coqui STT](#coqui-stt) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, phone | MPL-2.0 | stale |
| [Mozilla DeepSpeech](#mozilla-deepspeech) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, phone | MPL-2.0 | superseded |
| [Sphinx4](#sphinx4) | library | 0.5 GB | ≤16 GB | cpu | BSD-style (see repo LICENSE; GitHub shows no SPDX id) | stale |
| [SRILM](#srilm) | library | 0.2 GB | ≤16 GB | cpu | SRILM research licence: free for non-profit research, commercial use needs a paid licence | stale |
| [voice2json and Rhasspy 3](#voice2json-and-rhasspy-3) | tool-app | 0.5 GB | ≤16 GB | cpu | MIT | superseded |
| [wav2letter / Flashlight ASR recipes](#wav2letter--flashlight-asr-recipes) | library | ? | ? | cpu, nvidia | BSD (wav2letter++ licence file) | stale |

## Entries

### Dragonfly2 (and Caster)

**library** · by dictation-toolbox (community) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: LGPL-3.0 (Dragonfly); Caster licence not detected by GitHub · released unknown · maintained

- **What it does:** Python framework that treats voice commands and grammars as Python objects and plugs into several engines: Dragon NaturallySpeaking (proprietary), Windows Speech Recognition, Kaldi and CMU PocketSphinx. Caster is a Dragonfly-based voice programming and accessibility toolkit.
- **Good at:** Programming and controlling a desktop by voice with a fully open engine behind it (Kaldi or PocketSphinx).
- **Weak at:** On Linux it needs X11; under Wayland the input-action, application-context and Window classes do not work; 1.0.0 is still at release-candidate stage.
- **What people say:** Used as a Python framework for voice-coding grammars, with Caster built on top of it. Kaldi backend reports include a macOS segfault when running Caster, Dragonfly and Kaldi together, and held-key actions sometimes typing a plain key on Windows.
- **Links:** [Repo](https://github.com/dictation-toolbox/dragonfly)
- **Discussion:** [1](https://github.com/dictation-toolbox/dragonfly/issues/286) · [2](https://github.com/dictation-toolbox/dragonfly/issues/182) · [3](https://github.com/dictation-toolbox/dragonfly/pull/78)
- **Popularity:** 418 GitHub stars · licence on record: LGPL-3.0
- **Discussions that name it:** [1](https://github.com/dictation-toolbox/dragonfly/pull/326)

### Gentle

**tool-app** · by community (originally Robert Ochshorn) · needs about 2 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · maintained

- **What it does:** Forced aligner built on Kaldi with a simple web and API front-end for aligning English text to audio.
- **Good at:** Quick English alignment with a friendly interface and a Docker route.
- **Weak at:** English-focused; the repo has been moved between owners, so check which fork you install.
- **What people say:** Complaints are mostly install and runtime problems: a missing ext/m3 file, a macOS DMG that does nothing when opened, server mode stalling partway through longer files, permission errors on Cygwin, and a source install on Ubuntu 18.04 that never produces a makefile. Users also ask for non-English language support.
- **Links:** [Repo](https://github.com/strob/gentle)
- **Discussion:** [1](https://github.com/strob/gentle/issues/187) · [2](https://github.com/strob/gentle/issues/141) · [3](https://github.com/strob/gentle/issues/186) · [4](https://github.com/strob/gentle/issues/178) · [5](https://github.com/strob/gentle/issues/249)
- **Popularity:** 1,711 GitHub stars · licence on record: MIT

### HTK (Hidden Markov Model Toolkit)

**library** · by Cambridge University Engineering Department · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: Cambridge HTK licence: source is free to download after registration, but redistribution and commercial terms are restricted; not an OSI open-source licence. Not verified this session (the HTK site returned 503). · released unknown · maintained

- **What it does:** The classic toolkit for building HMM-based speech recognisers that defined the pre-Kaldi era; Julius and many models and file formats descend from it.
- **Good at:** Textbook-style training of HMM-GMM systems; large legacy of tutorials and compatible model formats.
- **Weak at:** Restrictive licence and a dated toolchain; superseded in practice by Kaldi.
- **Links:** [Home](https://htk.eng.cam.ac.uk/)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9025289) · [2](https://news.ycombinator.com/item?id=7788303)

### icefall and k2 (next-gen Kaldi)

**library** · by k2-fsa (Xiaomi Next-gen Kaldi team) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2021 · active

- **What it does:** k2 is a differentiable FSA/FST library for PyTorch; icefall is the recipe collection built on it and Lhotse, covering about twenty corpora with CTC, MMI and transducer models (TDNN-LSTM, Conformer, Zipformer) and some TTS recipes, with export to ONNX, TorchScript and ncnn.
- **Good at:** Training small, efficient streaming Zipformer transducers and deploying them with sherpa; the active successor to Kaldi's research role.
- **Weak at:** Training the larger recipes needs real GPUs (multi-V100 or A100 runs in the README); not a drop-in for old Kaldi recipes.
- **What people say:** Users report GPU memory problems in decoding, with CUDA out-of-memory errors that persisted after lowering max-duration on a V100. Another contributor reports that one epoch of a recipe on two V100s took about two days, far slower than a comparable ESPnet setup. The project keeps adding corpus recipes, though one bilingual Japanese/English model was reported to perform worse on English.
- **Links:** [Repo](https://github.com/k2-fsa/icefall) · [Home](https://github.com/k2-fsa/k2)
- **Discussion:** [1](https://github.com/k2-fsa/icefall/issues/70) · [2](https://github.com/k2-fsa/icefall/pull/396) · [3](https://github.com/k2-fsa/icefall/pull/2015)
- **Popularity:** 1,531 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44623299) · [2](https://news.ycombinator.com/item?id=34035936)

### Julius

**library** · by Kawahara Lab (Kyoto University) and Nagoya Institute of Technology · needs about 0.5 GB of memory (estimate) · runs on cpu, phone · licence: BSD-3-Clause · released 1997 · maintained

- **What it does:** Small-footprint large-vocabulary decoder using word n-grams and context-dependent HMMs, with a two-pass tree-trellis search; also does grammar-based and isolated-word recognition and supports DNN-based decoding. Standard model formats from HTK and SRILM.
- **Good at:** Japanese dictation (a Japanese dictation kit with a 60k-word 3-gram LM and GMM/DNN acoustic models is provided); grammar-based command recognition; real-time on very small machines.
- **Weak at:** No ready-made English model in the project; models are user-contributed (VoxForge, JuliusModels); latest release is 4.6 from September 2020; docs migration to markdown is unfinished.
- **What people say:** One report describes Julius 4.4 failing to configure on a Raspberry Pi 2 under Raspbian because its SIMD AVX check did not pass.
- **Links:** [Repo](https://github.com/julius-speech/julius)
- **Discussion:** [1](https://github.com/julius-speech/julius/issues/40)
- **Popularity:** 1,942 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/julius-speech/julius/issues/149) · [2](https://github.com/julius-speech/julius/issues/125)

### Kaldi

**library** · by Kaldi community (Johns Hopkins, Daniel Povey and others) · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, phone, browser · licence: Apache-2.0 (per COPYING) · released 2011 · maintained

- **What it does:** The reference C++ speech-recognition toolkit: HMM-GMM and nnet3/chain neural acoustic models, WFST decoding, i-vectors and x-vectors, and recipes for dozens of corpora. Cross-compiles to Android and WebAssembly.
- **Good at:** Exact control over every stage; well-understood recipes; the base for Vosk, Montreal Forced Aligner, Gentle, kaldi-active-grammar and many research systems; decoding graphs run on plain CPUs.
- **Weak at:** Steep learning curve (shell-script recipes, OpenFst and BLAS builds); no new modern architectures; new development has moved to k2/icefall; the public repo mostly gets build-system and compiler-compatibility fixes now.
- **What people say:** The most-discussed issues are about the build system, official Docker images, macOS build failures and ML platform support. A long-running 'Versioning' thread and recent open PRs for CUDA 13, ROCm 7 and OpenFst 1.8.4 show a small group keeping it compiling rather than extending it.
- **Links:** [Repo](https://github.com/kaldi-asr/kaldi) · [Home](https://kaldi-asr.org)
- **Discussion:** [1](https://github.com/kaldi-asr/kaldi/issues/3086) · [2](https://github.com/kaldi-asr/kaldi/issues/3284) · [3](https://github.com/kaldi-asr/kaldi/issues/4981) · [4](https://github.com/kaldi-asr/kaldi/pull/4987)
- **Popularity:** 15,518 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9159492) · [2](https://news.ycombinator.com/item?id=9024700) · [3](https://news.ycombinator.com/item?id=8770787) · [4](https://news.ycombinator.com/item?id=9160070)

### kaldi-active-grammar

**library** · by daanzu (community) · needs about 1 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 · released unknown · active

- **What it does:** Python package that lets Kaldi decode with grammars that can be switched active or inactive at decode time (no huge up-front graph compile), built for context-based command-and-control in the Dragonfly voice-coding framework.
- **Good at:** Per-application command grammars with fast switching; personal models can be trained or fine-tuned with the companion training scripts and models.
- **Weak at:** AGPL licence; small-maintainer project; the companion training repo (kaldi_ag_training) has had no commits since January 2022.
- **What people say:** Used for command-and-control grammars with Dragonfly and Caster. Reports include Kaldi stalling and no longer accepting speech with a moderately complex Caster grammar, and a 2.0.0 build crashing with Illegal instruction on Linux where 1.8.0 did not. People also ask how to fine-tune the models and whether it runs on ARM Raspberry Pi boards.
- **Links:** [Repo](https://github.com/daanzu/kaldi-active-grammar)
- **Discussion:** [1](https://github.com/daanzu/kaldi-active-grammar/issues/22) · [2](https://github.com/daanzu/kaldi-active-grammar/issues/50) · [3](https://github.com/daanzu/kaldi-active-grammar/issues/33) · [4](https://github.com/daanzu/kaldi-active-grammar/issues/24)
- **Popularity:** 349 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=30123886) · [2](https://news.ycombinator.com/item?id=32954697) · [3](https://news.ycombinator.com/item?id=30126071)

### kaldi-gstreamer-server and PyKaldi

**library** · by Tanel Alumae; PyKaldi contributors · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-2-Clause (kaldi-gstreamer-server); Apache-2.0 (PyKaldi) · released unknown · maintained

- **What it does:** kaldi-gstreamer-server is a real-time full-duplex ASR server on Kaldi and GStreamer; PyKaldi is a Python wrapper that exposes Kaldi's C++ classes.
- **Good at:** Embedding Kaldi in Python pipelines (PyKaldi) or serving it over websockets (the server).
- **Weak at:** Superseded for serving by Vosk Server; PyKaldi installs depend on a matching Kaldi build; the server's last commit was mid-2024.
- **What people say:** Mostly install friction: building the _clif and kaldi shared libraries failed when packaging a wheel and during setup.py install, and CentOS needed cmake3 instead of cmake. One user asked how to run a pretrained Zamia model from Python.
- **Links:** [Repo](https://github.com/pykaldi/pykaldi)
- **Discussion:** [1](https://github.com/pykaldi/pykaldi/issues/72) · [2](https://github.com/pykaldi/pykaldi/issues/84) · [3](https://github.com/pykaldi/pykaldi/issues/46) · [4](https://github.com/pykaldi/pykaldi/issues/79)
- **Popularity:** 1,037 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/pykaldi/pykaldi/pull/22)

### KenLM

**library** · by Kenneth Heafield · needs about 1 GB of memory (estimate) · runs on cpu · licence: LGPL-2.1 (GitHub does not auto-detect; check the repo) · released unknown · maintained

- **What it does:** Fast, memory-efficient n-gram language model library that many ASR decoders (including CTC beam-search decoders) use to bias output towards likely word sequences.
- **Good at:** Compact binary n-gram models that load quickly and query fast; the standard way to add a domain language model to an acoustic model.
- **Weak at:** Plain n-gram statistics only; last repo push March 2025.
- **What people say:** Praised for speed and for training on a CPU; one commenter says KenLM language models for speech recognition are trained on disk with CPU on a modest server. Critics note it is a purely statistical n-gram model that transformer-style models beat on noisy text. Building it from source on macOS has been fiddly for some users.
- **Links:** [Repo](https://github.com/kpu/kenlm)
- **Discussion:** [1](https://news.ycombinator.com/item?id=31166239) · [2](https://news.ycombinator.com/item?id=31306726) · [3](https://github.com/kpu/kenlm/issues/35)
- **Popularity:** 2,826 GitHub stars
- **Discussions that name it:** [1](https://github.com/kpu/kenlm/issues/421) · [2](https://github.com/kpu/kenlm/issues/107) · [3](https://github.com/kpu/kenlm/issues/430)

### Montreal Forced Aligner (MFA)

**tool-app** · by Montreal Corpus Tools · needs about 2 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · active

- **What it does:** Command-line forced aligner built on Kaldi: given audio and its transcript it returns word and phone boundaries, with pretrained acoustic models and dictionaries for many languages and the ability to train your own.
- **Good at:** Phonetics research, subtitle timing and speech dataset preparation; conda-forge install; pretrained models in many languages via a separate models repo.
- **Weak at:** Needs the transcript; heavy conda environment; the 1.x versions are legacy and the README tells users to move to 3.x.
- **What people say:** One user who trained a custom acoustic model reports alignments that are mostly excellent, including pauses, with a bad result on one file that had leading silence. Other reports are about setup and runtime bugs: a DLL load failure for _kalpy on Windows, missing database tables when using the japanese_mfa models, and a multiprocessing error on a two-speaker recording.
- **Links:** [Repo](https://github.com/MontrealCorpusTools/Montreal-Forced-Aligner)
- **Discussion:** [1](https://github.com/MontrealCorpusTools/Montreal-Forced-Aligner/issues/386) · [2](https://github.com/MontrealCorpusTools/Montreal-Forced-Aligner/issues/731) · [3](https://github.com/MontrealCorpusTools/Montreal-Forced-Aligner/issues/548) · [4](https://github.com/MontrealCorpusTools/Montreal-Forced-Aligner/issues/590)
- **Popularity:** 1,922 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Montreal Forced Aligner: trainable text-speech alignment using Kaldi.” [source](https://github.com/MontrealCorpusTools/Montreal-Forced-Aligner)

### OpenFst

**library** · by Google / community · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2007 · maintained

- **What it does:** C++ library for weighted finite-state transducers, the graph machinery under Kaldi decoders, lexicon and grammar compilation.
- **Good at:** Composing lexicons, grammars and language models into decoding graphs; very stable.
- **Weak at:** Not a recogniser on its own; steep learning curve and C++ only (Pynini wraps it).
- **Research note (no link, unverified):** Treated as plumbing: people meet it when a Kaldi or Vosk graph build fails, not by choice.
- **Links:** [Home](https://www.openfst.org/)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42980355) · [2](https://news.ycombinator.com/item?id=42976035)

### PocketSphinx

**library** · by Carnegie Mellon University (CMUSphinx) · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, mcu · licence: BSD-style (CMU licence; see the repo LICENSE, GitHub shows no SPDX id) · released unknown · active

- **What it does:** Small speaker-independent continuous speech recognizer in C with Python bindings; supports keyword spotting, JSGF grammars and an alignment mode. The README calls its algorithms old but 'still useful' because of compactness and efficiency. Version 5.1.1 uses CMake and no longer needs SphinxBase.
- **Good at:** Tiny memory and CPU use; wake-word and keyword spotting; grammar-constrained command recognition; runs on boards where Kaldi will not build.
- **Weak at:** Low open-vocabulary accuracy compared with Vosk or any modern model; JSGF and timestamp behaviour has been a source of confusion; install on small ARM boards can fail.
- **What people say:** Top issues cover install failures (Raspberry Pi Zero 2 W), missing hello-world documentation, JSGF grammars not behaving as expected, wrong timestamps and 'failed to reach final state in alignment'. One old tutorial comparison summarised it as less accurate than Vosk but lighter on memory.
- **Links:** [Repo](https://github.com/cmusphinx/pocketsphinx)
- **Discussion:** [1](https://github.com/cmusphinx/pocketsphinx/issues?q=is%3Aissue+sort%3Acomments-desc)
- **Popularity:** 4,354 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9660617) · [2](https://github.com/cmusphinx/pocketsphinx/issues/277) · [3](https://github.com/cmusphinx/pocketsphinx/issues/275) · [4](https://github.com/cmusphinx/pocketsphinx/issues/57)

### Praat

**tool-app** · by Paul Boersma and David Weenink (Univ. of Amsterdam) · needs about 0.1 GB of memory (estimate) · runs on cpu, apple · licence: GPL-3.0 · released 1993 · active

- **What it does:** Desktop program for analysing, annotating and synthesising speech: pitch, formants, spectrograms and TextGrid annotation, with its own scripting language.
- **Good at:** Phonetic measurement and annotation; TextGrid files are the lingua franca of forced aligners such as MFA.
- **Weak at:** Dated interface and idiosyncratic scripting; not a recogniser.
- **What people say:** Linguists still treat it as the standard tool for spectrograms and phonetic analysis, and one commenter says it still has much the same interface it had about 20 years ago. A research team used its signal processing through an API to extract prosody features. Users have asked for a C library interface.
- **Links:** [Repo](https://github.com/praat/praat.github.io) · [Home](https://www.fon.hum.uva.nl/praat/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50160328) · [2](https://news.ycombinator.com/item?id=46834426) · [3](https://news.ycombinator.com/item?id=5889033) · [4](https://github.com/praat/praat.github.io/issues/229)
- **Popularity:** 2,041 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Praat is a speech analysis tool used for doing phonetics by computer.” “Praat can analyse, synthesize, and manipulate speech, and create high-quality pictures for your publications.” “Praat allows you to analyze different aspects of speech including pitch, formant, intensity, and voice quality.” [source](https://github.com/praat/praat.github.io)

### sherpa-onnx

**library** · by k2-fsa (Next-gen Kaldi) · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, phone, browser, mcu, npu · licence: Apache-2.0 · released 2022 · active

- **What it does:** Runtime that runs speech-to-text, TTS, diarization, VAD, enhancement and source separation locally with onnxruntime. Supports streaming Zipformer transducers, Paraformer, CTC, NeMo Parakeet, Whisper, Moonshine and SenseVoice, with 12 language bindings.
- **Good at:** Deploying small streaming recognisers on x86, arm32/arm64, RISC-V, Android, iOS, WebAssembly, and NPUs (Rockchip, Qualcomm, Ascend, Axera, OpenVINO). The README names a 20M-parameter English and a 14M Chinese streaming Zipformer as suitable for a Cortex-A7 CPU.
- **Weak at:** Per-model licences are not stated in the main README; no bare microcontroller target is listed, only Linux-class boards.
- **What people say:** Used for offline on-device speech recognition, for example cross-compiling it for an RK3568 embedded Linux board to run SenseVoice-small locally. Recent pull requests add TTS and speech denoiser support.
- **Links:** [Repo](https://github.com/k2-fsa/sherpa-onnx)
- **Discussion:** [1](https://github.com/k2-fsa/sherpa-onnx/issues/1430) · [2](https://github.com/k2-fsa/sherpa-onnx/pull/3276)
- **Popularity:** 16,401 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50287289)

### Speech-to-Phrase

**tool-app** · by Open Home Foundation (Home Assistant voice team) · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2025 · active

- **What it does:** A fast local speech-to-text system that does not transcribe freely but picks which of the known phrases was said, built from sentence templates plus your Home Assistant device, area and floor names. Version 1.4.3 (Kaldi-based, 21 languages) lives in the old repo; development has moved to OHF-Voice/apps as a rewrite with a constrained CTC decoder, sentences taken from home-assistant-intents, and a web UI to pick which commands to recognise.
- **Good at:** Reliable recognition of a limited set of smart-home commands on low-power hardware; personalised to your entity names; many languages.
- **Weak at:** Not general speech recognition; new sentences and languages now go to home-assistant/intents; the rewrite currently serves only some languages (ca, cs, de, en, es, fr, it, nl) with the rest waiting for sentences or models.
- **What people say:** The repo's own banner explains the move away from Kaldi and tracks per-language status in an issue; this is a live example of the classic-ASR niche shrinking to closed-vocabulary command use.
- **Links:** [Repo](https://github.com/OHF-Voice/speech-to-phrase) · [Home](https://github.com/OHF-Voice/apps/tree/main/speech-to-phrase)
- **Discussion:** [1](https://github.com/OHF-Voice/speech-to-phrase/issues/149)
- **Popularity:** 364 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50013475) · [2](https://github.com/OHF-Voice/speech-to-phrase/issues/125)

### SphinxTrain and CMUdict

**library** · by Carnegie Mellon University (CMUSphinx) · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-style (see repo LICENSE files; GitHub shows no SPDX id) · released unknown · maintained

- **What it does:** SphinxTrain trains CMU Sphinx acoustic models; CMUdict is the long-used English pronunciation lexicon that most Kaldi-era recipes start from.
- **Good at:** Training small acoustic models from your own data; supplying pronunciations for English word lists.
- **Weak at:** Training pipeline is dated compared with Kaldi or icefall; lexicon covers English only.
- **What people say:** Reports are mostly about building from source: a makefile error on Ubuntu when the libsphinxbase library is missing, the sphinx3_align binary not being built for forced alignment, a segfault in the map_adapt adaptation tool, and a failed build on Raspberry Pi 2.
- **Links:** [Repo](https://github.com/cmusphinx/sphinxtrain)
- **Discussion:** [1](https://github.com/cmusphinx/sphinxtrain/issues/2) · [2](https://github.com/cmusphinx/sphinxtrain/issues/13) · [3](https://github.com/cmusphinx/sphinxtrain/issues/6) · [4](https://github.com/cmusphinx/sphinxtrain/issues/7)
- **Popularity:** 188 GitHub stars
- **Discussions that name it:** [1](https://github.com/cmusphinx/sphinxtrain/pull/25) · [2](https://github.com/cmusphinx/sphinxtrain/pull/21)

### Talon Voice

**tool-app** · by Talon (Ryan Hileman) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Proprietary freeware under an EULA; extra features and better support sold through the Talon+ Patreon tier. Not open source. · released unknown · active

- **What it does:** Hands-free input tool for macOS, Windows and Linux (X11): voice commands and dictation, mouse control by head movement, pop and hiss sounds for click and scroll, and user commands in .talon files.
- **Good at:** Voice coding and accessibility with a large community command set.
- **Weak at:** Closed source; the project page does not say whether recognition runs locally or which engine it uses, and only X11 is listed on Linux.
- **Research note (no link, unverified):** Commonly named in voice-coding discussions alongside Dragonfly and Caster; the GitHub repo is only an issue tracker. Included because people widely use it, not because it fits the open-source rule.
- **Links:** [Home](https://talonvoice.com/)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50343280) · [2](https://news.ycombinator.com/item?id=49986831) · [3](https://news.ycombinator.com/item?id=49004770) · [4](https://news.ycombinator.com/item?id=48966765) · [5](https://news.ycombinator.com/item?id=47372417)

### Vosk (vosk-api)

**library** · by Alpha Cephei · needs about 0.3 GB of memory (estimate) · runs on cpu, phone, apple · licence: Apache-2.0 · released unknown · active

- **What it does:** Offline streaming speech-recognition API built on Kaldi, with bindings for Python, Java, Node.js, C#, C++, Rust, Go and others, for Android, iOS, Raspberry Pi and servers. Its selling point is small models, a zero-latency streaming interface, speaker identification and a reconfigurable vocabulary.
- **Good at:** Easy install and API across many languages and platforms; small models for roughly twenty languages; runs on a Pi or phone; speaker ID add-on model.
- **Weak at:** Accuracy trails current end-to-end models on noisy or accented audio; background noise can come out as phantom words; fine-tuning or training custom models is a Kaldi-expert job; latest GitHub release tag is from 2024 even though the repo is still being committed to.
- **What people say:** The most-commented issues on the tracker are about getting bindings working (C#, React Native, Unity, Node.js, Go on Windows), microphone sensitivity and latency, background noise being transcribed as text, requests for domain-specific grammars, and for a fine-tuning script that has been open for years. Users treat it as the default 'works on a Pi' option and file build problems on Windows and Apple Silicon more often than accuracy complaints.
- **Links:** [Repo](https://github.com/alphacep/vosk-api) · [Home](https://alphacephei.com/vosk/)
- **Discussion:** [1](https://github.com/alphacep/vosk-api/issues?q=is%3Aissue+sort%3Acomments-desc) · [2](https://github.com/alphacep/vosk-api/issues/74) · [3](https://github.com/alphacep/vosk-api/issues/185)
- **Popularity:** 15,302 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Vosk is an offline open source speech recognition toolkit.” [source](https://github.com/alphacep/vosk-api)
- **Discussions that name it:** [1](https://github.com/alphacep/vosk-api/pull/851) · [2](https://github.com/alphacep/vosk-api/issues/438) · [3](https://github.com/alphacep/vosk-api/issues/325)

### Vosk models (small and big, 20+ languages)

**neural-model** · by Alpha Cephei and community contributors · n/a (Kaldi chain/nnet3 models; ~40-50 MB small, ~1-2 GB big) params · needs about 0.3 GB of memory (estimate) · runs on cpu, phone, apple · licence: Mostly Apache-2.0, but per model: some are AGPL, GPL-3.0, LGPL-3.0, MIT or CC-BY-NC-SA (non-commercial). Check each model. · released unknown · maintained

- **What it does:** The actual acoustic/language models Vosk loads: a roughly 40-50 MB 'small' model per language (the page says about 300 MB of RAM at runtime, with dynamic vocabulary) and 'big' server models that the page says can need up to 16 GB. Also a 13 MB speaker-identification model and punctuation/casing add-ons.
- **Good at:** Covers many languages including smaller ones (Esperanto, Breton, Kazakh, Georgian, Tajik, Telugu, Ukrainian); some 'lgraph' big models allow a dynamic graph in about 100-300 MB; small models are fast on phones and Pis.
- **Weak at:** Licences are a patchwork and some good models are non-commercial or copyleft; big models are static and heavy; small models are noticeably less accurate than big ones; some entries are marked older or not recommended on the page itself.
- **What people say:** Issue-tracker threads ask for a smaller or faster large model (a Hindi full model latency thread is still open) and for how to retrain or fine-tune. Practitioners pick the small model for devices and the 'lgraph' variant when they need a custom vocabulary without a full rebuild.
- **Links:** [Hugging Face](https://huggingface.co/alphacep/vosk-model-small-streaming-ru) · [Repo](https://github.com/alphacep/vosk-api) · [Home](https://alphacephei.com/vosk/models)
- **Discussion:** [1](https://github.com/alphacep/vosk-api/issues?q=is%3Aissue+sort%3Acomments-desc) · [2](https://github.com/alphacep/vosk-api/issues/1297)
- **Popularity:** 15,302 GitHub stars · 12 Hugging Face likes · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46739562) · [2](https://github.com/alphacep/vosk-api/issues/438) · [3](https://github.com/alphacep/vosk-api/issues/325) · [4](https://github.com/alphacep/vosk-api/issues/154) · [5](https://github.com/alphacep/vosk-api/issues/74)

### Vosk Server

**library** · by Alpha Cephei · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released unknown · maintained

- **What it does:** WebSocket, gRPC and WebRTC speech-recognition server wrapping Vosk and Kaldi, so one box can serve many clients over the network.
- **Good at:** Drop-in self-hosted streaming ASR endpoint with a Docker route; pairs with Vosk's small or big models.
- **Weak at:** Thin project: last commits are from mid-2025, and it inherits all Vosk model limits (no modern punctuation by default, noisy audio).
- **What people say:** Issues on the main Vosk tracker show people deploying it behind MRCP and on cloud VMs; most questions are deployment plumbing, not recognition quality.
- **Links:** [Repo](https://github.com/alphacep/vosk-server)
- **Discussion:** [1](https://github.com/alphacep/vosk-api/issues?q=is%3Aissue+sort%3Acomments-desc)
- **Popularity:** 1,262 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/alphacep/vosk-server/issues/44) · [2](https://github.com/alphacep/vosk-server/issues/89) · [3](https://github.com/alphacep/vosk-server/issues/77) · [4](https://github.com/alphacep/vosk-server/issues/82) · [5](https://github.com/alphacep/vosk-server/issues/9) · [6](https://news.ycombinator.com/item?id=25103114)

### WeNet

**library** · by WeNet community · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: Apache-2.0 · released 2020 · active

- **What it does:** Production-first end-to-end speech recognition toolkit (U2-style CTC/attention models) with streaming and non-streaming modes and on-device runtimes.
- **Good at:** Getting a trained E2E model into production on servers or phones with small runtimes.
- **Weak at:** It is end-to-end rather than Kaldi-style; arguably outside this category and overlaps with the modern speech category.
- **What people say:** A pull request adds contextual biasing by freezing the pretrained model and training only the biasing parameters; its description notes that enabling dynamic chunk during this fine-tuning reduces the biasing effect.
- **Links:** [Repo](https://github.com/wenet-e2e/wenet)
- **Discussion:** [1](https://github.com/wenet-e2e/wenet/pull/1982)
- **Popularity:** 5,261 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/wenet-e2e/wenet/pull/1549) · [2](https://github.com/wenet-e2e/wenet/pull/2412)

### aeneas

**classical-method** · by ReadBeyond (Alberto Pettarin) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 · released 2017 · stale

- **What it does:** Python/C library and command-line tool that aligns text to audio with MFCC features and dynamic time warping against synthetic speech (default eSpeak), outputting SRT, WebVTT, SMIL, JSON and other sync maps; confirmed on 38 languages.
- **Good at:** No acoustic model to train; works for any language eSpeak can read; light on CPU and RAM; good for audiobook-to-text sync.
- **Weak at:** Coarser alignment than Kaldi-based aligners; AGPL; latest listed version 1.7.3 is from March 2017; Python 2.7/3.5-era packaging.
- **Research note (no link, unverified):** Still the go-to non-neural aligner for EPUB3 and audiobook workflows according to its README audience; the repo shows about 2.9k stars and many open issues.
- **Links:** [Repo](https://github.com/ReadBeyond/aeneas)
- **Popularity:** 2,881 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://github.com/readbeyond/aeneas/issues/20) · [2](https://github.com/readbeyond/aeneas/pull/90) · [3](https://github.com/readbeyond/aeneas/pull/245)

### Allosaurus

**neural-model** · by Xinjian Li (CMU) · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: GPL-3.0 · released 2020-02 · stale

- **What it does:** Pretrained universal phone recogniser that outputs phones (not words) for audio in more than 2000 languages.
- **Good at:** Phonetic transcription for languages with no ASR model; field linguistics and pronunciation work.
- **Weak at:** Phone-level output is noisy; fixed phone duration output reported; last code push 2024; GPL-3.
- **What people say:** Issues show linguists asking how to prepare audio for best results and how to fine-tune, plus a report that phone duration is always the same constant.
- **Links:** [Repo](https://github.com/xinjli/allosaurus)
- **Discussion:** [1](https://github.com/xinjli/allosaurus/issues/50) · [2](https://github.com/xinjli/allosaurus/issues/38)
- **Popularity:** 758 GitHub stars · licence on record: GPL-3.0

### Coqui STT

**neural-model** · by Coqui · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: MPL-2.0 · released 2021 · stale

- **What it does:** DeepSpeech continuation with a training pipeline, streaming inference, multiple transcript candidates with confidences, a small-footprint acoustic model and multi-language bindings.
- **Good at:** Small streaming models and models still downloadable from the coqui-ai/STT-models releases.
- **Weak at:** The repo says it is no longer actively maintained and the hosted model zoo was shut down; the maintainers point people to Whisper.
- **Research note (no link, unverified):** Mentioned mostly as a cautionary tale after the company wound down.
- **Links:** [Repo](https://github.com/coqui-ai/STT)
- **Popularity:** 2,603 GitHub stars · licence on record: MPL-2.0

### Mozilla DeepSpeech

**neural-model** · by Mozilla · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: MPL-2.0 · released 2017 · superseded

- **What it does:** Offline TensorFlow-based end-to-end speech-to-text engine based on Baidu's Deep Speech paper, once pitched as running in real time from a Raspberry Pi 4 up to GPU servers.
- **Good at:** Historically a simple offline engine with a Raspberry Pi path.
- **Weak at:** Discontinued: the repo was archived on 19 June 2025 and is read-only.
- **Research note (no link, unverified):** Its fall-off is the reason people moved to Vosk, then to Whisper-class models.
- **Links:** [Repo](https://github.com/mozilla/DeepSpeech)
- **Popularity:** 26,767 GitHub stars · licence on record: MPL-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “DeepSpeech is an open-source Speech-To-Text engine, using a model trained by machine learning techniques based on Baidu's Deep Speech research paper _.” [source](https://github.com/mozilla/DeepSpeech)

### Sphinx4

**library** · by Carnegie Mellon University (CMUSphinx) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: BSD-style (see repo LICENSE; GitHub shows no SPDX id) · released unknown · stale

- **What it does:** Pure-Java speech recognition library from the same CMUSphinx family, useful when you need a JVM-only recogniser.
- **Good at:** No native dependencies; embeddable in Java applications.
- **Weak at:** Last commit October 2022; open-vocabulary accuracy is far behind current options.
- **Research note (no link, unverified):** Mentioned in older toolkit roundups as the Java option; no recent community activity was found this session.
- **Links:** [Repo](https://github.com/cmusphinx/sphinx4)
- **Popularity:** 1,438 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=7548960) · [2](https://news.ycombinator.com/item?id=50012981) · [3](https://github.com/cmusphinx/sphinx4/issues/26) · [4](https://github.com/cmusphinx/sphinx4/pull/47) · [5](https://github.com/cmusphinx/sphinx4/issues/43)

### SRILM

**library** · by SRI International · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: SRILM research licence: free for non-profit research, commercial use needs a paid licence · released 1995 · stale

- **What it does:** Toolkit for building and querying n-gram language models, long the default for ASR rescoring.
- **Good at:** Rich smoothing options and tooling for classic n-gram LMs.
- **Weak at:** Not open source; commercial use restricted; most open projects switched to KenLM.
- **Research note (no link, unverified):** Usually mentioned as the licence-restricted ancestor of KenLM.
- **Links:** [Home](http://www.speech.sri.com/projects/srilm/)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=3113483) · [2](https://news.ycombinator.com/item?id=9025289) · [3](https://news.ycombinator.com/item?id=46001486)

### voice2json and Rhasspy 3

**tool-app** · by Michael Hansen (synesthesiam) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released 2020 · superseded

- **What it does:** Command-line toolkit for offline speech and intent recognition on Linux that wrapped PocketSphinx, Kaldi and Julius behind sentence templates; Rhasspy 3 was a voice-assistant toolkit built around the Wyoming protocol.
- **Good at:** Turning a plain-text list of command sentences into a working offline recogniser and intent parser.
- **Weak at:** Both repositories are archived (voice2json in March 2024, Rhasspy 3 in December 2023); the idea lives on as Home Assistant's Speech-to-Phrase.
- **Research note (no link, unverified):** Referenced as the way to get Kaldi-quality command recognition without Kaldi expertise; the Wyoming protocol repo is still active.
- **Links:** [Repo](https://github.com/synesthesiam/voice2json) · [Home](https://voice2json.readthedocs.io)
- **Popularity:** 1,104 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/synesthesiam/voice2json/issues/24) · [2](https://github.com/synesthesiam/voice2json/issues/85) · [3](https://github.com/synesthesiam/voice2json/issues/9) · [4](https://github.com/synesthesiam/voice2json/issues/77) · [5](https://github.com/synesthesiam/voice2json/issues/68) · [6](https://news.ycombinator.com/item?id=27242491)

### wav2letter / Flashlight ASR recipes

**library** · by Meta AI (flashlight) · memory need unknown · runs on cpu, nvidia · licence: BSD (wav2letter++ licence file) · released 2017-11 · stale

- **What it does:** Early convolutional end-to-end speech recognition toolkit from Facebook AI, since folded into the Flashlight ML library; an alternative lineage to Kaldi.
- **Good at:** Historic reference for CTC and ASG training and beam-search decoding with an LM.
- **Weak at:** Superseded by transformer and transducer toolkits; repository now mostly a pointer.
- **Research note (no link, unverified):** Rarely recommended today; cited as background for the move from Kaldi to end-to-end systems.
- **Links:** [Repo](https://github.com/flashlight/wav2letter)
- **Popularity:** 6,442 GitHub stars
- **Discussions that name it:** [1](https://github.com/flashlight/wav2letter/issues/711) · [2](https://github.com/flashlight/wav2letter/issues/327) · [3](https://github.com/flashlight/wav2letter/issues/683) · [4](https://github.com/flashlight/wav2letter/issues/652) · [5](https://github.com/flashlight/wav2letter/issues/947)

## Where to watch

- github.com/alphacep/vosk-api and alphacephei.com/vosk/models (new models and licences)
- github.com/k2-fsa (icefall, k2, sherpa-onnx)
- github.com/OHF-Voice/apps (Speech-to-Phrase rewrite)
- github.com/kaldi-asr/kaldi pull requests
- huggingface.co models tagged zipformer, kaldi, vosk
- r/speechtech and the Home Assistant voice forum
- github.com/dictation-toolbox
