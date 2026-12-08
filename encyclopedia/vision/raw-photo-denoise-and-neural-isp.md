# Raw photo denoise and neural ISP

*Family: [Vision](README.md) · 11 entries · maturity: moving-fast · researched 2026-12-02*

Removes sensor noise from camera raw files, and in some cases replaces the camera's image-processing pipeline with a neural network.

**Uses:** High-ISO and low-light raw denoising before editing; Joint denoise and demosaic; Training sensor-specific denoisers; Phone camera pipelines; Raw compression with denoising

## State of play

The most important change is that darktable 5.6.0 (June 2026) added an optional AI subsystem with a neural restore module doing raw denoise, image denoise and upscale locally via ONNX Runtime, using open models such as NIND UNet, RawNIND UtNet2 and RealPLKSR. RawNIND (UCLouvain) supplies the first broad open paired raw dataset and models that generalise across sensors, and standalone apps like RawRefinery are appearing. Commercial tools (DxO PureRAW, Topaz Photo) are what most photographers still use and are paid local apps. Academic neural ISPs (PyNET, CycleISP, Learning to See in the Dark) are research code tied to specific sensors or non-commercial licences. Open problems are sensor generalisation, odd CFA layouts (X-Trans, Super CCD, quad Bayer), and colour or brightness drift after denoising.

## What's still missing

No open, sensor-agnostic raw denoiser with a polished standalone app; raw-domain models for X-Trans and quad-Bayer layouts are still weak, and open models for joint raw denoise plus super-resolution are rare.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [darktable neural restore](#darktable-neural-restore) | tool-app | 4 GB | ≤16 GB | nvidia, amd, apple, cpu | GPL-3.0 (app and model selection policy: GPL-compatible weights only) | active |
| [DxO PureRAW (DeepPRIME)](#dxo-pureraw-deepprime) | tool-app | 4 GB | ≤16 GB | nvidia, amd, apple, cpu | commercial, perpetual paid licence (closed weights; local app) | active |
| [openISP](#openisp) | classical-method | 0.5 GB | ≤16 GB | cpu | MIT | maintained |
| [RawNIND denoisers (Bayer and linear RGB)](#rawnind-denoisers-bayer-and-linear-rgb) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | paper CC BY 4.0; code and weights licence not confirmed in sources I read | active |
| [RawRefinery](#rawrefinery) | tool-app | 4 GB | ≤16 GB | nvidia, apple, cpu | MIT | active |
| [Topaz Photo](#topaz-photo) | tool-app | 4 GB | ≤16 GB | nvidia, amd, apple | commercial subscription (closed weights; local rendering on the desktop app) | active |
| [CycleISP](#cycleisp) | neural-model | 4 GB | ≤16 GB | nvidia | see LICENSE.md in repo (type not shown on the page I read) | stale |
| [Learning to See in the Dark](#learning-to-see-in-the-dark) | neural-model | 8 GB | ≤16 GB | nvidia | MIT | superseded |
| [nind-denoise](#nind-denoise) | neural-model | 3 GB | ≤16 GB | nvidia, cpu | GPL-3.0 | stale |
| [PMRID](#pmrid) | neural-model | 1 GB | ≤16 GB | nvidia, cpu, phone | Apache-2.0 | stale |
| [PyNET](#pynet) | neural-model | 12 GB | ≤16 GB | nvidia | CC BY-NC-SA 4.0 (academic research only) | stale |

## Entries

### darktable neural restore

**tool-app** · by darktable project · n/a (several small ONNX models) params · needs about 4 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: GPL-3.0 (app and model selection policy: GPL-compatible weights only) · released 2026-06 · active

- **What it does:** Optional AI module in the darktable raw editor, introduced in 5.6.0, that does raw denoise, image denoise and 2x/4x upscaling on the user's machine with GPU use optional and CPU fallback.
- **Good at:** Denoising at the raw stage inside a normal open-source raw workflow, with no cloud or telemetry.
- **Weak at:** AI is off unless built and enabled; refuses legacy Fuji Super CCD files; crashes and brightness drift were reported on some sensors and GPUs.
- **What people say:** Issue threads cover crashes on AMD GPUs and on large 44MP files, raw-denoise exports looking brighter than the source, ONNX Runtime library name problems on Ubuntu 26.04, and requests to control output naming. Fixes landed in 5.6.1 and 5.6.2.
- **Links:** [Repo](https://github.com/darktable-org/darktable-ai) · [Home](https://github.com/darktable-org/darktable/releases)
- **Discussion:** [1](https://github.com/darktable-org/darktable/issues?q=neural+restore)
- **Popularity:** 52 GitHub stars · licence on record: GPL-3.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “We do not include models designed for generating, manipulating, or synthesizing human likenesses.” [source](https://github.com/darktable-org/darktable-ai)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47762121)

### DxO PureRAW (DeepPRIME)

**tool-app** · by DxO · n/a (closed) params · needs about 4 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: commercial, perpetual paid licence (closed weights; local app) · released 2021 · active

- **What it does:** Paid desktop app that denoises and demosaics raw files with its DeepPRIME engine before editing in other software.
- **Good at:** Natural-looking high-ISO raw cleanup with camera and lens corrections.
- **Weak at:** Closed and paid; hardware requirements were not stated on the page I read.
- **Research note (no link, unverified):** Not checked. It is the usual paid comparison point for darktable's open neural restore.
- **Links:** [Home](https://www.dxo.com/dxo-pureraw/)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48571662) · [2](https://news.ycombinator.com/item?id=45900887) · [3](https://news.ycombinator.com/item?id=43577972)

### openISP

**classical-method** · by Crux (community) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released 2020 · maintained

- **What it does:** Classical raw-to-RGB image signal processor in Python (and SystemVerilog) with demosaic, bilateral and non-local-means denoise, lens shading, white balance and tone steps.
- **Good at:** A transparent reference pipeline for experiments and for comparing neural denoisers.
- **Weak at:** Hand-tuned parameters; not state-of-the-art noise removal.
- **Research note (no link, unverified):** Not checked; about 1.6k stars.
- **Links:** [Repo](https://github.com/cruxopen/openISP)
- **Popularity:** 1,559 GitHub stars · licence on record: MIT

### RawNIND denoisers (Bayer and linear RGB)

**neural-model** · by Benoit Brummer and Christophe De Vleeschouwer (UCLouvain) · UtNet2 class (counts not stated in sources I read) params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: paper CC BY 4.0; code and weights licence not confirmed in sources I read · released 2025-01 · active

- **What it does:** Two denoisers trained on a large paired raw dataset: one works on raw Bayer data, the other on linear RGB for better sensor generalisation. Also studies joint denoise and compression.
- **Good at:** Generalising across camera sensors and development workflows better than denoisers that work on developed images.
- **Weak at:** Standalone code location was not confirmed from the paper page; most people reach it through darktable.
- **Research note (no link, unverified):** The Hugging Face paper page has no discussion. The main practical uptake is darktable shipping rawdenoise-nind built on it.
- **Links:** [Paper](https://arxiv.org/abs/2501.08924) · [Home](https://dataverse.uclouvain.be/dataset.xhtml?persistentId=doi:10.14428/DVN/DEQCIM)

### RawRefinery

**tool-app** · by community (rymuelle) · NAFNet-based (about 500 MB download) params · needs about 4 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT · released 2026 · active

- **What it does:** Alpha open-source app for raw denoising and refinement that downloads a NAFNet-derived model on first run and runs on CUDA, MPS or CPU.
- **Good at:** A standalone raw denoise tool outside any raw editor.
- **Weak at:** Alpha software; Windows support listed as future work.
- **Research note (no link, unverified):** Not checked: small project (about 109 stars).
- **Links:** [Repo](https://github.com/rymuelle/RawRefinery)
- **Popularity:** 109 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “RawRefinery is an open-source application for raw image quality refinement and denoising.” “RawRefinery lets you visually explore and refine your raw files through a simple, intuitive interface.” “It uses a deep learning–based denoising model designed to preserve fine image detail while removing noise, even at very high ISO values.” [source](https://github.com/rymuelle/RawRefinery)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Currently in alpha release, RawRefinery provides a high-quality raw image denoising tool that works directly on most Bayer image formats, including those from Canon, Nikon, and Sony cameras.” [source](https://github.com/rymuelle/RawRefinery)

### Topaz Photo

**tool-app** · by Topaz Labs · n/a (closed) params · needs about 4 GB of memory (estimate) · runs on nvidia, amd, apple · licence: commercial subscription (closed weights; local rendering on the desktop app) · released 2021 · active

- **What it does:** Paid desktop app and plugin for AI raw denoise, sharpening, upscaling, face recovery and dust and scratch removal; renders locally or in the cloud.
- **Good at:** One tool covering denoise, sharpen and upscale for many photographers.
- **Weak at:** Subscription pricing; closed models; commercial use limited on the personal plan.
- **Research note (no link, unverified):** Not checked.
- **Links:** [Home](https://www.topazlabs.com/topaz-photo)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45400480) · [2](https://news.ycombinator.com/item?id=42021317)

### CycleISP

**neural-model** · by Syed Waqas Zamir et al. · unknown params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: see LICENSE.md in repo (type not shown on the page I read) · released 2020 · stale

- **What it does:** Models the camera pipeline in both directions (sRGB to raw and back) to synthesise realistic noisy pairs for training raw and sRGB denoisers.
- **Good at:** Generating training data and denoising on the DND and SIDD style benchmarks.
- **Weak at:** Old PyTorch 1.1 and CUDA 9 environment.
- **Research note (no link, unverified):** Not checked.
- **Links:** [Repo](https://github.com/swz30/CycleISP)
- **Popularity:** 574 GitHub stars

### Learning to See in the Dark

**neural-model** · by Chen Chen et al. · unknown params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2018 · superseded

- **What it does:** Turns very dark short-exposure Sony or Fuji raw frames into bright images with an end-to-end network.
- **Good at:** Showed that raw-domain networks can beat brightening a JPEG.
- **Weak at:** Python 2.7 and TensorFlow 1 code; pretrained models do not transfer to other sensors; training needs 64 GB RAM by default.
- **Research note (no link, unverified):** The author states it probably will not work on other camera sensors and does not support other cameras.
- **Links:** [Repo](https://github.com/cchen156/Learning-to-See-in-the-Dark)
- **Popularity:** 5,568 GitHub stars · licence on record: MIT

### nind-denoise

**neural-model** · by Benoit Brummer · UNet and UtNet params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: GPL-3.0 · released 2019 · stale

- **What it does:** Thesis code for denoising photos with a CNN trained on the Natural Image Noise Dataset; UtNet is recommended over the plain U-Net.
- **Good at:** Real-photo denoising trained on genuine multi-ISO shots instead of synthetic noise.
- **Weak at:** Training needs a large GPU and about 30 GB of data; CPU is slow; no GIMP or darktable plugin in this repo.
- **Research note (no link, unverified):** Not checked: repo notes it should be run on unsharpened images and sharpened afterwards.
- **Links:** [Repo](https://github.com/trougnouf/nind-denoise)
- **Popularity:** 60 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Works with the Natural Image Noise Dataset to apply to real photographs, using a UNet network architecture by default.” [source](https://github.com/trougnouf/nind-denoise)

### PMRID

**neural-model** · by Megvii Research · small mobile-scale network (count not stated) params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu, phone · licence: Apache-2.0 · released 2020 · stale

- **What it does:** ECCV 2020 practical raw denoiser designed for mobile devices, with a raw dataset from an OPPO Reno 10x and PyTorch and MegEngine weights.
- **Good at:** Cheap raw denoising aimed at phone ISPs.
- **Weak at:** Benchmark script targets MegEngine; repo has only 3 commits.
- **Research note (no link, unverified):** Not checked.
- **Links:** [Repo](https://github.com/megvii-research/PMRID)
- **Popularity:** 276 GitHub stars · licence on record: Apache-2.0

### PyNET

**neural-model** · by Andrey Ignatov et al. (ETH) · unknown params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: CC BY-NC-SA 4.0 (academic research only) · released 2020 · stale

- **What it does:** Pyramid CNN that converts phone raw Bayer data to DSLR-style RGB, replacing the hand-built ISP.
- **Good at:** A reference neural ISP for the Zurich RAW-to-RGB task.
- **Weak at:** Non-commercial; TensorFlow 1.x; tied to one sensor and a Canon 5D look.
- **Research note (no link, unverified):** Not checked.
- **Links:** [Repo](https://github.com/aiff22/PyNET)
- **Popularity:** 359 GitHub stars
- **When to use it, from the project's page** (picked by a model, not rewritten): “The model is trained to convert RAW Bayer data obtained directly from mobile camera sensor into photos captured with a professional Canon 5D DSLR camera, thus replacing the entire hand-crafted ISP camera pipeline.” “The provided pre-trained PyNET model can be used to generate full-resolution 12MP photos from RAW (DNG) image files captured using the Sony Exmor IMX380 camera sensor.” [source](https://github.com/aiff22/PyNET)

## Where to watch

- github.com/darktable-org/darktable-ai
- pixls.us forum (darktable community)
- UCLouvain RawNIND dataverse
- r/photography and r/darktable
