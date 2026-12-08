# NVIDIA NGC (Riva, TAO)

*Family: [Ecosystems, hubs & catalogs](README.md) · 19 entries · maturity: moving-fast · researched 2026-12-02*

NVIDIA's catalog and tooling for GPU-optimised pretrained models: NGC hosts TAO vision models and Riva speech assets, while the same company now publishes most new open models (Parakeet, Canary, Nemotron) on Hugging Face under its open-model licences.

**Uses:** real-time people, vehicle and face detection on Jetson and DeepStream; license plate and pose pipelines in video analytics; streaming speech recognition, diarization and TTS on a single GPU; fine-tuning a detector on your own images with TAO; small local assistants on an RTX card

## State of play

NGC (catalog.ngc.nvidia.com) still lists containers, collections and the older TAO and Riva models such as PeopleNet, TrafficCamNet, FaceDetect, LPRNet and BodyPoseNet, many last modified in 2024 or mid-2025, in encrypted or load-key formats that only run through TAO, DeepStream or TensorRT on NVIDIA hardware. TAO Toolkit is at 7.3.0 (docs updated Oct 2026) and TAO 7.0 moved workflows from a CLI to agent prompts; it now centres on PyTorch models (DINOv2/v3, Grounding DINO, RT-DETR, SegFormer, depth, BEVFusion, ReID, Cosmos-Reason and Cosmos-Embed) and has deprecated TensorFlow models and BYOM. Riva Skills is at 2.26.0 as a Docker and Kubernetes ASR/TTS/NMT stack, but the interesting speech models now arrive first on Hugging Face under the NeMo repo: Parakeet TDT v3, Canary, the cache-aware Nemotron ASR Streaming (English, then 40 language-locales in June 2026), Nemotron 3 Diarization and MagpieTTS. Licences have split into NVIDIA Open Model License, CC-BY-4.0, and the newer OpenMDW-1.1, so each card must be read. NeMo is awkward to install on new Python versions but its models are widely repackaged to ONNX, Core ML, LiteRT, OpenVINO and Ryzen AI.

## What's still missing

NGC TAO models are encrypted, NVIDIA-only and mostly last updated in 2024 or 2025; no open (non-encrypted, non-TAO) versions of PeopleNet or LPRNet exist apart from third-party ONNX ports.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Canary family (canary-1b-v2, canary-qwen-2.5b, canary-1b-flash, canary-180m-flash)](#canary-family-canary-1b-v2-canary-qwen-25b-canary-1b-flash-canary-180m-flash) | neural-model | 0.6 GB | ≤16 GB | nvidia, cpu | CC-BY-4.0 | active |
| [EgoHand v1 and Cosmos-Reason2-2B](#egohand-v1-and-cosmos-reason2-2b) | neural-model | 5 GB | ≤16 GB | nvidia | EgoHand OpenMDW-1.1; Cosmos-Reason2-2B NVIDIA Open Model License and gated on Hugging Face | active |
| [Jetson AI Lab and DeepStream TAO apps](#jetson-ai-lab-and-deepstream-tao-apps) | tool-app | ? | ? | nvidia | deepstream_tao_apps MIT; Jetson AI Lab repo has no detected licence | active |
| [Kumo Tabular (tabular foundation model)](#kumo-tabular-tabular-foundation-model) | neural-model | ? | ? | nvidia, cpu | OpenMDW-1.1 | active |
| [LPRNet, BodyPoseNet and other NGC TAO recognisers](#lprnet-bodyposenet-and-other-ngc-tao-recognisers) | neural-model | 0.5 GB | ≤16 GB | nvidia | NVIDIA NGC terms (cards say ready for commercial use; no named open licence) | maintained |
| [MagpieTTS Multilingual 357M and legacy FastPitch plus HiFi-GAN](#magpietts-multilingual-357m-and-legacy-fastpitch-plus-hifi-gan) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | MagpieTTS NVIDIA Open Model License; FastPitch CC-BY-4.0 | active |
| [NeMo Speech (NVIDIA-NeMo/Speech framework)](#nemo-speech-nvidia-nemospeech-framework) | library | 4 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [Nemotron 3 Diarization](#nemotron-3-diarization) | neural-model | 0.5 GB | ≤16 GB | nvidia, cpu, apple | OpenMDW-1.1 | active |
| [Nemotron 3.5 Bolt E4B (4GB) and Nemotron 3 Nano 4B](#nemotron-35-bolt-e4b-4gb-and-nemotron-3-nano-4b) | neural-model | 5 GB | ≤16 GB | nvidia, cpu, apple, amd | Bolt: OpenMDW-1.1; Nano 4B: NVIDIA Nemotron Open Model License | active |
| [Nemotron ASR Streaming (English 0.6B and Nemotron 3.5 ASR multilingual 40 locales)](#nemotron-asr-streaming-english-06b-and-nemotron-35-asr-multilingual-40-locales) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu, apple | English model NVIDIA Open Model License; Nemotron 3.5 ASR OpenMDW-1.1 | active |
| [Nemotron Parse 2.0 (document parsing VLM)](#nemotron-parse-20-document-parsing-vlm) | neural-model | 2.5 GB | ≤16 GB | nvidia, cpu | OpenMDW-1.1 | active |
| [Nemotron retrieval (llama-nemotron-embed-1b-v2, Nemotron-3.5-Rerank-1B)](#nemotron-retrieval-llama-nemotron-embed-1b-v2-nemotron-35-rerank-1b) | neural-model | 3 GB | ≤16 GB | nvidia, cpu | NVIDIA Open Model License (embed v2); OpenMDW-1.1 (rerank) | active |
| [NGC Catalog (NVIDIA GPU Cloud models and containers)](#ngc-catalog-nvidia-gpu-cloud-models-and-containers) | tool-app | ? | ? | nvidia | Catalog access is free; each asset has its own licence (NVIDIA Open Model License, NGC terms, Apache-2.0) | maintained |
| [NVIDIA Riva Skills (ASR, TTS, NMT server)](#nvidia-riva-skills-asr-tts-nmt-server) | tool-app | 8 GB | ≤16 GB | nvidia | NVIDIA EULA (docs link an AI Enterprise trial; free-tier terms are not stated on the guide page) | maintained |
| [Parakeet TDT 0.6B v3 (and v2)](#parakeet-tdt-06b-v3-and-v2) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, apple, npu, phone, browser, amd | CC-BY-4.0 | active |
| [PeopleNet (DetectNet_v2 ResNet34)](#peoplenet-detectnet_v2-resnet34) | neural-model | 0.5 GB | ≤16 GB | nvidia, npu | NVIDIA Open Model License (card says ready for commercial use); a Renesas ONNX port exists on Hugging Face | maintained |
| [Riva-Translate-4B-Instruct-v2](#riva-translate-4b-instruct-v2) | neural-model | 3 GB | ≤16 GB | nvidia, cpu | NVIDIA Open Model License | active |
| [TAO Toolkit (Train, Adapt, Optimize) and tao-pytorch](#tao-toolkit-train-adapt-optimize-and-tao-pytorch) | library | 8 GB | ≤16 GB | nvidia | tao-pytorch Apache-2.0; toolkit terms not stated on the docs home page | active |
| [TrafficCamNet and other NGC TAO detectors (DashCamNet, FaceDetect, LPDNet)](#trafficcamnet-and-other-ngc-tao-detectors-dashcamnet-facedetect-lpdnet) | neural-model | 0.5 GB | ≤16 GB | nvidia | TrafficCamNet: NVIDIA terms (card names no licence, says ready for commercial use); FaceDetect: NVIDIA Model EULA | maintained |

## Entries

### Canary family (canary-1b-v2, canary-qwen-2.5b, canary-1b-flash, canary-180m-flash)

**neural-model** · by NVIDIA · 0.18B to 2.5B params · needs about 0.6 GB of memory (estimate) · runs on nvidia, cpu · licence: CC-BY-4.0 · released 2025-03 · active

- **What it does:** Multi-task speech models. canary-1b-v2 (978M) does speech recognition and translation across 25 languages; canary-qwen-2.5b transcribes English and can also act as an LLM on the transcript (summaries, Q and A); the Flash models cover English, German, French and Spanish, and canary-180m-flash is only 182M.
- **Good at:** Speech translation and a tiny multilingual ASR (the 180M model); Canary-Qwen lets one model transcribe then reason about the transcript.
- **Weak at:** GPU-oriented NeMo models; Portuguese training data is European Portuguese, not Brazilian.
- **Research note (no link, unverified):** Canary-1b-v2 has more than 230k downloads and 445 likes on Hugging Face. Few forum threads discuss it directly.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/canary-1b-v2)
- **Family** (as declared on Hugging Face): others here built on it: [NVIDIA NeMo Forced Aligner (NFA)](../speech-audio/forced-alignment.md#nvidia-nemo-forced-aligner-nfa), [Whisper-class ASR with built-in punctuation](../documents-text/punctuation-restoration.md#whisper-class-asr-with-built-in-punctuation)
- **Popularity:** 445 Hugging Face likes · 234,174 recent downloads · licence on record: cc-by-4.0

### EgoHand v1 and Cosmos-Reason2-2B

**neural-model** · by NVIDIA · EgoHand unknown; Cosmos-Reason2-2B 2B params · needs about 5 GB of memory (estimate) · runs on nvidia · licence: EgoHand OpenMDW-1.1; Cosmos-Reason2-2B NVIDIA Open Model License and gated on Hugging Face · released 2026-09 · active

- **What it does:** EgoHand predicts 3D hand mesh and pose parameters from a single hand crop for robotics data. Cosmos-Reason2-2B is a small physical-reasoning vision-language model that TAO can fine-tune.
- **Good at:** Robotics training data and physical-AI scene understanding within a few GB.
- **Weak at:** Specialist use; Cosmos weights require accepting terms.
- **Research note (no link, unverified):** Cosmos-Reason2-2B has about 406k downloads and 461 likes; EgoHand about 113k downloads.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/EgoHand-v1)
- **Popularity:** 40 Hugging Face likes · 116,539 recent downloads · licence on record: openmdw-1.1
- **When to use it, from the project's page** (picked by a model, not rewritten): “EgoHand could be used by researchers and engineers working on egocentric hand pose estimation to produce accurate 3D hand keypoints and MHR/SOMA-hand mesh parameters from single RGB crops.” [source](https://huggingface.co/nvidia/EgoHand-v1)

### Jetson AI Lab and DeepStream TAO apps

**tool-app** · by NVIDIA · memory need unknown · runs on nvidia · licence: deepstream_tao_apps MIT; Jetson AI Lab repo has no detected licence · released unknown · active

- **What it does:** NVIDIA-AI-IOT sample repos with ready-to-run pipelines for Jetson boards, plus the Jetson AI Lab site cataloguing small models and containers that run on them.
- **Good at:** Copy-paste DeepStream configs for PeopleNet, TrafficCamNet and pose models on Jetson.
- **Weak at:** Issues are often unanswered or about specific JetPack versions.
- **What people say:** deepstream_tao_apps has 456 stars; users ask how to use BodyPoseNet or a trained PoseClassificationNet on Jetson.
- **Links:** [Repo](https://github.com/NVIDIA-AI-IOT/deepstream_tao_apps) · [Home](https://github.com/NVIDIA-AI-IOT/jetson-ai-lab)
- **Discussion:** [1](https://github.com/NVIDIA-AI-IOT/deepstream_tao_apps/issues/67) · [2](https://github.com/NVIDIA-AI-IOT/deepstream_tao_apps/issues/95)
- **Popularity:** 456 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/NVIDIA-AI-IOT/deepstream_tao_apps/issues/2) · [2](https://github.com/NVIDIA-AI-IOT/deepstream_tao_apps/issues/3) · [3](https://github.com/NVIDIA-AI-IOT/deepstream_tao_apps/issues/18) · [4](https://github.com/NVIDIA-AI-IOT/deepstream_tao_apps/issues/17) · [5](https://github.com/NVIDIA-AI-IOT/deepstream_tao_apps/issues/5)

### Kumo Tabular (tabular foundation model)

**neural-model** · by NVIDIA · unknown params · memory need unknown · runs on nvidia, cpu · licence: OpenMDW-1.1 · released 2026-09 · active

- **What it does:** Pretrained in-context model for classification and regression on a table: you pass labelled rows as context and it returns class probabilities, through the structured-data-models package.
- **Good at:** Zero-training predictions on small tables; fits the TabPFN-style workflow.
- **Weak at:** Context size is limited to what fits in memory; model size not stated on the card.
- **Research note (no link, unverified):** More than 460k downloads in under three months; no forum commentary found.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/Kumo-Tabular) · [Repo](https://github.com/NVIDIA/structured-data-models)
- **Popularity:** 559 GitHub stars · 238 Hugging Face likes · 475,933 recent downloads · licence on record: openmdw-1.1
- **How it works, from the project's page** (picked by a model, not rewritten): “Kumo Tabular is NVIDIA's pretrained tabular foundation model for classification and regression.” [source](https://huggingface.co/nvidia/Kumo-Tabular)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Kumo Tabular is NVIDIA's pretrained tabular foundation model for classification and regression.” [source](https://huggingface.co/nvidia/Kumo-Tabular)

### LPRNet, BodyPoseNet and other NGC TAO recognisers

**neural-model** · by NVIDIA · n/a (LPRNet 110 MB, BodyPoseNet 64 MB compressed) params · needs about 0.5 GB of memory (estimate) · runs on nvidia · licence: NVIDIA NGC terms (cards say ready for commercial use; no named open licence) · released unknown · maintained

- **What it does:** LPRNet reads characters from a 3x48x96 licence-plate crop (US and China variants); BodyPoseNet is a bottom-up multi-person 2D pose model with 18 keypoints and INT8 calibration files.
- **Good at:** Drop-in recognition stages after a detector in DeepStream pipelines.
- **Weak at:** Plates need to be larger than 16x16 pixels and within limited camera angles; only runs via TAO, DeepStream or TensorRT; last updates were in late 2024.
- **Research note (no link, unverified):** No community threads found for these two; the cards themselves warn that accuracy was measured on NVIDIA's own California and CCPD data and recommend checking fit for your use.
- **Links:** [Home](https://catalog.ngc.nvidia.com/orgs/nvidia/teams/tao/models/lprnet)

### MagpieTTS Multilingual 357M and legacy FastPitch plus HiFi-GAN

**neural-model** · by NVIDIA · 0.36B params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MagpieTTS NVIDIA Open Model License; FastPitch CC-BY-4.0 · released 2025-12 · active

- **What it does:** MagpieTTS is an encoder-decoder codec-token TTS covering 12 languages with five English voices. Older FastPitch plus HiFi-GAN and BigVGAN vocoders (BigVGAN has 1.9M downloads) are the classic NeMo TTS stack.
- **Good at:** Production-style multilingual speech inside the Riva ecosystem.
- **Weak at:** Few voices; older FastPitch checkpoints date from 2022; BigVGAN is mainly used as a vocoder in other projects.
- **Research note (no link, unverified):** BigVGAN v2 (MIT) has more than 1.9M downloads, which suggests it is pulled in as a vocoder by other projects.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/magpie_tts_multilingual_357m)
- **Popularity:** 249 Hugging Face likes · 15,662 recent downloads · licence on record: other

### NeMo Speech (NVIDIA-NeMo/Speech framework)

**library** · by NVIDIA · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2019 · active

- **What it does:** Training and inference framework behind Parakeet, Canary and the Nemotron ASR, diarization and TTS models; the repository was renamed from NeMo to Speech and has about 18.8k stars.
- **Good at:** Fine-tuning ASR on your own language or domain; the home of every NVIDIA speech checkpoint.
- **Weak at:** Heavy dependency stack; Python 3.13 unsupported at one point; fine-tuning Parakeet on non-English data and intermittent CUDA OOM during Parakeet-TDT-0.6B fine-tuning are common issue topics; .nemo files are packaged blobs.
- **What people say:** A HN user said NeMo is a little awkward though they were amazed it ran on a laptop CPU, and another asked why there is no plain PyTorch code for the architectures. Issues describe poor results fine-tuning Parakeet v2 TDT on Hindi, and random CUDA OOM.
- **Links:** [Repo](https://github.com/NVIDIA-NeMo/Speech)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44942731) · [2](https://github.com/NVIDIA-NeMo/Speech/issues/13825) · [3](https://github.com/NVIDIA-NeMo/Speech/issues/15037)
- **Popularity:** 18,809 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48905134)

### Nemotron 3 Diarization

**neural-model** · by NVIDIA · 0.1B params · needs about 0.5 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: OpenMDW-1.1 · released 2026-09 · active

- **What it does:** Open-weight 'who spoke when' model following Sortformer, handling up to eight speakers in offline or streaming mode with latency as low as 80 ms per chunk and arbitrary audio length through chunking.
- **Good at:** Streaming diarization paired with streaming ASR; one checkpoint covers both low-latency and offline settings.
- **Weak at:** Caps at eight speakers; first released in September 2026 so tooling is young.
- **What people say:** 810 likes and about 219k downloads within three months; community Core ML ports exist. Earlier NeMo MSDD diarization drew a 57-comment issue about slowness.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/Nemotron-3-Diarization)
- **Discussion:** [1](https://github.com/NVIDIA-NeMo/Speech/issues/7101)
- **Popularity:** 815 Hugging Face likes · 218,851 recent downloads · licence on record: openmdw-1.1
- **How it works, from the project's page** (picked by a model, not rewritten): “Nemotron 3 Diarization is an open-weight speaker diarization model designed to determine "who spoke when" in real-world audio.” [source](https://huggingface.co/nvidia/Nemotron-3-Diarization)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50170608) · [2](https://news.ycombinator.com/item?id=50169920)

### Nemotron 3.5 Bolt E4B (4GB) and Nemotron 3 Nano 4B

**neural-model** · by NVIDIA · 8B total (4B effective) for Bolt E4B; 4B for Nano params · needs about 5 GB of memory (estimate) · runs on nvidia, cpu, apple, amd · licence: Bolt: OpenMDW-1.1; Nano 4B: NVIDIA Nemotron Open Model License · released 2026-10 · active

- **What it does:** Bolt E4B is NVIDIA's post-trained Gemma-4-E4B tuned for low-latency voice and device assistants, tool use and grounding, shipped as a Q4_K_M GGUF of about 4 GB with a DFlash speculative-decoding drafter. Nano 4B is trained from scratch with switchable reasoning.
- **Good at:** Fast time-to-first-token local assistants with headroom left for ASR and TTS in the same 16 GB box.
- **Weak at:** Bolt inherits Gemma 4 limits; llama.cpp recipe was marked pending on the card; reasoning mode adds latency.
- **Research note (no link, unverified):** Bolt E4B 4GB reached about 200k downloads and 689 likes within two months; Nano 4B has about 300k downloads.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB)
- **Family** (as declared on Hugging Face): quantized from [nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16)
- **Popularity:** 694 Hugging Face likes · 203,206 recent downloads · licence on record: other

### Nemotron ASR Streaming (English 0.6B and Nemotron 3.5 ASR multilingual 40 locales)

**neural-model** · by NVIDIA · 0.6B params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: English model NVIDIA Open Model License; Nemotron 3.5 ASR OpenMDW-1.1 · released 2025-12 · active

- **What it does:** Cache-aware FastConformer-RNNT streaming recognisers that process only new audio with reused encoder context. The 3.5 version, released June 2026, adds language-ID prompting and covers 40 language-locales in one model.
- **Good at:** True low-latency streaming with configurable chunk size and many concurrent streams per GPU; the English model has 638 likes and the multilingual 1,284.
- **Weak at:** Streaming engine expects NeMo or a derived runtime; Core ML ports are community-made.
- **What people say:** Users who run Nemotron streaming ASR locally are happy with it: one uses it daily through Handy and says it works wonderfully well, another built a local closed-caption overlay on the 3.5 0.6B model, and others use it in voice-agent pipelines (paired with Magpie TTS and an LLM) and in a community C++ port. It's often named alongside Parakeet streaming as a good English option, though one comparison found Moonshine streaming subjectively faster at similar accuracy, and a developer notes that streaming models in general trade some accuracy for latency compared with offline ones.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50036811) · [2](https://news.ycombinator.com/item?id=50532784) · [3](https://news.ycombinator.com/item?id=46742667) · [4](https://news.ycombinator.com/item?id=46889613) · [5](https://news.ycombinator.com/item?id=48757798) · [6](https://news.ycombinator.com/item?id=47189303)
- **Popularity:** 1,285 Hugging Face likes · 392,012 recent downloads · licence on record: other

### Nemotron Parse 2.0 (document parsing VLM)

**neural-model** · by NVIDIA · about 0.9B params · needs about 2.5 GB of memory (estimate) · runs on nvidia, cpu · licence: OpenMDW-1.1 · released 2026-06 · active

- **What it does:** Turns a page image into structured text with layout classes, bounding boxes, reading order, tables and charts, with an expanded multilingual vocabulary.
- **Good at:** Small enough to run on a consumer GPU for PDF and screenshot parsing.
- **Weak at:** Needs layout-specific prompts; relatively new.
- **What people say:** One commenter holds it up as an example of a small 0.9B model that is very accurate at a narrow task, document feature classification. They imagine it baked into dedicated chips that could process tens of thousands of documents a second, as part of a broader trend of small models getting smarter.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/NVIDIA-Nemotron-Parse-2.0)
- **Family** (as declared on Hugging Face): superseded by [Nemotron-3.5-Parse](../documents-text/document-ocr-and-parsing-small-vlms.md#nemotron-35-parse)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49218509)
- **Popularity:** 167 Hugging Face likes · 1,230,115 recent downloads · licence on record: openmdw-1.1
- **How it works, from the project's page** (picked by a model, not rewritten): “NVIDIA Nemotron Parse 2.0 transforms document images into structured, machine-readable representations with text, layout classes, bounding boxes, and reading-order information.” [source](https://huggingface.co/nvidia/NVIDIA-Nemotron-Parse-2.0)
- **When to use it, from the project's page** (picked by a model, not rewritten): “NVIDIA Nemotron Parse 2.0 is intended for document understanding, information retrieval, data extraction, and multimodal data-curation workflows.” “NVIDIA Nemotron Parse 2.0 is designed for developers and teams building document intelligence, retrieval-augmented generation (RAG), curator, extractor, and agentic AI applications.” [source](https://huggingface.co/nvidia/NVIDIA-Nemotron-Parse-2.0)

### Nemotron retrieval (llama-nemotron-embed-1b-v2, Nemotron-3.5-Rerank-1B)

**neural-model** · by NVIDIA · 1B to 1.5B params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: NVIDIA Open Model License (embed v2); OpenMDW-1.1 (rerank) · released 2025-10 · active

- **What it does:** A multilingual text embedder with 8192-token context and Matryoshka sizes, and a multimodal reranker for text and page images.
- **Good at:** Multilingual and visual-document RAG on one consumer GPU.
- **Weak at:** Larger than tiny CPU embedders; licences differ between members of the family.
- **Research note (no link, unverified):** Embed 1B v2 has 350k downloads; I found no community comparison threads.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/llama-nemotron-embed-1b-v2)
- **Popularity:** 67 Hugging Face likes · 353,315 recent downloads · licence on record: other

### NGC Catalog (NVIDIA GPU Cloud models and containers)

**tool-app** · by NVIDIA · memory need unknown · runs on nvidia · licence: Catalog access is free; each asset has its own licence (NVIDIA Open Model License, NGC terms, Apache-2.0) · released unknown · maintained

- **What it does:** NVIDIA's hub for containers, Helm charts, collections and pretrained models. For small models it is the home of the TAO vision zoo and some Riva speech models, and it increasingly points to build.nvidia.com and Hugging Face for new releases.
- **Good at:** Authoritative, versioned model cards with input sizes, training data and limitations spelled out; ONNX and deployable variants for DeepStream.
- **Weak at:** Many models run only on NVIDIA hardware through TAO, DeepStream or TensorRT and use encrypted files with a published load key; a developer account is often needed; the catalog page itself carries no migration notice.
- **What people say:** One HN commenter points to the NGC catalog as NVIDIA's source of ready containers; I found no threads praising NGC as a place to discover models.
- **Links:** [Home](https://catalog.ngc.nvidia.com/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45947437)

### NVIDIA Riva Skills (ASR, TTS, NMT server)

**tool-app** · by NVIDIA · needs about 8 GB of memory (estimate) · runs on nvidia · licence: NVIDIA EULA (docs link an AI Enterprise trial; free-tier terms are not stated on the guide page) · released unknown · maintained

- **What it does:** GPU-accelerated Docker and Kubernetes server version 2.26.0 offering streaming and batch speech recognition, TTS including zero-shot voice, translation and punctuation, with models pulled from NGC or built with NeMo.
- **Good at:** Low-latency production speech on a single NVIDIA GPU with gRPC clients (the python-clients library is MIT).
- **Weak at:** Container-first deployment; licence terms for production are unclear from the docs; python clients have dependency issues such as a missing protobuf requirement in 2.25.1.
- **What people say:** GitHub issues for the Python client talk about relaxing pinned dependencies, missing tags and an import failure from a missing protobuf dependency. The most common remark online is that open Parakeet and Canary models are easier to use than the Riva stack.
- **Links:** [Repo](https://github.com/nvidia-riva/python-clients) · [Home](https://docs.nvidia.com/deeplearning/riva/user-guide/docs/index.html)
- **Discussion:** [1](https://github.com/nvidia-riva/python-clients/issues/172) · [2](https://github.com/nvidia-riva/python-clients/issues/165)
- **Popularity:** 146 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/nvidia-riva/python-clients/issues/3)

### Parakeet TDT 0.6B v3 (and v2)

**neural-model** · by NVIDIA · 0.6B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, apple, npu, phone, browser, amd · licence: CC-BY-4.0 · released 2025-08 · active

- **What it does:** FastConformer TDT speech recogniser with punctuation and capitalisation; v3 covers 25 European languages and v2 is English only.
- **Good at:** Very fast offline transcription on GPU and even laptop CPU; widely repackaged (LiteRT for MediaPipe, Core ML, OpenVINO, Ryzen AI NPU, Qualcomm).
- **Weak at:** European languages only (no Asian languages); users report occasional stutter or dropped words; NeMo install friction.
- **What people say:** HN users call it amazing and faster than Whisper on a laptop CPU, say it works great on CPU on Intel, and that it changed how they dictate to coding agents. One notes stuttering issues.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3)
- **Family** (as declared on Hugging Face): others here built on it: [Phonon-2](../speech-audio/speech-to-text-offline-transcription.md#phonon-2), [FluidAudio (Parakeet, Kokoro, Silero VAD and diarization as Core ML)](../ecosystems-hubs-catalogs/apple-core-ml-models-and-foundation-models-adapters.md#fluidaudio-parakeet-kokoro-silero-vad-and-diarization-as-core-ml), [MediaPipe Audio Transcriber (Parakeet TDT 0.6B v3 INT8)](../ecosystems-hubs-catalogs/mediapipe-task-bundles.md#mediapipe-audio-transcriber-parakeet-tdt-06b-v3-int8)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44942731) · [2](https://news.ycombinator.com/item?id=47363754) · [3](https://news.ycombinator.com/item?id=44886647) · [4](https://news.ycombinator.com/item?id=47040375)
- **Popularity:** 1,312 Hugging Face likes · 552,485 recent downloads · licence on record: cc-by-4.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50015975) · [2](https://news.ycombinator.com/item?id=50074285)

### PeopleNet (DetectNet_v2 ResNet34)

**neural-model** · by NVIDIA · n/a (8.4 MB pruned INT8 download) params · needs about 0.5 GB of memory (estimate) · runs on nvidia, npu · licence: NVIDIA Open Model License (card says ready for commercial use); a Renesas ONNX port exists on Hugging Face · released unknown · maintained

- **What it does:** 3-class detector for people, bags and faces at 960x544, trained on retail footage; pruned INT8 build is only 8.4 MB.
- **Good at:** Dependable person counting in indoor and retail cameras, and as a reference primary detector in DeepStream pipelines.
- **Weak at:** Misses objects under about 10x10 pixels; weaker in low light, IR, fisheye or moving cameras; bag and face classes less accurate than person; needs clustering post-processing.
- **What people say:** The NVIDIA-AI-IOT deepstream_tao_apps repo (456 stars) is the main public set of sample apps for running TAO models in DeepStream. Renesas published an ONNX port of the ResNet34 variant on Hugging Face, so it is reused beyond NVIDIA hardware.
- **Links:** [Hugging Face](https://huggingface.co/Renesas/TAO-PeopleNet-R34-ONNX) · [Repo](https://github.com/NVIDIA-AI-IOT/deepstream_tao_apps) · [Home](https://catalog.ngc.nvidia.com/orgs/nvidia/teams/tao/models/peoplenet)
- **Discussion:** [1](https://github.com/NVIDIA-AI-IOT/deepstream_tao_apps/issues/67)
- **Popularity:** 456 GitHub stars · licence on record: apache-2.0

### Riva-Translate-4B-Instruct-v2

**neural-model** · by NVIDIA · 4B params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: NVIDIA Open Model License · released 2026-04 · active

- **What it does:** Instruction-tuned translation model for English and 36 other languages that handles sentence and document level translation.
- **Good at:** Offline multi-language translation in one 4B model that fits 16 GB comfortably.
- **Weak at:** Card warns of grammar and semantic slips and suggests changing the prompt; not as widely adopted as Opus-MT or LLM translators (about 2.6k downloads).
- **Research note (no link, unverified):** No community threads found; downloads are modest compared with NVIDIA's speech models.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/Riva-Translate-4B-Instruct-v2)
- **Family** (as declared on Hugging Face): fine-tuned from [nvidia/Mistral-NeMo-12B-Base](https://huggingface.co/nvidia/Mistral-NeMo-12B-Base)
- **Popularity:** 25 Hugging Face likes · 2,675 recent downloads
- **How it works, from the project's page** (picked by a model, not rewritten): “The Riva-Translate-4B-Instruct-v2 Neural Machine Translation model translates text in English and 36 non-English languages.” [source](https://huggingface.co/nvidia/Riva-Translate-4B-Instruct-v2)

### TAO Toolkit (Train, Adapt, Optimize) and tao-pytorch

**library** · by NVIDIA · needs about 8 GB of memory (estimate) · runs on nvidia · licence: tao-pytorch Apache-2.0; toolkit terms not stated on the docs home page · released unknown · active

- **What it does:** Fine-tuning, pruning, quantization and export toolkit for vision models (detection, segmentation, depth, 3D perception, re-identification, OCR, embeddings) that outputs TensorRT-ready engines. Version 7.3.0; 7.0 moved from a CLI to agent prompts.
- **Good at:** Turning a handful of labelled images into a pruned, int8, DeepStream-ready detector with one workflow; includes auto-labeling and data services.
- **Weak at:** Tied to NVIDIA GPUs; TensorFlow models and BYOM are deprecated; the open repo has packaging issues such as missing modules and no tagged releases.
- **What people say:** tao-pytorch issues include missing-module errors, a request for tagged releases and CI failures flagged by automated agents. A 2023 HN post titled 'Nvidia Tao Guide for Model Comparison in Object Detection' shows interest, but there is little forum chatter.
- **Links:** [Repo](https://github.com/NVIDIA-TAO/tao-pytorch) · [Home](https://docs.nvidia.com/tao/tao-toolkit/latest/index.html)
- **Discussion:** [1](https://github.com/NVIDIA-TAO/tao-pytorch/issues/26) · [2](https://github.com/NVIDIA-TAO/tao-pytorch/issues/41) · [3](https://news.ycombinator.com/item?id=36139776)
- **Popularity:** 133 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/NVIDIA-TAO/tao-pytorch/pull/116) · [2](https://github.com/NVIDIA-TAO/tao-pytorch/pull/146)

### TrafficCamNet and other NGC TAO detectors (DashCamNet, FaceDetect, LPDNet)

**neural-model** · by NVIDIA · n/a (5 MB compressed) params · needs about 0.5 GB of memory (estimate) · runs on nvidia · licence: TrafficCamNet: NVIDIA terms (card names no licence, says ready for commercial use); FaceDetect: NVIDIA Model EULA · released unknown · maintained

- **What it does:** DetectNet_v2 ResNet18 detectors from 5 MB. TrafficCamNet detects cars, persons, road signs and two-wheelers from traffic cameras; FaceDetect finds faces at 736x416.
- **Good at:** Small, fast, TensorRT-optimised detectors for fixed traffic and entrance cameras.
- **Weak at:** Trained mostly on North American data; the card reports metrics for cars only and is inconsistent about the primary use; small or heavily occluded faces are missed; model files are encrypted.
- **Research note (no link, unverified):** NVIDIA's own card warns about algorithmic bias and says the data would ideally cover more geographies. Community use is mostly through DeepStream sample apps.
- **Links:** [Home](https://catalog.ngc.nvidia.com/orgs/nvidia/teams/tao/models/trafficcamnet)

## Where to watch

- huggingface.co/nvidia (new speech and Nemotron releases appear here first)
- github.com/NVIDIA-NeMo/Speech
- github.com/NVIDIA-TAO/tao-pytorch
- catalog.ngc.nvidia.com
- docs.nvidia.com/tao/tao-toolkit release notes
- github.com/NVIDIA-AI-IOT
- forums.developer.nvidia.com (TAO Toolkit and Riva categories; blocked to automated fetches)
