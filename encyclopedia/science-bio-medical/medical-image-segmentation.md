# Medical image segmentation

*Family: [Science, bio & medical](README.md) · 13 entries · maturity: mature · researched 2026-12-02*

Outline organs, tumours and other structures in CT, MRI, ultrasound and similar scans, either fully automatically or from a user prompt such as a click or box.

**Uses:** whole-body organ segmentation for surgery planning and body-composition; tumour and lesion outlining; brain MRI skull stripping and parcellation; interactive 3D annotation; training a task-specific segmenter on a lab's own labelled scans

## State of play

The workhorse is still nnU-Net, a self-configuring U-Net framework that most challenge winners and most downstream tools (including TotalSegmentator) are built on. TotalSegmentator turned it into a one-command, open tool for more than 100 CT structures and a smaller set on MRI, and runs on CPU with a fast mode. Promptable models (MedSAM, MedSAM2, SAM-Med3D, nnInteractive, BiomedParse) are the recent wave, aimed at interactive annotation rather than replacing task-specific nnU-Net models. MONAI supplies the PyTorch toolkit, model zoo and the MONAI Label annotation server. Licences are mostly permissive code (Apache-2.0), but some TotalSegmentator tasks need a licence, and CT/MR training data restrictions apply to some weights.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [BiomedParse](#biomedparse) | neural-model | 7.5 GB | ≤16 GB | nvidia | Apache-2.0 code; check weights terms on the model card | maintained |
| [Brain MRI tools: HD-BET, FastSurfer, SynthSeg](#brain-mri-tools-hd-bet-fastsurfer-synthseg) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | all Apache-2.0 code | maintained |
| [lungmask](#lungmask) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [MedSAM2](#medsam2) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 code; model card CC BY-SA 4.0 | maintained |
| [MONAI and the MONAI Model Zoo](#monai-and-the-monai-model-zoo) | library | 4 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 (individual zoo bundles carry their own licences) | active |
| [MONAI Label and 3D Slicer with SlicerTotalSegmentator](#monai-label-and-3d-slicer-with-slicertotalsegmentator) | tool-app | 4 GB | ≤16 GB | cpu, nvidia, apple | MONAI Label Apache-2.0; SlicerTotalSegmentator Apache-2.0; 3D Slicer is free open source under a BSD-style Slicer licence | active |
| [nnInteractive](#nninteractive) | neural-model | 0.5 GB | ≤16 GB | nvidia | Apache-2.0 code; check the model weights licence on the model card | active |
| [nnU-Net v2](#nnu-net-v2) | neural-model | 6 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 | active |
| [PyRadiomics](#pyradiomics) | library | 1 GB | ≤16 GB | cpu | BSD-3-Clause | maintained |
| [SAM-Med3D](#sam-med3d) | neural-model | 3 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [TotalSegmentator (CT and MR)](#totalsegmentator-ct-and-mr) | neural-model | 8 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 for code and the main tasks; some subtasks need a licence (free for non-commercial, paid for commercial); the brain aneurysm task is CC BY-NC 4.0 only | active |
| [MedNeXt](#mednext) | neural-model | 8 GB | ≤16 GB | nvidia | Apache-2.0 | stale |
| [MedSAM (v1)](#medsam-v1) | neural-model | 2 GB | ≤16 GB | nvidia, cpu, apple, browser | Apache-2.0 | superseded |

## Entries

### BiomedParse

**neural-model** · by Microsoft Research · unknown params · needs about 7.5 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 code; check weights terms on the model card · released 2024-05 · maintained

- **What it does:** Text-prompted segmentation, detection and recognition across nine imaging modalities: you name the object and it finds and outlines it.
- **Good at:** No click or box needed; one model for many modalities.
- **Weak at:** Weights licence should be checked; 2D focus; heavier than MedSAM variants.
- **Links:** [Repo](https://github.com/microsoft/BiomedParse)
- **Popularity:** 718 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “BiomedParse is designed for comprehensive biomedical image analysis.” “It offers a unified approach to perform segmentation, detection, and recognition across diverse biomedical imaging modalities.” [source](https://github.com/microsoft/BiomedParse)
- **Discussions that name it:** [1](https://github.com/microsoft/BiomedParse/issues/32) · [2](https://github.com/microsoft/BiomedParse/issues/72) · [3](https://github.com/microsoft/BiomedParse/issues/34) · [4](https://github.com/microsoft/BiomedParse/issues/93)

### Brain MRI tools: HD-BET, FastSurfer, SynthSeg

**neural-model** · by DKFZ (HD-BET); DZNE (FastSurfer); MGH (SynthSeg) · small U-Nets (millions of parameters) params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: all Apache-2.0 code · released 2019-01 · maintained

- **What it does:** Brain MRI skull stripping (HD-BET), fast FreeSurfer-style whole-brain segmentation and cortical surface work (FastSurfer), and contrast-agnostic segmentation that works on any MRI sequence (SynthSeg).
- **Good at:** Run in minutes instead of the hours FreeSurfer needs; SynthSeg handles unusual contrasts and low resolution.
- **Weak at:** Brain only; SynthSeg repo not updated since 2024; some outputs need FreeSurfer installed.
- **What people say:** Contributors have added an optional lesion-inpainting step for lesion-aware FastSurfer runs and a macOS packaging tool for release builds.
- **Links:** [Repo](https://github.com/Deep-MI/FastSurfer)
- **Discussion:** [1](https://github.com/Deep-MI/FastSurfer/pull/803) · [2](https://github.com/Deep-MI/FastSurfer/pull/734)
- **Popularity:** 649 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “FastSurfer is a fast and accurate deep-learning based neuroimaging pipeline.” [source](https://github.com/Deep-MI/FastSurfer)
- **Discussions that name it:** [1](https://github.com/Deep-MI/FastSurfer/pull/549)

### lungmask

**neural-model** · by Hofmanninger et al. · small U-Net params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2019-11 · maintained

- **What it does:** Automatic lung and lobe segmentation in CT with a few lines of Python.
- **Good at:** Fast and small; works on CPU; lobe models for disease-affected lungs.
- **Weak at:** Lungs only; TotalSegmentator covers the same ground for general use.
- **What people say:** One user hit an array-indexing error when running TIF files at 512x512 resolution, suspecting the code expects 256x256 inputs.
- **Links:** [Repo](https://github.com/JoHof/lungmask)
- **Discussion:** [1](https://github.com/JoHof/lungmask/issues/39)
- **Popularity:** 797 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/JoHof/lungmask/issues/7) · [2](https://github.com/JoHof/lungmask/issues/63)

### MedSAM2

**neural-model** · by Wang Lab (University of Toronto) · about 39M (Hiera-based SAM2; 156 MB checkpoint) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 code; model card CC BY-SA 4.0 · released 2025-04 · maintained

- **What it does:** SAM2 fine-tuned for 3D medical volumes and videos: you box or click a slice and it propagates the mask through the volume.
- **Good at:** Small checkpoint; promptable segmentation of lesions and organs across CT, MRI and ultrasound; task-specific checkpoints for liver lesion and heart ultrasound.
- **Weak at:** Needs a prompt per target; fine-tuning on very small sets can be unstable; last code update mid-2025.
- **What people say:** A GitHub user fine-tuning on 80 PET tumour cases saw loss that would not converge; the authors said 80 cases should be enough and asked them to sanity-check the pipeline with the demo data first.
- **Links:** [Hugging Face](https://huggingface.co/wanglab/MedSAM2) · [Repo](https://github.com/bowang-lab/MedSAM2)
- **Discussion:** [1](https://github.com/bowang-lab/MedSAM2/issues/31)
- **Popularity:** 747 GitHub stars · 52 Hugging Face likes · 130 recent downloads · licence on record: cc-by-sa-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “MedSAM2 is a promptable segmentation segmentation model tailored for medical imaging applications.” “Built upon the foundation of the Segment Anything Model (SAM) 2.1, MedSAM2 has been specifically adapted and fine-tuned for various 3D medical images and videos.” [source](https://huggingface.co/wanglab/MedSAM2)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Built upon the foundation of the Segment Anything Model (SAM) 2.1, MedSAM2 has been specifically adapted and fine-tuned for various 3D medical images and videos.” [source](https://huggingface.co/wanglab/MedSAM2)
- **Discussions that name it:** [1](https://github.com/bowang-lab/MedSAM2/issues/1) · [2](https://github.com/bowang-lab/MedSAM2/issues/4) · [3](https://github.com/bowang-lab/MedSAM2/issues/22) · [4](https://github.com/bowang-lab/MedSAM2/issues/18)

### MONAI and the MONAI Model Zoo

**library** · by Project MONAI (NVIDIA, King's College London and community) · needs about 4 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 (individual zoo bundles carry their own licences) · released 2019-10 · active

- **What it does:** PyTorch-based toolkit for medical imaging with transforms, networks (UNet, SegResNet, SwinUNETR), losses and a Model Zoo of ready-to-run bundles.
- **Good at:** Standard transforms and metrics; many tutorials; reproducible bundle format.
- **Weak at:** Some zoo bundles are tied to large GPUs or specific data licences; API changes across releases.
- **Research note (no link, unverified):** The tutorials repo is the usual entry point.
- **Links:** [Repo](https://github.com/Project-MONAI/MONAI) · [Home](https://github.com/Project-MONAI/model-zoo)
- **Popularity:** 8,890 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “MONAI is a PyTorch-based, open-source framework for deep learning in healthcare imaging, part of the PyTorch Ecosystem.” [source](https://github.com/Project-MONAI/MONAI)
- **Discussions that name it:** [1](https://github.com/Project-MONAI/MONAI/pull/4765) · [2](https://github.com/Project-MONAI/MONAI/pull/6257) · [3](https://github.com/Project-MONAI/MONAI/pull/6537) · [4](https://github.com/Project-MONAI/MONAI/pull/7990) · [5](https://github.com/Project-MONAI/MONAI/pull/3720)

### MONAI Label and 3D Slicer with SlicerTotalSegmentator

**tool-app** · by Project MONAI; Slicer community · needs about 4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MONAI Label Apache-2.0; SlicerTotalSegmentator Apache-2.0; 3D Slicer is free open source under a BSD-style Slicer licence · released 2021-03 · active

- **What it does:** Free desktop and server tools for clinicians: 3D Slicer is the viewer, the SlicerTotalSegmentator extension runs TotalSegmentator inside it, and MONAI Label serves models for human-in-the-loop annotation.
- **Good at:** Gets non-programmers to a segmentation in a few clicks; active-learning loop for building labelled sets.
- **Weak at:** Setup of server plus viewer can take effort; model quality depends on the bundle used.
- **What people say:** The TotalSegmentator usage thread shows surgical-planning teams building lung and rib segmentation platforms on top of Slicer.
- **Links:** [Repo](https://github.com/Project-MONAI/MONAILabel) · [Home](https://github.com/lassoan/SlicerTotalSegmentator)
- **Discussion:** [1](https://github.com/wasserth/TotalSegmentator/issues/1)
- **Popularity:** 921 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “MONAI Label is an intelligent open source image labeling and learning tool that enables users to create annotated datasets and build AI annotation models for clinical evaluation.” “MONAI Label is a server-client system that facilitates interactive medical image annotation by using AI.” “MONAI Label enables application developers to build labeling apps in a serverless way, where custom labeling apps are exposed as a service through the MONAI Label Server.” [source](https://github.com/Project-MONAI/MONAILabel)
- **Discussions that name it:** [1](https://github.com/Project-MONAI/MONAILabel/issues/1051) · [2](https://github.com/Project-MONAI/MONAILabel/pull/1907) · [3](https://github.com/Project-MONAI/MONAILabel/pull/1333)

### nnInteractive

**neural-model** · by DKFZ (MIC) · unknown params · needs about 0.5 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 code; check the model weights licence on the model card · released 2025-03 · active

- **What it does:** Framework for 3D interactive segmentation from points, scribbles, boxes and lasso prompts, built on the nnU-Net ecosystem.
- **Good at:** Fast iterative 3D annotation; integrates with viewers; maintained by the nnU-Net group.
- **Weak at:** Needs an NVIDIA GPU; not a fully automatic segmenter.
- **Links:** [Repo](https://github.com/MIC-DKFZ/nnInteractive)
- **Popularity:** 534 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/MIC-DKFZ/nnInteractive/issues/9) · [2](https://github.com/MIC-DKFZ/nnInteractive/issues/21) · [3](https://github.com/MIC-DKFZ/nnInteractive/issues/18)

### nnU-Net v2

**neural-model** · by DKFZ (MIC) · varies by dataset, typically tens of millions params · needs about 6 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 · released 2019-04 · active

- **What it does:** Self-configuring segmentation framework: it reads a dataset's properties and picks the U-Net variant, patch size and pre-processing automatically, then trains and ensembles 2D and 3D models.
- **Good at:** Strong default that needs little tuning; large community; base for TotalSegmentator and many published models; CLI covers training and inference.
- **Weak at:** Training a 3D model wants a decent GPU and hours to days; inference through Python needs careful handling of image properties; Python-API reuse is awkward.
- **What people say:** The most commented issues are about slow epochs and about how to run inference on the fly from Python instead of the command-line tool; people report spacing-metadata errors when they call the predictor directly.
- **Links:** [Repo](https://github.com/MIC-DKFZ/nnUNet)
- **Discussion:** [1](https://github.com/MIC-DKFZ/nnUNet/issues/2251) · [2](https://github.com/MIC-DKFZ/nnUNet/issues/239)
- **Popularity:** 9,095 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “It analyzes the training data, creates a dataset fingerprint, configures suitable U-Net variants, and provides an end-to-end workflow from preprocessing to training, model selection, and inference.” [source](https://github.com/MIC-DKFZ/nnUNet)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It is primarily designed for supervised biomedical image segmentation, but it also works well as a strong baseline and development framework for researchers working on new segmentation methods.” [source](https://github.com/MIC-DKFZ/nnUNet)
- **Discussions that name it:** [1](https://github.com/MIC-DKFZ/nnUNet/issues/16) · [2](https://github.com/MIC-DKFZ/nnUNet/issues/1384) · [3](https://github.com/MIC-DKFZ/nnUNet/pull/553)

### PyRadiomics

**library** · by Harvard AIM / community · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2015-09 · maintained

- **What it does:** Extracts hand-crafted shape, intensity and texture features from a scan and a mask; a classic non-neural route to tumour characterisation with a standard classifier on top.
- **Good at:** Reproducible, interpretable features; runs anywhere on CPU.
- **Weak at:** Features are sensitive to resolution and segmentation differences; development has slowed.
- **What people say:** Users ask why a package installed with pip cannot be imported under its package name, since the module is imported as radiomics. Other threads report Windows compile failures when building from source with MSVC, Slicer 3D extension errors on macOS, and how to use NIfTI (.nii.gz) masks when the examples expect NRRD files.
- **Links:** [Repo](https://github.com/AIM-Harvard/pyradiomics)
- **Discussion:** [1](https://stackoverflow.com/questions/51715784) · [2](https://stackoverflow.com/questions/46016385) · [3](https://stackoverflow.com/questions/48856874) · [4](https://stackoverflow.com/questions/50845524)
- **Popularity:** 1,471 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/AIM-Harvard/pyradiomics/pull/158) · [2](https://github.com/AIM-Harvard/pyradiomics/issues/360)

### SAM-Med3D

**neural-model** · by Shanghai AI Lab (OpenGVLab / uni-medical) · about 100M params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2023-10 · maintained

- **What it does:** Promptable 3D SAM-style segmenter trained from scratch on many 3D medical datasets with point prompts.
- **Good at:** True 3D prompting; small enough for a single consumer GPU.
- **Weak at:** Quality varies by target and modality; less actively updated than MedSAM2 or nnInteractive.
- **What people say:** Users report trouble getting the repo running, including loading the brain pretrained checkpoint, an error inside medim's create_model, and whether inference needs a ground-truth label. One reports very low Dice on MSD Liver even though that data was in training, and another reports poor validation results on their own data.
- **Links:** [Repo](https://github.com/uni-medical/SAM-Med3D)
- **Discussion:** [1](https://github.com/uni-medical/SAM-Med3D/issues/118) · [2](https://github.com/uni-medical/SAM-Med3D/issues/97) · [3](https://github.com/uni-medical/SAM-Med3D/issues/92) · [4](https://github.com/uni-medical/SAM-Med3D/issues/111) · [5](https://github.com/uni-medical/SAM-Med3D/issues/24) · [6](https://github.com/uni-medical/SAM-Med3D/issues/121)
- **Popularity:** 977 GitHub stars · licence on record: Apache-2.0

### TotalSegmentator (CT and MR)

**neural-model** · by University Hospital Basel (Wasserthal et al.) · nnU-Net ensembles (several models, tens of millions each) params · needs about 8 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 for code and the main tasks; some subtasks need a licence (free for non-commercial, paid for commercial); the brain aneurysm task is CC BY-NC 4.0 only · released 2022-01 · active

- **What it does:** One-command tool that segments more than 100 anatomical structures in CT and about 50 in MR, with extra subtasks for vertebrae, tissue types, lung vessels and more. A fast mode runs a coarser 3 mm model.
- **Good at:** Works on most scanners and protocols without training; CPU mode with --fast; easy 3D Slicer extension; large open training datasets on Zenodo.
- **Weak at:** Full-resolution mode is slow on CPU and heavy on RAM; some tasks need a licence key; Apple GPU (MPS) support was long limited by missing 3D ops in PyTorch.
- **What people say:** A user found a 54-slice CT took over ten minutes on an M3 Max against about a minute on a desktop RTX 3070 because PyTorch MPS lacked 3D ops; the maintainer later added an mps device option. The pinned usage thread shows surgeons, enthusiasts and researchers asking about formats and extra classes.
- **Links:** [Repo](https://github.com/wasserth/TotalSegmentator) · [Paper](https://arxiv.org/abs/2208.05868)
- **Discussion:** [1](https://github.com/wasserth/TotalSegmentator/issues/250) · [2](https://github.com/wasserth/TotalSegmentator/issues/1)
- **Popularity:** 3,210 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48583755) · [2](https://github.com/wasserth/TotalSegmentator/issues/106) · [3](https://github.com/wasserth/TotalSegmentator/issues/37) · [4](https://github.com/wasserth/TotalSegmentator/issues/44)

### MedNeXt

**neural-model** · by DKFZ (MIC) · about 2M to 60M depending on variant params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2023-06 · stale

- **What it does:** ConvNeXt-style 3D segmentation network that plugs into the nnU-Net framework as an alternative backbone.
- **Good at:** Drop-in nnU-Net backbone with upscaling-friendly design.
- **Weak at:** No code updates since late 2024; heavier training memory than a plain U-Net.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/MIC-DKFZ/MedNeXt)
- **Popularity:** 543 GitHub stars · licence on record: Apache-2.0

### MedSAM (v1)

**neural-model** · by Wang Lab (University of Toronto) · about 93M (SAM ViT-B) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu, apple, browser · licence: Apache-2.0 · released 2023-04 · superseded

- **What it does:** First widely used box-prompted SAM fine-tune for 2D medical images across modalities; Transformers.js and Transformers ports exist.
- **Good at:** Works in the browser and on CPU; simple box prompts; large user base for 2D annotation.
- **Weak at:** 2D only; superseded by MedSAM2 for 3D and video; weak on thin or low-contrast targets without tuning.
- **Research note (no link, unverified):** Hub ports (Xenova ONNX, flaviagiammarino) exist for browser and plain-transformers use.
- **Links:** [Hugging Face](https://huggingface.co/wanglab/medsam-vit-base) · [Repo](https://github.com/bowang-lab/MedSAM)
- **Popularity:** 4,463 GitHub stars · 24 Hugging Face likes · 12,709 recent downloads · licence on record: apache-2.0

## Where to watch

- github.com/MIC-DKFZ
- github.com/wasserth/TotalSegmentator
- github.com/Project-MONAI
- github.com/bowang-lab
- discourse.slicer.org
- r/radiology and r/MedicalPhysics
