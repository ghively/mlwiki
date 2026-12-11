# Subtitle generation

*Family: [Long-tail domains](README.md) · 18 entries · maturity: mature · researched 2026-12-10*

Transcribes the speech in a video into timed subtitle files (SRT/VTT) with local speech-recognition models, plus the tools that plug that into a media server.

**Uses:** Auto-generate subtitles for Jellyfin, Plex or Emby titles that have none; Fill Bazarr gaps with a local Whisper provider; Create word-aligned captions for clips

## State of play

Whisper remains the working engine, now mostly through whisper.cpp, faster-whisper or WhisperX. In November 2026 Subgen switched all its Docker images to whisper.cpp because stable-ts was archived in May 2026, and added a hallucination filter. Whisper still invents text over silence, music and noise, so VAD and loop-collapsing filters are standard. New non-Whisper ASR (Qwen3-ASR, Parakeet) and Qwen3-ForcedAligner give word timing, and media-server plugins are multiplying (Jellyfin WhisperSubs, subarr, crowbarr). Most tooling gives one subtitle language per job and translates only to English with Whisper itself, so translation is a separate step.

## What's still missing

Whisper hallucination on silence and music is still handled with filters rather than a model fix; no strong open model handles speaker-aware, subtitle-style line breaking and reading-speed limits out of the box.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Bazarr (Whisper provider)](#bazarr-whisper-provider) | tool-app | 0.3 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [crowbarr](#crowbarr) | tool-app | 1.5 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [distil-large-v3.5](#distil-large-v35) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [faster-whisper](#faster-whisper) | library | 1 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [Moonshine (base/tiny)](#moonshine-basetiny) | neural-model | 0.2 GB | ≤16 GB | cpu, phone, browser, mcu, npu | MIT | active |
| [Nemotron 3.5 ASR Streaming 0.6B](#nemotron-35-asr-streaming-06b) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu | OpenMDW-1.1 | active |
| [Parakeet-TDT 0.6B v3](#parakeet-tdt-06b-v3) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | CC-BY-4.0 | active |
| [Qwen3-ASR (1.7B and 0.6B)](#qwen3-asr-17b-and-06b) | neural-model | 5 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [Qwen3-ForcedAligner-0.6B](#qwen3-forcedaligner-06b) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [subarr](#subarr) | tool-app | 0.3 GB | ≤16 GB | cpu | MIT | active |
| [Subgen](#subgen) | tool-app | 1.5 GB | ≤16 GB | cpu, nvidia, amd, phone | MIT | active |
| [Subtitle Edit](#subtitle-edit) | tool-app | 0.5 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [Whisper large-v3-turbo](#whisper-large-v3-turbo) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | active |
| [whisper-asr-webservice](#whisper-asr-webservice) | tool-app | 1.5 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [whisper.cpp](#whispercpp) | library | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser | MIT | active |
| [WhisperSubs (Jellyfin plugin)](#whispersubs-jellyfin-plugin) | tool-app | 2 GB | ≤16 GB | cpu, nvidia, amd | GPL-3.0-or-later | active |
| [WhisperX](#whisperx) | library | 5 GB | ≤16 GB | nvidia, cpu | BSD-2-Clause | active |
| [stable-ts](#stable-ts) | library | 1 GB | ≤16 GB | cpu, nvidia | MIT | superseded |

## Entries

### Bazarr (Whisper provider)

**tool-app** · by morpheus65535 · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2017-04 · active

- **What it does:** Sonarr/Radarr companion that downloads subtitles and can call a local Whisper service (Subgen or whisper-asr-webservice) when nothing is found.
- **Good at:** Central place for subtitle rules, scoring and fallbacks
- **Weak at:** Whisper calls are slow and the scheduler can queue repeated jobs; a language-code quirk mislabelled Swiss German
- **What people say:** Issues cover duplicated Whisper attempts, connection problems and subtitle delay when audio is offset from video.
- **Links:** [Repo](https://github.com/morpheus65535/bazarr)
- **Discussion:** [1](https://github.com/morpheus65535/bazarr/issues/3091) · [2](https://github.com/morpheus65535/bazarr/issues/3154)
- **Popularity:** 4,468 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50443332) · [2](https://news.ycombinator.com/item?id=50172149) · [3](https://github.com/morpheus65535/bazarr/pull/2937)

### crowbarr

**tool-app** · by amanofvaly · Whisper (size is a setting) params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2026 · active

- **What it does:** Checks whether existing subtitles match the audio, retimes drifting ones while keeping human text, and transcribes when none exist; writes sidecar files and refreshes Plex.
- **Good at:** Audit-first approach that keeps human-written text
- **Weak at:** English only for now; text subtitles only, no PGS/DVD OCR; one job at a time
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/amanofvaly/crowbarr)
- **Popularity:** 66 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Crowbarr monitors Sonarr and Radarr, or your custom media libraries to keep subtitles in sync with spoken dialogue.” “It waits for Bazarr to find human-authored subtitles, verifies their timing against the audio with Whisper, and retimes them when sync drifts.” [source](https://github.com/amanofvaly/crowbarr)

### distil-large-v3.5

**neural-model** · by Distil-Whisper · 0.76B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2024-12 · maintained

- **What it does:** Distilled large-v3 for English that is quicker than the full model at similar quality.
- **Good at:** Faster English subtitle runs
- **Weak at:** English focus; modest adoption
- **What people say:** One user found it the most accurate option for their English audio, ahead of Parakeet 0.6B v3, which had higher error rates for them.
- **Links:** [Hugging Face](https://huggingface.co/distil-whisper/distil-large-v3.5)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46739411)
- **Popularity:** 98 Hugging Face likes · 5,731 recent downloads · licence on record: mit

### faster-whisper

**library** · by SYSTRAN · tiny to large-v3 (CTranslate2) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023-02 · active

- **What it does:** Whisper reimplemented on CTranslate2 with int8 and fp16, a built-in Silero VAD filter and word timestamps.
- **Good at:** Fast on CPU and NVIDIA, easy Python API, the base of WhisperX and many tools
- **Weak at:** Whisper's silence hallucinations ('Untertitel im Auftrag des ZDF' and similar) still occur without the VAD filter
- **What people say:** Maintainers advise the VAD filter and threshold tuning against hallucinations; a user summed it up as a known glitch of Whisper itself.
- **Links:** [Repo](https://github.com/SYSTRAN/faster-whisper)
- **Discussion:** [1](https://github.com/SYSTRAN/faster-whisper/issues/949)
- **Popularity:** 27,195 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49358916) · [2](https://github.com/SYSTRAN/faster-whisper/issues/71) · [3](https://github.com/SYSTRAN/faster-whisper/issues/516)

### Moonshine (base/tiny)

**neural-model** · by Moonshine AI (formerly Useful Sensors) · 61.5M (base) params · needs about 0.2 GB of memory (estimate) · runs on cpu, phone, browser, mcu, npu · licence: MIT · released 2024-10 · active

- **What it does:** Tiny English speech recogniser whose compute scales with audio length rather than a fixed 30 s window, so short clips are cheap.
- **Good at:** Fast English transcription on very small hardware, live captions.
- **Weak at:** English-focused for the original release; no word-level subtitle tooling like WhisperX built in.
- **Research note (no link, unverified):** Model card shows heavy adoption (hundreds of thousands of downloads) and many live-captioning demo Spaces; used where Whisper is too heavy.
- **Links:** [Hugging Face](https://huggingface.co/moonshine-ai/moonshine-base) · [Paper](https://arxiv.org/abs/2410.15608)
- **Popularity:** 49 Hugging Face likes · 6,581 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “The Moonshine models are trained for the speech recognition task, capable of transcribing English speech audio into English text.” [source](https://huggingface.co/moonshine-ai/moonshine-base)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “In particular, we caution against using Moonshine models to transcribe recordings of individuals taken without their consent or purporting to use these models for any kind of subjective classification.” “We recommend against use in high-risk domains like decision-making contexts, where flaws in accuracy can lead to pronounced flaws in outcomes.” [source](https://huggingface.co/moonshine-ai/moonshine-base)

### Nemotron 3.5 ASR Streaming 0.6B

**neural-model** · by NVIDIA · 0.6B params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu · licence: OpenMDW-1.1 · released 2026-05 · active

- **What it does:** Cache-aware streaming speech recognition model that transcribes audio in many languages with automatic language identification, so it can produce a subtitle track from a video or live feed.
- **Good at:** Streaming transcription with low latency across a wide set of languages, using a small footprint.
- **Weak at:** The model card reports word error rates per language and frame size; accuracy varies by language and by audio quality, so check against your own material.
- **What people say:** One commenter used the streaming model locally as the speech engine for a closed-caption overlay on Linux, built with AI help.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50532784)
- **Popularity:** 1,285 Hugging Face likes · 392,012 recent downloads · licence on record: other

### Parakeet-TDT 0.6B v3

**neural-model** · by NVIDIA · 0.63B params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: CC-BY-4.0 · released 2025-08 · active

- **What it does:** Fast multilingual (European languages) transducer ASR with punctuation and timestamps from the NeMo toolkit.
- **Good at:** Very fast on GPU; permissive licence
- **Weak at:** European languages only; NeMo dependency is heavy; less integrated into subtitle tools
- **What people say:** Practitioners praise it as fast and accurate, and one says they would choose it over Whisper in almost all situations. It runs on-device on Macs and older iPhones, and one user reports it is near-instant on a recent Mac and uses it in Handy for English and Spanish.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3)
- **Family** (as declared on Hugging Face): others here built on it: [Phonon-2](../speech-audio/speech-to-text-offline-transcription.md#phonon-2), [FluidAudio (Parakeet, Kokoro, Silero VAD and diarization as Core ML)](../ecosystems-hubs-catalogs/apple-core-ml-models-and-foundation-models-adapters.md#fluidaudio-parakeet-kokoro-silero-vad-and-diarization-as-core-ml), [MediaPipe Audio Transcriber (Parakeet TDT 0.6B v3 INT8)](../ecosystems-hubs-catalogs/mediapipe-task-bundles.md#mediapipe-audio-transcriber-parakeet-tdt-06b-v3-int8)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48895258) · [2](https://news.ycombinator.com/item?id=48587153) · [3](https://news.ycombinator.com/item?id=48586718)
- **Popularity:** 1,312 Hugging Face likes · 552,485 recent downloads · licence on record: cc-by-4.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50568802) · [2](https://news.ycombinator.com/item?id=50074285)

### Qwen3-ASR (1.7B and 0.6B)

**neural-model** · by Qwen · 1.7B (2.3B on disk) and 0.6B params · needs about 5 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** Recognises 30 languages and 22 Chinese dialects, including singing voice and songs with background music, with streaming and offline modes. The 0.6B version trades accuracy for throughput.
- **Good at:** Wide language and dialect coverage; handles music-backed speech
- **Weak at:** Newer and less battle-tested than Whisper in media-server tooling; WhisperSubs offers it only as an experimental switch
- **What people say:** Subgen contributors floated Qwen-style ASR as a Whisper alternative; WhisperSubs ships it behind an experimental flag.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-ASR-1.7B)
- **Family** (as declared on Hugging Face): others here built on it: [Confucius4-R2T2](../speech-audio/streaming-speech-to-text.md#confucius4-r2t2)
- **Discussion:** [1](https://github.com/McCloudS/subgen/issues/352)
- **Popularity:** 1,251 Hugging Face likes · 1,931,213 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50013705) · [2](https://news.ycombinator.com/item?id=50373463) · [3](https://news.ycombinator.com/item?id=49705783)

### Qwen3-ForcedAligner-0.6B

**neural-model** · by Qwen · 0.92B on disk params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** Predicts word or phrase timestamps for given text on up to five minutes of speech in 11 languages.
- **Good at:** Retiming existing subtitle text to audio
- **Weak at:** Limited to 11 languages and five-minute clips
- **Research note (no link, unverified):** Model card claims it beats end-to-end aligners.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B)
- **Popularity:** 174 Hugging Face likes · 403,603 recent downloads · licence on record: apache-2.0

### subarr

**tool-app** · by coaxk · drives Subgen params · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: MIT · released 2026 · active

- **What it does:** Coordination layer for the arr subtitle stack: coverage per language, language-of-audio voting from three Whisper chunks, a review queue, and a tuning lab that sweeps Whisper settings.
- **Good at:** Stops wasted Whisper runs on files that cannot produce the wanted language
- **Weak at:** Anonymous telemetry on by default; one admin account; Emby not supported; works best with its patched Subgen image
- **What people say:** One user reported that after updating, subarr flagged 162 files for audio review, many with undetermined audio language, and said they had left the Whisper settings at their defaults.
- **Links:** [Repo](https://github.com/coaxk/subarr)
- **Discussion:** [1](https://github.com/coaxk/subarr/issues/500)
- **Popularity:** 150 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/coaxk/subarr/issues/638)

### Subgen

**tool-app** · by McCloudS · runs any Whisper model params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, amd, phone · licence: MIT · released 2023-01 · active

- **What it does:** Self-hosted subtitle generator that takes webhooks from Plex, Jellyfin, Emby, Tautulli and Bazarr, writes SRT (or LRC), and since Nov 2026 runs whisper.cpp in every image (CUDA, Vulkan for AMD/Intel, Jetson, CPU).
- **Good at:** The default Whisper bridge for the arr stack; OpenAI-compatible endpoints; default hallucination filter
- **Weak at:** Each concurrent job loads its own model copy; queue is in memory; VAD filter is ignored under whisper.cpp; filter does not catch every hallucination
- **What people say:** When stable-ts was archived, users debated moving to whisper.cpp for Vulkan support and one worried about hallucinations without VAD. Bazarr users have reported repeat jobs when Bazarr restarts.
- **Links:** [Repo](https://github.com/McCloudS/subgen)
- **Discussion:** [1](https://github.com/McCloudS/subgen/issues/352) · [2](https://github.com/morpheus65535/bazarr/issues/3091)
- **Popularity:** 1,536 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/McCloudS/subgen/issues/186) · [2](https://github.com/McCloudS/subgen/issues/192)

### Subtitle Edit

**tool-app** · by SubtitleEdit · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2014-02 · active

- **What it does:** Long-running subtitle editor, the standard place to check and fix machine-generated SRT files (fix common errors, sync, OCR for image subtitles).
- **Good at:** Manual review and bulk fixing of subtitles
- **Weak at:** Desktop GUI, Windows-first
- **What people say:** Subtitle Edit is recommended as the go-to tool for creating and editing subtitles. One user reported that its Google translation feature stopped working after Google changed its page format.
- **Links:** [Repo](https://github.com/SubtitleEdit/subtitleedit)
- **Discussion:** [1](https://news.ycombinator.com/item?id=8972340) · [2](https://github.com/SubtitleEdit/subtitleedit/issues/3209)
- **Popularity:** 15,205 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Subtitle Edit is an offline, open-source application.” [source](https://github.com/SubtitleEdit/subtitleedit)
- **Discussions that name it:** [1](https://github.com/SubtitleEdit/subtitleedit/pull/957) · [2](https://github.com/SubtitleEdit/subtitleedit/issues/6816)

### Whisper large-v3-turbo

**neural-model** · by OpenAI · 0.81B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2024-10 · active

- **What it does:** Pruned large-v3 with a much smaller decoder, usually the best speed-for-quality pick for bulk subtitle jobs.
- **Good at:** Fast multilingual transcription; the Hub's most-downloaded ASR model
- **Weak at:** Hallucinates over silence and music; some users find large-v2 catches speech turbo misses
- **What people say:** A WhisperX thread reports large-v2 picking up lines that v3 and turbo skip, but they had not tested distilled models much.
- **Links:** [Hugging Face](https://huggingface.co/openai/whisper-large-v3-turbo)
- **Family** (as declared on Hugging Face): fine-tuned from [Whisper large-v3](../speech-audio/speech-to-text-offline-transcription.md#whisper-large-v3); others here built on it: [Swiss German Whisper-large-v3-turbo fine-tune](../speech-audio/low-resource-and-dialect-speech-recognition.md#swiss-german-whisper-large-v3-turbo-fine-tune), [Whisper and Parakeet on the Ryzen AI NPU (amd/whisper-*-onnx-npu, NPU-Whisper-Base-Small)](../ecosystems-hubs-catalogs/amd-ryzen-ai-vitis-ai.md#whisper-and-parakeet-on-the-ryzen-ai-npu-amdwhisper--onnx-npu-npu-whisper-base-small), [Lite-Whisper](../speech-audio/speech-to-text-offline-transcription.md#lite-whisper), [LAION Whisper Large v3 Turbo Audio Captioner (BUD-E)](../speech-audio/audio-captioning.md#laion-whisper-large-v3-turbo-audio-captioner-bud-e)
- **Discussion:** [1](https://github.com/m-bain/whisperX/issues/1395)
- **Popularity:** 3,496 Hugging Face likes · 4,291,802 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50034097) · [2](https://news.ycombinator.com/item?id=50015742) · [3](https://news.ycombinator.com/item?id=48536021)

### whisper-asr-webservice

**tool-app** · by ahmetoner · any Whisper engine it wraps params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022-09 · maintained

- **What it does:** Simple REST wrapper around Whisper (faster-whisper, OpenAI Whisper) that Bazarr's Whisper provider can use.
- **Good at:** Minimal and long established
- **Weak at:** Fewer media-server hooks than Subgen
- **What people say:** Some users moved from it to Subgen for webhook support.
- **Links:** [Repo](https://github.com/ahmetoner/whisper-asr-webservice)
- **Discussion:** [1](https://github.com/morpheus65535/bazarr/issues/3091)
- **Popularity:** 3,372 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=34880317) · [2](https://news.ycombinator.com/item?id=33665692) · [3](https://github.com/ahmetoner/whisper-asr-webservice/issues/102)

### whisper.cpp

**library** · by ggml-org · tiny to large-v3 (quantised) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser · licence: MIT · released 2022-09 · active

- **What it does:** C/C++ Whisper port with CUDA, Vulkan, Metal and OpenVINO backends and quantised models; the engine behind Subgen and many desktop subtitle apps.
- **Good at:** Runs almost anywhere, including Intel/AMD GPUs through Vulkan; small memory
- **Weak at:** Long recordings can drop or loop sentences; multilingual files can lock onto the first language
- **What people say:** Issues describe duplicated sentences on long files and language detection sticking to the opening language.
- **Links:** [Repo](https://github.com/ggml-org/whisper.cpp)
- **Discussion:** [1](https://github.com/ggml-org/whisper.cpp/issues/3729) · [2](https://github.com/ggml-org/whisper.cpp/issues/1800)
- **Popularity:** 55,809 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50570433) · [2](https://news.ycombinator.com/item?id=50373071) · [3](https://news.ycombinator.com/item?id=50071395) · [4](https://news.ycombinator.com/item?id=50070754)

### WhisperSubs (Jellyfin plugin)

**tool-app** · by GeiserX · Whisper (optional Qwen3-ASR 1.7B) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd · licence: GPL-3.0-or-later · released 2026 · active

- **What it does:** Jellyfin plugin that writes subtitles for titles with none using local Whisper, adds forced subtitles for foreign-language lines, can translate to English, and has experimental lyrics (LRC) support.
- **Good at:** Per-title button, user requests, daily sweep and resume of interrupted jobs
- **Weak at:** Seven binary variants to choose from; some features experimental; targets Jellyfin 10.11 and later
- **What people say:** A contributor added Qwen3-ASR as a transcription engine through the CrispASR binary the plugin already manages, because the plugin previously had no way to run that model.
- **Links:** [Repo](https://github.com/GeiserX/whisper-subs)
- **Discussion:** [1](https://github.com/GeiserX/whisper-subs/pull/217)
- **Popularity:** 131 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “WhisperSubs is a Jellyfin plugin that writes subtitles for the titles in your library that have none, by transcribing their audio with local AI models.” [source](https://github.com/GeiserX/whisper-subs)
- **When to use it, from the project's page** (picked by a model, not rewritten): “A film in a language you do not speak gets an English subtitle too; English audio can also get subtitles in 24 European languages (Canary, experimental).” [source](https://github.com/GeiserX/whisper-subs)
- **Discussions that name it:** [1](https://github.com/GeiserX/whisper-subs/pull/220) · [2](https://github.com/GeiserX/whisper-subs/pull/226)

### WhisperX

**library** · by m-bain · Whisper plus wav2vec2 aligner and diarisation params · needs about 5 GB of memory (estimate) · runs on nvidia, cpu · licence: BSD-2-Clause · released 2022-12 · active

- **What it does:** Batched faster-whisper with VAD pre-segmentation, forced word-level alignment and speaker diarisation, writing SRT/VTT.
- **Good at:** Accurate word timestamps and speaker labels, much faster than plain Whisper
- **Weak at:** Batched path ignores some decoding options; cannot easily switch VAD off, which hurts some files; official CUDA focus
- **What people say:** Users want a switch to disable VAD completely and report that large-v2 sometimes catches speech that v3 and turbo miss.
- **Links:** [Repo](https://github.com/m-bain/whisperX)
- **Discussion:** [1](https://github.com/m-bain/whisperX/issues/1395)
- **Popularity:** 26,435 GitHub stars · licence on record: BSD-2-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “WhisperX uses dynamic programming for phoneme alignment.” [source](https://github.com/m-bain/whisperX)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50557135) · [2](https://news.ycombinator.com/item?id=49512830) · [3](https://news.ycombinator.com/item?id=48822845) · [4](https://github.com/m-bain/whisperX/issues/232)

### stable-ts

**library** · by jianfch · wraps Whisper params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022-09 · superseded

- **What it does:** Whisper wrapper that stabilises timestamps and does forced alignment; was Subgen's engine until it was archived on 30 May 2026.
- **Good at:** Cleaner subtitle timing than stock Whisper
- **Weak at:** Archived and unmaintained, so dependencies will age
- **What people say:** Its archival triggered Subgen's move to whisper.cpp.
- **Links:** [Repo](https://github.com/jianfch/stable-ts)
- **Discussion:** [1](https://github.com/McCloudS/subgen/issues/352)
- **Popularity:** 2,290 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44226526) · [2](https://news.ycombinator.com/item?id=42174796) · [3](https://news.ycombinator.com/item?id=39976663) · [4](https://github.com/jianfch/stable-ts/issues/192) · [5](https://github.com/jianfch/stable-ts/issues/196) · [6](https://github.com/jianfch/stable-ts/issues/239)

## Where to watch

- github.com/McCloudS/subgen releases
- github.com/ggml-org/whisper.cpp
- huggingface.co/Qwen and nvidia ASR models
- github.com/morpheus65535/bazarr
- r/selfhosted, r/jellyfin, r/PleX (not searched)
