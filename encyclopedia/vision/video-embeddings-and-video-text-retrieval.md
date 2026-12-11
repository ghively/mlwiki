# Video embeddings and video-text retrieval

*Family: [Vision](README.md) · 7 entries · maturity: moving-fast · researched 2026-12-02*

Turns video clips and text into vectors in a shared space so you can search footage with a sentence, find near-duplicate clips, or classify clips without labels.

**Uses:** Text search over personal or security footage; Semantic deduplication of video datasets; Zero-shot clip classification; Video curation for robotics and driving data; Feeding video features to downstream classifiers

## State of play

Google's VideoPrism (JAX, Apache-2.0) and NVIDIA's Cosmos-Embed1 (NVIDIA Open Model License, commercial use allowed) are the two most prominent recent open encoders, alongside older CLIP-style models such as X-CLIP, ViCLIP, LanguageBind and InternVideo2. Since late 2025, general multimodal embedding models such as Qwen3-VL-Embedding accept video directly and run at 2B size, which blurs the line with dedicated video encoders. Practical usage is still frame-sampling CLIP/SigLIP embeddings averaged over time because tooling is simpler. Open problems are PyTorch ports of JAX models, long-video handling beyond 8 to 16 frames, and the public checkpoints being weaker than the papers because of data policy.

## What's still missing

Few small, permissively licensed PyTorch-native video encoders with long-clip support; local vector-search tooling for video is mostly homegrown frame-embedding pipelines.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Cosmos-Embed1](#cosmos-embed1) | neural-model | 2.9 GB | ≤16 GB | nvidia | NVIDIA Open Model License (commercial use allowed; gated download acceptance) | active |
| [InternVideo2 CLIP / distilled S, B, L](#internvideo2-clip--distilled-s-b-l) | neural-model | 2 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [Qwen3-VL-Embedding (2B)](#qwen3-vl-embedding-2b) | neural-model | 5 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [VideoPrism](#videoprism) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 code and weights; other materials CC-BY 4.0 | active |
| [X-CLIP](#x-clip) | neural-model | 1 GB | ≤16 GB | nvidia, cpu, apple | MIT | maintained |
| [LanguageBind (video)](#languagebind-video) | neural-model | 3 GB | ≤16 GB | nvidia | MIT code; VIDAL-10M dataset CC-BY-NC | stale |
| [ViCLIP](#viclip) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | not stated on the card read | stale |

## Entries

### Cosmos-Embed1

**neural-model** · by NVIDIA · not stated on the card section read params · needs about 2.9 GB of memory (estimate) · runs on nvidia · licence: NVIDIA Open Model License (commercial use allowed; gated download acceptance) · released 2025-06 · active

- **What it does:** Joint video-text embedder for physical AI (driving, robotics), QFormer-based, in 224p, 336p and 448p versions with 256 or 768-dim embeddings; also an anomaly-detection fine-tune.
- **Good at:** Text-to-video retrieval, inverse video search, semantic dedup and kNN classification on driving and robot footage.
- **Weak at:** Tuned for 8 frames sampled at 1 to 2 fps; domain is physical AI; terms include a clause ending rights if safety guardrails are bypassed.
- **Research note (no link, unverified):** The 224p model has been downloaded hundreds of thousands of times.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/Cosmos-Embed1-224p)
- **Popularity:** 14 Hugging Face likes · 338,420 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “The video embedder processes frames individually with a ViT backbone.” [source](https://huggingface.co/nvidia/Cosmos-Embed1-224p)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It can be used for text-to-video retrieval, inverse video search, semantic deduplication, zero-shot and k-nearest-neighbors (kNN) classification, and as a base model for video curation tasks.” [source](https://huggingface.co/nvidia/Cosmos-Embed1-224p)

### InternVideo2 CLIP / distilled S, B, L

**neural-model** · by OpenGVLab (Shanghai AI Lab) · S/B/L distilled from a 1B teacher (counts not stated) params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-08 · active

- **What it does:** Video foundation model family with small distilled and MobileCLIP-based variants for video-text retrieval and recognition; the 1B and 8B models are larger.
- **Good at:** Small distilled sizes that fit consumer GPUs; the repo is still updated (InternVideo3 announced 2026.06).
- **Weak at:** 144 open issues and thin documentation of model sizes.
- **What people say:** Reports say the Stage 2 checkpoint gives disappointing zero-shot video-text retrieval in the demo, and that loading it needed code changes. The 6B Hugging Face checkpoint gave unusual results in the demo. Others ask how to extract features from raw video and for retrieval results of the finetuned 1B model.
- **Links:** [Hugging Face](https://huggingface.co/OpenGVLab/InternVideo2_CLIP_S) · [Repo](https://github.com/OpenGVLab/InternVideo)
- **Discussion:** [1](https://github.com/OpenGVLab/InternVideo/issues/107) · [2](https://github.com/OpenGVLab/InternVideo/issues/250) · [3](https://github.com/OpenGVLab/InternVideo/issues/182) · [4](https://github.com/OpenGVLab/InternVideo/issues/136)
- **Popularity:** 2,423 GitHub stars · 3 Hugging Face likes · 479 recent downloads · licence on record: apache-2.0

### Qwen3-VL-Embedding (2B)

**neural-model** · by Alibaba Qwen · 2B (also 8B) params · needs about 5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** Multimodal embedding model that takes text, images, screenshots and video (and mixes of them) into one vector space, with flexible output dimensions from 64 to 2048; GGUF conversions exist.
- **Good at:** One model for text, image and video retrieval in 30+ languages, paired with a separate reranker.
- **Weak at:** Larger than dedicated video encoders; GPU-class memory for video frames.
- **What people say:** Used in an offline semantic video search CLI as a local replacement for Gemini's embedding API, running on Apple Silicon (MPS) and NVIDIA (CUDA). The 2B variant is the suggested choice for smaller machines.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-VL-Embedding-2B) · [Paper](https://arxiv.org/abs/2601.04720)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-VL-2B-Instruct](../documents-text/document-question-answering-legacy.md#qwen3-vl-2b-instruct)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47587873)
- **Popularity:** 487 Hugging Face likes · 317,866 recent downloads · licence on record: apache-2.0

### VideoPrism

**neural-model** · by Google DeepMind · 114M (B), 354M (L), 248M (LvT-B), 580M (LvT-L) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 code and weights; other materials CC-BY 4.0 · released 2025-06 · active

- **What it does:** Foundation video encoder with B and L backbones plus LvT video-text variants for cross-modal retrieval. JAX/Flax with Hugging Face checkpoints.
- **Good at:** Strong general-purpose video features and text-to-video retrieval at small size; runs from a few hundred MB to 2.3 GB of weights.
- **Weak at:** JAX only (PyTorch listed as TODO); public models are slightly weaker than the paper's because they use different image-text data; tokenizer download had permission errors.
- **What people say:** Open issues ask for PyTorch and Hugging Face support (community ports exist), fine-tuning code, and report a blocked tokenizer bucket and a LayerNorm implementation question.
- **Links:** [Hugging Face](https://huggingface.co/google/videoprism-lvt-base-f16r288) · [Repo](https://github.com/google-deepmind/videoprism) · [Paper](https://arxiv.org/abs/2402.13217)
- **Discussion:** [1](https://github.com/google-deepmind/videoprism/issues)
- **Popularity:** 404 GitHub stars · 16 Hugging Face likes · 671 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Video retrieval and open-set classification: By pairing up the video embeddings with a text encoder in the CLIP fashion, we can do text-video retrieval and open-set video classification.” [source](https://huggingface.co/google/videoprism-lvt-base-f16r288)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40308606)

### X-CLIP

**neural-model** · by Microsoft · base and large CLIP-sized variants params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: MIT · released 2022-08 · maintained

- **What it does:** Minimal video extension of CLIP trained on video-text pairs for zero-shot video classification and text-video retrieval; in Hugging Face transformers.
- **Good at:** Easy transformers integration and low memory; a good small baseline.
- **Weak at:** Short fixed 8 or 16 frame clips; older training data.
- **What people say:** A GitHub issue asks the authors for simple inference code to try open-set video recognition.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/xclip-base-patch32) · [Repo](https://github.com/microsoft/VideoX/tree/master/X-CLIP) · [Paper](https://arxiv.org/abs/2208.02816)
- **Discussion:** [1](https://github.com/microsoft/VideoX/issues/57)
- **Popularity:** 1,072 GitHub stars · 119 Hugging Face likes · 63,882 recent downloads · licence on record: mit
- **When to use it, from the project's page** (picked by a model, not rewritten): “You can use the raw model for determining how well text goes with a given video.” [source](https://huggingface.co/microsoft/xclip-base-patch32)

### LanguageBind (video)

**neural-model** · by PKU-YuanGroup · Large and Huge video variants (counts not stated) params · needs about 3 GB of memory (estimate) · runs on nvidia · licence: MIT code; VIDAL-10M dataset CC-BY-NC · released 2023-10 · stale

- **What it does:** Binds video, audio, depth and thermal to a language embedding space; the video encoder is usable for text-video retrieval and the thermal encoder for zero-shot thermal image matching.
- **Good at:** One model family across several sensor modalities, including thermal.
- **Weak at:** Thermal and depth are LoRA-tuned only and show weak separation in the README example; last news from January 2024.
- **What people say:** One thread asks how to process more than 8 frames per video for longer clips. A maintainer reply says long videos are not handled well and the project focuses on short videos.
- **Links:** [Hugging Face](https://huggingface.co/LanguageBind/LanguageBind_Video_merge) · [Repo](https://github.com/PKU-YuanGroup/LanguageBind) · [Paper](https://arxiv.org/abs/2310.01852)
- **Discussion:** [1](https://huggingface.co/LanguageBind/LanguageBind_Video_merge/discussions/1)
- **Popularity:** 887 GitHub stars · 6 Hugging Face likes · 9,253 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “LanguageBind is a language-centric multimodal pretraining approach, taking the language as the bind across different modalities because the language modality is well-explored and contains rich semantics.” [source](https://huggingface.co/LanguageBind/LanguageBind_Video_merge)

### ViCLIP

**neural-model** · by OpenGVLab · ViT-B/16 and ViT-L/14 variants params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: not stated on the card read · released 2023 · stale

- **What it does:** CLIP-style video-text model trained on the InternVid dataset, usable as a plain video encoder.
- **Good at:** Simple, light video-text embedding with Hugging Face-format weights.
- **Weak at:** Minimal model card; set a tokenizer path by hand.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/OpenGVLab/ViCLIP-L-14-hf)
- **Family** (as declared on Hugging Face): fine-tuned from [openai/clip-vit-large-patch14](https://huggingface.co/openai/clip-vit-large-patch14)
- **Popularity:** 1 Hugging Face likes · 5,440 recent downloads

## Where to watch

- huggingface.co/nvidia (Cosmos)
- github.com/google-deepmind/videoprism
- github.com/OpenGVLab
- huggingface.co/Qwen
- r/LocalLLaMA and r/MachineLearning
