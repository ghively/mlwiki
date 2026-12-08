# Pet breed and animal pose

*Family: [Long-tail domains](README.md) · 17 entries · maturity: mature · researched 2026-12-02*

Identifies a dog or cat breed from a photo, finds animals in camera footage, and tracks animal body keypoints for behaviour and health analysis.

**Uses:** Photo app breed tagging; Pet camera and cat-flap detection; Camera-trap wildlife sorting; Lab behaviour tracking in mice, dogs and horses; Gait and posture analysis of pets

## State of play

Breed identification is a solved-by-fine-tuning problem: ViT, ConvNeXt and SigLIP2 models fine-tuned on Stanford Dogs, Oxford Pets or larger 120 to 130 breed sets are a download away, and most are community uploads with Apache licences but thin documentation. Mixed breeds and kittens remain weak because labels are for pure breeds. Wildlife is better served: Google's SpeciesNet (about 2,000 labels) and MegaDetector are open and run on a CPU, and BioCLIP 2 covers species-level recognition. Animal pose is a research niche: DeepLabCut's SuperAnimal models give pretrained quadruped keypoints, SLEAP and Lightning Pose are the main trainable tools, and RTMPose has an AP-10K animal variant that phones can run. Key trap: SuperAnimal weights are research-only and non-commercial. Open problems: pretrained animal pose that is commercial-friendly, and breed models that handle mixes. Practical home-camera stacks combine a detector (MegaDetector, Frigate) with a classifier and, for individual pets, an embedding model such as MegaDescriptor; the open GUI route is AddaxAI.

## What's still missing

No commercial-friendly pretrained quadruped or pet pose model (SuperAnimal is research-only); no good open model for mixed-breed dogs or individual pet re-identification.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AddaxAI (formerly EcoAssist)](#addaxai-formerly-ecoassist) | tool-app | 2 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [BioCLIP 2](#bioclip-2) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [Cat breed ViT classifiers (dima806)](#cat-breed-vit-classifiers-dima806) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [DeepLabCut](#deeplabcut) | library | 4 GB | ≤16 GB | nvidia, apple, cpu | LGPL-3.0 (code); SuperAnimal weights research-only | active |
| [Dog-Breed-120](#dog-breed-120) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [Frigate](#frigate) | tool-app | 2 GB | ≤16 GB | cpu, nvidia, amd, npu | MIT | active |
| [Lightning Pose](#lightning-pose) | library | 6 GB | ≤16 GB | nvidia | MIT | active |
| [MegaDescriptor (WildlifeDatasets)](#megadescriptor-wildlifedatasets) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | CC-BY-NC-4.0 (weights); the wildlife-datasets toolkit is AGPL-3.0 | maintained |
| [MegaDetector](#megadetector) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [pet-report (Frigate pet diary)](#pet-report-frigate-pet-diary) | tool-app | ? | ? | nvidia, cpu | AGPL-3.0 | active |
| [PyTorch-Wildlife](#pytorch-wildlife) | library | 2 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [RTMPose animal (AP-10K) models](#rtmpose-animal-ap-10k-models) | neural-model | 0.2 GB | ≤16 GB | cpu, phone, nvidia, npu | Apache-2.0 code and ports; training data terms apply to weights | maintained |
| [SigLIP 2 (as a pet-breed backbone or zero-shot classifier)](#siglip-2-as-a-pet-breed-backbone-or-zero-shot-classifier) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | active |
| [SLEAP](#sleap) | library | 4 GB | ≤16 GB | nvidia, cpu, apple | BSD-3-Clause-Clear (sleap-nn backend is GPL-3.0) | active |
| [SpeciesNet](#speciesnet) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [SuperAnimal-Quadruped (DeepLabCut Model Zoo)](#superanimal-quadruped-deeplabcut-model-zoo) | neural-model | 2 GB | ≤16 GB | nvidia, cpu, apple | research use only, non-commercial | maintained |
| [ViT fine-tunes on Oxford-IIIT Pets (37 breeds)](#vit-fine-tunes-on-oxford-iiit-pets-37-breeds) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |

## Entries

### AddaxAI (formerly EcoAssist)

**tool-app** · by Peter van Lunteren · n/a (wraps MegaDetector and classifiers) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2022-01 · active

- **What it does:** Desktop app with a graphical interface that runs MegaDetector and species classifiers (including SpeciesNet) on a folder of camera images with no code and no uploads.
- **Good at:** Offline, no-code camera-trap sorting that also works for a home or yard camera; model downloads are handled for you.
- **Weak at:** Species models are regional and only as good as their training coverage; users still review the output.
- **What people say:** Project documentation says it was renamed from EcoAssist and Google's SpeciesNet README names it as a popular graphical way to run SpeciesNet locally; it is the front end most ecologists mention.
- **Links:** [Repo](https://github.com/PetervanLunteren/AddaxAI)
- **Discussion:** [1](https://github.com/google/cameratrapai) · [2](https://microsoft.github.io/MegaDetector/camera-trap-software/)
- **Popularity:** 211 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “AddaxAI is an application designed to streamline the work of ecologists dealing with camera trap images.” “It’s an AI platform that allows you to analyse images with machine learning models for automatic detection, offering ecologists a way to save time and focus on conservation efforts.” [source](https://github.com/PetervanLunteren/AddaxAI)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It’s an AI platform that allows you to analyse images with machine learning models for automatic detection, offering ecologists a way to save time and focus on conservation efforts.” [source](https://github.com/PetervanLunteren/AddaxAI)
- **Discussions that name it:** [1](https://github.com/PetervanLunteren/AddaxAI/issues/86) · [2](https://github.com/PetervanLunteren/AddaxAI/issues/6) · [3](https://github.com/PetervanLunteren/AddaxAI/issues/74) · [4](https://github.com/PetervanLunteren/AddaxAI/issues/97)

### BioCLIP 2

**neural-model** · by Imageomics Institute · ViT-L class (~0.4B) params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2025-05 · active

- **What it does:** A biology foundation model trained on 200M images of the tree of life that recognises species and taxonomic ranks zero-shot; it identifies species, not dog or cat breeds.
- **Good at:** Wildlife, plant and insect species identification beyond what generic CLIP knows.
- **Weak at:** Not trained for domestic breeds; larger than breed classifiers.
- **What people say:** A wildlife camera-monitoring user says it could automate the monthly sorting of video clips. Another asks how it compares with SpeciesNet, and a pull request refines its evaluation with zero-shot and few-shot classification.
- **Links:** [Hugging Face](https://huggingface.co/imageomics/bioclip-2) · [Repo](https://github.com/Imageomics/bioclip-2)
- **Family** (as declared on Hugging Face): superseded by [BioCLIP 2.5 Huge](../science-bio-medical/species-identification-photos-all-taxa.md#bioclip-25-huge); others here built on it: [BioCLIP 2 ONNX conversion with iNaturalist embeddings](../science-bio-medical/species-identification-photos-all-taxa.md#bioclip-2-onnx-conversion-with-inaturalist-embeddings)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41849942) · [2](https://news.ycombinator.com/item?id=47635829) · [3](https://github.com/Imageomics/bioclip-2/pull/26)
- **Popularity:** 108 GitHub stars · 42 Hugging Face likes · 249,689 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/Imageomics/bioclip-2/issues/22)

### Cat breed ViT classifiers (dima806)

**neural-model** · by community (dima806) · 86M params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2023-09 · maintained

- **What it does:** ViT-base classifiers for cat breed (a general model and a 67-breed model), among the more downloaded cat breed checkpoints on the Hub.
- **Good at:** Quick cat breed labels for tagging apps.
- **Weak at:** Cat breeds overlap visually and many cats are mixed; there is far less open data than for dogs.
- **Research note (no link, unverified):** A small community upload with a few hundred downloads and no discussion; practitioners generally fine-tune their own cat models.
- **Links:** [Hugging Face](https://huggingface.co/dima806/cat_breed_image_detection)
- **Family** (as declared on Hugging Face): fine-tuned from [google/vit-base-patch16-224-in21k](https://huggingface.co/google/vit-base-patch16-224-in21k)
- **Popularity:** 7 Hugging Face likes · 246 recent downloads · licence on record: apache-2.0

### DeepLabCut

**library** · by Mathis Lab · n/a (ResNet, HRNet and others) params · needs about 4 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: LGPL-3.0 (code); SuperAnimal weights research-only · released 2018 · active

- **What it does:** The most widely used toolkit for markerless pose estimation of any animal: label a few frames, train a network, analyse videos; the 3.0 version moved to PyTorch.
- **Good at:** Custom keypoints for any species with a GUI and a large user base.
- **Weak at:** GUI and install problems on Mac and Windows are frequent; mixes research and production in unclear ways.
- **What people say:** Issues are dominated by install and GUI crashes on Apple Silicon and Windows; a Nature news piece called it the motion-tracking tool that went viral.
- **Links:** [Repo](https://github.com/DeepLabCut/DeepLabCut)
- **Discussion:** [1](https://github.com/DeepLabCut/DeepLabCut/issues/2880) · [2](https://news.ycombinator.com/item?id=40428415)
- **Popularity:** 5,855 GitHub stars · licence on record: LGPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=28109760) · [2](https://news.ycombinator.com/item?id=28381819)

### Dog-Breed-120

**neural-model** · by community (prithivMLmods) · 93M params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-03 · maintained

- **What it does:** A SigLIP2-base classifier fine-tuned to tell 120 dog breeds apart from a single photo.
- **Good at:** Ready-to-use dog breed labels with a transformers pipeline; small enough for a laptop CPU.
- **Weak at:** Pure-breed training labels, so mixed breeds and unusual angles are guessed; card gives only a single accuracy number and a short description.
- **Research note (no link, unverified):** A small community upload with a few hundred downloads and no discussion; most breed-model usage is people fine-tuning their own.
- **Links:** [Hugging Face](https://huggingface.co/prithivMLmods/Dog-Breed-120)
- **Family** (as declared on Hugging Face): fine-tuned from [SigLIP 2 (as a pet-breed backbone or zero-shot classifier)](../long-tail-domains/pet-breed-and-animal-pose.md#siglip-2-as-a-pet-breed-backbone-or-zero-shot-classifier)
- **Popularity:** 2 Hugging Face likes · 169 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “It is designed to classify dog images into specific breed categories using the SiglipForImageClassification architecture.” “The Dog-Breed-120 model is designed for dog breed image classification.” [source](https://huggingface.co/prithivMLmods/Dog-Breed-120)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Pet Identification: Assisting pet owners and veterinarians in identifying dog breeds.” [source](https://huggingface.co/prithivMLmods/Dog-Breed-120)

### Frigate

**tool-app** · by community (Blake Blackshear) · uses small detectors (COCO classes include cat and dog) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, npu · licence: MIT · released 2019 · active

- **What it does:** A self-hosted NVR with real-time local object detection for IP cameras; its cat and dog detection is the usual base for pet notifications and dashboards.
- **Good at:** Turns existing cameras into pet and animal alerts on home servers with Coral, GPU or CPU detectors.
- **Weak at:** Detects cat versus dog, not breed or individual pet.
- **What people say:** A 2026 Show HN project layers a pet diary on Frigate clips and a local vision model; the author uses a 35B MoE model on an RTX 5090, larger than the 16 GB budget, so check which smaller models it supports.
- **Links:** [Repo](https://github.com/blakeblackshear/frigate)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49156989)
- **Popularity:** 38,170 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “A complete and local NVR designed for Home Assistant with AI object detection.” [source](https://github.com/blakeblackshear/frigate)
- **Discussions that name it:** [1](https://github.com/blakeblackshear/frigate/issues/8470) · [2](https://github.com/blakeblackshear/frigate/issues/2030) · [3](https://github.com/blakeblackshear/frigate/pull/6458)

### Lightning Pose

**library** · by Paninski Lab (Columbia) · needs about 6 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2023 · active

- **What it does:** A pose package using semi-supervised and multi-view transformer methods to cut labelling effort for animal pose, with a labelling GUI.
- **Good at:** Strong results from little labelled data, especially with multiple cameras.
- **Weak at:** Requires Linux or WSL with an NVIDIA GPU and has no pretrained animal models to start from.
- **What people say:** A maintainer said in a long thread that they do not offer pretrained models yet and the DLC TopViewMouse labelled data was not released, so a user proposed pseudo-labelling videos with the DLC model and converting.
- **Links:** [Repo](https://github.com/paninski-lab/lightning-pose)
- **Discussion:** [1](https://github.com/paninski-lab/lightning-pose/issues/158)
- **Popularity:** 323 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/paninski-lab/lightning-pose/issues/120)

### MegaDescriptor (WildlifeDatasets)

**neural-model** · by BVRA lab (Czech Technical University) · Swin-T to Swin-L (exact counts not on card) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-NC-4.0 (weights); the wildlife-datasets toolkit is AGPL-3.0 · released 2023-09 · maintained

- **What it does:** Foundation embedding model for re-identifying individual animals (which dog, cat, seal or bird this is) from photos, trained across dozens of wildlife re-ID datasets.
- **Good at:** Matching an individual animal across photos without per-animal training, via embedding similarity.
- **Weak at:** Non-commercial weights; individual ID works best on animals with distinctive markings and needs good crops.
- **Research note (no link, unverified):** Very high Hub downloads (hundreds of thousands monthly for the small and large variants), mostly from research pipelines; no forum thread found.
- **Links:** [Hugging Face](https://huggingface.co/BVRA/MegaDescriptor-L-384) · [Repo](https://github.com/WildlifeDatasets/wildlife-datasets)
- **Popularity:** 223 GitHub stars · 19 Hugging Face likes · 706,598 recent downloads · licence on record: cc-by-nc-4.0
- **Discussions that name it:** [1](https://github.com/WildlifeDatasets/wildlife-datasets/pull/26) · [2](https://github.com/WildlifeDatasets/wildlife-datasets/pull/29) · [3](https://github.com/WildlifeDatasets/wildlife-datasets/issues/5) · [4](https://github.com/WildlifeDatasets/wildlife-datasets/pull/56)

### MegaDetector

**neural-model** · by Microsoft AI for Good and community (Dan Morris) · YOLO-class (v5 and v6) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2019 · active

- **What it does:** A detector trained on camera-trap images that finds animals, people and vehicles so empty frames can be discarded before classification.
- **Good at:** Throwing away empty camera-trap frames and cropping animals for a downstream classifier.
- **Weak at:** Does not name species; known Apple M1 and non-maximum-suppression time-limit issues in older versions.
- **What people say:** Issues show a user base of conservation practitioners dealing with Apple Silicon support, NMS time limits and Colab notebook problems.
- **Links:** [Repo](https://github.com/agentmorris/MegaDetector) · [Home](https://github.com/microsoft/Biodiversity)
- **Discussion:** [1](https://github.com/agentmorris/MegaDetector/issues/64) · [2](https://github.com/agentmorris/MegaDetector/issues/74)
- **Popularity:** 354 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “MegaDetector is an AI model that identifies animals, people, and vehicles in camera trap images (which also makes it useful for eliminating blank images).” [source](https://github.com/agentmorris/MegaDetector)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “MegaDetector only finds animals, it doesn't identify them to species level.” [source](https://github.com/agentmorris/MegaDetector)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=33258456) · [2](https://news.ycombinator.com/item?id=29759749) · [3](https://news.ycombinator.com/item?id=28718194)

### pet-report (Frigate pet diary)

**tool-app** · by community (bolt12) · depends on the vision model you point it at params · memory need unknown · runs on nvidia, cpu · licence: AGPL-3.0 · released 2026-08 · active

- **What it does:** Sits on top of Frigate, sends the day's clips twice a day to a local vision model and writes a pet diary (did they eat, drink, use the litter box, sleep more) with links back to the footage.
- **Good at:** Turns pet clips into plain-English daily summaries entirely on your own server.
- **Weak at:** Quality depends on the vision model; very new with few users.
- **What people say:** Show HN post by the author who has a cat and a dog; very little discussion yet.
- **Links:** [Repo](https://github.com/bolt12/pet-report)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49156989)
- **Popularity:** 4 GitHub stars · licence on record: AGPL-3.0

### PyTorch-Wildlife

**library** · by Microsoft AI for Good Lab · n/a (MegaDetector family and classifiers) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2018-10 · active

- **What it does:** Python package that loads MegaDetector and several regional animal classifiers behind one API for detection and classification of camera-trap images.
- **Good at:** Scripting wildlife detection in your own pipeline rather than using a GUI.
- **Weak at:** Bundled classifiers are regional and vary in licence; repo doubles as a documentation hub so code is spread over several packages.
- **What people say:** Users praise the single API over MegaDetector and the regional classifiers, but report installs failing on Apple M1 with an Intel MKL error and pip torch dependency conflicts on Linux. Other reports cover NMS time-limit warnings when the GPU is shared, memory growth during large batch classification, and some question whether the MIT licence holds given the Ultralytics AGPL code it builds on.
- **Links:** [Repo](https://github.com/microsoft/Biodiversity) · [Home](https://microsoft.github.io/MegaDetector/camera-trap-software/)
- **Discussion:** [1](https://github.com/microsoft/Biodiversity/issues/297) · [2](https://github.com/microsoft/Biodiversity/issues/232) · [3](https://github.com/microsoft/Biodiversity/issues/443) · [4](https://github.com/microsoft/Biodiversity/issues/316) · [5](https://github.com/microsoft/Biodiversity/issues/490) · [6](https://news.ycombinator.com/item?id=44462093)
- **Popularity:** 1,094 GitHub stars · licence on record: MIT

### RTMPose animal (AP-10K) models

**neural-model** · by OpenMMLab; LiteRT and ExecuTorch ports by community · small to medium params · needs about 0.2 GB of memory (estimate) · runs on cpu, phone, nvidia, npu · licence: Apache-2.0 code and ports; training data terms apply to weights · released 2023 · maintained

- **What it does:** Real-time keypoint models for many animal species trained on AP-10K, with phone-ready LiteRT and ExecuTorch versions.
- **Good at:** Quick multi-species pose on a phone or small board; permissive code licence.
- **Weak at:** Coarse 17-keypoint skeleton across species; not tuned for any one breed or a dog gait lab.
- **Research note (no link, unverified):** No substantial forum discussion found; the LiteRT animal checkpoint has a few thousand downloads, the most of any RTMPose edge port.
- **Links:** [Hugging Face](https://huggingface.co/litert-community/RTMPose-Animal-AP10K-LiteRT) · [Repo](https://github.com/open-mmlab/mmpose)
- **Popularity:** 8,106 GitHub stars · 1 Hugging Face likes · 1,261 recent downloads · licence on record: apache-2.0

### SigLIP 2 (as a pet-breed backbone or zero-shot classifier)

**neural-model** · by Google · 375M (base) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2025-02 · active

- **What it does:** A multilingual image-text encoder that can label breeds zero-shot from text prompts or serve as a strong frozen backbone for a custom breed classifier; Dog-Breed-120 is built on it.
- **Good at:** No training needed for a first-pass breed or species guess and a good starting point for fine-tuning.
- **Weak at:** Zero-shot breed labels are less accurate than a model fine-tuned on a breed dataset.
- **What people say:** Used as a frozen backbone to train heads on game screenshots and as the coat-naming step in an on-device cat app. One user reports a SigLIP2-based model beating Google's photo search on a personal library, and llama.cpp support needed hand-built code.
- **Links:** [Hugging Face](https://huggingface.co/google/siglip2-base-patch16-224)
- **Family** (as declared on Hugging Face): others here built on it: [CalorieK](../long-tail-domains/meal-photo-calorie-estimation.md#caloriek), [Alphabet-Sign-Language-Detection](../long-tail-domains/sign-language-recognition-and-translation.md#alphabet-sign-language-detection), [Dog-Breed-120](../long-tail-domains/pet-breed-and-animal-pose.md#dog-breed-120), [Fire-Detection-Siglip2 and vit-fire-detection](../vision/fire-and-smoke-detection.md#fire-detection-siglip2-and-vit-fire-detection), [Food-101 classifiers (Swin, SigLIP2, MobileNet)](../long-tail-domains/meal-photo-calorie-estimation.md#food-101-classifiers-swin-siglip2-mobilenet), [Community GeoGuessr classifiers on the Hub](../geospatial-earth-observation/photo-geolocation-geoclip-streetclip.md#community-geoguessr-classifiers-on-the-hub)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49792665) · [2](https://news.ycombinator.com/item?id=49696157) · [3](https://news.ycombinator.com/item?id=45691290) · [4](https://news.ycombinator.com/item?id=43349962)
- **Popularity:** 163 Hugging Face likes · 1,273,962 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47711904)

### SLEAP

**library** · by Talmo Lab (Salk) · needs about 4 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: BSD-3-Clause-Clear (sleap-nn backend is GPL-3.0) · released 2019 · active

- **What it does:** A framework for multi-animal pose tracking with a labelling GUI, flies to mice and beyond.
- **Good at:** Multi-animal identity tracking, a case DeepLabCut handles less directly.
- **Weak at:** Research workflow rather than turnkey pet app.
- **What people say:** Recent pull requests are about multi-video inference and tracking improvements. No substantial forum discussion found beyond that.
- **Links:** [Repo](https://github.com/talmolab/sleap)
- **Discussion:** [1](https://github.com/talmolab/sleap/pull/1894)
- **Popularity:** 626 GitHub stars · licence on record: BSD-3-Clause-Clear
- **How it works, from the project's page** (picked by a model, not rewritten): “SLEAP is an open-source deep-learning based framework for multi-animal pose tracking (Pereira et al., Nature Methods, 2022).” [source](https://github.com/talmolab/sleap)
- **Discussions that name it:** [1](https://github.com/talmolab/sleap/pull/1784)

### SpeciesNet

**neural-model** · by Google · EfficientNetV2-M classifier plus MegaDetector params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2025-03 · active

- **What it does:** A two-stage ensemble for camera-trap images: MegaDetector finds animals, humans and vehicles, then an EfficientNetV2-M classifier labels the crop from more than 2,000 classes with geographic filtering; ONNX conversions exist.
- **Good at:** Wildlife and pet-adjacent animal identification at a global scale on a CPU or small GPU.
- **Weak at:** Default script only classifies the top detection per image so multi-species frames lose animals; a taxonomy error assigned dingo to the wrong group.
- **What people say:** A maintainer says the single-detection tradeoff suits most ecosystems but not savanna photos with many species, and users work around it by cropping detections and running classifier-only mode.
- **Links:** [Hugging Face](https://huggingface.co/Addax-Data-Science/SPECIESNET-v4-0-2-A) · [Repo](https://github.com/google/cameratrapai) · [Paper](https://arxiv.org/abs/2104.00298)
- **Discussion:** [1](https://github.com/google/cameratrapai/issues/8) · [2](https://github.com/google/cameratrapai/issues/37)
- **Popularity:** 595 GitHub stars · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47630392) · [2](https://news.ycombinator.com/item?id=43251218) · [3](https://github.com/google/cameratrapai/issues/46) · [4](https://github.com/google/cameratrapai/issues/17)

### SuperAnimal-Quadruped (DeepLabCut Model Zoo)

**neural-model** · by Mathis Lab (EPFL) · HRNet-w32 plus Faster R-CNN detector params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: research use only, non-commercial · released 2023 · maintained

- **What it does:** Pretrained pose for quadrupeds (dogs, horses, cats, many others) from side views, trained on about 80,000 images across datasets such as AP-10K, AnimalPose and Horse-10.
- **Good at:** A strong starting point for fine-tuning on your own animal with a few labelled frames.
- **Weak at:** Card says it is not suitable as a zero-shot model for high-precision keypoints and is for side-view images; non-commercial licence.
- **What people say:** Users hit model-zoo download problems (empty weights folders on Windows unless run as admin) and index errors; Lightning Pose users ask whether they can reuse the TopViewMouse zoo model.
- **Links:** [Hugging Face](https://huggingface.co/mwmathis/DeepLabCutModelZoo-SuperAnimal-Quadruped) · [Repo](https://github.com/DeepLabCut/DeepLabCut) · [Paper](https://arxiv.org/abs/2203.07436)
- **Discussion:** [1](https://github.com/DeepLabCut/DeepLabCut/issues/2193) · [2](https://github.com/paninski-lab/lightning-pose/issues/158)
- **Popularity:** 5,855 GitHub stars · 29 Hugging Face likes · licence on record: LGPL-3.0

### ViT fine-tunes on Oxford-IIIT Pets (37 breeds)

**neural-model** · by community (many) · 86M (ViT-base) params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025 · maintained

- **What it does:** Cat and dog breed classifiers over the standard 37-breed Oxford-IIIT Pets set, usually produced as course exercises; one checkpoint alone has over 200,000 downloads.
- **Good at:** Smallest, simplest starting point for a pet breed demo or a transfer-learning tutorial.
- **Weak at:** Only 37 breeds and a benchmark-style dataset, so they are not a real breed identifier.
- **Research note (no link, unverified):** The large download counts are mostly from course and CI use, not production use; treat them as teaching checkpoints.
- **Links:** [Hugging Face](https://huggingface.co/ISxOdin/vit-base-oxford-iiit-pets)
- **Family** (as declared on Hugging Face): fine-tuned from [ViT base (google/vit-base-patch16-224) and DeiT](../vision/image-classification.md#vit-base-googlevit-base-patch16-224-and-deit)
- **Popularity:** 2 Hugging Face likes · 211,697 recent downloads · licence on record: apache-2.0

## Where to watch

- huggingface.co/DeepLabCut
- github.com/google/cameratrapai
- github.com/agentmorris/MegaDetector
- huggingface.co/imageomics
- github.com/paninski-lab/lightning-pose
- r/dogs and r/computervision for breed model threads
