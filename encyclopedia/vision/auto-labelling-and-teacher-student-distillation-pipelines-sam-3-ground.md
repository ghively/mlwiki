# Auto-labelling and teacher-student distillation pipelines (SAM 3, Grounding DINO, autodistill to a tiny closed-set model)

*Family: [Vision](README.md) · 10 entries · maturity: moving-fast · researched 2026-12-02*

Uses big open-vocabulary models to label images automatically, then trains a small fast closed-set detector or segmenter on those labels so you can deploy something tiny.

**Uses:** Starting a detector with zero hand labels; Pre-annotating a dataset for human review; Distilling a heavy grounding model into a YOLO for an edge box; Bootstrapping masks for video datasets

## State of play

The standard recipe is: prompt a foundation model (Grounding DINO or Florence-2 for boxes, SAM 2 or SAM 3 for masks) with class names, review the labels, train a YOLO or RT-DETR on them. Autodistill packaged that as a plugin framework; Grounded-SAM and Grounded-SAM-2 are the underlying chains; SAM 3 adds native concept prompts so one model can name-and-mask. Annotation UIs (CVAT, X-AnyLabeling, Label Studio with an ML backend) embed these models for human-in-the-loop correction. Honest limits: rare or fine-grained classes labelled by the teacher come out wrong, and the student inherits the errors, so people still review a sample.

## What's still missing

No single open, small teacher is reliable on rare or fine-grained classes; every pipeline still needs a human review step. SAM 3 weights are gated under a custom licence.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [autodistill](#autodistill) | library | 4 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 | maintained |
| [CVAT](#cvat) | tool-app | 2 GB | ≤16 GB | nvidia, cpu | MIT | active |
| [FiftyOne (with model zoo)](#fiftyone-with-model-zoo) | library | 1 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Grounded-SAM-2](#grounded-sam-2) | library | 6 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [Label Studio ML backend](#label-studio-ml-backend) | library | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [Lightly Train (distillation pretraining)](#lightly-train-distillation-pretraining) | library | 8 GB | ≤16 GB | nvidia | AGPL-3.0 | active |
| [SAM 3 (Segment Anything with concepts)](#sam-3-segment-anything-with-concepts) | neural-model | 4 GB | ≤16 GB | nvidia | SAM licence (gated on Hugging Face; Meta custom terms) | active |
| [Ultralytics auto_annotate](#ultralytics-auto_annotate) | library | 4 GB | ≤16 GB | nvidia, cpu | AGPL-3.0 | active |
| [X-AnyLabeling](#x-anylabeling) | tool-app | 2 GB | ≤16 GB | nvidia, cpu, apple | GPL-3.0 | active |
| [Grounded-Segment-Anything](#grounded-segment-anything) | library | 6 GB | ≤16 GB | nvidia | Apache-2.0 | stale |

## Entries

### autodistill

**library** · by Roboflow (autodistill org) · needs about 4 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 · released 2023-06 · maintained

- **What it does:** Plugin framework: a base model (Grounding DINO, SAM, Florence-2, CLIP and others) labels images from an ontology, then a target model (YOLO, RT-DETR and others) is trained.
- **Good at:** Images in, small deployable model out, with minimal code.
- **Weak at:** Quality depends on the teacher; unusual objects (the example given was electronic components) often yield empty label folders.
- **What people say:** Issues are mostly environment errors and questions about labelling uncommon classes; one user reported no labels produced for sockets and ICs.
- **Links:** [Repo](https://github.com/autodistill/autodistill)
- **Discussion:** [1](https://github.com/autodistill/autodistill/issues/130)
- **Popularity:** 2,808 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45984797) · [2](https://news.ycombinator.com/item?id=45981400)

### CVAT

**tool-app** · by CVAT.ai (originally Intel) · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2018-06 · active

- **What it does:** Self-hostable annotation platform with auto-annotation via serverless functions running models such as SAM and YOLO.
- **Good at:** Team annotation with model assistance on your own server.
- **Weak at:** Heavier to host than a desktop labeller.
- **Research note (no link, unverified):** A long-standing standard for self-hosted labelling.
- **Links:** [Repo](https://github.com/cvat-ai/cvat)
- **Popularity:** 17,249 GitHub stars · licence on record: MIT
- **When to use it, from the project's page** (picked by a model, not rewritten): “CVAT Community supports image, video, audio, and 3D (point cloud) annotation workflows.” [source](https://github.com/cvat-ai/cvat)

### FiftyOne (with model zoo)

**library** · by Voxel51 · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2020-04 · active

- **What it does:** Dataset curation tool that applies zoo models (including open-vocabulary detectors) to label a dataset and surfaces label errors.
- **Good at:** Reviewing and fixing auto-labels before training.
- **Weak at:** Not a labeller by itself.
- **Research note (no link, unverified):** The GitHub tracker is the main public discussion.
- **Links:** [Repo](https://github.com/voxel51/fiftyone)
- **Popularity:** 11,368 GitHub stars · licence on record: Apache-2.0

### Grounded-SAM-2

**library** · by IDEA-Research · needs about 6 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-08 · maintained

- **What it does:** Same idea on SAM 2 so labels propagate across video frames, with Grounding DINO or Florence-2 as the grounder.
- **Good at:** Labelling video clips with consistent instance IDs.
- **Weak at:** Heavy; still a research repo.
- **Research note (no link, unverified):** The GitHub tracker is the main public discussion.
- **Links:** [Repo](https://github.com/IDEA-Research/Grounded-SAM-2)
- **Popularity:** 3,827 GitHub stars · licence on record: Apache-2.0

### Label Studio ML backend

**library** · by HumanSignal · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2020-04 · active

- **What it does:** Boilerplates for wiring a model (SAM, Grounding DINO, YOLO) into Label Studio for pre-annotation.
- **Good at:** Fits an existing Label Studio workflow.
- **Weak at:** You maintain the model glue yourself.
- **Research note (no link, unverified):** The GitHub tracker is the main public discussion.
- **Links:** [Repo](https://github.com/HumanSignal/label-studio-ml-backend)
- **Popularity:** 1,117 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The Label Studio ML backend is an SDK that lets you wrap your machine learning code and turn it into a web server.” [source](https://github.com/HumanSignal/label-studio-ml-backend)

### Lightly Train (distillation pretraining)

**library** · by Lightly AI · needs about 8 GB of memory (estimate) · runs on nvidia · licence: AGPL-3.0 · released 2025-04 · active

- **What it does:** Training toolkit that distils large vision foundation models (DINOv3) into YOLO, RT-DETR and ViT students on your unlabelled images.
- **Good at:** Making a small model good without labels.
- **Weak at:** AGPL; needs a real GPU for the teacher.
- **Research note (no link, unverified):** The GitHub tracker is the main public discussion.
- **Links:** [Repo](https://github.com/lightly-ai/lightly-train)
- **Popularity:** 1,752 GitHub stars · licence on record: AGPL-3.0

### SAM 3 (Segment Anything with concepts)

**neural-model** · by Meta · 860M params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: SAM licence (gated on Hugging Face; Meta custom terms) · released 2025-11 · active

- **What it does:** Promptable segmentation that accepts a short noun phrase or exemplar and returns every matching instance with masks, plus video tracking.
- **Good at:** One model to name and mask all instances, extremely popular as a labeller.
- **Weak at:** Gated weights and custom licence; no official ONNX/TensorRT export yet.
- **What people say:** Tens of millions of downloads; the second most-commented issue asks Meta for official ONNX and TensorRT export scripts for edge deployment.
- **Links:** [Hugging Face](https://huggingface.co/facebook/sam3) · [Repo](https://github.com/facebookresearch/sam3)
- **Family** (as declared on Hugging Face): others here built on it: [SAM3-CPU and ONNX/MLX/GGUF ports of SAM 3](../vision/promptable-segmentation-cut-out-by-click-or-text.md#sam3-cpu-and-onnxmlxgguf-ports-of-sam-3)
- **Discussion:** [1](https://github.com/facebookresearch/sam3/issues/224)
- **Popularity:** 12,449 GitHub stars · 7,706 Hugging Face likes · 1,595,408 recent downloads · licence on record: other

### Ultralytics auto_annotate

**library** · by Ultralytics · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: AGPL-3.0 · released 2023-10 · active

- **What it does:** Built-in helper that runs a YOLO detector plus SAM to write segmentation labels for a folder of images.
- **Good at:** Fastest route when the teacher is a COCO-trained YOLO.
- **Weak at:** Limited to the teacher's classes.
- **Research note (no link, unverified):** The GitHub tracker is the main public discussion.
- **Links:** [Repo](https://github.com/ultralytics/ultralytics)
- **Popularity:** 63,976 GitHub stars · licence on record: AGPL-3.0

### X-AnyLabeling

**tool-app** · by CVHub · needs about 2 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: GPL-3.0 · released 2023-05 · active

- **What it does:** Free desktop annotation app that runs YOLO, SAM, Grounding DINO and other models locally for assisted labelling and exports to YOLO/COCO.
- **Good at:** Offline labelling with built-in model-assisted annotation.
- **Weak at:** Some exports and model plugins break across versions.
- **Research note (no link, unverified):** A busy issue tracker: complaints about empty 0 KB YOLO label exports and segmentation errors alongside many feature requests.
- **Links:** [Repo](https://github.com/CVHub520/X-AnyLabeling)
- **Popularity:** 11,090 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “X-AnyLabeling is a lightweight, efficient, and unified cross-platform desktop application for AI-assisted annotation of text, image, video, point cloud, and multimodal data.” [source](https://github.com/CVHub520/X-AnyLabeling)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Covers tasks such as 2D image classification, object detection, instance segmentation, pose estimation, oriented object detection, multi-object tracking, optical character recognition, lane annotation, image captioning, visual question answering, document parsing, and 3D point clouds.” [source](https://github.com/CVHub520/X-AnyLabeling)

### Grounded-Segment-Anything

**library** · by IDEA-Research · needs about 6 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2023-04 · stale

- **What it does:** Original chain combining Grounding DINO with SAM (and Stable Diffusion, RAM tagging demos) for text-to-box-to-mask labelling.
- **Good at:** The reference pipeline; countless forks and tutorials.
- **Weak at:** Superseded by Grounded-SAM-2; setup is fiddly (CUDA builds).
- **Research note (no link, unverified):** High star count (17k+) and the origin of most Grounded-SAM tutorials.
- **Links:** [Repo](https://github.com/IDEA-Research/Grounded-Segment-Anything)
- **Popularity:** 17,802 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42820432) · [2](https://news.ycombinator.com/item?id=41105030)

## Where to watch

- github.com/autodistill
- github.com/facebookresearch/sam3
- github.com/IDEA-Research
- github.com/voxel51/fiftyone
- r/computervision
