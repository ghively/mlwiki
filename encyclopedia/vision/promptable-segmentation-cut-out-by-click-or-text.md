# Promptable segmentation (cut out by click or text)

*Family: [Vision](README.md) · 21 entries · maturity: moving-fast · researched 2026-12-10*

Produce the exact pixel mask of an object you point at with a click or box, name in text, or describe with an example.

**Uses:** Photo and video cut-outs and rotoscoping; Annotation and auto-labelling of segmentation datasets; Masks for inpainting, texturing and compositing; Object tracking in video by mask; Robotics and AR object selection

## State of play

Meta's SAM family sets the bar: SAM (2023, clicks and boxes), SAM 2.1 (2024, video memory), SAM 3 (Nov 2025, text and exemplar concept prompts that find every instance) and SAM 3.1 (Mar 2026, Object Multiplex for fast multi-object tracking). SAM 3 is about 850M parameters under a custom, gated SAM Licence, so most 'small' work is distillation: EdgeTAM (13.9M, phones), EfficientSAM3 (RepViT/TinyViT/EfficientViT students), SAM3-LiteText (88% smaller text encoder), MobileSAM, EfficientSAM, and ONNX/MLX/GGUF ports. Language-driven segmentation also comes from VLMs with mask decoders: Sa2VA, Xiaomi-Lens-0 (Qwen3.5-4B based), WeVisOne-VL, with LISA as the older reasoning-segmentation reference. Practitioners say SAM 2 remains the workhorse for on-device click segmentation and SAM 3 is the step change for text prompts and auto-labelling; the pain points are VRAM on video, missing official ONNX/TensorRT, and SAM-licence gating. Classical GrabCut, watershed and superpixel methods remain handy with no GPU.

## What's still missing

An officially supported SAM 3 export (ONNX/TensorRT/CoreML) and a SAM 3-class text-prompt model under a standard OSI licence at phone size; EdgeTAM-class models do not take text prompts.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [EdgeTAM](#edgetam) | neural-model | 0.5 GB | ≤16 GB | phone, apple, nvidia, cpu, browser | Apache-2.0 | maintained |
| [EfficientSAM3 and SAM3-LiteText](#efficientsam3-and-sam3-litetext) | neural-model | 2 GB | ≤16 GB | nvidia, apple, cpu, phone | Apache-2.0 (weights on Hugging Face); depends on SAM 3 terms for the teacher | active |
| [Falcon Perception](#falcon-perception) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Grounded-SAM, Grounded-SAM-2 and lang-segment-anything](#grounded-sam-grounded-sam-2-and-lang-segment-anything) | library | 3 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [Mask2Former (Swin-T instance)](#mask2former-swin-t-instance) | neural-model | 0.3 GB | ≤16 GB | nvidia, cpu | Hugging Face card lists 'other' (original code is under its own repo licence; check before commercial use) | maintained |
| [Sa2VA (1B, 4B, Qwen3-VL-4B, Qwen3-VL-4B-SAM3)](#sa2va-1b-4b-qwen3-vl-4b-qwen3-vl-4b-sam3) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [SAM 2 and SAM 2.1 (tiny, small, base+, large)](#sam-2-and-sam-21-tiny-small-base-large) | neural-model | 1 GB | ≤16 GB | nvidia, cpu, apple, browser | Apache-2.0 | maintained |
| [SAM 3 and SAM 3.1](#sam-3-and-sam-31) | neural-model | 6 GB | ≤16 GB | nvidia, apple, cpu | SAM License (custom, royalty-free, gated; redistribute under the same licence and acknowledge in research) | active |
| [SAM3-CPU and ONNX/MLX/GGUF ports of SAM 3](#sam3-cpu-and-onnxmlxgguf-ports-of-sam-3) | library | 4 GB | ≤16 GB | cpu, apple, nvidia, browser | Follows the SAM License; wrapper licences vary | active |
| [Watershed, random walker and SLIC superpixels (scikit-image)](#watershed-random-walker-and-slic-superpixels-scikit-image) | classical-method | 50 MB | ≤16 GB | cpu, browser | BSD-3-Clause (scikit-image) | maintained |
| [WeVisOne-VL (2B, 4B) for referring segmentation and matting](#wevisone-vl-2b-4b-for-referring-segmentation-and-matting) | neural-model | 2.5 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [X-AnyLabeling and AnyLabeling](#x-anylabeling-and-anylabeling) | tool-app | 2 GB | ≤16 GB | cpu, nvidia, apple | GPL-3.0 | active |
| [Xiaomi-Lens-0 (4B)](#xiaomi-lens-0-4b) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [CLIPSeg](#clipseg) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia, browser | Apache-2.0 | stale |
| [EfficientSAM, EfficientTAM, EdgeSAM, SlimSAM, TinySAM and SAM-HQ](#efficientsam-efficienttam-edgesam-slimsam-tinysam-and-sam-hq) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 (EfficientSAM, EfficientTAM, SAM-HQ); S-Lab or research licences for others (check each) | stale |
| [FastSAM](#fastsam) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, phone, npu | AGPL-3.0 | stale |
| [GrabCut (OpenCV)](#grabcut-opencv) | classical-method | 50 MB | ≤16 GB | cpu, phone, browser | Apache-2.0 (OpenCV) | stale |
| [LISA (reasoning segmentation)](#lisa-reasoning-segmentation) | neural-model | 6 GB | ≤16 GB | nvidia | Apache-2.0 on the code; weights built on LLaVA/Vicuna (Llama licence) | stale |
| [MobileSAM](#mobilesam) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, phone, browser | Apache-2.0 | stale |
| [SegGPT](#seggpt) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | stale |
| [Segment Anything (SAM 1: ViT-B, L, H)](#segment-anything-sam-1-vit-b-l-h) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | superseded |

## Entries

### EdgeTAM

**neural-model** · by Meta Reality Labs · 13.9M params · needs about 0.5 GB of memory (estimate) · runs on phone, apple, nvidia, cpu, browser · licence: Apache-2.0 · released 2025-09 · maintained

- **What it does:** On-device track-anything model, a SAM 2 variant that the authors say runs at 16 frames per second on an iPhone 15 Pro Max without quantization, with CoreML, ExecuTorch and ONNX conversions.
- **Good at:** Phone video tracking by prompt; transformers-compatible.
- **Weak at:** Click and box prompts only; less accurate than SAM 2 large.
- **What people say:** Contributors working on CoreML export report that dynamic point, box and mask prompts clash with CoreML's preference for static input shapes.
- **Links:** [Hugging Face](https://huggingface.co/yonigozlan/EdgeTAM-hf) · [Repo](https://github.com/facebookresearch/EdgeTAM) · [Paper](https://arxiv.org/abs/2501.07256)
- **Discussion:** [1](https://github.com/facebookresearch/EdgeTAM/issues/14)
- **Popularity:** 1,028 GitHub stars · 72 Hugging Face likes · 7,052 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “EdgeTAM is an on-device executable variant of the SAM 2 for promptable segmentation and tracking in videos.” [source](https://huggingface.co/yonigozlan/EdgeTAM-hf)

### EfficientSAM3 and SAM3-LiteText

**neural-model** · by University of Bristol (Visual Information Lab) · nine RepViT/TinyViT/EfficientViT students; text encoder down 88% to a MobileCLIP student params · needs about 2 GB of memory (estimate) · runs on nvidia, apple, cpu, phone · licence: Apache-2.0 (weights on Hugging Face); depends on SAM 3 terms for the teacher · released 2026-02 · active

- **What it does:** Progressive hierarchical distillation of SAM 3 into small image and text encoders, plus CoreML, ONNX and OpenVINO exports and a web demo.
- **Good at:** Makes concept-prompted SAM 3 behaviour feasible on laptops, Macs and edge devices; DART uses its backbones.
- **Weak at:** Students are less accurate than SAM 3; the ViT-H image encoder is kept in SAM3-LiteText so memory still high; research-grade.
- **What people say:** Users report that the distilled text-prompt path sometimes gives very low-confidence masks on simple prompts, and one hit an argument error when calling set_text_prompt. Others note the fine-tuned stage-1 weights are larger than the original SAM 3 file and ask about tracker training.
- **Links:** [Hugging Face](https://huggingface.co/vil-uob/sam3-litetext-s0) · [Repo](https://github.com/SimonZeng7108/efficientsam3) · [Paper](https://arxiv.org/abs/2511.15833)
- **Discussion:** [1](https://github.com/SimonZeng7108/efficientsam3/issues/17) · [2](https://github.com/SimonZeng7108/efficientsam3/issues/14) · [3](https://github.com/SimonZeng7108/efficientsam3/issues/16) · [4](https://github.com/SimonZeng7108/efficientsam3/issues/45)
- **Popularity:** 718 GitHub stars · 20 Hugging Face likes · 4,555 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “SAM3-LiteText is a lightweight variant of SAM3 that replaces the heavy SAM3 text encoder (353M parameters) with a compact MobileCLIP-based text encoder optimized through knowledge distillation.” “Motivated by these findings, we propose SAM3-LiteText, a lightweight text encoding framework that replaces the original SAM3 text encoder with a compact MobileCLIP student that is optimized by knowledge distillation.” [source](https://huggingface.co/vil-uob/sam3-litetext-s0)

### Falcon Perception

**neural-model** · by Technology Innovation Institute (TII) · 0.6B params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** An early-fusion vision-language model for open-vocabulary grounding and instance segmentation. Given an image and a text query, it returns a mask for each matching object.
- **Good at:** Text-prompted masks for several instances in one image, in a very small model.
- **Weak at:** Image only in this entry. The model card says the technical report is still to come, so details rest on the card and its code.
- **What people say:** One thread reports an out-of-memory error from PyTorch on any input with the card's example, and the maintainer suggests the official repository, since the problem appears tied to flex attention compilation. Users ask about GGUF and ONNX support, and the reply points to an open llama.cpp pull request and a community ONNX build.
- **Links:** [Hugging Face](https://huggingface.co/tiiuae/Falcon-Perception)
- **Discussion:** [1](https://huggingface.co/tiiuae/Falcon-Perception/discussions/1) · [2](https://huggingface.co/tiiuae/Falcon-Perception/discussions/2)

### Grounded-SAM, Grounded-SAM-2 and lang-segment-anything

**library** · by IDEA Research; community · Grounding DINO + SAM params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2023-04 · maintained

- **What it does:** Pipelines that chain Grounding DINO (or Florence-2) for text boxes with SAM or SAM 2 for masks and tracking.
- **Good at:** Text-to-mask before SAM 3, still handy because every part is Apache-2.0.
- **Weak at:** Two-model error accumulation; SAM 3 does the job in one pass.
- **Research note (no link, unverified):** Grounded-SAM has 17.8K GitHub stars though active development stalled in 2024-25.
- **Links:** [Repo](https://github.com/IDEA-Research/Grounded-SAM-2)
- **Popularity:** 3,827 GitHub stars · licence on record: Apache-2.0

### Mask2Former (Swin-T instance)

**neural-model** · by Meta / FAIR · 47.5M params · needs about 0.3 GB of memory (estimate) · runs on nvidia, cpu · licence: Hugging Face card lists 'other' (original code is under its own repo licence; check before commercial use) · released 2021-12 · maintained

- **What it does:** Universal segmentation transformer for instance, semantic and panoptic masks; used as a closed-set baseline and available on Qualcomm AI Hub.
- **Good at:** Closed-set instance masks without prompts.
- **Weak at:** Closed vocabulary; ambiguous licence label.
- **Research note (no link, unverified):** About 5M Hub downloads for the Swin-tiny COCO model.
- **Links:** [Hugging Face](https://huggingface.co/facebook/mask2former-swin-tiny-coco-instance) · [Paper](https://arxiv.org/abs/2112.01527)
- **Popularity:** 19 Hugging Face likes · 203,064 recent downloads · licence on record: other

### Sa2VA (1B, 4B, Qwen3-VL-4B, Qwen3-VL-4B-SAM3)

**neural-model** · by ByteDance · 1.2B-5.3B params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2025-01 · active

- **What it does:** Pairs an MLLM (InternVL or Qwen3-VL) with SAM 2 or SAM 3 to follow instructions and produce masks for referring segmentation, image chat with masks and video object segmentation.
- **Good at:** Language-driven masks with a conversational model in 1B to 4B sizes under Apache-2.0.
- **Weak at:** Needs trust_remote_code and SAM weights; little community feedback.
- **What people say:** A GitHub user reports that the demo.py script fails with a shape-mismatch RuntimeError on a video input, and the notebook version crashes with a floating point exception.
- **Links:** [Hugging Face](https://huggingface.co/ByteDance/Sa2VA-Qwen3-VL-4B) · [Repo](https://github.com/bytedance/Sa2VA)
- **Family** (as declared on Hugging Face): merged from [OpenGVLab/InternVL3-8B](https://huggingface.co/OpenGVLab/InternVL3-8B)
- **Discussion:** [1](https://github.com/bytedance/Sa2VA/issues/33)
- **Popularity:** 1,702 GitHub stars · 20 Hugging Face likes · 6,479 recent downloads · licence on record: apache-2.0

### SAM 2 and SAM 2.1 (tiny, small, base+, large)

**neural-model** · by Meta · 39M / 46M / 81M / 224M params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu, apple, browser · licence: Apache-2.0 · released 2024-09 · maintained

- **What it does:** Click/box/mask-prompted segmentation with a streaming memory that tracks objects through video; the SAM 2.1 checkpoints improved the original.
- **Good at:** The permissive Apache-2.0 on-device workhorse; ONNX exports from onnx-community; four sizes starting at 39M.
- **Weak at:** Needs clicks or boxes (no text); the 'segment everything' mode is slower and noisier.
- **What people say:** An HN developer shipping on-device segmentation on iPhone said SAM2 is their current workhorse because YOLO26 is limited to 80 COCO classes; the original HN launch thread was enthusiastic but asked whether training code was released.
- **Links:** [Hugging Face](https://huggingface.co/facebook/sam2.1-hiera-tiny) · [Repo](https://github.com/facebookresearch/sam2) · [Paper](https://arxiv.org/abs/2408.00714)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48639165) · [2](https://news.ycombinator.com/item?id=41116635)
- **Popularity:** 20,276 GitHub stars · 31 Hugging Face likes · 162,788 recent downloads · licence on record: apache-2.0

### SAM 3 and SAM 3.1

**neural-model** · by Meta · 0.85B params · needs about 6 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: SAM License (custom, royalty-free, gated; redistribute under the same licence and acknowledge in research) · released 2025-11 · active

- **What it does:** Unified image and video segmenter that takes text phrases, exemplars, points, boxes and masks and segments and tracks all matching instances; 3.1 adds Object Multiplex for fast multi-object tracking.
- **Good at:** Concept-level text prompts across a huge vocabulary, instance tracking; works with ComfyUI (SAM 3.1 natively supported) and many annotation tools.
- **Weak at:** Heavy on video (out-of-memory reports over long clips), needs CUDA 12.6+ in the reference code, no official ONNX/TensorRT export yet, text prompts limited to 32 tokens.
- **What people say:** GitHub's top issues are fine-tuning, an OOM on long videos caused by cached frame outputs, and requests for an official ONNX/TensorRT export. HN users called it extremely good for text-prompted segmentation and asked whether the licence permits commercial use.
- **Links:** [Hugging Face](https://huggingface.co/facebook/sam3.1) · [Repo](https://github.com/facebookresearch/sam3) · [Paper](https://arxiv.org/abs/2511.16719)
- **Discussion:** [1](https://github.com/facebookresearch/sam3/issues/169) · [2](https://github.com/facebookresearch/sam3/issues/224) · [3](https://news.ycombinator.com/item?id=45982073) · [4](https://docs.comfy.org/tutorials/utility/video-segment-sam3)
- **Popularity:** 12,449 GitHub stars · 1,783 Hugging Face likes · 82,321 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “SAM 3 is a unified foundation model for promptable segmentation in images and videos.” “SAM 3 consists of a detector and a tracker that share a vision encoder.” [source](https://github.com/facebookresearch/sam3)

### SAM3-CPU and ONNX/MLX/GGUF ports of SAM 3

**library** · by community (rhubarb-ai; onnx-community; mlx-community) · needs about 4 GB of memory (estimate) · runs on cpu, apple, nvidia, browser · licence: Follows the SAM License; wrapper licences vary · released 2026-03 · active

- **What it does:** Community packaging of SAM 3: memory-aware chunking for long videos on CPU, ONNX trackers, MLX 8-bit and bf16, GGUF.
- **Good at:** Gets SAM 3 off CUDA and onto Macs and CPUs.
- **Weak at:** Unofficial; slower and sometimes lossy.
- **What people say:** The SAM3-CPU Show HN author built it because running SAM3 on long videos without a GPU was painful; users repeatedly request official ONNX/TensorRT.
- **Links:** [Hugging Face](https://huggingface.co/mlx-community/sam3-8bit) · [Repo](https://github.com/rhubarb-ai/sam3-cpu)
- **Family** (as declared on Hugging Face): quantized from [Segment Anything (SAM 1)](../ecosystems-hubs-catalogs/kaggle-models.md#segment-anything-sam-1)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47601821) · [2](https://github.com/facebookresearch/sam3/issues/224)
- **Popularity:** 25 GitHub stars · 6 Hugging Face likes · 261 recent downloads

### Watershed, random walker and SLIC superpixels (scikit-image)

**classical-method** · by classical (scikit-image, OpenCV) · needs about 50 MB of memory (estimate) · runs on cpu, browser · licence: BSD-3-Clause (scikit-image) · released 1991 · maintained

- **What it does:** Marker-based and graph-based segmentation methods plus superpixel over-segmentation, with interactive seeds.
- **Good at:** Lightweight tools for scientific images, microscopy and preprocessing for labelling.
- **Weak at:** No semantics; seeds needed.
- **Research note (no link, unverified):** Still taught and used in scientific imaging pipelines next to Cellpose-class models.
- **Links:** [Repo](https://github.com/scikit-image/scikit-image)
- **Popularity:** 6,645 GitHub stars

### WeVisOne-VL (2B, 4B) for referring segmentation and matting

**neural-model** · by Tencent WeChat Vision · 2.4B / 4.8B (9.6M mask decoder) params · needs about 2.5 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** Qwen3-VL-based unified model with a 9.6M pixel decoder producing referring segmentation masks and promptable alpha mattes in addition to boxes and points.
- **Good at:** Masks and soft alpha mattes from one small model.
- **Weak at:** New; requires its own package.
- **What people say:** Users praise the strong zero-shot COCO and LVIS detection results and ask for fine-tuning code and a recipe for detection-only training. Another asks for a copy of the model on ModelScope.
- **Links:** [Hugging Face](https://huggingface.co/tencent/WeVisOne-VL-4B) · [Repo](https://github.com/Tencent/WeVisOne-VL)
- **Discussion:** [1](https://github.com/Tencent/WeVisOne-VL/issues/7) · [2](https://github.com/Tencent/WeVisOne-VL/issues/6)
- **Popularity:** 1,333 GitHub stars · 137 Hugging Face likes · 34,586 recent downloads · licence on record: apache-2.0

### X-AnyLabeling and AnyLabeling

**tool-app** · by CVHub; vietanhdev · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: GPL-3.0 · released 2023-04 · active

- **What it does:** Desktop annotation tools that run SAM, SAM 2, SAM 3, MobileSAM, YOLO and Grounding DINO for click-to-mask and auto-labelling.
- **Good at:** Fastest way to turn SAM into segmentation datasets on a laptop.
- **Weak at:** GPL; manual QA still needed.
- **Research note (no link, unverified):** X-AnyLabeling has about 11K stars and was updated in late November 2026.
- **Links:** [Repo](https://github.com/CVHub520/X-AnyLabeling)
- **Popularity:** 11,090 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “X-AnyLabeling is a lightweight, efficient, and unified cross-platform desktop application for AI-assisted annotation of text, image, video, point cloud, and multimodal data.” [source](https://github.com/CVHub520/X-AnyLabeling)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Covers tasks such as 2D image classification, object detection, instance segmentation, pose estimation, oriented object detection, multi-object tracking, optical character recognition, lane annotation, image captioning, visual question answering, document parsing, and 3D point clouds.” [source](https://github.com/CVHub520/X-AnyLabeling)

### Xiaomi-Lens-0 (4B)

**neural-model** · by Xiaomi Research · 4.6B params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** Qwen3.5-4B based multimodal model with a lightweight pixel-mask decoder that emits masks inside its answer or its reasoning, for referring, multi-instance, reasoning and embodied referring segmentation.
- **Good at:** Reasoning segmentation ('segment the thing you would use to...') in a 4B model with an online demo.
- **Weak at:** Very new; own inference package.
- **What people say:** Users note that the repo ships only training scripts with no LoRA or fine-tuning path. One reports that RefCOCO results match the README while COCO-protocol scores come out noticeably lower than expected.
- **Links:** [Hugging Face](https://huggingface.co/xiaomi-research/xiaomi-lens-0) · [Repo](https://github.com/xiaomi-research/xiaomi-lens-0) · [Paper](https://arxiv.org/abs/2610.23279)
- **Family** (as declared on Hugging Face): fine-tuned from [Small instruct LLM with constrained decoding (Qwen3.5, Gemma 4 E2B/E4B)](../documents-text/zero-shot-and-few-shot-text-classification.md#small-instruct-llm-with-constrained-decoding-qwen35-gemma-4-e2be4b)
- **Discussion:** [1](https://github.com/xiaomi-research/xiaomi-lens-0/issues/12) · [2](https://github.com/xiaomi-research/xiaomi-lens-0/issues/7)
- **Popularity:** 230 GitHub stars · 65 Hugging Face likes · 1,269 recent downloads · licence on record: apache-2.0

### CLIPSeg

**neural-model** · by University of Göttingen (CIDAS) · 0.15B params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: Apache-2.0 · released 2022-11 · stale

- **What it does:** Text or image prompted binary segmentation built on a CLIP backbone with a small decoder.
- **Good at:** Cheap CPU text-to-mask for rough regions; 314K monthly downloads.
- **Weak at:** Coarse low-resolution masks.
- **Research note (no link, unverified):** Popular in older diffusion inpainting workflows; replaced by Grounded-SAM and SAM 3.
- **Links:** [Hugging Face](https://huggingface.co/CIDAS/clipseg-rd64-refined) · [Paper](https://arxiv.org/abs/2112.10003)
- **Popularity:** 141 Hugging Face likes · 310,390 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “This model is intended for zero-shot and one-shot image segmentation.” [source](https://huggingface.co/CIDAS/clipseg-rd64-refined)

### EfficientSAM, EfficientTAM, EdgeSAM, SlimSAM, TinySAM and SAM-HQ

**neural-model** · by Meta; Nanyang/S-Lab; NUS; Huawei; community · 5M-100M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 (EfficientSAM, EfficientTAM, SAM-HQ); S-Lab or research licences for others (check each) · released 2023-11 · stale

- **What it does:** A cluster of distilled or pruned SAM-1 and SAM-2 variants for edge devices; SAM-HQ adds sharper high-quality masks.
- **Good at:** Smaller footprints for phones (EdgeSAM, EfficientTAM) and cleaner mask edges (SAM-HQ).
- **Weak at:** Most repos have not been updated since 2024-25 and are overshadowed by SAM 2.1 tiny and EdgeTAM.
- **Research note (no link, unverified):** Occasionally still the best fit for a specific accelerator via vendor ports (Arm ExecuTorch, Qualcomm AI Hub).
- **Links:** [Hugging Face](https://huggingface.co/Arm/efficient-sam-s-int8-xnnpack-executorch) · [Repo](https://github.com/yformer/EfficientSAM)
- **Popularity:** 2,503 GitHub stars · 308 recent downloads · licence on record: apache-2.0

### FastSAM

**neural-model** · by CASIA · 11M-68M params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, phone, npu · licence: AGPL-3.0 · released 2023-06 · stale

- **What it does:** YOLOv8-seg trained on SA-1B to emulate SAM's segment-everything mode at CNN speed, with text and box prompts via CLIP.
- **Good at:** Very fast everything-segmentation on CPUs and NPUs (Qualcomm and ExecuTorch builds).
- **Weak at:** AGPL-3.0; lower mask quality than SAM; repository last pushed July 2024.
- **What people say:** One commenter reports using FastSAM to split UI screenshots into segments before a language model describes each one, and says this works quite well. Another suggests FastSAM or a YOLO model as a simpler alternative to a heavier tool for finding faces.
- **Links:** [Hugging Face](https://huggingface.co/qualcomm/FastSam-S) · [Repo](https://github.com/CASIA-LMC-Lab/FastSAM)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40370833) · [2](https://news.ycombinator.com/item?id=40900200)
- **Popularity:** 8,452 GitHub stars · 9 Hugging Face likes · 102 recent downloads · licence on record: agpl-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The Fast Segment Anything Model (FastSAM) is a novel, real-time CNN-based solution for the Segment Anything task.” [source](https://huggingface.co/qualcomm/FastSam-S)

### GrabCut (OpenCV)

**classical-method** · by classical (Rother, Kolmogorov and Blake; OpenCV) · needs about 50 MB of memory (estimate) · runs on cpu, phone, browser · licence: Apache-2.0 (OpenCV) · released 2004 · stale

- **What it does:** Iterative graph-cut foreground extraction from a rectangle or scribbles around an object.
- **Good at:** Instant, tiny, no model download; fine for clean backgrounds.
- **Weak at:** Fails on cluttered or similar-colour backgrounds; needs user input.
- **Research note (no link, unverified):** Used as the no-GPU baseline in tutorials.
- **Links:** [Repo](https://github.com/opencv/opencv)
- **Popularity:** 91,819 GitHub stars · licence on record: Apache-2.0

### LISA (reasoning segmentation)

**neural-model** · by CUHK / JIA-Lab · 7B (13B) params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 on the code; weights built on LLaVA/Vicuna (Llama licence) · released 2023-08 · stale

- **What it does:** First large-language-model plus SAM approach to reasoning segmentation, understanding implicit queries.
- **Good at:** Historic reference for LLM-driven masks.
- **Weak at:** 7B size and old; superseded by Sa2VA and Xiaomi-Lens-0.
- **Research note (no link, unverified):** Repository last pushed February 2025.
- **Links:** [Hugging Face](https://huggingface.co/xinlai/LISA-7B-v1) · [Repo](https://github.com/JIA-Lab-research/LISA)
- **Popularity:** 2,695 GitHub stars · 8 Hugging Face likes · 783 recent downloads · licence on record: Apache-2.0

### MobileSAM

**neural-model** · by Kyung Hee University (ChaoningZhang) · 10M encoder params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, browser · licence: Apache-2.0 · released 2023-06 · stale

- **What it does:** Distils SAM's ViT-H encoder into a TinyViT while keeping SAM's prompt decoder, about 60x smaller for click segmentation.
- **Good at:** Drop-in for SAM on CPU, phone or browser; CoreML and ExecuTorch ports; used in many annotation tools.
- **Weak at:** Older SAM-1 quality, no video or text; last push May 2026 is minor.
- **Research note (no link, unverified):** Still ships in labelling GUIs (AnyLabeling, X-AnyLabeling) as the fast default.
- **Links:** [Hugging Face](https://huggingface.co/qualcomm/MobileSam) · [Repo](https://github.com/ChaoningZhang/MobileSAM) · [Paper](https://arxiv.org/abs/2306.14289)
- **Popularity:** 5,946 GitHub stars · 13 Hugging Face likes · 532 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Transformer based encoder-decoder where prompts specify what to segment in an image thereby allowing segmentation without the need for additional training.” “The image encoder generates embeddings and the lightweight decoder operates on the embeddings for point and mask based image segmentation.” [source](https://huggingface.co/qualcomm/MobileSam)

### SegGPT

**neural-model** · by BAAI · 0.37B params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2023-11 · stale

- **What it does:** In-context segmentation: show one example image with its mask and SegGPT segments the same concept in a new image.
- **Good at:** Example-based segmentation without text.
- **Weak at:** Superseded by SAM 3 exemplar prompts.
- **Research note (no link, unverified):** Rarely used now.
- **Links:** [Hugging Face](https://huggingface.co/BAAI/seggpt-vit-large)
- **Popularity:** 5 Hugging Face likes · 6,771 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “SegGPT employs a decoder-only (GPT-like) Transformer that can generate a segmentation mask given an input image, a prompt image and its corresponding prompt mask.” [source](https://huggingface.co/BAAI/seggpt-vit-large)

### Segment Anything (SAM 1: ViT-B, L, H)

**neural-model** · by Meta · 94M / 312M / 641M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2023-04 · superseded

- **What it does:** The original promptable segmenter; the ViT-B image encoder is 94M and widely ported to ONNX and browsers.
- **Good at:** Apache-2.0, tiny decoder that runs in a browser after one encoder pass.
- **Weak at:** Superseded by SAM 2.1 and SAM 3; no text.
- **Research note (no link, unverified):** Still the base for medical (MedSAM) and domain fine-tunes.
- **Links:** [Hugging Face](https://huggingface.co/facebook/sam-vit-base) · [Repo](https://github.com/facebookresearch/segment-anything) · [Paper](https://arxiv.org/abs/2304.02643)
- **Popularity:** 55,214 GitHub stars · 176 Hugging Face likes · 496,637 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “The Segment Anything Model (SAM) produces high quality object masks from input prompts such as points or boxes, and it can be used to generate masks for all objects in an image.” “The model can be used for generating segmentation masks in a "zero-shot" fashion, given an input image.” [source](https://huggingface.co/facebook/sam-vit-base)

## Where to watch

- github.com/facebookresearch/sam3 (issues for export, fine-tuning and licence questions)
- huggingface.co/models?pipeline_tag=mask-generation&sort=trending
- onnx-community and mlx-community SAM conversions
- Roboflow and ComfyUI release notes for SAM 3 support
- ByteDance Sa2VA, Xiaomi Lens, Tencent WeVisOne repos
