# Image feature backbones

*Family: [Vision](README.md) · 17 entries · maturity: moving-fast · researched 2026-12-02*

Turns an image into a general-purpose embedding or patch feature map that other models (search, classifiers, dedupe, matching) build on.

**Uses:** Visual similarity search and dedupe; Few-shot and linear-probe classifiers; Dense features for segmentation and depth; Semantic photo search with text queries

## State of play

Two families dominate: self-supervised DINO (v2 under Apache-2.0, v3 under a custom Meta licence) for dense and instance similarity, and contrastive text-aligned encoders (SigLIP 2, CLIP/OpenCLIP, MobileCLIP2, Perception Encoder, TIPSv2) for text-driven search. NVIDIA's C-RADIOv4 distils SigLIP2, DINOv3 and SAM3 into one student. The DINOv3 licence is the sticking point: commenters say it is a step back from DINOv2's Apache terms and Meta has not answered whether features may feed independently licensed models. For tiny devices, MobileCLIP2 and timm's MobileNetV4/EfficientViT are the practical picks. Classical perceptual hashes (pHash, dHash) are still the cheapest exact and near-duplicate detector. Licence is the sorting key: SigLIP 2 and PE-Core are Apache-2.0 on the Hub, while Jina CLIP v2, MetaCLIP 2 and Web-SSL DINO are CC-BY-NC and MobileCLIP2 uses Apple's research licence.

## What's still missing

A small, permissively licensed (Apache/MIT) successor to DINOv2 with DINOv3-grade dense features does not yet exist; DINOv3 and many mobile CLIPs carry custom or non-commercial terms.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AIMv2](#aimv2) | neural-model | 0.7 GB | ≤16 GB | nvidia, apple, cpu | Apple AMLR (apple-amlr) | maintained |
| [C-RADIOv4](#c-radiov4) | neural-model | 1.5 GB | ≤16 GB | nvidia | NVIDIA Open Model License (commercial use permitted) | active |
| [DINOv2](#dinov2) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | active |
| [DINOv3 (ViT-S/B/L, ConvNeXt-T/S/B/L)](#dinov3-vit-sbl-convnext-tsbl) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, apple | DINOv3 License (custom, gated, manual approval) | active |
| [Jina CLIP v2](#jina-clip-v2) | neural-model | 2.5 GB | ≤16 GB | nvidia, cpu, apple, browser | CC-BY-NC-4.0 (non-commercial) | maintained |
| [jina-embeddings-v5-omni-small](#jina-embeddings-v5-omni-small) | neural-model | 3.5 GB | ≤16 GB | nvidia, apple | CC BY-NC 4.0 (non-commercial) | active |
| [MetaCLIP 2](#metaclip-2) | neural-model | 1 GB | ≤16 GB | nvidia, cpu, apple | CC-BY-NC-4.0 (non-commercial) | active |
| [MobileCLIP2](#mobileclip2) | neural-model | 0.2 GB | ≤16 GB | phone, apple, cpu, browser | Apple AMLR (apple-amlr, research-oriented; read before commercial use) | active |
| [nomic-embed-vision v1.5](#nomic-embed-vision-v15) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, browser | Apache-2.0 | maintained |
| [OpenCLIP LAION checkpoints](#openclip-laion-checkpoints) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple | MIT (check each model card) | maintained |
| [Perception Encoder (PE-Core)](#perception-encoder-pe-core) | neural-model | 0.5 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [Perceptual hashing (pHash, dHash, aHash, wHash)](#perceptual-hashing-phash-dhash-ahash-whash) | classical-method | 10 MB | ≤16 GB | cpu, phone, browser, mcu | n/a (methods); imagededup is Apache-2.0 | maintained |
| [SigLIP 2](#siglip-2) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | active |
| [timm MobileNetV4 / EfficientViT backbones](#timm-mobilenetv4--efficientvit-backbones) | neural-model | 50 MB | ≤16 GB | cpu, phone, mcu, npu, nvidia | Apache-2.0 (check each weight card) | active |
| [TIPSv2](#tipsv2) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [Web-SSL DINO](#web-ssl-dino) | neural-model | 0.7 GB | ≤16 GB | nvidia, cpu | CC BY-NC 4.0 (non-commercial) | maintained |
| [OpenAI CLIP (ViT-B/32, B/16, L/14)](#openai-clip-vit-b32-b16-l14) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple, phone, browser | MIT | superseded |

## Entries

### AIMv2

**neural-model** · by Apple · 309M (large) params · needs about 0.7 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apple AMLR (apple-amlr) · released 2024-11 · maintained

- **What it does:** Multimodal autoregressive pretraining gives strong frozen image features; MLX and Transformers builds.
- **Good at:** Strong linear-probe features.
- **Weak at:** Restrictive licence; custom code.
- **Research note (no link, unverified):** Modest downloads; mostly used as a research baseline.
- **Links:** [Hugging Face](https://huggingface.co/apple/aimv2-large-patch14-224) · [Paper](https://arxiv.org/abs/2411.14402)
- **Popularity:** 63 Hugging Face likes · 1,326 recent downloads · licence on record: apple-amlr
- **How it works, from the project's page** (picked by a model, not rewritten): “We introduce the AIMv2 family of vision models pre-trained with a multimodal autoregressive objective.” [source](https://huggingface.co/apple/aimv2-large-patch14-224)

### C-RADIOv4

**neural-model** · by NVIDIA · 431M (SO400M) / 653M (H) params · needs about 1.5 GB of memory (estimate) · runs on nvidia · licence: NVIDIA Open Model License (commercial use permitted) · released 2026-01 · active

- **What it does:** Agglomerative student distilled from SigLIP2-g, DINOv3-7B and SAM3 teachers; supports resolutions to 2048 pixels.
- **Good at:** One encoder for classification, dense tasks and VLM towers.
- **Weak at:** Larger; NVIDIA-optimised; custom-code loading.
- **Research note (no link, unverified):** Moderate community interest as a single-backbone replacement for several teachers.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/C-RADIOv4-H) · [Paper](https://arxiv.org/abs/2601.17237)
- **Popularity:** 92 Hugging Face likes · 6,654 recent downloads · licence on record: other
- **When not to use it, from the project's page** (picked by a model, not rewritten): “This model may fail to surface information about the orientation of objects (e.g. whether a traffic sign points left/right).” “The generated embeddings might fail to disambiguate differences that appear evident to humans (e.g. two images showing different breeds of dogs might in fact produce very similar embeddings).” [source](https://huggingface.co/nvidia/C-RADIOv4-H)

### DINOv2

**neural-model** · by Meta · 22M (S) / 86M (B) / 300M (L) / 1.1B (g) params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2023-04 · active

- **What it does:** Self-supervised ViT features with strong dense and instance-level similarity, with and without registers.
- **Good at:** Best permissively licensed general image embedder for similarity, clustering and dense probes.
- **Weak at:** Poor out of the box on aerial imagery; no text alignment.
- **What people say:** One commenter called it the best image embedder until DINOv3; teams worried about DINOv3's licence say they stay on DINOv2.
- **Links:** [Hugging Face](https://huggingface.co/facebook/dinov2-small) · [Paper](https://arxiv.org/abs/2304.07193)
- **Family** (as declared on Hugging Face): others here built on it: [MoGe-2 / MoGe-3 field-of-view output](../vision/single-image-camera-calibration.md#moge-2--moge-3-field-of-view-output), [plant-disease-dinov2-small](../long-tail-domains/precision-agriculture-vision-weeds-crop-disease-fruit-counting-livesto.md#plant-disease-dinov2-small)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44904993) · [2](https://github.com/facebookresearch/dinov3/issues/31)
- **Popularity:** 86 Hugging Face likes · 2,324,867 recent downloads · licence on record: apache-2.0

### DINOv3 (ViT-S/B/L, ConvNeXt-T/S/B/L)

**neural-model** · by Meta · ViT-S ~21M, ConvNeXt-T 27.8M, up to 7B params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: DINOv3 License (custom, gated, manual approval) · released 2025-08 · active

- **What it does:** Dense-feature self-supervised family; small models are distilled from a 7B teacher; extra satellite-pretrained checkpoints.
- **Good at:** Higher-quality dense features than DINOv2; ConvNeXt variants suit CPU or edge.
- **Weak at:** Custom licence with a GPL-like derivative-works clause; gated download requiring personal details; needed a dev build of transformers at launch.
- **What people say:** HN readers like the quality but dislike the licence step back from Apache. GitHub issues ask Meta whether features can feed commercial services and show no reply.
- **Links:** [Hugging Face](https://huggingface.co/facebook/dinov3-convnext-tiny-pretrain-lvd1689m) · [Paper](https://arxiv.org/abs/2508.10104)
- **Family** (as declared on Hugging Face): fine-tuned from [facebook/dinov3-vit7b16-pretrain-lvd1689m](https://huggingface.co/facebook/dinov3-vit7b16-pretrain-lvd1689m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44904993) · [2](https://github.com/facebookresearch/dinov3/issues/28) · [3](https://github.com/facebookresearch/dinov3/issues/52)
- **Popularity:** 100 Hugging Face likes · 130,350 recent downloads · licence on record: other

### Jina CLIP v2

**neural-model** · by Jina AI · 0.9B (EVA02 image tower plus XLM-RoBERTa text tower) params · needs about 2.5 GB of memory (estimate) · runs on nvidia, cpu, apple, browser · licence: CC-BY-NC-4.0 (non-commercial) · released 2024-11 · maintained

- **What it does:** Multilingual (about 89 languages) image-text embedding model with Matryoshka truncation, usable for image search and text search in one space.
- **Good at:** Multilingual text-to-image retrieval; also embeds long text; ONNX and transformers.js builds exist.
- **Weak at:** Non-commercial licence; custom code needed; larger than the SigLIP 2 base models.
- **What people say:** One commenter pointed to Jina CLIP v2 as a multimodal model that a roundup of Jina's embedding models should have mentioned.
- **Links:** [Hugging Face](https://huggingface.co/jinaai/jina-clip-v2) · [Paper](https://arxiv.org/abs/2412.08802)
- **Family** (as declared on Hugging Face): quantized from [jinaai/xlm-roberta-flash-implementation](https://huggingface.co/jinaai/xlm-roberta-flash-implementation)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43966166)
- **Popularity:** 346 Hugging Face likes · 63,032 recent downloads · licence on record: cc-by-nc-4.0

### jina-embeddings-v5-omni-small

**neural-model** · by Jina AI · 1.6B params · needs about 3.5 GB of memory (estimate) · runs on nvidia, apple · licence: CC BY-NC 4.0 (non-commercial) · released 2026-10 · active

- **What it does:** Qwen3-based multimodal embedder covering text, image, audio and video in one space.
- **Good at:** Single model for cross-modal search.
- **Weak at:** Non-commercial licence; larger than image-only encoders.
- **Research note (no link, unverified):** Fast adoption signalled by download counts; licence is the main caveat.
- **Links:** [Hugging Face](https://huggingface.co/jinaai/jina-embeddings-v5-omni-small)
- **Popularity:** 172 Hugging Face likes · 446,833 recent downloads · licence on record: cc-by-nc-4.0

### MetaCLIP 2

**neural-model** · by Meta · about 0.4B (worldwide S16 and larger) params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: CC-BY-NC-4.0 (non-commercial) · released 2025-07 · active

- **What it does:** CLIP trained from scratch on worldwide web data in many languages rather than English only, in Hugging Face Transformers format.
- **Good at:** Multilingual zero-shot image classification and retrieval without the English-only drop.
- **Weak at:** Non-commercial licence; far less adopted than SigLIP 2.
- **What people say:** A developer wrapped MetaCLIP as a pip-installable package because the Facebook repository requires pulling and saving the weights manually. The wrapper returns classifications that plug into the supervision library.
- **Links:** [Hugging Face](https://huggingface.co/facebook/metaclip-2-worldwide-s16) · [Paper](https://arxiv.org/abs/2507.22062)
- **Discussion:** [1](https://news.ycombinator.com/item?id=38026074)
- **Popularity:** 10 Hugging Face likes · 1,165 recent downloads · licence on record: cc-by-nc-4.0

### MobileCLIP2

**neural-model** · by Apple · S0 ~tens of M; sizes S0-S4, B, L params · needs about 0.2 GB of memory (estimate) · runs on phone, apple, cpu, browser · licence: Apple AMLR (apple-amlr, research-oriented; read before commercial use) · released 2025-08 · active

- **What it does:** Mobile-first CLIP family trained with improved distillation; Core ML and OpenCLIP/timm builds, ONNX via Transformers.js.
- **Good at:** Fast text-aligned embeddings on phones and in the browser.
- **Weak at:** Licence is not OSI open; lower quality than big SigLIP/OpenCLIP.
- **What people say:** Developers have built a community iOS app that searches photos using Apple's MobileCLIP models, and a WebGPU demo runs MobileCLIP fully in the browser.
- **Links:** [Hugging Face](https://huggingface.co/timm/MobileCLIP2-S0-OpenCLIP) · [Paper](https://arxiv.org/abs/2508.20691)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42710404) · [2](https://news.ycombinator.com/item?id=46314660)
- **Popularity:** 3 Hugging Face likes · 73,813 recent downloads · licence on record: apple-amlr

### nomic-embed-vision v1.5

**neural-model** · by Nomic AI · 92.9M params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: Apache-2.0 · released 2024-06 · maintained

- **What it does:** Vision encoder aligned to nomic-embed-text v1.5 so image and text share one embedding space; ONNX and WebGPU demos.
- **Good at:** Small, Apache, works with text embeddings for multimodal RAG.
- **Weak at:** Lower ceiling than SigLIP 2 for hard retrieval.
- **What people say:** Commenters say nomic-embed-vision v1.5 is aligned with nomic-embed-text v1.5, so it supports multimodal retrieval in one embedding space, though it does not fix every problem CLIP has.
- **Links:** [Hugging Face](https://huggingface.co/nomic-ai/nomic-embed-vision-v1.5) · [Paper](https://arxiv.org/abs/2406.18587)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44118975)
- **Popularity:** 230 Hugging Face likes · 102,148 recent downloads · licence on record: apache-2.0

### OpenCLIP LAION checkpoints

**neural-model** · by LAION / OpenCLIP · B/32 to H/14 params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT (check each model card) · released 2022 · maintained

- **What it does:** Open-data CLIP reproductions (laion2B) in ViT and ConvNeXt variants plus a multilingual B/32.
- **Good at:** Fully open training data and many sizes; used by Stable Diffusion tooling.
- **Weak at:** Older training recipe than SigLIP 2.
- **What people say:** One commenter says the published LAION CLIP checkpoints from the 400M-image paper are too weak for text conditioning of diffusion models, since their zero-shot ImageNet accuracy is well below the figure reported later in the paper.
- **Links:** [Hugging Face](https://huggingface.co/laion/CLIP-ViT-B-32-laion2B-s34B-b79K)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41260751)
- **Popularity:** 144 Hugging Face likes · 5,769,430 recent downloads · licence on record: mit
- **When to use it, from the project's page** (picked by a model, not rewritten): “Zero-shot image classification, image and text retrieval, among others.” [source](https://huggingface.co/laion/CLIP-ViT-B-32-laion2B-s34B-b79K)

### Perception Encoder (PE-Core)

**neural-model** · by Meta · B to G params · needs about 0.5 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2025-04 · active

- **What it does:** Contrastive vision encoders (PE-Core) for zero-shot classification and retrieval, with companion PE-Lang and PE-Spatial checkpoints.
- **Good at:** Strong open CLIP-style model with a permissive licence.
- **Weak at:** Own library rather than plain transformers/open_clip; less tooling than SigLIP.
- **What people say:** One developer used Meta's Perception Encoder as the embedding model for a fully local file search tool, with no LLM involved and nothing sent to the cloud. Another noted that the related Perception Encoder Audio-Visual model is CLIP-like across audio, video and text.
- **Links:** [Hugging Face](https://huggingface.co/facebook/PE-Core-B16-224) · [Paper](https://arxiv.org/abs/2504.13181)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43897493) · [2](https://news.ycombinator.com/item?id=48024985)
- **Popularity:** 17 Hugging Face likes · 37,765 recent downloads · licence on record: apache-2.0

### Perceptual hashing (pHash, dHash, aHash, wHash)

**classical-method** · by community · needs about 10 MB of memory (estimate) · runs on cpu, phone, browser, mcu · licence: n/a (methods); imagededup is Apache-2.0 · released 2000s · maintained

- **What it does:** Compact bit-string fingerprints of an image that survive resizing and recompression; compared by Hamming distance for exact and near-duplicate detection.
- **Good at:** Near-instant, no model, perfect for dedupe of identical or lightly edited photos.
- **Weak at:** Fails on crops, rotations and semantic similarity, where learned embeddings win.
- **Research note (no link, unverified):** imagededup's README says its CNN method works best for near duplicates with transformations, while dHash is fastest.
- **Links:** [Repo](https://github.com/idealo/imagededup)
- **Popularity:** 5,689 GitHub stars · licence on record: Apache-2.0

### SigLIP 2

**neural-model** · by Google · base ~375M total (vision+text); up to giant params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2025-02 · active

- **What it does:** Text-aligned image encoder (also NaFlex variable-resolution) for zero-shot classification, retrieval and as a VLM vision tower.
- **Good at:** Best open zero-shot and semantic-search encoder in the 100M-1B range; many ports (timm, ONNX).
- **Weak at:** Less dense-spatial than DINO; larger than MobileCLIP.
- **What people say:** A practitioner asks on HN whether DINOv3 is worth switching to from SigLIP2 for clustering; no reply, a sign SigLIP2 is the incumbent.
- **Links:** [Hugging Face](https://huggingface.co/google/siglip2-base-patch16-224) · [Paper](https://arxiv.org/abs/2502.14786)
- **Family** (as declared on Hugging Face): others here built on it: [CalorieK](../long-tail-domains/meal-photo-calorie-estimation.md#caloriek), [Alphabet-Sign-Language-Detection](../long-tail-domains/sign-language-recognition-and-translation.md#alphabet-sign-language-detection), [Dog-Breed-120](../long-tail-domains/pet-breed-and-animal-pose.md#dog-breed-120), [Fire-Detection-Siglip2 and vit-fire-detection](../vision/fire-and-smoke-detection.md#fire-detection-siglip2-and-vit-fire-detection), [Food-101 classifiers (Swin, SigLIP2, MobileNet)](../long-tail-domains/meal-photo-calorie-estimation.md#food-101-classifiers-swin-siglip2-mobilenet), [Community GeoGuessr classifiers on the Hub](../geospatial-earth-observation/photo-geolocation-geoclip-streetclip.md#community-geoguessr-classifiers-on-the-hub)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44904993)
- **Popularity:** 163 Hugging Face likes · 1,273,962 recent downloads · licence on record: apache-2.0

### timm MobileNetV4 / EfficientViT backbones

**neural-model** · by community (timm / Ross Wightman) with Google and MIT Han Lab models · 1M to 30M params · needs about 50 MB of memory (estimate) · runs on cpu, phone, mcu, npu, nvidia · licence: Apache-2.0 (check each weight card) · released 2024 · active

- **What it does:** ImageNet-pretrained compact CNN and hybrid backbones for classification and as feature extractors in detectors and trackers.
- **Good at:** Tiny, fast, quantisation friendly; ideal edge feature extractors.
- **Weak at:** Supervised features are less general than DINO or CLIP.
- **Research note (no link, unverified):** The default pick when a project needs a few-MB backbone.
- **Links:** [Hugging Face](https://huggingface.co/timm/mobilenetv4_conv_small.e2400_r224_in1k)
- **Popularity:** 13 Hugging Face likes · 324,773 recent downloads · licence on record: apache-2.0

### TIPSv2

**neural-model** · by Google DeepMind · 86M (B/14) to 1.1B (g/14) vision params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2026-08 · active

- **What it does:** Contrastive image-text encoders trained for spatially rich patch features, with DPT depth heads and zero-shot segmentation.
- **Good at:** Text-aligned and dense features in one model.
- **Weak at:** New; little independent experience.
- **What people say:** In one test of the online demo on a low-contrast photo, DINOv3 segmented a dark helmet against dark trees cleanly while TIPSv2 cut the head off and marked it with the same colour as the forest.
- **Links:** [Hugging Face](https://huggingface.co/google/tipsv2-b14) · [Paper](https://arxiv.org/abs/2604.12012)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47896073)
- **Popularity:** 130 Hugging Face likes · 8,052 recent downloads · licence on record: apache-2.0

### Web-SSL DINO

**neural-model** · by Meta · 300M to 7B params · needs about 0.7 GB of memory (estimate) · runs on nvidia, cpu · licence: CC BY-NC 4.0 (non-commercial) · released 2025-04 · maintained

- **What it does:** DINOv2-architecture models trained on billions of web images to study scaling of visual self-supervision.
- **Good at:** Research baseline for web-scale SSL.
- **Weak at:** Non-commercial.
- **Research note (no link, unverified):** Little practical discussion; mostly cited in papers.
- **Links:** [Hugging Face](https://huggingface.co/facebook/webssl-dino300m-full2b-224) · [Paper](https://arxiv.org/abs/2504.01017)
- **Popularity:** 14 Hugging Face likes · 44,061 recent downloads · licence on record: cc-by-nc-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “A 300 million parameter Vision Transformer (ViT) trained with DINOv2 self-supervised learning on web-scale image data without language supervision.” “Web-SSL DINO 300M is a 300 million parameter Vision Transformer model trained using self-supervised learning on 2 billion web images without language supervision.” [source](https://huggingface.co/facebook/webssl-dino300m-full2b-224)

### OpenAI CLIP (ViT-B/32, B/16, L/14)

**neural-model** · by OpenAI · 151M (B/32, both towers) params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, browser · licence: MIT · released 2021-01 · superseded

- **What it does:** The original contrastive image-text model; B/32 is the cheap workhorse behind countless search and aesthetic-predictor pipelines.
- **Good at:** Extremely well supported; foundation of LAION aesthetic heads.
- **Weak at:** Superseded by SigLIP 2 and OpenCLIP checkpoints on quality.
- **What people say:** Commenters on self-hosted photo threads still cite CLIP embeddings as the basis for semantic search.
- **Links:** [Hugging Face](https://huggingface.co/openai/clip-vit-base-patch32) · [Paper](https://arxiv.org/abs/2103.00020)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44426233)
- **Popularity:** 1,054 Hugging Face likes · 16,423,506 recent downloads

## Where to watch

- facebookresearch (dinov2, dinov3, perception_models)
- google/siglip2 and google-deepmind/tips
- apple/ml-mobileclip
- NVlabs/RADIO
- timm release notes
- HF image-feature-extraction pipeline tag
