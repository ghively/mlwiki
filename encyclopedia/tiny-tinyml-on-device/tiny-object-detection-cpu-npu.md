# Tiny object detection (CPU/NPU)

*Family: [Tiny, TinyML & on-device](README.md) · 16 entries · maturity: moving-fast · researched 2026-12-02*

Finds and labels objects with boxes in images or video using small detectors that run on CPUs, phone NPUs, Raspberry Pi, microcontrollers with NPUs or a laptop without a GPU.

**Uses:** smart cameras and NVRs; robots and drones with a small compute budget; phone and browser apps; industrial inspection and counting on edge boxes; microcontroller vision with a vendor NPU

## State of play

Ultralytics YOLO dominates mindshare: YOLO26 (2.4M-parameter nano, NMS-free, exports to LiteRT, ONNX, OpenVINO, TensorRT, CoreML) follows YOLO11 and YOLOv8, but all are AGPL-3.0 unless you buy an enterprise licence, which pushes cautious builders to Apache-licensed alternatives. RF-DETR (Roboflow) brought real-time DETR-style detectors to nano size, with Nano to Large under Apache-2.0 and the tiniest and biggest sizes under a platform licence. The older permissive lightweight line (YOLOX-Nano at about 0.9M parameters, NanoDet-Plus at 1-5 MB, PP-PicoDet, SSD-MobileNet and EfficientDet-Lite) is stable but largely unmaintained: YOLOX and NanoDet last updated in early 2023. For microcontrollers, Espressif's ESPDet-Pico (about 0.36M parameters) and NXP's int8 NanoDet-m for i.MX RT parts show the pattern of single-vendor ports. Open-vocabulary tiny detection (YOLOE-26) is new. Open problems: AGPL friction, NPU operator gaps (users report LiteRT models falling back to GPU on MediaTek NPUs and accuracy drops on IMX500 export) and the lack of an Apache nano detector with modern training. Second-pass additions: permissively licensed DETR-family nano and small models (D-FINE, DEIMv2, RT-DETRv2) are now the main Apache-licensed alternative to AGPL YOLO; Florence-2 and OWLv2 cover prompt-driven and open-vocabulary detection when a fixed class list is not enough.

## What's still missing

An Apache-2.0 nano detector with 2025-class training and NMS-free output that also compiles cleanly for MCU NPUs; the strongest nanos are AGPL and the permissive ones (YOLOX, NanoDet) have not been updated since 2023.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [D-FINE (nano / small)](#d-fine-nano--small) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [DEIMv2 (nano and up)](#deimv2-nano-and-up) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia | Licence not detected by GitHub; check the repository before commercial use | active |
| [ESPDet-Pico (ESP-Detection)](#espdet-pico-esp-detection) | neural-model | 2 MB | ≤16 GB | mcu | AGPL-3.0 (ESP-Detection); ESP-DL runtime MIT | maintained |
| [Florence-2 base](#florence-2-base) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple, browser | MIT | maintained |
| [NanoDet-m (NXP int8 for i.MX RT / NPU)](#nanodet-m-nxp-int8-for-imx-rt--npu) | neural-model | 0 MB | ≤16 GB | mcu, npu | MIT | active |
| [OpenCV Zoo (YuNet, NanoDet, YOLOX, palm and hand-pose)](#opencv-zoo-yunet-nanodet-yolox-palm-and-hand-pose) | library | 50 MB | ≤16 GB | cpu, phone, npu | Apache-2.0 repository; each model keeps its own licence | maintained |
| [OWLv2 base](#owlv2-base) | neural-model | 0.7 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [PP-PicoDet](#pp-picodet) | neural-model | 20 MB | ≤16 GB | cpu, phone, npu | Apache-2.0 | maintained |
| [Qualcomm AI Hub model zoo](#qualcomm-ai-hub-model-zoo) | library | 50 MB | ≤16 GB | phone, npu, cpu | Varies per model (e.g. BSD-3-Clause for MobileNet builds, AGPL-3.0 for YOLO builds, other for Whisper); check each card | active |
| [RF-DETR (Atto to Large)](#rf-detr-atto-to-large) | neural-model | 0.2 GB | ≤16 GB | nvidia, cpu, apple, phone | Apache-2.0 for Nano, Small, Medium, Large and the segmentation/keypoint models; PML 1.0 (platform licence) for Atto, Femto, Pico, XLarge and 2XLarge | active |
| [RT-DETRv2 (R18)](#rt-detrv2-r18) | neural-model | 0.2 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 | maintained |
| [Ultralytics YOLO26 (n/s)](#ultralytics-yolo26-ns) | neural-model | 50 MB | ≤16 GB | cpu, nvidia, apple, phone, browser, npu | AGPL-3.0 (commercial Enterprise licence available) | active |
| [EfficientDet-Lite / SSD-MobileNet (TensorFlow Lite)](#efficientdet-lite--ssd-mobilenet-tensorflow-lite) | neural-model | 20 MB | ≤16 GB | cpu, phone, npu, mcu | Apache-2.0 | superseded |
| [NanoDet / NanoDet-Plus](#nanodet--nanodet-plus) | neural-model | 10 MB | ≤16 GB | cpu, phone, npu, mcu | Apache-2.0 | stale |
| [Ultralytics YOLO11 / YOLOv8 nano](#ultralytics-yolo11--yolov8-nano) | neural-model | 50 MB | ≤16 GB | cpu, nvidia, apple, phone, browser, npu, mcu | AGPL-3.0 | superseded |
| [YOLOX-Nano / Tiny](#yolox-nano--tiny) | neural-model | 20 MB | ≤16 GB | cpu, phone, npu | Apache-2.0 | stale |

## Entries

### D-FINE (nano / small)

**neural-model** · by Peking University / USTC · 3.8M nano, 10.4M small (Hub counts) params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-08 · active

- **What it does:** A DETR-style real-time detector that refines box edges as probability distributions; nano and small sizes are supported in Hugging Face transformers and export to ONNX.
- **Good at:** NMS-free detection with a permissive licence, a real alternative to AGPL YOLO for small models.
- **Weak at:** Fewer deployment recipes than YOLO for NPUs and microcontrollers; 160+ open issues.
- **What people say:** Users ask about D-FINE's training setup: one GitHub issue asks why images are resized to a square instead of keeping aspect ratio with letterbox padding. One commenter suggests running the ONNX export in the browser with an npm ONNX runtime, and the author's D-FINE-seg extension adds segmentation over five sizes.
- **Links:** [Hugging Face](https://huggingface.co/ustc-community/dfine-nano-coco) · [Repo](https://github.com/Peterande/D-FINE)
- **Discussion:** [1](https://github.com/Peterande/D-FINE/issues/139) · [2](https://news.ycombinator.com/item?id=49086256) · [3](https://news.ycombinator.com/item?id=48984985)
- **Popularity:** 3,439 GitHub stars · 9 Hugging Face likes · 9,200 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “D-FINE, a powerful real-time object detector that achieves outstanding localization precision by redefining the bounding box regression task in DETR models.” [source](https://huggingface.co/ustc-community/dfine-nano-coco)
- **When to use it, from the project's page** (picked by a model, not rewritten): “D-FINE is ideal for real-time object detection in diverse applications such as autonomous driving, surveillance systems, robotics, and retail analytics.” [source](https://huggingface.co/ustc-community/dfine-nano-coco)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48643825)

### DEIMv2 (nano and up)

**neural-model** · by Intellindust AI Lab · 3.6M (HGNetv2 N) params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia · licence: Licence not detected by GitHub; check the repository before commercial use · released 2025-09 · active

- **What it does:** A real-time DETR family that pairs the DEIM training recipe with DINOv3-based backbones, with HGNetv2 nano variants down to about 3.6M parameters.
- **Good at:** Tiny NMS-free detectors from the same line as D-FINE with recent training improvements.
- **Weak at:** Licence is not clearly stated; young project with few deployment guides.
- **What people say:** Users training DEIMv2 on custom datasets report class-ID remapping questions, an NCCL timeout after changing the input size to 480, and a box-coordinate assertion. Export and deployment problems also come up: an ONNX export error, and a TensorRT build of the X model that detected nothing while the nano model worked.
- **Links:** [Hugging Face](https://huggingface.co/Intellindust/DEIMv2_HGNetv2_N_COCO) · [Repo](https://github.com/Intellindust-AI-Lab/DEIMv2)
- **Discussion:** [1](https://github.com/Intellindust-AI-Lab/DEIMv2/issues/64) · [2](https://github.com/Intellindust-AI-Lab/DEIMv2/issues/17) · [3](https://github.com/Intellindust-AI-Lab/DEIMv2/issues/53) · [4](https://github.com/Intellindust-AI-Lab/DEIMv2/issues/84) · [5](https://github.com/Intellindust-AI-Lab/DEIMv2/issues/47)
- **Popularity:** 2,122 GitHub stars · 2 Hugging Face likes · 2,169 recent downloads

### ESPDet-Pico (ESP-Detection)

**neural-model** · by Espressif · about 0.36M params · needs about 2 MB of memory (estimate) · runs on mcu · licence: AGPL-3.0 (ESP-Detection); ESP-DL runtime MIT · released 2025-04 · maintained

- **What it does:** A tiny YOLOv11-derived detector family for ESP32-S3 and ESP32-P4 with a one-script train, quantise and deploy flow through ESP-DL; ships cat and face models at several input sizes.
- **Good at:** The most turnkey way to train your own single-class detector and run it on a $10 ESP32 board.
- **Weak at:** AGPL training code; frame rates are single digits on ESP32-S3; the ESP-DL quantiser has open bugs (INT8 depthwise crashes on ESP32-S3, resize and calibration issues).
- **What people say:** ESP-DL's tracker shows intermittent illegal-instruction crashes in INT8 depthwise convolution on ESP32-S3, a half-pixel resize mismatch against Ultralytics letterboxing, and stale output from the int16 resize path.
- **Links:** [Repo](https://github.com/espressif/esp-detection) · [Home](https://github.com/espressif/esp-dl)
- **Discussion:** [1](https://github.com/espressif/esp-dl/issues)
- **Popularity:** 186 GitHub stars · licence on record: AGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “ESP-Detection is a lightweight and ESP-optimized project based on Ultralytics YOLOv11, designed for real-time object detection on ESP series chips.” [source](https://github.com/espressif/esp-detection)
- **When to use it, from the project's page** (picked by a model, not rewritten): “The project also includes example applications such as cat detection, dog detection, and pedestrian detection.” [source](https://github.com/espressif/esp-detection)

### Florence-2 base

**neural-model** · by Microsoft · 0.23B params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: MIT · released 2024-06 · maintained

- **What it does:** A prompt-driven vision model that does detection, captioning, OCR, grounding and segmentation with task tokens from one small checkpoint.
- **Good at:** One 230M model for many vision tasks, runs in the browser through transformers.js; MIT licence.
- **Weak at:** Boxes are less precise than a trained detector; large images need resizing; custom code needed in some versions.
- **What people say:** One commenter notes it is small enough to run in a browser, but says that size makes it not very capable.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/Florence-2-base)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47659383)
- **Popularity:** 421 Hugging Face likes · 21,332,930 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “Florence-2 is an advanced vision foundation model that uses a prompt-based approach to handle a wide range of vision and vision-language tasks.” [source](https://huggingface.co/microsoft/Florence-2-base)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Florence-2 can interpret simple text prompts to perform tasks like captioning, object detection, and segmentation.” [source](https://huggingface.co/microsoft/Florence-2-base)

### NanoDet-m (NXP int8 for i.MX RT / NPU)

**neural-model** · by NXP · about 0.4M (364 KB int8) params · needs about 0 MB of memory (estimate) · runs on mcu, npu · licence: MIT · released 2026-11 · active

- **What it does:** NanoDet-m-0.5x quantised to int8 and compiled for i.MX 8M Plus, i.MX 93, i.MX 95/952 and shipped as C byte arrays for i.MX RT1170 and RT700 on TensorFlow Lite Micro; 320x320 input and 80 COCO classes, modified to use only the coarsest output stride.
- **Good at:** A real COCO object detector that runs in a few hundred KB on a vendor MCU or NPU, with box decoding left to NumPy example code.
- **Weak at:** Medium-to-large objects only because of the single coarse stride; NMS and decode are not in the graph; NXP hardware only.
- **Research note (no link, unverified):** Very new on the Hub (about 180 downloads); no community thread found.
- **Links:** [Hugging Face](https://huggingface.co/nxp/nanodet-m-imx)
- **Popularity:** 194 recent downloads · licence on record: mit

### OpenCV Zoo (YuNet, NanoDet, YOLOX, palm and hand-pose)

**library** · by OpenCV · needs about 50 MB of memory (estimate) · runs on cpu, phone, npu · licence: Apache-2.0 repository; each model keeps its own licence · released 2021 · maintained

- **What it does:** A curated set of small ONNX vision models (face detection YuNet, NanoDet and YOLOX object detection, MediaPipe palm and hand pose) that run in plain OpenCV DNN; the project now hosts weights on the Hugging Face opencv organisation.
- **Good at:** Zero-dependency inference with known-good ONNX files and benchmark harnesses across ARM boards.
- **Weak at:** Per-model licences must be checked individually; limited model variety.
- **Research note (no link, unverified):** A frequently suggested starting point for 'no PyTorch' deployment on Raspberry Pi and similar boards.
- **Links:** [Repo](https://github.com/opencv/opencv_zoo)
- **Popularity:** 1,156 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43739794)

### OWLv2 base

**neural-model** · by Google · 0.15B params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2023-10 · maintained

- **What it does:** An open-vocabulary detector: you give it text queries or an example image and it finds matching objects.
- **Good at:** Find arbitrary objects without training a detector; used to auto-label data.
- **Weak at:** Slow compared to YOLO-nano; boxes and scores need tuning.
- **Research note (no link, unverified):** About 18k monthly downloads; widely used in labelling pipelines.
- **Links:** [Hugging Face](https://huggingface.co/google/owlv2-base-patch16)
- **Popularity:** 34 Hugging Face likes · 17,855 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The model uses CLIP as its multi-modal backbone, with a ViT-like Transformer to get visual features and a causal language model to get the text features.” “Open-vocabulary classification is enabled by replacing the fixed classification layer weights with the class-name embeddings obtained from the text model.” [source](https://huggingface.co/google/owlv2-base-patch16)
- **When to use it, from the project's page** (picked by a model, not rewritten): “OWLv2, like OWL-ViT, is a zero-shot text-conditioned object detection model that can be used to query an image with one or multiple text queries.” “One or multiple text queries per image can be used to perform zero-shot text-conditioned object detection.” [source](https://huggingface.co/google/owlv2-base-patch16)

### PP-PicoDet

**neural-model** · by Baidu PaddlePaddle · about 1M-4M class params · needs about 20 MB of memory (estimate) · runs on cpu, phone, npu · licence: Apache-2.0 · released 2021-11 · maintained

- **What it does:** A lightweight anchor-free detector series in PaddleDetection, tuned for mobile and embedded CPUs with Paddle Lite and ONNX deployment (benchmarked on Snapdragon-class phones); newer work has moved into PaddleX.
- **Good at:** Strong accuracy for very small models and a complete mobile deployment path, especially in the Chinese ecosystem.
- **Weak at:** Paddle toolchain friction outside Asia; project attention has moved to PaddleX.
- **What people say:** The release post pitches PP-PicoDet as an accurate, fast mobile detector with deployment paths for Paddle Inference, Paddle Lite, MNN, NCNN and OpenVINO. A Chinese-language issue reports that the C++ deployment guide no longer matches the current PaddleDetection version.
- **Links:** [Repo](https://github.com/PaddlePaddle/PaddleDetection)
- **Discussion:** [1](https://github.com/PaddlePaddle/PaddleDetection/issues/4420) · [2](https://github.com/PaddlePaddle/PaddleDetection/issues/569)
- **Popularity:** 14,503 GitHub stars · licence on record: Apache-2.0

### Qualcomm AI Hub model zoo

**library** · by Qualcomm · varies per model params · needs about 50 MB of memory (estimate) · runs on phone, npu, cpu · licence: Varies per model (e.g. BSD-3-Clause for MobileNet builds, AGPL-3.0 for YOLO builds, other for Whisper); check each card · released 2024-02 · active

- **What it does:** A catalogue of pre-compiled and quantised detectors, classifiers, hand and pose models and speech models for Snapdragon NPUs, hosted as cards on Hugging Face with export scripts.
- **Good at:** The quickest way to a working on-NPU model for Snapdragon phones and boards.
- **Weak at:** Licences vary and some inherit AGPL; runs best on Qualcomm silicon only.
- **Research note (no link, unverified):** Cards show tens to a few hundred downloads each, so it is a vendor channel more than a community one.
- **Links:** [Hugging Face](https://huggingface.co/qualcomm/YOLOv11-Detection) · [Home](https://huggingface.co/qualcomm)
- **Popularity:** 6 Hugging Face likes · 44 recent downloads · licence on record: agpl-3.0

### RF-DETR (Atto to Large)

**neural-model** · by Roboflow · Nano-class and up (sizes Atto, Femto, Pico, Nano, Small, Medium, Large) params · needs about 0.2 GB of memory (estimate) · runs on nvidia, cpu, apple, phone · licence: Apache-2.0 for Nano, Small, Medium, Large and the segmentation/keypoint models; PML 1.0 (platform licence) for Atto, Femto, Pico, XLarge and 2XLarge · released 2025 · active

- **What it does:** A real-time detection transformer built on a DINOv2-style windowed ViT backbone with a deformable-attention decoder, found by neural architecture search; accepted at ICLR 2026, with Transformers integration, ONNX community builds and an ExecuTorch nano port.
- **Good at:** NMS-free transformer detection at tiny sizes with a permissive licence for the mainstream sizes; strong fine-tuning on small custom datasets.
- **Weak at:** The smallest and largest sizes carry a licence that charges for self-hosted commercial use; heavier than YOLO nano at equal size; less NPU compiler support than YOLO.
- **What people say:** Commenters call RF-DETR faster and more accurate than YOLO26 and still state-of-the-art, and some praise its Apache 2.0 licence. Others say the larger-resolution models (about 700 px and up) and the 2XL variant fall under Roboflow's PML 1.0 licence instead, and they question the paper's latency comparison.
- **Links:** [Hugging Face](https://huggingface.co/Roboflow/rf-detr-nano) · [Repo](https://github.com/roboflow/rf-detr) · [Paper](https://huggingface.co/papers/2511.09554)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48644088) · [2](https://news.ycombinator.com/item?id=48645898) · [3](https://news.ycombinator.com/item?id=48643402) · [4](https://news.ycombinator.com/item?id=48641995) · [5](https://news.ycombinator.com/item?id=48643825)
- **Popularity:** 10,223 GitHub stars · 1,643 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “RF-DETR is an end-to-end object detection model that combines ideas from LW-DETR and Deformable DETR: a DINOv2-with-registers style ViT backbone (with an RF-DETR windowing pattern for efficient attention), a multi-scale projector between encoder and decoder, and a multi-scale deformable DETR decoder for fast convergence and strong accuracy–latency tradeoffs.” [source](https://huggingface.co/Roboflow/rf-detr-nano)

### RT-DETRv2 (R18)

**neural-model** · by PekingU / Baidu lineage · 20M params · needs about 0.2 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 · released 2025-01 · maintained

- **What it does:** A real-time DETR with an 18-layer ResNet backbone and a hybrid encoder, in transformers with ONNX export.
- **Good at:** End-to-end detection without NMS and a permissive licence; strong transformers support.
- **Weak at:** Larger than YOLO-nano class models; needs a GPU for real-time.
- **Research note (no link, unverified):** About 180k Hub downloads, the most-used permissive DETR checkpoint of the group.
- **Links:** [Hugging Face](https://huggingface.co/PekingU/rtdetr_v2_r18vd)
- **Family** (as declared on Hugging Face): others here built on it: [RT-DETRv2 floor-plan doors](../vision/floor-plan-raster-parsing.md#rt-detrv2-floor-plan-doors)
- **Popularity:** 9 Hugging Face likes · 179,542 recent downloads · licence on record: apache-2.0

### Ultralytics YOLO26 (n/s)

**neural-model** · by Ultralytics · 2.4M (n), 9.5M (s) params · needs about 50 MB of memory (estimate) · runs on cpu, nvidia, apple, phone, browser, npu · licence: AGPL-3.0 (commercial Enterprise licence available) · released 2026 · active

- **What it does:** The current YOLO generation: NMS-free one-to-one head, no distribution focal loss, and one family for detection, segmentation, pose, oriented boxes, classification and depth; includes an open-vocabulary YOLOE-26 variant. Exports to TensorRT, ONNX, CoreML, LiteRT and OpenVINO.
- **Good at:** Best tooling, export paths and fine-tuning workflow for custom small detectors; edge-focused design.
- **Weak at:** Copyleft licence is a real obstacle for closed products; export quirks on specific NPUs (MediaTek fallback to GPU for some ops, Safari WebGPU shader errors, noticeable accuracy loss on an IMX500 pose export).
- **What people say:** The tracker is full of export and runtime reports: LiteRT depth/OBB models falling back to GPU on MediaTek NPUs, Safari WebGPU rejecting LiteRT shaders, experimental IMX500 pose export working but with a clear accuracy drop.
- **Links:** [Hugging Face](https://huggingface.co/Ultralytics/YOLO26) · [Home](https://docs.ultralytics.com/models/yolo26/)
- **Family** (as declared on Hugging Face): others here built on it: [Traffic sign detectors on YOLO (European, UK and regional fine-tunes)](../robotics-games-simulation/lane-and-road-scene-perception-lane-detection-traffic-sign-recognition.md#traffic-sign-detectors-on-yolo-european-uk-and-regional-fine-tunes)
- **Discussion:** [1](https://github.com/ultralytics/ultralytics/issues)
- **Popularity:** 284 Hugging Face likes · 29,060 recent downloads · licence on record: agpl-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49470500)

### EfficientDet-Lite / SSD-MobileNet (TensorFlow Lite)

**neural-model** · by Google · about 3-5M params · needs about 20 MB of memory (estimate) · runs on cpu, phone, npu, mcu · licence: Apache-2.0 · released 2020 · superseded

- **What it does:** The classic TFLite detection models (SSD-MobileNetV2, EfficientDet-Lite0-4) used by Coral Edge TPU, Raspberry Pi tutorials and early Frigate setups.
- **Good at:** Mature Edge TPU, NNAPI and MCU conversion paths; permissive licence.
- **Weak at:** Clearly dated next to YOLO and DETR nanos; Frigate users report an iGPU hard-lock traced to SSDLite.
- **What people say:** Still shipped as the default 'works on a Coral' model, with Frigate users moving to YOLOv9 variants for accuracy.
- **Discussion:** [1](https://github.com/blakeblackshear/frigate/discussions)

### NanoDet / NanoDet-Plus

**neural-model** · by RangiLyu · about 1M class (1.8 MB fp16 for NanoDet-m) params · needs about 10 MB of memory (estimate) · runs on cpu, phone, npu, mcu · licence: Apache-2.0 · released 2020-11 · stale

- **What it does:** An anchor-free mobile detector (NanoDet-m 1.8 MB fp16 / 980 KB int8; Plus-m 2.3 MB / 1.2 MB) with ncnn, MNN, OpenVINO and ONNX deployment and an Android demo.
- **Good at:** Extremely small files and fast ARM CPU inference; used as the source for several vendor MCU ports.
- **Weak at:** Last news entry from January 2023 and 224 open issues; accuracy ceiling below modern YOLO/DETR nanos.
- **Research note (no link, unverified):** The big open-issue backlog and age mean most users now treat it as a reference design rather than a living project.
- **Links:** [Hugging Face](https://huggingface.co/opencv/object_detection_nanodet) · [Repo](https://github.com/RangiLyu/nanodet)
- **Popularity:** 6,286 GitHub stars · 1 Hugging Face likes · licence on record: Apache-2.0

### Ultralytics YOLO11 / YOLOv8 nano

**neural-model** · by Ultralytics · about 3M (n) params · needs about 50 MB of memory (estimate) · runs on cpu, nvidia, apple, phone, browser, npu, mcu · licence: AGPL-3.0 · released 2023-01 · superseded

- **What it does:** The previous two YOLO generations whose nano models are still the most deployed small detectors (Frigate+, Raspberry Pi AI kits, ESP-Detection base, Hailo and RKNN toolchains).
- **Good at:** Vendors' NPU compilers (Hailo, Rockchip, Sony IMX500, Espressif) were validated on them, so they often work where YOLO26 does not yet.
- **Weak at:** Superseded by YOLO26; same AGPL-3.0 friction; NMS needed in post-processing.
- **Research note (no link, unverified):** Hub downloads for YOLOv8 still exceed YOLO11 and YOLO26 combined, showing inertia in the ecosystem.
- **Links:** [Hugging Face](https://huggingface.co/Ultralytics/YOLOv8)
- **Family** (as declared on Hugging Face): others here built on it: [YOLOv8s barcode detector (Piero2411)](../documents-text/barcode-qr-code-and-machine-readable-zone-reading.md#yolov8s-barcode-detector-piero2411), [Community weapon detectors (YOLO and DETR fine-tunes)](../vision/image-safety-moderation-beyond-nudity.md#community-weapon-detectors-yolo-and-detr-fine-tunes), [yolov8s-signature-detector](../documents-text/marks-signatures-stamps-and-checkbox-detection.md#yolov8s-signature-detector)
- **Popularity:** 405 Hugging Face likes · 114,712 recent downloads · licence on record: agpl-3.0

### YOLOX-Nano / Tiny

**neural-model** · by Megvii · 0.91M (Nano), 5.06M (Tiny) params · needs about 20 MB of memory (estimate) · runs on cpu, phone, npu · licence: Apache-2.0 · released 2021-07 · stale

- **What it does:** Anchor-free YOLO detectors at 416 px, with ONNX, NCNN and OpenVINO deployment; LiteRT conversions and Qualcomm packaging exist.
- **Good at:** Truly permissive licence at under 1M parameters; widely ported to mobile runtimes.
- **Weak at:** No update since early 2023; no NMS-free option.
- **Research note (no link, unverified):** OpenCV Zoo hosts it and LiteRT/OpenVINO/Qualcomm repackages keep appearing, so it remains the default Apache-2.0 tiny YOLO.
- **Links:** [Hugging Face](https://huggingface.co/litert-community/yolox-nano-litert) · [Repo](https://github.com/Megvii-BaseDetection/YOLOX)
- **Popularity:** 10,733 GitHub stars · 2 Hugging Face likes · 2,854 recent downloads · licence on record: apache-2.0

## Where to watch

- github.com/ultralytics/ultralytics and roboflow/rf-detr
- Hugging Face opencv, litert-community, nxp, qualcomm and software-mansion orgs
- Frigate+ model release threads
- r/computervision, r/raspberry_pi, r/esp32
- github.com/espressif/esp-dl and esp-detection
- MLCommons Tiny
- github.com/Peterande/D-FINE and Intellindust-AI-Lab/DEIMv2
- huggingface.co/qualcomm
