# Shot boundary and scene detection (PySceneDetect, TransNet V2, AutoShot)

*Family: [Classic CV, audio signal & search engines (pre-deep-learning)](README.md) · 8 entries · maturity: mature · researched 2026-12-02*

Find the frames where one continuous camera shot ends and the next begins, so a video can be split into clips.

**Uses:** Splitting long videos into clips for editing or archives; Preparing video datasets for training (cutting into single-shot clips); Thumbnails and indexing for media libraries; Finding motion events in security footage

## State of play

Two worlds coexist. PySceneDetect (histogram and content-difference detectors, CPU-only, BSD licence, new release in November 2026) is what most people script against, while TransNet V2 (a small neural net from 2020) is the usual choice when accuracy on dissolves and other gradual transitions matters. Several recent papers that use shot splitting for video training data pick TransNet V2 over PySceneDetect, with authors noting it handles gradual transitions better. AutoShot (2023, found by architecture search, with a new short-video dataset) is newer but is distributed with weights on Baidu Cloud. PySceneDetect users keep asking for a deep-learning detector. The open problems are fades, flashes, fast camera moves and sports footage, where simple detectors need tuning.

## What's still missing

Thin category: only one maintained neural detector (TransNet V2) is easy to install; AutoShot weights are on Baidu Cloud, and PySceneDetect has no learned detector yet. No Reddit or Hacker News threads were read in this pass.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Colour-histogram difference cut detection](#colour-histogram-difference-cut-detection) | classical-method | 0.1 GB | ≤16 GB | cpu, phone, browser, mcu | n/a (published method) | maintained |
| [DVR-Scan](#dvr-scan) | tool-app | 0.3 GB | ≤16 GB | cpu | BSD-2-Clause | active |
| [FFmpeg scene detection filters (scdet and select scene score)](#ffmpeg-scene-detection-filters-scdet-and-select-scene-score) | tool-app | 0.1 GB | ≤16 GB | cpu, apple, phone | LGPL-2.1-or-later (GPL if built with GPL components) | active |
| [PySceneDetect](#pyscenedetect) | library | 0.2 GB | ≤16 GB | cpu, apple | BSD-3-Clause | active |
| [TransNet V2](#transnet-v2) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [transnetv2-pytorch](#transnetv2-pytorch) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [AutoShot](#autoshot) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [Shotdetect](#shotdetect) | tool-app | 0.2 GB | ≤16 GB | cpu | LGPL | stale |

## Entries

### Colour-histogram difference cut detection

**classical-method** · by community · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser, mcu · licence: n/a (published method) · released 1990s · maintained

- **What it does:** Compare colour histograms (often in HSV) of consecutive frames and mark a cut when the difference passes a threshold. PySceneDetect's detectors are tuned versions of this idea.
- **Good at:** Hard cuts in clean footage at very low cost.
- **Weak at:** Fades, flashes, fast motion and sports with similar-coloured fields.
- **What people say:** The old benchmark found every default-settings tool missed many cuts on sports footage, and tuning raised recall but lowered precision.
- **Discussion:** [1](https://github.com/albanie/shot-detection-benchmarks)

### DVR-Scan

**tool-app** · by community (Brandon Castellano) · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: BSD-2-Clause · released 2016 · active

- **What it does:** Command-line tool, from the same author as PySceneDetect, that finds motion events in security-camera style video and saves each event as its own clip. Windows installer and pip install are available.
- **Good at:** Skimming hours of fixed-camera footage for the parts where something moved.
- **Weak at:** It detects motion, not shot changes, so it is not a scene splitter.
- **What people say:** A command-line motion detector for security footage that wraps OpenCV. One user finds it slow and hard to tune, while another found YOLOv8 more effective but still keeps the motion-detected archives it produces for months. A GPU acceleration flag has been requested.
- **Links:** [Repo](https://github.com/Breakthrough/DVR-Scan)
- **Discussion:** [1](https://news.ycombinator.com/item?id=34237485) · [2](https://news.ycombinator.com/item?id=38206787) · [3](https://github.com/Breakthrough/DVR-Scan/issues/12)
- **Popularity:** 537 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “DVR-Scan is a command-line application that automatically detects motion events in video files (e.g. security camera footage).” “DVR-Scan looks for areas in footage containing motion, and saves each event to a separate video clip.” [source](https://github.com/Breakthrough/DVR-Scan)
- **Discussions that name it:** [1](https://github.com/Breakthrough/DVR-Scan/issues/68) · [2](https://github.com/Breakthrough/DVR-Scan/issues/90)

### FFmpeg scene detection filters (scdet and select scene score)

**tool-app** · by FFmpeg project · needs about 0.1 GB of memory (estimate) · runs on cpu, apple, phone · licence: LGPL-2.1-or-later (GPL if built with GPL components) · released unknown · active

- **What it does:** Built-in filters that score frame-to-frame change so cuts can be found in a single ffmpeg command line, without installing anything extra. Detailed options were not read; see the FFmpeg filter documentation.
- **Good at:** Very fast detection with no extra dependencies.
- **Weak at:** Crude score thresholds that need tuning; no handling of gradual transitions.
- **What people say:** In the old benchmark above, ffprobe was by far the fastest of the three tools tried.
- **Links:** [Home](https://ffmpeg.org/ffmpeg-filters.html#scdet)
- **Discussion:** [1](https://github.com/albanie/shot-detection-benchmarks)

### PySceneDetect

**library** · by community (Brandon Castellano) · needs about 0.2 GB of memory (estimate) · runs on cpu, apple · licence: BSD-3-Clause · released 2014 · active

- **What it does:** Command-line tool and Python library that detects scene cuts using content change in HSV colour space (ContentDetector), an adaptive two-pass variant for fast camera movement (AdaptiveDetector) and a fade in/out detector (ThresholdDetector). It can split videos with ffmpeg and export EDL or OTIO.
- **Good at:** Fast, dependency-light cut detection on a laptop; easy to tune; good integration with ffmpeg and editing formats.
- **Weak at:** Gradual transitions and flashes; needs threshold tuning per source; compared in papers as less accurate than TransNet V2.
- **What people say:** Open issues ask for a deep-learning detector, black-frame detection and a CUDA backend, and report timecode drift at NTSC frame rates and inaccurate frame numbers on variable-frame-rate video.
- **Links:** [Repo](https://github.com/Breakthrough/PySceneDetect)
- **Discussion:** [1](https://github.com/Breakthrough/PySceneDetect/issues)
- **Popularity:** 5,734 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46139755) · [2](https://news.ycombinator.com/item?id=46135557) · [3](https://github.com/Breakthrough/PySceneDetect/issues/93) · [4](https://github.com/Breakthrough/PySceneDetect/issues/159) · [5](https://github.com/Breakthrough/PySceneDetect/pull/592)

### TransNet V2

**neural-model** · by Tomas Soucek, Jakub Lokoc (Charles University) · ~10M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2020-08 · maintained

- **What it does:** A small 3D-convolutional network that labels which frames are shot transitions, including gradual ones. Weights are released and training code is included.
- **Good at:** Dissolves and other gradual transitions; the common choice in video-data curation pipelines.
- **Weak at:** Slower than histogram methods; original code uses TensorFlow with a PyTorch variant; repo has Git LFS and Docker problems.
- **What people say:** Issues are about Git LFS budget being exceeded, outdated NVIDIA keys in the Docker image, how to run on other image sizes and requests for a PyPI release and an OpenCV inference script. Papers using it report it handles gradual transitions better than PySceneDetect.
- **Links:** [Repo](https://github.com/soCzech/TransNetV2) · [Paper](https://arxiv.org/abs/2008.04838)
- **Discussion:** [1](https://github.com/soCzech/TransNetV2/issues)
- **Popularity:** 1,084 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “This repository contains code for TransNet V2: An effective deep network architecture for fast shot transition detection.” [source](https://github.com/soCzech/TransNetV2)
- **Discussions that name it:** [1](https://github.com/soCzech/TransNetV2/issues/1) · [2](https://github.com/soCzech/TransNetV2/issues/31) · [3](https://github.com/soCzech/TransNetV2/issues/36) · [4](https://github.com/soCzech/TransNetV2/issues/45) · [5](https://github.com/soCzech/TransNetV2/issues/59) · [6](https://news.ycombinator.com/item?id=45894902)

### transnetv2-pytorch

**neural-model** · by community (Allen Day) · ~10M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2025-06 · maintained

- **What it does:** Pip-installable PyTorch port of TransNet V2 for inference, with a CLI and Python API. It is stated to give identical results to the TensorFlow original.
- **Good at:** Using TransNet V2 without TensorFlow.
- **Weak at:** Inference only; the README warns that Apple MPS gives inconsistent results (66 scenes on MPS versus 108 on CPU in its example).
- **Research note (no link, unverified):** Package description itself warns about MPS inconsistency; no forum thread read.
- **Links:** [Home](https://pypi.org/project/transnetv2-pytorch/)

### AutoShot

**neural-model** · by Wentao Zhu et al. · unknown params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023-04 · stale

- **What it does:** Shot boundary detector whose architecture came from neural architecture search over 3D convolutions and Transformers, released with SHOT, a dataset of 853 short videos with shot labels (aimed at short-form video).
- **Good at:** Short-form video such as phone or social clips, according to its paper.
- **Weak at:** Small repo (20 commits), checkpoint is hosted on Baidu Cloud with a passcode, no formal releases.
- **Links:** [Repo](https://github.com/wentaozhu/AutoShot) · [Paper](https://arxiv.org/abs/2304.06116)
- **Popularity:** 269 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/wentaozhu/AutoShot/issues/2) · [2](https://github.com/wentaozhu/AutoShot/issues/1) · [3](https://github.com/wentaozhu/AutoShot/issues/3)

### Shotdetect

**tool-app** · by community (Johan Mathe) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: LGPL · released unknown · stale

- **What it does:** Command-line and wxWidgets tool that finds shots and scenes, writes an XML description and can export key frames.
- **Good at:** Quick XML shot lists and key frames.
- **Weak at:** Little recent visible maintenance; in one older benchmark on a 2014 laptop it was moderate in speed.
- **What people say:** An old public benchmark compared it with ffprobe and PySceneDetect on three clips: all did well on a game show, all struggled on sports, and Shotdetect did best on a movie.
- **Links:** [Repo](https://github.com/johmathe/Shotdetect)
- **Discussion:** [1](https://github.com/albanie/shot-detection-benchmarks)
- **Popularity:** 206 GitHub stars
- **Discussions that name it:** [1](https://github.com/johmathe/shotdetect/issues/1) · [2](https://github.com/johmathe/shotdetect/pull/16) · [3](https://github.com/johmathe/shotdetect/pull/17) · [4](https://github.com/johmathe/shotdetect/issues/12) · [5](https://github.com/johmathe/shotdetect/issues/11)

## Where to watch

- github.com/Breakthrough/PySceneDetect
- github.com/soCzech/TransNetV2
- arXiv cs.CV shot boundary detection
- r/VideoEditing
