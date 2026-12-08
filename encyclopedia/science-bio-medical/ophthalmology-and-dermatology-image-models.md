# Ophthalmology and dermatology image models

*Family: [Science, bio & medical](README.md) · 8 entries · maturity: moving-fast · researched 2026-12-02*

Classify or embed retinal photographs, OCT scans and skin-lesion photos so a small head can grade disease, flag urgent cases or retrieve similar images.

**Uses:** diabetic retinopathy and glaucoma grading from fundus photos; OCT disease classification; skin lesion triage and similar-image search; retinal vessel and optic-disc measurement; embeddings for few-label fine-tuning

## State of play

Open foundation models exist for both fields but are mostly gated or non-commercial research releases. RETFound (retina) is a large MAE-pretrained ViT with CFP, OCT and newer DINOv2 and DINOv3 variants; Google's Derm Foundation is an embedding model released under its Health AI Developer Foundations terms. PanDerm, MONET and FLAIR are research CLIP-style models with code on GitHub. Most practical local work is still fine-tuning a small CNN or ViT on public sets (ISIC, HAM10000, Kermany OCT, IDRiD), and the Hub is full of such community fine-tunes of uneven quality. Regulation and dataset bias are the main non-technical constraints; none of these are medical devices.

## What's still missing

No fully open (permissive and ungated) dermatology foundation model that clearly runs locally with a ready classifier; most weights are gated or non-commercial.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AutoMorph](#automorph) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [Community skin-lesion and OCT classifiers (ISIC, HAM10000, Kermany OCT fine-tunes)](#community-skin-lesion-and-oct-classifiers-isic-ham10000-kermany-oct-fine-tunes) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple, browser | varies per repo | maintained |
| [Derm Foundation](#derm-foundation) | neural-model | ? | ? | cpu, nvidia | Health AI Developer Foundations terms (gated; not a standard open licence) | maintained |
| [FLAIR (retina vision-language)](#flair-retina-vision-language) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [PanDerm](#panderm) | neural-model | ? | ? | nvidia | see repo (no SPDX licence shown) | maintained |
| [RETFound (CFP, OCT and DINOv2/DINOv3 variants)](#retfound-cfp-oct-and-dinov2dinov3-variants) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | non-commercial research licence; gated on the Hub (read the repo LICENSE) | active |
| [MONET](#monet) | neural-model | ? | ? | nvidia, cpu | see repo (no SPDX licence shown) | stale |
| [VisionFM](#visionfm) | neural-model | ? | ? | nvidia | see repo (custom terms) | stale |

## Entries

### AutoMorph

**neural-model** · by Zhou et al. (Moorfields / UCL) · several small CNNs params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2022-05 · maintained

- **What it does:** Automated pipeline for fundus photos: image quality check, vessel segmentation, artery-vein and optic-disc segmentation, then vascular feature calculation.
- **Good at:** End-to-end measurement pipeline from the same group as RETFound; useful features for epidemiological work.
- **Weak at:** Older TensorFlow/PyTorch mix; last update mid-2025.
- **What people say:** One user reported that many generated CSV files were missing from the output folder after running the pipeline on an M3 machine.
- **Links:** [Repo](https://github.com/rmaphoh/AutoMorph)
- **Discussion:** [1](https://github.com/rmaphoh/AutoMorph/issues/14)
- **Popularity:** 173 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/rmaphoh/AutoMorph/pull/1) · [2](https://github.com/rmaphoh/AutoMorph/issues/12)

### Community skin-lesion and OCT classifiers (ISIC, HAM10000, Kermany OCT fine-tunes)

**neural-model** · by community · 5M to 90M (EfficientNet, Swin, ViT, DenseNet) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: varies per repo · released 2023 · maintained

- **What it does:** Hub-hosted image classifiers fine-tuned on public skin-lesion and retinal-OCT datasets; useful for demos, teaching and baselines.
- **Good at:** Tiny and instantly runnable; easy to adapt.
- **Weak at:** Quality and dataset provenance vary widely; trained on public sets that can have known label and skin-tone bias; not for clinical use.
- **Research note (no link, unverified):** Search results show dozens of small fine-tunes with few downloads; treat them as examples, not tools.
- **Links:** [Hugging Face](https://huggingface.co/zireael08/swin-skin-lesion_v2)
- **Family** (as declared on Hugging Face): fine-tuned from [microsoft/swin-base-patch4-window7-224](https://huggingface.co/microsoft/swin-base-patch4-window7-224)
- **Popularity:** 131 recent downloads

### Derm Foundation

**neural-model** · by Google (Health AI Developer Foundations) · unknown (TensorFlow SavedModel) params · memory need unknown · runs on cpu, nvidia · licence: Health AI Developer Foundations terms (gated; not a standard open licence) · released 2024-11 · maintained

- **What it does:** Skin-image embedding model: feed it a photo and get a vector for training a small classifier with few labelled images.
- **Good at:** Strong starting point for custom skin classifiers with little data; runs through TensorFlow Serving.
- **Weak at:** Gated terms rather than an open licence; embedding only, no diagnosis head; TensorFlow stack.
- **Research note (no link, unverified):** No Hub discussion threads exist; Google describes it as a research tool and not for clinical use.
- **Links:** [Hugging Face](https://huggingface.co/google/derm-foundation)
- **Popularity:** 111 Hugging Face likes · 188 recent downloads · licence on record: other

### FLAIR (retina vision-language)

**neural-model** · by Silva-Rodriguez et al. · CLIP-style ResNet-50 plus text encoder (not checked) params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2023-07 · maintained

- **What it does:** Foundation language-image model of the retina trained on fundus photos with expert-knowledge text descriptions; supports zero-shot and few-shot classification.
- **Good at:** Apache-2.0; text-prompted fundus classification; small enough for CPU experiments.
- **Weak at:** Fundus photos only (no OCT); modest community.
- **What people say:** One user using the released pretrained weights could not reproduce the zero-shot MESSIDOR results.
- **Links:** [Repo](https://github.com/jusiro/FLAIR)
- **Discussion:** [1](https://github.com/jusiro/FLAIR/issues/7)
- **Popularity:** 194 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/jusiro/FLAIR/issues/3) · [2](https://github.com/jusiro/FLAIR/issues/4)

### PanDerm

**neural-model** · by Monash / collaborators (Yan et al.) · unknown (ViT-based) params · memory need unknown · runs on nvidia · licence: see repo (no SPDX licence shown) · released 2024-10 · maintained

- **What it does:** Multimodal dermatology foundation model pretrained on millions of clinical, dermoscopic, pathology and total-body photographs.
- **Good at:** Covers several skin imaging types in one model; code and weights from a published Nature Medicine paper.
- **Weak at:** Licence unclear from repo metadata; research-code quality.
- **Links:** [Repo](https://github.com/SiyuanYan1/PanDerm)
- **Popularity:** 180 GitHub stars
- **Discussions that name it:** [1](https://github.com/SiyuanYan1/PanDerm/issues/2) · [2](https://github.com/SiyuanYan1/PanDerm/issues/5)

### RETFound (CFP, OCT and DINOv2/DINOv3 variants)

**neural-model** · by Moorfields / UCL (Zhou, Keane and colleagues) · about 303M (ViT-L) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: non-commercial research licence; gated on the Hub (read the repo LICENSE) · released 2023-01 · active

- **What it does:** Retinal foundation model pretrained with masked autoencoding on about a million retinal images, plus newer variants trained with DINOv2 and DINOv3; fine-tune it for disease classification or systemic-disease prediction.
- **Good at:** Label-efficient fine-tuning for fundus and OCT tasks; several ready checkpoints (natural-image start, CFP, OCT, Moorfields); active repo with new backbones.
- **Weak at:** Gated, non-commercial; the pretraining checkpoint file is about 4 GB; needs fine-tuning, no zero-shot head.
- **What people say:** One user could not find the RETFound_cfp checkpoint file and asked how to download it.
- **Links:** [Hugging Face](https://huggingface.co/YukunZhou/RETFound_mae_natureCFP) · [Repo](https://github.com/rmaphoh/RETFound_MAE)
- **Discussion:** [1](https://github.com/rmaphoh/RETFound/issues/9)
- **Popularity:** 698 GitHub stars · 126 Hugging Face likes · 282 recent downloads
- **Discussions that name it:** [1](https://github.com/rmaphoh/RETFound/issues/33) · [2](https://github.com/rmaphoh/RETFound/issues/36) · [3](https://github.com/rmaphoh/RETFound/issues/47)

### MONET

**neural-model** · by Lee Lab (University of Washington) · CLIP ViT-L class (not checked) params · memory need unknown · runs on nvidia, cpu · licence: see repo (no SPDX licence shown) · released 2023-06 · stale

- **What it does:** Image-text model for dermatology trained on images paired with medical-literature captions, used to annotate concepts in skin images without extra labels.
- **Good at:** Concept-level annotation of skin images; text prompts.
- **Weak at:** Not updated since 2025-04; unclear licence.
- **Links:** [Repo](https://github.com/suinleelab/MONET)
- **Popularity:** 89 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “MONET is an image-text foundation model trained on 105,550 dermatological images paired with natural language descriptions from a large collection of medical literature.” “MONET enables AI transparency across the entire AI system development pipeline from building inherently interpretable models to dataset and model auditing.” [source](https://github.com/suinleelab/MONET)
- **Discussions that name it:** [1](https://github.com/suinleelab/MONET/issues/10) · [2](https://github.com/suinleelab/MONET/issues/9)

### VisionFM

**neural-model** · by CUHK ABILab · ViT-based (several modality encoders) params · memory need unknown · runs on nvidia · licence: see repo (custom terms) · released 2023-12 · stale

- **What it does:** Multimodal ophthalmic foundation model with separate encoders for fundus, OCT and other eye imaging.
- **Good at:** Several eye-imaging modalities in one release.
- **Weak at:** Unclear licence; no update since mid-2025.
- **Links:** [Repo](https://github.com/ABILab-CUHK/VisionFM)
- **Popularity:** 135 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “The official implementation of VisionFM - a multimodal multitask vision foundation model, pre-trained using 3.4 million ophthalmic images from over 0.5 million subjects to enable generalist ophthalmic artificial intelligence.” [source](https://github.com/ABILab-CUHK/VisionFM)
- **Discussions that name it:** [1](https://github.com/ABILab-CUHK/VisionFM/issues/4)

## Where to watch

- huggingface.co/google (Health AI Developer Foundations)
- github.com/rmaphoh
- ISIC Archive challenge pages
- r/ophthalmology and r/dermatology (clinician views)
