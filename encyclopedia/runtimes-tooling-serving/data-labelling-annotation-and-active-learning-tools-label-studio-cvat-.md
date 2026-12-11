# Data labelling, annotation and active-learning tools (Label Studio, CVAT, Whombat, Audino)

*Family: [Runtimes, tooling & serving](README.md) · 16 entries · maturity: mature · researched 2026-12-02*

Web or desktop tools for humans to label images, video, audio, text and time series, often with a model proposing labels first (pre-labelling) and active-learning code picking what to label next.

**Uses:** Bounding boxes and masks for a custom detector; Speech and sound-event labelling for audio models; Text entity labelling and preference data; Finding mislabeled examples; Choosing the next samples to label with an uncertainty model

## State of play

Label Studio (Apache-2.0, all data types, ML backend SDK with SAM, GroundingDINO, YOLO and other examples) and CVAT (MIT core, strong video and image tooling, serverless auto-annotation via Nuclio) are the self-hosted workhorses. Desktop tools such as X-AnyLabeling and labelme bundle SAM-family and YOLO models for point-and-click masks. For audio, Whombat targets bioacoustics and Audino targets speech, but both show thin maintenance. Text work uses doccano and Argilla, though Argilla says no new features are planned. Active learning and label-error finding live in libraries such as modAL, small-text, Baal and cleanlab rather than inside the annotation tools. Paid features matter: newer SAM versions and agents in CVAT are in its paid editions, and Prodigy is paid local software.

## What's still missing

No maintained open audio annotation tool matches Label Studio or CVAT for polish: Whombat and Audino both look thinly maintained. Open active-learning is library-only, with no annotation app that closes the loop out of the box.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Argilla](#argilla) | tool-app | ? | ? | cpu, browser | Apache-2.0 | maintained |
| [Baal (Bayesian active learning)](#baal-bayesian-active-learning) | library | ? | ? | cpu, nvidia | Apache-2.0 | maintained |
| [cleanlab](#cleanlab) | library | ? | ? | cpu | Apache-2.0 | active |
| [CVAT Community](#cvat-community) | tool-app | ? | ? | cpu, nvidia, browser | MIT (some bundled serverless assets carry other licences, including non-commercial) | active |
| [doccano](#doccano) | tool-app | ? | ? | cpu, browser | MIT | maintained |
| [FiftyOne](#fiftyone) | library | ? | ? | cpu, nvidia, apple, browser | Apache-2.0 | active |
| [Label Studio](#label-studio) | tool-app | ? | ? | cpu, browser | Apache-2.0 (paid editions exist) | active |
| [Label Studio ML Backend (examples)](#label-studio-ml-backend-examples) | library | ? | ? | cpu, nvidia | Apache-2.0 | active |
| [labelme](#labelme) | tool-app | ? | ? | cpu, apple | GPL-3.0 | maintained |
| [Lightly (LightlyTrain library)](#lightly-lightlytrain-library) | library | ? | ? | cpu, nvidia | MIT (company platform is freemium) | active |
| [modAL](#modal) | classical-method | ? | ? | cpu | MIT | maintained |
| [Prodigy](#prodigy) | tool-app | ? | ? | cpu, browser | paid commercial licence (free interim licence for academics); runs fully on your own machines | active |
| [small-text](#small-text) | library | ? | ? | cpu, nvidia | MIT | active |
| [Whombat](#whombat) | tool-app | ? | ? | cpu, browser | GPL-3.0 | maintained |
| [X-AnyLabeling](#x-anylabeling) | tool-app | ? | ? | cpu, nvidia, apple | GPL-3.0 | active |
| [Audino](#audino) | tool-app | ? | ? | cpu, browser | CC BY-NC 4.0 per the LICENSE (README badge says MIT; verify) | stale |

## Entries

### Argilla

**tool-app** · by Argilla (Hugging Face Spaces compatible) · memory need unknown · runs on cpu, browser · licence: Apache-2.0 · released 2021 · maintained

- **What it does:** Collaboration tool for building datasets and collecting human feedback for NLP, LLM and multimodal projects, with a Python SDK, filters, AI feedback suggestions and semantic search.
- **Good at:** Preference and feedback data for LLM work.
- **Weak at:** The README says the original authors have moved on, no new features will be added, and the maintainers are looking for contributors.
- **Research note (no link, unverified):** The maintainers' own notice is the main signal: bug fixes and patches only.
- **Links:** [Repo](https://github.com/argilla-io/argilla)
- **Popularity:** 5,220 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Argilla's programmatic approach lets you build workflows for continuous evaluation and model improvement.” [source](https://github.com/argilla-io/argilla)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Argilla can be used for collecting human feedback for a wide variety of AI projects like traditional NLP (text classification, NER, etc.), LLMs (RAG, preference tuning, etc.), or multimodal models (text to image, etc.).” [source](https://github.com/argilla-io/argilla)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40069512) · [2](https://news.ycombinator.com/item?id=40007770) · [3](https://github.com/argilla-io/argilla/pull/3467)

### Baal (Bayesian active learning)

**library** · by community (originated at ElementAI) · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 · released 2019 · maintained

- **What it does:** PyTorch library using Monte-Carlo dropout, DropConnect and deep ensembles to estimate uncertainty and choose which unlabeled items to label.
- **Good at:** Bayesian uncertainty for deep models on image and text.
- **Weak at:** The page shows no release listings or recent commit dates.
- **Links:** [Repo](https://github.com/baal-org/baal)
- **Popularity:** 939 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/baal-org/baal/issues/121) · [2](https://github.com/baal-org/baal/issues/59)

### cleanlab

**library** · by Cleanlab · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2018 · active

- **What it does:** Finds likely label errors in any text, image, tabular or audio dataset using a model's predicted probabilities (confident learning), and trains noise-robust models.
- **Good at:** A one-call label-issue check that works with any classifier, including scikit-learn and XGBoost.
- **Weak at:** Needs out-of-sample predicted probabilities; flags candidates rather than fixing them.
- **What people say:** One thread asks how to use find_label_issues from cleanlab in AWS SageMaker without the Marketplace route. Another asks how to combine cleanlab with sktime for time series classification under noisy labels.
- **Links:** [Repo](https://github.com/cleanlab/cleanlab)
- **Discussion:** [1](https://stackoverflow.com/questions/77744396) · [2](https://stackoverflow.com/questions/66532527)
- **Popularity:** 11,766 GitHub stars · licence on record: Apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Use cleanlab to automatically: detect data issues (outliers, duplicates, label errors, etc), train robust models, infer consensus + annotator-quality for multi-annotator data, suggest data to (re)label next (active learning).” [source](https://github.com/cleanlab/cleanlab)

### CVAT Community

**tool-app** · by CVAT.ai · memory need unknown · runs on cpu, nvidia, browser · licence: MIT (some bundled serverless assets carry other licences, including non-commercial) · released 2018 · active

- **What it does:** Self-hosted annotation for image, video, audio and 3D data with serverless auto-annotation models run through Nuclio (SAM, IOG, RetinaNet R101, YOLO v7, HRNet32).
- **Good at:** Video and image tasks, team workflows, Docker Compose install.
- **Weak at:** SAM 2, SAM 3 and AI agents are in paid plans, not Community; serverless setup needs nuctl; Safari is unsupported.
- **What people say:** Recent tracker items include a blank white canvas on HiDPI displays with large images, memory retained during mask extraction and users reporting no images displayed (titles only).
- **Links:** [Repo](https://github.com/cvat-ai/cvat)
- **Discussion:** [1](https://github.com/cvat-ai/cvat/issues/11508) · [2](https://github.com/cvat-ai/cvat/issues/11485) · [3](https://github.com/cvat-ai/cvat/issues/11110)
- **Popularity:** 17,249 GitHub stars · licence on record: MIT

### doccano

**tool-app** · by community · memory need unknown · runs on cpu, browser · licence: MIT · released 2018 · maintained

- **What it does:** Text annotation for classification, sequence labelling and sequence-to-sequence tasks with collaboration and a REST API.
- **Good at:** Quick NER and text-classification labelling; pip or Docker.
- **Weak at:** Text only; the page shows no recent dated releases.
- **Links:** [Repo](https://github.com/doccano/doccano)
- **Popularity:** 10,822 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “It provides annotation features for text classification, sequence labeling, and sequence to sequence tasks.” [source](https://github.com/doccano/doccano)
- **When to use it, from the project's page** (picked by a model, not rewritten): “You can create labeled data for sentiment analysis, named entity recognition, text summarization, and so on.” [source](https://github.com/doccano/doccano)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=27561684) · [2](https://news.ycombinator.com/item?id=28602337)

### FiftyOne

**library** · by Voxel51 · memory need unknown · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2020 · active

- **What it does:** Open-source dataset curation and model-analysis tool for computer vision, with an app to browse labels and embeddings, find annotation errors and edge cases, create labels natively or integrate external annotators.
- **Good at:** Looking at a dataset and model failures together; pip install.
- **Weak at:** Not primarily an annotation tool; the page did not describe specific active-learning features.
- **What people say:** Users ask how to back up tags and detections in a FiftyOne dataset, and how to keep the FiftyOne app running after logout. One thread reports a 504 gateway timeout when uploading a large dataset to CVAT.
- **Links:** [Repo](https://github.com/voxel51/fiftyone)
- **Discussion:** [1](https://stackoverflow.com/questions/69043904) · [2](https://stackoverflow.com/questions/69020388) · [3](https://stackoverflow.com/questions/69797248)
- **Popularity:** 11,368 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/voxel51/fiftyone/pull/6610) · [2](https://github.com/voxel51/fiftyone/pull/6683) · [3](https://github.com/voxel51/fiftyone/pull/8286) · [4](https://github.com/voxel51/fiftyone/pull/6594)

### Label Studio

**tool-app** · by HumanSignal · memory need unknown · runs on cpu, browser · licence: Apache-2.0 (paid editions exist) · released 2020 · active

- **What it does:** Multi-type labelling tool for audio, text, images, video, time series and HTML with configurable label layouts, a REST API and an ML backend interface for pre-labelling and active learning.
- **Good at:** Flexible config for almost any data type; easy Docker, pip or cloud install; pre-labelling with local models.
- **Weak at:** Performance on large media and exports; many open issues about import and export parsing.
- **What people say:** Open issues describe slow video seeking and out-of-memory on large local videos, exports that load full prediction rows into memory, and URL imports rejecting files with query strings (titles only).
- **Links:** [Repo](https://github.com/HumanSignal/label-studio)
- **Discussion:** [1](https://github.com/HumanSignal/label-studio/issues/10084) · [2](https://github.com/HumanSignal/label-studio/issues/9996) · [3](https://github.com/HumanSignal/label-studio/issues/10052)
- **Popularity:** 28,808 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/HumanSignal/label-studio/pull/6112) · [2](https://github.com/HumanSignal/label-studio/pull/681)

### Label Studio ML Backend (examples)

**library** · by HumanSignal · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 · released 2020 · active

- **What it does:** An SDK that wraps model code in a web server for Label Studio, with examples for SAM, SAM 2, GroundingDINO, GroundingDINO plus SAM, Ultralytics YOLO, Hugging Face, spaCy, PaddleOCR, EasyOCR, Tesseract and NeMo ASR.
- **Good at:** Interactive segmentation and pre-annotation using local models.
- **Weak at:** SAM and GroundingDINO examples are interactive only, not bulk pre-annotation; Whisper is not among the examples.
- **What people say:** Two threads report connection errors between Label Studio and the ML backend when both run in Docker containers.
- **Links:** [Repo](https://github.com/HumanSignal/label-studio-ml-backend)
- **Discussion:** [1](https://stackoverflow.com/questions/75010729) · [2](https://stackoverflow.com/questions/76388620)
- **Popularity:** 1,117 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/HumanSignal/label-studio-ml-backend/pull/253) · [2](https://github.com/HumanSignal/label-studio-ml-backend/pull/350) · [3](https://github.com/HumanSignal/label-studio-ml-backend/issues/117) · [4](https://github.com/HumanSignal/label-studio-ml-backend/issues/8)

### labelme

**tool-app** · by community (wkentaro) · memory need unknown · runs on cpu, apple · licence: GPL-3.0 · released 2016 · maintained

- **What it does:** Qt desktop annotator for polygons, rectangles, circles, lines and points with VOC and COCO export and AI-assisted masks through SAM and EfficientSAM, plus YOLO-World and SAM3 text prompts.
- **Good at:** Simple local polygon labelling.
- **Weak at:** Version 7 moved to PySide6 and dropped Python 3.10 and 3.11 and the public import surface; the v6.3 line gets only critical fixes.
- **What people say:** Users ask for a labelme-compatible tool that writes Pascal VOC XML, reporting that labelme did not support that format for them. Another asks what the imageData field in labelme JSON is for when converting VIA annotations.
- **Links:** [Repo](https://github.com/wkentaro/labelme)
- **Discussion:** [1](https://stackoverflow.com/questions/32217149) · [2](https://stackoverflow.com/questions/57004792)
- **Popularity:** 16,355 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/wkentaro/labelme/issues/398)

### Lightly (LightlyTrain library)

**library** · by Lightly AI · memory need unknown · runs on cpu, nvidia · licence: MIT (company platform is freemium) · released 2020 · active

- **What it does:** PyTorch self-supervised learning library (MoCo, SimCLR, BYOL, DINO, MAE, LeJEPA); the active-learning and curation features live in the separate paid platform.
- **Good at:** Pretraining on unlabeled images to reduce labelling needs.
- **Weak at:** Active learning is not in the open package; Python 3.13 not yet supported.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/lightly-ai/lightly)
- **Popularity:** 3,839 GitHub stars · licence on record: MIT

### modAL

**classical-method** · by community · memory need unknown · runs on cpu · licence: MIT · released 2017 · maintained

- **What it does:** Active-learning framework on scikit-learn (also Keras) with pool-based and stream-based sampling, uncertainty measures, query by committee and active regression.
- **Good at:** Plug in any scikit-learn model and a custom query strategy to pick what to label next.
- **Weak at:** The page shows no recent commit date; many open issues.
- **Links:** [Repo](https://github.com/modAL-python/modAL)
- **Popularity:** 2,375 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/modAL-python/modAL/pull/105) · [2](https://github.com/modAL-python/modAL/pull/81) · [3](https://github.com/modAL-python/modAL/issues/39)

### Prodigy

**tool-app** · by Explosion · memory need unknown · runs on cpu, browser · licence: paid commercial licence (free interim licence for academics); runs fully on your own machines · released 2017 · active

- **What it does:** A downloadable annotation tool and Python library from the makers of spaCy that runs air-gapped and uses models to assist labelling.
- **Good at:** Fast single-annotator, model-in-the-loop labelling that keeps data local.
- **Weak at:** Paid; the page read does not state pricing or active-learning details.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://prodi.gy)

### small-text

**library** · by community (webis-de) · memory need unknown · runs on cpu, nvidia · licence: MIT · released 2021 · active

- **What it does:** Active learning for text classification with 19 query strategies and 5 stopping criteria, mixing scikit-learn, PyTorch and transformers classifiers.
- **Good at:** Text-focused active learning with stopping criteria.
- **Weak at:** Version 2.0.0.dev4 (2026-05-23) is described as alpha.
- **Links:** [Repo](https://github.com/webis-de/small-text)
- **Popularity:** 647 GitHub stars · licence on record: MIT
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The library requires Python 3.10 or newer.” [source](https://github.com/webis-de/small-text)
- **Discussions that name it:** [1](https://github.com/webis-de/small-text/issues/36) · [2](https://github.com/webis-de/small-text/pull/38) · [3](https://github.com/webis-de/small-text/issues/10)

### Whombat

**tool-app** · by community (mbsantiago) · memory need unknown · runs on cpu, browser · licence: GPL-3.0 · released 2023 · maintained

- **What it does:** Web-based audio annotation tool aimed at bioacoustics and machine learning datasets, installable with pip or bundled executables.
- **Good at:** Spectrogram-based sound event annotation with datasets and annotation projects.
- **Weak at:** Bugs from 2024 and 2025 remain open: data-consistency problems, path changes and tag management.
- **What people say:** Issues are still being opened in 2026 (NumPy import error, accounts management), but the page does not show maintainer responses; a data-consistency bug and a long-running dataset-creation bug are open.
- **Links:** [Repo](https://github.com/mbsantiago/whombat)
- **Discussion:** [1](https://github.com/mbsantiago/whombat/issues/100) · [2](https://github.com/mbsantiago/whombat/issues/78) · [3](https://github.com/mbsantiago/whombat/issues/48)
- **Popularity:** 96 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Whombat is an open-source, web-based audio annotation tool designed to streamline audio data labeling and annotation, with a particular focus on supporting machine learning model development.” [source](https://github.com/mbsantiago/whombat)
- **Discussions that name it:** [1](https://github.com/mbsantiago/whombat/issues/53)

### X-AnyLabeling

**tool-app** · by community (CVHub520) · memory need unknown · runs on cpu, nvidia, apple · licence: GPL-3.0 · released 2023 · active

- **What it does:** Desktop labelling app that bundles AI assistance: YOLO and RT-DETR detectors, SAM 1/2/3, MobileSAM and EdgeSAM, Grounding DINO, PP-OCR and VLMs, with COCO, VOC, YOLO and other export formats.
- **Good at:** Offline, cross-platform labelling with many local auto-label models and fresh model additions (SAM 3.1 video added in November 2026).
- **Weak at:** GPL licence; desktop-only, so less suited to large teams.
- **Links:** [Repo](https://github.com/CVHub520/X-AnyLabeling)
- **Popularity:** 11,090 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “X-AnyLabeling is a lightweight, efficient, and unified cross-platform desktop application for AI-assisted annotation of text, image, video, point cloud, and multimodal data.” [source](https://github.com/CVHub520/X-AnyLabeling)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Covers tasks such as 2D image classification, object detection, instance segmentation, pose estimation, oriented object detection, multi-object tracking, optical character recognition, lane annotation, image captioning, visual question answering, document parsing, and 3D point clouds.” [source](https://github.com/CVHub520/X-AnyLabeling)
- **Discussions that name it:** [1](https://github.com/CVHub520/X-AnyLabeling/pull/762) · [2](https://github.com/CVHub520/X-AnyLabeling/issues/988) · [3](https://github.com/CVHub520/X-AnyLabeling/issues/632) · [4](https://github.com/CVHub520/X-AnyLabeling/issues/306) · [5](https://github.com/CVHub520/X-AnyLabeling/issues/933)

### Audino

**tool-app** · by MIDAS, IIIT Delhi · memory need unknown · runs on cpu, browser · licence: CC BY-NC 4.0 per the LICENSE (README badge says MIT; verify) · released 2019 · stale

- **What it does:** Open-source audio annotation and transcription tool for voice activity detection, diarization, speaker identification, speech recognition and emotion labelling, with multi-user projects and export.
- **Good at:** Speech-oriented labelling with user, project and job management.
- **Weak at:** Non-commercial licence conflict; most open issues are older than two years; MySQL and Docker setup problems.
- **What people say:** Open issues are mostly 2023 to 2024 setup and deployment failures (MySQL connection under Docker) with sparse maintainer replies; the newest is a January 2026 deprecation error.
- **Links:** [Repo](https://github.com/midas-research/audino)
- **Discussion:** [1](https://github.com/midas-research/audino/issues/150) · [2](https://github.com/midas-research/audino/issues/113) · [3](https://github.com/midas-research/audino/issues/125)
- **Popularity:** 1,149 GitHub stars
- **Discussions that name it:** [1](https://github.com/midas-research/audino/issues/34) · [2](https://github.com/midas-research/audino/issues/63) · [3](https://github.com/midas-research/audino/issues/55)

## Where to watch

- HumanSignal/label-studio and label-studio-ml-backend
- cvat-ai/cvat releases
- CVHub520/X-AnyLabeling what's new
- r/computervision
- r/MachineLearning
- r/selfhosted
