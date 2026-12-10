# Backchannel and tone detection

*Family: [Speech & audio](README.md) · 8 entries · maturity: early · researched 2026-12-02*

Tells a voice agent whether the user's short sounds are listening cues (mm-hmm) or a real interruption, and how the user sounds (frustrated, sarcastic, amused).

**Uses:** not stopping the bot when the user says yeah; natural listener sounds from the assistant; escalating frustrated callers; expressive TTS delivery; full-duplex dialogue

## State of play

This is a brand-new niche: late 2026 released the first small open models. Pipecat's backchannel-detector (734k parameters, 40 ms chunks, English only, BSD-2) decides while the bot talks whether the user is backchannelling or taking the floor; KoljaB's Backchannel Cue (32M, MIT) goes the other way and decides when an assistant should itself say mhm or oh no; Pipecat's Voice Reader and Tone models estimate tone and sarcasm; p99lab's turn-1-mini outputs an interruption score. Full-duplex speech models (Kyutai's Moshi, NVIDIA's PersonaPlex which is a fine-tuned Moshi) learn backchanneling implicitly but are 7B-class. Everything is English, trained on human-human conversation rather than people talking to a bot, and untested on real phone codecs.

## What's still missing

Only English backchannel models exist, trained on human-human audio; no open models for real phone codecs, multilingual backchannels, or tone detection validated on talk-to-bot speech; sarcasm detection is weak.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Backchannel Cue 32M](#backchannel-cue-32m) | neural-model | 0.2 GB | ≤16 GB | cpu | MIT | active |
| [Easy Turn (backchannel state)](#easy-turn-backchannel-state) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [Moshi](#moshi) | neural-model | 8 GB | ≤16 GB | nvidia, apple | Apache-2.0 code; CC-BY-4.0 weights | maintained |
| [PersonaPlex](#personaplex) | neural-model | 8 GB | ≤16 GB | nvidia | MIT code; check weights card | active |
| [Pipecat backchannel-detector](#pipecat-backchannel-detector) | neural-model | 10 MB | ≤16 GB | cpu, phone | BSD-2-Clause | active |
| [Pipecat Voice Reader (rc6)](#pipecat-voice-reader-rc6) | neural-model | 0.2 GB | ≤16 GB | cpu | BSD-2-Clause | active |
| [SenseVoice emotion tags](#sensevoice-emotion-tags) | neural-model | 0.6 GB | ≤16 GB | cpu | FunASR model licence | maintained |
| [turn-1-mini interruption output](#turn-1-mini-interruption-output) | neural-model | 50 MB | ≤16 GB | cpu | Apache-2.0 | active |

## Entries

### Backchannel Cue 32M

**neural-model** · by KoljaB · 32M params · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2026-11 · active

- **What it does:** A text classifier on an Ettin-32M encoder that, from the words so far plus timing counters, says whether a listener would respond now and with what (mhm, oh no, about what?).
- **Good at:** Adds listener behaviour in 5-12 ms on one CPU thread without an LLM.
- **Weak at:** English only; text-only so it ignores prosody; 129 MB float32.
- **Research note (no link, unverified):** The author suggests pre-rendering the audio for timing.
- **Links:** [Hugging Face](https://huggingface.co/KoljaB/backchannel-cue-32m)
- **Family** (as declared on Hugging Face): quantized from [jhu-clsp/ettin-encoder-32m](https://huggingface.co/jhu-clsp/ettin-encoder-32m)
- **Popularity:** 27 Hugging Face likes · 119 recent downloads · licence on record: mit

### Easy Turn (backchannel state)

**neural-model** · by ASLP Lab (NWPU) and Huawei · see card params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2025-10 · maintained

- **What it does:** Outputs a turn-state signal for full-duplex dialogue (complete, incomplete, backchannel, wait) from acoustic plus linguistic features (state names come from the paper; verify on the card).
- **Good at:** Unified signal combining audio and text.
- **Weak at:** Chinese and English; research packaging.
- **What people say:** One thread asks for a simple usage demo of the model. A reply points to a streaming dialogue baseline from a competition.
- **Links:** [Hugging Face](https://huggingface.co/ASLP-lab/Easy-Turn)
- **Discussion:** [1](https://huggingface.co/ASLP-lab/Easy-Turn/discussions/1)
- **Popularity:** 18 Hugging Face likes · 2,000 recent downloads · licence on record: apache-2.0

### Moshi

**neural-model** · by Kyutai · 7B params · needs about 8 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 code; CC-BY-4.0 weights · released 2024-09 · maintained

- **What it does:** A full-duplex speech-to-speech model that listens and talks simultaneously, producing backchannels and handling interruptions implicitly; q8 builds for Candle, PyTorch and MLX exist.
- **Good at:** Natural overlap and backchannels in one model.
- **Weak at:** 7B size even at q8; voice quality criticised by some.
- **What people say:** On HN one commenter said Moshi does not sound good at all, and another noted that NVIDIA's PersonaPlex is just a fine-tuned Moshi.
- **Links:** [Hugging Face](https://huggingface.co/kyutai/moshiko-pytorch-q8) · [Repo](https://github.com/kyutai-labs/moshi)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47224295)
- **Popularity:** 11,637 GitHub stars · 4 Hugging Face likes · 24,171 recent downloads · licence on record: cc-by-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Starting from a text language model backbone, Moshi generates speech as tokens from the residual quantizer of a neural audio codec, while modeling separately its own speech and that of the user into parallel streams.” [source](https://huggingface.co/kyutai/moshiko-pytorch-q8)
- **When to use it, from the project's page** (picked by a model, not rewritten): “The model can be used as a conversational agent for casual conversations, basic facts and advice (e.g. recipes, trivia), roleplay, etc.” [source](https://huggingface.co/kyutai/moshiko-pytorch-q8)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “However, the model has limited abilities for complex tasks and cannot access tools, but rather focues on natural, low-latency interactions.” “This model is for research only and we do not recommend it for providing advices or to perform any professionnal duty.” [source](https://huggingface.co/kyutai/moshiko-pytorch-q8)
- **Discussions that name it:** [1](https://github.com/kyutai-labs/moshi/issues/86)

### PersonaPlex

**neural-model** · by NVIDIA · 7B params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: MIT code; check weights card · released 2026 · active

- **What it does:** A full-duplex voice-and-role model fine-tuned from Moshi that handles persona and conversational timing.
- **Good at:** Single-model voice agent with built-in turn-taking.
- **Weak at:** Cannot comprehend an outgoing call, according to one user; large.
- **What people say:** HN: single model that does everything, just about works for one builder but fails the concept of outgoing calls; a commenter judged it far from frontier LLM intelligence.
- **Links:** [Repo](https://github.com/NVIDIA/personaplex)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47224295) · [2](https://news.ycombinator.com/item?id=49699267)
- **Popularity:** 12,411 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “PersonaPlex is a real-time, full-duplex speech-to-speech conversational model that enables persona control through text-based role prompts and audio-based voice conditioning.” [source](https://github.com/NVIDIA/personaplex)
- **Discussions that name it:** [1](https://github.com/NVIDIA/personaplex/issues/3) · [2](https://news.ycombinator.com/item?id=49708055) · [3](https://news.ycombinator.com/item?id=48834546)

### Pipecat backchannel-detector

**neural-model** · by Pipecat (Daily) · 734k params · needs about 10 MB of memory (estimate) · runs on cpu, phone · licence: BSD-2-Clause · released 2026-10 · active

- **What it does:** A streaming conv-plus-GRU audio model that outputs continuer, assessment, negative, floor-take and non-speech probabilities every 40 ms while the bot is speaking.
- **Good at:** About 0.3 ms CPU per chunk; catches most interruptions within 700 ms without waiting for a transcript.
- **Weak at:** English only; trained on human-human dialogue; echo is simulated, real phone codecs untested.
- **Research note (no link, unverified):** The card's own limitations section is candid.
- **Links:** [Hugging Face](https://huggingface.co/pipecat-ai/backchannel-detector) · [Repo](https://github.com/pipecat-ai/pipecat-vap) · [Paper](https://arxiv.org/abs/2205.09812)
- **Popularity:** 21 Hugging Face likes · licence on record: bsd-2-clause
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Band-limiting is simulated; real phone codecs are untested.” [source](https://huggingface.co/pipecat-ai/backchannel-detector)

### Pipecat Voice Reader (rc6)

**neural-model** · by Pipecat (Daily) · small Whisper-tiny-based params · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: BSD-2-Clause · released 2026-10 · active

- **What it does:** Reads tone, sarcasm, laughter, arousal and speech rate from the last 8 seconds of user audio.
- **Good at:** Cheap tone perception for LLM context.
- **Weak at:** Experimental; sarcasm rarely above 0.5.
- **Research note (no link, unverified):** See rich-transcription entry.
- **Links:** [Hugging Face](https://huggingface.co/pipecat-ai/voice-reader)
- **Family** (as declared on Hugging Face): quantized from [laion/whisper-tiny-base-emotion-voice-burst](https://huggingface.co/laion/whisper-tiny-base-emotion-voice-burst)
- **Popularity:** 30 Hugging Face likes · 4,424 recent downloads · licence on record: bsd-2-clause

### SenseVoice emotion tags

**neural-model** · by Alibaba Tongyi · 234M params · needs about 0.6 GB of memory (estimate) · runs on cpu · licence: FunASR model licence · released 2024-07 · maintained

- **What it does:** Emotion and laughter tags attached to transcribed utterances.
- **Good at:** Coarse tone labels for free during transcription.
- **Weak at:** Not streaming at turn level; five languages.
- **Research note (no link, unverified):** See rich-transcription entry.
- **Links:** [Hugging Face](https://huggingface.co/FunAudioLLM/SenseVoiceSmall)
- **Popularity:** 519 Hugging Face likes · 25,266 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “SenseVoice is a speech foundation model with multiple speech understanding capabilities, including automatic speech recognition (ASR), spoken language identification (LID), speech emotion recognition (SER), and audio event detection (AED).” [source](https://huggingface.co/FunAudioLLM/SenseVoiceSmall)

### turn-1-mini interruption output

**neural-model** · by p99lab · 5.4M params · needs about 50 MB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** Its INT output estimates the chance the speaker is taking the floor rather than backchannelling or laughing.
- **Good at:** Barge-in versus backchannel decisions from audio alone.
- **Weak at:** English; very new.
- **Research note (no link, unverified):** See end-of-turn entry.
- **Links:** [Hugging Face](https://huggingface.co/p99lab/turn-1-mini)
- **Popularity:** 7 Hugging Face likes · 5,271 recent downloads · licence on record: apache-2.0

## Where to watch

- github.com/pipecat-ai/pipecat-vap and huggingface.co/pipecat-ai
- huggingface.co/datasets/TheAgenticDataCompany/open-yap-1k
- Full-Duplex-Bench
- huggingface.co/KoljaB
- kyutai-labs/moshi and NVIDIA/personaplex
