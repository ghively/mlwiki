# Self-hosted suite model stores (Immich, Nextcloud Recognize, Jellyfin plugins)

*Family: [Ecosystems, hubs & catalogs](README.md) · 16 entries · maturity: mature · researched 2026-12-02*

Small models bundled inside self-hosted photo, file and media servers so search, tagging, faces, subtitles and music similarity run on your own box.

**Uses:** Free-text photo search and duplicate or similar-photo finding; Face detection and clustering into named people; Auto-tagging objects, landmarks, video actions and music genres in Nextcloud; Local subtitles, intro detection and music analysis for Jellyfin and other media servers

## State of play

Immich ships a separate machine-learning service that downloads CLIP or SigLIP models for smart search, an InsightFace detector and recogniser for faces, and PaddleOCR PP-OCRv5 models for text in images; clustering is a DBSCAN-derived algorithm. Its model memory estimates range from about 1 GB for a ViT-B-32 class model to roughly 4 GB for the largest multilingual ones, so everything fits well under 16 GB. Nextcloud Recognize runs TensorFlow.js models (EfficientNet v2, landmark model, face-api.js, MoViNet, Musicnn) and is weighed down by memory use on big libraries; newer Nextcloud ExApps run llama.cpp, Whisper and translation back ends. PhotoPrism bundles YuNet, SFace, FaceNet, EfficientFormerV2 and an NSFW classifier, LibrePhotos uses InsightFace and OpenCLIP, and Ente runs its ML on the user's device. The big licence trap is that Immich's face models come from InsightFace, whose packaged models are for non-commercial research. In the Jellyfin ecosystem the ML sits in plugins: Whisper subtitles, Chromaprint-based intro detection and music analysis.

## What's still missing

Commercially clean face recognition for these suites: InsightFace models are non-commercial, so permissive options (YuNet plus SFace as in PhotoPrism) are the open alternative. No suite ships a pet recogniser.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AudioMuse-AI](#audiomuse-ai) | tool-app | 4 GB | ≤16 GB | cpu, nvidia | AGPL-3.0 | active |
| [Ente on-device ML](#ente-on-device-ml) | tool-app | ? | ? | phone, browser, cpu | AGPL-3.0 | active |
| [Immich face clustering (DBSCAN-derived)](#immich-face-clustering-dbscan-derived) | classical-method | ? | ? | cpu | AGPL-3.0 | active |
| [Immich machine-learning service](#immich-machine-learning-service) | tool-app | 1 GB | ≤16 GB | cpu, nvidia, amd, npu | AGPL-3.0; each downloaded model carries its own licence | active |
| [Immich multilingual CLIP (nllb-clip, XLM-Roberta)](#immich-multilingual-clip-nllb-clip-xlm-roberta) | neural-model | 4 GB | ≤16 GB | cpu, nvidia | per model card (open_clip releases) | maintained |
| [Immich SigLIP and SigLIP2 models](#immich-siglip-and-siglip2-models) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, amd | Apache-2.0 (upstream SigLIP) | active |
| [Immich ViT-B-32 (openai) smart search](#immich-vit-b-32-openai-smart-search) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, amd, npu | MIT (OpenAI CLIP weights) | maintained |
| [InsightFace buffalo_l / antelopev2 (Immich face models)](#insightface-buffalo_l--antelopev2-immich-face-models) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, amd, npu | code MIT, but models and training data are for non-commercial research use only; commercial licensing by request | maintained |
| [Intro Skipper (Jellyfin)](#intro-skipper-jellyfin) | classical-method | 0.1 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [LibrePhotos](#librephotos) | tool-app | 8 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [Nextcloud Face Recognition](#nextcloud-face-recognition) | tool-app | 1 GB | ≤16 GB | cpu | AGPL-3.0 | maintained |
| [Nextcloud local AI ExApps (llm2, stt_whisper2, translate2, context_chat)](#nextcloud-local-ai-exapps-llm2-stt_whisper2-translate2-context_chat) | tool-app | ? | ? | cpu, nvidia | llm2 MIT, stt_whisper2 AGPL-3.0, translate2 MIT, context_chat AGPL-3.0 | active |
| [Nextcloud Recognize](#nextcloud-recognize) | tool-app | 4 GB | ≤16 GB | cpu | AGPL-3.0 | maintained |
| [PhotoPrism bundled models](#photoprism-bundled-models) | tool-app | ? | ? | cpu | AGPL-3.0 with membership and trademark terms; bundled models keep upstream licences (Apache-2.0, MIT, BSD-2) | active |
| [PP-OCRv5 models in Immich](#pp-ocrv5-models-in-immich) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, npu | Apache-2.0 | active |
| [WhisperSubs (Jellyfin)](#whispersubs-jellyfin) | tool-app | 1 GB | ≤16 GB | cpu, nvidia, amd | GPL-3.0 | active |

## Entries

### AudioMuse-AI

**tool-app** · by community (NeptuneHub) · MusiCNN, DCLAP, Whisper, gte-multilingual-base via ONNX Runtime params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: AGPL-3.0 · released 2025 · active

- **What it does:** Self-hosted sonic analysis for music libraries on Navidrome, Jellyfin, Emby, Plex, LMS and Lyrion: clustering, similar-song playlists, text search by mood, lyrics search, and finding a library track from a 20-second recording.
- **Good at:** Smart playlists across several media servers with one deployment, analysed locally.
- **Weak at:** Needs a first full analysis pass; a Postgres plus workers architecture is heavy for tiny boxes.
- **What people say:** Users say AudioMuse-AI does a good job generating playlists and populating similar artists, and its Jellyfin plugin automates playlist creation. One bug report describes albums that show up in search but cannot be used to build playlists.
- **Links:** [Repo](https://github.com/NeptuneHub/AudioMuse-AI) · [Home](https://github.com/NeptuneHub/audiomuse-ai-plugin)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50189241) · [2](https://news.ycombinator.com/item?id=49521343) · [3](https://github.com/NeptuneHub/AudioMuse-AI/issues/327)
- **Popularity:** 3,055 GitHub stars · licence on record: AGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “AudioMuse-AI is an opensource and self-hosted tool that uses sonic analysis to rediscover forgotten songs in your music library and generate groove-aware playlists that also capture the meaning behind each track, without relying on metadata or external APIs.” [source](https://github.com/NeptuneHub/AudioMuse-AI)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Clustering: Automatically groups sonically similar songs, creating genre-defying playlists based on the music's actual sound.” [source](https://github.com/NeptuneHub/AudioMuse-AI)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47784983)

### Ente on-device ML

**tool-app** · by Ente · memory need unknown · runs on phone, browser, cpu · licence: AGPL-3.0 · released unknown · active

- **What it does:** End-to-end encrypted photo cloud whose face detection and semantic search run on the user's device; Ente's blog describes CLIP via GGML on desktop and on-device face search.
- **Good at:** Privacy: the server never sees plaintext images.
- **Weak at:** Mobile and web ML details are thinly documented on the blog.
- **Research note (no link, unverified):** Blog posts in 2026 say its on-device ML is now faster.
- **Links:** [Repo](https://github.com/ente-io/ente) · [Home](https://ente.com/blog/)
- **Popularity:** 30,752 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42724292) · [2](https://news.ycombinator.com/item?id=37656161) · [3](https://news.ycombinator.com/item?id=42420460)

### Immich face clustering (DBSCAN-derived)

**classical-method** · by Immich · memory need unknown · runs on cpu · licence: AGPL-3.0 · released 2023 · active

- **What it does:** Incremental density-based clustering over face embeddings: a face becomes a person if enough near neighbours exist (minimum recognised faces, default 3), and leftovers are resolved in a nightly job.
- **Good at:** Handling growing libraries without reclustering everything; leaves strangers unassigned.
- **Weak at:** Tuning the distance and minimum-faces settings is manual.
- **What people say:** Feature requests ask for pluggable face back ends such as DeepFace; maintainers say the current design was chosen for reasons.
- **Links:** [Repo](https://github.com/immich-app/immich)
- **Discussion:** [1](https://github.com/immich-app/immich/discussions/25851)
- **Popularity:** 120,746 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44427210)

### Immich machine-learning service

**tool-app** · by Immich · pluggable models params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, npu · licence: AGPL-3.0; each downloaded model carries its own licence · released 2022 · active

- **What it does:** Separate container that serves smart-search embeddings, face detection and recognition, and OCR; hardware acceleration backends are CUDA, ROCm, OpenVINO, ARM NN on Mali and RKNN, marked experimental.
- **Good at:** Local semantic photo search, people grouping and text search without a cloud.
- **Weak at:** Large libraries need hours of CPU time; some models do not work on all accelerators; face model cannot be switched without redoing named faces.
- **What people say:** Users ask for pet detection (cats in particular are not picked up and one cat was detected as a person), new face back ends, and EmbeddingGemma 2 as a search model; a maintainer ran benchmarks and found the small-hardware claims did not hold up and the extra complexity was not worth it.
- **Links:** [Hugging Face](https://huggingface.co/immich-app) · [Repo](https://github.com/immich-app/immich)
- **Discussion:** [1](https://github.com/immich-app/immich/discussions/32173) · [2](https://github.com/immich-app/immich/discussions/7151) · [3](https://github.com/immich-app/immich/discussions/25851)
- **Popularity:** 120,746 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48969507)

### Immich multilingual CLIP (nllb-clip, XLM-Roberta)

**neural-model** · by community research models via Immich · base and large variants params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: per model card (open_clip releases) · released 2023-12 · maintained

- **What it does:** Multilingual CLIP families; nllb models expect the query in the language set in user settings and xlm and siglip2 models understand any language.
- **Good at:** Searching photos in non-English languages.
- **Weak at:** Starts around 4 GB of model memory, which puts them out of reach for small boxes.
- **What people say:** A user request notes the good multilingual options all need a decent server while those that fit small hardware are the weak ones.
- **Links:** [Hugging Face](https://huggingface.co/immich-app)
- **Discussion:** [1](https://github.com/immich-app/immich/discussions/32173)

### Immich SigLIP and SigLIP2 models

**neural-model** · by Google via Immich · B-16 to SO400M params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, amd · licence: Apache-2.0 (upstream SigLIP) · released 2025-03 · active

- **What it does:** Newer, stronger smart-search embeddings including ViT-B-16-SigLIP2 and ViT-SO400M-16-SigLIP2-384; docs list peak memory around 3 GB to about 4 GB at fp32 on CPU.
- **Good at:** Better multilingual and general search than the default, understanding queries regardless of language setting.
- **Weak at:** Several times the memory of the default; re-running the Smart Search job on the whole library is required when switching.
- **Research note (no link, unverified):** Used by those who want better search; the docs warn memory and time numbers are estimates.
- **Links:** [Hugging Face](https://huggingface.co/immich-app)

### Immich ViT-B-32 (openai) smart search

**neural-model** · by Immich (OpenAI CLIP export) · about 150M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, npu · licence: MIT (OpenAI CLIP weights) · released 2023-10 · maintained

- **What it does:** English-focused CLIP image and text towers, the fast default for contextual photo search; the converted model has the most downloads of any Immich model.
- **Good at:** Small and quick, runs on modest CPUs.
- **Weak at:** English only; weaker than newer SigLIP models.
- **What people say:** Immich's own docs say the default is fast but better options exist at a speed and memory cost.
- **Links:** [Hugging Face](https://huggingface.co/immich-app/ViT-B-32__openai)
- **Discussion:** [1](https://github.com/immich-app/immich/discussions/32173)
- **Popularity:** 19 Hugging Face likes · 217,716 recent downloads

### InsightFace buffalo_l / antelopev2 (Immich face models)

**neural-model** · by InsightFace · detector plus ArcFace-style recogniser params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, npu · licence: code MIT, but models and training data are for non-commercial research use only; commercial licensing by request · released 2021 · maintained

- **What it does:** Face detection and embedding models that Immich and LibrePhotos use; Immich offers buffalo_s, buffalo_m, buffalo_l and antelopev2.
- **Good at:** Reliable face boxes and embeddings on CPUs.
- **Weak at:** Non-commercial weights; changing model requires rerunning recognition and loses tagged faces; babies and young children are merged easily.
- **What people say:** Users ask how to move from buffalo_l to antelopev2 without losing hundreds of named faces and which one to choose; another reports kids' baby photos being merged as one person.
- **Links:** [Hugging Face](https://huggingface.co/immich-app/buffalo_l) · [Repo](https://github.com/deepinsight/insightface)
- **Discussion:** [1](https://github.com/immich-app/immich/discussions/5028) · [2](https://github.com/immich-app/immich/discussions/4440)
- **Popularity:** 30,351 GitHub stars · 61 Hugging Face likes · 9 recent downloads · licence on record: other

### Intro Skipper (Jellyfin)

**classical-method** · by community · n/a (Chromaprint audio fingerprints, silence and black-frame detection) params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2022 · active

- **What it does:** Jellyfin plugin that fingerprints the audio of episodes with Chromaprint through jellyfin-ffmpeg to find intro and credit sequences and adds skip buttons.
- **Good at:** Intro skipping with no neural network.
- **Weak at:** Needs jellyfin-ffmpeg with Chromaprint support; since Jellyfin 10.10 it no longer modifies the UI by itself.
- **What people say:** Users say the Intro Skipper plugin is straightforward to install and detects intros well enough to run on auto-skip. Others found the beta buggy, and some clients did not add skip buttons because the plugin was not official.
- **Links:** [Repo](https://github.com/intro-skipper/intro-skipper)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39236557) · [2](https://news.ycombinator.com/item?id=36380939) · [3](https://news.ycombinator.com/item?id=36381967)
- **Popularity:** 2,984 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Analyzes the audio of television episodes to detect and skip over intros.” [source](https://github.com/intro-skipper/intro-skipper)

### LibrePhotos

**tool-app** · by community · InsightFace, OpenCLIP ViT-B/32, LFM2.5-VL 450M captioning params · needs about 8 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released unknown · active

- **What it does:** Self-hosted photo manager with face detection (InsightFace plus hdbscan and an MLP ported to numpy), OpenCLIP tagging and semantic search, and image captioning, all on ONNX Runtime without PyTorch.
- **Good at:** Permissively licensed full ML photo stack.
- **Weak at:** README says ML features are memory-intensive and recommends 8 GB or more.
- **What people say:** Commenters call LibrePhotos feature-complete and easy to run, but a little buggy and less polished than Immich. One user reported a scan that stopped after one file when reading from an NFS mount.
- **Links:** [Repo](https://github.com/LibrePhotos/librephotos)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42534154) · [2](https://news.ycombinator.com/item?id=32974953) · [3](https://github.com/LibrePhotos/librephotos/issues/167)
- **Popularity:** 8,190 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “A self-hosted, open-source photo management service with automatic face recognition, object detection, and semantic search — powered by modern machine learning.” [source](https://github.com/LibrePhotos/librephotos)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=35181299)

### Nextcloud Face Recognition

**tool-app** · by community (Matias De lellis) · dlib-based models via php-pdlib params · needs about 1 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 · released 2018 · maintained

- **What it does:** Nextcloud app that queues new images, detects faces and groups them by similarity with PHP dlib bindings; needs about 1 GB of RAM and a memory limit configured with occ.
- **Good at:** Dedicated face grouping with per-user opt-in.
- **Weak at:** Dependence on the pdlib PHP extension has caused PHP version and packaging pain; last release April 2025.
- **What people say:** Top issues are asking for pdlib packages for new Ubuntu and Debian releases and PHP 8 support.
- **Links:** [Repo](https://github.com/matiasdelellis/facerecognition)
- **Discussion:** [1](https://github.com/matiasdelellis/facerecognition/issues/275) · [2](https://github.com/matiasdelellis/facerecognition/issues/456)
- **Popularity:** 557 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=39856652) · [2](https://news.ycombinator.com/item?id=25373141) · [3](https://news.ycombinator.com/item?id=28224890)

### Nextcloud local AI ExApps (llm2, stt_whisper2, translate2, context_chat)

**tool-app** · by Nextcloud · any GGUF model (llm2); Whisper models params · memory need unknown · runs on cpu, nvidia · licence: llm2 MIT, stt_whisper2 AGPL-3.0, translate2 MIT, context_chat AGPL-3.0 · released 2024 · active

- **What it does:** On-premises backends for the Nextcloud Assistant: a llama.cpp text processor for any GGUF model, local Whisper speech-to-text, translation and a document chat; Nextcloud rates Whisper yellow on its ethical AI scale because training data is not open.
- **Good at:** Keeping Assistant features on your own hardware through the AppAPI.
- **Weak at:** You choose and supply the model; performance depends on that choice.
- **Links:** [Repo](https://github.com/nextcloud/llm2)
- **Popularity:** 34 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/nextcloud/llm2/issues/62) · [2](https://github.com/nextcloud/llm2/issues/50)

### Nextcloud Recognize

**tool-app** · by Nextcloud community (Marcel Klehr) · object 1 GB, landmarks 300 MB, video actions 50 MB, music 50 MB (download sizes) params · needs about 4 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 · released 2021 · maintained

- **What it does:** Tags photos, video and music in Nextcloud with Collaborative Tags using EfficientNet v2 for objects, a landmarks model, face-api.js for faces, MoViNet for actions and Musicnn for genres, all via TensorFlow.js inside Node.js.
- **Good at:** Fully local tagging inside Nextcloud with open training data for most models.
- **Weak at:** About 4 GB RAM recommended; native speed needs AVX and glibc; large batch sizes have stalled face jobs for weeks; results can be lost when files move between users.
- **What people say:** The most commented issues are about face jobs blocked by large batches, classifier processes killed by out-of-memory on big images, and clusters merging many people into one.
- **Links:** [Repo](https://github.com/nextcloud/recognize)
- **Discussion:** [1](https://github.com/nextcloud/recognize/issues/967) · [2](https://github.com/nextcloud/recognize/issues/111) · [3](https://github.com/nextcloud/recognize/issues/475)
- **Popularity:** 700 GitHub stars · licence on record: AGPL-3.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Note that end-to-end encrypted files are not possible to be processed by recognize, because the server by design cannot read them.” [source](https://github.com/nextcloud/recognize)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44427731) · [2](https://news.ycombinator.com/item?id=32541887)

### PhotoPrism bundled models

**tool-app** · by PhotoPrism · YuNet, SFace, FaceNet, EfficientFormerV2-S2, Yahoo OpenNSFW params · memory need unknown · runs on cpu · licence: AGPL-3.0 with membership and trademark terms; bundled models keep upstream licences (Apache-2.0, MIT, BSD-2) · released unknown · active

- **What it does:** Photo app whose NOTICE file lists the models it ships: YuNet face detection and SFace recognition from the OpenCV Zoo, a FaceNet model, an ImageNet classifier and the Yahoo OpenNSFW classifier.
- **Good at:** Clear model provenance documented in-repo.
- **Weak at:** Commercial and membership terms sit around the AGPL code.
- **Research note (no link, unverified):** The NOTICE file is notable for being unusually explicit about every model's licence.
- **Links:** [Repo](https://github.com/photoprism/photoprism)
- **Popularity:** 40,509 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “PhotoPrism® is an AI-powered, privacy-first app for browsing, organizing, and sharing photos and videos.” [source](https://github.com/photoprism/photoprism)

### PP-OCRv5 models in Immich

**neural-model** · by PaddlePaddle via Immich · mobile and server sizes params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, npu · licence: Apache-2.0 · released 2025 · active

- **What it does:** Text detection and recognition models used for searching text in photos, with English, Chinese, Korean, Greek and East Slavic mobile variants on the Immich Hugging Face page.
- **Good at:** Light text search over photo libraries.
- **Weak at:** Language coverage is limited to the listed variants.
- **What people say:** A maintainer-adjacent request proposes MNN to speed OCR on Rockchip boards.
- **Links:** [Hugging Face](https://huggingface.co/immich-app) · [Repo](https://github.com/PaddlePaddle/PaddleOCR)
- **Discussion:** [1](https://github.com/immich-app/immich/discussions/30449)
- **Popularity:** 93,646 GitHub stars · licence on record: Apache-2.0

### WhisperSubs (Jellyfin)

**tool-app** · by community (GeiserX) · Whisper models or Qwen3-ASR 1.7B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd · licence: GPL-3.0 · released 2026 · active

- **What it does:** Jellyfin plugin that writes missing subtitles by transcribing audio locally (via an akou server or local whisper-cli), can translate to English or from English into 24 languages, make forced subtitles and lyrics.
- **Good at:** Subtitles for titles that have none, with GPU support through CUDA, Vulkan or ROCm.
- **Weak at:** Experimental features (Qwen3-ASR, lyrics, translation); requires an extra server by default.
- **What people say:** A GitHub PR adds Qwen3-ASR as a transcription engine for the plugin. Its author says the model beats Whisper large-v3 on English and most European languages, and that the plugin previously had no way to run it.
- **Links:** [Repo](https://github.com/GeiserX/whisper-subs)
- **Discussion:** [1](https://github.com/GeiserX/whisper-subs/pull/217)
- **Popularity:** 131 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “WhisperSubs is a Jellyfin plugin that writes subtitles for the titles in your library that have none, by transcribing their audio with local AI models.” [source](https://github.com/GeiserX/whisper-subs)
- **Discussions that name it:** [1](https://github.com/GeiserX/whisper-subs/pull/220) · [2](https://github.com/GeiserX/whisper-subs/pull/226)

## Where to watch

- github.com/immich-app/immich releases and discussions
- huggingface.co/immich-app
- github.com/nextcloud/recognize and github.com/nextcloud (ExApps)
- Jellyfin plugin repositories (intro-skipper.org manifest and GitHub topic jellyfin-plugin)
- r/selfhosted, r/immich, r/jellyfin
