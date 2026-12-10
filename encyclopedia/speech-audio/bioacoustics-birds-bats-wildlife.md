# Bioacoustics (birds, bats, wildlife)

*Family: [Speech & audio](README.md) · 17 entries · maturity: moving-fast · researched 2026-12-02*

Detects and identifies animal sounds (birds, bats, whales, frogs, insects) in field recordings or live microphone streams.

**Uses:** Always-on backyard bird logging on a Raspberry Pi or home server; Biodiversity surveys from passive recorders; Bat activity monitoring with ultrasonic detectors; Marine mammal detection in hydrophone data; Building few-shot classifiers for a new species with embeddings

## State of play

Two model families dominate bird sound identification: BirdNET (Cornell and Chemnitz; v2.4 weights are CC-BY-NC-SA, while the new 3.0 acoustic and geo models are Apache-2.0 with an acceptable-use policy) and Google's Perch 2.0 (EfficientNet-B3 trained on about 14,600 species across taxa, which transfers surprisingly well to whales and other marine tasks). Self-hosted apps wrap them: BirdNET-Go (Go, CC-BY-NC-SA, runs BirdNET, Perch and bat models in parallel) and BirdNET-Pi (Raspberry Pi; original archived, a fork continues). Bat tools are thinner: BatDetect2, BSG-BAT (CC-BY-4.0, 21 European species), and BattyBirdNET. Audio-language models for animals have appeared (NatureLM-audio, built on a Llama-class model and non-commercial), alongside self-supervised encoders (AVES, now AVEX) and toolkits (OpenSoundscape, Perch-Hoplite, bioacoustics-model-zoo). Classical methods (spectral gating, acoustic indices, template matching) remain useful. Open problems: regional species coverage, frogs and insects, commercial licences, and false positives from mimics such as mockingbirds.

## What's still missing

No openly licensed (commercial-friendly) model with broad frog, insect and bat coverage; most bat and regional bird models are non-commercial or cover a single continent; a standard way to compare models on user data does not exist.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ANIMAL-SPOT](#animal-spot) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | GPL-3.0 | maintained |
| [AVES / AVEX (animal vocalization encoders) and BioLingual](#aves--avex-animal-vocalization-encoders-and-biolingual) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | MIT (AVES/AVEX code); BioLingual license not stated on card | maintained |
| [BatDetect2](#batdetect2) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | non-standard licence (see repo; not a standard open SPDX id) | maintained |
| [BattyBirdNET](#battybirdnet) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | CC-BY-NC-SA 4.0 (non-commercial) | maintained |
| [BirdNET (v2.4 and v3.0) with BirdNET-Analyzer](#birdnet-v24-and-v30-with-birdnet-analyzer) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple, phone | Code MIT. v3.0 models Apache-2.0 with an acceptable-use policy; v2.4 and older models CC-BY-NC-SA 4.0 (non-commercial; research and education treated as freely permitted) | active |
| [BirdNET-Go](#birdnet-go) | tool-app | 0.5 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-NC-SA 4.0 (non-commercial) | active |
| [BirdNET-Pi](#birdnet-pi) | tool-app | 0.5 GB | ≤16 GB | cpu | CC-BY-NC-SA 4.0 (non-commercial) | maintained |
| [BirdSet models (ConvNeXT, EfficientNet, AudioProtoPNet)](#birdset-models-convnext-efficientnet-audioprotopnet) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | AudioProtoPNet CC-BY-NC-4.0; other checkpoints see cards; BirdSet code BSD-3-Clause | maintained |
| [BSG-BAT (BSG-BATS)](#bsg-bat-bsg-bats) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | CC-BY-4.0 | active |
| [DeepSqueak](#deepsqueak) | tool-app | 2 GB | ≤16 GB | cpu, nvidia | BSD-3-Clause | maintained |
| [HawkEars](#hawkears) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [NatureLM-audio](#naturelm-audio) | neural-model | 8 GB | ≤16 GB | nvidia, apple | CC-BY-NC-SA 4.0 (non-commercial) | maintained |
| [OpenSoundscape and bioacoustics-model-zoo](#opensoundscape-and-bioacoustics-model-zoo) | library | 1 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [Perch 2.0 (and Perch-Hoplite)](#perch-20-and-perch-hoplite) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, phone | Apache-2.0 code; check the Kaggle model terms | active |
| [scikit-maad (acoustic indices) and spectral template matching](#scikit-maad-acoustic-indices-and-spectral-template-matching) | classical-method | 0.1 GB | ≤16 GB | cpu | BSD-3-Clause | maintained |
| [Whombat](#whombat) | tool-app | 0.5 GB | ≤16 GB | cpu, browser | GPL-3.0 | maintained |
| [BirdVoxDetect and TweetyNet / vak](#birdvoxdetect-and-tweetynet--vak) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | MIT (BirdVoxDetect); BSD-3-Clause (TweetyNet, vak) | stale |

## Entries

### ANIMAL-SPOT

**neural-model** · by Bergler et al. · ~11M (ResNet18) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: GPL-3.0 · released 2022 · maintained

- **What it does:** ResNet18 framework for detecting and classifying animal sounds: target/noise, species, or call type; output opens in Raven.
- **Good at:** Training your own detector for a species with few labels.
- **Weak at:** Small repo; you must train it yourself.
- **What people say:** A user reported a 'cannot pickle weakref.ReferenceType' error on macOS with Python 3.8 and 3.10 after installing the listed packages and editing config.py.
- **Links:** [Repo](https://github.com/ChristianBergler/ANIMAL-SPOT)
- **Discussion:** [1](https://github.com/ChristianBergler/ANIMAL-SPOT/issues/2)
- **Popularity:** 47 GitHub stars · licence on record: GPL-3.0

### AVES / AVEX (animal vocalization encoders) and BioLingual

**neural-model** · by Earth Species Project; Robinson et al. (BioLingual) · ~95M (HuBERT-style) / CLAP-style params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT (AVES/AVEX code); BioLingual license not stated on card · released 2022-10 (AVES); 2023-07 (BioLingual) · maintained

- **What it does:** Self-supervised encoders trained on animal sound (AVES, now the AVEX library) and a CLAP-style contrastive model for zero-shot animal sound queries (BioLingual).
- **Good at:** Reusable embeddings for new species or tasks with few labels.
- **Weak at:** Research-oriented packaging; superseded in coverage by Perch 2.0 for many tasks.
- **What people say:** Recent open pull requests refactor the AVEX library's dataset registry and transform registry so new datasets and transforms can be loaded and validated from config.
- **Links:** [Hugging Face](https://huggingface.co/davidrrobinson/BioLingual) · [Repo](https://github.com/earthspecies/avex)
- **Discussion:** [1](https://github.com/earthspecies/avex/pull/22) · [2](https://github.com/earthspecies/avex/pull/13)
- **Popularity:** 50 GitHub stars · 9 Hugging Face likes · 4,739 recent downloads · licence on record: MIT
- **When to use it, from the project's page** (picked by a model, not rewritten): “You can use this model for bioacoustic zero shot audio classification, or for fine-tuning on bioacoustic tasks.” [source](https://huggingface.co/davidrrobinson/BioLingual)

### BatDetect2

**neural-model** · by Oisin Mac Aodha et al. (University of Edinburgh) · small CNN params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: non-standard licence (see repo; not a standard open SPDX id) · released 2022-12 · maintained

- **What it does:** Deep learning pipeline that detects individual bat echolocation calls and classifies them, outputting bounding boxes per call; trained on UK species with a Python API and CLI.
- **Good at:** Call-level detection with timing and frequency boxes; open and light.
- **Weak at:** Default model covers UK species; authors strongly advise validating on your own data; PyPI releases are still betas.
- **What people say:** Users say the finetuning code is broken, and that background noise extends calls so that wrong or extra species appear at the ends of correct detections. One user hit a no-output error on Ubuntu 22.04, and another wrote a viewer that charts its output in the browser.
- **Links:** [Repo](https://github.com/macaodha/batdetect2) · [Paper](https://www.biorxiv.org/content/10.1101/2022.12.14.520490v1)
- **Discussion:** [1](https://github.com/macaodha/batdetect2/issues/41) · [2](https://github.com/macaodha/batdetect2/issues/50) · [3](https://github.com/macaodha/batdetect2/issues/3) · [4](https://github.com/macaodha/batdetect2/issues/51)
- **Popularity:** 112 GitHub stars
- **Discussions that name it:** [1](https://github.com/macaodha/batdetect2/issues/22)

### BattyBirdNET

**neural-model** · by community (BattyBirdNET-Analyzer) · BirdNET embeddings plus small regional heads params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-NC-SA 4.0 (non-commercial) · released 2023 · maintained

- **What it does:** Two-stage bat classifier: BirdNET v2.4 extracts 1024-d embeddings from ultrasonic recordings (the slow-down trick feeds 256 kHz audio without resampling) and regional heads (UK, EU, USA and others) assign species.
- **Good at:** Piggybacks on BirdNET tooling so existing Pi stations can add bats.
- **Weak at:** Non-commercial; accuracy depends on region and recording quality.
- **What people say:** It is used as the bat-call option inside birdnet-go and is planned for a friendlier BirdNET-Pi variant. One hobbyist runs it over nightly ultrasonic recordings behind a homemade catalog UI.
- **Links:** [Hugging Face](https://huggingface.co/tphakala/BattyBirdNET-onnx)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49719729) · [2](https://news.ycombinator.com/item?id=47703202) · [3](https://news.ycombinator.com/item?id=47693222)
- **Popularity:** licence on record: cc-by-nc-sa-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “They identify bat species from ultrasonic echolocation recordings.” [source](https://huggingface.co/tphakala/BattyBirdNET-onnx)
- **When to use it, from the project's page** (picked by a model, not rewritten): “They identify bat species from ultrasonic echolocation recordings.” [source](https://huggingface.co/tphakala/BattyBirdNET-onnx)

### BirdNET (v2.4 and v3.0) with BirdNET-Analyzer

**neural-model** · by Cornell Lab of Ornithology and Chemnitz University of Technology · n/a (about 50 MB TFLite) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Code MIT. v3.0 models Apache-2.0 with an acceptable-use policy; v2.4 and older models CC-BY-NC-SA 4.0 (non-commercial; research and education treated as freely permitted) · released 2021 (v2.4: 2023; v3.0: 2026) · active

- **What it does:** Identifies thousands of bird species (BirdNET-Analyzer lists over 11,000) from sound, with a GUI, command-line tools, training of custom classifiers, embeddings, and a separate geographic model. Models are hosted on Zenodo and mirrored by the community.
- **Good at:** Widest species coverage of any open bird model; runs on a Raspberry Pi; strong ecosystem (BirdNET-Go, BirdNET-Pi, Android and iOS apps).
- **Weak at:** Older v2.4 weights are non-commercial; mimics and rare species give false positives; accuracy varies by region.
- **What people say:** The 2021 HN thread (700+ points) was full of people using the app to find birds and noting missing species in their region. Users of the Pi variants describe it as fun and effective but note mockingbirds and catbirds confusing it.
- **Links:** [Repo](https://github.com/birdnet-team/BirdNET-Analyzer) · [Home](https://birdnet.cornell.edu)
- **Discussion:** [1](https://news.ycombinator.com/item?id=27929150) · [2](https://news.ycombinator.com/item?id=31072485) · [3](https://github.com/birdnet-team/BirdNET-Analyzer/issues/177)
- **Popularity:** 1,767 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=36851733) · [2](https://github.com/birdnet-team/BirdNET-Analyzer/issues/14)

### BirdNET-Go

**tool-app** · by Tomi Hakala (tphakala) and contributors · runs BirdNET, Perch, bat models params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-NC-SA 4.0 (non-commercial) · released 2023 · active

- **What it does:** Self-hosted 24/7 soundscape monitor written in Go that listens to local mics or RTSP streams and shows detections, spectrograms and recordings in a web dashboard. An in-app gallery installs BirdNET v2.4, BirdNET+ v3.0 (global and 44 regional models), Perch v2, BattyBirdNET and BSG-BAT, with cross-model consensus.
- **Good at:** Turnkey home deployment (Docker, Unraid, Pi), alerts to MQTT, Home Assistant, ntfy and Telegram, BirdWeather upload.
- **Weak at:** Non-commercial licence; relies on third-party model licences; mimic species cause false positives.
- **What people say:** Active repo (2,500 stars, pushed daily) with a growing Discord; HN's 2026 'urban wrens singing at 1 am' post was a BirdNET-Go dataset story.
- **Links:** [Repo](https://github.com/tphakala/birdnet-go)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48503016) · [2](https://news.ycombinator.com/item?id=45450392)
- **Popularity:** 2,498 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “BirdNET-Go listens continuously to local microphones or network audio streams, identifies species locally using BirdNET, Google Perch, and bat AI models, and presents detections, spectrograms, and recordings in a fast web dashboard.” [source](https://github.com/tphakala/birdnet-go)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50254110) · [2](https://news.ycombinator.com/item?id=49719729)

### BirdNET-Pi

**tool-app** · by Patrick McGuire; maintained by the Nachtzuster fork · BirdNET TFLite params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: CC-BY-NC-SA 4.0 (non-commercial) · released 2022 · maintained

- **What it does:** Realtime bird classifier for Raspberry Pi 5, 4B, 3B+ and Zero 2 W that logs, plays back and graphs detections. The original repository is archived; the Nachtzuster fork continues.
- **Good at:** Cheap always-on station with a web UI; huge hobby community.
- **Weak at:** Archived upstream; fork has fewer updates than BirdNET-Go; same BirdNET licence limits.
- **What people say:** The 2022 HN thread (almost 470 points) was full of enthusiasts proposing nationwide listening networks and solar-powered Zero builds.
- **Links:** [Repo](https://github.com/Nachtzuster/BirdNET-Pi)
- **Discussion:** [1](https://news.ycombinator.com/item?id=31072485) · [2](https://hannahilea.com/blog/birdnet-intro/)
- **Popularity:** 1,163 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49513040) · [2](https://news.ycombinator.com/item?id=49074268) · [3](https://github.com/Nachtzuster/BirdNET-Pi/issues/611) · [4](https://github.com/Nachtzuster/BirdNET-Pi/issues/208)

### BirdSet models (ConvNeXT, EfficientNet, AudioProtoPNet)

**neural-model** · by DBD research group (BirdSet) · 5M-90M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: AudioProtoPNet CC-BY-NC-4.0; other checkpoints see cards; BirdSet code BSD-3-Clause · released 2024-06 · maintained

- **What it does:** Benchmark-trained bird classifiers released on the Hub, including interpretable prototype-based AudioProtoPNet.
- **Good at:** Reproducible research baselines; prototype explanations.
- **Weak at:** Not as complete in species coverage as BirdNET or Perch; mixed licences.
- **What people say:** A community tutorial walks through training a ResNet on the BirdSet pipeline end to end, from loading data and checking spectrograms to evaluation and inference.
- **Links:** [Hugging Face](https://huggingface.co/DBD-research-group/ConvNeXT-Base-BirdSet-XCL) · [Repo](https://github.com/DBD-research-group/BirdSet)
- **Discussion:** [1](https://github.com/DBD-research-group/BirdSet/pull/204)
- **Popularity:** 80 GitHub stars · 1 Hugging Face likes · 8,604 recent downloads · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/DBD-research-group/BirdSet/pull/302) · [2](https://github.com/DBD-research-group/BirdSet/issues/266)

### BSG-BAT (BSG-BATS)

**neural-model** · by University of Jyvaskyla (Meramo et al.) · small CNN params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-4.0 · released 2025-06 · active

- **What it does:** CNN classifier for 21 European bat species plus an open annotation portal; ONNX conversion hosted for BirdNET-Go.
- **Good at:** Openly licensed, European coverage, designed to be improved with community annotation.
- **Weak at:** Limited to 21 species in the first release.
- **What people say:** Presented in the Methods in Ecology and Evolution blog and an SLU article as a step toward open bat monitoring; hobbyist uptake comes via BirdNET-Go.
- **Links:** [Hugging Face](https://huggingface.co/tphakala/BSG-BAT) · [Home](https://methodsblog.com/2025/12/11/teaching-models-to-listen-to-bats-the-story-behind-bsg-bats/)
- **Discussion:** [1](https://www.slu.se/en/news/2026/01/researchers-sharpen-bat-monitoring-with-an-open-access-tool/)
- **Popularity:** licence on record: cc-by-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “ONNX conversions of BSG-BAT v0.21, a convolutional neural network that identifies 21 European bat species from ultrasonic audio recordings.” [source](https://huggingface.co/tphakala/BSG-BAT)

### DeepSqueak

**tool-app** · by Coffey lab · n/a (YOLO v2 detector) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-3-Clause · released 2019 · maintained

- **What it does:** MATLAB app that detects and clusters rodent ultrasonic vocalisations with a retrainable detector and VAE clustering.
- **Good at:** Mouse and rat USV analysis.
- **Weak at:** Needs MATLAB; narrow to rodent calls.
- **Research note (no link, unverified):** Widely cited in neuroscience labs.
- **Links:** [Repo](https://github.com/DrCoffey/DeepSqueak)
- **Popularity:** 437 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/DrCoffey/DeepSqueak/issues/77) · [2](https://github.com/DrCoffey/DeepSqueak/issues/7) · [3](https://github.com/DrCoffey/DeepSqueak/issues/12) · [4](https://github.com/DrCoffey/DeepSqueak/issues/82) · [5](https://github.com/DrCoffey/DeepSqueak/issues/100)

### HawkEars

**neural-model** · by Jan Huus · small CNN ensemble params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024 · active

- **What it does:** Scans recordings and identifies Canadian birds, amphibians and other classes, with a focus on accuracy at low false-positive rates.
- **Good at:** Strong regional model for North America; MIT licence permits commercial use.
- **Weak at:** Regional species list; small user base.
- **What people say:** A user asked for the initializer to skip re-downloading checkpoints when they already exist, so the model can be set up offline.
- **Links:** [Repo](https://github.com/jhuus/HawkEars)
- **Discussion:** [1](https://github.com/jhuus/HawkEars/issues/5)
- **Popularity:** 18 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “HawkEars is a desktop application for detecting bird and amphibian sounds in audio recordings and reviewing the results.” “The graphical interface provides a complete, project-based analysis workflow: select recordings and target species, run analysis, explore detections, and review them with spectrograms and audio playback.” [source](https://github.com/jhuus/HawkEars)

### NatureLM-audio

**neural-model** · by Earth Species Project · ~8B (BEATs encoder plus Llama-class LLM) params · needs about 8 GB of memory (estimate) · runs on nvidia, apple · licence: CC-BY-NC-SA 4.0 (non-commercial) · released 2025-03 · maintained

- **What it does:** Audio-language model for bioacoustics that can classify species, detect and caption animal sounds from text prompts.
- **Good at:** Zero-shot style queries on animal audio; benchmark BEANS authored by the same group.
- **Weak at:** Large for a classifier (quantized to fit 16 GB); non-commercial; much more expensive than BirdNET or Perch for plain detection.
- **What people say:** Over 100,000 Hub downloads, though practitioner threads are scarce.
- **Links:** [Hugging Face](https://huggingface.co/EarthSpeciesProject/NatureLM-audio) · [Repo](https://github.com/earthspecies/NatureLM-audio)
- **Family** (as declared on Hugging Face): fine-tuned from [Llama 3.1 8B Instruct](../general-purpose-local-llms/general-purpose-small-chat-and-reasoning-llms-1-14b.md#llama-31-8b-instruct)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42294403)
- **Popularity:** 113 GitHub stars · 40 Hugging Face likes · 116,000 recent downloads · licence on record: cc-by-nc-sa-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “NatureLM-audio is the first audio-language foundation model specifically designed for bioacoustics.” “The model uses a BEATs audio encoder, Q-Former for connecting audio embeddings to the LLM, and Llama-3.1-8B-Instruct as the text generator.” [source](https://huggingface.co/EarthSpeciesProject/NatureLM-audio)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It is trained on a diverse dataset of text-audio pairs spanning bioacoustics, speech, and music, enabling it to perform tasks such as species classification, detection, captioning, and lifestage classification.” “NatureLM-audio can be used directly for bioacoustic tasks such as species classification, detection, and captioning.” [source](https://huggingface.co/EarthSpeciesProject/NatureLM-audio)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The model is not designed for tasks outside of bioacoustics.” “The model does not currently perform fine-grained detection with exact time stamps.” “Bias: The model may exhibit biases towards bird vocalizations due to the overrepresentation of bird datasets in the training data.” [source](https://huggingface.co/EarthSpeciesProject/NatureLM-audio)
- **Discussions that name it:** [1](https://github.com/earthspecies/NatureLM-audio/issues/6)

### OpenSoundscape and bioacoustics-model-zoo

**library** · by Kitzes Lab (University of Pittsburgh) · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2020 · active

- **What it does:** Python toolkit for bioacoustic analysis (spectrograms, annotation, training CNN classifiers, running BirdNET, Perch and others through a unified model zoo).
- **Good at:** Ecologist-friendly API; runs many published models from one interface; training and evaluation helpers.
- **Weak at:** Python research code with frequent API changes; not a production server.
- **Research note (no link, unverified):** Common in ecology notebooks and workshops; the model zoo repo is where new bioacoustic checkpoints get wrapped.
- **Links:** [Repo](https://github.com/kitzeslab/opensoundscape)
- **Popularity:** 225 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “OpenSoundscape (OPSO) is free and open source Python utility library analyzing bioacoustic data.” [source](https://github.com/kitzeslab/opensoundscape)
- **Discussions that name it:** [1](https://github.com/kitzeslab/opensoundscape/issues/210)

### Perch 2.0 (and Perch-Hoplite)

**neural-model** · by Google DeepMind / Google Research · ~12M (EfficientNet-B3) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: Apache-2.0 code; check the Kaggle model terms · released 2025-08 · active

- **What it does:** Multi-taxa bioacoustic classifier and embedding model trained on about 14,600 species of birds, mammals, amphibians and insects. Perch-Hoplite provides tooling for agile modeling: embed audio, search, and train few-shot classifiers. It transfers well to underwater tasks without being trained on marine mammals.
- **Good at:** Excellent embeddings for few-shot detectors of new species; very small; int8 TFLite, ONNX and LiteRT ports available.
- **Weak at:** Original repo warns that pip install is unlikely to work now; model is distributed through Kaggle rather than the Hub; licence of weights needs checking.
- **What people say:** IEEE Spectrum and Google blogs highlight its marine transfer. Bird-feeder tinkerers add it to BirdNET-Go as a second opinion model.
- **Links:** [Hugging Face](https://huggingface.co/justinchuby/Perch-onnx) · [Repo](https://github.com/google-research/perch) · [Paper](https://arxiv.org/abs/2508.04665) · [Home](https://research.google/blog/how-ai-trained-on-birds-is-surfacing-underwater-mysteries/)
- **Family** (as declared on Hugging Face): quantized from [Perch 2.0](../speech-audio/underwater-and-marine-passive-acoustic-monitoring.md#perch-20)
- **Discussion:** [1](https://spectrum.ieee.org/foundation-models-google-birds-whales)
- **Popularity:** 412 GitHub stars · 9 Hugging Face likes · 256 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/google-research/perch/issues/666) · [2](https://github.com/google-research/perch/issues/632) · [3](https://github.com/google-research/perch/pull/679)

### scikit-maad (acoustic indices) and spectral template matching

**classical-method** · by scikit-maad community · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2019 · maintained

- **What it does:** Quantitative soundscape analysis with classical signal processing: acoustic complexity and diversity indices, spectrogram segmentation and spectral template matching, with no neural network.
- **Good at:** Species-agnostic ecosystem health summaries; transparent, runs on any CPU.
- **Weak at:** Indices do not identify species; template matching is brittle across noise and individuals.
- **Research note (no link, unverified):** Standard in ecoacoustics papers as the non-ML baseline.
- **Links:** [Repo](https://github.com/scikit-maad/scikit-maad)
- **Popularity:** 140 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/scikit-maad/scikit-maad/issues/76) · [2](https://github.com/scikit-maad/scikit-maad/issues/107) · [3](https://github.com/scikit-maad/scikit-maad/issues/109)

### Whombat

**tool-app** · by Santiago-Martinez Balvanera · needs about 0.5 GB of memory (estimate) · runs on cpu, browser · licence: GPL-3.0 · released 2023 · maintained

- **What it does:** Web-based audio annotation tool aimed at producing labelled data for bioacoustic model training.
- **Good at:** Labelling spectrograms collaboratively.
- **Weak at:** Annotation only; no model of its own.
- **Research note (no link, unverified):** Installable via pip or bundled executables.
- **Links:** [Repo](https://github.com/mbsantiago/whombat)
- **Popularity:** 96 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Whombat is an open-source, web-based audio annotation tool designed to streamline audio data labeling and annotation, with a particular focus on supporting machine learning model development.” [source](https://github.com/mbsantiago/whombat)
- **Discussions that name it:** [1](https://github.com/mbsantiago/whombat/pull/20) · [2](https://github.com/mbsantiago/whombat/issues/48) · [3](https://github.com/mbsantiago/whombat/issues/53)

### BirdVoxDetect and TweetyNet / vak

**neural-model** · by NYU BirdVox; Yarden Cohen and David Nicholson · small CNN / CNN-RNN params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT (BirdVoxDetect); BSD-3-Clause (TweetyNet, vak) · released 2019 · stale

- **What it does:** BirdVoxDetect finds nocturnal flight calls in continuous recordings; TweetyNet and the vak framework segment and classify song elements for research.
- **Good at:** Niche tasks no general model covers: night migration counting and song element annotation.
- **Weak at:** Little maintenance since 2024; narrow scope.
- **Research note (no link, unverified):** Used mainly in academic studies.
- **Links:** [Repo](https://github.com/BirdVox/birdvoxdetect) · [Home](https://github.com/vocalpy/vak)
- **Popularity:** 105 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “BirdVoxDetect is a pre-trained deep learning system which detects flight calls from songbirds in audio recordings, and retrieves the corresponding species.” [source](https://github.com/BirdVox/birdvoxdetect)

## Where to watch

- birdnet-team repos and Zenodo records
- google-research/perch and perch-hoplite
- tphakala (BirdNET-Go) releases and Discord
- Earth Species Project on the Hub
- r/BirdNET_Analyzer and r/birding
- Methods in Ecology and Evolution
- Cornell K. Lisa Yang Center for Conservation Bioacoustics
