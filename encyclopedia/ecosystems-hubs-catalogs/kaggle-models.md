# Kaggle Models

*Family: [Ecosystems, hubs & catalogs](README.md) · 16 entries · maturity: mature · researched 2026-12-02*

Google-run model catalog inside Kaggle that inherited TensorFlow Hub, hosts Google research and Gemma releases, and downloads through the kagglehub Python package.

**Uses:** Bioacoustics (Perch) and camera-trap species classification (SpeciesNet); TF.js and TFLite face, hand, pose and audio models; Gemma and other open LLM weights for offline notebooks; Competition notebooks that need attached weights

## State of play

TensorFlow Hub moved into Kaggle Models on 2023-11-15 and unmigrated assets were deleted on 2024-03-18, so the old tfhub.dev classics (BlazeFace, MediaPipe hand and face, MoveNet, YAMNet, Universal Sentence Encoder, MobileNet, toxicity) sit at the top of the downloads list with last updates in 2023. The live end of the catalog is Google's own work: Perch (Perch v2 listed at 410 MB, Apache-2.0), SpeciesNet (EfficientNet V2 M, 230 MB, updated 2026-06) and the Gemma family (Gemma 4 has 47 variations including QAT q4_0, GGUF, ONNX and 190 MB assistant drafters for multi-token prediction, and EmbeddingGemma 2 is listed). Newest and 'hottest' uploads are mostly user mirrors of Hugging Face weights ('unmodified mirror of ...') put there so competition notebooks can attach them offline, plus tiny XGBoost, LoRA and Titanic-style uploads; the API reports a capped 10,000 results. Decision-model vendors are starting to publish here too (Nace.AI Drex Max). Browsing needs JavaScript, but a public list API works without login and kagglehub needs a token only for gated or private assets.

## What's still missing

The catalog is thin for non-Google small specialist models; discoverability by task is weak and most new uploads are mirrors rather than originals.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Gemma 4 on Kaggle (E2B, E4B, QAT and drafters)](#gemma-4-on-kaggle-e2b-e4b-qat-and-drafters) | neural-model | 6 GB | ≤16 GB | cpu, nvidia, apple, phone, browser | Apache-2.0 | active |
| [Kaggle Models hub (kaggle.com/models)](#kaggle-models-hub-kagglecommodels) | tool-app | ? | ? |  | Hosting service; each variation names its own licence (Apache 2.0, MIT, Gemma terms, 'Other') | active |
| [kagglehub](#kagglehub) | library | ? | ? | cpu | Apache-2.0 | maintained |
| [KerasCV YOLOV8](#kerascv-yolov8) | neural-model | 0.5 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [MediaPipe hand, face and pose landmark models](#mediapipe-hand-face-and-pose-landmark-models) | neural-model | 10 MB | ≤16 GB | browser, phone, cpu | Apache-2.0 | maintained |
| [MobileNet and EfficientNet classifiers (TF Hub legacy)](#mobilenet-and-efficientnet-classifiers-tf-hub-legacy) | neural-model | 10 MB | ≤16 GB | cpu, browser, phone, mcu | Apache-2.0 | maintained |
| [ModernBERT](#modernbert) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [MoveNet](#movenet) | neural-model | 50 MB | ≤16 GB | browser, phone, cpu | Apache-2.0 | maintained |
| [Perch (Bird Vocalization Classifier v1 and v2)](#perch-bird-vocalization-classifier-v1-and-v2) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [SpeciesNet](#speciesnet) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [YAMNet](#yamnet) | neural-model | 20 MB | ≤16 GB | cpu, browser, phone, mcu | Apache-2.0 | maintained |
| [BlazeFace (TF.js)](#blazeface-tfjs) | neural-model | 10 MB | ≤16 GB | browser, phone, cpu | Apache-2.0 | stale |
| [MiDaS depth (TFLite)](#midas-depth-tflite) | neural-model | 0.2 GB | ≤16 GB | cpu, phone | MIT | superseded |
| [Segment Anything (SAM 1)](#segment-anything-sam-1) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | superseded |
| [TF.js Toxicity classifier](#tfjs-toxicity-classifier) | neural-model | 50 MB | ≤16 GB | browser, cpu | Apache-2.0 | stale |
| [Universal Sentence Encoder](#universal-sentence-encoder) | neural-model | 0.1 GB | ≤16 GB | cpu, browser | Apache-2.0 | superseded |

## Entries

### Gemma 4 on Kaggle (E2B, E4B, QAT and drafters)

**neural-model** · by Google · E2B / E4B (about 8B with embeddings) plus 12B, 26B-A4B, 31B params · needs about 6 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, browser · licence: Apache-2.0 · released 2026-03 · active

- **What it does:** The Gemma 4 family with 47 variations on Kaggle across Flax, GGUF, ONNX and Transformers; the E4B QAT q4_0 GGUF is 5.15 GB on the Hub and 190 MB assistant checkpoints support multi-token-prediction speculative decoding.
- **Good at:** Multimodal (text, image, audio) small models that run on one 12-16 GB GPU or a phone; first-party QAT builds.
- **Weak at:** The larger sizes (26B, 31B) do not fit 16 GB comfortably; E4B has a quirky parameter count because of embedding tables.
- **Research note (no link, unverified):** 1,005 Kaggle votes and 30 million Ollama pulls; the Ollama default E4B tag is 9.5 GB while the QAT GGUF is 5.15 GB, so pick the build deliberately.
- **Links:** [Hugging Face](https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-gguf) · [Home](https://www.kaggle.com/models/google/gemma-4)
- **Family** (as declared on Hugging Face): quantized from [google/gemma-4-E4B-it-qat-q4_0-unquantized](https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized)
- **Popularity:** 203 Hugging Face likes · 944,251 recent downloads · licence on record: apache-2.0

### Kaggle Models hub (kaggle.com/models)

**tool-app** · by Google (Kaggle) · memory need unknown · licence: Hosting service; each variation names its own licence (Apache 2.0, MIT, Gemma terms, 'Other') · released 2023-11 · active

- **What it does:** Catalog of models grouped as owner/model/framework/variation, with frameworks such as TensorFlow 2, TFLite, TF.js, Keras, PyTorch, JAX, GGUF, ONNX and Transformers.
- **Good at:** Canonical home for Google research models and for TF Hub's legacy assets; easy attachment to Kaggle notebooks.
- **Weak at:** Search is JavaScript-only in the browser; most new uploads are mirrors; framework and variation naming is awkward compared with the Hub.
- **Research note (no link, unverified):** The practical complaint is the inherited tfhub.dev break: unmigrated assets (including NVIDIA industrial U-Nets and Silero STT models) were deleted after 2024-03-18.
- **Links:** [Repo](https://github.com/tensorflow/tfhub.dev) · [Home](https://www.kaggle.com/models)
- **Popularity:** 84 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/tensorflow/tfhub.dev/pull/58) · [2](https://github.com/tensorflow/tfhub.dev/pull/67) · [3](https://github.com/tensorflow/tfhub.dev/pull/66) · [4](https://github.com/tensorflow/tfhub.dev/pull/61) · [5](https://github.com/tensorflow/tfhub.dev/pull/115)

### kagglehub

**library** · by Kaggle · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2023 · maintained

- **What it does:** Python library with model_download() and model_upload() using owner/model/framework/variation handles and a local cache in ~/.cache/kagglehub.
- **Good at:** Scripted downloads of Kaggle models; authentication only needed for private or consent-gated assets.
- **Weak at:** Small project (about 560 stars); open issues include improving resumable downloads and Windows install steps.
- **What people say:** The most active open issue asks for HTTP range validation and safer recovery on resumable downloads, which suggests large downloads are still brittle.
- **Links:** [Repo](https://github.com/Kaggle/kagglehub)
- **Discussion:** [1](https://github.com/Kaggle/kagglehub/issues/322)
- **Popularity:** 562 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The kagglehub library provides a simple way to interact with Kaggle resources such as datasets, models, notebook outputs in Python.” [source](https://github.com/Kaggle/kagglehub)
- **Discussions that name it:** [1](https://github.com/Kaggle/kagglehub/pull/43)

### KerasCV YOLOV8

**neural-model** · by Keras team · backbones up to xl (124 MB) params · needs about 0.5 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2023 · maintained

- **What it does:** Keras implementation of the YOLOv8 detector with COCO and Pascal VOC checkpoints.
- **Good at:** Object detection in the Keras ecosystem under Apache-2.0 instead of the Ultralytics AGPL licence.
- **Weak at:** Not the same code as Ultralytics; fewer features around export and tracking.
- **What people say:** The only relevant mention is a Hacker News comment pointing people to KerasCV for pretrained models, listing YOLOv8 among the classics available there and noting that new models are added regularly. The other comments are repeated job ads or about different YOLO versions, so there is no hands-on feedback on this model.
- **Links:** [Home](https://www.kaggle.com/models/keras/yolov8)
- **Discussion:** [1](https://news.ycombinator.com/item?id=36682997)

### MediaPipe hand, face and pose landmark models

**neural-model** · by Google (MediaPipe) · 2-6 MB each params · needs about 10 MB of memory (estimate) · runs on browser, phone, cpu · licence: Apache-2.0 · released 2021 · maintained

- **What it does:** Kaggle-hosted TF.js models for face detection, face mesh, iris tracking, hand pose, BlazePose 3D and selfie segmentation, all built for real-time use on phones and in browsers.
- **Good at:** Webcam gesture and pose features with a few MB of weights; the MediaPipe repo has about 38 thousand stars.
- **Weak at:** Landmarks and segmentation only; the Kaggle copies were last updated in January 2023.
- **What people say:** The comments are mostly setup and integration problems rather than verdicts on the models. People report trouble installing the Python package, including on a Raspberry Pi 3 where a missing framework bindings module errors out. Others struggle to embed hand tracking in an existing Visual Studio C++ project, to add custom face effects with little documentation, and to run Holistic in a web worker.
- **Links:** [Repo](https://github.com/google-ai-edge/mediapipe) · [Home](https://www.kaggle.com/models/mediapipe/handpose-3d)
- **Discussion:** [1](https://github.com/google-ai-edge/mediapipe/issues/1325) · [2](https://github.com/google-ai-edge/mediapipe/issues/1162) · [3](https://github.com/google-ai-edge/mediapipe/issues/3130) · [4](https://github.com/google-ai-edge/mediapipe/issues/1155) · [5](https://github.com/google-ai-edge/mediapipe/issues/2506)
- **Popularity:** 37,998 GitHub stars · licence on record: Apache-2.0

### MobileNet and EfficientNet classifiers (TF Hub legacy)

**neural-model** · by Google · 0.3M-20M params · needs about 10 MB of memory (estimate) · runs on cpu, browser, phone, mcu · licence: Apache-2.0 · released 2020-10 · maintained

- **What it does:** ImageNet classification and feature-vector models (MobileNet v1-v3, EfficientNet, EfficientNet V2) in TF2, TFLite and TF.js, from 2 MB to a few tens of MB; MobileNet v2 alone has 135 variations.
- **Good at:** Transfer-learning backbones that run on microcontrollers and phones.
- **Weak at:** Old ImageNet-1k features; modern backbones (DINO, SigLIP) transfer better.
- **Research note (no link, unverified):** MobileNet v2 has 559 votes, second only to LLM families.
- **Links:** [Home](https://www.kaggle.com/models/google/mobilenet-v3)

### ModernBERT

**neural-model** · by Answer.AI · base about 150M, large about 395M params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-12 · active

- **What it does:** A modern encoder-only (BERT-style) model trained on 2 trillion tokens of English and code with 8,192-token context, offered as ONNX, PyTorch and Transformers variations.
- **Good at:** Fast backbone for classifiers and rerankers; Convai's 421M Laya decision model is built on ModernBERT-large.
- **Weak at:** English and code only; needs fine-tuning for most tasks.
- **What people say:** Practitioners use ModernBERT as a compact base for fine-tuned task models, such as classifiers, judges, NLI and zero-shot models, and an on-device Android action picker that hands uncertain steps to a larger LLM. Commenters note the large zeroshot variant runs on modest hardware without a GPU and that it works well as an embedder in a simple classic pipeline. One person found it beat a T5 encoder for NLI, though Ettin did better still, and parameter for parameter encoders did well up to about 1B before a LoRA-tuned larger Qwen overtook them.
- **Links:** [Home](https://www.kaggle.com/models/answer-ai/modernbert)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50552564) · [2](https://news.ycombinator.com/item?id=50438297) · [3](https://news.ycombinator.com/item?id=50355300) · [4](https://news.ycombinator.com/item?id=50102792) · [5](https://news.ycombinator.com/item?id=50093240) · [6](https://news.ycombinator.com/item?id=50047102)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50355108)

### MoveNet

**neural-model** · by Google · 3-36 MB variants params · needs about 50 MB of memory (estimate) · runs on browser, phone, cpu · licence: Apache-2.0 · released 2021-04 · maintained

- **What it does:** A fast human-pose model (Lightning and Thunder, single and multi-pose) in TF.js, TFLite and TF2 builds, including int8 versions of 3-7 MB.
- **Good at:** Fitness and movement apps in the browser or on a phone CPU.
- **Weak at:** 2D keypoints only; the Kaggle copy is from 2023.
- **What people say:** The few mentions are brief: one hobbyist built a posture-checking app on MoveNet in the browser and notes the model could support richer posture detection than the simple eye-height check they currently use. Another commenter points to MoveNet from TensorFlow.js paired with three.js as the tech behind a pose-tracking project.
- **Links:** [Home](https://www.kaggle.com/models/google/movenet)
- **Discussion:** [1](https://news.ycombinator.com/item?id=33773435) · [2](https://news.ycombinator.com/item?id=43826611)

### Perch (Bird Vocalization Classifier v1 and v2)

**neural-model** · by Google Research · about 100 MB (v1) / 410 MB (v2) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2023-02 · active

- **What it does:** A bioacoustics model that classifies nearly 15,000 species and produces audio embeddings for downstream tasks such as individual identification or coral-reef health; v2 is the current variation.
- **Good at:** 5-second window bird and wildlife audio embeddings on a laptop.
- **Weak at:** The card says v1 logits are uncalibrated and the embedding is the real goal; TensorFlow packaging.
- **Research note (no link, unverified):** About 440 votes on Kaggle, which is the highest of any non-LLM research model there.
- **Links:** [Home](https://www.kaggle.com/models/google/bird-vocalization-classifier)

### SpeciesNet

**neural-model** · by Google · EfficientNet V2 M (about 230 MB) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2025-03 · active

- **What it does:** A species classifier for motion-triggered wildlife camera-trap images, with Keras and PyTorch variations (v4.0.0 to v4.0.2).
- **Good at:** Triage of camera-trap photos by species on a modest machine.
- **Weak at:** Aimed at wildlife stills; not a general animal recogniser.
- **What people say:** The few relevant comments are brief: one commenter calls another model best-in-class and names Google's SpeciesNet as the next best option, and another asks how SpeciesNet compares with BioCLIP 2 and iNaturalist's model. Another notes that the name echoes ImageNet. There are no detailed reports of hands-on use.
- **Links:** [Home](https://www.kaggle.com/models/google/speciesnet)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47630392) · [2](https://news.ycombinator.com/item?id=47635829) · [3](https://news.ycombinator.com/item?id=43251218)

### YAMNet

**neural-model** · by Google · about 3.7M (MobileNet v1) params · needs about 20 MB of memory (estimate) · runs on cpu, browser, phone, mcu · licence: Apache-2.0 · released 2020-10 · maintained

- **What it does:** An audio event classifier that predicts 521 AudioSet classes from raw waveform, with TF2, TFLite, Coral and TF.js builds (4-18 MB).
- **Good at:** Generic sound tagging and embeddings on very small hardware.
- **Weak at:** 521 fixed classes; trained in 2020.
- **What people say:** Practitioners mention YAMNet as an easy off-the-shelf choice for tagging audio, such as finding music sections in podcasts, feeding file-search pipelines, or serving as a pretrained embedding extractor with simple models like KNN or clustering on top. One commenter says that, being trained on YouTube data, it isn't very good for specific use cases and you'd need a custom model, and another team fine-tuned it for mobile classification but said Apple's newer built-in classifier was outstanding.
- **Links:** [Home](https://www.kaggle.com/models/google/yamnet)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49940790) · [2](https://news.ycombinator.com/item?id=48354633) · [3](https://news.ycombinator.com/item?id=47764705) · [4](https://news.ycombinator.com/item?id=37123082) · [5](https://news.ycombinator.com/item?id=28669678)

### BlazeFace (TF.js)

**neural-model** · by Google (TensorFlow) · about 0.1M params · needs about 10 MB of memory (estimate) · runs on browser, phone, cpu · licence: Apache-2.0 · released 2020-10 · stale

- **What it does:** A lightweight single-shot face detector made for mobile GPUs and the browser.
- **Good at:** Real-time face boxes with almost no cost; it is the single most downloaded model in the Kaggle list.
- **Weak at:** Face detection only; not updated since 2023.
- **Research note (no link, unverified):** Top of the downloads list by a long way, yet the model has barely changed since 2020.
- **Links:** [Paper](https://arxiv.org/abs/1907.05047) · [Home](https://www.kaggle.com/models/tensorflow/blazeface)

### MiDaS depth (TFLite)

**neural-model** · by Intel ISL · small-lite 66 MB params · needs about 0.2 GB of memory (estimate) · runs on cpu, phone · licence: MIT · released 2020-10 · superseded

- **What it does:** Monocular depth estimation from one RGB image in TFLite form (v2.1 small and small-lite).
- **Good at:** Cheap relative depth on a phone.
- **Weak at:** Newer depth models are sharper and metric.
- **Research note (no link, unverified):** 33 votes.
- **Links:** [Home](https://www.kaggle.com/models/intel/midas)

### Segment Anything (SAM 1)

**neural-model** · by Meta FAIR · ViT-B 375 MB, ViT-L 1.25 GB, ViT-H 2.6 GB params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2023-04 · superseded

- **What it does:** The original promptable segmentation model; checkpoints are attached on Kaggle for notebooks.
- **Good at:** Point or box prompted masks; widespread tooling.
- **Weak at:** Superseded by SAM 2 and SAM 3 (SAM 3 on the Hub is manual-gated); no text prompts.
- **Research note (no link, unverified):** 484 Kaggle votes.
- **Links:** [Hugging Face](https://huggingface.co/facebook/sam3) · [Home](https://www.kaggle.com/models/metaresearch/segment-anything)
- **Family** (as declared on Hugging Face): others here built on it: [SAM3-CPU and ONNX/MLX/GGUF ports of SAM 3](../vision/promptable-segmentation-cut-out-by-click-or-text.md#sam3-cpu-and-onnxmlxgguf-ports-of-sam-3)
- **Popularity:** 7,706 Hugging Face likes · 1,595,408 recent downloads · licence on record: other

### TF.js Toxicity classifier

**neural-model** · by Google (TensorFlow) · 29 MB params · needs about 50 MB of memory (estimate) · runs on browser, cpu · licence: Apache-2.0 · released 2020-10 · stale

- **What it does:** A browser-side classifier for threatening, insulting, obscene and identity-hate text, trained on the Civil Comments dataset.
- **Good at:** Zero-server toxicity flagging in a web page.
- **Weak at:** Old model with known bias toward identity terms; not updated since 2023.
- **Research note (no link, unverified):** 298 votes, which is high for a 2020 model.
- **Links:** [Home](https://www.kaggle.com/models/tensorflow/toxicity)

### Universal Sentence Encoder

**neural-model** · by Google · lite about 30 MB; multilingual 280 MB params · needs about 0.1 GB of memory (estimate) · runs on cpu, browser · licence: Apache-2.0 · released 2020-12 · superseded

- **What it does:** Sentence encoders (English, lite, multilingual, CMLM) for similarity and classification.
- **Good at:** Still easy to load in TF.js and TF2.
- **Weak at:** Superseded by transformer embedders such as MiniLM, BGE and EmbeddingGemma.
- **Research note (no link, unverified):** Kept alive by TF.js demos.
- **Links:** [Home](https://www.kaggle.com/models/google/universal-sentence-encoder)

## Where to watch

- kaggle.com/models?sortBy=updateTime
- google, keras, mediapipe and qwen-lm owners on Kaggle
- tensorflow/tfhub.dev migration notes
- github.com/Kaggle/kagglehub issues
- Kaggle competition Discussions for model-in-notebook tricks
