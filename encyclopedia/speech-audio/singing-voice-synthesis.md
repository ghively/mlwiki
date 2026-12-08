# Singing voice synthesis

*Family: [Speech & audio](README.md) · 13 entries · maturity: moving-fast · researched 2026-12-02*

Turns lyrics and a melody (notes or pitch contour) into a sung vocal, either from a trained singer voicebank or zero-shot from a reference voice.

**Uses:** virtual singers and vocal covers; producing vocals for songwriters without a singer; vocaloid-style music in games and anime; full-song generation with lyrics; voicebank creation by hobbyists

## State of play

The hobbyist centre of gravity is DiffSinger voicebanks rendered inside OpenUtau, with a small commercial island in Synthesizer V and VOICEVOX's newer song feature. A newer zero-shot track (SoulX-Singer) and lyrics-to-song generators (ACE-Step 1.5, YuE and YuE2, HeartMuLa) now produce vocals from text, which blurs the category: they sing but control is by prompt rather than by a score. Older research toolkits (NNSVS, ESPnet-Muskits, VISinger2) are stale. The practical pain point is building voicebanks: you need aligned singing data (tools like SOFA and MakeDiffSinger help) and, for DiffSinger, a GPU to train. Licensing of voicebanks and training data is a recurring issue.

## What's still missing

There is no open, zero-shot, score-controlled singer that is both high quality and small: SoulX-Singer is close but heavy and not well loved, and DiffSinger needs a per-singer voicebank. Voicebank data licensing remains murky.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ACE-Step 1.5](#ace-step-15) | neural-model | 6 GB | ≤16 GB | nvidia, amd, apple, cpu | MIT | active |
| [DiffSinger (OpenVPI)](#diffsinger-openvpi) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [HeartMuLa (oss-3B)](#heartmula-oss-3b) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [OpenUtau](#openutau) | tool-app | 1 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [SOFA and MakeDiffSinger (voicebank tools)](#sofa-and-makediffsinger-voicebank-tools) | library | 1 GB | ≤16 GB | nvidia, cpu | MIT (SOFA); BSD-3-Clause (MakeDiffSinger) | active |
| [SoulX-Singer (singing synthesis)](#soulx-singer-singing-synthesis) | neural-model | 8 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [Synthesizer V Studio (Basic)](#synthesizer-v-studio-basic) | tool-app | 2 GB | ≤16 GB | cpu, nvidia | proprietary; free Basic edition limited to 3 tracks and export length, paid Pro and voice databases | active |
| [VOICEVOX (song feature)](#voicevox-song-feature) | tool-app | 2 GB | ≤16 GB | cpu, nvidia, apple | software free to use; engine and per-character voice terms vary (read before commercial use) | active |
| [YuE and YuE2](#yue-and-yue2) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [ESPnet-Muskits](#espnet-muskits) | library | 2 GB | ≤16 GB | nvidia | Apache-2.0 | stale |
| [NNSVS](#nnsvs) | library | 1 GB | ≤16 GB | nvidia, cpu | MIT | stale |
| [Sinsy (HMM singing synthesis)](#sinsy-hmm-singing-synthesis) | classical-method | 0.2 GB | ≤16 GB | cpu | open source (check upstream) | stale |
| [VISinger2](#visinger2) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | no licence file | stale |

## Entries

### ACE-Step 1.5

**neural-model** · by ACE Studio and StepFun · 2B DiT plus 0.6B to 4B LM; XL 4B DiT params · needs about 6 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: MIT · released 2026-02 · active

- **What it does:** An open music foundation model that turns a text prompt and lyrics into a full song with vocals in 50+ languages, with cover, repaint and vocal-to-accompaniment modes. The README maps VRAM tiers from 6 GB (DiT only with INT8 and CPU offload) up.
- **Good at:** Fast on consumer GPUs, wide hardware support, LoRA training in about 12 GB.
- **Weak at:** Control is by prompt, not by score; lyrics adherence complaints; installs have been painful.
- **What people say:** Early issue threads ask whether anyone got it to work (hanging installs, torchao errors) and complain about lyrics not being followed; the install matured with portable builds and ComfyUI nodes.
- **Links:** [Repo](https://github.com/ACE-Music/ACE-Step-1.5)
- **Discussion:** [1](https://github.com/ACE-Music/ACE-Step-1.5/issues/108) · [2](https://github.com/ACE-Music/ACE-Step-1.5/issues/391)
- **Popularity:** 15,425 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50641138) · [2](https://news.ycombinator.com/item?id=47051106) · [3](https://github.com/ACE-Music/ACE-Step-1.5/pull/808)

### DiffSinger (OpenVPI)

**neural-model** · by OpenVPI community · small acoustic plus variance models params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2021 · active

- **What it does:** A refactored shallow-diffusion singing synthesiser at 44.1 kHz with acoustic and variance models, controllable pitch, energy and breathiness, and ONNX export for production use inside OpenUtau.
- **Good at:** High fidelity and controllability, a large community voicebank scene and strong tooling.
- **Weak at:** Training a voicebank needs a GPU and careful aligned data; documentation and discussion are largely in Chinese.
- **What people say:** OpenUtau's own wiki recommends DiffSinger over its other ML option for quality and resources. The issues are about variance-model inference, ONNX export and a deep refactor to newer PyTorch and Lightning.
- **Links:** [Repo](https://github.com/openvpi/DiffSinger) · [Paper](https://arxiv.org/abs/2105.02446)
- **Discussion:** [1](https://github.com/stakira/OpenUtau/wiki/Voicebank-development) · [2](https://github.com/openvpi/DiffSinger/issues/74)
- **Popularity:** 3,264 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=33556708) · [2](https://news.ycombinator.com/item?id=47032500) · [3](https://github.com/openvpi/DiffSinger/issues/273)

### HeartMuLa (oss-3B)

**neural-model** · by MuLa Labs · 3B params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** An open music language model that generates songs from lyrics and tags in many languages, with HeartCodec, a lyrics transcriptor and a reference-audio cover mode; a larger 7B is not released.
- **Good at:** Apache licence on all weights and an active ComfyUI and Studio ecosystem.
- **Weak at:** Community guidance puts about 8 GB with lazy model loading as a floor, and 10 to 12 GB for comfortable use; the best 7B is internal only.
- **What people say:** Community docs describe about 6.2 GB peak with lazy loading for the 3B model and a Studio project that asks for 10 GB or more; those are community numbers rather than vendor specifications.
- **Links:** [Repo](https://github.com/HeartMuLa/heartlib) · [Paper](https://arxiv.org/html/2601.10547v2)
- **Discussion:** [1](https://github.com/fspecii/HeartMuLa-Studio)
- **Popularity:** 3,847 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “HeartMuLa: a music language model that generates music conditioned on lyrics and tags with multilingual support covering almost all languages.” [source](https://github.com/HeartMuLa/heartlib)
- **Discussions that name it:** [1](https://github.com/HeartMuLa/heartlib/issues/16) · [2](https://github.com/HeartMuLa/heartlib/issues/9) · [3](https://github.com/HeartMuLa/heartlib/issues/39) · [4](https://github.com/HeartMuLa/heartlib/issues/17) · [5](https://github.com/HeartMuLa/heartlib/issues/2)

### OpenUtau

**tool-app** · by community · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2018 · active

- **What it does:** An open singing-synthesis editor and UTAU successor that hosts classic UTAU voicebanks plus DiffSinger neural voicebanks and phonemizers for several languages.
- **Good at:** Free, cross-platform, large voicebank ecosystem, good phonemizer plugins including VOICEVOX-based ones.
- **Weak at:** Phonemizer and voicebank edge cases (consonants not sung, phonemizer breakages after updates).
- **What people say:** Issue threads cover a WASM port idea, an English-to-Japanese phonemizer break in a recent release and voicebanks that do not sing consonants.
- **Links:** [Repo](https://github.com/openutau/OpenUtau) · [Home](https://github.com/stakira/OpenUtau/wiki/Voicebank-development)
- **Discussion:** [1](https://github.com/openutau/OpenUtau/issues/1847) · [2](https://github.com/openutau/OpenUtau/issues/1532)
- **Popularity:** 4,680 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Easily create songs and covers using the feature-rich MIDI editor.” [source](https://github.com/openutau/OpenUtau)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=33550241) · [2](https://news.ycombinator.com/item?id=33553499)

### SOFA and MakeDiffSinger (voicebank tools)

**library** · by OpenVPI community · small params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT (SOFA); BSD-3-Clause (MakeDiffSinger) · released 2023 · active

- **What it does:** SOFA is a singing-oriented forced aligner and MakeDiffSinger is a pipeline to build a DiffSinger dataset (alignment, pitch, labelling).
- **Good at:** These are the practical glue for making your own singing voicebank.
- **Weak at:** Workflow is manual and Chinese-heavy.
- **What people say:** The OpenUtau voicebank wiki points to the DiffSinger toolchain as the route to a neural voicebank.
- **Links:** [Repo](https://github.com/qiuqiao/SOFA) · [Home](https://github.com/openvpi/MakeDiffSinger)
- **Discussion:** [1](https://github.com/stakira/OpenUtau/wiki/Voicebank-development)
- **Popularity:** 254 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/qiuqiao/SOFA/issues/15) · [2](https://github.com/qiuqiao/SOFA/issues/29) · [3](https://github.com/qiuqiao/SOFA/issues/35) · [4](https://github.com/qiuqiao/SOFA/issues/36) · [5](https://github.com/qiuqiao/SOFA/issues/26)

### SoulX-Singer (singing synthesis)

**neural-model** · by Soul AI Lab · mid-size params · needs about 8 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** Zero-shot singing voice synthesis from aligned phonemes and notes or a pitch contour plus a reference singing clip; also a singing conversion path.
- **Good at:** Zero-shot, three languages (Mandarin, English, Cantonese), permissive licence, quantized GGUF in audio.cpp.
- **Weak at:** It does not transcribe lyrics or convert MIDI by itself; runtime on a 5090 and likeness were questioned by users.
- **What people say:** A maintainer explains it supports pitch-conditioned and note-conditioned modes; users on the HF page ask whether anyone got it running on a 5090.
- **Links:** [Hugging Face](https://huggingface.co/Soul-AILab/SoulX-Singer) · [Repo](https://github.com/Soul-AILab/SoulX-Singer)
- **Discussion:** [1](https://huggingface.co/Soul-AILab/SoulX-Singer/discussions/5) · [2](https://github.com/Soul-AILab/SoulX-Singer/issues/5)
- **Popularity:** 1,116 GitHub stars · 199 Hugging Face likes · 9,307 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “SoulX-Singer is a high-fidelity, zero-shot singing voice synthesis model that enables users to generate realistic singing voices for unseen singers.” [source](https://huggingface.co/Soul-AILab/SoulX-Singer)
- **When to use it, from the project's page** (picked by a model, not rewritten): “This project provides a singing voice synthesis model for vocal generation capable of zero-shot voice cloning, intended for academic research, educational purposes, and legitimate applications, such as personalized vocal synthesis and assistive technologies.” [source](https://huggingface.co/Soul-AILab/SoulX-Singer)
- **Discussions that name it:** [1](https://github.com/Soul-AILab/SoulX-Singer/issues/25) · [2](https://github.com/Soul-AILab/SoulX-Singer/issues/10) · [3](https://github.com/Soul-AILab/SoulX-Singer/issues/9)

### Synthesizer V Studio (Basic)

**tool-app** · by Dreamtonics · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: proprietary; free Basic edition limited to 3 tracks and export length, paid Pro and voice databases · released 2019 · active

- **What it does:** A commercial desktop singing synthesiser with AI voice databases, AI pitch generation and rapping support, used widely by producers; Basic is free and not time-limited.
- **Good at:** Natural-sounding vocal tracks and a polished editor; free trial voices.
- **Weak at:** Closed source, per-voice purchases, free edition capped (tracks, export length, cores).
- **What people say:** KVR threads track it as the polished free-and-payware option next to the open stack; trade review coverage exists but it is not an independent measure.
- **Links:** [Home](https://dreamtonics.com/download-free-trials)
- **Discussion:** [1](https://www.kvraudio.com/forum/viewtopic.php?p=7148479)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50631356) · [2](https://news.ycombinator.com/item?id=31345074)

### VOICEVOX (song feature)

**tool-app** · by VOICEVOX project (Japan) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: software free to use; engine and per-character voice terms vary (read before commercial use) · released 2021 · active

- **What it does:** A free Japanese text-to-speech editor whose recent versions add a song mode that gives its speaking characters pitch and vibrato to sing.
- **Good at:** Free, easy, many characters, Japanese lyrics.
- **Weak at:** Song mode is a young feature and Japanese-only; voice licences differ per character.
- **What people say:** Japanese press covered v0.16.0 as adding the song feature as a prototype that auto-adds vibrato; the OpenUtau wiki lists VOICEVOX-based phonemizers.
- **Links:** [Repo](https://github.com/VOICEVOX/voicevox) · [Home](https://forest.watch.impress.co.jp/docs/news/1567478.html)
- **Discussion:** [1](https://forest.watch.impress.co.jp/docs/news/1567478.html)
- **Popularity:** 3,318 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50654871)

### YuE and YuE2

**neural-model** · by Multimodal Art Projection (M-A-P) · 7B (YuE v1); YuE2 larger params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-01 · active

- **What it does:** Lyrics-to-song models with vocals and accompaniment; YuE2 adds a symbolic melody-and-chord plan and editing. The official YuE2 README lists a 24 GB BF16 GPU, while a community exllamav2 build of YuE v1 reached 8 GB.
- **Good at:** Full songs with vocals under Apache, with zero-shot cover support in the YuE2 notes.
- **Weak at:** Needs 24 GB at full precision; slow generation; the community quant is the only sub-16 GB path.
- **What people say:** The most-commented issues ask for fp8 or q4 versions and a Windows portable build; the exllamav2 port claims 2 to 10 times speedups and 8 GB minimum with 4.25 bits per weight.
- **Links:** [Repo](https://github.com/multimodal-art-projection/YuE)
- **Discussion:** [1](https://github.com/multimodal-art-projection/YuE/issues/44) · [2](https://github.com/multimodal-art-projection/YuE/issues/8)
- **Popularity:** 13,858 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/multimodal-art-projection/YuE/issues/19) · [2](https://github.com/multimodal-art-projection/YuE/issues/10)

### ESPnet-Muskits

**library** · by SJTU music team · various params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2022 · stale

- **What it does:** An ESPnet-style music processing toolkit including singing synthesis recipes and baselines; the repo is archived.
- **Good at:** Reproducible research recipes.
- **Weak at:** Archived; superseded by newer models and OpenVPI tooling.
- **Research note (no link, unverified):** No community discussion found.
- **Links:** [Repo](https://github.com/SJTMusicTeam/Muskits)
- **Popularity:** 321 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/SJTMusicTeam/Muskits/pull/99) · [2](https://github.com/SJTMusicTeam/Muskits/pull/138) · [3](https://github.com/SJTMusicTeam/Muskits/pull/44) · [4](https://github.com/SJTMusicTeam/Muskits/pull/5)

### NNSVS

**library** · by community (r9y9) · small neural nets params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2020 · stale

- **What it does:** A neural-network singing synthesis library for research with a pipeline of time-lag, duration and acoustic models over WORLD features.
- **Good at:** Readable research toolkit and recipes for Japanese singing.
- **Weak at:** No updates since 2023; outperformed by diffusion approaches.
- **Research note (no link, unverified):** Quiet; mostly used as the base for older UTAU-adjacent neural voicebanks.
- **Links:** [Repo](https://github.com/nnsvs/nnsvs)
- **Popularity:** 758 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=33550241) · [2](https://github.com/nnsvs/nnsvs/pull/20)

### Sinsy (HMM singing synthesis)

**classical-method** · by Nagoya Institute of Technology · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: open source (check upstream) · released 2009 · stale

- **What it does:** A hidden Markov model singing synthesis system that renders MusicXML scores to a sung vocal without neural networks.
- **Good at:** Fully classical and CPU-only, a historical baseline.
- **Weak at:** Dated, buzzy sound compared with neural systems.
- **What people say:** A 2018 Hacker News discussion covered it as an early open singing synthesiser.
- **Links:** [Home](https://news.ycombinator.com/item?id=17213314)
- **Discussion:** [1](https://news.ycombinator.com/item?id=17213314)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=39496636) · [2](https://news.ycombinator.com/item?id=33550077)

### VISinger2

**neural-model** · by academic (zhangyongmao) · about 0.1B params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: no licence file · released 2022 · stale

- **What it does:** An end-to-end singing synthesis model (VITS-based) enhanced by a digital signal processing synthesiser.
- **Good at:** Compact end-to-end research model.
- **Weak at:** No licence file, last update 2024, limited tooling compared with DiffSinger.
- **Research note (no link, unverified):** Mainly cited in papers; no practitioner threads found.
- **Links:** [Repo](https://github.com/zhangyongmao/VISinger2)
- **Popularity:** 357 GitHub stars

## Where to watch

- openvpi (DiffSinger, SOFA, MakeDiffSinger)
- OpenUtau releases and voicebank forums
- Soul-AILab
- ACE-Music, M-A-P and MuLa Labs
- audio.cpp (music and singing families)
