# OS built-in and SDK speech recognition

*Family: [How people use them (app-level categories)](README.md) · 17 entries · maturity: moving-fast · researched 2026-12-02*

Speech-to-text that ships with the operating system or an app SDK so developers get on-device transcription without bundling a model.

**Uses:** iOS and Mac app dictation and transcription; Android voice typing and captions; Cross-platform apps embedding an offline recogniser; Embedded and Raspberry Pi voice control; Live captions

## State of play

Apple's SpeechAnalyzer and SpeechTranscriber (iOS 26 and macOS 26) put a system-managed on-device model outside the app's memory and download size, aimed at long-form and distant audio; Argmax says it covers about ten languages and lacks custom vocabulary and diarization. Android has an on-device SpeechRecognizer since API 31 and an ML Kit GenAI Speech Recognition API (alpha) whose Advanced mode runs Gemini Nano on selected 2025-26 devices. Windows voice typing still uses online Azure speech, while Live Captions is on-device. In the browser, the Web Speech API may send audio to a server unless on-device processing is required. For anything cross-platform, developers reach for open SDKs: WhisperKit and FluidAudio on Apple, sherpa-onnx (Android, iOS, WASM, NPUs, Raspberry Pi), Moonshine Voice, whisper.cpp and the older Vosk. Legacy projects (DeepSpeech, Coqui STT) are discontinued.

## What's still missing

No OS-level offline speech recogniser ships on desktop Linux; Windows built-in dictation is cloud; the OS recognisers (Apple, Google) are closed models you cannot fine-tune; the research did not find Windows or Android practitioner comparisons in the sources available.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Android SpeechRecognizer (on-device)](#android-speechrecognizer-on-device) | library | ? | ? | phone | Android platform API (Apache-2.0 AOSP API; recogniser service is a Google component) | maintained |
| [Apple SpeechAnalyzer / SpeechTranscriber](#apple-speechanalyzer--speechtranscriber) | library | ? | ? | apple | Apple SDK (proprietary, free with the OS; closed source) | active |
| [april-asr](#april-asr) | library | 0.1 GB | ≤16 GB | cpu | GPL-3.0 | maintained |
| [FluidAudio](#fluidaudio) | library | 1 GB | ≤16 GB | apple | Apache-2.0 (Sortformer diarization under the NVIDIA Open Model License) | active |
| [macOS Dictation and SFSpeechRecognizer](#macos-dictation-and-sfspeechrecognizer) | library | ? | ? | apple | Apple SDK (proprietary, free with the OS) | maintained |
| [ML Kit GenAI Speech Recognition](#ml-kit-genai-speech-recognition) | library | ? | ? | phone, npu | proprietary Google SDK, free; alpha with no SLA or deprecation policy | active |
| [Moonshine Voice](#moonshine-voice) | library | 0.1 GB | ≤16 GB | cpu, apple, phone, browser | MIT (legacy non-English non-streaming models under a non-commercial community licence) | active |
| [Picovoice Leopard](#picovoice-leopard) | library | ? | ? | cpu, phone, browser | repo listed as Apache-2.0 but every user needs a Picovoice AccessKey checked online and usage limits apply after a trial; effectively proprietary freemium | active |
| [sherpa-onnx](#sherpa-onnx) | library | 0.1 GB | ≤16 GB | cpu, phone, browser, mcu, npu, nvidia | Apache-2.0 | active |
| [Vosk](#vosk) | library | 0.1 GB | ≤16 GB | cpu, phone, browser | Apache-2.0 (individual models carry their own licences, a few are non-commercial) | maintained |
| [Web Speech API (SpeechRecognition) with on-device mode](#web-speech-api-speechrecognition-with-on-device-mode) | library | ? | ? | browser | web standard; implementations are browser-vendor components | active |
| [whisper.cpp](#whispercpp) | library | 0.3 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser, npu | MIT | active |
| [WhisperKit](#whisperkit) | library | 0.2 GB | ≤16 GB | apple | MIT | active |
| [Windows Live Captions and voice typing](#windows-live-captions-and-voice-typing) | library | ? | ? | cpu, npu | Windows feature (proprietary, free with the OS) | active |
| [Coqui STT](#coqui-stt) | library | 0.2 GB | ≤16 GB | cpu, phone | MPL-2.0 | superseded |
| [Mozilla DeepSpeech](#mozilla-deepspeech) | library | 0.2 GB | ≤16 GB | cpu, phone | MPL-2.0 | superseded |
| [PocketSphinx](#pocketsphinx) | library | 50 MB | ≤16 GB | cpu, mcu, phone | BSD-like (repo says see LICENSE; the research did not confirm the exact text) | stale |

## Entries

### Android SpeechRecognizer (on-device)

**library** · by Google / Android · memory need unknown · runs on phone · licence: Android platform API (Apache-2.0 AOSP API; recogniser service is a Google component) · released 2022 · maintained

- **What it does:** createOnDeviceSpeechRecognizer (API 31+) with isOnDeviceRecognitionAvailable, checkRecognitionSupport and triggerModelDownload; the default createSpeechRecognizer is documented as likely to stream audio to remote servers.
- **Good at:** No bundled model, offline when the language pack is downloaded.
- **Weak at:** Behaviour depends on which recognition service the device ships; the docs say it is not meant for continuous recognition.
- **Research note (no link, unverified):** Developers who need guaranteed offline behaviour tend to bundle sherpa-onnx, Vosk or Whisper-based engines instead.
- **Links:** [Home](https://developer.android.com/reference/android/speech/SpeechRecognizer)

### Apple SpeechAnalyzer / SpeechTranscriber

**library** · by Apple · n/a (Apple system model) params · memory need unknown · runs on apple · licence: Apple SDK (proprietary, free with the OS; closed source) · released 2025-09 · active

- **What it does:** On-device Speech framework API for iOS 26, macOS 26 and later with SpeechTranscriber for long-form speech and DictationTranscriber for the older dictation model; the system manages the model so it adds nothing to app size or memory.
- **Good at:** Zero model management, volatile (partial) plus final results, long meetings and distant speakers, free.
- **Weak at:** Limited language list, no custom vocabulary, no diarization or language detection, only Apple's model, fixes arrive with OS updates, and it requires the very latest OS.
- **What people say:** Argmax, which sells an alternative, says it matches mid-tier Whisper models on long conversational speech but you cannot swap or fine-tune it; TypeWhisper and FluidVoice expose it as one engine among many.
- **Links:** [Home](https://developer.apple.com/documentation/speech/speechanalyzer)
- **Discussion:** [1](https://www.argmaxinc.com/blog/apple-and-argmax) · [2](https://developer.apple.com/videos/play/wwdc2025/277/)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44311787)

### april-asr

**library** · by community (abb128) · small English models params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2023 · maintained

- **What it does:** Minimal C library for offline streaming speech-to-text with Python and C# bindings; used by Speech Note and Live Captions style apps.
- **Good at:** Very small streaming recogniser.
- **Weak at:** The README says major rewrites are underway and the model format will change; small star count.
- **What people say:** A commenter pointed others to the april-asr package as the starting point for offline streaming speech-to-text. A pull request adds a Nix flake so downstream LiveCaptions builds can skip the submodule flag.
- **Links:** [Repo](https://github.com/abb128/april-asr)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43373942) · [2](https://github.com/abb128/april-asr/pull/9)
- **Popularity:** 221 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/abb128/april-asr/issues/17) · [2](https://github.com/abb128/april-asr/pull/10)

### FluidAudio

**library** · by FluidInference · Parakeet TDT v3, Parakeet EOU, SenseVoice, Paraformer, Silero VAD, Pyannote and Sortformer diarization params · needs about 1 GB of memory (estimate) · runs on apple · licence: Apache-2.0 (Sortformer diarization under the NVIDIA Open Model License) · released 2025 · active

- **What it does:** Swift SDK of Core ML audio models running on the Neural Engine, used by more than 40 apps including VoiceInk, Spokenly and Hex.
- **Good at:** Fastest local path on Apple silicon according to practitioners; ASR, VAD and diarization in one SDK.
- **Weak at:** Apple platforms only; recent issues are Xcode 26.4 concurrency errors, ANE compile failures on some chips, chunk-boundary dropouts and language drift, and requests for more models.
- **What people say:** A Hacker News commenter called Parakeet via FluidAudio hands down the fastest local models they had tried because of Neural Engine offload.
- **Links:** [Repo](https://github.com/FluidInference/FluidAudio)
- **Discussion:** [1](https://github.com/FluidInference/FluidAudio/issues?q=is%3Aissue+sort%3Acomments-desc) · [2](https://news.ycombinator.com/item?id=47258801)
- **Popularity:** 3,352 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “FluidAudio is a Swift SDK for fully local, low-latency audio AI on Apple devices, with inference offloaded to the Apple Neural Engine (ANE), resulting in less memory and generally faster inference.” [source](https://github.com/FluidInference/FluidAudio)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50015975) · [2](https://news.ycombinator.com/item?id=49100991) · [3](https://news.ycombinator.com/item?id=48948979)

### macOS Dictation and SFSpeechRecognizer

**library** · by Apple · memory need unknown · runs on apple · licence: Apple SDK (proprietary, free with the OS) · released 2016 · maintained

- **What it does:** The built-in system Dictation feature and the older SFSpeechRecognizer API; Apple's page says you can check whether dictation inputs are processed on device, and macOS 27 adds an English-only on-device clean-up model for spelling, punctuation and capitalization on M3 or later Macs with at least 12 GB of memory.
- **Good at:** Always present, no install, tightly integrated with every text field.
- **Weak at:** Not available in all languages; a Handy user complained third-party local apps have a noticeable delay yet asked whether they beat the built-in dictation, which was described as much faster; SFSpeechRecognizer is superseded by SpeechAnalyzer.
- **What people say:** Mac users weigh third-party dictation apps against the built-in one mainly on accuracy and punctuation rather than privacy.
- **Links:** [Home](https://support.apple.com/guide/mac-help/use-dictation-mh40584/mac)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47143755)

### ML Kit GenAI Speech Recognition

**library** · by Google · Gemini Nano in Advanced mode; classic on-device model in Basic mode params · memory need unknown · runs on phone, npu · licence: proprietary Google SDK, free; alpha with no SLA or deprecation policy · released 2026 · active

- **What it does:** Android API with Basic mode (like the platform SpeechRecognizer, API 31+, 15 languages) and Advanced mode (Gemini Nano via AICore, 22 languages) for microphone, file or stream input, with word timing for streaming sources.
- **Good at:** Broader language coverage in Advanced mode without separate language packs; decodes MP3, WAV, FLAC, M4A and OGG on device.
- **Weak at:** Advanced mode only on Pixel 10 and 11 and selected Qualcomm, MediaTek and Exynos 2600 devices, not on unlocked bootloaders; most languages are beta; alpha API may break.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://developers.google.com/ml-kit/genai/speech-recognition/android)

### Moonshine Voice

**library** · by Moonshine AI · tiny (about 1 MB class) to base models params · needs about 0.1 GB of memory (estimate) · runs on cpu, apple, phone, browser · licence: MIT (legacy non-English non-streaming models under a non-commercial community licence) · released 2025 · active

- **What it does:** Open toolkit for real-time voice agents with speech-to-text, intent recognition and text-to-speech for Python, JavaScript/WASM, iOS, Android, macOS, Linux, Windows and Raspberry Pi.
- **Good at:** Streaming transcription with small models across mobile and edge.
- **Weak at:** Fewer languages than Whisper; newer with less field reporting.
- **What people say:** Recommended for low-latency streaming; Handy and Voxtype both integrate it.
- **Links:** [Repo](https://github.com/moonshine-ai/moonshine)
- **Discussion:** [1](https://www.onresonant.com/resources/local-stt-models-2026)
- **Popularity:** 11,660 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Moonshine Voice is an open source AI toolkit for developers building real-time voice agents and applications.” [source](https://github.com/moonshine-ai/moonshine)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Speech to text in English, Spanish, German, Mandarin, Japanese, Korean, Vietnamese, Tagalog, Ukrainian, and Arabic, and text to speech in English, Spanish, Arabic, German, French, Hindi, Italian, Japanese, Korean, Dutch, Portuguese, Russian, Turkish, Ukrainian, Vietnamese, and Mandarin.” [source](https://github.com/moonshine-ai/moonshine)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48963011) · [2](https://news.ycombinator.com/item?id=47188969)

### Picovoice Leopard

**library** · by Picovoice · memory need unknown · runs on cpu, phone, browser · licence: repo listed as Apache-2.0 but every user needs a Picovoice AccessKey checked online and usage limits apply after a trial; effectively proprietary freemium · released unknown · active

- **What it does:** On-device speech-to-text SDK for Linux, macOS, Windows, Android, iOS, browsers and Raspberry Pi in English, French, German, Italian, Japanese, Korean, Portuguese and Spanish.
- **Good at:** Small commercial-grade SDK with broad platform coverage.
- **Weak at:** Needs an AccessKey validated against Picovoice servers and has trial limits, so it is not freely redistributable.
- **What people say:** Commenters describe Leopard as a fully on-device speech-to-text engine. One developer used it in an Express.js app for transcription, and another wrote a tutorial on creating subtitle files with its Python SDK.
- **Links:** [Repo](https://github.com/Picovoice/leopard)
- **Discussion:** [1](https://news.ycombinator.com/item?id=31435437) · [2](https://news.ycombinator.com/item?id=32666871)
- **Popularity:** 486 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=30618648) · [2](https://news.ycombinator.com/item?id=40275546)

### sherpa-onnx

**library** · by k2-fsa (Next-gen Kaldi) · supports Zipformer, Paraformer, SenseVoice, Whisper, Moonshine, Parakeet TDT, TeleSpeech params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser, mcu, npu, nvidia · licence: Apache-2.0 · released 2022 · active

- **What it does:** Offline and streaming ASR, TTS, VAD, diarization, keyword spotting, speaker ID, enhancement and more on ONNX Runtime, with bindings for C++, Python, JavaScript, Java, C#, Kotlin, Swift, Go, Dart, Rust and WebAssembly and support for Android, iOS, Raspberry Pi, Jetson, and Rockchip, Qualcomm, Ascend, Axera and Intel NPUs.
- **Good at:** The widest platform and language-binding coverage of any open speech runtime; a de facto SDK for apps that need offline speech on phones and embedded boards.
- **Weak at:** Large issue backlog; frequent questions about streaming examples, NeMo exports, CUDA and onnxruntime setup, and Android crashes.
- **What people say:** The issue tracker is dominated by streaming usage questions, model-choice questions and embedded-board ports (RK3568), showing it is the go-to for embedded speech.
- **Links:** [Repo](https://github.com/k2-fsa/sherpa-onnx)
- **Discussion:** [1](https://github.com/k2-fsa/sherpa-onnx/issues?q=is%3Aissue+sort%3Acomments-desc)
- **Popularity:** 16,401 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50287289) · [2](https://github.com/k2-fsa/sherpa-onnx/issues/1430)

### Vosk

**library** · by Alpha Cephei · small models about 50 MB; larger server models params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser · licence: Apache-2.0 (individual models carry their own licences, a few are non-commercial) · released 2019 · maintained

- **What it does:** Kaldi-based offline speech recognition API for Android, iOS, Raspberry Pi and servers with 20+ languages and bindings for Python, Java, Node, C#, C++, Rust and Go.
- **Good at:** Tiny models, true low-latency streaming on weak hardware, custom vocabulary and grammars.
- **Weak at:** Accuracy trails Whisper-class models; Indian English model reported weak by a user.
- **What people say:** A maintainer reply on a user's Asterisk IVR issue tells people to run a persistent Vosk server instead of loading the model per request; users keep it for phone and embedded cases.
- **Links:** [Repo](https://github.com/alphacep/vosk-api)
- **Discussion:** [1](https://github.com/alphacep/vosk-api/issues/1297)
- **Popularity:** 15,302 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Vosk is an offline open source speech recognition toolkit.” [source](https://github.com/alphacep/vosk-api)
- **Discussions that name it:** [1](https://github.com/alphacep/vosk-api/issues/438) · [2](https://github.com/alphacep/vosk-api/issues/325)

### Web Speech API (SpeechRecognition) with on-device mode

**library** · by W3C community / browser vendors · memory need unknown · runs on browser · licence: web standard; implementations are browser-vendor components · released unknown · active

- **What it does:** Browser speech recognition whose processLocally, available() and install() let a page require on-device recognition and install language packs; MDN marks it limited availability.
- **Good at:** No extra library; can run offline when local processing is required.
- **Weak at:** Per MDN, on some browsers audio goes to a web service by default and only works offline if on-device recognition is required.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition)

### whisper.cpp

**library** · by ggml-org (Georgi Gerganov) · Whisper tiny to large (tiny about 273 MB RAM, large about 3.9 GB) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser, npu · licence: MIT · released 2022-10 · active

- **What it does:** C/C++ Whisper runtime with integer quantization and backends for Metal, Core ML, CUDA, Vulkan, ROCm, OpenVINO, AMD Ryzen AI NPU and Ascend, plus WebAssembly, iOS, Android and Raspberry Pi builds.
- **Good at:** Runs almost anywhere; the engine behind most local Whisper apps.
- **Weak at:** Whisper's own weaknesses (silence hallucinations); it is a runtime, not an app.
- **What people say:** The ecosystem default; discussions include a native macOS dictation app built on it.
- **Links:** [Repo](https://github.com/ggml-org/whisper.cpp)
- **Discussion:** [1](https://github.com/ggml-org/whisper.cpp/discussions)
- **Popularity:** 55,809 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50570433) · [2](https://news.ycombinator.com/item?id=50373071) · [3](https://news.ycombinator.com/item?id=50071395) · [4](https://news.ycombinator.com/item?id=50070754)

### WhisperKit

**library** · by Argmax · Whisper tiny to large-v3 (large-v3 build about 626 MB) params · needs about 0.2 GB of memory (estimate) · runs on apple · licence: MIT · released 2024 · active

- **What it does:** Swift package that runs Whisper on the Apple Neural Engine via Core ML, with sibling SpeakerKit (Pyannote diarization) and TTSKit (Qwen3-TTS), a local OpenAI-style audio server, and a CLI.
- **Good at:** Open-source, swappable and fine-tunable Whisper on iOS 17 and macOS 14; custom vocabulary; long-file chunking at silence.
- **Weak at:** Issues center on model-load errors, an iPhone 11 Pro sample failing, memory kills and leaks with some compute options, timestamps off with VAD, and non-English quality; some paths require an internet connection.
- **What people say:** On Hacker News one developer is a big fan of it for local dictation-style use, citing diarization, custom dictionaries and TTS support.
- **Links:** [Repo](https://github.com/argmaxinc/WhisperKit)
- **Discussion:** [1](https://github.com/argmaxinc/WhisperKit/issues?q=is%3Aissue+sort%3Acomments-desc) · [2](https://news.ycombinator.com/item?id=47258801)
- **Popularity:** 6,480 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48544370) · [2](https://news.ycombinator.com/item?id=50077458) · [3](https://news.ycombinator.com/item?id=49179357)

### Windows Live Captions and voice typing

**library** · by Microsoft · memory need unknown · runs on cpu, npu · licence: Windows feature (proprietary, free with the OS) · released 2022 · active

- **What it does:** Live Captions generates captions on device in 22 languages on Windows 11 22H2 or later; translation needs Copilot+ PCs. By contrast Microsoft says voice typing (Win+H) uses online recognition powered by Azure Speech and needs internet, with only Copilot+ Fluid dictation clean-up running locally.
- **Good at:** Private on-device captions for any audio; nothing to install.
- **Weak at:** Captions are for reading, not for inserting text; voice typing is cloud, so it does not belong in local-only workflows.
- **What people say:** Third-party local dictation apps exist largely because built-in Windows voice typing is online-only.
- **Links:** [Home](https://support.microsoft.com/en-us/topic/use-live-captions-to-better-understand-audio-b52da59c-14b8-4031-aeeb-f6a47e6055df)
- **Discussion:** [1](https://support.microsoft.com/en-us/windows/use-voice-typing-to-talk-instead-of-type-on-your-pc-fec94565-c4bd-329d-e59a-af033fa5689f)

### Coqui STT

**library** · by Coqui · needs about 0.2 GB of memory (estimate) · runs on cpu, phone · licence: MPL-2.0 · released 2021 · superseded

- **What it does:** Toolkit for training and running streaming speech-to-text, the continuation of Mozilla DeepSpeech; the README says it is no longer actively maintained and points users to Whisper.
- **Good at:** Historical; still used inside Speech Note as an engine.
- **Weak at:** Unmaintained; model zoo no longer hosted.
- **Research note (no link, unverified):** Superseded by Whisper-class and Kaldi-class models.
- **Links:** [Repo](https://github.com/coqui-ai/STT)
- **Popularity:** 2,603 GitHub stars · licence on record: MPL-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44381224) · [2](https://news.ycombinator.com/item?id=32720663)

### Mozilla DeepSpeech

**library** · by Mozilla · needs about 0.2 GB of memory (estimate) · runs on cpu, phone · licence: MPL-2.0 · released 2017 · superseded

- **What it does:** Offline on-device speech-to-text engine built on Baidu's Deep Speech research and TensorFlow; the repository was archived on 2025-06-19 and the project is discontinued.
- **Good at:** Historical reference.
- **Weak at:** Discontinued and archived.
- **Research note (no link, unverified):** Old tutorials still recommend it; people should use Vosk, sherpa-onnx or Whisper instead.
- **Links:** [Repo](https://github.com/mozilla/DeepSpeech)
- **Popularity:** 26,767 GitHub stars · licence on record: MPL-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “DeepSpeech is an open-source Speech-To-Text engine, using a model trained by machine learning techniques based on Baidu's Deep Speech research paper _.” [source](https://github.com/mozilla/DeepSpeech)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49935219) · [2](https://news.ycombinator.com/item?id=48266503) · [3](https://news.ycombinator.com/item?id=48105654) · [4](https://news.ycombinator.com/item?id=44380827) · [5](https://news.ycombinator.com/item?id=40240235) · [6](https://news.ycombinator.com/item?id=38533831)

### PocketSphinx

**library** · by Carnegie Mellon University (maintained by David Huggins-Daines) · needs about 50 MB of memory (estimate) · runs on cpu, mcu, phone · licence: BSD-like (repo says see LICENSE; the research did not confirm the exact text) · released unknown · stale

- **What it does:** Large-vocabulary speaker-independent continuous speech recognition engine in C with Python bindings; compact and old.
- **Good at:** Tiny footprint, keyword spotting and fixed-grammar commands.
- **Weak at:** Accuracy far behind neural recognisers for free dictation.
- **Research note (no link, unverified):** Kept alive for compactness; most newcomers use Vosk or sherpa-onnx instead.
- **Links:** [Repo](https://github.com/cmusphinx/pocketsphinx)
- **Popularity:** 4,354 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9660617) · [2](https://github.com/cmusphinx/pocketsphinx/issues/57) · [3](https://github.com/cmusphinx/pocketsphinx/issues/277) · [4](https://github.com/cmusphinx/pocketsphinx/issues/275)

## Where to watch

- developer.apple.com Speech framework release notes
- developer.android.com ML Kit GenAI
- github.com/k2-fsa/sherpa-onnx
- github.com/argmaxinc/WhisperKit
- github.com/FluidInference/FluidAudio
- github.com/moonshine-ai/moonshine
