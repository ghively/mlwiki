# Tiny speech recognition (CPU/phone)

*Family: [Tiny, TinyML & on-device](README.md) · 28 entries · maturity: moving-fast · researched 2026-12-10*

Turns speech into text with models small enough to run on an ordinary CPU, a Raspberry Pi, a browser tab or a phone, without a GPU or the cloud.

**Uses:** push-to-talk dictation apps; live captions on a laptop or phone; voice assistants on a Raspberry Pi or Home Assistant box; offline meeting and voice-note transcription; voice front end for small local LLM agents

## State of play

Whisper tiny/base/small (usually via whisper.cpp or faster-whisper) is still the default tiny recogniser because it is multilingual and runs everywhere, but it hallucinates on silence and needs chunking. The newer English-first and streaming families are eating into it: Moonshine (tiny 27M, streaming tiny 34M, small 123M) was built for live captioning on edge hardware, and the k2/icefall Zipformer family (Kroko, many community models) powers streaming ASR through sherpa-onnx. At the 0.6B end, NVIDIA Parakeet TDT v3, Nemotron 3.5 streaming and Qwen3-ASR 0.6B all run on a CPU or laptop GPU and are what dictation-app users now compare against Whisper large turbo; practitioners say Parakeet is faster but Whisper still wins on noisy, accented or unusual-language audio. Old Kaldi-era tools (Vosk, PocketSphinx) remain for tiny footprints and fixed-vocabulary work but have slowed down. Open problems: punctuation and casing in streaming mode, accented speech, low-resource languages at tiny sizes, and licences (several good models are non-commercial or share-alike). Second-pass additions: faster-whisper is the usual engine for Whisper on CPU and CUDA, Whisper large-v3-turbo remains the accuracy reference that people drop back to, and 2026 brought open streaming speech-LLMs (Voxtral Mini 4B Realtime, with C, Rust and MLX community runtimes) that are accurate but still too heavy for Pi-class boards. NVIDIA also publishes English-only (Parakeet v2, a 110M TDT-CTC), translation (Canary-1B-Flash) and speech-LLM (Canary-Qwen 2.5B) checkpoints under CC-BY. Meta MMS stays the only open option for a thousand-plus languages but is non-commercial.

## What's still missing

A small, streaming, multilingual recogniser under 100M parameters with good punctuation and accent robustness; most tiny models are English-only or need separate per-language downloads.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Canary-1B-Flash](#canary-1b-flash) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | CC-BY-4.0 | maintained |
| [Canary-Qwen-2.5B](#canary-qwen-25b) | neural-model | 5 GB | ≤16 GB | nvidia, cpu, apple | CC-BY-4.0 | maintained |
| [Cohere Transcribe 2 Nano](#cohere-transcribe-2-nano) | neural-model | 1.1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [Distil-Whisper (distil-small.en)](#distil-whisper-distil-smallen) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple, browser | MIT | maintained |
| [Distil-Whisper large-v3.5](#distil-whisper-large-v35) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, apple, browser | MIT | maintained |
| [faster-whisper](#faster-whisper) | library | 0.3 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [Fun-ASR-Nano](#fun-asr-nano) | neural-model | 2.4 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [GigaAM-v3](#gigaam-v3) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [Granite Speech 3.3 2B](#granite-speech-33-2b) | neural-model | 3 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [Kroko ASR (community English/Spanish/French/German/Portuguese models)](#kroko-asr-community-englishspanishfrenchgermanportuguese-models) | neural-model | 0.1 GB | ≤16 GB | cpu, phone, browser, mcu | Community models CC-BY-SA; separate paid commercial/OEM models | active |
| [MMS (mms-1b-all)](#mms-mms-1b-all) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | CC-BY-NC-4.0 (non-commercial) | maintained |
| [Moonshine (tiny/base and streaming tiny/small/medium)](#moonshine-tinybase-and-streaming-tinysmallmedium) | neural-model | 0.1 GB | ≤16 GB | cpu, apple, phone, browser, mcu, nvidia | MIT for English and the streaming models; legacy non-English non-streaming models use the non-commercial Moonshine Community Licence | active |
| [Nemotron 3.5 ASR Streaming 0.6B](#nemotron-35-asr-streaming-06b) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, apple, phone | OpenMDW-1.1 per the first-pass read of the card; the Hub licence tag just says "other", so read the card before commercial use | active |
| [Nemotron Speech Streaming EN 0.6B](#nemotron-speech-streaming-en-06b) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, apple | "other" on the Hub (NVIDIA model licence; read the card) | maintained |
| [Parakeet TDT 0.6B v2 (English)](#parakeet-tdt-06b-v2-english) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-4.0 | maintained |
| [Parakeet TDT 0.6B v3](#parakeet-tdt-06b-v3) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-4.0 | active |
| [Parakeet TDT-CTC 110M](#parakeet-tdt-ctc-110m) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | CC-BY-4.0 | maintained |
| [PocketSphinx](#pocketsphinx) | classical-method | 50 MB | ≤16 GB | cpu, phone | BSD-like (see repository LICENSE) | maintained |
| [Qwen3-ASR 0.6B](#qwen3-asr-06b) | neural-model | 2.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [SenseVoice-Small](#sensevoice-small) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, phone | FunASR MODEL_LICENSE (custom, 'other' on the Hub) | maintained |
| [sherpa-onnx](#sherpa-onnx) | library | 0.1 GB | ≤16 GB | cpu, phone, browser, npu, nvidia | Apache-2.0 | active |
| [Vosk](#vosk) | library | 0.1 GB | ≤16 GB | cpu, phone, browser | Apache-2.0 | maintained |
| [Voxtral Mini 3B (2507)](#voxtral-mini-3b-2507) | neural-model | 3 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 | maintained |
| [Voxtral Mini 4B Realtime](#voxtral-mini-4b-realtime) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | active |
| [wav2vec 2.0 base 960h](#wav2vec-20-base-960h) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, browser | Apache-2.0 | maintained |
| [Whisper large-v3-turbo](#whisper-large-v3-turbo) | neural-model | 1.6 GB | ≤16 GB | cpu, nvidia, amd, apple, browser | MIT | active |
| [Whisper tiny / base / small](#whisper-tiny--base--small) | neural-model | 0.15 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser | MIT (code and weights in the OpenAI repository; some Hugging Face model cards tag individual checkpoints Apache-2.0, e.g. whisper-small) | maintained |
| [whisper.cpp](#whispercpp) | library | 0.2 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser | MIT | active |

## Entries

### Canary-1B-Flash

**neural-model** · by NVIDIA · 0.81B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-4.0 · released 2025-03 · maintained

- **What it does:** A fast multitask FastConformer-Transformer that does English, German, French and Spanish transcription and speech translation between them.
- **Good at:** Translation plus transcription in one small model; commercial licence.
- **Weak at:** Four languages only; heavier than Parakeet for pure transcription.
- **What people say:** Commenters point out that it supports only four languages: English, German, Spanish and French.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/canary-1b-flash)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43428043)
- **Popularity:** 281 Hugging Face likes · 6,217 recent downloads · licence on record: cc-by-4.0

### Canary-Qwen-2.5B

**neural-model** · by NVIDIA · 2.56B params · needs about 5 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: CC-BY-4.0 · released 2025-06 · maintained

- **What it does:** A speech-augmented language model (FastConformer encoder plus Qwen3 decoder with LoRA) that transcribes English and can also summarise or answer questions about the audio.
- **Good at:** One model for transcription plus text tasks over the transcript, still 16 GB-friendly at 16-bit.
- **Weak at:** English only; heavier than dedicated ASR models; NeMo toolchain.
- **What people say:** One commenter wanted a local, Whisper-alternative version of this model, citing its speed and lower word error rate compared with Whisper.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/canary-qwen-2.5b)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-1.7B](../tiny-tinyml-on-device/tiny-language-models-100-600m.md#qwen3-17b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44945684)
- **Popularity:** 470 Hugging Face likes · 27,932 recent downloads · licence on record: cc-by-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Canary-Qwen is a Speech-Augmented Language Model (SALM) model with FastConformer Encoder and Transformer Decoder.” [source](https://huggingface.co/nvidia/canary-qwen-2.5b)

### Cohere Transcribe 2 Nano

**neural-model** · by Cohere Labs · 450M params · needs about 1.1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2026-12 · active

- **What it does:** A small open-weight speech recognition model for 14 languages that adds word-level timestamps, spoken-language detection, verbatim or clean transcripts, and forced alignment. It is the smaller sibling of Cohere Transcribe 2.
- **Good at:** Keeps the feature set of the larger Transcribe 2 release in a model of roughly 450M parameters, loaded through the standard transformers speech-to-text class on a CPU or an NVIDIA GPU.
- **Weak at:** Covers only the 14 languages listed on its model card. The model is very recent, so long-term use and community tooling are still forming.
- **What people say:** One commenter tested the Nano model against Parakeet TDT on their own dictation clips and found similar speed and mostly identical transcripts. Another says a CoreML build of Nano is noticeably slower on Apple M-series chips than other speech models.
- **Links:** [Hugging Face](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50822131) · [2](https://news.ycombinator.com/item?id=50802569)

### Distil-Whisper (distil-small.en)

**neural-model** · by Hugging Face · 166M small.en params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: MIT · released 2023-11 · maintained

- **What it does:** A distilled English-only Whisper with a much shallower decoder, used as a faster drop-in for transformers.js, faster-whisper and speculative decoding.
- **Good at:** English transcription in the browser or on CPU with lower latency than the matching Whisper checkpoint.
- **Weak at:** English only; inherits Whisper's silence hallucinations; superseded in many apps by Moonshine and Parakeet.
- **What people say:** Referred to by dictation-app builders as one of the 'small distilled Whisper' options that are fast but give up quality.
- **Links:** [Hugging Face](https://huggingface.co/distil-whisper/distil-small.en)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47680309)
- **Popularity:** 119 Hugging Face likes · 17,691 recent downloads · licence on record: mit
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Note: Distil-Whisper is currently only available for English speech recognition.” [source](https://huggingface.co/distil-whisper/distil-small.en)

### Distil-Whisper large-v3.5

**neural-model** · by Hugging Face (distil-whisper) · 0.76B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: MIT · released 2024-12 · maintained

- **What it does:** The large English-leaning distilled Whisper trained on far more data than earlier distil releases, intended for speculative decoding and fast long-form transcription.
- **Good at:** Close to large-v3 behaviour with a much shallower decoder; permissive licence.
- **Weak at:** Overlaps heavily with large-v3-turbo, which most people already have; downloads are small relative to turbo.
- **What people say:** One user alternates between Distil-Whisper large-v3.5 and Parakeet v3 in a local dictation app. They describe Parakeet v3 as very fast but making more errors, while Distil-Whisper large-v3.5 is a bit slower.
- **Links:** [Hugging Face](https://huggingface.co/distil-whisper/distil-large-v3.5)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46741885)
- **Popularity:** 98 Hugging Face likes · 5,731 recent downloads · licence on record: mit

### faster-whisper

**library** · by SYSTRAN · n/a (runs Whisper checkpoints) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023-02 · active

- **What it does:** A reimplementation of Whisper inference on CTranslate2 with int8 and float16 quantisation, voice-activity filtering and word timestamps; the backend of many transcription tools and diarisation projects.
- **Good at:** Much faster and lighter than the reference Whisper code on both CPU and GPU, with the same accuracy; Python-first and easy to embed; ready-made converted checkpoints for every Whisper size including large-v3-turbo and distil models.
- **Weak at:** Still Whisper underneath (silence hallucinations, 30-second windows); no Apple Metal path (people use whisper.cpp or MLX there); CUDA library version mismatches are a common install snag.
- **What people say:** On the original Hacker News launch thread people asked how it compares with whisper.cpp with cuBLAS and wanted a C/C++ port, and several named it as the engine inside diarisation and web-app projects; it is still pushed to weekly and has about 27k stars.
- **Links:** [Hugging Face](https://huggingface.co/Systran/faster-whisper-small) · [Repo](https://github.com/SYSTRAN/faster-whisper)
- **Discussion:** [1](https://news.ycombinator.com/item?id=36808698)
- **Popularity:** 27,195 GitHub stars · 84 Hugging Face likes · 7,806,570 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49358916) · [2](https://news.ycombinator.com/item?id=49253849) · [3](https://news.ycombinator.com/item?id=49989374)

### Fun-ASR-Nano

**neural-model** · by Alibaba (FunAudioLLM) · nano-class (size not stated on the page read) params · needs about 2.4 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2025-12 · active

- **What it does:** A small multilingual speech-LLM recogniser from the FunASR team that follows SenseVoice and Paraformer.
- **Good at:** Chinese and English speech with an Apache licence.
- **Weak at:** Little independent testing; parameter count not confirmed.
- **Research note (no link, unverified):** Hub shows 242 likes and a few thousand downloads.
- **Links:** [Hugging Face](https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512)
- **Popularity:** 244 Hugging Face likes · 3,276 recent downloads · licence on record: apache-2.0

### GigaAM-v3

**neural-model** · by Sber / ai-sage · 220-240M params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2025-11 · active

- **What it does:** A Conformer foundation model pretrained on Russian speech with CTC and RNN-T heads, including variants that add punctuation and text normalisation.
- **Good at:** The strongest open Russian option, including call-centre and disordered-speech domains; permissive licence.
- **Weak at:** Russian-first; model-card comparisons are the authors' own.
- **Research note (no link, unverified):** Appears in the Hub's trending ASR lists with a v4 and a multilingual v2 following.
- **Links:** [Hugging Face](https://huggingface.co/ai-sage/GigaAM-v3)
- **Popularity:** 227 Hugging Face likes · 420,681 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “GigaAM-v3 is a Conformer-based foundation model with 220–240M parameters, pretrained on diverse Russian speech data using the HuBERT-CTC objective.” [source](https://huggingface.co/ai-sage/GigaAM-v3)

### Granite Speech 3.3 2B

**neural-model** · by IBM · about 3B counted by the Hub params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2025-04 · maintained

- **What it does:** A speech-LLM from IBM that transcribes and translates speech and is meant to be paired with a Granite language model.
- **Good at:** Enterprise-friendly licence; English plus several European and Asian languages.
- **Weak at:** Heavier than most listed recognisers; small community.
- **Research note (no link, unverified):** Hub shows about 19k downloads.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-speech-3.3-2b)
- **Family** (as declared on Hugging Face): fine-tuned from [ibm-granite/granite-3.3-2b-instruct](https://huggingface.co/ibm-granite/granite-3.3-2b-instruct)
- **Popularity:** 57 Hugging Face likes · 19,118 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Granite-speech-3.3-2b is a compact and efficient speech-language model, specifically designed for automatic speech recognition (ASR) and automatic speech translation (AST).” [source](https://huggingface.co/ibm-granite/granite-speech-3.3-2b)
- **When to use it, from the project's page** (picked by a model, not rewritten): “The model is intended to be used in enterprise applications that involve processing of speech inputs.” [source](https://huggingface.co/ibm-granite/granite-speech-3.3-2b)

### Kroko ASR (community English/Spanish/French/German/Portuguese models)

**neural-model** · by Banafo · 65.7M (English) params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser, mcu · licence: Community models CC-BY-SA; separate paid commercial/OEM models · released 2025-08 · active

- **What it does:** Streaming Zipformer transducer models released through sherpa-onnx with Android and WebAssembly demos; the English model is also the base of the ESP32-P4 microcontroller port.
- **Good at:** Low-latency streaming with small CPU cost, in the browser or on a phone, in five languages, with a clear free-vs-commercial split.
- **Weak at:** Share-alike weights complicate closed-source products; best models are the paid ones; the community has asked for more languages (French requests on the ESP32 port).
- **What people say:** A third party was able to squeeze it onto a microcontroller, which is the strongest recent sign of its practicality; otherwise community talk lives in the maker's own Discord and subreddit.
- **Links:** [Hugging Face](https://huggingface.co/Banafo/Kroko-ASR) · [Home](https://kroko.ai/)
- **Family** (as declared on Hugging Face): others here built on it: [esp32-pie-asr (Kroko English, 2/4-bit)](../tiny-tinyml-on-device/open-vocabulary-speech-recognition-on-microcontrollers.md#esp32-pie-asr-kroko-english-24-bit)
- **Discussion:** [1](https://github.com/BoumedineBillal/esp32-pie-asr/issues)
- **Popularity:** 98 Hugging Face likes · licence on record: other

### MMS (mms-1b-all)

**neural-model** · by Meta (FAIR) · 0.96B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-NC-4.0 (non-commercial) · released 2023-05 · maintained

- **What it does:** A wav2vec 2.0 model with per-language adapters covering over a thousand languages.
- **Good at:** The widest language coverage in an open recogniser; small adapter per language.
- **Weak at:** Non-commercial licence; accuracy uneven for rare languages.
- **Research note (no link, unverified):** About 280k downloads; commonly named as the starting point for low-resource languages.
- **Links:** [Hugging Face](https://huggingface.co/facebook/mms-1b-all)
- **Popularity:** 216 Hugging Face likes · 292,200 recent downloads · licence on record: cc-by-nc-4.0

### Moonshine (tiny/base and streaming tiny/small/medium)

**neural-model** · by Moonshine AI (Useful Sensors) · 27M tiny, 61M base; streaming 34M tiny (model card; the Hub counts about 44M for the tiny streaming checkpoint), 123M small, 245M medium params · needs about 0.1 GB of memory (estimate) · runs on cpu, apple, phone, browser, mcu, nvidia · licence: MIT for English and the streaming models; legacy non-English non-streaming models use the non-commercial Moonshine Community Licence · released 2024-10 · active

- **What it does:** Encoder-decoder transformer recognisers built for live, low-latency speech on edge hardware. The newer streaming line uses a sliding-window encoder so work happens while you are still speaking, and monolingual models exist for Spanish, German, Mandarin, Japanese, Korean, Vietnamese, Ukrainian, Arabic and Tagalog.
- **Good at:** Low-latency live captions and voice commands on small CPUs, Raspberry Pi and phones; compute scales with audio length rather than a fixed 30-second window; many languages as separate small models; Python, Android, iOS, WASM and C++ runtimes.
- **Weak at:** Quality on heavy accents or noisy audio is below the big Whisper models; the model card warns of repetition loops and tells you to cap output length; non-English legacy models carry a non-commercial licence; the English-first streaming code still has rough edges.
- **What people say:** Recent tracker traffic is mostly integration bugs: wrong wheel tags on Intel Macs, an Android SIGILL on very new Snapdragon chips, a hard-coded token-rate cap that truncates fast speech with speculative decoding, wrong word timestamps in streaming, WASM cache failures, and a question about the licence basis of the Llama-derived tokenizer. People are actively using it, not abandoning it.
- **Links:** [Hugging Face](https://huggingface.co/moonshine-ai/moonshine-streaming-tiny) · [Repo](https://github.com/moonshine-ai/moonshine) · [Paper](https://arxiv.org/abs/2410.15608)
- **Discussion:** [1](https://github.com/moonshine-ai/moonshine/issues)
- **Popularity:** 11,660 GitHub stars · 24 Hugging Face likes · 35,764 recent downloads · licence on record: mit

### Nemotron 3.5 ASR Streaming 0.6B

**neural-model** · by NVIDIA · 0.6B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: OpenMDW-1.1 per the first-pass read of the card; the Hub licence tag just says "other", so read the card before commercial use · released 2026-05 · active

- **What it does:** A cache-aware streaming FastConformer-RNNT in the Parakeet family covering around 35 languages with configurable latency; community GGUF, ONNX int4, CoreML int8 and LiteRT builds exist.
- **Good at:** Streaming multilingual recognition with a latency knob; lots of community conversions for CPU, Apple and phone use.
- **Weak at:** At 0.6B it is on the heavy side for phones and Pi-class boards; the reference path is NeMo.
- **What people say:** One commenter used this model for a local closed-caption overlay on Linux and said that was easy to build on top of it.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50532784)
- **Popularity:** 1,285 Hugging Face likes · 392,012 recent downloads · licence on record: other

### Nemotron Speech Streaming EN 0.6B

**neural-model** · by NVIDIA · 0.62B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: "other" on the Hub (NVIDIA model licence; read the card) · released 2025-12 · maintained

- **What it does:** The English-only cache-aware streaming FastConformer-RNNT that preceded the multilingual Nemotron 3.5 model.
- **Good at:** Low-latency English streaming with a latency setting.
- **Weak at:** English only; superseded by the 3.5 multilingual model for new work.
- **What people say:** One commenter uses it with their own ported inference and is happy with the results. Another says Parakeet is much faster on CPU and recommends it instead, though not more accurate than Whisper.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/nemotron-speech-streaming-en-0.6b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46889613) · [2](https://news.ycombinator.com/item?id=47367464) · [3](https://news.ycombinator.com/item?id=46641361)
- **Popularity:** 638 Hugging Face likes · 100,642 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “The model is based on the Cache-Aware FastConformer architecture with 24 encoder layers and an RNNT (Recurrent Neural Network Transducer) decoder.” [source](https://huggingface.co/nvidia/nemotron-speech-streaming-en-0.6b)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Nemotron-ASR-Streaming is an English, streaming Automatic Speech Recognition (ASR) engineered to deliver high-quality English transcription across both low-latency streaming and high-throughput batch workloads.” “It is designed for real-time speech-to-text applications where low latency is critical, such as voice assistants, live captioning, and conversational AI systems.” “This model is for transcription of English audio.” [source](https://huggingface.co/nvidia/nemotron-speech-streaming-en-0.6b)

### Parakeet TDT 0.6B v2 (English)

**neural-model** · by NVIDIA · 0.6B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-4.0 · released 2025-04 · maintained

- **What it does:** The English-only predecessor of Parakeet v3: a FastConformer-TDT transducer with punctuation, capitalisation and word timestamps, with CoreML, MLX and GGUF ports.
- **Good at:** Very fast English batch transcription; commercial-friendly licence; strong in dictation apps.
- **Weak at:** English only (v3 covers 25 European languages); NeMo is the reference install.
- **What people say:** Commenters praise Parakeet TDT 0.6B v2 as fast and accurate for on-device English transcription, and say it runs well on older laptops and an iPhone. One said they would pick Parakeet over Whisper in almost all situations, and a browser WebGPU port has been built for it.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2)
- **Family** (as declared on Hugging Face): superseded by [Parakeet TDT 0.6B v3 (and v2)](../ecosystems-hubs-catalogs/nvidia-ngc-riva-tao.md#parakeet-tdt-06b-v3-and-v2); others here built on it: [Parakeet TDT 0.6B v2](../speech-audio/speech-to-text-offline-transcription.md#parakeet-tdt-06b-v2)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50287289) · [2](https://news.ycombinator.com/item?id=48895258) · [3](https://news.ycombinator.com/item?id=48587153) · [4](https://news.ycombinator.com/item?id=49213472) · [5](https://news.ycombinator.com/item?id=47260168)
- **Popularity:** 1,589 Hugging Face likes · 108,772 recent downloads · licence on record: cc-by-4.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50071469)

### Parakeet TDT 0.6B v3

**neural-model** · by NVIDIA · 0.6B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-4.0 · released 2025-08 · active

- **What it does:** A FastConformer transducer that transcribes 25 European languages with automatic language detection, punctuation and word timestamps; GGUF, CoreML and MLX ports exist.
- **Good at:** Fast batch and long-form transcription on laptops and Apple Silicon; commercially usable licence; widely adopted in dictation apps.
- **Weak at:** No Chinese, Japanese, Korean or Arabic; users report it a little behind Whisper large turbo on noisy or accented audio; cannot be fine-tuned easily on Apple Silicon; reference route is the large NeMo install.
- **What people say:** Hacker News users report it as much faster than Whisper turbo on an M1 and 'hands down the fastest local models' via CoreML, with accuracy roughly comparable on clean audio; one dictation user switched back to Whisper large turbo because Parakeet felt 'subtly worse'.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3)
- **Family** (as declared on Hugging Face): others here built on it: [Phonon-2](../speech-audio/speech-to-text-offline-transcription.md#phonon-2), [FluidAudio (Parakeet, Kokoro, Silero VAD and diarization as Core ML)](../ecosystems-hubs-catalogs/apple-core-ml-models-and-foundation-models-adapters.md#fluidaudio-parakeet-kokoro-silero-vad-and-diarization-as-core-ml), [MediaPipe Audio Transcriber (Parakeet TDT 0.6B v3 INT8)](../ecosystems-hubs-catalogs/mediapipe-task-bundles.md#mediapipe-audio-transcriber-parakeet-tdt-06b-v3-int8)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47258801) · [2](https://news.ycombinator.com/item?id=47680309)
- **Popularity:** 1,312 Hugging Face likes · 552,485 recent downloads · licence on record: cc-by-4.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50568802) · [2](https://news.ycombinator.com/item?id=50074285) · [3](https://news.ycombinator.com/item?id=50015975)

### Parakeet TDT-CTC 110M

**neural-model** · by NVIDIA · 0.11B params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-4.0 · released 2024-09 · maintained

- **What it does:** A 110M-parameter English FastConformer with both TDT and CTC heads, the smallest NVIDIA ASR checkpoint.
- **Good at:** Small enough for CPU and Jetson-class devices; commercial-friendly licence.
- **Weak at:** English only; lower accuracy than the 0.6B models; older and not updated.
- **What people say:** One developer building an Android voice assistant said Parakeet is much, much better than Whisper for their pipeline. They made a 4-bit quant of the 110M model for weaker test devices.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/parakeet-tdt_ctc-110m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50568405)
- **Popularity:** 56 Hugging Face likes · 14,905 recent downloads · licence on record: cc-by-4.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “This model provides transcribed speech as a string for a given audio sample.” [source](https://huggingface.co/nvidia/parakeet-tdt_ctc-110m)

### PocketSphinx

**classical-method** · by Carnegie Mellon University (maintained by David Huggins-Daines) · n/a (HMM/GMM acoustic model plus n-gram language model) params · needs about 50 MB of memory (estimate) · runs on cpu, phone · licence: BSD-like (see repository LICENSE) · released 2000s · maintained

- **What it does:** A small C speech recogniser using classical hidden-Markov acoustic models and statistical language models, with Python bindings.
- **Good at:** Tiny footprint, keyword spotting and fixed grammars, runs on nearly anything with no neural runtime.
- **Weak at:** Poor on free dictation, noise and accents compared with any modern neural model.
- **Research note (no link, unverified):** Still maintained with thousands of commits and about 4k stars, kept alive mostly for grammar-constrained and embedded uses.
- **Links:** [Repo](https://github.com/cmusphinx/pocketsphinx)
- **Popularity:** 4,354 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9660617) · [2](https://news.ycombinator.com/item?id=9160070)

### Qwen3-ASR 0.6B

**neural-model** · by Qwen (Alibaba) · 0.6B backbone (about 0.94B counted by the Hub) params · needs about 2.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** A speech-LLM style recogniser in the Qwen3 family with a 0.6B and a 1.7B version; downstream apps already pair INT8 builds with sherpa-onnx.
- **Good at:** Multilingual recognition including Chinese with a permissive licence and heavy adoption.
- **Weak at:** Heavier than Moonshine or Zipformer; LLM-style decoder can loop on bad audio; fewer CPU-optimised runtimes than Whisper.
- **Research note (no link, unverified):** The Hub shows about 240k downloads for the 0.6B and 1.9M for the 1.7B sibling. A Hacker News post titled "Model Arena: Qwen3-ASR vs. faster-whisper in real time (the WER is not enough)" suggests builders are comparing it directly with Whisper in live use; that post was not opened.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-ASR-0.6B) · [Paper](https://arxiv.org/abs/2601.21337)
- **Family** (as declared on Hugging Face): others here built on it: [Rumble-2-Flash](../speech-audio/speech-to-text-offline-transcription.md#rumble-2-flash)
- **Popularity:** 395 Hugging Face likes · 242,841 recent downloads · licence on record: apache-2.0

### SenseVoice-Small

**neural-model** · by Alibaba FunAudioLLM / FunASR · about 234M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: FunASR MODEL_LICENSE (custom, 'other' on the Hub) · released 2024-07 · maintained

- **What it does:** A non-autoregressive recogniser for Mandarin, Cantonese, English, Japanese and Korean that also outputs emotion and audio-event tags; GGUF builds run as a single llama.cpp-based binary.
- **Good at:** Very fast CPU decoding for Chinese-language speech with extra emotion/event labels.
- **Weak at:** Five languages only; custom licence needs reading; fewer English-quality claims than Parakeet or Whisper.
- **What people say:** Commenters found SenseVoice-Small usable but clearly weaker than Whisper large v3, though its extra annotation output was interesting. One thought the claims of an advantage on Chinese and Cantonese were overstated.
- **Links:** [Hugging Face](https://huggingface.co/FunAudioLLM/SenseVoiceSmall)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41828467) · [2](https://news.ycombinator.com/item?id=41826943)
- **Popularity:** 519 Hugging Face likes · 25,266 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “The SenseVoice-Small model deploys a non-autoregressive end-to-end architecture, resulting in extremely low inference latency.” [source](https://huggingface.co/FunAudioLLM/SenseVoiceSmall)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “However, due to limitations in training data and methodology, its event classification performance has some gaps compared to specialized AED models.” [source](https://huggingface.co/FunAudioLLM/SenseVoiceSmall)

### sherpa-onnx

**library** · by k2-fsa (Next-gen Kaldi) · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser, npu, nvidia · licence: Apache-2.0 · released 2022 · active

- **What it does:** An offline speech toolkit on ONNX Runtime covering streaming and offline ASR, TTS, keyword spotting, VAD, diarization, speaker ID, language ID, audio tagging, denoising and source separation, with bindings for a dozen languages.
- **Good at:** The one runtime that runs Zipformer, Paraformer, SenseVoice, Whisper, Moonshine and Parakeet models and also TTS (Piper, Matcha, Kokoro, Supertonic) on Android, iOS, WearOS, Raspberry Pi, RISC-V, Rockchip and Qualcomm NPUs and the browser.
- **Weak at:** Large surface area means issues pile up (feature-extractor options ignored by offline streams, a reported websocket-server buffer overflow, diarization merging speakers on some CPUs); no microcontroller target.
- **What people say:** The tracker is very active with model-addition requests (small multilingual phone recogniser, Libra-TTS, NPU boards like the RK3572) and a few bug and security reports; maintainers add new models quickly.
- **Links:** [Repo](https://github.com/k2-fsa/sherpa-onnx)
- **Discussion:** [1](https://github.com/k2-fsa/sherpa-onnx/issues)
- **Popularity:** 16,401 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50287289) · [2](https://news.ycombinator.com/item?id=47331039)

### Vosk

**library** · by Alpha Cephei · about 50 MB small models params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser · licence: Apache-2.0 · released 2019 · maintained

- **What it does:** A Kaldi-based offline recogniser with small models for 20+ languages and bindings for Python, Java, Node, C#, Rust and Go.
- **Good at:** Truly tiny footprints, runtime-adjustable vocabularies, many languages, works on Raspberry Pi and Android.
- **Weak at:** Accuracy and robustness are well behind modern neural models; build and packaging issues are frequent.
- **What people say:** The tracker carries 550+ open issues and a user asking whether the project is still in development; recent threads are about missing Windows ARM64 wheels, an unresolved Google Play rejection and licence notices for the Android build.
- **Links:** [Repo](https://github.com/alphacep/vosk-api)
- **Discussion:** [1](https://github.com/alphacep/vosk-api/issues)
- **Popularity:** 15,302 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Vosk is an offline open source speech recognition toolkit.” [source](https://github.com/alphacep/vosk-api)

### Voxtral Mini 3B (2507)

**neural-model** · by Mistral AI · 4.7B counted by the Hub params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 · released 2025-07 · maintained

- **What it does:** An earlier Voxtral that transcribes and also answers questions about audio, built on a small Mistral language model.
- **Good at:** Transcription plus audio understanding with open weights.
- **Weak at:** Not streaming; heavier than dedicated ASR models.
- **What people say:** One commenter who tested many STT models on German, Italian and English meeting audio said Voxtral Mini 3B was the only local model that satisfied them. Others use it in the Handy app and in a fully local browser demo.
- **Links:** [Hugging Face](https://huggingface.co/mistralai/Voxtral-Mini-3B-2507)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49471856) · [2](https://news.ycombinator.com/item?id=44672133) · [3](https://news.ycombinator.com/item?id=50169020)
- **Popularity:** 681 Hugging Face likes · 532,101 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “It excels at speech transcription, translation and audio understanding.” “Dedicated transcription mode: Voxtral can operate in a pure speech transcription mode to maximize performance.” [source](https://huggingface.co/mistralai/Voxtral-Mini-3B-2507)

### Voxtral Mini 4B Realtime

**neural-model** · by Mistral AI · 4.4B params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** A streaming speech-to-text model with a configurable delay that Mistral released with open weights; community ports include a pure-C CPU runner, a Rust build that runs in a browser and an MLX version.
- **Good at:** Real-time multilingual transcription with an Apache licence and an unusually wide set of community runtimes.
- **Weak at:** At 4.4B parameters it needs about 3 GB even quantised, so it is not a Pi-class model; the pure-C port is reported too slow on a desktop CPU for dictation.
- **What people say:** The pure-C port thread reports an easy Linux build but no live microphone mode outside macOS, and one user found it too slow on an AMD 7800X3D and preferred voxtype or whisper.cpp for daily use; the Rust browser port drew over 400 points.
- **Links:** [Hugging Face](https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-2602)
- **Family** (as declared on Hugging Face): fine-tuned from [mistralai/Ministral-3-3B-Base-2512](https://huggingface.co/mistralai/Ministral-3-3B-Base-2512)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46954049) · [2](https://news.ycombinator.com/item?id=46954136)
- **Popularity:** 1,042 Hugging Face likes · 1,412,409 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50170351) · [2](https://news.ycombinator.com/item?id=50178093)

### wav2vec 2.0 base 960h

**neural-model** · by Meta (FAIR) · 94M params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: Apache-2.0 · released 2022-03 · maintained

- **What it does:** A self-supervised speech encoder fine-tuned with a CTC head for English letters; the classic starting point for fine-tuning custom or low-resource recognisers.
- **Good at:** Simple, small, easy to fine-tune; many language-specific community forks.
- **Weak at:** Letters only (no punctuation or casing), clearly behind Whisper-era models on zero-shot audio.
- **Research note (no link, unverified):** Still has about 1.5M monthly downloads on the Hub, mostly pipelines and fine-tune bases.
- **Links:** [Hugging Face](https://huggingface.co/facebook/wav2vec2-base-960h)
- **Family** (as declared on Hugging Face): others here built on it: [Community genre classifiers on the Hub (HuBERT and wav2vec2 GTZAN fine-tunes)](../speech-audio/music-tagging-key-mood-and-genre-analysis.md#community-genre-classifiers-on-the-hub-hubert-and-wav2vec2-gtzan-fine-tunes)
- **Popularity:** 410 Hugging Face likes · 1,461,307 recent downloads · licence on record: apache-2.0

### Whisper large-v3-turbo

**neural-model** · by OpenAI · 0.81B params · needs about 1.6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, browser · licence: MIT · released 2024-10 · active

- **What it does:** Large-v3 with the decoder cut from 32 layers to 4, giving near-large accuracy at a fraction of the compute; runs through whisper.cpp, faster-whisper, MLX and transformers.js.
- **Good at:** The robust multilingual default on a laptop or 8 GB GPU; copes with accents and noise better than the tiny/small checkpoints and than most newer fast models.
- **Weak at:** Not tiny (about 1.6 GB at 16-bit, about 0.8 GB quantised); same hallucination and chunking behaviour as all Whisper; not streaming.
- **What people say:** Dictation-app builders in the Hacker News threads already cited for this chunk keep returning to large-v3-turbo as the accuracy reference and go back to it when faster models feel subtly worse on accents; the Hub shows over 4M downloads.
- **Links:** [Hugging Face](https://huggingface.co/openai/whisper-large-v3-turbo)
- **Family** (as declared on Hugging Face): fine-tuned from [Whisper large-v3](../speech-audio/speech-to-text-offline-transcription.md#whisper-large-v3); others here built on it: [Swiss German Whisper-large-v3-turbo fine-tune](../speech-audio/low-resource-and-dialect-speech-recognition.md#swiss-german-whisper-large-v3-turbo-fine-tune), [Whisper and Parakeet on the Ryzen AI NPU (amd/whisper-*-onnx-npu, NPU-Whisper-Base-Small)](../ecosystems-hubs-catalogs/amd-ryzen-ai-vitis-ai.md#whisper-and-parakeet-on-the-ryzen-ai-npu-amdwhisper--onnx-npu-npu-whisper-base-small), [Lite-Whisper](../speech-audio/speech-to-text-offline-transcription.md#lite-whisper), [LAION Whisper Large v3 Turbo Audio Captioner (BUD-E)](../speech-audio/audio-captioning.md#laion-whisper-large-v3-turbo-audio-captioner-bud-e)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47680309)
- **Popularity:** 3,496 Hugging Face likes · 4,291,802 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50034097) · [2](https://news.ycombinator.com/item?id=50015742) · [3](https://news.ycombinator.com/item?id=48536021)

### Whisper tiny / base / small

**neural-model** · by OpenAI · 39M tiny, 74M base, 244M small params · needs about 0.15 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser · licence: MIT (code and weights in the OpenAI repository; some Hugging Face model cards tag individual checkpoints Apache-2.0, e.g. whisper-small) · released 2022-09 · maintained

- **What it does:** The original multilingual encoder-decoder speech recogniser; the small checkpoints trade accuracy for size and run through whisper.cpp, faster-whisper, transformers.js and many apps.
- **Good at:** Ninety-odd languages, translation to English, enormous tooling and ready-made quantised builds; the safe default when you do not know the language or audio.
- **Weak at:** The tiny and base checkpoints are noticeably worse than larger Whisper on noisy or accented audio; fixed 30-second windows mean chunking for long audio; hallucinated text on silence; not truly streaming.
- **What people say:** A dictation-app user on Hacker News says the smaller distilled Whisper models 'tend to suck' and recommends running voice activity detection first to drop junk audio; others say Whisper large turbo is still more robust on accents and noise than faster newer models.
- **Links:** [Hugging Face](https://huggingface.co/openai/whisper-tiny.en)
- **Family** (as declared on Hugging Face): others here built on it: [Whisper tiny.en (Transformers.js)](../ecosystems-hubs-catalogs/browser-runtimes-webllm-transformers-js-litert-lm.md#whisper-tinyen-transformersjs)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47680309) · [2](https://news.ycombinator.com/item?id=47258801)
- **Popularity:** 125 Hugging Face likes · 177,507 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Whisper is a pre-trained model for automatic speech recognition (ASR) and speech translation.” [source](https://huggingface.co/openai/whisper-tiny.en)
- **When to use it, from the project's page** (picked by a model, not rewritten): “For speech recognition, the model predicts transcriptions in the *same* language as the audio.” [source](https://huggingface.co/openai/whisper-tiny.en)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “We recommend against use in high-risk domains like decision-making contexts, where flaws in accuracy can lead to pronounced flaws in outcomes.” [source](https://huggingface.co/openai/whisper-tiny.en)

### whisper.cpp

**library** · by ggml-org (Georgi Gerganov) · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser · licence: MIT · released 2022-10 · active

- **What it does:** A dependency-light C/C++ runtime for Whisper models with quantised GGML builds, Core ML, Vulkan, CUDA and WebAssembly paths; the engine behind a large share of local dictation and captioning apps.
- **Good at:** Running Whisper tiny to large on almost any machine, including old GPUs and phones, from one small binary.
- **Weak at:** Inherits Whisper's hallucination and chunking behaviour; streaming accuracy is a recurring question; it is a Whisper runtime, not a place to find newer architectures.
- **What people say:** The discussion board is a showcase of apps built on it (Windows GUIs, macOS system-audio transcribers, Vulkan interview copilots), plus requests for official Windows CPU builds, benchmarks on legacy GPUs and an open question about streaming accuracy.
- **Links:** [Hugging Face](https://huggingface.co/ggerganov/whisper.cpp) · [Repo](https://github.com/ggml-org/whisper.cpp)
- **Discussion:** [1](https://github.com/ggml-org/whisper.cpp/discussions)
- **Popularity:** 55,809 GitHub stars · 1,716 Hugging Face likes · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50570433) · [2](https://news.ycombinator.com/item?id=50373071) · [3](https://news.ycombinator.com/item?id=50071395) · [4](https://news.ycombinator.com/item?id=50070754)

## Where to watch

- github.com/moonshine-ai/moonshine
- github.com/k2-fsa/sherpa-onnx and icefall
- NVIDIA NeMo ASR model collection
- Banafo Kroko
- handy-computer and other dictation-app GGUF packagers on Hugging Face
- r/LocalLLaMA and r/speechrecognition
- Hacker News threads on local dictation
- Mistral Voxtral community ports (voxtral.c, Rust browser runtime, voxmlx)
- Meta MMS and wav2vec 2.0 fine-tunes for low-resource languages
- FunAudioLLM / FunASR releases
