# FPGA machine-learning compilers (hls4ml, FINN, Brevitas)

*Family: [Tiny, TinyML & on-device](README.md) · 14 entries · maturity: moving-fast · researched 2026-12-02*

Compile quantized neural networks into FPGA firmware (high-level synthesis or dataflow accelerators) for very low latency or low power inference.

**Uses:** sub-microsecond physics triggers; tiny always-on edge inference; research on ultra-low-bit and logic-gate networks; streaming video/sensor pipelines on Zynq boards

## State of play

Three open stacks dominate: hls4ml (from CERN-rooted high-energy physics, Apache-2.0, Keras/PyTorch/ONNX to HLS), AMD's FINN (a Docker-only dataflow compiler for low-bit networks) and Brevitas (quantization-aware training in PyTorch that feeds FINN via QONNX). Newer research layers push further: LUT-based networks (LogicNets, PolyLUT, difflogic), distributed-arithmetic compilers (da4ml) and per-weight quantization (HGQ2). AMD's older Vitis AI and the Tensil accelerator project have gone quiet or been archived. Practitioners report long toolchain builds, version-specific breakage (FINN's HLS threshold layer failures in v0.10, resource usage surprises in hls4ml) and heavy dependence on proprietary vendor synthesis tools such as Vivado/Vitis even though the compilers are open.

## What's still missing

A fully open end-to-end flow from PyTorch to a deployable bitstream on a cheap open FPGA toolchain (without Vivado/Vitis) is still missing; best-supported targets are AMD parts.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Allo](#allo) | library | 8 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Brevitas](#brevitas) | library | 8 GB | ≤16 GB | nvidia, cpu, apple | BSD-style (repo reports no single SPDX id) | active |
| [da4ml](#da4ml) | library | 4 GB | ≤16 GB | cpu | LGPL-3.0 | active |
| [difflogic (differentiable logic gate networks)](#difflogic-differentiable-logic-gate-networks) | library | 4 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [FINN](#finn) | library | 16 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [finn-examples](#finn-examples) | library | 1 GB | ≤16 GB | cpu | BSD-3-Clause | maintained |
| [HGQ2 (High Granularity Quantization)](#hgq2-high-granularity-quantization) | library | 8 GB | ≤16 GB | nvidia, cpu | LGPL-3.0 | active |
| [hls4ml](#hls4ml) | library | 8 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [PYNQ](#pynq) | library | 1 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [QONNX](#qonnx) | library | 1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [LogicNets](#logicnets) | library | 8 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | stale |
| [PolyLUT](#polylut) | library | 8 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | stale |
| [Tensil](#tensil) | library | 2 GB | ≤16 GB | cpu | see repo (archived, no single SPDX id) | superseded |
| [Vitis AI (DPU stack)](#vitis-ai-dpu-stack) | library | 16 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |

## Entries

### Allo

**library** · by Cornell Zhang Group · needs about 8 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2024 · active

- **What it does:** A Python-embedded accelerator design and programming framework (PLDI 2024) for composing and optimising FPGA kernels, including ML operators.
- **Good at:** Hardware-aware schedule composition for custom FPGA accelerators.
- **Weak at:** Research framework; not an ML model-to-bitfile flow.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/cornell-zhang/allo)
- **Popularity:** 435 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Allo is a Python-embedded, MLIR-based language and compiler designed to facilitate the modular and composable development of large-scale, high-performance machine learning accelerators.” “It provides a unified abstraction for both accelerator design and programming, enabling developers to express complex architectures in a structured and reusable manner.” [source](https://github.com/cornell-zhang/allo)

### Brevitas

**library** · by AMD (research project, not an official product) · needs about 8 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: BSD-style (repo reports no single SPDX id) · released 2018 · active

- **What it does:** PyTorch library for post-training quantization and quantization-aware training with fine control over bit widths for weights, activations and more; exports to QONNX for FINN and hls4ml-style flows.
- **Good at:** Arbitrary low-bit QAT feeding FPGA and other custom hardware flows.
- **Weak at:** Research project with a pinned PyTorch range; configuration is complex.
- **Research note (no link, unverified):** The tracker itself shows frequent pushes (last on the day of research).
- **Links:** [Repo](https://github.com/Xilinx/brevitas) · [Home](https://xilinx.github.io/brevitas/)
- **Popularity:** 1,605 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Brevitas is a PyTorch library for neural network quantization, with support for both *post-training quantization (PTQ)* and *quantization-aware training (QAT)*.” [source](https://github.com/Xilinx/brevitas)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=36588127)

### da4ml

**library** · by calad0i (community) · needs about 4 GB of memory (estimate) · runs on cpu · licence: LGPL-3.0 · released 2025-07 · active

- **What it does:** A light HLS-style compiler that generates low-latency, fully static dataflow kernels from quantized networks, using distributed arithmetic to remove multipliers from linear layers.
- **Good at:** Low-latency FPGA kernels with fewer resources than naive multiplier mapping; positioned as a simpler hls4ml alternative.
- **Weak at:** Only static, loop-free kernels; small project.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/calad0i/da4ml) · [Paper](https://arxiv.org/abs/2507.04535)
- **Popularity:** 32 GitHub stars · licence on record: LGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “As a static dataflow compiler, da4ml is specialized for kernels that are equivalent to a combinational or fully pipelined logic circuit, which means that the kernel has no loops or has only fully unrolled loops.” [source](https://github.com/calad0i/da4ml)

### difflogic (differentiable logic gate networks)

**library** · by Felix Petersen et al. · tiny to small params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2022 · maintained

- **What it does:** Trains networks whose neurons are learned choices among 16 logic gates by relaxing them to be differentiable; the resulting circuits map naturally to FPGAs or run fast on a CPU core. Last push Mar 2024.
- **Good at:** Extremely fast inference and a clean hardware mapping for small vision tasks.
- **Weak at:** Training is slow, CUDA-extension heavy; limited to small input sizes.
- **Links:** [Repo](https://github.com/Felix-Petersen/difflogic) · [Paper](https://arxiv.org/abs/2210.08277)
- **Popularity:** 827 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43444556)

### FINN

**library** · by AMD Research & Advanced Development · needs about 16 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2016 · active

- **What it does:** An experimental dataflow compiler that turns quantized networks (via ONNX/QONNX) into custom streaming accelerators for AMD FPGAs; only supported through Docker.
- **Good at:** Very high throughput and low latency from low-bit CNNs and MLPs on Zynq and Alveo boards.
- **Weak at:** Experimental; version upgrades break builds (HLS threshold layer errors in v0.10), and the HLS backend has stream-width limits that need folding changes or the RTL backend.
- **What people say:** A user whose v0.9 flow worked saw v0.10 fail at HLS IP generation; maintainers pointed to HLS's 8192-bit stream limit and suggested reducing parallelism or switching to the RTL backend, after which the user reported wrong outputs from the RTL layers.
- **Links:** [Repo](https://github.com/Xilinx/finn) · [Home](https://xilinx.github.io/finn/)
- **Discussion:** [1](https://github.com/Xilinx/finn/issues/1060) · [2](https://news.ycombinator.com/item?id=30643520)
- **Popularity:** 1,102 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “FINN is an experimental framework from Integrated Communications and AI Lab of AMD Research & Advanced Development to explore deep neural network inference on FPGAs.” [source](https://github.com/Xilinx/finn)

### finn-examples

**library** · by AMD · small CNNs and MLPs params · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2020 · maintained

- **What it does:** Prebuilt FINN accelerators and PYNQ examples for several quantized networks so you can run a bitfile before learning the compiler.
- **Good at:** A quick way to see FINN accelerators working on a supported board.
- **Weak at:** Tied to specific boards and FINN versions.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/Xilinx/finn-examples)
- **Popularity:** 271 GitHub stars · licence on record: BSD-3-Clause

### HGQ2 (High Granularity Quantization)

**library** · by calad0i (community) · needs about 8 GB of memory (estimate) · runs on nvidia, cpu · licence: LGPL-3.0 · released 2025 · active

- **What it does:** Quantization-aware training that learns per-weight bit widths for low-latency FPGA firmware, feeding hls4ml/da4ml; the first HGQ is archived and superseded.
- **Good at:** Squeezing resource use for hls4ml-style deployments by learning per-parameter precision.
- **Weak at:** Niche; LGPL licence; tied to the hls4ml ecosystem.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/calad0i/HGQ2)
- **Popularity:** 30 GitHub stars · licence on record: LGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “HGQ2 (High Granularity Quantization 2) is a quantization-aware training framework built on Keras v3, targeting real-time deep learning applications on edge devices like FPGAs.” [source](https://github.com/calad0i/HGQ2)

### hls4ml

**library** · by Fast Machine Learning Lab (CERN-rooted community) · needs about 8 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2017 · active

- **What it does:** Translates Keras, PyTorch and ONNX models into FPGA firmware via HLS, with fixed-point precision and reuse-factor knobs to trade latency for area; targets Xilinx/AMD, Intel and others for ultra-low-latency inference.
- **Good at:** Very low latency small networks (physics triggers, control loops); large active community and tutorials.
- **Weak at:** Best for small models; resource use depends heavily on precision and reuse settings and needs vendor synthesis tools; long builds.
- **What people say:** An early thread in the tracker shows users puzzled that higher precision sometimes used fewer DSPs and that the multiplier limit did not behave as assumed, a pattern that still defines tuning. A Hacker News post on its OSS platform paper drew no comments.
- **Links:** [Repo](https://github.com/fastmachinelearning/hls4ml) · [Home](https://fastmachinelearning.org/hls4ml/)
- **Discussion:** [1](https://github.com/fastmachinelearning/hls4ml/issues/31)
- **Popularity:** 2,231 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “A package for machine learning inference in FPGAs.” “We create firmware implementations of machine learning algorithms using high-level synthesis (HLS).” “We translate traditional open-source machine learning package models into HLS that can be configured for your use-case!” [source](https://github.com/fastmachinelearning/hls4ml)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Example use cases include control systems for quantum computing, feedback loops in nuclear fusion, low-power environmental monitoring on satellites, and biomedical signal processing (e.g., arrhythmia classification).” [source](https://github.com/fastmachinelearning/hls4ml)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47557652) · [2](https://news.ycombinator.com/item?id=47557556) · [3](https://news.ycombinator.com/item?id=45474600)

### PYNQ

**library** · by AMD · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2016 · active

- **What it does:** Python runtime and overlay framework for Zynq boards; the deployment side that FINN and hls4ml bitfiles are typically driven from.
- **Good at:** Loading overlays and talking to accelerators from Python notebooks.
- **Weak at:** Board-specific images; Zynq-focused.
- **Research note (no link, unverified):** FINN issues frequently involve PYNQ-Z1 inference problems with emulation versus board runs.
- **Links:** [Repo](https://github.com/Xilinx/PYNQ)
- **Popularity:** 2,390 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49583394) · [2](https://news.ycombinator.com/item?id=45968348)

### QONNX

**library** · by Fast Machine Learning Lab / AMD · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2021 · active

- **What it does:** An ONNX extension for arbitrary-precision quantized networks that serves as the shared interchange format between Brevitas, FINN and hls4ml.
- **Good at:** Moving low-bit models between training and FPGA compilers.
- **Weak at:** Format and cleanup tooling, not a compiler.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/fastmachinelearning/qonnx)
- **Popularity:** 197 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “QONNX (Quantized ONNX) introduces several custom operators -- IntQuant, FloatQuant, BipolarQuant, and Trunc -- in order to represent arbitrary-precision integer and minifloat quantization in ONNX.” [source](https://github.com/fastmachinelearning/qonnx)

### LogicNets

**library** · by AMD / Xilinx research · tiny sparse networks params · needs about 8 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2020 · stale

- **What it does:** Methodology and code for training sparse, very-low-bit networks where each neuron maps to a lookup table, giving extreme throughput on FPGAs. Alpha release; last push June 2024.
- **Good at:** Network-intrusion and physics-style tasks with tiny inputs at line rate.
- **Weak at:** Alpha-quality, limited layer types, not updated recently.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/Xilinx/logicnets) · [Paper](https://arxiv.org/abs/2004.03021)
- **Popularity:** 126 GitHub stars · licence on record: Apache-2.0

### PolyLUT

**library** · by Marta Andronic and George Constantinides · tiny params · needs about 8 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2023 · stale

- **What it does:** Quantized training that maps each neuron to a LUT using multivariate polynomials, extending LogicNets-style designs. Last push Feb 2024.
- **Good at:** Lower LUT depth for similar tasks than plain LogicNets.
- **Weak at:** Research code with small adoption.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/MartaAndronic/PolyLUT)
- **Popularity:** 61 GitHub stars · licence on record: Apache-2.0

### Tensil

**library** · by Tensil AI · needs about 2 GB of memory (estimate) · runs on cpu · licence: see repo (archived, no single SPDX id) · released 2022 · superseded

- **What it does:** Open-source ML accelerator generator for small FPGAs; the GitHub repo is now archived (last push Mar 2024).
- **Good at:** Historically a friendly way to get a small accelerator onto a Zynq board.
- **Weak at:** Archived; no maintenance.
- **What people say:** On the 2022 launch thread, commenters asked how it compares with Apache TVM and Xilinx FINN, whether it fits tiny FPGAs like an ICE40, and about quantized and compressed model support.
- **Links:** [Repo](https://github.com/tensil-ai/tensil)
- **Discussion:** [1](https://news.ycombinator.com/item?id=30643520)
- **Popularity:** 399 GitHub stars

### Vitis AI (DPU stack)

**library** · by AMD / Xilinx · needs about 16 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2019 · stale

- **What it does:** AMD's older stack for deploying CNN inference on Xilinx edge and data-center FPGAs through a fixed DPU overlay. Last repo push Feb 2026.
- **Good at:** Running standard vision CNNs on Zynq UltraScale+ without writing HLS.
- **Weak at:** Less active than the open compilers; closed-ish toolchain pieces; fixed-overlay design, not custom dataflow.
- **What people say:** Commenters are negative. One says it is riddled with bugs and undocumented incompatibilities, and that they could not get it working beyond the demo models. Another notes that it once took hundreds of gigabytes of disk space, and a third describes a setup that needs drivers and a Vitis AI compiler that requires a free licence.
- **Links:** [Repo](https://github.com/Xilinx/Vitis-AI)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45401374) · [2](https://news.ycombinator.com/item?id=40622966) · [3](https://news.ycombinator.com/item?id=41029198)
- **Popularity:** 1,820 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40616642)

## Where to watch

- fastmachinelearning (hls4ml, qonnx) GitHub org
- Xilinx/finn GitHub Discussions Announcements
- FCCM/FPGA conference papers
- r/FPGA
