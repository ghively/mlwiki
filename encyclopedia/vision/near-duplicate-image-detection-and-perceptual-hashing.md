# Near-duplicate image detection and perceptual hashing

*Family: [Vision](README.md) · 10 entries · maturity: mature · researched 2026-12-02*

Finds images that look the same or nearly the same (resized, recompressed, cropped, watermarked) by comparing compact perceptual hashes or learned embeddings instead of exact bytes.

**Uses:** cleaning photo libraries and dataset deduplication; content moderation hash matching (known-bad image lists); copy and leak detection; removing near-duplicates before training; finding duplicate frames and screenshots

## State of play

Classical perceptual hashes (average, difference, wavelet and DCT-based pHash) in the imagehash library are still the first tool people reach for because they are tiny and need no GPU. Meta's PDQ is the production-grade 256-bit DCT hash used in trust-and-safety hash sharing, with C++, Python, Java and WASM implementations. For stronger robustness to crops and edits, learned descriptors (SSCD) or generic CLIP or DINOv2 embeddings searched with FAISS beat hashes but cost a model and an index. Consumer apps wrap this: czkawka and Krokiet (Rust), dupeGuru and AntiDupl find similar images on disk, and Immich uses its CLIP embeddings to surface duplicates in photo libraries. Scaling past a million images and similar-but-different shots (burst photos, product variants) are the practical difficulties.

## What's still missing

No single maintained tool combines robust near-duplicate detection (crop, rotate, edit tolerant) with million-image scale and a friendly UI; users glue embeddings to FAISS themselves. A robust open video-fingerprint library under permissive terms is also thin.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AntiDupl](#antidupl) | tool-app | 0.2 GB | ≤16 GB | cpu | MIT | active |
| [CLIP or DINOv2 embeddings with FAISS](#clip-or-dinov2-embeddings-with-faiss) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | MIT (CLIP, FAISS); Apache-2.0 (DINOv2) | active |
| [czkawka / Krokiet / Cedinia](#czkawka--krokiet--cedinia) | tool-app | 0.1 GB | ≤16 GB | cpu, phone | MIT for core, CLI and Krokiet; icons CC BY 4.0 | active |
| [dupeGuru](#dupeguru) | tool-app | 0.2 GB | ≤16 GB | cpu | GPL-3.0 | maintained |
| [imagehash](#imagehash) | library | 10 MB | ≤16 GB | cpu | BSD-2-Clause | active |
| [Immich duplicate detection](#immich-duplicate-detection) | tool-app | 2 GB | ≤16 GB | cpu, nvidia | AGPL-3.0 | active |
| [OpenCV img_hash module](#opencv-img_hash-module) | classical-method | 10 MB | ≤16 GB | cpu, mcu, phone | Apache-2.0 | maintained |
| [PDQ and TMK+PDQF](#pdq-and-tmkpdqf) | classical-method | 10 MB | ≤16 GB | cpu, browser | BSD (ThreatExchange repository) | active |
| [imagededup](#imagededup) | library | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |
| [SSCD (Self-Supervised Descriptor for Copy Detection)](#sscd-self-supervised-descriptor-for-copy-detection) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | MIT | stale |

## Entries

### AntiDupl

**tool-app** · by Yermalayeu Ihar (ermig1979) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2017 · active

- **What it does:** Windows program that searches for similar and defective pictures on disk using SIMD-optimised comparisons.
- **Good at:** Fast on Windows with large image folders.
- **Weak at:** Windows only.
- **Research note (no link, unverified):** Niche but steady use among Windows photo hoarders.
- **Links:** [Repo](https://github.com/ermig1979/AntiDupl)
- **Popularity:** 1,708 GitHub stars · licence on record: MIT

### CLIP or DINOv2 embeddings with FAISS

**neural-model** · by OpenAI / Meta / community · 86M to 300M (ViT-B to ViT-L) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT (CLIP, FAISS); Apache-2.0 (DINOv2) · released 2021 · active

- **What it does:** Generic image embeddings searched by cosine distance with FAISS to find near-duplicates and semantically similar images at million-image scale.
- **Good at:** Handles crops, colour edits and similar shots; scales with an approximate nearest-neighbour index.
- **Weak at:** Needs a GPU for large collections; the threshold between same and similar is a judgment call; semantic similarity flags different shots of the same scene.
- **Research note (no link, unverified):** The usual scalable suggestion when hash methods hit their limits.
- **Links:** [Repo](https://github.com/facebookresearch/faiss) · [Home](https://github.com/facebookresearch/dinov2)
- **Popularity:** 42,011 GitHub stars · licence on record: MIT

### czkawka / Krokiet / Cedinia

**tool-app** · by Rafal Mikrut (qarmin) · needs about 0.1 GB of memory (estimate) · runs on cpu, phone · licence: MIT for core, CLI and Krokiet; icons CC BY 4.0 · released 2020 · active

- **What it does:** Rust duplicate cleaner with tools for exact duplicates, similar images (perceptual hashes), similar videos, broken files, empty folders and more; has a CLI, the Krokiet GUI and an Android app (Cedinia). The older GTK czkawka reached its last release at 12.0.
- **Good at:** Fast multi-threaded scanning with caching, a free GUI and no telemetry; the most popular open-source duplicate tool (over 35k stars).
- **Weak at:** Similar-videos mode needs clips of at least 30 seconds; the older GTK app is no longer released; hash-based, so not robust to large crops.
- **What people say:** Users hit the 30-second similar-video limit; the author explained it is a limit of the underlying vid_dup_finder library.
- **Links:** [Repo](https://github.com/qarmin/czkawka)
- **Discussion:** [1](https://github.com/qarmin/czkawka/issues/605)
- **Popularity:** 35,744 GitHub stars

### dupeGuru

**tool-app** · by Voltaic Ideas / arsenetar · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2006 · maintained

- **What it does:** Cross-platform Qt GUI duplicate finder with a picture mode that compares images with fuzzy matching.
- **Good at:** Mature, friendly GUI.
- **Weak at:** Maintainers say they still need help with macOS and Linux maintenance; slower than czkawka.
- **Research note (no link, unverified):** Long-time recommendation from forum threads on photo clean-up, now more often replaced by czkawka.
- **Links:** [Repo](https://github.com/arsenetar/dupeguru)
- **Popularity:** 7,994 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42007790) · [2](https://news.ycombinator.com/item?id=43535610) · [3](https://news.ycombinator.com/item?id=41197684)

### imagehash

**library** · by Johannes Buchner (community) · needs about 10 MB of memory (estimate) · runs on cpu · licence: BSD-2-Clause · released 2013 · active

- **What it does:** Python library of perceptual hashes: average, perceptual (pHash), difference (dHash), wavelet, HSV colour hash and crop-resistant hashing, compared by Hamming distance.
- **Good at:** Tiny and instant; a few lines of code; good for resizes, recompression and minor edits.
- **Weak at:** Struggles with crops, rotations, flips and heavy edits (except the crop-resistant variant); comparing every pair is quadratic without an index.
- **What people say:** The default Python answer to find similar images; old issues show packaging confusion around versions on PyPI.
- **Links:** [Repo](https://github.com/JohannesBuchner/imagehash)
- **Discussion:** [1](https://github.com/JohannesBuchner/imagehash/issues/30)
- **Popularity:** 3,890 GitHub stars · licence on record: BSD-2-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9868607)

### Immich duplicate detection

**tool-app** · by Immich · uses Immich CLIP model params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: AGPL-3.0 · released 2022 · active

- **What it does:** Self-hosted photo manager that includes a duplicates utility built on the same machine-learning embeddings it uses for search.
- **Good at:** Finds near-duplicate photos inside a self-hosted library without extra tools.
- **Weak at:** Only inside Immich; details of thresholds and models change between releases (not verified here).
- **Research note (no link, unverified):** Common recommendation in r/selfhosted for people already running Immich.
- **Links:** [Repo](https://github.com/immich-app/immich)
- **Popularity:** 120,746 GitHub stars · licence on record: AGPL-3.0

### OpenCV img_hash module

**classical-method** · by OpenCV contrib · needs about 10 MB of memory (estimate) · runs on cpu, mcu, phone · licence: Apache-2.0 · released 2016 · maintained

- **What it does:** C++ and Python hash algorithms in OpenCV contrib: average, block-mean, colour-moment, Marr-Hildreth, radial-variance and pHash.
- **Good at:** Fast hashes inside an existing OpenCV pipeline.
- **Weak at:** Less documentation and fewer helper tools than imagehash.
- **Research note (no link, unverified):** Used when a C++ or embedded implementation is needed.
- **Links:** [Repo](https://github.com/opencv/opencv_contrib)
- **Popularity:** 10,247 GitHub stars · licence on record: Apache-2.0

### PDQ and TMK+PDQF

**classical-method** · by Meta (ThreatExchange) · n/a (256-bit hash) params · needs about 10 MB of memory (estimate) · runs on cpu, browser · licence: BSD (ThreatExchange repository) · released 2019 · active

- **What it does:** PDQ is a DCT-based perceptual hash for images that outputs a 256-bit hash and a quality score so featureless images can be skipped; TMK+PDQF is its video counterpart. Reference implementations in C++, PHP, Python, Java and WASM; third-party bindings exist in Python, C# and Rust.
- **Good at:** Production-tested at scale for matching known images under resizing and compression; easy to index with Hamming-distance search.
- **Weak at:** Like all hashes, it does not catch heavy crops or semantic similarity; GitHub does not auto-detect the licence.
- **Research note (no link, unverified):** Widely adopted in trust-and-safety tooling; Python users usually install the pdqhash binding.
- **Links:** [Repo](https://github.com/facebook/ThreatExchange) · [Home](https://github.com/faustomorales/pdqhash-python)
- **Popularity:** 1,418 GitHub stars · licence on record: MIT

### imagededup

**library** · by idealo · MobileNetV3 for the CNN method params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2019 · stale

- **What it does:** Finds exact and near duplicates with perceptual hashes (pHash, dHash, wHash, aHash) or CNN encodings, with an evaluation framework and plotting.
- **Good at:** One package that offers both hashes and CNN features plus an evaluator.
- **Weak at:** Keeps all encodings in memory so it struggles beyond roughly a million images; no push since 2025-08.
- **What people say:** A user asked for disk-backed encodings for a million-plus collection; the maintainers said large-scale frameworks were being tested; commenters suggested hardlinking and hash-indexed storage.
- **Links:** [Repo](https://github.com/idealo/imagededup)
- **Discussion:** [1](https://github.com/idealo/imagededup/issues/191)
- **Popularity:** 5,689 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=21178069) · [2](https://news.ycombinator.com/item?id=21460253) · [3](https://news.ycombinator.com/item?id=21179015)

### SSCD (Self-Supervised Descriptor for Copy Detection)

**neural-model** · by Meta (FAIR) · ResNet-50 / ResNeXt-based params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022 · stale

- **What it does:** CVPR 2022 learned image fingerprint trained with contrastive learning and entropy regularisation for image copy detection; pretrained TorchScript models plus training code.
- **Good at:** Robust to crops, overlays, filters and other heavy edits that defeat simple hashes.
- **Weak at:** Needs a model and an embedding index; code unchanged since 2022; released models differ slightly from the reproducible training code.
- **Research note (no link, unverified):** The reference descriptor for copy detection benchmarks; hobbyists more often start with DINOv2 or CLIP embeddings.
- **Links:** [Repo](https://github.com/facebookresearch/sscd-copy-detection) · [Paper](https://arxiv.org/abs/2202.10261)
- **Popularity:** 417 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=34619153)

## Where to watch

- JohannesBuchner/imagehash
- facebook/ThreatExchange (PDQ) and the Hasher-Matcher-Actioner project
- qarmin/czkawka releases
- idealo/imagededup
- r/DataHoarder and r/selfhosted for dedupe threads
- FAISS and DINOv2 releases
