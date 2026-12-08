# Streaming speech-to-text

*Family: [Speech & audio](README.md) · 12 entries · maturity: moving-fast · researched 2026-12-02*

Produces words while the person is still speaking, with latency under a second, for live captions and voice agents.

**Uses:** voice agents and assistants; live captions and subtitles; real-time dictation; call-center assist; browser and phone voice input

## State of play

True streaming used to mean Kaldi-style engines such as Vosk and sherpa-onnx zipformers. In 2026 there are LLM-era options that stream natively: NVIDIA's cache-aware Nemotron 3.5 ASR Streaming (0.6B, 35 languages), Mistral's Voxtral Mini 4B Realtime (configurable delay from 240 ms to 2.4 s), Kyutai's delayed-streams STT, and Moonshine's streaming tiny/small/medium family. Qwen3-ASR and GigaAM v4 also advertise a streaming mode. Whisper is not designed for real-time use, so wrappers that chunk it (whisper-stream, WhisperLiveKit) trade accuracy and battery for liveness. The open problem is stable partial results (words that do not flip as more audio arrives), which Confucius4-R2T2 targets explicitly.

## What's still missing

Few open streaming models support more than about 35 languages with stable partial results; Whisper-based live pipelines remain approximations; low-latency streaming for Chinese dialects and code-switching in under 2 GB is thin.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Audio8 ASR Infinite](#audio8-asr-infinite) | neural-model | 9 GB | ≤16 GB | nvidia | Apache-2.0 | early |
| [Confucius4-R2T2](#confucius4-r2t2) | neural-model | 5 GB | ≤16 GB | nvidia | NetEase Model Use License Agreement (custom; code Apache-2.0) | active |
| [FunASR toolkit](#funasr-toolkit) | library | 0.5 GB | ≤16 GB | cpu, nvidia | MIT (code); models carry the FunASR model licence | active |
| [Kyutai STT 1B (en/fr)](#kyutai-stt-1b-enfr) | neural-model | 3 GB | ≤16 GB | nvidia, apple, browser | CC-BY-4.0 | maintained |
| [Kyutai STT 2.6B (en)](#kyutai-stt-26b-en) | neural-model | 6 GB | ≤16 GB | nvidia, apple | CC-BY-4.0 | maintained |
| [Moonshine streaming (tiny / small / medium)](#moonshine-streaming-tiny--small--medium) | neural-model | 0.5 GB | ≤16 GB | cpu, phone, browser, apple | MIT | active |
| [Moonshine Voice toolkit (incl. Micro)](#moonshine-voice-toolkit-incl-micro) | library | 0.1 GB | ≤16 GB | cpu, phone, browser, mcu, apple | MIT for code and models by default; legacy non-English non-streaming models non-commercial | active |
| [Nemotron 3.5 ASR Streaming 0.6B](#nemotron-35-asr-streaming-06b) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | OpenMDW-1.1 (permissive open-model licence) | active |
| [Parakeet realtime EOU 120M](#parakeet-realtime-eou-120m) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | NVIDIA Open Model License (other; check card) | active |
| [sherpa-onnx](#sherpa-onnx) | library | 0.1 GB | ≤16 GB | cpu, nvidia, phone, browser, mcu, npu | Apache-2.0 | active |
| [Vosk](#vosk) | library | 0.3 GB | ≤16 GB | cpu, phone, mcu | Apache-2.0 (most models Apache-2.0; some AGPL, GPL or CC-BY-NC-SA) | active |
| [Voxtral Mini 4B Realtime](#voxtral-mini-4b-realtime) | neural-model | 9 GB | ≤16 GB | nvidia, browser, cpu | Apache-2.0 | active |

## Entries

### Audio8 ASR Infinite

**neural-model** · by Edge0 · 4B params · needs about 9 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2026-09 · early

- **What it does:** A native streaming Chinese and English recognizer with selectable latency (240-560 ms) and a rolling KV cache so memory stays constant on endless audio.
- **Good at:** Designed for 24/7 captioning without drift; semantic VAD that tells thinking pauses from end of turn.
- **Weak at:** Needs an adapted vLLM build; 4B means about 9 GB; very new with only a few hundred downloads.
- **Research note (no link, unverified):** Too new for much community commentary.
- **Links:** [Hugging Face](https://huggingface.co/Edge0/Audio8-ASR-Infinite) · [Repo](https://github.com/Edge0-AI/Audio8-ASR-Infinite)
- **Popularity:** 132 GitHub stars · 535 Hugging Face likes · 357 recent downloads · licence on record: apache-2.0

### Confucius4-R2T2

**neural-model** · by NetEase Youdao · 1.7B (Qwen3-ASR-1.7B base) params · needs about 5 GB of memory (estimate) · runs on nvidia · licence: NetEase Model Use License Agreement (custom; code Apache-2.0) · released 2026-11 · active

- **What it does:** A stable-prefix streaming model built on Qwen3-ASR-1.7B so that text already shown does not change as more audio arrives.
- **Good at:** Live captions where flickering revisions are the main annoyance.
- **Weak at:** Custom model licence; very new; vLLM-oriented.
- **What people say:** Users ask how the quality-first and latency-first modes differ and whether chunk size and lookahead are the controls, and ask how to train it for languages such as Persian. One user got different evaluation results from the released script on WenetSpeech, and another notes that real-time output lacks inverse text normalization for numbers and ID digits.
- **Links:** [Hugging Face](https://huggingface.co/netease-youdao/Confucius4-R2T2) · [Repo](https://github.com/netease-youdao/Confucius4-R2T2)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-ASR (1.7B and 0.6B)](../long-tail-domains/subtitle-generation.md#qwen3-asr-17b-and-06b)
- **Discussion:** [1](https://github.com/netease-youdao/Confucius4-R2T2/issues/9) · [2](https://github.com/netease-youdao/Confucius4-R2T2/issues/1) · [3](https://github.com/netease-youdao/Confucius4-R2T2/issues/2) · [4](https://github.com/netease-youdao/Confucius4-R2T2/issues/7)
- **Popularity:** 924 GitHub stars · 493 Hugging Face likes · 32,702 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “Confucius4-R2T2 is a low-latency, high-accuracy stable-prefix streaming automatic speech recognition (ASR) model.” [source](https://huggingface.co/netease-youdao/Confucius4-R2T2)

### FunASR toolkit

**library** · by Alibaba ModelScope · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT (code); models carry the FunASR model licence · released 2022 · active

- **What it does:** A production toolkit for training and serving Paraformer, SenseVoice and Fun-ASR with streaming ASR, VAD, punctuation, diarization and emotion/event models plus runtime packages.
- **Good at:** Chinese-language streaming pipelines with VAD and punctuation included.
- **Weak at:** Chinese-centric documentation; model licence needs reading.
- **Research note (no link, unverified):** No fresh community threads read; frequently referenced from SenseVoice and Fun-ASR cards.
- **Links:** [Repo](https://github.com/modelscope/FunASR)
- **Popularity:** 21,203 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Industrial speech recognition toolkit for offline, streaming, and edge deployment.” [source](https://github.com/modelscope/FunASR)

### Kyutai STT 1B (en/fr)

**neural-model** · by Kyutai · 1B (989M) params · needs about 3 GB of memory (estimate) · runs on nvidia, apple, browser · licence: CC-BY-4.0 · released 2025-06 · maintained

- **What it does:** A delayed-streams-modeling transcriber for English and French with about 0.5 second delay and a semantic voice-activity head (in the Rust server), with PyTorch, MLX and WASM builds.
- **Good at:** Low-latency voice agents on a laptop or phone; the delayed-streams approach also powers Kyutai's TTS.
- **Weak at:** Only English and French; the semantic VAD is not in all implementations.
- **What people say:** Commenters call Kyutai's delayed-streams work promising for low-latency speech.
- **Links:** [Hugging Face](https://huggingface.co/kyutai/stt-1b-en_fr) · [Repo](https://github.com/kyutai-labs/delayed-streams-modeling) · [Paper](https://arxiv.org/abs/2509.08753) · [Home](https://kyutai.org/stt)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46731068)
- **Popularity:** 3,058 GitHub stars · 140 Hugging Face likes · licence on record: cc-by-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Kyutai STT is a decoder-only model for streaming speech-to-text.” [source](https://huggingface.co/kyutai/stt-1b-en_fr)
- **When to use it, from the project's page** (picked by a model, not rewritten): “The model can be used for streaming speech-to-text.” [source](https://huggingface.co/kyutai/stt-1b-en_fr)
- **Discussions that name it:** [1](https://github.com/kyutai-labs/delayed-streams-modeling/issues/90) · [2](https://github.com/kyutai-labs/delayed-streams-modeling/issues/4) · [3](https://github.com/kyutai-labs/delayed-streams-modeling/issues/53)

### Kyutai STT 2.6B (en)

**neural-model** · by Kyutai · 2.6B params · needs about 6 GB of memory (estimate) · runs on nvidia, apple · licence: CC-BY-4.0 · released 2025-06 · maintained

- **What it does:** The larger English-only Kyutai streaming recognizer with about 2.5 second delay for higher accuracy.
- **Good at:** More accurate streaming English when a 2.5 s delay is acceptable.
- **Weak at:** English only; slower to react than the 1B.
- **What people say:** Users ask how to fine-tune the streaming recognizer for other languages, one reports that the MLX build seems to lack the VAD head its demo expects, and another wants to run the moshi-server from a Python virtual environment.
- **Links:** [Hugging Face](https://huggingface.co/kyutai/stt-2.6b-en-trfs) · [Repo](https://github.com/kyutai-labs/delayed-streams-modeling)
- **Discussion:** [1](https://github.com/kyutai-labs/delayed-streams-modeling/issues/4) · [2](https://github.com/kyutai-labs/delayed-streams-modeling/issues/90) · [3](https://github.com/kyutai-labs/delayed-streams-modeling/issues/53)
- **Popularity:** 3,058 GitHub stars · 10 Hugging Face likes · 4,009 recent downloads · licence on record: cc-by-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Kyutai STT is a decoder-only model for streaming speech-to-text.” [source](https://huggingface.co/kyutai/stt-2.6b-en-trfs)
- **When to use it, from the project's page** (picked by a model, not rewritten): “This is a model for streaming speech-to-text (STT, also known as automatic speech recognition, ASR).” “The model can be used for streaming speech-to-text.” [source](https://huggingface.co/kyutai/stt-2.6b-en-trfs)

### Moonshine streaming (tiny / small / medium)

**neural-model** · by Moonshine AI · 44M-266M params · needs about 0.5 GB of memory (estimate) · runs on cpu, phone, browser, apple · licence: MIT · released 2026-02 · active

- **What it does:** Streaming encoder-decoder models that emit text as you speak, with English plus German, Vietnamese and other language variants.
- **Good at:** Low-latency on-device captions and voice commands; medium is reported to beat Whisper large-v3 on meeting audio at about a sixth of the size.
- **Weak at:** English-centric; smaller variants make more errors on hard audio.
- **What people say:** Roundups describe it as built for streaming with low hallucination risk; a Show HN built a Whisper-flow style dictation app on it.
- **Links:** [Hugging Face](https://huggingface.co/moonshine-ai/moonshine-streaming-medium) · [Repo](https://github.com/moonshine-ai/moonshine)
- **Discussion:** [1](https://www.onresonant.com/resources/local-stt-models-2026) · [2](https://localaimaster.com/blog/best-local-speech-to-text-models)
- **Popularity:** 11,660 GitHub stars · 36 Hugging Face likes · 37,426 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47189303) · [2](https://news.ycombinator.com/item?id=47297497) · [3](https://github.com/moonshine-ai/moonshine/issues/141)

### Moonshine Voice toolkit (incl. Micro)

**library** · by Moonshine AI · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser, mcu, apple · licence: MIT for code and models by default; legacy non-English non-streaming models non-commercial · released 2025 · active

- **What it does:** An on-device voice toolkit with streaming STT in about ten languages, text-to-speech in about sixteen, intent recognition, and a Micro build that targets a sub-500 KB footprint on RP2350-class microcontrollers.
- **Good at:** Python, iOS, Android, Raspberry Pi, WebAssembly and microcontroller targets from one project.
- **Weak at:** Micro accuracy is much lower than the full models; model variants are documented outside the GitHub README.
- **What people say:** The 570-point Hacker News thread loved the tiny size but asked for accuracy numbers, noted voice-pack sizes above the headline figure, and one commenter with a 20-command sub-500 KB recognizer saw confusions between similar sounds.
- **Links:** [Repo](https://github.com/moonshine-ai/moonshine)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48911793)
- **Popularity:** 11,660 GitHub stars
- **Discussions that name it:** [1](https://github.com/moonshine-ai/moonshine/issues/141) · [2](https://github.com/moonshine-ai/moonshine/issues/19) · [3](https://github.com/moonshine-ai/moonshine/pull/73) · [4](https://github.com/moonshine-ai/moonshine/issues/105) · [5](https://github.com/moonshine-ai/moonshine/issues/23)

### Nemotron 3.5 ASR Streaming 0.6B

**neural-model** · by NVIDIA · 0.6B (638M) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: OpenMDW-1.1 (permissive open-model licence) · released 2026-09 · active

- **What it does:** A cache-aware FastConformer RNN-T that streams transcription in 35 languages with selectable chunk sizes and language ID.
- **Good at:** Multilingual live transcription in one small model; widely downloaded and ported to GGUF.
- **Weak at:** Chunk size trades latency for accuracy; NeMo-centric tooling.
- **What people say:** Several community Spaces (Farsi fine-tune, live-call demos) built on it appeared quickly; no long-form field reports were read.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b)
- **Discussion:** [1](https://openwhispr.com/blog/parakeet-vs-whisper-vs-nemotron)
- **Popularity:** 1,285 Hugging Face likes · 392,012 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50532784)

### Parakeet realtime EOU 120M

**neural-model** · by NVIDIA · 0.12B params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: NVIDIA Open Model License (other; check card) · released 2025-10 · active

- **What it does:** A small cache-aware streaming FastConformer transducer that emits an end-of-utterance token along with the transcript, so it does transcription and turn endpointing in one pass.
- **Good at:** Very low latency and tiny; useful for voice agents on modest hardware; ONNX and CoreML ports exist.
- **Weak at:** English only; shorter context than the 0.6B streaming models.
- **Research note (no link, unverified):** Voice-agent builders pair it with Parakeet-sized batch models; community ONNX and CoreML conversions exist.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/parakeet_realtime_eou_120m-v1)
- **Popularity:** 164 Hugging Face likes · 1,657 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “Parakeet-Realtime-EOU-120m-v1 is a streaming speech recognition model that also performs end-of-utterance (EOU) detection.” [source](https://huggingface.co/nvidia/parakeet_realtime_eou_120m-v1)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Other Properties Related to Input: Single-channel audio in 16kHz sampling rate, at least 160ms duration is required.” [source](https://huggingface.co/nvidia/parakeet_realtime_eou_120m-v1)

### sherpa-onnx

**library** · by k2-fsa (Next-gen Kaldi) · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, phone, browser, mcu, npu · licence: Apache-2.0 · released 2022 · active

- **What it does:** An ONNX Runtime toolkit that runs streaming and offline ASR, TTS, VAD, diarization, keyword spotting and denoising from many model families (zipformer, Paraformer, Whisper, Parakeet, SenseVoice) on Raspberry Pi, RK-series NPUs, Android, iOS and the browser, from C++, Python, Go, Swift and more.
- **Good at:** The best single bridge from a trained speech model to an embedded or mobile deployment; tiny streaming zipformers for Cortex-A7-class CPUs.
- **Weak at:** Documentation is a long list of pretrained packages rather than a guide; model quality varies by package.
- **What people say:** Its issue tracker shows steady community ports (Supertonic TTS, DPDFNet denoiser, SenseVoice on RK3568).
- **Links:** [Repo](https://github.com/k2-fsa/sherpa-onnx)
- **Discussion:** [1](https://github.com/k2-fsa/sherpa-onnx/issues/1430)
- **Popularity:** 16,401 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50287289)

### Vosk

**library** · by Alpha Cephei · 31M-82M (small); up to 4.4 GB (big) params · needs about 0.3 GB of memory (estimate) · runs on cpu, phone, mcu · licence: Apache-2.0 (most models Apache-2.0; some AGPL, GPL or CC-BY-NC-SA) · released 2019 · active

- **What it does:** A Kaldi-based offline recognizer with 34 language sections, small 50 MB models needing about 300 MB RAM, a streaming API, speaker ID and runtime vocabulary changes in small models.
- **Good at:** Raspberry Pi, Android and embedded use; closed-vocabulary command recognition; instant streaming results.
- **Weak at:** Plainly less accurate on open dictation than Whisper or Parakeet; big models are fixed-vocabulary and need up to 16 GB.
- **What people say:** Mentioned alongside openWakeWord as a mature small-footprint option in the Moonshine Micro thread; still pushed daily on GitHub.
- **Links:** [Repo](https://github.com/alphacep/vosk-api) · [Home](https://alphacephei.com/vosk/models)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48911793)
- **Popularity:** 15,302 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Vosk is an offline open source speech recognition toolkit.” [source](https://github.com/alphacep/vosk-api)
- **Discussions that name it:** [1](https://github.com/alphacep/vosk-api/issues/438) · [2](https://github.com/alphacep/vosk-api/issues/325)

### Voxtral Mini 4B Realtime

**neural-model** · by Mistral AI · 4.4B (3.4B LM + 0.97B encoder) params · needs about 9 GB of memory (estimate) · runs on nvidia, browser, cpu · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** A natively streaming speech-to-text model with a causal audio encoder and sliding-window attention for 13 languages, with a user-chosen delay between 240 ms and 2.4 s.
- **Good at:** Near-offline accuracy at around 480 ms delay; WebGPU demo exists; an Arabic-specific variant was released.
- **Weak at:** Large for edge use (about 9 GB in bf16); vLLM is the main serving path.
- **What people say:** Dictation-app makers cite Voxtral transcription as a fast default; it is also the most downloaded realtime open ASR model (about 15 million Hub downloads).
- **Links:** [Hugging Face](https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-2602) · [Paper](https://arxiv.org/abs/2602.11298) · [Home](https://mistral.ai/news/voxtral-transcribe-2)
- **Family** (as declared on Hugging Face): fine-tuned from [mistralai/Ministral-3-3B-Base-2512](https://huggingface.co/mistralai/Ministral-3-3B-Base-2512)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46886735)
- **Popularity:** 1,042 Hugging Face likes · 1,412,409 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50170351) · [2](https://news.ycombinator.com/item?id=46959788)

## Where to watch

- huggingface.co/nvidia (Nemotron streaming), /mistralai, /kyutai, /moonshine-ai
- github.com/k2-fsa/sherpa-onnx releases
- github.com/QuentinFuxa/WhisperLiveKit
- vLLM streaming-input blog and Pipecat/LiveKit voice-agent communities
