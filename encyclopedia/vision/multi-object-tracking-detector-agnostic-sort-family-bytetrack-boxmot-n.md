# Multi-object tracking, detector-agnostic (SORT family, ByteTrack, BoxMOT, Norfair, Roboflow trackers)

*Family: [Vision](README.md) · 17 entries · maturity: mature · researched 2026-12-02*

Takes the boxes a detector produces each frame and links them across frames so each object keeps a stable ID.

**Uses:** Counting people or vehicles without double counting; Dwell time and zone analytics; Following animals or sports players; Giving each detection a track for downstream reasoning

## State of play

Tracking-by-detection won: a Kalman filter plus an assignment step (SORT), then the second-pass low-confidence association of ByteTrack, observation-centric fixes in OC-SORT, camera-motion compensation and appearance embeddings in BoT-SORT and Deep OC-SORT. Libraries package these: BoxMOT (many trackers plus ReID models, AGPL), Roboflow's trackers (clean-room SORT, ByteTrack, OC-SORT, BoT-SORT, C-BIoU, McByte, Apache-2.0), Norfair (lightweight, BSD) and the trackers built into Ultralytics. Appearance (ReID) trackers help with occlusion but cost GPU time and can behave worse on unusual domains. Research-only end-to-end trackers (MOTR, FairMOT) have not displaced detector-plus-tracker pipelines in practice.

## What's still missing

Overlaps with the existing 'Person re-identification and tracking' category for ReID models. Maintained detector-agnostic trackers outside AGPL and Apache families are few; the original SORT and DeepSORT repos are GPL.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [BoxMOT](#boxmot) | library | 1 GB | ≤16 GB | cpu, nvidia, apple | AGPL-3.0 | active |
| [ByteTrack](#bytetrack) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [multi-object-tracker (motrackers)](#multi-object-tracker-motrackers) | library | 0.1 GB | ≤16 GB | cpu | MIT | maintained |
| [Norfair](#norfair) | library | 0.1 GB | ≤16 GB | cpu, phone | BSD-3-Clause | maintained |
| [OC-SORT](#oc-sort) | library | 0.2 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [Roboflow trackers](#roboflow-trackers) | library | 0.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Torchreid](#torchreid) | library | 0.5 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [Ultralytics built-in trackers (BoT-SORT, ByteTrack)](#ultralytics-built-in-trackers-bot-sort-bytetrack) | library | 0.2 GB | ≤16 GB | cpu, nvidia, apple, phone | AGPL-3.0 | active |
| [BoT-SORT](#bot-sort) | library | 1 GB | ≤16 GB | nvidia, cpu | MIT | stale |
| [Deep OC-SORT](#deep-oc-sort) | library | 1 GB | ≤16 GB | nvidia, cpu | MIT | stale |
| [DeepSORT](#deepsort) | classical-method | 0.5 GB | ≤16 GB | cpu, nvidia | GPL-3.0 | superseded |
| [FairMOT / JDE (joint detection and embedding)](#fairmot--jde-joint-detection-and-embedding) | neural-model | 1.5 GB | ≤16 GB | nvidia | MIT | stale |
| [MOTR](#motr) | neural-model | 3 GB | ≤16 GB | nvidia | Non-standard (check repo) | stale |
| [SAMURAI](#samurai) | neural-model | 4 GB | ≤16 GB | nvidia | Apache-2.0 | stale |
| [SORT](#sort) | classical-method | 50 MB | ≤16 GB | cpu, mcu, phone | GPL-3.0 | stale |
| [StrongSORT](#strongsort) | library | 1 GB | ≤16 GB | nvidia, cpu | GPL-3.0 | stale |
| [TrackEval](#trackeval) | library | 0.1 GB | ≤16 GB | cpu | MIT | stale |

## Entries

### BoxMOT

**library** · by Mikel Brostrom · n/a (+ optional ReID models) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: AGPL-3.0 · released 2020-06 · active

- **What it does:** Pluggable Python and C++ tracking modules (ByteTrack, OC-SORT, BoT-SORT, StrongSORT, Deep OC-SORT, BoostTrack and others) for axis-aligned and oriented boxes, with ReID backbones and evaluation modes.
- **Good at:** One interface to many trackers, easy to benchmark on your own data.
- **Weak at:** AGPL licence; tuning needed per domain.
- **What people say:** A long issue thread on bad StrongSORT results on floating-plastic imagery ended with the maintainer pointing to unstable detections; another asks why OC-SORT beat DeepOC-SORT on MOT17.
- **Links:** [Repo](https://github.com/mikel-brostrom/boxmot)
- **Discussion:** [1](https://github.com/mikel-brostrom/boxmot/issues/669)
- **Popularity:** 8,333 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Pluggable Python and C++ multi-object tracking modules for axis-aligned and oriented bounding box detections from any model.” [source](https://github.com/mikel-brostrom/boxmot)

### ByteTrack

**neural-model** · by FoundationVision / HUST · n/a (Kalman + matching; uses YOLOX detector) params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2021-08 · maintained

- **What it does:** Associates every detection box, including low-confidence ones, in a second matching pass.
- **Good at:** Simple, fast, strong on crowded scenes without appearance features.
- **Weak at:** Struggles with long occlusions and camera motion; the repo is tied to YOLOX unless adapted.
- **What people say:** Described as one of the best available multi-object trackers, and used in a tutorial that tracks football players with YOLOv5. A GitHub issue asks how to run ByteTrack with YOLOv5 weights instead of YOLOX.
- **Links:** [Repo](https://github.com/ifzhang/ByteTrack)
- **Discussion:** [1](https://news.ycombinator.com/item?id=37314744) · [2](https://news.ycombinator.com/item?id=33901897) · [3](https://github.com/FoundationVision/ByteTrack/issues/99)
- **Popularity:** 6,850 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=38282578)

### multi-object-tracker (motrackers)

**library** · by adipandas · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2018-09 · maintained

- **What it does:** Plain Python trackers (centroid, IOU, SORT, ByteTrack-style) with OpenCV detector wrappers.
- **Good at:** Easy classical trackers with minimal dependencies.
- **Weak at:** Smaller community than BoxMOT or supervision.
- **Research note (no link, unverified):** The GitHub tracker is the main public discussion.
- **Links:** [Repo](https://github.com/adipandas/multi-object-tracker)
- **Popularity:** 697 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=26365595)

### Norfair

**library** · by Tryolabs · needs about 0.1 GB of memory (estimate) · runs on cpu, phone · licence: BSD-3-Clause · released 2020-07 · maintained

- **What it does:** Lightweight Python library that adds a configurable distance-based tracker to any detector, with optional embeddings.
- **Good at:** Very small, easy to customise distance functions, runs on a Raspberry Pi class device.
- **Weak at:** Little active development since 2025-04; appearance embedding support is DIY.
- **What people say:** Early issue threads show users storing embeddings in the detection data and asking for tracker-level fields.
- **Links:** [Repo](https://github.com/tryolabs/norfair)
- **Discussion:** [1](https://github.com/tryolabs/norfair/issues/36)
- **Popularity:** 2,710 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “Norfair is a customizable lightweight Python library for real-time multi-object tracking.” [source](https://github.com/tryolabs/norfair)

### OC-SORT

**library** · by Cao et al. · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022-03 · maintained

- **What it does:** Observation-centric SORT that corrects Kalman drift during occlusion.
- **Good at:** Non-linear motion and occlusion recovery with no appearance model.
- **Weak at:** Needs tuning on dataset-specific motion.
- **Research note (no link, unverified):** Issue threads discuss combining it with ByteTrack and DanceTrack evaluation.
- **Links:** [Repo](https://github.com/noahcao/OC_SORT)
- **Popularity:** 1,167 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Observation-Centric SORT (OC-SORT) is a pure motion-model-based multi-object tracker.” [source](https://github.com/noahcao/OC_SORT)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It aims to improve tracking robustness in crowded scenes and when objects are in non-linear motion.” [source](https://github.com/noahcao/OC_SORT)

### Roboflow trackers

**library** · by Roboflow · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-04 · active

- **What it does:** Clean-room reimplementations of SORT, ByteTrack, OC-SORT, BoT-SORT, C-BIoU and McByte that speak supervision.Detections and have a CLI with benchmark helpers.
- **Good at:** Permissive licence, consistent interface, works with any detector.
- **Weak at:** Young library; custom videos sometimes need tuning.
- **Research note (no link, unverified):** Issues show users asking for hyperparameter tuning in the CLI and reporting tracking failures on custom videos.
- **Links:** [Repo](https://github.com/roboflow/trackers)
- **Popularity:** 4,026 GitHub stars · licence on record: Apache-2.0

### Torchreid

**library** · by Kaiyang Zhou · OSNet ~2M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2018-03 · maintained

- **What it does:** Library of person re-identification models (OSNet and others) used as the appearance embedder in trackers.
- **Good at:** Small, fast ReID features to plug into BoxMOT or Norfair.
- **Weak at:** People only; domain shift to other classes.
- **Research note (no link, unverified):** The GitHub tracker is the main public discussion.
- **Links:** [Repo](https://github.com/KaiyangZhou/deep-person-reid)
- **Popularity:** 4,956 GitHub stars · licence on record: MIT

### Ultralytics built-in trackers (BoT-SORT, ByteTrack)

**library** · by Ultralytics · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: AGPL-3.0 · released 2023-01 · active

- **What it does:** model.track() wires BoT-SORT or ByteTrack into the YOLO predict loop with one argument.
- **Good at:** Zero-setup tracking when you already use a YOLO model.
- **Weak at:** AGPL; tied to Ultralytics detectors.
- **Research note (no link, unverified):** The GitHub tracker is the main public discussion.
- **Links:** [Repo](https://github.com/ultralytics/ultralytics)
- **Popularity:** 63,976 GitHub stars · licence on record: AGPL-3.0

### BoT-SORT

**library** · by Aharon et al. · n/a + ReID params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2022-07 · stale

- **What it does:** Adds camera-motion compensation and appearance features to ByteTrack-style association; also the default option in Ultralytics' tracker.
- **Good at:** Moving-camera footage.
- **Weak at:** Repo not updated since 2024; mainly used via other libraries.
- **Research note (no link, unverified):** The GitHub tracker is the main public discussion.
- **Links:** [Repo](https://github.com/NirAharon/BoT-SORT)
- **Popularity:** 1,589 GitHub stars · licence on record: MIT

### Deep OC-SORT

**library** · by Maggiolino et al. · n/a + ReID params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2022-10 · stale

- **What it does:** OC-SORT with adaptive appearance weighting and camera-motion compensation.
- **Good at:** Better identity preservation than OC-SORT in dense motion.
- **Weak at:** Needs a ReID network.
- **Research note (no link, unverified):** The GitHub tracker is the main public discussion.
- **Links:** [Repo](https://github.com/GerardMaggiolino/Deep-OC-SORT) · [Paper](https://arxiv.org/abs/2302.11813)
- **Popularity:** 288 GitHub stars · licence on record: MIT

### DeepSORT

**classical-method** · by Nicolai Wojke · n/a + ReID (~3M) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: GPL-3.0 · released 2017-02 · superseded

- **What it does:** SORT plus a small appearance descriptor network for identity re-association.
- **Good at:** Historic baseline and teaching example.
- **Weak at:** Superseded by ByteTrack, OC-SORT and BoT-SORT.
- **Research note (no link, unverified):** The GitHub tracker is the main public discussion.
- **Links:** [Repo](https://github.com/nwojke/deep_sort)
- **Popularity:** 6,192 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50660658)

### FairMOT / JDE (joint detection and embedding)

**neural-model** · by HUST / Microsoft Research Asia · ~20M params · needs about 1.5 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2019-09 · stale

- **What it does:** One network that predicts detections and ReID embeddings in the same pass.
- **Good at:** Single-pass speed for people tracking.
- **Weak at:** Superseded by tracking-by-detection with modern detectors.
- **Research note (no link, unverified):** The GitHub tracker is the main public discussion.
- **Links:** [Repo](https://github.com/ifzhang/FairMOT)
- **Popularity:** 4,245 GitHub stars · licence on record: MIT

### MOTR

**neural-model** · by Megvii · ~40M params · needs about 3 GB of memory (estimate) · runs on nvidia · licence: Non-standard (check repo) · released 2021-03 · stale

- **What it does:** End-to-end tracking transformer with track queries.
- **Good at:** End-to-end association.
- **Weak at:** Heavy, slow to train, mostly research.
- **Research note (no link, unverified):** The GitHub tracker is the main public discussion.
- **Links:** [Repo](https://github.com/megvii-research/MOTR)
- **Popularity:** 818 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “MOTR is a fully end-to-end multiple-object tracking framework based on Transformer.” [source](https://github.com/megvii-research/MOTR)

### SAMURAI

**neural-model** · by University of Washington · SAM 2 sized params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-11 · stale

- **What it does:** Training-free motion-aware memory on SAM 2 for zero-shot single-object visual tracking.
- **Good at:** Robust single-object tracking through occlusion from a box or click.
- **Weak at:** Single object, not a multi-target tracker.
- **Research note (no link, unverified):** High star count (7k).
- **Links:** [Repo](https://github.com/yangchris11/samurai)
- **Popularity:** 7,128 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/yangchris11/samurai/issues/3) · [2](https://github.com/yangchris11/samurai/issues/105) · [3](https://github.com/yangchris11/samurai/issues/94) · [4](https://github.com/yangchris11/samurai/issues/32)

### SORT

**classical-method** · by Alex Bewley · needs about 50 MB of memory (estimate) · runs on cpu, mcu, phone · licence: GPL-3.0 · released 2016-02 · stale

- **What it does:** Kalman filter for motion and the Hungarian algorithm for box assignment; the root of the family.
- **Good at:** Extremely cheap; a few hundred lines; the best starting point on a tiny device.
- **Weak at:** Identity switches under occlusion; GPL in the original repo.
- **Research note (no link, unverified):** Everything else in this category started here.
- **Links:** [Repo](https://github.com/abewley/sort)
- **Popularity:** 4,397 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “A simple online and realtime tracking algorithm for 2D multiple object tracking in video sequences.” “SORT is a barebones implementation of a visual multiple object tracking framework based on rudimentary data association and state estimation techniques.” “It is designed for online tracking applications where only past and current frames are available and the method produces object identities on the fly.” [source](https://github.com/abewley/sort)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It is designed for online tracking applications where only past and current frames are available and the method produces object identities on the fly.” [source](https://github.com/abewley/sort)

### StrongSORT

**library** · by Du et al. · n/a + ReID params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: GPL-3.0 · released 2022-03 · stale

- **What it does:** Modernised DeepSORT with better detector, embedding and camera-motion and NSA Kalman changes.
- **Good at:** Strong identity consistency in the benchmark setting.
- **Weak at:** Reported to underperform on custom data when detections are unstable.
- **What people say:** The most-commented BoxMOT thread concerns poor StrongSORT results on a custom floating-plastic dataset.
- **Links:** [Repo](https://github.com/dyhBUPT/StrongSORT)
- **Discussion:** [1](https://github.com/mikel-brostrom/boxmot/issues/669)
- **Popularity:** 954 GitHub stars · licence on record: GPL-3.0

### TrackEval

**library** · by Jonathon Luiten · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2020-09 · stale

- **What it does:** Reference implementation of HOTA and other MOT metrics for checking your own tracker on your own sequences.
- **Good at:** Reliable evaluation code.
- **Weak at:** No push since 2024-07.
- **Research note (no link, unverified):** The GitHub tracker is the main public discussion.
- **Links:** [Repo](https://github.com/JonathonLuiten/TrackEval)
- **Popularity:** 1,285 GitHub stars · licence on record: MIT

## Where to watch

- github.com/mikel-brostrom/boxmot
- github.com/roboflow/trackers
- github.com/tryolabs/norfair
- MOTChallenge / DanceTrack / SportsMOT pages
- r/computervision
