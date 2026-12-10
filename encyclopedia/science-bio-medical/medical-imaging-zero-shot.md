# Medical imaging zero-shot

*Family: [Science, bio & medical](README.md) · 30 entries · maturity: moving-fast · researched 2026-12-02*

Models that classify, retrieve or segment medical images from text prompts or a box without task-specific training, using CLIP-style encoders, medical vision-language models or promptable segmenters.

**Uses:** Zero-shot labelling of chest X-ray, pathology or skin images; Image-text retrieval over a local archive; Interactive segmentation with a drawn box; Embeddings to train small classifiers

## State of play

Open options split into CLIP-style encoders (BiomedCLIP, PubMedCLIP, QuiltNet, MedSigLIP), medical vision-language chat models (MedGemma, Lingshu, CheXagent) and promptable segmenters (MedSAM, BiomedParse). Google's Health AI models (MedGemma, MedSigLIP, CXR and Derm Foundation) are the most-used newer family but sit behind a gated Health AI licence. Pathology foundation models (UNI, CONCH, Virchow2) are strong but non-commercial, no-derivatives and gated. Segmentation toolkits like TotalSegmentator, nnU-Net and MONAI are the practical workhorses. Nothing here is a cleared diagnostic device; the open question is calibrated, validated zero-shot behaviour on local data. Pathology has become its own crowded sub-field: Prov-GigaPath, H-optimus-0, Hibou-L and Midnight are permissively licensed, while UNI, CONCH, TITAN, Virchow2 and H-optimus-1 are CC-BY-NC-ND and gated. Skeptics argue slide models lose accuracy across hospitals. Microscopy segmenters (Cellpose, StarDist, micro-sam) are the mature, widely used end of the field.

## What's still missing

Open, permissively licensed zero-shot models for 3D CT and MRI with text prompts are scarce; the best pathology and Google models are gated or non-commercial. There is little independent evidence of calibration on a clinic's own images.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [BiomedCLIP](#biomedclip) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [BiomedParse](#biomedparse) | neural-model | 5.4 GB | ≤16 GB | nvidia | CC-BY-NC-SA-4.0, gated | maintained |
| [Cellpose](#cellpose) | neural-model | 2 GB | ≤16 GB | nvidia, apple, cpu | BSD-3-Clause | active |
| [CheXagent-2-3b](#chexagent-2-3b) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [CONCH, UNI2-h and Virchow2 (pathology foundation models)](#conch-uni2-h-and-virchow2-pathology-foundation-models) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | CC-BY-NC-ND-4.0, gated, non-commercial and no derivatives | active |
| [CXR Foundation](#cxr-foundation) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | gated; Health AI Developer Foundations terms | maintained |
| [Derm Foundation](#derm-foundation) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | gated; Health AI Developer Foundations terms | maintained |
| [H-optimus-0 and H-optimus-1](#h-optimus-0-and-h-optimus-1) | neural-model | 3 GB | ≤16 GB | nvidia | H-optimus-0 Apache-2.0 (gated); H-optimus-1 CC-BY-NC-ND-4.0 (gated, non-commercial) | active |
| [Hibou-B](#hibou-b) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 (gated download) | maintained |
| [Hibou-L](#hibou-l) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | Apache-2.0 (gated download) | maintained |
| [Lingshu-32B (Q4_K_M + mmproj)](#lingshu-32b-q4_k_m--mmproj) | neural-model | 22 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 (check card) | active |
| [Lingshu-7B](#lingshu-7b) | neural-model | 6 GB | ≤16 GB | nvidia, apple, cpu | MIT | active |
| [MedGemma 27B multimodal (Q4_K_M + mmproj)](#medgemma-27b-multimodal-q4_k_m--mmproj) | neural-model | 19 GB | 32 GB class | nvidia, apple, amd, cpu | Health AI Developer Foundations terms (Gemma-derived, gated) | active |
| [MedGemma 4B (and MedGemma 1.5 4B)](#medgemma-4b-and-medgemma-15-4b) | neural-model | 3.5 GB | ≤16 GB | nvidia, apple, cpu | gated; Health AI Developer Foundations terms | active |
| [MedSAM and MedSAM2](#medsam-and-medsam2) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [MedSigLIP-448](#medsiglip-448) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | gated; Health AI Developer Foundations terms (licence listed as other) | active |
| [MedVLM-R1](#medvlm-r1) | neural-model | 3 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | maintained |
| [micro-sam (Segment Anything for Microscopy)](#micro-sam-segment-anything-for-microscopy) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | MIT | active |
| [Midnight (kaiko.ai)](#midnight-kaikoai) | neural-model | 3 GB | ≤16 GB | nvidia | MIT | maintained |
| [MONAI and MONAI Model Zoo](#monai-and-monai-model-zoo) | library | 4 GB | ≤16 GB | nvidia, amd, cpu | Apache-2.0 | active |
| [nnU-Net](#nnu-net) | library | 8 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [NV-Reason-CXR-3B](#nv-reason-cxr-3b) | neural-model | 4 GB | ≤16 GB | nvidia | other (NVIDIA licence) | maintained |
| [Phikon-v2](#phikon-v2) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | other (check card; not an OSI licence) | maintained |
| [Prov-GigaPath](#prov-gigapath) | neural-model | 3 GB | ≤16 GB | nvidia | Apache-2.0 (gated download); the repo asks commercial users to contact the team | maintained |
| [RAD-DINO](#rad-dino) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | MIT (stated on the Hub model card) | maintained |
| [StarDist](#stardist) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | BSD-3-Clause | maintained |
| [TITAN](#titan) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | CC-BY-NC-ND-4.0 (gated, non-commercial) | maintained |
| [TotalSegmentator](#totalsegmentator) | tool-app | 8 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 code; some task models need a licence key with free non-commercial use and a paid commercial licence; one task is CC-BY-NC with no commercial licence | active |
| [CheXagent-8b](#chexagent-8b) | neural-model | 6 GB | ≤16 GB | nvidia, apple | not stated on Hub metadata | stale |
| [PLIP and QuiltNet-B-32 (pathology CLIP models)](#plip-and-quiltnet-b-32-pathology-clip-models) | neural-model | 0.7 GB | ≤16 GB | cpu, nvidia, apple | QuiltNet MIT; PLIP card states none | stale |

## Entries

### BiomedCLIP

**neural-model** · by Microsoft · about 200M (ViT-B/16 plus PubMedBERT text tower) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2023 · maintained

- **What it does:** CLIP model trained on millions of PubMed figure-caption pairs for zero-shot classification and image-text retrieval across biomedical image types.
- **Good at:** Small, MIT-licensed, works through open_clip; a common first embedder for medical image search.
- **Weak at:** Config and loading friction outside open_clip; 2D images only; prompt wording matters a lot.
- **What people say:** Hub threads are about loading (no config.json for from_pretrained), differences between hosted inference and local results, zero-shot prompts for a lung dataset, 3D inputs and fine-tuning. It has about 14 million downloads.
- **Links:** [Hugging Face](https://hf.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224)
- **Discussion:** [1](https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224/discussions/26) · [2](https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224/discussions/21) · [3](https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224/discussions/22)

### BiomedParse

**neural-model** · by Microsoft · not stated on the Hub card params · needs about 5.4 GB of memory (estimate) · runs on nvidia · licence: CC-BY-NC-SA-4.0, gated · released 2024-11 · maintained

- **What it does:** Text-prompted segmentation, detection and recognition across nine biomedical modalities.
- **Good at:** Segment by naming the structure rather than drawing a box.
- **Weak at:** Non-commercial licence; gated.
- **What people say:** About 4.7 million Hub downloads. The issue tracker is dominated by installation failures (mpi4py and detectron2 builds on Linux), which fits its research-code origin.
- **Links:** [Hugging Face](https://hf.co/microsoft/BiomedParse)
- **Discussion:** [1](https://github.com/microsoft/BiomedParse/issues/72) · [2](https://github.com/microsoft/BiomedParse/issues/34)

### Cellpose

**neural-model** · by Pachitariu and Stringer lab (MouseLand) · small U-Net family (Cellpose-SAM is larger) params · needs about 2 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: BSD-3-Clause · released 2020-02 · active

- **What it does:** Generalist cell and nucleus segmentation for microscopy that works across stains without retraining and supports human-in-the-loop fine-tuning.
- **Good at:** Instance segmentation across tissue types and modalities.
- **Weak at:** Very large 3D volumes need distributed runs.
- **What people say:** The repo has thousands of stars and recent cluster-scale work; the big complaints are about huge image stacks.
- **Links:** [Repo](https://github.com/MouseLand/cellpose)
- **Discussion:** [1](https://github.com/MouseLand/cellpose/issues/1292)
- **Popularity:** 2,466 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “Cellpose: a generalist algorithm for cellular segmentation.” [source](https://github.com/MouseLand/cellpose)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45207643) · [2](https://github.com/MouseLand/cellpose/issues/972) · [3](https://news.ycombinator.com/item?id=49651280)

### CheXagent-2-3b

**neural-model** · by Stanford AIMI · 3.1B params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2024-01 · maintained

- **What it does:** Chest X-ray vision-language model that answers questions and writes findings.
- **Good at:** Small enough for a consumer GPU; MIT licence; used inside agent frameworks such as MedRAX.
- **Weak at:** Custom code; chest X-ray only; can hallucinate.
- **Research note (no link, unverified):** Many Hub spaces use it as the chest X-ray tool inside medical-agent demos.
- **Links:** [Hugging Face](https://hf.co/StanfordAIMI/CheXagent-2-3b) · [Paper](https://arxiv.org/abs/2401.12208)

### CONCH, UNI2-h and Virchow2 (pathology foundation models)

**neural-model** · by Mahmood Lab (Harvard) / Paige · CONCH ViT-B scale; UNI2-h and Virchow2 about 630M params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: CC-BY-NC-ND-4.0, gated, non-commercial and no derivatives · released 2024 · active

- **What it does:** Pathology slide-patch encoders (CONCH also reads text) used for zero-shot tissue classification and slide-level classifiers.
- **Good at:** Strong feature extractors for whole-slide-image pipelines; CONCH supports text prompts.
- **Weak at:** Non-commercial, no-derivatives and gated licences block redistribution and commercial products; a whole slide needs many patches so throughput is the limit, not memory.
- **What people say:** The Hub shows millions of downloads for each, so they are the default in research pipelines. A 2025 Hacker News thread on an article titled "Why Foundation Models in Pathology Are Failing" argues these models lose accuracy at other hospitals because of stain and scanner differences, still give confident answers, and that bigger is not reliably better; none of the FDA-cleared pathology AI tools are foundation models. Commenters there also questioned whether the article rehashed a preprint, so treat it as opinion.
- **Links:** [Hugging Face](https://hf.co/MahmoodLab/CONCH)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45753015) · [2](https://rewirebio.io/blog/why-foundation-models-in-pathology-are-failing-and-what-comes-next/)

### CXR Foundation

**neural-model** · by Google · not stated params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: gated; Health AI Developer Foundations terms · released 2024 · maintained

- **What it does:** Chest X-ray embedding and zero-shot text-conditioned model in TensorFlow format.
- **Good at:** Strong embeddings for training small chest X-ray classifiers with little data.
- **Weak at:** Gated; TF-Keras only; chest X-ray only.
- **Research note (no link, unverified):** Modest download count for a gated model.
- **Links:** [Hugging Face](https://hf.co/google/cxr-foundation)

### Derm Foundation

**neural-model** · by Google · not stated params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: gated; Health AI Developer Foundations terms · released 2024 · maintained

- **What it does:** Skin-image embedding model for training dermatology classifiers on small datasets.
- **Good at:** Data-efficient embeddings for skin images.
- **Weak at:** Gated; embeddings only, no text zero-shot; TF-Keras.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://hf.co/google/derm-foundation)

### H-optimus-0 and H-optimus-1

**neural-model** · by Bioptimus · about 1.1B (ViT-g class) params · needs about 3 GB of memory (estimate) · runs on nvidia · licence: H-optimus-0 Apache-2.0 (gated); H-optimus-1 CC-BY-NC-ND-4.0 (gated, non-commercial) · released 2024-07 · active

- **What it does:** Large histology tile encoders for pathology slide features.
- **Good at:** H-optimus-0 is one of the few permissively licensed tile encoders at this scale.
- **Weak at:** H-optimus-1 cannot be used commercially.
- **Research note (no link, unverified):** Tens of thousands of downloads.
- **Links:** [Hugging Face](https://huggingface.co/bioptimus/H-optimus-0)
- **Popularity:** 135 Hugging Face likes · 74,185 recent downloads · licence on record: apache-2.0

### Hibou-B

**neural-model** · by HistAI · 85.7M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 (gated download) · released 2024-06 · maintained

- **What it does:** DINOv2-style pathology encoder with a permissive licence.
- **Good at:** Apache licence is rare for pathology encoders; small.
- **Weak at:** Image-only; gated download; fewer third-party evaluations.
- **Research note (no link, unverified):** About 390K downloads.
- **Links:** [Hugging Face](https://hf.co/histai/hibou-b) · [Paper](https://arxiv.org/abs/2406.05074)

### Hibou-L

**neural-model** · by HistAI · 304M params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 (gated download) · released 2024-08 · maintained

- **What it does:** Larger sibling of Hibou-B, a DINOv2-based histology tile encoder.
- **Good at:** Apache-2.0 at a size that fits any consumer GPU.
- **Weak at:** Gated; fewer public tests than UNI or Virchow.
- **Research note (no link, unverified):** A few thousand downloads.
- **Links:** [Hugging Face](https://huggingface.co/histai/hibou-L)
- **Popularity:** 30 Hugging Face likes · 3,349 recent downloads · licence on record: apache-2.0

### Lingshu-32B (Q4_K_M + mmproj)

**neural-model** · by Alibaba DAMO (lingshu-medical-mllm) · 32B params · needs about 22 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 (check card) · released 2025-06 · active

- **What it does:** Qwen2.5-VL-32B-based generalist medical multimodal model.
- **Good at:** Medical VQA and report generation across radiology, pathology and more; Q4_K_M 19.9 GB plus 0.7-1.4 GB mmproj.
- **Weak at:** Q8 is 34.8 GB so only Q4-Q5 fit; general vision tasks are secondary.
- **What people say:** Users reported missing preprocessor and vocab files, which the authors later uploaded. One thread reports the 32B weights failing to load with a safetensors header error, and others ask for fine-tuning scripts and why the smaller model scores higher on medical report benchmarks.
- **Links:** [Hugging Face](https://huggingface.co/lingshu-medical-mllm/Lingshu-32B)
- **Discussion:** [1](https://huggingface.co/lingshu-medical-mllm/Lingshu-32B/discussions/2) · [2](https://huggingface.co/lingshu-medical-mllm/Lingshu-32B/discussions/5) · [3](https://huggingface.co/lingshu-medical-mllm/Lingshu-32B/discussions/1) · [4](https://huggingface.co/lingshu-medical-mllm/Lingshu-32B/discussions/4)
- **Popularity:** 84 Hugging Face likes · 1,684 recent downloads · licence on record: mit

### Lingshu-7B

**neural-model** · by Lingshu medical MLLM team (Alibaba DAMO) · 8.3B (Qwen2.5-VL base) params · needs about 6 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT · released 2025-06 · active

- **What it does:** General medical vision-language model for X-ray, CT, MRI, pathology and fundus images and report generation.
- **Good at:** Broad modality coverage with a permissive licence; quantizes to fit 16 GB.
- **Weak at:** Hallucination risk; not validated for clinical use.
- **Research note (no link, unverified):** Around 440K Hub downloads.
- **Links:** [Hugging Face](https://hf.co/lingshu-medical-mllm/Lingshu-7B) · [Paper](https://arxiv.org/abs/2506.07044)

### MedGemma 27B multimodal (Q4_K_M + mmproj)

**neural-model** · by Google · 27B params · needs about 19 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Health AI Developer Foundations terms (Gemma-derived, gated) · released 2025-07 · active

- **What it does:** Gemma 3 27B tuned for medical images (X-ray, derm, ophthalmology, histopathology patches) plus text.
- **Good at:** Image-grounded medical Q&A and report drafting; Q4_K_M 16.5 GB plus 0.9 GB mmproj (unsloth).
- **Weak at:** Not validated for clinical use; 2D images only; gated licence.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/google/medgemma-27b-it)
- **Family** (as declared on Hugging Face): fine-tuned from [google/gemma-3-27b-pt](https://huggingface.co/google/gemma-3-27b-pt)
- **Popularity:** 516 Hugging Face likes · 34,773 recent downloads · licence on record: other

### MedGemma 4B (and MedGemma 1.5 4B)

**neural-model** · by Google DeepMind · 4.3B (the 27B siblings do not fit) params · needs about 3.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: gated; Health AI Developer Foundations terms · released 2025-05 · active

- **What it does:** Gemma-3-based vision-language model fine-tuned on medical images and text for report drafting, image Q and A and triage-style prompts.
- **Good at:** Fits consumer GPUs and runs quantized; works as a local assistant for radiology, dermatology and pathology images; 1.5 is the 2026 refresh.
- **Weak at:** Gated; can hallucinate findings; Google states it is not for clinical decisions.
- **Research note (no link, unverified):** The Hub shows seven million downloads for the 4B instruction model and many demo spaces. The discussions page was blocked (HTTP 403) so no thread was read.
- **Links:** [Hugging Face](https://hf.co/google/medgemma-4b-it)
- **Family** (as declared on Hugging Face): fine-tuned from [google/medgemma-4b-pt](https://huggingface.co/google/medgemma-4b-pt)

### MedSAM and MedSAM2

**neural-model** · by Bo Wang Lab (Toronto) · ViT-B scale (about 90M) for MedSAM; MedSAM2 for 3D and video params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2023-04 · active

- **What it does:** Segment-anything model adapted to medical images: you draw a box and it returns a mask; MedSAM2 adds 3D volumes and video.
- **Good at:** Interactive segmentation across CT, MR, ultrasound, endoscopy and more; has a desktop GUI and a lighter LiteMedSAM.
- **Weak at:** Needs a box prompt, not text; fine-tuning on small GPUs runs out of memory.
- **What people say:** Open issues include out-of-memory on a 4 GB GPU, black-mask outputs, broken model links, requests for custom-data fine-tuning and train-test split clarification.
- **Links:** [Hugging Face](https://hf.co/wanglab/medsam-vit-base) · [Repo](https://github.com/bowang-lab/MedSAM)
- **Discussion:** [1](https://github.com/bowang-lab/MedSAM/issues/414) · [2](https://github.com/bowang-lab/MedSAM/issues/408) · [3](https://github.com/bowang-lab/MedSAM/issues/403)
- **Popularity:** 4,463 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/bowang-lab/MedSAM/issues/186) · [2](https://github.com/bowang-lab/MedSAM/issues/187) · [3](https://github.com/bowang-lab/MedSAM/issues/295) · [4](https://github.com/bowang-lab/MedSAM/issues/289) · [5](https://github.com/bowang-lab/MedSAM/issues/200)

### MedSigLIP-448

**neural-model** · by Google (Health AI Developer Foundations) · 878M params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: gated; Health AI Developer Foundations terms (licence listed as other) · released 2025-07 · active

- **What it does:** SigLIP image-text encoder tuned on radiology, dermatology, pathology and ophthalmology data for zero-shot classification and retrieval at 448 px.
- **Good at:** One encoder across several modalities; the vision tower of MedGemma.
- **Weak at:** Gated licence; not for diagnostic use per Google terms; no 3D.
- **What people say:** The Hub shows hundreds of thousands of downloads despite gating. A developer who tried MedSigLIP for melanoma detection from phone-captured photos posted a lessons-learned write-up on Hacker News (the Medium article itself was not readable from here).
- **Links:** [Hugging Face](https://hf.co/google/medsiglip-448) · [Paper](https://arxiv.org/abs/2507.05201)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47322140)

### MedVLM-R1

**neural-model** · by UCSC-VLAA / community · 2.2B params · needs about 3 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2025-03 · maintained

- **What it does:** Qwen2-VL-2B fine-tuned with reinforcement learning to reason through medical image questions.
- **Good at:** Small vision-language reasoning model for radiology-style questions.
- **Weak at:** Research checkpoint, not for clinical use.
- **Research note (no link, unverified):** About 1,000 downloads and 21 likes.
- **Links:** [Hugging Face](https://huggingface.co/JZPeterPan/MedVLM-R1)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2-VL-2B-Instruct](https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct)
- **Popularity:** 21 Hugging Face likes · 1,023 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “MedVLM-R1 is a medical Vision-Language Model built upon Qwen2-VL-2B and fine-tuned using the GRPO reinforcement learning framework.” [source](https://huggingface.co/JZPeterPan/MedVLM-R1)

### micro-sam (Segment Anything for Microscopy)

**neural-model** · by computational-cell-analytics · ViT-B, ViT-L, ViT-H variants params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2023-05 · active

- **What it does:** SAM fine-tuned for light and electron microscopy with a napari plugin for interactive segmentation and tracking.
- **Good at:** Interactive annotation of cells and organelles.
- **Weak at:** The big ViT-H model needs a stronger GPU.
- **What people say:** Users adapting the fine-tuning notebook to multi-channel fluorescence images report difficulty with the channel setup. Main recent work is the napari plugin, batched and pipelined SAM2 inference, and fixes for missing-layer errors in the annotator click menu.
- **Links:** [Repo](https://github.com/computational-cell-analytics/micro-sam)
- **Discussion:** [1](https://github.com/computational-cell-analytics/micro-sam/issues/701) · [2](https://github.com/computational-cell-analytics/micro-sam/pull/165) · [3](https://github.com/computational-cell-analytics/micro-sam/pull/1303) · [4](https://github.com/computational-cell-analytics/micro-sam/pull/943)
- **Popularity:** 788 GitHub stars · licence on record: MIT

### Midnight (kaiko.ai)

**neural-model** · by kaiko.ai · about 1.1B params · needs about 3 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2025-03 · maintained

- **What it does:** Pathology tile encoder from kaiko with an ungated MIT-licensed release.
- **Good at:** Permissive licence and open download.
- **Weak at:** Moderate uptake; limited independent review.
- **Research note (no link, unverified):** A few thousand downloads.
- **Links:** [Hugging Face](https://huggingface.co/kaiko-ai/midnight)
- **Family** (as declared on Hugging Face): fine-tuned from [facebook/dinov2-giant](https://huggingface.co/facebook/dinov2-giant)
- **Popularity:** 28 Hugging Face likes · 4,394 recent downloads · licence on record: mit

### MONAI and MONAI Model Zoo

**library** · by Project MONAI (NVIDIA, King's College London and others) · needs about 4 GB of memory (estimate) · runs on nvidia, amd, cpu · licence: Apache-2.0 · released 2020 · active

- **What it does:** PyTorch toolkit for medical imaging with transforms, networks, losses, metrics and a zoo of pretrained model bundles.
- **Good at:** Standard glue for medical-imaging pipelines; ROCm Dockerfile for AMD.
- **Weak at:** Large dependency surface; zoo bundles have mixed licences.
- **Links:** [Repo](https://github.com/Project-MONAI/MONAI)
- **Popularity:** 8,890 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “MONAI is a PyTorch-based, open-source framework for deep learning in healthcare imaging, part of the PyTorch Ecosystem.” [source](https://github.com/Project-MONAI/MONAI)
- **Discussions that name it:** [1](https://github.com/Project-MONAI/MONAI/pull/4765) · [2](https://github.com/Project-MONAI/MONAI/pull/6257) · [3](https://github.com/Project-MONAI/MONAI/pull/6537) · [4](https://github.com/Project-MONAI/MONAI/pull/7990) · [5](https://github.com/Project-MONAI/MONAI/pull/3720)

### nnU-Net

**library** · by DKFZ (MIC-DKFZ) · configured per dataset params · needs about 8 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2018 · active

- **What it does:** Self-configuring segmentation framework that analyses your dataset and builds a U-Net pipeline end to end.
- **Good at:** Strong default for supervised medical segmentation; TotalSegmentator is built on it.
- **Weak at:** Needs labelled training data; README gives no VRAM numbers.
- **What people say:** A medical imaging user calls nnU-Net the current gold standard for 3D volume segmentation, and says SAM 2 was not competitive with it in their tests. Another reports using a trained nnU-Net model for MRI segmentation in a cortical surface reconstruction pipeline.
- **Links:** [Repo](https://github.com/MIC-DKFZ/nnUNet)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45989026) · [2](https://news.ycombinator.com/item?id=45870903)
- **Popularity:** 9,095 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “It analyzes the training data, creates a dataset fingerprint, configures suitable U-Net variants, and provides an end-to-end workflow from preprocessing to training, model selection, and inference.” [source](https://github.com/MIC-DKFZ/nnUNet)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It is primarily designed for supervised biomedical image segmentation, but it also works well as a strong baseline and development framework for researchers working on new segmentation methods.” [source](https://github.com/MIC-DKFZ/nnUNet)
- **Discussions that name it:** [1](https://github.com/MIC-DKFZ/nnUNet/issues/2251) · [2](https://github.com/MIC-DKFZ/nnUNet/issues/239) · [3](https://github.com/MIC-DKFZ/nnUNet/issues/1384)

### NV-Reason-CXR-3B

**neural-model** · by NVIDIA · 3.75B params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: other (NVIDIA licence) · released 2025-10 · maintained

- **What it does:** Chest-X-ray vision-language model that writes its reasoning before an answer.
- **Good at:** Reasoned chest X-ray reads on one consumer GPU.
- **Weak at:** Custom licence; chest X-rays only.
- **Research note (no link, unverified):** Mid-thousands of downloads.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/NV-Reason-CXR-3B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen2.5-VL-3B](../vision/video-question-answering-small-video-llms.md#qwen25-vl-3b)
- **Popularity:** 33 Hugging Face likes · 2,568 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “NV-Reason-CXR-3B is a specialized vision-language model designed for medical reasoning and interpretation of chest X-ray images, with detailed explanations.” [source](https://huggingface.co/nvidia/NV-Reason-CXR-3B)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “This model is designed for research and educational purposes only and should not be used for clinical diagnosis or treatment decisions.” “All outputs should be reviewed by qualified medical professionals.” [source](https://huggingface.co/nvidia/NV-Reason-CXR-3B)

### Phikon-v2

**neural-model** · by Owkin · 303M params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: other (check card; not an OSI licence) · released 2024-05 · maintained

- **What it does:** DINOv2 ViT-L trained on public histology images (TCGA, CPTAC, GTEx) for biomarker-style slide tasks.
- **Good at:** Trained only on public data; ungated download.
- **Weak at:** Custom licence wording; research focus.
- **Research note (no link, unverified):** Over 12,000 downloads.
- **Links:** [Hugging Face](https://huggingface.co/owkin/phikon-v2)
- **Popularity:** 56 Hugging Face likes · 12,306 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “Phikon-v2 is a Vision Transformer Large pre-trained with Dinov2 self-supervised method on PANCAN-XL, a dataset of 450M 20x magnification histology images sampled from 60K whole slide images.” [source](https://huggingface.co/owkin/phikon-v2)

### Prov-GigaPath

**neural-model** · by Microsoft with Providence and UW · about 1.1B tile encoder plus slide encoder params · needs about 3 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 (gated download); the repo asks commercial users to contact the team · released 2024-05 · maintained

- **What it does:** Pathology foundation model with a tile encoder and a whole-slide encoder for slide-level tasks.
- **Good at:** Whole-slide context rather than just tiles.
- **Weak at:** Fine-tuning ran out of GPU memory for users; a promised smaller model took time to appear.
- **What people say:** GitHub issues ask about out-of-memory fine-tuning, minimum GPU memory and a commercial licence; the team asked people to email.
- **Links:** [Hugging Face](https://huggingface.co/prov-gigapath/prov-gigapath) · [Repo](https://github.com/prov-gigapath/prov-gigapath)
- **Discussion:** [1](https://github.com/prov-gigapath/prov-gigapath/issues/26) · [2](https://github.com/prov-gigapath/prov-gigapath/issues/76) · [3](https://github.com/prov-gigapath/prov-gigapath/issues/12)
- **Popularity:** 648 GitHub stars · 226 Hugging Face likes · 44,672 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The Prov-GigaPath model consists of a tile encoder, that extracts local patterns at patch level, and a slide encoder, that outputs representations at slide level.” [source](https://github.com/prov-gigapath/prov-gigapath)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The data, code, and model checkpoints are not intended to be used in clinical care or for any clinical decision-making purposes.” [source](https://github.com/prov-gigapath/prov-gigapath)
- **Discussions that name it:** [1](https://github.com/prov-gigapath/prov-gigapath/issues/2) · [2](https://github.com/prov-gigapath/prov-gigapath/issues/64) · [3](https://github.com/prov-gigapath/prov-gigapath/issues/19)

### RAD-DINO

**neural-model** · by Microsoft · 86.6M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT (stated on the Hub model card) · released 2023-11 · maintained

- **What it does:** DINOv2 vision model trained on chest X-rays for image-only features and linear-probe or segmentation heads.
- **Good at:** Small, strong image-only embeddings for chest X-ray tasks; plain transformers loading.
- **Weak at:** No text side so no zero-shot prompts; chest X-ray only.
- **Research note (no link, unverified):** Nearly 6 million Hub downloads.
- **Links:** [Hugging Face](https://hf.co/microsoft/rad-dino) · [Paper](https://arxiv.org/abs/2311.13668)

### StarDist

**neural-model** · by Schmidt, Weigert and collaborators · small params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: BSD-3-Clause · released 2018-06 · maintained

- **What it does:** Cell and nucleus detection using star-convex polygons, fast on H&E and fluorescence images.
- **Good at:** Crowded nuclei; Fiji and QuPath plugins.
- **Weak at:** Poor on non-convex shapes.
- **What people say:** Users praise its boundary quality, with one reporting that cells in fluorescence images separate well with no boundary problems. Reported friction includes an error about a missing _tile_overlap attribute, kernel crashes in the 3D training notebook, and requests for multiclass output and bioimage.io export.
- **Links:** [Repo](https://github.com/stardist/stardist)
- **Discussion:** [1](https://github.com/stardist/stardist/issues/33) · [2](https://github.com/stardist/stardist/issues/68) · [3](https://github.com/stardist/stardist/issues/121) · [4](https://github.com/stardist/stardist/pull/124) · [5](https://github.com/stardist/stardist/pull/171)
- **Popularity:** 1,298 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49651280) · [2](https://news.ycombinator.com/item?id=49009471)

### TITAN

**neural-model** · by Mahmood Lab · 159M params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: CC-BY-NC-ND-4.0 (gated, non-commercial) · released 2024-12 · maintained

- **What it does:** Whole-slide pathology model that turns UNI-style tile features into a slide vector and can write reports.
- **Good at:** Slide-level retrieval and zero-shot classification.
- **Weak at:** Non-commercial, no derivatives.
- **What people say:** Users ask how to load CONCH v1.5 with TITAN, since CONCH v1 features and the 768-dimensional TITAN input do not match. Other threads report a 403 error from the gated repository after access was granted, even with a token logged in, and ask whether the text encoder can produce text features; maintainers point to the built-in encoder and a zero-shot demo.
- **Links:** [Hugging Face](https://huggingface.co/MahmoodLab/TITAN)
- **Discussion:** [1](https://huggingface.co/MahmoodLab/TITAN/discussions/1) · [2](https://huggingface.co/MahmoodLab/TITAN/discussions/5) · [3](https://huggingface.co/MahmoodLab/TITAN/discussions/4)
- **Popularity:** 143 Hugging Face likes · 76,703 recent downloads · licence on record: cc-by-nc-nd-4.0

### TotalSegmentator

**tool-app** · by University Hospital Basel · nnU-Net ensembles params · needs about 8 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 code; some task models need a licence key with free non-commercial use and a paid commercial licence; one task is CC-BY-NC with no commercial licence · released 2022 · active

- **What it does:** Segments more than 100 anatomical structures in CT and MR scans from the command line, Python or Docker; fast mode uses a lower-resolution model.
- **Good at:** Works out of the box on CT and MR; has CPU and Apple MPS paths and --fast for low memory.
- **Weak at:** Licence keys for some tasks; output-quality problems on some structures; weights download can hang.
- **What people say:** Recent issues cover skull and vertebra label errors, surface terracing in high-resolution output, a request for an academic licence key and a download that hangs forever.
- **Links:** [Repo](https://github.com/wasserth/TotalSegmentator)
- **Discussion:** [1](https://github.com/wasserth/TotalSegmentator/issues/635) · [2](https://github.com/wasserth/TotalSegmentator/issues/628) · [3](https://github.com/wasserth/TotalSegmentator/issues/639) · [4](https://github.com/wasserth/TotalSegmentator/issues/500)
- **Popularity:** 3,210 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48583755) · [2](https://github.com/wasserth/TotalSegmentator/issues/250) · [3](https://github.com/wasserth/TotalSegmentator/issues/106) · [4](https://github.com/wasserth/TotalSegmentator/issues/37) · [5](https://github.com/wasserth/TotalSegmentator/issues/44)

### CheXagent-8b

**neural-model** · by Stanford AIMI · 8.4B params · needs about 6 GB of memory (estimate) · runs on nvidia, apple · licence: not stated on Hub metadata · released 2023-12 · stale

- **What it does:** Earlier larger chest X-ray vision-language assistant; 4 to 8-bit quantised it fits 16 GB.
- **Good at:** Chest X-ray interpretation and report generation.
- **Weak at:** Older and superseded by the 2-3b model; licence unclear.
- **Research note (no link, unverified):** Hub downloads and likes are modest.
- **Links:** [Hugging Face](https://huggingface.co/StanfordAIMI/CheXagent-8b)
- **Popularity:** 46 Hugging Face likes · 1,832 recent downloads

### PLIP and QuiltNet-B-32 (pathology CLIP models)

**neural-model** · by Stanford (PLIP) / Quilt authors · about 150M each (ViT-B/32 CLIP) params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: QuiltNet MIT; PLIP card states none · released 2023 · stale

- **What it does:** CLIP models trained on pathology images and captions for zero-shot tissue classification and search.
- **Good at:** Open, small pathology text-image models with straightforward loading.
- **Weak at:** Surpassed by gated foundation models for most tasks; PLIP licence unclear.
- **Research note (no link, unverified):** PLIP has about 6 million Hub downloads.
- **Links:** [Hugging Face](https://hf.co/wisdomik/QuiltNet-B-32)

## Where to watch

- google (Health AI Developer Foundations) on Hugging Face
- microsoft BiomedCLIP, BiomedParse and RAD-DINO
- bowang-lab MedSAM releases
- Project-MONAI model zoo
- MahmoodLab and paige-ai for pathology
- r/MachineLearning and r/LocalLLaMA for MedGemma threads
- MICCAI and MIDL proceedings
- QuPath community forum
- image.sc forum
- github.com/MouseLand
