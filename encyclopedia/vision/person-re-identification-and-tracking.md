# Person re-identification and tracking

*Family: [Vision](README.md) · 19 entries · maturity: mature · researched 2026-12-02*

Follows people or objects across frames and cameras, assigning stable identities from motion and appearance.

**Uses:** Multi-camera tracking; Sports and retail analytics; Counting and dwell-time; Wildlife individual tracking

## State of play

Most deployed trackers are motion-first: ByteTrack and OC-SORT use boxes and Kalman filters, BoT-SORT adds camera motion compensation and optional appearance embeddings, and Norfair, roboflow trackers and supervision give detector-agnostic plumbing. Dedicated appearance ReID (OSNet via Torchreid, FastReID, TransReID, CLIP-ReID) is a separate add-on that Ultralytics, BoxMOT and roboflow trackers can call. Maintainers repeat that trackers do not re-identify after a full exit: re-entry gets a new ID unless a long-term appearance gallery is built. Licences matter: BoxMOT and Ultralytics are AGPL, DeepSORT and SORT are GPL-3.0, while ByteTrack, BoT-SORT, OC-SORT and roboflow trackers (Apache) are permissive. Privacy law applies to person tracking. Beyond box trackers there are now promptable and point trackers: SAMURAI and EdgeTAM for object masks, and CoTracker3 (non-commercial) or the Apache-2.0 TAPIR family for point trajectories.

## What's still missing

No small, permissively licensed long-term cross-camera ReID model with an up-to-date maintained codebase; FastReID and TransReID are stale and BoxMOT is AGPL.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [BoxMOT](#boxmot) | library | 0.5 GB | ≤16 GB | cpu, nvidia, apple | AGPL-3.0 | active |
| [CoTracker3](#cotracker3) | neural-model | 2 GB | ≤16 GB | nvidia, apple | CC-BY-NC for most of the code and weights (some parts MIT or Apache-2.0) | maintained |
| [EdgeTAM](#edgetam) | neural-model | 1 GB | ≤16 GB | phone, apple, nvidia | Apache-2.0 | active |
| [Intel person-reidentification-retail-0287](#intel-person-reidentification-retail-0287) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, npu | MIT (HF card) | active |
| [Kalman filter plus Hungarian assignment (SORT family)](#kalman-filter-plus-hungarian-assignment-sort-family) | classical-method | 10 MB | ≤16 GB | cpu, mcu, browser | n/a (SORT is GPL-3.0; filterpy MIT) | maintained |
| [MegaDescriptor (animal re-identification)](#megadescriptor-animal-re-identification) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | CC BY-NC 4.0 | maintained |
| [Norfair](#norfair) | library | 0.1 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [OC-SORT / Deep OC-SORT](#oc-sort--deep-oc-sort) | classical-method | 0.1 GB | ≤16 GB | cpu | MIT | maintained |
| [SAMURAI](#samurai) | neural-model | ? | ? | nvidia | Apache-2.0 | maintained |
| [supervision](#supervision) | library | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [TAPIR / BootsTAPIR / TAPNext (TAPNet)](#tapir--bootstapir--tapnext-tapnet) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 (code and checkpoints) | active |
| [Torchreid / OSNet](#torchreid--osnet) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, phone, npu | MIT (per Atlas card; confirm in repo LICENSE) | maintained |
| [trackers (Roboflow)](#trackers-roboflow) | library | 0.2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Ultralytics built-in trackers (BoT-SORT / ByteTrack)](#ultralytics-built-in-trackers-bot-sort--bytetrack) | library | 0.2 GB | ≤16 GB | cpu, nvidia, apple | AGPL-3.0 | active |
| [BoT-SORT](#bot-sort) | classical-method | 0.2 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [ByteTrack](#bytetrack) | classical-method | 0.1 GB | ≤16 GB | cpu, nvidia, phone | MIT | stale |
| [DeepSORT](#deepsort) | classical-method | 0.2 GB | ≤16 GB | cpu, nvidia | GPL-3.0 | superseded |
| [FastReID](#fastreid) | library | 1 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | stale |
| [TransReID and CLIP-ReID](#transreid-and-clip-reid) | neural-model | 2 GB | ≤16 GB | nvidia | MIT (both) | stale |

## Entries

### BoxMOT

**library** · by Mikel Brostrom · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: AGPL-3.0 · released 2020 · active

- **What it does:** Plug-and-play pluggable trackers (BoT-SORT, ByteTrack, StrongSORT, OC-SORT, Deep OC-SORT, BoostTrack and more) with ReID model training/eval, a C++ tracker backend and a Kubernetes chart.
- **Good at:** One CLI for many trackers and ReID exports (ONNX, TensorRT).
- **Weak at:** AGPL for the wrapper; each detector keeps its licence.
- **Research note (no link, unverified):** Heavily used with Ultralytics detectors; its benchmark table is a go-to comparison.
- **Links:** [Repo](https://github.com/mikel-brostrom/boxmot)
- **Popularity:** 8,333 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Pluggable Python and C++ multi-object tracking modules for axis-aligned and oriented bounding box detections from any model.” [source](https://github.com/mikel-brostrom/boxmot)

### CoTracker3

**neural-model** · by Meta FAIR · transformer, tens of M params · needs about 2 GB of memory (estimate) · runs on nvidia, apple · licence: CC-BY-NC for most of the code and weights (some parts MIT or Apache-2.0) · released 2024-10 · maintained

- **What it does:** Tracks any pixels or a grid of points through a video, with offline (whole clip) and online (chunked, streaming) modes.
- **Good at:** Dense point trajectories and following points through occlusion.
- **Weak at:** Non-commercial for most parts; point tracks, not object identities.
- **What people say:** Users report running CoTracker out of memory on long clips, including a three-minute video on a Colab GPU and training on a 24 GB RTX 3090. Others ask about running it on live camera streams and whether Meta will relicense it as it did DINOv2.
- **Links:** [Repo](https://github.com/facebookresearch/co-tracker)
- **Discussion:** [1](https://github.com/facebookresearch/co-tracker/issues/51) · [2](https://github.com/facebookresearch/co-tracker/issues/65) · [3](https://github.com/facebookresearch/co-tracker/issues/37) · [4](https://github.com/facebookresearch/co-tracker/issues/31)
- **Popularity:** 5,224 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “CoTracker is a fast transformer-based model that can track any point in a video.” [source](https://github.com/facebookresearch/co-tracker)

### EdgeTAM

**neural-model** · by Meta · not stated params · needs about 1 GB of memory (estimate) · runs on phone, apple, nvidia · licence: Apache-2.0 · released 2025 · active

- **What it does:** On-device variant of SAM 2 for promptable segmentation and tracking of multiple objects in video from a click, point or box.
- **Good at:** Interactive mask tracking at interactive frame rates on a recent iPhone per the authors.
- **Weak at:** Not a ReID model: tracks prompted objects, not identities across cameras.
- **What people say:** A contributor working on a Core ML export of EdgeTAM reported that its variable point, box and mask prompts clash with Core ML's preference for static input shapes.
- **Links:** [Repo](https://github.com/facebookresearch/EdgeTAM) · [Paper](https://arxiv.org/abs/2501.07256)
- **Discussion:** [1](https://github.com/facebookresearch/EdgeTAM/issues/14)
- **Popularity:** 1,028 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “EdgeTAM is an on-device executable variant of the SAM 2 for promptable segmentation and tracking in videos.” [source](https://github.com/facebookresearch/EdgeTAM)

### Intel person-reidentification-retail-0287

**neural-model** · by Intel · small (256-d embedding) params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, npu · licence: MIT (HF card) · released 2026-11 · active

- **What it does:** OpenVINO two-stage reference: person detection plus a 256-d appearance embedding for cross-camera matching by cosine similarity.
- **Good at:** Ready CPU/GPU/NPU deployment.
- **Weak at:** Retail-trained appearance; limited updates.
- **Research note (no link, unverified):** Little forum discussion found.
- **Links:** [Hugging Face](https://huggingface.co/Intel/person-reidentification)
- **Popularity:** 1 Hugging Face likes · 84 recent downloads · licence on record: mit

### Kalman filter plus Hungarian assignment (SORT family)

**classical-method** · by community · needs about 10 MB of memory (estimate) · runs on cpu, mcu, browser · licence: n/a (SORT is GPL-3.0; filterpy MIT) · released 2016 · maintained

- **What it does:** Predict each box with a Kalman filter and match to new detections by IoU using the Hungarian algorithm.
- **Good at:** Hundreds of FPS on CPU; no learning needed.
- **Weak at:** Frequent ID switches under occlusion.
- **Research note (no link, unverified):** OC-SORT's README reports about 700 FPS for the association step on a CPU.
- **Links:** [Repo](https://github.com/noahcao/OC_SORT)
- **Popularity:** 1,167 GitHub stars · licence on record: MIT

### MegaDescriptor (animal re-identification)

**neural-model** · by BVRA (Czech Technical University) / WildlifeDatasets · T/S/B/L; L-384 is 228.8M params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: CC BY-NC 4.0 · released 2023-12 · maintained

- **What it does:** Swin feature models supervised on many animal-ReID datasets for individual identification of wildlife and pets.
- **Good at:** Individual animal matching across photos with a ready timm interface.
- **Weak at:** Non-commercial; species coverage follows the training datasets.
- **Research note (no link, unverified):** Very high download counts on Hugging Face; a seaturtle ReID MobileNet derivative also circulates.
- **Links:** [Hugging Face](https://huggingface.co/BVRA/MegaDescriptor-L-384) · [Paper](https://openaccess.thecvf.com/content/WACV2024/html/Cermak_WildlifeDatasets_An_Open-Source_Toolkit_for_Animal_Re-Identification_WACV_2024_paper.html)
- **Popularity:** 19 Hugging Face likes · 706,598 recent downloads · licence on record: cc-by-nc-4.0

### Norfair

**library** · by Tryolabs · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2020 · active

- **What it does:** Detector-agnostic Kalman plus custom-distance tracker that works for boxes or keypoints, with optional ReID embeddings and camera-motion handling.
- **Good at:** Flexible, permissive, easy for non-box detections.
- **Weak at:** You write the distance functions; ReID is basic.
- **Research note (no link, unverified):** Considered a friendly framework for custom tracking pipelines.
- **Links:** [Repo](https://github.com/tryolabs/norfair)
- **Popularity:** 2,710 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “Norfair is a customizable lightweight Python library for real-time multi-object tracking.” “Norfair works by estimating the future position of each point based on its past positions.” [source](https://github.com/tryolabs/norfair)

### OC-SORT / Deep OC-SORT

**classical-method** · by Jinkun Cao et al. · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2022 · maintained

- **What it does:** Observation-centric motion tracker that repairs Kalman drift during occlusion; Deep OC-SORT adds appearance cues.
- **Good at:** Crowded scenes with non-linear motion.
- **Weak at:** Motion-only core; small team.
- **Research note (no link, unverified):** A 2026 refactor claimed a 1.5x to 2x Python speed-up, showing it is still maintained.
- **Links:** [Repo](https://github.com/noahcao/OC_SORT)
- **Popularity:** 1,167 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Observation-Centric SORT (OC-SORT) is a pure motion-model-based multi-object tracker.” [source](https://github.com/noahcao/OC_SORT)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It aims to improve tracking robustness in crowded scenes and when objects are in non-linear motion.” [source](https://github.com/noahcao/OC_SORT)

### SAMURAI

**neural-model** · by yangchris11 (academic) · SAM 2 based, no extra training params · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2024-11 · maintained

- **What it does:** Zero-shot single-object tracker built on SAM 2 that adds a Kalman-filter motion prior and motion-aware memory selection to keep following an object through occlusion.
- **Good at:** Following one chosen object through crowds and look-alikes without training.
- **Weak at:** Needs a GPU; one object at a time; memory use not stated in the README.
- **Research note (no link, unverified):** README reports it as a drop-in over SAM 2; few independent write-ups so far.
- **Links:** [Repo](https://github.com/yangchris11/samurai)
- **Popularity:** 7,128 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/yangchris11/samurai/issues/105) · [2](https://github.com/yangchris11/samurai/issues/3) · [3](https://github.com/yangchris11/samurai/issues/94) · [4](https://github.com/yangchris11/samurai/issues/32)

### supervision

**library** · by Roboflow · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2022 · active

- **What it does:** Detector-agnostic utilities: annotators, zones, counting, dataset tools and tracker hooks.
- **Good at:** Glue code for analytics demos.
- **Weak at:** Not a tracker by itself.
- **What people say:** Very popular repo (tens of thousands of stars); a Supervision discussion recommends adding a lightweight ReID before ByteTrack.
- **Links:** [Repo](https://github.com/roboflow/supervision)
- **Discussion:** [1](https://github.com/roboflow/supervision/discussions/950)
- **Popularity:** 51,787 GitHub stars · licence on record: MIT

### TAPIR / BootsTAPIR / TAPNext (TAPNet)

**neural-model** · by Google DeepMind · ResNet18 based (TAPIR); TrecViT-B (TAPNext) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 (code and checkpoints) · released 2022-11 · active

- **What it does:** Tracking-any-point family: query a point in one frame and follow it. TAPIR is in JAX and PyTorch; BootsTAPIR is trained on unlabeled real video; TAPNext and TAPNext++ treat tracking as next-token prediction with better re-detection after occlusion.
- **Good at:** Permissively licensed point tracking with online variants.
- **Weak at:** Mixed JAX/PyTorch tooling by checkpoint; points rather than whole objects.
- **What people say:** Users say online TAPNext tracking drifts off target after several frames. TAPNext training code had not been released, so fine-tuning was not possible, and running TAPIR on Windows failed with JAX errors. There was also no public training script for the PyTorch TAPIR version.
- **Links:** [Repo](https://github.com/google-deepmind/tapnet)
- **Discussion:** [1](https://github.com/google-deepmind/tapnet/issues/143) · [2](https://github.com/google-deepmind/tapnet/issues/141) · [3](https://github.com/google-deepmind/tapnet/issues/49) · [4](https://github.com/google-deepmind/tapnet/issues/90)
- **Popularity:** 2,281 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “TAPIR is a two-stage algorithm which employs two stages: 1) a matching stage, which independently locates a suitable candidate point match for the query point on every other frame, and (2) a refinement stage, which updates both the trajectory and query features based on local correlations.” [source](https://github.com/google-deepmind/tapnet)

### Torchreid / OSNet

**neural-model** · by Kaiyang Zhou · x0.25 about 0.2M to x1.0 about 2.2M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, phone, npu · licence: MIT (per Atlas card; confirm in repo LICENSE) · released 2019 · maintained

- **What it does:** Omni-scale lightweight ReID backbone family and library with a model zoo; exports to ONNX, OpenVINO and TFLite.
- **Good at:** Tiny appearance embedder that plugs into BoxMOT, BoT-SORT and Deep OC-SORT.
- **Weak at:** Old install pins (Python 3.7); weights hosted on Google Drive.
- **What people say:** Commenters say ByteTrack users usually bolt on OSNet-class models for appearance.
- **Links:** [Hugging Face](https://huggingface.co/kaiyangzhou/osnet) · [Repo](https://github.com/KaiyangZhou/deep-person-reid)
- **Discussion:** [1](https://github.com/roboflow/supervision/discussions/950)
- **Popularity:** 4,956 GitHub stars · 12 Hugging Face likes · licence on record: mit

### trackers (Roboflow)

**library** · by Roboflow · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025 · active

- **What it does:** Apache-licensed SORT, ByteTrack, OC-SORT, C-BIoU, BoT-SORT and McByte with optional ReID (for example a FastReID MOT17 model) through trackers\[reid\].
- **Good at:** Permissive licence for production use; clean API with supervision.
- **Weak at:** Younger; McByte needs heavy extras.
- **Research note (no link, unverified):** Roboflow positions it as the permissive alternative to AGPL tracker bundles.
- **Links:** [Repo](https://github.com/roboflow/trackers)
- **Popularity:** 4,026 GitHub stars · licence on record: Apache-2.0

### Ultralytics built-in trackers (BoT-SORT / ByteTrack)

**library** · by Ultralytics · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: AGPL-3.0 · released 2023 · active

- **What it does:** Tracking mode in YOLO with BoT-SORT or ByteTrack config files; ReID of lost tracks added in 8.3.114.
- **Good at:** Zero-setup tracking with detection, pose or OBB models.
- **Weak at:** AGPL; IDs reset after full exit.
- **What people say:** Maintainers say ID changes after leaving the frame are expected and track_buffer only controls how long a lost track is kept.
- **Links:** [Repo](https://github.com/ultralytics/ultralytics)
- **Discussion:** [1](https://github.com/orgs/ultralytics/discussions/19784) · [2](https://github.com/ultralytics/ultralytics/pull/20192)
- **Popularity:** 63,976 GitHub stars · licence on record: AGPL-3.0

### BoT-SORT

**classical-method** · by Nir Aharon et al. · n/a (optional ReID) params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022-06 · stale

- **What it does:** Tracker with camera-motion compensation and optional appearance embeddings, built on ByteTrack and FastReID.
- **Good at:** Good for moving cameras; permissive.
- **Weak at:** Original repo is old; ReID embeddings drift across cameras.
- **What people say:** Ultralytics added ReID to BoT-SORT; users report it did not fix mix-ups when people cross, and maintainers call it experimental.
- **Links:** [Repo](https://github.com/NirAharon/BoT-SORT) · [Paper](https://arxiv.org/abs/2206.14651)
- **Discussion:** [1](https://github.com/orgs/ultralytics/discussions/19784) · [2](https://github.com/NirAharon/BoT-SORT/issues/113)
- **Popularity:** 1,589 GitHub stars · licence on record: MIT

### ByteTrack

**classical-method** · by Yifu Zhang et al. · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: MIT · released 2021 · stale

- **What it does:** Tracks by associating every detection, even low-score ones, with existing tracklets; deployments for ONNX, TensorRT, ncnn and DeepStream.
- **Good at:** Simple, fast, strong under occlusion; no appearance model needed.
- **Weak at:** Identity switches after long occlusions; last news is from 2022.
- **What people say:** Users note it has no ReID so adding OSNet-like embeddings is the usual route.
- **Links:** [Repo](https://github.com/ifzhang/ByteTrack)
- **Discussion:** [1](https://github.com/roboflow/supervision/discussions/950)
- **Popularity:** 6,850 GitHub stars · licence on record: MIT

### DeepSORT

**classical-method** · by Nicolai Wojke et al. · 128-d appearance CNN params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia · licence: GPL-3.0 · released 2017 · superseded

- **What it does:** SORT plus a small appearance descriptor (mars-small128) for matching across occlusion.
- **Good at:** Historical baseline; easy to understand.
- **Weak at:** TensorFlow 1.5 era model; GPL; superseded by StrongSORT and BoT-SORT.
- **Research note (no link, unverified):** Still copied into tutorials; newer trackers are preferred.
- **Links:** [Repo](https://github.com/nwojke/deep_sort)
- **Popularity:** 6,192 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50660658)

### FastReID

**library** · by JD AI Research · ResNet/ViT backbones params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2020 · stale

- **What it does:** ReID research platform with model zoo, distributed training, ViT backbones and ONNX/TensorRT export for person and vehicle ReID.
- **Good at:** Strong baselines; used inside BoT-SORT and roboflow trackers.
- **Weak at:** Latest news is from 2021.
- **Research note (no link, unverified):** Widely cited but quietly unmaintained; downstream trackers still ship its weights.
- **Links:** [Repo](https://github.com/JDAI-CV/fast-reid)
- **Popularity:** 4,017 GitHub stars · licence on record: Apache-2.0

### TransReID and CLIP-ReID

**neural-model** · by Alibaba DAMO / Zhejiang University · ViT-B scale params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: MIT (both) · released 2021 · stale

- **What it does:** Transformer ReID (TransReID, ICCV 2021) and CLIP-based ReID (CLIP-ReID, AAAI 2023) for person and vehicle datasets.
- **Good at:** Accurate offline matching in research settings.
- **Weak at:** Old pinned dependencies; heavy for edge use.
- **What people say:** Research references; production users often pick OSNet or FastReID instead.
- **Links:** [Repo](https://github.com/damo-cv/TransReID)
- **Discussion:** [1](https://github.com/Syliz517/CLIP-ReID)
- **Popularity:** 1,072 GitHub stars · licence on record: MIT

## Where to watch

- mikel-brostrom/boxmot
- roboflow/trackers and supervision
- KaiyangZhou/deep-person-reid
- ultralytics discussions on trackers
- MOTChallenge and DanceTrack leaderboards (follow, do not cite)
- WildlifeDatasets
