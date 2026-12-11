# Multimodal embeddings (text + image + audio)

*Family: [Retrieval & embeddings](README.md) · 18 entries · maturity: moving-fast · researched 2026-12-10*

Maps text, images, audio and sometimes video into one shared vector space so a text query can retrieve a photo, clip or page, or the reverse.

**Uses:** Local photo and video search; Cross-modal RAG over screenshots, PDFs and recordings; Zero-shot image and audio classification; Dataset deduplication and filtering

## State of play

This category changed more than any other in 2026. Until 2025 the practical choices were CLIP-style image-text models (OpenCLIP, SigLIP, Jina-CLIP) and CLAP for audio. Now there are single models that cover three or four modalities: EmbeddingGemma 2 (text, image, video, audio, Apache-2.0, loadable per modality), Jina v5 omni (CC-BY-NC), Mistral Multimodal Embed (images and video, Apache-2.0), Qwen3-VL-Embedding, Tencent OmniEVIE, and NVIDIA's Nemotron-3.5-Embed for page images. Audio-text is covered by LAION's CLAP2 family (27M-340M, trained on a 366M-pair corpus). Sizes of 0.5-5B all fit 16 GB at bf16 or quantized; the real constraints are licence (several are non-commercial) and runtime support (llama.cpp, Ollama and TEI lag the new architectures). Community interest centres on on-device photo and file search apps and, unexpectedly, reusing the shared text-audio space for tasks like speech-to-text.

## What's still missing

Few good small models cover audio *with* images and text, and non-speech sound-event understanding is weak. There is no mature llama.cpp or Ollama path for omni-embedders; most need PyTorch, ONNX or vendor servers. Licence is the other gap: the strongest omni models besides EmbeddingGemma 2 are non-commercial.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [BidirLM-Omni-2.5B-Embedding](#bidirlm-omni-25b-embedding) | neural-model | 4.9 GB | ≤16 GB | nvidia, apple | Apache-2.0 | active |
| [CLAP2 (S / M / L)](#clap2-s--m--l) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | active |
| [EmbeddingGemma 2 (full multimodal)](#embeddinggemma-2-full-multimodal) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser, npu | Apache-2.0 | active |
| [granite-embedding-748m-vision-r2](#granite-embedding-748m-vision-r2) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 | active |
| [jina-embeddings-v5-omni (nano / small)](#jina-embeddings-v5-omni-nano--small) | neural-model | 2 GB | ≤16 GB | nvidia, cpu, apple | CC-BY-NC-4.0 (non-commercial; contact vendor for commercial use) | active |
| [LAION-CLAP (htsat-fused, larger_clap)](#laion-clap-htsat-fused-larger_clap) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | maintained |
| [LCO-Embedding-Omni (3B / 7B, 2605 update)](#lco-embedding-omni-3b--7b-2605-update) | neural-model | 9.4 GB | ≤16 GB | nvidia, apple | Apache-2.0 | maintained |
| [Mistral Multimodal Embed 1B (Clipstral)](#mistral-multimodal-embed-1b-clipstral) | neural-model | 2.5 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [MobileCLIP / MobileCLIP2](#mobileclip--mobileclip2) | neural-model | 0.5 GB | ≤16 GB | phone, apple, cpu, nvidia, browser | Apple Machine Learning Research Model licence (check terms before commercial use) | maintained |
| [multi-modal-embed-small](#multi-modal-embed-small) | neural-model | 1.4 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Nemotron-3.5-Embed-1B](#nemotron-35-embed-1b) | neural-model | 3.1 GB | ≤16 GB | nvidia, cpu | OpenMDW-1.1 (open model licence; commercial use allowed) | active |
| [OmniEVIE-4B](#omnievie-4b) | neural-model | 9 GB | ≤16 GB | nvidia, apple | Apache-2.0 on the model card (the GitHub repo licence is flagged as non-standard) | active |
| [OpenCLIP (library and checkpoint zoo)](#openclip-library-and-checkpoint-zoo) | library | ? | ? | cpu, nvidia, amd, apple, browser | MIT (OpenCLIP code; weights vary by checkpoint, many Apache-2.0 or MIT) | active |
| [Ovis-Omni-Embedding-3B](#ovis-omni-embedding-3b) | neural-model | 13.3 GB | ≤16 GB | nvidia, apple | Apache-2.0 | active |
| [pplx-embed-v2-late-0.6b](#pplx-embed-v2-late-06b) | neural-model | 1.2 GB | ≤16 GB | nvidia, apple, cpu | MIT | active |
| [Qwen3-VL-Embedding (2B / 8B)](#qwen3-vl-embedding-2b--8b) | neural-model | 4.3 GB | ≤16 GB | nvidia, apple, cpu, amd | Apache-2.0 | active |
| [SigLIP 2](#siglip-2) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia, amd, apple, browser | Apache-2.0 | maintained |
| [jina-clip-v2](#jina-clip-v2) | neural-model | 1.8 GB | ≤16 GB | nvidia, cpu, apple | CC-BY-NC-4.0 (non-commercial) | superseded |

## Entries

### BidirLM-Omni-2.5B-Embedding

**neural-model** · by BidirLM · 2.45B params · needs about 4.9 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** An omni-modal embedder converted to bidirectional attention from a decoder, shipped with Sentence Transformers support.
- **Good at:** Mid-size multimodal embedder that loads with the standard library.
- **Weak at:** Little community validation (about 1.4k downloads).
- **What people say:** Users ask whether a ggml or GGUF version exists and whether vLLM support is planned. A reply mentions a third-party ggml port, and the maintainers say there are no vLLM plans.
- **Links:** [Hugging Face](https://huggingface.co/BidirLM/BidirLM-Omni-2.5B-Embedding)
- **Discussion:** [1](https://huggingface.co/BidirLM/BidirLM-Omni-2.5B-Embedding/discussions/3) · [2](https://huggingface.co/BidirLM/BidirLM-Omni-2.5B-Embedding/discussions/1)
- **Popularity:** 51 Hugging Face likes · 1,416 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Multimodal embeddings (via Sentence Transformers): cross-modal retrieval (text ↔ image, text ↔ audio), multimodal semantic similarity, clustering, and classification across text, image, and audio modalities.” [source](https://huggingface.co/BidirLM/BidirLM-Omni-2.5B-Embedding)

### CLAP2 (S / M / L)

**neural-model** · by LAION · 27M to 340M (both towers) params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** Five contrastive audio-text models trained from scratch on a 366M-pair corpus; the audio tower accepts any clip length, for zero-shot audio classification, audio-text retrieval and general audio embeddings.
- **Good at:** Open-vocabulary sound search and classification at tiny sizes; code and demo released.
- **Weak at:** English text only; audio and text only (no images); the 2023 LAION-CLAP models are still more widely supported by tooling.
- **Research note (no link, unverified):** Newly released; the older LAION CLAP checkpoints (laion/clap-htsat-fused, 8M monthly downloads) remain the common choice for local audio search.
- **Links:** [Hugging Face](https://huggingface.co/laion/clap2-small-audioxl-s1B) · [Repo](https://github.com/LAION-AI/clap2) · [Paper](https://arxiv.org/abs/2611.11592) · [Home](https://projects.laion.ai/clap2/)
- **Popularity:** 65 GitHub stars · 8 Hugging Face likes · 9,459 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “An audio tower and a text tower map audio clips and English text into a shared embedding space, so the models can be used for zero-shot audio classification, audio-text retrieval, and as general audio embeddings.” [source](https://huggingface.co/laion/clap2-small-audioxl-s1B)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Intended use: zero-shot audio tagging and classification, audio-text retrieval, audio embeddings for downstream classifiers, and data curation (for example filtering or ranking audio by text queries).” [source](https://huggingface.co/laion/clap2-small-audioxl-s1B)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Not evaluated for audio longer than 30 s, for noisy-text or non-English queries, or for safety-critical use.” [source](https://huggingface.co/laion/clap2-small-audioxl-s1B)

### EmbeddingGemma 2 (full multimodal)

**neural-model** · by Google DeepMind · 740M total (270M text + 170M vision + 300M audio) params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser, npu · licence: Apache-2.0 · released 2026-09 · active

- **What it does:** Embeds text (including code), images, video and audio, and mixtures of them, into a single 768-dimension Matryoshka space; vision and audio encoders load on demand so you only pay for the modalities you use.
- **Good at:** The first small open model that covers all four modalities with a permissive licence; text-only, text+vision (440M) and text+audio (570M) configurations; ONNX, OpenVINO and GGUF builds already exist.
- **Weak at:** Audio retrieval of non-speech sound events is weaker than speech; very new so tooling is immature; some HN readers asked why it was not compared to SigLIP2.
- **What people say:** HN readers called the arrival of a moderate-size multimodal embedder with a permissive licence overdue, and apps are already appearing (local photo and video search for Mac, Android and iOS). A separate HN project reused the shared text-audio space to do speech-to-text with an embedding model, and its author said accuracy was usable but behind cloud models.
- **Links:** [Hugging Face](https://huggingface.co/google/embeddinggemma-2) · [Paper](https://arxiv.org/abs/2610.37364) · [Home](https://blog.google/innovation-and-ai/technology/developers-tools/embeddinggemma-2/)
- **Family** (as declared on Hugging Face): others here built on it: [Smaug-AI-Image-Detector](../security-ops/image-and-video-deepfake-detection.md#smaug-ai-image-detector), [MediaPipe Universal Embedder and Semantic Retriever (EmbeddingGemma 2)](../ecosystems-hubs-catalogs/mediapipe-task-bundles.md#mediapipe-universal-embedder-and-semantic-retriever-embeddinggemma-2), [egemma-pii-secrets](../security-ops/secret-detection-in-code-and-logs.md#egemma-pii-secrets), [EmbeddingGemma Multimodal JEV (Indic)](../retrieval-embeddings/language-specific-retrieval-models.md#embeddinggemma-multimodal-jev-indic)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49980487) · [2](https://news.ycombinator.com/item?id=50069971) · [3](https://huggingface.co/google/embeddinggemma-2/discussions/23)
- **Popularity:** 3,283 Hugging Face likes · 448,535 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “EmbeddingGemma 2 is an open multimodal embedding model built by Google DeepMind which maps text (incl. code), images, video, and audio inputs—and combinations thereof—into a single, unified 768-dimensional vector space.” [source](https://huggingface.co/google/embeddinggemma-2)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Designed to run on consumer hardware such as mobile devices and laptops, EmbeddingGemma 2 delivers low-latency semantic representations for on-device applications, like search, retrieval-augmented generation (RAG), classification, and clustering.” [source](https://huggingface.co/google/embeddinggemma-2)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50290768) · [2](https://news.ycombinator.com/item?id=50135748) · [3](https://news.ycombinator.com/item?id=50080176)

### granite-embedding-748m-vision-r2

**neural-model** · by IBM · 748M params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** A visual-document embedder from the Granite R2 family for retrieving page images from text queries.
- **Good at:** Permissively licensed, small page-image retriever.
- **Weak at:** Very new, few downloads yet, no audio.
- **Research note (no link, unverified):** Hub card only.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2)
- **Family** (as declared on Hugging Face): fine-tuned from [granite-embedding-311m-multilingual-r2](../retrieval-embeddings/text-embeddings.md#granite-embedding-311m-multilingual-r2)
- **Popularity:** 74 Hugging Face likes · 453 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Model Summary: Granite-Embedding-748M-Vision-R2 is a 748M parameter multimodal embedding model from the Granite Embeddings collection for retrieving document pages directly from their images.” “One checkpoint produces two kinds of embedding from a single forward pass: a 768-dimensional single vector per query or page for fast first-stage search, and 128-dimensional multi-vectors (one per token) scored with late interaction (MaxSim) for high-accuracy search and reranking.” [source](https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2)

### jina-embeddings-v5-omni (nano / small)

**neural-model** · by Jina AI (Elastic) · 986M / 1.63B params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: CC-BY-NC-4.0 (non-commercial; contact vendor for commercial use) · released 2026-04 · active

- **What it does:** Embeds text, images, video and audio into a space aligned with the text-only v5 models, so you can index with text and query with any modality without re-indexing; task adapters and merged retrieval/classification variants plus GGUF.
- **Good at:** True omni (four modalities) in sub-2B sizes; compatible with existing v5 text indexes.
- **Weak at:** Non-commercial licence; users report very long model load times on some setups and no speedup from flash-attn.
- **What people say:** The model is heavily downloaded (480k for small) but two open discussions report 8-minute loads and no benefit from xformers/flash-attn; the vendor suspected an environment issue.
- **Links:** [Hugging Face](https://huggingface.co/jinaai/jina-embeddings-v5-omni-nano) · [Paper](https://arxiv.org/abs/2605.08384) · [Home](https://www.elastic.co/search-labs/blog/jina-embeddings-v5-omni-all-media-one-index)
- **Discussion:** [1](https://huggingface.co/jinaai/jina-embeddings-v5-omni-small/discussions/2)
- **Popularity:** 50 Hugging Face likes · 2,605 recent downloads · licence on record: cc-by-nc-4.0

### LAION-CLAP (htsat-fused, larger_clap)

**neural-model** · by LAION · ~150M-190M params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2023-02 · maintained

- **What it does:** The long-standing open audio-text contrastive model for music and general sounds, with music and speech specialised variants.
- **Good at:** Text-to-audio search, zero-shot tagging, Transformers.js build.
- **Weak at:** Fixed 10-second input; older and being replaced by CLAP2.
- **Research note (no link, unverified):** Single most downloaded audio-embedding model on the Hub in this family (8M monthly for the fused model).
- **Links:** [Hugging Face](https://huggingface.co/laion/clap-htsat-fused)
- **Popularity:** 108 Hugging Face likes · 8,326,452 recent downloads · licence on record: apache-2.0

### LCO-Embedding-Omni (3B / 7B, 2605 update)

**neural-model** · by LCO-Embedding (research group) · 4.7B (3B) / 7B+ params · needs about 9.4 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2025-10 · maintained

- **What it does:** Omni-modal embedders built on Qwen2.5-Omni that handle text, image, audio and video; a 3B refresh (2605) was posted in 2026.
- **Good at:** Audio plus vision plus text in one embedder with Apache-2.0 weights.
- **Weak at:** Research-grade packaging; heavier than Jina omni or EmbeddingGemma 2; the 7B needs quantization to fit 16 GB.
- **Research note (no link, unverified):** Low download counts (a few thousand); mostly known through leaderboards.
- **Links:** [Hugging Face](https://huggingface.co/LCO-Embedding/LCO-Embedding-Omni-3B)
- **Family** (as declared on Hugging Face): others here built on it: [LCO-Embedding-Omni (3B / 7B, GGUF builds)](../retrieval-embeddings/visual-document-retrieval.md#lco-embedding-omni-3b--7b-gguf-builds)
- **Popularity:** 16 Hugging Face likes · 2,626 recent downloads · licence on record: apache-2.0

### Mistral Multimodal Embed 1B (Clipstral)

**neural-model** · by Mistral AI · 1.24B params · needs about 2.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** A dual-encoder that embeds images, video and multilingual text into one 1024-dimension space, processing images at native resolution and aspect ratio, with a video encoder over 16 frames.
- **Good at:** Text-to-image and text-to-video search, zero-shot classification, dataset deduplication; long multilingual text.
- **Weak at:** No audio; a heavy vision tower; just released, so little ecosystem beyond a Sentence Transformers integration and early GGUF conversions.
- **Research note (no link, unverified):** Brand-new (Nov 2026) with 284 likes within days but only a few thousand downloads.
- **Links:** [Hugging Face](https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B) · [Repo](https://github.com/mistralai/mistral-multimodal-embed) · [Paper](https://arxiv.org/abs/2611.40240) · [Home](https://mistral.ai/news/mistral-multimodal-embed)
- **Popularity:** 38 GitHub stars · 347 Hugging Face likes · 5,017 recent downloads · licence on record: apache-2.0

### MobileCLIP / MobileCLIP2

**neural-model** · by Apple · S0 to S4 sizes (tens of millions to ~100M+) params · needs about 0.5 GB of memory (estimate) · runs on phone, apple, cpu, nvidia, browser · licence: Apple Machine Learning Research Model licence (check terms before commercial use) · released 2024-06 · maintained

- **What it does:** Fast mobile-optimised image-text encoders with Core ML and OpenCLIP/timm builds.
- **Good at:** On-phone and Mac image search; very small and fast.
- **Weak at:** Licence is not an OSI-approved open source licence; English text only; image and text only.
- **Research note (no link, unverified):** MobileCLIP2-S0 and S2 have 55-70k monthly downloads on the timm builds, indicating use in apps.
- **Links:** [Hugging Face](https://huggingface.co/apple/MobileCLIP-S2-OpenCLIP)
- **Popularity:** 21 Hugging Face likes · 25,727 recent downloads · licence on record: apple-amlr

### multi-modal-embed-small

**neural-model** · by vLLM Semantic Router (vllm-sr) · 337.6M per the Hub metadata (components: MiniLM-L6 text, SigLIP-base image, Whisper-tiny audio encoder, fusion) params · needs about 1.4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** A small 384-dimension composite encoder that unifies text, 512px images and 30 s audio clips, with Matryoshka and early-exit support; English only.
- **Good at:** Genuinely small three-modality embedder for routers and edge classifiers; truncatable to 32 dims.
- **Weak at:** English only; checkpoint is a PyTorch .pt rather than a standard HF format; small community.
- **Research note (no link, unverified):** About 21k downloads and 27 likes on the Hub.
- **Links:** [Hugging Face](https://huggingface.co/vllm-sr/multi-modal-embed-small)
- **Popularity:** 27 Hugging Face likes · 541 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “A compact multimodal embedding model that unifies text, image, and audio representations in a shared semantic space.” [source](https://huggingface.co/vllm-sr/multi-modal-embed-small)

### Nemotron-3.5-Embed-1B

**neural-model** · by NVIDIA · 1.55B params · needs about 3.1 GB of memory (estimate) · runs on nvidia, cpu · licence: OpenMDW-1.1 (open model licence; commercial use allowed) · released 2026-10 · active

- **What it does:** Embeds a document page image, text, or both, and retrieves it from a text query; handles charts, tables and infographics; 1B and 8B plus NVFP4 and GGUF builds.
- **Good at:** Page-image RAG (multimodal documents) with a commercially usable licence.
- **Weak at:** Images and text only (no audio or video); NVIDIA-centric runtimes.
- **Research note (no link, unverified):** Community GGUF conversions of the 1B appeared within weeks (about 1.9k downloads).
- **Links:** [Hugging Face](https://huggingface.co/nvidia/Nemotron-3.5-Embed-1B-BF16) · [Home](https://huggingface.co/blog/nvidia/nemotron-retriever-world-class-agentic-retrieval)
- **Family** (as declared on Hugging Face): fine-tuned from [mistralai/Ministral-3-3B-Instruct-2512-BF16](https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16)
- **Popularity:** 75 Hugging Face likes · 33,908 recent downloads · licence on record: other

### OmniEVIE-4B

**neural-model** · by Tencent · 4.5B params · needs about 9 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 on the model card (the GitHub repo licence is flagged as non-standard) · released 2026-11 · active

- **What it does:** A 4.5B Qwen3.5-based retriever that embeds text, images, video and visual documents; Hub tags show it is a multi-vector (late-interaction) model with Matryoshka and token compression, so index size is larger than for single-vector models.
- **Good at:** Highest-capacity open multimodal embedder here that still fits a 16 GB GPU in bf16.
- **Weak at:** Large for edge use; brand new (about 1.8k downloads); multi-vector storage; the repo licence text is ambiguous (check before commercial use).
- **Research note (no link, unverified):** 113 likes and under 2k downloads in its first days; the leaderboard claim on the card is the vendor's own.
- **Links:** [Hugging Face](https://huggingface.co/tencent/OmniEVIE-4B) · [Repo](https://github.com/Tencent/OmniEVIE) · [Paper](https://arxiv.org/abs/2611.32203)
- **Family** (as declared on Hugging Face): fine-tuned from [Small instruct LLM with constrained decoding (Qwen3.5, Gemma 4 E2B/E4B)](../documents-text/zero-shot-and-few-shot-text-classification.md#small-instruct-llm-with-constrained-decoding-qwen35-gemma-4-e2be4b)
- **Popularity:** 64 GitHub stars · 116 Hugging Face likes · 1,956 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/Tencent/OmniEVIE/issues/1)

### OpenCLIP (library and checkpoint zoo)

**library** · by LAION / OpenCLIP community · memory need unknown · runs on cpu, nvidia, amd, apple, browser · licence: MIT (OpenCLIP code; weights vary by checkpoint, many Apache-2.0 or MIT) · released 2021 · active

- **What it does:** OpenCLIP is the open implementation and checkpoint zoo for CLIP-style image-text models (ViT-B/32 up to large), the common non-vendor path to local image search.
- **Good at:** Hundreds of checkpoints with identical API; training and fine-tuning support; ONNX exports.
- **Weak at:** Checkpoint licences differ and must be checked per model; older models are weaker multilingual.
- **Research note (no link, unverified):** Photo-search tools discussed on Hacker News are built on CLIP-class encoders like these.
- **Links:** [Repo](https://github.com/mlfoundations/open_clip)
- **Popularity:** 14,305 GitHub stars

### Ovis-Omni-Embedding-3B

**neural-model** · by ATH-MaaS · 3B params · needs about 13.3 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2026-09 · active

- **What it does:** A 3B universal embedding model initialized from Qwen2.5-Omni-3B that maps text, images, visual documents, video and audio into one vector space for any-to-any retrieval.
- **Good at:** One encoder for several input types, including audio, as described on its model card.
- **Weak at:** Recent release from a small maker, so long-run adoption is not yet established.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/ATH-MaaS/Ovis-Omni-Embedding-3B)

### pplx-embed-v2-late-0.6b

**neural-model** · by Perplexity · ~0.6B (340M active) params · needs about 1.2 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT · released 2026-08 · active

- **What it does:** A multimodal late-interaction (ColBERT-style) retriever that works on text, images and visual documents with one 128-dimension vector per token, built on Qwen3.5 with bidirectional attention.
- **Good at:** Visual-document and text retrieval in one model; 0.6B and 9B share a vector space so queries from the small model can search an index built with the large one.
- **Weak at:** Multi-vector storage is large; the 9B partner does not fit 16 GB comfortably.
- **Research note (no link, unverified):** Hub card only.
- **Links:** [Hugging Face](https://huggingface.co/perplexity-ai/pplx-embed-v2-late-0.6b)
- **Popularity:** 80 Hugging Face likes · 2,544 recent downloads · licence on record: mit

### Qwen3-VL-Embedding (2B / 8B)

**neural-model** · by Alibaba Qwen · 2.1B / 8.1B params · needs about 4.3 GB of memory (estimate) · runs on nvidia, apple, cpu, amd · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** Unified text, image and video embedder (with matching Qwen3-VL-Reranker) that includes document-screenshot retrieval; GGUF builds exist for both sizes.
- **Good at:** Strong multimodal and visual-document retrieval with a permissive licence; 2B fits comfortably; 8B fits 16 GB only quantized (FP8 and GGUF builds exist).
- **Weak at:** No audio; heavier than CLIP-class models; llama.cpp support for embedding is via community GGUF conversions.
- **What people say:** Users on Hacker News say it embeds video into the same vector space as text and images, fully offline, running on Apple Silicon (MPS) and NVIDIA (CUDA). The 8B model needs about 18GB of RAM, with the 2B suggested for smaller machines. People ask whether it can replace Gemini's embedding API for local use.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-VL-Embedding-2B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-VL-2B-Instruct](../documents-text/document-question-answering-legacy.md#qwen3-vl-2b-instruct)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47587873) · [2](https://news.ycombinator.com/item?id=47513187) · [3](https://news.ycombinator.com/item?id=47513178)
- **Popularity:** 487 Hugging Face likes · 317,866 recent downloads · licence on record: apache-2.0

### SigLIP 2

**neural-model** · by Google · 375M (base) up to ~1B (giant) params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, browser · licence: Apache-2.0 · released 2025-02 · maintained

- **What it does:** A multilingual image-text encoder family (base, large, so400m, giant; fixed and NaFlex-resolution variants) that gives per-image and per-text vectors for search and zero-shot classification.
- **Good at:** The standard open image-text search backbone; ONNX and Rust servers exist; strong multilingual zero-shot classification.
- **Weak at:** Image and text only; text tower has short context; no audio or video.
- **What people say:** Millions of monthly downloads on several sizes; on HN several local photo-search tools (e.g. Rust pipelines that tag and hash images locally) are built on it, and a reader asked why EmbeddingGemma 2 was not compared against SigLIP2.
- **Links:** [Hugging Face](https://huggingface.co/google/siglip2-base-patch16-224)
- **Family** (as declared on Hugging Face): others here built on it: [CalorieK](../long-tail-domains/meal-photo-calorie-estimation.md#caloriek), [Alphabet-Sign-Language-Detection](../long-tail-domains/sign-language-recognition-and-translation.md#alphabet-sign-language-detection), [Dog-Breed-120](../long-tail-domains/pet-breed-and-animal-pose.md#dog-breed-120), [Fire-Detection-Siglip2 and vit-fire-detection](../vision/fire-and-smoke-detection.md#fire-detection-siglip2-and-vit-fire-detection), [Food-101 classifiers (Swin, SigLIP2, MobileNet)](../long-tail-domains/meal-photo-calorie-estimation.md#food-101-classifiers-swin-siglip2-mobilenet), [Community GeoGuessr classifiers on the Hub](../geospatial-earth-observation/photo-geolocation-geoclip-streetclip.md#community-geoguessr-classifiers-on-the-hub)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49980487)
- **Popularity:** 163 Hugging Face likes · 1,273,962 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47711904)

### jina-clip-v2

**neural-model** · by Jina AI · 865M params · needs about 1.8 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: CC-BY-NC-4.0 (non-commercial) · released 2024-10 · superseded

- **What it does:** A multilingual, 89-language text-image embedder with 8k text context and Matryoshka dimensions.
- **Good at:** Multilingual image search with long text queries.
- **Weak at:** Non-commercial licence; superseded by Jina v5 omni.
- **Research note (no link, unverified):** Moderate downloads (61k monthly); the licence is the usual complaint.
- **Links:** [Hugging Face](https://huggingface.co/jinaai/jina-clip-v2)
- **Family** (as declared on Hugging Face): quantized from [jinaai/xlm-roberta-flash-implementation](https://huggingface.co/jinaai/xlm-roberta-flash-implementation)
- **Popularity:** 346 Hugging Face likes · 63,032 recent downloads · licence on record: cc-by-nc-4.0

## Where to watch

- MMEB (TIGER-Lab), MIEB, MAEB and ViDoRe leaderboards
- google, mistralai, jinaai, Qwen, nvidia, tencent, laion on Hugging Face
- github.com/google-gemma
- r/LocalLLaMA and r/selfhosted for local photo-search app threads
- HN 'multimodal embedding' threads
