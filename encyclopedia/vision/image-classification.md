# Image classification

*Family: [Vision](README.md) · 23 entries · maturity: mature · researched 2026-12-02*

Assign one or more fixed labels (ImageNet classes or your own) to a whole image.

**Uses:** Sort or filter photos into your own classes; Camera-trap or factory-line pass/fail checks; Food, plant or product recognition after fine-tuning; Frozen-feature linear classifiers on small datasets; Phone and microcontroller image sensors

## State of play

Closed-set classification is a solved commodity: everyone fine-tunes a pretrained timm backbone (MobileNetV4, EfficientNet/EfficientNetV2, ConvNeXt, EfficientViT, RepViT, ResNet 'strikes back', ViT) or trains a linear/logistic head on frozen DINOv2, DINOv3, SigLIP or CLIP features. A 2024 study found ImageNet rank is a weak guide to the best backbone on a particular fine-tuning dataset, so practitioners try two or three. For new categories with no training data people increasingly use zero-shot CLIP/SigLIP (see that category) or a small VLM. Classical methods (HOG plus SVM, bag of visual words, colour histograms with k-NN) remain useful baselines and for microcontrollers. Licences to watch: ConvNeXt V2 and MegaDescriptor weights are non-commercial, FastViT/MobileOne use Apple's research licence, DINOv3 is a gated custom licence while DINOv2 is Apache-2.0. Second-pass additions: MobileNetV3 is still the most downloaded edge classifier by a wide margin, and Apple's AIMv2 and NVIDIA's C-RADIO are research-licensed frozen-feature encoders.

## What's still missing

Little independent comparison of 2024-2026 efficient backbones on small custom datasets; many best checkpoints carry non-commercial or research-only licences.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AIMv2 (large, 0.3B)](#aimv2-large-03b) | neural-model | 0.8 GB | ≤16 GB | nvidia, apple, cpu | Apple AMLR (research and evaluation only) | maintained |
| [C-RADIOv3 (B, L, H)](#c-radiov3-b-l-h) | neural-model | 0.4 GB | ≤16 GB | nvidia, apple, cpu | NVIDIA open model licence (HF tag: other) | maintained |
| [ConvNeXt (V1 and V2)](#convnext-v1-and-v2) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 (timm V1 checkpoints); CC-BY-NC-4.0 for V2 checkpoints | maintained |
| [DINOv2 (small, base) frozen features](#dinov2-small-base-frozen-features) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | maintained |
| [DINOv3 (ViT-S/B/L distilled)](#dinov3-vit-sbl-distilled) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple | DINOv3 licence (custom, gated, access request on Hugging Face) | active |
| [EfficientNet and EfficientNetV2 (and EfficientNet-Lite)](#efficientnet-and-efficientnetv2-and-efficientnet-lite) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, phone, npu | Apache-2.0 | maintained |
| [EfficientViT, RepViT, TinyViT, EdgeNeXt](#efficientvit-repvit-tinyvit-edgenext) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, phone, npu | Apache-2.0 (EfficientViT, RepViT, TinyViT); MIT (EdgeNeXt) | maintained |
| [fastai](#fastai) | library | 1 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | maintained |
| [Linear or logistic head on frozen embeddings (scikit-learn)](#linear-or-logistic-head-on-frozen-embeddings-scikit-learn) | classical-method | 0.1 GB | ≤16 GB | cpu, nvidia, apple, browser | BSD-3-Clause (scikit-learn) | active |
| [Local Binary Patterns and texture features + SVM or random forest](#local-binary-patterns-and-texture-features--svm-or-random-forest) | classical-method | 10 MB | ≤16 GB | cpu, mcu | BSD-3-Clause (scikit-image and scikit-learn) | mature |
| [MediaPipe Image Classifier (EfficientNet-Lite, MobileNet)](#mediapipe-image-classifier-efficientnet-lite-mobilenet) | library | 50 MB | ≤16 GB | cpu, phone, browser, npu | Apache-2.0 | active |
| [MobileNetV3 (timm)](#mobilenetv3-timm) | neural-model | 50 MB | ≤16 GB | cpu, phone, mcu, browser, nvidia, npu | Apache-2.0 | maintained |
| [MobileNetV4 (conv small/medium/large)](#mobilenetv4-conv-smallmediumlarge) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, apple, phone, npu | Apache-2.0 | active |
| [RegNet and RepVGG (timm)](#regnet-and-repvgg-timm) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | Apache-2.0 (RegNetY); MIT (RepVGG) | maintained |
| [ResNet-50 / ResNet-18 (timm a1 recipe)](#resnet-50--resnet-18-timm-a1-recipe) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | Apache-2.0 | maintained |
| [Swin Transformer V2 (tiny to base)](#swin-transformer-v2-tiny-to-base) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | maintained |
| [timm (PyTorch Image Models)](#timm-pytorch-image-models) | library | 0.1 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 (code); each checkpoint has its own licence | active |
| [Bag of visual words (SIFT/ORB + k-means + SVM)](#bag-of-visual-words-siftorb--k-means--svm) | classical-method | 0.1 GB | ≤16 GB | cpu, phone, browser | Apache-2.0 (OpenCV; SIFT patent expired in 2020) | stale |
| [FastViT / MobileOne](#fastvit--mobileone) | neural-model | 0.1 GB | ≤16 GB | apple, phone, cpu | Apple research licence (checkpoint licence listed as other) | stale |
| [GhostNet](#ghostnet) | neural-model | 50 MB | ≤16 GB | cpu, phone, mcu | Apache-2.0 | stale |
| [HOG features + SVM](#hog-features--svm) | classical-method | 50 MB | ≤16 GB | cpu, mcu, phone, browser | BSD-3-Clause (scikit-image) / Apache-2.0 (OpenCV) | stale |
| [MobileViT and MobileViTv2](#mobilevit-and-mobilevitv2) | neural-model | 50 MB | ≤16 GB | cpu, phone, apple | Apple sample-code licence (HF tag: other); check before commercial use | stale |
| [ViT base (google/vit-base-patch16-224) and DeiT](#vit-base-googlevit-base-patch16-224-and-deit) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | stale |

## Entries

### AIMv2 (large, 0.3B)

**neural-model** · by Apple · 0.31B params · needs about 0.8 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apple AMLR (research and evaluation only) · released 2024-11 · maintained

- **What it does:** Vision encoder pretrained by autoregressively predicting image patches and text; strong frozen features.
- **Good at:** Frozen-feature classification and linear probing.
- **Weak at:** Research-only licence limits commercial use.
- **Research note (no link, unverified):** About 50K downloads for the large 224px encoder; custom code needed.
- **Links:** [Hugging Face](https://huggingface.co/apple/aimv2-large-patch14-224) · [Paper](https://arxiv.org/abs/2411.14402)
- **Popularity:** 63 Hugging Face likes · 1,326 recent downloads · licence on record: apple-amlr

### C-RADIOv3 (B, L, H)

**neural-model** · by NVIDIA · 98M (B) params · needs about 0.4 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: NVIDIA open model licence (HF tag: other) · released 2025 · maintained

- **What it does:** Agglomerative vision encoder distilled from several teachers (CLIP, DINOv2, SAM) into one backbone.
- **Good at:** One encoder for classification, segmentation and retrieval features.
- **Weak at:** Custom licence; custom code.
- **Research note (no link, unverified):** About 220K downloads for the B size; used as a backbone in several Spaces. No forum thread read in this pass.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/C-RADIOv3-B) · [Paper](https://arxiv.org/abs/2412.07679)
- **Popularity:** 15 Hugging Face likes · 2,308 recent downloads · licence on record: other
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Additionally, the generated embeddings might fail to disambiguate differences that appear evident to humans (e.g. two images showing different breeds of dogs might in fact produce very similar embeddings).” [source](https://huggingface.co/nvidia/C-RADIOv3-B)

### ConvNeXt (V1 and V2)

**neural-model** · by Meta / UC Berkeley · 15M-198M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 (timm V1 checkpoints); CC-BY-NC-4.0 for V2 checkpoints · released 2022-01 · maintained

- **What it does:** Modernised pure-CNN with transformer-era design, available at tiny to large sizes with ImageNet-12k/22k pretraining.
- **Good at:** A very common fine-tuning backbone with strong transfer to new domains.
- **Weak at:** V2 weights are non-commercial; bigger than mobile CNNs.
- **What people say:** Backbone comparisons list it among the most consistently good fine-tuned CNNs.
- **Links:** [Hugging Face](https://huggingface.co/timm/convnext_tiny.in12k_ft_in1k) · [Paper](https://arxiv.org/abs/2201.03545)
- **Discussion:** [1](https://arxiv.org/pdf/2406.05612)
- **Popularity:** 6 Hugging Face likes · 499,804 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49868556) · [2](https://news.ycombinator.com/item?id=48598784) · [3](https://news.ycombinator.com/item?id=44628524) · [4](https://news.ycombinator.com/item?id=43889212)

### DINOv2 (small, base) frozen features

**neural-model** · by Meta · 22M / 87M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2023-07 · maintained

- **What it does:** Self-supervised vision backbones whose frozen features plus a linear or logistic head match fine-tuned classifiers on many datasets.
- **Good at:** Few-label classification, retrieval and k-NN; clean dense features; permissive licence.
- **Weak at:** Not text-aligned; large models exceed small-edge budgets.
- **What people say:** The DINOv2 paper says fine-tuning adds only modest gains over a linear probe; HN readers called it the best image embedder until DINOv3.
- **Links:** [Hugging Face](https://huggingface.co/facebook/dinov2-small) · [Paper](https://arxiv.org/abs/2304.07193)
- **Family** (as declared on Hugging Face): others here built on it: [MoGe-2 / MoGe-3 field-of-view output](../vision/single-image-camera-calibration.md#moge-2--moge-3-field-of-view-output), [plant-disease-dinov2-small](../long-tail-domains/precision-agriculture-vision-weeds-crop-disease-fruit-counting-livesto.md#plant-disease-dinov2-small)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44904993)
- **Popularity:** 86 Hugging Face likes · 2,324,867 recent downloads · licence on record: apache-2.0

### DINOv3 (ViT-S/B/L distilled)

**neural-model** · by Meta · 21M-303M (distilled sizes) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: DINOv3 licence (custom, gated, access request on Hugging Face) · released 2025-08 · active

- **What it does:** Newer self-supervised backbone family with very clean dense features and small distilled sizes for classification, segmentation and detection backbones.
- **Good at:** High-resolution dense features; the backbone inside DEIMv2 and many 2026 detectors.
- **Weak at:** Custom licence with an access form instead of Apache-2.0; one small-data case study (37 images) found it weaker than other encoders.
- **What people say:** HN complained about the new licence and the contact-details gate compared with DINOv2's Apache-2.0.
- **Links:** [Hugging Face](https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m) · [Repo](https://github.com/facebookresearch/dinov3)
- **Family** (as declared on Hugging Face): fine-tuned from [facebook/dinov3-vit7b16-pretrain-lvd1689m](https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44904993)
- **Popularity:** 11,851 GitHub stars · 2,661 Hugging Face likes · 639,957 recent downloads · licence on record: other

### EfficientNet and EfficientNetV2 (and EfficientNet-Lite)

**neural-model** · by Google · 5M-22M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, phone, npu · licence: Apache-2.0 · released 2019 · maintained

- **What it does:** Compound-scaled CNNs; the 21k-pretrained EfficientNetV2-S timm checkpoint has about 2.8M downloads a month and EfficientNet-Lite is the TFLite/MediaPipe default.
- **Good at:** Reliable fine-tuning baseline; EfficientNet-Lite0 ships in MediaPipe's image classifier.
- **Weak at:** Older than MobileNetV4 and ConvNeXt; training recipes matter.
- **What people say:** A 2024 backbone study found ConvNeXt, RegNet and EfficientNet performed consistently across domains when fine-tuned.
- **Links:** [Hugging Face](https://huggingface.co/timm/tf_efficientnetv2_s.in21k_ft_in1k) · [Paper](https://arxiv.org/abs/2104.00298)
- **Discussion:** [1](https://arxiv.org/pdf/2406.05612)
- **Popularity:** 6 Hugging Face likes · 2,897,991 recent downloads · licence on record: apache-2.0

### EfficientViT, RepViT, TinyViT, EdgeNeXt

**neural-model** · by MIT Han Lab; Tsinghua; Microsoft; MBZUAI · 3M-40M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, phone, npu · licence: Apache-2.0 (EfficientViT, RepViT, TinyViT); MIT (EdgeNeXt) · released 2023-05 · maintained

- **What it does:** Efficient hybrid and re-parameterised vision transformers and CNNs aimed at mobile latency; they also serve as image encoders in SAM-family distillations.
- **Good at:** Fast on devices; EfficientViT-L2 has 1.4M monthly downloads as a backbone.
- **Weak at:** Paper evaluations are ImageNet only, so fine-tuning behaviour on small datasets is less documented.
- **Research note (no link, unverified):** The EfficientViT paper reports the best accuracy-speed trade-off in most settings, but independent small-dataset comparisons are scarce.
- **Links:** [Hugging Face](https://huggingface.co/timm/efficientvit_b1.r224_in1k) · [Paper](https://arxiv.org/abs/2305.07027)
- **Popularity:** 4,709 recent downloads · licence on record: apache-2.0

### fastai

**library** · by fast.ai · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2017-09 · maintained

- **What it does:** High-level training library with sensible defaults for fine-tuning a timm or torchvision classifier on your folder of images.
- **Good at:** Beginner-friendly transfer learning workflow.
- **Weak at:** Not edge-deployment focused.
- **Research note (no link, unverified):** Still a common teaching route; release cadence has slowed.
- **Links:** [Repo](https://github.com/fastai/fastai)
- **Popularity:** 28,284 GitHub stars · licence on record: Apache-2.0

### Linear or logistic head on frozen embeddings (scikit-learn)

**classical-method** · by community · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: BSD-3-Clause (scikit-learn) · released 2007 · active

- **What it does:** Extract embeddings once from DINOv2/SigLIP/CLIP and fit logistic regression, k-NN or SVM on a handful of labelled images.
- **Good at:** Works with 10-100 images per class, trains in seconds, easy to ship.
- **Weak at:** No fine spatial reasoning; domain shift can still hurt (the small-dataset DINOv3 study).
- **Research note (no link, unverified):** The DINOv2 paper and later Bayesian-last-layer work find a well-tuned linear probe hard to beat on frozen features.
- **Links:** [Repo](https://github.com/scikit-learn/scikit-learn)
- **Popularity:** 68,451 GitHub stars · licence on record: BSD-3-Clause

### Local Binary Patterns and texture features + SVM or random forest

**classical-method** · by community (scikit-image, scikit-learn) · needs about 10 MB of memory (estimate) · runs on cpu, mcu · licence: BSD-3-Clause (scikit-image and scikit-learn) · released 1996 · mature

- **What it does:** Hand-built texture descriptors (LBP, Haralick, Gabor) fed into a classic classifier; no GPU or training set of millions needed.
- **Good at:** Works on a few hundred labelled images of textures, surfaces and materials, runs on a microcontroller.
- **Weak at:** Fails on object-level semantics and clutter; features need tuning per domain.
- **Research note (no link, unverified):** Still the standard answer in industrial-inspection and microscopy threads when only tens of labelled samples exist.
- **Links:** [Home](https://scikit-image.org)

### MediaPipe Image Classifier (EfficientNet-Lite, MobileNet)

**library** · by Google AI Edge · 4M-5M params · needs about 50 MB of memory (estimate) · runs on cpu, phone, browser, npu · licence: Apache-2.0 · released 2020 · active

- **What it does:** Ready-made on-device task API with tflite/LiteRT models for classification in Android, iOS, web and Python.
- **Good at:** Ship a classifier in a mobile app with a few lines; supports custom retraining via Model Maker.
- **Weak at:** Limited model choices; Google's Model Maker is no longer the focus.
- **Research note (no link, unverified):** A LiteRT community repo mirrors the EfficientNet-Lite0 classifier in November 2026, showing it is still maintained.
- **Links:** [Hugging Face](https://huggingface.co/litert-community/MediaPipe-ImageClassifier-EfficientNet-Lite0) · [Repo](https://github.com/google-ai-edge/mediapipe)
- **Popularity:** 37,998 GitHub stars · 2,919 recent downloads · licence on record: apache-2.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Not intended for safety-critical, medical, biometric, or high-stakes decision-making without task-specific fine-tuning and validation.” [source](https://huggingface.co/litert-community/MediaPipe-ImageClassifier-EfficientNet-Lite0)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44151070)

### MobileNetV3 (timm)

**neural-model** · by Google / timm · 2.5M-5.5M params · needs about 50 MB of memory (estimate) · runs on cpu, phone, mcu, browser, nvidia, npu · licence: Apache-2.0 · released 2019 · maintained

- **What it does:** Small convolutional classifier that remains the default phone and microcontroller backbone; the timm ra_in1k weights are the most downloaded version.
- **Good at:** Tiny and fast; supported by every mobile runtime and NPU compiler.
- **Weak at:** Lower accuracy than newer MobileNetV4 or EfficientNet; ImageNet-1k classes only.
- **What people say:** Praised for efficiency: one reader says it needs much less compute than v1 and v2 while outperforming them in almost every way. It is suggested as a lightweight alternative to YOLO for low-power boards such as the Raspberry Pi.
- **Links:** [Hugging Face](https://huggingface.co/timm/mobilenetv3_large_100.ra_in1k) · [Paper](https://arxiv.org/abs/1905.02244)
- **Discussion:** [1](https://news.ycombinator.com/item?id=30890623) · [2](https://news.ycombinator.com/item?id=41779501) · [3](https://news.ycombinator.com/item?id=33059600) · [4](https://news.ycombinator.com/item?id=30891265)
- **Popularity:** 40 Hugging Face likes · 101,150 recent downloads · licence on record: apache-2.0

### MobileNetV4 (conv small/medium/large)

**neural-model** · by Google (weights via timm) · 3.8M-32M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, npu · licence: Apache-2.0 · released 2024-06 · active

- **What it does:** Mobile-first CNN family designed to be on the speed-accuracy frontier across CPUs, GPUs, DSPs and EdgeTPUs.
- **Good at:** On-device inference on phones and edge NPUs; ImageNet-pretrained backbones for fine-tuning.
- **Weak at:** Paper rankings do not always match your own dataset.
- **What people say:** Google's paper claims Pareto-optimal across most devices; practitioners should still test it against EfficientNet and ConvNeXt on their own data.
- **Links:** [Hugging Face](https://huggingface.co/timm/mobilenetv4_conv_small.e2400_r224_in1k) · [Paper](https://arxiv.org/abs/2404.10518)
- **Discussion:** [1](https://huggingface.co/blog/rwightman/mobilenetv4)
- **Popularity:** 13 Hugging Face likes · 324,773 recent downloads · licence on record: apache-2.0

### RegNet and RepVGG (timm)

**neural-model** · by Meta / Tsinghua · 9M-21M params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: Apache-2.0 (RegNetY); MIT (RepVGG) · released 2020 · maintained

- **What it does:** Two classic CNN families: RegNetY is a cleanly scaled design space, RepVGG folds into plain 3x3 convolutions at inference.
- **Good at:** RepVGG exports to simple fast graphs; RegNetY is a strong mid-size fine-tuning base.
- **Weak at:** Newer ConvNeXt and EfficientNetV2 fine-tune better.
- **Research note (no link, unverified):** RepVGG-A0 has about 3.9M Hub downloads in timm.
- **Links:** [Hugging Face](https://huggingface.co/timm/repvgg_a0.rvgg_in1k) · [Paper](https://arxiv.org/abs/2101.03697)
- **Popularity:** 1 Hugging Face likes · 411,264 recent downloads · licence on record: mit

### ResNet-50 / ResNet-18 (timm a1 recipe)

**neural-model** · by timm (Ross Wightman) / Microsoft Research · 11M / 26M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: Apache-2.0 · released 2021-10 · maintained

- **What it does:** The ResNets retrained with the 'ResNet strikes back' recipe, the most downloaded general classifier backbones on the Hub.
- **Good at:** Simple, well-understood, runs anywhere (ONNX, TFLite, OpenVINO, TensorRT).
- **Weak at:** Not the most accurate for its cost any more.
- **What people say:** Used as a plain convolutional backbone: one user built a binary video-frame classifier on ResNet-18 or ResNet-50 with an audio spectrogram concatenated to the facecam input.
- **Links:** [Hugging Face](https://huggingface.co/timm/resnet50.a1_in1k) · [Paper](https://arxiv.org/abs/2110.00476)
- **Discussion:** [1](https://news.ycombinator.com/item?id=23545016)
- **Popularity:** 43 Hugging Face likes · 1,456,923 recent downloads · licence on record: apache-2.0

### Swin Transformer V2 (tiny to base)

**neural-model** · by Microsoft · 28M-88M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2021-11 · maintained

- **What it does:** Window-attention vision transformer used as a backbone for classification, detection and segmentation.
- **Good at:** Good fine-tuning backbone for higher resolutions.
- **Weak at:** Heavier and slower than ConvNeXt or EfficientViT on edge devices.
- **Research note (no link, unverified):** The swinv2-tiny card shows about 700K monthly downloads, mostly via transformers pipelines.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/swinv2-tiny-patch4-window8-256) · [Paper](https://arxiv.org/abs/2111.09883)
- **Popularity:** 12 Hugging Face likes · 7,750 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Swin Transformer v2 adds 3 main improvements: 1) a residual-post-norm method combined with cosine attention to improve training stability; 2) a log-spaced continuous position bias method to effectively transfer models pre-trained using low-resolution images to downstream tasks with high-resolution inputs; 3) a self-supervised pre-training method, SimMIM, to reduce the needs of vast labeled images.” [source](https://huggingface.co/microsoft/swinv2-tiny-patch4-window8-256)
- **When to use it, from the project's page** (picked by a model, not rewritten): “You can use the raw model for image classification.” [source](https://huggingface.co/microsoft/swinv2-tiny-patch4-window8-256)

### timm (PyTorch Image Models)

**library** · by Hugging Face (Ross Wightman) · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 (code); each checkpoint has its own licence · released 2019-02 · active

- **What it does:** The standard collection of image encoders and pretrained classifiers with training, evaluation and export scripts.
- **Good at:** One API for hundreds of backbones; the Hugging Face blog calls it the best place to go for efficient image encoders.
- **Weak at:** Per-checkpoint licences vary (some CC-BY-NC or research-only).
- **What people say:** Ross Wightman's MobileNetV4 post and the library's release cadence (daily commits) make it the shared base for nearly every other classifier on the Hub.
- **Links:** [Hugging Face](https://huggingface.co/timm) · [Repo](https://github.com/huggingface/pytorch-image-models) · [Home](https://huggingface.co/blog/rwightman/mobilenetv4)
- **Discussion:** [1](https://huggingface.co/blog/rwightman/mobilenetv4)
- **Popularity:** 37,322 GitHub stars · licence on record: Apache-2.0

### Bag of visual words (SIFT/ORB + k-means + SVM)

**classical-method** · by classical (OpenCV) · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser · licence: Apache-2.0 (OpenCV; SIFT patent expired in 2020) · released 2004 · stale

- **What it does:** Cluster local features into a visual vocabulary and classify histograms with an SVM.
- **Good at:** Baselines, teaching, cheap texture or logo recognition.
- **Weak at:** Consistently beaten by CNN and ViT features.
- **Research note (no link, unverified):** Appears only as a baseline in recent practitioner discussion.
- **Links:** [Repo](https://github.com/opencv/opencv)
- **Popularity:** 91,819 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=7525085) · [2](https://news.ycombinator.com/item?id=6560476) · [3](https://news.ycombinator.com/item?id=6560025)

### FastViT / MobileOne

**neural-model** · by Apple · 4M-12M params · needs about 0.1 GB of memory (estimate) · runs on apple, phone, cpu · licence: Apple research licence (checkpoint licence listed as other) · released 2023-08 · stale

- **What it does:** Re-parameterised mobile backbones optimised for iPhone latency; also the encoder inside FastVLM.
- **Good at:** Very low latency on Apple Neural Engine.
- **Weak at:** Research-only licence.
- **Research note (no link, unverified):** Used mostly as part of FastVLM; little direct discussion.
- **Links:** [Hugging Face](https://huggingface.co/timm/fastvit_t8.apple_in1k)
- **Popularity:** 2 Hugging Face likes · 70,711 recent downloads · licence on record: other

### GhostNet

**neural-model** · by Huawei Noah's Ark · 5.2M params · needs about 50 MB of memory (estimate) · runs on cpu, phone, mcu · licence: Apache-2.0 · released 2019-11 · stale

- **What it does:** Mobile CNN that generates part of its feature maps with cheap operations.
- **Good at:** Low-FLOP phone backbone.
- **Weak at:** Overtaken by MobileNetV4 and EfficientViT.
- **Research note (no link, unverified):** About 1.6M Hub downloads in timm; seen mostly in legacy mobile pipelines.
- **Links:** [Hugging Face](https://huggingface.co/timm/ghostnet_100.in1k) · [Paper](https://arxiv.org/abs/1911.11907)
- **Popularity:** 21,336 recent downloads · licence on record: apache-2.0

### HOG features + SVM

**classical-method** · by classical (Dalal and Triggs; scikit-image, OpenCV, dlib) · needs about 50 MB of memory (estimate) · runs on cpu, mcu, phone, browser · licence: BSD-3-Clause (scikit-image) / Apache-2.0 (OpenCV) · released 2005 · stale

- **What it does:** Hand-crafted gradient histograms fed to a linear SVM or random forest for fixed-pose, fixed-camera classification.
- **Good at:** Microcontrollers, no GPU, tiny training sets, fixed viewpoints.
- **Weak at:** Breaks with pose, lighting and clutter changes.
- **What people say:** OpenCV forum answers still rank deep detectors above HOG/Haar methods in messy scenes but note classical ones are faster on constrained hardware.
- **Links:** [Repo](https://github.com/scikit-image/scikit-image)
- **Discussion:** [1](https://forum.opencv.org/t/opencv-or-dlib-for-face-detection/17304/2)
- **Popularity:** 6,645 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=37127625)

### MobileViT and MobileViTv2

**neural-model** · by Apple · 1.4M-5.6M params · needs about 50 MB of memory (estimate) · runs on cpu, phone, apple · licence: Apple sample-code licence (HF tag: other); check before commercial use · released 2021-10 · stale

- **What it does:** Hybrid convolution plus transformer classifier for phones, ships with Core ML weights.
- **Good at:** Very small; Core ML ready.
- **Weak at:** Not maintained as a line; licence is not an OSI one.
- **Research note (no link, unverified):** The Hub card for mobilevit-small shows about 35M downloads, mostly in tutorials and demos.
- **Links:** [Hugging Face](https://huggingface.co/apple/mobilevit-small) · [Paper](https://arxiv.org/abs/2110.02178)
- **Popularity:** 94 Hugging Face likes · 27,763 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “MobileViT is a light-weight, low latency convolutional neural network that combines MobileNetV2-style layers with a new block that replaces local processing in convolutions with global processing using transformers.” [source](https://huggingface.co/apple/mobilevit-small)
- **When to use it, from the project's page** (picked by a model, not rewritten): “You can use the raw model for image classification.” [source](https://huggingface.co/apple/mobilevit-small)

### ViT base (google/vit-base-patch16-224) and DeiT

**neural-model** · by Google / Meta · 22M-86M params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2020-10 · stale

- **What it does:** The original Vision Transformer classifier with 21k pretraining, 11.8M downloads a month as the default HF image-classification pipeline model.
- **Good at:** Universal starting point for fine-tuning in transformers; Transformers.js runs it in browser.
- **Weak at:** Larger and slower than modern efficient backbones.
- **Research note (no link, unverified):** Dominates download counts but practitioners usually pick a timm model for new work.
- **Links:** [Hugging Face](https://huggingface.co/google/vit-base-patch16-224) · [Paper](https://arxiv.org/abs/2010.11929)
- **Family** (as declared on Hugging Face): others here built on it: [ViT fine-tunes on Oxford-IIIT Pets (37 breeds)](../long-tail-domains/pet-breed-and-animal-pose.md#vit-fine-tunes-on-oxford-iiit-pets-37-breeds)
- **Popularity:** 1,034 Hugging Face likes · 11,402,685 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “You can use the raw model for image classification.” [source](https://huggingface.co/google/vit-base-patch16-224)

## Where to watch

- huggingface.co/timm and github.com/huggingface/pytorch-image-models releases
- huggingface.co/models?pipeline_tag=image-classification&sort=trending
- Google AI Edge and LiteRT community on Hugging Face
- Meta FAIR DINO releases
- arXiv cs.CV efficient backbone papers (MobileNet, EfficientViT, RepViT lines)
