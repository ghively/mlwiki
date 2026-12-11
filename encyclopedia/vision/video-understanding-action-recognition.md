# Video understanding (action recognition)

*Family: [Vision](README.md) · 17 entries · maturity: moving-fast · researched 2026-12-02*

Labels what is happening in a short video clip (a person falling, cooking, a sports move) or turns the clip into an embedding other systems can search and classify.

**Uses:** Fall and accident detection; Sports and fitness analysis; Tagging and searching video libraries; Anomaly detection on camera feeds; Robotics perception

## State of play

Classic supervised action classifiers (TSM, SlowFast, X3D, TimeSformer, VideoMAE) are mature and tiny but trained on fixed label sets such as Kinetics, and many of their public weights are non-commercial. Since 2025 the centre of gravity moved to self-supervised video encoders (Meta's V-JEPA 2, Google's VideoPrism, InternVideo2, NVIDIA's Cosmos-Embed) that you attach a small probe to, and to small video LLMs that answer 'what is happening' in words. For many real deployments the practical answer is still a pipeline: motion/object detection (Frigate, OpenCV) plus pose landmarks (MediaPipe) plus a hand-written rule or small classifier. The open gap is a permissively licensed, small, general model that does open-vocabulary action detection with timing on live streams.

## What's still missing

No small, permissively licensed, open-vocabulary action detector that gives start and end times on a live stream; most classifier weights are non-commercial and tied to Kinetics label sets; small video LLMs are now the stop-gap but are heavier.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Frame differencing and optical flow (OpenCV)](#frame-differencing-and-optical-flow-opencv) | classical-method | 50 MB | ≤16 GB | cpu, phone, mcu, browser | Apache-2.0 | maintained |
| [Frigate NVR](#frigate-nvr) | tool-app | 2 GB | ≤16 GB | cpu, nvidia, amd, npu | MIT | active |
| [InternVideo2 (1B)](#internvideo2-1b) | neural-model | 4 GB | ≤16 GB | nvidia | Apache-2.0 (gated on the Hub) | maintained |
| [MediaPipe pose / holistic + rule or small classifier](#mediapipe-pose--holistic--rule-or-small-classifier) | library | 0.1 GB | ≤16 GB | cpu, phone, browser, nvidia | Apache-2.0 | active |
| [MMAction2](#mmaction2) | library | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [NVIDIA Cosmos-Embed1 (anomaly-detection head)](#nvidia-cosmos-embed1-anomaly-detection-head) | neural-model | 3 GB | ≤16 GB | nvidia | NVIDIA Open Model License | active |
| [PySlowFast / PyTorchVideo](#pyslowfast--pytorchvideo) | library | 0.3 GB | ≤16 GB | cpu, nvidia, phone | Apache-2.0 | maintained |
| [V-JEPA 2 (ViT-L / ViT-g)](#v-jepa-2-vit-l--vit-g) | neural-model | 1.5 GB | ≤16 GB | nvidia, apple, cpu | MIT (ViT-L card); Apache-2.0 (ViT-g card) | active |
| [VideoMAE / VideoMAE V2](#videomae--videomae-v2) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | weights CC-BY-NC-4.0 (non-commercial); V2 code MIT | maintained |
| [VideoMamba](#videomamba) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [VideoPrism](#videoprism) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [X-CLIP](#x-clip) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [Hiera](#hiera) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |
| [OpenPose](#openpose) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | academic / non-commercial (commercial use needs a paid licence) | superseded |
| [TimeSformer](#timesformer) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia | CC-BY-NC-4.0 (non-commercial) | superseded |
| [TSM (Temporal Shift Module)](#tsm-temporal-shift-module) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, phone | MIT | stale |
| [ViViT](#vivit) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | MIT | superseded |

## Entries

### Frame differencing and optical flow (OpenCV)

**classical-method** · by OpenCV · needs about 50 MB of memory (estimate) · runs on cpu, phone, mcu, browser · licence: Apache-2.0 · released unknown · maintained

- **What it does:** Background subtraction (MOG2/KNN), frame differencing, Farneback or Lucas-Kanade optical flow to detect that motion happened, where and how fast; older systems fed dense-trajectory features into an SVM.
- **Good at:** Runs on microcontrollers and old Raspberry Pis; no training needed for 'something moved' triggers.
- **Weak at:** Cannot name an action; shadows, light changes and trees cause false motion.
- **Research note (no link, unverified):** Still the cheap first stage in front of neural detectors, as in Frigate's motion detection.
- **Links:** [Repo](https://github.com/opencv/opencv)
- **Popularity:** 91,819 GitHub stars · licence on record: Apache-2.0

### Frigate NVR

**tool-app** · by Blake Blackshear (community) · n/a (runs YOLO-class detectors on Coral/OpenVINO/TensorRT) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, npu · licence: MIT · released 2019-01 · active

- **What it does:** Self-hosted network video recorder with real-time object detection and motion zones; events such as person, car or package are the practical 'action' layer for many home setups, with optional generative descriptions.
- **Good at:** Turns camera streams into timed events locally, with accelerator support; huge community.
- **Weak at:** Detects objects and motion, not fine-grained actions; you add pose or a VLM for that.
- **What people say:** Commenters use Frigate for home camera object detection on a range of hardware. One says Docker on macOS keeps Frigate from reaching the Apple Neural Engine and GPU, leaving CPU use high. Another uses an older Coral TPU, which they call more efficient but less flexible than a GPU, and a third says Frigate can share an Intel Arc GPU with other workloads.
- **Links:** [Repo](https://github.com/blakeblackshear/frigate)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48357319) · [2](https://news.ycombinator.com/item?id=47621084) · [3](https://news.ycombinator.com/item?id=48587925)
- **Popularity:** 38,170 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “A complete and local NVR designed for Home Assistant with AI object detection.” “Uses OpenCV and Tensorflow to perform realtime object detection locally for IP cameras.” [source](https://github.com/blakeblackshear/frigate)

### InternVideo2 (1B)

**neural-model** · by OpenGVLab (Shanghai AI Lab) · 1B params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 (gated on the Hub) · released 2024-04 · maintained

- **What it does:** Video foundation model family with 1B video-text encoder for recognition, retrieval and as the vision tower of VideoChat-Flash.
- **Good at:** Strong general video representation; Apache-2.0 repo, actively touched in 2026.
- **Weak at:** Gated weights; custom code; bigger than classic classifiers.
- **What people say:** A user found the InternVideo2 Stage 2 1B checkpoint did not work well for zero-shot video-text retrieval out of the box and needed code edits to load. Others ask for guidance on feature extraction from raw video, finetuned 1B retrieval results, and why the CLIP variant was not used for temporal grounding.
- **Links:** [Hugging Face](https://huggingface.co/OpenGVLab/InternVideo2-Stage2_1B-224p-f4) · [Repo](https://github.com/OpenGVLab/InternVideo)
- **Discussion:** [1](https://github.com/OpenGVLab/InternVideo/issues/107) · [2](https://github.com/OpenGVLab/InternVideo/issues/182) · [3](https://github.com/OpenGVLab/InternVideo/issues/136) · [4](https://github.com/OpenGVLab/InternVideo/issues/129)
- **Popularity:** 2,423 GitHub stars · 35 Hugging Face likes · licence on record: apache-2.0

### MediaPipe pose / holistic + rule or small classifier

**library** · by Google · about 3M to 7M (pose landmarker) params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser, nvidia · licence: Apache-2.0 · released 2019-06 · active

- **What it does:** Real-time body, hand and face landmark detection; feeding landmark sequences into a hand-written rule (angle thresholds) or small classifier gives fall, squat, gesture and exercise-rep recognition.
- **Good at:** Runs at full frame rate on phones, browsers and CPUs; privacy-friendly (skeletons, not pixels); Apache-2.0; active (December 2026).
- **Weak at:** Single-person oriented; no object context; rules need tuning per camera angle.
- **Research note (no link, unverified):** 38k GitHub stars; the default route for lightweight fitness and fall-detection projects.
- **Links:** [Repo](https://github.com/google-ai-edge/mediapipe)
- **Popularity:** 37,998 GitHub stars · licence on record: Apache-2.0

### MMAction2

**library** · by OpenMMLab · n/a (model zoo: TSN, TSM, SlowFast, VideoSwin, UniFormer, PoseC3D) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2020-07 · maintained

- **What it does:** Toolbox with training and inference for dozens of action-recognition, temporal-localisation and skeleton-based models.
- **Good at:** One place to train a small classifier on your own actions, including skeleton-based PoseC3D.
- **Weak at:** OpenMMLab dependency stack is fiddly; last push March 2026.
- **Research note (no link, unverified):** 5,000+ GitHub stars; the default research toolbox for non-LLM action recognition.
- **Links:** [Repo](https://github.com/open-mmlab/mmaction2)
- **Popularity:** 5,213 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “MMAction2 is an open-source toolbox for video understanding based on PyTorch.” “Modular design: We decompose a video understanding framework into different components.” [source](https://github.com/open-mmlab/mmaction2)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Support five major video understanding tasks: MMAction2 implements various algorithms for multiple video understanding tasks, including action recognition, action localization, spatio-temporal action detection, skeleton-based action detection and video retrieval.” [source](https://github.com/open-mmlab/mmaction2)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=26232230) · [2](https://news.ycombinator.com/item?id=25903180) · [3](https://news.ycombinator.com/item?id=25901754)

### NVIDIA Cosmos-Embed1 (anomaly-detection head)

**neural-model** · by NVIDIA · 1.2B params · needs about 3 GB of memory (estimate) · runs on nvidia · licence: NVIDIA Open Model License · released 2026-03 · active

- **What it does:** Video-text embedding model (448p) with a variant fine-tuned for video anomaly detection.
- **Good at:** Out-of-the-box anomaly scoring for camera feeds; embeddings for video search.
- **Weak at:** NVIDIA licence rather than OSI; GPU oriented.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/Cosmos-Embed1-448p-anomaly-detection)
- **Popularity:** 17 Hugging Face likes · 1,230 recent downloads · licence on record: other
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The model is not validated as an autonomous safety decision system.” [source](https://huggingface.co/nvidia/Cosmos-Embed1-448p-anomaly-detection)

### PySlowFast / PyTorchVideo

**library** · by Meta FAIR · n/a (SlowFast, X3D, MViT; X3D-XS is about 3M) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: Apache-2.0 · released 2019-08 · maintained

- **What it does:** Reference codebases and Torch Hub model zoos for efficient video classifiers (X3D, SlowFast, MViT) with mobile-friendly variants.
- **Good at:** Tiny efficient classifiers (X3D) that run on CPU and phones; Apache-2.0 code.
- **Weak at:** Pretrained label sets are Kinetics-style; PyTorchVideo has seen sparse updates (last push October 2026).
- **Research note (no link, unverified):** Referenced as the standard efficient baselines in later papers.
- **Links:** [Repo](https://github.com/facebookresearch/pytorchvideo) · [Home](https://github.com/facebookresearch/SlowFast)
- **Popularity:** 3,570 GitHub stars · licence on record: Apache-2.0

### V-JEPA 2 (ViT-L / ViT-g)

**neural-model** · by Meta FAIR · 326M (ViT-L) / 1.0B (ViT-g) params · needs about 1.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT (ViT-L card); Apache-2.0 (ViT-g card) · released 2025-04 · active

- **What it does:** Self-supervised video encoder trained to predict masked video in embedding space; used for classification probes, retrieval, as a video encoder for VLMs and in robot planning. Transformers has a video-classification pipeline; fine-tuned heads exist for SSv2 and Diving48.
- **Good at:** Strong frozen features for motion and physical dynamics; permissive licences; official HF support; 64-frame input.
- **Weak at:** Encoder only: you need to train or pick a classification head; no text interface; needs a recent transformers install.
- **What people say:** The Hacker News launch thread debated the 'world model' framing, with one commenter calling the physical-reasoning claims overstated and another asking how a 65 to 80 percent robot success rate compares with alternatives. Community conversions of V-JEPA 2.1 appeared on the Hub in July 2026.
- **Links:** [Hugging Face](https://huggingface.co/facebook/vjepa2-vitl-fpc64-256) · [Repo](https://github.com/facebookresearch/vjepa2) · [Home](https://ai.meta.com/blog/v-jepa-2-world-model-benchmarks/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44248165)
- **Popularity:** 4,945 GitHub stars · 217 Hugging Face likes · 403,849 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46954162)

### VideoMAE / VideoMAE V2

**neural-model** · by Nanjing University (MCG-NJU) / OpenGVLab · 22M (small) to 86M (base); V2 up to 1B params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: weights CC-BY-NC-4.0 (non-commercial); V2 code MIT · released 2022-07 · maintained

- **What it does:** Masked-autoencoder video transformers pre-trained on video, with Kinetics-400 and Something-Something v2 fine-tuned classifiers in transformers.
- **Good at:** Data-efficient fine-tuning for your own action classes; the default video-classification example on the Hub.
- **Weak at:** Public checkpoints are non-commercial; fixed 16-frame clips.
- **What people say:** Users ask for pretrained AVA-Kinetics weights, batched feature extraction (one notes it uses only about 7 GB of VRAM), and scripts for temporal action detection and finetuning. Others find the pretraining data format confusing.
- **Links:** [Hugging Face](https://huggingface.co/MCG-NJU/videomae-base-finetuned-kinetics) · [Repo](https://github.com/OpenGVLab/VideoMAEv2)
- **Family** (as declared on Hugging Face): others here built on it: [Community VideoMAE and gloss-to-text fine-tunes](../long-tail-domains/sign-language-recognition-and-translation.md#community-videomae-and-gloss-to-text-fine-tunes)
- **Discussion:** [1](https://github.com/OpenGVLab/VideoMAEv2/issues/20) · [2](https://github.com/OpenGVLab/VideoMAEv2/issues/29) · [3](https://github.com/OpenGVLab/VideoMAEv2/issues/51) · [4](https://github.com/OpenGVLab/VideoMAEv2/issues/37)
- **Popularity:** 838 GitHub stars · 52 Hugging Face likes · 87,982 recent downloads · licence on record: cc-by-nc-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The architecture of the model is very similar to that of a standard Vision Transformer (ViT), with a decoder on top for predicting pixel values for masked patches.” [source](https://huggingface.co/MCG-NJU/videomae-base-finetuned-kinetics)
- **When to use it, from the project's page** (picked by a model, not rewritten): “You can use the raw model for video classification into one of the 400 possible Kinetics-400 labels.” [source](https://huggingface.co/MCG-NJU/videomae-base-finetuned-kinetics)

### VideoMamba

**neural-model** · by OpenGVLab · ~74M (tiny/small/middle variants) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-03 · maintained

- **What it does:** State-space-model video backbone for action recognition with linear cost in frame count.
- **Good at:** Longer clips at modest memory; Kinetics and Something-Something style classification.
- **Weak at:** Fewer ready-made fine-tunes and tooling than VideoMAE; research code.
- **Research note (no link, unverified):** It appears mainly as a research baseline.
- **Links:** [Hugging Face](https://huggingface.co/OpenGVLab/VideoMamba) · [Paper](https://arxiv.org/abs/2403.06977)
- **Popularity:** 32 Hugging Face likes · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “VideoMamba is a purely SSM-based model for video understanding.” [source](https://huggingface.co/OpenGVLab/VideoMamba)
- **When to use it, from the project's page** (picked by a model, not rewritten): “The primary use of VideoMamba is research on image and video tasks, e.g., image classification, action recognition, long-term video understanding, and video-text retrieval, with an SSM-based backbone.” [source](https://huggingface.co/OpenGVLab/VideoMamba)

### VideoPrism

**neural-model** · by Google DeepMind · base about 100M-class (ViT-B); large variants exist params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2025-06 · active

- **What it does:** Foundational video encoder (JAX/Flax) with video-text variants for classification, retrieval and captioning probes.
- **Good at:** Apache-2.0 general-purpose encoder with video-text alignment; actively updated (November 2026).
- **Weak at:** JAX-first; fewer ready-made classifiers than the Hugging Face ecosystem.
- **What people say:** A commenter complains that the VideoPrism models are internal to Google, with no weights or API released. A GitHub issue asks the team to publish the models on Hugging Face.
- **Links:** [Hugging Face](https://huggingface.co/google/videoprism-base-f16r288) · [Repo](https://github.com/google-deepmind/videoprism)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40308606) · [2](https://github.com/google-deepmind/videoprism/issues/10)
- **Popularity:** 404 GitHub stars · 111 Hugging Face likes · 2,666 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Video classification: By feeding the video embeddings to a lightweight classifier, we can tackle video action recognition, a fundamental task in video understanding, under various scenarios.” “Video retrieval and open-set classification: By pairing up the video embeddings with a text encoder in the CLIP fashion, we can do text-video retrieval and open-set video classification.” [source](https://huggingface.co/google/videoprism-base-f16r288)

### X-CLIP

**neural-model** · by Microsoft · 197M (base) / 576M (large) params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2022-08 · maintained

- **What it does:** Extends CLIP to video so you can classify a clip against free-text action labels (zero-shot) without training.
- **Good at:** Open-vocabulary action labels from a list of phrases; small; MIT; in transformers.
- **Weak at:** Short clips only; 2022-era accuracy; the VideoX repo it came from is archived.
- **What people say:** A GitHub user asked the authors for simple inference code to run a video demo, to test open-set video recognition. The only mentions are of this request.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/xclip-base-patch32) · [Repo](https://github.com/microsoft/VideoX)
- **Discussion:** [1](https://github.com/microsoft/VideoX/issues/57)
- **Popularity:** 1,072 GitHub stars · 119 Hugging Face likes · 63,882 recent downloads · licence on record: mit
- **When to use it, from the project's page** (picked by a model, not rewritten): “You can use the raw model for determining how well text goes with a given video.” [source](https://huggingface.co/microsoft/xclip-base-patch32)

### Hiera

**neural-model** · by Meta FAIR · 28M (tiny) to 214M (large) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2023-05 · stale

- **What it does:** Simple hierarchical vision transformer with MAE-pretrained image and video (Kinetics) variants.
- **Good at:** Fast and small; good fine-tuning base.
- **Weak at:** Not updated since March 2024.
- **Research note (no link, unverified):** Used as a backbone in other work (for example SAM 2).
- **Links:** [Repo](https://github.com/facebookresearch/hiera)
- **Popularity:** 1,078 GitHub stars · licence on record: Apache-2.0

### OpenPose

**neural-model** · by CMU Perceptual Computing Lab · about 25M-class params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: academic / non-commercial (commercial use needs a paid licence) · released 2017-04 · superseded

- **What it does:** Multi-person 2D pose keypoint detector long used as the first stage of skeleton-based action recognition.
- **Good at:** Multi-person, whole-body keypoints; huge historical footprint.
- **Weak at:** Non-commercial licence; heavier and slower than MediaPipe or RTMPose; repo last pushed August 2024.
- **Research note (no link, unverified):** 34k GitHub stars but largely replaced in new projects by MediaPipe and MMPose.
- **Links:** [Repo](https://github.com/CMU-Perceptual-Computing-Lab/openpose)
- **Popularity:** 34,631 GitHub stars

### TimeSformer

**neural-model** · by Meta FAIR · about 121M (base) params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-NC-4.0 (non-commercial) · released 2022-10 · superseded

- **What it does:** Divided space-time attention video transformer with Kinetics-400/600 classifiers in transformers.
- **Good at:** Early, simple reference model with permissive tooling.
- **Weak at:** Non-commercial weights; older accuracy-per-parameter.
- **Research note (no link, unverified):** Mostly used in tutorials and research baselines.
- **Links:** [Hugging Face](https://huggingface.co/facebook/timesformer-base-finetuned-k400)
- **Popularity:** 44 Hugging Face likes · 10,182 recent downloads · licence on record: cc-by-nc-4.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “You can use the raw model for video classification into one of the 400 possible Kinetics-400 labels.” [source](https://huggingface.co/facebook/timesformer-base-finetuned-k400)

### TSM (Temporal Shift Module)

**neural-model** · by MIT HAN Lab · about 24M (ResNet-50) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: MIT · released 2019-03 · stale

- **What it does:** Shifts part of the channels across time inside a 2D CNN to get video modelling at 2D cost, suited to edge devices.
- **Good at:** Very cheap online action recognition; MIT.
- **Weak at:** 2019 accuracy; repo last updated mid-2024.
- **Research note (no link, unverified):** Classic edge-video baseline.
- **Links:** [Repo](https://github.com/mit-han-lab/temporal-shift-module)
- **Popularity:** 2,228 GitHub stars · licence on record: MIT

### ViViT

**neural-model** · by Google · about 89M (base) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022-11 · superseded

- **What it does:** Video Vision Transformer with Kinetics-400 classifier in transformers.
- **Good at:** Permissive licence; easy to run.
- **Weak at:** Superseded by self-supervised encoders; no recent updates.
- **Research note (no link, unverified):** Tutorial-level model.
- **Links:** [Hugging Face](https://huggingface.co/google/vivit-b-16x2-kinetics400)
- **Popularity:** 41 Hugging Face likes · 22,543 recent downloads · licence on record: mit

## Where to watch

- facebookresearch/vjepa2 and google-deepmind/videoprism releases
- Hugging Face models tagged video-classification (sorted by recent)
- MCG-NJU and OpenGVLab orgs
- open-mmlab/mmaction2 and mmpose
- Frigate and Home Assistant communities for edge action recognition
