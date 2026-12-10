# Desktop dictation apps

*Family: [How people use them (app-level categories)](README.md) · 40 entries · maturity: moving-fast · researched 2026-12-10*

Lets you hold a hotkey, speak, and have a local speech-to-text model paste the text into whatever app has focus.

**Uses:** Hands-free writing in any text field; Accessibility and RSI relief; Dictating prompts to coding agents and chat apps; Private dictation with no audio leaving the machine; Optional LLM clean-up of the raw transcript

## State of play

A crowded open-source field now sits on top of a few engines: Whisper (via whisper.cpp or faster-whisper), NVIDIA Parakeet (v3 for 25 European languages, plus a newer English Unified model), Moonshine, Qwen3-ASR and Cohere Transcribe. Handy, Hex, OpenWhispr, VoiceInk and TypeWhisper cover macOS and often Windows; hyprwhspr and Voxtype are the Wayland/Hyprland-native Linux options. Practitioners increasingly pick Parakeet over Whisper for English because it feels faster and rarely invents text on silence, while Whisper large-v3-turbo stays the pick for noisy audio and languages outside Parakeet's 25. The recurring pain is not the model but the plumbing: pasting into terminals and Wayland, global hotkeys, clipped first words from microphone start-up delay, and prebuilt binaries crashing on older CPUs. Several apps now add optional LLM post-processing (spoken punctuation, rewrite modes), and a few small clean-up models are shipping alongside the ASR. Paid closed apps (Superwhisper, MacWhisper, Spokenly's paid tiers) still exist but all have offline local-model modes.

## What's still missing

Truly streaming dictation (words appearing as you speak) is still mostly chunked in the apps users run; Linux/Wayland text insertion remains fragile; there is no good open model for heavy-accent or noisy-room English that is as small as Parakeet.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Amical](#amical) | tool-app | 1 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [Buzz](#buzz) | tool-app | 1 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | active |
| [Canary-Qwen 2.5B](#canary-qwen-25b) | neural-model | 5.5 GB | ≤16 GB | nvidia | check card (CC-BY-4.0 reported for sibling NVIDIA ASR models; not re-verified) | maintained |
| [Cohere Transcribe 2](#cohere-transcribe-2) | neural-model | 5.2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Cohere Transcribe 2 Nano](#cohere-transcribe-2-nano) | neural-model | 1.1 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Epicenter Whispering](#epicenter-whispering) | tool-app | 1 GB | ≤16 GB | cpu, apple, browser | AGPL-3.0-or-later (Epicenter repo) | active |
| [FluidVoice](#fluidvoice) | tool-app | 1 GB | ≤16 GB | apple | GPL-3.0 for the Mac app since 2026-02 (earlier releases Apache-2.0); Fluid Speech Pro weights CC-BY-4.0 | active |
| [FUTO Voice Input](#futo-voice-input) | tool-app | 0.5 GB | ≤16 GB | phone | FUTO Source First License 1.0 (source-available, not OSI open source) | active |
| [GigaAM v3 / v4](#gigaam-v3--v4) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [GLM-ASR-Nano-2512](#glm-asr-nano-2512) | neural-model | 5.4 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [Granite 4.0 1B Speech](#granite-40-1b-speech) | neural-model | 5.6 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Handy](#handy) | tool-app | 1 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | active |
| [Hex (anomalyco)](#hex-anomalyco) | tool-app | 1 GB | ≤16 GB | cpu, apple | MIT | active |
| [hyprwhspr](#hyprwhspr) | tool-app | 1 GB | ≤16 GB | cpu, nvidia, amd | MIT | active |
| [MacWhisper](#macwhisper) | tool-app | 1 GB | ≤16 GB | apple | proprietary, free tier plus a one-time Pro licence (about 64 EUR per the product page) | active |
| [Moonshine](#moonshine) | neural-model | 0.3 GB | ≤16 GB | cpu, apple, phone, browser | MIT code and models by default; legacy non-streaming non-English models use the non-commercial Moonshine Community License | active |
| [Muesli](#muesli) | tool-app | 3 GB | ≤16 GB | apple | MIT (bundled models carry their own terms, several CC-BY-4.0) | active |
| [Nemotron 3.5 ASR Streaming 0.6B](#nemotron-35-asr-streaming-06b) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu | OpenMDW-1.1 (NVIDIA; HF tag "other") | active |
| [nerd-dictation](#nerd-dictation) | tool-app | 0.1 GB | ≤16 GB | cpu | GPL-3.0 | maintained |
| [OpenSuperWhisper](#opensuperwhisper) | tool-app | 1 GB | ≤16 GB | apple | MIT | active |
| [OpenWhispr](#openwhispr) | tool-app | 1 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | active |
| [Parakeet TDT 0.6B v3 (as dictation engine)](#parakeet-tdt-06b-v3-as-dictation-engine) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-4.0 | active |
| [Parakeet Unified EN 0.6B](#parakeet-unified-en-06b) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | NVIDIA Open Model License (not a plain OSI licence; read before commercial use) | active |
| [Qwen3-ASR 0.6B and 1.7B](#qwen3-asr-06b-and-17b) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [SenseVoice Small](#sensevoice-small) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia, apple | FunASR MODEL_LICENSE (custom; read before commercial use) | maintained |
| [Speech Note (dsnote)](#speech-note-dsnote) | tool-app | 1 GB | ≤16 GB | cpu | MPL-2.0 | active |
| [Spokenly](#spokenly) | tool-app | 1 GB | ≤16 GB | apple, cpu, phone | proprietary freeware: local tier free with no account; Local+ $39 one-time; Pro $12/month billed yearly | active |
| [Superwhisper](#superwhisper) | tool-app | 1 GB | ≤16 GB | apple, cpu, phone | proprietary, paid app with a free tier (unlimited Whisper) and Pro as monthly, yearly or lifetime; exact prices not legible on the page | active |
| [Talon Voice](#talon-voice) | tool-app | ? | ? | cpu | proprietary closed-source (EULA); a free version exists and a Patreon 'Talon+' tier adds features. The research could not confirm exact terms from the page. | active |
| [TypeWhisper](#typewhisper) | tool-app | 1 GB | ≤16 GB | apple | GPL-3.0 (commercial licensing also offered) | active |
| [Vibe](#vibe) | tool-app | 1 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [Vocalinux](#vocalinux) | tool-app | 1 GB | ≤16 GB | cpu, nvidia, amd | AGPL-3.0 | active |
| [VoiceInk](#voiceink) | tool-app | 1 GB | ≤16 GB | apple | GPL-3.0 source; the compiled app is a paid download with a free trial (source can be built free) | active |
| [Voquill](#voquill) | tool-app | 1 GB | ≤16 GB | cpu, nvidia, apple | AGPL-3.0 | active |
| [Voxtral Mini 4B Realtime](#voxtral-mini-4b-realtime) | neural-model | 4.5 GB | ≤16 GB | nvidia, apple | Apache-2.0 | active |
| [Voxtype](#voxtype) | tool-app | 1 GB | ≤16 GB | cpu, nvidia, amd, npu | MIT | active |
| [Whisper large-v3-turbo (as dictation engine)](#whisper-large-v3-turbo-as-dictation-engine) | neural-model | 1.6 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | maintained |
| [WhisperLive](#whisperlive) | tool-app | 2 GB | ≤16 GB | cpu, nvidia, amd | MIT | maintained |
| [Cohere Transcribe 03-2026](#cohere-transcribe-03-2026) | neural-model | 4.5 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 (gated, automatic approval) | superseded |
| [WhisperWriter](#whisperwriter) | tool-app | 1 GB | ≤16 GB | cpu, nvidia | GPL-3.0 | stale |

## Entries

### Amical

**tool-app** · by community (amicalhq) · n/a (runs Whisper Tiny to Large v3 or Parakeet v3 via whisper.cpp) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2025 · active

- **What it does:** Open-source voice typing for macOS and Windows that transcribes locally with Whisper or Parakeet v3 and can optionally clean up text through Ollama, LM Studio or a hosted provider.
- **Good at:** Local transcription after one model download, optional local-LLM formatting, Intel Mac and Windows-on-ARM builds.
- **Weak at:** No Linux build (needs a native helper); local models need macOS 15 or later; building from source is heavy.
- **What people say:** Appears in GitHub's dictation topic with about 1.7k stars. Listing and model card only.
- **Links:** [Repo](https://github.com/amicalhq/amical)
- **Discussion:** [1](https://github.com/topics/dictation?o=desc&s=stars)
- **Popularity:** 1,671 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48275438)

### Buzz

**tool-app** · by community (chidiwilliams) · n/a (Whisper via whisper.cpp, faster-whisper, Hugging Face Whisper) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2022 · active

- **What it does:** Desktop app that transcribes and translates audio and video files offline with Whisper; CUDA, Apple silicon and Vulkan builds.
- **Good at:** File and meeting-recording transcription with a GUI, Flatpak, Snap and Windows installers.
- **Weak at:** Built for files rather than system-wide hotkey dictation; Intel Mac support ended after 1.4.5; Windows installer is unsigned.
- **What people say:** One user reported that Buzz 1.2.0 would not run on an Intel MacBook Air under macOS 12.7 Monterey, after installing it over an earlier version.
- **Links:** [Repo](https://github.com/chidiwilliams/buzz)
- **Discussion:** [1](https://github.com/chidiwilliams/buzz/issues/826)
- **Popularity:** 23,258 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/chidiwilliams/buzz/issues/1160)

### Canary-Qwen 2.5B

**neural-model** · by NVIDIA · 2.56B params · needs about 5.5 GB of memory (estimate) · runs on nvidia · licence: check card (CC-BY-4.0 reported for sibling NVIDIA ASR models; not re-verified) · released 2025-06 · maintained

- **What it does:** Speech-augmented language model that transcribes English and can also answer questions about the transcript.
- **Good at:** Combines ASR with summarisation in one model.
- **Weak at:** English only; larger than Parakeet.
- **What people say:** One user who had heard it is about twice as fast as Whisper with lower error rates was looking for a local-first build of it.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/canary-qwen-2.5b)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-1.7B](../tiny-tinyml-on-device/tiny-language-models-100-600m.md#qwen3-17b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44945684)
- **Popularity:** 470 Hugging Face likes · 27,932 recent downloads · licence on record: cc-by-4.0

### Cohere Transcribe 2

**neural-model** · by Cohere / Cohere Labs · 2B params · needs about 5.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-12 · active

- **What it does:** Open-weight speech recognition model for 14 languages with word-level timestamps, spoken language detection and both verbatim and clean transcript output. The maker describes it as the successor to Cohere Transcribe 03-2026.
- **Good at:** Multilingual transcription with timestamps and language detection at a size that fits a laptop GPU.
- **Weak at:** Not a dictation app by itself; it needs a front end that records audio and types the text. Speed on CPU-only machines is not established here.
- **What people say:** Commenters report it works fairly well in a noisy room, and one found it very good on a professionally shot Greek video, though they call that a single data point.
- **Links:** [Hugging Face](https://huggingface.co/CohereLabs/cohere-transcribe-2.0)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50815435) · [2](https://news.ycombinator.com/item?id=50803285)

### Cohere Transcribe 2 Nano

**neural-model** · by Cohere / Cohere Labs · 450M params · needs about 1.1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-12 · active

- **What it does:** Small open-weight speech recognition model for 14 languages with the same feature set as the larger Cohere Transcribe 2, meant as a lighter engine for local dictation.
- **Good at:** Low memory use while keeping word timestamps and language detection.
- **Weak at:** Smaller model, so it is expected to trail the 2B sibling on hard audio; no independent measurements are cited here.
- **What people say:** One commenter tested the Nano model against Parakeet TDT on their own dictation clips and found similar speed and mostly identical transcripts. Another says a CoreML build of Nano is noticeably slower on Apple M-series chips than other speech models.
- **Links:** [Hugging Face](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50822131) · [2](https://news.ycombinator.com/item?id=50802569)

### Epicenter Whispering

**tool-app** · by community (Epicenter) · needs about 1 GB of memory (estimate) · runs on cpu, apple, browser · licence: AGPL-3.0-or-later (Epicenter repo) · released 2025 · active

- **What it does:** Press-a-shortcut dictation that runs as a desktop app on macOS, Windows and Linux or as a browser tab; recordings, transcripts and settings are plain files.
- **Good at:** Works on Linux and in a browser; plain-file storage.
- **Weak at:** The research could not confirm which local models it ships from the repo page; check the app's model picker.
- **What people say:** One Hacker News user on Linux described it as working incredibly well for set-and-forget dictation.
- **Links:** [Repo](https://github.com/epicenter-so/epicenter)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47143755)
- **Popularity:** 4,853 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47217138) · [2](https://news.ycombinator.com/item?id=45925563) · [3](https://news.ycombinator.com/item?id=46256343) · [4](https://news.ycombinator.com/item?id=47041312) · [5](https://github.com/EpicenterHQ/epicenter/issues/97) · [6](https://github.com/EpicenterHQ/epicenter/issues/674)

### FluidVoice

**tool-app** · by community (altic-dev) · n/a (Fluid Speech Pro/Mini/Pico, Parakeet, Nemotron, Qwen3 ASR 1.7B, Cohere Transcribe, Whisper, Apple Speech; clean-up models about 600-750 MB) params · needs about 1 GB of memory (estimate) · runs on apple · licence: GPL-3.0 for the Mac app since 2026-02 (earlier releases Apache-2.0); Fluid Speech Pro weights CC-BY-4.0 · released 2025 · active

- **What it does:** Free local dictation app for macOS 15+ with its own Parakeet-derived speech models and two small text clean-up models (Ripple and Splash, research previews); iPhone, Windows and Linux builds are betas.
- **Good at:** Ships purpose-built small clean-up models for filler words and punctuation next to the ASR.
- **Weak at:** Mac is the only stable platform; one Hacker News user found it buggy.
- **What people say:** One commenter said it comes close to Hex and Superwhisper; another found it buggy.
- **Links:** [Repo](https://github.com/altic-dev/FluidVoice)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48703848)
- **Popularity:** 13,424 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50046313) · [2](https://news.ycombinator.com/item?id=50057772)

### FUTO Voice Input

**tool-app** · by FUTO · n/a (Whisper, Parakeet, asr4all) params · needs about 0.5 GB of memory (estimate) · runs on phone · licence: FUTO Source First License 1.0 (source-available, not OSI open source) · released 2024 · active

- **What it does:** Offline Android speech-to-text that plugs into third-party keyboards such as FUTO Keyboard, HeliBoard, FlorisBoard and AnySoftKeyboard.
- **Good at:** Fully offline voice typing on Android with open keyboards.
- **Weak at:** Android only; the small models users complain about: top issues are a request for the newer turbo model, odd sentence structure, a stray 'Thank you' appended to dictation, repeated filler words on low volume, and a request for Parakeet v3 and multi-language defaults.
- **What people say:** Issues show users want better accuracy than the small default models and a lighter engine (Vosk or Kaldi) for old phones.
- **Links:** [Repo](https://github.com/futo-org/voice-input)
- **Discussion:** [1](https://github.com/futo-org/voice-input/issues?q=is%3Aissue+sort%3Acomments-desc)
- **Popularity:** 370 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48655152) · [2](https://news.ycombinator.com/item?id=50009620) · [3](https://github.com/futo-org/voice-input/issues/64) · [4](https://github.com/futo-org/voice-input/issues/5)

### GigaAM v3 / v4

**neural-model** · by AI-Sage (Sber) · v4 0.24B params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2025-11 · active

- **What it does:** Russian and English speech recognition family with a bundled VAD; v4 is a 239M Conformer-style model published 2026-11.
- **Good at:** Best-in-class small open option for Russian; tiny.
- **Weak at:** Russian and English only; custom code.
- **Research note (no link, unverified):** ONNX conversions of GigaAM Multilingual v2 already appear on the Hub for sherpa-style runtimes. Listing and model card only.
- **Links:** [Hugging Face](https://huggingface.co/ai-sage/GigaAM-v4)
- **Popularity:** 129 Hugging Face likes · 9,270 recent downloads · licence on record: mit

### GLM-ASR-Nano-2512

**neural-model** · by Z.ai (Zhipu) · 1.5B params · needs about 5.4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2025-12 · active

- **What it does:** Open speech recognition model that the maker describes as handling Mandarin, English and Cantonese, including quiet or low-volume speech.
- **Good at:** Chinese and Cantonese dialect speech and very quiet audio, according to the model card.
- **Weak at:** Covers only English and Chinese in its card; the card's own benchmark claims are not repeated here.
- **What people say:** Users welcome the MIT-licensed release and ask for a larger model in the series. One thread asked for a Jinja template file, and the maintainers say it was added.
- **Links:** [Hugging Face](https://huggingface.co/zai-org/GLM-ASR-Nano-2512)
- **Discussion:** [1](https://huggingface.co/zai-org/GLM-ASR-Nano-2512/discussions/2) · [2](https://huggingface.co/zai-org/GLM-ASR-Nano-2512/discussions/3)
- **Popularity:** 389 Hugging Face likes · 22,898 recent downloads · licence on record: mit

### Granite 4.0 1B Speech

**neural-model** · by IBM · 2B params · needs about 5.6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** Compact multilingual speech-language model for speech recognition and speech translation in English, French, German, Spanish, Portuguese and Japanese. It is built by aligning the Granite 4.0 1B base model to speech.
- **Good at:** Multilingual transcription and speech translation in one small model, with keyword-biased recognition mentioned in the card.
- **Weak at:** Covers fewer languages than the Cohere models; the card does not give a runtime for dictation apps.
- **What people say:** One thread reports empty transcripts on long recordings, and a reply suggests segmenting with voice activity detection instead of fixed-length chunks. Users note that output from the vLLM setup has no punctuation or capitalization, which the maintainers say is not yet supported.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-4.0-1b-speech)
- **Family** (as declared on Hugging Face): fine-tuned from [ibm-granite/granite-4.0-1b-base](https://huggingface.co/ibm-granite/granite-4.0-1b-base)
- **Discussion:** [1](https://huggingface.co/ibm-granite/granite-4.0-1b-speech/discussions/3) · [2](https://huggingface.co/ibm-granite/granite-4.0-1b-speech/discussions/2)
- **Popularity:** 251 Hugging Face likes · 123,630 recent downloads · licence on record: apache-2.0

### Handy

**tool-app** · by community (cjpais) · n/a (runs Whisper or Parakeet models) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2025 · active

- **What it does:** Free open-source cross-platform push-to-talk dictation app that transcribes offline and pastes into the focused app; picks from Whisper sizes, Parakeet V3 and a Parakeet Unified English GGUF, with Silero VAD to trim silence.
- **Good at:** Easy install, polished UI, runs well on CPU with Parakeet, not tied to Whisper, works on Windows, macOS and Linux.
- **Weak at:** Most-commented issues are Linux/Wayland paste and hotkeys, direct-paste dropping the first character, clipboard-instead-of-text bugs, crashes on CPUs without AVX2/FMA3, AMD GPU Whisper garbage output, and about half a second of microphone start-up delay.
- **What people say:** On Hacker News people call it surprisingly polished for a free app and say it works great locally with Parakeet; some Mac users then moved to Hex or VoiceInk for lower latency, and one found Moonshine in Handy slower and less accurate than Parakeet on an old Intel PC.
- **Links:** [Repo](https://github.com/cjpais/Handy)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47143755) · [2](https://news.ycombinator.com/item?id=47258801) · [3](https://github.com/cjpais/Handy/issues?q=is%3Aissue+sort%3Acomments-desc)
- **Popularity:** 41,234 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/cjpais/Handy/issues/502) · [2](https://github.com/cjpais/Handy/issues/261) · [3](https://github.com/cjpais/Handy/issues/96)

### Hex (anomalyco)

**tool-app** · by community (anomalyco; started as Kit Langton's Swift Hex) · n/a (Parakeet Unified EN default; many engines) params · needs about 1 GB of memory (estimate) · runs on cpu, apple · licence: MIT · released 2025 · active

- **What it does:** Local hold-a-shortcut dictation for macOS (Apple silicon), Windows and Linux; downloads one model on first run (Parakeet Unified English by default) and lets you pick Parakeet v3, Cohere Transcribe, Whisper large-v3-turbo, Qwen3-ASR 0.6B, SenseVoice Small, Nemotron 3.5 ASR, Granite Speech 5.0 or your own GGUF.
- **Good at:** Very fast on Apple silicon with Parakeet; broad model picker including single-language models for Hebrew, Russian, Norwegian, Swedish and Egyptian Arabic.
- **Weak at:** The original Swift app (kitlangton/Hex, MIT, Apple Silicon only) is archived and read-only; some users reported the older app's development had stalled. The research did not confirm the link between the old repo and this one beyond the old README pointing to anomalyco/hex.
- **What people say:** Several Hacker News commenters name Hex their favourite Mac dictation app because of Parakeet V3 speed and accuracy; one user said it was faster than Handy with no stuttering, another said development of the old Swift version had stalled.
- **Links:** [Repo](https://github.com/anomalyco/hex)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48703848) · [2](https://news.ycombinator.com/item?id=47143755)
- **Popularity:** 9,478 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Hex is local voice dictation for Mac, Windows and Linux.” [source](https://github.com/anomalyco/hex)
- **Discussions that name it:** [1](https://github.com/anomalyco/hex/issues/648) · [2](https://github.com/anomalyco/hex/issues/1032)

### hyprwhspr

**tool-app** · by community (goodroot) · n/a (Cohere Transcribe, Parakeet TDT V3, Whisper, Qwen3-ASR) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd · licence: MIT · released 2025 · active

- **What it does:** Native speech-to-text for Linux with systemd that works on Hyprland, Niri, Sway, GNOME, KDE and X11; Parakeet runs on CPU through onnx-asr, with CUDA (NVIDIA) and Vulkan (AMD/Intel) paths, and a REST/WebSocket option for self-hosted servers.
- **Good at:** Tailored to Arch/Omarchy-style Wayland setups; local-first with optional remote backends.
- **Weak at:** Issues show audio-device changes needing a service restart, odd behaviour at record start, trailing spaces on every transcription, terminal paste fragments, and Bluetooth mic detection problems.
- **What people say:** Most-commented issues are audio devices, paste behaviour and start-up timing rather than model quality; users ask for a faster-whisper backend.
- **Links:** [Repo](https://github.com/goodroot/hyprwhspr)
- **Discussion:** [1](https://github.com/goodroot/hyprwhspr/issues?q=is%3Aissue+sort%3Acomments-desc)
- **Popularity:** 1,292 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47670673) · [2](https://news.ycombinator.com/item?id=47666315) · [3](https://github.com/goodroot/hyprwhspr/issues/183) · [4](https://github.com/goodroot/hyprwhspr/issues/153)

### MacWhisper

**tool-app** · by Good Snooze (Jordi Bruin) · n/a (Whisper and Parakeet models locally) params · needs about 1 GB of memory (estimate) · runs on apple · licence: proprietary, free tier plus a one-time Pro licence (about 64 EUR per the product page) · released 2022 · active

- **What it does:** Paid macOS app that transcribes files, meetings and system audio locally and also offers system-wide dictation, with optional cloud AI services.
- **Good at:** File, meeting and system-audio transcription on Mac with local Whisper or Parakeet.
- **Weak at:** Mac only and closed source; the page does not make clear whether dictation is free or Pro-only.
- **What people say:** One Hacker News user dictates with MacWhisper using Whisper Large v3 Turbo and finds it fine but notes latency adds up with online LLM post-processing.
- **Links:** [Home](https://macwhisper.com/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47258801)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50071419) · [2](https://news.ycombinator.com/item?id=50070883) · [3](https://news.ycombinator.com/item?id=50070842) · [4](https://news.ycombinator.com/item?id=49810525) · [5](https://news.ycombinator.com/item?id=49474967)

### Moonshine

**neural-model** · by Moonshine AI (Useful Sensors) · tiny to roughly 245M depending on model params · needs about 0.3 GB of memory (estimate) · runs on cpu, apple, phone, browser · licence: MIT code and models by default; legacy non-streaming non-English models use the non-commercial Moonshine Community License · released 2024 · active

- **What it does:** Streaming-first on-device speech-to-text with its own toolkit and models for English, Spanish, German, Mandarin, Japanese, Korean, Vietnamese, Tagalog, Ukrainian and Arabic; offered as an engine in Voxtype and Handy.
- **Good at:** Low latency and a small footprint on phones, Raspberry Pi and browsers.
- **Weak at:** One Handy user found it slower and less accurate than Parakeet V3 on an old Intel PC.
- **What people say:** Recommended in a local-STT roundup for low-latency streaming with less hallucination risk; practitioners say it is not the default in dictation apps that prefer Parakeet.
- **Links:** [Repo](https://github.com/moonshine-ai/moonshine)
- **Discussion:** [1](https://www.onresonant.com/resources/local-stt-models-2026) · [2](https://news.ycombinator.com/item?id=47143755)
- **Popularity:** 11,660 GitHub stars
- **When to use it, from the project's page** (picked by a model, not rewritten): “Speech to text in English, Spanish, German, Mandarin, Japanese, Korean, Vietnamese, Tagalog, Ukrainian, and Arabic, and text to speech in English, Spanish, Arabic, German, French, Hindi, Italian, Japanese, Korean, Dutch, Portuguese, Russian, Turkish, Ukrainian, Vietnamese, and Mandarin.” [source](https://github.com/moonshine-ai/moonshine)
- **Discussions that name it:** [1](https://github.com/moonshine-ai/moonshine/issues/19) · [2](https://github.com/moonshine-ai/moonshine/issues/141)

### Muesli

**tool-app** · by community (Muesli-HQ) · n/a (bundles Parakeet, Nemotron, Cohere Transcribe, SenseVoice, Qwen3-ASR, Whisper, Gemma 4 E2B/E4B and its own clean-up models) params · needs about 3 GB of memory (estimate) · runs on apple · licence: MIT (bundled models carry their own terms, several CC-BY-4.0) · released 2026 · active

- **What it does:** Mac-only local dictation and meeting transcription app that lets you switch between a dozen speech engines and local clean-up models, with a CLI and plugins for Claude Code and Codex.
- **Good at:** Very wide engine choice on Apple silicon, local clean-up and summaries through Gemma, Ollama or LM Studio.
- **Weak at:** Apple silicon, macOS 14.2 or later; Gemma cannot do transcription and clean-up at the same time and first use is slow; live transcription off by default.
- **What people say:** Listing and model card only.
- **Links:** [Repo](https://github.com/Muesli-HQ/muesli)
- **Discussion:** [1](https://github.com/topics/dictation?o=desc&s=stars)
- **Popularity:** 1,686 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Muesli is a native macOS app for dictation and meeting transcription, built for Apple Silicon.” [source](https://github.com/Muesli-HQ/muesli)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Speak into any text field, capture a meeting without a bot, and turn transcripts into notes or a plan for your next task.” [source](https://github.com/Muesli-HQ/muesli)

### Nemotron 3.5 ASR Streaming 0.6B

**neural-model** · by NVIDIA · 0.64B params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu · licence: OpenMDW-1.1 (NVIDIA; HF tag "other") · released 2026-05 · active

- **What it does:** Cache-aware streaming FastConformer-RNNT speech model covering 35 languages with language identification; a GGUF q8_0 build is also published.
- **Good at:** True streaming with low latency, 35 languages, small enough for a laptop.
- **Weak at:** Native runtime is NeMo; licence is not a plain SPDX id; English-only sibling nemotron-speech-streaming-en-0.6b (2025-12) exists for English dictation.
- **What people say:** One developer used it to power a local closed-caption overlay on Linux.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50532784)
- **Popularity:** 1,285 Hugging Face likes · 392,012 recent downloads · licence on record: other

### nerd-dictation

**tool-app** · by community (ideasman42) · n/a (Vosk models, small English model about 50 MB) params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2019 · maintained

- **What it does:** Single-file Python script for offline Linux dictation built on Vosk, started and stopped with begin and end commands and typing via xdotool, ydotool, dotool or wtype.
- **Good at:** Tiny, hackable, runs on almost anything, works on X11 and Wayland, no GPU.
- **Weak at:** Vosk accuracy is clearly below Whisper/Parakeet class models; Linux only; manual start/stop.
- **What people say:** Praised as a decent offline dictation tool for Linux that is surprisingly accurate with the large Vosk model on a fast machine, and one user says it works well enough to be faster than typing. It is seen as more DIY than a finished product, and one reported issue is that the first output ignored a French keyboard layout because of xdotool.
- **Links:** [Repo](https://github.com/ideasman42/nerd-dictation)
- **Discussion:** [1](https://news.ycombinator.com/item?id=32378504) · [2](https://news.ycombinator.com/item?id=30118224) · [3](https://news.ycombinator.com/item?id=41555360) · [4](https://github.com/ideasman42/nerd-dictation/issues/4)
- **Popularity:** 1,951 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=31423792) · [2](https://news.ycombinator.com/item?id=30618316) · [3](https://news.ycombinator.com/item?id=30241600)

### OpenSuperWhisper

**tool-app** · by community (Starmel) · n/a (whisper.cpp Whisper models or Parakeet via FluidAudio) params · needs about 1 GB of memory (estimate) · runs on apple · licence: MIT · released 2025 · active

- **What it does:** Menu-bar macOS dictation app on whisper.cpp with an optional Parakeet engine through FluidAudio.
- **Good at:** Apple-silicon native, two engines, Homebrew install.
- **Weak at:** Apple silicon only; streaming, custom dictionary and agent mode are still TODOs in the README.
- **What people say:** Listing and model card only.
- **Links:** [Repo](https://github.com/Starmel/OpenSuperWhisper)
- **Discussion:** [1](https://github.com/topics/dictation?o=desc&s=stars)
- **Popularity:** 3,189 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49815368) · [2](https://news.ycombinator.com/item?id=47048155) · [3](https://news.ycombinator.com/item?id=47010502) · [4](https://news.ycombinator.com/item?id=44911648) · [5](https://github.com/Starmel/OpenSuperWhisper/issues/16)

### OpenWhispr

**tool-app** · by community (OpenWhispr) · n/a (Whisper, Parakeet, Cohere Transcribe) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2025 · active

- **What it does:** Open-source dictation app for macOS, Windows and Linux with a global hotkey, translation, an optional voice-assistant hotkey, meeting transcription with diarization, notes with semantic search, and an API with MCP support.
- **Good at:** Local Whisper on Metal, CUDA or Vulkan plus Parakeet; broader than plain dictation (notes, meetings).
- **Weak at:** Issues show local Whisper errors on Linux, failure to type into some forms and terminal coding CLIs, GPU selection in multi-GPU boxes, and Whisper inventing text like 'Thank you for watching' during silence.
- **What people say:** Users mostly ask for GPU selection, keeping the model loaded in VRAM, live streaming transcription and a clipboard-only mode; the silence-hallucination issue is a common Whisper complaint that Parakeet users say they avoid.
- **Links:** [Repo](https://github.com/OpenWhispr/openwhispr)
- **Discussion:** [1](https://github.com/OpenWhispr/openwhispr/issues?q=is%3Aissue+sort%3Acomments-desc)
- **Popularity:** 12,569 GitHub stars · licence on record: MIT
- **When to use it, from the project's page** (picked by a model, not rewritten): “OpenWhispr turns your voice into text, notes, and actions from your desktop.” [source](https://github.com/OpenWhispr/openwhispr)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50458956) · [2](https://news.ycombinator.com/item?id=50046451) · [3](https://github.com/OpenWhispr/openwhispr/issues/104) · [4](https://github.com/OpenWhispr/openwhispr/issues/2568)

### Parakeet TDT 0.6B v3 (as dictation engine)

**neural-model** · by NVIDIA · 0.6B (627M) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-4.0 · released 2025-08 · active

- **What it does:** FastConformer transducer covering 25 European languages with automatic language detection, which Handy, Hex, VoiceInk, Vibe, OpenWhispr, hyprwhspr and Voxtype all offer as their fast default.
- **Good at:** Fast on CPU and Apple Neural Engine (CoreML builds from FluidInference), few invented phrases on silence, commercially friendly licence.
- **Weak at:** No Chinese, Japanese, Korean or Arabic; noisy or accented audio is where Whisper still wins for some users.
- **What people say:** One Hacker News user found it slightly better than Whisper Turbo on clean speech and nearly twice as fast on an M1 but more fragile on noisy or accented audio; another switched back to Whisper Turbo because it felt subtly worse.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3)
- **Family** (as declared on Hugging Face): others here built on it: [Phonon-2](../speech-audio/speech-to-text-offline-transcription.md#phonon-2), [FluidAudio (Parakeet, Kokoro, Silero VAD and diarization as Core ML)](../ecosystems-hubs-catalogs/apple-core-ml-models-and-foundation-models-adapters.md#fluidaudio-parakeet-kokoro-silero-vad-and-diarization-as-core-ml), [MediaPipe Audio Transcriber (Parakeet TDT 0.6B v3 INT8)](../ecosystems-hubs-catalogs/mediapipe-task-bundles.md#mediapipe-audio-transcriber-parakeet-tdt-06b-v3-int8)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47258801) · [2](https://news.ycombinator.com/item?id=48703848)
- **Popularity:** 1,312 Hugging Face likes · 552,485 recent downloads · licence on record: cc-by-4.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50568802) · [2](https://news.ycombinator.com/item?id=50074285) · [3](https://news.ycombinator.com/item?id=50015975)

### Parakeet Unified EN 0.6B

**neural-model** · by NVIDIA · 0.6B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: NVIDIA Open Model License (not a plain OSI licence; read before commercial use) · released 2026-06 · active

- **What it does:** English-only FastConformer RNNT that handles both offline and streaming transcription in one model; Handy recommends a Q8_0 GGUF (about 731 MB) and Hex uses it as the default on English systems.
- **Good at:** One model for batch and live dictation in English; small GGUF.
- **Weak at:** English only; non-OSI licence.
- **What people say:** Users run it as the engine behind the Handy dictation app and call it excellent, with one saying they would never go back to typing. Others praise its streaming output and say its error rate is about as low as a non-transformer model gets.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/parakeet-unified-en-0.6b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50011280) · [2](https://news.ycombinator.com/item?id=49747951) · [3](https://news.ycombinator.com/item?id=48969699) · [4](https://news.ycombinator.com/item?id=48897176)
- **Popularity:** 82 Hugging Face likes · 13,260 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “Parakeet-unified-en-0.6b is an English automatic speech recognition (ASR) model based on transducer architecture (RNN-T) combining both offline and streaming inference (with a minimum latency of 160ms) in one model.” “This model consists of a 🦜 Parakeet (FastConformer) encoder (jointly trained in offline and streaming modes) with an RNN-T decoder.” “The model is based on the FastConformer encoder architecture with 24 encoder layers and an RNNT (Recurrent Neural Network Transducer) decoder.” [source](https://huggingface.co/nvidia/parakeet-unified-en-0.6b)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It is designed for offline and streaming speech-to-text applications where latency can be as low as 160ms, such as voice assistants, live captioning, and conversational AI systems.” “This model is for transcription of English audio in offline and streaming modes.” [source](https://huggingface.co/nvidia/parakeet-unified-en-0.6b)

### Qwen3-ASR 0.6B and 1.7B

**neural-model** · by Alibaba (Qwen) · 0.6B and 1.7B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** Speech recognition and language identification for 30 languages and 22 Chinese dialects, with streaming and offline modes in one model and a separate 0.6B forced aligner; now an option in Hex, hyprwhspr, Speech Note, TypeWhisper and FluidVoice.
- **Good at:** Chinese dialects and English accents, Apache licence, streaming and offline in one model.
- **Weak at:** Larger and newer than the Parakeet defaults; less field reporting from dictation users.
- **Research note (no link, unverified):** Appears in the model picker of most new dictation apps.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-ASR-0.6B)
- **Family** (as declared on Hugging Face): others here built on it: [Rumble-2-Flash](../speech-audio/speech-to-text-offline-transcription.md#rumble-2-flash)
- **Popularity:** 395 Hugging Face likes · 242,841 recent downloads · licence on record: apache-2.0

### SenseVoice Small

**neural-model** · by FunAudioLLM (Alibaba) · about 0.23B params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: FunASR MODEL_LICENSE (custom; read before commercial use) · released 2024-07 · maintained

- **What it does:** Non-autoregressive speech recognition for Chinese, English, Japanese, Korean and Cantonese that also tags emotion and audio events; positioned as a fast Whisper alternative.
- **Good at:** Very fast on CPU, good for CJK, adds emotion and event tags.
- **Weak at:** Few languages; custom licence.
- **What people say:** A user found it clearly weaker than Whisper large v3 but still usable, and liked its extra emotion and audio-event tags. Another felt the project's claims about its strengths were overstated.
- **Links:** [Hugging Face](https://huggingface.co/FunAudioLLM/SenseVoiceSmall)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41828467) · [2](https://news.ycombinator.com/item?id=41826943)
- **Popularity:** 519 Hugging Face likes · 25,266 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “The SenseVoice-Small model deploys a non-autoregressive end-to-end architecture, resulting in extremely low inference latency.” [source](https://huggingface.co/FunAudioLLM/SenseVoiceSmall)

### Speech Note (dsnote)

**tool-app** · by community (mkiol) · n/a (Coqui STT, Vosk, whisper.cpp, Parakeet, Faster Whisper, april-asr, Qwen3-ASR) params · needs about 1 GB of memory (estimate) · runs on cpu · licence: MPL-2.0 · released 2021 · active

- **What it does:** Linux desktop and Sailfish OS app for offline speech-to-text, text-to-speech and machine translation with a global shortcut that inserts text into the active window.
- **Good at:** Many STT, TTS and translation engines in one Flatpak; custom models; SRT export.
- **Weak at:** Linux and Sailfish only; some models are x86-64 only; heavier UI than a pure dictation tool.
- **What people say:** A pull request added a Wayland clipboard fallback chain (wl-clipboard, then Klipper, then QClipboard) so that simulated Ctrl+V pasting works.
- **Links:** [Repo](https://github.com/mkiol/dsnote)
- **Discussion:** [1](https://github.com/mkiol/dsnote/pull/341)
- **Popularity:** 1,726 GitHub stars · licence on record: MPL-2.0
- **Discussions that name it:** [1](https://github.com/mkiol/dsnote/pull/336) · [2](https://github.com/mkiol/dsnote/issues/338) · [3](https://github.com/mkiol/dsnote/issues/153)

### Spokenly

**tool-app** · by Spokenly · n/a (Whisper, Parakeet Ultra, Cohere Transcribe Q4) params · needs about 1 GB of memory (estimate) · runs on apple, cpu, phone · licence: proprietary freeware: local tier free with no account; Local+ $39 one-time; Pro $12/month billed yearly · released 2025 · active

- **What it does:** Dictation app for Mac, iPhone, Windows, Linux, Android and Chrome with free unlimited offline Whisper or Parakeet dictation; paid tiers add sync, mobile dictation and managed cloud models.
- **Good at:** Free offline tier across the widest platform list in this category.
- **Weak at:** Closed source; the biggest Whisper models are Mac/iPhone only; one Hacker News user using it with Parakeet wanted a streaming model instead of chunked transcription.
- **What people say:** A Parakeet user on Hacker News runs it through Spokenly and asked for streaming transcription.
- **Links:** [Home](https://spokenly.app/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47143755)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49747122) · [2](https://news.ycombinator.com/item?id=49477717) · [3](https://news.ycombinator.com/item?id=49234652) · [4](https://news.ycombinator.com/item?id=50623109)

### Superwhisper

**tool-app** · by Superwhisper · n/a (Whisper models locally) params · needs about 1 GB of memory (estimate) · runs on apple, cpu, phone · licence: proprietary, paid app with a free tier (unlimited Whisper) and Pro as monthly, yearly or lifetime; exact prices not legible on the page · released 2023 · active

- **What it does:** Closed-source dictation app for Mac, Windows, iOS and Android with offline Whisper models and mode-based rewriting using cloud or local language models.
- **Good at:** Mature, mode-based rewriting, the commercial reference people compare open tools against.
- **Weak at:** Closed source and paid for Pro; Intel Macs work best with cloud models; offline models run well only on Apple silicon.
- **What people say:** Appears in Hacker News alternatives lists as the paid benchmark; users compare Hex and FluidVoice against it.
- **Links:** [Home](https://superwhisper.com/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48703848)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49815368) · [2](https://news.ycombinator.com/item?id=50049156) · [3](https://news.ycombinator.com/item?id=50705197) · [4](https://news.ycombinator.com/item?id=50501781)

### Talon Voice

**tool-app** · by Talon (Ryan Hileman) · memory need unknown · runs on cpu · licence: proprietary closed-source (EULA); a free version exists and a Patreon 'Talon+' tier adds features. The research could not confirm exact terms from the page. · released unknown · active

- **What it does:** Hands-free computing tool for writing, coding, browsing and gaming by voice, plus mouse control by eye tracking and noises; behaviour is scripted with .talon files on macOS, Windows and Linux (X11).
- **Good at:** Command-driven voice coding and accessibility rather than free-form dictation.
- **Weak at:** Closed source; Linux is X11 only; the page does not name its speech engine.
- **What people say:** Commenters recommend Talon Voice to people with RSI or typing injuries, and one pairs it with the Cursorless extension. One who tried it with an eye tracker found it worked decently well, though gaze was not very stable. Users share starter command packs and often choose short one-syllable words as voice triggers.
- **Links:** [Home](https://talonvoice.com/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49986831) · [2](https://news.ycombinator.com/item?id=49057091) · [3](https://news.ycombinator.com/item?id=49004770) · [4](https://news.ycombinator.com/item?id=47372417)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50343280) · [2](https://news.ycombinator.com/item?id=48966765)

### TypeWhisper

**tool-app** · by community (TypeWhisper) · n/a (WhisperKit, Parakeet, Apple SpeechAnalyzer, Granite Speech, Qwen3 ASR, Voxtral, Cohere Transcribe, GigaAM) params · needs about 1 GB of memory (estimate) · runs on apple · licence: GPL-3.0 (commercial licensing also offered) · released 2025 · active

- **What it does:** macOS app combining on-device dictation with a plugin system for LLM providers, transcription engines, post-processors and action plugins; optional local MLX LLM plugin for prompt processing.
- **Good at:** Many engines in one app including Russian-specific GigaAM and Apple's own SpeechAnalyzer; extensible with plugins; Homebrew, DMG and Mac App Store builds.
- **Weak at:** macOS first (14+; some features need 15 or 26); the research only confirmed the macOS app, not the other platforms its marketing mentions.
- **What people say:** One Hacker News user who went Hex then Handy then TypeWhisper said it works well with more features without feeling bloated.
- **Links:** [Repo](https://github.com/TypeWhisper/typewhisper-mac) · [Home](https://www.typewhisper.com/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48703848)
- **Popularity:** 1,955 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50010763) · [2](https://news.ycombinator.com/item?id=49474967)

### Vibe

**tool-app** · by community (thewh1teagle) · n/a (Whisper, Nemotron 3.5, Parakeet TDT v3) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2024 · active

- **What it does:** Open-source desktop app that transcribes audio and video on-device for macOS, Windows and Linux.
- **Good at:** Clean file-transcription app with Parakeet support.
- **Weak at:** Transcription of files more than live typing into other apps.
- **What people say:** A Windows user reported the desktop app crashing right after pressing Transcribe, with no crash log written. Most other mentions of the name refer to unrelated projects such as vibe.d.
- **Links:** [Repo](https://github.com/thewh1teagle/vibe)
- **Discussion:** [1](https://github.com/thewh1teagle/vibe/issues/79)
- **Popularity:** 8,315 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/thewh1teagle/vibe/issues/445) · [2](https://github.com/thewh1teagle/vibe/issues/87) · [3](https://github.com/thewh1teagle/vibe/issues/175)

### Vocalinux

**tool-app** · by community (VocaHQ) · n/a (whisper.cpp, Whisper, Faster Whisper, Vosk or Parakeet) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd · licence: AGPL-3.0 · released 2025 · active

- **What it does:** 100% offline voice dictation for Linux on X11 and Wayland with a choice of whisper.cpp, Faster Whisper, Vosk or Parakeet engines and packages for AppImage, deb, rpm, Flatpak, Snap, Nix and AUR.
- **Good at:** Wide distro packaging, several engines including a light Vosk path, optional Vulkan GPU.
- **Weak at:** Needs Python 3.11 and PyGObject so older distros are out; AppImage still needs xdotool, wtype or ydotool; deb and rpm builds are CPU-only; not on Flathub.
- **What people say:** About 1.1k stars on GitHub's dictation topic; the README itself lists the Wayland text-injection and KDE letter-case workarounds. Listing and model card only.
- **Links:** [Repo](https://github.com/VocaHQ/vocalinux)
- **Discussion:** [1](https://github.com/topics/dictation?o=desc&s=stars)
- **Popularity:** 1,062 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://github.com/VocaHQ/vocalinux/issues/34)

### VoiceInk

**tool-app** · by community (Beingpax) · n/a (Whisper, Parakeet, SenseVoice Small, GGUF) params · needs about 1 GB of memory (estimate) · runs on apple · licence: GPL-3.0 source; the compiled app is a paid download with a free trial (source can be built free) · released 2025 · active

- **What it does:** Native macOS (15+) dictation app with per-app Power Modes, personal dictionary and word replacements, screen-context awareness, and AI rewrite modes; runs Whisper via whisper.cpp, Parakeet via FluidAudio, SenseVoice and local GGUF models.
- **Good at:** Near-instant feel on Apple silicon (Neural Engine path), per-app settings, push-to-talk, built-in assistant mode.
- **Weak at:** Mac only; the maintainer is not accepting pull requests; issues include global shortcut failing on macOS 26, stalls at the transcribing stage, and a process pinning one CPU core.
- **What people say:** Praised on Hacker News as even better than Handy with an almost imperceptible delay thanks to the Neural Engine; the issue tracker shows steady requests for new models (Parakeet v3, Apple's newer transcription API) and multi-language switching.
- **Links:** [Repo](https://github.com/Beingpax/VoiceInk) · [Home](https://tryvoiceink.com)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47143755) · [2](https://github.com/Beingpax/VoiceInk/issues?q=is%3Aissue+sort%3Acomments-desc)
- **Popularity:** 7,268 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “VoiceInk is a native macOS application that transcribes what you say to text almost instantly.” [source](https://github.com/Beingpax/VoiceInk)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50044360) · [2](https://news.ycombinator.com/item?id=50045019) · [3](https://news.ycombinator.com/item?id=50049269) · [4](https://news.ycombinator.com/item?id=50059855)

### Voquill

**tool-app** · by community (voquill) · n/a (local Whisper or a cloud provider with your own key) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: AGPL-3.0 · released 2025 · active

- **What it does:** Open-source voice dictation for macOS, Windows and Linux with an overlay and global hotkeys that can run Whisper locally with optional GPU acceleration or call a cloud API.
- **Good at:** Cross-platform, runs offline with local Whisper, has mobile apps in the repo.
- **Weak at:** README is light on requirements and does not say which clean-up models work offline.
- **What people say:** Listing and model card only.
- **Links:** [Repo](https://github.com/voquill/voquill)
- **Discussion:** [1](https://github.com/topics/dictation?o=desc&s=stars)
- **Popularity:** 1,038 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Voquill is an open-source, cross-platform AI voice typing app that lets you dictate into any desktop application, clean the transcript with AI, and keep your personal glossary in sync.” [source](https://github.com/voquill/voquill)
- **When to use it, from the project's page** (picked by a model, not rewritten): “AI text cleanup: remove filler words and false starts automatically.” [source](https://github.com/voquill/voquill)
- **Discussions that name it:** [1](https://github.com/voquill/voquill/issues/6) · [2](https://github.com/voquill/voquill/issues/274) · [3](https://github.com/voquill/voquill/issues/59) · [4](https://github.com/voquill/voquill/pull/399)

### Voxtral Mini 4B Realtime

**neural-model** · by Mistral AI · 4.4B params · needs about 4.5 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** Open-weight streaming speech recognition model from Mistral for 13 languages, served through vLLM; about 4.4B parameters so a 4-bit build is needed for small GPUs.
- **Good at:** Realtime transcription in 13 languages under a permissive licence.
- **Weak at:** Much larger than Parakeet or Moonshine; card does not state hardware needs; the research did not read quantized-build reports.
- **What people say:** Users report it running offline on modest hardware: one built a commercial Windows app on it that runs faster than realtime on a Ryzen laptop iGPU, and a Rust port runs a 4-bit build in a browser tab. It is served through vLLM, and one user found it has no real-time diarization.
- **Links:** [Hugging Face](https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-2602)
- **Family** (as declared on Hugging Face): fine-tuned from [mistralai/Ministral-3-3B-Base-2512](https://huggingface.co/mistralai/Ministral-3-3B-Base-2512)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50170351) · [2](https://news.ycombinator.com/item?id=46959788) · [3](https://news.ycombinator.com/item?id=46891463) · [4](https://news.ycombinator.com/item?id=46887359)
- **Popularity:** 1,042 Hugging Face likes · 1,412,409 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50178093)

### Voxtype

**tool-app** · by community (peteonrails) · n/a (nine engines: Whisper, Parakeet, Moonshine, SenseVoice, Paraformer, Dolphin, Omnilingual, Cohere Transcribe, OpenVINO Whisper) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, npu · licence: MIT · released 2025 · active

- **What it does:** Push-to-talk voice-to-text for Wayland compositors (Hyprland, Niri, Sway, River, GNOME, KDE) with an X11 evdev fallback, spoken punctuation, word replacements, optional LLM post-processing, MPRIS media auto-pause and a meeting mode.
- **Good at:** Widest engine choice of any Linux dictation tool; Vulkan, CUDA, ROCm and Intel NPU paths; a configure TUI.
- **Weak at:** Prebuilt binaries crashing with illegal-instruction errors on older CPUs, OSD overlay problems under some Wayland outputs, and iGPU picked instead of the NVIDIA GPU.
- **What people say:** The top issue is installing on Hyprland/Omarchy; users request parakeet.cpp, more Parakeet languages and an LLM post-processing hook.
- **Links:** [Repo](https://github.com/peteonrails/voxtype)
- **Discussion:** [1](https://github.com/peteonrails/voxtype/issues?q=is%3Aissue+sort%3Acomments-desc)
- **Popularity:** 1,853 GitHub stars · licence on record: MIT
- **When to use it, from the project's page** (picked by a model, not rewritten): “Voice-to-text for Linux. 9-11× realtime on your CPU.” [source](https://github.com/peteonrails/voxtype)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49732074) · [2](https://news.ycombinator.com/item?id=48142182) · [3](https://news.ycombinator.com/item?id=50033917) · [4](https://github.com/peteonrails/voxtype/issues/10)

### Whisper large-v3-turbo (as dictation engine)

**neural-model** · by OpenAI · 0.8B (809M) params · needs about 1.6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2024-10 · maintained

- **What it does:** Pruned large-v3 with a 4-layer decoder; the usual high-accuracy multilingual choice in every Whisper-based dictation app; quantized GGML builds are roughly 1.6 GB.
- **Good at:** Roughly 100 languages and robustness to noise and accents.
- **Weak at:** Invents text such as 'Thank you for watching' on silence; slower than Parakeet on CPU; the unquantized model wants about 6 GB of VRAM.
- **What people say:** One long-time dictation user prefers it over Parakeet v3 because trust in the transcript matters more than speed; OpenWhispr and FUTO users keep reporting silence hallucinations.
- **Links:** [Hugging Face](https://huggingface.co/openai/whisper-large-v3-turbo) · [Repo](https://github.com/openai/whisper)
- **Family** (as declared on Hugging Face): fine-tuned from [Whisper large-v3](../speech-audio/speech-to-text-offline-transcription.md#whisper-large-v3); others here built on it: [Swiss German Whisper-large-v3-turbo fine-tune](../speech-audio/low-resource-and-dialect-speech-recognition.md#swiss-german-whisper-large-v3-turbo-fine-tune), [Whisper and Parakeet on the Ryzen AI NPU (amd/whisper-*-onnx-npu, NPU-Whisper-Base-Small)](../ecosystems-hubs-catalogs/amd-ryzen-ai-vitis-ai.md#whisper-and-parakeet-on-the-ryzen-ai-npu-amdwhisper--onnx-npu-npu-whisper-base-small), [Lite-Whisper](../speech-audio/speech-to-text-offline-transcription.md#lite-whisper), [LAION Whisper Large v3 Turbo Audio Captioner (BUD-E)](../speech-audio/audio-captioning.md#laion-whisper-large-v3-turbo-audio-captioner-bud-e)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47258801) · [2](https://github.com/OpenWhispr/openwhispr/issues?q=is%3Aissue+sort%3Acomments-desc)
- **Popularity:** 114,048 GitHub stars · 3,496 Hugging Face likes · 4,291,802 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50100604) · [2](https://news.ycombinator.com/item?id=50015742) · [3](https://news.ycombinator.com/item?id=48898274) · [4](https://news.ycombinator.com/item?id=48536021)

### WhisperLive

**tool-app** · by org (Collabora) · n/a (faster-whisper, TensorRT or OpenVINO backends) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd · licence: MIT · released 2023 · maintained

- **What it does:** Near-real-time Whisper server that streams microphone or file audio over a WebSocket and returns partial and committed transcripts; backends for CPU/GPU, TensorRT and Intel OpenVINO.
- **Good at:** Self-hosted streaming transcription server for your own clients, optional diarization.
- **Weak at:** Each client can load its own model unless one is fixed, raising memory use; TensorRT C++ session can crash; default 4 clients.
- **What people say:** About 4.4k stars on GitHub's dictation topic. Listing and model card only.
- **Links:** [Repo](https://github.com/collabora/WhisperLive)
- **Discussion:** [1](https://github.com/topics/dictation?o=desc&s=stars)
- **Popularity:** 4,370 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44895311) · [2](https://news.ycombinator.com/item?id=41147496) · [3](https://github.com/collabora/WhisperLive/pull/480)

### Cohere Transcribe 03-2026

**neural-model** · by Cohere Labs · 2.07B params · needs about 4.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 (gated, automatic approval) · released 2026-03 · superseded

- **What it does:** Open speech recognition model for 14 languages that needs custom Transformers code and is offered as an engine in Hex, FluidVoice and Muesli.
- **Good at:** Strong multilingual accuracy by community account and an open licence.
- **Weak at:** Gated repo; 2B so slower than Parakeet on CPU.
- **What people say:** Testers call it competitive on a private accented-speech dataset, and a community ONNX conversion lets it run on CPU instead of GPU.
- **Links:** [Hugging Face](https://huggingface.co/CohereLabs/cohere-transcribe-03-2026)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47593226) · [2](https://news.ycombinator.com/item?id=47591143)
- **Popularity:** 1,261 Hugging Face likes · 78,347 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48897176) · [2](https://news.ycombinator.com/item?id=47789836)

### WhisperWriter

**tool-app** · by community (savbell) · n/a (faster-whisper) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: GPL-3.0 · released 2023 · stale

- **What it does:** Small Python/PyQt5 app that records from the mic and types the faster-whisper transcript into the active window with continuous, VAD, toggle or hold-to-record modes.
- **Good at:** Simple, hackable, local; can point at a local OpenAI-compatible endpoint.
- **Weak at:** The last notable update seen was a May 2024 rewrite and the author asked for patience on bugs; 62 open issues and 23 open PRs and no clear current activity.
- **Research note (no link, unverified):** An early reference project for local Whisper dictation; newer apps (Handy, Hex, Voxtype) have mostly replaced it.
- **Links:** [Repo](https://github.com/savbell/whisper-writer)
- **Popularity:** 1,106 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/savbell/whisper-writer/pull/102) · [2](https://github.com/savbell/whisper-writer/issues/109) · [3](https://github.com/savbell/whisper-writer/issues/41)

## Where to watch

- github.com/cjpais/Handy
- github.com/anomalyco/hex
- github.com/Beingpax/VoiceInk
- github.com/FluidInference/FluidAudio (Apple Neural Engine models used by most Mac dictation apps)
- github.com/goodroot/hyprwhspr and github.com/peteonrails/voxtype (Linux/Wayland)
- huggingface.co/nvidia (Parakeet family)
- r/LocalLLaMA and r/macapps dictation threads
- Hacker News Show HN dictation posts
