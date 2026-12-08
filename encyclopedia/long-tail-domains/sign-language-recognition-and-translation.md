# Sign language recognition and translation

*Family: [Long-tail domains](README.md) · 13 entries · maturity: early · researched 2026-12-02*

Recognises signs (letters, isolated words, continuous signing) from video or body-and-hand keypoints, and translates signed language to text, or text to sign.

**Uses:** Fingerspelling input and learning apps; Captioning for signed video; Deaf-hearing communication aids (with caveats); Research on sign language processing

## State of play

Isolated-sign and fingerspelling recognition are practical on small models: MediaPipe landmarks feed a compact network (the Kaggle ASL Signs and Fingerspelling winners are tiny TFLite models), or an image classifier handles static alphabet letters. Continuous sign-to-text translation is research: Uni-Sign (pose plus RGB, language-model based) and Meta's SSVP-SLT release code and weights but under non-commercial licences, and the Google systems in the news (SignGemma, and the 2026 SL2T model behind Pixel dictation) are not available as downloadable weights - the SL2T blog says pose points are sent to a server, and the HF id for SignGemma returned HTTP 401 when probed. Text-to-sign production is handled by community pipelines such as sign.mt. Deaf community members on Hacker News stress that fingerspelling is not sign language, that non-manual markers (face, body) carry grammar, and that tech built without Deaf input tends to miss real needs.

## What's still missing

No downloadable open weights from Google for SignGemma or SL2T (the HF id returned HTTP 401, and the SL2T blog says translation runs on a server). No open, commercially licensed continuous sign-to-text model that fits on a phone; most strong models are non-commercial; almost everything is ASL or CSL.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Alphabet-Sign-Language-Detection](#alphabet-sign-language-detection) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [ASL YOLO detectors](#asl-yolo-detectors) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia | GPL-3.0 | maintained |
| [Community VideoMAE and gloss-to-text fine-tunes](#community-videomae-and-gloss-to-text-fine-tunes) | neural-model | 0.5 GB | ≤16 GB | nvidia, cpu | varies by repo; check each card | active |
| [hand-wave](#hand-wave) | neural-model | 0.2 GB | ≤16 GB | phone, browser, cpu | MIT | active |
| [MediaPipe Hand, Pose and Holistic landmarkers](#mediapipe-hand-pose-and-holistic-landmarkers) | neural-model | 0.1 GB | ≤16 GB | cpu, phone, browser | Apache-2.0 | active |
| [pose-format](#pose-format) | library | 0.1 GB | ≤16 GB | cpu, browser | MIT | active |
| [sign.mt (sign/translate)](#signmt-signtranslate) | tool-app | ? | ? | browser, phone | open source (GitHub shows no SPDX id; check the repo LICENSE) | active |
| [spoken-to-signed-translation](#spoken-to-signed-translation) | library | ? | ? | cpu, browser | MIT | active |
| [SSVP-SLT](#ssvp-slt) | neural-model | ? | ? | nvidia | CC-BY-NC-4.0 (non-commercial) | maintained |
| [Uni-Sign](#uni-sign) | neural-model | ? | ? | nvidia | CC-BY-NC-4.0 (non-commercial) | active |
| [ASL Fingerspelling Recognition 2nd-place solution](#asl-fingerspelling-recognition-2nd-place-solution) | neural-model | 50 MB | ≤16 GB | phone, cpu | no licence stated | stale |
| [Kaggle ASL Signs 1st-place model (TFLite)](#kaggle-asl-signs-1st-place-model-tflite) | neural-model | 50 MB | ≤16 GB | phone, cpu, browser | MIT | stale |
| [sign-language-translator (Python library)](#sign-language-translator-python-library) | library | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | stale |

## Entries

### Alphabet-Sign-Language-Detection

**neural-model** · by community (prithivMLmods) · 93M (SigLIP2 base) params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-03 · maintained

- **What it does:** SigLIP2-based image classifier for static ASL alphabet letters; one of many Hugging Face alphabet classifiers (Hindi, Marathi, Arabic variants also exist).
- **Good at:** Static hand-shape letters on clean images.
- **Weak at:** Motion letters (J, Z), signing in context and real-world backgrounds.
- **Research note (no link, unverified):** The most-liked sign classifier on the Hub, but it is an alphabet demo; no forum threads read.
- **Links:** [Hugging Face](https://huggingface.co/prithivMLmods/Alphabet-Sign-Language-Detection)
- **Family** (as declared on Hugging Face): fine-tuned from [SigLIP 2 (as a pet-breed backbone or zero-shot classifier)](../long-tail-domains/pet-breed-and-animal-pose.md#siglip-2-as-a-pet-breed-backbone-or-zero-shot-classifier)
- **Popularity:** 14 Hugging Face likes · 107 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “It is designed to classify images into sign language alphabet categories using the SiglipForImageClassification architecture.” “The Alphabet-Sign-Language-Detection model is designed for sign language image classification.” [source](https://huggingface.co/prithivMLmods/Alphabet-Sign-Language-Detection)

### ASL YOLO detectors

**neural-model** · by community (atalaydenknalbant) · YOLO v8-v11 nano to extra-large params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia · licence: GPL-3.0 · released 2024-06 · maintained

- **What it does:** Ultralytics YOLO models trained on three datasets to detect ASL letters A to Y (J and Z excluded because they involve motion).
- **Good at:** Real-time letter detection from a webcam.
- **Weak at:** Alphabet only; GPL licence inherited from the toolchain.
- **Research note (no link, unverified):** No forum feedback read.
- **Links:** [Hugging Face](https://huggingface.co/atalaydenknalbant/asl-yolo-models)
- **Popularity:** 5 Hugging Face likes · 335 recent downloads · licence on record: gpl-3.0

### Community VideoMAE and gloss-to-text fine-tunes

**neural-model** · by community · VideoMAE-base (86M) fine-tunes; small T5 and 270M Gemma gloss-to-text models params · needs about 0.5 GB of memory (estimate) · runs on nvidia, cpu · licence: varies by repo; check each card · released 2025 · active

- **What it does:** A long tail of Hugging Face fine-tunes: VideoMAE and X-CLIP classifiers for isolated signs (Vietnamese, Indian, Arabic) and small language models that turn gloss sequences into English, for example a Gemma-3-270M gloss-to-text GGUF.
- **Good at:** Starting points for a specific local sign language and vocabulary.
- **Weak at:** Mostly student projects with small datasets; no reliable evaluation.
- **Research note (no link, unverified):** Download counts are in the tens to hundreds; these are experiments rather than maintained tools.
- **Links:** [Hugging Face](https://huggingface.co/star092304/vi-sign-language-videomae-base)
- **Family** (as declared on Hugging Face): fine-tuned from [VideoMAE / VideoMAE V2](../vision/video-understanding-action-recognition.md#videomae--videomae-v2)
- **Popularity:** 1 Hugging Face likes · 58 recent downloads · licence on record: mit

### hand-wave

**neural-model** · by community (aadisang) · CNN plus GRU temporal encoder with CTC and KenLM params · needs about 0.2 GB of memory (estimate) · runs on phone, browser, cpu · licence: MIT · released 2025-03 · active

- **What it does:** Fingerspelling to speech for web and iOS (including Meta smart glasses), trained on Google's FSboard dataset with a language model to fix spelling.
- **Good at:** A concrete small-model fingerspelling pipeline with decoding.
- **Weak at:** Fingerspelling is only a small part of sign language; inference service setup uses a cloud runner in the repo.
- **What people say:** On Hacker News, signers pointed out that fingerspelling is not sign language, that facial expression and classifiers carry grammar, and that tech for the disability community is often invented without understanding needs; the author replied that full translation lacks resources.
- **Links:** [Repo](https://github.com/aadisang/hand-wave) · [Home](https://handwave.sh)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49175774)
- **Popularity:** 23 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/aadisang/hand-wave/pull/2) · [2](https://github.com/aadisang/hand-wave/pull/35)

### MediaPipe Hand, Pose and Holistic landmarkers

**neural-model** · by Google · small TFLite models params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser · licence: Apache-2.0 · released 2019 · active

- **What it does:** On-device hand, pose and face keypoint extractors that nearly all small sign recognisers use as input. Google's own 2026 SL2T blog says an on-device MediaPipe Holistic stage sends pose points to a server.
- **Good at:** Running live on a phone or browser; privacy-friendly (only landmarks leave the model).
- **Weak at:** Landmarks drop facial and finger detail; fast two-hand interactions can be lost.
- **What people say:** A 2019 Hacker News post on MediaPipe hand tracking drew hundreds of upvotes as the starting point for sign demos.
- **Links:** [Repo](https://github.com/google-ai-edge/mediapipe) · [Home](https://ai.google.dev/edge/mediapipe)
- **Discussion:** [1](https://news.ycombinator.com/item?id=20743575) · [2](https://news.ycombinator.com/item?id=49282676)
- **Popularity:** 37,998 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/google-ai-edge/mediapipe/issues/1325) · [2](https://github.com/google-ai-edge/mediapipe/issues/1162) · [3](https://github.com/google-ai-edge/mediapipe/issues/3130)

### pose-format

**library** · by sign-language-processing (community) · needs about 0.1 GB of memory (estimate) · runs on cpu, browser · licence: MIT · released 2020-02 · active

- **What it does:** Toolkit and file format (.pose) with Python and JavaScript readers and writers for storing, viewing and augmenting body, hand and face keypoints in sign language research.
- **Good at:** Standard glue for pose-based sign pipelines.
- **Weak at:** A format and tools, not a recogniser.
- **What people say:** Contributors extend the pose-format toolkit with converters and batch options, including loading AlphaPose WholeBody JSON, recursive video-to-pose conversion and multiprocessing.
- **Links:** [Repo](https://github.com/sign-language-processing/pose) · [Home](https://pose-format.readthedocs.io/en/latest/)
- **Discussion:** [1](https://github.com/sign-language-processing/pose/pull/191) · [2](https://github.com/sign-language-processing/pose/pull/126) · [3](https://github.com/sign-language-processing/pose/pull/130)
- **Popularity:** 117 GitHub stars · licence on record: MIT

### sign.mt (sign/translate)

**tool-app** · by community (Amit Moryossef) · pipeline of several small models params · memory need unknown · runs on browser, phone · licence: open source (GitHub shows no SPDX id; check the repo LICENSE) · released 2021-02 · active

- **What it does:** Open web app for real-time sign language translation in both directions: spoken text to SignWriting to pose sequence to skeleton, 3D avatar or generated video, and signed video to SignWriting to spoken text.
- **Good at:** The most complete open end-to-end stack for sign translation experiments; a wiki documents the design.
- **Weak at:** Quality varies by language; it is a project in progress and not a finished translator.
- **Research note (no link, unverified):** Referenced by builders and researchers as the main open translation app; several of its component models live on the sign organisation on Hugging Face.
- **Links:** [Repo](https://github.com/sign/translate) · [Home](https://rylo.com/sign/translate)
- **Popularity:** 802 GitHub stars
- **Discussions that name it:** [1](https://github.com/sign/translate/issues/129) · [2](https://github.com/sign/translate/issues/144) · [3](https://github.com/sign/translate/issues/98)

### spoken-to-signed-translation

**library** · by sign-language-processing (community) · pipeline params · memory need unknown · runs on cpu, browser · licence: MIT · released 2023-05 · active

- **What it does:** Text-to-gloss-to-pose-to-video pipeline for spoken to signed language with demos for Swiss German Sign Language, French Sign Language of Switzerland and others, hosted on sign.mt.
- **Good at:** Rule- and lexicon-based sign production for supported languages.
- **Weak at:** Gloss-based output is limited and not natural fluent signing.
- **Research note (no link, unverified):** No forum threads read.
- **Links:** [Repo](https://github.com/sign-language-processing/spoken-to-signed-translation)
- **Popularity:** 105 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/sign-language-processing/spoken-to-signed-translation/issues/12) · [2](https://github.com/sign-language-processing/spoken-to-signed-translation/issues/57) · [3](https://github.com/sign-language-processing/spoken-to-signed-translation/issues/9)

### SSVP-SLT

**neural-model** · by Meta AI (FAIR) · MAE video encoder plus translation head params · memory need unknown · runs on nvidia · licence: CC-BY-NC-4.0 (non-commercial) · released 2024-06 · maintained

- **What it does:** Self-supervised masked-autoencoder video pre-training on anonymised, unannotated signing video, then gloss-free sign-to-text translation. Released with the DailyMoth-70h dataset.
- **Good at:** Privacy-aware pre-training idea and reproducible research code.
- **Weak at:** Research code and non-commercial terms; heavy video training.
- **Research note (no link, unverified):** No forum feedback read.
- **Links:** [Repo](https://github.com/facebookresearch/ssvp_slt) · [Paper](https://arxiv.org/abs/2402.09611)
- **Popularity:** 45 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “SSVP-SLT relies on masked autoencoding (MAE) on anonymized and unannotated videos as a form of self-supervised pretraining to learn continuous sign language representations at scale.” [source](https://github.com/facebookresearch/ssvp_slt)
- **Discussions that name it:** [1](https://github.com/facebookresearch/ssvp_slt/issues/2)

### Uni-Sign

**neural-model** · by USTC (Zecheng Li et al.) · not stated on the card params · memory need unknown · runs on nvidia · licence: CC-BY-NC-4.0 (non-commercial) · released 2025-02 · active

- **What it does:** Unified sign language understanding model (ICLR 2025) pretrained on the large CSL-News corpus; weights on Hugging Face include pose-only checkpoints for How2Sign and OpenASL, and a lighter pose-extraction and online-inference demo was added in 2025.
- **Good at:** Gloss-free sign-to-text translation research for Chinese and American Sign Language; pose-only variants avoid heavy RGB processing.
- **Weak at:** Non-commercial; research code, not a polished app; sign languages beyond CSL and ASL are not covered.
- **Research note (no link, unverified):** No forum threads read; cited as a leading open research baseline in the sign-processing community lists.
- **Links:** [Hugging Face](https://huggingface.co/ZechengLi19/Uni-Sign) · [Repo](https://github.com/ZechengLi19/Uni-Sign) · [Paper](https://arxiv.org/abs/2501.15187)
- **Popularity:** 192 GitHub stars · 11 Hugging Face likes · licence on record: cc-by-nc-4.0
- **Discussions that name it:** [1](https://github.com/ZechengLi19/Uni-Sign/issues/25) · [2](https://github.com/ZechengLi19/Uni-Sign/issues/18) · [3](https://github.com/ZechengLi19/Uni-Sign/issues/22) · [4](https://github.com/ZechengLi19/Uni-Sign/issues/35) · [5](https://github.com/ZechengLi19/Uni-Sign/issues/21)

### ASL Fingerspelling Recognition 2nd-place solution

**neural-model** · by community (hoyso48) · roughly 11-12 MB models per the README table params · needs about 50 MB of memory (estimate) · runs on phone, cpu · licence: no licence stated · released 2023-09 · stale

- **What it does:** Competition solution that reads fingerspelled phrases from landmark sequences with CTC and attention decoding variants; the README lists speed and size tradeoffs between greedy CTC and joint decoding.
- **Good at:** Small, fast phrase-level fingerspelling.
- **Weak at:** Competition code without a licence; fingerspelling only.
- **Research note (no link, unverified):** No forum threads read.
- **Links:** [Repo](https://github.com/hoyso48/Google---American-Sign-Language-Fingerspelling-Recognition-2nd-place-solution)
- **Popularity:** 4 GitHub stars

### Kaggle ASL Signs 1st-place model (TFLite)

**neural-model** · by community (hoyso48, hosted by the sign org) · small landmark transformer-CNN (TFLite) params · needs about 50 MB of memory (estimate) · runs on phone, cpu, browser · licence: MIT · released 2023 · stale

- **What it does:** Winning landmark-based isolated sign recogniser from the Google ASL Signs competition, packaged as a TFLite file with its sign vocabulary map.
- **Good at:** Very small, runs on a phone; good for isolated signs from MediaPipe landmarks.
- **Weak at:** Closed vocabulary from the competition; not continuous signing.
- **Research note (no link, unverified):** No forum threads read; used as a ready-made baseline.
- **Links:** [Hugging Face](https://huggingface.co/sign/kaggle-asl-signs-1st-place)
- **Popularity:** 456 recent downloads · licence on record: mit

### sign-language-translator (Python library)

**library** · by community · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2023-04 · stale

- **What it does:** Python library and framework for building custom text-to-sign and sign-to-text translators, with a focus on Pakistani sign language; on PyPI.
- **Good at:** A framework for languages with little tooling.
- **Weak at:** Last commit in late 2024; small vocabularies.
- **Research note (no link, unverified):** No forum feedback read.
- **Links:** [Repo](https://github.com/sign-language-translator/sign-language-translator) · [Home](https://pypi.org/project/sign-language-translator/)
- **Popularity:** 386 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/sign-language-translator/sign-language-translator/issues/23) · [2](https://github.com/sign-language-translator/sign-language-translator/issues/28) · [3](https://github.com/sign-language-translator/sign-language-translator/issues/29)

## Where to watch

- github.com/sign-language-processing (awesome list and sign.mt)
- github.com/VIPL-SLP/Awesome-Sign-Language-Processing
- Kaggle ASL Signs and ASL Fingerspelling competition pages
- Google DeepMind sign language blog posts
- SLTAT, SLRTP and LREC sign-language workshops
