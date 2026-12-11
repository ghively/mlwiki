# Pathology and histology foundation models

*Family: [Science, bio & medical](README.md) · 16 entries · maturity: moving-fast · researched 2026-12-02*

Turn small tiles cut from stained tissue slides into feature vectors (or image-text embeddings) that a light classifier on top can use for tumour typing, retrieval and slide-level prediction.

**Uses:** tumour subtyping from H&E slides with a small classifier head; zero-shot or text-prompted tissue classification; slide retrieval and case search; multiple-instance learning over whole slides; feature extraction before survival or biomarker prediction

## State of play

Almost every strong open pathology encoder is a ViT between 86M and 1.1B parameters, so the encoders themselves fit in 16 GB easily; the real cost is the slides (gigapixel images cut into thousands of tiles). Most of the best-known weights (UNI, CONCH, Virchow2, H-optimus-1, TITAN) are gated and licensed CC BY-NC-ND, so they are free for research but not for commercial or derivative use, and access requests are a constant theme in Hub discussions. Midnight (MIT, ungated) and the Hibou and Phikon families are the more permissive options. Older CLIP-style models (PLIP, Quilt) are small and ungated but are generally described as weaker than the newer self-supervised ViTs. Open problems are licence friction, slide-level (not just tile-level) models, and models small enough for hospital workstations without a big GPU.

## What's still missing

No strong fully open (permissive, ungated) pathology encoder at the UNI/Virchow2 level apart from Midnight and Hibou; slide-level and small (under 100M) models are thin.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [CLAM and TRIDENT](#clam-and-trident) | library | 4 GB | ≤16 GB | cpu, nvidia | CLAM GPL-3.0; TRIDENT custom terms (see repo) | active |
| [CONCH and CONCH 1.5](#conch-and-conch-15) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu, apple | CC BY-NC-ND 4.0, gated | active |
| [H-optimus-0 and H-optimus-1](#h-optimus-0-and-h-optimus-1) | neural-model | 3 GB | ≤16 GB | nvidia, cpu | H-optimus-0 Apache-2.0 (gated, auto-approve); H-optimus-1 CC BY-NC-ND 4.0 (gated, manual approval) | active |
| [Hibou-B and Hibou-L](#hibou-b-and-hibou-l) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 (gated, auto-approve) | maintained |
| [HoVer-Net and CellViT](#hover-net-and-cellvit) | neural-model | 6 GB | ≤16 GB | nvidia, cpu | HoVer-Net MIT; CellViT see repo (no SPDX shown) | maintained |
| [Midnight-12k](#midnight-12k) | neural-model | 3 GB | ≤16 GB | nvidia, cpu | MIT (ungated) | maintained |
| [OpenSlide](#openslide) | library | 0.5 GB | ≤16 GB | cpu | LGPL-2.1 | active |
| [Phikon and Phikon-v2](#phikon-and-phikon-v2) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | Owkin terms ('other' on the model card, ungated; check before commercial use) | maintained |
| [PLIP](#plip) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple, browser | not stated on the model card | maintained |
| [Prov-GigaPath](#prov-gigapath) | neural-model | 3 GB | ≤16 GB | nvidia, cpu | Apache-2.0 (gated) | maintained |
| [QuPath](#qupath) | tool-app | 4 GB | ≤16 GB | cpu, nvidia, apple | GPL-3.0 | active |
| [TITAN](#titan) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | CC BY-NC-ND 4.0, gated | active |
| [UNI and UNI2-h](#uni-and-uni2-h) | neural-model | 2 GB | ≤16 GB | nvidia, cpu, apple | CC BY-NC-ND 4.0, gated (access request on the Hub) | active |
| [Virchow2](#virchow2) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | CC BY-NC-ND 4.0, gated | active |
| [QuiltNet-B-32 (Quilt-1M)](#quiltnet-b-32-quilt-1m) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | MIT | stale |
| [Virchow (v1)](#virchow-v1) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | gated (see model card for terms) | superseded |

## Entries

### CLAM and TRIDENT

**library** · by Mahmood Lab (Harvard / Brigham) · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: CLAM GPL-3.0; TRIDENT custom terms (see repo) · released 2020-04 · active

- **What it does:** Whole-slide-image toolkits: tissue segmentation, tile extraction, feature extraction with UNI/CONCH and other encoders, and attention-based multiple-instance learning (CLAM). TRIDENT is the newer large-scale slide-processing toolkit from the same lab.
- **Good at:** Ready-made path from a raw slide file to tile features and a slide classifier; TRIDENT supports many encoders.
- **Weak at:** Slide I/O and pre-processing, not the model, dominate run time and disk; licence terms differ between the two repos.
- **Links:** [Repo](https://github.com/MahmoodLab/CLAM)
- **Popularity:** 1,779 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/mahmoodlab/CLAM/issues/115) · [2](https://github.com/mahmoodlab/CLAM/issues/111) · [3](https://github.com/mahmoodlab/CLAM/issues/28) · [4](https://github.com/mahmoodlab/CLAM/issues/20) · [5](https://github.com/mahmoodlab/CLAM/issues/13)

### CONCH and CONCH 1.5

**neural-model** · by Mahmood Lab (Harvard / Brigham) · about 200M for CONCH v1 (0.8 GB fp32 weights); CONCH 1.5 is a larger ViT-L based release params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: CC BY-NC-ND 4.0, gated · released 2024-01 · active

- **What it does:** Vision-language model for pathology: image and text encoders aligned contrastively, so you can classify or retrieve tissue by writing text prompts. CONCH-Z is a zero-shot-ready variant on the Hub.
- **Good at:** Zero-shot tissue classification and image-text retrieval; image features reused in slide-level models; light enough for CPU experiments.
- **Weak at:** Same gated non-commercial licence as UNI; the caption-generating decoder is not in the public checkpoint; custom OpenCLIP-style code is needed.
- **What people say:** A Hub thread reports that caption generation does not work because the text decoder weights were removed from the public release; contrastive retrieval works as documented. Several other threads are access-reconsideration requests.
- **Links:** [Hugging Face](https://huggingface.co/MahmoodLab/CONCH) · [Repo](https://github.com/MahmoodLab/CONCH)
- **Discussion:** [1](https://huggingface.co/MahmoodLab/CONCH/discussions/35)
- **Popularity:** 543 GitHub stars · 287 Hugging Face likes · 127,664 recent downloads · licence on record: cc-by-nc-nd-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “We introduce CONtrastive learning from Captions for Histopathology (CONCH), a visual-language foundation model developed using diverse sources of histopathology images, biomedical text, and notably over 1.17 million image-caption pairs via task-agnostic pretraining.” “CONCH (CONtrastive learning from Captions for Histopathology) is a vision language foundation model for histopathology, pretrained on currently the largest histopathology-specific vision-language dataset of 1.17M image caption pairs.” [source](https://github.com/MahmoodLab/CONCH)
- **Discussions that name it:** [1](https://github.com/mahmoodlab/CONCH/issues/5) · [2](https://github.com/mahmoodlab/CONCH/issues/16) · [3](https://github.com/mahmoodlab/CONCH/issues/6)

### H-optimus-0 and H-optimus-1

**neural-model** · by Bioptimus · about 1.1B (ViT-g/14) params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: H-optimus-0 Apache-2.0 (gated, auto-approve); H-optimus-1 CC BY-NC-ND 4.0 (gated, manual approval) · released 2024-07 · active

- **What it does:** Billion-parameter pathology tile encoders. H-optimus-0 came first with a permissive licence; H-optimus-1 (2025) is the larger-data successor under a stricter licence.
- **Good at:** Strong frozen tile features; H-optimus-0 is one of the few big pathology encoders with a permissive licence; fp16 weights are about 2.3 GB.
- **Weak at:** Larger than most competitors (slower tile throughput); H-optimus-1 needs manual approval and is non-commercial.
- **What people say:** Researchers request access on the Hub and the maintainers review and approve case by case, sometimes asking for a feedback call about the use case.
- **Links:** [Hugging Face](https://huggingface.co/bioptimus/H-optimus-1)
- **Discussion:** [1](https://huggingface.co/bioptimus/H-optimus-1/discussions/35)
- **Popularity:** 94 Hugging Face likes · 21,065 recent downloads · licence on record: cc-by-nc-nd-4.0

### Hibou-B and Hibou-L

**neural-model** · by HistAI · 86M (B); 304M (L) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 (gated, auto-approve) · released 2024-06 · maintained

- **What it does:** DINOv2-style pathology tile encoders with permissive licence and small enough for modest hardware.
- **Good at:** Apache-2.0 licence; B size runs happily on CPU; drop-in for pathology pipelines.
- **Weak at:** Less visibility than UNI/Virchow2; no slide-level head.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/histai/hibou-L)
- **Popularity:** 30 Hugging Face likes · 3,349 recent downloads · licence on record: apache-2.0

### HoVer-Net and CellViT

**neural-model** · by Warwick TIA lab (HoVer-Net); IKIM Essen (CellViT) · tens of millions (HoVer-Net); ViT-based (CellViT) params · needs about 6 GB of memory (estimate) · runs on nvidia, cpu · licence: HoVer-Net MIT; CellViT see repo (no SPDX shown) · released 2018-12 · maintained

- **What it does:** Nuclear instance segmentation and classification in H&E images. HoVer-Net uses horizontal and vertical distance maps; CellViT uses a transformer backbone.
- **Good at:** Counts and types nuclei on H&E at tile scale; widely used baselines for tissue pipelines.
- **Weak at:** HoVer-Net repo is not updated since 2023; both need tile handling and post-processing.
- **What people say:** Users running the hover_net repo report setup trouble, most often assigning dataset directories and getting the inference script to run. One reports a mid-run crash in WSI inference on NDPI slides, and others are unsure how instance types and centroids are generated or how to read the outputs after training.
- **Links:** [Repo](https://github.com/vqdang/hover_net)
- **Discussion:** [1](https://github.com/vqdang/hover_net/issues/12) · [2](https://github.com/vqdang/hover_net/issues/13) · [3](https://github.com/vqdang/hover_net/issues/79) · [4](https://github.com/vqdang/hover_net/issues/59) · [5](https://github.com/vqdang/hover_net/issues/115) · [6](https://github.com/vqdang/hover_net/issues/64)
- **Popularity:** 759 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “A multiple branch network that performs nuclear instance segmentation and classification within a single network.” [source](https://github.com/vqdang/hover_net)

### Midnight-12k

**neural-model** · by kaiko.ai · about 1.14B params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT (ungated) · released 2025-03 · maintained

- **What it does:** Pathology tile encoder trained on a modest number of slides; notable for being a billion-parameter model released under MIT without a gate.
- **Good at:** Permissive, ungated download; works with timm-style loading and the kaiko eva evaluation framework.
- **Weak at:** Large for its class; smaller community than UNI or Virchow2.
- **Research note (no link, unverified):** Its main appeal in model listings is the MIT licence versus the NC-ND norm.
- **Links:** [Hugging Face](https://huggingface.co/kaiko-ai/midnight) · [Repo](https://github.com/kaiko-ai/eva)
- **Family** (as declared on Hugging Face): fine-tuned from [facebook/dinov2-giant](https://huggingface.co/facebook/dinov2-giant)
- **Popularity:** 176 GitHub stars · 28 Hugging Face likes · 4,394 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “We propose a refined self-supervised training framework based on DINOv2 with modifications that optimize model performance specifically for computational pathology.” [source](https://huggingface.co/kaiko-ai/midnight)

### OpenSlide

**library** · by OpenSlide project (CMU origin) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: LGPL-2.1 · released 2010-08 · active

- **What it does:** C library (with Python bindings) for reading virtual-slide formats from many scanners; the standard first step of any pathology pipeline.
- **Good at:** Reads most vendor slide formats; stable and lightweight.
- **Weak at:** Read-only; no models; some newer formats need other readers.
- **Research note (no link, unverified):** Treated as infrastructure.
- **Links:** [Repo](https://github.com/openslide/openslide)
- **Popularity:** 526 GitHub stars · licence on record: LGPL-2.1
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46657131) · [2](https://news.ycombinator.com/item?id=45317235) · [3](https://github.com/openslide/openslide/pull/437)

### Phikon and Phikon-v2

**neural-model** · by Owkin · Phikon 86M (ViT-B); Phikon-v2 303M (ViT-L) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Owkin terms ('other' on the model card, ungated; check before commercial use) · released 2023-09 · maintained

- **What it does:** Small self-supervised pathology encoders. Phikon is a ViT-B trained with iBOT on TCGA; Phikon-v2 is a DINOv2 ViT-L trained on far more slides.
- **Good at:** Light enough to run on CPU; ungated download; Hub contains community distilled students (tiny ViT, MobileNetV2) of Phikon for edge use.
- **Weak at:** Smaller training sets and capacity than UNI/Virchow2 class models; licence is not an SPDX standard so read the card.
- **Research note (no link, unverified):** Community students such as distilled Phikon MobileNetV2 and tiny-ViT classifiers exist on the Hub, which shows people use it as a teacher for edge models.
- **Links:** [Hugging Face](https://huggingface.co/owkin/phikon-v2)
- **Popularity:** 56 Hugging Face likes · 12,306 recent downloads · licence on record: other

### PLIP

**neural-model** · by Stanford / Zou lab (Huang et al.) · about 150M (CLIP ViT-B/32) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: not stated on the model card · released 2023-03 · maintained

- **What it does:** CLIP fine-tuned on pathology images paired with text from medical Twitter (OpenPath); the early open vision-language model for histology.
- **Good at:** Small and ungated; works with plain Hugging Face CLIP code; an ONNX port exists for lightweight use.
- **Weak at:** Training data is noisy social-media text; newer self-supervised ViTs and CONCH are generally regarded as stronger.
- **What people say:** Hub discussions ask for easy zero-shot evaluation recipes; it is mostly used now as a baseline.
- **Links:** [Hugging Face](https://huggingface.co/vinid/plip)
- **Discussion:** [1](https://huggingface.co/vinid/plip/discussions/5)
- **Popularity:** 61 Hugging Face likes · 31,169 recent downloads

### Prov-GigaPath

**neural-model** · by Microsoft Research / Providence Health · tile encoder about 1.1B; slide encoder about 86M (LongNet) params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 (gated) · released 2024-05 · maintained

- **What it does:** Two-stage model: a giant tile encoder plus a LongNet slide encoder that aggregates thousands of tiles into one slide embedding.
- **Good at:** Gives a slide-level embedding out of the box, which most tile-only encoders do not; Apache-2.0 licence on the Hub card.
- **Weak at:** 4.5 GB checkpoint; long-sequence slide encoder needs care and memory; gated download.
- **What people say:** Users ask about access to the gated repository, and one thread reports a pending access request that was later approved. Other questions cover whether a smaller 23M-parameter model and a vision-language model will be released, a flash-attention assertion error when running the slide encoder, and whether the PCam embeddings were computed after converting HSV images to RGB.
- **Links:** [Hugging Face](https://huggingface.co/prov-gigapath/prov-gigapath)
- **Discussion:** [1](https://huggingface.co/prov-gigapath/prov-gigapath/discussions/6) · [2](https://huggingface.co/prov-gigapath/prov-gigapath/discussions/1) · [3](https://huggingface.co/prov-gigapath/prov-gigapath/discussions/16) · [4](https://huggingface.co/prov-gigapath/prov-gigapath/discussions/13)
- **Popularity:** 226 Hugging Face likes · 44,672 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45910400)

### QuPath

**tool-app** · by University of Edinburgh / community · needs about 4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: GPL-3.0 · released 2016-08 · active

- **What it does:** Free open-source desktop app for whole-slide viewing, annotation and cell detection, with extensions for StarDist, Cellpose and other deep models.
- **Good at:** Pathologist-friendly GUI; scripting; extension ecosystem that wraps the deep nuclei models.
- **Weak at:** Not a foundation model itself; GPU use depends on extensions.
- **Research note (no link, unverified):** The repository is actively maintained.
- **Links:** [Repo](https://github.com/qupath/qupath)
- **Popularity:** 1,484 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “QuPath is open source software for bioimage analysis.” [source](https://github.com/qupath/qupath)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48063200) · [2](https://news.ycombinator.com/item?id=19671613) · [3](https://github.com/qupath/qupath/issues/266) · [4](https://github.com/qupath/qupath/issues/188)

### TITAN

**neural-model** · by Mahmood Lab (Harvard / Brigham) · about 159M params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: CC BY-NC-ND 4.0, gated · released 2024-12 · active

- **What it does:** Slide-level multimodal model that turns a bag of CONCH 1.5 tile features into one slide embedding and aligns it with pathology reports.
- **Good at:** Slide embeddings for retrieval and zero-shot slide classification without training a MIL head.
- **Weak at:** Depends on CONCH 1.5 tile features first; same non-commercial gated licence.
- **What people say:** Users ask how to load CONCH v1.5 with TITAN, since CONCH v1 features and the 768-dimensional TITAN input do not match. Other threads report a 403 error from the gated repository after access was granted, even with a token logged in, and ask whether the text encoder can produce text features; maintainers point to the built-in encoder and a zero-shot demo.
- **Links:** [Hugging Face](https://huggingface.co/MahmoodLab/TITAN)
- **Discussion:** [1](https://huggingface.co/MahmoodLab/TITAN/discussions/1) · [2](https://huggingface.co/MahmoodLab/TITAN/discussions/5) · [3](https://huggingface.co/MahmoodLab/TITAN/discussions/4)
- **Popularity:** 143 Hugging Face likes · 76,703 recent downloads · licence on record: cc-by-nc-nd-4.0

### UNI and UNI2-h

**neural-model** · by Mahmood Lab (Harvard / Brigham) · UNI ViT-L about 307M; UNI2-h ViT-H about 681M params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: CC BY-NC-ND 4.0, gated (access request on the Hub) · released 2024-03 · active

- **What it does:** General-purpose self-supervised tile encoder for H&E and other stains, trained on a very large set of pathology slides. UNI2-h is the larger 2025 successor.
- **Good at:** Strong general tile features that work with a linear probe or small MIL head; widely used as the default encoder in pathology pipelines; simple timm loading once access is granted.
- **Weak at:** Non-commercial, no-derivatives licence; gated download; tile-level only (slide-level needs a separate aggregator); fp32 weights are 2.7 GB for UNI2-h so half precision is advisable on small GPUs.
- **What people say:** Hub discussion threads for UNI2-h are almost entirely access requests, which shows gating is the main friction people hit. Users who want commercial use have to look elsewhere.
- **Links:** [Hugging Face](https://huggingface.co/MahmoodLab/UNI2-h) · [Repo](https://github.com/mahmoodlab/UNI)
- **Discussion:** [1](https://huggingface.co/MahmoodLab/UNI2-h/discussions/5)
- **Popularity:** 801 GitHub stars · 372 Hugging Face likes · 82,689 recent downloads · licence on record: cc-by-nc-nd-4.0
- **Discussions that name it:** [1](https://github.com/mahmoodlab/UNI/issues/41) · [2](https://github.com/mahmoodlab/UNI/issues/6)

### Virchow2

**neural-model** · by Paige AI (with Microsoft Research) · 632M params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: CC BY-NC-ND 4.0, gated · released 2024-08 · active

- **What it does:** ViT-H tile encoder trained on millions of slides across stains and magnifications; Virchow2G, a bigger sibling, was described but is not the weights on the Hub.
- **Good at:** General tile features across many tissue types and stains; loads through timm from the Hub once approved.
- **Weak at:** Non-commercial gated licence; about 2.5 GB of weights; no slide-level head included.
- **What people say:** People ask on the Hub for a smaller Virchow2G-mini to make it easier to adopt, and others ask whether they may publish only fine-tuned delta weights (LoRA) while forcing users to download the base through their own gated account.
- **Links:** [Hugging Face](https://huggingface.co/paige-ai/Virchow2)
- **Discussion:** [1](https://huggingface.co/paige-ai/Virchow2/discussions/77) · [2](https://huggingface.co/paige-ai/Virchow2/discussions/75)
- **Popularity:** 238 Hugging Face likes · 63,851 recent downloads · licence on record: cc-by-nc-nd-4.0

### QuiltNet-B-32 (Quilt-1M)

**neural-model** · by University of Washington (Ikezogwo et al.) · about 150M (CLIP ViT-B/32) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2023-06 · stale

- **What it does:** CLIP model trained on Quilt-1M, a set of histopathology images with captions drawn from educational YouTube videos.
- **Good at:** MIT-licensed, ungated vision-language pathology model; OpenCLIP compatible.
- **Weak at:** Older and smaller than current pathology encoders; no recent updates.
- **What people say:** One thread asks which weight file to load for QuiltNet-B-32; a reply says the weights can be loaded through Hugging Face or open_clip's hub identifier.
- **Links:** [Hugging Face](https://huggingface.co/wisdomik/QuiltNet-B-32)
- **Discussion:** [1](https://huggingface.co/wisdomik/QuiltNet-B-32/discussions/1)
- **Popularity:** 29 Hugging Face likes · 5,752 recent downloads · licence on record: mit
- **When to use it, from the project's page** (picked by a model, not rewritten): “It can perform various vision-language processing (VLP) tasks such as cross-modal retrieval, image classification, and visual question answering.” [source](https://huggingface.co/wisdomik/QuiltNet-B-32)

### Virchow (v1)

**neural-model** · by Paige AI (with Microsoft Research) · 632M params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: gated (see model card for terms) · released 2024-08 · superseded

- **What it does:** First Virchow pathology encoder; superseded by Virchow2 which was trained on more varied data.
- **Good at:** Still usable as a general tile encoder; comparable size to Virchow2.
- **Weak at:** Superseded; same gated access flow.
- **Research note (no link, unverified):** Most discussion has moved to Virchow2.
- **Links:** [Hugging Face](https://huggingface.co/paige-ai/Virchow)
- **Popularity:** 87 Hugging Face likes · 9,347 recent downloads · licence on record: apache-2.0

## Where to watch

- huggingface.co/MahmoodLab
- huggingface.co/paige-ai
- huggingface.co/bioptimus
- huggingface.co/histai
- github.com/kaiko-ai/eva (evaluation framework)
- r/computationalpathology
- image.sc forum (QuPath tag)
