# Joint transcription + diarization

*Family: [Speech & audio](README.md) · 11 entries · maturity: moving-fast · researched 2026-12-02*

Produces a transcript in which every word or turn already carries a speaker label (and often timestamps), either by gluing ASR, alignment and diarization together or by one model doing all of it.

**Uses:** Meeting minutes with named turns; Interview and podcast transcripts; Call recording analysis; Subtitles for multi-speaker video; Feeding speaker-tagged text to a local LLM for summaries

## State of play

Two families exist. The pipeline family (WhisperX, whisper-diarization, noScribe, Scriberr, sherpa-onnx, NeMo-Speech.cpp) runs ASR, forced alignment and a separate diarizer and then merges by timestamp. The newer end-to-end family emits speaker tags inside the transcript: Microsoft VibeVoice-ASR (about 9B parameters, one hour of audio in a single pass, MIT, with quantized builds that fit on a 16 GB card), IBM Granite-Speech-4.1-2B-Plus (2B, Apache-2.0, speaker-attributed mode by prompt), NVIDIA's multitalker Parakeet (0.6B, one instance per speaker) and Nemotron 3.5 Transcribe (30B-A4B mixture of experts, tagged speakers, only fits 16 GB in heavy quantization). The pipeline approach is still the pragmatic default; end-to-end models win on long audio coherence and overlapped speech but are newer, bigger and less proven. Open problems: overlapping speech, unknown speaker count, hour-plus recordings and speaker names rather than numbered labels.

## What's still missing

No small (under 3B) end-to-end model that does speaker-attributed transcription for hour-long meetings in many languages with real speaker naming; most open single-model options are either 8B+ or limited to a few hundred million parameters on narrow data.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ESPnet multi-talker Whisper (AMI) and Qwen3-ASR diarization fine-tunes](#espnet-multi-talker-whisper-ami-and-qwen3-asr-diarization-fine-tunes) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | CC-BY-4.0 (ESPnet checkpoint); Apache-2.0 (Qwen fine-tune) | active |
| [Granite-Speech-4.1-2B-Plus](#granite-speech-41-2b-plus) | neural-model | 5 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 | active |
| [Multitalker Parakeet Streaming 0.6B](#multitalker-parakeet-streaming-06b) | neural-model | 2.5 GB | ≤16 GB | nvidia, cpu | NVIDIA open model licence (tagged 'other') | maintained |
| [NeMo-Speech.cpp (nemo-speech transcribe --diarize)](#nemo-speechcpp-nemo-speech-transcribe---diarize) | tool-app | 2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Nemotron 3.5 Transcribe 30B-A4B](#nemotron-35-transcribe-30b-a4b) | neural-model | 11 GB | ≤16 GB | nvidia, cpu | OpenMDW-1.1 | active |
| [noScribe](#noscribe) | tool-app | 4 GB | ≤16 GB | cpu, nvidia, apple | GPL-3.0 | active |
| [Scriberr](#scriberr) | tool-app | 4 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [VibeVoice-ASR (and BitNet / Streaming variants)](#vibevoice-asr-and-bitnet--streaming-variants) | neural-model | 5 GB | ≤16 GB | nvidia, cpu, apple | MIT | active |
| [whisper-diarization](#whisper-diarization) | library | 4 GB | ≤16 GB | cpu, nvidia | BSD-2-Clause | active |
| [WhisperX](#whisperx) | library | 4 GB | ≤16 GB | cpu, nvidia | BSD-2-Clause (pyannote models are gated) | active |
| [whospeaks (WhoSpeaksLive)](#whospeaks-whospeakslive) | tool-app | 2 GB | ≤16 GB | cpu, nvidia | see PyPI listing | active |

## Entries

### ESPnet multi-talker Whisper (AMI) and Qwen3-ASR diarization fine-tunes

**neural-model** · by ESPnet; community (mrfakename) · Whisper-small (about 0.24B); Qwen3-ASR-1.7B params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: CC-BY-4.0 (ESPnet checkpoint); Apache-2.0 (Qwen fine-tune) · released 2026-04 · active

- **What it does:** Research and hobby fine-tunes that teach a general ASR model to emit speaker turns on meeting data (AMI), showing the single-model approach on small backbones.
- **Good at:** Proof that a 1-2B ASR model can learn speaker-attributed output; useful starting points for domain fine-tuning.
- **Weak at:** Experimental, trained on a narrow corpus, minimal documentation.
- **Research note (no link, unverified):** Tiny download counts; interesting mainly as a sign that fine-tuning for diarized output is becoming routine.
- **Links:** [Hugging Face](https://huggingface.co/espnet/multi-talker-whisper-small-ami)
- **Family** (as declared on Hugging Face): fine-tuned from [Whisper tiny / base / small / medium](../speech-audio/speech-to-text-offline-transcription.md#whisper-tiny--base--small--medium)
- **Popularity:** 1 Hugging Face likes · 52 recent downloads · licence on record: cc-by-4.0

### Granite-Speech-4.1-2B-Plus

**neural-model** · by IBM · 2.1B params · needs about 5 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** Speech LLM whose prompt selects plain ASR, speaker-attributed ASR (numbered \[Speaker N\] tags in arrival order) or word-level timestamps. Weights were updated in October 2026 for better keyword biasing and long-sample timestamps.
- **Good at:** Small and Apache-2.0 with diarization-style output from a single model; no punctuation mode is traded for tags.
- **Weak at:** The plus model gives no punctuation or capitalisation; speaker labels are by order of appearance, not identity; limited to the languages IBM lists.
- **Research note (no link, unverified):** Part of IBM's Granite Speech line that is widely mirrored in GGUF; few practitioner reports on its speaker mode yet.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-speech-4.1-2b-plus)
- **Family** (as declared on Hugging Face): fine-tuned from [ibm-granite/granite-4.0-1b-base](https://huggingface.co/ibm-granite/granite-4.0-1b-base)
- **Popularity:** 104 Hugging Face likes · 35,843 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48964768)

### Multitalker Parakeet Streaming 0.6B

**neural-model** · by NVIDIA · 0.6B params · needs about 2.5 GB of memory (estimate) · runs on nvidia, cpu · licence: NVIDIA open model licence (tagged 'other') · released 2025-10 · maintained

- **What it does:** Streaming FastConformer ASR that injects 'speaker kernels' from diarization output so each model instance transcribes one speaker, handling fully overlapped speech without enrolment audio.
- **Good at:** Streaming transcription of overlapping speakers; plugs straight into Sortformer or Nemotron-3-Diarization outputs; GGUF ports exist.
- **Weak at:** One model instance per speaker, so compute grows with speaker count; NeMo-based; English-oriented.
- **Research note (no link, unverified):** A GGUF port has tens of thousands of downloads, but there are few write-ups from practitioners running multi-instance setups.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/multitalker-parakeet-streaming-0.6b-v1)
- **Popularity:** 147 Hugging Face likes · 7,707 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “The streaming multitalker Parakeet model employs a speaker kernel injection mechanism at some layers of the Fast-Conformer encoder.” [source](https://huggingface.co/nvidia/multitalker-parakeet-streaming-0.6b-v1)

### NeMo-Speech.cpp (nemo-speech transcribe --diarize)

**tool-app** · by NVIDIA · Parakeet / Canary ASR plus Nemotron-3-Diarization params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-09 · active

- **What it does:** Lightweight native C++ runtime and CLI from NVIDIA that runs NeMo speech models locally, including diarization and word-level speaker tags on transcripts.
- **Good at:** No Python or PyTorch; one binary; official support for the new diarizer.
- **Weak at:** Young project (pushed daily); limited to NVIDIA's model set.
- **Research note (no link, unverified):** Referenced directly on the Nemotron-3-Diarization model card as the recommended local route.
- **Links:** [Repo](https://github.com/NVIDIA/NeMo-Speech.cpp)
- **Popularity:** 287 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/NVIDIA/NeMo-Speech.cpp/pull/111) · [2](https://github.com/NVIDIA/NeMo-Speech.cpp/pull/51)

### Nemotron 3.5 Transcribe 30B-A4B

**neural-model** · by NVIDIA · 30B total, about 4.3B active params · needs about 11 GB of memory (estimate) · runs on nvidia, cpu · licence: OpenMDW-1.1 · released 2026-10 · active

- **What it does:** Speech-augmented LLM for 40 languages and recordings up to an hour that can emit speaker tags, word timestamps and rich transcripts, using a frozen Nemotron 3 Diarization component as its speaker encoder.
- **Good at:** Whole-meeting transcripts with speaker tags and timestamps from a single prompt.
- **Weak at:** Marginal for 16 GB: community 2-bit GGUF is about 11 GB and 3-bit about 15 GB, with unreported quality loss; NVIDIA's official serving target is one H100 80 GB.
- **What people say:** Very high Hub interest (over a thousand likes) and several unofficial GGUF quantizations within days, mostly aimed at squeezing it onto consumer cards.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B) · [Home](https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3.5-Transcribe-Technical-Report.pdf)
- **Family** (as declared on Hugging Face): fine-tuned from [nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16)
- **Discussion:** [1](https://huggingface.co/maternion/Nemotron-3.5-Transcribe-30B-A4B-IQ-GGUF)
- **Popularity:** 1,009 Hugging Face likes · 65,245 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “Nemotron 3.5 Transcribe is an open-weight, offline speech and audio model for transcription in 40 languages, with support for recordings up to one hour and a 65,536-token context.” “NVIDIA Nemotron-3.5-Transcribe is an offline speech and audio model that processes recordings, together with text instructions and optional context, into text responses.” [source](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B)
- **When to use it, from the project's page** (picked by a model, not rewritten): “NVIDIA developed this Speech-Augmented Language Model (SALM) for multilingual transcription, speech translation, contextual transcription, speaker-attributed transcription, rich transcription, timestamp prediction, language identification, and audio question answering.” [source](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B)

### noScribe

**tool-app** · by kaixxx (community) · Whisper plus pyannote params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: GPL-3.0 · released 2023 · active

- **What it does:** Desktop GUI that transcribes interviews locally with Whisper and labels speakers with pyannote, aimed at qualitative researchers.
- **Good at:** Click-and-run installers for non-programmers; built-in editor; privacy-friendly.
- **Weak at:** Slower than GPU pipelines on laptops; pyannote labels still need manual correction.
- **Research note (no link, unverified):** Aimed at researchers who cannot upload interviews to cloud services; the repo has a few thousand stars and active releases.
- **Links:** [Repo](https://github.com/kaixxx/noScribe)
- **Popularity:** 2,271 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45362238) · [2](https://news.ycombinator.com/item?id=44233314) · [3](https://github.com/kaixxx/noScribe/issues/185) · [4](https://github.com/kaixxx/noScribe/issues/162) · [5](https://github.com/kaixxx/noScribe/issues/253)

### Scriberr

**tool-app** · by rishikanthc (community) · Whisper / Parakeet plus diarization params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024 · active

- **What it does:** Self-hosted web app for audio transcription with speaker diarization, summaries and notes.
- **Good at:** Docker deploy on a home server; browser UI; queued batch jobs.
- **Weak at:** Depends on the underlying pipeline models; setup needs an HF token for pyannote.
- **Research note (no link, unverified):** A few thousand GitHub stars; pitched as a self-hosted replacement for cloud transcription services.
- **Links:** [Repo](https://github.com/rishikanthc/Scriberr)
- **Popularity:** 3,176 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Scriberr is an open-source, and completely offline audio transcription application designed for self-hosters who value privacy and performance.” “At its core, Scriberr allows you to transcribe audio and video locally on your machine, ensuring no data is ever sent to a third-party cloud provider.” [source](https://github.com/rishikanthc/Scriberr)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47176584) · [2](https://github.com/rishikanthc/Scriberr/issues/45) · [3](https://github.com/rishikanthc/Scriberr/issues/161) · [4](https://github.com/rishikanthc/Scriberr/issues/131) · [5](https://github.com/rishikanthc/Scriberr/pull/266) · [6](https://github.com/rishikanthc/Scriberr/issues/273)

### VibeVoice-ASR (and BitNet / Streaming variants)

**neural-model** · by Microsoft · 8.7B (BitNet variant 0.3B LM; Streaming-1.5B about 2.8B) params · needs about 5 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: MIT · released 2026-01 · active

- **What it does:** One model that jointly outputs who spoke, when and what for up to 60 minutes of audio in a single 64K-token pass, with hotword support and 50+ languages. Streaming variants emit speaker-attributed text as audio arrives; a BitNet build compresses the model to about 1.6 GB for CPUs.
- **Good at:** Long-form coherence (consistent speaker identity over an hour), code-switching, custom hotwords; community Q4 GGUF is about 4.8 GB so it fits 8 GB cards.
- **Weak at:** The full model is 17 GB in 16-bit so needs quantization for 16 GB; no speaker enrolment or naming; the BitNet card does not claim speaker labels; new and lightly evaluated by independent users.
- **What people say:** Very popular on the Hub (hundreds of thousands of downloads and over a thousand likes), and GGUF, vLLM and Transformers ports followed within weeks. Independent accuracy comparisons are still scarce.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/VibeVoice-ASR) · [Repo](https://github.com/microsoft/VibeVoice) · [Paper](https://arxiv.org/abs/2601.18184)
- **Discussion:** [1](https://huggingface.co/cstr/vibevoice-asr-GGUF)
- **Popularity:** 57,677 GitHub stars · 1,330 Hugging Face likes · 685,668 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47935982) · [2](https://news.ycombinator.com/item?id=46890241)

### whisper-diarization

**library** · by MahmoudAshraf97 (community) · Whisper plus ctc-forced-aligner plus NeMo MSDD diarizer params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-2-Clause · released 2023-01 · active

- **What it does:** Alternative to WhisperX that uses NeMo's MSDD diarizer and CTC forced alignment, with punctuation-based realignment of speaker boundaries.
- **Good at:** Ungated models; punctuation-aware speaker boundaries; reliable on clean two-person audio.
- **Weak at:** Heavier NeMo install; slower than WhisperX; fewer tuning options.
- **Research note (no link, unverified):** Several thousand GitHub stars and active development; positioned as the NeMo-based alternative to WhisperX.
- **Links:** [Repo](https://github.com/MahmoudAshraf97/whisper-diarization)
- **Popularity:** 5,677 GitHub stars · licence on record: BSD-2-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “This repository combines Whisper ASR capabilities with Voice Activity Detection (VAD) and Speaker Embedding to identify the speaker for each sentence in the transcription generated by Whisper.” [source](https://github.com/MahmoudAshraf97/whisper-diarization)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43144145) · [2](https://github.com/MahmoudAshraf97/whisper-diarization/issues/212) · [3](https://github.com/MahmoudAshraf97/whisper-diarization/issues/301)

### WhisperX

**library** · by Max Bain (community) · Whisper (via faster-whisper) plus wav2vec2 aligner plus pyannote params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-2-Clause (pyannote models are gated) · released 2022-12 · active

- **What it does:** Batched faster-whisper transcription, wav2vec2 forced alignment for word timestamps, then pyannote diarization and word-to-speaker assignment, in one command.
- **Good at:** The de facto standard local pipeline; fast on GPU; word-level timestamps; huge community and many wrappers.
- **Weak at:** Dependency churn (pyannote and torch changes break installs); no Apple GPU support in the main project; pyannote gating; alignment models exist for only some languages.
- **What people say:** In an Ask HN on diarization tools one builder said WhisperX 'works the most reliable'. Its issue tracker is dominated by diarization slowness, Apple Silicon requests and pickle/weights-loading errors after torch upgrades.
- **Links:** [Repo](https://github.com/m-bain/whisperX)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44643903) · [2](https://github.com/m-bain/whisperX/issues/499) · [3](https://github.com/m-bain/whisperX/issues/109)
- **Popularity:** 26,435 GitHub stars · licence on record: BSD-2-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “This repository provides fast automatic speech recognition (70x realtime with large-v2) with word-level timestamps and speaker diarization.” “WhisperX uses dynamic programming for phoneme alignment.” [source](https://github.com/m-bain/whisperX)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50557135) · [2](https://news.ycombinator.com/item?id=49512830) · [3](https://github.com/m-bain/whisperX/issues/232)

### whospeaks (WhoSpeaksLive)

**tool-app** · by community · Kroko ASR plus faster-whisper alignment plus SpeechBrain ECAPA params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: see PyPI listing · released 2026 · active

- **What it does:** Local-first speaker diarization app with a browser UI that turns live or replayed media into speaker-labelled transcripts; has a CPU-only profile.
- **Good at:** Runs entirely locally on CPU; live use.
- **Weak at:** Small project with limited public evaluation.
- **What people say:** One of several PyPI packages found when searching for local diarization tools; few independent reports.
- **Links:** [Home](https://pypi.org/project/whospeaks/)
- **Discussion:** [1](https://pypi.org/project/whospeaks/)

## Where to watch

- microsoft/VibeVoice repo
- ibm-granite on the Hub
- NVIDIA NeMo Speech and Nemotron collections
- m-bain/whisperX issues
- LocalLLaMA and r/selfhosted transcription threads
- arXiv cs.SD / cs.CL: 'speaker-attributed ASR', 'multi-talker ASR'
