# Motion and background-subtraction detection

*Family: [Classic CV, audio signal & search engines (pre-deep-learning)](README.md) · 19 entries · maturity: mature · researched 2026-12-02*

Spots what has changed between video frames, either by comparing each frame to a learned model of the static background or by measuring pixel and optical-flow differences.

**Uses:** security-camera motion triggers; people and vehicle counting; wildlife and trail cameras; first-stage filter before running object detection; traffic monitoring; measuring how things move (optical flow)

## State of play

The standard recipe is still classical: running averages, frame differencing, and Gaussian-mixture background models (OpenCV MOG2 and KNN, with MOG, GMG, CNT, GSOC and LSBP in opencv_contrib) feeding NVR software such as Frigate, Viseron, Motion and ZoneMinder. Frigate's docs frame motion as a cheap first pass that decides whether anything is worth sending to object detection, tuned by threshold, minimum contour area and a lightning-recalibration setting. BGSLibrary packages 43 algorithms, though only 26 compile against OpenCV 4 and later, and some well-known methods such as ViBe are covered by patents. Deep versions (per-scene trained foreground segmenters) exist but are scene-specific and little used in practice. Optical flow has moved to small neural nets (RAFT family, SEA-RAFT, MEMFOF, NeuFlow v2) that fit comfortably in 16 GB, while classical Lucas-Kanade and Farneback remain the CPU default.

## What's still missing

No open, general neural background subtractor works across cameras without per-scene training; and no open tool ties classical motion, optical flow and small detectors into one tuned, explainable event pipeline outside NVR projects.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [BGSLibrary](#bgslibrary) | library | 0.2 GB | ≤16 GB | cpu | MIT | maintained |
| [CoTracker3](#cotracker3) | neural-model | 0.1 GB | ≤16 GB | nvidia, cpu | CC-BY-NC (mostly; some parts MIT/Apache-2.0) | active |
| [Frame differencing and running-average background](#frame-differencing-and-running-average-background) | classical-method | 50 MB | ≤16 GB | cpu, phone, mcu, browser | Free (public methods) | maintained |
| [Frigate](#frigate) | tool-app | 4 GB | ≤16 GB | cpu, nvidia, amd, npu | MIT | active |
| [Kerberos Agent (kerberos.io)](#kerberos-agent-kerberosio) | tool-app | 0.2 GB | ≤16 GB | cpu, phone | MIT | active |
| [Lucas-Kanade and Farneback optical flow (OpenCV)](#lucas-kanade-and-farneback-optical-flow-opencv) | classical-method | 0.1 GB | ≤16 GB | cpu, phone, mcu | Apache-2.0 (OpenCV) | maintained |
| [MEMFOF](#memfof) | neural-model | 4 GB | ≤16 GB | nvidia | BSD-3-Clause | active |
| [Moonfire NVR](#moonfire-nvr) | tool-app | 0.2 GB | ≤16 GB | cpu | GPL-3.0-or-later | maintained |
| [Motion (the motion daemon)](#motion-the-motion-daemon) | tool-app | 0.1 GB | ≤16 GB | cpu, phone | GPL-3.0 | maintained |
| [motionEye](#motioneye) | tool-app | 0.2 GB | ≤16 GB | cpu, phone | GPL-3.0 | maintained |
| [OpenCV bgsegm (MOG, GMG, CNT, GSOC, LSBP)](#opencv-bgsegm-mog-gmg-cnt-gsoc-lsbp) | classical-method | 0.1 GB | ≤16 GB | cpu | Apache-2.0 (opencv_contrib) | maintained |
| [OpenCV MOG2 and KNN background subtractors](#opencv-mog2-and-knn-background-subtractors) | classical-method | 0.1 GB | ≤16 GB | cpu, nvidia, phone | Apache-2.0 (in OpenCV video module) | active |
| [RAFT and SEA-RAFT](#raft-and-sea-raft) | neural-model | 2 GB | ≤16 GB | nvidia, cpu, apple | BSD-3-Clause | maintained |
| [ViBe](#vibe) | classical-method | 0.1 GB | ≤16 GB | cpu | Patented (EP2015252, US 8009918 B2, JP 4699564 B2); source offered for download, terms not stated on the authors' page | maintained |
| [Viseron](#viseron) | tool-app | 2 GB | ≤16 GB | cpu, nvidia, npu | MIT | active |
| [ZoneMinder](#zoneminder) | tool-app | 2 GB | ≤16 GB | cpu | GPL-2.0 | active |
| [FgSegNet_v2 (neural background subtraction)](#fgsegnet_v2-neural-background-subtraction) | neural-model | 2 GB | ≤16 GB | nvidia | See repository licence file | stale |
| [NeuFlow v2](#neuflow-v2) | neural-model | 1 GB | ≤16 GB | nvidia | Apache-2.0 | stale |
| [SuBSENSE, PAWCS and LOBSTER](#subsense-pawcs-and-lobster) | classical-method | 0.2 GB | ≤16 GB | cpu | Free in BGSLibrary (MIT); original code under the authors' terms | stale |

## Entries

### BGSLibrary

**library** · by Andrews Sobral · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2012 · maintained

- **What it does:** A C++ framework (with Python, Java and MATLAB wrappers and a GUI) bundling 43 background-subtraction algorithms behind one interface; 26 of them work with OpenCV 4 and later.
- **Good at:** The easiest way to compare many background subtractors on your own footage, MIT licence.
- **Weak at:** Several algorithms dropped out for OpenCV 4; algorithm authors may hold patents (ViBe) so check before commercial use.
- **What people say:** Users mostly report build and binding trouble: the Python wrapper crashed on import on macOS, memory kept growing when switching video sources, and CMake failed on NumPy include detection. One user also noted that over 20 of its algorithms, including DPAdaptiveMedian, MultiLayer and KDE, only build under OpenCV 2.x and 3.x.
- **Links:** [Repo](https://github.com/andrewssobral/bgslibrary)
- **Discussion:** [1](https://github.com/andrewssobral/bgslibrary/issues/181) · [2](https://github.com/andrewssobral/bgslibrary/issues/104) · [3](https://github.com/andrewssobral/bgslibrary/issues/72) · [4](https://github.com/andrewssobral/bgslibrary/issues/223)
- **Popularity:** 2,279 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “The BGSLibrary (Background Subtraction Library) is a comprehensive C++ framework designed for background subtraction in computer vision applications, particularly for detecting moving objects in video streams.” “It provides an easy-to-use and extensible platform for researchers and developers to experiment with and implement various background subtraction techniques.” “It aims to facilitate foreground-background separation in videos using the OpenCV library.” [source](https://github.com/andrewssobral/bgslibrary)
- **Discussions that name it:** [1](https://github.com/andrewssobral/bgslibrary/issues/44) · [2](https://github.com/andrewssobral/bgslibrary/issues/39)

### CoTracker3

**neural-model** · by Meta FAIR / Oxford VGG · needs about 0.1 GB of memory (estimate) · runs on nvidia, cpu · licence: CC-BY-NC (mostly; some parts MIT/Apache-2.0) · released 2024-10 · active

- **What it does:** Transformer that tracks any pixel or a grid of points through a video, in offline or sliding-window online mode.
- **Good at:** Long-range point tracking through occlusion.
- **Weak at:** Non-commercial licence; GPU strongly recommended; VRAM not stated.
- **Research note (no link, unverified):** Online mode is described as more memory-efficient for long clips.
- **Links:** [Repo](https://github.com/facebookresearch/co-tracker)
- **Popularity:** 5,224 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “CoTracker is a fast transformer-based model that can track any point in a video.” [source](https://github.com/facebookresearch/co-tracker)
- **Discussions that name it:** [1](https://github.com/facebookresearch/co-tracker/issues/37) · [2](https://github.com/facebookresearch/co-tracker/issues/51) · [3](https://github.com/facebookresearch/co-tracker/issues/3)

### Frame differencing and running-average background

**classical-method** · by Textbook methods · needs about 50 MB of memory (estimate) · runs on cpu, phone, mcu, browser · licence: Free (public methods) · released unknown · maintained

- **What it does:** Compare the current frame to the previous one or to an exponentially averaged background, threshold the difference and group changed pixels into boxes; the basis of most DIY and NVR motion detectors.
- **Good at:** Near-zero cost, works on microcontrollers and in browsers, easy to explain and tune.
- **Weak at:** Brightness changes, rain, insects, IR switching and wind all trigger it; no object understanding.
- **What people say:** A Hacker News reader of a Raspberry Pi multi-camera motion post noted most people expect to just install the motion daemon rather than hand-roll Python, and another said power draw, not code, was the surprising problem with several USB cameras.
- **Links:** [Home](https://docs.frigate.video/configuration/motion_detection)
- **Discussion:** [1](https://news.ycombinator.com/item?id=10924817)

### Frigate

**tool-app** · by Blake Blackshear and community · needs about 4 GB of memory (estimate) · runs on cpu, nvidia, amd, npu · licence: MIT · released 2019-01 · active

- **What it does:** A self-hosted NVR whose motion detection is a first-pass filter: changed regions (threshold, minimum contour area, lightning recalibration, motion masks) are cropped and sent to an object detector on a Coral, GPU or CPU.
- **Good at:** Tight Home Assistant integration, hardware-accelerated detection options, very active (0.18.3 on 2026-11-19), good motion-tuning UI.
- **Weak at:** Overly sensitive motion raises CPU load and false positives; docs warn masks are for non-target motion, not for hiding objects.
- **What people say:** In a November 2026 discussion a user ran a second 640 model beside a Coral and found frequent disagreements; maintainers answered that a second model makes it harder to know what to trust and that tracking low-scoring objects for review is planned.
- **Links:** [Repo](https://github.com/blakeblackshear/frigate) · [Home](https://docs.frigate.video/configuration/motion_detection)
- **Discussion:** [1](https://github.com/blakeblackshear/frigate/discussions/24941)
- **Popularity:** 38,170 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “A complete and local NVR designed for Home Assistant with AI object detection.” [source](https://github.com/blakeblackshear/frigate)
- **Discussions that name it:** [1](https://github.com/blakeblackshear/frigate/issues/8470) · [2](https://github.com/blakeblackshear/frigate/issues/2030)

### Kerberos Agent (kerberos.io)

**tool-app** · by Kerberos.io · needs about 0.2 GB of memory (estimate) · runs on cpu, phone · licence: MIT · released 2020 · active

- **What it does:** Lightweight camera recorder with pixel-change motion detection, polygon regions, pre/post recording and webhooks; runs on Raspberry Pi to Kubernetes.
- **Good at:** Very low resource use on ARM; commercial use allowed since v3.
- **Weak at:** Simple pixel-threshold motion, no object classes on its own.
- **What people say:** One user found it quick to get the Docker image running, but could not connect to Kerberos Hub from Docker Compose and got the error 'Something went wrong while verifying Kerberos Hub' after buying a plan.
- **Links:** [Repo](https://github.com/kerberos-io/agent)
- **Discussion:** [1](https://github.com/kerberos-io/agent/issues/101)
- **Popularity:** 1,135 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/kerberos-io/agent/issues/62) · [2](https://github.com/kerberos-io/agent/issues/145)

### Lucas-Kanade and Farneback optical flow (OpenCV)

**classical-method** · by OpenCV (Lucas and Kanade; Farneback) · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, mcu · licence: Apache-2.0 (OpenCV) · released 1981 · maintained

- **What it does:** Sparse (pyramidal Lucas-Kanade tracking of corners) and dense (Farneback polynomial expansion) estimates of how pixels move between two frames.
- **Good at:** CPU-only motion vectors for tracking, stabilisation and speed estimation.
- **Weak at:** Breaks under large motion, occlusion and textureless areas where learned flow does better.
- **What people say:** One commenter on the OpenCV 5 thread asked whether it can detect the speed of a car from video, a typical use motion vectors get pulled into.
- **Links:** [Repo](https://github.com/opencv/opencv)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48421858)
- **Popularity:** 91,819 GitHub stars · licence on record: Apache-2.0

### MEMFOF

**neural-model** · by MSU Video Group · 75.8M params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: BSD-3-Clause · released 2025-06 · active

- **What it does:** A memory-efficient optical-flow network designed for Full HD video, with checkpoints trained for real-world footage.
- **Good at:** Keeps VRAM low for high-resolution flow, permissive licence, one of the most downloaded flow models on the Hub.
- **Weak at:** Needs a GPU; newer and less battle-tested.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/egorchistov/optical-flow-MEMFOF-Tartan-T-TSKH) · [Paper](https://arxiv.org/abs/2506.23151)
- **Family** (as declared on Hugging Face): fine-tuned from [egorchistov/optical-flow-MEMFOF-Tartan-T](https://huggingface.co/egorchistov/optical-flow-MEMFOF-Tartan-T)
- **Popularity:** 7 Hugging Face likes · 9,748 recent downloads · licence on record: bsd-3-clause

### Moonfire NVR

**tool-app** · by Scott Lamb · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: GPL-3.0-or-later · released 2016 · maintained

- **What it does:** Network video recorder that stores H.264 RTSP streams without re-encoding; no motion detection yet.
- **Good at:** Very low CPU: six 1080p30 streams on a Raspberry Pi 2.
- **Weak at:** No motion or object detection; basic web UI.
- **What people say:** Described as an NVR that, like Frigate, records directly from each camera's RTSP stream, in contrast to Ubiquiti's approach.
- **Links:** [Repo](https://github.com/scottlamb/moonfire-nvr)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47311830)
- **Popularity:** 1,780 GitHub stars
- **Discussions that name it:** [1](https://github.com/scottlamb/moonfire-nvr/issues/84) · [2](https://github.com/scottlamb/moonfire-nvr/issues/218)

### Motion (the motion daemon)

**tool-app** · by Motion-Project · needs about 0.1 GB of memory (estimate) · runs on cpu, phone · licence: GPL-3.0 · released 2014 · maintained

- **What it does:** A long-running Linux daemon that watches camera streams, detects motion by pixel difference with thresholds and smart masks, and records images, video and events.
- **Good at:** Runs on a Raspberry Pi, supports many USB and network cameras, scriptable events, the engine under motionEye.
- **Weak at:** Config tuning is fiddly and users often fight false triggers; release cadence is slow (4.7.1 in September 2025).
- **What people say:** A GitHub issue shows a user setting minimum_motion_frames to 30 yet still seeing every small change recorded, and maintainers asking for the full config, reflecting how hard the threshold parameters are to reason about.
- **Links:** [Repo](https://github.com/Motion-Project/motion) · [Home](https://motion-project.github.io/)
- **Discussion:** [1](https://github.com/Motion-Project/motion/issues/293)
- **Popularity:** 4,070 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/Motion-Project/motion/issues/1434) · [2](https://github.com/Motion-Project/motion/issues/968) · [3](https://github.com/Motion-Project/motion/issues/124)

### motionEye

**tool-app** · by motionEye community (originally Calin Crisan) · needs about 0.2 GB of memory (estimate) · runs on cpu, phone · licence: GPL-3.0 · released 2015 · maintained

- **What it does:** A web front end for the Motion daemon that adds camera setup, live view, recordings and notifications.
- **Good at:** Easiest browser-based setup for Pi cameras and IP cameras, low resource use.
- **Weak at:** Development stalled and was restarted by a community organisation in 2022; newer Pi camera stacks needed fixes.
- **What people say:** A long GitHub issue from March 2022 lays out the plan to continue after the original maintainer stepped away, starting with Python 3 support and then Docker and OS images.
- **Links:** [Repo](https://github.com/motioneye-project/motioneye)
- **Discussion:** [1](https://github.com/motioneye-project/motioneye/issues/2307)
- **Popularity:** 4,740 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44801474) · [2](https://news.ycombinator.com/item?id=39356364) · [3](https://news.ycombinator.com/item?id=36737455) · [4](https://news.ycombinator.com/item?id=36570182)

### OpenCV bgsegm (MOG, GMG, CNT, GSOC, LSBP)

**classical-method** · by OpenCV contrib contributors · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 (opencv_contrib) · released 2012 · maintained

- **What it does:** Extra background-subtraction classes: MOG (original Gaussian mixture), GMG (Bayesian estimation), CNT (counting-based, designed to be fast on low-end hardware), GSOC (a Summer of Code design) and LSBP (local SVD binary pattern descriptors).
- **Good at:** Alternatives to try when MOG2 fails; CNT is explicitly tuned for weak hardware.
- **Weak at:** Contrib-only, sparse documentation, results vary by scene.
- **Research note (no link, unverified):** The header file itself describes CNT as fast on low-end hardware and GSOC as a non-paper algorithm that performs well on a public change-detection dataset.
- **Links:** [Repo](https://github.com/opencv/opencv_contrib)
- **Popularity:** 10,247 GitHub stars · licence on record: Apache-2.0

### OpenCV MOG2 and KNN background subtractors

**classical-method** · by OpenCV (Zivkovic's adaptive Gaussian mixture; K-nearest-neighbours) · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: Apache-2.0 (in OpenCV video module) · released 2006 · active

- **What it does:** Per-pixel adaptive background models that mark pixels as foreground when they differ from recent history; MOG2 can also flag shadows, both have tunable history length and variance threshold.
- **Good at:** The default, one-line background subtraction for fixed cameras with stable lighting; very low CPU cost.
- **Weak at:** Fooled by lighting changes, moving trees, water and camera shake; shadow labelling is imperfect. GitHub issues show quirks such as the model still updating with a learning rate of zero.
- **What people say:** A GitHub issue notes the background model can still be updated even with learning rate 0, and another requests an optional foreground input mask so known motion areas can be excluded, both typical tuning pain points.
- **Links:** [Repo](https://github.com/opencv/opencv)
- **Discussion:** [1](https://github.com/opencv/opencv/issues/10077) · [2](https://github.com/opencv/opencv/issues/26476)
- **Popularity:** 91,819 GitHub stars · licence on record: Apache-2.0

### RAFT and SEA-RAFT

**neural-model** · by Princeton Vision and Learning Lab · about 5M (RAFT); similar order for SEA-RAFT params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: BSD-3-Clause · released 2020-03 · maintained

- **What it does:** Recurrent all-pairs optical-flow networks; SEA-RAFT (ECCV 2024 oral) is a simpler, more efficient redesign.
- **Good at:** Dense, accurate flow on hard motion; widely used as a flow backbone and exported to ONNX for OpenCV and mobile.
- **Weak at:** Full-HD frames need a GPU; flow is not itself object detection.
- **What people say:** The SEA-RAFT GitHub issues show people praising it as excellent work and trying to build on it: one team is porting it to Apple's MLX for on-device inference on Apple Silicon, and others ask about ONNX export, training infrastructure, and augmentation options. Complaints are mostly practical, such as the custom inference script failing on Windows and unclear licensing for the separately hosted checkpoints.
- **Links:** [Repo](https://github.com/princeton-vl/SEA-RAFT)
- **Discussion:** [1](https://github.com/princeton-vl/SEA-RAFT/issues/31) · [2](https://github.com/princeton-vl/SEA-RAFT/issues/6) · [3](https://github.com/princeton-vl/SEA-RAFT/issues/8) · [4](https://github.com/princeton-vl/SEA-RAFT/issues/26) · [5](https://github.com/princeton-vl/SEA-RAFT/issues/17)
- **Popularity:** 727 GitHub stars · licence on record: BSD-3-Clause

### ViBe

**classical-method** · by University of Liege (Barnich and Van Droogenbroeck) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Patented (EP2015252, US 8009918 B2, JP 4699564 B2); source offered for download, terms not stated on the authors' page · released 2009 · maintained

- **What it does:** A random-sample background model: each pixel keeps a small set of past values and new pixels are compared to it, with random replacement and neighbour propagation; included in BGSLibrary.
- **Good at:** Fast, memory-light and simple, with good behaviour on many fixed-camera scenes.
- **Weak at:** Patent and unclear licence for commercial use.
- **Research note (no link, unverified):** The authors' page states ViBe is covered by several patents and is used in a digital camera and other applications.
- **Links:** [Home](https://www.telecom.uliege.be/research/vibe/)

### Viseron

**tool-app** · by Viseron contributors (roflcoopter) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, npu · licence: MIT · released 2020-08 · active

- **What it does:** A self-hosted, local-only NVR with motion detection, object detection, face and plate recognition and manual recordings, configurable per camera.
- **Good at:** Lightweight local pipeline with pluggable detectors including EdgeTPU, and an actively changing UI.
- **Weak at:** Smaller community than Frigate; users report high CPU and database load in some setups.
- **What people say:** A 2026 discussion titled 'High CPU' shows users watching resource use, and long-running issues cover Jetson Nano and EdgeTPU support.
- **Links:** [Repo](https://github.com/roflcoopter/viseron)
- **Discussion:** [1](https://github.com/roflcoopter/viseron/discussions/1380)
- **Popularity:** 3,749 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Self-hosted, local only NVR and AI Computer Vision software.” [source](https://github.com/roflcoopter/viseron)
- **When to use it, from the project's page** (picked by a model, not rewritten): “With features such as object detection, motion detection, face recognition and more, it gives you the power to keep an eye on your home, office or any other place you want to monitor.” [source](https://github.com/roflcoopter/viseron)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41778011) · [2](https://news.ycombinator.com/item?id=34408242) · [3](https://github.com/roflcoopter/viseron/pull/306)

### ZoneMinder

**tool-app** · by ZoneMinder community · needs about 2 GB of memory (estimate) · runs on cpu · licence: GPL-2.0 · released 2013 · active

- **What it does:** The veteran open-source CCTV system for Linux with zone-based motion detection, event recording and ONVIF integration.
- **Good at:** Many cameras, fine-grained detection zones, long track record.
- **Weak at:** Zone types are confusing and the stack is older; modern object detection is bolted on through add-ons.
- **What people say:** A long-standing issue says the Preclusive and Inclusive zone types need to be reworked, showing the zone logic is a known source of confusion.
- **Links:** [Repo](https://github.com/ZoneMinder/zoneminder)
- **Discussion:** [1](https://github.com/ZoneMinder/zoneminder/issues/2363)
- **Popularity:** 6,007 GitHub stars · licence on record: GPL-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “ZoneMinder is an integrated set of applications which provide a complete surveillance solution allowing capture, analysis, recording and monitoring of any CCTV or security cameras attached to a Linux based machine.” [source](https://github.com/ZoneMinder/zoneminder)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9443711) · [2](https://news.ycombinator.com/item?id=906629) · [3](https://news.ycombinator.com/item?id=8649067) · [4](https://news.ycombinator.com/item?id=8353555)

### FgSegNet_v2 (neural background subtraction)

**neural-model** · by Long Ang Lim and Hacer Yalim Keles · small CNN params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: See repository licence file · released 2018 · stale

- **What it does:** A multi-scale CNN that segments moving foreground in fixed-camera videos from a few labelled frames per scene.
- **Good at:** Higher quality than mixture models on its research benchmark videos when trained per scene.
- **Weak at:** Needs labelled frames per camera, no code since 2020, not generalisable, so rarely used outside research.
- **Research note (no link, unverified):** Practitioner tools in this area (Frigate, Viseron) rely on classical motion plus object detection instead.
- **Links:** [Repo](https://github.com/lim-anggun/FgSegNet_v2)
- **Popularity:** 154 GitHub stars

### NeuFlow v2

**neural-model** · by Neufield Robotics · small (edge-oriented) params · needs about 1 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-06 · stale

- **What it does:** A compact optical-flow network aimed at edge devices and embedded GPUs.
- **Good at:** Small and permissively licensed, built for limited hardware.
- **Weak at:** No code push since September 2024; fewer pretrained options.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/neufieldrobotics/NeuFlow_v2)
- **Popularity:** 224 GitHub stars · licence on record: Apache-2.0

### SuBSENSE, PAWCS and LOBSTER

**classical-method** · by Pierre-Luc St-Charles et al. (Universite Laval) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: Free in BGSLibrary (MIT); original code under the authors' terms · released 2014 · stale

- **What it does:** Pixel-level change detectors that combine colour and local binary similarity patterns with self-adjusting thresholds; strong pre-deep-learning references for tough scenes.
- **Good at:** Handle illumination change and camouflage better than basic mixture models, available in BGSLibrary for OpenCV 4.
- **Weak at:** Heavier on CPU than MOG2 and no longer developed.
- **What people say:** One Stack Overflow question asks how to feed a six-channel image, made from a frame and its SuBSENSE background, into a Keras CNN, after OpenCV could not save such an image.
- **Links:** [Repo](https://github.com/andrewssobral/bgslibrary)
- **Discussion:** [1](https://stackoverflow.com/questions/60425531)
- **Popularity:** 2,279 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “The BGSLibrary (Background Subtraction Library) is a comprehensive C++ framework designed for background subtraction in computer vision applications, particularly for detecting moving objects in video streams.” [source](https://github.com/andrewssobral/bgslibrary)
- **Discussions that name it:** [1](https://github.com/andrewssobral/bgslibrary/issues/181) · [2](https://github.com/andrewssobral/bgslibrary/issues/44) · [3](https://github.com/andrewssobral/bgslibrary/issues/104) · [4](https://github.com/andrewssobral/bgslibrary/issues/72) · [5](https://github.com/andrewssobral/bgslibrary/issues/39)

## Where to watch

- github.com/blakeblackshear/frigate discussions
- github.com/roflcoopter/viseron
- github.com/andrewssobral/bgslibrary
- github.com/opencv/opencv_contrib
- r/homeassistant
- r/selfhosted
- r/computervision
- Home Assistant community forum
