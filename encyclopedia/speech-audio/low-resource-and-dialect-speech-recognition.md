# Low-resource and dialect speech recognition

*Family: [Speech & audio](README.md) · 18 entries · maturity: moving-fast · researched 2026-12-10*

Transcribes speech in languages and dialects that mainstream ASR covers poorly, using massively multilingual models or per-language fine-tunes.

**Uses:** Transcribing minority or endangered languages; Regional dialect captioning (Swiss German, Cantonese, Norwegian); Building ASR for a language with only hours of data; Offline voice interfaces in non-English markets

## State of play

Meta's Omnilingual ASR (late 2025) is now the broadest open model, covering over 1600 languages with CTC and LLM-decoder variants from 300M to 7B parameters under Apache-2.0, replacing the non-commercial MMS-1B-all as the starting point. In the 16 GB envelope the CTC 300M, 1B and 3B and LLM 300M, 1B and 3B variants fit, while the 7B needs around 17 GB. For particular regions, purpose-built models often beat the giants: Dolphin (Dataocean AI and Tsinghua) targets 40 Eastern languages and 22 Chinese dialects, GigaAM covers Russian, Parakeet v3 covers 25 European languages, and Whisper fine-tunes exist for Norwegian, Japanese and Swiss German. Quality on the rarest languages and on dialects remains patchy, with users reporting Cantonese failures even on the headline models. Pretrained encoders (XLS-R, w2v-BERT 2.0) are still the route when you must fine-tune your own.

## What's still missing

Dialects and the rarest languages remain weak even in the best open models; there are no standard evaluation sets for many dialects, and for 7B-class models the 16 GB limit rules out the strongest Omnilingual variant.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Dolphin (base and small, CN-Dialect)](#dolphin-base-and-small-cn-dialect) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [GigaAM (v3 and Multilingual)](#gigaam-v3-and-multilingual) | neural-model | 1 GB | ≤16 GB | nvidia, cpu, apple | MIT | active |
| [GigaAM Multilingual v2](#gigaam-multilingual-v2) | neural-model | 1.6 GB | ≤16 GB | nvidia, cpu | MIT | active |
| [GLM-ASR-Nano-2512](#glm-asr-nano-2512) | neural-model | 2.7 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [Kotoba-Whisper v2.x (Japanese)](#kotoba-whisper-v2x-japanese) | neural-model | 2 GB | ≤16 GB | nvidia, cpu, apple, browser | Apache-2.0 | maintained |
| [MMS-1B-all](#mms-1b-all) | neural-model | 3 GB | ≤16 GB | nvidia, cpu | CC-BY-NC-4.0 (non-commercial) | maintained |
| [NB-Whisper (Norwegian)](#nb-whisper-norwegian) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | maintained |
| [Omnilingual ASR community ports (Transformers, ONNX, GGUF, MLX, CoreML)](#omnilingual-asr-community-ports-transformers-onnx-gguf-mlx-coreml) | neural-model | 1 GB | ≤16 GB | cpu, apple, nvidia, phone | Apache-2.0 | active |
| [Omnilingual ASR CTC (300M, 1B, 3B v2)](#omnilingual-asr-ctc-300m-1b-3b-v2) | neural-model | 2 GB | ≤16 GB | nvidia, cpu, apple, browser | Apache-2.0 | active |
| [Omnilingual ASR LLM and LLM-Unlimited (300M, 1B, 3B v2)](#omnilingual-asr-llm-and-llm-unlimited-300m-1b-3b-v2) | neural-model | 5 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [OpenThai2.1 ASR Edge](#openthai21-asr-edge) | neural-model | 0.5 GB | ≤16 GB | cpu | OpenThai Community License 1.0 (free for research and personal use; commercial | active |
| [Parakeet-TDT-0.6B-v3](#parakeet-tdt-06b-v3) | neural-model | 2 GB | ≤16 GB | nvidia, cpu, apple, phone | CC-BY-4.0 | active |
| [SenseVoice-Small](#sensevoice-small) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, phone | code MIT; model weights under a custom model licence (listed as other on the Hub) | active |
| [Shenava Rizeh v1.5](#shenava-rizeh-v15) | neural-model | 0.1 GB | ≤16 GB | cpu, phone, browser | GPL-3.0-or-later | active |
| [Swiss German Whisper-large-v3-turbo fine-tune](#swiss-german-whisper-large-v3-turbo-fine-tune) | neural-model | 2 GB | ≤16 GB | nvidia, cpu, apple | CC-BY-NC-4.0 for the original; some derivatives use MIT | active |
| [Vosk](#vosk) | library | 0.1 GB | ≤16 GB | cpu, phone | Apache-2.0 | active |
| [XLS-R and w2v-BERT 2.0 (pretrained encoders)](#xls-r-and-w2v-bert-20-pretrained-encoders) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 (XLS-R) and MIT (w2v-BERT 2.0) | maintained |
| [Coqui STT and Mozilla DeepSpeech](#coqui-stt-and-mozilla-deepspeech) | neural-model | 0.2 GB | ≤16 GB | cpu, phone | MPL-2.0 | superseded |

## Entries

### Dolphin (base and small, CN-Dialect)

**neural-model** · by Dataocean AI with Tsinghua University · 0.1B (base) and 0.4B (small) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2025-03 · active

- **What it does:** Whisper and OWSM-style E-Branchformer CTC-attention ASR for 40 Eastern languages and 22 Chinese dialects, with streaming and prompt variants added in May 2026.
- **Good at:** Region-specific coverage (East and South Asia, Middle East, Chinese dialects) in small checkpoints; word timestamps.
- **Weak at:** Users report slow inference and unstable Cantonese output on some clips; larger sizes not yet public.
- **What people say:** Issues complain about slow inference (800 clips took 15 minutes) and show Cantonese clips decoding to junk like AA or BABA where SenseVoice worked; one suggests running it through sherpa-onnx.
- **Links:** [Hugging Face](https://huggingface.co/DataoceanAI/dolphin-small) · [Repo](https://github.com/DataoceanAI/Dolphin) · [Paper](https://arxiv.org/abs/2503.20212)
- **Discussion:** [1](https://github.com/DataoceanAI/Dolphin/issues/12) · [2](https://github.com/DataoceanAI/Dolphin/issues/46)
- **Popularity:** 801 GitHub stars · 2 Hugging Face likes · 152 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/DataoceanAI/Dolphin/issues/7)

### GigaAM (v3 and Multilingual)

**neural-model** · by Sber / ai-sage · sub-1B (not confirmed) params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: MIT · released 2025-11 · active

- **What it does:** Conformer CTC and RNN-T speech recognisers for Russian, plus a multilingual variant; ONNX and GGUF exports are available.
- **Good at:** Best-regarded open Russian ASR; MIT licence; sherpa-onnx has Russian punctuation variants.
- **Weak at:** Russian-focused.
- **Research note (no link, unverified):** Over 420k downloads for v3 and ports in GGUF and ONNX.
- **Links:** [Hugging Face](https://huggingface.co/ai-sage/GigaAM-v3)
- **Popularity:** 227 Hugging Face likes · 420,681 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “GigaAM-v3 is a Conformer-based foundation model with 220–240M parameters, pretrained on diverse Russian speech data using the HuBERT-CTC objective.” [source](https://huggingface.co/ai-sage/GigaAM-v3)

### GigaAM Multilingual v2

**neural-model** · by ai-sage · 776M params · needs about 1.6 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2026-11 · active

- **What it does:** Transcribes speech in 21 languages, producing both raw unformatted and formatted transcripts, in full-context or streaming mode with short look-ahead settings.
- **Good at:** Broad coverage of Russian, major European languages and many Central Asian, Caucasian and Turkic languages, with formatted output and streaming support.
- **Weak at:** Streaming at the shortest latency settings loses some accuracy, and it needs a GPU or ONNX runtime setup with custom code rather than a simple plug-in.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/ai-sage/GigaAM-Multilingual-v2)
- **Popularity:** 49 Hugging Face likes · 28,055 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “GigaAM Multilingual-v2 brings speech recognition to 21 languages.” [source](https://huggingface.co/ai-sage/GigaAM-Multilingual-v2)
- **When to use it, from the project's page** (picked by a model, not rewritten): “GigaAM Multilingual-v2 brings speech recognition to 21 languages.” [source](https://huggingface.co/ai-sage/GigaAM-Multilingual-v2)

### GLM-ASR-Nano-2512

**neural-model** · by Zhipu AI (zai-org) · 1.5B params · needs about 2.7 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2025-12 · active

- **What it does:** Compact speech recognition model for real-world audio. The model card puts its focus on Mandarin, English and Cantonese, and on very quiet speech.
- **Good at:** Cantonese and other Chinese dialects, and low-volume speech, according to the model card.
- **Weak at:** The card covers Mandarin, English and Cantonese. Other languages are not documented there, so check each one before use.
- **What people say:** Users welcome the MIT-licensed release and ask for a larger model in the series. One thread asked for a Jinja template file, and the maintainers say it was added.
- **Links:** [Hugging Face](https://huggingface.co/zai-org/GLM-ASR-Nano-2512)
- **Discussion:** [1](https://huggingface.co/zai-org/GLM-ASR-Nano-2512/discussions/2) · [2](https://huggingface.co/zai-org/GLM-ASR-Nano-2512/discussions/3)
- **Popularity:** 389 Hugging Face likes · 22,898 recent downloads · licence on record: mit

### Kotoba-Whisper v2.x (Japanese)

**neural-model** · by Kotoba Technologies · 0.76B params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu, apple, browser · licence: Apache-2.0 · released 2024-10 · maintained

- **What it does:** Distilled Whisper large-v3 specialised for Japanese, with faster-whisper, ONNX and MLX conversions.
- **Good at:** Faster than full Whisper while tuned for Japanese; bilingual variant exists.
- **Weak at:** Japanese (and English in the bilingual variant) only.
- **Research note (no link, unverified):** Tens of thousands of downloads across versions and conversions.
- **Links:** [Hugging Face](https://huggingface.co/kotoba-tech/kotoba-whisper-v2.2)
- **Popularity:** 136 Hugging Face likes · 15,375 recent downloads · licence on record: apache-2.0

### MMS-1B-all

**neural-model** · by Meta AI · 1B params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: CC-BY-NC-4.0 (non-commercial) · released 2023-05 · maintained

- **What it does:** Massively Multilingual Speech: a 1B wav2vec2 model with per-language adapters for over 1100 languages.
- **Good at:** The widely used starting point for fine-tuning to a minority language; adapter swap is cheap.
- **Weak at:** Non-commercial; accuracy uneven; no punctuation; Omnilingual ASR is the newer permissive option.
- **What people say:** One user points to mms-1b-all for multilingual work, and a fairseq user reports a missing hypo.word file when running the MMS ASR inference script.
- **Links:** [Hugging Face](https://huggingface.co/facebook/mms-1b-all) · [Repo](https://github.com/facebookresearch/fairseq)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50585427) · [2](https://github.com/facebookresearch/fairseq/issues/5117)
- **Popularity:** 32,207 GitHub stars · 216 Hugging Face likes · 292,200 recent downloads · licence on record: cc-by-nc-4.0

### NB-Whisper (Norwegian)

**neural-model** · by National Library of Norway (NbAiLab) · 39M to 1.5B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2024-02 · maintained

- **What it does:** Whisper fine-tunes for Bokmal and Nynorsk in tiny to large sizes, with semantic and verbatim variants; ONNX and CoreML conversions exist.
- **Good at:** A national-library-quality Norwegian model in every Whisper size.
- **Weak at:** Norwegian only; inherits Whisper's 30 s window behaviour.
- **What people say:** One former developer used NB-Whisper to transcribe Norwegian podcasts, radio and TV for a search and alert service before selling it. Another mentions an archive project that planned to use the model for Norwegian speech recognition.
- **Links:** [Hugging Face](https://huggingface.co/NbAiLab/nb-whisper-large)
- **Family** (as declared on Hugging Face): quantized from [openai/whisper-large](https://huggingface.co/openai/whisper-large)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47149365) · [2](https://news.ycombinator.com/item?id=41400437)
- **Popularity:** 53 Hugging Face likes · 3,428 recent downloads · licence on record: apache-2.0

### Omnilingual ASR community ports (Transformers, ONNX, GGUF, MLX, CoreML)

**neural-model** · by community (Hugging Face audio team, OpenVoiceOS, aufklarer, cstr) · 0.3B to 3B params · needs about 1 GB of memory (estimate) · runs on cpu, apple, nvidia, phone · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** Re-exports of the Omnilingual checkpoints that avoid the fairseq2 install: a Transformers port, ONNX CTC models, GGUF, MLX 4-bit and a 10-second CoreML INT8 build.
- **Good at:** Run on phones and Macs without the research stack; the CoreML 300M build has over 28k downloads.
- **Weak at:** Third-party builds, so trust and feature parity vary; clip-length limits apply.
- **What people say:** The tracker has an 18-comment request to integrate with Transformers, which has since landed on the Hub under hf-audio.
- **Links:** [Hugging Face](https://huggingface.co/aufklarer/Omnilingual-ASR-CTC-300M-CoreML-INT8-10s)
- **Family** (as declared on Hugging Face): quantized from [facebook/omniASR-CTC-300M](https://huggingface.co/facebook/omniASR-CTC-300M)
- **Discussion:** [1](https://github.com/facebookresearch/omnilingual-asr/issues/5)
- **Popularity:** 2 Hugging Face likes · 28,011 recent downloads · licence on record: apache-2.0

### Omnilingual ASR CTC (300M, 1B, 3B v2)

**neural-model** · by Meta AI (FAIR) · 0.33B / 0.98B / 3.1B (7B also released) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu, apple, browser · licence: Apache-2.0 · released 2025-11 · active

- **What it does:** Wav2vec2-style CTC speech recognisers covering over 1600 languages; the README gives about 2 GiB of VRAM for 300M, 3 GiB for 1B and 8 GiB for 3B, with the 7B needing about 15 GiB.
- **Good at:** Unmatched language coverage under a permissive licence; CTC variants are very fast; new languages can be added from a few examples.
- **Weak at:** Audio over 40 seconds is rejected by the reference pipeline; no native word timestamps; fairseq2 install conflicts; quality varies across languages.
- **What people say:** A user reports the demo got Cantonese badly wrong and a maintainer found 5 character edits in a 31-character test sentence; another asked for word timestamps and got a ctc-segmentation shim; others hit fairseq2 dependency conflicts.
- **Links:** [Hugging Face](https://huggingface.co/hf-audio/omniasr-ctc-300m-v2) · [Repo](https://github.com/facebookresearch/omnilingual-asr) · [Paper](https://ai.meta.com/research/publications/omnilingual-asr-open-source-multilingual-speech-recognition-for-1600-languages/)
- **Discussion:** [1](https://github.com/facebookresearch/omnilingual-asr/issues/63) · [2](https://github.com/facebookresearch/omnilingual-asr/issues/3) · [3](https://github.com/facebookresearch/omnilingual-asr/issues/6)
- **Popularity:** 2,984 GitHub stars · 1,209 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “This checkpoint is a CTC variant: a Wav2Vec2-style encoder (convolutional layers that downsample the 16 kHz waveform ~320× to a 50 Hz frame rate, followed by a pre-norm Transformer encoder) with a single linear projection to the vocabulary, decoded non-autoregressively with greedy CTC.” [source](https://huggingface.co/hf-audio/omniasr-ctc-300m-v2)
- **Discussions that name it:** [1](https://github.com/facebookresearch/omnilingual-asr/issues/12) · [2](https://github.com/facebookresearch/omnilingual-asr/issues/5)

### Omnilingual ASR LLM and LLM-Unlimited (300M, 1B, 3B v2)

**neural-model** · by Meta AI (FAIR) · 1.6B / 2.3B / 4.4B (7B also released) params · needs about 5 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2025-11 · active

- **What it does:** Wav2vec2 encoder plus an LLM-style decoder with optional language conditioning; the December 2025 Unlimited variants decode audio of any length.
- **Good at:** Higher accuracy than CTC in Meta's own reporting while still fitting 5 to 10 GiB for 300M to 3B; supports language tags and context.
- **Weak at:** About 1x real-time on Meta's measure, so far slower than CTC; the 7B model (about 17 GiB) does not fit 16 GB.
- **What people say:** Maintainers use the Unlimited 1B model to answer user bug reports, so it is the practical default.
- **Links:** [Hugging Face](https://huggingface.co/hf-audio/omniasr-llm-300m-v2) · [Repo](https://github.com/facebookresearch/omnilingual-asr)
- **Discussion:** [1](https://github.com/facebookresearch/omnilingual-asr/issues/63)
- **Popularity:** 2,984 GitHub stars · 2,428 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/facebookresearch/omnilingual-asr/issues/5) · [2](https://github.com/facebookresearch/omnilingual-asr/issues/12) · [3](https://github.com/facebookresearch/omnilingual-asr/issues/6) · [4](https://github.com/facebookresearch/omnilingual-asr/issues/10)

### OpenThai2.1 ASR Edge

**neural-model** · by iApp Technology · 33 million params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: OpenThai Community License 1.0 (free for research and personal use; commercial · released 2026-12-05 · active

- **What it does:** Transcribes Thai speech to text on a CPU, with no punctuation and numbers written as words. Offers two output heads, a TDT head and a faster CTC head, and ships as a NeMo file and ONNX graphs.
- **Good at:** Thai speech including read speech, TV talk shows, the Isan dialect and near-microphone meetings; fast on ordinary CPUs.
- **Weak at:** Far-microphone meetings and noisy recordings are much harder; it reads whole utterances and is not streaming; output has no punctuation.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/iapp/OpenThai2.1-ASR-Edge-20261205)

### Parakeet-TDT-0.6B-v3

**neural-model** · by NVIDIA · 0.6B params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu, apple, phone · licence: CC-BY-4.0 · released 2025-08 · active

- **What it does:** Fast transducer ASR for 25 European languages with punctuation, capitalisation and timestamps; GGUF, MLX, CoreML and LiteRT ports exist.
- **Good at:** Covers smaller European languages such as Bulgarian and Estonian-region tongues in one fast model; very widely ported.
- **Weak at:** European languages only; not for dialects.
- **What people say:** Users praise its speed: one says it is almost instant on a recent M5 Max Mac and a few seconds on an older Intel Mac, and another says it runs on-device through CoreML. One app pairs it with Whisper large-v3-turbo as a slower, more accurate option for accents and jargon, and one user says a 1.58-bit community quant is said to hold up as well as the original.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3)
- **Family** (as declared on Hugging Face): others here built on it: [Phonon-2](../speech-audio/speech-to-text-offline-transcription.md#phonon-2), [FluidAudio (Parakeet, Kokoro, Silero VAD and diarization as Core ML)](../ecosystems-hubs-catalogs/apple-core-ml-models-and-foundation-models-adapters.md#fluidaudio-parakeet-kokoro-silero-vad-and-diarization-as-core-ml), [MediaPipe Audio Transcriber (Parakeet TDT 0.6B v3 INT8)](../ecosystems-hubs-catalogs/mediapipe-task-bundles.md#mediapipe-audio-transcriber-parakeet-tdt-06b-v3-int8)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48587153) · [2](https://news.ycombinator.com/item?id=50015975) · [3](https://news.ycombinator.com/item?id=48536021) · [4](https://news.ycombinator.com/item?id=50568802) · [5](https://news.ycombinator.com/item?id=50074285) · [6](https://news.ycombinator.com/item?id=48586718)
- **Popularity:** 1,312 Hugging Face likes · 552,485 recent downloads · licence on record: cc-by-4.0

### SenseVoice-Small

**neural-model** · by Alibaba (FunAudioLLM) · about 0.23B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: code MIT; model weights under a custom model licence (listed as other on the Hub) · released 2024-07 · active

- **What it does:** Non-autoregressive ASR plus language ID, emotion and audio-event tags for Mandarin, Cantonese, English, Japanese and Korean.
- **Good at:** Fast, and a user reports it decoding Cantonese clips that Dolphin failed on.
- **Weak at:** Five languages; custom model licence needs checking for commercial use.
- **What people say:** Over 25k downloads on the Hub and mentioned as the fallback in Dolphin's Cantonese thread.
- **Links:** [Hugging Face](https://huggingface.co/FunAudioLLM/SenseVoiceSmall) · [Repo](https://github.com/QwenAudio/SenseVoice)
- **Discussion:** [1](https://github.com/DataoceanAI/Dolphin/issues/46)
- **Popularity:** 9,863 GitHub stars · 519 Hugging Face likes · 25,266 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “The SenseVoice-Small model deploys a non-autoregressive end-to-end architecture, resulting in extremely low inference latency.” [source](https://huggingface.co/FunAudioLLM/SenseVoiceSmall)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “However, due to limitations in training data and methodology, its event classification performance has some gaps compared to specialized AED models.” [source](https://huggingface.co/FunAudioLLM/SenseVoiceSmall)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41828467) · [2](https://news.ycombinator.com/item?id=41826943) · [3](https://github.com/QwenAudio/SenseVoice/pull/26) · [4](https://github.com/QwenAudio/SenseVoice/issues/179)

### Shenava Rizeh v1.5

**neural-model** · by Reza2kn · 60M params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser · licence: GPL-3.0-or-later · released 2026-12-03 · active

- **What it does:** Transcribes Persian (Farsi) speech to text offline, using a 60M-parameter streaming-capable Zipformer2 transducer fine-tuned from the tinyasr Persian model; optionally adds a Persian KenLM language model.
- **Good at:** Persian speech recognition running locally on CPU, including on Android, iOS, desktop and in the browser; small download size.
- **Weak at:** English is kept from the original bilingual model and is slightly worse than the original; scores depend on whether the optional language model is used.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.5)

### Swiss German Whisper-large-v3-turbo fine-tune

**neural-model** · by community (Flurin17 and others) · 0.81B params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: CC-BY-NC-4.0 for the original; some derivatives use MIT · released 2025-05 · active

- **What it does:** Turbo Whisper fine-tuned on Swiss German dialect speech, outputting standard German text; CT2 int8 and MLX ports exist.
- **Good at:** A rare working example of dialect-to-standard-language ASR.
- **Weak at:** Non-commercial on the main repo; dialect variety limits accuracy.
- **Research note (no link, unverified):** Several community CT2 and MLX conversions appeared, showing real local use.
- **Links:** [Hugging Face](https://huggingface.co/Flurin17/whisper-large-v3-turbo-swiss-german)
- **Family** (as declared on Hugging Face): fine-tuned from [Whisper large-v3-turbo (as dictation engine)](../how-people-use-them-app-level-categories/desktop-dictation-apps.md#whisper-large-v3-turbo-as-dictation-engine)
- **Popularity:** 41 Hugging Face likes · 1,374 recent downloads · licence on record: cc-by-nc-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “It is intended to transcribe Swiss German speech into Standard German text.” [source](https://huggingface.co/Flurin17/whisper-large-v3-turbo-swiss-german)
- **When to use it, from the project's page** (picked by a model, not rewritten): “This model is intended for Swiss German ASR workloads where the target transcription is Standard German text.” [source](https://huggingface.co/Flurin17/whisper-large-v3-turbo-swiss-german)

### Vosk

**library** · by Alpha Cephei · small Kaldi models (tens of MB) params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone · licence: Apache-2.0 · released 2019-09 · active

- **What it does:** Offline streaming speech recognition API with small downloadable models for many languages, usable on Android, iOS, Raspberry Pi and servers.
- **Good at:** Tiny models, true streaming, bindings for many languages; works on weak hardware.
- **Weak at:** Accuracy below modern end-to-end models; punctuation needs an add-on.
- **Research note (no link, unverified):** Still a staple for embedded offline recognition.
- **Links:** [Repo](https://github.com/alphacep/vosk-api)
- **Popularity:** 15,302 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Vosk is an offline open source speech recognition toolkit.” [source](https://github.com/alphacep/vosk-api)
- **Discussions that name it:** [1](https://github.com/alphacep/vosk-api/issues/438) · [2](https://github.com/alphacep/vosk-api/issues/325) · [3](https://github.com/alphacep/vosk-api/pull/851)

### XLS-R and w2v-BERT 2.0 (pretrained encoders)

**neural-model** · by Meta AI · 0.3B (XLS-R) and 0.58B (w2v-BERT 2.0) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 (XLS-R) and MIT (w2v-BERT 2.0) · released 2021-11 · maintained

- **What it does:** Self-supervised multilingual speech encoders that you fine-tune with CTC on a few hours of labelled audio for a new language.
- **Good at:** The standard recipe for building your own low-resource ASR; w2v-BERT 2.0 has about 800k downloads.
- **Weak at:** You must fine-tune and evaluate yourself; no language model out of the box.
- **Research note (no link, unverified):** Hundreds of per-language fine-tunes on the Hub (for example Swahili and Khmer) come from these encoders.
- **Links:** [Hugging Face](https://huggingface.co/facebook/w2v-bert-2.0)
- **Popularity:** 237 Hugging Face likes · 774,976 recent downloads · licence on record: mit

### Coqui STT and Mozilla DeepSpeech

**neural-model** · by Mozilla / Coqui · small LSTM-era models params · needs about 0.2 GB of memory (estimate) · runs on cpu, phone · licence: MPL-2.0 · released 2016-06 · superseded

- **What it does:** Older end-to-end ASR engines whose community-trained per-language models are still found in the wild; DeepSpeech is archived and Coqui STT stopped in 2024.
- **Good at:** Many legacy per-language models and TFLite builds for phones.
- **Weak at:** Unmaintained; clearly behind current models.
- **Research note (no link, unverified):** Mentioned mostly as a legacy dependency being migrated away from.
- **Links:** [Repo](https://github.com/coqui-ai/STT)
- **Popularity:** 2,603 GitHub stars · licence on record: MPL-2.0

## Where to watch

- facebookresearch/omnilingual-asr
- DataoceanAI
- ai-sage
- NbAiLab and kotoba-tech on the Hub
- k2-fsa/sherpa-onnx
- r/LocalLLaMA and r/languagelearning for dialect ASR
