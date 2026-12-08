# Video object segmentation and promptable tracking

*Family: [Vision](README.md) · 10 entries · maturity: moving-fast · researched 2026-12-02*

Follows one or more objects through a video, producing a mask for each frame from a click, box or first-frame mask (or, for newer models, a text concept).

**Uses:** rotoscoping and video editing; dataset annotation of video; sports and robotics tracking; AR on mobile; surveillance and wildlife footage analysis

## State of play

Meta's SAM 2 (2024) made promptable video segmentation the default; SAM 2.1 tiny, small, base-plus and large run on consumer GPUs, and users report real-time speeds for the small models and under 2 GB VRAM for video with the large one. SAM 3 and 3.1 (gated, SAM License) add text and concept prompts. Efficiency forks target phones and edge devices: EdgeTAM (14M parameters) and EfficientTAM. Training-free improvements such as SAMURAI add motion-aware memory. Older memory-based trackers Cutie and XMem remain popular for semi-supervised VOS, and Track-Anything and SAM-Track wrap them in GUIs. Long videos, occlusions and re-identification after disappearance are open problems; memory use during loading and long clips is the most common complaint.

## What's still missing

No small open model that handles hours-long video with robust re-identification after long occlusions; streaming, low-latency SAM 3 class models are still requested. Ready ONNX or TensorRT builds of SAM 3 are missing.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Cutie](#cutie) | neural-model | 1 GB | ≤16 GB | nvidia | MIT | maintained |
| [EdgeTAM](#edgetam) | neural-model | 0.5 GB | ≤16 GB | phone, apple, nvidia, cpu | Apache-2.0 | active |
| [EfficientTAM](#efficienttam) | neural-model | 0.5 GB | ≤16 GB | phone, nvidia, cpu | Apache-2.0 | maintained |
| [SAM 2 / SAM 2.1](#sam-2--sam-21) | neural-model | 2 GB | ≤16 GB | nvidia, apple, cpu, browser | Apache-2.0 | active |
| [SAM 3 / SAM 3.1](#sam-3--sam-31) | neural-model | 4 GB | ≤16 GB | nvidia | SAM License (gated on Hugging Face) | active |
| [SAMURAI](#samurai) | neural-model | 2 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [segment-anything-2 real-time](#segment-anything-2-real-time) | library | 2 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [Track-Anything and Segment-and-Track-Anything](#track-anything-and-segment-and-track-anything) | tool-app | 6 GB | ≤16 GB | nvidia | MIT (Track-Anything); AGPL-3.0 (SAM-Track) | maintained |
| [DEVA (Tracking Anything with Decoupled Video Segmentation)](#deva-tracking-anything-with-decoupled-video-segmentation) | neural-model | 8 GB | ≤16 GB | nvidia | custom licence in repo (not auto-detected; check LICENSE) | stale |
| [XMem](#xmem) | neural-model | 2 GB | ≤16 GB | nvidia | MIT | superseded |

## Entries

### Cutie

**neural-model** · by UIUC (Ho Kei Cheng) · about 35M params · needs about 1 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2023-10 · maintained

- **What it does:** CVPR 2024 highlight semi-supervised video object segmentation with an object-level memory reading; ships an interactive demo and video-editing recipes.
- **Good at:** Robust multi-object tracking from a first-frame mask with a small, fast model.
- **Weak at:** Needs an initial mask (not clicks) unless paired with SAM; last push 2024-11.
- **What people say:** Issues are about torch.compile and AMP speedups and getting the interactive demo running.
- **Links:** [Repo](https://github.com/hkchengrex/Cutie)
- **Discussion:** [1](https://github.com/hkchengrex/Cutie/issues/56)
- **Popularity:** 1,137 GitHub stars · licence on record: MIT

### EdgeTAM

**neural-model** · by Meta Reality Labs · 14M params · needs about 0.5 GB of memory (estimate) · runs on phone, apple, nvidia, cpu · licence: Apache-2.0 · released 2025-04 · active

- **What it does:** CVPR 2025 on-device Track Anything model: a SAM 2 style tracker with a compact memory mechanism so it runs on phones; 60 MB checkpoint with transformers, ONNX, CoreML and ExecuTorch ports.
- **Good at:** Mobile and edge deployment of promptable video segmentation with a very small file.
- **Weak at:** Lower mask quality than SAM 2 large; not every resolution works; one benchmarker found EfficientTAM faster.
- **What people say:** Community contributors ported it to CoreML and ExecuTorch; a user testing both found EfficientTAM reached better frame rates.
- **Links:** [Hugging Face](https://huggingface.co/yonigozlan/EdgeTAM-hf) · [Repo](https://github.com/facebookresearch/EdgeTAM)
- **Discussion:** [1](https://github.com/facebookresearch/EdgeTAM/issues/6) · [2](https://github.com/facebookresearch/EdgeTAM/issues/14)
- **Popularity:** 1,028 GitHub stars · 72 Hugging Face likes · 7,052 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “EdgeTAM is an on-device executable variant of the SAM 2 for promptable segmentation and tracking in videos.” “EdgeTAM's key strength is its ability to track objects across video frames.” [source](https://huggingface.co/yonigozlan/EdgeTAM-hf)

### EfficientTAM

**neural-model** · by Meta (Xiong et al.) · small (ViT-Tiny and Small encoders) params · needs about 0.5 GB of memory (estimate) · runs on phone, nvidia, cpu · licence: Apache-2.0 · released 2024-12 · maintained

- **What it does:** Efficient Track Anything: SAM 2 style video segmentation with plain lightweight ViT encoders and efficient memory cross-attention.
- **Good at:** Fast frame rate on modest GPUs and phones.
- **Weak at:** Last code push 2025-01; fewer ports than EdgeTAM.
- **What people say:** A user comparison reported better FPS than EdgeTAM.
- **Links:** [Hugging Face](https://huggingface.co/yunyangx/efficient-track-anything) · [Repo](https://github.com/yformer/EfficientTAM)
- **Discussion:** [1](https://github.com/facebookresearch/EdgeTAM/issues/6)
- **Popularity:** 845 GitHub stars · 11 Hugging Face likes · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42369791)

### SAM 2 / SAM 2.1

**neural-model** · by Meta (FAIR) · 39M (tiny) to about 224M (large) params · needs about 2 GB of memory (estimate) · runs on nvidia, apple, cpu, browser · licence: Apache-2.0 · released 2024-07 · active

- **What it does:** Promptable image and video segmentation with a streaming memory: click or box an object on one frame and it tracks across the video. SAM 2.1 hiera tiny, small, base-plus and large checkpoints.
- **Good at:** General objects without training; interactive correction; the large model is reported to use under 2 GB of VRAM for video; tiny and small models run in real time on a good GPU.
- **Weak at:** Frame preloading and long videos strain memory; masks can drift after long occlusions; real-time use needs the community camera predictor.
- **What people say:** Practitioners say tiny and small run above 25 fps on an A100 with flash-attention, and that a two-hour 720p video is feasible on a 4090 if processed in chunks but slow and error-prone.
- **Links:** [Hugging Face](https://huggingface.co/facebook/sam2.1-hiera-tiny) · [Repo](https://github.com/facebookresearch/sam2)
- **Discussion:** [1](https://github.com/facebookresearch/sam2/issues/90) · [2](https://github.com/facebookresearch/sam2/issues/264)
- **Popularity:** 20,276 GitHub stars · 31 Hugging Face likes · 162,788 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41105030)

### SAM 3 / SAM 3.1

**neural-model** · by Meta · 0.86B params · needs about 4 GB of memory (estimate) · runs on nvidia · licence: SAM License (gated on Hugging Face) · released 2025-11 · active

- **What it does:** Segments and tracks all instances of a concept given by a short text phrase or exemplar image, in images and video; 3.1 adds a multiplex checkpoint.
- **Good at:** Open-vocabulary segmentation plus tracking in one model; very high adoption (over a million downloads of sam3).
- **Weak at:** Gated licence; no official ONNX or TensorRT export yet, and a streaming version is requested by users.
- **What people say:** Users note there is no official ONNX or TensorRT export, so edge deployment needs their own conversion work. Others ask how to fine-tune it on their own image and video datasets, and one asks whether a concept learned from a box in one image can transfer to another for few-shot segmentation.
- **Links:** [Hugging Face](https://huggingface.co/facebook/sam3) · [Repo](https://github.com/facebookresearch/sam3)
- **Family** (as declared on Hugging Face): others here built on it: [SAM3-CPU and ONNX/MLX/GGUF ports of SAM 3](../vision/promptable-segmentation-cut-out-by-click-or-text.md#sam3-cpu-and-onnxmlxgguf-ports-of-sam-3)
- **Discussion:** [1](https://github.com/facebookresearch/sam3/issues/224) · [2](https://github.com/facebookresearch/sam3/issues/163) · [3](https://github.com/facebookresearch/sam3/issues/317)
- **Popularity:** 12,449 GitHub stars · 7,706 Hugging Face likes · 1,595,408 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “SAM 3 is a unified foundation model for promptable segmentation in images and videos.” “SAM 3 consists of a detector and a tracker that share a vision encoder.” [source](https://github.com/facebookresearch/sam3)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50556557) · [2](https://news.ycombinator.com/item?id=48997142) · [3](https://news.ycombinator.com/item?id=50558807)

### SAMURAI

**neural-model** · by University of Washington (Yang et al.) · uses SAM 2 weights params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-11 · maintained

- **What it does:** Training-free visual tracker that adds a Kalman-filter motion model and motion-aware memory selection to SAM 2, improving tracking in crowded or similar-looking scenes.
- **Good at:** Zero-shot single-object tracking when objects occlude or look alike.
- **Weak at:** The demo can run out of memory even on 96 GB RAM unless video and state are offloaded to CPU; single-object focus.
- **What people say:** An out-of-memory report on a 24 GB GPU was resolved by enabling offload to CPU; users also ask how to track multiple objects.
- **Links:** [Repo](https://github.com/yangchris11/samurai)
- **Discussion:** [1](https://github.com/yangchris11/samurai/issues/105)
- **Popularity:** 7,128 GitHub stars · licence on record: Apache-2.0

### segment-anything-2 real-time

**library** · by Gy920 (community) · uses SAM 2.1 weights params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-08 · maintained

- **What it does:** Fork of SAM 2 that adds a camera predictor so tracking runs on a live video stream with box prompts.
- **Good at:** Webcam and live-feed segmentation.
- **Weak at:** Follows upstream SAM 2 only loosely; last push 2025-06.
- **What people say:** Linked from SAM 2 issue threads as the answer to real-time requests.
- **Links:** [Repo](https://github.com/Gy920/segment-anything-2-real-time)
- **Discussion:** [1](https://github.com/facebookresearch/sam2/issues/90)
- **Popularity:** 604 GitHub stars · licence on record: Apache-2.0

### Track-Anything and Segment-and-Track-Anything

**tool-app** · by Gao et al. (Track-Anything); z-x-yang (SAM-Track) · SAM plus XMem / DeAOT params · needs about 6 GB of memory (estimate) · runs on nvidia · licence: MIT (Track-Anything); AGPL-3.0 (SAM-Track) · released 2023 · maintained

- **What it does:** Interactive GUI tools that combine SAM clicks with a video tracker so non-programmers can segment and track objects in a video.
- **Good at:** Ready-made UI for rotoscoping and video editing prototypes.
- **Weak at:** Based on pre-SAM 2 trackers; SAM-Track is AGPL.
- **Research note (no link, unverified):** Large GitHub followings (over seven thousand and three thousand stars) but newer users go straight to SAM 2 tooling.
- **Links:** [Repo](https://github.com/gaomingqi/Track-Anything)
- **Popularity:** 7,012 GitHub stars · licence on record: MIT

### DEVA (Tracking Anything with Decoupled Video Segmentation)

**neural-model** · by UIUC (Ho Kei Cheng) · uses per-frame segmenter plus propagation params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: custom licence in repo (not auto-detected; check LICENSE) · released 2023-08 · stale

- **What it does:** ICCV 2023 text-prompted open-vocabulary video segmentation that decouples image segmentation from temporal propagation.
- **Good at:** Open-vocabulary video segmentation with no video training.
- **Weak at:** Superseded by SAM 3 for text-prompted tracking; licence unclear.
- **Research note (no link, unverified):** Mostly cited as the pre-SAM 2 open-vocabulary approach.
- **Links:** [Repo](https://github.com/hkchengrex/Tracking-Anything-with-DEVA)
- **Popularity:** 1,526 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “We develop a decoupled video segmentation approach (DEVA), composed of task-specific image-level segmentation and class/task-agnostic bi-directional temporal propagation.” [source](https://github.com/hkchengrex/Tracking-Anything-with-DEVA)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “On closed-set data, DEVA most likely does not work as well as end-to-end approaches.” [source](https://github.com/hkchengrex/Tracking-Anything-with-DEVA)

### XMem

**neural-model** · by UIUC (Ho Kei Cheng) · about 62M params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2022 · superseded

- **What it does:** ECCV 2022 long-term video object segmentation with an Atkinson-Shiffrin style memory that handles videos far longer than earlier trackers.
- **Good at:** Long videos with limited GPU memory.
- **Weak at:** Superseded by Cutie and SAM 2; no recent development.
- **Research note (no link, unverified):** Still embedded in many tools (Track-Anything) as the tracker.
- **Links:** [Repo](https://github.com/hkchengrex/XMem)
- **Popularity:** 1,998 GitHub stars · licence on record: MIT

## Where to watch

- facebookresearch/sam2, sam3 and EdgeTAM on GitHub
- Hugging Face onnx-community and transformers ports of SAM 2 and EdgeTAM
- hkchengrex on GitHub
- r/computervision and r/StableDiffusion (ComfyUI SAM nodes)
- Roboflow and Ultralytics SAM integrations
