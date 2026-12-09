# Grapheme-to-phoneme and phonemizers

*Family: [Speech & audio](README.md) · 15 entries · maturity: mature · researched 2026-12-02*

Converts written text into phonemes (usually IPA or ARPAbet) so a TTS model or pronunciation tool can say words correctly.

**Uses:** TTS front end (Kokoro, Piper and other phoneme-input models); Pronunciation dictionaries for ASR; Forced alignment and language learning tools; Generating training labels for phoneme recognisers

## State of play

eSpeak NG remains the workhorse: a rule-based engine covering over a hundred languages that most TTS stacks shell out to, usually through the phonemizer wrapper or a fork of it. For English, dictionary-plus-rules front ends are replacing it in newer models: Misaki was built for Kokoro and dizione is a new dependency-light English phonemiser. Neural G2P models are small: Charsiu's byT5 models cover about 100 languages, SoundChoice handles homographs from sentence context, and a few sub-5M-parameter models exist. Classical statistical tools such as Phonetisaurus and g2p-en are widely used but barely maintained. Pain points are the eSpeak install and licence (GPL-3.0), polyphones and homographs, numbers and abbreviations, and languages where eSpeak output is poor.

## What's still missing

No small, permissively licensed multilingual G2P that is context-aware (numbers, homographs) and does not depend on GPL eSpeak; most good multilingual options are word-level or GPL.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [CMUdict and ipa-dict](#cmudict-and-ipa-dict) | library | 10 MB | ≤16 GB | cpu, phone, browser, mcu | BSD-style (CMUdict, per repo not auto-detected) and MIT (ipa-dict) | maintained |
| [dizione](#dizione) | library | 50 MB | ≤16 GB | cpu | Apache-2.0 | active |
| [Epitran](#epitran) | library | 50 MB | ≤16 GB | cpu | MIT | active |
| [eSpeak NG](#espeak-ng) | library | 50 MB | ≤16 GB | cpu, phone, mcu | GPL-3.0 | active |
| [graphemes_to_phonemes_en_us](#graphemes_to_phonemes_en_us) | neural-model | 50 MB | ≤16 GB | cpu, phone, browser, mcu | Apache-2.0 | maintained |
| [mini-bart-g2p](#mini-bart-g2p) | neural-model | 0.1 GB | ≤16 GB | cpu, phone | Apache-2.0 | maintained |
| [Misaki](#misaki) | library | 0.2 GB | ≤16 GB | cpu, phone | Apache-2.0 | maintained |
| [phonemizer (and phonemizer-fork)](#phonemizer-and-phonemizer-fork) | library | 50 MB | ≤16 GB | cpu | GPL-3.0 | active |
| [pyopenjtalk](#pyopenjtalk) | library | 0.1 GB | ≤16 GB | cpu | wrapper licence not auto-detected; wraps BSD-style Open JTalk | maintained |
| [SpeechBrain SoundChoice G2P](#speechbrain-soundchoice-g2p) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [Charsiu multilingual G2P (byT5 tiny and small)](#charsiu-multilingual-g2p-byt5-tiny-and-small) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | MIT (repo); model cards show no licence tag | stale |
| [DeepPhonemizer](#deepphonemizer) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [g2p-en (Kyubyong g2p)](#g2p-en-kyubyong-g2p) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | stale |
| [gruut](#gruut) | library | 0.1 GB | ≤16 GB | cpu, phone | MIT | stale |
| [Phonetisaurus](#phonetisaurus) | classical-method | 50 MB | ≤16 GB | cpu | BSD-3-Clause | stale |

## Entries

### CMUdict and ipa-dict

**library** · by CMU and open-dict-data · n/a (pronunciation lexicons) params · needs about 10 MB of memory (estimate) · runs on cpu, phone, browser, mcu · licence: BSD-style (CMUdict, per repo not auto-detected) and MIT (ipa-dict) · released 2014 · maintained

- **What it does:** Plain-text pronunciation dictionaries: CMUdict for American English in ARPAbet and ipa-dict wordlists in IPA for many languages.
- **Good at:** Zero-dependency, auditable, the base layer under g2p-en, Misaki, dizione and most English TTS front ends.
- **Weak at:** Dictionary only; no context, no unseen words.
- **Research note (no link, unverified):** Both repos are still receiving pushes in 2025 and 2026.
- **Links:** [Repo](https://github.com/cmusphinx/cmudict)
- **Popularity:** 837 GitHub stars
- **Discussions that name it:** [1](https://github.com/cmusphinx/cmudict/issues/37) · [2](https://github.com/cmusphinx/cmudict/issues/55)

### dizione

**library** · by community (n4ze3m) · n/a (dictionary, text rules and a small model for unknown words) params · needs about 50 MB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** English text-to-phoneme front end that expands numbers, dates, money, units and abbreviations, picks the right homograph from context and guesses unknown words with a small model; needs only NumPy and about 5 MB of data.
- **Good at:** Very light dependency footprint; covers text normalisation and G2P together; designed as the front end of a small TTS model.
- **Weak at:** English only and brand new, so little real-world testing.
- **Research note (no link, unverified):** Repository created in November 2026 with few stars.
- **Links:** [Repo](https://github.com/n4ze3m/dizione)
- **Popularity:** 21 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=24983210)

### Epitran

**library** · by community (David Mortensen) · n/a (rule maps) params · needs about 50 MB of memory (estimate) · runs on cpu · licence: MIT · released 2016-04 · active

- **What it does:** Rule-based transliteration from the orthography of many languages to IPA, designed for low-resource languages; English uses Flite for lookup.
- **Good at:** Covers many writing systems and low-resource languages with transparent rules; actively updated.
- **Weak at:** Irregular orthographies like English need an external helper; users hit errors when Flite is not found.
- **What people say:** Issues report English transliteration failing even when Flite is installed and KeyErrors on any text for a language.
- **Links:** [Repo](https://github.com/dmort27/epitran)
- **Discussion:** [1](https://github.com/dmort27/epitran/issues/35) · [2](https://github.com/dmort27/epitran/issues/38)
- **Popularity:** 843 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “A library and tool for transliterating orthographic text as IPA (International Phonetic Alphabet).” [source](https://github.com/dmort27/epitran)
- **Discussions that name it:** [1](https://github.com/dmort27/epitran/issues/135)

### eSpeak NG

**library** · by community · n/a (rule-based) params · needs about 50 MB of memory (estimate) · runs on cpu, phone, mcu · licence: GPL-3.0 · released 2015-12 · active

- **What it does:** Open-source formant synthesiser and rule-based text-to-phoneme engine for more than a hundred languages and accents; the default phoneme backend for many neural TTS projects.
- **Good at:** Tiny, fast, works for many languages with no model download; the de facto standard phonemiser.
- **Weak at:** Some languages are patchy or broken; GPL licence complicates embedding; installing the system library is the top pain point for Python users.
- **What people say:** A screen-reader user complains in an issue that numbers are missing for Hebrew and some constructed languages and that Arabic output is wrong; a long thread asks for Hebrew support.
- **Links:** [Repo](https://github.com/espeak-ng/espeak-ng)
- **Discussion:** [1](https://github.com/espeak-ng/espeak-ng/issues/1009) · [2](https://github.com/espeak-ng/espeak-ng/issues/825)
- **Popularity:** 7,078 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47778520)

### graphemes_to_phonemes_en_us

**neural-model** · by community (PeterReid) · 0.75M params · needs about 50 MB of memory (estimate) · runs on cpu, phone, browser, mcu · licence: Apache-2.0 · released 2025-04 · maintained

- **What it does:** Sub-one-million-parameter English G2P with US and GB variants; an ONNX port exists.
- **Good at:** Absurdly small, so it fits browsers and microcontrollers.
- **Weak at:** Word-level English only; quality ceiling is lower than larger models.
- **Research note (no link, unverified):** About 16k downloads for the US model, so people do pick it up.
- **Links:** [Hugging Face](https://huggingface.co/PeterReid/graphemes_to_phonemes_en_us)
- **Popularity:** 16,007 recent downloads · licence on record: apache-2.0

### mini-bart-g2p

**neural-model** · by Cisco AI · 4M params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone · licence: Apache-2.0 · released 2023-04 · maintained

- **What it does:** Four-million-parameter BART-style English G2P model.
- **Good at:** Tiny enough for on-device use.
- **Weak at:** English only; word-level; little documentation.
- **Research note (no link, unverified):** Small but steady adoption on the Hub.
- **Links:** [Hugging Face](https://huggingface.co/cisco-ai/mini-bart-g2p)
- **Popularity:** 12 Hugging Face likes · 367 recent downloads · licence on record: apache-2.0

### Misaki

**library** · by hexgrad · n/a (lexicon, rules, optional small transformer) params · needs about 0.2 GB of memory (estimate) · runs on cpu, phone · licence: Apache-2.0 · released 2025-01 · maintained

- **What it does:** G2P engine built for Kokoro TTS: dictionary and rules for English (US and UK), plus Japanese via pyopenjtalk, Korean and Chinese front ends, with eSpeak as an optional fallback.
- **Good at:** Matches exactly what Kokoro was trained on; handles out-of-dictionary words with a fallback; no eSpeak needed for the main English path.
- **Weak at:** Some words come back with no phonemes; Python 3.12 problems were traced to eSpeak data-path handling; language set follows what Kokoro supports.
- **What people say:** Issues list words that produce no phonemes (such as acknowledgement) and a Python 3.12 failure; a contributor says the fix is to use phonemizer-fork.
- **Links:** [Repo](https://github.com/hexgrad/misaki)
- **Discussion:** [1](https://github.com/hexgrad/misaki/issues/58) · [2](https://github.com/hexgrad/misaki/issues/20)
- **Popularity:** 529 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47448356) · [2](https://news.ycombinator.com/item?id=3784300)

### phonemizer (and phonemizer-fork)

**library** · by Bootphon (fork by community) · needs about 50 MB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2016-04 · active

- **What it does:** Python wrapper that calls eSpeak, Festival or Segments to turn text into phones in many languages.
- **Good at:** Simple API; the common bridge between Python TTS code and eSpeak.
- **Weak at:** The top complaint is that espeak is installed but not found; the original lacks a data-path call that Kokoro-related tooling needs, which led to a fork.
- **What people say:** Its most-discussed issues (57 and 21 comments) are all about espeak not being found; Misaki users were told to use phonemizer-fork, not phonemizer.
- **Links:** [Repo](https://github.com/bootphon/phonemizer)
- **Discussion:** [1](https://github.com/bootphon/phonemizer/issues/44) · [2](https://github.com/hexgrad/misaki/issues/58)
- **Popularity:** 1,579 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/bootphon/phonemizer/issues/163) · [2](https://github.com/bootphon/phonemizer/issues/117) · [3](https://news.ycombinator.com/item?id=44813061)

### pyopenjtalk

**library** · by community (r9y9) · n/a (dictionary and rules, wraps Open JTalk) params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: wrapper licence not auto-detected; wraps BSD-style Open JTalk · released 2018-08 · maintained

- **What it does:** Python wrapper of Open JTalk for Japanese text analysis and phoneme and pitch-accent output; used by Misaki for Japanese.
- **Good at:** The standard way to get Japanese phonemes with accent info in Python.
- **Weak at:** Japanese only; build problems on some platforms.
- **Research note (no link, unverified):** Misaki's README credits it for improved Japanese phrase merging and pitch accent.
- **Links:** [Repo](https://github.com/r9y9/pyopenjtalk)
- **Popularity:** 261 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “The python package relies on cython to make python bindings for open_jtalk and hts_engine_API.” [source](https://github.com/r9y9/pyopenjtalk)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48877654) · [2](https://github.com/r9y9/pyopenjtalk/pull/17)

### SpeechBrain SoundChoice G2P

**neural-model** · by SpeechBrain · unknown params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2022-07 · maintained

- **What it does:** Sentence-level English G2P that uses surrounding words (and a BERT-style encoder) to choose the right pronunciation for homographs.
- **Good at:** Handles homographs like read, live and lead better than dictionary lookup.
- **Weak at:** English only; heavier than dictionary front ends; modest adoption (under 1k downloads).
- **Research note (no link, unverified):** Mostly cited in papers as the homograph-aware option.
- **Links:** [Hugging Face](https://huggingface.co/speechbrain/soundchoice-g2p) · [Repo](https://github.com/speechbrain/speechbrain)
- **Popularity:** 11,964 GitHub stars · 34 Hugging Face likes · 829 recent downloads · licence on record: apache-2.0

### Charsiu multilingual G2P (byT5 tiny and small)

**neural-model** · by Charsiu project (Univ. of Michigan) · ByT5-tiny (16 layers) to small params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT (repo); model cards show no licence tag · released 2022-08 · stale

- **What it does:** Byte-level T5 models that turn words into phonemes for about 100 languages given a language code.
- **Good at:** One model for many languages; tiny variant runs on CPU; MLX conversions exist.
- **Weak at:** Word-level (no sentence context), so homographs and numbers are not handled; repo not updated since 2022.
- **What people say:** Still downloaded (about 14k for the tiny model, 7k for the small); the Charsiu repo has broken Google Drive links reported in issues.
- **Links:** [Hugging Face](https://huggingface.co/charsiu/g2p_multilingual_byT5_tiny_16_layers_100) · [Repo](https://github.com/lingjzhu/charsiu)
- **Discussion:** [1](https://github.com/lingjzhu/charsiu/issues/41)
- **Popularity:** 358 GitHub stars · 4 Hugging Face likes · 13,859 recent downloads · licence on record: MIT

### DeepPhonemizer

**neural-model** · by Axel Springer AI (as-ideas) · trainable transformer (size depends on config) params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2021-04 · stale

- **What it does:** Train-your-own transformer G2P with pretrained English models; commonly used as the phonemiser in ForwardTacotron-style TTS.
- **Good at:** Easy to train on a custom lexicon for a new language.
- **Weak at:** No new commits since 2023; porting to ONNX or TFLite needed hand work.
- **What people say:** Issues ask for ONNX and TFLite export instructions and about grapheme sets, indicating people want to ship it on-device.
- **Links:** [Repo](https://github.com/axelspringer/DeepPhonemizer)
- **Discussion:** [1](https://github.com/axelspringer/DeepPhonemizer/issues/41) · [2](https://github.com/axelspringer/DeepPhonemizer/issues/23)
- **Popularity:** 437 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “DeepPhonemizer is a library for grapheme to phoneme conversion based on Transformer models.” [source](https://github.com/axelspringer/DeepPhonemizer)

### g2p-en (Kyubyong g2p)

**library** · by community (Kyubyong Park) · small seq2seq for unknown words params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2018-05 · stale

- **What it does:** English G2P using CMUdict lookup, number expansion and a small neural model for out-of-dictionary words; outputs ARPAbet.
- **Good at:** Easy pip install; a default in many older Tacotron-era recipes.
- **Weak at:** Not updated since 2023; contractions and very long numbers produce errors in issues.
- **What people say:** Open issues ask how to get IPA out of the ARPAbet symbols, report errors for contractions like I'm and it's, and a crash for numbers longer than 36 digits.
- **Links:** [Repo](https://github.com/Kyubyong/g2p)
- **Discussion:** [1](https://github.com/Kyubyong/g2p/issues/8) · [2](https://github.com/Kyubyong/g2p/issues/20)
- **Popularity:** 938 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “This module is designed to convert English graphemes (spelling) to phonemes (pronunciation).” [source](https://github.com/Kyubyong/g2p)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It is considered essential in several tasks such as speech synthesis.” [source](https://github.com/Kyubyong/g2p)
- **Discussions that name it:** [1](https://github.com/Kyubyong/g2p/issues/29) · [2](https://github.com/Kyubyong/g2p/issues/2)

### gruut

**library** · by Rhasspy (Michael Hansen) · n/a (lexicons and rules) params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone · licence: MIT · released 2020-10 · stale

- **What it does:** Tokenizer, text cleaner and phonemiser with per-language lexicons that fed Larynx and early Piper voices.
- **Good at:** Pure-Python, lexicon-based phonemes for around ten languages without eSpeak.
- **Weak at:** Repository archived in 2024; Piper moved to eSpeak-based phonemes.
- **Research note (no link, unverified):** Archived upstream; people migrating to eSpeak-based Piper builds.
- **Links:** [Repo](https://github.com/rhasspy/gruut)
- **Popularity:** 332 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “A tokenizer, text cleaner, and IPA phonemizer for several human languages that supports SSML.” [source](https://github.com/rhasspy/gruut)
- **Discussions that name it:** [1](https://github.com/rhasspy/gruut/issues/47) · [2](https://news.ycombinator.com/item?id=30373296) · [3](https://github.com/rhasspy/gruut/issues/9)

### Phonetisaurus

**classical-method** · by community (Josef Novak) · n/a (WFST joint n-gram models) params · needs about 50 MB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2014-06 · stale

- **What it does:** Statistical G2P using weighted finite-state transducers and joint n-gram models; trains from a pronunciation lexicon in minutes on CPU.
- **Good at:** Fast training and inference; very small models; used by linguists, Rhasspy and Mycroft-style stacks.
- **Weak at:** No context awareness; maintainer says he has little time and the project is quiet.
- **What people say:** A thread titled Alive? has the maintainer replying he merges contributions but has little free time; another user built a web training UI and Docker setup for it.
- **Links:** [Repo](https://github.com/AdolfVonKleist/Phonetisaurus)
- **Discussion:** [1](https://github.com/AdolfVonKleist/Phonetisaurus/issues/64)
- **Popularity:** 521 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/AdolfVonKleist/Phonetisaurus/issues/36) · [2](https://github.com/AdolfVonKleist/Phonetisaurus/issues/10) · [3](https://github.com/AdolfVonKleist/Phonetisaurus/issues/3)

## Where to watch

- espeak-ng/espeak-ng
- hexgrad/misaki
- bootphon/phonemizer
- thewh1teagle/phonemizer-fork
- n4ze3m/dizione
- r/LocalLLaMA and r/TextToSpeech
