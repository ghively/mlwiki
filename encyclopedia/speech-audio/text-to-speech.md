# Text-to-speech

*Family: [Speech & audio](README.md) · 28 entries · maturity: moving-fast · researched 2026-12-10*

Turns written text into spoken audio on local hardware.

**Uses:** audiobooks and article narration; voice assistants and smart-home replies; accessibility readers; game and app voices; ESP32 and Raspberry Pi talkers

## State of play

Small TTS has exploded in 2026. Kokoro-82M remains the most downloaded open TTS model and the default recommendation for CPU narration, but the frontier of tiny models has moved: Kyutai's Pocket TTS (100M, CPU real-time, with cloning), Gradium's Phonon (31M English, Apache-2.0), KittenTTS (7M-82M, under 25 MB for the smallest), Supertonic 3, NVIDIA Magpie 357M, and microcontroller-scale models like sanoTTS (about 200k parameters on an ESP32-S3) and tiny-voca (4.5M). Piper lives on as piper1-gpl under the Open Home Foundation (GPL-3.0) after the original repo was archived, and remains the Home Assistant default. People still complain about numbers, abbreviations and acronyms, skipped phrases on long text, and cartoonish voices at the smallest sizes. Many strong models are non-commercial, so licence checking is part of choosing. The small end is crowded: Kokoro, Soprano 1.1, Pocket TTS, KittenTTS and Piper cover CPU use, while local-TTS roundups in 2026 say the common pattern is to stack a fast model for pipelines and a larger one for premium output. Several well-known roundups are SEO blogs and disagree; treat their rankings as leads. Big recent releases such as Fish Audio drama-3 (about 36B) do not fit 16 GB and are left out.

## What's still missing

No small open TTS combines natural prosody, clean number and acronym reading, multilingual coverage and a permissive licence; microcontroller voices are still robotic; reliable long-text handling in sub-200M models is unsolved.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [eSpeak NG](#espeak-ng) | classical-method | 10 MB | ≤16 GB | cpu, phone, mcu | GPL-3.0 | active |
| [Indic Parler-TTS](#indic-parler-tts) | neural-model | 3 GB | ≤16 GB | nvidia, cpu | gated; check card | maintained |
| [KaniTTS 2](#kanitts-2) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu | LFM 1.0 licence (other) | active |
| [KittenTTS](#kittentts) | neural-model | 50 MB | ≤16 GB | cpu, browser, phone | Apache-2.0 for the small models | active |
| [Kokoro-82M](#kokoro-82m) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, phone, browser | Apache-2.0 | maintained |
| [Magpie TTS Multilingual 357M](#magpie-tts-multilingual-357m) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu | NVIDIA Open Model License (commercial use allowed) | maintained |
| [Matcha-TTS](#matcha-tts) | neural-model | 0.3 GB | ≤16 GB | cpu, phone, browser | MIT | maintained |
| [MeloTTS](#melotts) | neural-model | 0.5 GB | ≤16 GB | cpu, apple | MIT | maintained |
| [NeuTTS Air](#neutts-air) | neural-model | 1.8 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [Phonon 31M English](#phonon-31m-english) | neural-model | 0.1 GB | ≤16 GB | cpu, browser, phone | Apache-2.0 | active |
| [Phonon 40M multilingual](#phonon-40m-multilingual) | neural-model | 0.15 GB | ≤16 GB | cpu, browser, phone | CC-BY-NC-4.0 (non-commercial, gated) | active |
| [Piper (piper1-gpl)](#piper-piper1-gpl) | library | 0.2 GB | ≤16 GB | cpu, phone | GPL-3.0 (voice licences vary) | active |
| [Pocket TTS](#pocket-tts) | neural-model | 1 GB | ≤16 GB | cpu, apple, browser | MIT code; CC-BY-4.0 weights (gated on Hugging Face) with a prohibited-uses list | active |
| [sanoTTS](#sanotts) | neural-model | 10 MB | ≤16 GB | mcu, cpu, browser | GPL-3.0 | active |
| [Soprano 1.1 80M](#soprano-11-80m) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Spero-1](#spero-1) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [tiny-voca](#tiny-voca) | neural-model | 50 MB | ≤16 GB | cpu, phone, browser | Apache-2.0 | active |
| [VibeVoice-7B (bf16)](#vibevoice-7b-bf16) | neural-model | 19 GB | 32 GB class | nvidia | MIT | maintained |
| [VibeVoice-Realtime-0.5B](#vibevoice-realtime-05b) | neural-model | 3 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [VieNeu-TTS](#vieneu-tts) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | see card | active |
| [Voxtral 4B TTS](#voxtral-4b-tts) | neural-model | 9 GB | ≤16 GB | nvidia, cpu | CC-BY-NC-4.0 (non-commercial) | active |
| [Bark](#bark) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | MIT | stale |
| [Dia 1.6B](#dia-16b) | neural-model | 6 GB | ≤16 GB | nvidia | Apache-2.0 | stale |
| [Meta MMS-TTS](#meta-mms-tts) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia | CC-BY-NC-4.0 (non-commercial) | stale |
| [Orpheus TTS 3B](#orpheus-tts-3b) | neural-model | 3 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | stale |
| [SpeechT5 TTS](#speecht5-tts) | neural-model | 0.7 GB | ≤16 GB | cpu, nvidia | MIT | superseded |
| [StyleTTS 2](#styletts-2) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | MIT with conditions | stale |
| [Supertonic 3](#supertonic-3) | neural-model | 0.3 GB | ≤16 GB | cpu, browser, phone | OpenRAIL-M | stale |

## Entries

### eSpeak NG

**classical-method** · by espeak-ng community · needs about 10 MB of memory (estimate) · runs on cpu, phone, mcu · licence: GPL-3.0 · released 2015 · active

- **What it does:** A formant speech synthesizer for 100+ languages whose phonemizer is also reused by neural TTS systems such as Kokoro and Piper.
- **Good at:** Instant, tiny, many-language robotic speech and pronunciation (phoneme) conversion.
- **Weak at:** Clearly synthetic voice.
- **What people say:** Moonshine Micro's voice reuses espeak's pronunciation component and commenters compared its sound to DECtalk and SAM.
- **Links:** [Repo](https://github.com/espeak-ng/espeak-ng)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48911793)
- **Popularity:** 7,078 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47778520) · [2](https://github.com/espeak-ng/espeak-ng/issues/825) · [3](https://github.com/espeak-ng/espeak-ng/issues/1009) · [4](https://github.com/espeak-ng/espeak-ng/issues/1270)

### Indic Parler-TTS

**neural-model** · by AI4Bharat · about 0.9B params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: gated; check card · released 2024 · maintained

- **What it does:** A prompt-controlled TTS for 21 Indian languages where a text description sets voice and style.
- **Good at:** Indian-language TTS with voice description control.
- **Weak at:** Gated; heavier than Kokoro-class models.
- **Research note (no link, unverified):** 208k downloads.
- **Links:** [Hugging Face](https://huggingface.co/ai4bharat/indic-parler-tts)
- **Popularity:** 699 Hugging Face likes · 204,585 recent downloads · licence on record: apache-2.0

### KaniTTS 2

**neural-model** · by nineninesix · 0.4B params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu · licence: LFM 1.0 licence (other) · released 2026-02 · active

- **What it does:** A 400M LLM-plus-FSQ-codec English TTS with frame-level position encodings tuned for realtime conversation; Portuguese and other language variants exist.
- **Good at:** Low latency for voice agents; small enough for a laptop GPU.
- **Weak at:** Custom licence needs reading for commercial use; English-first.
- **Research note (no link, unverified):** Appears in 2026 local-TTS roundups as an emerging small option.
- **Links:** [Hugging Face](https://huggingface.co/nineninesix/kani-tts-2-en)
- **Family** (as declared on Hugging Face): fine-tuned from [nineninesix/kani-tts-2-pt](https://huggingface.co/nineninesix/kani-tts-2-pt)
- **Popularity:** 183 Hugging Face likes · 718 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “KaniTTS2 uses a two-stage pipeline combining a LLM with an FSQ audio codec.” [source](https://huggingface.co/nineninesix/kani-tts-2-en)

### KittenTTS

**neural-model** · by KittenML · 7M-82M params · needs about 50 MB of memory (estimate) · runs on cpu, browser, phone · licence: Apache-2.0 for the small models · released 2025-08 · active

- **What it does:** Ultra-small ONNX TTS models (the March 2026 set is 80M, 40M and 14M; Kitten TTS 2 adds Mini 82M in 16 languages plus Nano 17M and Pico 7M), with the smallest under 25 MB.
- **Good at:** Local TTS on a Raspberry Pi or in a browser with a tiny download.
- **Weak at:** Cartoonish voices; numbers and abbreviations garbled; no expressive tags in the first release; heavy Python dependencies for the package.
- **What people say:** The 561-point HN thread called the quality amazing for 25 MB but many said all but one voice was unusable in business, numbers had to be written out as words, and one user got about 1.5x real-time on an i9-9700 CPU.
- **Links:** [Hugging Face](https://huggingface.co/KittenML/kitten-tts-mini-0.8) · [Repo](https://github.com/KittenML/KittenTTS)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47441546) · [2](https://vdf.ai/blog/best-local-tts-models/)
- **Popularity:** 17,159 GitHub stars · 164 Hugging Face likes · 81,113 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/KittenML/KittenTTS/issues/40) · [2](https://github.com/KittenML/KittenTTS/issues/56) · [3](https://github.com/KittenML/KittenTTS/issues/17)

### Kokoro-82M

**neural-model** · by hexgrad · 82M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, browser · licence: Apache-2.0 · released 2025-01 · maintained

- **What it does:** A StyleTTS2-derived small TTS with 54 preset voices across about eight languages and no voice cloning.
- **Good at:** Fast, clear narration on a laptop CPU; huge ecosystem (ONNX, ExecuTorch, MLX, Jetson, browsers); the safe default.
- **Weak at:** Preset voices only; numbers, addresses and hedged phrases can sound off; non-English prosody sometimes poor; reference repo frozen since August 2025.
- **What people say:** Praised as phenomenal for audiobooks and as the TTS stage in local Home Assistant pipelines; critics say it and Piper sound off on numbers and conversational replies because they learned read speech, and one user found its Norwegian rhythm badly off.
- **Links:** [Hugging Face](https://huggingface.co/hexgrad/Kokoro-82M) · [Repo](https://github.com/hexgrad/kokoro)
- **Family** (as declared on Hugging Face): fine-tuned from [yl4579/StyleTTS2-LJSpeech](https://huggingface.co/yl4579/StyleTTS2-LJSpeech); others here built on it: [MediaPipe Text-to-Speech (Kokoro-82M, PocketTTS, Phonon-31M)](../ecosystems-hubs-catalogs/mediapipe-task-bundles.md#mediapipe-text-to-speech-kokoro-82m-pockettts-phonon-31m), [Kokoro-82M ONNX (Transformers.js)](../ecosystems-hubs-catalogs/browser-runtimes-webllm-transformers-js-litert-lm.md#kokoro-82m-onnx-transformersjs)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49817615) · [2](https://news.ycombinator.com/item?id=47398534) · [3](https://news.ycombinator.com/item?id=47441546) · [4](https://news.ycombinator.com/item?id=46628329)
- **Popularity:** 10,542 GitHub stars · 7,397 Hugging Face likes · 13,923,369 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50683909) · [2](https://news.ycombinator.com/item?id=50605244) · [3](https://news.ycombinator.com/item?id=50169984) · [4](https://news.ycombinator.com/item?id=50233586) · [5](https://github.com/hexgrad/kokoro/issues/232)

### Magpie TTS Multilingual 357M

**neural-model** · by NVIDIA · 357M params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu · licence: NVIDIA Open Model License (commercial use allowed) · released 2025-10 · maintained

- **What it does:** A small multilingual TTS with a handful of fixed speakers across about nine to twelve languages and GGUF builds.
- **Good at:** Commercially usable small multilingual voices.
- **Weak at:** No zero-shot cloning in this release; emotional speech is limited to NVIDIA's enterprise service; about 20-second cap per inference.
- **What people say:** A roundup rates it as small, multilingual and commercially usable but limited to fixed speakers.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/magpie_tts_multilingual_357m)
- **Discussion:** [1](https://pinggy.io/blog/best_open_source_self_hosted_text_to_speech_models/)
- **Popularity:** 249 Hugging Face likes · 15,662 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “The model adopts a transformer encoder–decoder architecture that autoregressively predicts discrete audio codec tokens, using multi-codebook prediction (typically 8 codebooks) with frame stacking (factor = 2) and a local transformer for fine-grained refinement of high-fidelity audio.” “At inference time, MagpieTTS supports batched synthesis of complete utterances as well as long-form generation of extended text via a sliding-window mechanism; the predicted codec tokens are then decoded into speech waveforms by a frozen pretrained audio codec model (NanoCodec).” [source](https://huggingface.co/nvidia/magpie_tts_multilingual_357m)
- **When to use it, from the project's page** (picked by a model, not rewritten): “MagpieTTS is for developers, researchers, and product teams building multilingual speech applications that need consistent speaker voices across 12 languages.” “Typical applications include cascade voice agents, audiobook and content narration, accessibility tools, dubbing and localization pipelines, and interactive media.” [source](https://huggingface.co/nvidia/magpie_tts_multilingual_357m)

### Matcha-TTS

**neural-model** · by Shivam Mehta et al. · ~18M params · needs about 0.3 GB of memory (estimate) · runs on cpu, phone, browser · licence: MIT · released 2023 · maintained

- **What it does:** A fast flow-matching acoustic model with few synthesis steps; ONNX and LiteRT builds make it a common choice for phones and sherpa-onnx.
- **Good at:** Tiny and quick; good quality for its size; many community language voices (Persian, Polish, Uzbek).
- **Weak at:** Needs a separate vocoder; single-speaker voices; no cloning.
- **Research note (no link, unverified):** Shows up in per-language community releases and in the Google LiteRT community hub.
- **Links:** [Hugging Face](https://huggingface.co/litert-community/Matcha-TTS)
- **Popularity:** 8 Hugging Face likes · 2,202 recent downloads · licence on record: mit

### MeloTTS

**neural-model** · by MyShell · ~0.1B params · needs about 0.5 GB of memory (estimate) · runs on cpu, apple · licence: MIT · released 2024-02 · maintained

- **What it does:** A VITS-style multilingual TTS (English accents, Spanish, French, Chinese, Japanese, Korean) fast enough for real-time CPU use.
- **Good at:** Real-time on CPU; MIT; easy API; multiple English accents.
- **Weak at:** No cloning; flatter prosody than the 2025-26 models; development slowed.
- **Research note (no link, unverified):** Used as a lightweight alternative to Piper; downloads remain over 100k a month.
- **Links:** [Hugging Face](https://huggingface.co/myshell-ai/MeloTTS-English)
- **Popularity:** 314 Hugging Face likes · 112,039 recent downloads · licence on record: mit

### NeuTTS Air

**neural-model** · by Neuphonic · 0.75B params · needs about 1.8 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2025-09 · active

- **What it does:** A small on-device text-to-speech speech language model built on a 0.5B LLM backbone, with voice cloning from a short reference clip. The model card links Q4 and Q8 GGUF builds.
- **Good at:** Compact size and a GGUF build for CPU-style local runtimes, so it can run in small embedded voice assistants.
- **Weak at:** The model card does not describe quality or coverage beyond English, so check the card before using other languages.
- **What people say:** One commenter found the demo impressive, noting it uses reference audio at inference time and that training code is mostly available. Another points out a 2048-token limit that covers both reference text and audio tokens.
- **Links:** [Hugging Face](https://huggingface.co/neuphonic/neutts-air)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45533144) · [2](https://news.ycombinator.com/item?id=45514009)
- **Popularity:** 914 Hugging Face likes · 3,111 recent downloads · licence on record: apache-2.0

### Phonon 31M English

**neural-model** · by Gradium · 31M-41M params · needs about 0.1 GB of memory (estimate) · runs on cpu, browser, phone · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** A streaming on-device English TTS whose quantised file is about 64 MB and which runs in Ollama and in the browser.
- **Good at:** Smallest good-sounding permissively licensed English streaming voice.
- **Weak at:** English only; no cloning in the open weights.
- **What people say:** Over 500k downloads and multiple WASM and speech-to-speech Spaces; quality comparisons come from the maker's blind tests.
- **Links:** [Hugging Face](https://huggingface.co/gradium/phonon-31m-en)
- **Discussion:** [1](https://vdf.ai/blog/best-local-tts-models/)
- **Popularity:** 190 Hugging Face likes · 406,825 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “It turns text into natural 24 kHz speech in English.” “A flow-matching transformer predicts audio latents from the text one 80 ms frame at a time, and the Mimi codec's decoder turns them into audio.” [source](https://huggingface.co/gradium/phonon-31m-en)

### Phonon 40M multilingual

**neural-model** · by Gradium · 50M params · needs about 0.15 GB of memory (estimate) · runs on cpu, browser, phone · licence: CC-BY-NC-4.0 (non-commercial, gated) · released 2026-10 · active

- **What it does:** The multilingual Phonon (English, French, German, Spanish, Portuguese) for on-device streaming.
- **Good at:** European languages in a tiny model.
- **Weak at:** Non-commercial and gated.
- **What people say:** Roundups flag the non-commercial licence as the catch.
- **Links:** [Hugging Face](https://huggingface.co/gradium/phonon-40m-multilingual)
- **Discussion:** [1](https://vdf.ai/blog/best-local-tts-models/)
- **Popularity:** 150 Hugging Face likes · 34,666 recent downloads · licence on record: cc-by-nc-4.0

### Piper (piper1-gpl)

**library** · by Open Home Foundation (community) · about 5M-80M per voice params · needs about 0.2 GB of memory (estimate) · runs on cpu, phone · licence: GPL-3.0 (voice licences vary) · released 2023 · active

- **What it does:** A fast local neural TTS engine with a large catalogue of voices and languages, installable with pip, and the standard Home Assistant voice via the Wyoming protocol.
- **Good at:** Quick on a Raspberry Pi or N100-class box; many languages; reliable daemon-style use.
- **Weak at:** Read-speech style that stumbles on numbers and addresses; the original rhasspy/piper repo is archived and the new one is GPL, and the foundation is seeking maintainers.
- **What people say:** Described as decent quality in seconds on Pi-class hardware and as the Home Assistant default, but users who want more natural, cloning voices move to XTTS-v2 or newer models.
- **Links:** [Repo](https://github.com/OHF-Voice/piper1-gpl)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47398534) · [2](https://news.ycombinator.com/item?id=44942731)
- **Popularity:** 6,500 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/OHF-Voice/piper1-gpl/issues/7) · [2](https://github.com/OHF-Voice/piper1-gpl/issues/81) · [3](https://github.com/OHF-Voice/piper1-gpl/issues/16)

### Pocket TTS

**neural-model** · by Kyutai · 100M (variants down to 1.9M) params · needs about 1 GB of memory (estimate) · runs on cpu, apple, browser · licence: MIT code; CC-BY-4.0 weights (gated on Hugging Face) with a prohibited-uses list · released 2026-01 · active

- **What it does:** A CPU-first TTS in English, French, German, Portuguese, Italian, Spanish and Dutch that clones a voice from a short WAV and starts audio in about 200 ms.
- **Good at:** Roughly 6x real-time on two cores of a MacBook Air M4 and 2x on a cloud 4-vCPU box, with cloning from a 9-second clip; Rust and WASM ports exist.
- **Weak at:** Skips or repeats phrases on long text (Kyutai suggests chunking); language switching glitches; no silence markup; default pip install pulls roughly 3 GB of CUDA wheels.
- **What people say:** The 635-point HN thread called the voices natural and the code high quality, but many found skipped sentences and said Kokoro is better for plain TTS while Pocket is stronger at cloning; the GitHub language-roadmap thread has users switching from Kokoro.
- **Links:** [Hugging Face](https://huggingface.co/kyutai/pocket-tts) · [Repo](https://github.com/kyutai-labs/pocket-tts) · [Paper](https://arxiv.org/abs/2509.06926) · [Home](https://kyutai.org/blog/2026-01-13-pocket-tts)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46628329) · [2](https://github.com/kyutai-labs/pocket-tts/issues/118)
- **Popularity:** 10,488 GitHub stars · 2,147 Hugging Face likes · 1,424 recent downloads · licence on record: cc-by-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “A lightweight text-to-speech (TTS) application designed to run efficiently on CPUs.” [source](https://github.com/kyutai-labs/pocket-tts)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50169765) · [2](https://news.ycombinator.com/item?id=50169419) · [3](https://github.com/kyutai-labs/pocket-tts/issues/1) · [4](https://github.com/kyutai-labs/pocket-tts/issues/30) · [5](https://github.com/kyutai-labs/pocket-tts/issues/74)

### sanoTTS

**neural-model** · by Ampixa · 0.1M-2.3M params · needs about 10 MB of memory (estimate) · runs on mcu, cpu, browser · licence: GPL-3.0 · released 2026-11 · active

- **What it does:** A family of microscopic Piper-distilled voices, including a roughly 200k-parameter English voice that runs real-time on an ESP32-S3 and covers 17 languages.
- **Good at:** Speech on a $3 microcontroller or in WASM with no cloud.
- **Weak at:** Robotic compared with larger models; GPL-3.0.
- **Research note (no link, unverified):** 1.6 million downloads suggest heavy use in embedded demos.
- **Links:** [Hugging Face](https://huggingface.co/ampixa/sanoTTS)
- **Popularity:** 90 Hugging Face likes · 559,535 recent downloads · licence on record: gpl-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49818772)

### Soprano 1.1 80M

**neural-model** · by ekwek (community) · 80M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** An 80M English TTS built for instant on-device output with an ultra-light decoder; version 1.1 cut hallucinated or skipped words sharply and Soprano-Factory lets you fine-tune.
- **Good at:** Very fast on CPU and GPU; small; Apache licence; trainable.
- **Weak at:** English only; single voice by default; less expressive than the 0.5B-1.7B models.
- **What people say:** A CPU benchmark roundup lists it at roughly seven times real time on CPU.
- **Links:** [Hugging Face](https://huggingface.co/ekwek/Soprano-1.1-80M) · [Repo](https://github.com/ekwek1/soprano)
- **Discussion:** [1](https://github.com/ekwek1/soprano)
- **Popularity:** 1,638 GitHub stars · 225 Hugging Face likes · 2,842 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46640959) · [2](https://github.com/ekwek1/soprano/pull/29) · [3](https://github.com/ekwek1/soprano/issues/2) · [4](https://github.com/ekwek1/soprano/issues/1) · [5](https://github.com/ekwek1/soprano/issues/55) · [6](https://github.com/ekwek1/soprano/issues/26)

### Spero-1

**neural-model** · by PatientDesk AI / Spero Voice Lab · 1.7B base with LoRA adapters params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2026-12 · active

- **What it does:** Generates English speech from text, with two voices (spero-f1 and spero-m1) and a streaming inference stack.
- **Good at:** Natural-sounding English narration, support calls, emails and numbers or dates in short prompts, with low latency streaming.
- **Weak at:** English only; training data and code are not released, and the card reports results mainly from its own samples and vendor claims.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/cloud0day3/spero-1)

### tiny-voca

**neural-model** · by n4ze3m (community) · 4.5M params · needs about 50 MB of memory (estimate) · runs on cpu, phone, browser · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** A from-scratch 4.5M-parameter English TTS with two voices, about 70x real-time on four CPU threads, trained on about 18 hours of synthetic speech; Arabic and Urdu variants exist.
- **Good at:** Tiny, fast English narration in the browser or on a phone; 21 MB ONNX.
- **Weak at:** Two voices; limited expressiveness.
- **Research note (no link, unverified):** 311 likes in weeks and community Arabic and Urdu forks, which suggests a hobbyist following.
- **Links:** [Hugging Face](https://huggingface.co/n4ze3m/tiny-voca)
- **Popularity:** 312 Hugging Face likes · 26,128 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Text is converted to phonemes with a stress value for each.” [source](https://huggingface.co/n4ze3m/tiny-voca)

### VibeVoice-7B (bf16)

**neural-model** · by Microsoft (community mirror vibevoice) · 9.3B params · needs about 19 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2025-09 · maintained

- **What it does:** Long-form, multi-speaker conversational speech synthesis (podcast-style) up to roughly an hour.
- **Good at:** Natural multi-speaker long-form dialogue.
- **Weak at:** Large for TTS; risk of misuse led to repo takedowns and mirrors; verify provenance.
- **What people say:** One thread asks whether this is an earlier, pre-update version, and a reply says it is the same model. Another reports background noise and occasional music in generated speech, with both the community voices and custom voices.
- **Links:** [Hugging Face](https://huggingface.co/vibevoice/VibeVoice-7B)
- **Discussion:** [1](https://huggingface.co/vibevoice/VibeVoice-7B/discussions/2) · [2](https://huggingface.co/vibevoice/VibeVoice-7B/discussions/1)
- **Popularity:** 218 Hugging Face likes · 19,073 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “VibeVoice employs a next-token diffusion framework, leveraging a Large Language Model (LLM) to understand textual context and dialogue flow, and a diffusion head to generate high-fidelity acoustic details.” [source](https://huggingface.co/vibevoice/VibeVoice-7B)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Unsupported language – the model is trained only on English and Chinese data; outputs in other languages are unsupported and may be unintelligible or offensive.” “Generation of background ambience, Foley, or music – VibeVoice is speech‑only and will not produce coherent non‑speech audio.” [source](https://huggingface.co/vibevoice/VibeVoice-7B)

### VibeVoice-Realtime-0.5B

**neural-model** · by Microsoft · about 1B (0.5B LM) params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2025-12 · maintained

- **What it does:** A streaming-text-input English TTS built on Qwen2.5-0.5B for long-form speech with low first-audio latency.
- **Good at:** Speaking text as an LLM produces it; long-form narration.
- **Weak at:** English only; the larger VibeVoice models were withdrawn by Microsoft.
- **What people say:** 6 million downloads; mentioned on HN when released.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/VibeVoice-Realtime-0.5B) · [Paper](https://arxiv.org/abs/2508.19205)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-0.5B](https://huggingface.co/Qwen/Qwen2.5-0.5B)
- **Discussion:** [1](https://huggingface.co/microsoft/VibeVoice-Realtime-0.5B)
- **Popularity:** 1,318 Hugging Face likes · 81,923 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “VibeVoice-Realtime is a lightweight real‑time text-to-speech model supporting streaming text input and robust long-form speech generation.” [source](https://huggingface.co/microsoft/VibeVoice-Realtime-0.5B)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The model is currently intended for English speech only; other languages may produce unpredictable results.” [source](https://huggingface.co/microsoft/VibeVoice-Realtime-0.5B)

### VieNeu-TTS

**neural-model** · by pnnbao-ump (community) · 0.3B params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: see card · released 2026 · active

- **What it does:** A Vietnamese TTS available as a 0.3B Q4 GGUF and a v3 Turbo variant.
- **Good at:** Vietnamese speech on CPU; v3 Turbo has 2.4 million downloads.
- **Weak at:** One language; licence needs checking.
- **What people say:** One thread asks whether the preset voices can be used commercially and what the training data provenance is. A follow-up asks for confirmation for a compliance review. Another reports that voice cloning did not work, and the author says it was fixed in the newer repository.
- **Links:** [Hugging Face](https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo)
- **Discussion:** [1](https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo/discussions/3) · [2](https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo/discussions/1)
- **Popularity:** 110 Hugging Face likes · 2,390,801 recent downloads · licence on record: apache-2.0

### Voxtral 4B TTS

**neural-model** · by Mistral AI · 4B params · needs about 9 GB of memory (estimate) · runs on nvidia, cpu · licence: CC-BY-NC-4.0 (non-commercial) · released 2026-03 · active

- **What it does:** An open-weight 4B TTS built on Ministral 3B with 20 preset voices and fast adaptation to new voices in nine languages, with streaming output.
- **Good at:** Expressive multilingual speech with low time-to-first-audio.
- **Weak at:** Non-commercial licence; 4B is heavy next to Kokoro-class models; vLLM-oriented serving.
- **Research note (no link, unverified):** Discussed as the open sibling of Voxtral realtime ASR.
- **Links:** [Hugging Face](https://huggingface.co/mistralai/Voxtral-4B-TTS-2603) · [Paper](https://arxiv.org/abs/2603.25551)
- **Family** (as declared on Hugging Face): fine-tuned from [mistralai/Ministral-3-3B-Base-2512](https://huggingface.co/mistralai/Ministral-3-3B-Base-2512)
- **Popularity:** 955 Hugging Face likes · 2,541 recent downloads · licence on record: cc-by-nc-4.0

### Bark

**neural-model** · by Suno · ~1B params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2023-04 · stale

- **What it does:** A GPT-style text-to-audio model that can add laughter, sighs and music cues to speech.
- **Good at:** Non-verbal sounds and rough multilingual speech.
- **Weak at:** Slow, unpredictable, hallucinates; superseded by Orpheus, Dia and Chatterbox for expressiveness.
- **Research note (no link, unverified):** Still liked at 1,500+ likes as an early expressive TTS, but recent users usually move on.
- **Links:** [Hugging Face](https://huggingface.co/suno/bark)
- **Popularity:** 1,580 Hugging Face likes · 12,919 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “Bark is a transformer-based text-to-audio model created by Suno.” “Bark is a series of three transformer models that turn text into audio.” [source](https://huggingface.co/suno/bark)

### Dia 1.6B

**neural-model** · by Nari Labs · 1.6B params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-04 · stale

- **What it does:** A dialogue TTS that generates two-speaker conversations with laughs and coughs in one pass; Dia2 followed in late 2025.
- **Good at:** Natural multi-speaker dialogue with nonverbal sounds.
- **Weak at:** English only; voice varies run to run without a prompt; needs a GPU.
- **Research note (no link, unverified):** Both repos show low activity since late 2025.
- **Links:** [Repo](https://github.com/nari-labs/dia)
- **Popularity:** 19,433 GitHub stars · licence on record: Apache-2.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The model only supports English generation at the moment.” [source](https://github.com/nari-labs/dia)

### Meta MMS-TTS

**neural-model** · by Meta AI · about 36M per language params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-NC-4.0 (non-commercial) · released 2023-05 · stale

- **What it does:** VITS-based single-voice models for about 1100 languages.
- **Good at:** Rare-language coverage that nothing else offers.
- **Weak at:** Non-commercial; robotic single voices; fairseq repo archived.
- **Research note (no link, unverified):** Still downloaded hundreds of thousands of times for obscure languages.
- **Links:** [Hugging Face](https://huggingface.co/facebook/mms-tts-hat) · [Repo](https://github.com/facebookresearch/fairseq)
- **Popularity:** 32,207 GitHub stars · 4 Hugging Face likes · 445,159 recent downloads · licence on record: cc-by-nc-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The model is trained end-to-end with a combination of losses derived from variational lower bound and adversarial training.” [source](https://huggingface.co/facebook/mms-tts-hat)

### Orpheus TTS 3B

**neural-model** · by Canopy Labs · 3B params · needs about 3 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2025-03 · stale

- **What it does:** A Llama-based TTS with emotion tags (laugh, sigh) and low-latency streaming, popular with llama.cpp and MLX users.
- **Good at:** Expressive English speech with tag control.
- **Weak at:** 3B is heavy for pure TTS; repo quiet since December 2025.
- **Research note (no link, unverified):** Still downloaded in MLX form (250k) but newer small models have taken the buzz.
- **Links:** [Hugging Face](https://huggingface.co/mlx-community/orpheus-3b-0.1-ft-bf16) · [Repo](https://github.com/canopyai/Orpheus-TTS)
- **Family** (as declared on Hugging Face): fine-tuned from [Orpheus-FastAPI](../speech-audio/local-speech-servers-and-openai-compatible-audio-apis-speaches-wyoming.md#orpheus-fastapi)
- **Popularity:** 6,421 GitHub stars · 4 Hugging Face likes · 252,098 recent downloads · licence on record: apache-2.0

### SpeechT5 TTS

**neural-model** · by Microsoft · about 144M params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2021 · superseded

- **What it does:** An early unified speech encoder-decoder with a TTS head that takes speaker embeddings.
- **Good at:** Teaching, simple Transformers pipelines.
- **Weak at:** Outclassed by newer small models.
- **Research note (no link, unverified):** Still half a million downloads mostly from tutorials.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/speecht5_tts)
- **Popularity:** 849 Hugging Face likes · 487,111 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “After preprocessing the input speech/text through the pre-nets, the shared encoder-decoder network models the sequence-to-sequence transformation, and then the post-nets generate the output in the speech/text modality based on the output of the decoder.” [source](https://huggingface.co/microsoft/speecht5_tts)
- **When to use it, from the project's page** (picked by a model, not rewritten): “SpeechT5 model fine-tuned for speech synthesis (text-to-speech) on LibriTTS.” “You can use this model for speech synthesis.” [source](https://huggingface.co/microsoft/speecht5_tts)

### StyleTTS 2

**neural-model** · by Li et al. · about 100M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT with conditions · released 2023 · stale

- **What it does:** A style-diffusion TTS that is the foundation for Kokoro.
- **Good at:** High-quality English speech from a small model; fine-tuning on custom voices.
- **Weak at:** Repo last pushed in August 2024; licence conditions murkier than the label.
- **What people say:** A roundup notes the licence is murkier than MIT suggests; it is mostly discussed as Kokoro's parent.
- **Links:** [Repo](https://github.com/yl4579/StyleTTS2)
- **Discussion:** [1](https://pinggy.io/blog/best_open_source_self_hosted_text_to_speech_models/)
- **Popularity:** 6,390 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “StyleTTS 2 differs from its predecessor by modeling styles as a latent random variable through diffusion models to generate the most suitable style for the text without requiring reference speech, achieving efficient latent diffusion while benefiting from the diverse speech synthesis offered by diffusion models.” [source](https://github.com/yl4579/StyleTTS2)

### Supertonic 3

**neural-model** · by Supertone · 99M params · needs about 0.3 GB of memory (estimate) · runs on cpu, browser, phone · licence: OpenRAIL-M · released 2026-05 · stale

- **What it does:** A fast ONNX on-device TTS covering 31 languages.
- **Good at:** CPU speed across many languages; sherpa-onnx added support.
- **Weak at:** One roundup says the repository is archived and support ended; OpenRAIL-M use restrictions apply.
- **What people say:** Community Spaces built custom styles and CPU demos; the end-of-support note comes from a November roundup.
- **Links:** [Hugging Face](https://huggingface.co/Supertone/supertonic-3)
- **Discussion:** [1](https://vdf.ai/blog/best-local-tts-models/) · [2](https://github.com/k2-fsa/sherpa-onnx/pull/3094)
- **Popularity:** 1,046 Hugging Face likes · 76,078 recent downloads · licence on record: openrail
- **How it works, from the project's page** (picked by a model, not rewritten): “Supertonic is a lightweight text-to-speech system for local inference.” [source](https://huggingface.co/Supertone/supertonic-3)

## Where to watch

- huggingface.co/spaces/hf-audio/open_tts_leaderboard
- huggingface.co/kyutai, /gradium, /KittenML, /hexgrad, /nvidia
- github.com/OHF-Voice/piper1-gpl
- r/LocalLLaMA TTS threads and Hacker News Show HN voice posts
- TTS-Spaces-Arena on Hugging Face
