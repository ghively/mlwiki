# Camera-trap wildlife detection

*Family: [Science, bio & medical](README.md) · 9 entries · maturity: mature · researched 2026-12-02*

Finds animals, people and vehicles in motion-triggered camera-trap photos and can then name the species, so researchers skip the blank images.

**Uses:** Filtering empty images from huge trail-camera archives; Species tallies for ecology surveys; Counting and flagging humans for privacy; Local pipelines on a laptop with no cloud

## State of play

MegaDetector is the long-established detector and Google's open SpeciesNet adds species classification with geofencing on top of it. AddaxAI (formerly EcoAssist) puts these models behind a desktop app for Windows, macOS and Linux, and the megadetector PyPI package serves scripting. Microsoft's PyTorch-Wildlife has been discontinued in favour of SPARROW, so older tutorials point at a dead project. Community fine-tunes and ONNX conversions of SpeciesNet are appearing. Open problems are small or surface-water animals, reptiles, downward-facing cameras and regional species the global model has never seen.

## What's still missing

No open model handles regional species well out of the box without fine-tuning; downward-facing and underwater cameras remain weak; video-first models are thinner than image ones.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AddaxAI (formerly EcoAssist)](#addaxai-formerly-ecoassist) | tool-app | 4 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [DeepFaune](#deepfaune) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | not verified; check project site | active |
| [MegaDetector (MDv5 and the MDv1000 family)](#megadetector-mdv5-and-the-mdv1000-family) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple, amd | Repo MIT; check each model release page for weight terms | active |
| [megadetector (PyPI package)](#megadetector-pypi-package) | library | 2 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [Motion and background-subtraction triggers](#motion-and-background-subtraction-triggers) | classical-method | 0.2 GB | ≤16 GB | cpu, mcu, phone | Apache-2.0 (OpenCV) | maintained |
| [SpeciesNet](#speciesnet) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [SpeciesNet community builds (ONNX and fine-tunes)](#speciesnet-community-builds-onnx-and-fine-tunes) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple | inherits Apache-2.0; check each repo | active |
| [Zamba](#zamba) | library | 3 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [PyTorch-Wildlife (discontinued, now SPARROW)](#pytorch-wildlife-discontinued-now-sparrow) | library | 2 GB | ≤16 GB | cpu, nvidia | not stated on the page read | superseded |

## Entries

### AddaxAI (formerly EcoAssist)

**tool-app** · by Peter van Lunteren · n/a (wraps MegaDetector and classifier models) params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2022 · active

- **What it does:** Free desktop app for AI-assisted camera trap analysis: detection, species recognition, verification, dashboards and exports.
- **Good at:** No coding needed; Windows, macOS and Linux; exports for downstream tools.
- **Weak at:** README does not list models or say whether it works fully offline.
- **Research note (no link, unverified):** The MegaDetector README lists it as the recommended GUI.
- **Links:** [Repo](https://github.com/PetervanLunteren/AddaxAI)
- **Popularity:** 211 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “AddaxAI is an application designed to streamline the work of ecologists dealing with camera trap images.” “It’s an AI platform that allows you to analyse images with machine learning models for automatic detection, offering ecologists a way to save time and focus on conservation efforts.” [source](https://github.com/PetervanLunteren/AddaxAI)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It’s an AI platform that allows you to analyse images with machine learning models for automatic detection, offering ecologists a way to save time and focus on conservation efforts.” [source](https://github.com/PetervanLunteren/AddaxAI)
- **Discussions that name it:** [1](https://github.com/PetervanLunteren/AddaxAI/issues/86) · [2](https://github.com/PetervanLunteren/AddaxAI/issues/6) · [3](https://github.com/PetervanLunteren/AddaxAI/issues/74) · [4](https://github.com/PetervanLunteren/AddaxAI/issues/97) · [5](https://github.com/PetervanLunteren/AddaxAI/pull/2)

### DeepFaune

**neural-model** · by CNRS and French wildlife partners · ViT-based classifier (details not verified here) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: not verified; check project site · released 2022 · active

- **What it does:** Free software and models that classify European mammals and birds in camera-trap photos and videos.
- **Good at:** Regional specialisation for European fauna.
- **Weak at:** Facts here come from general knowledge: the research could not read the project page, so size, licence and species list are unverified.
- **What people say:** One commenter is adding it to their home security software, and suggests that Jetson-class GPU hardware would let users run larger models.
- **Links:** [Hugging Face](https://huggingface.co/Addax-Data-Science/Deepfaune_v1.3) · [Home](https://www.deepfaune.cnrs.fr/en)
- **Discussion:** [1](https://news.ycombinator.com/item?id=37841232)

### MegaDetector (MDv5 and the MDv1000 family)

**neural-model** · by Dan Morris and community (originally Microsoft AI for Earth) · YOLO-family detectors; MDv1000 includes redwood, cedar, larch, sorrel and spruce sizes params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: Repo MIT; check each model release page for weight terms · released 2019 · active

- **What it does:** Detects animal, person and vehicle boxes in camera-trap images; does not identify species. MDv5a and MDv5b (2022) and the 2025 MDv1000 family are current.
- **Good at:** Removing blank images by the hundred thousand per day on one GPU; the author's page says a laptop CPU handles roughly tens of thousands of images per day; huge adoption by ecology groups.
- **Weak at:** Poor on downward-facing small-animal cameras, animals on water, tiny single-frame animals and reptiles (improved but hit-or-miss); author says test on your own data.
- **What people say:** The author's guide says to pick the largest model you can run and not trust reported accuracy without testing on your data. The tracker lists one open issue (a new issue-tracking mechanism).
- **Links:** [Repo](https://github.com/agentmorris/MegaDetector)
- **Discussion:** [1](https://github.com/agentmorris/MegaDetector/blob/main/megadetector.md) · [2](https://github.com/agentmorris/MegaDetector/issues/176)
- **Popularity:** 354 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=33258456) · [2](https://news.ycombinator.com/item?id=29759749) · [3](https://news.ycombinator.com/item?id=28718194) · [4](https://github.com/agentmorris/MegaDetector/issues/64)

### megadetector (PyPI package)

**library** · by Dan Morris · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2023 · active

- **What it does:** Python package with utilities to run MegaDetector, post-process results, find repeat detections and prepare data for review tools like Timelapse.
- **Good at:** Scriptable batch runs and repeat-false-positive elimination.
- **Weak at:** Requires comfort with the command line.
- **What people say:** One commenter says MegaDetector is widely used by conservationists but rather technical to set up, which led them to build a GUI. Another is building an AI-assisted tool to sort camera-trap images.
- **Links:** [Repo](https://github.com/agentmorris/MegaDetector)
- **Discussion:** [1](https://news.ycombinator.com/item?id=33258456) · [2](https://news.ycombinator.com/item?id=26223199)
- **Popularity:** 354 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “MegaDetector is an AI model that identifies animals, people, and vehicles in camera trap images (which also makes it useful for eliminating blank images).” [source](https://github.com/agentmorris/MegaDetector)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=29759749) · [2](https://news.ycombinator.com/item?id=28718194) · [3](https://github.com/agentmorris/MegaDetector/issues/64)

### Motion and background-subtraction triggers

**classical-method** · by community (OpenCV) · needs about 0.2 GB of memory (estimate) · runs on cpu, mcu, phone · licence: Apache-2.0 (OpenCV) · released 2000 · maintained

- **What it does:** Frame differencing and background subtraction that decide when something moved so a heavier detector only runs on those frames.
- **Good at:** Runs on an ESP32-class board or Raspberry Pi; free power saving before a neural step.
- **Weak at:** Wind, shadows and sun spots cause false triggers; cannot say what moved.
- **Research note (no link, unverified):** Mentioned here as the standard first stage in cheap trail-camera builds.

### SpeciesNet

**neural-model** · by Google (Wildlife Insights / camera trap AI) · EfficientNetV2-M classifier plus MegaDetector cascade params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025 · active

- **What it does:** Two-stage ensemble: MegaDetector then a classifier over more than 2,000 labels, with country and optional US-state geofencing, rollup to higher taxa and an unknown fallback. Version 4.0.3a crops detections; 4.0.3b classifies the whole image.
- **Good at:** Best open species classifier for trail-camera images; geofencing cuts impossible answers; runs on CPU.
- **Weak at:** A reported issue shows a species mixup in training data (Mountain Quail used for California Quail); regional rarities are weak.
- **What people say:** Only one open issue was visible, a data-quality report about Mountain Quail being used for California Quail training. A list of community fine-tunes as of October 2026 is on the README.
- **Links:** [Repo](https://github.com/google/cameratrapai)
- **Discussion:** [1](https://github.com/google/cameratrapai/issues/49)
- **Popularity:** 595 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “An ensemble of AI models for classifying wildlife in camera trap images.” “This repository hosts code for running a cascade of two AI models: (1) an object detector that finds objects of interest in wildlife camera images, and (2) an image classifier that classifies those objects to the species level.” [source](https://github.com/google/cameratrapai)
- **Discussions that name it:** [1](https://github.com/google/cameratrapai/issues/17) · [2](https://github.com/google/cameratrapai/issues/8) · [3](https://github.com/google/cameratrapai/issues/46)

### SpeciesNet community builds (ONNX and fine-tunes)

**neural-model** · by community (Addax Data Science, boquila, others) · same as SpeciesNet params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: inherits Apache-2.0; check each repo · released 2025 · active

- **What it does:** Hub repos holding ONNX conversions and regional fine-tunes of SpeciesNet.
- **Good at:** ONNX deployment outside PyTorch; local retraining for a region.
- **Weak at:** Unreviewed community uploads; the research only saw listings, not model cards.
- **Research note (no link, unverified):** Most listings have zero to a few hundred downloads.
- **Links:** [Hugging Face](https://hf.co/Addax-Data-Science/SPECIESNET-v4-0-2-A)

### Zamba

**library** · by DrivenData · n/a (several video models) params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2018-03 · maintained

- **What it does:** Python package for identifying hundreds of kinds of animals in camera-trap video, training custom models and estimating distance.
- **Good at:** Video clips of African and European wildlife.
- **Weak at:** Video-first; images need other tools.
- **Research note (no link, unverified):** Repo still gets pushes.
- **Links:** [Repo](https://github.com/drivendataorg/zamba)
- **Popularity:** 165 GitHub stars · licence on record: MIT

### PyTorch-Wildlife (discontinued, now SPARROW)

**library** · by Microsoft AI for Good Lab · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: not stated on the page read · released 2023 · superseded

- **What it does:** Framework hosting MegaDetector and classification models; now archived, with SPARROW Playground and Sparrow Engine as the successor.
- **Good at:** Historical: one place to load detection and classification models.
- **Weak at:** Discontinued: version 1.3.1 is the final release and needs extra packages the release does not declare.
- **Research note (no link, unverified):** The README itself announces the discontinuation and tells users to move to SPARROW.
- **Links:** [Repo](https://github.com/microsoft/CameraTraps)
- **Popularity:** 1,094 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/microsoft/Biodiversity/issues/490)

## Where to watch

- agentmorris/MegaDetector
- google/cameratrapai
- PetervanLunteren/AddaxAI
- WILDLABS forum and AI for Conservation Slack
- r/wildlifebiology and r/trailcams
- Sparrow Engine (successor to PyTorch-Wildlife)
- github.com/agentmorris/MegaDetector
- github.com/drivendataorg/zamba
