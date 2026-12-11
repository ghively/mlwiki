# Tiny text-to-speech

*Family: [Tiny, TinyML & on-device](README.md) · 34 entries · maturity: moving-fast · researched 2026-12-10*

Reads text aloud with synthetic voices small enough to run in real time on a CPU, a phone, a browser tab or even a microcontroller.

**Uses:** Home Assistant and offline voice assistants; screen readers and accessibility; audiobook and article reading; game and app narration; voice output for small local LLM agents

## State of play

The small-TTS field churned in 2026. The long-time defaults are Piper (fast VITS voices, many languages, GPL, now seeking maintainers) and Kokoro-82M (Apache, the quality benchmark for small English voices). Newcomers push the floor down: Kitten TTS (15M nano, then 7M-per-language pico in v2), tiny-voca (4.5M parameters, trained from scratch), Supertonic 3 (31 languages via ONNX), Kyutai's Pocket TTS (100M, CPU streaming, voice cloning) and Gradium's Phonon (31M, built on Pocket TTS, runs in a browser tab). Voice-cloning models around 100-600M (NeuTTS, Qwen3-TTS 0.6B, OmniVoice, Reverb) now fit phones when quantised. At the other extreme, eSpeak NG formant synthesis and Moonshine's 1.8 MiB neural diphone voice show what fits in a few megabytes. Recurring complaints are licences (voice-pack terms, non-commercial multilingual variants, a revenue-capped licence on Kitten TTS 2), number/date normalisation in non-English text, repeated or skipped words in long passages and English-only coverage in the tiniest models. Second-pass additions: the 0.5-4B expressive group (Orpheus, Dia, Sesame CSM, VibeVoice-Realtime, VoxCPM, Soprano-80M) fits a 16 GB GPU or a quantised GGUF and is where most new cloning and conversational voices appear, while F5-TTS and Fish Audio S1-mini remain popular despite non-commercial weights.

## What's still missing

A permissively licensed multilingual voice-cloning model under 100M parameters and a naturalness-first microcontroller voice (everything neural on an MCU today is robotic).

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Chatterbox](#chatterbox) | neural-model | 2 GB | ≤16 GB | nvidia, cpu, apple | MIT | maintained |
| [Dia 1.6B](#dia-16b) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [eSpeak NG](#espeak-ng) | classical-method | 10 MB | ≤16 GB | cpu, phone, mcu | GPL-3.0-or-later (some components Apache-2.0 or BSD-2-Clause) | active |
| [F5-TTS](#f5-tts) | neural-model | 2 GB | ≤16 GB | nvidia, cpu, apple | Code MIT; released weights CC-BY-NC-4.0 (non-commercial) | maintained |
| [Kitten TTS 0.8 (nano 15M, mini 80M)](#kitten-tts-08-nano-15m-mini-80m) | neural-model | 0.1 GB | ≤16 GB | cpu, browser, phone | Apache-2.0 | maintained |
| [Kitten TTS 2 pico / nano / mini](#kitten-tts-2-pico--nano--mini) | neural-model | 20 MB | ≤16 GB | cpu, browser, phone | Apache-2.0 (pico card); check each variant | active |
| [KittenTTS 2 (1.7B voice-cloning model)](#kittentts-2-17b-voice-cloning-model) | neural-model | 4 GB | ≤16 GB | cpu, nvidia | Stellon Labs Community License (free commercial use ends at a revenue cap per one review; read it first) | active |
| [Kokoro-82M](#kokoro-82m) | neural-model | 0.35 GB | ≤16 GB | cpu, nvidia, apple, browser, phone | Apache-2.0 | active |
| [Matcha-TTS](#matcha-tts) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, phone | MIT | maintained |
| [MeloTTS](#melotts) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [Mithi Tiny](#mithi-tiny) | neural-model | 50 MB | ≤16 GB | cpu, phone, browser, mcu, apple, nvidia, amd | Apache-2.0 | active |
| [Moonshine Voice TTS (including RP2350 neural diphone)](#moonshine-voice-tts-including-rp2350-neural-diphone) | neural-model | 2 MB | ≤16 GB | cpu, mcu, phone, browser | MIT | active |
| [NeuTTS Air / Nano / 2E](#neutts-air--nano--2e) | neural-model | 0.4 GB | ≤16 GB | cpu, phone, apple | Air Apache-2.0; Nano and 2E NeuTTS Open License 1.0 (gated) | active |
| [OpenAudio S1-mini (Fish Speech)](#openaudio-s1-mini-fish-speech) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | CC-BY-NC-SA-4.0 (non-commercial; gated download) | maintained |
| [Orpheus TTS 3B](#orpheus-tts-3b) | neural-model | 3 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 (gated download on the Hub) | maintained |
| [Phonon (31M English, 40M multilingual)](#phonon-31m-english-40m-multilingual) | neural-model | 0.1 GB | ≤16 GB | cpu, browser, phone, apple | Apache-2.0 for 31M English; CC BY-NC 4.0 for the 40M models | active |
| [Piper](#piper) | neural-model | 0.1 GB | ≤16 GB | cpu, phone, browser, mcu | GPL-3.0 (engine); individual voices carry their own licences | maintained |
| [Pocket TTS](#pocket-tts) | neural-model | 0.5 GB | ≤16 GB | cpu, apple, browser | CC-BY-4.0 (gated model; prohibited-use terms) | active |
| [Qwen3-TTS 12Hz 0.6B](#qwen3-tts-12hz-06b) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Reverb-TTS](#reverb-tts) | neural-model | 0.7 GB | ≤16 GB | cpu, nvidia, apple, phone, npu | CC-BY-NC-4.0 (non-commercial) | active |
| [Sesame CSM-1B](#sesame-csm-1b) | neural-model | 4 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 (gated download) | maintained |
| [Soprano-80M](#soprano-80m) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [Supertonic 3](#supertonic-3) | neural-model | 0.3 GB | ≤16 GB | cpu, apple, browser, phone | OpenRAIL-family licence (use restrictions); check LICENSE | maintained |
| [tiny-ava](#tiny-ava) | neural-model | 40 MB | ≤16 GB | cpu, browser, phone | CC BY 4.0 | active |
| [tiny-voca](#tiny-voca) | neural-model | 30 MB | ≤16 GB | cpu, browser, phone | Apache-2.0 | active |
| [tiny-voca-arabic-code-switching](#tiny-voca-arabic-code-switching) | neural-model | 0.1 GB | ≤16 GB | cpu, browser | Apache-2.0 | active |
| [VelvetVoice](#velvetvoice) | neural-model | 0.25 GB | ≤16 GB | cpu, nvidia | CC-BY-4.0 (model); Apache 2.0 (code) | active |
| [VibeVoice-Realtime 0.5B](#vibevoice-realtime-05b) | neural-model | 2.5 GB | ≤16 GB | nvidia, cpu, apple | MIT | active |
| [VoxCPM 0.5B](#voxcpm-05b) | neural-model | 3 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [ZONOS3-Mini](#zonos3-mini) | neural-model | 5.6 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | active |
| [Bark (small)](#bark-small) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [OuteTTS 0.3 500M](#outetts-03-500m) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-SA-4.0 (share-alike) | stale |
| [Parler-TTS Mini v1](#parler-tts-mini-v1) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | stale |
| [XTTS-v2](#xtts-v2) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | Coqui Public Model License (non-commercial) | superseded |

## Entries

### Chatterbox

**neural-model** · by Resemble AI · about 0.5B params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: MIT · released 2025 · maintained

- **What it does:** Open zero-shot voice cloning TTS with multilingual support across 23 languages and an MLX 4-bit Turbo variant.
- **Good at:** Cloning quality and MIT licence.
- **Weak at:** Heavier than the tiny group; slow on CPU.
- **Research note (no link, unverified):** Over 3M downloads; many fine-tunes (e.g. Farsi).
- **Links:** [Hugging Face](https://huggingface.co/ResembleAI/chatterbox)
- **Popularity:** 1,935 Hugging Face likes · 3,217,004 recent downloads · licence on record: mit

### Dia 1.6B

**neural-model** · by Nari Labs · 1.6B params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2025-04 · maintained

- **What it does:** A dialogue TTS that generates a whole multi-speaker conversation from a script with speaker tags, nonverbal sounds and optional voice prompts.
- **Good at:** Natural-sounding two-speaker dialogue and laughs/coughs.
- **Weak at:** English only; GPU recommended; long outputs can drift in voice.
- **What people say:** Commenters call Dia a good open-source TTS and say its dialogue quality is fantastic. Users run it locally through a community FastAPI wrapper (Dia-TTS-Server) that pulls the model from Hugging Face, and the authors point people to a hosted Hugging Face Space demo.
- **Links:** [Hugging Face](https://huggingface.co/nari-labs/Dia-1.6B)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44336423) · [2](https://news.ycombinator.com/item?id=43766084) · [3](https://news.ycombinator.com/item?id=43758250)
- **Popularity:** 2,877 Hugging Face likes · 4,494 recent downloads · licence on record: apache-2.0

### eSpeak NG

**classical-method** · by espeak-ng community · n/a (formant synthesis, no neural net) params · needs about 10 MB of memory (estimate) · runs on cpu, phone, mcu · licence: GPL-3.0-or-later (some components Apache-2.0 or BSD-2-Clause) · released 2015 · active

- **What it does:** A formant-synthesis speech engine supporting 100+ languages and accents in a few megabytes, also used inside Piper and others as the phonemiser.
- **Good at:** Smallest footprint, fastest speed, huge language coverage, intelligible at very high speaking rates (screen readers).
- **Weak at:** Robotic sound compared with any neural voice.
- **Research note (no link, unverified):** Actively maintained with about 7k stars and 560+ open issues; essential plumbing beneath many neural TTS projects.
- **Links:** [Repo](https://github.com/espeak-ng/espeak-ng)
- **Popularity:** 7,078 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47778642) · [2](https://news.ycombinator.com/item?id=47778520)

### F5-TTS

**neural-model** · by SWivid (SJTU) · about 0.3B params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Code MIT; released weights CC-BY-NC-4.0 (non-commercial) · released 2024-10 · maintained

- **What it does:** A flow-matching TTS with a diffusion transformer that clones a voice from a short reference clip.
- **Good at:** Good cloning quality; many language fine-tunes and MLX ports.
- **Weak at:** Non-commercial weights; slower than small VITS-type voices.
- **What people say:** Users like F5-TTS for voice cloning from a short clean reference clip; one builds a daily news podcast this way. Others list it among the strong open-source TTS models alongside FishTTS and in 'best TTS' lists.
- **Links:** [Hugging Face](https://huggingface.co/SWivid/F5-TTS)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50069868) · [2](https://news.ycombinator.com/item?id=48663553) · [3](https://news.ycombinator.com/item?id=45116346)
- **Popularity:** 1,232 Hugging Face likes · 1,030,619 recent downloads · licence on record: cc-by-nc-4.0

### Kitten TTS 0.8 (nano 15M, mini 80M)

**neural-model** · by KittenML · 15M nano to 80M mini params · needs about 0.1 GB of memory (estimate) · runs on cpu, browser, phone · licence: Apache-2.0 · released 2026-02 · maintained

- **What it does:** ONNX StyleTTS2-lineage English TTS models of about 25-80 MB with eight voices, positioned as a CPU-only, no-GPU alternative to Kokoro.
- **Good at:** Very small download, installs with pip, works in WebGPU demos and on weak CPUs.
- **Weak at:** English only; voices judged more robotic than Kokoro; number handling and long input had early rough edges.
- **What people say:** In the original Show HN, some found it clear for its size while others called the voices artificial and grating; one user measured about 5x real-time on an i9 laptop and about 1x on a Celeron; the developers said it was an early preview trained on a fraction of their data.
- **Links:** [Hugging Face](https://huggingface.co/KittenML/kitten-tts-mini-0.8) · [Repo](https://github.com/KittenML/KittenTTS)
- **Discussion:** [1](https://hn.svelte.dev/item/44807868)
- **Popularity:** 17,159 GitHub stars · 164 Hugging Face likes · 81,113 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47447994)

### Kitten TTS 2 pico / nano / mini

**neural-model** · by KittenML · 7.2M per language (pico); nano and mini larger params · needs about 20 MB of memory (estimate) · runs on cpu, browser, phone · licence: Apache-2.0 (pico card); check each variant · released 2026-11 · active

- **What it does:** The second Kitten generation split into pico (8 languages, 30 voices, int8 about 8 MB or int4 about 4 MB per language), nano and mini ONNX models; the pico card shows no PyTorch needed.
- **Good at:** Multilingual speech in single-digit megabytes per language on CPU.
- **Weak at:** Early multilingual defects: a noisy lead-in on German, spurious leading phonemes on French and Spanish voices; text normaliser is English-tuned.
- **What people say:** Open issues ask for more languages (Indonesian, Estonian, Danish voice), fine-tuning guidance and report the leading-noise bugs.
- **Links:** [Hugging Face](https://huggingface.co/KittenML/kitten-tts-2-pico) · [Repo](https://github.com/KittenML/KittenTTS)
- **Discussion:** [1](https://github.com/KittenML/KittenTTS/issues)
- **Popularity:** 17,159 GitHub stars · 22 Hugging Face likes · 6,974 recent downloads · licence on record: apache-2.0

### KittenTTS 2 (1.7B voice-cloning model)

**neural-model** · by KittenML (Stellon Labs) · 1.7B params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: Stellon Labs Community License (free commercial use ends at a revenue cap per one review; read it first) · released 2026-09 · active

- **What it does:** A speech language model that writes codec tokens, clones a voice from 5-30 seconds of audio, ships 115 voices in 16 languages and supports emotion tags and vocal events.
- **Good at:** Expressive multilingual output with cloning from the same family as the tiny models.
- **Weak at:** Not tiny: reviews note the CPU path can be slower than real time and needs several GB; the licence is not open-source in the usual sense.
- **Research note (no link, unverified):** A review headline is that 'KittenTTS 2 got bigger and more complicated'; commentators flag the licence terms and that real-time CPU claims depend on the separate C++ port.
- **Links:** [Hugging Face](https://huggingface.co/KittenML/kitten-tts-2)
- **Popularity:** 230 Hugging Face likes · 81,119 recent downloads · licence on record: other

### Kokoro-82M

**neural-model** · by hexgrad · 82M params · needs about 0.35 GB of memory (estimate) · runs on cpu, nvidia, apple, browser, phone · licence: Apache-2.0 · released 2025-01 · active

- **What it does:** A StyleTTS2-based open-weight TTS with 54 preset voices across 8 languages in v1.0; very widely repackaged (ONNX, MLX, GGUF, WebGPU, sherpa-onnx).
- **Good at:** Natural-sounding English at a size that runs faster than real time on a laptop CPU; the default recommendation for small local voices; permissive licence.
- **Weak at:** No voice cloning; fixed preset voices; long pauses between unpunctuated words and some pronunciation quirks; non-English voices are fewer and thinner.
- **What people say:** Hacker News commenters name it the closest peer to tiny newcomers and say Kitten sounds worse. Its tracker is dominated by licence questions about specific voices (commercial use of a Mandarin voice, Japanese voice attribution, redistributing narration), requests for new languages, Apple-Silicon and NPU ports, and a report that the duration predictor overshoots word ends.
- **Links:** [Hugging Face](https://huggingface.co/hexgrad/Kokoro-82M) · [Repo](https://github.com/hexgrad/kokoro)
- **Family** (as declared on Hugging Face): fine-tuned from [yl4579/StyleTTS2-LJSpeech](https://huggingface.co/yl4579/StyleTTS2-LJSpeech); others here built on it: [MediaPipe Text-to-Speech (Kokoro-82M, PocketTTS, Phonon-31M)](../ecosystems-hubs-catalogs/mediapipe-task-bundles.md#mediapipe-text-to-speech-kokoro-82m-pockettts-phonon-31m), [Kokoro-82M ONNX (Transformers.js)](../ecosystems-hubs-catalogs/browser-runtimes-webllm-transformers-js-litert-lm.md#kokoro-82m-onnx-transformersjs)
- **Discussion:** [1](https://github.com/hexgrad/kokoro/issues) · [2](https://hn.svelte.dev/item/44807868)
- **Popularity:** 10,542 GitHub stars · 7,397 Hugging Face likes · 13,923,369 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50683909) · [2](https://news.ycombinator.com/item?id=50605244) · [3](https://news.ycombinator.com/item?id=50233586) · [4](https://news.ycombinator.com/item?id=50169984)

### Matcha-TTS

**neural-model** · by Shivam Mehta (KTH) · about 18M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: MIT · released 2023-09 · maintained

- **What it does:** A non-autoregressive TTS using conditional flow matching that can synthesise in very few ODE steps and exports to ONNX; supported in sherpa-onnx.
- **Good at:** Fast, small, open, with a clean research codebase and ONNX export.
- **Weak at:** Older now; fewer maintained voices than Piper or Kokoro.
- **What people say:** One user asked whether it handles mixed-language text without spelling words out, and reported the Hugging Face demo as broken. Another asked whether phoneme durations could be controlled for singing.
- **Links:** [Repo](https://github.com/shivammehta25/Matcha-TTS)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48363624) · [2](https://github.com/shivammehta25/Matcha-TTS/issues/39)
- **Popularity:** 1,375 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “We propose 🍵 Matcha-TTS, a new approach to non-autoregressive neural TTS, that uses conditional flow matching (similar to rectified flows) to speed up ODE-based speech synthesis.” [source](https://github.com/shivammehta25/Matcha-TTS)

### MeloTTS

**neural-model** · by MIT and MyShell.ai · unknown params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024-02 · maintained

- **What it does:** Multilingual TTS (English accents, Spanish, French, Chinese with English mixing, Japanese, Korean) that the repo says is fast enough for CPU real-time inference.
- **Good at:** Chinese-English mixing and several English accents with a permissive licence.
- **Weak at:** Large backlog (200+ open issues); newer small models have overtaken it on naturalness.
- **What people say:** Users have built Docker stacks around it for Whisper plus Llama voice assistants, and one says it works fine for their use case. Another commenter moved to a newer TTS tool they found faster and higher quality than MeloTTS.
- **Links:** [Repo](https://github.com/myshell-ai/MeloTTS)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40870160) · [2](https://news.ycombinator.com/item?id=40749183) · [3](https://news.ycombinator.com/item?id=45408904)
- **Popularity:** 7,740 GitHub stars · licence on record: MIT
- **When to use it, from the project's page** (picked by a model, not rewritten): “The Chinese speaker supports mixed Chinese and English.” [source](https://github.com/myshell-ai/MeloTTS)

### Mithi Tiny

**neural-model** · by Oomni · 13.2M params · needs about 50 MB of memory (estimate) · runs on cpu, phone, browser, mcu, apple, nvidia, amd · licence: Apache-2.0 · released 2026-11-28 · active

- **What it does:** Turns text into speech in 11 Indian languages plus English, with two voices (male Satvik and female Charvi), outputting 24 kHz mono audio. Runs fully on device.
- **Good at:** Very small size, works on phones, laptops, small boards and in a web browser, covers many Indian languages in one model, free for commercial use.
- **Weak at:** Flatter intonation and emotion than natural speech, some rare names and loanwords mispronounced, numbers and dates only as well as its text normaliser handles them, no published evaluation yet.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/Oomni/mithi-tiny)
- **Popularity:** 11 Hugging Face likes · 194 recent downloads · licence on record: apache-2.0

### Moonshine Voice TTS (including RP2350 neural diphone)

**neural-model** · by Moonshine AI · needs about 2 MB of memory (estimate) · runs on cpu, mcu, phone, browser · licence: MIT · released 2026 · active

- **What it does:** TTS in the Moonshine voice toolkit covering 16 languages, plus a neural diphone voice of about 1.8 MiB flash and 340 KiB SRAM that runs on a Raspberry Pi RP2350 microcontroller.
- **Good at:** The smallest neural-flavoured TTS with an MIT licence, on the same runtime as the recogniser.
- **Weak at:** Diphone voice is intelligible rather than natural; a recent bug report says TTS.say() does not work.
- **What people say:** Tracker shows a TTS.say() bug report next to the STT issues.
- **Links:** [Hugging Face](https://huggingface.co/moonshine-ai/moonshine-voice-assets) · [Repo](https://github.com/moonshine-ai/moonshine)
- **Discussion:** [1](https://github.com/moonshine-ai/moonshine/issues)
- **Popularity:** 11,660 GitHub stars · 2 Hugging Face likes · licence on record: other
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48964204)

### NeuTTS Air / Nano / 2E

**neural-model** · by Neuphonic · about 360M Air language model plus codec (the Hub counts about 750M for the Air repo), about 120M Nano and 2E params · needs about 0.4 GB of memory (estimate) · runs on cpu, phone, apple · licence: Air Apache-2.0; Nano and 2E NeuTTS Open License 1.0 (gated) · released 2025-09 · active

- **What it does:** Small language-model TTS with a 50 Hz NeuCodec that clones a voice from as little as 3 seconds of audio; Q4/Q8 GGUF builds are aimed at phones, with Nano variants in French, German and Spanish and 2E adding six emotions.
- **Good at:** On-device voice cloning at phone-class cost; outputs are watermarked by default.
- **Weak at:** Streaming is GGUF-only; Nano licence is custom; weights are gated on the Hub; English is the only language for Air.
- **What people say:** One user could not get it running on a 16 GB Arch laptop or a Debian server, reporting out-of-memory crashes after hours of debugging. Others asked for training code and whether it supports Chinese, which gave issues in their testing.
- **Links:** [Hugging Face](https://huggingface.co/neuphonic/neutts-air) · [Repo](https://github.com/neuphonic/neutts)
- **Discussion:** [1](https://github.com/neuphonic/neutts/issues/16) · [2](https://github.com/neuphonic/neutts/issues/7) · [3](https://github.com/neuphonic/neutts/issues/8)
- **Popularity:** 6,348 GitHub stars · 914 Hugging Face likes · 3,111 recent downloads · licence on record: apache-2.0

### OpenAudio S1-mini (Fish Speech)

**neural-model** · by Fish Audio · about 0.5B params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: CC-BY-NC-SA-4.0 (non-commercial; gated download) · released 2025-05 · maintained

- **What it does:** The open mini version of Fish Audio's expressive multilingual TTS with emotion tags and cloning.
- **Good at:** Expressive, multilingual, with strong Chinese and English.
- **Weak at:** Non-commercial share-alike licence; the larger S1 is not open.
- **Research note (no link, unverified):** About 830 likes.
- **Links:** [Hugging Face](https://huggingface.co/fishaudio/openaudio-s1-mini)
- **Popularity:** 833 Hugging Face likes · 2,371 recent downloads · licence on record: cc-by-nc-sa-4.0

### Orpheus TTS 3B

**neural-model** · by Canopy Labs · 3.8B (Hub count) params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 (gated download on the Hub) · released 2025-03 · maintained

- **What it does:** A Llama-3-based speech language model that produces SNAC codec tokens, with emotion and laughter tags and zero-shot voice cloning; community Q4 GGUF builds run under llama.cpp and LM Studio.
- **Good at:** Very expressive, conversational-sounding output; runs on a consumer GPU or in a quantised GGUF.
- **Weak at:** Not tiny and slow on CPU; mostly English; needs a codec decoder alongside the language model.
- **What people say:** The launch thread was enthusiastic (people want a self-hosted voice-mode stack and asked whether it can run on a Raspberry Pi or phone); one commenter shared a Q4_K_M GGUF with llama-server flags, and another found the British voice unconvincing.
- **Links:** [Hugging Face](https://huggingface.co/canopylabs/orpheus-3b-0.1-ft)
- **Family** (as declared on Hugging Face): fine-tuned from [canopylabs/orpheus-3b-0.1-pretrained](https://huggingface.co/canopylabs/orpheus-3b-0.1-pretrained); others here built on it: [Orpheus TTS 3B](../speech-audio/text-to-speech.md#orpheus-tts-3b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43417894)
- **Popularity:** 772 Hugging Face likes · 31,747 recent downloads · licence on record: apache-2.0

### Phonon (31M English, 40M multilingual)

**neural-model** · by Gradium · 31M (English; the Hub counts about 41M parameters including extras); 40M (fr, de, es, pt and multilingual) params · needs about 0.1 GB of memory (estimate) · runs on cpu, browser, phone, apple · licence: Apache-2.0 for 31M English; CC BY-NC 4.0 for the 40M models · released 2026-10 · active

- **What it does:** Streaming flow-matching TTS built on Pocket TTS and the Mimi codec, shipped as 64-75 MB 8-bit GGUF files with runtimes for Python, browser and a standalone binary.
- **Good at:** Smallest streaming codec-based TTS with a browser runtime; English model is permissively licensed.
- **Weak at:** The better-covered 40M models are non-commercial; very new.
- **Research note (no link, unverified):** Hub downloads for the English 31M card are already in the hundreds of thousands.
- **Links:** [Hugging Face](https://huggingface.co/gradium/phonon-31m-en) · [Repo](https://github.com/gradium-ai/xn-ptts)
- **Popularity:** 557 GitHub stars · 190 Hugging Face likes · 406,825 recent downloads · licence on record: apache-2.0

### Piper

**neural-model** · by Open Home Foundation (originally Rhasspy) · about 5-30M per voice params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser, mcu · licence: GPL-3.0 (engine); individual voices carry their own licences · released 2023 · maintained

- **What it does:** A fast local VITS-based neural TTS that bundles espeak-ng for phonemisation; voices are small ONNX files in dozens of languages and it is what Home Assistant, NVDA, LocalAI and Open Voice OS use.
- **Good at:** Speed, tiny footprint, hundreds of voices and languages, simple install, runs on a Raspberry Pi.
- **Weak at:** Voices sound flatter than Kokoro-class models; no cloning; the engine is GPL; the Open Home Foundation is publicly looking for new maintainers.
- **What people say:** Recommended on Hacker News as easier to install and having far more voices than newer tiny models; the repo shows 38 open issues and the foundation's call for maintainers.
- **Links:** [Hugging Face](https://huggingface.co/rhasspy/piper-voices) · [Repo](https://github.com/OHF-Voice/piper1-gpl)
- **Discussion:** [1](https://hn.svelte.dev/item/44807868)
- **Popularity:** 6,500 GitHub stars · 946 Hugging Face likes · licence on record: mit

### Pocket TTS

**neural-model** · by Kyutai · 100M params · needs about 0.5 GB of memory (estimate) · runs on cpu, apple, browser · licence: CC-BY-4.0 (gated model; prohibited-use terms) · released 2025-12 · active

- **What it does:** A CPU-first streaming TTS using the Mimi codec with voice cloning, six languages, about 200 ms to first audio and two CPU cores; training code was released in August 2026.
- **Good at:** Low-latency streaming and voice cloning on CPU with no GPU or API; in-browser ports; arbitrarily long input.
- **Weak at:** Gated download with acceptable-use terms; a review says it trails larger GPU models and Kokoro on speed and language count; the Rust server drops sounds around numbers and smart quotes.
- **What people say:** Open issues ask for a GUI, an Android build, commercial-use clarity for the bundled voices and a Unix-socket server; an independent review calls it impressive for a 100M CPU model but not versus larger GPU models.
- **Links:** [Hugging Face](https://huggingface.co/kyutai/pocket-tts-without-voice-cloning) · [Repo](https://github.com/kyutai-labs/pocket-tts)
- **Discussion:** [1](https://github.com/kyutai-labs/pocket-tts/issues)
- **Popularity:** 10,488 GitHub stars · 46 Hugging Face likes · 12,448 recent downloads · licence on record: cc-by-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “A lightweight text-to-speech (TTS) application designed to run efficiently on CPUs.” [source](https://huggingface.co/kyutai/pocket-tts-without-voice-cloning)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50169765) · [2](https://news.ycombinator.com/item?id=50169419)

### Qwen3-TTS 12Hz 0.6B

**neural-model** · by Qwen (Alibaba) · 0.6B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** Streaming multilingual TTS with 3-second voice cloning and description-based voice control in ten languages; 0.6B Base and CustomVoice checkpoints plus 1.7B siblings; community GGUF conversions exist.
- **Good at:** Permissive licence, cloning and voice design at a size a laptop can run.
- **Weak at:** Not tiny; GGUF/CPU speed depends on the community port.
- **What people say:** Commenters show voice cloning with the 0.6B Base checkpoint through mlx-audio, using a short reference clip and its transcript. Others point to the Hugging Face model card for code examples.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base) · [Paper](https://huggingface.co/papers/2601.15621)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46737659) · [2](https://news.ycombinator.com/item?id=46737462) · [3](https://news.ycombinator.com/item?id=46721761)
- **Popularity:** 372 Hugging Face likes · 922,395 recent downloads · licence on record: apache-2.0

### Reverb-TTS

**neural-model** · by Software Mansion AI Labs · 297M params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, npu · licence: CC-BY-NC-4.0 (non-commercial) · released 2026-11 · active

- **What it does:** A pruned and re-trained OmniVoice derivative (28 layers cut to 24) for zero-shot voice cloning in seven languages, with int8/int4 weights and ExecuTorch programs for Apple GPUs, Android Vulkan and Qualcomm NPUs.
- **Good at:** A phone-targeted cloning model with ready on-device export paths.
- **Weak at:** Non-commercial licence; masked-diffusion decoding is heavier than the tiny models.
- **Research note (no link, unverified):** Brand new; the card is vendor-written.
- **Links:** [Hugging Face](https://huggingface.co/software-mansion/Reverb-TTS) · [Repo](https://github.com/software-mansion-labs/Reverb-TTS)
- **Family** (as declared on Hugging Face): fine-tuned from [OmniVoice](../long-tail-domains/ebook-to-audiobook.md#omnivoice)
- **Popularity:** 112 GitHub stars · 130 Hugging Face likes · 14,547 recent downloads · licence on record: cc-by-nc-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Reverb is a text-to-speech model designed for high-quality voice-cloning.” [source](https://huggingface.co/software-mansion/Reverb-TTS)

### Sesame CSM-1B

**neural-model** · by Sesame · 1.55B params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 (gated download) · released 2025-03 · maintained

- **What it does:** A conversational speech model that generates Mimi codec audio from text plus conversation context, with a Llama backbone.
- **Good at:** Context-aware, natural prosody; permissive licence.
- **Weak at:** The public weights are the base model without the demo's fine-tuning; mainly English; heavier than the tiny TTS group.
- **What people say:** Both comments on CSM-1B criticise the voice as flat and tired-sounding, with one saying it sounds trained on stoned people when compared with other TTS output.
- **Links:** [Hugging Face](https://huggingface.co/sesame/csm-1b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43758257) · [2](https://news.ycombinator.com/item?id=43754670)
- **Popularity:** 2,518 Hugging Face likes · 5,210 recent downloads · licence on record: apache-2.0

### Soprano-80M

**neural-model** · by ekwek (community) · 80M params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2025-12 · active

- **What it does:** An 80M-parameter English TTS aimed at very fast generation on consumer GPUs and CPUs.
- **Good at:** Small and permissively licensed, with high speed claims from the author.
- **Weak at:** English only; very small community; speed claims are the author's own.
- **Research note (no link, unverified):** Over 300 likes but only a few hundred downloads when read.
- **Links:** [Hugging Face](https://huggingface.co/ekwek/Soprano-80M)
- **Popularity:** 302 Hugging Face likes · 144 recent downloads · licence on record: apache-2.0

### Supertonic 3

**neural-model** · by Supertone · about 66M-99M (sources differ) params · needs about 0.3 GB of memory (estimate) · runs on cpu, apple, browser, phone · licence: OpenRAIL-family licence (use restrictions); check LICENSE · released 2026-04 · maintained

- **What it does:** An ONNX Runtime TTS with 31 languages, fixed preset voices, simple tags such as laugh, breath and sigh and Python, C++ and mobile SDKs; custom voice styles are sold separately.
- **Good at:** Broad language coverage at tiny size, fast CPU synthesis, stable reading with fewer repeat/skip failures than version 2.
- **Weak at:** No voice cloning in the open weights; the main GitHub repository is read-only/archived with the HF org moved to an archive namespace; licence is not permissive-OSS.
- **What people say:** Issues list requests for Malay and accents, voice lists, streaming on Android, IPA input, and a C++/GGML port that claims large speedups on a desktop GPU.
- **Links:** [Hugging Face](https://huggingface.co/Supertone/supertonic-3) · [Repo](https://github.com/supertone-inc/supertonic)
- **Discussion:** [1](https://github.com/supertone-inc/supertonic/issues)
- **Popularity:** 13,761 GitHub stars · 1,046 Hugging Face likes · 76,078 recent downloads · licence on record: openrail
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48962841) · [2](https://news.ycombinator.com/item?id=48830831) · [3](https://news.ycombinator.com/item?id=48830559)

### tiny-ava

**neural-model** · by mehdi-hf (community) · 8.2M (v2) params · needs about 40 MB of memory (estimate) · runs on cpu, browser, phone · licence: CC BY 4.0 · released 2026-11 · active

- **What it does:** A Persian (Farsi) plus English code-switching TTS built on the tiny-voca architecture with three voices and a 34 MB ONNX; an Android offline TalkBack app uses it.
- **Good at:** One of the few offline Persian voices that runs on a phone CPU.
- **Weak at:** Small voice set; Persian phoneme frontend is a separate model.
- **Research note (no link, unverified):** Shipped alongside an Android screen-reader app.
- **Links:** [Hugging Face](https://huggingface.co/mehdi-hf/tiny-ava) · [Repo](https://github.com/mallahyari/tiny-ava)
- **Popularity:** 183 GitHub stars · 33 Hugging Face likes · 699 recent downloads · licence on record: cc-by-4.0

### tiny-voca

**neural-model** · by n4ze3m (community) · 4.5M params · needs about 30 MB of memory (estimate) · runs on cpu, browser, phone · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** A 4.5M-parameter English TTS (two American voices, 24 kHz) trained from scratch on about 18 hours of synthetic speech; ONNX file about 21 MB, runs in a browser or phone.
- **Good at:** Extreme size with a source-filter generator that runs much faster than real time on four CPU threads; fully open training code and data.
- **Weak at:** Only two voices, English, trained on synthetic data so quality has a ceiling; needs its own phonemiser.
- **What people say:** One developer made CopySpeech with it as the default voice and said it starts speaking very quickly after a warm start. A contributor added an Arabic speech pipeline to the project.
- **Links:** [Hugging Face](https://huggingface.co/n4ze3m/tiny-voca) · [Repo](https://github.com/n4ze3m/tiny-voca)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50554233) · [2](https://github.com/n4ze3m/tiny-voca/pull/3)
- **Popularity:** 975 GitHub stars · 312 Hugging Face likes · 26,128 recent downloads · licence on record: apache-2.0

### tiny-voca-arabic-code-switching

**neural-model** · by oddadmix · 4.54M params · needs about 0.1 GB of memory (estimate) · runs on cpu, browser · licence: Apache-2.0 · released 2026-12 · active

- **What it does:** Text-to-speech for Modern Standard Arabic with English words mixed in, with two synthetic voices (male and female). Runs from PyTorch or as an ONNX graph with Python text front end.
- **Good at:** Reading Arabic sentences with embedded English terms such as tech and work words, with the Arabic article attached to English words; small enough for CPU use.
- **Weak at:** English is spoken with an Arabic accent; long all-English sentences are outside training; pauses run longer than in the recordings; the front end depends on a diacritizer that sometimes picks the wrong vowelling.
- **What people say:** One thread asks how it differs from tiny-voca-arabic v2.1. The reply says this version can mix English words into Arabic text.
- **Links:** [Hugging Face](https://huggingface.co/oddadmix/tiny-voca-arabic-code-switching)
- **Discussion:** [1](https://huggingface.co/oddadmix/tiny-voca-arabic-code-switching/discussions/1)

### VelvetVoice

**neural-model** · by YatharthS · unknown params · needs about 0.25 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-4.0 (model); Apache 2.0 (code) · released 2026-11 · active

- **What it does:** Lightweight text-to-speech built on a one-step flow-matching architecture. Supports voice cloning, preset voices, text-prompted voices (emotion, pitch, timbre, speed), streaming, and neural text normalization that turns symbols and formatting into natural speech.
- **Good at:** Very fast generation on both GPU and CPU, low memory use, voice cloning, and handling of messy text through built-in normalization.
- **Weak at:** The card gives no detailed quality or language coverage beyond English, and no formal limitations are listed.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/YatharthS/VelvetVoice)
- **Popularity:** 15 Hugging Face likes · 584 recent downloads · licence on record: cc-by-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “VelvetVoice is a lightweight, high-speed Text-to-Speech model built on a 1-step flow-matching architecture.” [source](https://huggingface.co/YatharthS/VelvetVoice)

### VibeVoice-Realtime 0.5B

**neural-model** · by Microsoft · about 0.5B (Hub counts 1.0B) params · needs about 2.5 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: MIT · released 2025-12 · active

- **What it does:** A streaming TTS from Microsoft built for long-form speech with low first-audio latency.
- **Good at:** Permissive MIT licence; real-time streaming from a roughly 0.5B model.
- **Weak at:** English-leaning; fixed preset voices rather than cloning in the public release.
- **Research note (no link, unverified):** About 81k downloads and 1,300 likes.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/VibeVoice-Realtime-0.5B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-0.5B](https://huggingface.co/Qwen/Qwen2.5-0.5B)
- **Popularity:** 1,318 Hugging Face likes · 81,923 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “VibeVoice-Realtime is a lightweight real‑time text-to-speech model supporting streaming text input and robust long-form speech generation.” [source](https://huggingface.co/microsoft/VibeVoice-Realtime-0.5B)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The model is currently intended for English speech only; other languages may produce unpredictable results.” [source](https://huggingface.co/microsoft/VibeVoice-Realtime-0.5B)

### VoxCPM 0.5B

**neural-model** · by OpenBMB · about 0.5B params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2025-09 · active

- **What it does:** A tokenizer-free TTS that models continuous speech directly, with context-aware prosody and zero-shot voice cloning, for English and Chinese.
- **Good at:** Strong cloning and natural prosody; Apache licence; very active repository.
- **Weak at:** GPU recommended; two languages.
- **What people say:** GitHub issues describe rough edges: Polish speech sometimes cuts off the last syllable of a word, CUDA inference failed with a 'operation not permitted' error on an NVIDIA L20, and the CLI rejected a --device flag from the tutorial. One user says a torchcodec problem disappears on a newer version, and others ask how to fine-tune a new language.
- **Links:** [Hugging Face](https://huggingface.co/openbmb/VoxCPM-0.5B) · [Repo](https://github.com/OpenBMB/VoxCPM)
- **Family** (as declared on Hugging Face): fine-tuned from [openbmb/MiniCPM4-0.5B](https://huggingface.co/openbmb/MiniCPM4-0.5B)
- **Discussion:** [1](https://github.com/OpenBMB/VoxCPM/issues/213) · [2](https://github.com/OpenBMB/VoxCPM/issues/125) · [3](https://github.com/OpenBMB/VoxCPM/issues/256) · [4](https://github.com/OpenBMB/VoxCPM/issues/123) · [5](https://github.com/OpenBMB/VoxCPM/issues/15)
- **Popularity:** 43,521 GitHub stars · 657 Hugging Face likes · 4,970 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Unlike mainstream approaches that convert speech to discrete tokens, VoxCPM uses an end-to-end diffusion autoregressive architecture that directly generates continuous speech representations from text.” [source](https://huggingface.co/openbmb/VoxCPM-0.5B)

### ZONOS3-Mini

**neural-model** · by Zyphra · 100M active params · needs about 5.6 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** A compact multilingual text-to-speech model with voice cloning, described by its maker as having 100 million active parameters. It ships as GGUF files for llama.cpp-style runners and as WebGPU shards for an in-browser build.
- **Good at:** Multilingual speech with voice cloning in a small active-parameter footprint. The maker documents CPU, CUDA, Metal, Vulkan and WebGPU paths, which makes it one of the few cloning-capable TTS models with a browser route.
- **Weak at:** The voice-cloning path needs a separate speaker encoder file of about 4 GB, which sets the footprint figure above. The maker's real-time claim for phones and laptops is the maker's own and has not been measured here.
- **What people say:** One thread reports that the model drops straight apostrophes, so contractions are read wrongly, and the maintainers plan a text-normalization fix. Users report uneven Urdu pronunciation even though Urdu is listed as supported, and ask for a fine-tuning recipe to add Persian, which the maintainers say is in progress.
- **Links:** [Hugging Face](https://huggingface.co/Zyphra/ZONOS3-Mini) · [Paper](https://arxiv.org/abs/2611.16525)
- **Discussion:** [1](https://huggingface.co/Zyphra/ZONOS3-Mini/discussions/4) · [2](https://huggingface.co/Zyphra/ZONOS3-Mini/discussions/3) · [3](https://huggingface.co/Zyphra/ZONOS3-Mini/discussions/2)
- **Popularity:** 477 Hugging Face likes · 286,488 recent downloads · licence on record: apache-2.0

### Bark (small)

**neural-model** · by Suno · about 0.4B (small) params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023-07 · stale

- **What it does:** A transformer text-to-audio model that can add laughs, music and non-speech sounds to speech.
- **Good at:** Expressive non-speech sounds; permissive licence.
- **Weak at:** Slow, unpredictable output, no active maintenance.
- **Research note (no link, unverified):** Still downloaded (about 20k for the small checkpoint) but mostly as a legacy reference.
- **Links:** [Hugging Face](https://huggingface.co/suno/bark-small)
- **Popularity:** 265 Hugging Face likes · 21,739 recent downloads · licence on record: mit

### OuteTTS 0.3 500M

**neural-model** · by OuteAI · 0.5B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-SA-4.0 (share-alike) · released 2025-01 · stale

- **What it does:** A small language-model TTS that writes audio tokens and runs under llama.cpp, with voice cloning.
- **Good at:** Runs through llama.cpp GGUF on CPU.
- **Weak at:** Share-alike licence; quality below Kokoro-class models; little activity.
- **Research note (no link, unverified):** Very few downloads (about 1k).
- **Links:** [Hugging Face](https://huggingface.co/OuteAI/OuteTTS-0.3-500M)
- **Popularity:** 36 Hugging Face likes · 1,157 recent downloads · licence on record: cc-by-sa-4.0

### Parler-TTS Mini v1

**neural-model** · by Hugging Face · 0.88B params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2024-06 · stale

- **What it does:** A TTS you steer with a plain-language description of the voice ("slow female voice, close microphone") instead of a reference clip.
- **Good at:** Fully open data and code; controllable style by text.
- **Weak at:** Slower and less natural than newer small models; less maintained.
- **Research note (no link, unverified):** About 29k downloads; used mostly as a reference design.
- **Links:** [Hugging Face](https://huggingface.co/parler-tts/parler-tts-mini-v1)
- **Popularity:** 153 Hugging Face likes · 29,299 recent downloads · licence on record: apache-2.0

### XTTS-v2

**neural-model** · by Coqui · about 470M params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Coqui Public Model License (non-commercial) · released 2023-11 · superseded

- **What it does:** A multilingual voice-cloning TTS from the now-defunct Coqui; still one of the most downloaded TTS models on the Hub.
- **Good at:** Cloning with 17 languages.
- **Weak at:** Non-commercial licence, company wound down, replaced by newer open models.
- **Research note (no link, unverified):** Millions of downloads but legacy; people now point to Kokoro, Chatterbox and Qwen3-TTS instead.
- **Links:** [Hugging Face](https://huggingface.co/coqui/XTTS-v2)
- **Popularity:** 3,901 Hugging Face likes · 4,470,275 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “ⓍTTS is a Voice generation model that lets you clone voices into different languages by using just a quick 6-second audio clip.” [source](https://huggingface.co/coqui/XTTS-v2)

## Where to watch

- KittenML and gradium on Hugging Face
- github.com/kyutai-labs/pocket-tts
- github.com/OHF-Voice/piper1-gpl
- hexgrad/kokoro
- sherpa-onnx TTS model list
- Open TTS leaderboard on Hugging Face
- r/LocalLLaMA and r/selfhosted TTS threads
