# Tiny image backbones and zero-shot

*Family: [Tiny, TinyML & on-device](README.md) · 19 entries · maturity: mature · researched 2026-12-02*

Small image encoders that classify images or turn them into feature vectors, and small CLIP-style models that name or search images from free text with no task-specific training.

**Uses:** image classification and fine-tuning backbones for mobile and MCU; zero-shot labelling and image search on a laptop or phone; feature extraction for retrieval, deduplication and few-shot classifiers; backbone for detectors and segmenters; browser and on-device image understanding

## State of play

The classification side is settled engineering: MobileNetV4 (timm weights, Apache-2.0, a 3.8M-parameter small variant) and EfficientViT are the current efficient CNN/hybrid defaults, MobileNetV5 appeared as the 300M vision encoder inside Gemma 3n, and DINOv2/DINOv3 small models (about 22M parameters) are the go-to frozen feature extractors. For zero-shot work the shrinking line is CLIP distillation: TinyCLIP (8M image tower, MIT), Apple's MobileCLIP and MobileCLIP2 (S0 to S4 and B, research-style Apple licence) and Google's SigLIP 2 base (Apache-2.0), with the original OpenAI CLIP ViT-B/32 still the most downloaded zero-shot model on the Hub. Microcontroller classification is served by NAS-found networks such as MCUNet. Practical caveats: licences vary (Apple research licence, DINOv3 licence, Gemma terms), official MobileNetV4 weights were never released by Google so timm re-trains are the only ones, and small CLIP models are weaker on fine-grained and non-English labels. Open problems: small multilingual zero-shot models and clear commercial licensing for the best efficient CLIPs. Second-pass additions: tiny vision-language models (SmolVLM-256M, Moondream 2, Apple FastVLM) now sit alongside CLIP-style encoders for zero-shot image understanding in under 2 GB; TinyViT, RepViT, FastViT/MobileOne, GhostNet and EfficientNet-Lite round out the mobile backbone families, and timm is the one library that serves them all.

## What's still missing

A small (under 50M parameter) multilingual zero-shot image-text model with a permissive licence; the best efficient CLIPs (MobileCLIP) carry a research licence and the permissive one (TinyCLIP) is English-only and no longer updated.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [DINOv2 / DINOv3 small (ViT-S)](#dinov2--dinov3-small-vit-s) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, apple, browser | DINOv2 weights Apache-2.0; DINOv3 under the DINOv3 licence (custom, gated on the Meta repo) | active |
| [EfficientViT (B0-B3, L series)](#efficientvit-b0-b3-l-series) | neural-model | 20 MB | ≤16 GB | cpu, nvidia, phone | Apache-2.0 (timm cards) | maintained |
| [FastViT and MobileOne](#fastvit-and-mobileone) | neural-model | 20 MB | ≤16 GB | cpu, phone, apple | Apple Sample Code licence (Hub tag "other"); check the repository LICENSE | maintained |
| [FastVLM 0.5B](#fastvlm-05b) | neural-model | 1.5 GB | ≤16 GB | apple, cpu, phone | Apple Machine Learning Research Model License (research-oriented; read it) | active |
| [GhostNet and EfficientNet-Lite](#ghostnet-and-efficientnet-lite) | neural-model | 20 MB | ≤16 GB | cpu, phone, mcu | Apache-2.0 (timm weights) | maintained |
| [MCUNet classification networks (TinyNAS)](#mcunet-classification-networks-tinynas) | neural-model | 0 MB | ≤16 GB | mcu | MIT | maintained |
| [MobileCLIP and MobileCLIP2 (S0-S4, B)](#mobileclip-and-mobileclip2-s0-s4-b) | neural-model | 0.2 GB | ≤16 GB | apple, phone, cpu, browser | apple-amlr (Apple Machine Learning Research Model License: research-oriented; read before commercial use) | active |
| [MobileNetV4 (timm weights)](#mobilenetv4-timm-weights) | neural-model | 20 MB | ≤16 GB | cpu, phone, npu, browser | Apache-2.0 | active |
| [MobileNetV5 (Gemma 3n vision encoder)](#mobilenetv5-gemma-3n-vision-encoder) | neural-model | 0.7 GB | ≤16 GB | phone, cpu, nvidia, apple | Gemma terms (licence 'gemma') | maintained |
| [Moondream 2](#moondream-2) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 | maintained |
| [RepViT](#repvit) | neural-model | 30 MB | ≤16 GB | cpu, phone | Apache-2.0 | maintained |
| [ResNet-18 and classic CNNs (timm / torchvision)](#resnet-18-and-classic-cnns-timm--torchvision) | neural-model | 50 MB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 (timm and Hugging Face ports) | maintained |
| [SigLIP 2 (base)](#siglip-2-base) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | active |
| [SmolVLM-256M](#smolvlm-256m) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple, browser, phone | Apache-2.0 | maintained |
| [timm (PyTorch Image Models)](#timm-pytorch-image-models) | library | 0.1 GB | ≤16 GB | cpu, nvidia, apple, amd | Apache-2.0 | active |
| [TinyViT (5M-21M)](#tinyvit-5m-21m) | neural-model | 30 MB | ≤16 GB | cpu, nvidia, phone | Apache-2.0 (timm weights) | maintained |
| [MobileNetV3 (small / large)](#mobilenetv3-small--large) | neural-model | 10 MB | ≤16 GB | cpu, phone, mcu, npu | Apache-2.0 (timm); BSD-3-Clause on Qualcomm builds | superseded |
| [OpenAI CLIP ViT-B/32](#openai-clip-vit-b32) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple, browser | MIT | superseded |
| [TinyCLIP](#tinyclip) | neural-model | 0.1 GB | ≤16 GB | cpu, browser, phone | MIT | stale |

## Entries

### DINOv2 / DINOv3 small (ViT-S)

**neural-model** · by Meta · 22.1M (DINOv2 ViT-S/14); ViT-S/16 for DINOv3 params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: DINOv2 weights Apache-2.0; DINOv3 under the DINOv3 licence (custom, gated on the Meta repo) · released 2023-04 · active

- **What it does:** Self-supervised image encoders; the small variants (DINOv3 ViT-S is distilled from a 7B teacher on LVD-1689M) give strong frozen features for classification, retrieval, depth and segmentation heads.
- **Good at:** General-purpose frozen features: train a tiny linear head and get a decent classifier from a handful of images.
- **Weak at:** No text tower so no zero-shot labels; DINOv3 licence is not Apache; high-resolution inputs are costly (46.8 GMACs at 518 px for DINOv2 small).
- **What people say:** Practitioners have used DINOv2 as a distillation teacher and as a starting point for segmentation and depth-estimation models, and one commenter argued it is a better teacher than SAM for those tasks.
- **Links:** [Hugging Face](https://huggingface.co/timm/vit_small_patch14_dinov2.lvd142m) · [Paper](https://arxiv.org/abs/2304.07193)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45986456)
- **Popularity:** 9 Hugging Face likes · 1,471,504 recent downloads · licence on record: apache-2.0

### EfficientViT (B0-B3, L series)

**neural-model** · by MIT HAN Lab · 3.4M (b0) up to tens of millions params · needs about 20 MB of memory (estimate) · runs on cpu, nvidia, phone · licence: Apache-2.0 (timm cards) · released 2022-05 · maintained

- **What it does:** Hybrid CNN-transformer backbones with multi-scale linear attention for efficient dense prediction, available in timm for classification and as encoders for segmentation (SAM-style) models.
- **Good at:** High-resolution dense-prediction backbones at low latency; popular as a SAM and segmentation encoder.
- **Weak at:** Edge-compiler support is thinner than for MobileNet.
- **What people say:** One user praised EfficientViT as the only modern small ViT-style model they could find with raw PyTorch code and no dependency on heavy frameworks.
- **Links:** [Hugging Face](https://huggingface.co/timm/efficientvit_b0.r224_in1k) · [Paper](https://arxiv.org/abs/2205.14756)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41862602)
- **Popularity:** 5 Hugging Face likes · 7,655 recent downloads · licence on record: apache-2.0

### FastViT and MobileOne

**neural-model** · by Apple · 4.1M (FastViT-T8), 5.4M (MobileOne-S0) params · needs about 20 MB of memory (estimate) · runs on cpu, phone, apple · licence: Apple Sample Code licence (Hub tag "other"); check the repository LICENSE · released 2022-07 · maintained

- **What it does:** Re-parameterisable backbones tuned for iPhone and CPU latency, with timm checkpoints.
- **Good at:** Very fast on Apple hardware and CPUs with a clear accuracy-latency trade-off.
- **Weak at:** Apple licence is not OSI-open; ONNX export needs the re-parameterise step first.
- **What people say:** Commenters point to MobileOne and FastViT from Apple as low-latency vision backbones with code and weights, measured on iPhone hardware.
- **Links:** [Hugging Face](https://huggingface.co/timm/fastvit_t8.apple_in1k) · [Repo](https://github.com/apple/ml-fastvit)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39292583) · [2](https://news.ycombinator.com/item?id=35506307)
- **Popularity:** 2,048 GitHub stars · 2 Hugging Face likes · 70,711 recent downloads · licence on record: other

### FastVLM 0.5B

**neural-model** · by Apple · 0.63B params · needs about 1.5 GB of memory (estimate) · runs on apple, cpu, phone · licence: Apple Machine Learning Research Model License (research-oriented; read it) · released 2025-08 · active

- **What it does:** A small VLM built around the FastViTHD encoder that cuts image-encoding time for high-resolution images.
- **Good at:** Very short time to first token on high-resolution input; Apple device builds.
- **Weak at:** Restricted Apple licence; few downloads.
- **What people say:** One commenter objected that the roughly 2 GB download for the 0.5B model is too large for every app to ship separately, and hoped Apple would preload it at the OS level.
- **Links:** [Hugging Face](https://huggingface.co/apple/FastVLM-0.5B-fp16)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43969602)
- **Popularity:** 28 Hugging Face likes · 129 recent downloads · licence on record: apple-amlr

### GhostNet and EfficientNet-Lite

**neural-model** · by Huawei / Google · 5.2M GhostNet-100, 4.7M EfficientNet-Lite0 params · needs about 20 MB of memory (estimate) · runs on cpu, phone, mcu · licence: Apache-2.0 (timm weights) · released 2020 · maintained

- **What it does:** Two mobile CNN families: Ghost modules produce cheap feature maps, and EfficientNet-Lite removes the operators that break quantisation so int8 TFLite works.
- **Good at:** Widely supported by mobile runtimes and quantisation tools.
- **Weak at:** Behind MobileNetV4 and EfficientViT on accuracy per millisecond.
- **Research note (no link, unverified):** Still pulled from timm as stable baselines; little recent discussion.
- **Links:** [Hugging Face](https://huggingface.co/timm/efficientnet_lite0.ra_in1k)
- **Popularity:** 8,756 recent downloads · licence on record: apache-2.0

### MCUNet classification networks (TinyNAS)

**neural-model** · by MIT HAN Lab · sub-megabyte (146-311 kB SRAM class) params · needs about 0 MB of memory (estimate) · runs on mcu · licence: MIT · released 2020 · maintained

- **What it does:** Image classifiers found by neural architecture search jointly with the TinyEngine inference library so that peak SRAM fits microcontroller budgets; the repo also carries on-device training demos.
- **Good at:** Fitting real ImageNet-style classification into a few hundred kB of SRAM.
- **Weak at:** Research code; low-resolution inputs; thin documentation compared with vendor SDKs.
- **What people say:** Users report that the repo lacks the TinyNAS search code and gives no clear guide for retraining on custom data or for detection tasks. One could not reproduce ImageNet accuracy with the provided eval script.
- **Links:** [Repo](https://github.com/mit-han-lab/mcunet)
- **Discussion:** [1](https://github.com/mit-han-lab/mcunet/issues/26) · [2](https://github.com/mit-han-lab/mcunet/issues/30) · [3](https://github.com/mit-han-lab/mcunet/issues/11)
- **Popularity:** 726 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “MCUNet is a system-algorithm co-design framework for tiny deep learning on microcontrollers.” [source](https://github.com/mit-han-lab/mcunet)

### MobileCLIP and MobileCLIP2 (S0-S4, B)

**neural-model** · by Apple · S0 (smallest) to S4 and B; image towers from about 11M up params · needs about 0.2 GB of memory (estimate) · runs on apple, phone, cpu, browser · licence: apple-amlr (Apple Machine Learning Research Model License: research-oriented; read before commercial use) · released 2024-06 · active

- **What it does:** Fast image-text models trained with multi-modal reinforced training; MobileCLIP2 improves the recipe and ships OpenCLIP-format weights, Core ML builds and ONNX conversions for Transformers.js.
- **Good at:** Zero-shot classification and image search at phone speeds; the S0 model is meant as a much smaller and faster replacement for OpenAI ViT-B/16-class CLIP.
- **Weak at:** Licence is not OSI-open; Apple-centred tooling; weaker on fine-grained categories than much larger CLIP/SigLIP models.
- **What people say:** The apple/ml-mobileclip tracker showed zero open issues when read, so feedback goes through forks and conversion repos (timm OpenCLIP, Xenova ONNX); no thread read.
- **Links:** [Hugging Face](https://huggingface.co/timm/MobileCLIP2-S0-OpenCLIP) · [Paper](http://arxiv.org/abs/2508.20691)
- **Discussion:** [1](https://github.com/apple/ml-mobileclip/issues)
- **Popularity:** 3 Hugging Face likes · 73,813 recent downloads · licence on record: apple-amlr

### MobileNetV4 (timm weights)

**neural-model** · by Google (architecture); Ross Wightman / timm (weights) · 3.8M (conv_small) and larger variants params · needs about 20 MB of memory (estimate) · runs on cpu, phone, npu, browser · licence: Apache-2.0 · released 2024-04 · active

- **What it does:** A universal mobile architecture family designed to run well on CPUs, GPUs and NPUs; the timm release trains conv_small, medium and hybrid variants on ImageNet-1k (some with 12k pretraining).
- **Good at:** The default efficient ImageNet backbone with strong hardware-friendliness and a permissive licence.
- **Weak at:** Only re-trained community weights exist (the card notes Google's official TensorFlow weights were unreleased); a user reported the small variant failing to converge when training from scratch.
- **What people say:** Hugging Face timm discussions include a 'Where is MobileNetV4?' question and an unanswered report that mobilenetv4_conv_small fails to converge, showing active but sometimes confusing adoption.
- **Links:** [Hugging Face](https://huggingface.co/timm/mobilenetv4_conv_small.e2400_r224_in1k)
- **Discussion:** [1](https://github.com/huggingface/pytorch-image-models/discussions)
- **Popularity:** 13 Hugging Face likes · 324,773 recent downloads · licence on record: apache-2.0

### MobileNetV5 (Gemma 3n vision encoder)

**neural-model** · by Google · 300M params · needs about 0.7 GB of memory (estimate) · runs on phone, cpu, nvidia, apple · licence: Gemma terms (licence 'gemma') · released 2025-08 · maintained

- **What it does:** The image encoder from the Gemma 3n multimodal models, released through timm as a feature extractor.
- **Good at:** A strong on-device image feature encoder proven inside a shipping mobile LLM.
- **Weak at:** Not tiny (300M); the licence is Gemma's, not Apache; weights are encoder-only.
- **What people say:** One commenter noted that the 300M-parameter MobileNet-V5 encoder should be far cheaper than a transformer, but read the marketing copy as claiming very high frame rates. Another pointed to distilling a large teacher into a small model as the practical route to running such encoders on low-end hardware.
- **Links:** [Hugging Face](https://huggingface.co/timm/mobilenetv5_300m.gemma3n)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44390239) · [2](https://news.ycombinator.com/item?id=47692972)
- **Popularity:** 3 Hugging Face likes · 1,563 recent downloads · licence on record: gemma

### Moondream 2

**neural-model** · by Vikhyat Korrapati (moondream) · 1.9B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 · released 2024-03 · maintained

- **What it does:** A compact vision-language model that captions, answers questions, points at objects and detects them from text prompts.
- **Good at:** Capable image Q&A and grounding in 2 GB quantised; runs on a Pi 5 or phone.
- **Weak at:** Not a classifier; slower than CLIP-style models for large-scale tagging.
- **What people say:** One developer described moondream2 as incredibly fast and accurate for auto-labelling user-uploaded images. Another used it to auto-label object-detection datasets but found that later releases raised recall while lowering precision, and a commenter questioned the licence change from Apache 2 in moondream 2 to the BSL-licensed 3 preview.
- **Links:** [Hugging Face](https://huggingface.co/vikhyatk/moondream2)
- **Family** (as declared on Hugging Face): superseded by [moondream/moondream3-preview](https://huggingface.co/moondream/moondream3-preview)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45392782) · [2](https://news.ycombinator.com/item?id=45392508) · [3](https://news.ycombinator.com/item?id=45395014)
- **Popularity:** 1,442 Hugging Face likes · 2,261,981 recent downloads · licence on record: apache-2.0

### RepViT

**neural-model** · by Tsinghua THU-MIG · about 5-10M params · needs about 30 MB of memory (estimate) · runs on cpu, phone · licence: Apache-2.0 · released 2023-07 · maintained

- **What it does:** A pure-CNN mobile network that borrows transformer design choices and re-parameterises for fast phone inference.
- **Good at:** Phone-latency-friendly with a permissive licence.
- **Weak at:** Repo has not been pushed since mid-2024.
- **What people say:** One user training RepViT reported slow epochs on a single GPU and accuracy lower than expected with the default training settings.
- **Links:** [Repo](https://github.com/THU-MIG/RepViT)
- **Discussion:** [1](https://github.com/THU-MIG/RepViT/issues/43)
- **Popularity:** 1,138 GitHub stars · licence on record: Apache-2.0

### ResNet-18 and classic CNNs (timm / torchvision)

**neural-model** · by Microsoft Research and community · 11M (ResNet-18) params · needs about 50 MB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 (timm and Hugging Face ports) · released 2015 · maintained

- **What it does:** The workhorse small ImageNet CNNs used as simple baselines and fine-tuning backbones; resnet-18 has tens of thousands of monthly Hub downloads.
- **Good at:** Rock-solid fine-tuning behaviour and support in every runtime and converter.
- **Weak at:** Less efficient per parameter than MobileNetV4 or EfficientViT.
- **Research note (no link, unverified):** Still what most tutorials start with; no specific thread read.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/resnet-18)
- **Popularity:** 87 Hugging Face likes · 56,218 recent downloads · licence on record: apache-2.0

### SigLIP 2 (base)

**neural-model** · by Google · base size (ViT-B/16 plus text tower) params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2025-02 · active

- **What it does:** A multilingual image-text model family extending SigLIP with improved semantic understanding, localisation and dense features; base checkpoints at several patch sizes and resolutions are popular zero-shot and embedding encoders.
- **Good at:** Best permissive zero-shot encoder that still fits on a laptop; strong embeddings for retrieval and as the vision tower in VLMs.
- **Weak at:** Not tiny next to MobileCLIP or TinyCLIP; needs a few hundred MB even quantised.
- **What people say:** People use SigLIP 2 as a frozen encoder for on-device work, such as training small heads on top of it to read board-game state and naming cat coat colours in a phone app. An Immich user found the SO400M SigLIP 2 variant clearly better than Google Photos on a 5,000-asset library, while llama.cpp needed a hand-built implementation to support it.
- **Links:** [Hugging Face](https://huggingface.co/google/siglip2-base-patch16-224) · [Paper](https://huggingface.co/papers/2502.14786)
- **Family** (as declared on Hugging Face): others here built on it: [CalorieK](../long-tail-domains/meal-photo-calorie-estimation.md#caloriek), [Alphabet-Sign-Language-Detection](../long-tail-domains/sign-language-recognition-and-translation.md#alphabet-sign-language-detection), [Dog-Breed-120](../long-tail-domains/pet-breed-and-animal-pose.md#dog-breed-120), [Fire-Detection-Siglip2 and vit-fire-detection](../vision/fire-and-smoke-detection.md#fire-detection-siglip2-and-vit-fire-detection), [Food-101 classifiers (Swin, SigLIP2, MobileNet)](../long-tail-domains/meal-photo-calorie-estimation.md#food-101-classifiers-swin-siglip2-mobilenet), [Community GeoGuessr classifiers on the Hub](../geospatial-earth-observation/photo-geolocation-geoclip-streetclip.md#community-geoguessr-classifiers-on-the-hub)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49792665) · [2](https://news.ycombinator.com/item?id=49696157) · [3](https://news.ycombinator.com/item?id=45691290) · [4](https://news.ycombinator.com/item?id=43349962)
- **Popularity:** 163 Hugging Face likes · 1,273,962 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47711904)

### SmolVLM-256M

**neural-model** · by Hugging Face · 0.26B params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple, browser, phone · licence: Apache-2.0 · released 2025-01 · maintained

- **What it does:** A 256M-parameter vision-language model that captions images and answers questions about them, with ONNX and WebGPU builds.
- **Good at:** The smallest useful open VLM; runs on a CPU or in a browser tab.
- **Weak at:** Short, shallow answers; weak on fine text and counting.
- **What people say:** A developer found SmolVLM 256M loads quickly and can be bundled into app assets, though smaller models perform worse on accuracy. Others have fine-tuned it into vision and screenshot-focused variants.
- **Links:** [Hugging Face](https://huggingface.co/HuggingFaceTB/SmolVLM-256M-Instruct)
- **Family** (as declared on Hugging Face): quantized from [smollm2 (135M, 360M, 1.7B)](../ecosystems-hubs-catalogs/ollama-library.md#smollm2-135m-360m-17b); others here built on it: [SmolDocling-256M-preview](../documents-text/document-ocr-and-parsing-small-vlms.md#smoldocling-256m-preview)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44502868) · [2](https://news.ycombinator.com/item?id=49767472) · [3](https://news.ycombinator.com/item?id=49768096)
- **Popularity:** 428 Hugging Face likes · 267,341 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43432415)

### timm (PyTorch Image Models)

**library** · by Hugging Face / Ross Wightman · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: Apache-2.0 · released 2019-02 · active

- **What it does:** The standard library of pretrained image backbones, including nearly all the small mobile networks here, with one API for training and feature extraction.
- **Good at:** One place to get any tiny backbone with consistent weights and transforms.
- **Weak at:** Not a deployment runtime; weight licences vary per model card.
- **Research note (no link, unverified):** About 37k stars with only 19 open issues, pushed to daily.
- **Links:** [Repo](https://github.com/huggingface/pytorch-image-models)
- **Popularity:** 37,322 GitHub stars · licence on record: Apache-2.0

### TinyViT (5M-21M)

**neural-model** · by Microsoft · 5.4M for the smallest params · needs about 30 MB of memory (estimate) · runs on cpu, nvidia, phone · licence: Apache-2.0 (timm weights) · released 2023-09 · maintained

- **What it does:** A small vision transformer distilled from large pretrained models, available in timm.
- **Good at:** Good accuracy for 5M parameters; also the image encoder in MobileSAM.
- **Weak at:** Transformer ops are less friendly to microcontroller NPUs than CNNs.
- **What people say:** One commenter recommended TinyViT-style small models over general LLMs for plain image recognition.
- **Links:** [Hugging Face](https://huggingface.co/timm/tiny_vit_5m_224.dist_in22k_ft_in1k)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42746928)
- **Popularity:** 2 Hugging Face likes · 18,182 recent downloads · licence on record: apache-2.0

### MobileNetV3 (small / large)

**neural-model** · by Google · 2.6M small params · needs about 10 MB of memory (estimate) · runs on cpu, phone, mcu, npu · licence: Apache-2.0 (timm); BSD-3-Clause on Qualcomm builds · released 2019 · superseded

- **What it does:** The reference mobile classification backbone, replaced by MobileNetV4 but still the most commonly exported and quantised network in vendor zoos.
- **Good at:** Universal runtime and NPU support; tiny.
- **Weak at:** Older accuracy; hard-swish and squeeze-excite can be awkward on some NPUs.
- **Research note (no link, unverified):** About 600k monthly Hub downloads for the small timm card, evidence it remains a default.
- **Links:** [Hugging Face](https://huggingface.co/timm/mobilenetv3_small_100.lamb_in1k)
- **Popularity:** 71 Hugging Face likes · 214,811 recent downloads · licence on record: apache-2.0

### OpenAI CLIP ViT-B/32

**neural-model** · by OpenAI · about 150M (both towers) params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: MIT · released 2021-01 · superseded

- **What it does:** The original contrastive image-text model that defined zero-shot classification; still the most downloaded zero-shot image model on the Hub, with ONNX/Transformers.js builds.
- **Good at:** Ubiquitous tooling and baselines; fine for search and rough labelling.
- **Weak at:** Outperformed by SigLIP 2 and MobileCLIP at similar or smaller cost; English-centred; known social-bias issues.
- **Research note (no link, unverified):** Over 16 million Hub downloads: the default whenever a pipeline just needs 'a CLIP'.
- **Links:** [Hugging Face](https://huggingface.co/openai/clip-vit-base-patch32)
- **Popularity:** 1,054 Hugging Face likes · 16,423,506 recent downloads

### TinyCLIP

**neural-model** · by Microsoft / community (Wu et al.) · ViT-8M image tower with 3M text tower, up to ViT-63M with 31M text params · needs about 0.1 GB of memory (estimate) · runs on cpu, browser, phone · licence: MIT · released 2023-09 · stale

- **What it does:** CLIP distilled with affinity mimicking and weight inheritance into very small image and text towers; ONNX builds exist for Transformers.js.
- **Good at:** The smallest permissively licensed CLIP for zero-shot in a browser or on a weak CPU.
- **Weak at:** Latest news from December 2023 and only a few commits; modest zero-shot ability; English-only.
- **Research note (no link, unverified):** The 8M model has over 100k Hub downloads, so it is used in practice despite the quiet repository.
- **Links:** [Hugging Face](https://huggingface.co/wkcn/TinyCLIP-ViT-8M-16-Text-3M-YFCC15M) · [Repo](https://github.com/wkcn/TinyCLIP)
- **Popularity:** 153 GitHub stars · 16 Hugging Face likes · 112,684 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “TinyCLIP is a novel cross-modal distillation method for large-scale language-image pre-trained models.” [source](https://huggingface.co/wkcn/TinyCLIP-ViT-8M-16-Text-3M-YFCC15M)

## Where to watch

- github.com/huggingface/pytorch-image-models (timm) releases and discussions
- apple/ml-mobileclip
- Hugging Face google, apple, facebook and timm orgs
- MLCommons Tiny image-classification task
- r/computervision and r/MachineLearning
- arXiv cs.CV efficient-CLIP and distillation papers
