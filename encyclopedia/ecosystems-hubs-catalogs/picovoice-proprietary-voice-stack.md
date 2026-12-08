# Picovoice (proprietary voice stack)

*Family: [Ecosystems, hubs & catalogs](README.md) · 11 entries · maturity: mature · researched 2026-12-02*

Commercial on-device voice engines (wake word, speech-to-intent, speech-to-text, TTS, noise suppression, speaker tools) that run offline but are gated by an online AccessKey.

**Uses:** Always-listening custom wake words on microcontrollers and Raspberry Pi; Fixed-domain voice commands without cloud speech recognition; On-device streaming transcription for apps; Enterprise voice products that must run offline

## State of play

Picovoice publishes its engines on GitHub under Apache-2.0 for the SDK code, but the engines themselves need an AccessKey that is checked online when the engine starts, and Picovoice says it focuses on enterprise deployments with no personal or non-commercial plan. The free tier was discontinued: Picovoice told Home Assistant users that free-tier AccessKeys stop working after 2026-06-30. Before that, the free plan allowed one device per 30-day period and users complained that moving between a dev and a production machine used up the allowance. Porcupine, Rhino, Cheetah, Leopard, Orca, Koala, Eagle, Falcon, Cobra, Bat, Zebra and picoLLM are still actively released, mostly v3 and v4 in December 2025 to November 2026. For hobbyists the replacements are openWakeWord, microWakeWord and new zero-shot projects, and the old Porcupine v1 build without keys survives as an archived Home Assistant add-on with built-in keywords only.

## What's still missing

Open weights that match Porcupine's tiny footprint with clear commercial licences for custom wake words; openWakeWord's pre-trained models are non-commercial and microWakeWord training is described as advanced-user only.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Bat (language identification) and Zebra (translation)](#bat-language-identification-and-zebra-translation) | tool-app | ? | ? | cpu, phone, browser | proprietary; SDK Apache-2.0; AccessKey required | active |
| [Cheetah (streaming speech-to-text)](#cheetah-streaming-speech-to-text) | tool-app | ? | ? | cpu, phone, browser | proprietary; SDK Apache-2.0; AccessKey required | active |
| [Cobra (voice activity detection)](#cobra-voice-activity-detection) | tool-app | ? | ? | mcu, cpu, phone, browser | proprietary; SDK Apache-2.0; AccessKey required | active |
| [Eagle (speaker recognition) and Falcon (diarization)](#eagle-speaker-recognition-and-falcon-diarization) | tool-app | ? | ? | cpu, phone, browser | proprietary; SDK Apache-2.0; AccessKey required | active |
| [Koala (noise suppression)](#koala-noise-suppression) | tool-app | ? | ? | cpu, phone, browser | proprietary; SDK Apache-2.0; AccessKey required | active |
| [Leopard (batch speech-to-text)](#leopard-batch-speech-to-text) | tool-app | ? | ? | cpu, phone, browser | proprietary; SDK Apache-2.0; AccessKey required | active |
| [Orca (streaming text-to-speech)](#orca-streaming-text-to-speech) | tool-app | ? | ? | cpu, phone, browser | proprietary; SDK Apache-2.0; AccessKey required | active |
| [picoLLM inference engine](#picollm-inference-engine) | tool-app | ? | ? | cpu, nvidia, phone, browser | proprietary engine, described as free for open-weight models; AccessKey required; models from Picovoice Console | active |
| [Porcupine](#porcupine) | tool-app | ? | ? | mcu, cpu, phone, browser | proprietary engine and models; SDK wrappers Apache-2.0; AccessKey required; no free tier since 2026-06-30 | active |
| [Rhino (speech-to-intent)](#rhino-speech-to-intent) | tool-app | ? | ? | mcu, cpu, phone, browser | proprietary engine; SDK Apache-2.0; AccessKey required | active |
| [Porcupine v1 (legacy, no AccessKey)](#porcupine-v1-legacy-no-accesskey) | tool-app | ? | ? | mcu, cpu, phone | Apache-2.0 (old releases); Wyoming wrapper MIT and archived | superseded |

## Entries

### Bat (language identification) and Zebra (translation)

**tool-app** · by Picovoice · memory need unknown · runs on cpu, phone, browser · licence: proprietary; SDK Apache-2.0; AccessKey required · released 2026 · active

- **What it does:** Bat identifies the spoken language in real time (English, French, Spanish, Italian, German, Portuguese, Japanese, Korean); Zebra is on-device translation. Both are young repos with few stars.
- **Good at:** Offline language ID and translation inside the same stack.
- **Weak at:** Early; small user bases.
- **Research note (no link, unverified):** No independent commentary read.
- **Links:** [Repo](https://github.com/Picovoice/bat)
- **Popularity:** 2 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Bat is an on-device spoken language identification engine.” [source](https://github.com/Picovoice/bat)

### Cheetah (streaming speech-to-text)

**tool-app** · by Picovoice · memory need unknown · runs on cpu, phone, browser · licence: proprietary; SDK Apache-2.0; AccessKey required · released unknown · active

- **What it does:** On-device streaming speech-to-text for English, French, German, Italian, Portuguese, Spanish and release notes mention Mandarin, Korean and Japanese; v3 can use a GPU or several CPU cores.
- **Good at:** Low-latency local transcription on commodity CPUs.
- **Weak at:** Language lists are inconsistent in the docs; usage tied to the account's AccessKey limits.
- **Research note (no link, unverified):** AccessKey validation needs internet even though recognition is offline.
- **Links:** [Repo](https://github.com/Picovoice/cheetah)
- **Popularity:** 672 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Cheetah is an on-device streaming speech-to-text engine.” [source](https://github.com/Picovoice/cheetah)

### Cobra (voice activity detection)

**tool-app** · by Picovoice · memory need unknown · runs on mcu, cpu, phone, browser · licence: proprietary; SDK Apache-2.0; AccessKey required · released unknown · active

- **What it does:** Detects speech presence in an audio stream; v3.0.0 released in December 2025.
- **Good at:** Gating audio pipelines.
- **Weak at:** Open VAD models exist that need no key.
- **Research note (no link, unverified):** No independent commentary read.
- **Links:** [Repo](https://github.com/Picovoice/cobra)
- **Popularity:** 273 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/Picovoice/cobra/issues/210)

### Eagle (speaker recognition) and Falcon (diarization)

**tool-app** · by Picovoice · memory need unknown · runs on cpu, phone, browser · licence: proprietary; SDK Apache-2.0; AccessKey required · released unknown · active

- **What it does:** Eagle enrols and identifies speakers by voice; Falcon works out who spoke when and works with any speech-to-text engine.
- **Good at:** Offline speaker features without a cloud service.
- **Weak at:** Closed engines; usage tied to AccessKey.
- **Research note (no link, unverified):** No independent commentary read.
- **Links:** [Repo](https://github.com/Picovoice/eagle)
- **Popularity:** 59 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Eagle is an on-device speaker recognition engine.” [source](https://github.com/Picovoice/eagle)

### Koala (noise suppression)

**tool-app** · by Picovoice · memory need unknown · runs on cpu, phone, browser · licence: proprietary; SDK Apache-2.0; AccessKey required · released unknown · active

- **What it does:** Real-time on-device noise suppression for speech audio.
- **Good at:** Cleaning microphone input ahead of recognition.
- **Weak at:** Closed engine.
- **Research note (no link, unverified):** No independent commentary read.
- **Links:** [Repo](https://github.com/Picovoice/koala)
- **Popularity:** 95 GitHub stars · licence on record: Apache-2.0

### Leopard (batch speech-to-text)

**tool-app** · by Picovoice · memory need unknown · runs on cpu, phone, browser · licence: proprietary; SDK Apache-2.0; AccessKey required · released unknown · active

- **What it does:** Offline transcription of recorded audio in English, French, German, Italian, Japanese, Korean, Portuguese and Spanish; v3.0 was released in December 2025.
- **Good at:** File transcription without a cloud.
- **Weak at:** Same licensing constraints as the rest of the stack.
- **Research note (no link, unverified):** No independent commentary read.
- **Links:** [Repo](https://github.com/Picovoice/leopard)
- **Popularity:** 486 GitHub stars · licence on record: Apache-2.0

### Orca (streaming text-to-speech)

**tool-app** · by Picovoice · memory need unknown · runs on cpu, phone, browser · licence: proprietary; SDK Apache-2.0; AccessKey required · released unknown · active

- **What it does:** Streaming text-to-speech designed for LLM output that starts speaking while tokens are still arriving; supports English, French, German, Japanese, Korean, Mandarin, Spanish, Italian and Portuguese; v3.2 was released in November 2026.
- **Good at:** Low-latency voice for local LLM assistants.
- **Weak at:** Not open weights; voices limited to Picovoice's set.
- **Research note (no link, unverified):** No independent commentary read.
- **Links:** [Repo](https://github.com/Picovoice/orca)
- **Popularity:** 151 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Orca is a streaming text-to-speech engine designed specifically for LLMs.” [source](https://github.com/Picovoice/orca)

### picoLLM inference engine

**tool-app** · by Picovoice · compressed Llama, Gemma, Phi, Mistral, Qwen3-VL, DeepSeek-OCR-2, EmbeddingGemma models params · memory need unknown · runs on cpu, nvidia, phone, browser · licence: proprietary engine, described as free for open-weight models; AccessKey required; models from Picovoice Console · released 2024 · active

- **What it does:** Runs Picovoice's X-bit quantised versions of open-weight LLMs and OCR models on desktops, Raspberry Pi, phones and browsers; inference is offline but AccessKey validation needs internet.
- **Good at:** Compressed models that run on phones and browsers.
- **Weak at:** Closed engine and compression; llama.cpp and MLX are the open alternatives; no memory figures published on the README.
- **Research note (no link, unverified):** No independent commentary read.
- **Links:** [Repo](https://github.com/Picovoice/picollm)
- **Popularity:** 320 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40512152) · [2](https://github.com/Picovoice/picollm/pull/12) · [3](https://github.com/Picovoice/picollm/pull/14)

### Porcupine

**tool-app** · by Picovoice · memory need unknown · runs on mcu, cpu, phone, browser · licence: proprietary engine and models; SDK wrappers Apache-2.0; AccessKey required; no free tier since 2026-06-30 · released 2018 · active

- **What it does:** Wake word engine with self-service custom wake words trained in Picovoice Console (.ppn files) in English, Mandarin, French, German, Italian, Japanese, Korean, Portuguese and Spanish; runs on Cortex-M, STM32, Arduino, Raspberry Pi, phones, browsers and desktops. v4.0 shipped in December 2025.
- **Good at:** Small, accurate always-on detection on tiny hardware; many keywords with no added runtime footprint.
- **Weak at:** Needs an online AccessKey check at startup; no non-commercial plan; custom words depend on Picovoice Console.
- **What people say:** A Porcupine-using Home Assistant owner says it was more reliable than openWakeWord for custom Japanese; a hobbyist wrote a replacement after the free tier ended. In the GitHub licensing issue, a commenter argued the Apache licence on the repo is wrong because it would allow stripping the AccessKey check.
- **Links:** [Repo](https://github.com/Picovoice/porcupine) · [Home](https://picovoice.ai/docs/)
- **Discussion:** [1](https://community.home-assistant.io/t/fyi-picovoice-confirmed-free-tier-accesskeys-will-stop-working-after-june-30-2026/1012744) · [2](https://community.home-assistant.io/t/porcupine-free-tier-shutdown-alternatives-for-home-assistant-voice-users/1012382) · [3](https://github.com/Picovoice/porcupine/issues/1241) · [4](https://github.com/Picovoice/porcupine/issues/1433)
- **Popularity:** 5,034 GitHub stars · licence on record: Apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Porcupine is the right product if you need to detect one or a few static (always-listening) voice commands.” [source](https://github.com/Picovoice/porcupine)
- **Discussions that name it:** [1](https://github.com/Picovoice/porcupine/issues/686)

### Rhino (speech-to-intent)

**tool-app** · by Picovoice · memory need unknown · runs on mcu, cpu, phone, browser · licence: proprietary engine; SDK Apache-2.0; AccessKey required · released unknown · active

- **What it does:** Infers intent and slots directly from speech inside a context you define in Console (phrases mapped to intents), with no separate transcription step.
- **Good at:** Accurate fixed-domain commands on very small devices.
- **Weak at:** Only for limited voice domains; context must be authored in the vendor console.
- **Research note (no link, unverified):** The README itself says to use the wider platform for Alexa-style assistants and Porcupine for a few static commands.
- **Links:** [Repo](https://github.com/Picovoice/rhino)
- **Popularity:** 720 GitHub stars · licence on record: Apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Rhino is the right choice if the domain of voice interactions is specific (limited).” [source](https://github.com/Picovoice/rhino)

### Porcupine v1 (legacy, no AccessKey)

**tool-app** · by Picovoice · memory need unknown · runs on mcu, cpu, phone · licence: Apache-2.0 (old releases); Wyoming wrapper MIT and archived · released 2018 · superseded

- **What it does:** The pre-AccessKey Porcupine used by Home Assistant's porcupine1 add-on with built-in keywords in English, French, Spanish and German (29 words) but no custom words.
- **Good at:** Offline with no key and no account.
- **Weak at:** No custom wake words; wrapper repo archived in 2024; old engine no longer maintained.
- **What people say:** In a September 2026 forum reply, someone benchmarking free wake word detectors said the older Porcupine still performs well but cannot do custom words, and suggested OpenWakeWord or local-wake.
- **Links:** [Repo](https://github.com/rhasspy/wyoming-porcupine1)
- **Discussion:** [1](https://community.home-assistant.io/t/porcupine-free-tier-shutdown-alternatives-for-home-assistant-voice-users/1012382)
- **Popularity:** 17 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/rhasspy/wyoming-porcupine1/issues/2) · [2](https://github.com/rhasspy/wyoming-porcupine1/issues/1)

## Where to watch

- github.com/Picovoice repositories and release feed
- picovoice.ai/docs and the FAQ for plan changes
- community.home-assistant.io wake word threads
- github.com/dscripka/openWakeWord, github.com/OHF-Voice/micro-wake-word, github.com/pioborgelt/hark as open replacements
