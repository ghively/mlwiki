# Human parsing and human-centric dense prediction

*Family: [Vision](README.md) · 9 entries · maturity: moving-fast · researched 2026-12-02*

Labels every pixel of a person image with body parts and clothing classes (and, for the largest models, also predicts depth, surface normals, pointmaps, pose and matting for humans).

**Uses:** virtual try-on and fashion segmentation; face and hair region masks for editing; body-part masks for ControlNet / inpainting pipelines; human surface normal and depth for relighting; privacy masking of body regions

## State of play

Two generations coexist. The classic parsers (SCHP, BiSeNet face parsing, SegFormer fine-tunes on ATR/LIP/CelebAMask-HQ) are small, run anywhere and are what most open-source try-on and editing tools still load. Meta's Sapiens family (2024) and Sapiens2 (April 2026, with matting added in May 2026) are much larger foundation models that do segmentation, pose, normals and depth from one backbone; the 0.3-0.4B sizes fit easily on consumer GPUs and the 5B size fits in 16 GB only in bf16. Licences are the main trap: Sapiens v1 weights are CC-BY-NC, Sapiens2 uses a custom Meta licence, the SegFormer fine-tunes inherit NVIDIA's research licence and the face parsers inherit CelebAMask-HQ non-commercial terms. Fashion-specific parsers (FASHN Human Parser) are the newest practical option for clothing classes.

## What's still missing

No permissively licensed (Apache/MIT weights and data) fine-grained clothing parser; every strong open model inherits a research-only dataset or NVIDIA SegFormer licence. Sapiens-class quality is not yet available below about 0.4B parameters with CPU builds.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Cloth-Segmentation U2Net (LiteRT build)](#cloth-segmentation-u2net-litert-build) | neural-model | 0.2 GB | ≤16 GB | phone, cpu | MIT | active |
| [FASHN Human Parser](#fashn-human-parser) | neural-model | 0.5 GB | ≤16 GB | nvidia, cpu | other (NVIDIA SegFormer licence; check before commercial use) | active |
| [PP-HumanSeg (OpenCV Zoo build)](#pp-humanseg-opencv-zoo-build) | neural-model | 0.1 GB | ≤16 GB | cpu, phone, browser | Apache-2.0 | maintained |
| [Sapiens (v1: pose, part segmentation, depth, normal)](#sapiens-v1-pose-part-segmentation-depth-normal) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | CC-BY-NC-4.0 (non-commercial) | maintained |
| [Sapiens2 (seg / pose / normal / pointmap / matting)](#sapiens2-seg--pose--normal--pointmap--matting) | neural-model | 2 GB | ≤16 GB | nvidia | Sapiens2 License (custom Meta licence, not OSI-open) | active |
| [SegFormer-B5 face parsing (jonathandinu)](#segformer-b5-face-parsing-jonathandinu) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, browser | non-commercial research and education only (inherits SegFormer and CelebAMask-HQ terms) | maintained |
| [segformer_b2_clothes](#segformer_b2_clothes) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, browser, apple | other (NVIDIA SegFormer research licence; check before commercial use) | maintained |
| [BiSeNet face parsing (face-parsing.PyTorch)](#bisenet-face-parsing-face-parsingpytorch) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple, phone, browser | MIT code (weights trained on CelebAMask-HQ, whose terms are non-commercial) | stale |
| [SCHP (Self-Correction for Human Parsing)](#schp-self-correction-for-human-parsing) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | MIT | stale |

## Entries

### Cloth-Segmentation U2Net (LiteRT build)

**neural-model** · by litert-community (port of U2Net cloth segmentation) · unknown (U2Net) params · needs about 0.2 GB of memory (estimate) · runs on phone, cpu · licence: MIT · released 2026-07 · active

- **What it does:** A LiteRT conversion of a U2Net clothing segmentation model for on-device use on Android.
- **Good at:** Mobile and edge deployment of a clothes mask without a Python stack.
- **Weak at:** Few classes (upper, lower, full-body style) compared with SegFormer parsers; very small community.
- **Research note (no link, unverified):** Little discussion yet; included because it shows the Google AI Edge route for on-device human parsing.
- **Links:** [Hugging Face](https://huggingface.co/litert-community/Cloth-Segmentation-U2Net-LiteRT)
- **Popularity:** 3 Hugging Face likes · 168 recent downloads · licence on record: mit

### FASHN Human Parser

**neural-model** · by FASHN AI · 64M (SegFormer-B4) params · needs about 0.5 GB of memory (estimate) · runs on nvidia, cpu · licence: other (NVIDIA SegFormer licence; check before commercial use) · released 2026-01 · active

- **What it does:** SegFormer-B4 trained for 18 fashion-oriented classes (face, hair, arms, hands, legs, feet, torso, top, dress, skirt, pants, belt, scarf, bag, hat, glasses, jewellery) at 384x576 input.
- **Good at:** Fashion and virtual try-on masks with finer garment and accessory classes than ATR models; plugs into the transformers pipeline.
- **Weak at:** Tuned for fashion photography framing; the NVIDIA licence restricts commercial use.
- **Research note (no link, unverified):** Quickly picked up (tens of thousands of downloads within months of release) as an upgrade path from segformer_b2_clothes; an ONNX conversion by a third party already exists.
- **Links:** [Hugging Face](https://huggingface.co/fashn-ai/fashn-human-parser)
- **Popularity:** 33 Hugging Face likes · 66,875 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “A SegFormer-B4 model fine-tuned for human parsing with 18 semantic classes, optimized for fashion and virtual try-on applications.” [source](https://huggingface.co/fashn-ai/fashn-human-parser)

### PP-HumanSeg (OpenCV Zoo build)

**neural-model** · by Baidu PaddleSeg / OpenCV · small (Lite variants) params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser · licence: Apache-2.0 · released 2021 · maintained

- **What it does:** Real-time person-versus-background segmentation (not part labels), shipped as an ONNX model in the OpenCV Model Zoo.
- **Good at:** Video-call style background removal on CPU or phone with a tiny model.
- **Weak at:** Binary mask only: no body parts or clothing classes.
- **What people say:** A contributor added an evaluation script for the PP-HumanSeg person-segmentation model in the OpenCV Zoo, adapted from PaddleSeg's validation script.
- **Links:** [Hugging Face](https://huggingface.co/opencv/human_segmentation_pphumanseg) · [Repo](https://github.com/opencv/opencv_zoo)
- **Discussion:** [1](https://github.com/opencv/opencv_zoo/pull/130)
- **Popularity:** 1,156 GitHub stars · 1 Hugging Face likes · licence on record: Apache-2.0

### Sapiens (v1: pose, part segmentation, depth, normal)

**neural-model** · by Meta (FAIR) · 0.3B / 0.6B / 1B / 2B params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: CC-BY-NC-4.0 (non-commercial) · released 2024-08 · maintained

- **What it does:** ECCV 2024 foundation models for human-centric tasks: 2D pose (up to 308 keypoints), 28-part body segmentation, relative depth and surface normals. A Sapiens-Lite install gives inference-only use with torchscript checkpoints.
- **Good at:** High-resolution part segmentation and normals on in-the-wild people; the 0.3B and 0.6B sizes run in real time on a GPU according to the authors.
- **Weak at:** Non-commercial licence; heavy mmcv-based full install; no webcam mode; superseded in the same org by Sapiens2.
- **What people say:** Users report long hangs or hours-long runtimes when the install or CUDA/PyTorch pairing is wrong (a 45 s video taking more than 2 hours on Colab). The maintainer says the 0.3B/0.6B models can run in real time on a GPU but no webcam mode is planned.
- **Links:** [Hugging Face](https://huggingface.co/facebook/sapiens-seg-0.3b) · [Repo](https://github.com/facebookresearch/sapiens) · [Paper](https://arxiv.org/abs/2408.12569)
- **Discussion:** [1](https://github.com/facebookresearch/sapiens/issues/110) · [2](https://github.com/facebookresearch/sapiens/issues/91)
- **Popularity:** 5,446 GitHub stars · 3 Hugging Face likes · 93 recent downloads · licence on record: cc-by-nc-4.0

### Sapiens2 (seg / pose / normal / pointmap / matting)

**neural-model** · by Meta (FAIR) · 0.4B / 0.8B / 1B / 5B params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: Sapiens2 License (custom Meta licence, not OSI-open) · released 2026-04 · active

- **What it does:** Second-generation high-resolution human vision transformers pretrained on about a billion human images, with separate fine-tuned checkpoints for 29-class body-part segmentation, pose, surface normals, pointmaps and (1B) human matting. Input is 1024x768.
- **Good at:** Fine-grained part segmentation of people in the wild, normals and pointmaps, one consistent backbone for several human tasks.
- **Weak at:** Large for a segmentation model (0.4B segmentation checkpoint is 1.6 GB in fp32); no official CPU or mobile builds; custom licence needs reading for commercial use.
- **What people say:** A GitHub user praised the Sapiens2 results but asked when the albedo and 4K downstream checkpoints described in the paper would be released.
- **Links:** [Hugging Face](https://huggingface.co/facebook/sapiens2-seg-0.4b) · [Repo](https://github.com/facebookresearch/sapiens2) · [Paper](https://arxiv.org/abs/2604.21681)
- **Family** (as declared on Hugging Face): fine-tuned from [facebook/sapiens2-pretrain-0.4b](https://huggingface.co/facebook/sapiens2-pretrain-0.4b)
- **Discussion:** [1](https://github.com/facebookresearch/sapiens2/issues/1)
- **Popularity:** 1,051 GitHub stars · 3 Hugging Face likes · 12,708 recent downloads · licence on record: other
- **When to use it, from the project's page** (picked by a model, not rewritten): “Per-pixel body-part segmentation with 29 classes (28 parts + background).” [source](https://huggingface.co/facebook/sapiens2-seg-0.4b)

### SegFormer-B5 face parsing (jonathandinu)

**neural-model** · by Jonathan Dinu (community) · 85M params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: non-commercial research and education only (inherits SegFormer and CelebAMask-HQ terms) · released 2022-07 · maintained

- **What it does:** SegFormer-B5 fine-tuned on CelebAMask-HQ to segment faces into 19 classes: skin, brows, eyes, nose, lips, teeth, hair, ears, neck, clothing, hat, glasses.
- **Good at:** Clean face-region masks for editing, makeup and hair tools; ONNX and transformers.js builds make it usable in a browser.
- **Weak at:** Non-commercial licence; trained on celebrity-style portrait crops so profile or occluded faces degrade.
- **Research note (no link, unverified):** Heavily used (over 130k downloads) as a drop-in face parser in image pipelines; the card is explicit about the non-commercial restriction.
- **Links:** [Hugging Face](https://huggingface.co/jonathandinu/face-parsing)
- **Popularity:** 230 Hugging Face likes · 138,516 recent downloads

### segformer_b2_clothes

**neural-model** · by Matt Mdjaga (community) · 27M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, browser, apple · licence: other (NVIDIA SegFormer research licence; check before commercial use) · released 2022-11 · maintained

- **What it does:** SegFormer-B2 fine-tuned on the ATR dataset to label clothing items and body parts (hair, face, upper clothes, pants, shoes, bag and so on). Has ONNX and transformers.js builds.
- **Good at:** Quick clothes masks with a tiny model; by far the most downloaded human-parsing model on the Hub (hundreds of thousands of downloads).
- **Weak at:** ATR labels are coarse (no fine garment types), single-person framing works best, licence inherits NVIDIA's non-commercial terms.
- **Research note (no link, unverified):** Widely reused as the default clothes segmenter in ComfyUI and try-on workflows; people treat it as good enough but not precise at edges.
- **Links:** [Hugging Face](https://huggingface.co/mattmdjaga/segformer_b2_clothes) · [Repo](https://github.com/mattmdjaga/segformer_b2_clothes)
- **Popularity:** 40 GitHub stars · 516 Hugging Face likes · 381,479 recent downloads · licence on record: other
- **When to use it, from the project's page** (picked by a model, not rewritten): “SegFormer model fine-tuned on ATR dataset for clothes segmentation but can also be used for human segmentation.” [source](https://huggingface.co/mattmdjaga/segformer_b2_clothes)

### BiSeNet face parsing (face-parsing.PyTorch)

**neural-model** · by zllrunning (community) · 13M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, browser · licence: MIT code (weights trained on CelebAMask-HQ, whose terms are non-commercial) · released 2019 · stale

- **What it does:** A BiSeNet face parser with 19 classes (same label set as CelebAMask-HQ). The workhorse behind many face-swap, face-restoration and beauty tools.
- **Good at:** Very fast and small; ports exist for CoreML, LiteRT, MLX and ONNX, and it is bundled in libraries such as UniFace.
- **Weak at:** Low-resolution mask output (512 px), old code, dataset licence is not commercial-friendly.
- **What people say:** Issues are mostly how to produce binary masks and how to cite it; its long life comes from being copied into other projects rather than from active development.
- **Links:** [Hugging Face](https://huggingface.co/mlx-community/face-parsing-bisenet-bf16) · [Repo](https://github.com/zllrunning/face-parsing.PyTorch)
- **Family** (as declared on Hugging Face): fine-tuned from [MuseTalk 1.5](../generation-video-music-sound/lip-sync.md#musetalk-15)
- **Discussion:** [1](https://github.com/zllrunning/face-parsing.PyTorch/issues/23)
- **Popularity:** 2,596 GitHub stars · 82 recent downloads · licence on record: mit

### SCHP (Self-Correction for Human Parsing)

**neural-model** · by Peike Li et al. (academic) · ~67M (ResNet-101) params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2019 · stale

- **What it does:** Out-of-the-box human parsing with checkpoints for LIP (20 classes), ATR (18) and Pascal-Person-Part (7), using self-correction training to clean noisy labels.
- **Good at:** Reliable clothing and body-part labels for single people; the de facto reference parser in many virtual try-on repos.
- **Weak at:** Last code push 2024-08, old CUDA-extension install, CPU path needs patching; weaker than SegFormer-class models on unusual poses.
- **What people say:** Issues are dominated by install problems (ninja / CUDA extension, running on CPU). Community ports (for example a pip-friendly SCHP on the Hub under MIT) exist because the original setup is awkward.
- **Links:** [Hugging Face](https://huggingface.co/pirocheto/schp-lip-20) · [Repo](https://github.com/GoGoDuck912/Self-Correction-Human-Parsing) · [Paper](https://arxiv.org/abs/1910.09777)
- **Discussion:** [1](https://github.com/GoGoDuck912/Self-Correction-Human-Parsing/issues/76) · [2](https://github.com/GoGoDuck912/Self-Correction-Human-Parsing/issues/56)
- **Popularity:** 1,268 GitHub stars · 5 Hugging Face likes · 554 recent downloads · licence on record: mit

## Where to watch

- facebookresearch/sapiens2 and sapiens on GitHub
- Hugging Face org facebook (sapiens2-* checkpoints)
- fashn-ai on Hugging Face
- litert-community and onnx-community conversions
- ComfyUI try-on and segmentation node packs
- r/StableDiffusion and r/comfyui for clothes-mask workflows
