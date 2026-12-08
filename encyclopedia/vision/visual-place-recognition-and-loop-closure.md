# Visual place recognition and loop closure

*Family: [Vision](README.md) · 11 entries · maturity: mature · researched 2026-12-02*

Finds the most similar previously seen place for a query image, giving a global location guess or a loop-closure candidate.

**Uses:** SLAM loop closure for robots and drones; Coarse global localisation before fine pose estimation; Image geolocation and landmark retrieval; Candidate retrieval in SfM and relocalisation pipelines

## State of play

Classical bag-of-words (DBoW2/DBoW3/FBoW, FAB-MAP) still powers loop closure in ORB-SLAM-style systems because it is tiny and CPU-only. Learned global descriptors replaced it for accuracy: NetVLAD (2016) then CosPlace, EigenPlaces, MixVPR, SALAD, BoQ and DINOv2-based methods such as AnyLoc and SelaVPR. MegaLoc (2025) is the current all-rounder: one MIT model trained across many datasets. Most newer models are DINOv2 ViT-B sized, so they fit easily in 16 GB; the issue is domain shift (caves, underwater, night) and speed on embedded boards.

## What's still missing

No open, tiny learned descriptor that runs on microcontrollers; no standard learned replacement packaged as a drop-in for DBoW inside SLAM front ends.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [BoQ (Bag of Queries)](#boq-bag-of-queries) | neural-model | 2 GB | ≤16 GB | nvidia | MIT | maintained |
| [CosPlace](#cosplace) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [DBoW2 / DBoW3 / FBoW](#dbow2--dbow3--fbow) | library | 1 GB | ≤16 GB | cpu, phone | DBoW2/DBoW3: custom (GitHub shows NOASSERTION; read LICENSE); FBoW: no licence file on GitHub | maintained |
| [EigenPlaces](#eigenplaces) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [MegaLoc](#megaloc) | neural-model | 2 GB | ≤16 GB | nvidia, apple, cpu | MIT | active |
| [SALAD](#salad) | neural-model | 2 GB | ≤16 GB | nvidia, apple | GPL-3.0 | maintained |
| [AnyLoc](#anyloc) | neural-model | 16 GB | ≤16 GB | nvidia | BSD-3-Clause | stale |
| [MixVPR](#mixvpr) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | no licence file on GitHub (check before use) | stale |
| [NetVLAD (and Patch-NetVLAD)](#netvlad-and-patch-netvlad) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | MIT (both repositories) | superseded |
| [OpenFABMAP](#openfabmap) | classical-method | 1 GB | ≤16 GB | cpu | other (see repo) | stale |
| [SelaVPR and CricaVPR](#selavpr-and-cricavpr) | neural-model | 4 GB | ≤16 GB | nvidia | MIT | stale |

## Entries

### BoQ (Bag of Queries)

**neural-model** · by Amar Ali-bey et al. · ResNet50 or DINOv2 backbones params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2024 · maintained

- **What it does:** Learned queries cross-attend to backbone features to aggregate a global descriptor; CVPR 2024.
- **Good at:** Strong accuracy with either CNN or DINOv2 backbone; MIT.
- **Weak at:** Less general than MegaLoc across domains.
- **What people say:** A GitHub question asks which feature dimension BoQ uses with the DINOv2 backbone, both in the README experiments and in the paper's table.
- **Links:** [Repo](https://github.com/amaralibey/Bag-of-Queries)
- **Discussion:** [1](https://github.com/amaralibey/Bag-of-Queries/issues/5)
- **Popularity:** 200 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “BoQ is a new architecture for visual place recognition that learns a set of global learned queries (Bag-of-Queries) to probe the input’s local features via cross-attention, insuring consistent information aggregation.” [source](https://github.com/amaralibey/Bag-of-Queries)

### CosPlace

**neural-model** · by Gabriele Berton et al. · ResNet backbones (about 25M for ResNet50) params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2022 · maintained

- **What it does:** Trains VPR as classification over geographic cells, giving a compact, fast global descriptor.
- **Good at:** Small and fast; MIT; good for large-scale geolocalisation.
- **Weak at:** Surpassed in robustness by DINOv2-based models.
- **What people say:** A GitHub question asks how much recall would drop on very small, roughly 64x64 pixel inputs, and whether the model is practical for an edge device.
- **Links:** [Repo](https://github.com/gmberton/CosPlace)
- **Discussion:** [1](https://github.com/gmberton/CosPlace/issues/52)
- **Popularity:** 405 GitHub stars · licence on record: MIT

### DBoW2 / DBoW3 / FBoW

**library** · by Dorian Galvez-Lopez; Rafael Munoz-Salinas · needs about 1 GB of memory (estimate) · runs on cpu, phone · licence: DBoW2/DBoW3: custom (GitHub shows NOASSERTION; read LICENSE); FBoW: no licence file on GitHub · released 2014 · maintained

- **What it does:** Bag-of-visual-words C++ libraries: a vocabulary tree built from binary (ORB/BRIEF) or float descriptors plus an inverted-index database for fast image lookup. FBoW is an optimised rewrite; DBoW3 points users to it.
- **Good at:** CPU only, tiny, fast; the loop-closure engine inside ORB-SLAM style SLAM.
- **Weak at:** Hand-crafted features, lower recall than learned descriptors; vocabulary is domain-specific; DBoW2 last updated 2021.
- **Research note (no link, unverified):** Still the default loop-closure method in classic SLAM stacks, though learned retrieval is replacing it in new work.
- **Links:** [Repo](https://github.com/dorian3d/DBoW2) · [Home](https://github.com/rmsalinas/DBow3)
- **Popularity:** 948 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “DBoW2 is an improved version of the DBow library, an open source C++ library for indexing and converting images into a bag-of-word representation.” “It implements a hierarchical tree for approximating nearest neighbours in the image feature space and creating a visual vocabulary.” [source](https://github.com/dorian3d/DBoW2)

### EigenPlaces

**neural-model** · by Gabriele Berton et al. · ResNet/EfficientNet-class backbones params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2023 · maintained

- **What it does:** Improves CosPlace by training for viewpoint robustness with automatic viewpoint clustering.
- **Good at:** Viewpoint-robust descriptors at modest size.
- **Weak at:** Same limits as CosPlace on strong domain shifts.
- **What people say:** A GitHub report says a ResNet-50 retrain did not reproduce the paper's reported recall, and asks for help checking the hyperparameters.
- **Links:** [Repo](https://github.com/gmberton/EigenPlaces) · [Home](https://github.com/gmberton/VPR-methods-evaluation)
- **Discussion:** [1](https://github.com/gmberton/EigenPlaces/issues/3)
- **Popularity:** 169 GitHub stars · licence on record: MIT

### MegaLoc

**neural-model** · by Gabriele Berton and collaborators · about 229M params · needs about 2 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT · released 2025-02 · active

- **What it does:** DINOv2-based image-retrieval model giving an 8448-dimension L2-normalised descriptor; claims to work across place recognition, localisation and landmark retrieval. Loaded with one torch.hub call.
- **Good at:** One model for indoor, outdoor and varied datasets, MIT, simple API; supported as a retrieval option in hloc.
- **Weak at:** Training code and data will not be released; 8448-dim descriptor is large for huge databases; authors advise against fine-tuning unless data is very unusual (caves, underwater).
- **What people say:** A GitHub request asks for the training code and dataset to be shared.
- **Links:** [Hugging Face](https://huggingface.co/gberton/MegaLoc) · [Repo](https://github.com/gmberton/MegaLoc)
- **Discussion:** [1](https://github.com/gmberton/MegaLoc/issues/5)
- **Popularity:** 335 GitHub stars · 10 Hugging Face likes · 90,190 recent downloads · licence on record: mit

### SALAD

**neural-model** · by Sergio Izquierdo and Javier Civera · DINOv2 backbone with optimal-transport aggregation params · needs about 2 GB of memory (estimate) · runs on nvidia, apple · licence: GPL-3.0 · released 2023 · maintained

- **What it does:** Aggregates DINOv2 patch features with Sinkhorn optimal transport into a compact descriptor.
- **Good at:** Strong accuracy with a DINOv2-B backbone and small descriptor.
- **Weak at:** GPL-3.0 licence limits proprietary use; superseded in generality by MegaLoc.
- **What people say:** A GitHub report calls the method a new strategy for visual place recognition and asks how to organize multiple datasets and generate the required .npy files.
- **Links:** [Repo](https://github.com/serizba/salad)
- **Discussion:** [1](https://github.com/serizba/salad/issues/3)
- **Popularity:** 397 GitHub stars · licence on record: GPL-3.0

### AnyLoc

**neural-model** · by AnyLoc authors (IIIT Hyderabad / CMU / others) · DINOv2 ViT-G14 plus VLAD centres (ViT-S/B/L options) params · needs about 16 GB of memory (estimate) · runs on nvidia · licence: BSD-3-Clause · released 2023-08 · stale

- **What it does:** Universal VPR from DINOv2 patch features aggregated with VLAD, tested on underwater, cave, aerial and degraded-corridor datasets.
- **Good at:** Unstructured and unusual environments, no VPR-specific training.
- **Weak at:** Heavy environment (about 11 GB conda env); ViT-G needs about 16 GB; last repo update early 2024; superseded on standard benchmarks.
- **Research note (no link, unverified):** Used for robotics outside city streets; the README says one 16 GB GPU should ideally work.
- **Links:** [Repo](https://github.com/AnyLoc/AnyLoc)
- **Popularity:** 661 GitHub stars · licence on record: BSD-3-Clause

### MixVPR

**neural-model** · by Amar Ali-bey et al. · ResNet50 plus MLP-Mixer aggregation params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: no licence file on GitHub (check before use) · released 2022 · stale

- **What it does:** Global descriptor built by mixing feature-map positions with an MLP-Mixer head.
- **Good at:** Compact and fast.
- **Weak at:** No stated licence; last code update 2022.
- **Research note (no link, unverified):** A common reference method; successor BoQ from the same author is MIT.
- **Links:** [Repo](https://github.com/amaralibey/MixVPR)
- **Popularity:** 339 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “This paper introduces MixVPR, a novel all-MLP feature aggregation method that addresses the challenges of large-scale Visual Place Recognition, while remaining practical for real-world scenarios with strict latency requirements.” [source](https://github.com/amaralibey/MixVPR)
- **When to use it, from the project's page** (picked by a model, not rewritten): “This paper introduces MixVPR, a novel all-MLP feature aggregation method that addresses the challenges of large-scale Visual Place Recognition, while remaining practical for real-world scenarios with strict latency requirements.” [source](https://github.com/amaralibey/MixVPR)

### NetVLAD (and Patch-NetVLAD)

**neural-model** · by Relja Arandjelovic et al.; Patch-NetVLAD by QUT Robotics (QVPR) · VGG16-class backbone (about 15-150M depending on variant) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT (both repositories) · released 2016 · superseded

- **What it does:** CNN descriptor with a learned VLAD layer; the original deep VPR method. Patch-NetVLAD adds multi-scale local re-ranking.
- **Good at:** Still shipped as a reference retrieval option in hloc and many robotics stacks.
- **Weak at:** Original code is MATLAB/TensorFlow era; much lower recall than DINOv2-based methods.
- **Research note (no link, unverified):** Everyone's baseline; PyTorch ports exist but are small and unofficial.
- **Links:** [Repo](https://github.com/Relja/netvlad) · [Home](https://github.com/QVPR/Patch-NetVLAD)
- **Popularity:** 614 GitHub stars · licence on record: MIT

### OpenFABMAP

**classical-method** · by community (Arren Glover) · needs about 1 GB of memory (estimate) · runs on cpu · licence: other (see repo) · released 2013 · stale

- **What it does:** Open C++ implementation of FAB-MAP, an appearance-only probabilistic place recognition method using a visual vocabulary.
- **Good at:** Probabilistic appearance matching on CPU.
- **Weak at:** Dated; modest accuracy compared with modern descriptors.
- **Research note (no link, unverified):** A historical reference; superseded by DBoW and learned methods.
- **Links:** [Repo](https://github.com/arrenglover/openfabmap)
- **Popularity:** 230 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “FAB-MAP is a Simultaneous Localisation and Mapping algorithm which operates solely in appearance space.” [source](https://github.com/arrenglover/openfabmap)
- **When to use it, from the project's page** (picked by a model, not rewritten): “FAB-MAP performs location matching between places that have been visited within the world as well as providing a measure of the probability of being at a new, previously unvisited location.” [source](https://github.com/arrenglover/openfabmap)

### SelaVPR and CricaVPR

**neural-model** · by Feng Lu et al. · DINOv2 with adapters params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2024 · stale

- **What it does:** Adapt DINOv2 for place recognition with lightweight adapters (SelaVPR) and cross-image correlation (CricaVPR).
- **Good at:** Strong accuracy with parameter-efficient adaptation; local re-ranking in SelaVPR.
- **Weak at:** Repos have been quiet since early 2024; re-ranking adds cost.
- **Research note (no link, unverified):** Appear regularly in VPR comparison tables alongside SALAD and BoQ.
- **Links:** [Repo](https://github.com/Lu-Feng/SelaVPR) · [Home](https://github.com/Lu-Feng/CricaVPR)
- **Popularity:** 271 GitHub stars · licence on record: MIT

## Where to watch

- gmberton (MegaLoc, CosPlace, EigenPlaces, awesome-Visual-Place-Recognition)
- amaralibey (OpenVPRLab)
- cvg/hloc
- r/computervision and r/robotics
- ORB-SLAM3 and loop-closure threads
