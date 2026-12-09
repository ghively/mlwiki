# Classic speech synthesis

*Family: [Speech & audio](README.md) · 11 entries · maturity: mature · researched 2026-12-02*

Generates speech without neural networks, using formant rules, recorded diphones or unit selection, or statistical HMM models.

**Uses:** Screen readers and assistive voices; Tiny embedded and offline TTS; Languages with no neural voice; Retro and novelty voices (DECtalk, Dalek)

## State of play

eSpeak NG (formant) is still the engine behind the NVDA screen reader's and many Linux speech setups because it covers over a hundred languages in a few megabytes. Festival and Flite from CMU (unit selection, HTS-style voices) remain the reference academic and embedded engines, MBROLA provides diphone voices for many languages, RHVoice maintains statistical voices for Russian and other languages popular with blind users, and DECtalk has been revived with modern builds. Mycroft's Mimic 1 (Flite-based) and SVOX Pico are stale. These systems are robotic but predictable, tiny, fast and often GPL or non-commercial for voices; active development is limited to accessibility-driven projects and neural TTS has replaced them for naturalness.

## What's still missing

Nothing missing as open code; the gap is voice licences: many MBROLA and RHVoice voices are non-commercial and no classic engine matches neural quality.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [DECtalk](#dectalk) | classical-method | 50 MB | ≤16 GB | cpu | open-source release of a 1990s commercial engine (see repo licence) | active |
| [eSpeak NG (synthesiser)](#espeak-ng-synthesiser) | classical-method | 20 MB | ≤16 GB | cpu, phone, mcu | GPL-3.0 | active |
| [Festival](#festival) | classical-method | 0.2 GB | ≤16 GB | cpu | X11-style permissive (GitHub does not detect it) | maintained |
| [Festvox](#festvox) | library | 0.5 GB | ≤16 GB | cpu | permissive CMU licence (not auto-detected) | maintained |
| [Flite](#flite) | classical-method | 20 MB | ≤16 GB | cpu, phone, mcu | BSD-style (not auto-detected) | maintained |
| [MBROLA](#mbrola) | classical-method | 20 MB | ≤16 GB | cpu | AGPL-3.0 for the engine; individual voice files carry their own, often non-commercial, terms | maintained |
| [Open JTalk via pyopenjtalk](#open-jtalk-via-pyopenjtalk) | classical-method | 0.1 GB | ≤16 GB | cpu | BSD-style (Open JTalk); wrapper licence not auto-detected | maintained |
| [RHVoice](#rhvoice) | classical-method | 0.1 GB | ≤16 GB | cpu, phone | GPL-2.0 engine; voice data licences vary (some non-commercial) | active |
| [MARY TTS](#mary-tts) | classical-method | 0.5 GB | ≤16 GB | cpu | LGPL (see repo) | stale |
| [Mimic 1 (Flite-based)](#mimic-1-flite-based) | classical-method | 50 MB | ≤16 GB | cpu | Flite-style (not auto-detected) | superseded |
| [SVOX Pico](#svox-pico) | classical-method | 20 MB | ≤16 GB | cpu, phone | from AOSP, Apache-style (not auto-detected on the mirror) | stale |

## Entries

### DECtalk

**classical-method** · by community (modern builds of the original) · needs about 50 MB of memory (estimate) · runs on cpu · licence: open-source release of a 1990s commercial engine (see repo licence) · released 2020-08 · active

- **What it does:** Modern Linux, Windows and macOS builds of the classic DECtalk formant synthesiser, famous for Stephen Hawking's voice.
- **Good at:** Instantly recognisable voice, highly intelligible at high speed for screen-reader users.
- **Weak at:** English-centric; build quirks.
- **What people say:** The repo is active in 2026; issues mostly about build and linking.
- **Links:** [Repo](https://github.com/dectalk/dectalk)
- **Discussion:** [1](https://github.com/dectalk/dectalk/issues/62)
- **Popularity:** 477 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=8688189) · [2](https://news.ycombinator.com/item?id=48967905) · [3](https://github.com/dectalk/dectalk/issues/79)

### eSpeak NG (synthesiser)

**classical-method** · by community · needs about 20 MB of memory (estimate) · runs on cpu, phone, mcu · licence: GPL-3.0 · released 2015-12 · active

- **What it does:** Compact formant synthesiser with rule-based text-to-speech for over a hundred languages and accents.
- **Good at:** Tiny, fast, language-rich; the screen-reader staple.
- **Weak at:** Robotic voice; some languages incomplete; iOS integration requests remain open.
- **What people say:** A 60-comment request asks to port it to iOS and expose it to VoiceOver; users of NVDA report broken or missing languages.
- **Links:** [Repo](https://github.com/espeak-ng/espeak-ng)
- **Discussion:** [1](https://github.com/espeak-ng/espeak-ng/issues/1291) · [2](https://github.com/espeak-ng/espeak-ng/issues/1009)
- **Popularity:** 7,078 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47778520) · [2](https://news.ycombinator.com/item?id=47778642) · [3](https://github.com/espeak-ng/espeak-ng/issues/825) · [4](https://github.com/espeak-ng/espeak-ng/issues/1270)

### Festival

**classical-method** · by University of Edinburgh and CMU · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: X11-style permissive (GitHub does not detect it) · released 1990s · maintained

- **What it does:** Multilingual speech synthesis framework supporting diphone, unit-selection and HMM voices, with a Scheme scripting interface.
- **Good at:** Flexible research platform; many voices and languages through Festvox.
- **Weak at:** Dated build system; sound quality well below neural TTS.
- **Research note (no link, unverified):** Still pushed to in 2026; used by linguists and hobbyists.
- **Links:** [Repo](https://github.com/festvox/festival)
- **Popularity:** 460 GitHub stars
- **Discussions that name it:** [1](https://github.com/festvox/festival/issues/13) · [2](https://github.com/festvox/festival/issues/6)

### Festvox

**library** · by CMU · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: permissive CMU licence (not auto-detected) · released 2017-11 · maintained

- **What it does:** Tools and documentation for building new synthetic voices for Festival and Flite from recordings.
- **Good at:** Complete recipe for building a unit-selection voice in a new language.
- **Weak at:** Labour-intensive and long superseded by neural pipelines.
- **Research note (no link, unverified):** Used mainly in academic voice building.
- **Links:** [Repo](https://github.com/festvox/festvox)
- **Popularity:** 112 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44808303) · [2](https://github.com/festvox/festvox/issues/24)

### Flite

**classical-method** · by CMU · needs about 20 MB of memory (estimate) · runs on cpu, phone, mcu · licence: BSD-style (not auto-detected) · released 2001 · maintained

- **What it does:** Small, fast, portable C synthesiser derived from Festival for embedded devices.
- **Good at:** Very small and fast; used for G2P in Epitran and as the basis of Mimic 1.
- **Weak at:** Voices sound dated; dictionary extension is awkward.
- **What people say:** Issues ask how to extend the default dictionary (23 comments) and how to build .flitevox voices from source.
- **Links:** [Repo](https://github.com/festvox/flite)
- **Discussion:** [1](https://github.com/festvox/flite/issues/19) · [2](https://github.com/festvox/flite/issues/6)
- **Popularity:** 1,096 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Flite is an open source small fast run-time text to speech engine.” [source](https://github.com/festvox/flite)

### MBROLA

**classical-method** · by University of Mons (numediart) · needs about 20 MB of memory (estimate) · runs on cpu · licence: AGPL-3.0 for the engine; individual voice files carry their own, often non-commercial, terms · released 1990s · maintained

- **What it does:** Diphone-concatenation synthesiser that takes phoneme and prosody input; voices exist for dozens of languages and eSpeak can feed it.
- **Good at:** Smooth voice from phoneme input; many languages.
- **Weak at:** Needs a front end; voice licences are restrictive; macOS builds give noisy output per an issue.
- **What people say:** Issues report noisy output on macOS and missing voice files.
- **Links:** [Repo](https://github.com/numediart/MBROLA)
- **Discussion:** [1](https://github.com/numediart/MBROLA/issues/18) · [2](https://github.com/numediart/MBROLA/issues/46)
- **Popularity:** 318 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=4112754) · [2](https://news.ycombinator.com/item?id=40928147) · [3](https://news.ycombinator.com/item?id=40236302)

### Open JTalk via pyopenjtalk

**classical-method** · by Nagoya Institute of Technology, wrapper by r9y9 · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: BSD-style (Open JTalk); wrapper licence not auto-detected · released 2018-08 · maintained

- **What it does:** HMM-based Japanese TTS engine with a Python wrapper; also the Japanese front end of many neural TTS projects.
- **Good at:** Standard Japanese text analysis; small and CPU-only.
- **Weak at:** Japanese only; voices sound dated.
- **Research note (no link, unverified):** Mostly used as a front end rather than a synthesiser.
- **Links:** [Repo](https://github.com/r9y9/pyopenjtalk)
- **Popularity:** 261 GitHub stars
- **Discussions that name it:** [1](https://github.com/r9y9/pyopenjtalk/pull/36) · [2](https://github.com/r9y9/pyopenjtalk/pull/88) · [3](https://github.com/r9y9/pyopenjtalk/pull/17)

### RHVoice

**classical-method** · by community · n/a (statistical parametric voices) params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone · licence: GPL-2.0 engine; voice data licences vary (some non-commercial) · released 2010-07 · active

- **What it does:** Free multilingual speech synthesiser best known for Russian voices and used on Android and with NVDA.
- **Good at:** Natural-for-its-class voices at tiny size; screen-reader integration.
- **Weak at:** Voice licences differ; few languages compared to eSpeak; the GitHub release lags the Play Store builds.
- **What people say:** A 63-comment thread asks how to add your own voices, another asks for a German voice, and users note GitHub builds lag the Play Store by months.
- **Links:** [Repo](https://github.com/RHVoice/RHVoice) · [Home](https://www.rhvoice.org)
- **Discussion:** [1](https://github.com/RHVoice/RHVoice/issues/95) · [2](https://github.com/RHVoice/RHVoice/issues/677)
- **Popularity:** 1,868 GitHub stars · licence on record: GPL-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “RHVoice is a free and open-source speech synthesizer.” [source](https://github.com/RHVoice/RHVoice)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44817795) · [2](https://news.ycombinator.com/item?id=40236302) · [3](https://news.ycombinator.com/item?id=49305571)

### MARY TTS

**classical-method** · by DFKI · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: LGPL (see repo) · released 2011-12 · stale

- **What it does:** Java multilingual synthesis platform with unit-selection and HMM voices and a voice-building toolkit.
- **Good at:** Complete research platform with a server and voice import tools.
- **Weak at:** Largely dormant; last push in early 2025.
- **Research note (no link, unverified):** Mentioned as a historical option.
- **Links:** [Repo](https://github.com/marytts/marytts)
- **Popularity:** 2,579 GitHub stars
- **Discussions that name it:** [1](https://github.com/marytts/marytts/issues/244) · [2](https://github.com/marytts/marytts/issues/529) · [3](https://github.com/marytts/marytts/issues/735) · [4](https://github.com/marytts/marytts/issues/203) · [5](https://github.com/marytts/marytts/issues/771)

### Mimic 1 (Flite-based)

**classical-method** · by Mycroft AI · needs about 50 MB of memory (estimate) · runs on cpu · licence: Flite-style (not auto-detected) · released 2016-02 · superseded

- **What it does:** Mycroft's TTS engine built on Flite with extra voices; replaced by the neural Mimic 3.
- **Good at:** Fast on Raspberry Pi class devices.
- **Weak at:** Project is dormant after Mycroft's closure; Mimic 3 is AGPL and also stale.
- **Research note (no link, unverified):** Stale since 2022; the community moved to Piper and OVOS projects.
- **Links:** [Repo](https://github.com/MycroftAI/mimic1)
- **Popularity:** 857 GitHub stars
- **Discussions that name it:** [1](https://github.com/MycroftAI/mimic1/issues/99) · [2](https://github.com/MycroftAI/mimic1/issues/10) · [3](https://github.com/MycroftAI/mimic1/issues/122)

### SVOX Pico

**classical-method** · by SVOX (via Android AOSP) · needs about 20 MB of memory (estimate) · runs on cpu, phone · licence: from AOSP, Apache-style (not auto-detected on the mirror) · released 2009 · stale

- **What it does:** Compact HMM-based TTS used as Android's default engine for years, available as a standalone mirror.
- **Good at:** Small footprint and a handful of languages.
- **Weak at:** No updates since 2022 on the mirror; limited languages.
- **Research note (no link, unverified):** Used mainly in embedded projects that need a tiny permissive TTS.
- **Links:** [Repo](https://github.com/ihuguet/picotts)
- **Popularity:** 210 GitHub stars
- **Discussions that name it:** [1](https://github.com/ihuguet/picotts/issues/8) · [2](https://github.com/ihuguet/picotts/issues/13) · [3](https://github.com/ihuguet/picotts/issues/5)

## Where to watch

- espeak-ng/espeak-ng
- RHVoice/RHVoice
- festvox
- dectalk/dectalk
- NVDA add-on community and r/blind
