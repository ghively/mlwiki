# Visual anomaly detection for industrial inspection (Anomalib: PatchCore, PaDiM, EfficientAD, WinCLIP)

*Family: [Vision](README.md) · 14 entries · maturity: mature · researched 2026-12-02*

Learns what 'normal' parts look like from good images only, then flags and localises anything that deviates, with no defect labels needed.

**Uses:** Surface defect detection on a production line; Spotting a missing component on a PCB; Quality screening where defects are rare and varied; Zero-shot first-pass inspection with no training images

## State of play

Anomalib (now under the Open Edge Platform org) is the umbrella library: a long list of image models (PatchCore, PaDiM, STFPM, FastFlow, CFlow, Reverse Distillation, EfficientAD, DRAEM, WinCLIP, plus recent entries such as AnomalyDINO, Dinomaly and a VLM-based detector) with training, benchmarking and OpenVINO/ONNX export. PatchCore remains the accuracy workhorse and EfficientAD the fast-on-CPU choice. Zero-shot methods (WinCLIP, AnomalyCLIP, AdaCLIP) need no good images but are less precise than a few-shot memory-bank model. Real-world friction is export mismatches (ONNX output differing from the torch engine) and the non-commercial licence of the MVTec benchmark images people test on. Models trained on your own good images are yours to use; check each backbone's licence.

## What's still missing

Benchmarks use the non-commercial MVTec/VisA images, so open weights are mostly train-your-own. Few maintained VLM-based anomaly models are small enough to deploy beyond a research setup. ONNX/OpenVINO parity is still a recurring bug source.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AdaCLIP](#adaclip) | neural-model | 3 GB | ≤16 GB | nvidia | MIT | maintained |
| [Anomalib](#anomalib) | library | 1 GB | ≤16 GB | cpu, nvidia, amd, npu | Apache-2.0 (check third-party-programs file for components) | active |
| [AnomalyCLIP](#anomalyclip) | neural-model | 3 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [AnomalyDINO](#anomalydino) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia | Check repo (in Anomalib under Apache-2.0) | active |
| [Dinomaly](#dinomaly) | neural-model | 3 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [EfficientAD](#efficientad) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, npu, phone | Apache-2.0 (Anomalib and the unofficial reimplementation) | maintained |
| [FastFlow / CFlow / STFPM / Reverse Distillation (Anomalib models)](#fastflow--cflow--stfpm--reverse-distillation-anomalib-models) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, npu | Apache-2.0 (via Anomalib) | maintained |
| [PaDiM](#padim) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, npu | Apache-2.0 (via Anomalib) | maintained |
| [PatchCore](#patchcore) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, amd | Apache-2.0 | maintained |
| [SimpleNet](#simplenet) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [WinCLIP](#winclip) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia | MIT (community re-implementation); Anomalib via \[clip\] extra | maintained |
| [DRAEM](#draem) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | MIT | stale |
| [Mahalanobis feature-distribution baseline](#mahalanobis-feature-distribution-baseline) | classical-method | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |
| [Segment-Any-Anomaly](#segment-any-anomaly) | library | 6 GB | ≤16 GB | nvidia | MIT | stale |

## Entries

### AdaCLIP

**neural-model** · by Caoyunkang et al. · ViT-L CLIP params · needs about 3 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2024-07 · maintained

- **What it does:** CLIP adapted with hybrid learnable prompts for zero-shot anomaly detection.
- **Good at:** Cross-dataset zero-shot results with a modest add-on.
- **Weak at:** Research code only.
- **What people say:** A GitHub issue reports a training crash, a RuntimeError about an in-place operation modifying a tensor needed for gradient computation.
- **Links:** [Repo](https://github.com/caoyunkang/AdaCLIP)
- **Discussion:** [1](https://github.com/caoyunkang/AdaCLIP/issues/2)
- **Popularity:** 319 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “AdaCLIP incorporates learnable prompts into CLIP and optimizes them through training on auxiliary annotated anomaly detection data.” [source](https://github.com/caoyunkang/AdaCLIP)

### Anomalib

**library** · by Open Edge Platform (Intel) · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, npu · licence: Apache-2.0 (check third-party-programs file for components) · released 2021-11 · active

- **What it does:** Library and CLI that trains, benchmarks and exports dozens of anomaly detection models, with OpenVINO and ONNX export and datamodules for MVTec-style folders.
- **Good at:** One API for many algorithms, Intel-hardware deployment, active releases (2.x line).
- **Weak at:** Export parity issues; a lot of models means choosing by trial.
- **What people say:** A recent bug report shows a PaDiM model giving different results via ONNX than via the training engine even on release 2.2.0; users otherwise praise the breadth.
- **Links:** [Repo](https://github.com/open-edge-platform/anomalib)
- **Discussion:** [1](https://github.com/open-edge-platform/anomalib/issues/2944)
- **Popularity:** 6,449 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Anomalib provides several ready-to-use implementations of anomaly detection algorithms described in the recent literature, as well as a set of tools that facilitate the development and implementation of custom models.” [source](https://github.com/open-edge-platform/anomalib)

### AnomalyCLIP

**neural-model** · by Zhejiang University · ViT-L CLIP params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2023-10 · maintained

- **What it does:** Learns object-agnostic text prompts so one CLIP model flags anomalies across domains without per-category training.
- **Good at:** Zero-shot generalisation from industrial to medical images.
- **Weak at:** Needs a GPU for comfortable speed; research code.
- **What people say:** Users report confusion about training loss values, a ROC AUC error on a dataset with only anomalous samples, and a mismatch between the paper's feature-list layers and the released scripts. One user asks why training on a custom dataset appears to read test-folder images.
- **Links:** [Repo](https://github.com/zqhang/AnomalyCLIP)
- **Discussion:** [1](https://github.com/zqhang/AnomalyCLIP/issues/16) · [2](https://github.com/zqhang/AnomalyCLIP/issues/36) · [3](https://github.com/zqhang/AnomalyCLIP/issues/82) · [4](https://github.com/zqhang/AnomalyCLIP/issues/44)
- **Popularity:** 684 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/zqhang/AnomalyCLIP/issues/15)

### AnomalyDINO

**neural-model** · by Horwitz and Hoshen (also in Anomalib) · DINOv2 ViT-S/B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Check repo (in Anomalib under Apache-2.0) · released 2024-05 · active

- **What it does:** Few-shot, training-free patch matching with DINOv2 features and a memory bank, effective with only a handful of normal images.
- **Good at:** Few-shot inspection with no training loop.
- **Weak at:** Not yet widely deployed; mostly research.
- **Research note (no link, unverified):** The GitHub tracker is the main public discussion.
- **Links:** [Repo](https://github.com/open-edge-platform/anomalib)
- **Popularity:** 6,449 GitHub stars · licence on record: Apache-2.0

### Dinomaly

**neural-model** · by Guo et al. · DINOv2 ViT-S/B/L params · needs about 3 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-05 · active

- **What it does:** Multi-class unsupervised anomaly detection using a DINOv2 encoder and a simple decoder: one model for many product types.
- **Good at:** Single model across categories instead of one model per product.
- **Weak at:** ViT size; GPU recommended.
- **What people say:** Praised as a minimalist design that gets strong results. One GitHub issue reports that swapping the DINOv2 encoder for DINOv3 significantly reduced performance.
- **Links:** [Repo](https://github.com/guojiajeremy/Dinomaly)
- **Discussion:** [1](https://github.com/guojiajeremy/Dinomaly/issues/21)
- **Popularity:** 559 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “In this paper, we introduce a minimalistic reconstruction-based anomaly detection framework, namely Dinomaly, which leverages pure Transformer architectures without relying on complex designs, additional modules, or specialized tricks.” [source](https://github.com/guojiajeremy/Dinomaly)

### EfficientAD

**neural-model** · by MVTec (paper); implementations in Anomalib · ~8M (small) to ~16M (medium) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, npu, phone · licence: Apache-2.0 (Anomalib and the unofficial reimplementation) · released 2023-03 · maintained

- **What it does:** Student-teacher plus autoencoder design that runs at millisecond latency per image.
- **Good at:** Real-time on CPU or small GPU, small model, strong for the speed.
- **Weak at:** Training is slower to tune; sensitive to input-size settings.
- **Research note (no link, unverified):** A widely-commented Anomalib bug is a padded-input-size error from EfficientAD with unusual image sizes.
- **Links:** [Hugging Face](https://huggingface.co/thangkt/visionqc-efficientad-medium-pcb1) · [Repo](https://github.com/nelson1425/EfficientAD) · [Paper](https://arxiv.org/abs/2303.14535)
- **Popularity:** 462 GitHub stars · 15 recent downloads · licence on record: Apache-2.0

### FastFlow / CFlow / STFPM / Reverse Distillation (Anomalib models)

**neural-model** · by various · 10M-80M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, npu · licence: Apache-2.0 (via Anomalib) · released 2020-2022 · maintained

- **What it does:** Normalizing-flow, student-teacher and reverse-distillation detectors all available through one Anomalib config.
- **Good at:** Mid-range accuracy and speed options once PatchCore is too slow or large.
- **Weak at:** Each one needs hyperparameter tuning per dataset.
- **Research note (no link, unverified):** The GitHub tracker is the main public discussion.
- **Links:** [Repo](https://github.com/open-edge-platform/anomalib)
- **Popularity:** 6,449 GitHub stars · licence on record: Apache-2.0

### PaDiM

**neural-model** · by Defard et al. (paper); Anomalib implementation · ResNet or WideResNet backbone params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, npu · licence: Apache-2.0 (via Anomalib) · released 2020-11 · maintained

- **What it does:** Fits a Gaussian per patch position over pretrained features and scores by Mahalanobis distance.
- **Good at:** Very simple and fast to fit, no gradient training.
- **Weak at:** Needs aligned objects; memory heavy at high resolution.
- **What people say:** Shows up in an Anomalib ONNX-versus-engine mismatch report.
- **Links:** [Repo](https://github.com/open-edge-platform/anomalib)
- **Discussion:** [1](https://github.com/open-edge-platform/anomalib/issues/2944)
- **Popularity:** 6,449 GitHub stars · licence on record: Apache-2.0

### PatchCore

**neural-model** · by Amazon Science · WideResNet-50 backbone (~69M) + memory bank params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd · licence: Apache-2.0 · released 2021-06 · maintained

- **What it does:** Stores a coreset of patch features from normal images and scores test patches by nearest-neighbour distance.
- **Good at:** Top-tier accuracy with few normal images; localises defects.
- **Weak at:** Memory bank grows with image count; nearest-neighbour search slows on CPU; no defect semantics.
- **Research note (no link, unverified):** The original reference repo draws questions on training and re-implementation details; most people actually use the Anomalib version.
- **Links:** [Repo](https://github.com/amazon-science/patchcore-inspection)
- **Popularity:** 1,464 GitHub stars · licence on record: Apache-2.0

### SimpleNet

**neural-model** · by Liu et al. · ~13M head on WideResNet-50 params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023-03 · maintained

- **What it does:** Adds Gaussian noise in feature space to train a small discriminator that separates normal from perturbed features.
- **Good at:** Fast inference with strong accuracy for its size.
- **Weak at:** Needs training (unlike pure memory-bank methods).
- **What people say:** A GitHub issue (in Chinese) reports poor results when training SimpleNet on the MVTec dataset and asks what causes it and how to fix it.
- **Links:** [Repo](https://github.com/DonaldRR/SimpleNet)
- **Discussion:** [1](https://github.com/DonaldRR/SimpleNet/issues/32)
- **Popularity:** 610 GitHub stars · licence on record: MIT

### WinCLIP

**neural-model** · by AWS AI (paper); Anomalib and community ports · ViT-B CLIP (~150M) params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT (community re-implementation); Anomalib via \[clip\] extra · released 2023-03 · maintained

- **What it does:** Zero-/few-shot anomaly classification and segmentation by comparing windowed CLIP image features with 'normal' and 'damaged' text prompts.
- **Good at:** Works with zero training images; prompts can be edited per product.
- **Weak at:** Coarser localisation and lower precision than memory-bank methods.
- **What people say:** One user reported that the WinCLIP code did not reproduce the paper's results and asked for the parameter settings used.
- **Links:** [Repo](https://github.com/caoyunkang/WinClip)
- **Discussion:** [1](https://github.com/caoyunkang/WinClip/issues/4)
- **Popularity:** 436 GitHub stars · licence on record: MIT

### DRAEM

**neural-model** · by Zavrtanik et al. · ~100M params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2021-08 · stale

- **What it does:** Reconstruction plus discriminative network trained on synthetically generated anomalies.
- **Good at:** Uses simulated defects so it can learn what a defect looks like.
- **Weak at:** Needs texture sources for the synthetic anomalies; tuning heavy.
- **Research note (no link, unverified):** The GitHub tracker is the main public discussion.
- **Links:** [Repo](https://github.com/VitjanZ/DRAEM)
- **Popularity:** 301 GitHub stars · licence on record: MIT

### Mahalanobis feature-distribution baseline

**classical-method** · by Rippel et al. / community · pretrained CNN + Gaussian params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2020-07 · stale

- **What it does:** Fit one multivariate Gaussian to pretrained CNN features of normal images and score by Mahalanobis distance.
- **Good at:** A statistical baseline you can implement in a few lines with scikit-learn or numpy.
- **Weak at:** Coarse localisation; assumes aligned images.
- **Research note (no link, unverified):** The GitHub tracker is the main public discussion.
- **Links:** [Repo](https://github.com/byungjae89/MahalanobisAD-pytorch)
- **Popularity:** 139 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “This paper presents an anomaly detection approach that consists of fitting a multivariate Gaussian to normal data in the pre-trained deep feature representations, using Mahalanobis distance as anomaly score.” [source](https://github.com/byungjae89/MahalanobisAD-pytorch)

### Segment-Any-Anomaly

**library** · by Caoyunkang et al. · chains Grounding DINO + SAM params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2023-04 · stale

- **What it does:** Training-free pipeline: Grounding DINO proposes anomaly boxes from text, SAM refines masks, with hybrid prompt regularisation.
- **Good at:** No training and an explainable text prompt.
- **Weak at:** Heavy for an inspection line; hand-tuned prompts.
- **Research note (no link, unverified):** The GitHub tracker is the main public discussion.
- **Links:** [Repo](https://github.com/caoyunkang/Segment-Any-Anomaly)
- **Popularity:** 837 GitHub stars · licence on record: MIT

## Where to watch

- github.com/open-edge-platform/anomalib
- arXiv: cs.CV 'anomaly detection' + MVTec AD 2
- r/computervision
- r/MachineLearning
