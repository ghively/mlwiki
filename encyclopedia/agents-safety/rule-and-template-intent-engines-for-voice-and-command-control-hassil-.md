# Rule and template intent engines for voice and command control (HassIL, Rhino grammars)

*Family: [Agents & safety](README.md) · 12 entries · maturity: mature · researched 2026-12-02*

Deterministic parsers that match a spoken or typed command against hand-written sentence templates or grammars and return an intent plus slots, with no LLM in the loop.

**Uses:** Home Assistant Assist local voice control; Offline voice commands on microcontrollers and Raspberry Pi; Fast first stage before an LLM fallback for open-ended requests; Restricted-vocabulary speech recognition for appliances and kiosks

## State of play

Template engines are the dependable core of local voice assistants: Home Assistant's Assist matches sentences with HassIL templates (alternatives, optional words, permutations, slot lists) against its Intents repository, in dozens of languages, and only then optionally hands off to an LLM. Speech-to-Phrase is the matching speech side: a recogniser that only knows the phrases your templates and entity names generate, so it is fast and accurate on a Raspberry Pi; its development has moved into the OHF-Voice apps repository and been rewritten around a constrained CTC decoder. Picovoice's Rhino does the same idea on-device, going straight from audio to intent, but is a proprietary engine that needs an AccessKey even though the SDK repository is Apache-2.0. Older open stacks (Rhasspy 2.5, voice2json, Snips NLU, Mycroft Padatious and Adapt) are archived or stale; OpenVoiceOS maintains Padatious-style intents and a regex drop-in, Padacioso. Weak spots are brittleness to phrasing, per-language template effort and conflicting priorities between standalone parsers and the full platform.

## What's still missing

Nothing open combines Rhino-style audio-to-intent on microcontrollers with open weights and a self-hosted grammar tool; Rhino remains a proprietary engine with a free tier.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Adapt Intent Parser](#adapt-intent-parser) | classical-method | ? | ? | cpu | Apache-2.0 | maintained |
| [HassIL (Home Assistant Intent Language)](#hassil-home-assistant-intent-language) | library | ? | ? | cpu, phone | Apache-2.0 | active |
| [Home Assistant Intents (sentence and test data)](#home-assistant-intents-sentence-and-test-data) | classical-method | ? | ? | cpu | CC-BY-4.0 | active |
| [OpenVoiceOS core intent pipeline (Padatious, Adapt, Padacioso plugins)](#openvoiceos-core-intent-pipeline-padatious-adapt-padacioso-plugins) | tool-app | 0.3 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Padacioso](#padacioso) | library | ? | ? | cpu | Apache-2.0 | maintained |
| [Picovoice Rhino Speech-to-Intent](#picovoice-rhino-speech-to-intent) | neural-model | 50 MB | ≤16 GB | cpu, mcu, phone, browser, apple | SDK repo Apache-2.0; engine and models proprietary, free tier needs a Picovoice AccessKey | active |
| [Rasa Open Source NLU](#rasa-open-source-nlu) | library | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [Speech-to-Phrase](#speech-to-phrase) | tool-app | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Vosk grammar-constrained recognition](#vosk-grammar-constrained-recognition) | library | 0.3 GB | ≤16 GB | cpu, phone, mcu | Apache-2.0 | active |
| [Padatious](#padatious) | neural-model | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | stale |
| [Rhasspy 2.5, rhasspy-nlu and voice2json](#rhasspy-25-rhasspy-nlu-and-voice2json) | tool-app | 0.3 GB | ≤16 GB | cpu | MIT | superseded |
| [Snips NLU](#snips-nlu) | neural-model | 0.2 GB | ≤16 GB | cpu | Apache-2.0 | stale |

## Entries

### Adapt Intent Parser

**classical-method** · by Mycroft AI · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2015-09 · maintained

- **What it does:** Keyword and entity-based intent parser: you declare required and optional vocabulary and it scores matches.
- **Good at:** Deterministic and explainable.
- **Weak at:** Needs careful vocabulary design; weaker on free phrasing.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Still shipped inside OpenVoiceOS.
- **Links:** [Repo](https://github.com/MycroftAI/adapt)
- **Popularity:** 720 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=13315217) · [2](https://github.com/MycroftAI/adapt/pull/122) · [3](https://github.com/MycroftAI/adapt/pull/52)

### HassIL (Home Assistant Intent Language)

**library** · by Open Home Foundation (OHF-Voice) · memory need unknown · runs on cpu, phone · licence: Apache-2.0 · released 2022-12 · active

- **What it does:** Python parser and matcher for Home Assistant's sentence-template language: alternatives (a\|b), optional \[words\], permutations, slot lists and ranges, with area and entity-name slots filled from your home.
- **Good at:** Fast, deterministic, offline; tiny CPU cost; sentences can be sampled for testing; the core of Assist's default engine.
- **Weak at:** Only understands phrasings someone wrote; behaves differently standalone vs inside Home Assistant unless you use recognize_best; multi-language coverage depends on community language leaders.
- **What people say:** A user found standalone hassil gave different results from Home Assistant on the same test; the maintainer replied to use recognize_best in hassil 2.0 to get the same behaviour, and others also reported priority differences.
- **Links:** [Repo](https://github.com/OHF-Voice/hassil)
- **Discussion:** [1](https://github.com/OHF-Voice/hassil/issues/117)
- **Popularity:** 123 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/OHF-Voice/hassil/pull/80) · [2](https://github.com/OHF-Voice/hassil/pull/172)

### Home Assistant Intents (sentence and test data)

**classical-method** · by Open Home Foundation · memory need unknown · runs on cpu · licence: CC-BY-4.0 · released 2022-12 · active

- **What it does:** The community-maintained repository of intent definitions, template sentences, responses and tests per language that HassIL consumes; each language has a named leader and a progress page.
- **Good at:** Large multilingual coverage of lights, climate, covers, media, timers and shopping lists; validated by shipped tests.
- **Weak at:** Uneven quality between languages; new commands need template edits, not prompts.
- **Research note (no link, unverified):** Contributors regularly debate how to express phrasings in templates; the repo is where new languages and sentences are now directed.
- **Links:** [Repo](https://github.com/OHF-Voice/intents)
- **Popularity:** 638 GitHub stars · licence on record: CC-BY-4.0
- **Discussions that name it:** [1](https://github.com/OHF-Voice/intents/pull/3945) · [2](https://github.com/OHF-Voice/intents/pull/3952) · [3](https://github.com/OHF-Voice/intents/pull/3930) · [4](https://github.com/OHF-Voice/intents/pull/2080) · [5](https://github.com/OHF-Voice/intents/pull/1996)

### OpenVoiceOS core intent pipeline (Padatious, Adapt, Padacioso plugins)

**tool-app** · by OpenVoiceOS · tiny params · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2021-02 · active

- **What it does:** The Mycroft-descended open voice platform that runs several intent engines in a priority pipeline (exact, keyword and fuzzy) with optional LLM fallback.
- **Good at:** Plugin pipeline; keeps the Mycroft skill ecosystem alive.
- **Weak at:** Smaller community than Home Assistant; configuration is more manual.
- **What people say:** Recent core PRs make the intent pipeline pluggable, adding a plugin factory for pipeline stages with companion Padacioso and Adapt pipeline plugins, plus opt-in latency metrics.
- **Links:** [Repo](https://github.com/OpenVoiceOS/ovos-core)
- **Discussion:** [1](https://github.com/OpenVoiceOS/ovos-core/pull/570) · [2](https://github.com/OpenVoiceOS/ovos-core/pull/844)
- **Popularity:** 304 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/OpenVoiceOS/ovos-core/pull/27)

### Padacioso

**library** · by OpenVoiceOS · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2021-04 · maintained

- **What it does:** Dependency-light regex-based intent parser that reads the same intent files as Padatious (alternation, \[optional\], {entity} capture with type hints, fuzzy fallback) and acts as a drop-in replacement.
- **Good at:** No neural net or heavy dependencies; deterministic; good on tiny hardware.
- **Weak at:** Exact-ish matching; fuzzy fallback only; very small project.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Used inside the OpenVoiceOS pipeline.
- **Links:** [Repo](https://github.com/OpenVoiceOS/padacioso)
- **Popularity:** 1 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Padacioso is a dependency-light intent parser for OpenVoiceOS.” [source](https://github.com/OpenVoiceOS/padacioso)
- **Discussions that name it:** [1](https://github.com/OpenVoiceOS/padacioso/pull/49) · [2](https://github.com/OpenVoiceOS/padacioso/pull/44)

### Picovoice Rhino Speech-to-Intent

**neural-model** · by Picovoice · tiny (on-device) params · needs about 50 MB of memory (estimate) · runs on cpu, mcu, phone, browser, apple · licence: SDK repo Apache-2.0; engine and models proprietary, free tier needs a Picovoice AccessKey · released 2018-10 · active

- **What it does:** Goes straight from audio to intent and slots within a grammar you design in Picovoice Console (the 'context'), without producing a transcript; runs from Arm Cortex-M to browsers.
- **Good at:** True on-device operation on microcontrollers; low latency; no ASR to tune.
- **Weak at:** Contexts are built with Picovoice's online console and need an AccessKey; extra languages are for commercial customers; not open weights.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Common recommendation for fixed-vocabulary embedded products, with the caveat that it is a vendor service for building contexts.
- **Links:** [Repo](https://github.com/Picovoice/rhino) · [Home](https://picovoice.ai)
- **Popularity:** 720 GitHub stars · licence on record: Apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Rhino is the right choice if the domain of voice interactions is specific (limited).” [source](https://github.com/Picovoice/rhino)

### Rasa Open Source NLU

**library** · by Rasa · small (DIET transformer classifier) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2016-10 · maintained

- **What it does:** Open-source framework for intent classification, entity extraction and dialogue management trained on your own examples; heavier than template engines.
- **Good at:** Handles paraphrase better than templates; large community and docs.
- **Weak at:** Heavier training and ops; the company's focus has shifted to its commercial product.
- **What people say:** Described as a pre-LLM NLU stack that scores intents with small ML models. One project used it as the intent layer with GPT-3 fallback for unmatched requests, and another built a dialogue manager on top of it while keeping the NLU component swappable. Its move to TensorFlow 2 added the DIETClassifier.
- **Links:** [Repo](https://github.com/RasaHQ/rasa)
- **Discussion:** [1](https://news.ycombinator.com/item?id=35860122) · [2](https://news.ycombinator.com/item?id=17586121) · [3](https://news.ycombinator.com/item?id=44328108) · [4](https://github.com/RasaHQ/rasa/pull/5266)
- **Popularity:** 21,406 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Rasa is an open source machine learning framework for automating text and voice-based conversations.” [source](https://github.com/RasaHQ/rasa)

### Speech-to-Phrase

**tool-app** · by Open Home Foundation · tiny (Kaldi language models; new CTC decoder in apps repo) params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2025-01 · active

- **What it does:** Local speech-to-text restricted to the phrases your Home Assistant templates and exposed entities can generate; it answers 'which of the phrases I know did the user say' instead of transcribing freely.
- **Good at:** Fast and accurate on a Raspberry Pi-class box; no cloud; pairs naturally with HassIL.
- **Weak at:** Not general dictation; only commands in the template set; the repo notes development has moved to OHF-Voice/apps and been rewritten.
- **What people say:** Users find the predefined sentence templates cause false positives, which led to a PR adding a flag to skip them. Numeric phrases such as volume settings often fail to match. One user's own phrase tests found it less accurate than Vosk with a phrase grammar, and a crash-loop bug was reported on a long-running Home Assistant install. Community contributions add German and Spanish phrase sets.
- **Links:** [Repo](https://github.com/OHF-Voice/speech-to-phrase)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50013475) · [2](https://github.com/OHF-Voice/speech-to-phrase/issues/130) · [3](https://github.com/OHF-Voice/speech-to-phrase/pull/146) · [4](https://github.com/OHF-Voice/speech-to-phrase/issues/123) · [5](https://github.com/OHF-Voice/speech-to-phrase/issues/125) · [6](https://github.com/OHF-Voice/speech-to-phrase/pull/90)
- **Popularity:** 364 GitHub stars · licence on record: Apache-2.0

### Vosk grammar-constrained recognition

**library** · by Alpha Cephei · 50 MB-class models params · needs about 0.3 GB of memory (estimate) · runs on cpu, phone, mcu · licence: Apache-2.0 · released 2019-09 · active

- **What it does:** Offline Kaldi-based recogniser that can be given a closed list of phrases (a grammar) at runtime to restrict what it will hear.
- **Good at:** Tiny models for Raspberry Pi and Android; runtime grammar swapping.
- **Weak at:** Smaller accuracy ceiling than Whisper-class models for free speech.
- **What people say:** Users ask how to use it from C# with a microphone and report a NuGet type-initializer error. One reports GPU decoding failing inside a Docker container. Others ask about React Native integration and fine-tuning scripts, and a transcriber script for audio files was contributed.
- **Links:** [Repo](https://github.com/alphacep/vosk-api)
- **Discussion:** [1](https://github.com/alphacep/vosk-api/issues/438) · [2](https://github.com/alphacep/vosk-api/issues/325) · [3](https://github.com/alphacep/vosk-api/issues/74) · [4](https://github.com/alphacep/vosk-api/pull/851) · [5](https://github.com/alphacep/vosk-api/issues/185)
- **Popularity:** 15,302 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Vosk is an offline open source speech recognition toolkit.” [source](https://github.com/alphacep/vosk-api)

### Padatious

**neural-model** · by Mycroft AI · tiny (small feed-forward nets) params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2017-07 · stale

- **What it does:** Neural-network intent parser that learns from example sentences with {entity} slots; a Mycroft staple.
- **Good at:** Works from a handful of examples; no GPU.
- **Weak at:** Unmaintained upstream since 2021 (OpenVoiceOS continues a fork); needs build tools.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Historic Mycroft user favourite, now largely replaced by templates.
- **Links:** [Repo](https://github.com/MycroftAI/padatious)
- **Popularity:** 161 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=31930007) · [2](https://github.com/MycroftAI/padatious/pull/27) · [3](https://github.com/MycroftAI/padatious/pull/12) · [4](https://github.com/MycroftAI/padatious/pull/24) · [5](https://github.com/MycroftAI/padatious/pull/18)

### Rhasspy 2.5, rhasspy-nlu and voice2json

**tool-app** · by Michael Hansen (synesthesiam) / Rhasspy · tiny params · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: MIT · released 2019-12 · superseded

- **What it does:** Offline voice assistant toolkits with a JSGF-like template language (sentences.ini) compiled to a fast intent grammar plus matching speech decoding; the ideas fed into Home Assistant's Assist and HassIL.
- **Good at:** Elegant template syntax; fully offline.
- **Weak at:** All three repositories are archived.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Historic reference; the same author now works on HassIL and Speech-to-Phrase.
- **Links:** [Repo](https://github.com/rhasspy/rhasspy)
- **Popularity:** 2,751 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/rhasspy/rhasspy/issues/183) · [2](https://github.com/rhasspy/rhasspy/issues/113) · [3](https://github.com/rhasspy/rhasspy/issues/265) · [4](https://github.com/rhasspy/rhasspy/issues/209) · [5](https://github.com/rhasspy/rhasspy/issues/35)

### Snips NLU

**neural-model** · by Snips (now Sonos) · tiny (CRF plus classifier) params · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2017-02 · stale

- **What it does:** Python library that trains an intent classifier and slot tagger from a small annotated dataset; once the standard offline NLU.
- **Good at:** Works from few examples; offline.
- **Weak at:** Not updated since 2023; supports few languages' resources.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Mentioned mainly as a legacy option when migrating to template engines.
- **Links:** [Repo](https://github.com/snipsco/snips-nlu)
- **Popularity:** 3,971 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=18553298) · [2](https://news.ycombinator.com/item?id=17883568) · [3](https://news.ycombinator.com/item?id=17704628) · [4](https://news.ycombinator.com/item?id=17180223) · [5](https://news.ycombinator.com/item?id=16696090) · [6](https://github.com/snipsco/snips-nlu/pull/13)

## Where to watch

- github.com/OHF-Voice (intents, hassil, speech-to-phrase, apps)
- Home Assistant voice release notes and the Assist forum category
- github.com/OpenVoiceOS
- r/homeassistant
- Picovoice blog
