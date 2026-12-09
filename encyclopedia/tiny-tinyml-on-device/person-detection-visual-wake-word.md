# Person detection / visual wake word

*Family: [Tiny, TinyML & on-device](README.md) · 8 entries · maturity: mature · researched 2026-12-02*

Decides whether a person is in a camera frame (a yes/no visual wake word) or where people are, on hardware from a coin-cell microcontroller up to a home-server NVR.

**Uses:** wake a battery camera or doorbell only when a person appears; occupancy counting and presence sensing; smart-home and security cameras (Home Assistant, Frigate); retail and transit people counting; low-power always-on vision on MCUs

## State of play

The MCU reference remains the MLPerf Tiny / TensorFlow Lite Micro person-detection model (a MobileNetV1 0.25 class network of about 250 KB, around 0.22M parameters), which chip vendors now ship as their own builds: NXP packages it unchanged for i.MX NPUs, MCUNet offers three even smaller NAS-found variants, and Edge Impulse's FOMO gives centroid detection in about 256 KB of RAM. A newer step up is box-level person detectors compiled for MCU-class chips with NPUs (Synaptics Astra SR100). On the home and server side, practical person detection means a YOLO or similar detector filtered to the person class, inside tools like Frigate that pair it with Coral, OpenVINO, TensorRT or CPU detectors; Intel now publishes a YOLO26-based OpenVINO person-detection model for CPU, GPU and NPU. Practitioners mostly fight hardware and driver issues (Coral USB resets, Intel Arc GPU kernel bugs) rather than model quality. Classical HOG plus SVM and background subtraction still exist in OpenCV for fixed cameras with no ML runtime. Open problems: training data licences (COCO-derived VWW), robustness across camera angles and night/IR, and a lack of a genuinely MCU-sized box detector with an open licence.

## What's still missing

An openly licensed, box-level person detector that fits a Cortex-M-class MCU without a vendor NPU, trained on a clearly licensed dataset (most VWW weights come from COCO-derived data and the best box detectors are AGPL).

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Edge Impulse FOMO](#edge-impulse-fomo) | tool-app | 0 MB | ≤16 GB | mcu, cpu, phone | Edge Impulse Studio terms (free developer tier; the docs page states no model licence) | active |
| [Frigate](#frigate) | tool-app | 2 GB | ≤16 GB | cpu, nvidia, amd, npu | MIT (name and logo are trademarks) | active |
| [HOG + SVM people detector and background subtraction (OpenCV)](#hog--svm-people-detector-and-background-subtraction-opencv) | classical-method | 20 MB | ≤16 GB | cpu, phone, browser | Apache-2.0 (OpenCV) | maintained |
| [Intel person-detection (YOLO26 int8, OpenVINO)](#intel-person-detection-yolo26-int8-openvino) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, npu | MIT (model card) | active |
| [MCUNet VWW models (mcunet-vww0/1/2)](#mcunet-vww-models-mcunet-vww012) | neural-model | 0 MB | ≤16 GB | mcu | MIT | maintained |
| [NXP visual-wake-word (i.MX)](#nxp-visual-wake-word-imx) | neural-model | 0 MB | ≤16 GB | npu, mcu | Apache-2.0 | active |
| [Synaptics Astra SR100 person detection (256x480, 480x640) and person pose](#synaptics-astra-sr100-person-detection-256x480-480x640-and-person-pose) | neural-model | ? | ? | mcu, npu | Apache-2.0 | active |
| [TensorFlow Lite Micro person detection (MLPerf Tiny VWW reference)](#tensorflow-lite-micro-person-detection-mlperf-tiny-vww-reference) | neural-model | 0 MB | ≤16 GB | mcu, cpu, phone | Apache-2.0 (TensorFlow Lite Micro / MLPerf Tiny) | maintained |

## Entries

### Edge Impulse FOMO

**tool-app** · by Edge Impulse · n/a (MobileNet-cut backbone; tiny) params · needs about 0 MB of memory (estimate) · runs on mcu, cpu, phone · licence: Edge Impulse Studio terms (free developer tier; the docs page states no model licence) · released 2022 · active

- **What it does:** A detection method that outputs object centroids and counts from a per-region heat map instead of boxes; the docs say the smallest version fits in under 100 KB of RAM and about 256 KB recommended for 64x64 grayscale, on Cortex-M4F class parts, and it exports to C++ libraries.
- **Good at:** Counting and locating many small objects (including people) in a few hundred KB of RAM; very easy to train in the hosted Studio.
- **Weak at:** No bounding boxes; overlapping centroids cannot be separated; the object-weight setting trades misses for false alarms; training and export run through a proprietary platform.
- **Research note (no link, unverified):** Widely taught on hobbyist and university TinyML courses; the main criticism is dependence on the hosted Studio.
- **Links:** [Home](https://docs.edgeimpulse.com/docs/edge-impulse-studio/learning-blocks/object-detection/fomo-object-detection-for-constrained-devices)

### Frigate

**tool-app** · by Frigate Inc. / community · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, npu · licence: MIT (name and logo are trademarks) · released 2019 · active

- **What it does:** A local network video recorder with real-time object detection (people, cars, animals) that plugs into Home Assistant; it runs detector models such as YOLOv9, MobileDet or SSDLite on Coral, OpenVINO and other accelerators.
- **Good at:** The de-facto self-hosted person-detection system for IP cameras, with a large community and model plus-service.
- **Weak at:** Hardware and driver edge cases: Coral USB resets every few hours inside Frigate, YOLOv9-m returning no detections on an Intel Arc GPU, an iGPU hard-lock traced to SSDLite, and OpenVINO errors on YOLOv9.
- **What people say:** The discussion board is dominated by detector-hardware threads: Coral resets, YOLOv9 variants on OpenVINO and iGPUs, how many CPU resources five cameras need, and a long 0.19 feedback thread.
- **Links:** [Repo](https://github.com/blakeblackshear/frigate)
- **Discussion:** [1](https://github.com/blakeblackshear/frigate/discussions)
- **Popularity:** 38,170 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “A complete and local NVR designed for Home Assistant with AI object detection.” [source](https://github.com/blakeblackshear/frigate)

### HOG + SVM people detector and background subtraction (OpenCV)

**classical-method** · by OpenCV community (Dalal and Triggs method) · needs about 20 MB of memory (estimate) · runs on cpu, phone, browser · licence: Apache-2.0 (OpenCV) · released 2005 · maintained

- **What it does:** Classical computer vision: a histogram-of-oriented-gradients people detector with a linear SVM, and motion detectors such as MOG2 background subtraction, both built into OpenCV with no neural runtime.
- **Good at:** Zero training, runs on very weak CPUs, fine for fixed cameras where motion is a good proxy.
- **Weak at:** Many false alarms (shadows, pets, trees) and poor with partial or seated people versus any CNN.
- **Research note (no link, unverified):** Used as a cheap pre-filter in front of a neural detector in many NVR setups; not sourced from a specific thread.

### Intel person-detection (YOLO26 int8, OpenVINO)

**neural-model** · by Intel · YOLO26 nano class params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, npu · licence: MIT (model card) · released 2026-11 · active

- **What it does:** A Metro Analytics pipeline model: Ultralytics YOLO26 (or DETR) quantised to int8 for OpenVINO and filtered at runtime to the person class, for CPU, integrated GPU and NPU.
- **Good at:** Occupancy counting and flow analysis on ordinary Intel boxes without a discrete GPU.
- **Weak at:** Built on YOLO26, which is AGPL-3.0 upstream despite the MIT label on this card; check the base-model licence before shipping.
- **Research note (no link, unverified):** Very new (about 170 downloads).
- **Links:** [Hugging Face](https://huggingface.co/Intel/person-detection)
- **Popularity:** 8 Hugging Face likes · 171 recent downloads · licence on record: mit

### MCUNet VWW models (mcunet-vww0/1/2)

**neural-model** · by MIT HAN Lab · under 1M (146-311 kB SRAM, 617-897 kB flash int8) params · needs about 0 MB of memory (estimate) · runs on mcu · licence: MIT · released 2020 · maintained

- **What it does:** Visual wake word networks found by TinyNAS and run by the TinyEngine inference library, at 64, 80 and 144 pixel inputs, plus a person-detection model; designed around real MCU SRAM budgets (profiled on an STM32F746).
- **Good at:** Best-in-class fit for tight SRAM budgets with an engine that cuts peak memory versus generic runtimes.
- **Weak at:** Research code; the toolchain is not as turnkey as vendor SDKs; the repo's latest news dates from early 2024.
- **What people say:** Users mostly ask how to retrain or adapt MCUNet: several want to train on custom data, and one asks where the TinyNAS search code is. One user could not reproduce ImageNet accuracy with eval_torch.py, and another asked for the person-detection model to be released.
- **Links:** [Repo](https://github.com/mit-han-lab/mcunet)
- **Discussion:** [1](https://github.com/mit-han-lab/mcunet/issues/4) · [2](https://github.com/mit-han-lab/mcunet/issues/17) · [3](https://github.com/mit-han-lab/mcunet/issues/30) · [4](https://github.com/mit-han-lab/mcunet/issues/26) · [5](https://github.com/mit-han-lab/mcunet/issues/11)
- **Popularity:** 726 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “MCUNet is a system-algorithm co-design framework for tiny deep learning on microcontrollers.” [source](https://github.com/mit-han-lab/mcunet)

### NXP visual-wake-word (i.MX)

**neural-model** · by NXP · 221.8K params · needs about 0 MB of memory (estimate) · runs on npu, mcu · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** The MLCommons MobileNet-based VWW model, not retrained by NXP, compiled with Vela and the Neutron SDK for i.MX 8M Plus, i.MX 93 (Ethos-U65) and i.MX 95/952 NPUs; 96x96 RGB int8 input, two-class output.
- **Good at:** Ready-to-flash person gate for NXP NPUs with a clear licence.
- **Weak at:** Same limits as the reference model; only NXP targets are provided and the card does not list i.MX RT parts.
- **Research note (no link, unverified):** Tiny download count so far (about 150); an adoption-by-vendor signal rather than a community favourite.
- **Links:** [Hugging Face](https://huggingface.co/nxp/visual-wake-word-imx)
- **Popularity:** 161 recent downloads · licence on record: apache-2.0

### Synaptics Astra SR100 person detection (256x480, 480x640) and person pose

**neural-model** · by Synaptics · unknown params · memory need unknown · runs on mcu, npu · licence: Apache-2.0 · released 2025-09 · active

- **What it does:** Quantised int8 TFLite person detectors that output a box and confidence for each person, plus matching pose-estimation models, compiled for the Astra SR100 MCU with a hosted model-compiler Space.
- **Good at:** A box-level (not just yes/no) person detector designed to fit in on-chip SRAM, under a permissive licence.
- **Weak at:** Only runs through Synaptics' compiler on Astra SR100 hardware; tiny community footprint (tens of downloads).
- **Research note (no link, unverified):** Listed as an example of vendors publishing per-chip person models on the Hub.
- **Links:** [Hugging Face](https://huggingface.co/Synaptics/sr100_person_detection_256x480)
- **Popularity:** 118 recent downloads · licence on record: apache-2.0

### TensorFlow Lite Micro person detection (MLPerf Tiny VWW reference)

**neural-model** · by Google / MLCommons · about 0.22M (MobileNetV1 0.25 class, 96x96 input) params · needs about 0 MB of memory (estimate) · runs on mcu, cpu, phone · licence: Apache-2.0 (TensorFlow Lite Micro / MLPerf Tiny) · released 2019 · maintained

- **What it does:** The standard 250 KB int8 network that says person or no person from a small camera image, shipped as the TFLite Micro person-detection example and the MLPerf Tiny visual-wake-words task; ONNX conversions of it also exist on Hugging Face.
- **Good at:** Fits any Cortex-M4/M7 or ESP32 with a camera; countless tutorials and ports; the baseline every vendor compares against.
- **Weak at:** Binary only (no box); trained on a COCO-derived dataset at tiny resolution so it is weak with unusual camera angles, distance, occlusion and night images.
- **What people say:** A commenter was surprised that an ESP32 can run TensorFlow Lite person detection at all, which is the main reaction to this int8 person-detection example.
- **Links:** [Hugging Face](https://huggingface.co/ketiswp/mlcommons-MobileNetV1-0.25-VisualWakeWords-int8-onnx) · [Repo](https://github.com/tensorflow/tflite-micro/tree/main/tensorflow/lite/micro/examples/person_detection)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40786293)
- **Popularity:** 3,174 GitHub stars · 7 recent downloads · licence on record: apache-2.0

## Where to watch

- github.com/blakeblackshear/frigate (discussions)
- MLCommons Tiny benchmark repo
- huggingface.co/nxp, huggingface.co/Synaptics, huggingface.co/qualcomm vendor model pages
- mit-han-lab (MCUNet) and Edge Impulse docs
- r/homeassistant, r/frigate_nvr and r/embedded
- ST Edge AI Model Explorer (person detection models for STM32)
