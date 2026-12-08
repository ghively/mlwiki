# Event-camera (neuromorphic) vision

*Family: [Vision](README.md) · 10 entries · maturity: research-only · researched 2026-12-02*

Processes the sparse, microsecond-timed brightness-change streams from event cameras for tasks like video reconstruction, optical flow, object detection and spiking-network research.

**Uses:** High-speed and high-dynamic-range reconstruction; Optical flow for drones and robots; Object detection in driving scenes; Training spiking neural networks on DVS data; Simulating events from ordinary video

## State of play

The field is dominated by research code from the UZH Robotics and Perception Group (E2VID, E-RAFT, RVT, vid2e) and by SDKs and dataset libraries (OpenEB from Prophesee, Tonic, v2e). Hardware is niche and costly, so most people use public datasets or simulate events from video. Spiking-network frameworks (snnTorch, SpikingJelly) are the active, well-maintained end. Most model repos are tied to old PyTorch and CUDA, and few have packaged apps. Open problems are cheap sensors, shared model formats, and robust detection beyond the Gen1 and 1 Mpx benchmarks.

## What's still missing

No consumer-friendly event-camera app or compact general-purpose pretrained event model; open weights beyond Gen1 and DSEC are scarce.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [EVREAL](#evreal) | library | 4 GB | ≤16 GB | nvidia | MIT | maintained |
| [OpenEB (Prophesee Metavision open modules)](#openeb-prophesee-metavision-open-modules) | library | 1 GB | ≤16 GB | cpu, nvidia | see licensing folder in repo (not stated on the page I read) | active |
| [snnTorch](#snntorch) | library | 2 GB | ≤16 GB | nvidia, cpu | MIT (docs CC BY-SA 3.0) | active |
| [SpikingJelly](#spikingjelly) | library | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [Tonic](#tonic) | library | 0.5 GB | ≤16 GB | cpu, nvidia | GPL-3.0 | maintained |
| [v2e](#v2e) | library | 4 GB | ≤16 GB | nvidia, cpu | MIT | active |
| [E-RAFT](#e-raft) | neural-model | 4 GB | ≤16 GB | nvidia | MIT | stale |
| [E2VID](#e2vid) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | GPL-3.0 | stale |
| [RVT (Recurrent Vision Transformers)](#rvt-recurrent-vision-transformers) | neural-model | 6 GB | ≤16 GB | nvidia | MIT | stale |
| [Video to Events (vid2e / ESIM)](#video-to-events-vid2e--esim) | library | 4 GB | ≤16 GB | nvidia, cpu | GPL-3.0 | stale |

## Entries

### EVREAL

**library** · by Burak Ercan et al. · n/a (benchmarks E2VID, FireNet, E2VID+, SPADE-E2VID, ET-Net, HyperE2VID and others) params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2023 · maintained

- **What it does:** Open framework to evaluate and compare event-to-video reconstruction networks on many datasets with full-reference and no-reference metrics.
- **Good at:** Side-by-side comparison of pretrained reconstruction methods.
- **Weak at:** Datasets must be converted to a custom memmap format; involved setup.
- **Research note (no link, unverified):** Not checked.
- **Links:** [Repo](https://github.com/ercanburak/EVREAL)
- **Popularity:** 60 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “In this work, we present EVREAL, an open-source framework that offers a unified evaluation pipeline to comprehensively benchmark PyTorch based pre-trained neural networks for event-based video reconstruction, and a result analysis tool to visualize and compare reconstructions and their scores.” “EVREAL processes event datasets in a numpy memmap format similar to the format of event_utils library.” [source](https://github.com/ercanburak/EVREAL)

### OpenEB (Prophesee Metavision open modules)

**library** · by Prophesee · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: see licensing folder in repo (not stated on the page I read) · released 2021 · active

- **What it does:** Open-source SDK (HAL, Stream, Core, Core ML, UI) for talking to event cameras and processing events in C++ and Python.
- **Good at:** Working with Prophesee EVK3 and EVK4 cameras and recordings.
- **Weak at:** Ubuntu 22.04 or 24.04 and Windows 11 only; no pretrained models listed on the page I read.
- **Research note (no link, unverified):** Not checked; about 317 stars.
- **Links:** [Repo](https://github.com/prophesee-ai/openeb)
- **Popularity:** 317 GitHub stars

### snnTorch

**library** · by UCSC Neuromorphic Computing Group · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT (docs CC BY-SA 3.0) · released 2021 · active

- **What it does:** PyTorch extension for training spiking neural networks, with spike encoding, Tonic dataset tutorials and NIR export for neuromorphic hardware.
- **Good at:** Teaching and experiments with spiking networks on event data.
- **Weak at:** Maturity of specific features is not documented on the page I read.
- **Research note (no link, unverified):** Not checked; about 2.1k stars.
- **Links:** [Repo](https://github.com/jeshraghian/snntorch)
- **Popularity:** 2,114 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Pre-designed spiking neuron models are seamlessly integrated within the PyTorch framework and can be treated as recurrent activation units.” [source](https://github.com/jeshraghian/snntorch)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42518168) · [2](https://news.ycombinator.com/item?id=41780631)

### SpikingJelly

**library** · by Peking University and Peng Cheng Laboratory · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2019 · active

- **What it does:** PyTorch framework for spiking networks with 13 built-in neuromorphic datasets (CIFAR10-DVS, DVS128 Gesture, N-Caltech101 and more) and ANN-to-SNN conversion.
- **Good at:** Wide dataset coverage and fast spiking kernels; NIR and Lava exchange.
- **Weak at:** V2 needs Python 3.11 and Torch 2.6; minor versions may break APIs.
- **Research note (no link, unverified):** Not checked; 125 open issues.
- **Links:** [Repo](https://github.com/fangwei123456/spikingjelly)
- **Popularity:** 2,190 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “SpikingJelly is a PyTorch-native framework for spiking neural networks (SNNs), with support for large-scale SNN training and inference.” [source](https://github.com/fangwei123456/spikingjelly)

### Tonic

**library** · by neuromorphs community · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: GPL-3.0 · released 2020 · maintained

- **What it does:** Python library to download, transform and load event and spike datasets such as N-MNIST into PyTorch-style pipelines.
- **Good at:** Ready-made event datasets and transforms like denoise and frame conversion.
- **Weak at:** The project says it is looking for a new maintainer.
- **Research note (no link, unverified):** The maintainer-wanted notice is the main signal.
- **Links:** [Repo](https://github.com/neuromorphs/tonic)
- **Popularity:** 302 GitHub stars · licence on record: GPL-3.0

### v2e

**library** · by Institute of Neuroinformatics (SensorsINI) · SuperSloMo checkpoint about 151 MB params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2020 · active

- **What it does:** Converts ordinary video into realistic simulated event-camera streams with photoreceptor bandwidth, threshold variation and noise models.
- **Good at:** Making event training data from existing video.
- **Weak at:** Slow, 50 to 200 times slower than real time on a low-end GPU; intended for grayscale input.
- **Research note (no link, unverified):** Not checked beyond the README's own speed warning.
- **Links:** [Repo](https://github.com/SensorsINI/v2e)
- **Popularity:** 505 GitHub stars · licence on record: MIT

### E-RAFT

**neural-model** · by UZH Robotics and Perception Group · unknown params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2021 · stale

- **What it does:** Dense optical flow from event cameras (RAFT adapted to events) with the DSEC-Flow dataset and checkpoints.
- **Good at:** The standard open event-flow baseline.
- **Weak at:** Python 3.7 environment; limited to the provided dataset configurations.
- **Research note (no link, unverified):** Not checked.
- **Links:** [Repo](https://github.com/uzh-rpg/E-RAFT)
- **Popularity:** 156 GitHub stars · licence on record: MIT

### E2VID

**neural-model** · by UZH Robotics and Perception Group · lightweight recurrent model (count not stated) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: GPL-3.0 · released 2019 · stale

- **What it does:** Recurrent network that turns an event stream into high-frame-rate, high-dynamic-range video, with optional colour for colour event cameras.
- **Good at:** The reference method for video from events.
- **Weak at:** Output depends on window size; no-recurrence mode flickers; PyTorch 1.x and CUDA 10 era setup.
- **Research note (no link, unverified):** Not checked; 21 open issues on the repo.
- **Links:** [Repo](https://github.com/uzh-rpg/rpg_e2vid)
- **Popularity:** 435 GitHub stars · licence on record: GPL-3.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “It can be convenient to convert an image folder to a video with a fixed framerate (for example for use in a video editing tool).” [source](https://github.com/uzh-rpg/rpg_e2vid)

### RVT (Recurrent Vision Transformers)

**neural-model** · by UZH Robotics and Perception Group · Base, Small and Tiny configs (counts not stated) params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2023 · stale

- **What it does:** Object detector for event streams with pretrained checkpoints for the Gen1 and 1 Mpx datasets.
- **Good at:** Fast event-based detection with small variants.
- **Weak at:** Python 3.9, PyTorch 2.0 pinned; single-GPU evaluation only; logging assumes Weights and Biases.
- **Research note (no link, unverified):** Not checked.
- **Links:** [Repo](https://github.com/uzh-rpg/RVT)
- **Popularity:** 404 GitHub stars · licence on record: MIT

### Video to Events (vid2e / ESIM)

**library** · by UZH Robotics and Perception Group · n/a (uses Super-SloMo and FILM interpolation) params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: GPL-3.0 · released 2020 · stale

- **What it does:** Recycles video datasets for event cameras by adaptive frame upsampling and the ESIM simulator, with Python bindings and a webcam demo.
- **Good at:** Generating synthetic event datasets such as N-Caltech101.
- **Weak at:** Setup depends on older CUDA 11.2 and Python 3.9 and a manual model download.
- **Research note (no link, unverified):** Not checked.
- **Links:** [Repo](https://github.com/uzh-rpg/rpg_vid2e)
- **Popularity:** 426 GitHub stars · licence on record: GPL-3.0

## Where to watch

- github.com/uzh-rpg/event-based_vision_resources (community list)
- github.com/prophesee-ai
- neuromorphs.net community
- CVPR Event-based Vision workshop
