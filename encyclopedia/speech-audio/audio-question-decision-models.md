# Audio question ("decision") models

*Family: [Speech & audio](README.md) · 14 entries · maturity: early · researched 2026-12-10*

Models that answer questions about a recording or spoken question in one pass: either a calibrated label or extracted value (decision models) or a short text answer (audio question answering and captioning).

**Uses:** routing voice messages and calls by intent; sound event questions such as is someone speaking; audio captioning and quick question answering; zero-shot sound tagging by text prompt; on-device audio assistants on a phone

## State of play

Liquid AI's d1 family introduced a new shape: a decision model returns typed, calibrated answers from a single forward pass with no generated tokens, and d1-Omni-2B and d1-omni-600M add audio input (the 600M is called experimental by the vendor). Around it sit more conventional audio-question-answering LLMs: MOSS-Audio, MiDashengLM, Audio Flamingo 3 and Next, Qwen2-Audio, and tiny on-device models such as Samsung's SAMSONE. CLAP-style models cover zero-shot tagging by text prompt rather than free-form questions. Independent calibration checks of d1 exist on the model page, but dedicated audio decision evaluations are described by the vendor as still unsettled. Licences are a minefield: Audio Flamingo is non-commercial and the d1 family uses Liquid's custom licence.

## What's still missing

No small open model is validated for audio decisions beyond vendor material: there is no independent audio calibration test for d1-Omni, and nothing in this category runs well on a microcontroller. Classical methods (rule engines over MFCC or event detectors) are not covered here; they belong to sound-event categories.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Audio Flamingo 3 (bf16)](#audio-flamingo-3-bf16) | neural-model | 17 GB | 32 GB class | nvidia | other (NVIDIA non-commercial, see repo) | active |
| [Audio Flamingo 3 and Audio Flamingo Next](#audio-flamingo-3-and-audio-flamingo-next) | neural-model | 6 GB | ≤16 GB | nvidia, apple, cpu | NVIDIA OneWay Noncommercial licence (research only) | active |
| [d1-Omni-2B](#d1-omni-2b) | neural-model | 3 GB | ≤16 GB | nvidia, amd, apple, cpu | LFM Open License v1.0 | active |
| [d1-omni-600M](#d1-omni-600m) | neural-model | 1 GB | ≤16 GB | nvidia, amd, apple, cpu, phone | LFM Open License v1.0 | active |
| [LAION CLAP and CLAP2](#laion-clap-and-clap2) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, phone, browser | Apache-2.0 | maintained |
| [MiDashengLM (0.6B and 7B)](#midashenglm-06b-and-7b) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 | active |
| [MiMo-Audio-7B-Instruct](#mimo-audio-7b-instruct) | neural-model | 9.6 GB | ≤16 GB | nvidia | MIT | maintained |
| [MOSS-Audio (4B and 8B, Instruct and Thinking)](#moss-audio-4b-and-8b-instruct-and-thinking) | neural-model | 4 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [Music Flamingo (2601 release)](#music-flamingo-2601-release) | neural-model | 9.9 GB | ≤16 GB | nvidia | NVIDIA OneWay Noncommercial License | active |
| [Music Flamingo (2601)](#music-flamingo-2601) | neural-model | 19.8 GB | 32 GB class | nvidia | NVIDIA one-way non-commercial licence (research use only) | active |
| [Qwen-Audio-3.1-Jev-Tiny](#qwen-audio-31-jev-tiny) | neural-model | 1.1 GB | ≤16 GB | cpu, nvidia | CC BY-NC-SA 4.0 (non-commercial) | active |
| [SAMSONE (99M, 134M, 356M)](#samsone-99m-134m-356m) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, phone | no licence file published (repo); review before redistribution | active |
| [Qwen2-Audio-7B-Instruct](#qwen2-audio-7b-instruct) | neural-model | 5 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | superseded |
| [Qwen2-Audio-7B-Instruct (bf16)](#qwen2-audio-7b-instruct-bf16) | neural-model | 17 GB | 32 GB class | nvidia, apple | Apache-2.0 | superseded |

## Entries

### Audio Flamingo 3 (bf16)

**neural-model** · by NVIDIA · 8.3B params · needs about 17 GB of memory (estimate) · runs on nvidia · licence: other (NVIDIA non-commercial, see repo) · released 2025-10 · active

- **What it does:** Audio-language model answering questions about speech, sound and music, including long audio.
- **Good at:** Long-audio understanding and reasoning across speech, sound and music.
- **Weak at:** Non-commercial licence.
- **What people say:** One thread reports that the example code fails because the installed transformers release lacks the model class. A reply says support was merged and advises installing transformers from source.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/audio-flamingo-3-hf)
- **Discussion:** [1](https://huggingface.co/nvidia/audio-flamingo-3-hf/discussions/2)
- **Popularity:** 200 Hugging Face likes · 37,857 recent downloads · licence on record: other

### Audio Flamingo 3 and Audio Flamingo Next

**neural-model** · by NVIDIA · 8.3B params · needs about 6 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: NVIDIA OneWay Noncommercial licence (research only) · released 2025-07 · active

- **What it does:** Large audio-language models for long-form audio understanding across speech, sound and music, with captioner and think variants in the Next generation and a Music Flamingo sibling. audio.cpp runs them from GGUF at Q8 or Q4.
- **Good at:** Strong open audio reasoning over long clips and music.
- **Weak at:** Non-commercial licence only; training data partly subject to Qwen research terms.
- **What people say:** Community threads are mostly transformers-version fixes; a contributor announced a native C++ port in audio.cpp so it runs with no Python at Q8 or Q4.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/audio-flamingo-3-hf) · [Home](https://huggingface.co/nvidia/audio-flamingo-next-hf)
- **Discussion:** [1](https://huggingface.co/nvidia/audio-flamingo-3-hf/discussions/4) · [2](https://huggingface.co/nvidia/audio-flamingo-3-hf/discussions/2)
- **Popularity:** 200 Hugging Face likes · 37,857 recent downloads · licence on record: other

### d1-Omni-2B

**neural-model** · by Liquid AI · 2.17B params · needs about 3 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: LFM Open License v1.0 · released 2026-10 · active

- **What it does:** A decision model for text, pictures and audio built on LFM3-Omni-2B. Give it a clip or spoken question and named questions and it returns typed answers with probabilities in one forward pass, including extracted numbers, dates and spans, with no transcript or speech generated.
- **Good at:** Millisecond decisions such as call and voice-message routing and sound events; spoken questions score about the same as written ones on unseen tasks according to the card; 16 languages in text, a subset in speech; GGUF Q8, MLX and a Rust single-file build.
- **Weak at:** Not a chat model. Long spoken passages lose accuracy, most of all outside Latin-script languages; Hindi, Thai, Vietnamese and Indonesian are not covered in speech; a transformers version pin was needed at release.
- **What people say:** The model page shows quick community pull requests fixing loading on newer transformers and a Rust single-file local build; for the sister d1-3B model an independent user ran a calibration check on BoolQ and reported probabilities were well calibrated, with option order flipping a small share of low-confidence picks. On Hacker News people asked whether one set of weights could do both modes for RAM-poor setups.
- **Links:** [Hugging Face](https://huggingface.co/LiquidAI/d1-Omni-2B) · [Repo](https://huggingface.co/LiquidAI/d1-Omni-2B-GGUF) · [Home](https://www.liquid.ai/blog/open-d1)
- **Family** (as declared on Hugging Face): fine-tuned from [LFM3-Omni-2B](../speech-audio/small-omni-any-to-any-models-with-text-image-and-audio-in-and-speech-o.md#lfm3-omni-2b)
- **Discussion:** [1](https://huggingface.co/LiquidAI/d1-Omni-2B/discussions/5) · [2](https://huggingface.co/LiquidAI/d1-3B/discussions/10) · [3](https://news.ycombinator.com/item?id=49995724)
- **Popularity:** 144 Hugging Face likes · 7,647 recent downloads · licence on record: other

### d1-omni-600M

**neural-model** · by Liquid AI · 587M params · needs about 1 GB of memory (estimate) · runs on nvidia, amd, apple, cpu, phone · licence: LFM Open License v1.0 · released 2026-10 · active

- **What it does:** An edge-sized decision model on an LFM2.5 encoder trunk with a 94M vision encoder and a 112M FastConformer audio encoder; it handles text plus either an image or up to 30 seconds of speech in a single pass.
- **Good at:** Tiny footprint for yes/no, multiple-choice and typed decisions about what was said or seen; GGUF and MLX builds.
- **Weak at:** Labelled experimental for audio by Liquid; a smaller model than d1-Omni-2B so less accurate; 16K context shared across modalities.
- **What people say:** Hacker News reaction to the d1 launch focuses on how cheap decision models are to make from ordinary LLMs; there are few field reports on audio use yet.
- **Links:** [Hugging Face](https://huggingface.co/LiquidAI/d1-omni-600M) · [Home](https://www.liquid.ai/blog/open-d1)
- **Family** (as declared on Hugging Face): fine-tuned from [LFM2.5-Encoder (230M, 350M)](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#lfm25-encoder-230m-350m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49995724)
- **Popularity:** 172 Hugging Face likes · 4,936 recent downloads · licence on record: other

### LAION CLAP and CLAP2

**neural-model** · by LAION · 30M to 340M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, browser · licence: Apache-2.0 · released 2023-02 · maintained

- **What it does:** Contrastive audio-text embedding models: score an audio clip against text prompts for zero-shot sound or music tagging and audio-text retrieval. CLAP2 (2026) adds five sizes from 30M up, with GGUF conversions.
- **Good at:** Tiny, fast zero-shot labelling by text prompt; huge ecosystem (8M monthly downloads for the original); easy retrieval embeddings.
- **Weak at:** Not a question answering model; labels depend on prompt wording; weaker on speech content.
- **What people say:** Model-page threads include people asking about running it on a Raspberry Pi; it is the default recommendation for zero-shot audio tagging.
- **Links:** [Hugging Face](https://huggingface.co/laion/clap-htsat-fused) · [Home](https://huggingface.co/laion/clap2-small-audioxl-s1B)
- **Discussion:** [1](https://huggingface.co/laion/larger_clap_general/discussions/1)
- **Popularity:** 108 Hugging Face likes · 8,326,452 recent downloads · licence on record: apache-2.0

### MiDashengLM (0.6B and 7B)

**neural-model** · by Xiaomi (mispeech) · 0.6B / 7B (8.3B on disk) params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 · released 2026-03 · active

- **What it does:** General audio captioning and understanding models using the Dasheng audio encoder with a Qwen backbone, trained with caption data without task prompts. The 0.6B is pitched as on-device captioning; GGUF builds of both sizes exist and a MiDashengLM-Gen sibling generates audio.
- **Good at:** Holistic audio description of speech, sound and music at a very small size; Apache licence; GGUF and fp32 builds.
- **Weak at:** Captioning-first, so less suited to precise instruction following or reasoning; limited community testing.
- **What people say:** Model-page threads are mostly housekeeping (library metadata, a broken prompt file link).
- **Links:** [Hugging Face](https://huggingface.co/mispeech/midashenglm-0.6b-fp32) · [Repo](https://github.com/xiaomi-research/dasheng-lm)
- **Discussion:** [1](https://huggingface.co/mispeech/midashenglm-7b-0804-fp32/discussions/2)
- **Popularity:** 452 GitHub stars · 5 Hugging Face likes · 2,357 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/xiaomi-research/dasheng-lm/issues/27) · [2](https://github.com/xiaomi-research/dasheng-lm/issues/17) · [3](https://github.com/xiaomi-research/dasheng-lm/issues/12) · [4](https://github.com/xiaomi-research/dasheng-lm/issues/23) · [5](https://github.com/xiaomi-research/dasheng-lm/issues/38)

### MiMo-Audio-7B-Instruct

**neural-model** · by Xiaomi (MiMo team) · 7B params · needs about 9.6 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2025-09 · maintained

- **What it does:** Audio language model with an instruction-tuned variant. It takes speech, sound and music as input and answers text instructions about them. The maker describes its pretraining as covering more than one hundred million hours of audio.
- **Good at:** Following written instructions across a range of audio tasks, according to the maker's model card and demo page.
- **Weak at:** At 7B it is large for a laptop. The footprint is the bf16 weight estimate; no quantized build was checked.
- **What people say:** Users ask whether training code is released, and a reply links a separate training repository. One thread reports that the Gradio web UI on Linux shows no microphone and keeps the record button disabled, and the suggested fix is an SSL setup for non-localhost access. Users also ask when vision support will arrive.
- **Links:** [Hugging Face](https://huggingface.co/XiaomiMiMo/MiMo-Audio-7B-Instruct) · [Home](https://xiaomimimo.github.io/MiMo-Audio-Demo)
- **Discussion:** [1](https://huggingface.co/XiaomiMiMo/MiMo-Audio-7B-Instruct/discussions/2) · [2](https://huggingface.co/XiaomiMiMo/MiMo-Audio-7B-Instruct/discussions/5) · [3](https://huggingface.co/XiaomiMiMo/MiMo-Audio-7B-Instruct/discussions/4)

### MOSS-Audio (4B and 8B, Instruct and Thinking)

**neural-model** · by OpenMOSS / MOSI.AI · 4B / 8B (5.2B / 9B on disk) params · needs about 4 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** Open audio understanding models for speech, environmental sound and music: captioning, question answering, time-aware questions and reasoning, using inserted time markers so answers can cite timestamps. Community GGUF (4B) and MLX 4/8-bit (8B Thinking) builds exist.
- **Good at:** Time-aware audio questions, music and sound understanding, a Thinking variant, Apache licence and an 8B model that fits when quantized.
- **Weak at:** Understanding only (no speech output); the 4B GGUF is a community conversion.
- **What people say:** The model pages are young and quiet: a handful of downloads and one off-topic question, so practitioner experience is thin. The vendor claims large gains in timestamped transcription accuracy over bigger models, which has not been independently verified.
- **Links:** [Hugging Face](https://huggingface.co/OpenMOSS-Team/MOSS-Audio-4B-Instruct) · [Repo](https://github.com/OpenMOSS/MOSS-Audio)
- **Discussion:** [1](https://huggingface.co/OpenMOSS-Team/MOSS-Audio-4B-Instruct/discussions/1)
- **Popularity:** 721 GitHub stars · 91 Hugging Face likes · 2,329 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “MOSS-Audio follows a modular design comprising three components: an audio encoder, a modality adapter, and a large language model.” “Raw audio is first encoded by MOSS-Audio-Encoder into continuous temporal representations at 12.5 Hz, which are then projected into the language model's embedding space through the adapter and finally consumed by the LLM for auto-regressive text generation.” [source](https://huggingface.co/OpenMOSS-Team/MOSS-Audio-4B-Instruct)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49251874) · [2](https://github.com/OpenMOSS/MOSS-Audio/issues/22) · [3](https://github.com/OpenMOSS/MOSS-Audio/issues/19)

### Music Flamingo (2601 release)

**neural-model** · by NVIDIA · n/a (8.3 GB of bf16 weights) params · needs about 9.9 GB of memory (estimate) · runs on nvidia · licence: NVIDIA OneWay Noncommercial License · released 2026-01 · active

- **What it does:** Large audio-language model for music understanding. It answers questions about songs and instrumentals and writes captions that cover harmony, structure, timbre and lyrics.
- **Good at:** Long-form songs and reasoning over music, according to the model card.
- **Weak at:** Non-commercial research licence only. It is focused on music, so speech questions fall outside its scope.
- **What people say:** Users ask whether the model still works after the transformers pull request was closed, and the reply says the install must use a specific branch while the changes sit in two open pull requests.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/music-flamingo-2601-hf) · [Paper](https://arxiv.org/abs/2511.10289) · [Home](https://research.nvidia.com/labs/adlr/MF/)
- **Discussion:** [1](https://huggingface.co/nvidia/music-flamingo-2601-hf/discussions/1)

### Music Flamingo (2601)

**neural-model** · by NVIDIA · 8.3B params · needs about 19.8 GB of memory (estimate) · runs on nvidia · licence: NVIDIA one-way non-commercial licence (research use only) · released 2026-01 · active

- **What it does:** An audio-language model for music understanding that answers questions and writes theory-aware captions about songs and instrumental tracks, including long full-length recordings. It is loaded through the transformers library.
- **Good at:** Questions about harmony, structure, timbre, lyrics and cultural context in music, with reasoning-style answers.
- **Weak at:** The licence allows research use only, so commercial use is excluded. The model card lists English as the language.
- **What people say:** Users ask whether the model still works after the transformers pull request was closed, and the reply says the install must use a specific branch while the changes sit in two open pull requests.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/music-flamingo-2601-hf) · [Paper](https://arxiv.org/abs/2511.10289)
- **Discussion:** [1](https://huggingface.co/nvidia/music-flamingo-2601-hf/discussions/1)

### Qwen-Audio-3.1-Jev-Tiny

**neural-model** · by FunAudioLLM and the Qwen Audio project · 0.8B language backbone plus audio encoder params · needs about 1.1 GB of memory (estimate) · runs on cpu, nvidia · licence: CC BY-NC-SA 4.0 (non-commercial) · released 2026-11 · active

- **What it does:** Compact audio decision model. Given a recording and a question it returns probabilities: it picks a category from candidates, scores a proposition about the audio, or rates an ordered attribute such as audio quality. It does not generate text.
- **Good at:** Choosing from a candidate list of sound or speech categories and supporting streaming decisions, according to the model card.
- **Weak at:** No free-text answers. The non-commercial licence rules out commercial use.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/FunAudioLLM/Qwen-Audio-3.1-Jev-Tiny) · [Paper](https://arxiv.org/abs/2610.21614) · [Home](https://qwenaudio.github.io/qwen-audio-jev/)
- **Popularity:** 15 Hugging Face likes · 833 recent downloads · licence on record: cc-by-nc-sa-4.0

### SAMSONE (99M, 134M, 356M)

**neural-model** · by Samsung Research · 99M / 134M / 356M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: no licence file published (repo); review before redistribution · released 2026-09 · active

- **What it does:** A family of small English audio-language models for captioning, question answering and sound, music and speech understanding on clips up to 30 seconds, with mobile ExecuTorch checkpoints and an Android app.
- **Good at:** By far the smallest audio-QA models, genuinely phone sized, Interspeech 2026 paper with training and export code.
- **Weak at:** English only, short clips, and no explicit licence from upstream.
- **What people say:** audio.cpp's port notes that upstream has not published a licence file.
- **Links:** [Repo](https://github.com/SamsungLabs/samsone)
- **Discussion:** [1](https://github.com/0xShug0/audio.cpp/issues/484)
- **Popularity:** 47 GitHub stars

### Qwen2-Audio-7B-Instruct

**neural-model** · by Alibaba Qwen · 7B (8.4B on disk) params · needs about 5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2024-07 · superseded

- **What it does:** The classic open audio chat and analysis model: voice chat and audio analysis modes, speech recognition, translation, sound and music question answering. Many GGUF and MLX 4-bit builds exist.
- **Good at:** Mature and widely quantized, with fine-tuning guides and 125K monthly downloads.
- **Weak at:** Superseded by Qwen2.5-Omni and Qwen3-Omni; no speech out; users asked for TTS and vLLM support.
- **What people say:** Threads ask for TTS support, vLLM support and step-by-step fine-tuning guides; a bug fix thread updates its demo for newer transformers.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen2-Audio-7B-Instruct)
- **Discussion:** [1](https://huggingface.co/Qwen/Qwen2-Audio-7B-Instruct/discussions/4) · [2](https://huggingface.co/Qwen/Qwen2-Audio-7B-Instruct/discussions/10)
- **Popularity:** 569 Hugging Face likes · 126,055 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Qwen2-Audio is capable of accepting various audio signal inputs and performing audio analysis or direct textual responses with regard to speech instructions.” [source](https://huggingface.co/Qwen/Qwen2-Audio-7B-Instruct)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Qwen2-Audio is capable of accepting various audio signal inputs and performing audio analysis or direct textual responses with regard to speech instructions.” [source](https://huggingface.co/Qwen/Qwen2-Audio-7B-Instruct)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42413274)

### Qwen2-Audio-7B-Instruct (bf16)

**neural-model** · by Alibaba Qwen · 8.4B params · needs about 17 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2024-07 · superseded

- **What it does:** Audio chat and analysis model for voice conversation and audio question answering.
- **Good at:** Permissive licence; widely supported in transformers.
- **Weak at:** Superseded by Qwen2.5-Omni and Qwen3-Omni.
- **What people say:** Users ask whether the model can produce audio output, which a reply says it cannot, and request a step-by-step fine-tuning guide, with one commenter finding label construction unclear. Several ask about vLLM, and one thread reports an error running vLLM 0.6.4 in Docker on a cloud GPU.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen2-Audio-7B-Instruct)
- **Discussion:** [1](https://huggingface.co/Qwen/Qwen2-Audio-7B-Instruct/discussions/4) · [2](https://huggingface.co/Qwen/Qwen2-Audio-7B-Instruct/discussions/14) · [3](https://huggingface.co/Qwen/Qwen2-Audio-7B-Instruct/discussions/10)
- **Popularity:** 569 Hugging Face likes · 126,055 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Qwen2-Audio is capable of accepting various audio signal inputs and performing audio analysis or direct textual responses with regard to speech instructions.” [source](https://huggingface.co/Qwen/Qwen2-Audio-7B-Instruct)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42413274)

## Where to watch

- Liquid AI LFM3 and d1 collections
- OpenMOSS-Team and mispeech on Hugging Face
- NVIDIA audio-flamingo releases
- SamsungLabs/samsone
- audio.cpp (families tagged Classify and Audio understanding)
- arXiv cs.SD audio question answering papers
