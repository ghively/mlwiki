# Open-vocabulary speech recognition on microcontrollers

*Family: [Tiny, TinyML & on-device](README.md) · 4 entries · maturity: early · researched 2026-12-02*

Transcribes free-form speech (any words, not a fixed command list) on a microcontroller-class chip with no cloud, no GPU and usually no neural accelerator.

**Uses:** offline voice notes on a handheld gadget; hands-free control where commands are not known in advance; captions on a battery device; privacy-first voice input for embedded products

## State of play

This category barely existed a few months ago: until autumn 2026 microcontrollers could only do closed command lists (Espressif MultiNet, keyword spotters, Moonshine's tiny SpellingCNN command recognizer). Two October 2026 projects changed that by running real open-vocabulary English recognisers on ESP32 chips: Oido on the $5 ESP32-S3 (a few-megabyte int4 Conformer-CTC with a small language model) and esp32-pie-asr on the ESP32-P4 (Banafo's 66M-parameter Kroko transducer squeezed to 2 and 4 bits, read from an SD card). Both are single-author research-grade releases with narrow board requirements, English-first coverage, and licences that limit commercial use (Oido's model files are non-commercial; Kroko weights are share-alike). Anything below roughly 8 MB of RAM on a Cortex-M part still has no open-vocabulary option; Cortex-M plus Ethos-U NPU boards are served only by command-style models.

## What's still missing

No open-vocabulary recogniser for Cortex-M class parts with under 1 MB of RAM (STM32, nRF, RP2350) and no multilingual or commercially licensed option on any MCU; everything open is English-first and research-grade.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ESP-SR MultiNet](#esp-sr-multinet) | neural-model | ? | ? | mcu | see repository LICENSE (not stated on the README page) | active |
| [esp32-pie-asr (Kroko English, 2/4-bit)](#esp32-pie-asr-kroko-english-24-bit) | neural-model | 32 MB | ≤16 GB | mcu | Code Apache-2.0; weights CC-BY-SA-4.0 (inherited from Kroko) | active |
| [Moonshine Voice micro (RP2350 command STT)](#moonshine-voice-micro-rp2350-command-stt) | neural-model | 0 MB | ≤16 GB | mcu | MIT | active |
| [Oido](#oido) | neural-model | 8 MB | ≤16 GB | mcu | Code GPL-3.0 (commercial licence on request); model files CC BY-NC-SA 4.0 plus Lokutor terms, i.e. non-commercial | active |

## Entries

### ESP-SR MultiNet

**neural-model** · by Espressif · unknown params · memory need unknown · runs on mcu · licence: see repository LICENSE (not stated on the README page) · released unknown · active

- **What it does:** Espressif's speech-command recogniser for ESP32-S3, ESP32-P4 and ESP32-S31: it listens after a wake word and matches a configured list of up to about 300 Chinese or English commands. It ships beside WakeNet wake words, the AFE (echo cancellation, beamforming, noise suppression) and VADNet voice activity detection.
- **Good at:** The mature, supported way to do offline voice control on ESP32 with a complete audio front end; commands can be edited at build time.
- **Weak at:** Closed vocabulary only: it cannot transcribe free speech. Chinese and English only. Custom wake words need Espressif's service, and the issue tracker is full of wake-word requests.
- **What people say:** The tracker is dominated by custom wake-word requests; users also report intermittent WakeNet9 detection dropouts, a MultiNet6 crash while idle, a MultiNet7 memory leak in the CTC decoder, repeated detections, and a WakeNet10 loader that expects the wrong file name.
- **Links:** [Repo](https://github.com/espressif/esp-sr)
- **Discussion:** [1](https://github.com/espressif/esp-sr/issues)
- **Popularity:** 1,599 GitHub stars
- **When to use it, from the project's page** (picked by a model, not rewritten): “Currently, Espressif MultiNet supports up to 300 Chinese or English speech commands, such as “打开空调” (Turn on the air conditioner) and “打开卧室灯” (Turn on the bedroom light).” [source](https://github.com/espressif/esp-sr)

### esp32-pie-asr (Kroko English, 2/4-bit)

**neural-model** · by BoumedineBillal (community) · 65.7M params · needs about 32 MB of memory (estimate) · runs on mcu · licence: Code Apache-2.0; weights CC-BY-SA-4.0 (inherited from Kroko) · released 2026-10 · active

- **What it does:** A streaming transducer speech recogniser (Banafo's Kroko English model, compressed from 71 MB to about 27 MB with 2- and 4-bit weights) that runs live on the two RISC-V cores of an ESP32-P4 using its SIMD extension. Weights are read from a microSD card; an optional phrase list boosts chosen words and sentences without retraining.
- **Good at:** Real open-vocabulary English transcription on a microcontroller with no accelerator; streaming output; hotword/phrase lists that make voice-control demos reliable; bit-exact PC build so you can test without the board.
- **Weak at:** Needs the newer ESP32-P4 chip revision with 32 MB of PSRAM, a screen and an SD card; English only; words settle about two seconds after being spoken and the chip runs a little slower than real time; very little internal RAM is left over; board testing tooling is Windows-centric.
- **What people say:** Very new (about 60 stars when read), so there is little community reaction yet; the only open issue is a request to add French via Kroko. The author notes phrase lists are tuned on the same clips used to test them and that the 16 MB flash version of the weights did not fit.
- **Links:** [Hugging Face](https://huggingface.co/BoumedineBillal/esp32-pie-asr-kroko-en) · [Repo](https://github.com/BoumedineBillal/esp32-pie-asr) · [Paper](https://arxiv.org/abs/2610.38739)
- **Family** (as declared on Hugging Face): quantized from [Kroko ASR (community English/Spanish/French/German/Portuguese models)](../tiny-tinyml-on-device/tiny-speech-recognition-cpu-phone.md#kroko-asr-community-englishspanishfrenchgermanportuguese-models)
- **Discussion:** [1](https://github.com/BoumedineBillal/esp32-pie-asr/issues)
- **Popularity:** 62 GitHub stars · 2 Hugging Face likes · 82 recent downloads · licence on record: cc-by-sa-4.0

### Moonshine Voice micro (RP2350 command STT)

**neural-model** · by Moonshine AI (Useful Sensors) · n/a (tiny CNNs) params · needs about 0 MB of memory (estimate) · runs on mcu · licence: MIT · released 2026 · active

- **What it does:** A microcontroller reference build of the Moonshine voice toolkit: a roughly 90 KiB voice activity detector, a 1.3 MiB SpellingCNN speech-to-text model and a 1.8 MiB neural diphone text-to-speech voice, all on a Raspberry Pi RP2350 using TensorFlow Lite Micro in about 470 KB of RAM.
- **Good at:** Fits real speech in/out into well under 1 MB of RAM; MIT licence; includes a training path for custom words.
- **Weak at:** It is command and custom-word recognition, not open-vocabulary dictation (the page does not claim otherwise); only the RP2350 is documented.
- **What people say:** The wider Moonshine tracker shows packaging, Android and WASM bugs rather than MCU complaints; no MCU-specific community reports were found.
- **Links:** [Repo](https://github.com/moonshine-ai/moonshine/tree/main/micro) · [Home](https://github.com/moonshine-ai/moonshine)
- **Discussion:** [1](https://github.com/moonshine-ai/moonshine/issues)
- **Popularity:** 11,660 GitHub stars

### Oido

**neural-model** · by Lokutor · 13M (v1); v2 int4 files of 5.9-7.7 MB params · needs about 8 MB of memory (estimate) · runs on mcu · licence: Code GPL-3.0 (commercial licence on request); model files CC BY-NC-SA 4.0 plus Lokutor terms, i.e. non-commercial · released 2026-10 · active

- **What it does:** An inference engine plus a family of tiny int4/int8 Conformer-CTC English and Spanish recognisers with a small n-gram language model, designed to run on a stock ESP32-S3 (16 MB flash, 8 MB PSRAM) on a single core.
- **Good at:** The cheapest hardware that can do open-vocabulary recognition at all (a roughly $5 ESP32-S3 dev board); version 2 streaming models run faster than real time; English and Spanish.
- **Weak at:** Dual-core mode is disabled because it gave wrong results on the tested boards (suspected power supply); a one-shot transcribe call inside a live capture loop hangs, so streaming must be used; the transducer weights are not bundled and must be fetched from NVIDIA; model licence blocks commercial use without a written deal; copyleft code licence.
- **What people say:** About 150 stars and two open issues when read; the maintainers openly document the dual-core failure and a dated status note instead of hiding it. No independent field reports found yet.
- **Links:** [Repo](https://github.com/lokutor-ai/oido) · [Paper](https://arxiv.org/abs/2610.13447)
- **Discussion:** [1](https://github.com/lokutor-ai/oido)
- **Popularity:** 150 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50018859)

## Where to watch

- github.com/BoumedineBillal/esp32-pie-asr
- github.com/lokutor-ai/oido
- github.com/espressif/esp-sr
- github.com/moonshine-ai/moonshine (micro/)
- Banafo Kroko on Hugging Face
- r/esp32 and r/embedded
- arXiv cs.SD / eess.AS for 'microcontroller' ASR papers
