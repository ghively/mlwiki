# Image forgery localisation and tamper detection (TruFor, claim-photo and receipt edit detection)

*Family: [Security & ops](README.md) · 16 entries · maturity: early · researched 2026-12-02*

Produces a pixel map and an integrity score showing which regions of an image were spliced, copy-moved, inpainted or otherwise edited.

**Uses:** Screening insurance claim photos for edits; Flagging altered receipts, invoices and ID scans; Newsroom and OSINT image triage; Forensic research and benchmarking

## State of play

Academic localisers are plentiful and mostly run on a single consumer GPU, but practice is messier than the papers: many repos pin old TensorFlow or PyTorch, ship weights on Google Drive or Baidu, and carry non-commercial licences (TruFor, Noiseprint, ManTra-Net, the DocTamper data). TruFor is the usual starting point because it outputs a localisation map, a reliability map and an overall score; newer MIT or Apache options include IML-ViT, Mesorch, SAFIRE and FOCAL, and CAT-Net relaxed its licence in August 2026. Libraries such as PhotoHolmes and IMDLBenCo unify several methods. For claim photos and receipts, practitioners still lean on classical checks (metadata, error level analysis, JPEG ghosts, copy-move matching) because learned localisers generalise poorly to new editing tools and AI inpainting. There is no vetted open model specifically for receipts.

## What's still missing

No validated open model for claim photos or receipts with published evaluation; licences on the best localisers are often non-commercial; most methods break on AI inpainting and on screenshots or heavy recompression. I did not find Reddit or Hacker News threads in this pass because web search was unavailable; community voice is from GitHub issue lists.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [CAT-Net (v1 and v2)](#cat-net-v1-and-v2) | neural-model | 4 GB | ≤16 GB | nvidia | Apache-2.0 (code); CC-BY-4.0 (weights and datasets, relaxed August 2026) | maintained |
| [DocTamper (DTD)](#doctamper-dtd) | neural-model | 4 GB | ≤16 GB | nvidia | non-commercial; dataset restricted to universities and research institutes | maintained |
| [ElNeMeR Receipt-Forgery-Detector (ONNX)](#elnemer-receipt-forgery-detector-onnx) | neural-model | ? | ? | cpu | MIT | maintained |
| [Error level analysis, JPEG ghosts and copy-move matching](#error-level-analysis-jpeg-ghosts-and-copy-move-matching) | classical-method | 0.1 GB | ≤16 GB | cpu, browser | n/a (methods; reference implementations such as Sherloq are GPL-3.0) | maintained |
| [FOCAL](#focal) | neural-model | 4 GB | ≤16 GB | nvidia | MIT | maintained |
| [IMDLBenCo](#imdlbenco) | library | ? | ? | nvidia, cpu | CC-BY-4.0 | active |
| [IML-ViT](#iml-vit) | neural-model | 6 GB | ≤16 GB | nvidia | MIT | maintained |
| [Mesorch](#mesorch) | neural-model | 4 GB | ≤16 GB | nvidia | MIT | maintained |
| [PhotoHolmes](#photoholmes) | library | ? | ? | cpu, nvidia, apple | Apache-2.0 base; individual methods such as TruFor add non-commercial limits | maintained |
| [SAFIRE](#safire) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 (code); CC-BY-4.0 (weights and dataset, relaxed August 2026) | maintained |
| [Sherloq](#sherloq) | tool-app | 0.5 GB | ≤16 GB | cpu | GPL-3.0 | maintained |
| [TruFor](#trufor) | neural-model | 2 GB | ≤16 GB | nvidia, cpu, apple | non-commercial (informational and nonprofit use only) | maintained |
| [ManTra-Net](#mantra-net) | neural-model | 3 GB | ≤16 GB | nvidia, cpu | non-commercial (commercial use needs a paid licence) | stale |
| [MVSS-Net](#mvss-net) | neural-model | 3 GB | ≤16 GB | nvidia | not stated in the repository | stale |
| [Noiseprint](#noiseprint) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | non-commercial (informational and nonprofit use only) | superseded |
| [PSCC-Net](#pscc-net) | neural-model | 3 GB | ≤16 GB | nvidia | MIT | stale |

## Entries

### CAT-Net (v1 and v2)

**neural-model** · by Myung-Joon Kwon et al. · unknown params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 (code); CC-BY-4.0 (weights and datasets, relaxed August 2026) · released 2021 · maintained

- **What it does:** Detects and localises manipulated regions by combining RGB with JPEG compression-artifact (DCT) features; v2 covers general forgery types, v1 splicing only.
- **Good at:** Spliced or double-compressed JPEGs; now has an open-commercial-friendly licence.
- **Weak at:** Relies on JPEG artifacts, so recompression or screenshots reduce its signal; documented setup is for Python 3.6 and PyTorch 1.1; weights on Google Drive and Baidu.
- **What people say:** 44 open issues on the repo; the author has moved on to SAFIRE. The 4 GB footprint is my estimate.
- **Links:** [Repo](https://github.com/mjkwon2021/CAT-Net)
- **Discussion:** [1](https://github.com/mjkwon2021/CAT-Net)
- **Popularity:** 319 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “CAT-Net specializes in detecting and localizing manipulated regions in images by analyzing compression artifacts.” [source](https://github.com/mjkwon2021/CAT-Net)
- **Discussions that name it:** [1](https://github.com/mjkwon2021/CAT-Net/issues/10) · [2](https://github.com/mjkwon2021/CAT-Net/issues/15) · [3](https://github.com/mjkwon2021/CAT-Net/issues/40) · [4](https://github.com/mjkwon2021/CAT-Net/issues/4)

### DocTamper (DTD)

**neural-model** · by qcf-568 (Qu et al.) · unknown params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: non-commercial; dataset restricted to universities and research institutes · released 2023 · maintained

- **What it does:** Detects tampered text in document images (CVPR 2023) with a released large dataset and a detector tuned to compression artifacts in documents.
- **Good at:** The closest open research match to receipt and invoice text edits.
- **Weak at:** Dataset access needs an academic application; training code only on request; does not cover AI-generated text edits.
- **What people say:** No community threads read; the access conditions mean most commercial claims work needs its own data. Footprint is my estimate.
- **Links:** [Repo](https://github.com/qcf-568/DocTamper)
- **Discussion:** [1](https://github.com/qcf-568/DocTamper)
- **Popularity:** 229 GitHub stars
- **Discussions that name it:** [1](https://github.com/qcf-568/DocTamper/issues/74) · [2](https://github.com/qcf-568/DocTamper/issues/98) · [3](https://github.com/qcf-568/DocTamper/issues/47) · [4](https://github.com/qcf-568/DocTamper/issues/11) · [5](https://github.com/qcf-568/DocTamper/issues/71)

### ElNeMeR Receipt-Forgery-Detector (ONNX)

**neural-model** · by elnemer7 (individual publisher) · unknown params · memory need unknown · runs on cpu · licence: MIT · released unknown · maintained

- **What it does:** An ONNX classifier that takes about 16 forensic signals (ELA spikes near amounts, copy-move cloning, font kerning, chroma subsampling breaks) and labels a payment screenshot or document as authentic or forged.
- **Good at:** It is one of the few Hub models aimed squarely at receipt and payment-screenshot edits.
- **Weak at:** No published training data, accuracy or evaluation; the card calls itself 'official' without evidence; tiny adoption.
- **What people say:** Unverified. Treat as a lead to test yourself, not a validated detector; the same publisher posts many similar 'tamper' ONNX models.
- **Links:** [Hugging Face](https://huggingface.co/elnemer7/ElNeMeR-Receipt-Forgery-Detector-ONNX)
- **Discussion:** [1](https://huggingface.co/elnemer7/ElNeMeR-Receipt-Forgery-Detector-ONNX)
- **Popularity:** 28 recent downloads · licence on record: mit

### Error level analysis, JPEG ghosts and copy-move matching

**classical-method** · by community (classic digital forensics) · needs about 0.1 GB of memory (estimate) · runs on cpu, browser · licence: n/a (methods; reference implementations such as Sherloq are GPL-3.0) · released unknown · maintained

- **What it does:** Re-compress or compare an image to expose regions with different compression history, and match repeated keypoints to find cloned patches.
- **Good at:** Fast, explainable first look for receipts, screenshots and claim photos; works anywhere with OpenCV.
- **Weak at:** Easily misread; recompressed, resized or screenshot images wash out the signal; blind to AI inpainting that preserves statistics.
- **What people say:** Practitioners repeatedly warn that ELA only produces a hint that needs human interpretation and that false alarms are common on text and sharp edges.
- **Links:** [Repo](https://github.com/GuidoBartoli/sherloq)
- **Discussion:** [1](https://github.com/GuidoBartoli/sherloq)
- **Popularity:** 3,275 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/GuidoBartoli/sherloq/issues/96) · [2](https://github.com/GuidoBartoli/sherloq/issues/5)

### FOCAL

**neural-model** · by HighwayWu · unknown params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2025 · maintained

- **What it does:** Classifies pixels as forged or pristine using contrastive learning and unsupervised clustering at test time; features can also be bolted onto other localisers.
- **Good at:** Cross-dataset generalisation is the stated goal; MIT licence with pretrained weights.
- **Weak at:** Old pinned dependencies (torch 1.9); weights on Google Drive; test datasets are research-use only.
- **What people say:** Low-traffic repo with 3 open issues; no community threads found. Footprint is my estimate.
- **Links:** [Repo](https://github.com/HighwayWu/FOCAL)
- **Discussion:** [1](https://github.com/HighwayWu/FOCAL)
- **Popularity:** 102 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “To resolve this dilemma, we propose the FOrensic ContrAstive cLustering (FOCAL) method, a novel, simple yet very effective paradigm based on contrastive learning and unsupervised clustering for image forgery detection.” “Our proposed FOCAL framework utilizes contrastive learning to supervise the training phase, while employing an unsupervised clustering algorithm in the testing phase.” [source](https://github.com/HighwayWu/FOCAL)
- **Discussions that name it:** [1](https://github.com/HighwayWu/FOCAL/issues/10) · [2](https://github.com/HighwayWu/FOCAL/issues/16)

### IMDLBenCo

**library** · by SCU-ZJZ group · memory need unknown · runs on nvidia, cpu · licence: CC-BY-4.0 · released 2024 · active

- **What it does:** A modular benchmark and training codebase for image manipulation detection and localisation, installable from PyPI, with several models and released checkpoints.
- **Good at:** Comparing localisers on the same footing and building new ones from reusable parts.
- **Weak at:** Its CAT-Net protocol differs from the original; an earlier version had a bug in image-level metrics, so use the latest release.
- **What people say:** Maintainers promise long-term upkeep; a growing number of third-party papers build on it.
- **Links:** [Repo](https://github.com/scu-zjz/IMDLBenCo)
- **Discussion:** [1](https://github.com/scu-zjz/IMDLBenCo)
- **Popularity:** 327 GitHub stars · licence on record: CC-BY-4.0
- **Discussions that name it:** [1](https://github.com/scu-zjz/IMDLBenCo/issues/105) · [2](https://github.com/scu-zjz/IMDLBenCo/issues/45) · [3](https://github.com/scu-zjz/IMDLBenCo/issues/40) · [4](https://github.com/scu-zjz/IMDLBenCo/issues/66) · [5](https://github.com/scu-zjz/IMDLBenCo/issues/65)

### IML-ViT

**neural-model** · by SunnyHaze (Ma et al.) · ViT-based, size unknown params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2023-12 · maintained

- **What it does:** A plain Vision Transformer adapted for image manipulation detection and localisation, with high-resolution input and edge supervision.
- **Good at:** Permissive licence and released checkpoints; trained on public forgery datasets.
- **Weak at:** Training needs a 48 GB GPU in the README; inference documented on an old CUDA 11.7 stack; weights on Google Drive and Baidu.
- **What people say:** It is the usual MIT-licensed starting point and is now a baseline inside IMDLBenCo. The footprint is my estimate for inference.
- **Links:** [Repo](https://github.com/SunnyHaze/IML-ViT)
- **Discussion:** [1](https://github.com/SunnyHaze/IML-ViT)
- **Popularity:** 310 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/SunnyHaze/IML-ViT/issues/28) · [2](https://github.com/SunnyHaze/IML-ViT/issues/51) · [3](https://github.com/SunnyHaze/IML-ViT/issues/44)

### Mesorch

**neural-model** · by SCU-ZJZ group (IMDLBenCo authors) · unknown params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2025 · maintained

- **What it does:** A localiser that mixes micro and macro views of an image (AAAI 2025), built on the IMDLBenCo codebase with a Segformer encoder.
- **Good at:** Recent academic method with MIT licence and two released checkpoints.
- **Weak at:** Small repo, few users; checkpoints from Google Drive and Baidu; training needs extra Segformer weights.
- **What people say:** Very little community discussion yet (two open issues). The footprint is my estimate.
- **Links:** [Repo](https://github.com/scu-zjz/Mesorch)
- **Discussion:** [1](https://github.com/scu-zjz/Mesorch)
- **Popularity:** 108 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/scu-zjz/Mesorch/issues/7) · [2](https://github.com/scu-zjz/Mesorch/issues/14) · [3](https://github.com/scu-zjz/Mesorch/issues/13) · [4](https://github.com/scu-zjz/Mesorch/issues/16) · [5](https://github.com/scu-zjz/Mesorch/issues/3)

### PhotoHolmes

**library** · by PhotoHolmes team · memory need unknown · runs on cpu, nvidia, apple · licence: Apache-2.0 base; individual methods such as TruFor add non-commercial limits · released unknown · maintained

- **What it does:** An open-source Python library for running and benchmarking several forgery-detection methods behind one interface.
- **Good at:** Trying multiple methods side by side from one CLI or API.
- **Weak at:** Young project with few commits and no PyPI release yet; the licence depends on which method you use; MPS can give different outputs than CPU or CUDA.
- **What people say:** Small repo (54 stars at reading); the README is upfront that licences change with the method.
- **Links:** [Repo](https://github.com/photoholmes/photoholmes)
- **Discussion:** [1](https://github.com/photoholmes/photoholmes)
- **Popularity:** 55 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “PhotoHolmes is an open-source _python_ library designed to easily run and benchmark forgery detection methods on digital images.” [source](https://github.com/photoholmes/photoholmes)
- **Discussions that name it:** [1](https://github.com/photoholmes/photoholmes/issues/11) · [2](https://github.com/photoholmes/photoholmes/issues/4) · [3](https://github.com/photoholmes/photoholmes/issues/10)

### SAFIRE

**neural-model** · by Myung-Joon Kwon et al. · SAM-based, size unknown params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 (code); CC-BY-4.0 (weights and dataset, relaxed August 2026) · released 2024-12 · maintained

- **What it does:** A Segment-Anything-style forgery localiser that learns to separate regions by source image, handling multi-source forgeries (AAAI 2025).
- **Good at:** Pieces edited in from several different source images; licence now allows commercial use with attribution.
- **Weak at:** SAM-class model, heavier than CNN localisers; checkpoint on Google Drive; the README does not state size.
- **What people say:** Small but growing; 12 open issues. Footprint is my estimate.
- **Links:** [Repo](https://github.com/mjkwon2021/SAFIRE) · [Paper](https://arxiv.org/abs/2412.08197)
- **Discussion:** [1](https://github.com/mjkwon2021/SAFIRE)
- **Popularity:** 93 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “SAFIRE specializes in image forgery localization through two methods: binary localization and multi-source partitioning.” “Binary localization identifies the forged regions in an image by generating a heatmap that visualizes the probability of each pixel being manipulated.” [source](https://github.com/mjkwon2021/SAFIRE)
- **Discussions that name it:** [1](https://github.com/mjkwon2021/SAFIRE/issues/6) · [2](https://github.com/mjkwon2021/SAFIRE/issues/17)

### Sherloq

**tool-app** · by Guido Bartoli (community) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released unknown · maintained

- **What it does:** A Qt desktop toolkit of classical forensic views: error level analysis, noise separation, PRNU camera fingerprinting, copy-move clone detection, JPEG ghost maps and more.
- **Good at:** Letting an analyst explore an image by hand with well-known methods and no model downloads.
- **Weak at:** Not an automatic verdict tool and the author warns of bugs and missing features; needs an analyst to read the views.
- **What people say:** Popular (about 3.3k stars) as the open desktop alternative to web-based ELA sites; users treat it as a research aid.
- **Links:** [Repo](https://github.com/GuidoBartoli/sherloq)
- **Discussion:** [1](https://github.com/GuidoBartoli/sherloq)
- **Popularity:** 3,275 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Sherloq is a personal research project about implementing a fully integrated environment for digital image forensics.” [source](https://github.com/GuidoBartoli/sherloq)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48526810) · [2](https://github.com/GuidoBartoli/sherloq/issues/96) · [3](https://github.com/GuidoBartoli/sherloq/issues/99) · [4](https://github.com/GuidoBartoli/sherloq/issues/93) · [5](https://github.com/GuidoBartoli/sherloq/issues/5)

### TruFor

**neural-model** · by GRIP-UNINA (University of Naples) · unknown params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: non-commercial (informational and nonprofit use only) · released 2023-06 · maintained

- **What it does:** Fuses RGB features with a learned camera-noise fingerprint (Noiseprint++) in a transformer to output a localisation map, a reliability map and an image-level integrity score.
- **Good at:** Handles both classic cheapfakes and some deep-learning edits; the reliability map warns where its own answer is shaky.
- **Weak at:** Non-commercial licence, so not usable in a claims product; training code for Noiseprint++ still missing; open reports that published localisation numbers cannot be reproduced.
- **What people say:** The issue tracker is dominated by questions about training Noiseprint++, a batch-processing failure, a licence-clarification request for the weights, and reproduction of reported results. A community port runs the Noiseprint++ part on Apple Core ML with about 1 GB peak on a 4-megapixel image, taking more than ten seconds per image on an M4. The 2 GB footprint is my estimate.
- **Links:** [Hugging Face](https://huggingface.co/alastorid/TruFor-DnCNN-CoreML-FP16) · [Repo](https://github.com/grip-unina/TruFor)
- **Discussion:** [1](https://github.com/grip-unina/TruFor/issues) · [2](https://github.com/grip-unina/TruFor/issues/36) · [3](https://github.com/grip-unina/TruFor/issues/32)
- **Popularity:** 291 GitHub stars · 2 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://github.com/grip-unina/TruFor/issues/31) · [2](https://github.com/grip-unina/TruFor/issues/11) · [3](https://github.com/grip-unina/TruFor/issues/6) · [4](https://github.com/grip-unina/TruFor/issues/9) · [5](https://github.com/grip-unina/TruFor/issues/2)

### ManTra-Net

**neural-model** · by Yue Wu et al. (USC ISI) · unknown params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: non-commercial (commercial use needs a paid licence) · released 2019 · stale

- **What it does:** A single fully-convolutional network that localises copy-move, splicing, removal and enhancement edits at any image size.
- **Good at:** Historically popular, works on arbitrary image sizes, inference code and a pretrained model are available.
- **Weak at:** Keras 2.2 and TensorFlow 1.8 only; training code not released; the released model differs from the paper's description; non-commercial.
- **What people say:** Frequently used as a demo and baseline, though people complain about the ancient TensorFlow requirement.
- **Links:** [Repo](https://github.com/ISICV/ManTraNet)
- **Discussion:** [1](https://github.com/ISICV/ManTraNet)
- **Popularity:** 301 GitHub stars

### MVSS-Net

**neural-model** · by dong03 (Dong et al.) · unknown params · needs about 3 GB of memory (estimate) · runs on nvidia · licence: not stated in the repository · released 2021 · stale

- **What it does:** Multi-view, multi-scale supervised network combining noise and edge views for manipulation localisation (ICCV 2021, with a later MVSS-Net++).
- **Good at:** Lightweight compared with transformer localisers; pretrained variants provided.
- **Weak at:** No licence stated; setup is Python 3.6 with NVIDIA Apex; weights on Baidu and Google Drive.
- **What people say:** Widely cited baseline, but 24 issues and an old stack make it awkward to run now.
- **Links:** [Repo](https://github.com/dong03/MVSS-Net)
- **Discussion:** [1](https://github.com/dong03/MVSS-Net)
- **Popularity:** 337 GitHub stars

### Noiseprint

**neural-model** · by GRIP-UNINA · unknown params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: non-commercial (informational and nonprofit use only) · released 2019 · superseded

- **What it does:** A CNN that extracts a camera-model fingerprint residue from an image; inconsistencies in that residue reveal spliced regions.
- **Good at:** Camera-source consistency analysis without needing example forgeries.
- **Weak at:** Written for TensorFlow 1.2 and CUDA 8, so hard to run today; non-commercial; superseded by Noiseprint++ inside TruFor.
- **What people say:** Issue tracker is quiet and the stack is old; most people now use the Noiseprint++ inside TruFor instead.
- **Links:** [Repo](https://github.com/grip-unina/noiseprint)
- **Discussion:** [1](https://github.com/grip-unina/noiseprint)
- **Popularity:** 158 GitHub stars

### PSCC-Net

**neural-model** · by proteus1991 (Liu et al.) · unknown params · needs about 3 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2022 · stale

- **What it does:** Progressive spatio-channel correlation network that predicts manipulation masks coarse to fine (IEEE TCSVT).
- **Good at:** MIT licence and a synthetic-training recipe for creating training data.
- **Weak at:** Only 9 commits and 9 open issues; the training dataset sits on Baidu; weights are in a repo folder.
- **What people say:** Mentioned mainly as an academic baseline; no active user community seen.
- **Links:** [Repo](https://github.com/proteus1991/PSCC-Net)
- **Discussion:** [1](https://github.com/proteus1991/PSCC-Net)
- **Popularity:** 149 GitHub stars · licence on record: MIT

## Where to watch

- github.com/grip-unina
- github.com/scu-zjz (IMDLBenCo, Mesorch)
- github.com/mjkwon2021
- arXiv cs.CV: image forgery localization
- huggingface.co/models?search=forgery (mostly low-quality uploads)
