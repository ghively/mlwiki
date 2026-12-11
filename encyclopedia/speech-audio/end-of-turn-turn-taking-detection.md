# End-of-turn (turn-taking) detection

*Family: [Speech & audio](README.md) · 10 entries · maturity: moving-fast · researched 2026-12-02*

Predicts whether a speaker has finished their turn or is just pausing, so a voice agent knows when to reply.

**Uses:** voice-agent response timing; dictating phone numbers and addresses without interruption; interviews and call coaching; full-duplex dialogue systems; reducing awkward interruptions

## State of play

Two families exist. Audio-based models (Pipecat Smart Turn v3, p99lab turn-1, Easy-Turn) read the waveform for prosody and hesitation; text-based models (LiveKit turn-detector, Namo, Turnsense, TEN Turn Detection) read the transcript. Smart Turn v3 (about 8M parameters, BSD-2, 23 languages, int8 ONNX) is the open default in Pipecat, with a few milliseconds of CPU claimed; LiveKit ships a Qwen2.5-0.5B-based multilingual model under its own licence. Cloud services such as Deepgram Flux and Soniox are what many practitioners pick for speed but are out of scope here. Open problems are non-native and noisy speech, multi-party calls, very short answers and tuning; one HN user reported Smart Turn v3 only works well on short, clear sentences.

## What's still missing

No open model robustly handles noisy phone audio, non-native speakers and multi-party overlap; evaluation sets are small and mostly English; most good models still need a transcript or a short VAD window.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Easy Turn](#easy-turn) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [FireRedChat turn detector](#fireredchat-turn-detector) | neural-model | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [LiveKit turn-detector](#livekit-turn-detector) | neural-model | 1 GB | ≤16 GB | cpu | LiveKit Model License (other) | active |
| [Namo Turn Detector v1](#namo-turn-detector-v1) | neural-model | 0.4 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Silence-timer endpointing](#silence-timer-endpointing) | classical-method | 0 MB | ≤16 GB | cpu, mcu, phone | n/a | maintained |
| [Smart Turn v3.x](#smart-turn-v3x) | neural-model | 50 MB | ≤16 GB | cpu, phone, browser, apple | BSD-2-Clause | active |
| [turn-1-mini (v2)](#turn-1-mini-v2) | neural-model | 50 MB | ≤16 GB | cpu | Apache-2.0 | active |
| [Turnsense](#turnsense) | neural-model | 0.3 GB | ≤16 GB | cpu, phone | Apache-2.0 | maintained |
| [Smart Turn v2](#smart-turn-v2) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia | BSD-2-Clause | superseded |
| [TEN Turn Detection](#ten-turn-detection) | neural-model | 5 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 | stale |

## Entries

### Easy Turn

**neural-model** · by ASLP Lab (NWPU) and Huawei · see card params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2025-10 · maintained

- **What it does:** A turn-taking module that combines acoustic and linguistic signals for Chinese and English full-duplex spoken dialogue, with open training and test sets.
- **Good at:** Combining audio and text cues; open datasets.
- **Weak at:** Research-grade packaging; size and exact control states are in the paper.
- **What people say:** One thread asks for a simple usage demo of the model. A reply points to a streaming dialogue baseline from a competition.
- **Links:** [Hugging Face](https://huggingface.co/ASLP-lab/Easy-Turn)
- **Discussion:** [1](https://huggingface.co/ASLP-lab/Easy-Turn/discussions/1)
- **Popularity:** 18 Hugging Face likes · 2,000 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The Easy Turn Trainset is a large-scale audio dataset for turn-taking detection, comprising both real and synthetic data.” [source](https://huggingface.co/ASLP-lab/Easy-Turn)

### FireRedChat turn detector

**neural-model** · by FireRedTeam · small params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2025-09 · maintained

- **What it does:** A turn-taking detector from the FireRedChat voice-agent stack.
- **Good at:** Chinese and English dialogue endpointing in an Apache package.
- **Weak at:** Sparse docs in English.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/FireRedTeam/FireRedChat-turn-detector)
- **Family** (as declared on Hugging Face): quantized from [google-bert/bert-base-multilingual-cased](https://huggingface.co/google-bert/bert-base-multilingual-cased)
- **Popularity:** 9 Hugging Face likes · licence on record: apache-2.0

### LiveKit turn-detector

**neural-model** · by LiveKit · 0.5B (Qwen2.5-0.5B base; smaller English variant) params · needs about 1 GB of memory (estimate) · runs on cpu · licence: LiveKit Model License (other) · released 2024-12 · active

- **What it does:** A distilled language model that reads the transcript and predicts end of utterance for 14 languages, designed to complement VAD in LiveKit agents.
- **Good at:** Dictation of addresses, phone and card numbers where pauses do not mean done; ONNX and quantized builds.
- **Weak at:** Needs a transcript and an LLM-sized runtime; custom licence.
- **Research note (no link, unverified):** Nearly 900k downloads and many GGUF and ONNX re-uploads; Arabic and other community fine-tunes exist.
- **Links:** [Hugging Face](https://huggingface.co/livekit/turn-detector) · [Home](https://docs.livekit.io/agents/logic/turns/turn-detector/)
- **Family** (as declared on Hugging Face): quantized from [Qwen2.5-0.5B-Instruct](../tiny-tinyml-on-device/tiny-language-models-100-600m.md#qwen25-05b-instruct)
- **Popularity:** 161 Hugging Face likes · 882,968 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “An open-weights language model for contextually-aware end-of-utterance (EOU) detection in voice AI applications.” “It analyzes the transcribed text of a conversation in real time and predicts the probability that the user has completed their turn.” [source](https://huggingface.co/livekit/turn-detector)
- **When to use it, from the project's page** (picked by a model, not rewritten): “The model is particularly effective in scenarios involving structured data input — such as dictating addresses, phone numbers, email addresses, and credit card numbers — where natural pauses between segments do not indicate completion.” [source](https://huggingface.co/livekit/turn-detector)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Text-only input: The model operates on STT-transcribed text and cannot incorporate prosodic cues such as pauses, intonation, or emphasis.” [source](https://huggingface.co/livekit/turn-detector)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43764293)

### Namo Turn Detector v1

**neural-model** · by VideoSDK · about 295M (multilingual); smaller per-language variants params · needs about 0.4 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2025-10 · active

- **What it does:** An mmBERT-based text classifier for complete versus incomplete utterances in 23 languages with sub-30 ms ONNX inference, plus English and Japanese variants.
- **Good at:** Permissive multilingual turn-end classification.
- **Weak at:** Text only, so it needs transcripts.
- **Research note (no link, unverified):** Low download counts so far; the card lists its own accuracy.
- **Links:** [Hugging Face](https://huggingface.co/videosdk-live/Namo-Turn-Detector-v1-Multilingual)
- **Family** (as declared on Hugging Face): quantized from [mmBERT (small, base)](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#mmbert-small-base)
- **Popularity:** 31 Hugging Face likes · 808 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Turn Detection Specialist: Detects end-of-turn vs. continuation in multilingual speech transcripts.” [source](https://huggingface.co/videosdk-live/Namo-Turn-Detector-v1-Multilingual)

### Silence-timer endpointing

**classical-method** · by community · needs about 0 MB of memory (estimate) · runs on cpu, mcu, phone · licence: n/a · released 1990s · maintained

- **What it does:** Ends the turn after N hundred milliseconds of VAD silence.
- **Good at:** Zero-cost baseline that every framework supports.
- **Weak at:** Cuts users off mid-thought and waits too long on short answers.
- **Research note (no link, unverified):** The motivation behind every model in this category; LiveKit's card gives the example of a user pausing to think.
- **Links:** [Repo](https://github.com/snakers4/silero-vad)
- **Popularity:** 10,822 GitHub stars · licence on record: MIT

### Smart Turn v3.x

**neural-model** · by Pipecat (Daily) · about 8M params · needs about 50 MB of memory (estimate) · runs on cpu, phone, browser, apple · licence: BSD-2-Clause · released 2025-09 · active

- **What it does:** A Whisper-Tiny-based audio classifier that judges whether the user's turn is complete from the last up to 8 seconds of waveform, for 23 languages, in int8 or fp32 ONNX.
- **Good at:** Run-anywhere semantic turn end; the default stop strategy in Pipecat since v0.0.102; CoreML, MLX and GGUF ports exist.
- **Weak at:** Needs a VAD first; must be fed the whole turn audio again each time the user continues; one commenter finds it only works on short, clear sentences.
- **What people say:** A GitHub maintainer explains the input must be all audio since the turn began, truncated to 8 seconds, unlike chunked Silero; an HN builder uses it with Silero for barge-in while another says it fails on longer speech.
- **Links:** [Hugging Face](https://huggingface.co/pipecat-ai/smart-turn-v3) · [Repo](https://github.com/pipecat-ai/smart-turn) · [Home](https://www.daily.co/blog/announcing-smart-turn-v3-with-cpu-inference-in-just-12ms/)
- **Discussion:** [1](https://github.com/pipecat-ai/smart-turn/issues/25) · [2](https://news.ycombinator.com/item?id=47224295) · [3](https://news.ycombinator.com/item?id=49047201)
- **Popularity:** 1,694 GitHub stars · 226 Hugging Face likes · licence on record: bsd-2-clause
- **How it works, from the project's page** (picked by a model, not rewritten): “Smart Turn is an open‑source semantic Voice Activity Detection (VAD) model that tells you whether a speaker has finished their turn by analysing the raw waveform, not the transcript.” [source](https://huggingface.co/pipecat-ai/smart-turn-v3)
- **Discussions that name it:** [1](https://github.com/pipecat-ai/smart-turn/pull/24) · [2](https://github.com/pipecat-ai/smart-turn/issues/26) · [3](https://github.com/pipecat-ai/smart-turn/issues/35) · [4](https://github.com/pipecat-ai/smart-turn/issues/33)

### turn-1-mini (v2)

**neural-model** · by p99lab · 5.4M params · needs about 50 MB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** A streaming audio-only model that detects end of turn and interruption (taking the floor versus backchannel or laugh), optionally across multiple speaker channels.
- **Good at:** Multi-party meetings and barge-in logic from audio alone in 5M parameters.
- **Weak at:** English; PyTorch runtime for v2; very new.
- **Research note (no link, unverified):** The card reports results on public turn benchmarks.
- **Links:** [Hugging Face](https://huggingface.co/p99lab/turn-1-mini)
- **Popularity:** 7 Hugging Face likes · 5,271 recent downloads · licence on record: apache-2.0

### Turnsense

**neural-model** · by latishab (community) · 135M params · needs about 0.3 GB of memory (estimate) · runs on cpu, phone · licence: Apache-2.0 · released 2025 · maintained

- **What it does:** A SmolLM2-135M fine-tune for end-of-utterance detection tuned to Raspberry Pi-class hardware and trained on the TURNS-2K dataset of STT-style text.
- **Good at:** Small text turn detector for edge boxes.
- **Weak at:** English only; text-based.
- **Research note (no link, unverified):** Small following (10 likes).
- **Links:** [Hugging Face](https://huggingface.co/latishab/turnsense)
- **Family** (as declared on Hugging Face): quantized from [smollm2 (135M, 360M, 1.7B)](../ecosystems-hubs-catalogs/ollama-library.md#smollm2-135m-360m-17b)
- **Popularity:** 10 Hugging Face likes · 3,721 recent downloads · licence on record: apache-2.0

### Smart Turn v2

**neural-model** · by Pipecat (Daily) · wav2vec2-based params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-2-Clause · released 2025-04 · superseded

- **What it does:** The earlier, larger audio turn-end model replaced by v3.
- **Good at:** Historical baseline.
- **Weak at:** Larger and slower than v3.
- **What people say:** Quantization issues were the focus of its GitHub threads.
- **Links:** [Hugging Face](https://huggingface.co/pipecat-ai/smart-turn-v2)
- **Discussion:** [1](https://github.com/pipecat-ai/smart-turn/issues/26)
- **Popularity:** 86 Hugging Face likes · 6,513 recent downloads · licence on record: bsd-2-clause
- **How it works, from the project's page** (picked by a model, not rewritten): “Smart Turn v2 is an open‑source semantic Voice Activity Detection (VAD) model that tells you _whether a speaker has finished their turn_ by analysing the raw waveform, not the transcript.” [source](https://huggingface.co/pipecat-ai/smart-turn-v2)

### TEN Turn Detection

**neural-model** · by TEN Framework · 7.6B params · needs about 5 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 · released 2025-05 · stale

- **What it does:** A Qwen2.5-7B-based text turn detector for full-duplex dialogue that classifies finished, unfinished and wait states; community GGUF builds exist.
- **Good at:** Strong semantic understanding of intent for natural dialogue.
- **Weak at:** Large (about 5 GB quantized) compared with 8M audio models; last model update May 2025.
- **Research note (no link, unverified):** 80k downloads and several GGUF uploads.
- **Links:** [Hugging Face](https://huggingface.co/TEN-framework/TEN_Turn_Detection) · [Repo](https://github.com/TEN-framework/ten-turn-detection)
- **Popularity:** 628 GitHub stars · 71 Hugging Face likes · 207 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “TEN Turn Detection utilizes a multi-layered approach based on the transformer-based language model（Qwen2.5-7B） for semantic analysis.” [source](https://huggingface.co/TEN-framework/TEN_Turn_Detection)
- **Discussions that name it:** [1](https://github.com/TEN-framework/ten-turn-detection/issues/23) · [2](https://github.com/TEN-framework/ten-turn-detection/issues/17) · [3](https://github.com/TEN-framework/ten-turn-detection/issues/21) · [4](https://github.com/TEN-framework/ten-turn-detection/pull/39)

## Where to watch

- github.com/pipecat-ai/smart-turn and the pipecat-ai Hub org
- docs.livekit.io turn detector
- huggingface.co/datasets/livekit/eot-bench-data
- Full-Duplex-Bench and open-yap-1k datasets
- r/LocalLLaMA voice-agent threads
