# Constrained-phrase speech recognition

*Family: [Speech & audio](README.md) · 9 entries · maturity: mature · researched 2026-12-02*

Recognises only a known set of phrases, commands or keywords, trading flexibility for speed, accuracy and tiny size.

**Uses:** smart-home voice commands; kiosk and appliance control; game and hands-free controls; microcontroller keyword spotting; intent slots (set a timer for N minutes)

## State of play

For fixed commands the old tricks still win: build a language model or grammar from the exact phrases and decode with a small Kaldi-style engine. Home Assistant's Speech-to-Phrase (successor to Rhasspy-speech) generates a closed-set model from the user's own devices, areas and sentence triggers and answers in under a second on a Raspberry Pi 4 or HA Green, while Whisper handles free-form speech. Vosk lets small models change vocabulary at runtime, PocketSphinx still offers grammar and keyword decoding, and sherpa-onnx has open-vocabulary keyword spotting. Picovoice Rhino does speech-to-intent but needs a licence key. Fully neural tiny keyword classifiers (DS-CNN, AST, wav2vec2 fine-tunes on Speech Commands) cover microcontroller command sets. The practical pain is exact-phrase brittleness: users report misses when they say anything not in the generated list, and run Whisper or Parakeet as a fallback.

## What's still missing

No open, modern neural closed-set recogniser with easy grammar support; users still stack Kaldi graphs or run full ASR as fallback; constrained decoding in Whisper or Parakeet is not an easy supported feature.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ESP-SR MultiNet (Espressif)](#esp-sr-multinet-espressif) | neural-model | 0.1 GB | ≤16 GB | mcu | MIT (Espressif) | active |
| [Moonshine intent recognition](#moonshine-intent-recognition) | library | 0.2 GB | ≤16 GB | cpu, phone, mcu, browser | MIT | active |
| [Picovoice Rhino (speech-to-intent)](#picovoice-rhino-speech-to-intent) | library | 50 MB | ≤16 GB | cpu, phone, browser, mcu | Apache-2.0 code but a Picovoice AccessKey is required (see Porcupine entry) | maintained |
| [PocketSphinx](#pocketsphinx) | classical-method | 50 MB | ≤16 GB | cpu, phone, mcu | BSD-style (see repo) | maintained |
| [sherpa-onnx keyword spotting](#sherpa-onnx-keyword-spotting) | library | 50 MB | ≤16 GB | cpu, phone, npu, mcu | Apache-2.0 | active |
| [Speech Commands keyword classifiers (DS-CNN, AST, wav2vec2)](#speech-commands-keyword-classifiers-ds-cnn-ast-wav2vec2) | neural-model | 1 MB | ≤16 GB | mcu, cpu, phone | varies; check each card | maintained |
| [Speech-to-Phrase](#speech-to-phrase) | tool-app | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Vosk with grammar and dynamic vocabulary](#vosk-with-grammar-and-dynamic-vocabulary) | library | 0.3 GB | ≤16 GB | cpu, phone, mcu | Apache-2.0 | active |
| [Rhasspy-speech](#rhasspy-speech) | tool-app | 0.5 GB | ≤16 GB | cpu | MIT | superseded |

## Entries

### ESP-SR MultiNet (Espressif)

**neural-model** · by Espressif · tiny params · needs about 0.1 GB of memory (estimate) · runs on mcu · licence: MIT (Espressif) · released 2022 · active

- **What it does:** Offline command-word recogniser for a few hundred phrases on ESP32-S3 class chips.
- **Good at:** Command recognition with no cloud, on a microcontroller.
- **Weak at:** Fixed phrase list; limited languages.
- **What people say:** Users on ESP32-S3 boards ask how to switch command recognition to Chinese, and one reports that command words stop being recognized after the wake-up flow moves to a different audio channel. Others ask about residual echo after cancellation and how to feed digital I2S microphone data into the recogniser.
- **Links:** [Repo](https://github.com/espressif/esp-sr)
- **Discussion:** [1](https://github.com/espressif/esp-sr/issues/100) · [2](https://github.com/espressif/esp-sr/issues/102) · [3](https://github.com/espressif/esp-sr/issues/206) · [4](https://github.com/espressif/esp-sr/issues/30)
- **Popularity:** 1,599 GitHub stars
- **When to use it, from the project's page** (picked by a model, not rewritten): “Currently, Espressif MultiNet supports up to 300 Chinese or English speech commands, such as “打开空调” (Turn on the air conditioner) and “打开卧室灯” (Turn on the bedroom light).” [source](https://github.com/espressif/esp-sr)

### Moonshine intent recognition

**library** · by Moonshine AI · needs about 0.2 GB of memory (estimate) · runs on cpu, phone, mcu, browser · licence: MIT · released 2026 · active

- **What it does:** Maps transcribed speech to command intents inside the Moonshine Voice toolkit, aimed at low-power voice control.
- **Good at:** Command and intent handling bundled with a fast streaming recogniser.
- **Weak at:** Little documentation beyond the toolkit README; scope of the intent engine is not spelled out there.
- **What people say:** The related Micro thread praised the size and questioned accuracy for real use.
- **Links:** [Repo](https://github.com/moonshine-ai/moonshine)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48911793)
- **Popularity:** 11,660 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Moonshine Voice is an open source AI toolkit for developers building real-time voice agents and applications.” [source](https://github.com/moonshine-ai/moonshine)

### Picovoice Rhino (speech-to-intent)

**library** · by Picovoice · needs about 50 MB of memory (estimate) · runs on cpu, phone, browser, mcu · licence: Apache-2.0 code but a Picovoice AccessKey is required (see Porcupine entry) · released 2019 · maintained

- **What it does:** Infers intents and slots (set a timer for five minutes) directly from speech using context grammars built in the Picovoice Console.
- **Good at:** Accurate small-vocabulary commands on microcontrollers and phones.
- **Weak at:** Keyed SDK; the Porcupine free tier shut on 2026-06-30 and Picovoice said no non-commercial tier is planned; the same key policy is assumed for Rhino but should be checked.
- **What people say:** The Home Assistant community reaction to the Picovoice free-tier shutdown was to look for open alternatives.
- **Links:** [Repo](https://github.com/Picovoice/rhino)
- **Discussion:** [1](https://community.home-assistant.io/t/porcupine-free-tier-shutdown-alternatives-for-home-assistant-voice-users/1012382)
- **Popularity:** 720 GitHub stars · licence on record: Apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Rhino is the right choice if the domain of voice interactions is specific (limited).” [source](https://github.com/Picovoice/rhino)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=29566398)

### PocketSphinx

**classical-method** · by CMU Sphinx · needs about 50 MB of memory (estimate) · runs on cpu, phone, mcu · licence: BSD-style (see repo) · released 2006 · maintained

- **What it does:** A small C speech recogniser with JSGF grammar and keyword-spotting modes.
- **Good at:** Fixed command sets on tiny hardware; runs with almost no memory.
- **Weak at:** Dated acoustic models; poor on open dictation and accents.
- **Research note (no link, unverified):** Still occasionally pushed on GitHub but rarely recommended over Vosk for new work.
- **Links:** [Repo](https://github.com/cmusphinx/pocketsphinx)
- **Popularity:** 4,354 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9660617) · [2](https://github.com/cmusphinx/pocketsphinx/issues/275)

### sherpa-onnx keyword spotting

**library** · by k2-fsa · 3M (zh-en zipformer KWS) params · needs about 50 MB of memory (estimate) · runs on cpu, phone, npu, mcu · licence: Apache-2.0 · released 2023 · active

- **What it does:** A streaming open-vocabulary keyword spotter you give a list of phrases at run time, packaged for Raspberry Pi, Android, RK NPUs and more.
- **Good at:** Arbitrary keywords without retraining on a 3M-parameter model.
- **Weak at:** Pretrained spotters are mainly Chinese and English; documentation is package-list style.
- **Research note (no link, unverified):** An Ascend-targeted packaging of the 2025-12 3M model is on the Hub.
- **Links:** [Hugging Face](https://huggingface.co/openEuler/sherpa-kws) · [Repo](https://github.com/k2-fsa/sherpa-onnx)
- **Popularity:** 16,401 GitHub stars · licence on record: apache-2.0

### Speech Commands keyword classifiers (DS-CNN, AST, wav2vec2)

**neural-model** · by community / MIT / NXP · about 0.02M (DS-CNN) to 87M (AST) params · needs about 1 MB of memory (estimate) · runs on mcu, cpu, phone · licence: varies; check each card · released 2018 · maintained

- **What it does:** Classifiers over the Google Speech Commands set (about 35 short words) from tiny depthwise-separable CNNs on microcontrollers to Audio Spectrogram Transformers.
- **Good at:** Yes/no/stop/go-style controls on microcontrollers with kilobytes of memory.
- **Weak at:** Fixed small vocabulary; mostly English; poor in noise unless retrained.
- **Research note (no link, unverified):** Many tutorial-grade fine-tunes on the Hub with tiny download counts; used as teaching baselines more than products.
- **Links:** [Hugging Face](https://huggingface.co/MIT/ast-finetuned-speech-commands-v2) · [Repo](https://huggingface.co/nxp/keyword-spotting-dscnn-imx)
- **Popularity:** 19 Hugging Face likes · 5,428 recent downloads · licence on record: bsd-3-clause

### Speech-to-Phrase

**tool-app** · by Open Home Foundation · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2025-02 · active

- **What it does:** A fast, closed-set local recogniser for Home Assistant that builds a custom model from your entities, areas and sentence triggers and serves it over the Wyoming protocol.
- **Good at:** Sub-second command recognition on a Raspberry Pi 4 or Home Assistant Green with no GPU.
- **Weak at:** Only knows phrases it generated: timers with arbitrary names, shopping lists and broadcasts do not work out of the box; numbers can be mangled.
- **What people say:** One user found it failed whenever phrases were not exact and wired in a Whisper fallback; GitHub issues show repeated number-handling glitches in French and other languages (units repeated in words) and crash loops after HA updates, while Parakeet v3 did not show those artefacts.
- **Links:** [Repo](https://github.com/OHF-Voice/speech-to-phrase) · [Home](https://home-assistant.io/blog/2025/02/13/voice-chapter-9-speech-to-phrase)
- **Discussion:** [1](https://community.home-assistant.io/t/speech-to-phrase-fallback-to-faster-whisper-no-cloud/997205) · [2](https://github.com/OHF-Voice/speech-to-phrase/issues/123)
- **Popularity:** 364 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50013475) · [2](https://github.com/OHF-Voice/speech-to-phrase/pull/146) · [3](https://github.com/OHF-Voice/speech-to-phrase/issues/130)

### Vosk with grammar and dynamic vocabulary

**library** · by Alpha Cephei · 31M-82M small models params · needs about 0.3 GB of memory (estimate) · runs on cpu, phone, mcu · licence: Apache-2.0 · released 2019 · active

- **What it does:** Small Vosk models accept a runtime phrase list or grammar so the recogniser only returns words from that set.
- **Good at:** Offline command control on a Pi or phone in dozens of languages, with instant streaming results.
- **Weak at:** Big models cannot change vocabulary at runtime except specific lgraph builds.
- **What people say:** Used as a staple small recogniser in embedded-voice discussions alongside openWakeWord.
- **Links:** [Repo](https://github.com/alphacep/vosk-api) · [Home](https://alphacephei.com/vosk/models)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48911793)
- **Popularity:** 15,302 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Vosk is an offline open source speech recognition toolkit.” [source](https://github.com/alphacep/vosk-api)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Vosk is an offline open source speech recognition toolkit.” [source](https://github.com/alphacep/vosk-api)

### Rhasspy-speech

**tool-app** · by Rhasspy (Michael Hansen) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released 2024 · superseded

- **What it does:** The Kaldi-based closed-grammar recogniser that preceded Speech-to-Phrase; the repository is archived.
- **Good at:** Template-based sentence grammars compiled into fast decoders.
- **Weak at:** Archived; replaced by Speech-to-Phrase.
- **What people say:** Superseded in Home Assistant by Speech-to-Phrase; forum threads about it are older.
- **Links:** [Repo](https://github.com/rhasspy/rhasspy-speech)
- **Discussion:** [1](https://community.home-assistant.io/t/assist-rhasspy-speech-for-speech-to-text/815404)
- **Popularity:** 56 GitHub stars · licence on record: MIT

## Where to watch

- github.com/OHF-Voice/speech-to-phrase issues
- Home Assistant Voice chapter blog posts
- alphacephei.com/vosk
- github.com/k2-fsa/sherpa-onnx
- TinyML Foundation keyword-spotting benchmarks
