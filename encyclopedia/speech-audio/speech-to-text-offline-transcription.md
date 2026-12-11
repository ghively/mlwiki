# Speech-to-text (offline transcription)

*Family: [Speech & audio](README.md) · 46 entries · maturity: moving-fast · researched 2026-12-10*

Turns recorded speech into text with punctuation and timestamps, running fully on local hardware.

**Uses:** meeting and podcast transcripts; push-to-talk dictation into any app; subtitles for video; batch transcription of call recordings; voice notes into a notes app

## State of play

Whisper is still the default for broad language coverage and has the biggest ecosystem (whisper.cpp, faster-whisper, WhisperX, WhisperKit), but for English and the 25 European languages most practitioners now say NVIDIA Parakeet TDT 0.6B v3 is faster and just as good or better, and it rarely invents text during silence the way Whisper does. A second wave of small multilingual models arrived in 2026: Qwen3-ASR (0.6B and 1.7B, Apache-2.0), Cohere Transcribe (2B, Apache-2.0 but behind an accept-terms gate), Canary-Qwen and Voxtral Mini that bolt an LLM onto the transcriber, and post-trained Parakeet variants (Parakeet Ultra, a ternary 149M Parakeet Redux for CPUs, Fluid Speech Pro). GGUF and llama.cpp-style runtimes (audio.cpp, the handy-computer GGUF conversions) now let CPU-only users run Parakeet and Qwen3-ASR without NeMo or PyTorch. Open problems are accents and dialects (one roundup notes a large error jump on a dialect test set), very long audio, and silence or music hallucination in Whisper-family models. The giant models (Nemotron 3.5 Transcribe 30B-A4B, about 20 GB even at 4 bits) are left out because they do not fit in 16 GB. Late-2026 additions are tiny on-device models (Whistle at 16.9 MB, Phonon-2 at about 164 MB), IBM Granite speech models with a fast multilingual CTC variant, and very broad-language models (Omnilingual ASR, MMS). The largest new open ASR, NVIDIA Nemotron 3.5 Transcribe (about 34B total, 4B active), is left out because even quantized it exceeds 16 GB.

## What's still missing

No open model both matches Whisper's 99-language breadth and avoids its silence hallucination; robust accent and dialect handling and very long recordings under 16 GB are still unsolved; most accuracy comparisons are vendor-run.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [audio.cpp](#audiocpp) | library | 1 GB | ≤16 GB | cpu, nvidia, apple, amd | not stated (each GGUF keeps the licence of its source model) | active |
| [Canary 180M Flash](#canary-180m-flash) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia | CC-BY-4.0 | active |
| [Canary 1B v2](#canary-1b-v2) | neural-model | 3 GB | ≤16 GB | nvidia, cpu | CC-BY-4.0 | maintained |
| [Canary-Qwen 2.5B](#canary-qwen-25b) | neural-model | 6 GB | ≤16 GB | nvidia | CC-BY-4.0 | maintained |
| [Cohere Transcribe 2 (2B)](#cohere-transcribe-2-2b) | neural-model | 5.2 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [CrisperWhisper 2.0](#crisperwhisper-20) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | other (check card; the original CrisperWhisper was non-commercial) | active |
| [distil-whisper large-v3.5](#distil-whisper-large-v35) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [Dolphin (DataoceanAI)](#dolphin-dataoceanai) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, browser | Apache-2.0 (per the ONNX community card) | active |
| [faster-whisper](#faster-whisper) | library | 1.5 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [FireRedASR2 (AED and LLM)](#fireredasr2-aed-and-llm) | neural-model | 3 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [Fluid Speech Pro](#fluid-speech-pro) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | CC-BY-4.0 | active |
| [Fun-ASR-Nano](#fun-asr-nano) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [GigaAM v3 / v4](#gigaam-v3--v4) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [GLM-ASR-Nano-2512](#glm-asr-nano-2512) | neural-model | 5 GB | ≤16 GB | nvidia, cpu | MIT | active |
| [Google MedASR](#google-medasr) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | custom Health AI terms (gated) | active |
| [Granite 4.0 1B Speech](#granite-40-1b-speech) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Granite Speech 3.3 8B (bf16)](#granite-speech-33-8b-bf16) | neural-model | 18 GB | 32 GB class | nvidia | Apache-2.0 | maintained |
| [Granite Speech 5.0 TurboCTC 470M](#granite-speech-50-turboctc-470m) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 | active |
| [Handy](#handy) | tool-app | 1 GB | ≤16 GB | cpu, nvidia, apple | MIT (free) | active |
| [IndicConformer 600M multilingual](#indicconformer-600m-multilingual) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | gated (accept terms; check card) | maintained |
| [Language-specific Whisper fine-tunes (kotoba-whisper, ivrit-ai, antony66 Russian, primeline German)](#language-specific-whisper-fine-tunes-kotoba-whisper-ivrit-ai-antony66-russian-primeline-german) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple | mostly Apache-2.0 or MIT (check each card) | active |
| [Meta MMS ASR (mms-1b-all)](#meta-mms-asr-mms-1b-all) | neural-model | 3 GB | ≤16 GB | cpu, nvidia | CC-BY-NC-4.0 (non-commercial) | maintained |
| [Moonshine (v1 tiny and base)](#moonshine-v1-tiny-and-base) | neural-model | 0.3 GB | ≤16 GB | cpu, phone, browser, mcu | MIT (English); non-English v1 models under a non-commercial community licence | maintained |
| [Omnilingual ASR (300M-1B CTC and LLM variants)](#omnilingual-asr-300m-1b-ctc-and-llm-variants) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 (repo licence; check each checkpoint card) | active |
| [Paraformer (FunASR)](#paraformer-funasr) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 on the HF card (FunASR model licence file also applies; check) | maintained |
| [Parakeet Redux](#parakeet-redux) | neural-model | 0.4 GB | ≤16 GB | cpu, apple, browser | CC-BY-4.0 | active |
| [Parakeet TDT 0.6B v2](#parakeet-tdt-06b-v2) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-4.0 | maintained |
| [Parakeet TDT 0.6B v3](#parakeet-tdt-06b-v3) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-4.0 | active |
| [Parakeet Ultra](#parakeet-ultra) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | CC-BY-4.0 | active |
| [Phi-4-multimodal-instruct (speech mode)](#phi-4-multimodal-instruct-speech-mode) | neural-model | 4 GB | ≤16 GB | nvidia, cpu, apple | MIT | maintained |
| [Phonon-2](#phonon-2) | neural-model | 0.5 GB | ≤16 GB | apple, cpu | CC-BY-4.0 | active |
| [Qwen3-ASR 0.6B](#qwen3-asr-06b) | neural-model | 2 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [Qwen3-ASR 1.7B](#qwen3-asr-17b) | neural-model | 5 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [Rumble-2-Flash](#rumble-2-flash) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [SenseVoice-Small](#sensevoice-small) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, mcu, phone | FunASR model licence (other; check MODEL_LICENSE) | maintained |
| [VibeVoice-ASR](#vibevoice-asr) | neural-model | 10 GB | ≤16 GB | nvidia | MIT | active |
| [Voxtral Mini 3B](#voxtral-mini-3b) | neural-model | 9.5 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [Whisper large-v3](#whisper-large-v3) | neural-model | 4 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser | MIT for the OpenAI release; the Hugging Face card for large-v3 lists Apache-2.0 | maintained |
| [Whisper large-v3-turbo](#whisper-large-v3-turbo) | neural-model | 2.5 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser | MIT | maintained |
| [Whisper tiny / base / small / medium](#whisper-tiny--base--small--medium) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser | MIT | maintained |
| [whisper.cpp](#whispercpp) | library | 0.3 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser | MIT | active |
| [WhisperX](#whisperx) | library | 4 GB | ≤16 GB | cpu, nvidia | BSD-2-Clause | maintained |
| [Whistle](#whistle) | neural-model | 0.1 GB | ≤16 GB | cpu, phone, browser, apple | Apache-2.0 | active |
| [Cohere Transcribe 03-2026](#cohere-transcribe-03-2026) | neural-model | 5 GB | ≤16 GB | nvidia, cpu | Apache-2.0 (gated: accept terms on Hugging Face) | superseded |
| [Kaldi](#kaldi) | classical-method | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | stale |
| [Lite-Whisper](#lite-whisper) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | stale |

## Entries

### audio.cpp

**library** · by 0xShug0 (community) · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: not stated (each GGUF keeps the licence of its source model) · released 2026 · active

- **What it does:** A llama.cpp-style runtime and GGUF zoo that runs 100+ speech packages (Qwen3-ASR, Parakeet-TDT, Moonshine-Streaming, Kokoro, Qwen3-TTS, FireRedVAD, Sortformer diarization) without PyTorch.
- **Good at:** One C++ tool for many speech models; very high download counts for its GGUF repository.
- **Weak at:** Software licence is not stated; each model keeps its own licence, some non-commercial.
- **Research note (no link, unverified):** Its GGUF repository has about 10 million downloads, so it is clearly in use.
- **Links:** [Hugging Face](https://huggingface.co/audio-cpp/audio.cpp-gguf) · [Repo](https://github.com/0xShug0/audio.cpp)
- **Family** (as declared on Hugging Face): quantized from [ACE-Step 1.5 (Turbo / SFT / Base + 5Hz LM)](../generation-video-music-sound/song-generation-with-vocals.md#ace-step-15-turbo--sft--base--5hz-lm)
- **Popularity:** 4,562 GitHub stars · 337 Hugging Face likes · 10,246,465 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49820311) · [2](https://news.ycombinator.com/item?id=48983487) · [3](https://github.com/0xShug0/audio.cpp/issues/471) · [4](https://github.com/0xShug0/audio.cpp/pull/48)

### Canary 180M Flash

**neural-model** · by NVIDIA · 0.18B params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-4.0 · released 2025-03 · active

- **What it does:** A very small NeMo encoder-decoder for English, German, French and Spanish transcription and translation.
- **Good at:** Tiny and fast; commercial-friendly licence; multi-task.
- **Weak at:** Four languages; NeMo install is heavy; accuracy below the 1B Canary.
- **Research note (no link, unverified):** Used as the small-model comparison point on other cards (for example Phonon-2).
- **Links:** [Hugging Face](https://huggingface.co/nvidia/canary-180m-flash)
- **Popularity:** 120 Hugging Face likes · 5,762 recent downloads · licence on record: cc-by-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Canary is an encoder-decoder model with FastConformer Encoder and Transformer Decoder.” [source](https://huggingface.co/nvidia/canary-180m-flash)

### Canary 1B v2

**neural-model** · by NVIDIA · 1B (979M) params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: CC-BY-4.0 · released 2025-08 · maintained

- **What it does:** A Conformer encoder-decoder that does transcription and speech translation across 25 European languages.
- **Good at:** European-language transcription plus translation between English and the other 24 in one model; GGUF ports exist.
- **Weak at:** Slower than Parakeet; narrower language set than Whisper.
- **Research note (no link, unverified):** Little forum chatter; it appears mainly as the translation-capable sibling of Parakeet v3 in GGUF and ONNX ports.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/canary-1b-v2)
- **Family** (as declared on Hugging Face): others here built on it: [NVIDIA NeMo Forced Aligner (NFA)](../speech-audio/forced-alignment.md#nvidia-nemo-forced-aligner-nfa), [Whisper-class ASR with built-in punctuation](../documents-text/punctuation-restoration.md#whisper-class-asr-with-built-in-punctuation)
- **Popularity:** 445 Hugging Face likes · 234,174 recent downloads · licence on record: cc-by-4.0

### Canary-Qwen 2.5B

**neural-model** · by NVIDIA · 2.5B params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: CC-BY-4.0 · released 2025-07 · maintained

- **What it does:** A speech-augmented language model pairing a Canary encoder with Qwen3-1.7B so it can transcribe and then summarise or answer questions about the audio.
- **Good at:** English transcription with LLM post-processing in a single model.
- **Weak at:** English only; needs a GPU in practice.
- **Research note (no link, unverified):** Heavily downloaded (about a million).
- **Links:** [Hugging Face](https://huggingface.co/nvidia/canary-qwen-2.5b)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-1.7B](../tiny-tinyml-on-device/tiny-language-models-100-600m.md#qwen3-17b)
- **Popularity:** 470 Hugging Face likes · 27,932 recent downloads · licence on record: cc-by-4.0

### Cohere Transcribe 2 (2B)

**neural-model** · by Cohere and Cohere Labs · 2B params · needs about 5.2 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2026-12 · active

- **What it does:** An open-weight speech recognition model for 14 languages. It adds word-level timestamps, spoken-language detection and a choice between verbatim and clean transcripts, and it succeeds the 03-2026 release. A 450M sibling, Cohere Transcribe 2 Nano, is published alongside it.
- **Good at:** Word-level timestamps and language detection on top of offline transcription, in the 14 listed languages.
- **Weak at:** Only the 14 languages in the model card are covered, and the card does not describe behaviour on other languages.
- **What people say:** Commenters report it works fairly well in a noisy room, and one found it very good on a professionally shot Greek video, though they call that a single data point.
- **Links:** [Hugging Face](https://huggingface.co/CohereLabs/cohere-transcribe-2.0)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50815435) · [2](https://news.ycombinator.com/item?id=50803285)

### CrisperWhisper 2.0

**neural-model** · by nyralabs · 1.5B params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: other (check card; the original CrisperWhisper was non-commercial) · released 2026-08 · active

- **What it does:** A Whisper-large derivative that writes verbatim transcripts including fillers, stutters and false starts, with accurate word timestamps, for English and German.
- **Good at:** Disfluency research, speech therapy and legal verbatim transcripts where clean-up would lose information.
- **Weak at:** English and German only; licence terms need checking.
- **Research note (no link, unverified):** The 100k+ downloads suggest steady use in verbatim-transcription niches.
- **Links:** [Hugging Face](https://huggingface.co/nyralabs/CrisperWhisper2.0_large)
- **Popularity:** 134 Hugging Face likes · 27,261 recent downloads · licence on record: other

### distil-whisper large-v3.5

**neural-model** · by Hugging Face (distil-whisper) · 0.76B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2025 · maintained

- **What it does:** An English-only distilled Whisper with a much smaller decoder, trained on a larger, more varied dataset than earlier distil-whisper releases.
- **Good at:** English transcription at several times Whisper large speed.
- **Weak at:** English only; Whisper-style hallucination remains.
- **Research note (no link, unverified):** Appears in many community leaderboard Spaces and podcast-transcriber demos but there is little head-to-head discussion.
- **Links:** [Hugging Face](https://huggingface.co/distil-whisper/distil-large-v3.5)
- **Popularity:** 98 Hugging Face likes · 5,731 recent downloads · licence on record: mit

### Dolphin (DataoceanAI)

**neural-model** · by Dataocean AI · base / small variants params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: Apache-2.0 (per the ONNX community card) · released 2025 · active

- **What it does:** An open ASR model for about 40 Eastern languages and many Chinese dialects, with small and base variants and an ONNX build for transformers.js.
- **Good at:** Covers Asian languages and dialects that Whisper handles poorly; small variants fine-tuned for languages like Burmese show up on the Hub.
- **Weak at:** Less documented in English; fewer comparisons.
- **Research note (no link, unverified):** Mostly seen as a base for community fine-tunes (Burmese variants) rather than a headline model.
- **Links:** [Hugging Face](https://huggingface.co/onnx-community/dataocean-dolphin-asr)
- **Popularity:** licence on record: apache-2.0

### faster-whisper

**library** · by SYSTRAN · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023 · maintained

- **What it does:** A CTranslate2 reimplementation of Whisper that runs several times faster with int8 quantization and lower memory.
- **Good at:** The default Python path for Whisper on CPU or NVIDIA; ships pre-converted checkpoints; underlies Home Assistant's Whisper add-on.
- **Weak at:** Slow-moving compared with newer model families; one review noted the release cadence slowed.
- **What people say:** Home Assistant users say faster-whisper medium is accurate but slow on small servers and run smaller models as a compromise.
- **Links:** [Hugging Face](https://huggingface.co/Systran/faster-whisper-small) · [Repo](https://github.com/SYSTRAN/faster-whisper)
- **Discussion:** [1](https://community.home-assistant.io/t/speech-to-phrase-fallback-to-faster-whisper-no-cloud/997205) · [2](https://localaimaster.com/blog/best-local-speech-to-text-models)
- **Popularity:** 27,195 GitHub stars · 84 Hugging Face likes · 7,806,570 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49358916) · [2](https://news.ycombinator.com/item?id=49253849) · [3](https://github.com/SYSTRAN/faster-whisper/issues/71) · [4](https://github.com/SYSTRAN/faster-whisper/issues/516)

### FireRedASR2 (AED and LLM)

**neural-model** · by FireRedTeam (Xiaohongshu) · 1B AED; 8B LLM variant params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** Open Mandarin, Chinese-dialect and English speech recognition in two forms: a compact attention encoder-decoder and a larger LLM-based variant (the latter needs 4-bit quantization for 16 GB).
- **Good at:** Strong on Mandarin and dialect speech and singing-style audio; Apache licence; pairs with FireRedVAD and FireRedChat from the same team.
- **Weak at:** Chinese-centric; the LLM variant is too big without quantization; fewer ports than Whisper or Parakeet.
- **Research note (no link, unverified):** Popular in Chinese open-source circles as an alternative to Paraformer and Whisper.
- **Links:** [Hugging Face](https://huggingface.co/FireRedTeam/FireRedASR2-AED)
- **Popularity:** 39 Hugging Face likes · 1,600 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “FireRedASR2: Supports speech and singing transcription for Mandarin, Chinese dialects/accents, English, and code-switching.” [source](https://huggingface.co/FireRedTeam/FireRedASR2-AED)

### Fluid Speech Pro

**neural-model** · by FluidVoice Labs · 0.63B params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: CC-BY-4.0 · released 2026-11 · active

- **What it does:** A fine-tune of Parakeet Ultra for 25 European languages from the FluidVoice dictation app team.
- **Good at:** Fast multilingual dictation and batch transcription with language auto-detect.
- **Weak at:** Stacked fine-tune of a fine-tune; claims are the maker's own; no non-European languages.
- **Research note (no link, unverified):** It is mostly mentioned by the maker.
- **Links:** [Hugging Face](https://huggingface.co/FluidVoice-Labs/fluid-speech-pro)
- **Family** (as declared on Hugging Face): fine-tuned from [Parakeet Ultra](../speech-audio/speech-to-text-offline-transcription.md#parakeet-ultra)
- **Popularity:** 127 Hugging Face likes · 10,433 recent downloads · licence on record: cc-by-4.0

### Fun-ASR-Nano

**neural-model** · by Alibaba Tongyi (FunAudioLLM) · about 0.6B params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2025-12 · active

- **What it does:** An LLM-decoder recognizer for Chinese, English, Japanese and a dozen Asian languages with dialect support, hotwords, timestamps and diarization; a separate MLT variant covers 31 languages.
- **Good at:** Mandarin and dialect accuracy, hotword biasing and streaming from one model.
- **Weak at:** Language coverage statements differ between the base and MLT variants; speed figures are setup-dependent.
- **What people say:** Users ask how to get real-time streaming input and output, and one reports that the sample real-time script re-decodes from the start of the audio on every pass, so latency grows over time. Reported problems include an error when adding VAD to the demo script, repeated or garbled output, and weaker results than Whisper on non-Chinese languages for the MLT Nano variant.
- **Links:** [Hugging Face](https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512) · [Repo](https://github.com/QwenAudio/Fun-ASR) · [Paper](https://arxiv.org/abs/2509.12508)
- **Discussion:** [1](https://github.com/QwenAudio/Fun-ASR/issues/12) · [2](https://github.com/QwenAudio/Fun-ASR/issues/73) · [3](https://github.com/QwenAudio/Fun-ASR/issues/72) · [4](https://github.com/QwenAudio/Fun-ASR/issues/29) · [5](https://github.com/QwenAudio/Fun-ASR/issues/26)
- **Popularity:** 1,622 GitHub stars · 244 Hugging Face likes · 3,276 recent downloads · licence on record: apache-2.0

### GigaAM v3 / v4

**neural-model** · by Sber (ai-sage) · 220M-239M params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2025-11 · active

- **What it does:** Russian-first (with English) Conformer and Zapformer models pretrained on millions of hours; v4 offers full-context and streaming (160-640 ms) and gives raw and normalised transcripts.
- **Good at:** Russian call-center, far-field and disordered speech where Whisper-size models stumble; also tiny for what it does.
- **Weak at:** Russian and English only; v4 needs custom code from the repo.
- **Research note (no link, unverified):** The model card's own comparison says it beats much larger multilingual models on Russian; independent confirmation is still thin.
- **Links:** [Hugging Face](https://huggingface.co/ai-sage/GigaAM-v4)
- **Popularity:** 129 Hugging Face likes · 9,270 recent downloads · licence on record: mit

### GLM-ASR-Nano-2512

**neural-model** · by Z.ai (Zhipu) · 1.5B (2.3B with audio encoder) params · needs about 5 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2025-12 · active

- **What it does:** A compact speech recognizer from the GLM family aimed at Mandarin, Cantonese and English including low-volume speech.
- **Good at:** MIT licence; handles quiet or whispered speech better than most small models according to the card.
- **Weak at:** Few languages; no streaming; modest ecosystem of ports.
- **What people say:** Users welcome the MIT-licensed release and ask for a larger model in the series. One thread asked for a Jinja template file, and the maintainers say it was added.
- **Links:** [Hugging Face](https://huggingface.co/zai-org/GLM-ASR-Nano-2512)
- **Discussion:** [1](https://huggingface.co/zai-org/GLM-ASR-Nano-2512/discussions/2) · [2](https://huggingface.co/zai-org/GLM-ASR-Nano-2512/discussions/3)
- **Popularity:** 389 Hugging Face likes · 22,898 recent downloads · licence on record: mit
- **When to use it, from the project's page** (picked by a model, not rewritten): “Specifically trained for "Whisper/Quiet Speech" scenarios.” [source](https://huggingface.co/zai-org/GLM-ASR-Nano-2512)

### Google MedASR

**neural-model** · by Google · 105M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: custom Health AI terms (gated) · released 2026-05 · active

- **What it does:** A small CTC speech recognizer specialised for medical and radiology dictation.
- **Good at:** Medical vocabulary that general models misspell, at a size that runs on a CPU.
- **Weak at:** English only; gated access with custom terms.
- **Research note (no link, unverified):** Used in several clinic-oriented Spaces.
- **Links:** [Hugging Face](https://huggingface.co/google/medasr)
- **Popularity:** 385 Hugging Face likes · 6,499 recent downloads · licence on record: other

### Granite 4.0 1B Speech

**neural-model** · by IBM · 1B LM (2.3B with encoder) params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** A compact speech-language model for multilingual ASR and two-way speech translation in English, French, German, Spanish, Portuguese and Japanese, with keyword-list biasing for names and acronyms.
- **Good at:** Keyword biasing for jargon and proper names; Apache licence; half the size of the older Granite speech 3.3 2B; runs on modest GPUs or CPU quantized.
- **Weak at:** Six languages; autoregressive so slower than the CTC sibling; long audio needs chunking.
- **What people say:** One thread reports empty transcripts on long recordings, and a reply suggests segmenting with voice activity detection instead of fixed-length chunks. Users note that output from the vLLM setup has no punctuation or capitalization, which the maintainers say is not yet supported.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-4.0-1b-speech)
- **Family** (as declared on Hugging Face): fine-tuned from [ibm-granite/granite-4.0-1b-base](https://huggingface.co/ibm-granite/granite-4.0-1b-base)
- **Discussion:** [1](https://huggingface.co/ibm-granite/granite-4.0-1b-speech/discussions/3) · [2](https://huggingface.co/ibm-granite/granite-4.0-1b-speech/discussions/2)
- **Popularity:** 251 Hugging Face likes · 123,630 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Granite-4.0-1b-speech is a compact and efficient speech-language model, specifically designed for multilingual automatic speech recognition (ASR) and bidirectional automatic speech translation (AST).” [source](https://huggingface.co/ibm-granite/granite-4.0-1b-speech)

### Granite Speech 3.3 8B (bf16)

**neural-model** · by IBM · 8.6B params · needs about 18 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-04 · maintained

- **What it does:** Speech-to-text and speech translation model built on Granite 3.3 8B.
- **Good at:** Apache-2.0 enterprise-oriented ASR with translation.
- **Weak at:** Much heavier than small dedicated ASR models for the same job.
- **What people say:** Users ask for fine-tuning scripts and for multilingual fine-tuning. One thread reports word insertions and hallucinations under vLLM serving, especially near the end of audio files, and another reports the README prompt makes the model describe the audio instead of transcribing it in about one case in ten.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-speech-3.3-8b)
- **Family** (as declared on Hugging Face): fine-tuned from [ibm-granite/granite-3.3-8b-instruct](https://huggingface.co/ibm-granite/granite-3.3-8b-instruct)
- **Discussion:** [1](https://huggingface.co/ibm-granite/granite-speech-3.3-8b/discussions/9) · [2](https://huggingface.co/ibm-granite/granite-speech-3.3-8b/discussions/21) · [3](https://huggingface.co/ibm-granite/granite-speech-3.3-8b/discussions/4) · [4](https://huggingface.co/ibm-granite/granite-speech-3.3-8b/discussions/18)
- **Popularity:** 172 Hugging Face likes · 5,737 recent downloads · licence on record: apache-2.0

### Granite Speech 5.0 TurboCTC 470M

**neural-model** · by IBM · 0.47B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 · released 2026-08 · active

- **What it does:** A conformer encoder with a CTC output layer that transcribes English, French, German, Spanish, Portuguese, Italian and Japanese in one non-autoregressive pass, with punctuation and capitalisation built in.
- **Good at:** Very fast decoding for its quality because there is no autoregressive decoder; small enough for laptops and phones; no phantom text from a language-model decoder.
- **Weak at:** Seven languages only; no translation or instruction-following (use the 4.0/4.1 Granite speech-language models for that); newer community ports (ONNX, GGUF) are still young.
- **Research note (no link, unverified):** Community ONNX and GGUF ports appeared within weeks of the October 2026 multilingual update, which suggests tinkerers see it as a fast CPU option.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc)
- **Popularity:** 129 Hugging Face likes · 39,937 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Granite Speech 5.0 TurboCTC is a compact 470 million parameter multilingual ASR model for English, French, German, Spanish, Portuguese, Italian and Japanese with very high inference speed that is well suited for deployment on laptops, smartphones and other edge devices.” “It was trained on approximately 153,000 hours of multilingual audio from public corpora using Connectionist Temporal Classification (CTC) and inference is done non-autoregressively with greedy decoding.” [source](https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Granite Speech 5.0 TurboCTC is a compact 470 million parameter multilingual ASR model for English, French, German, Spanish, Portuguese, Italian and Japanese with very high inference speed that is well suited for deployment on laptops, smartphones and other edge devices.” “The model is intended to be used in enterprise applications that involve accurate low-latency/high-throughput multilingual speech-to-text transcription.” [source](https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc)

### Handy

**tool-app** · by cjpais (community) · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT (free) · released 2025 · active

- **What it does:** A free open-source push-to-talk dictation app for Windows, macOS and Linux that runs Whisper, Parakeet v3 and other local models and pastes text into the focused window.
- **Good at:** Easiest way to try Parakeet or Whisper as system-wide dictation.
- **Weak at:** Default hotkey can insert stray spaces on macOS according to one user.
- **What people say:** Recommended repeatedly on Hacker News as the better, open alternative to Whisper-wrapper dictation apps because it can use Parakeet v3.
- **Links:** [Repo](https://github.com/cjpais/Handy)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48703848) · [2](https://news.ycombinator.com/item?id=47143755)
- **Popularity:** 41,234 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/cjpais/Handy/issues/502) · [2](https://github.com/cjpais/Handy/issues/261)

### IndicConformer 600M multilingual

**neural-model** · by AI4Bharat · 0.6B params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: gated (accept terms; check card) · released 2025 · maintained

- **What it does:** A hybrid CTC/RNN-T Conformer recognizing the 22 scheduled Indian languages.
- **Good at:** Indian-language transcription where Western-built models are weak.
- **Weak at:** Gated access; Indian languages only.
- **Research note (no link, unverified):** Heavily downloaded (over 200k) and used by Indic-language fine-tunes.
- **Links:** [Hugging Face](https://huggingface.co/ai4bharat/indic-conformer-600m-multilingual)
- **Popularity:** 310 Hugging Face likes · 211,997 recent downloads · licence on record: mit

### Language-specific Whisper fine-tunes (kotoba-whisper, ivrit-ai, antony66 Russian, primeline German)

**neural-model** · by community · 0.6B-1.5B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: mostly Apache-2.0 or MIT (check each card) · released 2024-05 · active

- **What it does:** Community and company fine-tunes of Whisper for a single language such as Japanese, Hebrew, Russian, German and Swiss German, often published as faster-whisper CT2 builds.
- **Good at:** Large error reductions in the target language over stock Whisper, and CT2 builds drop straight into faster-whisper.
- **Weak at:** Single-language; some drop punctuation or code-switching; quality varies by uploader.
- **Research note (no link, unverified):** Users in non-English communities usually start here before trying Parakeet or Qwen3-ASR; the ivrit-ai Hebrew and kotoba Japanese models are cited as the standard picks.
- **Links:** [Hugging Face](https://huggingface.co/kotoba-tech/kotoba-whisper-v2.0)
- **Popularity:** 105 Hugging Face likes · 38,379 recent downloads · licence on record: apache-2.0

### Meta MMS ASR (mms-1b-all)

**neural-model** · by Meta · 1B params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-NC-4.0 (non-commercial) · released 2023-05 · maintained

- **What it does:** A wav2vec2 model with swappable per-language adapters covering about 1,100 languages for speech recognition.
- **Good at:** Long-tail languages where Whisper has nothing; small per-language adapters.
- **Weak at:** Non-commercial licence; output has no punctuation; superseded in breadth by Omnilingual ASR.
- **Research note (no link, unverified):** Still widely downloaded (hundreds of thousands) as the default low-resource baseline.
- **Links:** [Hugging Face](https://huggingface.co/facebook/mms-1b-all)
- **Popularity:** 216 Hugging Face likes · 292,200 recent downloads · licence on record: cc-by-nc-4.0

### Moonshine (v1 tiny and base)

**neural-model** · by Moonshine AI (formerly Useful Sensors) · 27M / 61.5M params · needs about 0.3 GB of memory (estimate) · runs on cpu, phone, browser, mcu · licence: MIT (English); non-English v1 models under a non-commercial community licence · released 2024-10 · maintained

- **What it does:** Tiny encoder-decoder models whose compute scales with audio length instead of padding to 30 seconds, built for live captioning on low-power devices.
- **Good at:** Raspberry Pi and on-device transcription of short utterances at very low latency.
- **Weak at:** Highest error rates of the models in a recent roundup for meeting audio; non-English v1 models are not free for commercial use above a revenue threshold.
- **What people say:** A developer fine-tuned moonshine-tiny to decode morse code at about 2 percent character error on one GPU; roundups call base a practical CPU pick for live dictation but warn to read the licence file, not the README.
- **Links:** [Hugging Face](https://huggingface.co/moonshine-ai/moonshine-base) · [Repo](https://github.com/moonshine-ai/moonshine) · [Paper](https://arxiv.org/abs/2410.15608)
- **Discussion:** [1](https://localaimaster.com/blog/best-local-speech-to-text-models) · [2](https://www.onresonant.com/resources/local-stt-models-2026)
- **Popularity:** 11,660 GitHub stars · 49 Hugging Face likes · 6,581 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “The Moonshine models are trained for the speech recognition task, capable of transcribing English speech audio into English text.” [source](https://huggingface.co/moonshine-ai/moonshine-base)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “In particular, we caution against using Moonshine models to transcribe recordings of individuals taken without their consent or purporting to use these models for any kind of subjective classification.” “We recommend against use in high-risk domains like decision-making contexts, where flaws in accuracy can lead to pronounced flaws in outcomes.” [source](https://huggingface.co/moonshine-ai/moonshine-base)
- **Discussions that name it:** [1](https://github.com/moonshine-ai/moonshine/issues/19) · [2](https://github.com/moonshine-ai/moonshine/issues/141)

### Omnilingual ASR (300M-1B CTC and LLM variants)

**neural-model** · by Meta (FAIR) · 0.3B / 1B / 3B / 7B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 (repo licence; check each checkpoint card) · released 2025-11 · active

- **What it does:** Open speech recognition covering more than 1,600 languages, including hundreds with no earlier ASR, in CTC and LLM-decoder families from 300M to 7B; the 300M and 1B models fit anywhere, the 7B only quantized.
- **Good at:** By far the widest language coverage of any open ASR; few-shot adding of new languages; sherpa-onnx int8 export of the 300M CTC model runs on CPU.
- **Weak at:** Quality is uneven across the long tail; the biggest variants exceed the 16 GB limit unless quantized; punctuation and casing are weak in the CTC models.
- **What people say:** Users ask for word-level timestamps, which a pull request later adds for CTC models, and for a Hugging Face transformers integration and mirrored checkpoints. One Windows user hit fairseq2 dependency conflicts during install, and another asked how to load a downloaded model locally.
- **Links:** [Hugging Face](https://huggingface.co/csukuangfj/sherpa-onnx-omnilingual-asr-1600-languages-300M-ctc-int8-2025-11-12) · [Repo](https://github.com/facebookresearch/omnilingual-asr)
- **Discussion:** [1](https://github.com/facebookresearch/omnilingual-asr/issues/3) · [2](https://github.com/facebookresearch/omnilingual-asr/pull/22) · [3](https://github.com/facebookresearch/omnilingual-asr/issues/5) · [4](https://github.com/facebookresearch/omnilingual-asr/issues/12) · [5](https://github.com/facebookresearch/omnilingual-asr/issues/6) · [6](https://github.com/facebookresearch/omnilingual-asr/issues/10)
- **Popularity:** 2,984 GitHub stars · 2 Hugging Face likes

### Paraformer (FunASR)

**neural-model** · by Alibaba DAMO / FunASR · 0.22B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 on the HF card (FunASR model licence file also applies; check) · released 2023-04 · maintained

- **What it does:** A non-autoregressive Mandarin and English recognizer from the FunASR toolkit, usually paired with FSMN-VAD and a punctuation model for long recordings.
- **Good at:** Fast CPU inference for Mandarin; complete pipeline with VAD, punctuation and timestamps; ONNX export.
- **Weak at:** Older than SenseVoice and Fun-ASR-Nano; weak outside Chinese and English.
- **Research note (no link, unverified):** Still the reference in many Chinese self-hosted setups; sherpa-onnx ships ONNX builds of it.
- **Links:** [Hugging Face](https://huggingface.co/funasr/paraformer-zh)
- **Popularity:** 73 Hugging Face likes · 3,487 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Paraformer is a non-autoregressive (NAR) ASR model that generates the entire output in parallel, achieving significant speedups over autoregressive models like Whisper while maintaining competitive accuracy.” [source](https://huggingface.co/funasr/paraformer-zh)

### Parakeet Redux

**neural-model** · by Moondream · 149M (ternary) params · needs about 0.4 GB of memory (estimate) · runs on cpu, apple, browser · licence: CC-BY-4.0 · released 2026-09 · active

- **What it does:** A ternary-weight compression of Parakeet v3 into a 178 MB model aimed at CPUs and Apple silicon; community WebGPU demos run it in the browser.
- **Good at:** Multilingual transcription on laptops, phones and in the browser with a tiny download.
- **Weak at:** Less accurate than the full-precision model by the maker's own framing; very new runtime.
- **Research note (no link, unverified):** Several independent WebGPU and WASM Spaces appeared within weeks, which suggests the browser-demo crowd likes it.
- **Links:** [Hugging Face](https://huggingface.co/moondream/parakeet-redux)
- **Popularity:** 339 Hugging Face likes · 11,541 recent downloads · licence on record: cc-by-4.0

### Parakeet TDT 0.6B v2

**neural-model** · by NVIDIA · 0.6B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-4.0 · released 2025-05 · maintained

- **What it does:** The English-only predecessor of v3 with punctuation, capitalisation and word timestamps.
- **Good at:** English transcription speed; widely packaged (MLX, ONNX, GGUF) so it runs almost everywhere.
- **Weak at:** English only; v3 now covers more languages with the same architecture.
- **What people say:** One commenter found Parakeet better than Whisper large-v3 for English but noted the English-only limit as the drawback.
- **Links:** [Hugging Face](https://huggingface.co/mlx-community/parakeet-tdt-0.6b-v2)
- **Family** (as declared on Hugging Face): fine-tuned from [Parakeet TDT 0.6B v2 (English)](../tiny-tinyml-on-device/tiny-speech-recognition-cpu-phone.md#parakeet-tdt-06b-v2-english)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44379688)
- **Popularity:** 48 Hugging Face likes · 716,026 recent downloads · licence on record: cc-by-4.0

### Parakeet TDT 0.6B v3

**neural-model** · by NVIDIA · 0.6B (627M) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-4.0 · released 2025-08 · active

- **What it does:** A FastConformer transducer (TDT) that transcribes 25 European languages with automatic language detection, punctuation and word timestamps.
- **Good at:** Fast batch and long-form transcription of English and major European languages on modest hardware; commercial-friendly licence; few phantom phrases on silence.
- **Weak at:** No Chinese, Japanese, Korean or Arabic; heavier accents and dialects degrade; the reference route is NVIDIA NeMo, which is a big install (GGUF and MLX ports exist).
- **What people say:** Dictation-app builders (Handy, MacWhisper, MacParakeet users) say it feels better than Whisper for English and is about twice as fast on an M1; others keep returning to Whisper large for noisy or accented audio and for languages outside its 25. A deaf accessibility tester reported good results with it for live captions.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3) · [Paper](https://arxiv.org/abs/2509.14128)
- **Family** (as declared on Hugging Face): others here built on it: [Phonon-2](../speech-audio/speech-to-text-offline-transcription.md#phonon-2), [FluidAudio (Parakeet, Kokoro, Silero VAD and diarization as Core ML)](../ecosystems-hubs-catalogs/apple-core-ml-models-and-foundation-models-adapters.md#fluidaudio-parakeet-kokoro-silero-vad-and-diarization-as-core-ml), [MediaPipe Audio Transcriber (Parakeet TDT 0.6B v3 INT8)](../ecosystems-hubs-catalogs/mediapipe-task-bundles.md#mediapipe-audio-transcriber-parakeet-tdt-06b-v3-int8)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47258801) · [2](https://news.ycombinator.com/item?id=47680309) · [3](https://news.ycombinator.com/item?id=45923352) · [4](https://news.ycombinator.com/item?id=48703848) · [5](https://www.onresonant.com/resources/local-stt-models-2026)
- **Popularity:** 1,312 Hugging Face likes · 552,485 recent downloads · licence on record: cc-by-4.0

### Parakeet Ultra

**neural-model** · by Moondream · 0.6B (627M) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: CC-BY-4.0 · released 2026-09 · active

- **What it does:** A post-trained version of Parakeet TDT 0.6B v3 with the same architecture and tokenizer, tuned for noise, long-form audio and the 25 languages; runs fastest in Moondream's Photon runtime, with community GGUF builds for CPU.
- **Good at:** Drop-in upgrade of Parakeet v3 for noisy and long audio; the base for other fine-tunes (Fluid Speech Pro).
- **Weak at:** Best speed needs the Photon runtime; the accuracy claims come from the maker's own tests.
- **What people say:** Appears in Russian ASR comparison tables and in community ASR leaderboards but there is little hands-on discussion yet.
- **Links:** [Hugging Face](https://huggingface.co/moondream/parakeet-ultra) · [Home](https://moondream.ai/blog/introducing-parakeet-redux-and-ultra)
- **Family** (as declared on Hugging Face): others here built on it: [Fluid Speech Pro](../speech-audio/speech-to-text-offline-transcription.md#fluid-speech-pro)
- **Discussion:** [1](https://huggingface.co/ai-sage/GigaAM-v4)
- **Popularity:** 186 Hugging Face likes · 16,209 recent downloads · licence on record: cc-by-4.0

### Phi-4-multimodal-instruct (speech mode)

**neural-model** · by Microsoft · 5.6B params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: MIT · released 2025-02 · maintained

- **What it does:** A 5.6B multimodal model that accepts audio and does transcription, speech translation and spoken-question answering alongside vision and text; usable at 4-bit in about 4-6 GB.
- **Good at:** One model for transcribe, translate and summarise audio; MIT licence.
- **Weak at:** Slower and less accurate at pure transcription than dedicated ASR models; the audio path is awkward in some runtimes.
- **Research note (no link, unverified):** Practitioners typically pick a dedicated ASR model for transcripts and use this only when they also want reasoning over audio.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/Phi-4-multimodal-instruct)
- **Popularity:** 1,618 Hugging Face likes · 74,720 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “With Phi-4-multimodal-instruct, a single new open model has been trained across text, vision, and audio, meaning that all inputs and outputs are processed by the same neural network.” [source](https://huggingface.co/microsoft/Phi-4-multimodal-instruct)

### Phonon-2

**neural-model** · by Fermion Research · 0.6B distilled and quantized (164 MB download) params · needs about 0.5 GB of memory (estimate) · runs on apple, cpu · licence: CC-BY-4.0 · released 2026-09 · active

- **What it does:** An English-only compression of Parakeet TDT 0.6B v3 shipped as a roughly 164 MB MLX model, aimed at on-device dictation on Apple Silicon and fast CPU batch work.
- **Good at:** Keeps most of Parakeet v3 English accuracy at a fraction of the download; very fast on M-series Macs; permissive licence inherited from Parakeet.
- **Weak at:** English only; MLX-first so the Linux and Windows path is thinner; speed and accuracy figures on the card are the author own.
- **Research note (no link, unverified):** Appears as the headline small model in the card comparisons against Parakeet Redux and Canary 180M Flash.
- **Links:** [Hugging Face](https://huggingface.co/FermionResearch/Phonon-2)
- **Family** (as declared on Hugging Face): quantized from [Parakeet TDT 0.6B v3 (and v2)](../ecosystems-hubs-catalogs/nvidia-ngc-riva-tao.md#parakeet-tdt-06b-v3-and-v2)
- **Popularity:** 381 Hugging Face likes · 2,738 recent downloads · licence on record: cc-by-4.0

### Qwen3-ASR 0.6B

**neural-model** · by Alibaba Qwen · 0.6B (938M incl. encoder) params · needs about 2 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** The small sibling of Qwen3-ASR with the same language identification and dialect coverage, tuned for throughput.
- **Good at:** Cheap many-stream serving and CPU or laptop use; base for community fine-tunes such as Rumble-2-Flash.
- **Weak at:** Less accurate than the 1.7B on hard audio.
- **Research note (no link, unverified):** Over 10 million downloads on the Hub; the GGUF conversion by handy-computer is among the most downloaded speech files, so dictation apps clearly use it.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-ASR-0.6B)
- **Family** (as declared on Hugging Face): others here built on it: [Rumble-2-Flash](../speech-audio/speech-to-text-offline-transcription.md#rumble-2-flash)
- **Popularity:** 395 Hugging Face likes · 242,841 recent downloads · licence on record: apache-2.0

### Qwen3-ASR 1.7B

**neural-model** · by Alibaba Qwen · 1.7B (2.35B incl. encoder) params · needs about 5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** An audio-LLM transcriber built on Qwen3-Omni that identifies the language and transcribes about 30 languages plus 22 Chinese dialects, with one model for streaming and offline use and an optional forced-aligner for timestamps.
- **Good at:** Chinese dialects and accents, noisy audio and mixed content; permissive licence; strong vLLM serving; GGUF and MLX ports.
- **Weak at:** Heavier than Parakeet; no whisper.cpp path at launch; one commenter saw it trail Parakeet on Russian crowd speech.
- **What people say:** HN users run it for local STT on Apple Silicon via MLX and in live Zoom transcription pipelines with Silero VAD and pyannote; a startup claims the lowest latency endpoint for it.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-ASR-1.7B) · [Paper](https://arxiv.org/abs/2601.21337)
- **Family** (as declared on Hugging Face): others here built on it: [Confucius4-R2T2](../speech-audio/streaming-speech-to-text.md#confucius4-r2t2)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49699267) · [2](https://news.ycombinator.com/item?id=47224295)
- **Popularity:** 1,251 Hugging Face likes · 1,931,213 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50373463) · [2](https://news.ycombinator.com/item?id=49661536)

### Rumble-2-Flash

**neural-model** · by Reson8 · 0.5B params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** A fine-tune of Qwen3-ASR-0.6B covering about 45 languages with native Transformers and vLLM support.
- **Good at:** Small multilingual transcriber with a clean HF and vLLM interface.
- **Weak at:** Very new; independent comparisons are scarce.
- **Research note (no link, unverified):** Mostly seen on the Open ASR leaderboard Spaces.
- **Links:** [Hugging Face](https://huggingface.co/Reson8/Rumble-2-Flash)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-ASR (0.6B and 1.7B)](../ecosystems-hubs-catalogs/modelscope.md#qwen3-asr-06b-and-17b)
- **Popularity:** 197 Hugging Face likes · 5,005 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Speech recognition model with native Hugging Face Transformers and vLLM support.” [source](https://huggingface.co/Reson8/Rumble-2-Flash)

### SenseVoice-Small

**neural-model** · by Alibaba Tongyi (FunAudioLLM) · 234M params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, mcu, phone · licence: FunASR model licence (other; check MODEL_LICENSE) · released 2024-07 · maintained

- **What it does:** A non-autoregressive model that does recognition, language ID, speech emotion tags and audio-event tags for Chinese, Cantonese, English, Japanese and Korean in one pass.
- **Good at:** Very fast on CPU, particularly Chinese and Cantonese; ships as a single GGUF binary with built-in VAD; embedded builds via sherpa-onnx.
- **Weak at:** Only five languages; event tagging is coarse and limited to one event per utterance.
- **What people say:** A long sherpa-onnx issue shows people cross-compiling it onto RK3568 embedded boards, so it is a favourite for edge devices.
- **Links:** [Hugging Face](https://huggingface.co/FunAudioLLM/SenseVoiceSmall) · [Repo](https://github.com/FunAudioLLM/SenseVoice) · [Paper](https://arxiv.org/abs/2407.04051)
- **Discussion:** [1](https://github.com/k2-fsa/sherpa-onnx/issues/1430)
- **Popularity:** 9,863 GitHub stars · 519 Hugging Face likes · 25,266 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “The SenseVoice-Small model deploys a non-autoregressive end-to-end architecture, resulting in extremely low inference latency.” [source](https://huggingface.co/FunAudioLLM/SenseVoiceSmall)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “However, due to limitations in training data and methodology, its event classification performance has some gaps compared to specialized AED models.” [source](https://huggingface.co/FunAudioLLM/SenseVoiceSmall)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41828467) · [2](https://github.com/QwenAudio/SenseVoice/pull/26)

### VibeVoice-ASR

**neural-model** · by Microsoft · 8.7B params · needs about 10 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2026-01 · active

- **What it does:** A single-pass long-form transcriber that handles up to 60 minutes of audio and outputs speaker, timestamp and text with customizable hotwords in 50+ languages.
- **Good at:** Hour-long meetings and podcasts without chunking, with built-in who-spoke-when.
- **Weak at:** Bf16 weights are about 17 GB, so it only fits 16 GB when quantized to 8 bits or below; heavy.
- **Research note (no link, unverified):** Hugely downloaded (7 million) with many Spaces.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/VibeVoice-ASR) · [Repo](https://github.com/microsoft/VibeVoice) · [Paper](https://arxiv.org/abs/2601.18184)
- **Popularity:** 57,677 GitHub stars · 1,330 Hugging Face likes · 685,668 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “VibeVoice-ASR is a unified speech-to-text model designed to handle 60-minute long-form audio in a single pass, generating structured transcriptions containing Who (Speaker), When (Timestamps), and What (Content), with support for Customized Hotwords and over 50 languages.” “Unlike conventional ASR models that slice audio into short chunks (often losing global context), VibeVoice ASR accepts up to 60 minutes of continuous audio input within 64K token length.” [source](https://huggingface.co/microsoft/VibeVoice-ASR)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47935982) · [2](https://news.ycombinator.com/item?id=46890241)

### Voxtral Mini 3B

**neural-model** · by Mistral AI · 3B params · needs about 9.5 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2025-07 · maintained

- **What it does:** An audio-in language model that transcribes in eight languages and can also answer questions about or summarise the audio within a 32k context (about 30 minutes of audio).
- **Good at:** Transcription plus summarisation or Q&A in one step.
- **Weak at:** About 9.5 GB in bf16 (less when quantized); weaker on multi-speaker meetings than much smaller dedicated models.
- **What people say:** One roundup picks it only when you want transcription and understanding together, and found it behind smaller specialists on meetings.
- **Links:** [Home](https://mistral.ai/news/voxtral-transcribe-2)
- **Discussion:** [1](https://localaimaster.com/blog/best-local-speech-to-text-models)

### Whisper large-v3

**neural-model** · by OpenAI · 1.55B params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser · licence: MIT for the OpenAI release; the Hugging Face card for large-v3 lists Apache-2.0 · released 2023-11 · maintained

- **What it does:** The multilingual encoder-decoder transcriber and translator covering about 99 languages.
- **Good at:** Widest language coverage, speech translation to English, and by far the largest ecosystem of wrappers, quantizations and fine-tunes.
- **Weak at:** Invents text during silence or music, is batch-oriented rather than streaming, and is slower and larger than newer models.
- **What people say:** Reviewers repeatedly call the silence hallucination a production blocker for live dictation, but many daily users still keep Whisper large for noisy or accented audio and for languages Parakeet does not cover.
- **Links:** [Hugging Face](https://huggingface.co/openai/whisper-large-v3) · [Repo](https://github.com/openai/whisper) · [Paper](https://arxiv.org/abs/2212.04356)
- **Family** (as declared on Hugging Face): others here built on it: [Whisper-large-v3 speech emotion classifier (firdhokk)](../speech-audio/speaker-traits-age-gender-emotion-from-voice.md#whisper-large-v3-speech-emotion-classifier-firdhokk), [Whisper large-v3-turbo (as dictation engine)](../how-people-use-them-app-level-categories/desktop-dictation-apps.md#whisper-large-v3-turbo-as-dictation-engine)
- **Discussion:** [1](https://www.onresonant.com/resources/local-stt-models-2026) · [2](https://localaimaster.com/blog/best-local-speech-to-text-models) · [3](https://news.ycombinator.com/item?id=47680309) · [4](https://news.ycombinator.com/item?id=45923352)
- **Popularity:** 114,048 GitHub stars · 6,517 Hugging Face likes · 2,986,293 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49474963) · [2](https://news.ycombinator.com/item?id=49358916) · [3](https://news.ycombinator.com/item?id=49478555)

### Whisper large-v3-turbo

**neural-model** · by OpenAI · 0.8B (809M) params · needs about 2.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser · licence: MIT · released 2024-10 · maintained

- **What it does:** Large-v3 with the decoder cut from 32 layers to 4, giving several times the speed for a small accuracy cost; it does not translate.
- **Good at:** The practical default Whisper: quick, around 6 GB in fp16 and far less quantized, 99 languages.
- **Weak at:** No translation task; same silence hallucination habit as other Whisper models.
- **What people say:** One benchmark-minded commenter measured Parakeet v3 only slightly better and about twice as fast on an M1; many guides still name large-v3-turbo as the safest all-round local choice.
- **Links:** [Hugging Face](https://huggingface.co/openai/whisper-large-v3-turbo)
- **Family** (as declared on Hugging Face): fine-tuned from [Whisper large-v3](../speech-audio/speech-to-text-offline-transcription.md#whisper-large-v3); others here built on it: [Swiss German Whisper-large-v3-turbo fine-tune](../speech-audio/low-resource-and-dialect-speech-recognition.md#swiss-german-whisper-large-v3-turbo-fine-tune), [Whisper and Parakeet on the Ryzen AI NPU (amd/whisper-*-onnx-npu, NPU-Whisper-Base-Small)](../ecosystems-hubs-catalogs/amd-ryzen-ai-vitis-ai.md#whisper-and-parakeet-on-the-ryzen-ai-npu-amdwhisper--onnx-npu-npu-whisper-base-small), [Lite-Whisper](../speech-audio/speech-to-text-offline-transcription.md#lite-whisper), [LAION Whisper Large v3 Turbo Audio Captioner (BUD-E)](../speech-audio/audio-captioning.md#laion-whisper-large-v3-turbo-audio-captioner-bud-e)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47258801) · [2](https://localaimaster.com/blog/best-local-speech-to-text-models)
- **Popularity:** 3,496 Hugging Face likes · 4,291,802 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50034097) · [2](https://news.ycombinator.com/item?id=48536021)

### Whisper tiny / base / small / medium

**neural-model** · by OpenAI · 39M-769M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser · licence: MIT · released 2022-09 · maintained

- **What it does:** The small Whisper sizes, from 75 MB on disk (tiny) to about 1.5 GB (medium), including English-only variants.
- **Good at:** Raspberry Pi, phone and in-browser transcription; commonly used as the first stage of cheap pipelines.
- **Weak at:** Short commands and noisy audio are shaky at tiny and base; hallucinates on silence.
- **What people say:** A hobbyist building a chess-voice app found Whisper Tiny underperformed on short moves and put Silero VAD in front of the recognizer.
- **Links:** [Hugging Face](https://huggingface.co/openai/whisper-small) · [Repo](https://github.com/openai/whisper)
- **Family** (as declared on Hugging Face): others here built on it: [ESPnet multi-talker Whisper (AMI) and Qwen3-ASR diarization fine-tunes](../speech-audio/joint-transcription-diarization.md#espnet-multi-talker-whisper-ami-and-qwen3-asr-diarization-fine-tunes)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47995037)
- **Popularity:** 114,048 GitHub stars · 641 Hugging Face likes · 4,248,855 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “For speech recognition, the model predicts transcriptions in the *same* language as the audio.” “For speech translation, the model predicts transcriptions to a *different* language to the audio.” [source](https://huggingface.co/openai/whisper-small)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48533186) · [2](https://news.ycombinator.com/item?id=41962026) · [3](https://news.ycombinator.com/item?id=32931515)

### whisper.cpp

**library** · by ggml-org (Georgi Gerganov) · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser · licence: MIT · released 2022-10 · active

- **What it does:** A dependency-free C/C++ port of Whisper with quantization, Core ML, Metal, CUDA, Vulkan, ROCm and OpenVINO backends, a built-in Silero VAD option and a live-mic stream example.
- **Good at:** Running Whisper almost anywhere (Pi, phones, WebAssembly) with tiny memory: roughly 0.3 GB for tiny up to 3.9 GB for large.
- **Weak at:** Whisper-family weaknesses remain; the stream example is a chunked approximation, not true streaming.
- **What people say:** It is the backbone of most local dictation apps and is where newer models get ported first; one blog notes Qwen3-ASR initially had no whisper.cpp route.
- **Links:** [Hugging Face](https://huggingface.co/ggerganov/whisper.cpp) · [Repo](https://github.com/ggml-org/whisper.cpp)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45923352) · [2](https://www.onresonant.com/resources/local-stt-models-2026)
- **Popularity:** 55,809 GitHub stars · 1,716 Hugging Face likes · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50570433) · [2](https://news.ycombinator.com/item?id=50071395) · [3](https://news.ycombinator.com/item?id=50070754) · [4](https://news.ycombinator.com/item?id=50373071)

### WhisperX

**library** · by m-bain (community) · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-2-Clause · released 2023 · maintained

- **What it does:** Wraps faster-whisper with forced alignment for accurate word timestamps and pyannote speaker diarization.
- **Good at:** Meeting and interview transcripts with who-said-what and tight word timing.
- **Weak at:** Diarization needs pyannote models that are gated on Hugging Face; Whisper hallucination still applies.
- **What people say:** Commenters value WhisperX for word-level timestamps and speaker labels. One team used it in a ticket-extraction pipeline but found it struggles with overlapping speech and quick language switches. Setup is a common complaint: one says it needs a downgraded FFmpeg, and another notes its pyannote dependency complicates scripted installs.
- **Links:** [Repo](https://github.com/m-bain/whisperX)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50782795) · [2](https://news.ycombinator.com/item?id=49512830) · [3](https://news.ycombinator.com/item?id=48822845) · [4](https://news.ycombinator.com/item?id=48178641)
- **Popularity:** 26,435 GitHub stars · licence on record: BSD-2-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “This repository provides fast automatic speech recognition (70x realtime with large-v2) with word-level timestamps and speaker diarization.” “WhisperX uses dynamic programming for phoneme alignment.” [source](https://github.com/m-bain/whisperX)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50557135) · [2](https://github.com/m-bain/whisperX/issues/232)

### Whistle

**neural-model** · by Cactus Compute · tiny (16.9 MB file) params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser, apple · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** A 16.9 MB speech model for transcription, word timestamps and speech embeddings in seven languages (en, de, fr, es, it, nl, pl), run through the Cactus engine on plain CPU or in the browser via WebAssembly.
- **Good at:** Smallest usable STT model in the catalogue; near-instant first token on CPU; fine for short voice commands and dictation of up to 30 seconds.
- **Weak at:** Clips are limited to about 30 seconds; seven languages; accuracy claims come from the vendor and independent comparisons against Whisper base are mixed.
- **What people say:** Launch coverage and the Hacker News mirror (244 points, 67 comments) were enthusiastic about the size; commentators asked for independent verification of the accuracy and speed claims and noted the licence wording in write-ups was not always consistent.
- **Links:** [Hugging Face](https://huggingface.co/Cactus-Compute/whistle) · [Repo](https://github.com/cactus-compute/cactus)
- **Discussion:** [1](https://notes.nicolasdeville.com/ai/cactus-whistle) · [2](https://runtimewire.com/article/cactus-whistle-16-9mb-local-speech-model) · [3](https://andrew.ooo/answers/cactus-whistle-vs-whisper-base-vs-moonshine-tiny-on-device-speech-to-text-2026/)
- **Popularity:** 15,050 GitHub stars · 551 Hugging Face likes · 80,200 recent downloads · licence on record: apache-2.0

### Cohere Transcribe 03-2026

**neural-model** · by Cohere Labs · 2.07B params · needs about 5 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 (gated: accept terms on Hugging Face) · released 2026-03 · superseded

- **What it does:** A 14-language transcriber with weights under Apache-2.0 that you can download once you accept the access terms; Arabic-specific and WebGPU builds exist.
- **Good at:** General multilingual transcription; popular (millions of downloads) and supported in dictation apps.
- **Weak at:** Gated download; custom code on the card; smaller language list than Whisper.
- **What people say:** Dictation-app makers list it alongside Parakeet and Whisper as a supported engine.
- **Links:** [Hugging Face](https://huggingface.co/CohereLabs/cohere-transcribe-03-2026)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49712720)
- **Popularity:** 1,261 Hugging Face likes · 78,347 recent downloads · licence on record: apache-2.0

### Kaldi

**classical-method** · by community (Johns Hopkins origin) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2011 · stale

- **What it does:** The classic HMM-GMM and chain-model speech recognition toolkit that most modern open recipes (Vosk, k2, icefall) descend from.
- **Good at:** Fully offline, tiny CPU footprint, huge recipe library for custom lexicons and domain-specific recognizers.
- **Weak at:** Hard to build and tune; development has moved to k2/icefall and neural toolkits.
- **Research note (no link, unverified):** Common advice in forums is to use Vosk or sherpa-onnx rather than raw Kaldi unless you need the recipes.
- **Links:** [Home](https://kaldi-asr.org/)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9160070) · [2](https://news.ycombinator.com/item?id=9159492) · [3](https://news.ycombinator.com/item?id=9024700) · [4](https://news.ycombinator.com/item?id=8770787)

### Lite-Whisper

**neural-model** · by efficient-speech · 0.6B-0.8B params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2025-02 · stale

- **What it does:** Whisper large-v3 and v3-turbo with low-rank compressed encoders to cut size and latency.
- **Good at:** Drop-in smaller encoder for Whisper pipelines.
- **Weak at:** Little uptake and few updates; faster-whisper quantization usually gets similar savings.
- **Research note (no link, unverified):** Low download counts suggest most users skipped it for CT2 builds.
- **Links:** [Hugging Face](https://huggingface.co/efficient-speech/lite-whisper-large-v3-turbo)
- **Family** (as declared on Hugging Face): fine-tuned from [Whisper large-v3-turbo (as dictation engine)](../how-people-use-them-app-level-categories/desktop-dictation-apps.md#whisper-large-v3-turbo-as-dictation-engine)
- **Popularity:** 13 Hugging Face likes · 134 recent downloads · licence on record: apache-2.0

## Where to watch

- Hugging Face Open ASR Leaderboard and community ASR leaderboard Spaces
- huggingface.co/nvidia, /Qwen, /moondream, /CohereLabs, /mistralai, /FunAudioLLM
- github.com/ggml-org/whisper.cpp and github.com/0xShug0/audio.cpp
- r/LocalLLaMA and Hacker News Show HN dictation-app threads
- github.com/cjpais/Handy discussions
- Open ASR Leaderboard on Hugging Face (follow, do not copy scores)
- csukuangfj sherpa-onnx model conversions on the Hub
- facebookresearch/omnilingual-asr
