# Semantic and panoptic segmentation

*Family: [Vision](README.md) · 27 entries · maturity: mature · researched 2026-12-02*

Labels every pixel of an image with a class (road, sky, person) and, for panoptic models, also separates individual objects of countable classes.

**Uses:** Self-driving and robotics research; Land cover and scene parsing; Photo editing masks by class; Fine-tuning for custom classes (defects, crops, clothing)

## State of play

The classic closed-vocabulary field is mature and mostly lives in libraries (Hugging Face transformers, segmentation_models.pytorch, PaddleSeg, Detectron2) rather than in new flagship checkpoints. SegFormer remains by far the most downloaded small checkpoint family because b0 is about four million parameters and is the usual fine-tuning base, but its NVIDIA licence is non-commercial. Mask2Former and OneFormer are the mainstream universal (semantic plus instance plus panoptic) models and their original repos are now dormant or archived. The newest thread is plain-ViT models: EoMT (CVPR 2025) shows that a ViT with query tokens needs no decoder, and it now supports DINOv3 backbones, with PMT and VidEoMT follow-ups for frozen encoders and video. Open-vocabulary segmentation (CLIPSeg, CAT-Seg) works for ad-hoc concepts but is not accurate enough for production labelling; promptable models such as SAM 3 sit in a different catalog category. Classical methods (random-forest pixel classifiers in ilastik, watershed, GrabCut, superpixels) are still the pragmatic answer when you have ten labelled images and no GPU. Beyond the generic models, most downloaded segmenters are narrow fine-tunes (clothes, faces, anime) and instance-segmentation heads on detectors (RF-DETR Seg, Ultralytics YOLO-seg). Mobile-class research (TopFormer, EfficientViT-Seg) is frozen: both repos stopped receiving updates.

## What's still missing

No permissively licensed small general-purpose panoptic model with a recent checkpoint refresh; mobile-class models (TopFormer, EfficientViT-Seg) are unmaintained. Training-free DINO-feature segmentation is still only lightly covered.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [BiSeNet / BiSeNetV2 (CoinCheung implementation)](#bisenet--bisenetv2-coincheung-implementation) | neural-model | 0.3 GB | ≤16 GB | nvidia, cpu, phone | MIT | maintained |
| [Core ML DETR semantic segmentation](#core-ml-detr-semantic-segmentation) | neural-model | 0.3 GB | ≤16 GB | apple, phone | Apache-2.0 | maintained |
| [Detectron2 (Mask2Former / Panoptic FPN host)](#detectron2-mask2former--panoptic-fpn-host) | library | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [DINOv3 backbones with segmentation heads](#dinov3-backbones-with-segmentation-heads) | neural-model | 1.5 GB | ≤16 GB | nvidia, apple, cpu | DINOv3 License (custom; read before commercial use) | active |
| [EoMT (Encoder-only Mask Transformer)](#eomt-encoder-only-mask-transformer) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | MIT | active |
| [Face parsing (BiSeNet, yakhyo and zllrunning ports)](#face-parsing-bisenet-yakhyo-and-zllrunning-ports) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, phone | MIT | maintained |
| [ilastik](#ilastik) | tool-app | 1 GB | ≤16 GB | cpu | GPL (free, open source) | active |
| [MediaPipe Image Segmenter](#mediapipe-image-segmenter) | library | 0.1 GB | ≤16 GB | phone, browser, cpu, mcu | Apache-2.0 | active |
| [OpenCV GrabCut and watershed](#opencv-grabcut-and-watershed) | classical-method | 0.1 GB | ≤16 GB | cpu, phone, browser, mcu | Apache-2.0 | active |
| [PaddleSeg (PP-LiteSeg, PP-MobileSeg, PP-HumanSeg)](#paddleseg-pp-liteseg-pp-mobileseg-pp-humanseg) | library | 0.3 GB | ≤16 GB | cpu, nvidia, phone, npu | Apache-2.0 | maintained |
| [PIDNet](#pidnet) | neural-model | 0.4 GB | ≤16 GB | nvidia, cpu, phone | MIT | maintained |
| [RF-DETR Seg](#rf-detr-seg) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [scikit-image segmentation (watershed, SLIC, Felzenszwalb, random walker)](#scikit-image-segmentation-watershed-slic-felzenszwalb-random-walker) | classical-method | 0.1 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [SegFormer](#segformer) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser | NVIDIA Source Code License (non-commercial); Hugging Face cards say 'other' | maintained |
| [SegFormer clothes and face-parsing fine-tunes](#segformer-clothes-and-face-parsing-fine-tunes) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, browser | mattmdjaga: card says other; jonathandinu: not stated | maintained |
| [segmentation_models.pytorch](#segmentation_modelspytorch) | library | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | active |
| [Ultralytics YOLO segmentation (YOLO11 / YOLO26 -seg)](#ultralytics-yolo-segmentation-yolo11--yolo26--seg) | library | 0.3 GB | ≤16 GB | cpu, nvidia, apple, phone, npu | AGPL-3.0 (paid enterprise licence for closed-source use) | active |
| [CAT-Seg](#cat-seg) | neural-model | 3 GB | ≤16 GB | nvidia | MIT | stale |
| [CLIPSeg](#clipseg) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia, apple, amd | Apache-2.0 | stale |
| [DDRNet](#ddrnet) | neural-model | 0.4 GB | ≤16 GB | nvidia, cpu, phone | MIT | stale |
| [DeepLabV3+ (PyTorch port)](#deeplabv3-pytorch-port) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, phone | MIT | stale |
| [EfficientViT-Seg](#efficientvit-seg) | neural-model | 0.5 GB | ≤16 GB | nvidia, cpu, phone | Apache-2.0 (repo licence; check each checkpoint card) | stale |
| [Mask2Former](#mask2former) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, amd | MIT (code, repo archived); Hugging Face checkpoint cards say 'other' | stale |
| [MMSegmentation](#mmsegmentation) | library | 1 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | stale |
| [OneFormer](#oneformer) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, amd | MIT | stale |
| [Self-Correction Human Parsing (SCHP)](#self-correction-human-parsing-schp) | neural-model | 0.5 GB | ≤16 GB | nvidia, cpu | MIT | stale |
| [TopFormer](#topformer) | neural-model | 0.2 GB | ≤16 GB | nvidia, cpu, phone | repo licence not recognised by GitHub; check the repo before commercial use | stale |

## Entries

### BiSeNet / BiSeNetV2 (CoinCheung implementation)

**neural-model** · by community · about 3M-13M params · needs about 0.3 GB of memory (estimate) · runs on nvidia, cpu, phone · licence: MIT · released 2020 · maintained

- **What it does:** Two-path real-time segmentation networks with ready training code and deployment recipes (TensorRT, ncnn, OpenVINO, ONNX).
- **Good at:** Small, fast, and easy to deploy on constrained devices; actively maintained community repo.
- **Weak at:** Lower accuracy than transformer models; community implementation rather than the original paper code.
- **What people say:** Users report reproducing BiSeNetV2 on Cityscapes with mixed results: one matched or beat the paper's number without pretrained weights, while another reproduction fell short of the paper. Others hit errors training with tools/train_amp.py and on custom datasets, and report questions about the OpenVINO output dimensions.
- **Links:** [Repo](https://github.com/CoinCheung/BiSeNet)
- **Discussion:** [1](https://github.com/CoinCheung/BiSeNet/issues/173) · [2](https://github.com/CoinCheung/BiSeNet/issues/52) · [3](https://github.com/CoinCheung/BiSeNet/issues/313) · [4](https://github.com/CoinCheung/BiSeNet/issues/212) · [5](https://github.com/CoinCheung/BiSeNet/issues/210)
- **Popularity:** 1,648 GitHub stars · licence on record: MIT

### Core ML DETR semantic segmentation

**neural-model** · by Apple · about 43M (DETR ResNet-50) params · needs about 0.3 GB of memory (estimate) · runs on apple, phone · licence: Apache-2.0 · released 2024-05 · maintained

- **What it does:** Apple-converted DETR-ResNet50 semantic segmentation packaged as a Core ML model.
- **Good at:** Direct drop-in for iOS and macOS apps using the Neural Engine.
- **Weak at:** Single fixed model; older architecture.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/apple/coreml-detr-semantic-segmentation)
- **Popularity:** 35 Hugging Face likes · 877 recent downloads · licence on record: apache-2.0

### Detectron2 (Mask2Former / Panoptic FPN host)

**library** · by Meta FAIR · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2019-10 · maintained

- **What it does:** Detection and segmentation platform that hosts Panoptic FPN, Mask2Former, Panoptic-DeepLab and MaskDINO-style research code.
- **Good at:** Mature, well-documented panoptic training pipeline.
- **Weak at:** Heavy install and aging code; new research is moving to transformers-native or plain-ViT repos.
- **Research note (no link, unverified):** Repo still receives commits in 2026.
- **Links:** [Repo](https://github.com/facebookresearch/detectron2)
- **Popularity:** 35,016 GitHub stars · licence on record: Apache-2.0

### DINOv3 backbones with segmentation heads

**neural-model** · by Meta FAIR · ViT-S to ViT-L distilled (21M-300M); the 7B teacher does not fit params · needs about 1.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: DINOv3 License (custom; read before commercial use) · released 2025-08 · active

- **What it does:** Self-supervised image features whose frozen patch tokens give strong dense predictions; the repo ships a linear segmentation recipe, a foreground-segmentation notebook and a training-free segmentation tracking notebook.
- **Good at:** Very good frozen features: a linear head trained on a few images gives usable semantic masks; distilled small models are practical.
- **Weak at:** The released ADE20K Mask2Former segmentor sits on the 7B backbone, which does not fit in 16 GB; custom licence.
- **What people say:** Users are trying to use DINOv3 as a backbone for Mask2Former and detectors. The default forward returns only the CLS token, so dense feature maps need extra work, and people ask for detection examples and self-supervised fine-tuning on custom data.
- **Links:** [Repo](https://github.com/facebookresearch/dinov3)
- **Discussion:** [1](https://github.com/facebookresearch/dinov3/issues/112) · [2](https://github.com/facebookresearch/dinov3/issues/83) · [3](https://github.com/facebookresearch/dinov3/issues/23) · [4](https://github.com/facebookresearch/dinov3/issues/25)
- **Popularity:** 11,851 GitHub stars

### EoMT (Encoder-only Mask Transformer)

**neural-model** · by TU Eindhoven / RWTH Aachen / Polytechnic of Turin · ViT-S/B/L/g; L is 317M params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2025-03 · active

- **What it does:** Segmentation with a plain Vision Transformer only: queries are fed as extra tokens, so no adapter or pixel decoder is needed; supports DINOv2 and DINOv3 backbones for semantic, instance and panoptic output.
- **Good at:** Much faster than Mask2Former-style models at similar quality; simple architecture; actively extended (PMT for frozen encoders, VidEoMT for video); transformers integration for DINOv2 versions.
- **Weak at:** Needs a large pre-trained ViT and fairly long training; DINOv3 backbones carry the DINOv3 licence; validation at high resolution can run out of memory on 24 GB cards.
- **What people say:** Users in the issue tracker ask for Hugging Face checkpoints (since added) and report out-of-memory during validation on a 4090; the maintainer's advice is a smaller model or lower resolution.
- **Links:** [Hugging Face](https://huggingface.co/tue-mps/coco_panoptic_eomt_large_640) · [Repo](https://github.com/tue-mps/eomt) · [Paper](https://arxiv.org/abs/2503.19108)
- **Discussion:** [1](https://github.com/tue-mps/eomt/issues/12)
- **Popularity:** 661 GitHub stars · 14 Hugging Face likes · 33,473 recent downloads · licence on record: mit

### Face parsing (BiSeNet, yakhyo and zllrunning ports)

**neural-model** · by community · about 13M params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: MIT · released 2019 · maintained

- **What it does:** BiSeNet trained on CelebAMask-HQ to label 19 face regions; ONNX-ready ports are maintained.
- **Good at:** Real-time and tiny; widely embedded in face swap, restoration and makeup tools.
- **Weak at:** CelebAMask-HQ training data has research-only terms; frontal faces only.
- **What people say:** A GitHub user asks how to pull the light-blue face region out of the parser's colour-coded output.
- **Links:** [Repo](https://github.com/yakhyo/face-parsing)
- **Discussion:** [1](https://github.com/yakhyo/face-parsing/issues/10)
- **Popularity:** 340 GitHub stars · licence on record: MIT

### ilastik

**tool-app** · by ilastik team (EMBL/HCI) · n/a (random forest) params · needs about 1 GB of memory (estimate) · runs on cpu · licence: GPL (free, open source) · released 2011 · active

- **What it does:** Interactive pixel-classification app: you paint a few brush strokes and a random forest on hand-crafted filters labels the rest of the image or volume.
- **Good at:** Works with a handful of labels, no GPU, great for microscopy and odd domains where no pre-trained model exists.
- **Weak at:** Hand-crafted features cap accuracy on complex natural scenes; GUI-centred, not a library for pipelines.
- **Research note (no link, unverified):** The repo is committed to on the day of research, so it is clearly still maintained.
- **Links:** [Repo](https://github.com/ilastik/ilastik)
- **Popularity:** 421 GitHub stars

### MediaPipe Image Segmenter

**library** · by Google · about 1M-6M models params · needs about 0.1 GB of memory (estimate) · runs on phone, browser, cpu, mcu · licence: Apache-2.0 · released 2019 · active

- **What it does:** On-device segmentation task with small bundled models (selfie, hair, multi-class) for Android, iOS, web and Python.
- **Good at:** Runs at video rate on phones and in the browser; zero-setup SDK.
- **Weak at:** Few classes; not meant for scene-parsing accuracy; Google-defined model set.
- **Research note (no link, unverified):** The repo is one of the most active in this catalog (commits on the day of research).
- **Links:** [Repo](https://github.com/google-ai-edge/mediapipe)
- **Popularity:** 37,998 GitHub stars · licence on record: Apache-2.0

### OpenCV GrabCut and watershed

**classical-method** · by OpenCV · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser, mcu · licence: Apache-2.0 · released 2000 · active

- **What it does:** Classic box-or-scribble guided foreground extraction (GrabCut) and marker-based watershed implemented in the standard CV library.
- **Good at:** Everywhere, tiny, and still a sensible baseline for clean backgrounds.
- **Weak at:** Needs user hints; breaks on cluttered scenes.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/opencv/opencv)
- **Popularity:** 91,819 GitHub stars · licence on record: Apache-2.0

### PaddleSeg (PP-LiteSeg, PP-MobileSeg, PP-HumanSeg)

**library** · by Baidu PaddlePaddle · from about 1M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, phone, npu · licence: Apache-2.0 · released 2019 · maintained

- **What it does:** Segmentation toolkit and model zoo with lightweight real-time networks, human-segmentation models and export to Paddle Lite and ONNX.
- **Good at:** Mobile and edge deployment, big zoo with permissive licence, strong in China-region toolchains.
- **Weak at:** Paddle framework is less common in Western stacks; fewer English community write-ups.
- **What people say:** One thread reports a 'Target out of upper bound' error when training on custom data, though the bundled data works, and attributes it to the custom data's format.
- **Links:** [Repo](https://github.com/PaddlePaddle/PaddleSeg)
- **Discussion:** [1](https://stackoverflow.com/questions/72418877)
- **Popularity:** 9,419 GitHub stars · licence on record: Apache-2.0

### PIDNet

**neural-model** · by academic (Xu et al.) · about 7M-37M (S/M/L) params · needs about 0.4 GB of memory (estimate) · runs on nvidia, cpu, phone · licence: MIT · released 2022-06 · maintained

- **What it does:** Three-branch real-time network (detail, context, boundary) for street-scene semantic segmentation on Cityscapes and CamVid.
- **Good at:** Real-time frame rates on embedded GPUs; small and simple to export.
- **Weak at:** Road-scene classes only unless retrained; no panoptic output.
- **What people say:** A GitHub user asks how to display the segmentation images produced by test.py after training, and how to save them.
- **Links:** [Repo](https://github.com/XuJiacong/PIDNet)
- **Discussion:** [1](https://github.com/XuJiacong/PIDNet/issues/79)
- **Popularity:** 861 GitHub stars · licence on record: MIT
- **When to use it, from the project's page** (picked by a model, not rewritten): “Towards Real-time Applications: PIDNet could be directly used for the real-time applications, such as autonomous vehicle and medical imaging.” [source](https://github.com/XuJiacong/PIDNet)

### RF-DETR Seg

**neural-model** · by Roboflow · several sizes (nano to large); exact counts not read params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2025 · active

- **What it does:** Instance segmentation variants of the RF-DETR real-time detector, in the same repo with a DINOv2 backbone and ONNX/TensorRT export.
- **Good at:** Permissive licence, actively committed to on the day of research, easy fine-tuning on custom datasets.
- **Weak at:** Instance masks for countable objects, not full-scene semantic labelling; footprint and parameter counts not verified here.
- **What people say:** Users note that the Apache 2.0 variants can be configured above 800x800, and that the largest 2XL variant uses a PML 1.0 license and a different backbone rather than a different resolution. One argues that downscaling hurts recall for odd-shaped objects, and a pull request adds Albumentations augmentation wrappers.
- **Links:** [Repo](https://github.com/roboflow/rf-detr)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48663168) · [2](https://news.ycombinator.com/item?id=48645898) · [3](https://github.com/roboflow/rf-detr/pull/263)
- **Popularity:** 10,223 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45988930) · [2](https://github.com/roboflow/rf-detr/pull/539)

### scikit-image segmentation (watershed, SLIC, Felzenszwalb, random walker)

**classical-method** · by scikit-image community · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2009 · active

- **What it does:** Classical algorithms that cut an image into regions or superpixels using colour and edge statistics, no training.
- **Good at:** Instant, deterministic, no model download; good for pre-segmentation and label propagation.
- **Weak at:** Does not know what objects are; fails on texture and lighting changes.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/scikit-image/scikit-image)
- **Popularity:** 6,645 GitHub stars

### SegFormer

**neural-model** · by NVIDIA · 3.7M (b0) to 82M (b5) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser · licence: NVIDIA Source Code License (non-commercial); Hugging Face cards say 'other' · released 2021-05 · maintained

- **What it does:** Hierarchical transformer encoder with a light all-MLP decoder that outputs a per-pixel class map; checkpoints exist for ADE20K, Cityscapes and many community fine-tunes.
- **Good at:** Tiny b0/b1 sizes that run on CPU or in the browser; the default starting point for fine-tuning on your own classes; huge ecosystem of community checkpoints (clothes, faces, aerial).
- **Weak at:** Non-commercial licence on the NVIDIA originals; no instance separation; fixed class list unless retrained.
- **What people say:** Users share tutorials for training SegFormer on custom data with PyTorch Lightning and have asked for a port to Hugging Face Transformers.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/segformer-b0-finetuned-ade-512-512) · [Repo](https://github.com/NVlabs/SegFormer) · [Paper](https://arxiv.org/abs/2105.15203)
- **Discussion:** [1](https://news.ycombinator.com/item?id=32194078) · [2](https://github.com/NVlabs/SegFormer/issues/20)
- **Popularity:** 3,726 GitHub stars · 207 Hugging Face likes · 272,786 recent downloads · licence on record: other
- **When to use it, from the project's page** (picked by a model, not rewritten): “You can use the raw model for semantic segmentation.” [source](https://huggingface.co/nvidia/segformer-b0-finetuned-ade-512-512)

### SegFormer clothes and face-parsing fine-tunes

**neural-model** · by community (mattmdjaga, jonathandinu) · 27M (b2 clothes); 85M (face parsing) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: mattmdjaga: card says other; jonathandinu: not stated · released 2022-11 · maintained

- **What it does:** Community SegFormer fine-tunes that label garment parts and face regions (skin, hair, eyes, lips), the common first step in try-on and portrait-editing pipelines.
- **Good at:** Tiny, CPU-friendly and used by hundreds of thousands of downloads.
- **Weak at:** Licences are unclear on the cards; fixed small label sets; trained on limited datasets.
- **Research note (no link, unverified):** The Hub shows the clothes model at over 300k downloads and 500 likes, the face-parsing model at over 130k downloads.
- **Links:** [Hugging Face](https://huggingface.co/mattmdjaga/segformer_b2_clothes)
- **Popularity:** 516 Hugging Face likes · 381,479 recent downloads · licence on record: other

### segmentation_models.pytorch

**library** · by community (qubvel-org) · n/a (hundreds of encoder choices) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2019 · active

- **What it does:** PyTorch library that pairs decoders (U-Net, FPN, DeepLabV3+, UPerNet, Segformer-style) with 500+ pre-trained encoders for custom semantic segmentation.
- **Good at:** The quickest way to train a custom segmentation model on your own masks; active releases; good ONNX export.
- **Weak at:** Ships architectures, not ready general-purpose checkpoints; you supply the labelled data.
- **Research note (no link, unverified):** Repo is actively committed (late November 2026) and widely used in Kaggle-style pipelines.
- **Links:** [Repo](https://github.com/qubvel-org/segmentation_models.pytorch)
- **Popularity:** 11,822 GitHub stars · licence on record: MIT

### Ultralytics YOLO segmentation (YOLO11 / YOLO26 -seg)

**library** · by Ultralytics · from about 3M (nano) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, npu · licence: AGPL-3.0 (paid enterprise licence for closed-source use) · released 2023 · active

- **What it does:** Instance segmentation heads on the YOLO detectors with the most polished train/export workflow (ONNX, TensorRT, Core ML, TFLite, NCNN, OpenVINO).
- **Good at:** Fast and easy to train on a few hundred labelled images and to deploy almost anywhere.
- **Weak at:** AGPL is a trap for closed products; instance masks only, not stuff classes.
- **Research note (no link, unverified):** The repo is the most-starred project in this section and receives commits daily.
- **Links:** [Repo](https://github.com/ultralytics/ultralytics)
- **Popularity:** 63,976 GitHub stars · licence on record: AGPL-3.0

### CAT-Seg

**neural-model** · by KAIST CVLab · about 0.15B-0.5B (CLIP ViT-B/L based) params · needs about 3 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2023-03 · stale

- **What it does:** Open-vocabulary semantic segmentation through cost aggregation over CLIP image-text similarity.
- **Good at:** Segments by arbitrary class names without per-class training and gives dense class maps (not just one mask).
- **Weak at:** Repo inactive since April 2024; heavy research stack.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/cvlab-kaist/CAT-Seg)
- **Popularity:** 399 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “We introduce cost aggregation to open-vocabulary semantic segmentation, which jointly aggregates both image and text modalities within the matching cost.” [source](https://github.com/cvlab-kaist/CAT-Seg)

### CLIPSeg

**neural-model** · by University of Gottingen (CIDAS) · 150M params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: Apache-2.0 · released 2021-12 · stale

- **What it does:** Produces a binary mask for any text phrase or example image by adding a small decoder on top of CLIP.
- **Good at:** Zero-shot masks for arbitrary words with no training; very easy to use from transformers; extremely widely embedded in inpainting pipelines.
- **Weak at:** Coarse, low-resolution masks; unreliable on small objects and abstract phrases. The original repo has not been pushed since January 2024; use the transformers port.
- **Research note (no link, unverified):** The Hub shows well over a hundred million downloads, so it is probably the most-deployed open-vocabulary mask generator, mainly as a quick text-to-mask step inside larger workflows.
- **Links:** [Hugging Face](https://huggingface.co/CIDAS/clipseg-rd64-refined) · [Repo](https://github.com/timojl/clipseg) · [Paper](https://arxiv.org/abs/2112.10003)
- **Popularity:** 1,338 GitHub stars · 141 Hugging Face likes · 310,390 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “This model is intended for zero-shot and one-shot image segmentation.” [source](https://huggingface.co/CIDAS/clipseg-rd64-refined)

### DDRNet

**neural-model** · by academic (Hong et al.) · about 6M-40M params · needs about 0.4 GB of memory (estimate) · runs on nvidia, cpu, phone · licence: MIT · released 2021-01 · stale

- **What it does:** Deep dual-resolution network aimed at real-time Cityscapes/CamVid segmentation.
- **Good at:** Fast on edge hardware; still used as a baseline in embedded pipelines.
- **Weak at:** Superseded by PIDNet and plain-ViT models; repo inactive since 2023.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/ydhongHIT/DDRNet)
- **Popularity:** 493 GitHub stars · licence on record: MIT

### DeepLabV3+ (PyTorch port)

**neural-model** · by community (VainF) · about 6M-60M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: MIT · released 2018 · stale

- **What it does:** Pretrained DeepLabV3 and V3+ with ResNet and MobileNet backbones for Pascal VOC and Cityscapes.
- **Good at:** Simple baseline that runs on a CPU; MobileNet variant is phone-sized.
- **Weak at:** Dated accuracy; repo untouched since 2022.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/VainF/DeepLabV3Plus-Pytorch)
- **Popularity:** 2,712 GitHub stars · licence on record: MIT

### EfficientViT-Seg

**neural-model** · by MIT HAN Lab · from about 5M (B0) to about 50M (L2) params · needs about 0.5 GB of memory (estimate) · runs on nvidia, cpu, phone · licence: Apache-2.0 (repo licence; check each checkpoint card) · released 2022-05 · stale

- **What it does:** Lightweight ReLU-linear-attention segmentation backbone with pretrained Cityscapes and ADE20K models and export scripts.
- **Good at:** Built for speed on GPUs and edge devices; the same family also gave EfficientViT-SAM.
- **Weak at:** The authors announced in September 2025 they no longer maintain the codebase and moved work to DC-Gen; closed class lists.
- **Research note (no link, unverified):** The repo README itself says the codebase is no longer maintained, so expect to pin old dependencies.
- **Links:** [Repo](https://github.com/mit-han-lab/efficientvit) · [Paper](https://arxiv.org/abs/2205.14756)
- **Popularity:** 3,380 GitHub stars · licence on record: Apache-2.0

### Mask2Former

**neural-model** · by Meta FAIR · 47M (Swin-T) to 216M (Swin-L) params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, amd · licence: MIT (code, repo archived); Hugging Face checkpoint cards say 'other' · released 2021-12 · stale

- **What it does:** Masked-attention mask transformer that handles semantic, instance and panoptic segmentation with one architecture; the long-time reference universal segmenter.
- **Good at:** Panoptic output on COCO, ADE20K, Cityscapes and Mapillary Vistas with ready checkpoints in transformers; strong accuracy for its size.
- **Weak at:** Repo was archived in 2024; heavier and slower than EoMT-style plain-ViT models; training needs the Detectron2 stack.
- **Research note (no link, unverified):** It is still among the most downloaded segmentation checkpoints on the Hub (the Mapillary and ADE variants have hundreds of thousands of downloads) because transformers ships it, even though the source repo is archived.
- **Links:** [Hugging Face](https://huggingface.co/facebook/mask2former-swin-tiny-coco-instance) · [Repo](https://github.com/facebookresearch/Mask2Former) · [Paper](https://arxiv.org/abs/2112.01527)
- **Popularity:** 3,411 GitHub stars · 19 Hugging Face likes · 203,064 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “Mask2Former addresses instance, semantic and panoptic segmentation with the same paradigm: by predicting a set of masks and corresponding labels.” [source](https://huggingface.co/facebook/mask2former-swin-tiny-coco-instance)

### MMSegmentation

**library** · by OpenMMLab · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2020 · stale

- **What it does:** Large benchmark toolbox with dozens of segmentation architectures (UperNet, DeepLabV3+, SegFormer, PIDNet and more) and config-driven training.
- **Good at:** Reproducible reference implementations and a big zoo of configs.
- **Weak at:** Last pushed in August 2024; tied to the OpenMMLab dependency stack that is awkward to install on new CUDA versions.
- **Research note (no link, unverified):** Repo activity has stopped, so expect to pin old PyTorch versions.
- **Links:** [Repo](https://github.com/open-mmlab/mmsegmentation)
- **Popularity:** 9,989 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “MMSegmentation is an open source semantic segmentation toolbox based on PyTorch.” [source](https://github.com/open-mmlab/mmsegmentation)

### OneFormer

**neural-model** · by SHI Labs · about 0.2-0.3B (Swin-L/DiNAT-L) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd · licence: MIT · released 2022-11 · stale

- **What it does:** One model trained once that switches between semantic, instance and panoptic output through a text task token.
- **Good at:** Single checkpoint covers all three tasks on ADE20K, Cityscapes and COCO; permissive MIT licence.
- **Weak at:** Large backbones only in the official release; last repo activity in late 2024.
- **Research note (no link, unverified):** Many Hugging Face Spaces (room painters, interior tools, tree-canopy demos) build on the ADE20K Swin-L checkpoint, which suggests it is the go-to for scene-parsing demos.
- **Links:** [Hugging Face](https://huggingface.co/shi-labs/oneformer_ade20k_swin_large) · [Repo](https://github.com/SHI-Labs/OneFormer) · [Paper](https://arxiv.org/abs/2211.06220)
- **Popularity:** 1,746 GitHub stars · 39 Hugging Face likes · 64,662 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “OneFormer is the first multi-task universal image segmentation framework.” [source](https://huggingface.co/shi-labs/oneformer_ade20k_swin_large)

### Self-Correction Human Parsing (SCHP)

**neural-model** · by academic (Li et al.) · about 60M params · needs about 0.5 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2019 · stale

- **What it does:** Human body-part and clothing parsing network pretrained on LIP, ATR and Pascal-Person-Part.
- **Good at:** Standard parser behind many virtual try-on datasets.
- **Weak at:** Repo untouched since August 2024; trained on older datasets.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/GoGoDuck912/Self-Correction-Human-Parsing)
- **Popularity:** 1,268 GitHub stars · licence on record: MIT

### TopFormer

**neural-model** · by HUST / Tencent · about 5M-14M params · needs about 0.2 GB of memory (estimate) · runs on nvidia, cpu, phone · licence: repo licence not recognised by GitHub; check the repo before commercial use · released 2022-04 · stale

- **What it does:** Token pyramid transformer designed for mobile semantic segmentation on ADE20K, Cityscapes and similar sets.
- **Good at:** Mobile-class size and a clean MMSegmentation-based training recipe.
- **Weak at:** Repo untouched since October 2022; ImageNet pretraining code was never released; ncnn/TNN deployment questions went unanswered.
- **What people say:** Issue tracker threads ask for the ImageNet pretraining code and for help running the TNN mobile export; the authors have not been active since 2022.
- **Links:** [Repo](https://github.com/hustvl/TopFormer) · [Paper](https://arxiv.org/abs/2204.05525)
- **Discussion:** [1](https://github.com/hustvl/TopFormer/issues/32) · [2](https://github.com/hustvl/TopFormer/issues/24)
- **Popularity:** 407 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “The proposed TopFormer takes Tokens from various scales as input to produce scale-aware semantic features, which are then injected into the corresponding tokens to augment the representation.” [source](https://github.com/hustvl/TopFormer)

## Where to watch

- huggingface.co/tue-mps
- github.com/tue-mps (EoMT, PMT, VidEoMT)
- facebookresearch/dinov3
- nvidia and shi-labs orgs on Hugging Face
- r/computervision
- Papers With Code semantic segmentation tracker
