# Meeting transcription and notes apps (diarization plus ASR plus summary, including LFM2-Transcript-style models)

*Family: [How people use them (app-level categories)](README.md) · 18 entries · maturity: moving-fast · researched 2026-12-02*

Turns a recorded or live meeting into a speaker-labelled transcript and then a summary with action items, by chaining a speech recogniser, a diarizer and a small language model, or by using one end-to-end model.

**Uses:** Local replacement for cloud note takers such as Otter or Granola; Interview transcripts for researchers and journalists; Sales-call and board-meeting notes where audio must not leave the machine; Action-item extraction from a transcript

## State of play

The usual local recipe is Whisper or Parakeet for text, pyannote or a Sortformer-family model for who-spoke-when, then a small LLM for the summary; many open desktop apps now wrap exactly that. The newest shift is single-pass models that emit speaker, timestamp and text together (VibeVoice-ASR, MOSS-Transcribe-Diarize) and summary models trained only for meeting transcripts (Liquid's LFM2-2.6B-Transcript, a 2.6B model that Liquid says needs under 3 GB of RAM). Diarization is still the weak link: overlapping speech, many speakers and system-audio capture on Linux and Windows are the usual complaints, and several small summary models only work well when the transcript is laid out in the exact format they were trained on. Summary quality from small local models is the open question: the Meetily author says summaries are accurate with models above 32B and lists small-model tuning as future work, while Liquid says its 2.6B model trails larger models on very long transcripts. Liquid's own newer LFM3-Audio-2B does transcription but, per a Liquid staff comment, is not strong at diarized multi-speaker output.

## What's still missing

No small open model both diarizes well on overlapping speech and writes a trustworthy summary; the chain is still ASR, diarizer, summariser. This area overlaps with the existing diarization, joint transcription plus diarization and summarization categories: the entries here focus on the app-level glue and meeting-specific summarisers. Public Reddit threads could not be read in this run, so people_say leans on Hacker News and the model cards.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [anarlog (formerly Hyprnote)](#anarlog-formerly-hyprnote) | tool-app | ? | ? | apple, cpu, phone | MIT for the community app; enterprise folder under a commercial licence | active |
| [DiarizationLM-Gemma-4 (12B and E4B)](#diarizationlm-gemma-4-12b-and-e4b) | neural-model | 8 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | early |
| [DiariZen](#diarizen) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | Code MIT, weights CC-BY-NC-4.0 (non-commercial) | active |
| [FluidAudio](#fluidaudio) | library | ? | ? | apple, npu, phone | Apache-2.0 (Sortformer model under NVIDIA's licence) | active |
| [LFM2-2.6B-Transcript](#lfm2-26b-transcript) | neural-model | 2.7 GB | ≤16 GB | cpu, nvidia, amd, apple, npu | LFM Open License v1.0 (model card lists lfm1.0); not an OSI licence | active |
| [LFM3-Audio-2B](#lfm3-audio-2b) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, apple, phone, npu | LFM Open License v1.0 | active |
| [Meetily](#meetily) | tool-app | ? | ? | cpu, nvidia, apple | MIT (Community Edition); a paid PRO edition exists | active |
| [millet](#millet) | tool-app | ? | ? | cpu | GPL-3.0 | active |
| [MOSS-Transcribe-Diarize](#moss-transcribe-diarize) | neural-model | 2 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 | active |
| [Nemotron-3-Diarization](#nemotron-3-diarization) | neural-model | 1 GB | ≤16 GB | nvidia, cpu, apple | OpenMDW-1.1 (card says commercial and non-commercial use allowed) | active |
| [noScribe](#noscribe) | tool-app | ? | ? | cpu, nvidia | GPL-3.0 (with a CUDA linking exception) | active |
| [ownscribe](#ownscribe) | tool-app | 4 GB | ≤16 GB | apple, cpu, nvidia | MIT | active |
| [pyannote speaker-diarization-community-1 and 3.1](#pyannote-speaker-diarization-community-1-and-31) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | community-1 CC-BY-4.0, 3.1 MIT; both gated on the Hub (accept terms and use a token) | active |
| [Scriberr](#scriberr) | tool-app | ? | ? | cpu, nvidia | MIT | maintained |
| [Streaming Sortformer 4spk (v2 and v2.1)](#streaming-sortformer-4spk-v2-and-v21) | neural-model | 1 GB | ≤16 GB | nvidia, apple, cpu | v2 CC-BY-4.0; v2.1 NVIDIA open model licence (listed as other); v1 CC-BY-NC-4.0 | maintained |
| [VibeVoice-ASR (and BitNet build)](#vibevoice-asr-and-bitnet-build) | neural-model | 10 GB | ≤16 GB | nvidia, cpu, apple | MIT | active |
| [WhisperX](#whisperx) | library | 8 GB | ≤16 GB | nvidia, cpu | BSD-2-Clause | active |
| [MEETING_SUMMARY (BART-large-XSum fine-tune)](#meeting_summary-bart-large-xsum-fine-tune) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | superseded |

## Entries

### anarlog (formerly Hyprnote)

**tool-app** · by Fastrepl · memory need unknown · runs on apple, cpu, phone · licence: MIT for the community app; enterprise folder under a commercial licence · released unknown · active

- **What it does:** Local-first AI notepad for meetings that captures device audio without a bot, transcribes on-device on supported Macs and can summarise with a local model through an OpenAI-compatible server such as Ollama or LM Studio.
- **Good at:** No meeting bot; Rust-native desktop on macOS, Windows and Linux with beta iOS and Android apps; local summary backends are pluggable.
- **Weak at:** On-device transcription needs a supported Mac; building from source is heavy; hosted features are opt-in cloud.
- **Research note (no link, unverified):** No forum thread was read for this tool; the repo README is the only source used.
- **Links:** [Repo](https://github.com/fastrepl/hyprnote)
- **Popularity:** 10,057 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “It takes notes in your meetings without sending a bot to join the call: it listens to your device audio, can transcribe on your machine, and keeps app data in a local SQLite database.” [source](https://github.com/fastrepl/hyprnote)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50456577) · [2](https://news.ycombinator.com/item?id=50456473)

### DiarizationLM-Gemma-4 (12B and E4B)

**neural-model** · by diarizers-community · 12B (E4B variant about 4B effective) params · needs about 8 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-11 · early

- **What it does:** Gemma 4 fine-tunes that repair speaker labels in a diarized transcript using language context (the DiarizationLM idea), so words at speaker boundaries land with the right speaker.
- **Good at:** Cheap post-fix on top of any ASR plus diarizer pipeline; GGUF builds exist.
- **Weak at:** Very new and barely downloaded; the 12B size needs a quantized build to fit 16 GB.
- **Research note (no link, unverified):** No community discussion found; only a handful of downloads at the time of writing.
- **Links:** [Hugging Face](https://huggingface.co/diarizers-community/DiarizationLM-Gemma-4-12B-v1) · [Paper](https://arxiv.org/abs/2401.03506)
- **Family** (as declared on Hugging Face): quantized from [google/gemma-4-12B](https://huggingface.co/google/gemma-4-12B)
- **Popularity:** 1 Hugging Face likes · 1,697 recent downloads · licence on record: apache-2.0

### DiariZen

**neural-model** · by BUT-FIT (Brno University of Technology) · 63M (pruned WavLM-Large plus Conformer) params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: Code MIT, weights CC-BY-NC-4.0 (non-commercial) · released 2025-12 · active

- **What it does:** Open diarization toolkit built around a pruned WavLM encoder and a pyannote-style pipeline; the card says it beats pyannote 3.1 on its test sets.
- **Good at:** Strong research-grade accuracy on far-field meeting audio at small size.
- **Weak at:** Non-commercial weights; up to four overlapping speakers; trained on single-channel far-field audio.
- **Research note (no link, unverified):** No forum discussion was read.
- **Links:** [Hugging Face](https://huggingface.co/BUT-FIT/diarizen-wavlm-large-s80-md-v2) · [Paper](https://arxiv.org/abs/2505.24111)
- **Popularity:** 29 Hugging Face likes · 2,054 recent downloads · licence on record: cc-by-nc-4.0

### FluidAudio

**library** · by FluidInference · n/a (bundles Parakeet, pyannote community-1, LS-EEND, Sortformer) params · memory need unknown · runs on apple, npu, phone · licence: Apache-2.0 (Sortformer model under NVIDIA's licence) · released 2025 · active

- **What it does:** Swift SDK that runs speech-to-text, diarization and voice activity detection on the Apple Neural Engine; many Mac meeting apps build on it.
- **Good at:** Fast on-device Apple pipeline; online diarization up to 10 speakers with LS-EEND.
- **Weak at:** Apple platforms only; some models need iOS 18 or macOS 15; several features still beta.
- **Research note (no link, unverified):** No forum thread was read; the README itself recommends community-1 for offline and LS-EEND for online use.
- **Links:** [Repo](https://github.com/FluidInference/FluidAudio)
- **Popularity:** 3,352 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “FluidAudio is a Swift SDK for fully local, low-latency audio AI on Apple devices, with inference offloaded to the Apple Neural Engine (ANE), resulting in less memory and generally faster inference.” [source](https://github.com/FluidInference/FluidAudio)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50187216) · [2](https://news.ycombinator.com/item?id=49100991) · [3](https://news.ycombinator.com/item?id=48948979)

### LFM2-2.6B-Transcript

**neural-model** · by Liquid AI · 2.6B (Hub metadata shows about 3B) params · needs about 2.7 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, npu · licence: LFM Open License v1.0 (model card lists lfm1.0); not an OSI licence · released 2026-01 · active

- **What it does:** Summarises a speaker-labelled meeting transcript into an executive summary, detailed summary, action items, key decisions, participants or topics. It only reads text; a separate speech-to-text step must make the transcript first.
- **Good at:** Private on-device summaries of 30 to 60 minute meetings in under 3 GB of RAM; ships as GGUF, ONNX and MLX builds; Liquid's cookbook CLI wraps llama.cpp.
- **Weak at:** English only; single-turn use in a fixed input format (title, date, participants, then **Speaker 1**: lines); Liquid says it slightly trails much larger models on 10K-token transcripts, and its tests used synthetic transcripts.
- **What people say:** Little independent discussion was found. A commenter on the LFM3 launch thread suggested the pattern of a small audio model for text plus a small LLM for action items, which is the pipeline this model targets.
- **Links:** [Hugging Face](https://huggingface.co/LiquidAI/LFM2-2.6B-Transcript) · [Paper](https://arxiv.org/pdf/2511.23404) · [Home](https://www.liquid.ai/blog/the-future-of-meeting-summarization-local-fast-private-and-fully-secure)
- **Family** (as declared on Hugging Face): fine-tuned from [LiquidAI/LFM2-2.6B](https://huggingface.co/LiquidAI/LFM2-2.6B)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50262229)
- **Popularity:** 165 Hugging Face likes · 525 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “Based on LFM2-2.6B, LFM2-2.6B-Transcript is designed for private, on-device meeting summarization.” [source](https://huggingface.co/LiquidAI/LFM2-2.6B-Transcript)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Capabilities: The model is trained for long-form transcript summarization (30-60 minute meetings), producing clear, structured outputs including key points, decisions, and action items with consistent tone and formatting.” [source](https://huggingface.co/LiquidAI/LFM2-2.6B-Transcript)

### LFM3-Audio-2B

**neural-model** · by Liquid AI · 2B params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, npu · licence: LFM Open License v1.0 · released 2026-10 · active

- **What it does:** Compact audio model that transcribes speech in 18 languages and can talk back; Liquid positions it as the speech front end of an on-device pipeline whose text then goes to a small LLM.
- **Good at:** Fits laptops and edge devices; GGUF, MLX 4-bit and ONNX builds exist; a Liquid staff comment says it is stronger at ASR and TTS than the Omni sibling.
- **Weak at:** Not a diarizer: a Liquid staff comment says multi-speaker diarized output is not a strength and is a future goal; live ASR and voice chat are English only; one commenter dislikes the live mode restarting text every 30 seconds.
- **What people say:** Commenters suggested chaining it with LFM3-1.7B to pull action items, and some reported MLX builds failing to load in a few local apps.
- **Links:** [Hugging Face](https://huggingface.co/LiquidAI/LFM3-Audio-2B) · [Home](https://www.liquid.ai/blog/lfm3)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50262229)
- **Popularity:** 263 Hugging Face likes · 16,855 recent downloads · licence on record: other
- **When to use it, from the project's page** (picked by a model, not rewritten): “Voice chat: ask questions aloud and receive streaming replies in text and speech.” “Multilingual speech: transcribe, synthesize, and translate speech across 18 languages.” [source](https://huggingface.co/LiquidAI/LFM3-Audio-2B)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “It is not recommended for agentic coding or complex multi-step reasoning due to its small size.” [source](https://huggingface.co/LiquidAI/LFM3-Audio-2B)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50266953) · [2](https://news.ycombinator.com/item?id=50266559) · [3](https://news.ycombinator.com/item?id=50264968) · [4](https://news.ycombinator.com/item?id=50272331)

### Meetily

**tool-app** · by Zackriya Solutions (community edition) · memory need unknown · runs on cpu, nvidia, apple · licence: MIT (Community Edition); a paid PRO edition exists · released 2025 · active

- **What it does:** Tauri desktop app that records mic and system audio, transcribes with Whisper or Parakeet and summarises through a local Ollama model by default, or optional cloud providers.
- **Good at:** Bot-free capture on Windows, macOS and (since v0.5.0, Nov 2026) Linux; local-first; very popular on GitHub.
- **Weak at:** Still labelled pre-release; the standard Windows installer does not enable CUDA; speaker identification is listed as a PRO feature; local summary quality depends on the model you give it.
- **What people say:** The Show HN thread was small and friendly about the Tauri choice. The author himself says local summarisation works well only with models above roughly 32B and that small-model optimisation is future work.
- **Links:** [Repo](https://github.com/Zackriya-Solutions/meeting-minutes) · [Home](https://meetily.ai/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43137186)
- **Popularity:** 33,236 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49130397) · [2](https://news.ycombinator.com/item?id=49362089) · [3](https://news.ycombinator.com/item?id=44726392) · [4](https://news.ycombinator.com/item?id=49243813)

### millet

**tool-app** · by community (pretyflaco) · memory need unknown · runs on cpu · licence: GPL-3.0 · released unknown · active

- **What it does:** Local meeting transcription with diarization, AI summaries and PDF output, one of many small GitHub projects with this recipe (others include mnemosyne for Linux, tingo and Transcripted for Mac).
- **Good at:** Shows the shape of the current wave of local meeting tools; PDF export.
- **Weak at:** Only the repository listing was read, so internals and platform support are unverified here.
- **Links:** [Repo](https://github.com/pretyflaco/millet)
- **Popularity:** 377 GitHub stars · licence on record: GPL-3.0

### MOSS-Transcribe-Diarize

**neural-model** · by OpenMOSS · 0.9B params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 · released 2026 · active

- **What it does:** End-to-end model that produces timestamped, speaker-labelled transcripts of up to 90 minutes in one pass, with hotword prompts and acoustic event tags, in over 50 languages.
- **Good at:** One small model replaces the ASR plus diarizer chain; GGUF and LiteRT ports exist; Apache licence.
- **Weak at:** Speaker tags are relative to each file, not real identities; a higher-scoring Pro version is hosted only; long recordings need generation limits raised.
- **What people say:** Early adopters say it beats Whisper-style models in their own tests, especially on noisy and multilingual audio, and describe it as fast and small. One user runs a community MLX conversion and notes it is smaller than Parakeet, while others are lining it up for local diarization and a transcribe.cpp diarization PR, with one commenter saying other open-weight models rank better on a public speech-to-text leaderboard.
- **Links:** [Hugging Face](https://huggingface.co/OpenMOSS-Team/MOSS-Transcribe-Diarize) · [Paper](https://arxiv.org/abs/2601.01554)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48895623) · [2](https://news.ycombinator.com/item?id=48895704) · [3](https://news.ycombinator.com/item?id=48895575) · [4](https://news.ycombinator.com/item?id=48898359) · [5](https://news.ycombinator.com/item?id=48898868) · [6](https://news.ycombinator.com/item?id=48964768)
- **Popularity:** 539 Hugging Face likes · 118,571 recent downloads · licence on record: apache-2.0

### Nemotron-3-Diarization

**neural-model** · by NVIDIA · 0.1B params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: OpenMDW-1.1 (card says commercial and non-commercial use allowed) · released 2026-09 · active

- **What it does:** Streaming-capable diarizer for up to 8 speakers that outputs per-speaker activity; supports low-latency buffers from about 0.3 s to a 30 s offline mode with no maximum audio length.
- **Good at:** Tiny size; streaming and offline; GGUF, ONNX and Core ML community ports already exist.
- **Weak at:** Quality falls as speaker count rises; NVIDIA says to check it on your own data; designed around NVIDIA GPUs though small enough for CPU ports.
- **What people say:** One commenter calls Nemotron 3 Diarization a step above earlier attempts at real-time diarization, though they say real-time is still not where they want it. Another points to it as a single-stage, end-to-end option if you only need diarization. A third claims it isn't open, which would make it unusable locally, but this conflicts with the other comment linking its Hugging Face repo.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/Nemotron-3-Diarization)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50169920) · [2](https://news.ycombinator.com/item?id=50170608)
- **Popularity:** 815 Hugging Face likes · 218,851 recent downloads · licence on record: openmdw-1.1

### noScribe

**tool-app** · by Kai Droege (community) · memory need unknown · runs on cpu, nvidia · licence: GPL-3.0 (with a CUDA linking exception) · released unknown · active

- **What it does:** Desktop GUI that combines Whisper and pyannote to make speaker-labelled interview transcripts, with a built-in editor for corrections. It does not summarise.
- **Good at:** Qualitative-research and journalism workflows; about 60 languages; Windows, macOS, Linux and a Docker option; fully offline.
- **Weak at:** No summary or action-item step; language coverage is described as uneven; relies on donations for hardware.
- **Research note (no link, unverified):** No forum thread was read. The repo warns that noscribe.ai is an unaffiliated site selling transcription services.
- **Links:** [Repo](https://github.com/kaixxx/noScribe) · [Home](https://noscribe.de)
- **Popularity:** 2,271 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45362238) · [2](https://news.ycombinator.com/item?id=44233314) · [3](https://github.com/kaixxx/noScribe/issues/256) · [4](https://github.com/kaixxx/noScribe/issues/162) · [5](https://github.com/kaixxx/noScribe/issues/253) · [6](https://github.com/kaixxx/noScribe/issues/185)

### ownscribe

**tool-app** · by community (paberr) · needs about 4 GB of memory (estimate) · runs on apple, cpu, nvidia · licence: MIT · released 2026-04 · active

- **What it does:** Command-line tool that records meetings and system audio, transcribes with WhisperX, optionally diarizes with pyannote, then summarises with a bundled Phi-4-mini (about 2.4 GB) or an Ollama or LM Studio model.
- **Good at:** Markdown output, search over past meetings and a simple one-binary workflow on macOS.
- **Weak at:** Mainly optimised for macOS; system-audio capture needs macOS 14.2 or later and Screen Recording permission; diarization needs a Hugging Face token.
- **What people say:** The Show HN post got modest attention; the author says it is mainly tuned for macOS and Linux should only partly work.
- **Links:** [Repo](https://github.com/paberr/ownscribe)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47638532)
- **Popularity:** 110 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Local-first meeting transcription and summarization CLI.” “Record, transcribe, and summarize meetings and system audio entirely on your machine – no cloud, no bots, no data leaving your device.” [source](https://github.com/paberr/ownscribe)
- **Discussions that name it:** [1](https://github.com/paberr/ownscribe/pull/13) · [2](https://github.com/paberr/ownscribe/pull/37) · [3](https://github.com/paberr/ownscribe/pull/39)

### pyannote speaker-diarization-community-1 and 3.1

**neural-model** · by pyannote · small (multi-model pipeline) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: community-1 CC-BY-4.0, 3.1 MIT; both gated on the Hub (accept terms and use a token) · released 2025-09 · active

- **What it does:** The standard open who-spoke-when pipeline; community-1 adds better speaker counting and an exclusive-diarization output that is easier to align with transcripts. A paid pyannoteAI cloud model sits above it.
- **Good at:** Works on CPU; good on clear turn-taking such as two-person podcasts; the default choice in WhisperX, noScribe, ownscribe and Scriberr-style stacks.
- **Weak at:** Slow on CPU for long files; struggles with many voices talking over each other; gated access and token needs complicate offline installs (issues about deploying offline and token removal).
- **What people say:** One commenter says community-1 worked much better for them than Sortformer; others report it is fine for two-person clear speech but poor with overlapping voices, and slow compared with newer fast alternatives.
- **Links:** [Hugging Face](https://huggingface.co/pyannote/speaker-diarization-community-1) · [Repo](https://github.com/pyannote/pyannote-audio)
- **Family** (as declared on Hugging Face): others here built on it: [FluidAudio (Swift / Core ML diarization)](../speech-audio/speaker-diarization-who-spoke-when.md#fluidaudio-swift--core-ml-diarization)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48964953) · [2](https://github.com/pyannote/pyannote-audio/discussions)
- **Popularity:** 10,862 GitHub stars · 5,096 Hugging Face likes · 4,790,745 recent downloads · licence on record: cc-by-4.0

### Scriberr

**tool-app** · by community (rishikanthc) · memory need unknown · runs on cpu, nvidia · licence: MIT · released unknown · maintained

- **What it does:** Self-hosted audio transcription web app using Parakeet, Canary or Whisper with word timing, speaker diarization, and summaries or chat through Ollama or an OpenAI-compatible endpoint.
- **Good at:** Docker deployment for a home server; folder watcher and API; word-level timing.
- **Weak at:** The author paused development after a layoff; first start downloads models and can take minutes; RTX 50-series needs a Blackwell-specific image; SQLite permission quirks.
- **Research note (no link, unverified):** No forum thread was read; the README itself documents the startup, permission and GPU-image gotchas.
- **Links:** [Repo](https://github.com/rishikanthc/Scriberr)
- **Popularity:** 3,176 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Scriberr is an open-source, and completely offline audio transcription application designed for self-hosters who value privacy and performance.” “At its core, Scriberr allows you to transcribe audio and video locally on your machine, ensuring no data is ever sent to a third-party cloud provider.” [source](https://github.com/rishikanthc/Scriberr)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47176584) · [2](https://github.com/rishikanthc/Scriberr/issues/45) · [3](https://github.com/rishikanthc/Scriberr/issues/161) · [4](https://github.com/rishikanthc/Scriberr/issues/131) · [5](https://github.com/rishikanthc/Scriberr/pull/266) · [6](https://github.com/rishikanthc/Scriberr/issues/273)

### Streaming Sortformer 4spk (v2 and v2.1)

**neural-model** · by NVIDIA · about 0.1B params · needs about 1 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: v2 CC-BY-4.0; v2.1 NVIDIA open model licence (listed as other); v1 CC-BY-NC-4.0 · released 2025-10 · maintained

- **What it does:** Streaming end-to-end diarizer limited to four speakers; used in Apple Core ML and GGUF ports by dictation and meeting apps.
- **Good at:** Low latency and tiny size for four-person calls.
- **Weak at:** Hard four-speaker cap; one user found pyannote community-1 much better on their server recordings; superseded in NVIDIA's lineup by Nemotron-3-Diarization.
- **What people say:** A commenter on the Transcribe.cpp thread says community-1 outperformed Sortformer for them, while the maintainer says diarization was not an original goal but now looks important.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/diar_streaming_sortformer_4spk-v2.1)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48964953)
- **Popularity:** 121 Hugging Face likes · 20,006 recent downloads · licence on record: other

### VibeVoice-ASR (and BitNet build)

**neural-model** · by Microsoft · 9B (BitNet build 0.3B) params · needs about 10 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: MIT · released 2026-01 · active

- **What it does:** Transcribes up to 60 minutes in one pass while labelling who spoke and when, accepts hotwords and handles code-switching in 50-plus languages. The BitNet build compresses it to about 1.6 GB for CPU use but the card does not mention diarization for it.
- **Good at:** Whole-meeting context in one go; quantized GGUF builds bring the 9B model inside 16 GB; BitNet variant runs near real time on ordinary CPUs.
- **Weak at:** Full model is 9B (about 17 GB in BF16, so use quantized builds); BitNet build gives up accuracy on most tasks and lacks documented speaker labels.
- **What people say:** One user who has run VibeVoice-ASR heavily for a month finds it more reliable and functional out of the box than Whisper, Parakeet and similar models. They single out the built-in diarization as the big win, since it avoids running a separate model and the extra processing time that adds. Other commenters point to it as a model that does diarization, and one asks how newer models compare with it.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/VibeVoice-ASR) · [Paper](https://arxiv.org/abs/2601.18184)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47935982) · [2](https://news.ycombinator.com/item?id=46890241) · [3](https://news.ycombinator.com/item?id=47144580)
- **Popularity:** 1,330 Hugging Face likes · 685,668 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46732777)

### WhisperX

**library** · by community (m-bain) · n/a (wraps Whisper, wav2vec2 and pyannote) params · needs about 8 GB of memory (estimate) · runs on nvidia, cpu · licence: BSD-2-Clause · released 2023 · active

- **What it does:** Whisper pipeline with voice-activity pre-processing, batched inference, forced alignment for word timestamps and pyannote diarization. It is the engine inside many meeting tools.
- **Good at:** Fast batched transcription (README says under 8 GB GPU for large-v2 at beam size 5, less with int8); accurate word timing.
- **Weak at:** README admits diarization is far from perfect and overlapping speech is handled poorly; alignment needs a language-specific wav2vec2 model; diarization needs a Hugging Face token.
- **What people say:** A commenter on a self-hosted transcription thread says a dependency conflict slowed pyannote 3.0 inside WhisperX enough to cancel its speed advantage.
- **Links:** [Repo](https://github.com/m-bain/whisperX)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40487183)
- **Popularity:** 26,435 GitHub stars · licence on record: BSD-2-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “This repository provides fast automatic speech recognition (70x realtime with large-v2) with word-level timestamps and speaker diarization.” “WhisperX uses dynamic programming for phoneme alignment.” [source](https://github.com/m-bain/whisperX)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50557135) · [2](https://news.ycombinator.com/item?id=49512830) · [3](https://news.ycombinator.com/item?id=48822845) · [4](https://news.ycombinator.com/item?id=48178641) · [5](https://github.com/m-bain/whisperX/issues/232)

### MEETING_SUMMARY (BART-large-XSum fine-tune)

**neural-model** · by knkarthick · 0.4B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2022 · superseded

- **What it does:** Older seq2seq summariser fine-tuned on AMI, SAMSum and DialogSum; the most downloaded meeting-summary model on the Hub for years.
- **Good at:** Tiny and fast on CPU; short dialogue summaries.
- **Weak at:** Short input window so long meetings need chunking; no action-item or decision extraction; the transformers v5 summarization pipeline no longer loads it.
- **Research note (no link, unverified):** No recent discussion; modern small LLMs have taken over this job.
- **Links:** [Hugging Face](https://huggingface.co/knkarthick/MEETING_SUMMARY)
- **Popularity:** 199 Hugging Face likes · 52,135 recent downloads · licence on record: apache-2.0

## Where to watch

- Liquid AI (LFM2/LFM3 Nano models)
- pyannote and NVIDIA NeMo diarization releases
- r/LocalLLaMA and r/selfhosted
- github.com topic: meeting-transcription
- Hacker News Show HN for local meeting tools
