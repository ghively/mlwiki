# Music tagging, key, mood and genre analysis

*Family: [Speech & audio](README.md) · 12 entries · maturity: moving-fast · researched 2026-12-02*

Labels a recording with genre, mood, instruments, danceability, key or a numeric embedding that can be searched for similar tracks.

**Uses:** Self-hosted music library playlists and similar-song search; DJ key matching; Auto-tagging photos-and-music libraries such as Nextcloud; Feature extraction for recommendation research

## State of play

The Essentia TensorFlow models (Discogs-EffNet embeddings, MTG-Jamendo taggers, MAEST transformers, musicnn) are the broadest open toolbox, but their weights are CC-BY-NC-SA, which blocks commercial use. Self-hosters mostly meet them through apps: AudioMuse-AI (Navidrome, Jellyfin and Plex analysis with ONNX models) and Nextcloud Recognize (musicnn genre tags). Newer representation models such as MuQ, MuQ-MuLan and MERT give strong music embeddings but are also non-commercial. For musical key, the 2011 libkeyfinder (inside Mixxx) and Essentia's classical extractor remain the practical choices. Mood and genre labels are subjective and trained on narrow data, so expect rough matches rather than ground truth.

## What's still missing

No permissively licensed (commercial-safe) open mood and genre tagger matches the Essentia and MAEST models in quality; most strong ones are non-commercial.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AudioMuse-AI](#audiomuse-ai) | tool-app | 8 GB | ≤16 GB | cpu, nvidia, apple | AGPL-3.0 | active |
| [Community genre classifiers on the Hub (HuBERT and wav2vec2 GTZAN fine-tunes)](#community-genre-classifiers-on-the-hub-hubert-and-wav2vec2-gtzan-fine-tunes) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, browser | varies by upload | maintained |
| [Essentia TensorFlow models (Discogs-EffNet, MTG-Jamendo, musicnn, TempoCNN)](#essentia-tensorflow-models-discogs-effnet-mtg-jamendo-musicnn-tempocnn) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, browser | CC-BY-NC-SA-4.0 for the models (proprietary licence on request); Essentia code AGPL-3.0 | active |
| [Essentia.js](#essentiajs) | library | 0.1 GB | ≤16 GB | browser | AGPL-3.0 | maintained |
| [LAION CLAP music checkpoints (larger_clap_music)](#laion-clap-music-checkpoints-larger_clap_music) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | maintained |
| [libkeyfinder (KeyFinder)](#libkeyfinder-keyfinder) | library | 50 MB | ≤16 GB | cpu | GPL-3.0-or-later | maintained |
| [MAEST (Music Audio Efficient Spectrogram Transformer)](#maest-music-audio-efficient-spectrogram-transformer) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | CC-BY-NC-SA-4.0 (proprietary licence on request) | maintained |
| [MERT](#mert) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia | CC-BY-NC-4.0 (non-commercial) | maintained |
| [MuQ and MuQ-MuLan](#muq-and-muq-mulan) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | CC-BY-NC-4.0 (non-commercial) | active |
| [Nextcloud Recognize (music genre recognition)](#nextcloud-recognize-music-genre-recognition) | tool-app | 1 GB | ≤16 GB | cpu | AGPL-3.0 | active |
| [key-cnn](#key-cnn) | neural-model | 0.2 GB | ≤16 GB | cpu | AGPL-3.0 | stale |
| [musicnn](#musicnn) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia | ISC | stale |

## Entries

### AudioMuse-AI

**tool-app** · by NeptuneHub (community) · n/a (bundles MusiCNN, DCLAP, Whisper, Silero and GTE ONNX models) params · needs about 8 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: AGPL-3.0 · released 2025 · active

- **What it does:** Self-hosted sound-analysis service that scans a music library, then offers similar-track search, clustering, smart playlists from text prompts, a music map, lyrics search and more, with plugins for Navidrome, Jellyfin, Plex, Emby and others.
- **Good at:** Works without relying on metadata or an external service; native installers and Docker; runs on a Raspberry Pi 5 (8 GB).
- **Weak at:** Needs AVX2 and about 8 GB RAM; PostgreSQL 15 expected; some images are experimental.
- **What people say:** Very active repo with frequent releases (issues cover Docker tag and UI glitches), and ongoing work to improve beat and key detection at analysis time.
- **Links:** [Repo](https://github.com/NeptuneHub/AudioMuse-AI)
- **Discussion:** [1](https://github.com/NeptuneHub/AudioMuse-AI/pull/1045) · [2](https://github.com/NeptuneHub/AudioMuse-AI/issues/1042)
- **Popularity:** 3,055 GitHub stars · licence on record: AGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “AudioMuse-AI is an opensource and self-hosted tool that uses sonic analysis to rediscover forgotten songs in your music library and generate groove-aware playlists that also capture the meaning behind each track, without relying on metadata or external APIs.” [source](https://github.com/NeptuneHub/AudioMuse-AI)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Clustering: Automatically groups sonically similar songs, creating genre-defying playlists based on the music's actual sound.” [source](https://github.com/NeptuneHub/AudioMuse-AI)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49521343) · [2](https://news.ycombinator.com/item?id=47784983)

### Community genre classifiers on the Hub (HuBERT and wav2vec2 GTZAN fine-tunes)

**neural-model** · by community · about 95M (HuBERT base class) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: varies by upload · released 2023 · maintained

- **What it does:** Ten-genre classifiers fine-tuned from speech encoders on GTZAN-style data; some have ONNX builds for in-browser use.
- **Good at:** Quick demos and teaching examples; ONNX packages run in a web page.
- **Weak at:** Trained on a small and well-known dataset with only ten coarse genres, so they generalise poorly to real libraries.
- **Research note (no link, unverified):** Highly downloaded as example models rather than recommended tools.
- **Links:** [Hugging Face](https://huggingface.co/dima806/music_genres_classification)
- **Family** (as declared on Hugging Face): fine-tuned from [wav2vec 2.0 base 960h](../tiny-tinyml-on-device/tiny-speech-recognition-cpu-phone.md#wav2vec-20-base-960h)
- **Popularity:** 41 Hugging Face likes · 1,671 recent downloads · licence on record: apache-2.0

### Essentia TensorFlow models (Discogs-EffNet, MTG-Jamendo, musicnn, TempoCNN)

**neural-model** · by Music Technology Group, UPF · small CNNs; Discogs-EffNet is EfficientNet-scale (size not stated on the page) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: CC-BY-NC-SA-4.0 for the models (proprietary licence on request); Essentia code AGPL-3.0 · released 2020 · active

- **What it does:** A catalogue of pretrained embeddings and classifiers: genre and style (Discogs400/519, MTG-Jamendo), mood and context, instruments, voice or instrumental, danceability, plus audio-event models.
- **Good at:** Broadest open set of ready-made music classifiers with a documented, consistent interface (Python, C++ and JavaScript).
- **Weak at:** Non-commercial weights; labels reflect training datasets; page lists no key model among the neural ones.
- **What people say:** Library-scale apps build on these models and ship them in ONNX form, and Essentia's own issue tracker is dominated by build questions, especially on Windows.
- **Links:** [Repo](https://github.com/MTG/essentia) · [Home](https://essentia.upf.edu/models.html)
- **Discussion:** [1](https://github.com/MTG/essentia/issues/330)
- **Popularity:** 3,827 GitHub stars · licence on record: AGPL-3.0

### Essentia.js

**library** · by Music Technology Group, UPF · needs about 0.1 GB of memory (estimate) · runs on browser · licence: AGPL-3.0 · released 2019 · maintained

- **What it does:** JavaScript and WebAssembly port of Essentia, with TensorFlow.js model support, for in-browser key, tempo and tag extraction.
- **Good at:** No server needed; privacy-friendly analysis in a web page.
- **Weak at:** AGPL; browser memory limits on long tracks.
- **What people say:** Users call it a strong alternative to Meyda for in-browser audio analysis. Some hit problems, such as an uncaught WebAssembly exception when downsampling before NNLS chroma, and others ask how to feed OnsetDetection output into Onsets from JavaScript.
- **Links:** [Repo](https://github.com/MTG/essentia.js)
- **Discussion:** [1](https://github.com/MTG/essentia.js/issues/26) · [2](https://github.com/MTG/essentia.js/issues/36)
- **Popularity:** 876 GitHub stars · licence on record: AGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Essentia.js is a JavaScript (JS) library for music/audio signal analysis and processing developed at the Music Technology Group, UPF, Barcelona.” “The core of library is powered by Essentia C++ library back-end using WebAssembly built via Emscripten along with a high-level JS and TypeScript API and add-on utility modules. ie, You can run an extensive collection of music/audio processing and analysis algorithms/models on your web browser or Node.js runtime applications.” [source](https://github.com/MTG/essentia.js)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It supports both real-time and offline audio analysis use-cases.” [source](https://github.com/MTG/essentia.js)

### LAION CLAP music checkpoints (larger_clap_music)

**neural-model** · by LAION · about 190M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2023 · maintained

- **What it does:** Audio-text embedding model with a music-tuned checkpoint, allowing zero-shot tagging of tracks by comparing audio to text such as 'calm piano'.
- **Good at:** Freely licensed; prompt-based labelling needs no training.
- **Weak at:** Label quality depends on wording; weaker than purpose-built taggers on fine distinctions.
- **Research note (no link, unverified):** Hundreds of thousands of monthly downloads for the music checkpoint. AudioMuse-AI adopted a CLAP-style model (DCLAP) for text search over a library.
- **Links:** [Hugging Face](https://huggingface.co/laion/larger_clap_music)
- **Popularity:** 55 Hugging Face likes · 140,429 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “You can use this model for zero shot audio classification or extracting audio and/or textual features.” [source](https://huggingface.co/laion/larger_clap_music)

### libkeyfinder (KeyFinder)

**library** · by Ibrahim Shaath; maintained by the Mixxx team · needs about 50 MB of memory (estimate) · runs on cpu · licence: GPL-3.0-or-later · released 2011 · maintained

- **What it does:** Small C++ library that estimates the musical key of a recording using signal processing (chromagram and key profiles) rather than a neural network.
- **Good at:** Fast, small, and what Mixxx uses for key detection since 2.3.
- **Weak at:** Key only; assumes a single global key and struggles with modulating music.
- **What people say:** The issue tracker is quiet, mostly integration questions about feeding audio into the library.
- **Links:** [Repo](https://github.com/mixxxdj/libkeyfinder)
- **Discussion:** [1](https://github.com/mixxxdj/libkeyfinder/issues/31)
- **Popularity:** 185 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/mixxxdj/libkeyfinder/issues/25)

### MAEST (Music Audio Efficient Spectrogram Transformer)

**neural-model** · by Music Technology Group, UPF · about 85M (PaSST-style base; size not stated on the card) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-NC-SA-4.0 (proprietary licence on request) · released 2023 · maintained

- **What it does:** Transformer family built on PaSST for music analysis, trained to predict Discogs style tags with several clip lengths; available in Essentia and on the Hub.
- **Good at:** Rich music embeddings and a 400 or 519-class style tagger.
- **Weak at:** Needs trust_remote_code in Transformers; non-commercial licence; AGPL training repo.
- **Research note (no link, unverified):** The model card steers commercial users to a separate licence.
- **Links:** [Hugging Face](https://huggingface.co/mtg-upf/discogs-maest-30s-pw-129e) · [Repo](https://github.com/palonso/MAEST)
- **Popularity:** 75 GitHub stars · 6 Hugging Face likes · 3,659 recent downloads · licence on record: cc-by-nc-sa-4.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “The MAEST models can make predictions for a taxonomy of 400 music styles derived from the public metadata of Discogs.” [source](https://huggingface.co/mtg-upf/discogs-maest-30s-pw-129e)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The model has not been evaluated outside the context of music understanding applications, so we are unaware of its performance outside its intended domain.” [source](https://huggingface.co/mtg-upf/discogs-maest-30s-pw-129e)

### MERT

**neural-model** · by m-a-p · 95M and 330M (v1); v2 variants for full songs params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-NC-4.0 (non-commercial) · released 2023 · maintained

- **What it does:** Acoustic music-understanding encoders used as a backbone for tagging, genre, key and instrument classification by training a small head.
- **Good at:** Strong general music features; both 95M and 330M sizes run on modest GPUs.
- **Weak at:** Non-commercial licence; you must train the task head yourself.
- **Research note (no link, unverified):** Tens of thousands of monthly downloads on the Hub; commonly the feature extractor in music classification fine-tunes.
- **Links:** [Hugging Face](https://huggingface.co/m-a-p/MERT-v1-330M)
- **Popularity:** 101 Hugging Face likes · 81,841 recent downloads · licence on record: cc-by-nc-4.0

### MuQ and MuQ-MuLan

**neural-model** · by OpenMuQ · large (about 300M class; size not stated in the listing) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-NC-4.0 (non-commercial) · released 2025 · active

- **What it does:** Self-supervised music representation model (MuQ) and a music-text joint embedding (MuQ-MuLan) for tagging by text prompt, retrieval and similarity.
- **Good at:** Zero-shot tagging and text-to-music retrieval from embeddings; GGUF conversions exist.
- **Weak at:** Non-commercial; not a ready-made classifier.
- **Research note (no link, unverified):** Downloads in the hundreds of thousands per month for the base models suggest broad use as a feature extractor in music research and downstream tools.
- **Links:** [Hugging Face](https://huggingface.co/OpenMuQ/MuQ-MuLan-large)
- **Popularity:** 31 Hugging Face likes · 113,708 recent downloads · licence on record: cc-by-nc-4.0

### Nextcloud Recognize (music genre recognition)

**tool-app** · by Nextcloud community · 50 MB music model (musicnn-based) params · needs about 1 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 · released 2021 · active

- **What it does:** A Nextcloud app that tags your photos and music locally, using a musicnn network to assign music genres to files.
- **Good at:** Runs inside the Nextcloud box you already have with no cloud service.
- **Weak at:** Genre labels only; the issue list is dominated by image-model problems such as memory exhaustion and CPU architecture crashes.
- **What people say:** Long-running threads cover classifier processes running out of memory and failing on CPUs without the right instructions, so expect to size the host carefully.
- **Links:** [Repo](https://github.com/nextcloud/recognize)
- **Discussion:** [1](https://github.com/nextcloud/recognize/issues/65) · [2](https://github.com/nextcloud/recognize/issues/111)
- **Popularity:** 700 GitHub stars · licence on record: AGPL-3.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Note that end-to-end encrypted files are not possible to be processed by recognize, because the server by design cannot read them.” [source](https://github.com/nextcloud/recognize)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=32541887) · [2](https://news.ycombinator.com/item?id=44427731) · [3](https://github.com/nextcloud/recognize/issues/967)

### key-cnn

**neural-model** · by Hendrik Schreiber · small CNN params · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 · released 2019 · stale

- **What it does:** Convolutional models that estimate the global musical key of a track.
- **Good at:** A neural alternative to profile-matching key estimators.
- **Weak at:** AGPL; little maintenance (last push 2023-03).
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/hendriks73/key-cnn)
- **Popularity:** 32 GitHub stars · licence on record: AGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “First and foremost, Key-CNN is a key estimator.” [source](https://github.com/hendriks73/key-cnn)

### musicnn

**neural-model** · by Jordi Pons, UPF · about 0.2M to 3M (varies by variant) params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia · licence: ISC · released 2019 · stale

- **What it does:** Small pretrained CNNs for music tagging and general-purpose audio embeddings, trained on the Million Song Dataset and MTG-Jamendo.
- **Good at:** Light, fast; the tagger inside Nextcloud Recognize and part of AudioMuse-AI.
- **Weak at:** Dated TensorFlow code; narrow tag vocabulary.
- **Research note (no link, unverified):** Recognize's own documentation rates its music genre recognition feature only a middling ethical score and lists it as 50 MB in size, showing it is used as a modest add-on rather than a precision tool.
- **Links:** [Repo](https://github.com/jordipons/musicnn) · [Paper](https://arxiv.org/abs/1909.06654)
- **Popularity:** 726 GitHub stars · licence on record: ISC
- **How it works, from the project's page** (picked by a model, not rewritten): “Pronounced as "musician", musicnn is a set of pre-trained musically motivated convolutional neural networks for music audio tagging.” [source](https://github.com/jordipons/musicnn)

## Where to watch

- MTG-UPF (essentia.upf.edu)
- NeptuneHub/AudioMuse-AI
- m-a-p and OpenMuQ on Hugging Face
- r/selfhosted and r/navidrome music-library threads
- ISMIR proceedings
