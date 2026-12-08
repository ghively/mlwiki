# Keyword spotting on microcontrollers

*Family: [Tiny, TinyML & on-device](README.md) · 19 entries · maturity: mature · researched 2026-12-02*

Always-on tiny neural networks that listen to a microphone stream and fire when they hear a wake word or one of a few command words, running in kilobytes of RAM on a microcontroller.

**Uses:** wake words ('okay nabu', 'hey jarvis') on ESP32 voice satellites; offline voice commands for appliances; battery-powered always-listening sensors; benchmarking MCUs and NPUs; first stage that wakes a bigger speech model

## State of play

Keyword spotting is the canonical TinyML workload. The reference stack is TensorFlow Lite for Microcontrollers with the micro_speech example (a model under 20 kB that spots 'yes' and 'no'), the Speech Commands dataset, and MLPerf Tiny's DS-CNN benchmark; Arm's ML-Zoo ships ready int8 KWS models. For real wake words, the practical open choices are the Open Home Foundation's microWakeWord (streaming MixConv models for ESP32-S3-class chips, used by the Home Assistant Voice Preview Edition), Espressif's ESP-SR with WakeNet and MultiNet (very active in 2026: WakeNet10 in eight languages, WakeNet10s for chips without SIMD, and up to 300 offline command phrases) and, on Linux-class boards, openWakeWord (whose pretrained models are non-commercial). sherpa-onnx's 3M-parameter zipformer open-vocabulary KWS and WeNet's WeKws cover arbitrary-phrase spotting. The real difficulty is not accuracy on test sets but false accepts over hours of ambient audio and training a good custom word: microWakeWord's own README says training a good model is still difficult and for advanced users. Users on HN say cheap ESP32 microphones often failed to hear the word even in quiet rooms, so hardware matters as much as the model. Closed options (Picovoice Porcupine, Sensory, vendor SDKs) remain common in products. Home Assistant's guidance is that openWakeWord runs on the server because it is too large for low-power satellites, whereas microWakeWord runs on the device. Newer entrants (livekit-wakeword, horchd, pyopen-wakeword) target custom phrases and easier training, but no independent false-accept comparison exists; hosted training sites are vendor-written and should be checked for commercial licence terms.

## What's still missing

No open, commercially licensed library of high-quality pretrained wake words exists for MCUs outside Espressif's own: openWakeWord models are non-commercial, microWakeWord has only a handful of good words, and custom-word training remains hard. There is also no open KWS model that is both kilobyte-sized and open-vocabulary.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Edge Impulse](#edge-impulse) | tool-app | ? | ? | mcu, cpu, npu | proprietary platform with a free developer tier; exported inference libraries run locally (check terms) | active |
| [ESP-SR MultiNet (offline speech commands)](#esp-sr-multinet-offline-speech-commands) | neural-model | 2 MB | ≤16 GB | mcu | Espressif licence (restricted MIT for Espressif products) | active |
| [ESP-SR WakeNet (WakeNet9 / 9s / 9l / 10 / 10s)](#esp-sr-wakenet-wakenet9--9s--9l--10--10s) | neural-model | 0 MB | ≤16 GB | mcu, npu | Espressif licence: MIT text restricted to use on Espressif products (code and models) | active |
| [horchd](#horchd) | tool-app | 20 MB | ≤16 GB | cpu | not checked (see repository) | active |
| [livekit-wakeword](#livekit-wakeword) | library | 10 MB | ≤16 GB | cpu, browser, phone, mcu | Apache-2.0 | active |
| [local-wake](#local-wake) | tool-app | 50 MB | ≤16 GB | cpu | MIT | active |
| [microWakeWord](#microwakeword) | library | 0 MB | ≤16 GB | mcu, cpu | Apache-2.0 (code); individual community wake-word models carry their own licences, some non-commercial | active |
| [MLPerf Tiny keyword spotting (DS-CNN)](#mlperf-tiny-keyword-spotting-ds-cnn) | neural-model | 0 MB | ≤16 GB | mcu, npu | Apache-2.0 | maintained |
| [NXP eIQ keyword spotting (DS-CNN and micro-speech LSTM)](#nxp-eiq-keyword-spotting-ds-cnn-and-micro-speech-lstm) | neural-model | 1 MB | ≤16 GB | mcu, npu | Apache-2.0 (DS-CNN) and MIT (LSTM) per Hub cards | active |
| [openWakeWord](#openwakeword) | neural-model | 50 MB | ≤16 GB | cpu, phone | Apache-2.0 (code); all pretrained models CC-BY-NC-SA-4.0 (non-commercial) | maintained |
| [Picovoice Porcupine](#picovoice-porcupine) | tool-app | 1 MB | ≤16 GB | mcu, cpu, phone, browser | proprietary SDK, free personal tier and paid commercial plans (not open weights; check Picovoice terms) | active |
| [sherpa-onnx keyword spotting (zipformer 3M)](#sherpa-onnx-keyword-spotting-zipformer-3m) | neural-model | 20 MB | ≤16 GB | cpu, phone, npu, browser | Apache-2.0 | active |
| [Silero VAD](#silero-vad) | neural-model | 10 MB | ≤16 GB | cpu, browser, phone | MIT | active |
| [TFLite Micro micro_speech](#tflite-micro-micro_speech) | neural-model | 0 MB | ≤16 GB | mcu, cpu | Apache-2.0 | maintained |
| [WeKws (WeNet keyword spotting)](#wekws-wenet-keyword-spotting) | library | 20 MB | ≤16 GB | cpu, phone, mcu | Apache-2.0 | maintained |
| [Willow (ESP32-S3-BOX voice assistant)](#willow-esp32-s3-box-voice-assistant) | tool-app | 2 MB | ≤16 GB | mcu | Apache-2.0 | maintained |
| [Arm ML-Zoo keyword spotting models](#arm-ml-zoo-keyword-spotting-models) | neural-model | 0 MB | ≤16 GB | mcu, npu | Apache-2.0 (repository) | stale |
| [Hugging Face wav2vec2 / AST keyword-spotting fine-tunes](#hugging-face-wav2vec2--ast-keyword-spotting-fine-tunes) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, browser | Apache-2.0 / BSD-3-Clause | stale |
| [Mycroft Precise](#mycroft-precise) | neural-model | 20 MB | ≤16 GB | cpu | Apache-2.0 | stale |

## Entries

### Edge Impulse

**tool-app** · by Edge Impulse (Qualcomm) · memory need unknown · runs on mcu, cpu, npu · licence: proprietary platform with a free developer tier; exported inference libraries run locally (check terms) · released unknown · active

- **What it does:** A hosted TinyML studio for collecting audio, training keyword-spotting and other sensor models and exporting C++ libraries to Cortex-M, ESP32 and other targets; acquired by Qualcomm in March 2025.
- **Good at:** The fastest path from recordings to a flashed KWS model; broad hardware support.
- **Weak at:** Not open source and cloud-dependent for training; terms and pricing can change after the acquisition.
- **What people say:** HN noted the Qualcomm acquisition and an official Rust library; many hardware tutorials use it, though open-source-minded users prefer microWakeWord or TFLM.
- **Links:** [Home](https://www.edgeimpulse.com/blog/edge-impulse-qualcomm-acquisition/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43318195)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44162037) · [2](https://news.ycombinator.com/item?id=41101076) · [3](https://news.ycombinator.com/item?id=41086380)

### ESP-SR MultiNet (offline speech commands)

**neural-model** · by Espressif · small params · needs about 2 MB of memory (estimate) · runs on mcu · licence: Espressif licence (restricted MIT for Espressif products) · released unknown · active

- **What it does:** Offline recogniser for up to 300 Chinese or English phrases (for example 'turn on the air conditioner'), configurable without retraining, that runs on ESP32-S3 and P4.
- **Good at:** Fully offline command sets on a 3-dollar-class chip.
- **Weak at:** Closed vocabulary; Espressif-only; English and Chinese only.
- **What people say:** No dedicated discussion found; it is the command-recognition half of ESP-SR, used in ESP32 voice projects.
- **Links:** [Repo](https://github.com/espressif/esp-sr)
- **Discussion:** [1](https://news.ycombinator.com/item?id=35948462)
- **Popularity:** 1,599 GitHub stars

### ESP-SR WakeNet (WakeNet9 / 9s / 9l / 10 / 10s)

**neural-model** · by Espressif · small (tens of KB-class; vendor does not publish counts) params · needs about 0 MB of memory (estimate) · runs on mcu, npu · licence: Espressif licence: MIT text restricted to use on Espressif products (code and models) · released 2026-08 · active

- **What it does:** Espressif's wake-word engine inside ESP-SR, part of a speech stack with audio front-end (AEC, noise suppression, beamforming, DOA), VADNet and MultiNet. WakeNet10 (Aug 2026) supports w16a16 and w8a16 quantisation and eight languages; WakeNet9s and 10s run on chips without SIMD or PSRAM such as ESP32, C3, C5 and C6.
- **Good at:** Production-grade wake words on ESP32 family chips with a full audio front-end; custom wake words via Espressif's TTS-based training pipeline (Chinese, English, Japanese, French).
- **Weak at:** Only usable on Espressif hardware; custom words depend on Espressif's service; closed model internals.
- **What people say:** HN readers of the Willow thread (a project reported to use ESP-SR) worried about mic-array quality in noisy rooms and praised local processing; no dedicated WakeNet thread found.
- **Links:** [Repo](https://github.com/espressif/esp-sr) · [Home](https://docs.espressif.com/projects/esp-sr/en/latest/esp32s3/index.html)
- **Discussion:** [1](https://news.ycombinator.com/item?id=35948462)
- **Popularity:** 1,599 GitHub stars

### horchd

**tool-app** · by community (NewtTheWolf) · needs about 20 MB of memory (estimate) · runs on cpu · licence: not checked (see repository) · released 2026 · active

- **What it does:** A native multi-wake-word detection daemon in Rust over ONNX Runtime with a Wyoming server mode for Home Assistant satellites.
- **Good at:** Running several openWakeWord-style models at once on one box.
- **Weak at:** Young project; licence not confirmed in this pass.
- **Links:** [Repo](https://codeberg.org/NewtTheWolf/horchd)

### livekit-wakeword

**library** · by LiveKit · 7 MB standard, 451 KB micro params · needs about 10 MB of memory (estimate) · runs on cpu, browser, phone, mcu · licence: Apache-2.0 · released 2026 · active

- **What it does:** A toolkit that trains custom wake-word models from synthetic speech generated by a TTS service, replacing the original openWakeWord pipeline; standard ONNX models run in Python, Swift, Node and browser, micro int8 TFLite models run on ESP32.
- **Good at:** Single-YAML training of custom phrases and small portable models.
- **Weak at:** Old openWakeWord models are incompatible and must be retrained; training needs a LiveKit Cloud project for speech synthesis and a CUDA or Apple GPU; default thresholds give 0.5 to 2.5 false alarms an hour on conversation.
- **Research note (no link, unverified):** From the README: authors admit their benchmark may favour their models, and the micro model recalls noticeably less than the standard one.
- **Links:** [Repo](https://github.com/livekit/livekit-wakeword)
- **Popularity:** 326 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “LiveKit WakeWord is an open-source toolkit for training and running wake word models.” [source](https://github.com/livekit/livekit-wakeword)

### local-wake

**tool-app** · by community (st-matskevich) · n/a (feature extraction plus template matching, no training) params · needs about 50 MB of memory (estimate) · runs on cpu · licence: MIT · released 2025-08 · active

- **What it does:** A lightweight wake-word detector that needs no training: you record a few examples and it matches them by feature extraction and time alignment; runs on a Raspberry Pi.
- **Good at:** Custom words with no model training and end-user configuration.
- **Weak at:** Template matching is less robust than a trained network; needs Python and an audio device.
- **What people say:** Posted to HN as a simple alternative to training wake-word models; no comments.
- **Links:** [Repo](https://github.com/st-matskevich/local-wake)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44955865)
- **Popularity:** 64 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “The system is based on feature extraction combined with time-warping comparison against a user-defined reference set.” [source](https://github.com/st-matskevich/local-wake)

### microWakeWord

**library** · by Open Home Foundation (Kevin Ahrendt) · tens of thousands (streaming MixConv model, int8) params · needs about 0 MB of memory (estimate) · runs on mcu, cpu · licence: Apache-2.0 (code); individual community wake-word models carry their own licences, some non-commercial · released 2024-02 · active

- **What it does:** Training pipeline and models for custom wake words on low-power devices, producing TensorFlow Lite for Microcontrollers streaming models: 40-feature spectrograms every 10 ms from the micro_speech frontend (with noise suppression and automatic gain control) feeding a small MixConv network; chosen weights minimise false accepts per hour first.
- **Good at:** A genuine open wake-word stack for ESP32-S3 that runs in Home Assistant's own hardware; false-accept-first training; many community models.
- **Weak at:** Training a good model is still difficult and aimed at advanced users (the README says so); generated samples need tuning; only a handful of high-quality words exist.
- **What people say:** Home Assistant's wake-word posts and voice-hardware threads credit on-device wake words for working well on the Voice PE; users of older ESP32 microphones say they often failed to hear the word even in quiet rooms.
- **Links:** [Repo](https://github.com/kahrendt/microWakeWord)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42467194) · [2](https://news.ycombinator.com/item?id=37862746)
- **Popularity:** 46 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50566992) · [2](https://news.ycombinator.com/item?id=47411044)

### MLPerf Tiny keyword spotting (DS-CNN)

**neural-model** · by MLCommons · tens of thousands (DS-CNN reference) params · needs about 0 MB of memory (estimate) · runs on mcu, npu · licence: Apache-2.0 · released 2021-06 · maintained

- **What it does:** The MLPerf Tiny benchmark suite's keyword-spotting task: a depthwise-separable CNN on the 12-class Speech Commands subset, used with TFLM reference code to compare MCUs, DSPs and tiny accelerators (rounds v0.5 to v1.1).
- **Good at:** A neutral reference workload for comparing hardware and runtimes; models are tiny and open.
- **Weak at:** A benchmark network, not a wake-word product; only 12 fixed classes.
- **Research note (no link, unverified):** Hardware vendors' pages cite it constantly; there is little user-facing discussion.
- **Links:** [Repo](https://github.com/mlcommons/tiny) · [Paper](https://arxiv.org/pdf/2106.07597.pdf)
- **Popularity:** 493 GitHub stars · licence on record: Apache-2.0

### NXP eIQ keyword spotting (DS-CNN and micro-speech LSTM)

**neural-model** · by NXP · small params · needs about 1 MB of memory (estimate) · runs on mcu, npu · licence: Apache-2.0 (DS-CNN) and MIT (LSTM) per Hub cards · released 2026-10 · active

- **What it does:** Vendor-published KWS models for NXP i.MX and eIQ NPUs, including a DS-CNN keyword spotter and a micro-speech LSTM, on Hugging Face.
- **Good at:** Ready-for-silicon models for NXP parts.
- **Weak at:** Vendor-specific; few downloads.
- **Research note (no link, unverified):** No discussion found.
- **Links:** [Hugging Face](https://huggingface.co/nxp/keyword-spotting-dscnn-imx)
- **Popularity:** 209 recent downloads · licence on record: apache-2.0

### openWakeWord

**neural-model** · by David Scripka · small per-word heads on a shared speech-embedding backbone params · needs about 50 MB of memory (estimate) · runs on cpu, phone · licence: Apache-2.0 (code); all pretrained models CC-BY-NC-SA-4.0 (non-commercial) · released 2023 · maintained

- **What it does:** A Python wake-word library with pre-trained models for common phrases and a Colab pipeline that trains new words from synthetic speech in under an hour, using a shared audio-embedding backbone (from Google) and per-word tiny classifiers.
- **Good at:** Easy custom wake words on Raspberry Pi and PCs with real-world robustness.
- **Weak at:** Not for MCUs; shipped models are non-commercial; the last release was in early 2024.
- **What people say:** Home Assistant users on HN discuss wake words in the context of local voice; no dedicated openWakeWord thread was found, and the non-commercial model licence is the thing to note.
- **Links:** [Hugging Face](https://huggingface.co/davidscripka/openwakeword) · [Repo](https://github.com/dscripka/openWakeWord)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44724463)
- **Popularity:** 2,987 GitHub stars · 5 Hugging Face likes · licence on record: cc-by-nc-sa-4.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49079144) · [2](https://news.ycombinator.com/item?id=50382206) · [3](https://news.ycombinator.com/item?id=48969343)

### Picovoice Porcupine

**tool-app** · by Picovoice · n/a (proprietary) params · needs about 1 MB of memory (estimate) · runs on mcu, cpu, phone, browser · licence: proprietary SDK, free personal tier and paid commercial plans (not open weights; check Picovoice terms) · released 2018 · active

- **What it does:** A widely used on-device wake-word engine with custom words trained through Picovoice's console and SDKs for Cortex-M, Raspberry Pi, phones and browsers.
- **Good at:** Polished, small and accurate wake words across platforms.
- **Weak at:** Closed; usage governed by an access key and licence terms.
- **What people say:** A frequent comparison point in HN threads on open wake words; the open alternatives exist mainly because of its licence.
- **Links:** [Repo](https://github.com/Picovoice/Porcupine) · [Home](https://picovoice.ai/platform/porcupine/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=16683598)
- **Popularity:** 5,034 GitHub stars · licence on record: Apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Porcupine is the right product if you need to detect one or a few static (always-listening) voice commands.” [source](https://github.com/Picovoice/Porcupine)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=18201325) · [2](https://news.ycombinator.com/item?id=22579662)

### sherpa-onnx keyword spotting (zipformer 3M)

**neural-model** · by k2-fsa (Next-gen Kaldi) · about 3M params · needs about 20 MB of memory (estimate) · runs on cpu, phone, npu, browser · licence: Apache-2.0 · released 2024 · active

- **What it does:** Open-vocabulary streaming keyword spotting: you give the phrase text and the 3M-parameter zipformer finds it, with English, Chinese, Spanish and French checkpoints; works on Android, iOS, Raspberry Pi, RISC-V and via a CoreML conversion.
- **Good at:** Arbitrary phrases with no per-word training and one engine across many languages and devices.
- **Weak at:** A few MB, not kilobytes, so it needs a Pi-class or phone SoC rather than an MCU; false-accept tuning is manual.
- **Research note (no link, unverified):** A common answer when someone wants custom wake phrases without training; no user thread read.
- **Links:** [Hugging Face](https://huggingface.co/aufklarer/KWS-Zipformer-3M-CoreML-INT8) · [Repo](https://github.com/k2-fsa/sherpa-onnx)
- **Popularity:** 16,401 GitHub stars · 1 Hugging Face likes · 297 recent downloads · licence on record: apache-2.0

### Silero VAD

**neural-model** · by Silero · about 2 MB params · needs about 10 MB of memory (estimate) · runs on cpu, browser, phone · licence: MIT · released 2020 · active

- **What it does:** A small voice-activity detector (8 and 16 kHz) used as the cheap first stage before wake-word or speech recognition; ONNX, PyTorch and browser builds.
- **Good at:** Tiny, fast speech/no-speech gating on any CPU.
- **Weak at:** Python dependency stack is fragile (torchaudio and torchcodec pins); the README's licence badge text contradicts the MIT licence text.
- **What people say:** Practitioners use Silero VAD as the cheap first stage in local voice pipelines, gating audio so only detected speech segments reach Parakeet or Whisper. One commenter wanted a Silero implementation that did not depend on ONNX.
- **Links:** [Repo](https://github.com/snakers4/silero-vad)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50287289) · [2](https://news.ycombinator.com/item?id=50373463) · [3](https://news.ycombinator.com/item?id=48836659) · [4](https://news.ycombinator.com/item?id=49940790) · [5](https://news.ycombinator.com/item?id=48964438)
- **Popularity:** 10,822 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49373052)

### TFLite Micro micro_speech

**neural-model** · by Google / TensorFlow · tiny (model under 20 kB) params · needs about 0 MB of memory (estimate) · runs on mcu, cpu · licence: Apache-2.0 · released unknown · maintained

- **What it does:** The canonical TinyML keyword-spotting example: an audio-preprocessor model and a tiny model under 20 kB that distinguishes 'yes' and 'no' from spectrogram input, with training scripts and ports to Arduino, ESP32, Coral Dev Board Micro and others.
- **Good at:** The universal hello-world for KWS on any Cortex-M, Xtensa or Hexagon board; its audio frontend is reused by microWakeWord.
- **Weak at:** Only two words and mediocre robustness; a demo, not a product wake word.
- **What people say:** A contributor ported the micro_speech model, with its LSTM op, to run on a HiFi5 DSP under TFLite Micro.
- **Links:** [Repo](https://github.com/tensorflow/tflite-micro) · [Home](https://www.tensorflow.org/lite/microcontrollers)
- **Discussion:** [1](https://github.com/tensorflow/tflite-micro/pull/281)
- **Popularity:** 3,174 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/tensorflow/tflite-micro/pull/3624)

### WeKws (WeNet keyword spotting)

**library** · by WeNet community · small streaming networks params · needs about 20 MB of memory (estimate) · runs on cpu, phone, mcu · licence: Apache-2.0 · released 2022-10 · maintained

- **What it does:** An end-to-end toolkit for training production wake-word and small-footprint keyword spotting systems (single, multiple, customisable and personalised wake-up words).
- **Good at:** A research-grade, production-oriented recipe for streaming KWS with Chinese and English data.
- **Weak at:** Toolkit rather than ready models; research-oriented.
- **Research note (no link, unverified):** Referenced in KWS papers; little user discussion.
- **Links:** [Repo](https://github.com/wenet-e2e/wekws) · [Paper](https://arxiv.org/pdf/2210.16743.pdf)
- **Popularity:** 780 GitHub stars · licence on record: Apache-2.0

### Willow (ESP32-S3-BOX voice assistant)

**tool-app** · by Tovera · n/a (wake word and commands on-device; believed to use ESP-SR, verify) params · needs about 2 MB of memory (estimate) · runs on mcu · licence: Apache-2.0 · released 2023-05 · maintained

- **What it does:** Open-source privacy-focused voice-assistant firmware for the ESP32-S3-BOX with on-device wake word and commands, offloading speech recognition to a self-hosted server.
- **Good at:** A complete open reference of an ESP32 voice satellite.
- **Weak at:** Multi-step build; built-in speaker and mic quality are criticised in the HN thread.
- **What people say:** The 581-point HN thread praised faster-than-cloud local processing and asked about mic arrays, privacy and Home Assistant integration; an HA user said the Box-3 listened well but spoke badly.
- **Links:** [Repo](https://github.com/toverainc/willow)
- **Discussion:** [1](https://news.ycombinator.com/item?id=35948462) · [2](https://news.ycombinator.com/item?id=42467194)
- **Popularity:** 3,149 GitHub stars · licence on record: Apache-2.0

### Arm ML-Zoo keyword spotting models

**neural-model** · by Arm · tens of thousands to a few hundred thousand (CNN, DNN, DS-CNN, GRU/LSTM families) params · needs about 0 MB of memory (estimate) · runs on mcu, npu · licence: Apache-2.0 (repository) · released 2020 · stale

- **What it does:** Pre-trained int8 TFLite keyword-spotting networks (CNN, DNN and DS-CNN in small/medium/large sizes) derived from Arm's KWS-for-MCU research, ready for Cortex-M and Ethos-U.
- **Good at:** A curated set of ready-to-flash KWS networks with documented sizes.
- **Weak at:** Fixed word set (Speech Commands); not updated for years.
- **Research note (no link, unverified):** A reference set cited in chip vendor tutorials; no user threads read.
- **Links:** [Repo](https://github.com/ARM-software/ML-zoo)
- **Popularity:** 264 GitHub stars · licence on record: Apache-2.0

### Hugging Face wav2vec2 / AST keyword-spotting fine-tunes

**neural-model** · by community and MIT (AST) · 90M (AST, wav2vec2-base); distilled variants smaller params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: Apache-2.0 / BSD-3-Clause · released 2022 · stale

- **What it does:** Speech Commands classifiers fine-tuned from large self-supervised models (wav2vec2, HuBERT, AST), including int8 and LiteRT conversions.
- **Good at:** High accuracy on the 35-word Speech Commands set when you do not care about size.
- **Weak at:** Far too large for a microcontroller; includes a whole-utterance classification rather than streaming spotting.
- **Research note (no link, unverified):** Mostly tutorial material.
- **Links:** [Hugging Face](https://huggingface.co/MIT/ast-finetuned-speech-commands-v2)
- **Popularity:** 19 Hugging Face likes · 5,428 recent downloads · licence on record: bsd-3-clause

### Mycroft Precise

**neural-model** · by Mycroft AI (community now) · small RNN params · needs about 20 MB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2018 · stale

- **What it does:** A lightweight RNN wake-word listener that was fully open source; trainable with your own recordings.
- **Good at:** An early open wake-word option with training scripts.
- **Weak at:** Largely superseded by openWakeWord and microWakeWord after Mycroft's company wound down.
- **What people say:** A 2023 HN user mourned how Mycroft imploded; most projects migrated to newer stacks.
- **Links:** [Repo](https://github.com/MycroftAI/mycroft-precise)
- **Discussion:** [1](https://news.ycombinator.com/item?id=35948462)
- **Popularity:** 965 GitHub stars · licence on record: Apache-2.0

## Where to watch

- OHF-Voice and kahrendt (microWakeWord) on GitHub
- espressif/esp-sr releases
- tinyML Foundation and MLCommons Tiny
- Home Assistant community forum and blog
- r/homeassistant, r/esp32, r/embedded
- k2-fsa sherpa-onnx releases
