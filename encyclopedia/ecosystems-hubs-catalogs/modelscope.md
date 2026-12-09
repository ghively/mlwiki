# ModelScope

*Family: [Ecosystems, hubs & catalogs](README.md) · 18 entries · maturity: mature · researched 2026-12-02*

Alibaba's model hub and Python toolchain, with about 300 thousand models, deep coverage of Chinese speech, vision and diffusion models, and mirrors of many Hugging Face GGUF repos.

**Uses:** Chinese and multilingual speech front ends (VAD, ASR, punctuation, speaker embeddings); Downloading Qwen, Z-Image and other Alibaba-ecosystem weights from inside China; Fine-tuning small models with ms-swift; Document-parsing weights used by MinerU

## State of play

The ModelScope API reports 300,477 models. Its most-downloaded list is almost entirely the FunASR speech chain: FSMN-VAD (about 300 million downloads), SeACo-Paraformer, CT-Transformer punctuation, SenseVoiceSmall, CAM++ and a Chinese FST text normaliser, with Qwen small models, PDF-Extract-Kit and old DAMO vision models (face detection, matting) next. The most-starred list is dominated by Alibaba and partner releases: Z-Image-Turbo, MiniMax-H3, Qwen3.8-27B, DeepSeek, IndexTTS-2 and CosyVoice2-0.5B. About 21,500 of its models have GGUF in the name, many being mirrors of Unsloth, LM Studio and Ubergarm uploads, so it works as a China-reachable copy of the Hugging Face GGUF ecosystem. The FunASR toolkit is very active (v1.4.29 on 2026-11-23) and its model zoo now includes Fun-ASR-Nano, Qwen3-ASR, GLM-ASR-Nano and a new 'audio decision' model family. Documentation and issue threads are mostly in Chinese, which is the main barrier for English-speaking users.

## What's still missing

English documentation and discussion are thin; there is no ModelScope-native hardware-fit panel; GGUF repos there are mostly re-uploads, so provenance needs checking.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [CAM++ speaker embedding](#cam-speaker-embedding) | neural-model | 50 MB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [Chinese FST inverse text normalization (fst_itn_zh, wetext)](#chinese-fst-inverse-text-normalization-fst_itn_zh-wetext) | classical-method | 10 MB | ≤16 GB | cpu, phone, browser | Apache-2.0 | maintained |
| [CosyVoice2-0.5B](#cosyvoice2-05b) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [CT-Transformer punctuation (ct-punc)](#ct-transformer-punctuation-ct-punc) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [DiffSynth-Studio](#diffsynth-studio) | library | ? | ? | nvidia, amd | Apache-2.0 | active |
| [emotion2vec+ large](#emotion2vec-large) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [FSMN-VAD (fsmn-vad)](#fsmn-vad-fsmn-vad) | neural-model | 10 MB | ≤16 GB | cpu, browser, phone | Apache-2.0 | maintained |
| [Fun-ASR-Nano and Fun-ASR-MLT-Nano](#fun-asr-nano-and-fun-asr-mlt-nano) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [FunASR toolkit](#funasr-toolkit) | library | ? | ? | cpu, nvidia, amd, npu | MIT (toolkit); model weights licensed separately | active |
| [ModelScope Hub (modelscope.cn)](#modelscope-hub-modelscopecn) | tool-app | ? | ? |  | Hosting service; per-model licences (most Apache-2.0 or MIT on the iic/ speech and vision models) | active |
| [modelscope Python library](#modelscope-python-library) | library | ? | ? | cpu, nvidia | Apache-2.0 | maintained |
| [ms-swift](#ms-swift) | library | ? | ? | nvidia, npu | Apache-2.0 | active |
| [Paraformer-zh (offline and streaming)](#paraformer-zh-offline-and-streaming) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, browser | Apache-2.0 | maintained |
| [PDF-Extract-Kit 1.0 (MinerU weights)](#pdf-extract-kit-10-mineru-weights) | neural-model | ? | ? | cpu, nvidia | Toolkit repo AGPL-3.0; MinerU uses its own licence (check before commercial use) | maintained |
| [Qwen3-ASR (0.6B and 1.7B)](#qwen3-asr-06b-and-17b) | neural-model | 2 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [SenseVoiceSmall](#sensevoicesmall) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia, browser | FunASR Model Open Source License (custom 'model-license' on the HF card) | maintained |
| [Z-Image-Turbo](#z-image-turbo) | neural-model | 6 GB | ≤16 GB | nvidia, apple | Apache-2.0 | active |
| [DamoFD face detection and BSHM matting](#damofd-face-detection-and-bshm-matting) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia | MIT (DamoFD) and Apache-2.0 (BSHM) | stale |

## Entries

### CAM++ speaker embedding

**neural-model** · by Alibaba (3D-Speaker) · 7.2M params · needs about 50 MB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2023 · maintained

- **What it does:** A small speaker-verification and embedding network used for diarization and speaker labelling in FunASR (about 63 million ModelScope downloads).
- **Good at:** Cheap speaker vectors for meeting transcripts.
- **Weak at:** Trained mostly on Chinese speakers; the 3D-Speaker repo has not been updated since 2025-12.
- **What people say:** One developer building a diarization pipeline on the 3D-Speaker recipe credits CAM++ embeddings for most of its speed, reporting it far faster than Pyannote 3.1 on both an RTX 4090 and an M3 MacBook Air. GitHub issues show users hitting rough edges: a case where speakers in a TV clip with background sound all collapsed into one, ONNX output differing from PyTorch, and questions about fine-tuning and searching against a library of speakers.
- **Links:** [Repo](https://github.com/modelscope/3D-Speaker) · [Home](https://modelscope.cn/models/iic/speech_campplus_sv_zh-cn_16k-common)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45106442) · [2](https://github.com/modelscope/3D-Speaker/issues/52) · [3](https://github.com/modelscope/3D-Speaker/issues/139) · [4](https://github.com/modelscope/3D-Speaker/issues/37) · [5](https://github.com/modelscope/3D-Speaker/issues/123)
- **Popularity:** 3,230 GitHub stars · licence on record: Apache-2.0

### Chinese FST inverse text normalization (fst_itn_zh, wetext)

**classical-method** · by community (thuduj12, pengzhendong) · needs about 10 MB of memory (estimate) · runs on cpu, phone, browser · licence: Apache-2.0 · released 2023 · maintained

- **What it does:** Finite-state-transducer rules that turn spoken-form Chinese ('twenty three') into written numerals and dates, with an 891 KB ITN grammar; about 65 million downloads for fst_itn_zh and 45 million for wetext.
- **Good at:** Deterministic, instant, and no GPU: the classic rule engine that sits after ASR.
- **Weak at:** Rules do not generalise to odd phrasing; Chinese only.
- **Research note (no link, unverified):** Download counts put these among the ten most downloaded models on ModelScope, which shows rule-based stages remain in production ASR chains.
- **Links:** [Home](https://modelscope.cn/models/thuduj12/fst_itn_zh)

### CosyVoice2-0.5B

**neural-model** · by Alibaba (FunAudioLLM) · 0.5B params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2024-12 · maintained

- **What it does:** A streaming multilingual text-to-speech and voice-cloning model.
- **Good at:** Zero-shot voice cloning with low latency; about 2 million ModelScope downloads.
- **Weak at:** Needs a GPU for comfortable speed; repo now lives under a new org and had its last push in May 2026.
- **What people say:** Users find CosyVoice2-0.5B the more stable option, with one person saying the newer Fun-CosyVoice3 repeats sentences in zero-shot cloning where CosyVoice2 did not. Common concerns are speed and streaming quality: people ask for vLLM acceleration since its LLM module is Qwen-based, contribute CUDA graph speedups, and report popping or crackling sounds when streaming straight to speakers.
- **Links:** [Hugging Face](https://huggingface.co/FunAudioLLM/CosyVoice2-0.5B) · [Repo](https://github.com/QwenAudio/CosyVoice) · [Home](https://modelscope.cn/models/iic/CosyVoice2-0.5B)
- **Discussion:** [1](https://github.com/QwenAudio/CosyVoice/issues/1703) · [2](https://github.com/QwenAudio/CosyVoice/issues/873) · [3](https://github.com/QwenAudio/CosyVoice/pull/305) · [4](https://github.com/QwenAudio/CosyVoice/issues/341)
- **Popularity:** 24,607 GitHub stars · 101 Hugging Face likes · 13,048 recent downloads · licence on record: apache-2.0

### CT-Transformer punctuation (ct-punc)

**neural-model** · by Alibaba DAMO / FunASR · 290M params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2022 · maintained

- **What it does:** Restores punctuation in raw ASR text, with Chinese and Chinese-English variants and realtime ONNX versions.
- **Good at:** Dropping straight behind Paraformer; the Chinese model has about 122 million downloads.
- **Weak at:** Chinese and English only; Chinese sentence segmentation is still being refined according to open issues.
- **Research note (no link, unverified):** Open FunASR issues ask for better Chinese sentence breaking, so users still tweak this stage.
- **Links:** [Repo](https://github.com/modelscope/FunASR) · [Home](https://modelscope.cn/models/iic/punc_ct-transformer_zh-cn-common-vocab272727-pytorch)
- **Popularity:** 21,203 GitHub stars · licence on record: MIT

### DiffSynth-Studio

**library** · by ModelScope · memory need unknown · runs on nvidia, amd · licence: Apache-2.0 · released 2023 · active

- **What it does:** A diffusion inference and training engine from the ModelScope team that supports Z-Image, Qwen-Image and Wan-style video models with low-VRAM offload.
- **Good at:** Running large diffusion models in small VRAM; about 13 thousand stars.
- **Weak at:** Moves fast; API changes with each model.
- **Links:** [Repo](https://github.com/modelscope/DiffSynth-Studio)
- **Popularity:** 13,461 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “VRAM Management: Dynamically schedules model parameters across disk, memory, and VRAM, allowing consumer-grade GPUs with low VRAM to run inference with large models.” [source](https://github.com/modelscope/DiffSynth-Studio)
- **Discussions that name it:** [1](https://github.com/modelscope/DiffSynth-Studio/issues/1557) · [2](https://github.com/modelscope/DiffSynth-Studio/issues/333)

### emotion2vec+ large

**neural-model** · by Alibaba (iic) · 300M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024 · maintained

- **What it does:** A speech emotion recognition backbone (about 51 million ModelScope downloads).
- **Good at:** Emotion labels from audio without text.
- **Weak at:** Emotion categories are coarse and culture-dependent.
- **What people say:** The only mention is from a developer whose local speech-testing web UI, Speechos, bundles emotion2vec+ alongside Whisper, Vosk, HuBERT and Silero VAD as a built-in model that needs no Docker. The comment says nothing about how well emotion2vec+ performs, so there are no practitioner opinions on quality.
- **Links:** [Home](https://modelscope.cn/models/iic/emotion2vec_plus_large)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47193492)

### FSMN-VAD (fsmn-vad)

**neural-model** · by Alibaba DAMO / FunASR · 0.4M params · needs about 10 MB of memory (estimate) · runs on cpu, browser, phone · licence: Apache-2.0 · released 2023 · maintained

- **What it does:** A tiny voice-activity detector for 16 kHz Chinese and English audio that finds speech segments; there are PyTorch and ONNX builds.
- **Good at:** Near-zero cost segmentation in front of an ASR model; the PyTorch model has about 300 million downloads and the ONNX one 92 million on ModelScope.
- **Weak at:** Voice detection only; tuned on Chinese-general audio.
- **Research note (no link, unverified):** Its download count (the highest on the whole hub) shows it is embedded in many pipelines, mostly as a FunASR dependency.
- **Links:** [Home](https://modelscope.cn/models/iic/speech_fsmn_vad_zh-cn-16k-common-pytorch)

### Fun-ASR-Nano and Fun-ASR-MLT-Nano

**neural-model** · by Alibaba (FunAudioLLM) · 800M params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-12 · active

- **What it does:** LLM-style speech recognisers: Nano covers Chinese, English, Japanese and Chinese dialects and accents; MLT-Nano covers 31 languages; Nano has native Hugging Face Transformers support.
- **Good at:** Dialect and accent coverage in Chinese; a realtime WebSocket server example ships in the repo.
- **Weak at:** 800M is larger than Paraformer; the realtime sample server had a growing-buffer problem that maintainers acknowledged.
- **What people say:** In the same FunASR issue thread a user traced the realtime sample's buffer growth to repeated array concatenation, and the maintainer confirmed it was worse than a resident buffer.
- **Links:** [Hugging Face](https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512) · [Repo](https://github.com/modelscope/FunASR)
- **Discussion:** [1](https://github.com/modelscope/FunASR/issues/3203)
- **Popularity:** 21,203 GitHub stars · 244 Hugging Face likes · 3,276 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/modelscope/FunASR/issues/3528) · [2](https://github.com/modelscope/FunASR/issues/3302) · [3](https://github.com/modelscope/FunASR/issues/3479)

### FunASR toolkit

**library** · by Alibaba / ModelScope · memory need unknown · runs on cpu, nvidia, amd, npu · licence: MIT (toolkit); model weights licensed separately · released 2022 · active

- **What it does:** An open-source speech recognition toolkit for training, inference, streaming ASR, VAD, punctuation, speaker diarization, with OpenAI-compatible and MCP serving and a llama.cpp-based runtime with Vulkan and CUDA builds.
- **Good at:** A full Chinese-first ASR pipeline (VAD, ASR, punctuation, speaker) in one package; about 21 thousand stars; releases every few days (v1.4.29 on 2026-11-23).
- **Weak at:** Bugs in some serving paths: one issue reports a Vulkan crash on AMD GPUs on Windows and another a realtime WebSocket path whose audio buffer grows without release.
- **What people say:** Users in Chinese-language issues ask for a roadmap and for a clearer split between modelscope/FunASR and FunAudioLLM/Fun-ASR; a maintainer agreed the boundary was unclear and said toolkit fixes for long audio and concurrency had not been synced to the model repo.
- **Links:** [Repo](https://github.com/modelscope/FunASR)
- **Discussion:** [1](https://github.com/modelscope/FunASR/issues/3203)
- **Popularity:** 21,203 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Industrial speech recognition toolkit for offline, streaming, and edge deployment.” [source](https://github.com/modelscope/FunASR)
- **Discussions that name it:** [1](https://github.com/modelscope/FunASR/issues/2676) · [2](https://github.com/modelscope/FunASR/issues/3528) · [3](https://github.com/modelscope/FunASR/issues/3302) · [4](https://github.com/modelscope/FunASR/issues/3479)

### ModelScope Hub (modelscope.cn)

**tool-app** · by Alibaba (ModelScope community) · memory need unknown · licence: Hosting service; per-model licences (most Apache-2.0 or MIT on the iic/ speech and vision models) · released 2022-11 · active

- **What it does:** A model, dataset and app (Studio) hub with a REST API, a Python pipeline library, per-task tags and a download CLI; about 300,477 models listed on 2026-12-02.
- **Good at:** Chinese-language and Chinese-vendor models, mirrored Alibaba weights that download quickly inside China, thousands of older DAMO vision and speech models.
- **Weak at:** Mostly Chinese-language documentation; some old pipelines need pinned legacy dependencies; its search is less polished than the Hub's.
- **Research note (no link, unverified):** A long-running GitHub issue shows the library is still used for datasets and models, but most current community discussion has moved to the FunASR repo and is written in Chinese; nothing English-language read beyond that.
- **Links:** [Repo](https://github.com/modelscope/modelscope) · [Home](https://modelscope.cn)
- **Popularity:** 9,240 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “ModelScope is built upon the notion of “Model-as-a-Service” (MaaS).” [source](https://github.com/modelscope/modelscope)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46221003) · [2](https://news.ycombinator.com/item?id=49465287) · [3](https://news.ycombinator.com/item?id=49276478)

### modelscope Python library

**library** · by Alibaba (ModelScope) · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 · released 2022-11 · maintained

- **What it does:** A 'Model-as-a-Service' package with pipeline(), Trainer and hub clients for model lookup, versioning and caching, with extras for cv, nlp, audio, multi-modal and science.
- **Good at:** One-line inference for the older iic/ task models; official CPU and GPU Docker images.
- **Weak at:** Supports old stacks (Python 3.7+, PyTorch 1.8+, TensorFlow 1.15), some CV models need mmcv-full, and audio models need libsndfile.
- **Research note (no link, unverified):** The repo's pushes are monthly.
- **Links:** [Repo](https://github.com/modelscope/modelscope)
- **Popularity:** 9,240 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “ModelScope is built upon the notion of “Model-as-a-Service” (MaaS).” “The core ModelScope library open-sourced in this repository provides the interfaces and implementations that allow developers to perform model inference, training and evaluation.” [source](https://github.com/modelscope/modelscope)
- **Discussions that name it:** [1](https://github.com/modelscope/modelscope/pull/1413)

### ms-swift

**library** · by ModelScope · memory need unknown · runs on nvidia, npu · licence: Apache-2.0 · released 2023 · active

- **What it does:** A fine-tuning and alignment framework (PEFT, full-parameter, CPT, SFT, DPO, GRPO) covering 600+ LLMs and 300+ multimodal models including Qwen3.8, Gemma 4 and DeepSeek-V4.
- **Good at:** One recipe format across a very wide model range; direct pull from ModelScope.
- **Weak at:** Fine-tuning memory depends on the base model; documentation partly in Chinese.
- **Research note (no link, unverified):** The repo pushed on the day of research.
- **Links:** [Repo](https://github.com/modelscope/ms-swift)
- **Popularity:** 16,217 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/modelscope/ms-swift/issues/4030) · [2](https://github.com/modelscope/ms-swift/issues/1613) · [3](https://github.com/modelscope/ms-swift/issues/3019)

### Paraformer-zh (offline and streaming)

**neural-model** · by Alibaba DAMO / FunASR · 220M params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: Apache-2.0 · released 2022 · maintained

- **What it does:** A non-autoregressive Chinese and English speech recogniser with timestamps; offline, long-audio (VAD plus punctuation), speaker-labelled and streaming ONNX variants exist, plus a hot-word (SeACo) version.
- **Good at:** Fast Mandarin transcription on CPU with hot-word biasing.
- **Weak at:** Older design than the LLM-style Fun-ASR family; Chinese-first.
- **What people say:** A FunASR issue says adding hotwords made sentences shorter and replaced unrelated words, so hot-word biasing needs testing on your audio.
- **Links:** [Repo](https://github.com/modelscope/FunASR) · [Home](https://modelscope.cn/models/iic/speech_paraformer-large-vad-punc_asr_nat-zh-cn-16k-common-vocab8404-pytorch)
- **Discussion:** [1](https://github.com/modelscope/FunASR/issues/3203)
- **Popularity:** 21,203 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/modelscope/FunASR/issues/3528) · [2](https://github.com/modelscope/FunASR/issues/3302)

### PDF-Extract-Kit 1.0 (MinerU weights)

**neural-model** · by OpenDataLab (Shanghai AI Lab) · several small models params · memory need unknown · runs on cpu, nvidia · licence: Toolkit repo AGPL-3.0; MinerU uses its own licence (check before commercial use) · released 2024 · maintained

- **What it does:** The weight bundle used by the MinerU PDF-to-Markdown pipeline (layout, formula and OCR detectors); about 84 million ModelScope downloads.
- **Good at:** Scanned and academic PDF parsing in a few hundred MB of weights.
- **Weak at:** AGPL on the kit repo and a custom licence on MinerU are traps for commercial use; the kit repo itself has not been pushed since January 2025.
- **Research note (no link, unverified):** MinerU has about 85 thousand GitHub stars, which says the pipeline is in wide use even though the kit repo is quiet.
- **Links:** [Repo](https://github.com/opendatalab/MinerU) · [Home](https://modelscope.cn/models/OpenDataLab/PDF-Extract-Kit-1.0)
- **Popularity:** 84,665 GitHub stars

### Qwen3-ASR (0.6B and 1.7B)

**neural-model** · by Alibaba Qwen · 0.6B and 1.7B params · needs about 2 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** Speech-recognition models from the Qwen team; the FunASR zoo lists the 1.7B model as supporting 52 languages.
- **Good at:** Multilingual ASR with an easy path from the FunASR toolkit and audio.cpp GGUF conversions.
- **Weak at:** Larger than Paraformer or SenseVoice; independent comparisons not read here.
- **What people say:** One user found the 1.7B model clearly better than Parakeet for heavily accented English, and was happy with its transcription quality and speed on an RTX 5080. Another uses it in a live Zoom transcription pipeline with Silero VAD and pyannote diarization. Commenters also note that, like Parakeet, it accepts context or hotwords to bias transcription, while Whisper is still recommended for broad multilingual use.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-ASR-0.6B)
- **Family** (as declared on Hugging Face): others here built on it: [Rumble-2-Flash](../speech-audio/speech-to-text-offline-transcription.md#rumble-2-flash)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50013705) · [2](https://news.ycombinator.com/item?id=50373463) · [3](https://news.ycombinator.com/item?id=50019469) · [4](https://news.ycombinator.com/item?id=49860871)
- **Popularity:** 395 Hugging Face likes · 242,841 recent downloads · licence on record: apache-2.0

### SenseVoiceSmall

**neural-model** · by Alibaba (FunAudioLLM) · 234M params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: FunASR Model Open Source License (custom 'model-license' on the HF card) · released 2024-07 · maintained

- **What it does:** A speech model that does multilingual ASR (Chinese, English, Japanese, Korean, Cantonese), language ID, emotion recognition and audio-event detection in one pass.
- **Good at:** Fast low-latency recognition with emotion and event tags; about 69 million ModelScope downloads.
- **Weak at:** Five languages; custom licence rather than a standard one; heavier models beat it on accuracy.
- **What people say:** Practitioners call the small model usable but clearly behind Whisper large v3 overall, and the extra annotations (emotion, audio events) are seen as interesting. One user found it fast and good enough for daily use and contributed an OpenAI-compatible server Docker setup, while others noted the project's comparisons oversell it, since the small model's edge is mainly in Chinese and Cantonese. GitHub issues show people asking for timestamps for subtitles, Ascend NPU support, and help fine-tuning on dialect data.
- **Links:** [Hugging Face](https://huggingface.co/FunAudioLLM/SenseVoiceSmall) · [Repo](https://github.com/QwenAudio/SenseVoice)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41828467) · [2](https://news.ycombinator.com/item?id=41826943) · [3](https://github.com/QwenAudio/SenseVoice/pull/26) · [4](https://github.com/QwenAudio/SenseVoice/issues/99) · [5](https://github.com/QwenAudio/SenseVoice/issues/110) · [6](https://github.com/QwenAudio/SenseVoice/issues/179)
- **Popularity:** 9,863 GitHub stars · 519 Hugging Face likes · 25,266 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “The SenseVoice-Small model deploys a non-autoregressive end-to-end architecture, resulting in extremely low inference latency.” [source](https://huggingface.co/FunAudioLLM/SenseVoiceSmall)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “However, due to limitations in training data and methodology, its event classification performance has some gaps compared to specialized AED models.” [source](https://huggingface.co/FunAudioLLM/SenseVoiceSmall)

### Z-Image-Turbo

**neural-model** · by Tongyi-MAI (Alibaba) · 6.15B params · needs about 6 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2025-11 · active

- **What it does:** A few-step text-to-image diffusion model; the most-starred model on ModelScope and also a Civitai base model (ZImageTurbo).
- **Good at:** Fast image generation on one consumer GPU; quantized checkpoints of about 3.3 GB circulate on Civitai.
- **Weak at:** About 12 GB at bf16 and needs a separate text encoder, so 16 GB cards use quantized or offloaded builds.
- **What people say:** Practitioners treat Z-Image Turbo as a small (~6B), fast open-weight text-to-image model that runs on modest hardware, so it is often suggested for low-RAM setups. People say it outshone Flux 2 at launch because Flux 2 needed far more VRAM, ran slower and had a restrictive license, and they still favorably compare its anatomy and quality to newer same-size models. One person ran it experimentally on an 8GB GPU with custom kernels that used only about 1GB of VRAM.
- **Links:** [Hugging Face](https://huggingface.co/Tongyi-MAI/Z-Image-Turbo) · [Home](https://modelscope.cn/models/Tongyi-MAI/Z-Image-Turbo)
- **Family** (as declared on Hugging Face): others here built on it: [NitroFusion2](../generation-image-3d-animation/tiny-trainable-text-to-image.md#nitrofusion2), [Pixel Art Style LoRA for Z-Image Turbo](../generation-image-3d-animation/pixel-art-and-sprites.md#pixel-art-style-lora-for-z-image-turbo)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50283032) · [2](https://news.ycombinator.com/item?id=50127055) · [3](https://news.ycombinator.com/item?id=49776977) · [4](https://news.ycombinator.com/item?id=49736651) · [5](https://news.ycombinator.com/item?id=49244968) · [6](https://news.ycombinator.com/item?id=49038315)
- **Popularity:** 5,350 Hugging Face likes · 868,169 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50081234)

### DamoFD face detection and BSHM matting

**neural-model** · by Alibaba DAMO · small (DamoFD 0.5G-FLOPs variant) params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT (DamoFD) and Apache-2.0 (BSHM) · released 2022 · stale

- **What it does:** Older DAMO vision models: a light face detector with landmarks and a universal portrait-matting network (about 19 million downloads each).
- **Good at:** Cheap face boxes and cut-outs on CPU.
- **Weak at:** Not updated since 2023; newer detectors and matting networks exist.
- **Research note (no link, unverified):** Still in the top 20 by download count, which suggests legacy pipelines.
- **Links:** [Home](https://modelscope.cn/models/iic/cv_ddsar_face-detection_iclr23-damofd)

## Where to watch

- modelscope.cn model trends and the iic/, Qwen/, Tongyi-MAI/ organisations
- github.com/modelscope/FunASR releases and issues
- ModelScope Studio spaces
- hf-mirror style mirrors of Hub GGUFs
- r/LocalLLaMA for English summaries of Alibaba drops
