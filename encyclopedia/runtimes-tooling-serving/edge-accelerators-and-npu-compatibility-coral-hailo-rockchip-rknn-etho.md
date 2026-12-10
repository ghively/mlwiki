# Edge accelerators and NPU compatibility (Coral, Hailo, Rockchip RKNN, Ethos-U, Sony IMX500, open NPU drivers)

*Family: [Runtimes, tooling & serving](README.md) · 20 entries · maturity: moving-fast · researched 2026-12-02*

Hardware and toolchains that run a quantized neural network on a small chip (Edge TPU, Hailo, Rockchip NPU, Arm Ethos-U, camera-sensor AI, Intel and AMD laptop NPUs) and decide which models and operators actually work.

**Uses:** Camera object detection in Frigate or Home Assistant; Raspberry Pi 5 AI HAT and AI Camera projects; Small LLMs and VLMs on Rockchip boards; Microcontroller-class inference with Ethos-U; Choosing an accelerator before buying

## State of play

The Google Coral Edge TPU, once the default, now has archived repositories (pycoral July 2025, libedgetpu October 2025, the legacy edgetpu repo April 2026), install pain on new Python versions, and Frigate no longer recommends it for new installs; Google's Coral page now pitches a RISC-V based open platform instead. Hailo is the current default for Raspberry Pi 5 (Hailo-8L and Hailo-8 on AI HAT+, Hailo-10H on AI HAT+ 2 for LLM and VLM), with an open runtime but a Dataflow Compiler you must request. Rockchip RK3588 boards have two paths: the vendor RKNN toolkits (with a busy issue tracker of converter crashes and op gaps) and the new open Mesa Teflon plus kernel Rocket driver, which today supports only a few INT8 vision models. Intel and AMD laptop NPUs have in-kernel drivers (ivpu, amdxdna) and Frigate integrations, and Google's LiteRT is replacing TensorFlow Lite as the common runtime. The recurring pain is operator coverage and quantization accuracy, not raw speed.

## What's still missing

No open, vendor-neutral compatibility table of which models and operators run on which NPU. The open Mesa path covers only a few small vision models; there is no open compiler for Hailo-8 or Edge TPU.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AMD XDNA (amdxdna) Ryzen AI NPU driver](#amd-xdna-amdxdna-ryzen-ai-npu-driver) | library | ? | ? | npu | kernel GPL; firmware under LICENSE.amdnpu (terms not shown) | active |
| [ANEMLL (Apple Neural Engine LLM)](#anemll-apple-neural-engine-llm) | library | 16 GB | ≤16 GB | apple, npu | MIT | active |
| [Arm Ethos-U Vela compiler](#arm-ethos-u-vela-compiler) | library | ? | ? | mcu, npu | Apache-2.0 | active |
| [Axelera Metis and Voyager SDK](#axelera-metis-and-voyager-sdk) | tool-app | ? | ? | npu | Axelera End User Licence Agreement (proprietary, must be accepted) | active |
| [Coral platform (RISC-V NPU, LiteRT/PyTorch/JAX via MLIR)](#coral-platform-risc-v-npu-litertpytorchjax-via-mlir) | tool-app | ? | ? | npu | unknown (page names an open-source RISC-V based architecture) | active |
| [Hailo Model Zoo](#hailo-model-zoo) | library | ? | ? | npu | MIT | active |
| [Hailo-10H (Raspberry Pi AI HAT+ 2)](#hailo-10h-raspberry-pi-ai-hat-2) | tool-app | 8 GB | ≤16 GB | npu | hardware product; Hailo-apps GenAI examples are MIT | active |
| [Hailo-8 and Hailo-8L (Raspberry Pi AI HAT+, M.2)](#hailo-8-and-hailo-8l-raspberry-pi-ai-hat-m2) | tool-app | ? | ? | npu | hardware product; software split (see HailoRT, Model Zoo entries) | active |
| [hailo-apps and hailo-rpi5-examples](#hailo-apps-and-hailo-rpi5-examples) | library | ? | ? | npu | MIT | active |
| [HailoRT and PCIe driver](#hailort-and-pcie-driver) | library | ? | ? | npu, cpu | MIT (libhailort, pyhailort, CLI); LGPL-2.1-or-later (GStreamer plugin); GPL-2.0 (PCIe driver) | active |
| [Intel NPU driver for Linux](#intel-npu-driver-for-linux) | library | ? | ? | npu | MIT | active |
| [LiteRT (TensorFlow Lite successor)](#litert-tensorflow-lite-successor) | library | ? | ? | cpu, phone, npu, browser | Apache-2.0 | active |
| [Mesa Teflon with Rocket and Etnaviv NPU drivers](#mesa-teflon-with-rocket-and-etnaviv-npu-drivers) | library | ? | ? | npu | MIT (Mesa userspace); GPL-2.0 (kernel drivers) | active |
| [Qualcomm AI Hub Models](#qualcomm-ai-hub-models) | library | ? | ? | phone, npu | BSD-3-Clause | active |
| [Raspberry Pi AI Camera (Sony IMX500) and imx500-models](#raspberry-pi-ai-camera-sony-imx500-and-imx500-models) | tool-app | ? | ? | npu, phone | per-model: Apache-2.0, BSD-3-Clause, MIT, AGPL-3.0 (YOLO), Apple Sample Code (MobileViT) | active |
| [RKLLM (rknn-llm) and ezrknn-llm](#rkllm-rknn-llm-and-ezrknn-llm) | library | ? | ? | npu | not named on the repo page; check the LICENSE file | active |
| [RKNN Model Zoo](#rknn-model-zoo) | library | ? | ? | npu | Apache-2.0 | active |
| [Rockchip RKNN-Toolkit2 (RK3588, RK3576, RK3566 and others)](#rockchip-rknn-toolkit2-rk3588-rk3576-rk3566-and-others) | library | ? | ? | npu | not named on the repo page; check the LICENSE file | active |
| [Sony Model Compression Toolkit (MCT) and Edge-MDT](#sony-model-compression-toolkit-mct-and-edge-mdt) | library | ? | ? | npu, cpu | Apache-2.0 | active |
| [Google Coral Edge TPU (USB, M.2, PCIe) with pycoral and libedgetpu](#google-coral-edge-tpu-usb-m2-pcie-with-pycoral-and-libedgetpu) | tool-app | ? | ? | npu, mcu | Apache-2.0 for the software repos (hardware is a product) | stale |

## Entries

### AMD XDNA (amdxdna) Ryzen AI NPU driver

**library** · by AMD · memory need unknown · runs on npu · licence: kernel GPL; firmware under LICENSE.amdnpu (terms not shown) · released 2024 · active

- **What it does:** Linux driver and XRT shim for AMD Ryzen AI NPUs; the driver is in-tree from kernel 6.14 and the repo packages it for DKMS on kernel 6.10+.
- **Good at:** Mainline presence on Ubuntu, Arch and Fedora; Frigate has a community XDNA2 sidecar.
- **Weak at:** Distro in-tree versions may lack ioctls the current shim needs; Frigate qualifies only Ryzen AI Max 300 (XDNA2), not XDNA1.
- **What people say:** Frigate's detector docs list AMD XDNA2 as community supported and run it as a separate sidecar over ZMQ.
- **Links:** [Repo](https://github.com/amd/xdna-driver)
- **Discussion:** [1](https://docs.frigate.video/configuration/object_detectors)
- **Popularity:** 627 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41676437)

### ANEMLL (Apple Neural Engine LLM)

**library** · by community · 0.27B to 8B models params · needs about 16 GB of memory (estimate) · runs on apple, npu · licence: MIT · released 2025 · active

- **What it does:** Converts Hugging Face models to Core ML for the Apple Neural Engine, with Python and Swift inference and sample iOS and macOS apps; stable models include Llama 3.1/3.2, Qwen 2.5/3, DeepSeek-R1 8B distill and Gemma 3 up to 4B QAT.
- **Good at:** Running small LLMs on the ANE rather than the GPU.
- **Weak at:** README asks 16 GB or more RAM (32 GB for 8B), macOS Sequoia, Python 3.9 to 3.11; beta.
- **Links:** [Repo](https://github.com/Anemll/Anemll)
- **Popularity:** 1,711 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49348106) · [2](https://news.ycombinator.com/item?id=49679242) · [3](https://github.com/Anemll/Anemll/issues/27)

### Arm Ethos-U Vela compiler

**library** · by Arm · memory need unknown · runs on mcu, npu · licence: Apache-2.0 · released 2020 · active

- **What it does:** Compiles TOSA or TensorFlow Lite/LiteRT networks into command streams for Ethos-U55, U65 and U85 microcontroller-class NPUs; version 5.3.0 appeared on 2026-11-30.
- **Good at:** The standard open path to Ethos-U microNPUs.
- **Weak at:** Only quantized networks in supported formats; microcontroller-sized models only.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://pypi.org/project/ethos-u-vela/)

### Axelera Metis and Voyager SDK

**tool-app** · by Axelera AI · memory need unknown · runs on npu · licence: Axelera End User Licence Agreement (proprietary, must be accepted) · released 2024 · active

- **What it does:** SDK for Axelera Metis accelerators with a model zoo, pipeline builder and compiler; v1.9 is called production-ready while the compiler API and LLM inference are experimental.
- **Good at:** An alternative edge accelerator with a public SDK repo.
- **Weak at:** Proprietary licence; smaller community than Hailo or Coral.
- **Links:** [Repo](https://github.com/axelera-ai-hub/voyager-sdk)
- **Popularity:** 168 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “A Python-native API for building, running, and packaging ML inference pipelines.” [source](https://github.com/axelera-ai-hub/voyager-sdk)
- **Discussions that name it:** [1](https://github.com/axelera-ai-hub/voyager-sdk/pull/14) · [2](https://github.com/axelera-ai-hub/voyager-sdk/pull/4)

### Coral platform (RISC-V NPU, LiteRT/PyTorch/JAX via MLIR)

**tool-app** · by Google · memory need unknown · runs on npu · licence: unknown (page names an open-source RISC-V based architecture) · released 2026 · active

- **What it does:** Google's re-launched Coral as a full-stack edge AI platform with MLIR-based compiler toolchains and simulators for PyTorch, JAX and LiteRT models, reference designs and a 'Coralboard'.
- **Good at:** Positioned as an open hardware and compiler stack for custom low-power silicon.
- **Weak at:** The landing page gives no availability, supported operators or support timeline.
- **Links:** [Home](https://developers.google.com/coral)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50518582)

### Hailo Model Zoo

**library** · by Hailo · memory need unknown · runs on npu · licence: MIT · released 2021 · active

- **What it does:** Pre-trained models and pre-compiled HEF binaries for Hailo chips, with tools to evaluate, quantize and retrain; latest additions cover tracking, audio classification, sentence embeddings, OCR, depth, super-resolution, YOLOv11-seg, YOLO26 and YOLO-World.
- **Good at:** Ready HEFs for common vision tasks, so no compile step is needed.
- **Weak at:** Compiling your own model needs the Dataflow Compiler, whose terms are not stated on the repo and which non-customers are told to request from Hailo; issue reporting on the repo is disabled in favour of the Hailo forum.
- **Links:** [Repo](https://github.com/hailo-ai/hailo_model_zoo)
- **Popularity:** 728 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “The Hailo Model Zoo provides pre-trained models for high-performance deep learning applications.” “The Hailo Model Zoo is using the Hailo Dataflow Compiler for parsing, model optimization, emulation and compilation of the deep learning models.” [source](https://github.com/hailo-ai/hailo_model_zoo)
- **Discussions that name it:** [1](https://github.com/hailo-ai/hailo_model_zoo/pull/41)

### Hailo-10H (Raspberry Pi AI HAT+ 2)

**tool-app** · by Hailo · needs about 8 GB of memory (estimate) · runs on npu · licence: hardware product; Hailo-apps GenAI examples are MIT · released 2025 · active

- **What it does:** A 40 TOPS accelerator with 8 GB of onboard memory that supports LLM, VLM and speech workloads, with example apps in hailo-apps.
- **Good at:** The Hailo option for small generative models on a Pi 5.
- **Weak at:** Smaller model and example set than GPU runtimes; compile-side tooling is vendor-gated.
- **What people say:** One commenter reports that Hailo's Raspberry Pi examples had not been updated for this HAT and that model files would not load, and says an earlier Hailo board needed a kernel module recompiled before it worked. Another doubts that the vision workloads it is advertised for need dedicated silicon, since software computer vision already handles them.
- **Links:** [Repo](https://github.com/hailo-ai/hailo-apps) · [Home](https://www.raspberrypi.com/documentation/accessories/ai-hat-plus.html)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46629987) · [2](https://news.ycombinator.com/item?id=46630326)
- **Popularity:** 544 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/hailo-ai/hailo-apps/issues/91) · [2](https://github.com/hailo-ai/hailo-apps/issues/106)

### Hailo-8 and Hailo-8L (Raspberry Pi AI HAT+, M.2)

**tool-app** · by Hailo · memory need unknown · runs on npu · licence: hardware product; software split (see HailoRT, Model Zoo entries) · released 2023 · active

- **What it does:** Int8 vision accelerators (13 TOPS Hailo-8L, 26 TOPS Hailo-8) sold as Raspberry Pi 5 AI HAT+ boards and M.2 cards, using the host's RAM on the Pi.
- **Good at:** Detection, pose and segmentation on a Pi 5 or x86 box; Frigate defaults to YOLOv6n and quotes about 7 ms (8) and 11 ms (8L) for it.
- **Weak at:** No LLM or VLM support (that needs the Hailo-10H); you need supported models or Hailo's compiler for custom ones; needs cooling for sustained load.
- **What people say:** Raspberry Pi's docs and Frigate present it as the current recommended accelerator for Pi-class and small servers.
- **Links:** [Home](https://www.raspberrypi.com/documentation/accessories/ai-hat-plus.html)
- **Discussion:** [1](https://docs.frigate.video/frigate/hardware) · [2](https://docs.frigate.video/configuration/object_detectors)

### hailo-apps and hailo-rpi5-examples

**library** · by Hailo · memory need unknown · runs on npu · licence: MIT · released 2024 · active

- **What it does:** hailo-apps provides 30+ ready apps (GenAI on Hailo-10H, GStreamer pipelines, standalone HailoRT examples); the older hailo-rpi5-examples repo is marked outdated in favour of it.
- **Good at:** Copy-paste detection, pose, segmentation and depth pipelines for Pi 5 and Ubuntu.
- **Weak at:** Older repo is outdated; AI-assisted app building is labelled beta.
- **Links:** [Repo](https://github.com/hailo-ai/hailo-apps)
- **Popularity:** 544 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/hailo-ai/hailo-apps/issues/91) · [2](https://github.com/hailo-ai/hailo-apps/issues/106)

### HailoRT and PCIe driver

**library** · by Hailo · memory need unknown · runs on npu, cpu · licence: MIT (libhailort, pyhailort, CLI); LGPL-2.1-or-later (GStreamer plugin); GPL-2.0 (PCIe driver) · released 2022 · active

- **What it does:** Open runtime with C++, Python, CLI and GStreamer element for running compiled HEF models on Hailo devices, plus the kernel PCIe driver.
- **Good at:** Open runtime and driver on Linux and Windows, x86 and ARM.
- **Weak at:** Master supports only Hailo-10 and Hailo-15; Hailo-8 families need the hailo8 branch.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/hailo-ai/hailort) · [Home](https://github.com/hailo-ai/hailort-drivers)
- **Popularity:** 236 GitHub stars · licence on record: GPL-2.0

### Intel NPU driver for Linux

**library** · by Intel · memory need unknown · runs on npu · licence: MIT · released 2023 · active

- **What it does:** Driver stack for the NPU in Core Ultra processors (kernel driver still named VPU), used with OpenVINO.
- **Good at:** NPU access on laptops and mini PCs through OpenVINO; Frigate supports it.
- **Weak at:** Frigate notes NPUs do not work under Home Assistant OS and firmware comes from the host.
- **What people say:** Frigate documents OpenVINO on Intel iGPU, Arc and NPU as a supported detector path.
- **Links:** [Repo](https://github.com/intel/linux-npu-driver)
- **Discussion:** [1](https://docs.frigate.video/configuration/object_detectors)
- **Popularity:** 486 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/intel/linux-npu-driver/issues/56) · [2](https://github.com/intel/linux-npu-driver/issues/108) · [3](https://github.com/intel/linux-npu-driver/issues/17)

### LiteRT (TensorFlow Lite successor)

**library** · by Google · memory need unknown · runs on cpu, phone, npu, browser · licence: Apache-2.0 · released 2024 · active

- **What it does:** On-device runtime that continues TensorFlow Lite (now in maintenance mode) with GPU acceleration through ML Drift and NPU delegates on Qualcomm, MediaTek, Google Tensor and, on desktop, Broadcom and Intel.
- **Good at:** A common runtime target across phone and edge vendors; Raspberry Pi and Intel NPU (via OpenVINO) guides were published in 2026.
- **Weak at:** Apple Neural Engine support is listed as coming soon; Linux and Windows NPU support is limited.
- **What people say:** Users ask how to convert PyTorch models to quantized LiteRT format. One thread reports that the ai-edge-litert nightly package needed for the conversion was not installable on Windows, and that the Colab notebook crashed at the ai_edge_torch import. Another asks how to call TFLite model signatures after moving to the Play Services InterpreterApi, which exposes no runSignature method.
- **Links:** [Repo](https://github.com/google-ai-edge/LiteRT)
- **Discussion:** [1](https://stackoverflow.com/questions/79710042) · [2](https://stackoverflow.com/questions/79914968)
- **Popularity:** 3,642 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50482633) · [2](https://news.ycombinator.com/item?id=49435608)

### Mesa Teflon with Rocket and Etnaviv NPU drivers

**library** · by Mesa / Linux kernel community (Collabora and others) · memory need unknown · runs on npu · licence: MIT (Mesa userspace); GPL-2.0 (kernel drivers) · released 2024 · active

- **What it does:** An open TensorFlow Lite delegate (Teflon) driving the Vivante NPUs in A311D and i.MX8M Plus and the RK3588 NPU through the upstream kernel Rocket accel driver, with no vendor binaries.
- **Good at:** Fully open stack on mainline kernels (6.7+ for Etnaviv, 6.8+ for i.MX8M Plus).
- **Weak at:** Only three UINT8 vision models (MobileNet V1, V2, SSDLite MobileDet) are listed as fully supported; no LLM support; the Rocket driver supports RK3588 only.
- **What people say:** A Rockchip issue reports vendor RKLLM 1.3.0 not working with the mainline rocket DRM driver, so the vendor and open stacks are not yet interchangeable.
- **Links:** [Home](https://docs.mesa3d.org/teflon.html)
- **Discussion:** [1](https://github.com/airockchip/rknn-toolkit2/issues/570) · [2](https://docs.kernel.org/accel/rocket/index.html)

### Qualcomm AI Hub Models

**library** · by Qualcomm · memory need unknown · runs on phone, npu · licence: BSD-3-Clause · released 2023 · active

- **What it does:** About 300 models optimized for Snapdragon devices (vision, audio, generative and multimodal) with export through Qualcomm AI Engine Direct, LiteRT and ONNX.
- **Good at:** Ready-made phone and Snapdragon X deployments.
- **Weak at:** Tied to Qualcomm hardware and its toolchain.
- **What people say:** One thread asks how to get a .tflite file from Qualcomm AI Hub models, reporting that the export command offers no tflite target.
- **Links:** [Repo](https://github.com/quic/ai-hub-models)
- **Discussion:** [1](https://stackoverflow.com/questions/78909848)
- **Popularity:** 1,280 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=39539393) · [2](https://github.com/qualcomm/ai-hub-models/issues/164) · [3](https://github.com/qualcomm/ai-hub-models/issues/237)

### Raspberry Pi AI Camera (Sony IMX500) and imx500-models

**tool-app** · by Raspberry Pi and Sony · memory need unknown · runs on npu, phone · licence: per-model: Apache-2.0, BSD-3-Clause, MIT, AGPL-3.0 (YOLO), Apple Sample Code (MobileViT) · released 2024 · active

- **What it does:** A 12.3 MP camera whose sensor runs a neural network on-chip. A model zoo ships ready .rpk files (EfficientNet, MobileNetV2, YOLO11n, YOLOv8n, NanoDet, DeepLabv3Plus, HigherHRNet) used through picamera2 and rpicam-apps.
- **Good at:** Inference at the sensor with no host accelerator; some models run post-processing on the camera.
- **Weak at:** Models must be quantized and packaged through Sony's converter; the docs do not state memory or operator limits; some models need host post-processing; first firmware load can take minutes.
- **Links:** [Repo](https://github.com/raspberrypi/imx500-models) · [Home](https://www.raspberrypi.com/documentation/accessories/ai-camera.html)
- **Popularity:** 155 GitHub stars
- **Discussions that name it:** [1](https://github.com/raspberrypi/imx500-models/pull/4) · [2](https://github.com/raspberrypi/imx500-models/pull/6) · [3](https://github.com/raspberrypi/imx500-models/pull/3)

### RKLLM (rknn-llm) and ezrknn-llm

**library** · by Rockchip; community fork by Pelochus · memory need unknown · runs on npu · licence: not named on the repo page; check the LICENSE file · released 2024 · active

- **What it does:** Convert and run LLMs and VLMs on RK3588, RK3576, RK3562 and RV1126B NPUs: Qwen 2 to 3.5, Llama, Phi, Gemma 2 to 4, MiniCPM, InternVL, Qwen-VL, DeepSeekOCR, mostly as w8a8 files. The fork adds an install script and Docker converter image for Orange Pi 5 and Rock 5 users.
- **Good at:** The only route to LLM inference on the Rockchip NPU today.
- **Weak at:** Conversion happens on a PC; the fork links a Reddit post for models that output garbage; open issue count is high (279).
- **What people say:** The community fork exists because the vendor docs were hard to follow on SBCs, and it links a troubleshooting post for garbage output.
- **Links:** [Repo](https://github.com/airockchip/rknn-llm)
- **Discussion:** [1](https://github.com/Pelochus/ezrknn-llm)
- **Popularity:** 1,795 GitHub stars
- **Discussions that name it:** [1](https://github.com/airockchip/rknn-llm/issues/304) · [2](https://github.com/airockchip/rknn-llm/issues/388) · [3](https://github.com/airockchip/rknn-llm/issues/421) · [4](https://github.com/airockchip/rknn-llm/issues/482) · [5](https://github.com/airockchip/rknn-llm/issues/480)

### RKNN Model Zoo

**library** · by Rockchip · memory need unknown · runs on npu · licence: Apache-2.0 · released 2022 · active

- **What it does:** Deployment examples for YOLO v5 to v11 and v26, YOLO-World, MobileSAM, CLIP, PP-OCR, RetinaFace, Whisper, wav2vec2, Zipformer, YAMNet and MMS-TTS on supported Rockchip chips.
- **Good at:** Tested example code, FP16 or INT8 per model.
- **Weak at:** Not every model runs on every chip.
- **Links:** [Repo](https://github.com/airockchip/rknn_model_zoo)
- **Popularity:** 2,941 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “RKNN Model Zoo is developed based on the RKNPU SDK toolchain and provides deployment examples for current mainstream algorithms.” [source](https://github.com/airockchip/rknn_model_zoo)
- **Discussions that name it:** [1](https://github.com/airockchip/rknn_model_zoo/issues/303) · [2](https://github.com/airockchip/rknn_model_zoo/issues/193) · [3](https://github.com/airockchip/rknn_model_zoo/issues/333)

### Rockchip RKNN-Toolkit2 (RK3588, RK3576, RK3566 and others)

**library** · by Rockchip (airockchip) · memory need unknown · runs on npu · licence: not named on the repo page; check the LICENSE file · released 2022 · active

- **What it does:** PC-side converter and board runtime for deploying ONNX and other models to Rockchip NPUs, current release v2.5.0.
- **Good at:** Broad Rockchip chip range (RK3588 down to RV1103) and a large model zoo.
- **Weak at:** Converter crashes and unsupported operators are common; 2.5.0 regressions reported; Ubuntu 26.04 shipped a libfmt that breaks librknnrt.so.
- **What people say:** The tracker (476 open issues) shows segfaults in rknn.build(), wrong FP16 results from Resize on RV1126B, a 25 percent slowdown after upgrading from 2.3.2 and an RKLLM 1.3.0 incompatibility with the mainline rocket DRM driver (titles only).
- **Links:** [Repo](https://github.com/airockchip/rknn-toolkit2)
- **Discussion:** [1](https://github.com/airockchip/rknn-toolkit2/issues/567) · [2](https://github.com/airockchip/rknn-toolkit2/issues/588) · [3](https://github.com/airockchip/rknn-toolkit2/issues/570)
- **Popularity:** 3,596 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “RKNN-Toolkit2 is a software development kit for users to perform model conversion, inference and performance evaluation on PC and Rockchip NPU platforms.” [source](https://github.com/airockchip/rknn-toolkit2)
- **Discussions that name it:** [1](https://github.com/airockchip/rknn-toolkit2/issues/200) · [2](https://github.com/airockchip/rknn-toolkit2/issues/84) · [3](https://github.com/airockchip/rknn-toolkit2/issues/118) · [4](https://github.com/airockchip/rknn-toolkit2/issues/296)

### Sony Model Compression Toolkit (MCT) and Edge-MDT

**library** · by Sony · memory need unknown · runs on npu, cpu · licence: Apache-2.0 · released 2021 · active

- **What it does:** Quantization and compression for PyTorch and Keras models (post-training, gradient-based, QAT, pruning), tested against the IMX500 converter versions and used as the first step of the IMX500 flow.
- **Good at:** The open front end for getting a model onto the IMX500.
- **Weak at:** Some converter and target-profile version combinations are not supported; the repo page does not explain IMX500 targeting beyond a test matrix.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/sony/model_optimization)
- **Popularity:** 452 GitHub stars · licence on record: Apache-2.0

### Google Coral Edge TPU (USB, M.2, PCIe) with pycoral and libedgetpu

**tool-app** · by Google · memory need unknown · runs on npu, mcu · licence: Apache-2.0 for the software repos (hardware is a product) · released 2019 · stale

- **What it does:** Edge TPU accelerators that run int8 TensorFlow Lite models compiled for the Edge TPU, driven through pycoral and libedgetpu.
- **Good at:** Low-power, cheap object detection with small MobileNet-class models; one device can serve many cameras with a default model.
- **Weak at:** Repos are archived and read-only; the Python and TensorFlow versions are old and installs fail on new systems; only operators supported by the compiler run on the chip.
- **What people say:** Frigate states the Coral is no longer recommended for new installations but will be supported as long as practicable. The pycoral tracker's most discussed issue (91 comments) asks for updated Python and TensorFlow support, and recent issues are install failures.
- **Links:** [Repo](https://github.com/google-coral/pycoral) · [Home](https://developers.google.com/coral)
- **Discussion:** [1](https://github.com/google-coral/pycoral/issues/137) · [2](https://github.com/google-coral/pycoral/issues/155) · [3](https://github.com/google-coral/pycoral/issues/156) · [4](https://docs.frigate.video/frigate/hardware)
- **Popularity:** 402 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/google-coral/pycoral/issues/85) · [2](https://github.com/google-coral/pycoral/issues/34) · [3](https://github.com/google-coral/pycoral/issues/57) · [4](https://github.com/google-coral/pycoral/issues/110)

## Where to watch

- Frigate hardware and detector docs
- airockchip/rknn-toolkit2 and rknn-llm issues
- Hailo community forum
- Mesa teflon and Rocket driver (docs.kernel.org/accel)
- Raspberry Pi AI HAT+ and AI Camera docs
- google-ai-edge/LiteRT
- r/RockchipNPU and r/selfhosted
