# Music and audio embeddings / similarity

*Family: [Retrieval & embeddings](README.md) · 20 entries · maturity: moving-fast · researched 2026-12-02*

Map audio clips or whole songs to vectors so similar sounds, genres, moods or text descriptions land near each other.

**Uses:** Self-hosted music library playlists and radio (similar songs); Text-to-music or text-to-sound search; Feature extractor for tagging, genre or mood classifiers; Dataset dedupe and clustering of audio

## State of play

Two families dominate: contrastive audio-text models (LAION-CLAP, now CLAP2 with five sizes from 27M to 340M, plus MuQ-MuLan) and self-supervised music encoders (MERT v1 and v2, MuQ). Most of the music-specific encoders are non-commercial (MERT and MuQ weights are CC-BY-NC) while the CLAP line and Google's EmbeddingGemma 2, which now takes audio alongside text, image and video, are Apache-2.0. Older general-purpose embedders such as AST, PANNs, VGGish, YAMNet, OpenL3 and Essentia's Discogs-EffNet/MAEST/MusiCNN are still the practical choice for CPU, phone and self-hosted music servers like AudioMuse-AI. Classic signal processing (librosa MFCC, chroma, tempo) remains a legitimate baseline. Open issues: unclear provenance of some community CLAP checkpoints, licence limits on music data, and heavy memory use when analysing whole libraries. Non-neural fingerprinting (Chromaprint, Olaf) is still the standard for 'is this the same recording' while embeddings answer 'what sounds alike'; the two are complementary and the fingerprint tools are the only ones that run on microcontrollers.

## What's still missing

No permissively licensed (Apache/MIT) music-specific encoder at MERT/MuQ quality: the strongest music encoders are all non-commercial, and CLAP2 plus EmbeddingGemma 2 are general audio models. No open benchmark-free 'what sounds similar to human listeners' dataset.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Audio Spectrogram Transformer (AST)](#audio-spectrogram-transformer-ast) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple | BSD-3-Clause | maintained |
| [AudioMuse-AI](#audiomuse-ai) | tool-app | 8 GB | ≤16 GB | cpu, nvidia, apple | AGPL-3.0 | active |
| [BEATs](#beats) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia | MIT (unilm repository) | maintained |
| [Chromaprint / fpcalc (AcoustID)](#chromaprint--fpcalc-acoustid) | library | 50 MB | ≤16 GB | cpu, phone | LGPL-2.1 overall (original code MIT; FFT backend licence also applies to binaries) | maintained |
| [CLaMP 3](#clamp-3) | neural-model | ? | ? | nvidia, cpu | MIT (code) | maintained |
| [CLAP2 (xxs / xs / small / medium / large)](#clap2-xxs--xs--small--medium--large) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 (code MIT) | active |
| [EmbeddingGemma 2](#embeddinggemma-2) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 | active |
| [Essentia and MTG pretrained models (Discogs-EffNet, MAEST, MusiCNN)](#essentia-and-mtg-pretrained-models-discogs-effnet-maest-musicnn) | library | 0.5 GB | ≤16 GB | cpu, nvidia, mcu | Essentia library AGPL-3.0; MTG models CC-BY-NC-SA-4.0 with a commercial licence on request | active |
| [LAION-CLAP (clap-htsat-fused)](#laion-clap-clap-htsat-fused) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [larger_clap_music / larger_clap_general / music_and_speech](#larger_clap_music--larger_clap_general--music_and_speech) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [LCO-Embedding-Omni (audio route)](#lco-embedding-omni-audio-route) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [librosa](#librosa) | library | 0.1 GB | ≤16 GB | cpu | ISC | active |
| [MERT v1 (95M / 330M)](#mert-v1-95m--330m) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-NC-4.0 (non-commercial) | maintained |
| [MERT v2 (30s and FullSong)](#mert-v2-30s-and-fullsong) | neural-model | 1.4 GB | ≤16 GB | nvidia, apple, cpu | CC-BY-NC-4.0 (non-commercial) | active |
| [MuQ (large-msd-iter)](#muq-large-msd-iter) | neural-model | 0.8 GB | ≤16 GB | nvidia, cpu, apple | weights CC-BY-NC-4.0, code MIT | maintained |
| [MuQ-MuLan-large](#muq-mulan-large) | neural-model | ? | ? | nvidia, cpu, apple | CC-BY-NC-4.0 (non-commercial) | maintained |
| [Olaf](#olaf) | library | 50 MB | ≤16 GB | cpu, mcu, browser, phone | AGPL-3.0 (README warns about patents on the underlying technique) | maintained |
| [OpenL3](#openl3) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [PANNs (CNN14 and friends)](#panns-cnn14-and-friends) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, phone | MIT | stale |
| [VGGish and YAMNet](#vggish-and-yamnet) | neural-model | 0.1 GB | ≤16 GB | cpu, phone, mcu | Apache-2.0 | stale |

## Entries

### Audio Spectrogram Transformer (AST)

**neural-model** · by MIT · 86.6M params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: BSD-3-Clause · released 2021 · maintained

- **What it does:** ViT-style transformer over mel spectrograms fine-tuned on AudioSet; its pooled features are widely used as general audio embeddings.
- **Good at:** Extremely popular (billions of downloads reported on the Hub), easy in Transformers.
- **Weak at:** Sound-event oriented rather than musical; fixed 10-second windows.
- **Research note (no link, unverified):** Appears as the backbone behind many community genre, speech-emotion and deepfake demos.
- **Links:** [Hugging Face](https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593) · [Paper](https://arxiv.org/abs/2104.01778)
- **Family** (as declared on Hugging Face): others here built on it: [AI-Music-Detection AST classifiers](../speech-audio/audio-deepfake-and-ai-music-detection.md#ai-music-detection-ast-classifiers), [Community fine-tunes of AST and wav2vec2 for heart sounds](../speech-audio/medical-audio-cough-heart-and-lung-sound-classification.md#community-fine-tunes-of-ast-and-wav2vec2-for-heart-sounds)
- **Popularity:** 384 Hugging Face likes · 1,576,518 recent downloads · licence on record: bsd-3-clause

### AudioMuse-AI

**tool-app** · by NeptuneHub (community) · bundles MusiCNN, CLAP/DCLAP and other models (about 2.2 GB of models) params · needs about 8 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: AGPL-3.0 · released 2025 · active

- **What it does:** Self-hosted sonic analysis that builds similar-song playlists, instant mixes and text search for Navidrome, Jellyfin, LMS/Lyrion, Emby and Plex without relying on tags.
- **Good at:** Turns a local library into a recommender without cloud services; Docker, Helm and native builds; tested down to a Raspberry Pi 5 with 8 GB.
- **Weak at:** CPU- and RAM-hungry during analysis; QEMU virtual CPUs without AVX2 will not start it.
- **What people say:** GitHub issues show real-world friction: out-of-memory errors in ONNX runtime on a worker that were fixed by resetting memory per track, server freezes during analysis and CLAP loading problems; the maintainer fixes quickly and falls back to CPU if a long track fills a 6 GB GPU.
- **Links:** [Repo](https://github.com/NeptuneHub/AudioMuse-AI) · [Home](https://neptunehub.github.io/AudioMuse-AI/)
- **Discussion:** [1](https://github.com/NeptuneHub/AudioMuse-AI/issues/225) · [2](https://github.com/NeptuneHub/AudioMuse-AI/issues/302) · [3](https://github.com/NeptuneHub/AudioMuse-AI/issues/452)
- **Popularity:** 3,055 GitHub stars · licence on record: AGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “AudioMuse-AI is an opensource and self-hosted tool that uses sonic analysis to rediscover forgotten songs in your music library and generate groove-aware playlists that also capture the meaning behind each track, without relying on metadata or external APIs.” [source](https://github.com/NeptuneHub/AudioMuse-AI)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Clustering: Automatically groups sonically similar songs, creating genre-defying playlists based on the music's actual sound.” [source](https://github.com/NeptuneHub/AudioMuse-AI)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49521343) · [2](https://news.ycombinator.com/item?id=47784983)

### BEATs

**neural-model** · by Microsoft · ~90M params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT (unilm repository) · released 2022 · maintained

- **What it does:** Audio pre-training with acoustic tokenizers; checkpoints serve as general audio feature extractors.
- **Good at:** Strong general audio representation at base-model size.
- **Weak at:** Weights are distributed through the unilm repo, not as a clean HF model; research-style packaging.
- **Research note (no link, unverified):** Used as the audio backbone in several captioning and bioacoustics projects.
- **Links:** [Repo](https://github.com/microsoft/unilm)
- **Popularity:** 22,254 GitHub stars · licence on record: MIT

### Chromaprint / fpcalc (AcoustID)

**library** · by AcoustID (Lukas Lalinsky) · needs about 50 MB of memory (estimate) · runs on cpu, phone · licence: LGPL-2.1 overall (original code MIT; FFT backend licence also applies to binaries) · released 2010 · maintained

- **What it does:** Classic non-neural audio fingerprint library behind AcoustID: turns audio into a compact fingerprint for identifying a recording or finding duplicate files.
- **Good at:** Exact-recording identification and de-duplication of music libraries; runs anywhere; tagging tools like MusicBrainz Picard use it.
- **Weak at:** Identifies the same recording, not 'sounds similar'; fragile to heavy pitch or tempo changes.
- **Research note (no link, unverified):** Treated as the default fingerprinting tool for self-hosted libraries; I read the repo and licence file, not user threads.
- **Links:** [Repo](https://github.com/acoustid/chromaprint) · [Home](https://acoustid.org/chromaprint)
- **Popularity:** 1,439 GitHub stars
- **Discussions that name it:** [1](https://github.com/acoustid/chromaprint/issues/38)

### CLaMP 3

**neural-model** · by Shangda Wu et al. (sander-wood) · not stated in what I read params · memory need unknown · runs on nvidia, cpu · licence: MIT (code) · released 2025-02 · maintained

- **What it does:** Aligns sheet music, MIDI-like symbolic scores, audio and text in one space across many languages for music retrieval.
- **Good at:** Cross-modal music retrieval including notation and unseen languages.
- **Weak at:** Research code; heavy pipeline.
- **Research note (no link, unverified):** Niche; a GGUF conversion exists but few users.
- **Links:** [Hugging Face](https://huggingface.co/sander-wood/clamp3) · [Repo](https://github.com/sanderwood/clamp3)
- **Family** (as declared on Hugging Face): fine-tuned from [XLM-RoBERTa (base, large)](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#xlm-roberta-base-large)
- **Popularity:** 263 GitHub stars · 15 Hugging Face likes · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “It leverages contrastive learning to align diverse music modalities into a shared representation space, enabling seamless cross-modal retrieval.” “CLaMP 3 provides scripts for semantic search, semantic similarity calculation, retrieval performance evaluation, and feature extraction across five modalities.” [source](https://huggingface.co/sander-wood/clamp3)

### CLAP2 (xxs / xs / small / medium / large)

**neural-model** · by LAION · 27.3M, 48.3M, 103.9M, 152.8M, 340.1M params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 (code MIT) · released 2026-11 · active

- **What it does:** A new family of audio-text contrastive models trained from scratch on LAION-Audio-XL (366M audio-text pairs) with a variable-length audio tower so clips of any length need no cropping.
- **Good at:** Five sizes, the tiny one is under 30M; GGUF and ONNX community conversions already exist.
- **Weak at:** English text; just released (Dec 2026), few independent evaluations.
- **Research note (no link, unverified):** Thousands of downloads in its first days; no threads yet.
- **Links:** [Hugging Face](https://huggingface.co/laion/clap2-large-audioxl-s1B) · [Repo](https://github.com/LAION-AI/clap2)
- **Popularity:** 65 GitHub stars · 16 Hugging Face likes · 8,023 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “An audio tower and a text tower map audio clips and English text into a shared embedding space, so the models can be used for zero-shot audio classification, audio-text retrieval, and as general audio embeddings.” [source](https://huggingface.co/laion/clap2-large-audioxl-s1B)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Intended use: zero-shot audio tagging and classification, audio-text retrieval, audio embeddings for downstream classifiers, and data curation (for example filtering or ranking audio by text queries).” [source](https://huggingface.co/laion/clap2-large-audioxl-s1B)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Not evaluated for audio longer than 30 s, for noisy-text or non-English queries, or for safety-critical use.” [source](https://huggingface.co/laion/clap2-large-audioxl-s1B)

### EmbeddingGemma 2

**neural-model** · by Google DeepMind · 740M total (270M text + 170M vision + 300M audio) params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** A multimodal embedder with text, code, images, video and audio in one 768-dim space; the audio encoder loads on its own so you can skip modalities you do not need; handles minutes of audio in an 8k context.
- **Good at:** Permissive, runs on phones and laptops, Matryoshka sizes.
- **Weak at:** General audio rather than music-specific; community audio probes and ONNX ports are still appearing.
- **What people say:** Users praise EmbeddingGemma 2 for speed and breadth: one embedded all of Hacker News on a laptop iGPU via OpenVINO for a combined meaning and keyword search, and another says it has been blowing their mind. Commenters also note it is a multimodal embedding model rather than a decision model.
- **Links:** [Hugging Face](https://huggingface.co/google/embeddinggemma-2)
- **Family** (as declared on Hugging Face): others here built on it: [Smaug-AI-Image-Detector](../security-ops/image-and-video-deepfake-detection.md#smaug-ai-image-detector), [MediaPipe Universal Embedder and Semantic Retriever (EmbeddingGemma 2)](../ecosystems-hubs-catalogs/mediapipe-task-bundles.md#mediapipe-universal-embedder-and-semantic-retriever-embeddinggemma-2), [egemma-pii-secrets](../security-ops/secret-detection-in-code-and-logs.md#egemma-pii-secrets), [EmbeddingGemma Multimodal JEV (Indic)](../retrieval-embeddings/language-specific-retrieval-models.md#embeddinggemma-multimodal-jev-indic)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50290768) · [2](https://news.ycombinator.com/item?id=50199218) · [3](https://news.ycombinator.com/item?id=50135748) · [4](https://news.ycombinator.com/item?id=50071960)
- **Popularity:** 3,283 Hugging Face likes · 448,535 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “EmbeddingGemma 2 is an open multimodal embedding model built by Google DeepMind which maps text (incl. code), images, video, and audio inputs—and combinations thereof—into a single, unified 768-dimensional vector space.” “Flexible footprint: Combines a 270M parameter text backbone (130M transformer \+ 140M embedder) with selectively loadable vision (170M) and audio (300M) encoders, allowing developers to load only the modalities required for their use case.” [source](https://huggingface.co/google/embeddinggemma-2)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Designed to run on consumer hardware such as mobile devices and laptops, EmbeddingGemma 2 delivers low-latency semantic representations for on-device applications, like search, retrieval-augmented generation (RAG), classification, and clustering.” [source](https://huggingface.co/google/embeddinggemma-2)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “In float16 the model returns NaN or silently degraded embeddings rather than raising an error, so the failure is easy to miss.” [source](https://huggingface.co/google/embeddinggemma-2)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50080176)

### Essentia and MTG pretrained models (Discogs-EffNet, MAEST, MusiCNN)

**library** · by Music Technology Group, UPF · small CNNs and a transformer (sizes not listed on the models page) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, mcu · licence: Essentia library AGPL-3.0; MTG models CC-BY-NC-SA-4.0 with a commercial licence on request · released 2019 · active

- **What it does:** C++/Python audio analysis library with pretrained embedding extractors: Discogs-EffNet and MAEST (trained on Discogs styles), MSD-MusiCNN, plus wrappers for VGGish, YAMNet and OpenL3.
- **Good at:** Battle-tested, CPU-friendly, ships many ready classifiers on top of the embeddings (genre, mood, instrument).
- **Weak at:** NC-SA model licence; AGPL library; TensorFlow-era packaging.
- **Research note (no link, unverified):** Self-hosted music projects originally built on Essentia models (AudioMuse-AI later exported MusiCNN straight to ONNX to drop the dependency).
- **Links:** [Repo](https://github.com/MTG/essentia) · [Home](https://essentia.upf.edu/models.html)
- **Popularity:** 3,827 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://github.com/MTG/essentia/pull/1088) · [2](https://github.com/MTG/essentia/issues/330) · [3](https://github.com/MTG/essentia/pull/1142) · [4](https://github.com/MTG/essentia/pull/809)

### LAION-CLAP (clap-htsat-fused)

**neural-model** · by LAION · 153.6M params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2023 · maintained

- **What it does:** Contrastive language-audio pretraining: embeds audio clips and text into one space for zero-shot classification and audio-text retrieval.
- **Good at:** The default open audio-text embedder; native in Transformers; huge adoption (hundreds of millions of downloads).
- **Weak at:** Fixed-length clips; music side is weaker than dedicated music models; repo quiet since 2025.
- **What people say:** Users ask how to fine-tune it and reproduce results; a GitHub thread shows confusion over which checkpoint (original or the Transformers-format larger_clap_music) is which, with maintainers saying they did not upload the latter.
- **Links:** [Hugging Face](https://huggingface.co/laion/clap-htsat-fused) · [Repo](https://github.com/LAION-AI/CLAP)
- **Discussion:** [1](https://github.com/LAION-AI/CLAP/issues/172) · [2](https://github.com/LAION-AI/CLAP/issues/59)
- **Popularity:** 2,367 GitHub stars · 108 Hugging Face likes · 8,326,452 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/LAION-AI/CLAP/pull/118) · [2](https://github.com/LAION-AI/CLAP/issues/129) · [3](https://github.com/LAION-AI/CLAP/issues/83)

### larger_clap_music / larger_clap_general / music_and_speech

**neural-model** · by LAION (community-converted) · ~190M params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2023-10 · maintained

- **What it does:** Larger CLAP variants trained on music, general audio or music-plus-speech mixes; used inside Flux-style audio tools.
- **Good at:** Music-specific CLAP embeddings through the Transformers API; OpenVINO int8 build exists.
- **Weak at:** Provenance is murky (the maintainers said they did not upload that Hub copy).
- **What people say:** Well used (over a million downloads for the music version) but users report different results from the original LAION checkpoints. gorse-io published GGUF conversions of the larger_clap and CLAP2 models in late 2026, so they can be served by llama.cpp-style runtimes.
- **Links:** [Hugging Face](https://huggingface.co/laion/larger_clap_music)
- **Discussion:** [1](https://github.com/LAION-AI/CLAP/issues/172)
- **Popularity:** 55 Hugging Face likes · 140,429 recent downloads · licence on record: apache-2.0

### LCO-Embedding-Omni (audio route)

**neural-model** · by LCO-Embedding · 3B / 7B params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-03 · active

- **What it does:** Omni-modal embedding model that also embeds audio clips next to text and images; GGUF quants exist.
- **Good at:** Text-to-audio retrieval with a single local model.
- **Weak at:** General audio; not tuned for music similarity, and tooling for audio inputs in llama.cpp is young.
- **Research note (no link, unverified):** Early; downloads in the hundreds to few thousand.
- **Links:** [Hugging Face](https://huggingface.co/marksverdhei/LCO-Embedding-Omni-3B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [LCO-Embedding-Omni (3B / 7B, 2605 update)](../retrieval-embeddings/multimodal-embeddings-text-image-audio.md#lco-embedding-omni-3b--7b-2605-update)
- **Popularity:** 5 Hugging Face likes · 946 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “LCO-Embedding-Omni-3B is a multimodal embedding model based on the Thinker component of Qwen 2.5 Omni, fine-tuned with LoRA and contrastive learning to produce 2048-dimensional embeddings from text, images, audio, and video.” [source](https://huggingface.co/marksverdhei/LCO-Embedding-Omni-3B-GGUF)

### librosa

**library** · by librosa community · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: ISC · released 2015 · active

- **What it does:** Python library for classic audio features: MFCC, chroma, spectral contrast, tempo and beat tracking, used for hand-built similarity.
- **Good at:** Transparent, no model weights, good baseline and preprocessing for neural models.
- **Weak at:** Hand features capture timbre and rhythm but not high-level musical meaning.
- **Research note (no link, unverified):** AudioMuse-AI maintainers' own write-ups mention librosa in the audio stack.
- **Links:** [Repo](https://github.com/librosa/librosa)
- **Popularity:** 9,369 GitHub stars · licence on record: ISC
- **How it works, from the project's page** (picked by a model, not rewritten): “It provides the foundational algorithms and tools required for building music information retrieval (MIR) systems.” [source](https://github.com/librosa/librosa)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50741088) · [2](https://news.ycombinator.com/item?id=50585511) · [3](https://news.ycombinator.com/item?id=50437693) · [4](https://news.ycombinator.com/item?id=46647227)

### MERT v1 (95M / 330M)

**neural-model** · by m-a-p (Multimodal Art Projection) · 95M / 330M params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-NC-4.0 (non-commercial) · released 2023-06 · maintained

- **What it does:** A self-supervised music understanding encoder (pitch and timbre teachers) that gives frame-level features for tagging, key, beat, emotion and similarity.
- **Good at:** Very popular music feature extractor (millions of downloads); many Spaces build on it.
- **Weak at:** Non-commercial; 24 kHz, about 30 s windows; custom code.
- **Research note (no link, unverified):** Used as the backbone in many community music-emotion, genre and AI-music-detection projects.
- **Links:** [Hugging Face](https://huggingface.co/m-a-p/MERT-v1-95M) · [Paper](https://arxiv.org/abs/2306.00107)
- **Popularity:** 65 Hugging Face likes · 73,882 recent downloads · licence on record: cc-by-nc-4.0

### MERT v2 (30s and FullSong)

**neural-model** · by m-a-p · 632M (FullSong) params · needs about 1.4 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: CC-BY-NC-4.0 (non-commercial) · released 2026-09 · active

- **What it does:** A bidirectional music encoder; the FullSong variant handles whole songs of 30 to 360 seconds, released alongside the YuE2 music generator.
- **Good at:** Full-song context for structure-aware embeddings.
- **Weak at:** Non-commercial; pinned to specific torch/transformers versions.
- **Research note (no link, unverified):** Over 10k downloads in a couple of months; few threads.
- **Links:** [Hugging Face](https://huggingface.co/m-a-p/MERT-v2-FullSong)
- **Popularity:** 63 Hugging Face likes · 11,654 recent downloads · licence on record: cc-by-nc-4.0

### MuQ (large-msd-iter)

**neural-model** · by Tencent AI Lab (OpenMuQ) · 333M params · needs about 0.8 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: weights CC-BY-NC-4.0, code MIT · released 2025-01 · maintained

- **What it does:** Self-supervised music representation model using mel residual vector quantisation targets, trained on the Million Song Dataset; the backbone for several recent music generators and structure analysers.
- **Good at:** Strong, widely used (millions of downloads); GGUF conversion exists.
- **Weak at:** Non-commercial weights; in-house training data not released.
- **What people say:** On GitHub people asked about the training data; the team said their in-house dataset will not be released and suggested Million Song, music4all and MTG-Jamendo instead.
- **Links:** [Hugging Face](https://huggingface.co/OpenMuQ/MuQ-large-msd-iter) · [Repo](https://github.com/tencent-ailab/MuQ)
- **Discussion:** [1](https://github.com/tencent-ailab/MuQ/issues/1)
- **Popularity:** 403 GitHub stars · 28 Hugging Face likes · 188,110 recent downloads · licence on record: cc-by-nc-4.0
- **Discussions that name it:** [1](https://github.com/tencent-ailab/MuQ/issues/5) · [2](https://github.com/tencent-ailab/MuQ/issues/12) · [3](https://github.com/tencent-ailab/MuQ/issues/13)

### MuQ-MuLan-large

**neural-model** · by Tencent AI Lab (OpenMuQ) · large (not stated on the card) params · memory need unknown · runs on nvidia, cpu, apple · licence: CC-BY-NC-4.0 (non-commercial) · released 2025-01 · maintained

- **What it does:** A joint music-text embedding (MuLan-style) built on MuQ, so you can search songs with text prompts in English or Chinese.
- **Good at:** Text-to-music retrieval and conditioning for music generators (DiffRhythm and others use it).
- **Weak at:** Non-commercial; the forward pass detaches gradients by default per a GitHub request.
- **Research note (no link, unverified):** Used as a conditioning encoder in many music-generation demos.
- **Links:** [Hugging Face](https://huggingface.co/OpenMuQ/MuQ-MuLan-large) · [Repo](https://github.com/tencent-ailab/MuQ)
- **Popularity:** 403 GitHub stars · 31 Hugging Face likes · 113,708 recent downloads · licence on record: cc-by-nc-4.0
- **Discussions that name it:** [1](https://github.com/tencent-ailab/MuQ/issues/5) · [2](https://github.com/tencent-ailab/MuQ/issues/13) · [3](https://github.com/tencent-ailab/MuQ/issues/7)

### Olaf

**library** · by Joren Six (IPEM Ghent) · needs about 50 MB of memory (estimate) · runs on cpu, mcu, browser, phone · licence: AGPL-3.0 (README warns about patents on the underlying technique) · released 2020 · maintained

- **What it does:** C library for content-based audio search using landmark fingerprints; includes a CLI, Python wrapper, REST API, an ESP32 and Teensy build and a roughly 75 KB WebAssembly build.
- **Good at:** Live and offline audio identification on tiny hardware, in the browser, or in a Docker container.
- **Weak at:** Landmark matching is robust to noise but not to heavy time-stretch; AGPL; the maintainer says issue responses can take months.
- **Research note (no link, unverified):** Its README is candid that development comes in bursts; a JOSS paper documents it. No independent threads read.
- **Links:** [Repo](https://github.com/JorenSix/Olaf)
- **Popularity:** 428 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://github.com/JorenSix/Olaf/issues/50) · [2](https://github.com/JorenSix/Olaf/issues/34)

### OpenL3

**neural-model** · by MARL (NYU) · ~4M audio branch (not stated in the repo summary I read) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2019 · stale

- **What it does:** Self-supervised audio (and image) embeddings learned from audio-visual correspondence, available in music and environmental variants.
- **Good at:** Simple, MIT-licensed general-purpose audio embedding with tunable output size.
- **Weak at:** Repo untouched since 2023; older than CLAP and MERT.
- **Research note (no link, unverified):** Still shows up as a baseline in audio-embedding benchmarks.
- **Links:** [Repo](https://github.com/marl/openl3)
- **Popularity:** 606 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “OpenL3 is an open-source Python library for computing deep audio and image embeddings.” [source](https://github.com/marl/openl3)

### PANNs (CNN14 and friends)

**neural-model** · by Qiuqiang Kong et al. · CNN14 ~80M; MobileNetV2, CNN6, CNN10 smaller params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: MIT · released 2020 · stale

- **What it does:** Large-scale AudioSet-pretrained audio tagging CNNs whose penultimate layer is a general audio embedding; a LiteRT build exists for mobile.
- **Good at:** Light, mature, runs on CPU and phones.
- **Weak at:** Superseded for quality by transformer and CLAP-style models.
- **Research note (no link, unverified):** Common drop-in for sound-event features in hobby projects.
- **Links:** [Repo](https://github.com/qiuqiangkong/audioset_tagging_cnn)
- **Popularity:** 1,802 GitHub stars · licence on record: MIT
- **When to use it, from the project's page** (picked by a model, not rewritten): “The PANNs have been used for audio tagging and sound event detection.” “Some of PANNs such as DecisionLevelMax (the best), DecisionLevelAvg, DecisionLevelAtt) can be used for frame-wise sound event detection.” [source](https://github.com/qiuqiangkong/audioset_tagging_cnn)

### VGGish and YAMNet

**neural-model** · by Google · ~72M and ~3.7M params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, mcu · licence: Apache-2.0 · released 2017 · stale

- **What it does:** AudioSet-trained CNN embedders from the TensorFlow model garden; YAMNet is a MobileNet-sized event classifier whose embeddings are used as cheap features.
- **Good at:** Tiny and everywhere (TFLite, Essentia, Edge Impulse).
- **Weak at:** Dated; music similarity quality is poor versus MERT or CLAP.
- **Research note (no link, unverified):** Still the first thing many TinyML projects try.
- **Links:** [Home](https://essentia.upf.edu/models.html)

## Where to watch

- huggingface.co/laion, m-a-p and OpenMuQ
- MTG (UPF) Essentia releases
- ISMIR proceedings
- NeptuneHub/AudioMuse-AI releases
- r/selfhosted, r/musicservers, r/navidrome (Reddit not reachable from this session)
