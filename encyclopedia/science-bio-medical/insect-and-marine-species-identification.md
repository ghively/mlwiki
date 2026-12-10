# Insect and marine species identification

*Family: [Science, bio & medical](README.md) · 9 entries · maturity: early · researched 2026-12-02*

Identify insects from images or DNA barcodes and detect or classify underwater animals and plankton, for biodiversity monitoring.

**Uses:** automated moth and insect trap analysis; DNA-barcode taxonomy assignment; deep-sea video annotation; plankton imaging and classification; coral and benthic cover estimation

## State of play

This is a thin category dominated by research releases and project-specific detectors. For insects, BIOSCAN-5M (5 million specimens with images, barcodes and taxonomy) drives models such as BarcodeBERT and BIOSCAN-CLIP, and field systems like Insect Detect and the AMI moth-trap pipeline run YOLO-style detectors plus a classifier on cheap hardware. For the ocean, FathomNet and MBARI provide labelled images and a handful of YOLO detectors, EcoTaxa serves plankton classification, and NOAA publishes small YOLO11 cover classifiers. General foundation models such as BioCLIP 2 (covered elsewhere in the catalogue) are the usual zero-shot option. Open problems are the long tail of species, domain shift between cameras, and a lack of general-purpose small marine species classifiers.

## What's still missing

No general-purpose small marine-species classifier at BioCLIP 2 quality that is trained specifically on underwater imagery; marine and insect models are mostly project-specific detectors.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AMI data companion and ami-ml (Automated Monitoring of Insects)](#ami-data-companion-and-ami-ml-automated-monitoring-of-insects) | tool-app | 4 GB | ≤16 GB | nvidia, cpu | AGPL-3.0 | active |
| [BarcodeBERT](#barcodebert) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [BIOSCAN-CLIP and BIOSCAN-5M baselines](#bioscan-clip-and-bioscan-5m-baselines) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | MIT for BIOSCAN-CLIP code; BIOSCAN-5M dataset terms differ (see repo) | maintained |
| [BLAST and k-mer taxonomy assignment (classical barcode matching)](#blast-and-k-mer-taxonomy-assignment-classical-barcode-matching) | classical-method | 4 GB | ≤16 GB | cpu | public domain (BLAST+) | active |
| [EcoTaxa](#ecotaxa) | tool-app | 4 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [fathomnet-py and VARS annotation](#fathomnet-py-and-vars-annotation) | library | 0.5 GB | ≤16 GB | cpu | MIT (fathomnet-py); Apache-2.0 (VARS annotation) | active |
| [Insect Detect](#insect-detect) | neural-model | 0.5 GB | ≤16 GB | npu, cpu | AGPL-3.0 | active |
| [MBARI and FathomNet YOLO detectors](#mbari-and-fathomnet-yolo-detectors) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | CC BY-4.0 on the cards (Ultralytics YOLO code is AGPL-3.0) | active |
| [NOAA benthic cover YOLO11 classifiers](#noaa-benthic-cover-yolo11-classifiers) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | AGPL-3.0 | active |

## Entries

### AMI data companion and ami-ml (Automated Monitoring of Insects)

**tool-app** · by Rolnick Lab (Mila) and partners · YOLO-style detector plus species classifier params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: AGPL-3.0 · released 2023-01 · active

- **What it does:** Desktop app and ML code for analysing images from autonomous moth-trap stations: detect moths, classify species and summarise counts.
- **Good at:** End-to-end pipeline for light-trap images; regional species lists.
- **Weak at:** Small project; moth-focused; AGPL licence.
- **Links:** [Repo](https://github.com/RolnickLab/ami-data-companion)
- **Popularity:** 10 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://github.com/RolnickLab/ami-data-companion/pull/94) · [2](https://github.com/RolnickLab/ami-data-companion/pull/141) · [3](https://github.com/RolnickLab/ami-data-companion/pull/122) · [4](https://github.com/RolnickLab/ami-data-companion/pull/113)

### BarcodeBERT

**neural-model** · by BIOSCAN-ML (Vector Institute, UBC, Guelph and collaborators) · about 29M params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024-11 · active

- **What it does:** Transformer pretrained on DNA barcodes (insect COI sequences) to produce embeddings and classify to species or genus; trained with k-mer tokens.
- **Good at:** Tiny; useful for taxonomy assignment where images are not available.
- **Weak at:** Barcode input only; limited to taxa in training data; tiny community.
- **What people say:** Repo pull requests show setup problems users hit: one pinned dependency versions so uv resolves compatible numba and llvmlite builds on Python 3.11 and later, and another stopped the scripts from calling torch.cuda on machines without CUDA.
- **Links:** [Hugging Face](https://huggingface.co/bioscan-ml/BarcodeBERT) · [Repo](https://github.com/bioscan-ml/BarcodeBERT)
- **Discussion:** [1](https://github.com/bioscan-ml/BarcodeBERT/pull/22) · [2](https://github.com/bioscan-ml/BarcodeBERT/pull/14)
- **Popularity:** 18 GitHub stars · 1 Hugging Face likes · 384 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/bioscan-ml/BarcodeBERT/pull/23)

### BIOSCAN-CLIP and BIOSCAN-5M baselines

**neural-model** · by BIOSCAN-ML · CLIP-style image, DNA and text encoders; ViT baselines params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT for BIOSCAN-CLIP code; BIOSCAN-5M dataset terms differ (see repo) · released 2024-05 · maintained

- **What it does:** Contrastive model aligning insect images, DNA barcodes and taxonomic labels, for retrieval and classification; the repo also supplies baselines on the 5M-specimen dataset.
- **Good at:** Multimodal insect retrieval using image or DNA queries.
- **Weak at:** Research code; modest adoption.
- **What people say:** Users trying to reproduce results ask whether the released weights, including the Hugging Face copies, were trained on the train split, since their reproduced top-1 accuracy did not match. Others ask where the training code and the bioscan and insect data files come from.
- **Links:** [Hugging Face](https://huggingface.co/birder-project/vit_b16_ls_franca-bioscan5m) · [Repo](https://github.com/bioscan-ml/BIOSCAN-CLIP)
- **Discussion:** [1](https://github.com/bioscan-ml/clibd/issues/37) · [2](https://github.com/bioscan-ml/clibd/issues/1) · [3](https://github.com/bioscan-ml/clibd/issues/2)
- **Popularity:** 21 GitHub stars · 1 Hugging Face likes · 69 recent downloads · licence on record: apache-2.0

### BLAST and k-mer taxonomy assignment (classical barcode matching)

**classical-method** · by NCBI and community · needs about 4 GB of memory (estimate) · runs on cpu · licence: public domain (BLAST+) · released 1990 · active

- **What it does:** Align a barcode against a reference database (BLAST+) or use k-mer classifiers to assign taxa without neural models; the long-standing baseline for metabarcoding.
- **Good at:** Transparent and well understood; no training; runs on a laptop with a local database.
- **Weak at:** Database must be downloaded and kept current; slower than learned embeddings for huge searches.
- **Research note (no link, unverified):** Treated as the reference method against which BarcodeBERT is compared.
- **Links:** [Home](https://blast.ncbi.nlm.nih.gov/)

### EcoTaxa

**tool-app** · by Laboratoire d'Oceanographie de Villefranche (Sorbonne) · n/a (random forest and CNN features) params · needs about 4 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2020-03 · active

- **What it does:** Web application (self-hostable backend) for sorting plankton and particle images from imaging instruments: humans validate predictions and the classifier learns.
- **Good at:** Standard tool in plankton imaging; human-in-the-loop classification.
- **Weak at:** Server setup is not trivial; focused on plankton.
- **Links:** [Repo](https://github.com/EcoTaxa/ecotaxa_back)
- **Popularity:** 8 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “It leverages deep learning and an efficient user interface to allow taxonomists to classify thousands of images per day.” [source](https://github.com/EcoTaxa/ecotaxa_back)
- **Discussions that name it:** [1](https://github.com/ecotaxa/ecotaxa_back/issues/49) · [2](https://github.com/ecotaxa/ecotaxa_back/pull/53) · [3](https://github.com/ecotaxa/ecotaxa_back/pull/72)

### fathomnet-py and VARS annotation

**library** · by FathomNet / MBARI · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT (fathomnet-py); Apache-2.0 (VARS annotation) · released 2017-05 · active

- **What it does:** A Python client for the open FathomNet image database of labelled marine life, and MBARI's video annotation application for building new labelled data.
- **Good at:** Downloading labelled underwater images for training; open annotation pipeline.
- **Weak at:** Not models themselves; images vary widely in quality.
- **Links:** [Repo](https://github.com/fathomnet/fathomnet-py) · [Home](https://github.com/mbari-org/vars-annotation)
- **Popularity:** 39 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “The fathomnet-py API offers native Python interaction with the FathomNet REST API, abstracting away the underlying HTTP requests.” [source](https://github.com/fathomnet/fathomnet-py)
- **Discussions that name it:** [1](https://github.com/fathomnet/fathomnet-py/issues/15) · [2](https://github.com/fathomnet/fathomnet-py/issues/10) · [3](https://github.com/fathomnet/fathomnet-py/issues/19) · [4](https://github.com/fathomnet/fathomnet-py/pull/36)

### Insect Detect

**neural-model** · by Maximilian Sittinger (community project) · YOLO nano-size detector plus a small classifier params · needs about 0.5 GB of memory (estimate) · runs on npu, cpu · licence: AGPL-3.0 · released 2022-12 · active

- **What it does:** DIY insect camera trap that runs a YOLO detector and a classification model on a Luxonis OAK-D camera for continuous, low-power flower-visitor monitoring; this repo holds the training notebooks and classifier.
- **Good at:** Cheap edge hardware; open training notebooks; designed for field use.
- **Weak at:** Limited taxonomic groups; AGPL licence; relies on a specific camera.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/maxsitt/insect-detect-ml)
- **Popularity:** 23 GitHub stars · licence on record: AGPL-3.0

### MBARI and FathomNet YOLO detectors

**neural-model** · by MBARI / FathomNet · YOLOv8 to YOLO11x (the megalodon 2024 checkpoint is 114 MB) params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: CC BY-4.0 on the cards (Ultralytics YOLO code is AGPL-3.0) · released 2023-08 · active

- **What it does:** Detectors for deep-sea animals and debris trained on MBARI and FathomNet annotations: benthic and midwater supercategory detectors, a one-million-image single-class model and a trash detector.
- **Good at:** Out-of-the-box deep-sea animal localisation; small; open licences on the weights.
- **Weak at:** Detection into broad categories, not fine species ID; tied to MBARI-style imagery.
- **Research note (no link, unverified):** Hub activity is low (tens to hundreds of downloads) so practitioner feedback is limited.
- **Links:** [Hugging Face](https://huggingface.co/FathomNet/megalodon-2024-yolov11)
- **Popularity:** 224 recent downloads · licence on record: cc-by-4.0

### NOAA benthic cover YOLO11 classifiers

**neural-model** · by NOAA NMFS-OSI · YOLO11 medium classifier (about 10M) params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: AGPL-3.0 · released 2026-03 · active

- **What it does:** Classifiers for benthic cover types (corals, algae, substrate) in Pacific survey photos, published as Hub checkpoints.
- **Good at:** Small and ready to run on survey imagery of the region.
- **Weak at:** Region-specific; AGPL licence carries over from Ultralytics.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/NMFS-OSI/yolo11m-cls-noaa-pacific-benthic-cover-t1)
- **Family** (as declared on Hugging Face): quantized from [Ultralytics/YOLO11](https://huggingface.co/Ultralytics/YOLO11)
- **Popularity:** 58 recent downloads · licence on record: agpl-3.0

## Where to watch

- github.com/bioscan-ml
- huggingface.co/FathomNet
- fathomnet.org
- github.com/mbari-org
- r/biodiversity and iNaturalist forum
- Imageomics Institute (BioCLIP 2)
