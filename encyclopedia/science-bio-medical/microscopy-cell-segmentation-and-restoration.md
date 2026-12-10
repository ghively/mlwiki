# Microscopy cell segmentation and restoration

*Family: [Science, bio & medical](README.md) · 13 entries · maturity: mature · researched 2026-12-02*

Find and outline cells and nuclei in microscope images, track them, and remove noise from fluorescence images using self-supervised denoising.

**Uses:** nucleus and whole-cell segmentation for counting; 3D tissue segmentation; interactive annotation with promptable models; denoising low-light fluorescence images without clean targets; building a lab-specific model with human-in-the-loop training

## State of play

Cellpose and StarDist remain the two standard local tools; Cellpose-SAM (Cellpose 4) replaced the older cyto/nuclei models with a SAM-based encoder for broader generalisation, and the project also ships Cellpose3 restoration models. micro-sam brings promptable SAM to napari for annotation and fine-tuning. InstanSeg, CellSAM and DeepCell/Mesmer cover fast or tissue-oriented segmentation. For restoration, Noise2Void and CARE (CSBDeep) are the classic self-supervised approaches and CAREamics is the PyTorch Lightning successor. Plain classical tools (thresholding plus watershed, ilastik random forests, CellProfiler pipelines) are still widely used because they are transparent and need almost no compute. Licence note: Cellpose models were trained on CC BY-NC data, which complicates commercial use.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [CARE (CSBDeep)](#care-csbdeep) | neural-model | 3 GB | ≤16 GB | nvidia, cpu | BSD-3-Clause | maintained |
| [CAREamics](#careamics) | library | 4 GB | ≤16 GB | nvidia, apple, cpu | BSD-3-Clause | active |
| [Cellpose-SAM (Cellpose 4)](#cellpose-sam-cellpose-4) | neural-model | 8 GB | ≤16 GB | nvidia, apple, cpu | BSD-3-Clause code and Hub weights; the project states its models were trained on data licensed CC BY-NC, so check before commercial use | active |
| [CellProfiler](#cellprofiler) | tool-app | 2 GB | ≤16 GB | cpu | BSD-style (see repo) | active |
| [CellSAM](#cellsam) | neural-model | ? | ? | nvidia | Apache-2.0 | maintained |
| [DeepCell and Mesmer](#deepcell-and-mesmer) | neural-model | 6 GB | ≤16 GB | nvidia, cpu | Apache-2.0 per repo metadata; read LICENSE and model terms before commercial use | maintained |
| [ilastik](#ilastik) | tool-app | 2 GB | ≤16 GB | cpu | GPL (see repo) | active |
| [InstanSeg](#instanseg) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [micro-sam (Segment Anything for Microscopy)](#micro-sam-segment-anything-for-microscopy) | neural-model | 6 GB | ≤16 GB | nvidia, apple, cpu | MIT | active |
| [scikit-image thresholding and watershed (classical baseline)](#scikit-image-thresholding-and-watershed-classical-baseline) | classical-method | 0.5 GB | ≤16 GB | cpu, browser | BSD-3-Clause | active |
| [StarDist](#stardist) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | BSD-3-Clause | maintained |
| [Cellpose 3 (cyto3 and restoration models)](#cellpose-3-cyto3-and-restoration-models) | neural-model | 4 GB | ≤16 GB | nvidia, apple, cpu | BSD-3-Clause code; trained on CC BY-NC data per project | superseded |
| [Noise2Void (N2V)](#noise2void-n2v) | neural-model | 3 GB | ≤16 GB | nvidia, cpu | see repo (no SPDX licence shown) | stale |

## Entries

### CARE (CSBDeep)

**neural-model** · by Weigert, Myers and collaborators · small U-Net params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: BSD-3-Clause · released 2018-06 · maintained

- **What it does:** Content-aware image restoration trained on paired low-quality and high-quality images, for denoising and resolution recovery.
- **Good at:** Very good restoration when matched training pairs exist; the original reference approach.
- **Weak at:** Needs paired data; TensorFlow stack.
- **What people say:** A pull request added BioImage.io Modelzoo export to CSBDeep, matching what Fiji supports.
- **Links:** [Repo](https://github.com/CSBDeep/CSBDeep)
- **Discussion:** [1](https://github.com/CSBDeep/CSBDeep/pull/51)
- **Popularity:** 337 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “This is the CSBDeep Python package, which provides a toolbox for content-aware restoration of fluorescence microscopy images (CARE), based on deep learning via Keras and TensorFlow.” [source](https://github.com/CSBDeep/CSBDeep)
- **Discussions that name it:** [1](https://github.com/CSBDeep/CSBDeep/issues/30) · [2](https://github.com/CSBDeep/CSBDeep/issues/31) · [3](https://github.com/CSBDeep/CSBDeep/issues/47)

### CAREamics

**library** · by CAREamics team (Jug lab, Human Technopole, Fondazione) · small U-Nets params · needs about 4 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: BSD-3-Clause · released 2023-02 · active

- **What it does:** PyTorch Lightning library for microscopy image restoration, carrying Noise2Void and CARE-style training in one modern package with a napari plugin.
- **Good at:** Active development; consistent API across denoising methods; works with Lightning callbacks.
- **Weak at:** Younger and smaller community; configuration errors from validation can be confusing.
- **What people say:** GitHub issues complain that pydantic validation errors in the convenience functions are overwhelming, and newcomers ask how to run it on plain 2D images.
- **Links:** [Repo](https://github.com/CAREamics/careamics)
- **Discussion:** [1](https://github.com/CAREamics/careamics/issues/356) · [2](https://github.com/CAREamics/careamics/issues/409)
- **Popularity:** 162 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/CAREamics/careamics/pull/396) · [2](https://github.com/CAREamics/careamics/pull/180) · [3](https://github.com/CAREamics/careamics/pull/1055) · [4](https://github.com/CAREamics/careamics/pull/240) · [5](https://github.com/CAREamics/careamics/pull/653)

### Cellpose-SAM (Cellpose 4)

**neural-model** · by MouseLand (Pachitariu and Stringer labs, HHMI Janelia) · about 300M (SAM-style ViT-L encoder; approximate) params · needs about 8 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: BSD-3-Clause code and Hub weights; the project states its models were trained on data licensed CC BY-NC, so check before commercial use · released 2025-04 · active

- **What it does:** Generalist cell and nucleus segmentation that handles different stains, sizes, blur and noise without choosing a model; also works in 3D and can be fine-tuned with human-in-the-loop training in the GUI.
- **Good at:** Out-of-the-box segmentation across image types; 3D support; GUI plus CLI plus notebooks; free hosted Space for batch tests.
- **Weak at:** Heavier than older Cellpose models (project says at least 8 GB RAM, 16 to 32 GB for 3D or big images); can miss patches on very large images.
- **What people say:** Users report that models fine-tuned on small chunks work on chunks but fail on random rectangular regions of a full image, and others see the stock model segmenting most of a 3000x5000 DAPI slide scan but failing on parts; the maintainers suggest tiling-and-normalisation as the cause and recommend turning off normalisation.
- **Links:** [Hugging Face](https://huggingface.co/mouseland/cellpose-sam) · [Repo](https://github.com/MouseLand/cellpose) · [Paper](https://www.biorxiv.org/content/10.1101/2025.04.28.651001v1)
- **Discussion:** [1](https://github.com/MouseLand/cellpose/issues/1276)
- **Popularity:** 2,466 GitHub stars · 31 Hugging Face likes · licence on record: bsd-3-clause
- **Discussions that name it:** [1](https://github.com/MouseLand/cellpose/issues/972) · [2](https://github.com/MouseLand/cellpose/issues/56) · [3](https://github.com/MouseLand/cellpose/issues/886)

### CellProfiler

**tool-app** · by Broad Institute Imaging Platform · needs about 2 GB of memory (estimate) · runs on cpu · licence: BSD-style (see repo) · released 2011-04 · active

- **What it does:** Free pipeline tool for measuring cells in large image sets with classic image-processing modules; recent versions can call Cellpose and other models.
- **Good at:** Batch measurement of thousands of images; reproducible pipelines; interpretable.
- **Weak at:** Pipeline-building takes learning; segmentation modules lag the deep models.
- **What people say:** One commenter notes that CellProfiler is open source and was used for a published paper.
- **Links:** [Repo](https://github.com/CellProfiler/CellProfiler)
- **Discussion:** [1](https://news.ycombinator.com/item?id=12339424)
- **Popularity:** 1,144 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “CellProfiler is a free open-source software designed to enable biologists without training in computer vision or programming to quantitatively measure phenotypes from thousands of images automatically.” [source](https://github.com/CellProfiler/CellProfiler)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=17835809)

### CellSAM

**neural-model** · by Van Valen Lab (Caltech) · SAM-based (size not checked) params · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2024-02 · maintained

- **What it does:** Cell segmentation foundation model that uses a learned detector to prompt SAM, so it needs no manual prompts.
- **Good at:** Prompt-free whole-cell segmentation across tissue, culture and bacteria.
- **Weak at:** Smaller community; GPU needed.
- **Links:** [Repo](https://github.com/vanvalenlab/cellSAM)
- **Popularity:** 223 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/vanvalenlab/cellSAM/issues/90) · [2](https://github.com/vanvalenlab/cellSAM/issues/74) · [3](https://github.com/vanvalenlab/cellSAM/pull/88) · [4](https://github.com/vanvalenlab/cellSAM/issues/80)

### DeepCell and Mesmer

**neural-model** · by Van Valen Lab (Caltech) · ResNet-50 plus feature pyramid (tens of millions) params · needs about 6 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 per repo metadata; read LICENSE and model terms before commercial use · released 2018-05 · maintained

- **What it does:** TensorFlow library for single-cell analysis with the Mesmer model for whole-cell and nuclear segmentation of multiplexed tissue images.
- **Good at:** Tissue multiplexed imaging (e.g., CODEX, MIBI) where Cellpose is not specialised.
- **Weak at:** TensorFlow stack; heavier install.
- **What people say:** Contributors have added a multiplex segmentation app that predicts nuclear and whole-cell compartments, plus random-crop augmentation for training.
- **Links:** [Repo](https://github.com/vanvalenlab/deepcell-tf)
- **Discussion:** [1](https://github.com/vanvalenlab/deepcell-tf/pull/413) · [2](https://github.com/vanvalenlab/deepcell-tf/pull/371)
- **Popularity:** 481 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/vanvalenlab/deepcell-tf/pull/406)

### ilastik

**tool-app** · by ilastik team (EMBL / HCI Heidelberg) · n/a (random forest pixel classifier) params · needs about 2 GB of memory (estimate) · runs on cpu · licence: GPL (see repo) · released 2012-05 · active

- **What it does:** Interactive machine-learning app: you paint a few labels on an image and a random forest on hand-crafted features segments or classifies the rest, including 3D and tracking workflows.
- **Good at:** Needs no GPU or training setup; transparent and fast to iterate; good for texture-based segmentation.
- **Weak at:** Less accurate than deep models on complex scenes; features chosen by the user.
- **Links:** [Repo](https://github.com/ilastik/ilastik)
- **Popularity:** 421 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=17208814) · [2](https://news.ycombinator.com/item?id=40314195) · [3](https://github.com/ilastik/ilastik/pull/3048)

### InstanSeg

**neural-model** · by InstanSeg team (Goldsborough et al.) · small (millions) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-08 · active

- **What it does:** PyTorch cell and nucleus segmentation pipeline for fluorescence and brightfield that predicts instances end-to-end, with QuPath integration.
- **Good at:** Fast and light enough for CPU; works in a pathology viewer; permissive licence.
- **Weak at:** Smaller community than Cellpose; fewer pretrained model variants.
- **What people say:** One user got a TypeError while running the export_model notebook to export a model.
- **Links:** [Repo](https://github.com/instanseg/instanseg)
- **Discussion:** [1](https://github.com/instanseg/instanseg/issues/114)
- **Popularity:** 256 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “InstanSeg is a pytorch-based cell and nucleus segmentation pipeline for fluorescence and brightfield microscopy images.” [source](https://github.com/instanseg/instanseg)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It's capable of accurately segmenting both nuclei and whole cells.” [source](https://github.com/instanseg/instanseg)
- **Discussions that name it:** [1](https://github.com/instanseg/instanseg/issues/54) · [2](https://github.com/instanseg/instanseg/issues/141) · [3](https://github.com/instanseg/instanseg/issues/111) · [4](https://github.com/instanseg/instanseg/issues/34)

### micro-sam (Segment Anything for Microscopy)

**neural-model** · by Computational Cell Analytics (University of Goettingen) · SAM ViT-B / ViT-L / ViT-H sizes (about 93M to 640M) params · needs about 6 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT · released 2023-05 · active

- **What it does:** SAM fine-tuned on microscopy data, packaged as a napari plugin and Python library for interactive annotation, automatic segmentation, tracking and further fine-tuning.
- **Good at:** Fast interactive annotation in 2D, 3D and time-lapse; fine-tuning notebooks; automatic instance segmentation mode.
- **Weak at:** Heavier install; installers were reported out of date; multi-channel fine-tuning needs custom code.
- **What people say:** Users hit a Windows error loading custom C++ ops; the maintainers said the one-click installers were outdated and told people to install from conda-forge instead. Other threads ask for multi-channel fluorescence fine-tuning.
- **Links:** [Repo](https://github.com/computational-cell-analytics/micro-sam)
- **Discussion:** [1](https://github.com/computational-cell-analytics/micro-sam/issues/1112) · [2](https://github.com/computational-cell-analytics/micro-sam/issues/701)
- **Popularity:** 788 GitHub stars · licence on record: MIT

### scikit-image thresholding and watershed (classical baseline)

**classical-method** · by scikit-image community · needs about 0.5 GB of memory (estimate) · runs on cpu, browser · licence: BSD-3-Clause · released 2009 · active

- **What it does:** Otsu or adaptive thresholding followed by distance-transform watershed, the classic non-neural way to segment well-separated nuclei.
- **Good at:** No training, tiny footprint, easy to explain.
- **Weak at:** Breaks down on dense, touching or low-contrast cells.
- **Research note (no link, unverified):** Often used as the baseline to check a deep model is actually needed.
- **Links:** [Home](https://scikit-image.org/)

### StarDist

**neural-model** · by Schmidt, Weigert and community (CSBDeep, MPI-CBG) · small U-Net, a few million params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-3-Clause · released 2018-06 · maintained

- **What it does:** Detects round or star-convex objects such as nuclei by predicting radial distances, in 2D and 3D, with pre-trained fluorescence and H&E models.
- **Good at:** Fast and light; works on CPU; clean separation of touching nuclei; napari, Fiji and QuPath plugins.
- **Weak at:** Poor on non-star-convex shapes (long, branched cells); TensorFlow stack with installation friction.
- **What people say:** Frequent issues are install and kernel crashes (a Jupyter kernel dying, missing attribute errors across versions) rather than model quality.
- **Links:** [Repo](https://github.com/stardist/stardist)
- **Discussion:** [1](https://github.com/stardist/stardist/issues/121)
- **Popularity:** 1,298 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49651280)

### Cellpose 3 (cyto3 and restoration models)

**neural-model** · by MouseLand (Pachitariu and Stringer labs, HHMI Janelia) · small U-Net (tens of millions) params · needs about 4 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: BSD-3-Clause code; trained on CC BY-NC data per project · released 2024 · superseded

- **What it does:** Classic Cellpose U-Net models (cyto, cyto2, cyto3, nuclei) plus one-click denoise, deblur and upsample restoration models that improve segmentation on poor images.
- **Good at:** Lighter than Cellpose-SAM; restoration models are unique in a segmentation package; the old GUI and models are still widely used.
- **Weak at:** Need model choice per image type; being replaced by the SAM-based model.
- **What people say:** The Cellpose issue tracker's top threads are GPU-detection problems and differences between command-line and GUI predictions, so setup is the usual pain.
- **Links:** [Repo](https://github.com/MouseLand/cellpose) · [Paper](https://www.nature.com/articles/s41592-025-02595-5)
- **Discussion:** [1](https://github.com/MouseLand/cellpose/issues/972)
- **Popularity:** 2,466 GitHub stars · licence on record: BSD-3-Clause

### Noise2Void (N2V)

**neural-model** · by Jug lab (MPI-CBG / Fondazione Human Technopole) · small U-Net params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: see repo (no SPDX licence shown) · released 2019-01 · stale

- **What it does:** Self-supervised denoising from a single noisy image: it learns to predict a pixel from its neighbours, so no clean targets are needed.
- **Good at:** Denoises fluorescence images with no paired data; very few training images.
- **Weak at:** Cannot remove structured noise; original repo not updated since late 2024; superseded by CAREamics.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/juglab/n2v)
- **Popularity:** 498 GitHub stars

## Where to watch

- github.com/MouseLand/cellpose
- forum.image.sc (cellpose, stardist, micro-sam tags)
- github.com/CAREamics
- biapy.eu and BioImage.IO model zoo
