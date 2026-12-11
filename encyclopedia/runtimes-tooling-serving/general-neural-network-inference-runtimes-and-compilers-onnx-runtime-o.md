# General neural-network inference runtimes and compilers (ONNX Runtime, OpenVINO, TensorRT, TVM, IREE, ncnn, MNN)

*Family: [Runtimes, tooling & serving](README.md) · 18 entries · maturity: mature · researched 2026-12-10*

Runs an already-trained network on a given device by loading a model file and executing it through optimised kernels or compiled code.

**Uses:** Serving one exported ONNX model on an NVIDIA workstation with the TensorRT or CUDA execution provider.; Running an image classifier on an Intel laptop NPU through OpenVINO.; Shipping a small vision model inside a phone app with ncnn or MNN.; Compiling a model for a microcontroller or a WebGPU browser target with Apache TVM.; Running an ONNX model fully client-side in a web page with onnxruntime-web.

## State of play

ONNX is the common exchange format, and ONNX Runtime is the most widely used general runtime because it hands work to vendor execution providers. On NVIDIA hardware TensorRT is the usual high-performance choice, and on Intel hardware OpenVINO plays the same role. Compilers such as Apache TVM and IREE target more hardware, including microcontrollers and browsers, but need more setup. Mobile-first runtimes (ncnn, MNN, LiteRT) are small and dependency-light, while Windows ML and DirectML cover Windows GPUs and NPUs. The large language model runtimes are a separate category in this catalog.

## What's still missing

Operator coverage still lags for newly released architectures, so exports often need custom ops or fall back to CPU. Engine files are tied to the hardware and runtime version they were built with. The strongest vendor runtimes (TensorRT, OpenVINO's Intel build) carry proprietary or EULA terms, and the open source parts do not always cover the full path.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Apache TVM](#apache-tvm) | library | ? | ? | cpu, nvidia, amd, apple, phone, browser, mcu | Apache-2.0 | active |
| [Burn](#burn) | library | ? | ? | cpu, nvidia, amd, apple, browser | MIT OR Apache-2.0 | active |
| [Core ML Tools](#core-ml-tools) | library | ? | ? | apple | BSD-3-Clause | active |
| [DirectML](#directml) | library | ? | ? | nvidia, amd, cpu, npu | unknown | maintained |
| [Hugging Face Optimum](#hugging-face-optimum) | tool-app | ? | ? | cpu, nvidia, amd | Apache-2.0 | active |
| [IREE](#iree) | library | ? | ? | cpu, nvidia, amd, phone, browser | Apache-2.0 WITH LLVM-exception | active |
| [LiteRT (formerly TensorFlow Lite)](#litert-formerly-tensorflow-lite) | library | ? | ? | phone, cpu, npu | Apache-2.0 | active |
| [MNN](#mnn) | library | ? | ? | cpu, phone, apple, nvidia | BSD-3-Clause | active |
| [ncnn](#ncnn) | library | ? | ? | cpu, phone | BSD-3-Clause | active |
| [NVIDIA TensorRT](#nvidia-tensorrt) | library | ? | ? | nvidia | proprietary (NVIDIA SDK licence, free download) | active |
| [ONNX Runtime](#onnx-runtime) | library | ? | ? | cpu, nvidia, amd, apple, phone, browser, npu | MIT | active |
| [ONNX Runtime Web (onnxruntime-web)](#onnx-runtime-web-onnxruntime-web) | library | ? | ? | browser, cpu | MIT | active |
| [OpenCV DNN module](#opencv-dnn-module) | library | ? | ? | cpu, nvidia | Apache-2.0 | active |
| [OpenVINO](#openvino) | library | ? | ? | cpu, npu | Apache-2.0 | active |
| [Paddle Inference](#paddle-inference) | library | ? | ? | cpu, nvidia | Apache-2.0 | active |
| [torch.compile and AOTInductor](#torchcompile-and-aotinductor) | library | ? | ? | nvidia, amd, cpu, apple | BSD-3-Clause | active |
| [tract](#tract) | library | ? | ? | cpu, phone | MIT OR Apache-2.0 | active |
| [Windows ML (ONNX Runtime on Windows)](#windows-ml-onnx-runtime-on-windows) | library | ? | ? | nvidia, amd, cpu, npu | unknown | active |

## Entries

### Apache TVM

**library** · by Apache Software Foundation (originated at the University of Washington) · memory need unknown · runs on cpu, nvidia, amd, apple, phone, browser, mcu · licence: Apache-2.0 · released unknown · active

- **What it does:** Compiler stack that lowers models from many frameworks to tuned machine code for CPUs, GPUs, WebGPU and microcontrollers.
- **Good at:** Compiles one model to many targets, including microcontrollers through microTVM and browsers through WebGPU.
- **Weak at:** Tuning takes time per target, and setup is heavier than a pre-built runtime.
- **What people say:** Commenters describe TVM as a compiler stack that takes a framework's computation graph and generates kernels specialised to tensor shapes, which they say can beat generic PyTorch kernels. One notes that shape specialisation has long been an easy source of speedups.
- **Links:** [Repo](https://github.com/apache/tvm) · [Home](https://tvm.apache.org/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44145235) · [2](https://news.ycombinator.com/item?id=44151956)
- **Popularity:** 13,936 GitHub stars · licence on record: Apache-2.0

### Burn

**library** · by tracel-ai (community) · memory need unknown · runs on cpu, nvidia, amd, apple, browser · licence: MIT OR Apache-2.0 · released 2022-07 · active

- **What it does:** Rust deep learning framework with a tensor library, training and inference, and GPU backends through CubeCL.
- **Good at:** Rust-native training and inference with ONNX import through burn-onnx.
- **Weak at:** Younger ecosystem; the API still changes between releases.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/tracel-ai/burn) · [Home](https://burn.dev/)
- **Popularity:** 16,397 GitHub stars · licence on record: Apache-2.0

### Core ML Tools

**library** · by Apple · memory need unknown · runs on apple · licence: BSD-3-Clause · released 2017-06 · active

- **What it does:** Python converter that turns PyTorch, TensorFlow and ONNX models into Core ML packages that run on Apple devices.
- **Good at:** Produces Apple-native models that use the Neural Engine and GPU through the system runtime.
- **Weak at:** Converts only; the runtime is Apple's and only runs on Apple platforms.
- **What people say:** Commenters describe coremltools as the usual route for converting PyTorch models to Apple formats, and one says people go to great lengths to convert models rather than rewrite them. Others find the overlap between Core ML, Core AI and MLX confusing and say Apple's documentation does not explain their differences. One notes coreai-opt is the successor to coremltools for optimisation.
- **Links:** [Repo](https://github.com/apple/coremltools) · [Home](https://apple.github.io/coremltools/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45215061) · [2](https://news.ycombinator.com/item?id=46726698) · [3](https://news.ycombinator.com/item?id=48452712) · [4](https://news.ycombinator.com/item?id=48459443)
- **Popularity:** 5,467 GitHub stars · licence on record: BSD-3-Clause

### DirectML

**library** · by Microsoft · memory need unknown · runs on nvidia, amd, cpu, npu · licence: unknown · released unknown · maintained

- **What it does:** DirectX 12 machine learning API that runs ONNX Runtime's DirectML execution provider on any DirectX 12 GPU.
- **Good at:** Vendor-neutral GPU inference on Windows without CUDA.
- **Weak at:** In sustained engineering; new feature work has moved to Windows ML.
- **What people say:** Commenters describe DirectML as raw and hard to rely on. One game developer calls ONNX and DirectML promising but immature, and another reports that hardware vendors and Microsoft blamed each other over bugs. One says DirectML is now retired, and another says Microsoft's internal LLM team is a heavy user.
- **Links:** [Home](https://learn.microsoft.com/en-us/windows/ai/directml/dml-intro)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47572169) · [2](https://news.ycombinator.com/item?id=46563047) · [3](https://news.ycombinator.com/item?id=45407466) · [4](https://news.ycombinator.com/item?id=44854436)

### Hugging Face Optimum

**tool-app** · by Hugging Face · memory need unknown · runs on cpu, nvidia, amd · licence: Apache-2.0 · released 2021-09 · active

- **What it does:** Extension of Transformers that exports and optimises models for ONNX Runtime, OpenVINO, TensorRT and other backends.
- **Good at:** Exports Hub models to ONNX and applies graph optimisation or quantisation for a chosen backend.
- **Weak at:** Each backend has its own export path and coverage limits; it is a wrapper rather than a runtime.
- **What people say:** One thread reports a CSV parsing error, with pyarrow failing to read a value as int64, when running an Optimum Graphcore text-classification example on a local dataset.
- **Links:** [Repo](https://github.com/huggingface/optimum) · [Home](https://huggingface.co/docs/optimum/index)
- **Discussion:** [1](https://stackoverflow.com/questions/73292528)
- **Popularity:** 3,541 GitHub stars · licence on record: Apache-2.0

### IREE

**library** · by community (LF AI & Data Foundation sandbox project) · memory need unknown · runs on cpu, nvidia, amd, phone, browser · licence: Apache-2.0 WITH LLVM-exception · released unknown · active

- **What it does:** MLIR-based compiler and runtime that lowers ML programs to many backends and ships a small runtime for embedded and web targets.
- **Good at:** Portable compilation through MLIR with a small runtime footprint, useful for embedded and edge deployments.
- **Weak at:** Less turnkey than ONNX Runtime; model coverage depends on the MLIR import path.
- **What people say:** One commenter reports building a Lean 4 framework that compiles to StableHLO MLIR and runs on GPU through IREE.
- **Links:** [Repo](https://github.com/iree-org/iree) · [Home](https://iree.dev/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48088624)
- **Popularity:** 4,041 GitHub stars · licence on record: Apache-2.0

### LiteRT (formerly TensorFlow Lite)

**library** · by Google · memory need unknown · runs on phone, cpu, npu · licence: Apache-2.0 · released unknown · active

- **What it does:** Google's on-device runtime for TensorFlow Lite-format and converted models, with delegates for GPU and NPU hardware.
- **Good at:** Standard path to run models on Android and embedded devices with NPU delegates.
- **Weak at:** Conversion from other frameworks adds steps; the LLM-specific path is a separate runtime.
- **What people say:** Users ask how to convert and quantise custom YOLOX models to TFLite, and one reports that the ai-edge-torch tooling needed for this is only available on Linux, which blocks Windows users. Another asks how to call TFLite model signatures such as serving_default through InterpreterApi from Google Play Services, which exposes only run methods.
- **Links:** [Home](https://ai.google.dev/edge/litert)
- **Discussion:** [1](https://stackoverflow.com/questions/79710042) · [2](https://stackoverflow.com/questions/79914968)

### MNN

**library** · by Alibaba · memory need unknown · runs on cpu, phone, apple, nvidia · licence: BSD-3-Clause · released 2020-05 · active

- **What it does:** Lightweight inference engine from Alibaba that runs on mobile, desktop and embedded targets through backend-specific kernels.
- **Good at:** Mobile and desktop deployment with a Python package and an LLM-oriented sub-project (MNN-LLM).
- **Weak at:** Documentation is split across sites and is mainly in Chinese and English; fewer third-party tutorials than ONNX Runtime.
- **What people say:** One developer reports shipping an offline document-chat app on Android that runs a local LLM and embeddings through MNN on the phone's CPU.
- **Links:** [Home](https://mnn-docs.readthedocs.io/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47016560)

### ncnn

**library** · by Tencent · memory need unknown · runs on cpu, phone · licence: BSD-3-Clause · released 2021-05 · active

- **What it does:** Inference framework written in C++ with no third-party dependencies, aimed at mobile and embedded CPUs and Vulkan GPUs.
- **Good at:** Small, dependency-free library for phones and embedded boards, with a model converter from common frameworks.
- **Weak at:** Fewer server-GPU backends than ONNX Runtime or TensorRT.
- **What people say:** One 2019 commenter suggests running object detection with ncnn on a Raspberry Pi, expecting slow frame rates without a GPU and much faster speeds on a Jetson Nano.
- **Links:** [Repo](https://github.com/Tencent/ncnn) · [Home](https://ncnn.readthedocs.io/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=19532243)

### NVIDIA TensorRT

**library** · by NVIDIA · memory need unknown · runs on nvidia · licence: proprietary (NVIDIA SDK licence, free download) · released unknown · active

- **What it does:** NVIDIA's inference optimiser and runtime that builds fused, precision-tuned engines for a specific NVIDIA GPU and TensorRT version.
- **Good at:** Typically the highest-throughput option on NVIDIA GPUs for supported models; supports FP16, INT8 and FP8 precision paths.
- **Weak at:** Engines are tied to a GPU and TensorRT version, and the core SDK is not open source; the open-source parts are plugins and samples.
- **What people say:** One commenter quotes a company's description of its TensorRT-LLM serving stack as very fast on H100 GPUs.
- **Links:** [Home](https://developer.nvidia.com/tensorrt)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41461374)

### ONNX Runtime

**library** · by Microsoft (community contributors) · memory need unknown · runs on cpu, nvidia, amd, apple, phone, browser, npu · licence: MIT · released 2018-09 · active

- **What it does:** Cross-platform engine that runs ONNX graphs and hands supported subgraphs to hardware-specific execution providers (CUDA, TensorRT, DirectML, OpenVINO, QNN, CoreML and others).
- **Good at:** Broad hardware coverage behind one API; the same model file can run on CPU, NVIDIA, AMD, Apple and NPUs by changing the provider list.
- **Weak at:** Speed depends on the provider and on which operators fall back to CPU; the provider set differs by platform and version.
- **What people say:** Several commenters in 2026 noted that Microsoft's ONNX Runtime GitHub repositories went offline for a while and asked whether the project was dead. One commenter reports rebuilding an object tracker on ONNX Runtime so it runs locally without cloud APIs.
- **Links:** [Repo](https://github.com/microsoft/onnxruntime) · [Home](https://onnxruntime.ai)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50800409) · [2](https://news.ycombinator.com/item?id=50782446) · [3](https://news.ycombinator.com/item?id=50700847) · [4](https://news.ycombinator.com/item?id=50660658)

### ONNX Runtime Web (onnxruntime-web)

**library** · by Microsoft (community contributors) · memory need unknown · runs on browser, cpu · licence: MIT · released unknown · active

- **What it does:** JavaScript and WebAssembly build of ONNX Runtime that runs ONNX models in the browser, with a WebGPU or WebAssembly backend.
- **Good at:** Runs models fully client-side in a web page with no server, using the same ONNX files as the desktop runtime.
- **Weak at:** Browser memory limits and backend support vary; large models are constrained by what the browser allows.
- **What people say:** Commenters use ONNX Runtime Web to run small CNNs and pose models in the browser or a Chrome extension. One reports the WebAssembly runtime adds a few megabytes before the first inference and that a Chrome extension needed a CSP change to run wasm. Another reports noticeable latency and uneven WebGPU and WebAssembly support across browsers.
- **Links:** [Home](https://onnxruntime.ai/docs/tutorials/web/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48966097) · [2](https://news.ycombinator.com/item?id=48097478) · [3](https://news.ycombinator.com/item?id=47961598)

### OpenCV DNN module

**library** · by OpenCV · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 · released 2018-05 · active

- **What it does:** Inference module inside OpenCV that loads ONNX, Caffe, TensorFlow and Darknet models for vision tasks.
- **Good at:** Adds neural inference to an existing OpenCV pipeline with no extra runtime dependency.
- **Weak at:** Fewer model operators and slower than dedicated runtimes for large networks.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/opencv/opencv-python) · [Home](https://pypi.org/pypi/opencv-python/json)

### OpenVINO

**library** · by Intel (open-source project) · memory need unknown · runs on cpu, npu · licence: Apache-2.0 · released 2021-03 · active

- **What it does:** Intel's open-source inference toolkit that converts and optimises models for Intel CPUs and NPUs, with a plugin system for other devices.
- **Good at:** Strong on Intel CPUs and NPUs; ships model conversion and weight-compression tools (NNCF) and an ONNX Runtime execution provider.
- **Weak at:** Best fit is Intel hardware; the Intel-distributed build uses a separate EULA from the Apache-2.0 open-source build.
- **What people say:** One commenter reports that a llama.cpp server on a mixed NVIDIA setup pulled in the integrated GPU through OpenVINO, which slowed generation sharply, and says mixing OpenVINO and CUDA seems wrong. Another reports embedding a large archive on an Intel laptop's integrated GPU through OpenVINO.
- **Links:** [Repo](https://github.com/openvinotoolkit/openvino) · [Home](https://docs.openvino.ai/2025/index.html)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50607121) · [2](https://news.ycombinator.com/item?id=50290768)
- **Popularity:** 13,637 GitHub stars · licence on record: Apache-2.0

### Paddle Inference

**library** · by Baidu (PaddlePaddle project) · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 · released 2020-09 · active

- **What it does:** C++ and Python inference library for PaddlePaddle models with TensorRT and MKL-DNN integration.
- **Good at:** Deploys PaddlePaddle models on servers and workstations with optional TensorRT acceleration.
- **Weak at:** Mainly useful for PaddlePaddle-format models; documentation is largely in Chinese and English.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://paddle-inference.readthedocs.io/)

### torch.compile and AOTInductor

**library** · by PyTorch (Meta) · memory need unknown · runs on nvidia, amd, cpu, apple · licence: BSD-3-Clause · released 2023-03 · active

- **What it does:** PyTorch's graph compiler (Dynamo and Inductor) that generates fused kernels, plus AOTInductor, which packages a compiled model for deployment without Python.
- **Good at:** Speeds up PyTorch models in place and can export a compiled artifact for a C++ server.
- **Weak at:** Compile time is significant; dynamic shapes and some custom ops can fall back to eager mode.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://pytorch.org/docs/stable/torch.compiler.html)

### tract

**library** · by Sonos (open-source) · memory need unknown · runs on cpu, phone · licence: MIT OR Apache-2.0 · released 2018-11 · active

- **What it does:** Rust neural network inference engine for ONNX and TensorFlow models with a small, dependency-light core.
- **Good at:** Embedding inference in Rust or Python applications on CPUs and small devices.
- **Weak at:** TensorFlow 2 is not supported directly; models are converted to ONNX first.
- **What people say:** One 2019 commenter, from a company that uses Rust, points to an optimized neural network library it open-sourced, which is written in Rust.
- **Links:** [Repo](https://github.com/sonos/tract) · [Home](https://docs.rs/tract/latest/tract/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=19911149)

### Windows ML (ONNX Runtime on Windows)

**library** · by Microsoft · memory need unknown · runs on nvidia, amd, cpu, npu · licence: unknown · released unknown · active

- **What it does:** Windows-supplied runtime built on ONNX Runtime that downloads vendor execution providers for CPUs, GPUs and NPUs.
- **Good at:** Lets a Windows app target NVIDIA, AMD, Intel and Qualcomm hardware through one ONNX API without bundling providers.
- **Weak at:** Windows only; hardware-optimised providers need recent Windows 11 builds.
- **What people say:** One commenter complains that Windows ML's C++ and Python tooling is better than its C# support. Another describes it as vendor-neutral inference across CPUs, NPUs and GPUs.
- **Links:** [Home](https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/overview)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50639480) · [2](https://news.ycombinator.com/item?id=50027716)

## Where to watch

- <https://github.com/microsoft/onnxruntime/releases>
- <https://github.com/openvinotoolkit/openvino/releases>
- <https://onnxruntime.ai/docs/>
- <https://tvm.apache.org/docs/>
- <https://iree.dev/>
- <https://tvm.apache.org/>
