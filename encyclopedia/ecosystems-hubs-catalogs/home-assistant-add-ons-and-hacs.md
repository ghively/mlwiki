# Home Assistant add-ons and HACS

*Family: [Ecosystems, hubs & catalogs](README.md) · 20 entries · maturity: moving-fast · researched 2026-12-02*

Models and rule engines packaged as Home Assistant apps (formerly add-ons) and HACS custom integrations so that voice, camera and energy features run locally in a smart home.

**Uses:** Local speech-to-text, text-to-speech and wake word for Assist voice control; Camera snapshot and event analysis with local vision-language models; Learned solar production forecasts and occupancy probability; Small local LLM conversation agents that call Home Assistant services

## State of play

Home Assistant renamed add-ons to apps, and the official repo (home-assistant/apps) now ships Whisper, Piper, openWakeWord, Speech-to-Phrase and voice support apps, while newer voice apps and the Assist Satellite live in OHF-Voice/apps. The Whisper app now fronts several backends (faster-whisper, Hugging Face transformers, sherpa-onnx for Parakeet, onnx-asr for GigaAM) and the Speech-to-Phrase repo says its development has moved to a rewrite that replaces Kaldi with a constrained CTC decoder. The HACS default list holds more than 6,100 integrations, with only a small share being ML: LLM Vision, Home LLM, a learned PV forecast, Bayesian-style occupancy and wake word tooling. Wake words are the sore point: Porcupine's free tier ended on 2026-06-30, pushing users to openWakeWord, microWakeWord and new zero-shot projects. Apps are unavailable on Container and Core installs, so those users run the same engines as plain Docker containers over the Wyoming protocol.

## What's still missing

Few HACS projects ship real trained models with clear licences; most ML items are thin wrappers over cloud or Ollama endpoints. No open, commercially licensed, training-free wake word with strong non-English support.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Area Occupancy Detection](#area-occupancy-detection) | classical-method | ? | ? | cpu | MIT | active |
| [Assist Satellite and Linux Voice Assistant](#assist-satellite-and-linux-voice-assistant) | tool-app | ? | ? | cpu | Apache-2.0 | active |
| [Bayesian binary sensor (built in)](#bayesian-binary-sensor-built-in) | classical-method | 1 MB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [DOODS2](#doods2) | tool-app | 0.2 GB | ≤16 GB | cpu, npu, nvidia | MIT; bundled YOLOv5 is AGPL-3.0 | maintained |
| [Hark (zero-shot wake word)](#hark-zero-shot-wake-word) | neural-model | 0.2 GB | ≤16 GB | cpu, mcu | code MIT; weights CC BY-NC 4.0 (personal use) | active |
| [HassIL and Home Assistant intents](#hassil-and-home-assistant-intents) | classical-method | 10 MB | ≤16 GB | cpu, phone | HassIL Apache-2.0; intents data CC-BY-4.0 | active |
| [Home LLM (Home-FunctionGemma-270m, Home-Llama-3.2-3B)](#home-llm-home-functiongemma-270m-home-llama-32-3b) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple | integration code MIT; models follow their base licences (Gemma terms, Llama licence); older models are research-only because of CC BY-NC training data | active |
| [Linux Voice Assistant (OHF-Voice)](#linux-voice-assistant-ohf-voice) | tool-app | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [LLM Vision](#llm-vision) | tool-app | ? | ? | cpu, nvidia, apple, amd | Apache-2.0 | active |
| [Machine-Learning-Based PV Forecast](#machine-learning-based-pv-forecast) | neural-model | ? | ? | cpu | MIT | active |
| [microWakeWord](#microwakeword) | neural-model | ? | ? | mcu, cpu | Apache-2.0 | maintained |
| [openWakeWord (Home Assistant app)](#openwakeword-home-assistant-app) | neural-model | ? | ? | cpu, phone | code Apache-2.0; bundled pre-trained models CC BY-NC-SA 4.0 | maintained |
| [Piper (Home Assistant app)](#piper-home-assistant-app) | tool-app | ? | ? | cpu | GPL-3.0 (OHF-Voice/piper1-gpl); the original rhasspy/piper repo is MIT and archived; voices carry their own licences | maintained |
| [Speech-to-Phrase](#speech-to-phrase) | neural-model | ? | ? | cpu | Apache-2.0 | active |
| [Viseron](#viseron) | tool-app | ? | ? | cpu, nvidia, npu | MIT | active |
| [Wake Word Studio](#wake-word-studio) | tool-app | ? | ? | cpu, mcu | MIT | active |
| [Whisper app (faster-whisper, Parakeet, GigaAM backends)](#whisper-app-faster-whisper-parakeet-gigaam-backends) | tool-app | ? | ? | cpu, nvidia | Apache-2.0 for the app repo; each backend model carries its own licence | active |
| [Wyoming protocol (OHF-Voice/wyoming)](#wyoming-protocol-ohf-voicewyoming) | library | <1 MB | ≤16 GB | cpu | MIT | active |
| [CodeProject.AI Server](#codeprojectai-server) | tool-app | ? | ? | cpu, nvidia | custom CodeProject licence (reported as unasserted) | stale |
| [Double Take](#double-take) | tool-app | ? | ? | cpu | MIT | stale |

## Entries

### Area Occupancy Detection

**classical-method** · by community (Hankanman) · n/a (Bayesian probability model) params · memory need unknown · runs on cpu · licence: MIT · released unknown · active

- **What it does:** Integration that combines motion, TV, doors, appliances and history into a learned probability that a room is occupied, with sleep and activity states.
- **Good at:** Keeping lights on while you sit still, without piles of templates.
- **Weak at:** Needs history and tuning; probabilities are estimates.
- **Research note (no link, unverified):** Tracks installs via Home Assistant analytics and has several hundred stars.
- **Links:** [Repo](https://github.com/Hankanman/Area-Occupancy-Detection)
- **Popularity:** 452 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/Hankanman/Area-Occupancy-Detection/pull/554)

### Assist Satellite and Linux Voice Assistant

**tool-app** · by Open Home Foundation · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2025 · active

- **What it does:** App and runtime that turn a Linux box with a mic and speaker into a Home Assistant voice satellite over the ESPHome protocol, replacing the deprecated Wyoming Satellite and Assist Microphone app.
- **Good at:** Cheap satellites from old PCs and single-board computers.
- **Weak at:** Timers and some languages depend on what Speech-to-Phrase or the pipeline supports.
- **What people say:** Forum posts show satellites running linux-voice-assistant failing timers in languages missing Speech-to-Phrase sentences.
- **Links:** [Repo](https://github.com/OHF-Voice/linux-voice-assistant) · [Home](https://github.com/OHF-Voice/apps)
- **Discussion:** [1](https://community.home-assistant.io/t/speech-to-phrase-brings-voice-home-voice-chapter-9/846993)
- **Popularity:** 762 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/OHF-Voice/linux-voice-assistant/issues/259) · [2](https://github.com/OHF-Voice/linux-voice-assistant/issues/233)

### Bayesian binary sensor (built in)

**classical-method** · by Home Assistant core · needs about 1 MB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2018 · maintained

- **What it does:** Combines other sensors with Bayes' rule from hand-set prior and per-sensor true and false probabilities and turns on above a threshold.
- **Good at:** Transparent evidence fusion for presence and similar states.
- **Weak at:** Probabilities are entered by hand; the docs warn against tweaking them to force outcomes and advise avoiding 0 and 1.
- **Research note (no link, unverified):** Docs advise estimating values from Home Assistant history; no learning is built in, which is why Area Occupancy Detection exists.
- **Links:** [Home](https://www.home-assistant.io/integrations/bayesian/)

### DOODS2

**tool-app** · by community (snowzach) · ships COCO SSD MobileNet (quantised), Faster R-CNN, YOLOv5s params · needs about 0.2 GB of memory (estimate) · runs on cpu, npu, nvidia · licence: MIT; bundled YOLOv5 is AGPL-3.0 · released 2021 · maintained

- **What it does:** REST service that detects objects in images and RTSP streams with TFLite, TensorFlow or PyTorch detectors, with Edge TPU and GPU support; used by many HA object-detection setups.
- **Good at:** A tiny, simple detection API on low-end hardware.
- **Weak at:** Detectors are old COCO models; 32-bit ARM images lack PyTorch and TF object detection.
- **What people say:** A v2 user praised the DOODS2 rewrite, but reported that DeepStack model support failed with an error on two different .pt models.
- **Links:** [Repo](https://github.com/snowzach/doods2)
- **Discussion:** [1](https://github.com/snowzach/doods2/issues/38)
- **Popularity:** 278 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “DOODS is a REST service that detects objects in images or video streams.” [source](https://github.com/snowzach/doods2)
- **Discussions that name it:** [1](https://github.com/snowzach/doods2/issues/3) · [2](https://github.com/snowzach/doods2/issues/37) · [3](https://github.com/snowzach/doods2/issues/26) · [4](https://github.com/snowzach/doods2/issues/97)

### Hark (zero-shot wake word)

**neural-model** · by community (pioborgelt) · Stage 1 about 540 KB quantised; Stage 2 verifier built on Whisper-base params · needs about 0.2 GB of memory (estimate) · runs on cpu, mcu · licence: code MIT; weights CC BY-NC 4.0 (personal use) · released 2026 · active

- **What it does:** Type any phrase and it listens for it, with no recordings or training: a tiny always-on model proposes, a Whisper-based verifier confirms; supports 8 Latin-script languages, with a Home Assistant app and Wyoming server.
- **Good at:** Arbitrary phrases without training, including mixed languages.
- **Weak at:** Alpha; weights are non-commercial; the author says Porcupine is still ahead on the benchmark they used and German is weaker than English.
- **What people say:** Posted in the forum after Porcupine's free tier ended; the author asks for reports of phrases that never trigger or trigger falsely and says it is an early alpha built in spare time.
- **Links:** [Repo](https://github.com/pioborgelt/hark)
- **Discussion:** [1](https://community.home-assistant.io/t/porcupine-killed-its-free-tier-so-i-built-a-local-wake-word-alternative/1034564)
- **Popularity:** 18 GitHub stars

### HassIL and Home Assistant intents

**classical-method** · by Open Home Foundation · needs about 10 MB of memory (estimate) · runs on cpu, phone · licence: HassIL Apache-2.0; intents data CC-BY-4.0 · released 2023 · active

- **What it does:** Template-based intent parser and the community sentence set behind default Assist: sentences with optional words, lists and ranges are matched to intents with no neural network.
- **Good at:** Deterministic, instant, explainable command matching in 60-plus languages.
- **Weak at:** Phrasing must fit a template; spoken numbers and wildcards are a recurring complaint.
- **What people say:** Forum posts ask for a standard way to parse spoken numbers and report fewer matches than expected; new languages and sentences are contributed to the intents repo.
- **Links:** [Repo](https://github.com/OHF-Voice/hassil) · [Home](https://github.com/OHF-Voice/intents)
- **Discussion:** [1](https://community.home-assistant.io/t/speech-to-phrase-brings-voice-home-voice-chapter-9/846993)
- **Popularity:** 123 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/OHF-Voice/hassil/pull/80) · [2](https://github.com/OHF-Voice/hassil/pull/172)

### Home LLM (Home-FunctionGemma-270m, Home-Llama-3.2-3B)

**neural-model** · by community (Alex O'Connell) · 270M and 3.2B params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: integration code MIT; models follow their base licences (Gemma terms, Llama licence); older models are research-only because of CC BY-NC training data · released 2023 · active

- **What it does:** HACS integration plus small fine-tuned models that translate natural language into Home Assistant service calls; runs through built-in llama.cpp, Ollama or any OpenAI-compatible server, and needs Home Assistant 2026.5 or newer.
- **Good at:** Fully local smart-home control with no GPU on a small model.
- **Weak at:** Limited device types (lights, switches, fans, covers, locks, climate and a few more); model licences are not all permissive.
- **What people say:** The usable reports come from GitHub issues, and they are mostly about setup and compatibility rather than model quality. Users ask whether it works with other backends such as LocalAI and LM Studio, and contributors have added further backends like the Anthropic API. Reported problems include Home Assistant crashing when the integration is created, a new model version failing to load in text-generation-webui, and a template TypeError that stopped Assist from processing prompts after updates.
- **Links:** [Hugging Face](https://hf.co/acon96/Home-FunctionGemma-270m) · [Repo](https://github.com/acon96/home-llm)
- **Family** (as declared on Hugging Face): fine-tuned from [FunctionGemma 270M](../agents-safety/tool-function-calling-small-llms.md#functiongemma-270m)
- **Discussion:** [1](https://github.com/acon96/home-llm/issues/3) · [2](https://github.com/acon96/home-llm/issues/99) · [3](https://github.com/acon96/home-llm/issues/27) · [4](https://github.com/acon96/home-llm/pull/334) · [5](https://github.com/acon96/home-llm/issues/302)
- **Popularity:** 1,509 GitHub stars
- **Discussions that name it:** [1](https://github.com/acon96/home-llm/issues/203)

### Linux Voice Assistant (OHF-Voice)

**tool-app** · by Open Home Foundation · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2025 · active

- **What it does:** Turns any Linux machine into a Home Assistant voice satellite over the ESPHome protocol, with local openWakeWord or microWakeWord detection.
- **Good at:** Cheap DIY satellites on Raspberry Pi class boards; two wake words active at once.
- **Weak at:** README labels it experimental; second-pass wake word verification not yet supported.
- **Research note (no link, unverified):** Described by its own README as experimental software; open issue and PR counts were still sizeable when checked.
- **Links:** [Repo](https://github.com/OHF-Voice/linux-voice-assistant)
- **Popularity:** 762 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49266966) · [2](https://github.com/OHF-Voice/linux-voice-assistant/pull/266) · [3](https://github.com/OHF-Voice/linux-voice-assistant/issues/259) · [4](https://github.com/OHF-Voice/linux-voice-assistant/issues/233)

### LLM Vision

**tool-app** · by community (Valentin Fröhlich) · depends on backend model params · memory need unknown · runs on cpu, nvidia, apple, amd · licence: Apache-2.0 · released 2024 · active

- **What it does:** HACS integration that sends images, video, live camera feeds and Frigate events to a multimodal model of your choice (Ollama, Open WebUI, LocalAI or cloud providers), keeps an event timeline and updates sensors from what it sees.
- **Good at:** Natural-language camera summaries and sensor values from small local vision-language models.
- **Weak at:** Quality and memory use depend wholly on the model you point it at; cloud backends are optional but available.
- **What people say:** Widely installed and in the HACS default list; the maintainer runs beta feedback threads in GitHub discussions.
- **Links:** [Repo](https://github.com/valentinfrlch/ha-llmvision)
- **Discussion:** [1](https://github.com/valentinfrlch/ha-llmvision/discussions/213)
- **Popularity:** 1,541 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “LLM Vision is a Home Assistant integration that uses multimodal large language models to analyze images, videos, live camera feeds, and Frigate events.” [source](https://github.com/valentinfrlch/ha-llmvision)
- **Discussions that name it:** [1](https://github.com/valentinfrlch/ha-llmvision/issues/262) · [2](https://github.com/valentinfrlch/ha-llmvision/issues/185) · [3](https://github.com/valentinfrlch/ha-llmvision/issues/398) · [4](https://github.com/valentinfrlch/ha-llmvision/issues/533) · [5](https://github.com/valentinfrlch/ha-llmvision/issues/75)

### Machine-Learning-Based PV Forecast

**neural-model** · by community (dominikamann) · one small model per plant params · memory need unknown · runs on cpu · licence: MIT · released unknown · active

- **What it does:** HACS integration that learns each solar plant from its own recorder history plus Open-Meteo weather, issues P10/P50/P90 forecasts for the next 72 hours, corrects itself from live output and only swaps in a retrained model when it measurably beats the old one.
- **Good at:** Forecasts that capture shading and odd panel layouts without entering tilt or azimuth.
- **Weak at:** Small project; depends on Open-Meteo data and years of history for best results.
- **Research note (no link, unverified):** No forum thread read; it is in the HACS default list.
- **Links:** [Repo](https://github.com/dominikamann/ha-machine-learning-based-pv-forecast)
- **Popularity:** 12 GitHub stars · licence on record: MIT

### microWakeWord

**neural-model** · by Open Home Foundation (Kevin Ahrendt) · tiny streaming MixConv model params · memory need unknown · runs on mcu, cpu · licence: Apache-2.0 · released 2024 · maintained

- **What it does:** Training framework and tiny TensorFlow Lite Micro wake word models that run on ESP32-S3 voice satellites; uses 40 spectrogram features every 10 ms and a streaming model.
- **Good at:** On-device wake word on a microcontroller with synthetic training data.
- **Weak at:** README calls training an advanced-user task and still an early release.
- **What people say:** Users in the Speech-to-Phrase thread say microWakeWord feels weaker than commercial wake words and want custom words without hand-editing ESPHome configs; Wake Word Studio was built to fill that gap.
- **Links:** [Repo](https://github.com/OHF-Voice/micro-wake-word)
- **Discussion:** [1](https://community.home-assistant.io/t/speech-to-phrase-brings-voice-home-voice-chapter-9/846993)
- **Popularity:** 983 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50566992) · [2](https://news.ycombinator.com/item?id=47411044) · [3](https://github.com/OHF-Voice/micro-wake-word/issues/28)

### openWakeWord (Home Assistant app)

**neural-model** · by David Scripka / Open Home Foundation · small per-word classifiers on a shared audio embedding params · memory need unknown · runs on cpu, phone · licence: code Apache-2.0; bundled pre-trained models CC BY-NC-SA 4.0 · released 2023 · maintained

- **What it does:** Open wake word detector with ready English models and a Colab flow to train a custom word from synthetic speech in about an hour.
- **Good at:** Free, fully local wake words with synthetic-data training.
- **Weak at:** Built-in models are English only; custom words perform reasonably but not as well as bundled ones; pre-trained weights are non-commercial.
- **What people say:** In the 2026 Porcupine shutdown thread, a Japanese user found openWakeWord's recognition for a custom Japanese word not good enough for daily use, while another reply called it reliable and suggested a custom model trained on Piper-generated clips.
- **Links:** [Repo](https://github.com/dscripka/openWakeWord)
- **Discussion:** [1](https://community.home-assistant.io/t/porcupine-free-tier-shutdown-alternatives-for-home-assistant-voice-users/1012382) · [2](https://community.home-assistant.io/t/year-of-the-voice-chapter-4-wake-words/625584)
- **Popularity:** 2,987 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50382206) · [2](https://news.ycombinator.com/item?id=49079144) · [3](https://github.com/dscripka/openWakeWord/issues/70) · [4](https://github.com/dscripka/openWakeWord/issues/296)

### Piper (Home Assistant app)

**tool-app** · by Open Home Foundation · per voice (tens of millions) params · memory need unknown · runs on cpu · licence: GPL-3.0 (OHF-Voice/piper1-gpl); the original rhasspy/piper repo is MIT and archived; voices carry their own licences · released 2023 · maintained

- **What it does:** Fast local neural text-to-speech for Assist, embedding espeak-ng for phonemisation, run through the Wyoming protocol.
- **Good at:** Local voices on a Raspberry Pi class CPU in many languages.
- **Weak at:** Maintenance is thin; users ask for streaming output to satellites.
- **What people say:** The Piper repo header says the Open Home Foundation is looking for maintainers; forum users report the app breaking after core updates and asking how to stop speech already playing.
- **Links:** [Repo](https://github.com/OHF-Voice/piper1-gpl) · [Home](https://github.com/rhasspy/piper)
- **Discussion:** [1](https://community.home-assistant.io/t/speech-to-phrase-brings-voice-home-voice-chapter-9/846993)
- **Popularity:** 6,500 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/OHF-Voice/piper1-gpl/issues/7) · [2](https://github.com/OHF-Voice/piper1-gpl/issues/81) · [3](https://github.com/OHF-Voice/piper1-gpl/issues/16)

### Speech-to-Phrase

**neural-model** · by Open Home Foundation · Kaldi-based (v1.4.3); rewrite uses a constrained CTC decoder params · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2025 · active

- **What it does:** Local speech-to-text that only recognises phrases generated from Assist sentence templates plus your device, area and floor names, sized for a Raspberry Pi 4 or Home Assistant Green.
- **Good at:** Fast, accurate recognition of home-control commands on very small hardware.
- **Weak at:** Not general speech recognition: free-form lists, named timers and broadcasts do not work, and misses give no feedback.
- **What people say:** Some say it works far better than faster-whisper for lamp names; others removed it after hours because brightness percentages and cover positions needed awkward wording; many ask for a fallback to Whisper or an LLM.
- **Links:** [Repo](https://github.com/OHF-Voice/speech-to-phrase) · [Home](https://github.com/OHF-Voice/apps)
- **Discussion:** [1](https://community.home-assistant.io/t/speech-to-phrase-brings-voice-home-voice-chapter-9/846993)
- **Popularity:** 364 GitHub stars · licence on record: Apache-2.0

### Viseron

**tool-app** · by community (roflcoopter) · depends on components chosen params · memory need unknown · runs on cpu, nvidia, npu · licence: MIT · released 2019 · active

- **What it does:** Self-hosted, local-only NVR with pluggable object detection, motion detection and face recognition components.
- **Good at:** A Frigate alternative with a component system and a web configuration UI.
- **Weak at:** Smaller community than Frigate.
- **Research note (no link, unverified):** Support runs mainly through Discord; v3.7.0 shipped in September 2026.
- **Links:** [Repo](https://github.com/roflcoopter/viseron)
- **Popularity:** 3,749 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Self-hosted, local only NVR and AI Computer Vision software.” [source](https://github.com/roflcoopter/viseron)
- **When to use it, from the project's page** (picked by a model, not rewritten): “With features such as object detection, motion detection, face recognition and more, it gives you the power to keep an eye on your home, office or any other place you want to monitor.” [source](https://github.com/roflcoopter/viseron)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41782891) · [2](https://news.ycombinator.com/item?id=41778011) · [3](https://news.ycombinator.com/item?id=34408242)

### Wake Word Studio

**tool-app** · by community (Wadim-dev) · n/a (microWakeWord models) params · memory need unknown · runs on cpu, mcu · licence: MIT · released 2026 · active

- **What it does:** HACS integration that reviews what voice devices heard, trains a better microWakeWord model at home and rolls it out, English and German, no YAML.
- **Good at:** Custom wake words for ESPHome voice devices inside Home Assistant.
- **Weak at:** Very new (single-digit stars); two languages.
- **Research note (no link, unverified):** No forum thread read.
- **Links:** [Repo](https://github.com/Wadim-dev/WakeWordStudio_ha)
- **Popularity:** 4 GitHub stars · licence on record: MIT
- **When to use it, from the project's page** (picked by a model, not rewritten): “Wake Word Studio was built first and foremost for Echo devices running TECHO5 – HuskerMinion's open firmware that turns an Echo Show, Echo Dot, Echo Spot or Echo 2nd gen into a local Home Assistant voice device.” [source](https://github.com/Wadim-dev/WakeWordStudio_ha)

### Whisper app (faster-whisper, Parakeet, GigaAM backends)

**tool-app** · by Home Assistant / Open Home Foundation · depends on model chosen params · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 for the app repo; each backend model carries its own licence · released 2023 · active

- **What it does:** Wyoming speech-to-text server for Assist with multiple backends; version 3.6.1 lists faster-whisper, transformers, sherpa-onnx (Parakeet TDT 0.6B v3 only) and onnx-asr (GigaAM only).
- **Good at:** Open-ended local transcription for Assist and satellites.
- **Weak at:** Needs more than a Raspberry Pi 4 for comfortable latency; Speech-to-Phrase exists because small boards struggle.
- **What people say:** In the Speech-to-Phrase announcement thread, people say fully local Whisper voice previously needed at least an Intel N100, and one user with an NVIDIA GPU reports fast fully local responses.
- **Links:** [Repo](https://github.com/home-assistant/apps)
- **Discussion:** [1](https://community.home-assistant.io/t/speech-to-phrase-brings-voice-home-voice-chapter-9/846993)
- **Popularity:** 2,284 GitHub stars · licence on record: Apache-2.0

### Wyoming protocol (OHF-Voice/wyoming)

**library** · by Open Home Foundation · needs about <1 MB of memory (estimate) · runs on cpu · licence: MIT · released 2023 · active

- **What it does:** Small JSONL-plus-PCM TCP protocol that lets Home Assistant talk to separate speech-to-text, text-to-speech and wake-word servers, so each model can run on a different machine.
- **Good at:** Swapping speech engines without touching Home Assistant; mixing CPU and GPU hosts.
- **Weak at:** No authentication or encryption by design; meant for trusted networks only.
- **What people say:** Commenters describe Wyoming as the link that lets Home Assistant use separate speech-to-text (Whisper, faster-whisper) and text-to-speech (Piper, plus a Kokoro wrapper) servers. One user found the docs for calling Wyoming Whisper or Piper with curl hard to locate.
- **Links:** [Repo](https://github.com/OHF-Voice/wyoming)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49253849) · [2](https://news.ycombinator.com/item?id=43368983) · [3](https://news.ycombinator.com/item?id=48826675) · [4](https://github.com/OHF-Voice/wyoming/issues/14)
- **Popularity:** 424 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40748735) · [2](https://github.com/OHF-Voice/wyoming/issues/5)

### CodeProject.AI Server

**tool-app** · by CodeProject · memory need unknown · runs on cpu, nvidia · licence: custom CodeProject licence (reported as unasserted) · released 2021 · stale

- **What it does:** Self-contained AI server with object, face and plate modules, used by Blue Iris and some Home Assistant setups.
- **Good at:** Drop-in detection service for Windows NVR users.
- **Weak at:** No push since July 2025.
- **Research note (no link, unverified):** No fresh threads read.
- **Links:** [Repo](https://github.com/codeproject/CodeProject.AI-Server)
- **Popularity:** 990 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “The server listens for requests from other apps, passes them to the backend analysis services for processing, and then passes the results back to the caller.” [source](https://github.com/codeproject/CodeProject.AI-Server)
- **Discussions that name it:** [1](https://github.com/codeproject/CodeProject.AI-Server/issues/74) · [2](https://github.com/codeproject/CodeProject.AI-Server/issues/26) · [3](https://github.com/codeproject/CodeProject.AI-Server/issues/13) · [4](https://github.com/codeproject/CodeProject.AI-Server/issues/45) · [5](https://github.com/codeproject/CodeProject.AI-Server/issues/263)

### Double Take

**tool-app** · by community (jakowenko) · n/a (front end for face engines) params · memory need unknown · runs on cpu · licence: MIT · released 2021 · stale

- **What it does:** Unified UI and API that sends NVR snapshots to face-recognition back ends and publishes results over MQTT.
- **Good at:** Combining several face engines behind one interface.
- **Weak at:** No push since August 2025; the engines it fronted (Deepstack, CompreFace) have faded; Frigate now does face recognition natively.
- **Research note (no link, unverified):** No fresh threads read.
- **Links:** [Repo](https://github.com/jakowenko/double-take)
- **Popularity:** 1,448 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Unified UI and API for processing and training images for facial recognition.” [source](https://github.com/jakowenko/double-take)
- **Discussions that name it:** [1](https://github.com/jakowenko/double-take/issues/167) · [2](https://github.com/jakowenko/double-take/issues/313)

## Where to watch

- github.com/home-assistant/apps and github.com/OHF-Voice/apps
- github.com/hacs/default (integration and app lists)
- community.home-assistant.io Voice and Share-your-projects categories
- Home Assistant monthly release notes (voice, AI tasks)
- r/homeassistant
