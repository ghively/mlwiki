# Microcontroller model compilers and quantisers

*Family: [Tiny, TinyML & on-device](README.md) · 27 entries · maturity: mature · researched 2026-12-02*

Turns a trained model into a tiny, quantised C or runtime package that fits in kilobytes of flash and RAM on a microcontroller or small NPU.

**Uses:** deploying keyword spotting, vision and sensor models on MCUs; quantising models to int8 or lower; generating dependency-free C inference code; benchmarking MCU AI hardware

## State of play

TensorFlow Lite for Microcontrollers (now under Google's LiteRT umbrella) with Arm's CMSIS-NN kernels is the default open runtime and is actively developed (new compression and DECODE operators in 2025 to 2026). Newer paths are ExecuTorch with Arm Ethos-U or Cortex-M backends, Apache TVM, IREE, and a wave of small ahead-of-time compilers that emit plain C (onnx2c, emlearn for classical models, Z-Ant in Zig, MicroFlow in Rust). Vendors ship their own full stacks: ST Edge AI Core and Model Explorer, Espressif ESP-DL with ESP-PPQ, TI's edgeai-tensorlab, Ambiq neuralSPOT, and Edge Impulse and NanoEdge as hosted or desktop AutoML. Research compilers (MCUNet and TinyEngine, EdgeML SeeDot) are influential but have gone quiet. Quantisation tools for training are Brevitas, QKeras, TensorFlow Model Optimization Toolkit and TinyNeuralNetwork. Common pain points are non-bit-exact outputs between desktop and MCU, missing operators, and dependence on a specific chip family. Vendor toolchains churn: Silicon Labs archived its MLTK in August 2026, while Sony, ADI and Edge Impulse tools remain active.

## What's still missing

No single open toolchain covers quantise, compile and verify across vendors with bit-exact checks. Operator coverage for modern small transformers on MCUs is thin. Several well-known academic tools (MCUNet, EdgeML, uTensor) have stopped moving.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ADI ai8x-training and ai8x-synthesis (MAX78000/MAX78002)](#adi-ai8x-training-and-ai8x-synthesis-max78000max78002) | library | 0 MB | ≤16 GB | mcu, npu | Apache-2.0 | maintained |
| [Ambiq neuralSPOT (and neuralSPOT-X)](#ambiq-neuralspot-and-neuralspot-x) | library | 0 MB | ≤16 GB | mcu | BSD | active |
| [Apache TVM (microTVM and ahead-of-time compilation)](#apache-tvm-microtvm-and-ahead-of-time-compilation) | library | 0 MB | ≤16 GB | mcu, cpu, nvidia, phone | Apache-2.0 | active |
| [Brevitas and QKeras (quantisation-aware training)](#brevitas-and-qkeras-quantisation-aware-training) | library | 2 GB | ≤16 GB | cpu, nvidia | BSD (Brevitas) and Apache-2.0 (QKeras) | maintained |
| [CMSIS-NN](#cmsis-nn) | library | 0 MB | ≤16 GB | mcu | Apache-2.0 | active |
| [Edge Impulse (EON compiler and EON Tuner)](#edge-impulse-eon-compiler-and-eon-tuner) | tool-app | 0 MB | ≤16 GB | mcu, cpu, phone, npu | Hosted platform; free Developer plan for prototyping, paid Enterprise for production and distribution; exported SDK BSD | active |
| [emlearn](#emlearn) | library | 0 MB | ≤16 GB | mcu | MIT | active |
| [ESP-DL and ESP-PPQ](#esp-dl-and-esp-ppq) | library | 0 MB | ≤16 GB | mcu | MIT (ESP-DL), Apache-2.0 (ESP-PPQ and ESP-NN) | active |
| [ExecuTorch (microcontroller backends)](#executorch-microcontroller-backends) | library | 0 MB | ≤16 GB | mcu, phone, cpu, npu | BSD | active |
| [IREE](#iree) | library | 1 MB | ≤16 GB | mcu, cpu, nvidia, phone | Apache-2.0 | active |
| [LiteRT converter and quantisation tooling](#litert-converter-and-quantisation-tooling) | library | 2 GB | ≤16 GB | phone, cpu, npu | Apache-2.0 | active |
| [MicroFlow](#microflow) | library | 0 MB | ≤16 GB | mcu | no licence file found at the repo root (check Cargo metadata) | active |
| [MLPerf Tiny benchmark suite](#mlperf-tiny-benchmark-suite) | library | 0 MB | ≤16 GB | mcu | Apache-2.0 | maintained |
| [NanoEdge AI Studio](#nanoedge-ai-studio) | tool-app | 0 MB | ≤16 GB | mcu | ST proprietary freeware desktop tool; check ST's licence | active |
| [onnx2c](#onnx2c) | library | 0 MB | ≤16 GB | mcu | BSD-style (see repo LICENSE) | active |
| [Sony Model Compression Toolkit (MCT)](#sony-model-compression-toolkit-mct) | library | 2 GB | ≤16 GB | npu, mcu, cpu | Apache-2.0 | active |
| [ST Edge AI Core, Model Zoo and Model Explorer](#st-edge-ai-core-model-zoo-and-model-explorer) | tool-app | 0 MB | ≤16 GB | mcu, npu | Core tool is proprietary freeware for STM32; model-zoo services scripts are Apache-2.0; models use ST licences | active |
| [TensorFlow Lite for Microcontrollers (TFLM)](#tensorflow-lite-for-microcontrollers-tflm) | library | 0 MB | ≤16 GB | mcu | Apache-2.0 | active |
| [TensorFlow Model Optimization Toolkit and TinyNeuralNetwork](#tensorflow-model-optimization-toolkit-and-tinyneuralnetwork) | library | 2 GB | ≤16 GB | cpu, nvidia, mcu | Apache-2.0 (TF MOT) and MIT (TinyNeuralNetwork) | maintained |
| [TI edgeai-tensorlab](#ti-edgeai-tensorlab) | library | 2 GB | ≤16 GB | mcu, npu | BSD | active |
| [Z-Ant](#z-ant) | library | 0 MB | ≤16 GB | mcu | Apache-2.0 | active |
| [Glow and tinymlgen (legacy converters)](#glow-and-tinymlgen-legacy-converters) | library | 0 MB | ≤16 GB | mcu, cpu | Apache-2.0 (Glow); tinymlgen repo licence not detected | superseded |
| [MCUNet and TinyEngine](#mcunet-and-tinyengine) | library | 0 MB | ≤16 GB | mcu | MIT | stale |
| [Microsoft EdgeML (Bonsai, ProtoNN, FastGRNN, SeeDot)](#microsoft-edgeml-bonsai-protonn-fastgrnn-seedot) | library | 0 MB | ≤16 GB | mcu | MIT | stale |
| [NNoM](#nnom) | library | 0 MB | ≤16 GB | mcu | Apache-2.0 | stale |
| [Silicon Labs Machine Learning Toolkit (MLTK)](#silicon-labs-machine-learning-toolkit-mltk) | library | 0 MB | ≤16 GB | mcu | Zlib | stale |
| [uTensor](#utensor) | library | 0 MB | ≤16 GB | mcu | Apache-2.0 | stale |

## Entries

### ADI ai8x-training and ai8x-synthesis (MAX78000/MAX78002)

**library** · by Analog Devices · needs about 0 MB of memory (estimate) · runs on mcu, npu · licence: Apache-2.0 · released 2020 · maintained

- **What it does:** Training and code-generation tools for the hardware CNN accelerator on ADI MAX78000 and MAX78002 microcontrollers.
- **Good at:** Runs small CNNs on a milliwatt-class accelerator with quantisation-aware training.
- **Weak at:** Locked to two ADI chips.
- **Research note (no link, unverified):** Repo shows about 117 stars and 100+ forks; niche but actively forked.
- **Links:** [Repo](https://github.com/analogdevicesinc/ai8x-training)
- **Popularity:** 117 GitHub stars · licence on record: Apache-2.0

### Ambiq neuralSPOT (and neuralSPOT-X)

**library** · by Ambiq · needs about 0 MB of memory (estimate) · runs on mcu · licence: BSD · released 2022 · active

- **What it does:** Ambiq's AI SDK for its ultra-low-power Apollo MCUs; the README now points to a modular successor, neuralSPOT-X.
- **Good at:** Reference firmware modules for always-on AI on Ambiq silicon.
- **Weak at:** Ambiq only; migration to the new SDK in progress.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/AmbiqAI/neuralSPOT)
- **Popularity:** 62 GitHub stars · licence on record: BSD-3-Clause

### Apache TVM (microTVM and ahead-of-time compilation)

**library** · by Apache Software Foundation · needs about 0 MB of memory (estimate) · runs on mcu, cpu, nvidia, phone · licence: Apache-2.0 · released 2016 · active

- **What it does:** An open machine-learning compiler that generates optimised code for many targets, including microcontroller deployment paths.
- **Good at:** Compiler-level optimisation and many backends.
- **Weak at:** Steeper learning curve; the research could not confirm the current status of the microcontroller-specific docs.
- **What people say:** Commenters describe ML compilers such as Apache TVM as taking a trained model's graph and generating specialised kernels, which one says can beat generic PyTorch or TensorFlow kernels with relative ease.
- **Links:** [Repo](https://github.com/apache/tvm)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44145235) · [2](https://news.ycombinator.com/item?id=44151956)
- **Popularity:** 13,936 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42384523)

### Brevitas and QKeras (quantisation-aware training)

**library** · by AMD Research; Google · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD (Brevitas) and Apache-2.0 (QKeras) · released 2019 · maintained

- **What it does:** Brevitas gives PyTorch both post-training quantisation and quantisation-aware training with low-bit weights; QKeras adds drop-in quantised Keras layers. Both feed FPGA and MCU flows such as FINN and hls4ml.
- **Good at:** Low-bit (below 8) training for extremely small deployments.
- **Weak at:** Research-oriented; output must be converted for a specific runtime.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/Xilinx/brevitas) · [Home](https://github.com/google/qkeras)
- **Popularity:** 1,605 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Brevitas is a PyTorch library for neural network quantization, with support for both *post-training quantization (PTQ)* and *quantization-aware training (QAT)*.” [source](https://github.com/Xilinx/brevitas)

### CMSIS-NN

**library** · by Arm · needs about 0 MB of memory (estimate) · runs on mcu · licence: Apache-2.0 · released 2018 · active

- **What it does:** Optimised neural-network kernels for Arm Cortex-M that follow the TFLite int8 and int16 quantisation spec and are bit-exact with TFLM reference kernels in most cases; experimental float32 and float16 APIs were added.
- **Good at:** Big speedups on Cortex-M with minimal memory; used under TFLM, TinyEngine and vendor stacks.
- **Weak at:** Arm only; not a full runtime.
- **What people say:** TinyEngine users report mismatches between CMSIS-NN output and hand calculations, which is a recurring bit-exactness complaint.
- **Links:** [Repo](https://github.com/ARM-software/CMSIS-NN)
- **Discussion:** [1](https://github.com/mit-han-lab/tinyengine/issues/37)
- **Popularity:** 464 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=22307840) · [2](https://news.ycombinator.com/item?id=22307021) · [3](https://news.ycombinator.com/item?id=24758054)

### Edge Impulse (EON compiler and EON Tuner)

**tool-app** · by Edge Impulse (Qualcomm) · needs about 0 MB of memory (estimate) · runs on mcu, cpu, phone, npu · licence: Hosted platform; free Developer plan for prototyping, paid Enterprise for production and distribution; exported SDK BSD · released 2019 · active

- **What it does:** Hosted studio with a compiler that reduces RAM and flash versus an interpreter and an AutoML search for DSP plus model combos that fit a device budget; also exports to Rust, C++ and many boards.
- **Good at:** Fastest path from data to firmware across many boards.
- **Weak at:** Closed service; free tier compute and project limits; Qualcomm ownership since 2025.
- **What people say:** A Hacker News user said they could not overstate how amazing Edge Impulse is for newcomers to embedded ML.
- **Links:** [Repo](https://github.com/edgeimpulse/example-standalone-inferencing) · [Home](https://edgeimpulse.com/pricing)
- **Discussion:** [1](https://news.ycombinator.com/item?id=27324844) · [2](https://news.ycombinator.com/item?id=43318195)
- **Popularity:** 41 GitHub stars · licence on record: BSD-3-Clause-Clear
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41101076) · [2](https://news.ycombinator.com/item?id=41086380)

### emlearn

**library** · by community (Jon Nordby) · needs about 0 MB of memory (estimate) · runs on mcu · licence: MIT · released 2018 · active

- **What it does:** Converts scikit-learn and Keras models (random forests, decision trees, MLPs, anomaly detectors) to portable C99 code without dynamic allocation, starting from about 2 kB of flash and 50 bytes of RAM.
- **Good at:** The go-to option for classical models and small MLPs on MCUs; fixed-point trees.
- **Weak at:** Limited neural support; tree size limit of about 32K nodes caught a user.
- **What people say:** GitHub issues show users asking how to use fixed point (answer: it works for tree models once inputs are scaled to integers) and hitting overflow with very large random forests.
- **Links:** [Repo](https://github.com/emlearn/emlearn) · [Home](https://emlearn.readthedocs.io/en/latest/)
- **Discussion:** [1](https://github.com/emlearn/emlearn/issues/75) · [2](https://github.com/emlearn/emlearn/issues/80)
- **Popularity:** 777 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44910622) · [2](https://news.ycombinator.com/item?id=44754376) · [3](https://news.ycombinator.com/item?id=44019845)

### ESP-DL and ESP-PPQ

**library** · by Espressif · needs about 0 MB of memory (estimate) · runs on mcu · licence: MIT (ESP-DL), Apache-2.0 (ESP-PPQ and ESP-NN) · released 2020 · active

- **What it does:** ESP-DL is the inference framework for ESP chips; ESP-PPQ quantises ONNX, PyTorch or TensorFlow models into the ESP-DL format with chip-specific rules; ESP-NN supplies optimised kernels for ESP32-S3, P4 and others.
- **Good at:** The right stack for ESP32-S3 and P4 vision and audio models; all of it is open source.
- **Weak at:** ESP-specific.
- **What people say:** A 2023 Hacker News demo of an AI camera on a 3-dollar ESP32 drew sceptical questions about real frame rates and resolution.
- **Links:** [Repo](https://github.com/espressif/esp-dl) · [Home](https://github.com/espressif/esp-ppq)
- **Discussion:** [1](https://news.ycombinator.com/item?id=34632571)
- **Popularity:** 1,248 GitHub stars · licence on record: MIT

### ExecuTorch (microcontroller backends)

**library** · by Meta (PyTorch) · needs about 0 MB of memory (estimate) · runs on mcu, phone, cpu, npu · licence: BSD · released 2023 · active

- **What it does:** PyTorch's native edge stack: capture a model with torch.export, quantise and delegate to a backend, including Arm Ethos-U NPUs and Cortex-M targets, and run via a small C++ runtime.
- **Good at:** PyTorch-native path to Ethos-U boards (Arm publishes int8 ExecuTorch models for the Alif E8); extremely active.
- **Weak at:** Younger than TFLM; microcontroller footprint is larger than minimal interpreters.
- **Research note (no link, unverified):** Arm and Alif model uploads show real MCU-class use.
- **Links:** [Repo](https://github.com/pytorch/executorch) · [Home](https://huggingface.co/Arm/qai-quicksrnetsmall-int8-ethos-u-executorch-alif-dk-e8)
- **Popularity:** 5,209 GitHub stars · 90 recent downloads · licence on record: bsd-3-clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48655974) · [2](https://news.ycombinator.com/item?id=49248246)

### IREE

**library** · by IREE community (originally Google) · needs about 1 MB of memory (estimate) · runs on mcu, cpu, nvidia, phone · licence: Apache-2.0 · released 2019 · active

- **What it does:** An MLIR-based compiler and runtime that lowers models to a unified IR from datacenter to mobile and embedded targets.
- **Good at:** Modern compiler architecture and very active development.
- **Weak at:** Embedded paths are less documented than TFLM.
- **What people say:** One commenter reports building a Lean 4 framework that compiles to StableHLO MLIR and runs on GPU through IREE.
- **Links:** [Repo](https://github.com/iree-org/iree) · [Home](https://iree.dev/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48088624)
- **Popularity:** 4,041 GitHub stars · licence on record: Apache-2.0

### LiteRT converter and quantisation tooling

**library** · by Google · needs about 2 GB of memory (estimate) · runs on phone, cpu, npu · licence: Apache-2.0 · released 2017 · active

- **What it does:** Google's on-device runtime (formerly TensorFlow Lite) whose converter and int8 quantisation specification are what TFLM and CMSIS-NN consume.
- **Good at:** The common upstream format for MCU models; nightly wheel builds.
- **Weak at:** Training-side tooling now lives in several different repos.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/google-ai-edge/LiteRT)
- **Popularity:** 3,642 GitHub stars · licence on record: Apache-2.0

### MicroFlow

**library** · by community (Matteo Carnelos) · needs about 0 MB of memory (estimate) · runs on mcu · licence: no licence file found at the repo root (check Cargo metadata) · released 2024 · active

- **What it does:** A Rust compiler-based TinyML inference engine from a master's thesis at the University of Padova, built for embedded systems.
- **Good at:** Memory-safe Rust approach with ahead-of-time generation.
- **Weak at:** Thesis-origin project; small user base.
- **Links:** [Repo](https://github.com/matteocarnelos/microflow-rs)
- **Popularity:** 199 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “MicroFlow is a robust and efficient TinyML inference engine designed for deploying machine learning models on embedded systems.” [source](https://github.com/matteocarnelos/microflow-rs)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=39020641)

### MLPerf Tiny benchmark suite

**library** · by MLCommons · needs about 0 MB of memory (estimate) · runs on mcu · licence: Apache-2.0 · released 2021 · maintained

- **What it does:** Reference models and benchmarking code for keyword spotting, visual wake words, image classification and anomaly detection on microcontrollers, built on TFLM.
- **Good at:** Lets you compare compilers and chips on equal footing; ships quantised reference models.
- **Weak at:** Reference models are small and dated.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/mlcommons/tiny)
- **Popularity:** 493 GitHub stars · licence on record: Apache-2.0

### NanoEdge AI Studio

**tool-app** · by STMicroelectronics · needs about 0 MB of memory (estimate) · runs on mcu · licence: ST proprietary freeware desktop tool; check ST's licence · released unknown · active

- **What it does:** Desktop AutoML that benchmarks many small models on sensor data and exports a compact static library for classification, anomaly detection and regression.
- **Good at:** Smallest generated footprints for sensor-only tasks.
- **Weak at:** Closed; details here are from general knowledge because ST's page timed out.
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=39026247)

### onnx2c

**library** · by community (kraiskil) · needs about 0 MB of memory (estimate) · runs on mcu · licence: BSD-style (see repo LICENSE) · released 2019 · active

- **What it does:** An ONNX-to-C compiler that emits a single C file with compile-time allocated buffers and no library dependency beyond the standard maths library.
- **Good at:** Dependency-free C that any toolchain can compile.
- **Weak at:** Float-oriented; floating-point hardware recommended.
- **What people say:** One commenter recommends onnx2c as a route for targeting ONNX models on microcontrollers.
- **Links:** [Repo](https://github.com/kraiskil/onnx2c)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43895634)
- **Popularity:** 429 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Onnx2c is a ONNX to C compiler.” [source](https://github.com/kraiskil/onnx2c)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Onnx2c's target is "Tiny ML", meaning running the inference on microcontrollers.” [source](https://github.com/kraiskil/onnx2c)

### Sony Model Compression Toolkit (MCT)

**library** · by Sony Semiconductor · needs about 2 GB of memory (estimate) · runs on npu, mcu, cpu · licence: Apache-2.0 · released 2022 · active

- **What it does:** A PyTorch and Keras toolkit for post-training quantisation, gradient-based and quantisation-aware training, mixed precision and pruning, tested against Sony IMX500 converter versions.
- **Good at:** Hardware-aware quantisation for the IMX500 AI camera and other targets.
- **Weak at:** Needs a pre-trained float model; target platform rules are version-sensitive.
- **Research note (no link, unverified):** Repo is maintained with about 1,500 commits and a CI matrix per converter release; few forum discussions seen.
- **Links:** [Repo](https://github.com/sony/model_optimization)
- **Popularity:** 452 GitHub stars · licence on record: Apache-2.0

### ST Edge AI Core, Model Zoo and Model Explorer

**tool-app** · by STMicroelectronics · needs about 0 MB of memory (estimate) · runs on mcu, npu · licence: Core tool is proprietary freeware for STM32; model-zoo services scripts are Apache-2.0; models use ST licences · released 2019 · active

- **What it does:** Converts and quantises models for STM32 (including the STM32N6 NPU), with a zoo covering HAR, audio events, hand posture, pose, detection, depth and speech enhancement, now browsed through the ST Edge AI Model Explorer.
- **Good at:** The most complete vendor path with ready models for many tasks and YAML-driven train, quantise, benchmark, deploy services.
- **Weak at:** ST-only; the old modelzoo repo is deprecated in favour of the Explorer.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/STMicroelectronics/stm32ai-modelzoo-services) · [Home](https://edgeai.st.com/model-explorer/models)
- **Popularity:** 174 GitHub stars

### TensorFlow Lite for Microcontrollers (TFLM)

**library** · by Google · needs about 0 MB of memory (estimate) · runs on mcu · licence: Apache-2.0 · released 2019 · active

- **What it does:** The standard interpreter-based runtime for running quantised LiteRT/TFLite models on bare-metal Cortex-M, Xtensa, RISC-V and DSP targets in tens of kilobytes.
- **Good at:** The widest hardware and kernel support and the most tutorials; actively maintained with recent compression and DECODE operator work.
- **Weak at:** Interpreter overhead and flash use versus ahead-of-time compilers; operator gaps.
- **What people say:** The engineer who launched TFLM at Google says TinyML is an unsexy but pervasive field; another HN commenter was surprised TFLite was used instead of handwritten C. Others say TinyML is hard to get excited about because use cases are dull or hidden.
- **Links:** [Repo](https://github.com/tensorflow/tflite-micro) · [Home](https://github.com/google-ai-edge/LiteRT)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39014866) · [2](https://news.ycombinator.com/item?id=35439326)
- **Popularity:** 3,174 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “TensorFlow Lite for Microcontrollers is designed to run deep learning models on bare-metal systems, DSPs, and microcontrollers with limited memory (tens to hundreds of kilobytes).” [source](https://github.com/tensorflow/tflite-micro)
- **When to use it, from the project's page** (picked by a model, not rewritten): “TensorFlow Lite for Microcontrollers is designed to run deep learning models on bare-metal systems, DSPs, and microcontrollers with limited memory (tens to hundreds of kilobytes).” [source](https://github.com/tensorflow/tflite-micro)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=39020641) · [2](https://news.ycombinator.com/item?id=34634098)

### TensorFlow Model Optimization Toolkit and TinyNeuralNetwork

**library** · by Google; Alibaba · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, mcu · licence: Apache-2.0 (TF MOT) and MIT (TinyNeuralNetwork) · released 2019 · maintained

- **What it does:** TF MOT offers Keras quantisation and weight-pruning APIs; TinyNeuralNetwork is a PyTorch compression framework with pruning, quantisation and conversion used in Alibaba deployments.
- **Good at:** Mainstream paths to int8 models for TFLite and MCU converters.
- **Weak at:** Not MCU-specific; output formats vary.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/tensorflow/model-optimization) · [Home](https://github.com/alibaba/TinyNeuralNetwork)
- **Popularity:** 1,587 GitHub stars · licence on record: Apache-2.0

### TI edgeai-tensorlab

**library** · by Texas Instruments · needs about 2 GB of memory (estimate) · runs on mcu, npu · licence: BSD · released 2023 · active

- **What it does:** TI's open toolkit for training, quantising, compiling and benchmarking models for its edge AI parts, with a model zoo and a 2026 release tied to TIDL tools.
- **Good at:** End-to-end open training to deployment for TI parts.
- **Weak at:** TI hardware only.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/TexasInstruments/edgeai-tensorlab)
- **Popularity:** 98 GitHub stars

### Z-Ant

**library** · by Z-Ant Foundation (Politecnico di Milano origins) · needs about 0 MB of memory (estimate) · runs on mcu · licence: Apache-2.0 · released 2024 · active

- **What it does:** A Zig-based ONNX compiler producing a single static library with static memory planning, quantisation and pruning for ARM Cortex-M, RISC-V and x86.
- **Good at:** Zero dependencies and static planning that fixes memory at compile time.
- **Weak at:** Young project with a limited operator set (about 30).
- **Research note (no link, unverified):** Development discussion is mostly in pull requests (static memory planning, output-shape refactors).
- **Links:** [Repo](https://github.com/ZantFoundation/Z-Ant)
- **Popularity:** 391 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “It inputs standard ONNX models and outputs deterministic, static libraries written in Zig/C that are ready for integration into bare-metal firmware.” [source](https://github.com/ZantFoundation/Z-Ant)

### Glow and tinymlgen (legacy converters)

**library** · by PyTorch (Glow); community (eloquentarduino) · needs about 0 MB of memory (estimate) · runs on mcu, cpu · licence: Apache-2.0 (Glow); tinymlgen repo licence not detected · released 2018 · superseded

- **What it does:** Glow was PyTorch's ahead-of-time ML compiler (with bundles for Arm); tinymlgen simply exports a TFLite model as a C array for Arduino.
- **Good at:** Historical reference points for AOT compilation and the simplest Arduino export.
- **Weak at:** Both stale (Glow last commit May 2024, tinymlgen 2020).
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/pytorch/glow) · [Home](https://github.com/eloquentarduino/tinymlgen)
- **Popularity:** 3,317 GitHub stars · licence on record: Apache-2.0

### MCUNet and TinyEngine

**library** · by MIT HAN Lab · needs about 0 MB of memory (estimate) · runs on mcu · licence: MIT · released 2020 · stale

- **What it does:** A co-designed pair: TinyNAS searches networks that fit an MCU's memory and TinyEngine is a code-generating inference library (including patch-based inference and on-device training) that cuts SRAM use.
- **Good at:** Fits larger models into tiny SRAM through memory scheduling; influential research.
- **Weak at:** Needs Cortex-M4 or M7 DSP features; last commits in 2024.
- **What people say:** Issues show users wanting build guidance for non-STM32 chips and the maintainers saying it depends on Arm DSP instructions; there are also reports of results differing from the Python model.
- **Links:** [Repo](https://github.com/mit-han-lab/tinyengine) · [Home](https://github.com/mit-han-lab/mcunet)
- **Discussion:** [1](https://github.com/mit-han-lab/tinyengine/issues/1) · [2](https://news.ycombinator.com/item?id=32653936)
- **Popularity:** 969 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “MCUNet is a system-algorithm co-design framework for tiny deep learning on microcontrollers.” [source](https://github.com/mit-han-lab/tinyengine)

### Microsoft EdgeML (Bonsai, ProtoNN, FastGRNN, SeeDot)

**library** · by Microsoft Research India · kilobytes params · needs about 0 MB of memory (estimate) · runs on mcu · licence: MIT · released 2018 · stale

- **What it does:** Algorithms designed to fit in a few kilobytes (a tree classifier, a prototype nearest-neighbour model, tiny gated RNN cells, DROCC one-class anomaly detection), SeeDot float-to-fixed quantisation, and application demos such as GesturePod gestures and a multi-scale RNN for radar data.
- **Good at:** Models that run in KB of RAM on an Arduino-class board.
- **Weak at:** Last commit in late 2022; research toolchain.
- **Links:** [Repo](https://github.com/microsoft/EdgeML)
- **Popularity:** 1,698 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=15477156)

### NNoM

**library** · by community (majianjia) · needs about 0 MB of memory (estimate) · runs on mcu · licence: Apache-2.0 · released 2019 · stale

- **What it does:** A high-level inference library that deploys a Keras model to an MCU with one line of code, supporting Inception, ResNet and DenseNet-style structures and CMSIS-NN backends.
- **Good at:** Simple Keras-to-C workflow.
- **Weak at:** Last commit April 2024.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/majianjia/nnom) · [Home](https://majianjia.github.io/nnom/)
- **Popularity:** 1,169 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “NNoM is a high-level inference Neural Network library specifically for microcontrollers.” [source](https://github.com/majianjia/nnom)

### Silicon Labs Machine Learning Toolkit (MLTK)

**library** · by Silicon Labs · needs about 0 MB of memory (estimate) · runs on mcu · licence: Zlib · released 2021 · stale

- **What it does:** A Python package for training, quantising, profiling and generating audio features for Silicon Labs EFR32 chips on TensorFlow Lite Micro.
- **Good at:** Complete audio keyword spotting and sensor workflows for one vendor.
- **Weak at:** The repo was archived read-only in August 2026 and Silicon Labs points users to its AI/ML Extension instead.
- **Research note (no link, unverified):** The README itself states it is no longer supported; treat it as legacy reference.
- **Links:** [Repo](https://github.com/SiliconLabs/mltk)
- **Popularity:** 62 GitHub stars

### uTensor

**library** · by uTensor community · needs about 0 MB of memory (estimate) · runs on mcu · licence: Apache-2.0 · released 2017 · stale

- **What it does:** An early extremely light inference framework for Arm targets with a runtime library and an offline translation tool.
- **Good at:** Historical importance; tiny core runtime.
- **Weak at:** Last commit in late 2023; overtaken by TFLM and CMSIS-NN.
- **What people say:** A 2017 Hacker News post about TensorFlow on a 256 KB microcontroller drew a long discussion at launch.
- **Links:** [Repo](https://github.com/uTensor/uTensor)
- **Discussion:** [1](https://news.ycombinator.com/item?id=15623739)
- **Popularity:** 1,936 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=18761018) · [2](https://news.ycombinator.com/item?id=17287570)

## Where to watch

- tensorflow/tflite-micro and google-ai-edge/LiteRT releases
- pytorch/executorch release notes
- Arm developer AI Model Optimizer and Ethos-U tooling
- ST Edge AI Model Explorer
- Espressif esp-dl and esp-ppq
- tinyML Foundation talks and Harvard TinyML course
- MLCommons Tiny submissions
