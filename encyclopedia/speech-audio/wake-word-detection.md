# Wake word detection

*Family: [Speech & audio](README.md) · 11 entries · maturity: mature · researched 2026-12-02*

Listens continuously for a trigger phrase such as Okay Nabu using very little CPU, then wakes the rest of the voice pipeline.

**Uses:** smart-home satellites (ESP32-S3, Raspberry Pi); hands-free agents on a desktop; phone and wearable triggers; custom brand wake words; robot assistants

## State of play

Open wake word is dominated by Home Assistant's two engines: microWakeWord (TFLite, runs on ESP32-S3 and in the Android app, with Okay Nabu, Hey Jarvis and Alexa) and openWakeWord (runs on the server, English only, trained on synthetic Piper speech). Picovoice Porcupine, long the easy option, ended its free tier on 2026-06-30 and Picovoice said no non-commercial tier is planned, pushing hobbyists to open engines. New entrants include NanoWakeWord (training for any device), local-wake (custom phrases without training) and onnx-wakeword (100 KB models for non-English words, runtime Apache-2.0 but custom models paid). Non-English custom wake words and false-activation rates remain the main pain; training notebooks for openWakeWord often break with dependency drift.

## What's still missing

No open engine matches Porcupine's out-of-box quality for non-English custom words; pre-trained openWakeWord models are non-commercial; custom microWakeWord training is fiddly; no recent independent head-to-head benchmark.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ESP-SR WakeNet (Espressif)](#esp-sr-wakenet-espressif) | neural-model | 0.1 GB | ≤16 GB | mcu | MIT (Espressif) | active |
| [Hugging Face wake-word fine-tunes (WakeHuBERT, Reachy wake)](#hugging-face-wake-word-fine-tunes-wakehubert-reachy-wake) | neural-model | 0.2 GB | ≤16 GB | cpu | varies; check cards | active |
| [local-wake](#local-wake) | library | 50 MB | ≤16 GB | cpu | MIT | maintained |
| [microWakeWord](#microwakeword) | neural-model | 1 MB | ≤16 GB | mcu, phone, cpu | Apache-2.0 | active |
| [NanoWakeWord](#nanowakeword) | library | 10 MB | ≤16 GB | cpu, mcu, phone | Apache-2.0 | active |
| [onnx-wakeword](#onnx-wakeword) | library | 1 MB | ≤16 GB | cpu, phone, browser | Apache-2.0 runtime; custom models are sold ($4.9 each) | active |
| [openWakeWord](#openwakeword) | neural-model | 50 MB | ≤16 GB | cpu, phone | Apache-2.0 code; pre-trained models CC BY-NC-SA 4.0 | maintained |
| [Porcupine](#porcupine) | library | 1 MB | ≤16 GB | mcu, phone, browser, cpu | Apache-2.0 repository, but the SDK will not run without a Picovoice AccessKey; free tier ended 2026-06-30 | maintained |
| [sherpa-onnx keyword spotting (as wake word)](#sherpa-onnx-keyword-spotting-as-wake-word) | library | 50 MB | ≤16 GB | cpu, phone, npu, mcu | Apache-2.0 | active |
| [wyoming-openwakeword](#wyoming-openwakeword) | tool-app | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [Mycroft Precise](#mycroft-precise) | neural-model | 10 MB | ≤16 GB | cpu, phone | Apache-2.0 | stale |

## Entries

### ESP-SR WakeNet (Espressif)

**neural-model** · by Espressif · tiny params · needs about 0.1 GB of memory (estimate) · runs on mcu · licence: MIT (Espressif) · released 2022 · active

- **What it does:** Espressif wake word engine; WakeNet10 supports eight languages and WakeNet10s runs on chips without SIMD such as ESP32 and ESP32-C3.
- **Good at:** Wake word on cheap microcontrollers with a vendor-supported audio front-end.
- **Weak at:** Custom wake words need Espressif training; tied to Espressif hardware.
- **What people say:** Users ask which wake words and languages are supported and want custom wake words, and one wants both button and voice triggering with cloud speech-to-text after the wake. Reported issues include wake-up failing depending on the audio channel and residual echo after cancellation.
- **Links:** [Repo](https://github.com/espressif/esp-sr)
- **Discussion:** [1](https://github.com/espressif/esp-sr/issues/88) · [2](https://github.com/espressif/esp-sr/issues/176) · [3](https://github.com/espressif/esp-sr/issues/102) · [4](https://github.com/espressif/esp-sr/issues/206)
- **Popularity:** 1,599 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Espressif wake word engine WakeNet is specially designed to provide a high performance and low memory footprint wake word detection algorithm for users, which enables devices always listen to wake words, such as “Alexa”, “Hi,lexin” and “Hi,ESP”.” [source](https://github.com/espressif/esp-sr)

### Hugging Face wake-word fine-tunes (WakeHuBERT, Reachy wake)

**neural-model** · by community (TigreGotico, Pollen Robotics and others) · tiny to small params · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: varies; check cards · released 2026 · active

- **What it does:** Hub wake-word classifiers built from HuBERT, AST or Whisper-tiny backbones for specific phrases (Hey Orbis, Alexa, Alo Bong in Vietnamese).
- **Good at:** Quick custom phrase demos using Transformers.
- **Weak at:** Very low download counts; heavier than microWakeWord.
- **Research note (no link, unverified):** All have under 1.3k downloads; no discussion.
- **Links:** [Hugging Face](https://huggingface.co/TigreGotico/wakehubert-tiny) · [Repo](https://huggingface.co/pollen-robotics/wake-word-detector)
- **Family** (as declared on Hugging Face): quantized from [facebook/hubert-base-ls960](https://huggingface.co/facebook/hubert-base-ls960)
- **Popularity:** 2 Hugging Face likes · 1,221 recent downloads · licence on record: apache-2.0

### local-wake

**library** · by st-matskevich (community) · needs about 50 MB of memory (estimate) · runs on cpu · licence: MIT · released 2025-08 · maintained

- **What it does:** Detects custom wake phrases from a few recordings without training a model.
- **Good at:** Any language or phrase quickly.
- **Weak at:** Little evidence of accuracy; tiny project.
- **What people say:** Suggested by a Home Assistant forum member as interesting for non-English keywords, with no one reporting results.
- **Links:** [Repo](https://github.com/st-matskevich/local-wake)
- **Discussion:** [1](https://community.home-assistant.io/t/porcupine-free-tier-shutdown-alternatives-for-home-assistant-voice-users/1012382)
- **Popularity:** 64 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “The system is based on feature extraction combined with time-warping comparison against a user-defined reference set.” [source](https://github.com/st-matskevich/local-wake)
- **Discussions that name it:** [1](https://github.com/st-matskevich/local-wake/pull/2) · [2](https://github.com/st-matskevich/local-wake/issues/3) · [3](https://github.com/st-matskevich/local-wake/issues/4)

### microWakeWord

**neural-model** · by Kevin Ahrendt (Open Home Foundation ecosystem) · tiny (INT8 TFLite, Inception-based) params · needs about 1 MB of memory (estimate) · runs on mcu, phone, cpu · licence: Apache-2.0 · released 2023 · active

- **What it does:** A training framework and runtime for small TFLite wake-word models that run on ESP32-S3 and Android, trained from synthetic speech.
- **Good at:** On-device detection on a $10 board with low false activations; the default in ESPHome and Voice PE.
- **Weak at:** Only a few shipped models; custom training is fiddly and one user said a custom model works much worse than the built-in ones.
- **What people say:** A forum reply says microWakeWord is the newer default and should be more accurate than openWakeWord, but a user said their custom model performed poorly next to the built-ins.
- **Links:** [Repo](https://github.com/kahrendt/microWakeWord) · [Home](https://www.home-assistant.io/voice_control/about_wake_word)
- **Discussion:** [1](https://community.home-assistant.io/t/how-can-i-use-a-custom-openwakeword-model-with-home-assistant-voice-preview-edition/1019895) · [2](https://community.home-assistant.io/t/voice-assistant-wake-word-customer-is-crap-built-in-fair-can-i-train-on-windows-no-gpu/1018018)
- **Popularity:** 46 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50566992) · [2](https://news.ycombinator.com/item?id=47411044)

### NanoWakeWord

**library** · by arcosoph (community) · tiny params · needs about 10 MB of memory (estimate) · runs on cpu, mcu, phone · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** A lightweight engine for training custom high-accuracy wake-word models for any device; Pollen Robotics published a Reachy wake model with it.
- **Good at:** Open training pipeline outside the Home Assistant ecosystem.
- **Weak at:** Young project (about 140 stars); little validation.
- **Research note (no link, unverified):** A Show HN drew two points and no comments.
- **Links:** [Hugging Face](https://huggingface.co/pollen-robotics/nanowakeword-wake-up) · [Repo](https://github.com/arcosoph/nanowakeword)
- **Popularity:** 137 GitHub stars · 1 Hugging Face likes · 44 recent downloads · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/arcosoph/nanowakeword/issues/12) · [2](https://github.com/arcosoph/nanowakeword/issues/8) · [3](https://github.com/arcosoph/nanowakeword/issues/10) · [4](https://github.com/arcosoph/nanowakeword/issues/15) · [5](https://github.com/arcosoph/nanowakeword/issues/9)

### onnx-wakeword

**library** · by Voicute · about 100 KB models params · needs about 1 MB of memory (estimate) · runs on cpu, phone, browser · licence: Apache-2.0 runtime; custom models are sold ($4.9 each) · released 2026-11 · active

- **What it does:** An ONNX wake-word runtime for Chinese, English, Japanese, French and German with an automated paid training pipeline; the author cites about 93 percent recall.
- **Good at:** Non-English custom wake words that openWakeWord and microWakeWord handle poorly according to its author.
- **Weak at:** Training pipeline is a paid service; claim comes from the author.
- **What people say:** The author says both open engines are solid for English but their Chinese results were not there; no outside replies read.
- **Links:** [Repo](https://github.com/voicute/onnx-wakeword)
- **Discussion:** [1](https://community.home-assistant.io/t/custom-non-english-wake-words-for-home-assistant-93-recall-fully-offline-onnx-100-kb/1021320)
- **Popularity:** 100 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “One model recognizes multiple keywords: a single inference outputs the probabilities of all keywords at once — no need to run a separate model per keyword.” [source](https://github.com/voicute/onnx-wakeword)
- **Discussions that name it:** [1](https://github.com/voicute/onnx-wakeword/issues/2) · [2](https://github.com/voicute/onnx-wakeword/issues/5) · [3](https://github.com/voicute/onnx-wakeword/issues/4) · [4](https://github.com/voicute/onnx-wakeword/issues/3)

### openWakeWord

**neural-model** · by David Scripka · small (Google audio embedding plus small head) params · needs about 50 MB of memory (estimate) · runs on cpu, phone · licence: Apache-2.0 code; pre-trained models CC BY-NC-SA 4.0 · released 2023 · maintained

- **What it does:** A wake-word framework with pre-trained alexa, hey mycroft, hey jarvis, weather and timer models, trained entirely on synthetic speech; one Raspberry Pi 3 core runs 15-20 models.
- **Good at:** Server-side detection for many satellites; easy custom English words via a Colab notebook.
- **Weak at:** English only; pre-trained models are non-commercial; last tagged release February 2024 and training notebooks break on new Python versions; false activations for some users; too heavy for ESP32.
- **What people say:** Recognised as reliable, but a Japanese user found recognition too low for custom words, and the most-commented issues are Colab training notebooks failing with dependency drift.
- **Links:** [Repo](https://github.com/dscripka/openWakeWord)
- **Discussion:** [1](https://github.com/dscripka/openWakeWord/issues/296) · [2](https://community.home-assistant.io/t/porcupine-free-tier-shutdown-alternatives-for-home-assistant-voice-users/1012382)
- **Popularity:** 2,987 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50382206) · [2](https://news.ycombinator.com/item?id=49079144) · [3](https://github.com/dscripka/openWakeWord/issues/70)

### Porcupine

**library** · by Picovoice · tiny params · needs about 1 MB of memory (estimate) · runs on mcu, phone, browser, cpu · licence: Apache-2.0 repository, but the SDK will not run without a Picovoice AccessKey; free tier ended 2026-06-30 · released 2018 · maintained

- **What it does:** A long-established on-device wake-word engine for nine languages across microcontrollers, mobile, browser and desktop, v4.0 released December 2025.
- **Good at:** Out-of-box accuracy and platform coverage.
- **Weak at:** Needs a key; Picovoice said no non-commercial tier is planned after the free tier shutdown.
- **What people say:** A benchmarker said the older no-subscription version is still comparatively good but does not support custom wake words; users want alternatives.
- **Links:** [Repo](https://github.com/Picovoice/porcupine)
- **Discussion:** [1](https://community.home-assistant.io/t/porcupine-free-tier-shutdown-alternatives-for-home-assistant-voice-users/1012382) · [2](https://community.home-assistant.io/t/fyi-picovoice-confirmed-free-tier-accesskeys-will-stop-working-after-june-30-2026/1012744)
- **Popularity:** 5,034 GitHub stars · licence on record: Apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Porcupine is the right product if you need to detect one or a few static (always-listening) voice commands.” [source](https://github.com/Picovoice/porcupine)
- **Discussions that name it:** [1](https://github.com/Picovoice/porcupine/issues/686)

### sherpa-onnx keyword spotting (as wake word)

**library** · by k2-fsa · 3M params · needs about 50 MB of memory (estimate) · runs on cpu, phone, npu, mcu · licence: Apache-2.0 · released 2023 · active

- **What it does:** Runtime-defined keywords on a 3M streaming zipformer; usable as a wake-word engine on Raspberry Pi and phones.
- **Good at:** Change the wake word without retraining.
- **Weak at:** Chinese and English pretrained models only.
- **Research note (no link, unverified):** See constrained-phrase entry.
- **Links:** [Repo](https://github.com/k2-fsa/sherpa-onnx)
- **Popularity:** 16,401 GitHub stars · licence on record: Apache-2.0

### wyoming-openwakeword

**tool-app** · by Open Home Foundation (Rhasspy) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2023 · maintained

- **What it does:** The Docker and add-on wrapper that serves openWakeWord to Home Assistant over the Wyoming protocol.
- **Good at:** Plugs wake words into Home Assistant satellites; a Raspberry Pi 4 handles about five streaming satellites.
- **Weak at:** Each added assistant adds CPU and network load on the server.
- **What people say:** Forum posts ask how to use a custom server-side model with Voice Preview Edition.
- **Links:** [Repo](https://github.com/rhasspy/wyoming-openwakeword)
- **Discussion:** [1](https://community.home-assistant.io/t/how-can-i-use-a-custom-openwakeword-model-with-home-assistant-voice-preview-edition/1019895)
- **Popularity:** 210 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/rhasspy/wyoming-openwakeword/issues/21) · [2](https://github.com/rhasspy/wyoming-openwakeword/issues/24) · [3](https://github.com/rhasspy/wyoming-openwakeword/issues/13) · [4](https://github.com/rhasspy/wyoming-openwakeword/issues/1) · [5](https://github.com/rhasspy/wyoming-openwakeword/pull/27)

### Mycroft Precise

**neural-model** · by Mycroft AI (community) · small GRU params · needs about 10 MB of memory (estimate) · runs on cpu, phone · licence: Apache-2.0 · released 2018 · stale

- **What it does:** A GRU-based wake-word listener trained from recordings; last pushed in November 2023.
- **Good at:** Historic Linux and Raspberry Pi wake-word option.
- **Weak at:** Unmaintained; needs hundreds of recordings to train.
- **Research note (no link, unverified):** No fresh threads; listed in guides as legacy.
- **Links:** [Repo](https://github.com/MycroftAI/mycroft-precise)
- **Popularity:** 965 GitHub stars · licence on record: Apache-2.0

## Where to watch

- community.home-assistant.io wake-word threads and Voice chapter blogs
- github.com/kahrendt/microWakeWord and github.com/dscripka/openWakeWord
- Jaco-Assistant keyword-spotting benchmark
- huggingface.co/pollen-robotics wake models
- Hark Wake Word for Home Assistant
- espressif/esp-sr (WakeNet) for microcontrollers
- Qualcomm AI Hub and OpenVINO model zoos for ported audio models
