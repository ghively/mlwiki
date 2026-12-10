# Open-vocabulary detection

*Family: [Vision](README.md) · 21 entries · maturity: moving-fast · researched 2026-12-02*

Find and box objects you describe in words (or show with an example image) instead of from a fixed class list.

**Uses:** Auto-label a dataset for a closed-set detector; Find any named object in a photo or video without training; Robotics and drone perception of novel objects; Count or locate things with text plus example boxes; Search camera footage by description

## State of play

Two generations coexist. The 2023-2025 specialists (Grounding DINO, OWLv2, OmDet-Turbo, MM-Grounding-DINO, LLMDet, YOLO-World, YOLOE) are small, Apache- or GPL-licensed and ship in Hugging Face transformers, but they are tuned to short noun phrases and often have noisy confidences. The 2026 wave is grounding-capable VLMs and SAM 3: SAM 3 and its Sa2VA/WeVisOne/Xiaomi-Lens relatives return every instance of a concept with masks, Moondream 3.1 and Qwen3-VL emit boxes and points from natural language, NVIDIA's LocateAnything and IDEA's Rex-Omni predict boxes in parallel or as points, and OmAI's VLX-Seek retrieves region proposals; DART distils SAM 3 into a real-time multi-class detector. The most common production pattern is not to deploy these directly but to use them as teachers that auto-label images and distil to a YOLO or RF-DETR student. Licences are the sharp edge: LocateAnything is non-commercial, Rex-Omni has a custom licence on a Qwen research base, YOLO-World/YOLOE are GPL or AGPL, SAM 3 is a custom SAM Licence. Open problems: false positives on absent objects, confidences, speed of the VLM-based ones, and counting.

## What's still missing

No permissively licensed real-time open-vocabulary detector at nano size with calibrated confidences; the best (LocateAnything, Rex-Omni, VLX-Seek) carry non-commercial or custom licences; API-only systems (Grounding DINO 1.5/1.6 Pro, DINO-X) are out of scope.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Autodistill](#autodistill) | library | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [CountGD++](#countgd) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | MIT | active |
| [DART (Detect Anything in Real Time)](#dart-detect-anything-in-real-time) | neural-model | 4 GB | ≤16 GB | nvidia, npu | SAM License (inherits SAM 3 terms) | active |
| [Florence-2 (phrase grounding and open-vocabulary detection)](#florence-2-phrase-grounding-and-open-vocabulary-detection) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple, browser | MIT | maintained |
| [Grounding DINO (tiny, base)](#grounding-dino-tiny-base) | neural-model | 1 GB | ≤16 GB | nvidia, cpu, browser | Apache-2.0 | maintained |
| [LLMDet](#llmdet) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [LocateAnything 3B](#locateanything-3b) | neural-model | 3.5 GB | ≤16 GB | nvidia | NVIDIA non-commercial licence (academic and non-profit research only); built on Qwen2.5-3B (Qwen Research License) and MoonViT | active |
| [Mirage](#mirage) | neural-model | 0.1 GB | ≤16 GB | cpu, phone, npu, browser | Apache-2.0 | active |
| [MM-Grounding-DINO (tiny, base, large)](#mm-grounding-dino-tiny-base-large) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [Moondream 3.1 and Moondream 2 (detect, point)](#moondream-31-and-moondream-2-detect-point) | neural-model | 2.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 (Moondream 2, 1.9B); Moondream Model Licence 1.0 (3.x; HF tag: other) | active |
| [OmDet-Turbo](#omdet-turbo) | neural-model | 0.8 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [OWLv2 and OWL-ViT](#owlv2-and-owl-vit) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia, browser, apple | Apache-2.0 | maintained |
| [Qwen3-VL and Qwen3.5 (grounding with boxes and points)](#qwen3-vl-and-qwen35-grounding-with-boxes-and-points) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Rex-Omni](#rex-omni) | neural-model | 3.5 GB | ≤16 GB | nvidia, apple, cpu | IDEA License 1.0 (custom) on a Qwen2.5-VL research-licence base | maintained |
| [SAM 3 (text-prompted detection)](#sam-3-text-prompted-detection) | neural-model | 6 GB | ≤16 GB | nvidia, apple, cpu | SAM License (custom; free use, redistribution with the licence and acknowledgement; gated on Hugging Face) | active |
| [VLX-Seek 1.5 (10B) and 1.6 (0.6B, 3B)](#vlx-seek-15-10b-and-16-06b-3b) | neural-model | 1 GB | ≤16 GB | nvidia, apple | OmAI Model License v1.0 (custom) | active |
| [WeDetect and WeDetect-Ref](#wedetect-and-wedetect-ref) | neural-model | 1 GB | ≤16 GB | nvidia | GPL-3.0 | active |
| [WeVisOne-VL (2B, 4B)](#wevisone-vl-2b-4b) | neural-model | 2.5 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [YOLOE and YOLOE-26](#yoloe-and-yoloe-26) | neural-model | 0.5 GB | ≤16 GB | nvidia, cpu, apple | AGPL-3.0 | maintained |
| [Kosmos-2](#kosmos-2) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | MIT | superseded |
| [YOLO-World](#yolo-world) | neural-model | 0.5 GB | ≤16 GB | nvidia, cpu, apple, npu | GPL-3.0 (repo); Ultralytics port is AGPL-3.0 | stale |

## Entries

### Autodistill

**library** · by Roboflow · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2023-06 · maintained

- **What it does:** Framework that uses a foundation model (Grounding DINO, SAM, OWL, Florence-2, SAM 3) to label images then trains a small supervised model (YOLO, RF-DETR) on them.
- **Good at:** Turns an open-vocabulary detector into a deployable closed-set model with no manual labelling.
- **Weak at:** Label noise carries into the student.
- **What people say:** Roboflow described distillation and rapid prototyping as the two near-term uses of SAM 3 on the SAM 3 HN thread.
- **Links:** [Repo](https://github.com/autodistill/autodistill)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45982073) · [2](https://news.ycombinator.com/item?id=37403600)
- **Popularity:** 2,808 GitHub stars · licence on record: Apache-2.0

### CountGD++

**neural-model** · by Oxford (niki-amini-naieni) · 0.23B params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2026-10 · active

- **What it does:** Open-world counting and detection from text, visual exemplar boxes or both, including negative prompts for what not to count (CVPR 2026).
- **Good at:** Counting objects with text and exemplars; MIT licensed weights and code together.
- **Weak at:** Counting-focused; early.
- **What people say:** Users report that requirements.txt was missing at release. One found the counting output less useful than COGE2 for extracting plants from an image.
- **Links:** [Hugging Face](https://huggingface.co/nikigoli/CountGDPlusPlus) · [Repo](https://github.com/niki-amini-naieni/CountGDPlusPlus) · [Paper](https://arxiv.org/abs/2512.23351)
- **Discussion:** [1](https://github.com/niki-amini-naieni/CountGDPlusPlus/issues/3) · [2](https://github.com/niki-amini-naieni/CountGDPlusPlus/issues/4) · [3](https://github.com/niki-amini-naieni/CountGDPlusPlus/issues/5)
- **Popularity:** 76 GitHub stars · 2 Hugging Face likes · 456 recent downloads · licence on record: mit

### DART (Detect Anything in Real Time)

**neural-model** · by mkturkcan (community) · distilled students on the SAM 3 decoder params · needs about 4 GB of memory (estimate) · runs on nvidia, npu · licence: SAM License (inherits SAM 3 terms) · released 2026-03 · active

- **What it does:** Training-free conversion of SAM 3 into a multi-class real-time open-vocabulary detector with TensorRT export, text caching, distilled student backbones and an INT8 Jetson variant (DARTF).
- **Good at:** Many classes per frame at video rates on one consumer GPU or Jetson-class devices.
- **Weak at:** Needs the SAM 3 weights and NVIDIA TensorRT; research-grade packaging.
- **What people say:** A user trying to export a custom ViT-H Pruned-16 backbone to a TensorRT engine found it unclear which export script to use.
- **Links:** [Hugging Face](https://huggingface.co/mehmetkeremturkcan/DART) · [Repo](https://github.com/mkturkcan/DART)
- **Discussion:** [1](https://github.com/mkturkcan/DART/issues/4)
- **Popularity:** 807 GitHub stars · 26 Hugging Face likes · 36 recent downloads · licence on record: other

### Florence-2 (phrase grounding and open-vocabulary detection)

**neural-model** · by Microsoft · 0.23B / 0.77B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: MIT · released 2024-06 · maintained

- **What it does:** Task tokens for open-vocabulary detection, caption-to-phrase grounding and region proposals alongside captioning and OCR.
- **Good at:** Small MIT model with several grounding tasks; the second-listed permissive option in Roboflow's zero-shot detection advice.
- **Weak at:** Lower recall than Grounding DINO or SAM 3 on rare phrases.
- **What people say:** Roboflow lists Florence-2 (MIT) and Grounding DINO (Apache-2.0) as the commercial-safe text-prompted detectors.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/Florence-2-large)
- **Family** (as declared on Hugging Face): others here built on it: [X-VLA](../robotics-games-simulation/robot-vision-language-action-policies.md#x-vla)
- **Discussion:** [1](https://roboflow.com/blog/best-object-detection-models)
- **Popularity:** 1,863 Hugging Face likes · 258,946 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47659383) · [2](https://news.ycombinator.com/item?id=42978179)

### Grounding DINO (tiny, base)

**neural-model** · by IDEA Research · 0.17B / 0.23B params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu, browser · licence: Apache-2.0 · released 2023-03 · maintained

- **What it does:** Text-conditioned DETR detector that matches phrases to boxes; the base of Grounded-SAM and most auto-labelling pipelines, in the transformers library and as ONNX for browser use.
- **Good at:** The default text-to-box open detector for years; Apache-2.0; 1.4M monthly downloads for the base model.
- **Weak at:** Struggles with long or abstract phrases and counts; no new official versions since Grounding DINO 1.5 went API-only.
- **What people say:** Widely used with SAM and autodistill; practitioners now say SAM 3 and grounding VLMs make it feel dated.
- **Links:** [Hugging Face](https://huggingface.co/IDEA-Research/grounding-dino-base) · [Repo](https://github.com/IDEA-Research/GroundingDINO) · [Paper](https://arxiv.org/abs/2303.05499)
- **Discussion:** [1](https://news.ycombinator.com/item?id=35387223)
- **Popularity:** 10,784 GitHub stars · 222 Hugging Face likes · 1,440,999 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Grounding DINO extends a closed-set object detection model with a text encoder, enabling open-set object detection.” [source](https://huggingface.co/IDEA-Research/grounding-dino-base)
- **When to use it, from the project's page** (picked by a model, not rewritten): “You can use the raw model for zero-shot object detection (the task of detecting things in an image out-of-the-box without labeled data).” [source](https://huggingface.co/IDEA-Research/grounding-dino-base)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48642418) · [2](https://news.ycombinator.com/item?id=48641233) · [3](https://news.ycombinator.com/item?id=48458256) · [4](https://news.ycombinator.com/item?id=47015920)

### LLMDet

**neural-model** · by iSEE Laboratory (Sun Yat-sen University) · 0.17B-0.34B params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2025-05 · maintained

- **What it does:** Grounding DINO-style detector co-trained with a captioning LLM for better open-vocabulary recall (CVPR 2025 highlight), in transformers format.
- **Good at:** A stronger drop-in than Grounding DINO at the same size.
- **Weak at:** Little adoption outside research.
- **What people say:** A user working through LLMDet's training configs asked what the ODVG dataset type and the actual_dataset_mode setting mean, since the mix of OD and VG modes was not clear.
- **Links:** [Hugging Face](https://huggingface.co/iSEE-Laboratory/llmdet_tiny) · [Repo](https://github.com/iSEE-Laboratory/LLMDet)
- **Discussion:** [1](https://github.com/iSEE-Laboratory/LLMDet/issues/50)
- **Popularity:** 635 GitHub stars · 7 Hugging Face likes · 1,560 recent downloads · licence on record: apache-2.0

### LocateAnything 3B

**neural-model** · by NVIDIA · 3.8B params · needs about 3.5 GB of memory (estimate) · runs on nvidia · licence: NVIDIA non-commercial licence (academic and non-profit research only); built on Qwen2.5-3B (Qwen Research License) and MoonViT · released 2026-03 · active

- **What it does:** Grounding VLM with Parallel Box Decoding that predicts a whole box at once for referring expressions, dense multi-object detection, points, GUI elements and text.
- **Good at:** Fast, high-quality grounding across robotics, driving, GUI and document images; very popular (3K likes).
- **Weak at:** Commercial use is forbidden; research and development only; designed for NVIDIA GPUs.
- **What people say:** Users hit out-of-memory errors on single workstation GPUs, and deployment on edge hardware is blocked until vLLM supports the model. Others ask about LoRA fine-tuning and note that the config registers the model as Qwen3 although it is built on Qwen2.5.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/LocateAnything-3B) · [Repo](https://github.com/NVlabs/Eagle) · [Paper](https://arxiv.org/abs/2605.27365)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-3B-Instruct](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct)
- **Discussion:** [1](https://github.com/NVlabs/Eagle/issues/65) · [2](https://github.com/NVlabs/Eagle/issues/68) · [3](https://github.com/NVlabs/Eagle/issues/56) · [4](https://github.com/NVlabs/Eagle/issues/81) · [5](https://github.com/NVlabs/Eagle/issues/64)
- **Popularity:** 3,881 GitHub stars · 3,199 Hugging Face likes · 24,963 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “LocateAnything extends a vision-language model with Parallel Box Decoding (PBD), a block-wise multi-token prediction framework for efficient visual grounding.” [source](https://huggingface.co/nvidia/LocateAnything-3B)
- **When to use it, from the project's page** (picked by a model, not rewritten): “LocateAnything-3B is intended for developers and researchers building vision-language models and applications that require fast and precise visual localization from natural language instructions.” [source](https://huggingface.co/nvidia/LocateAnything-3B)

### Mirage

**neural-model** · by Cactus Compute · 51M params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, npu, browser · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** A 51M model that returns boxes, attributes and masks for described objects on phones and wearables.
- **Good at:** Absolute size.
- **Weak at:** New and untested independently.
- **What people say:** One thread asks whether the model can be fine-tuned; a reply says it was reportedly possible but no fine-tuning code has been released.
- **Links:** [Hugging Face](https://huggingface.co/Cactus-Compute/mirage) · [Home](https://cactuscompute.com/blog/mirage)
- **Discussion:** [1](https://huggingface.co/Cactus-Compute/mirage/discussions/3)
- **Popularity:** 372 Hugging Face likes · 104,708 recent downloads · licence on record: apache-2.0

### MM-Grounding-DINO (tiny, base, large)

**neural-model** · by OpenMMLab · 0.17B-0.34B params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2025-04 · maintained

- **What it does:** Fully open reproduction and extension of Grounding DINO with open training data and transformers weights.
- **Good at:** Open training recipe and checkpoints at several sizes.
- **Weak at:** Smaller community than the original.
- **Research note (no link, unverified):** Large has about 57K monthly downloads.
- **Links:** [Hugging Face](https://huggingface.co/openmmlab-community/mm_grounding_dino_large_all) · [Repo](https://github.com/open-mmlab/mmdetection)
- **Popularity:** 33,062 GitHub stars · 22 Hugging Face likes · 54,000 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “You can use the raw model for zero-shot object detection.” [source](https://huggingface.co/openmmlab-community/mm_grounding_dino_large_all)

### Moondream 3.1 and Moondream 2 (detect, point)

**neural-model** · by Moondream · 1.9B / 9B-A2B params · needs about 2.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 (Moondream 2, 1.9B); Moondream Model Licence 1.0 (3.x; HF tag: other) · released 2024-03 · active

- **What it does:** Native detect and point skills that return boxes or points for any object phrase.
- **Good at:** Open-vocabulary detection from a tiny model; people use it to auto-label datasets and distil a CNN.
- **Weak at:** No confidence scores; a later Moondream 2 tag raised recall but cut precision for one user.
- **What people say:** HN readers at the 3-preview launch noted detection beat Claude and OpenAI by a wide margin and was close to Gemini; one auto-labelled novel classes with Moondream 2 then distilled to a CNN.
- **Links:** [Hugging Face](https://huggingface.co/moondream/moondream3.1-9B-A2B) · [Home](https://moondream.ai)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45391444)
- **Popularity:** 105 Hugging Face likes · 8,848 recent downloads · licence on record: other

### OmDet-Turbo

**neural-model** · by OmAI Lab · 0.12B params · needs about 0.8 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2024-09 · maintained

- **What it does:** Real-time open-vocabulary detector with an efficient fusion head and a transformers port (Swin-Tiny).
- **Good at:** Higher frame rates than Grounding DINO.
- **Weak at:** Fewer classes at once than a closed-set detector; small community.
- **What people say:** Users report ONNX export errors and a post-processing TypeError when using the transformers port on an older transformers release. One reviewer flagged that the encoder attention may need batch_first=True, and another says the released code does not match the paper.
- **Links:** [Hugging Face](https://huggingface.co/omlab/omdet-turbo-swin-tiny-hf) · [Repo](https://github.com/om-ai-lab/OmDet)
- **Discussion:** [1](https://github.com/om-ai-lab/OmDet/issues/12) · [2](https://github.com/om-ai-lab/OmDet/issues/25) · [3](https://github.com/om-ai-lab/OmDet/issues/19) · [4](https://github.com/om-ai-lab/OmDet/issues/28) · [5](https://github.com/om-ai-lab/OmDet/issues/16)
- **Popularity:** 1,410 GitHub stars · 42 Hugging Face likes · 91,748 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “This model is intended for zero-shot (also called open-vocabulary) object detection.” [source](https://huggingface.co/omlab/omdet-turbo-swin-tiny-hf)
- **When to use it, from the project's page** (picked by a model, not rewritten): “This model is intended for zero-shot (also called open-vocabulary) object detection.” [source](https://huggingface.co/omlab/omdet-turbo-swin-tiny-hf)

### OWLv2 and OWL-ViT

**neural-model** · by Google · 0.15B-0.43B params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia, browser, apple · licence: Apache-2.0 · released 2022-07 · maintained

- **What it does:** CLIP-based open-vocabulary detectors that accept text or an image query; OWLv2 added self-training on web data and the ensemble checkpoint is the common pick.
- **Good at:** Image-conditioned (one-shot) detection and simple CPU/ONNX use; owlv2-base-ensemble has 1.4M monthly downloads.
- **Weak at:** Slow on large images (960 px); confidences uncalibrated; surpassed by newer models on accuracy.
- **Research note (no link, unverified):** Appears constantly in tutorials and Roboflow pipelines as the safe, permissive option.
- **Links:** [Hugging Face](https://huggingface.co/google/owlv2-base-patch16-ensemble) · [Paper](https://arxiv.org/abs/2306.09683)
- **Popularity:** 140 Hugging Face likes · 1,411,704 recent downloads · licence on record: apache-2.0

### Qwen3-VL and Qwen3.5 (grounding with boxes and points)

**neural-model** · by Alibaba Qwen · 2B-9B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-10 · active

- **What it does:** General VLMs that output JSON boxes or points for described objects, available at phone-to-laptop sizes.
- **Good at:** Free grounding in the same model you already run for chat and OCR; one HN user got boxes on poor invoices.
- **Weak at:** Slower than a dedicated detector and unreliable on dense scenes.
- **What people say:** The SAM 3 thread author found text-prompted SAM 3 a huge step beyond Qwen and Gemini for detection.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct)
- **Family** (as declared on Hugging Face): others here built on it: [UnifiedReward (2.0, Edit, Think, Flex)](../generation-image-3d-animation/generated-image-preference-and-reward-scorers-pickscore-imagereward-hp.md#unifiedreward-20-edit-think-flex), [Qwen3-VL-Embedding-8B (bf16)](../retrieval-embeddings/text-embeddings.md#qwen3-vl-embedding-8b-bf16), [Qwen3-VL-Reranker-8B (bf16)](../retrieval-embeddings/rerankers.md#qwen3-vl-reranker-8b-bf16), [TimeLens (7B and 8B)](../vision/video-moment-retrieval-and-highlight-detection.md#timelens-7b-and-8b), [Qwen3-VL-8B-Instruct (bf16)](../vision/small-vision-language-models-image-chat.md#qwen3-vl-8b-instruct-bf16)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45982073) · [2](https://news.ycombinator.com/item?id=45352672)
- **Popularity:** 1,229 Hugging Face likes · 3,831,491 recent downloads · licence on record: apache-2.0

### Rex-Omni

**neural-model** · by IDEA Research · 4B (3B LLM) params · needs about 3.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: IDEA License 1.0 (custom) on a Qwen2.5-VL research-licence base · released 2025-10 · maintained

- **What it does:** Detects anything by predicting box corners as a short sequence of points (next point prediction), with AWQ and a community GGUF.
- **Good at:** Referring and multi-object detection with a small LLM-style model; CVPR 2026 paper.
- **Weak at:** Custom licence; slower than a classic detector.
- **What people say:** A user fine-tuning Rex-Omni with SFT and GRPO on a small safety-equipment dataset found the detections poor, with wrong classes and misplaced boxes.
- **Links:** [Hugging Face](https://huggingface.co/IDEA-Research/Rex-Omni) · [Repo](https://github.com/IDEA-Research/Rex-Omni) · [Paper](https://arxiv.org/abs/2510.12798)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen2.5-VL-3B](../vision/video-question-answering-small-video-llms.md#qwen25-vl-3b)
- **Discussion:** [1](https://github.com/IDEA-Research/Rex-Omni/issues/41)
- **Popularity:** 1,647 GitHub stars · 66 Hugging Face likes · 9,298 recent downloads · licence on record: other

### SAM 3 (text-prompted detection)

**neural-model** · by Meta · 0.85B params · needs about 6 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: SAM License (custom; free use, redistribution with the licence and acknowledgement; gated on Hugging Face) · released 2025-11 · active

- **What it does:** Given a short noun phrase it finds every matching instance in the image and returns boxes and masks, using a presence token to separate similar prompts and a decoupled detector and tracker.
- **Good at:** Far better exhaustive open-vocabulary detection than earlier open models, usable as a teacher for distillation.
- **Weak at:** Heavy (about 850M parameters, CUDA 12.6+ in the reference repo); about 4 s latency per frame was reported; each prompt is limited to 32 tokens.
- **What people say:** An HN commenter who builds a climbing-hold detector said its zero-shot text-prompted detection is a huge step ahead of older zero-shot detectors and of Gemini and Qwen, and useful as a teacher. Roboflow staff on the same thread predicted it would become the 'GPT moment for vision' for rapid prototyping and distillation.
- **Links:** [Hugging Face](https://huggingface.co/facebook/sam3) · [Repo](https://github.com/facebookresearch/sam3) · [Home](https://ai.meta.com/sam3/)
- **Family** (as declared on Hugging Face): others here built on it: [SAM3-CPU and ONNX/MLX/GGUF ports of SAM 3](../vision/promptable-segmentation-cut-out-by-click-or-text.md#sam3-cpu-and-onnxmlxgguf-ports-of-sam-3)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45982073) · [2](https://docs.comfy.org/tutorials/utility/video-segment-sam3)
- **Popularity:** 12,449 GitHub stars · 7,706 Hugging Face likes · 1,595,408 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “SAM 3 is a unified foundation model for promptable segmentation in images and videos.” [source](https://github.com/facebookresearch/sam3)

### VLX-Seek 1.5 (10B) and 1.6 (0.6B, 3B)

**neural-model** · by OmAI Lab · 0.6B / 3B / 10B params · needs about 1 GB of memory (estimate) · runs on nvidia, apple · licence: OmAI Model License v1.0 (custom) · released 2026-07 · active

- **What it does:** Embodied-perception VLM that grounds targets by selecting and referring to region proposals instead of generating coordinates, with 1.6 adding cross-image exemplar prompts (RT-ICL) in 0.6B and 3B edge sizes.
- **Good at:** Drone, robot and surveillance views where it should refuse to ground absent objects; exemplar-image prompts.
- **Weak at:** The 10B needs about 6-8 GB at 4-bit; the 1.6 weights were not clearly released at the time of reading; custom licence.
- **What people say:** Users praise the 10B version but ask for the smaller 0.6B and 3B sizes to be released, along with Apple Silicon (MPS) support. Negated referring prompts, such as not inside the blue box, reportedly select the wrong object.
- **Links:** [Hugging Face](https://huggingface.co/omlab/VLX-Seek-1.5-10B) · [Repo](https://github.com/om-ai-lab/VLX-Seek) · [Home](https://om-ai-lab.github.io/2026_11_18_vlx_seek_1_6_en.html)
- **Discussion:** [1](https://github.com/om-ai-lab/VLX-Seek/issues/19) · [2](https://github.com/om-ai-lab/VLX-Seek/issues/10) · [3](https://github.com/om-ai-lab/VLX-Seek/issues/3)
- **Popularity:** 2,469 GitHub stars · 51 Hugging Face likes · 48,913 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “VLX-Seek-1.5-10B is the open-source 10B model in the VLX-Seek 1.5 family, designed for fine-grained perception and visual grounding in embodied scenarios.” [source](https://huggingface.co/omlab/VLX-Seek-1.5-10B)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It targets practical settings such as drones, robots, robotic dogs, surveillance cameras, inspection systems, and other edge-side visual intelligence applications where a model must identify what is present, localize the right instance, and avoid grounding objects that are absent.” [source](https://huggingface.co/omlab/VLX-Seek-1.5-10B)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The model is optimized for fine-grained visual grounding, but it may still make mistakes under severe occlusion, extreme blur, very low resolution, unusual sensor artifacts, or highly ambiguous referring expressions.” [source](https://huggingface.co/omlab/VLX-Seek-1.5-10B)

### WeDetect and WeDetect-Ref

**neural-model** · by WeChat CV (Tencent) · plus a 4.8B referring model params · needs about 1 GB of memory (estimate) · runs on nvidia · licence: GPL-3.0 · released 2025-12 · active

- **What it does:** Treats open-vocabulary detection as retrieval over precomputed text embeddings for fast inference (CVPR 2026), with a 4B referring variant.
- **Good at:** Fast text-free inference once the vocabulary is encoded.
- **Weak at:** GPL-3.0; early.
- **What people say:** Users report low recall for common classes such as person on a new dataset, dependency conflicts at install, and low-confidence or empty output from the demo at default thresholds. Several ask whether training configs or fine-tuning code will be released.
- **Links:** [Hugging Face](https://huggingface.co/fushh7/WeDetect) · [Repo](https://github.com/WeChatCV/WeDetect) · [Paper](https://arxiv.org/abs/2512.12309)
- **Discussion:** [1](https://github.com/WeChatCV/WeDetect/issues/30) · [2](https://github.com/WeChatCV/WeDetect/issues/4) · [3](https://github.com/WeChatCV/WeDetect/issues/26) · [4](https://github.com/WeChatCV/WeDetect/issues/9) · [5](https://github.com/WeChatCV/WeDetect/issues/3)
- **Popularity:** 319 GitHub stars · 6 Hugging Face likes · licence on record: gpl-3.0

### WeVisOne-VL (2B, 4B)

**neural-model** · by Tencent WeChat Vision · 2.4B / 4.8B params · needs about 2.5 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** Qwen3-VL-based unified perception model for open-vocabulary detection, referring localisation, counting, pointing, OCR, referring segmentation and alpha matting with a 9.6M-parameter pixel decoder.
- **Good at:** One small model for boxes, points, masks and matting.
- **Weak at:** Very new; requires its own inference package.
- **What people say:** Users praise the zero-shot COCO and LVIS detection results and want fine-tuning code plus a recipe for detection-only training. Another asks for a ModelScope copy of the model file.
- **Links:** [Hugging Face](https://huggingface.co/tencent/WeVisOne-VL-4B) · [Repo](https://github.com/Tencent/WeVisOne-VL)
- **Discussion:** [1](https://github.com/Tencent/WeVisOne-VL/issues/7) · [2](https://github.com/Tencent/WeVisOne-VL/issues/6)
- **Popularity:** 1,333 GitHub stars · 137 Hugging Face likes · 34,586 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “The release is intended for research in visual grounding, referring localization, pointing, counting, OCR localization, referring segmentation, and image matting.” [source](https://huggingface.co/tencent/WeVisOne-VL-4B)

### YOLOE and YOLOE-26

**neural-model** · by Tsinghua (THU-MIG); Ultralytics integration · 5M-60M params · needs about 0.5 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: AGPL-3.0 · released 2025-03 · maintained

- **What it does:** YOLO family detection plus segmentation that accepts text prompts, visual prompts or prompt-free mode, now also in a YOLO26-based seg variant.
- **Good at:** Fast text, visual and prompt-free detection in one real-time model; Ultralytics tooling and exports.
- **Weak at:** AGPL-3.0.
- **What people say:** Users who fine-tune YOLOE on their own class counts hit tensor shape errors in both training and inference. Others ask how to train the visual-prompt variant on YOLO-format bounding boxes and how to reproduce reported accuracy.
- **Links:** [Hugging Face](https://huggingface.co/jameslahm/yoloe) · [Repo](https://github.com/THU-MIG/yoloe) · [Paper](https://arxiv.org/abs/2503.07465)
- **Discussion:** [1](https://github.com/THU-MIG/yoloe/issues/128) · [2](https://github.com/THU-MIG/yoloe/issues/103) · [3](https://github.com/THU-MIG/yoloe/issues/39) · [4](https://github.com/THU-MIG/yoloe/issues/60)
- **Popularity:** 2,348 GitHub stars · 45 Hugging Face likes · 21,644 recent downloads · licence on record: agpl-3.0

### Kosmos-2

**neural-model** · by Microsoft · 1.66B params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2023-06 · superseded

- **What it does:** Early grounded multimodal model that returns captions with bounding boxes tied to phrases.
- **Good at:** Phrase grounding in a single small model.
- **Weak at:** Surpassed by Florence-2, Qwen3-VL and Moondream.
- **Research note (no link, unverified):** About 4.7M Hub downloads; kept in tutorials.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/kosmos-2-patch14-224)
- **Popularity:** 183 Hugging Face likes · 7,863 recent downloads · licence on record: mit

### YOLO-World

**neural-model** · by Tencent AI Lab (AILab-CVC) · 13M-110M params · needs about 0.5 GB of memory (estimate) · runs on nvidia, cpu, apple, npu · licence: GPL-3.0 (repo); Ultralytics port is AGPL-3.0 · released 2024-01 · stale

- **What it does:** YOLO detector with a CLIP text encoder so you can set the class list by prompt and then export an offline vocabulary for fast fixed-class inference.
- **Good at:** Real-time prompt-defined detection; mobile-robot production use was reported.
- **Weak at:** Repository last pushed February 2025; GPL/AGPL licensing.
- **What people say:** An HN commenter said they tested it in production on quadcopters and ground robots and it works really nicely; others noted the thread was a year old and asked about SAM.
- **Links:** [Hugging Face](https://huggingface.co/Bingsu/yolo-world-mirror) · [Repo](https://github.com/AILab-CVC/YOLO-World) · [Paper](https://arxiv.org/abs/2401.17270)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44146858)
- **Popularity:** 6,629 GitHub stars · 6 Hugging Face likes · 1,115,624 recent downloads · licence on record: agpl-3.0

## Where to watch

- huggingface.co/models?pipeline_tag=zero-shot-object-detection&sort=trending
- github.com/facebookresearch/sam3 and sam3.1 release notes
- IDEA Research, OmAI, NVIDIA Eagle and Tencent WeChat Vision repos
- Roboflow Playground model comparisons (vendor-run)
- arXiv cs.CV open-vocabulary detection (CVPR 2026 and ECCV 2026)
