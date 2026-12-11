# Local speech servers and OpenAI-compatible audio APIs (Speaches, Wyoming, Kokoro-FastAPI, whisper.cpp server)

*Family: [Speech & audio](README.md) · 14 entries · maturity: moving-fast · researched 2026-12-10*

These are programs that keep speech models loaded on one machine and expose them over a network interface, either as an OpenAI-style HTTP API, as a socket protocol used by home voice assistants, or as a streaming service.

**Uses:** Pointing an existing OpenAI-client application at a local transcription and speech endpoint; Giving a home voice assistant local speech-to-text and text-to-speech over the Wyoming protocol; Streaming microphone or browser audio to a local transcription server for near-live captions; Serving local speech synthesis to a chat front end such as Open WebUI; Running several speech engines behind one endpoint for different languages or voices

## State of play

Most local speech setups now sit behind an OpenAI-compatible endpoint, so existing client code works unchanged. Speaches and LocalAI offer that endpoint with speech-to-text and text-to-speech backends in one server. Kokoro-FastAPI and chatterbox-based servers wrap individual text-to-speech models in Docker images with OpenAI-style routes. Home-automation users mostly use the Wyoming protocol, with separate Whisper and Piper servers that plug into a voice assistant hub. Engines underneath are largely faster-whisper, whisper.cpp, Piper, Kokoro and Chatterbox, with Vosk and sherpa-onnx covering low-power and offline devices. Many wrappers are single-maintainer projects whose release dates vary a lot.

## What's still missing

Streaming, voice activity detection and speaker handling differ between servers, and most do not share one protocol. Several community wrappers have not released for a long time, and some licences (AGPL-3.0 for at least one wrapper) matter if the server is offered to other users. Voice cloning servers need consent and provenance handling that the servers themselves do not enforce.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Kokoro-FastAPI](#kokoro-fastapi) | tool-app | ? | ? | nvidia, cpu | apache-2.0 | maintained |
| [LocalAI](#localai) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [Orpheus-FastAPI](#orpheus-fastapi) | tool-app | 4 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [sherpa-onnx](#sherpa-onnx) | library | ? | ? | cpu, npu, phone, browser | Apache-2.0 | active |
| [Speaches](#speaches) | tool-app | ? | ? | cpu, nvidia | unknown | maintained |
| [whisper.cpp server](#whispercpp-server) | tool-app | ? | ? | cpu, nvidia, apple | MIT | active |
| [WhisperLive](#whisperlive) | tool-app | ? | ? | cpu, nvidia | MIT | maintained |
| [WhisperX](#whisperx) | library | ? | ? | nvidia, cpu | BSD-2-Clause | maintained |
| [Wyoming protocol](#wyoming-protocol) | library | ? | ? | cpu | MIT | active |
| [wyoming-faster-whisper](#wyoming-faster-whisper) | tool-app | ? | ? | cpu, nvidia | MIT | maintained |
| [wyoming-openai](#wyoming-openai) | tool-app | ? | ? | cpu | Apache-2.0 | maintained |
| [wyoming-piper](#wyoming-piper) | tool-app | ? | ? | cpu | MIT | maintained |
| [chatterbox-tts-api](#chatterbox-tts-api) | tool-app | ? | ? | nvidia, apple | AGPL-3.0 | stale |
| [Vosk server](#vosk-server) | tool-app | ? | ? | cpu, phone | unknown | stale |

## Entries

### Kokoro-FastAPI

**tool-app** · by remsky · 82M params · memory need unknown · runs on nvidia, cpu · licence: apache-2.0 · released unknown · maintained

- **What it does:** A Docker-packaged FastAPI server around the Kokoro-82M speech model, with an OpenAI-style speech route. It publishes separate CPU and NVIDIA images and is used as a voice back end by several chat and agent tools.
- **Good at:** Small, quick-to-start text-to-speech service with a familiar API and streaming output.
- **Weak at:** Only text-to-speech, and several unofficial forks exist under similar names; use the upstream repository.
- **What people say:** Commenters describe Kokoro-FastAPI as an easy way to run Kokoro locally, with one praising its Mac startup script and another noting the Docker image runs on modest hardware. One reports a dependency build problem during a uv install that was fixed by a separate pip install, and another uses it for Chinese speech.
- **Links:** [Hugging Face](https://huggingface.co/hexgrad/Kokoro-82M) · [Repo](https://github.com/remsky/Kokoro-FastAPI)
- **Family** (as declared on Hugging Face): fine-tuned from [yl4579/StyleTTS2-LJSpeech](https://huggingface.co/yl4579/StyleTTS2-LJSpeech); others here built on it: [MediaPipe Text-to-Speech (Kokoro-82M, PocketTTS, Phonon-31M)](../ecosystems-hubs-catalogs/mediapipe-task-bundles.md#mediapipe-text-to-speech-kokoro-82m-pockettts-phonon-31m), [Kokoro-82M ONNX (Transformers.js)](../ecosystems-hubs-catalogs/browser-runtimes-webllm-transformers-js-litert-lm.md#kokoro-82m-onnx-transformersjs)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48877654) · [2](https://news.ycombinator.com/item?id=48823296) · [3](https://news.ycombinator.com/item?id=45117321) · [4](https://news.ycombinator.com/item?id=42801232)
- **Popularity:** 7,397 Hugging Face likes · 13,923,369 recent downloads · licence on record: apache-2.0

### LocalAI

**tool-app** · by LocalAI project · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2023-03 · active

- **What it does:** A self-hosted server that exposes OpenAI and Anthropic style APIs for chat, images, speech and video, installing the model and the matching backend for the local CPU or GPU. Speech routes cover both transcription and synthesis.
- **Good at:** One server for several modalities with an OpenAI-compatible base URL, and a container or desktop install.
- **Weak at:** Broad scope means speech is one part of a larger system, and individual backends vary in maturity.
- **What people say:** Users report a Docker error, 'no matching manifest for windows/amd64', when starting LocalAI on Windows. One thread reports a Java LocalAiChatModel client that times out with InterruptedIOException even after the timeout was raised.
- **Links:** [Home](https://localai.io/)
- **Discussion:** [1](https://stackoverflow.com/questions/77096001) · [2](https://stackoverflow.com/questions/77257074)

### Orpheus-FastAPI

**tool-app** · by community (model by Canopy Labs) · 3B params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2025-03 · maintained

- **What it does:** A FastAPI front end with a web UI and an OpenAI-style speech route. It sends token generation to a separate llama.cpp or other OpenAI-compatible server that runs the Orpheus 3B speech model, and it converts the output to audio.
- **Good at:** Expressive English speech with emotion tags and a self-hosted OpenAI-style route.
- **Weak at:** Two servers must run together, and the model card describes English as the main language; forks differ in voice count and features.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/canopylabs/orpheus-3b-0.1-ft)
- **Family** (as declared on Hugging Face): fine-tuned from [canopylabs/orpheus-3b-0.1-pretrained](https://huggingface.co/canopylabs/orpheus-3b-0.1-pretrained); others here built on it: [Orpheus TTS 3B](../speech-audio/text-to-speech.md#orpheus-tts-3b)
- **Popularity:** 772 Hugging Face likes · 31,747 recent downloads · licence on record: apache-2.0

### sherpa-onnx

**library** · by k2-fsa · memory need unknown · runs on cpu, npu, phone, browser · licence: Apache-2.0 · released unknown · active

- **What it does:** A toolkit that runs speech recognition, synthesis, voice activity detection, keyword spotting and speaker tasks through ONNX Runtime. It includes a WebSocket server and client and builds for desktop, mobile, WebAssembly and several embedded chips.
- **Good at:** Broad on-device coverage, from phones and browsers to small CPUs and NPUs, with one toolkit for many tasks.
- **Weak at:** Usually needs model files chosen per task and some setup work; it is a toolkit more than an end-user server.
- **What people say:** Commenters use sherpa-onnx as a fully local runtime for speech tasks. One builds a voice-chat project on it, running Kokoro for speech output and Parakeet for transcription with voice activity detection. Another suggests Parakeet and Whisper as small local speech models that run through it.
- **Links:** [Home](https://k2-fsa.github.io/sherpa/onnx/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50782251) · [2](https://news.ycombinator.com/item?id=50287289)

### Speaches

**tool-app** · by speaches-ai · memory need unknown · runs on cpu, nvidia · licence: unknown · released unknown · maintained

- **What it does:** An OpenAI API-compatible server for speech. It serves streaming transcription with faster-whisper and speech generation with Kokoro or Piper, and it adds voice activity detection and a Realtime-style endpoint. It can host several speech models behind one URL.
- **Good at:** Lets OpenAI-compatible clients use local speech-to-text and text-to-speech unchanged, with both engines in one server.
- **Weak at:** Quality and speed depend on the chosen models, and the licence is not stated on the documentation page, so check the repository.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/speaches-ai) · [Home](https://speaches.ai/)

### whisper.cpp server

**tool-app** · by ggml-org · memory need unknown · runs on cpu, nvidia, apple · licence: MIT · released unknown · active

- **What it does:** A plain C and C++ port of Whisper speech recognition that includes a small HTTP server example for transcription requests. It runs on CPU and on several GPU backends without a Python runtime.
- **Good at:** Light, dependency-free deployment on CPUs, Apple silicon and small machines, with quantized model files.
- **Weak at:** The bundled server is minimal and does not offer speech synthesis or a full OpenAI API surface, so wrappers are often added on top.
- **What people say:** Users ask which Whisper model handles Chinese well, and one thread reports that the large model is too slow for transcription while tiny is too inaccurate. Another thread asks how to convert a fine-tuned Whisper checkpoint to GGML, and reports that the converted file did not work.
- **Links:** [Hugging Face](https://huggingface.co/ggerganov/whisper.cpp)
- **Discussion:** [1](https://huggingface.co/ggerganov/whisper.cpp/discussions/16) · [2](https://huggingface.co/ggerganov/whisper.cpp/discussions/10)
- **Popularity:** 1,716 Hugging Face likes · licence on record: mit

### WhisperLive

**tool-app** · by collabora · memory need unknown · runs on cpu, nvidia · licence: MIT · released 2023-08 · maintained

- **What it does:** A server for nearly live transcription: clients stream microphone or browser audio, and the server returns partial and final text using Whisper-family models.
- **Good at:** Streaming captions and short-latency transcripts from a browser or microphone client.
- **Weak at:** Not a batch transcription service, and latency and accuracy depend on the model and hardware chosen.
- **What people say:** Commenters use WhisperLive for near-real-time transcription. One reports low latency in testing, and another uses it to produce live subtitles through a browser extension. One notes it supports both faster-whisper and TensorRT backends.
- **Links:** [Home](https://pypi.org/project/whisper-live/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44895311) · [2](https://news.ycombinator.com/item?id=41146170) · [3](https://news.ycombinator.com/item?id=39182448) · [4](https://news.ycombinator.com/item?id=39180974)

### WhisperX

**library** · by m-bain · memory need unknown · runs on nvidia, cpu · licence: BSD-2-Clause · released 2024-02 · maintained

- **What it does:** A Whisper-based speech recognition pipeline that adds word-level timestamps through wav2vec2 alignment and speaker diarization. It is usually run as a Python tool or library rather than as a server, and community wrappers add an HTTP layer.
- **Good at:** Accurate word timings and speaker labels for transcripts from local audio files.
- **Weak at:** Batch-oriented, and the diarization step needs a separate model and access terms that are outside this package.
- **What people say:** Commenters value WhisperX for word-level timestamps and speaker labels. One team used it in a ticket-extraction pipeline but found it struggles with overlapping speech and quick language switches. Setup is a common complaint: one says it needs a downgraded FFmpeg, and another notes its pyannote dependency complicates scripted installs.
- **Links:** [Home](https://pypi.org/project/whisperx/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50782795) · [2](https://news.ycombinator.com/item?id=49512830) · [3](https://news.ycombinator.com/item?id=48822845) · [4](https://news.ycombinator.com/item?id=48178641)

### Wyoming protocol

**library** · by OHF-Voice (Open Home Foundation) · memory need unknown · runs on cpu · licence: MIT · released 2023-04 · active

- **What it does:** A small peer-to-peer protocol that lets speech recognition, synthesis, wake-word and other voice services run as separate processes and connect to a voice assistant. The Python package provides the building blocks that the Wyoming servers use.
- **Good at:** Keeps voice services modular, so one speech engine can be swapped without changing the assistant.
- **Weak at:** It is a protocol, not a user-facing server, and it is mainly used in home-automation setups.
- **What people say:** Commenters describe Wyoming as the protocol Home Assistant uses to connect Whisper, Piper and other voice services. One wishes a tool offered Wyoming support for plug-and-play use with Home Assistant, and another reports that someone has wrapped Kokoro in it.
- **Links:** [Home](https://pypi.org/project/wyoming/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48826675) · [2](https://news.ycombinator.com/item?id=43368983) · [3](https://news.ycombinator.com/item?id=40748735)

### wyoming-faster-whisper

**tool-app** · by OHF-Voice (Open Home Foundation) · memory need unknown · runs on cpu, nvidia · licence: MIT · released 2023-04 · maintained

- **What it does:** A Wyoming-protocol server that provides speech-to-text using faster-whisper, so a voice assistant hub can send it audio and receive transcripts.
- **Good at:** Simple local speech-to-text for home voice assistants, with CPU and NVIDIA options.
- **Weak at:** Only does speech-to-text on the Wyoming side; synthesis needs a separate server.
- **What people say:** One commenter lists wyoming-faster-whisper as the speech-to-text part of a Home Assistant voice setup, alongside Piper for TTS and an Ollama or OpenAI-compatible endpoint.
- **Links:** [Home](https://pypi.org/project/wyoming-faster-whisper/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49253849)

### wyoming-openai

**tool-app** · by roryeckel · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2025-06 · maintained

- **What it does:** A proxy that turns an OpenAI-compatible speech API into Wyoming-protocol services, so a voice assistant can use any local or remote endpoint that speaks the OpenAI audio routes.
- **Good at:** Connects Wyoming voice pipelines to existing OpenAI-style servers such as Speaches or LocalAI.
- **Weak at:** It adds a hop and only as good as the upstream server; the licence is not stated on its package page.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://pypi.org/project/wyoming-openai/)

### wyoming-piper

**tool-app** · by rhasspy · memory need unknown · runs on cpu · licence: MIT · released 2023-04 · maintained

- **What it does:** A Wyoming-protocol server that wraps the Piper text-to-speech engine, so a voice assistant can request spoken replies from a local voice model.
- **Good at:** Light CPU-only speech synthesis suited to small home servers and single-board computers.
- **Weak at:** Voice quality is more limited than larger neural speech models, and it only provides synthesis.
- **What people say:** One commenter lists wyoming-piper as the text-to-speech part of a Home Assistant voice setup. Another describes running Piper and Whisper as Wyoming containers with Docker Compose and letting Home Assistant detect them, with little model tuning needed.
- **Links:** [Home](https://pypi.org/project/wyoming-piper/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49253849) · [2](https://news.ycombinator.com/item?id=41407590)

### chatterbox-tts-api

**tool-app** · by travisvn · 0.5B params · memory need unknown · runs on nvidia, apple · licence: AGPL-3.0 · released 2025-05 · stale

- **What it does:** A REST wrapper around the Chatterbox text-to-speech model from Resemble AI that exposes an OpenAI-compatible speech route and supports voice cloning from a reference clip.
- **Good at:** Gives Chatterbox an OpenAI-style interface that front ends such as Open WebUI can call.
- **Weak at:** The package has not had a release since mid-2025, and AGPL terms apply if it is offered as a network service.
- **What people say:** One commenter, who presents the wrapper as their own, says it fixes installation and size-limit problems in the upstream Chatterbox repository and rates its voice cloning as the best local option they have used.
- **Links:** [Hugging Face](https://huggingface.co/ResembleAI/chatterbox) · [Home](https://pypi.org/project/chatterbox-tts-api/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44261229) · [2](https://news.ycombinator.com/item?id=44254723)
- **Popularity:** 1,935 Hugging Face likes · 3,217,004 recent downloads · licence on record: mit

### Vosk server

**tool-app** · by Alpha Cephei · memory need unknown · runs on cpu, phone · licence: unknown · released unknown · stale

- **What it does:** An offline speech recognition toolkit based on Kaldi, with a server mode for network clients. It supports many languages with small models that run on Raspberry Pi and phones.
- **Good at:** Works offline on very small hardware and supports many languages with compact models.
- **Weak at:** Older acoustic models and the latest Python package dates to late 2022, so newer Whisper-era accuracy is not available; licence not stated on the page.
- **What people say:** One commenter describes vosk-server as a deployable option with models for many languages and accents, and praises the support channel around it.
- **Links:** [Home](https://alphacephei.com/vosk/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=25103114)

## Where to watch

- <https://speaches.ai/>
- <https://github.com/OHF-voice/wyoming>
- <https://k2-fsa.github.io/sherpa/onnx/>
- <https://localai.io/>
- <https://alphacephei.com/vosk/>
