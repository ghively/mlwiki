# Speech translation, speech-to-text and speech-to-speech

*Family: [Speech & audio](README.md) · 13 entries · maturity: moving-fast · researched 2026-12-02*

Takes spoken audio in one language and produces translated text (S2TT) or translated speech (S2ST), either after the utterance or while the person is still talking.

**Uses:** Live interpreter on a phone; Subtitling foreign-language video locally; Meeting or lecture translation; Voice-to-voice conversation across languages

## State of play

The cascaded approach (ASR, then text translation, then TTS) is still what most offline apps do, for example RTranslator on Android with Whisper plus a local text translator. End-to-end models are catching up: NVIDIA Canary-1B-v2 translates between English and 24 European languages with an open CC-BY licence, Meta's SeamlessM4T and SeamlessStreaming cover about 100 languages but are non-commercial, and small audio LLMs such as Voxtral Mini and Phi-4-multimodal can translate speech to text. Kyutai's Hibiki family does true simultaneous speech-to-speech translation with voice transfer but only a handful of source languages and, for Hibiki-Zero, a non-commercial model licence. Whisper translates only to English, and the turbo variant was not trained for translation. Open problems are streaming quality for distant language pairs, languages outside Europe and the big Asian ones, and fine-tuning code for the streaming models.

## What's still missing

No open simultaneous speech-to-speech translator that covers non-European source languages under a commercial-friendly licence; the streaming models are either non-commercial or limited to French, Spanish, Portuguese and German into English.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Canary-1B-Flash and Canary-180M-Flash](#canary-1b-flash-and-canary-180m-flash) | neural-model | 1 GB | ≤16 GB | nvidia, cpu, apple | CC-BY-4.0 | maintained |
| [Canary-1B-v2](#canary-1b-v2) | neural-model | 4 GB | ≤16 GB | nvidia, cpu, apple | CC-BY-4.0 | active |
| [Hibiki (1B Hibiki-M and 2B)](#hibiki-1b-hibiki-m-and-2b) | neural-model | 6 GB | ≤16 GB | nvidia, apple | CC-BY-4.0 | maintained |
| [Hibiki-Zero](#hibiki-zero) | neural-model | 8 GB | ≤16 GB | nvidia | CC-BY-NC-SA-4.0 for the model (non-commercial); code is MIT | active |
| [OWSM v4 and OWSM-CTC v4](#owsm-v4-and-owsm-ctc-v4) | neural-model | 3 GB | ≤16 GB | nvidia, cpu | CC-BY-4.0 | active |
| [Phi-4-multimodal-instruct](#phi-4-multimodal-instruct) | neural-model | 12 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [RTranslator](#rtranslator) | tool-app | 6 GB | ≤16 GB | phone | Apache-2.0 app (some bundled libraries have other licences); free | active |
| [SeamlessM4T v2 (large and medium)](#seamlessm4t-v2-large-and-medium) | neural-model | 6 GB | ≤16 GB | nvidia, cpu, apple | CC-BY-NC-4.0 (non-commercial) | maintained |
| [StreamSpeech](#streamspeech) | neural-model | ? | ? | nvidia, cpu | MIT | maintained |
| [Voxtral Mini 3B](#voxtral-mini-3b) | neural-model | 9.5 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [Voxtral Small 24B (8-bit)](#voxtral-small-24b-8-bit) | neural-model | 26 GB | 32 GB class | nvidia, apple | Apache-2.0 | active |
| [Whisper translate-to-English task](#whisper-translate-to-english-task) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser | MIT | active |
| [SeamlessStreaming](#seamlessstreaming) | neural-model | 9.6 GB | ≤16 GB | nvidia | CC-BY-NC-4.0 (non-commercial) | stale |

## Entries

### Canary-1B-Flash and Canary-180M-Flash

**neural-model** · by NVIDIA · 0.18B and 0.81B params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: CC-BY-4.0 · released 2025-03 · maintained

- **What it does:** Faster, smaller Canary models for English, German, Spanish and French speech recognition and translation between them.
- **Good at:** The 180M model is a 0.74 GB file that handles ASR plus translation for four languages on a laptop.
- **Weak at:** Only four languages; superseded in coverage by Canary-1B-v2.
- **Research note (no link, unverified):** The 180M GGUF port has tens of thousands of downloads, showing hobbyist demand for a tiny translation-capable ASR.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/canary-180m-flash)
- **Popularity:** 120 Hugging Face likes · 5,762 recent downloads · licence on record: cc-by-4.0

### Canary-1B-v2

**neural-model** · by NVIDIA · 1B params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: CC-BY-4.0 · released 2025-08 · active

- **What it does:** Transcribes 25 European languages and translates English to 24 languages and 24 languages to English in one FastConformer-Transformer model.
- **Good at:** Open commercial-friendly licence, one model for ASR and translation, punctuation and timestamps; GGUF and ONNX ports exist for non-NeMo runtimes.
- **Weak at:** European languages only; translation is text output, not speech; the NeMo toolkit is heavy to install unless you use a port.
- **Research note (no link, unverified):** Heavily downloaded (over 230k on the main repo, plus a GGUF port with over 680k), which points to wide use through third-party runtimes.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/canary-1b-v2) · [Repo](https://github.com/NVIDIA-NeMo/Speech)
- **Family** (as declared on Hugging Face): others here built on it: [NVIDIA NeMo Forced Aligner (NFA)](../speech-audio/forced-alignment.md#nvidia-nemo-forced-aligner-nfa), [Whisper-class ASR with built-in punctuation](../documents-text/punctuation-restoration.md#whisper-class-asr-with-built-in-punctuation)
- **Popularity:** 18,809 GitHub stars · 445 Hugging Face likes · 234,174 recent downloads · licence on record: cc-by-4.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46641361) · [2](https://news.ycombinator.com/item?id=46742457)

### Hibiki (1B Hibiki-M and 2B)

**neural-model** · by Kyutai · 1.7B (Hibiki-M) and about 2.7B params · needs about 6 GB of memory (estimate) · runs on nvidia, apple · licence: CC-BY-4.0 · released 2025-02 · maintained

- **What it does:** Decoder-only streaming speech-to-speech translation from French to English that keeps the speaker's voice; the 1B card calls it a mobile-size variant.
- **Good at:** Natural-sounding simultaneous translation with voice transfer; MLX and GGUF builds exist for Mac and llama.cpp-style runtimes.
- **Weak at:** French to English only; no official training or fine-tuning code (a long-running request).
- **What people say:** In the tracker a maintainer says the 2B might run in 12 GB and the 1B in less with quantisation, and one user ran it on a 15 GB Colab GPU; the training-code request has 25 comments.
- **Links:** [Hugging Face](https://huggingface.co/kyutai/hibiki-1b-pytorch-bf16) · [Repo](https://github.com/kyutai-labs/hibiki) · [Paper](https://arxiv.org/abs/2502.03382)
- **Discussion:** [1](https://github.com/kyutai-labs/hibiki/issues/17) · [2](https://github.com/kyutai-labs/hibiki/issues/5) · [3](https://github.com/kyutai-labs/hibiki/issues/13)
- **Popularity:** 1,545 GitHub stars · 20 Hugging Face likes · 2,154 recent downloads · licence on record: cc-by-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Unlike offline translation—where one waits for the end of the source utterance to start translating--- Hibiki adapts its flow to accumulate just enough context to produce a correct translation in real-time, chunk by chunk.” [source](https://huggingface.co/kyutai/hibiki-1b-pytorch-bf16)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Model type: Simultaneous speech-to-speech and speech-to-text translation.” [source](https://huggingface.co/kyutai/hibiki-1b-pytorch-bf16)

### Hibiki-Zero

**neural-model** · by Kyutai · 3B params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: CC-BY-NC-SA-4.0 for the model (non-commercial); code is MIT · released 2026-02 · active

- **What it does:** Real-time multilingual speech-to-speech translation from French, Spanish, Portuguese and German into English, trained without word-aligned data.
- **Good at:** Low latency, voice transfer, batching supported; the README says 8 GB of VRAM should work and 12 GB is safe.
- **Weak at:** Four source languages only (Polish and Czech requests were declined for now); NVIDIA GPU needed; non-commercial licence.
- **What people say:** Users asked for Polish and Czech and for training code; a maintainer said more languages are planned without a timeline.
- **Links:** [Hugging Face](https://huggingface.co/kyutai/hibiki-zero-3b-pytorch-bf16) · [Repo](https://github.com/kyutai-labs/hibiki-zero) · [Paper](https://arxiv.org/abs/2602.11072)
- **Discussion:** [1](https://github.com/kyutai-labs/hibiki-zero/issues/6) · [2](https://github.com/kyutai-labs/hibiki-zero/issues/8)
- **Popularity:** 283 GitHub stars · 61 Hugging Face likes · 6,172 recent downloads · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Hibiki-Zero is a model for simultaneous speech translation.” “Hibiki-Zero is a decoder-only model that can receive and generate audio tokens produced by the the streaming neural audio codec Mimi.” [source](https://huggingface.co/kyutai/hibiki-zero-3b-pytorch-bf16)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Hibiki-Zero supports translation from 🇫🇷 French, 🇪🇸 Spanish, 🇵🇹 Portuguese and 🇩🇪 German to 🇬🇧 English.” “At inference, Hibiki-Zero continuously encodes the input user speech and produces real-time speech and text translation.” “The model can be used for streaming translation from French, Spanish, Portuguese and German to English in real-time settings, or for batched simultaneous translation of many input sequences.” [source](https://huggingface.co/kyutai/hibiki-zero-3b-pytorch-bf16)
- **Discussions that name it:** [1](https://github.com/kyutai-labs/hibiki-zero/pull/9)

### OWSM v4 and OWSM-CTC v4

**neural-model** · by CMU WAVLab / ESPnet · 0.1B to 1B params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: CC-BY-4.0 · released 2025-01 · active

- **What it does:** Open Whisper-style speech models trained only on public data that do multilingual ASR, speech translation and language identification, in sizes from 102M to 1B.
- **Good at:** Fully reproducible training data and recipes; small sizes available; CTC variant is faster.
- **Weak at:** Translation quality is below the proprietary-data models; ESPnet install is heavy.
- **Research note (no link, unverified):** The OWSM-CTC 1B is the most downloaded of the family (about 13k).
- **Links:** [Hugging Face](https://huggingface.co/espnet/owsm_ctc_v4_1B) · [Repo](https://github.com/espnet/espnet)
- **Popularity:** 10,029 GitHub stars · 16 Hugging Face likes · 13,152 recent downloads · licence on record: cc-by-4.0

### Phi-4-multimodal-instruct

**neural-model** · by Microsoft · 5.6B params · needs about 12 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2025-02 · maintained

- **What it does:** Small multimodal LLM with a speech encoder that does speech recognition and speech translation alongside vision and text.
- **Good at:** MIT licence; one model for text, image and audio tasks; FP8 and NVFP4 builds are on the Hub.
- **Weak at:** Bf16 weights are around 11 GB; speech is one of several jobs, so it is heavier than a dedicated translator.
- **What people say:** One user tried Phi-4 multimodal for image-to-text through OpenRouter and found the results far below what they expected.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/Phi-4-multimodal-instruct)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43852999)
- **Popularity:** 1,618 Hugging Face likes · 74,720 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “With Phi-4-multimodal-instruct, a single new open model has been trained across text, vision, and audio, meaning that all inputs and outputs are processed by the same neural network.” [source](https://huggingface.co/microsoft/Phi-4-multimodal-instruct)

### RTranslator

**tool-app** · by community (niedev, NLnet-funded) · Whisper plus NLLB or Bergamot, Madlad 400 3B or HY-MT 1.5 1.8B in the 3.0 beta params · needs about 6 GB of memory (estimate) · runs on phone · licence: Apache-2.0 app (some bundled libraries have other licences); free · released 2020-03 · active

- **What it does:** Android app that does offline conversation, walkie-talkie and text translation by chaining Whisper speech recognition, a local text translator and the phone's system TTS.
- **Good at:** Fully offline and private; phone-to-phone conversation mode that works with Bluetooth headsets; about 1.2 GB model download.
- **Weak at:** Needs a phone with at least 6 GB of RAM; TTS depends on the phone's system voices; not simultaneous.
- **What people say:** The tracker's biggest threads are about getting onto F-Droid (54 comments) and TTS initialisation failures (37 comments); users also report a Walkie-Talkie voice-input bug on Android 15.
- **Links:** [Repo](https://github.com/niedev/RTranslator)
- **Discussion:** [1](https://github.com/niedev/RTranslator/issues/9) · [2](https://github.com/niedev/RTranslator/issues/8) · [3](https://github.com/niedev/RTranslator/issues/155)
- **Popularity:** 10,753 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41947829) · [2](https://news.ycombinator.com/item?id=40730722) · [3](https://github.com/niedev/RTranslator/issues/28)

### SeamlessM4T v2 (large and medium)

**neural-model** · by Meta AI · 2.3B (large), 1.2B (medium) params · needs about 6 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: CC-BY-NC-4.0 (non-commercial) · released 2023-11 · maintained

- **What it does:** One model for speech-to-speech, speech-to-text, text-to-speech and text translation; takes speech in 101 languages.
- **Good at:** Breadth: one download does S2ST, S2TT, ASR and T2TT across about 100 languages.
- **Weak at:** Non-commercial licence; 2.3B parameters; speech output quality and latency are not great for live use; development has slowed.
- **What people say:** The seamless_communication tracker has users asking for fine-tuning scripts for the streaming variant, struggling to set streaming weights paths, and reporting wrong translations from the demo app.
- **Links:** [Hugging Face](https://huggingface.co/facebook/seamless-m4t-v2-large) · [Repo](https://github.com/facebookresearch/seamless_communication)
- **Discussion:** [1](https://github.com/facebookresearch/seamless_communication/issues/237) · [2](https://github.com/facebookresearch/seamless_communication/issues/387)
- **Popularity:** 11,916 GitHub stars · 1,032 Hugging Face likes · 440,569 recent downloads · licence on record: cc-by-nc-4.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40752351) · [2](https://github.com/facebookresearch/seamless_communication/issues/19) · [3](https://github.com/facebookresearch/seamless_communication/issues/472) · [4](https://news.ycombinator.com/item?id=40752946)

### StreamSpeech

**neural-model** · by ICT/CAS NLP group · small research model params · memory need unknown · runs on nvidia, cpu · licence: MIT · released 2024-06 · maintained

- **What it does:** One model that does offline and simultaneous ASR, speech-to-text and speech-to-speech translation with a CTC-based streaming policy, trained on CVSS-C.
- **Good at:** Research-friendly all-in-one streaming recipe with released code.
- **Weak at:** Trained only on a few language pairs into English; users report issues reproducing speech output and ask for other pairs.
- **What people say:** Issues include correct text but incorrect speech output from a trained model, and requests for English to Chinese models.
- **Links:** [Repo](https://github.com/ictnlp/StreamSpeech)
- **Discussion:** [1](https://github.com/ictnlp/StreamSpeech/issues/13) · [2](https://github.com/ictnlp/StreamSpeech/issues/9)
- **Popularity:** 1,293 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “StreamSpeech performs streaming ASR, simultaneous speech-to-text translation and simultaneous speech-to-speech translation via an "All in One" seamless model.” [source](https://github.com/ictnlp/StreamSpeech)
- **Discussions that name it:** [1](https://github.com/ictnlp/StreamSpeech/issues/3) · [2](https://github.com/ictnlp/StreamSpeech/issues/18) · [3](https://github.com/ictnlp/StreamSpeech/issues/12)

### Voxtral Mini 3B

**neural-model** · by Mistral AI · about 4.7B (3B language model plus audio encoder) params · needs about 9.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2025-07 · active

- **What it does:** Audio-input LLM that transcribes, translates and answers questions about speech; the card says about 9.5 GB of GPU memory in bf16 and GGUF builds are on the Hub.
- **Good at:** Permissive licence, speech translation to text with a chat-style interface, automatic language detection.
- **Weak at:** Text output only for translation; larger than dedicated ASR models; not a streaming interpreter.
- **What people say:** Users single it out as the one local speech model that satisfied them in a test against many speech-to-text models on mixed German, Italian and English meeting audio with heavy industry jargon. Others note that it runs fully in the browser with nothing sent to a server, and one user says it works well in the Handy dictation app.
- **Links:** [Hugging Face](https://huggingface.co/mistralai/Voxtral-Mini-3B-2507)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49471856) · [2](https://news.ycombinator.com/item?id=44672133) · [3](https://news.ycombinator.com/item?id=50169020)
- **Popularity:** 681 Hugging Face likes · 532,101 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “It excels at speech transcription, translation and audio understanding.” “Dedicated transcription mode: Voxtral can operate in a pure speech transcription mode to maximize performance.” “Built-in Q&A and summarization: Supports asking questions directly through audio.” [source](https://huggingface.co/mistralai/Voxtral-Mini-3B-2507)

### Voxtral Small 24B (8-bit)

**neural-model** · by Mistral AI · 24.3B params · needs about 26 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2025-07 · active

- **What it does:** Speech-understanding LLM: transcription, translation and audio question answering, with function calling from voice.
- **Good at:** Long audio context, many languages, Apache-2.0.
- **Weak at:** bf16 is ~48 GB; 8-bit is ~26 GB (estimate); a 4-bit quant is under 16 GB and falls in the core tier.
- **What people say:** Commenters note that the 24B build needs a lot of GPU memory at full precision, far more than the small 3B model.
- **Links:** [Hugging Face](https://huggingface.co/mistralai/Voxtral-Small-24B-2507)
- **Family** (as declared on Hugging Face): fine-tuned from [mistralai/Mistral-Small-24B-Base-2501](https://huggingface.co/mistralai/Mistral-Small-24B-Base-2501)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44575140) · [2](https://news.ycombinator.com/item?id=44573897)
- **Popularity:** 550 Hugging Face likes · 6,823 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44574396) · [2](https://news.ycombinator.com/item?id=44573882)

### Whisper translate-to-English task

**neural-model** · by OpenAI · 39M to 1.5B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser · licence: MIT · released 2022-09 · active

- **What it does:** Any non-English speech in the multilingual Whisper checkpoints can be translated straight to English text with the translate task; whisper.cpp and faster-whisper support it.
- **Good at:** Runs everywhere, simplest speech-to-English pipeline.
- **Weak at:** English target only; the turbo checkpoint was not trained for translation; translation is weaker than the transcription for low-resource languages.
- **What people say:** One user reports that running the translate task with the medium model on Japanese audio produced a made-up credit line during an instrumental passage that does not appear in the original speech.
- **Links:** [Repo](https://github.com/openai/whisper)
- **Discussion:** [1](https://news.ycombinator.com/item?id=32931956)
- **Popularity:** 114,048 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Whisper is a general-purpose speech recognition model.” [source](https://github.com/openai/whisper)

### SeamlessStreaming

**neural-model** · by Meta AI · needs about 9.6 GB of memory (estimate) · runs on nvidia · licence: CC-BY-NC-4.0 (non-commercial) · released 2023-11 · stale

- **What it does:** Simultaneous speech-to-text and speech-to-speech translation that starts emitting output before the speaker has finished.
- **Good at:** Early open example of streaming translation with an explicit latency policy; many source languages.
- **Weak at:** Non-commercial; complicated setup; replaced in mindshare by newer streaming models like Hibiki.
- **What people say:** Issue titles show users stuck on streaming run errors and asking where to put downloaded weights, and no official fine-tuning script.
- **Links:** [Hugging Face](https://huggingface.co/facebook/seamless-streaming) · [Repo](https://github.com/facebookresearch/seamless_communication)
- **Discussion:** [1](https://github.com/facebookresearch/seamless_communication/issues/387)
- **Popularity:** 11,916 GitHub stars · 294 Hugging Face likes · licence on record: cc-by-nc-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Simultaneous translation on 101 source languages for speech input.” [source](https://huggingface.co/facebook/seamless-streaming)

## Where to watch

- kyutai-labs
- NVIDIA-NeMo/Speech
- facebookresearch/seamless_communication
- mistralai (Voxtral)
- ictnlp
- r/LocalLLaMA
- r/androidapps for offline translators
