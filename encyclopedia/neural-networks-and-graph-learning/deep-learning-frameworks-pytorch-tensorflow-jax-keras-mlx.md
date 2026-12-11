# Deep learning frameworks (PyTorch, TensorFlow, JAX, Keras, MLX)

*Family: [Neural networks and graph learning](README.md) · 12 entries · maturity: mature · researched 2026-12-03*

The base libraries for defining, training and running neural networks.

**Uses:** Training a model from scratch; Fine-tuning a downloaded model; Running inference in your own code; Research on new architectures; Learning how neural networks work

## State of play

PyTorch, TensorFlow, JAX and Keras are the long-standing choices; MLX targets Apple hardware, and smaller projects trade features for readability or size.

## What's still missing

Serving a finished model is usually done with a separate runtime, listed under runtimes and serving.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Burn](#burn) | library | 2 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT or Apache-2.0 | active |
| [Candle](#candle) | library | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [Flux.jl](#fluxjl) | library | 2 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [JAX](#jax) | library | 4 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [Keras](#keras) | library | 2 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [MindSpore](#mindspore) | library | 4 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [PaddlePaddle](#paddlepaddle) | library | 4 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [PyTorch](#pytorch) | library | 4 GB | ≤16 GB | cpu, nvidia, amd, apple | BSD-3-Clause | active |
| [TensorFlow](#tensorflow) | library | 4 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [tinygrad](#tinygrad) | library | 2 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | active |
| [Apache MXNet](#apache-mxnet) | library | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |
| [micrograd](#micrograd) | library | 1 GB | ≤16 GB | cpu | MIT | stale |

## Entries

### Burn

**library** · by Tracel AI · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT or Apache-2.0 · released 2022-07 · active

- **What it does:** Burn is a Rust tensor library and deep learning framework for numerical computing, training and inference. It runs the same code for training and deployment through a single API across multiple hardware backends.
- **Good at:** Keeps PyTorch-like ergonomics with dynamic shapes and graphs while JIT-compiling tensor operation streams with automatic kernel fusion. It supports many backends (CUDA, ROCm, Metal, Vulkan, WebGPU, CPU) and can import ONNX models and PyTorch or Safetensors weights.
- **Weak at:** It is a Rust framework, so it suits teams ready to work in Rust rather than Python, and its ecosystem of pretrained models and community tooling is smaller than PyTorch's. For Python-centric research workflows PyTorch or JAX are usually the easier choice.
- **Links:** [Repo](https://github.com/tracel-ai/burn) · [Home](https://burn.dev)
- **Popularity:** 16,397 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/tracel-ai/burn/pull/3608) · [2](https://github.com/tracel-ai/burn/pull/2293) · [3](https://github.com/tracel-ai/burn/pull/1085)

### Candle

**library** · by Hugging Face · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2023-06 · active

- **What it does:** Candle is a minimalist machine learning framework for Rust from Hugging Face, with a PyTorch-like syntax. It supports model training and inference on CPU, CUDA GPUs and in the browser via WASM, and ships example implementations of many popular models.
- **Good at:** Lets Rust developers run and train models with a PyTorch-like API and a small footprint, including GPU use via CUDA, optional MKL/Accelerate CPU acceleration and WASM browser deployment. It includes ready-made examples for LLMs (LLaMA, Mistral, Gemma, Phi), quantized models, Stable Diffusion, Whisper and YOLO.
- **Weak at:** It is a younger, smaller ecosystem than PyTorch, with fewer built-in operations and less tooling, so you may have to port or write missing pieces yourself. It also requires Rust, so teams working in Python are usually better served by PyTorch or JAX.
- **Links:** [Repo](https://github.com/huggingface/candle)
- **Popularity:** 21,505 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/huggingface/candle/issues/353)

### Flux.jl

**library** · by FluxML · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2016-04 · active

- **What it does:** Flux is a pure-Julia machine learning library that provides lightweight abstractions on top of Julia's native GPU and automatic differentiation support. It offers layers, losses, optimisers and training utilities, and almost any parameterised Julia function can serve as a model.
- **Good at:** Makes simple models easy to write while staying hackable, with built-in layers for MLP, convolutional, recurrent and attention models. It supports a choice of AD engine (Zygote, Enzyme or Mooncake), GPUs from NVIDIA, AMD and Apple, optional compiled training through Reactant, and distributed training with MPI and NCCL.
- **Weak at:** It requires working in Julia, so it fits poorly if your team or tooling is Python-based. Its ecosystem of pretrained models and community resources is smaller than those of PyTorch or TensorFlow.
- **What people say:** One commenter used Flux.jl for a convolutional network in electromagnetics and found it a breath of fresh air compared with Python and PyTorch. Another says it cannot train a state-of-the-art LLM and that the Julia ecosystem lacks the resources to match PyTorch.
- **Links:** [Repo](https://github.com/FluxML/Flux.jl) · [Home](https://fluxml.ai/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41798011) · [2](https://news.ycombinator.com/item?id=40406424)
- **Popularity:** 4,757 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41131915)

### JAX

**library** · by Google · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2018-10 · active

- **What it does:** JAX is a Python library for accelerator-oriented array computation that applies composable transformations to NumPy-style functions: automatic differentiation, JIT compilation through XLA, and auto-vectorization. It targets CPUs, GPUs and TPUs and can scale across many devices.
- **Good at:** Differentiates native Python and NumPy code to any order, including through loops, branches and recursion. Grad, jit and vmap compose freely, which makes things like fast per-example gradients easy, and it offers automatic, explicit and manual parallelism for multi-device scaling.
- **Weak at:** It is a research project with known sharp edges, and jit restricts the Python control flow a function can use. It has no native Windows GPU support, and Apple, AMD and Intel GPU support is experimental or limited. Neural-network layers and training loops need separate libraries, so a higher-level framework may suit beginners better.
- **What people say:** One commenter who works mainly in PyTorch says JAX is in another league, because its purely functional approach makes large transformations easier to reason about.
- **Links:** [Repo](https://github.com/jax-ml/jax) · [Home](https://docs.jax.dev)
- **Discussion:** [1](https://news.ycombinator.com/item?id=35028305)
- **Popularity:** 36,716 GitHub stars · licence on record: Apache-2.0

### Keras

**library** · by Keras team · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2015-03 · active

- **What it does:** Keras 3 is a high-level, multi-backend deep learning framework that runs on JAX, TensorFlow, or PyTorch, with an OpenVINO backend for inference only. It is used to build and train models for vision, language, audio, time series and recommender tasks.
- **Good at:** Lets the same high-level model code run on different backends, so you can pick the fastest or most suitable one and avoid framework lock-in. It works as a drop-in replacement for tf.keras, accepts tf.data and PyTorch DataLoader inputs, and scales from a laptop to GPU or TPU clusters.
- **Weak at:** The backend must be set before import and cannot be changed afterward, and the OpenVINO backend only supports predict, not training. Native Windows is not recommended (WSL2 is advised), and work needing low-level control of a specific framework may be better done directly in PyTorch, JAX or TensorFlow.
- **What people say:** Commenters recommend Keras for newcomers: one calls it a safe choice and points to Chollet's book, and another suggests learning Keras before TensorFlow or PyTorch.
- **Links:** [Repo](https://github.com/keras-team/keras) · [Home](http://keras.io/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=18944957) · [2](https://news.ycombinator.com/item?id=16230345)
- **Popularity:** 64,464 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9532873)

### MindSpore

**library** · by Huawei · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2020-02 · active

- **What it does:** MindSpore is an open source deep learning framework for training and inference across mobile, edge and cloud scenarios. It has native support for Huawei Ascend AI processors and also runs on GPU (CUDA) and CPU backends.
- **Good at:** It builds automatic differentiation on source transformation, which handles control flow and allows static compilation optimization. It also offers automatic parallel training that combines data, model and hybrid parallelism, and it is best suited to Huawei Ascend hardware.
- **Weak at:** Its ecosystem and community are smaller than PyTorch's or TensorFlow's, so there are fewer third-party models and tutorials. It is also most mature on Ascend, so on other hardware PyTorch or JAX may be the safer choice.
- **What people say:** One commenter says much of its use in China is reimplementing published papers. Another says it borrows ideas from PyTorch and JAX, trading some conceptual purity for practical usability.
- **Links:** [Repo](https://github.com/mindspore-ai/mindspore) · [Home](https://gitee.com/mindspore/mindspore)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40110953) · [2](https://news.ycombinator.com/item?id=40108827)
- **Popularity:** 4,728 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40107964) · [2](https://news.ycombinator.com/item?id=40108306)

### PaddlePaddle

**library** · by Baidu · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2016-08 · active

- **What it does:** PaddlePaddle is an open-source deep learning framework from China, also known as 飞桨, that supports single-machine and distributed training as well as cross-platform deployment. It sits within a wider ecosystem of model libraries, development kits and tools.
- **Good at:** It offers unified dynamic/static graphs with automatic parallelism, one framework for both training and inference of large models, and high-order differentiation for scientific computing. It also provides a neural network compiler and a pluggable adaptation layer for multiple chip types.
- **Weak at:** Its documentation and community are centered on Chinese-language resources, and its ecosystem is smaller outside China than PyTorch or TensorFlow. For a single machine with mainstream tooling and the widest set of third-party models, PyTorch is usually the easier choice.
- **What people say:** One commenter calls PaddlePaddle fast and fantastic, without giving detail.
- **Links:** [Repo](https://github.com/PaddlePaddle/Paddle) · [Home](http://www.paddlepaddle.org/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49421763)
- **Popularity:** 24,152 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48830200)

### PyTorch

**library** · by PyTorch Foundation · needs about 4 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: BSD-3-Clause · released 2016-08 · active

- **What it does:** PyTorch is a Python package that provides NumPy-like tensor computation with GPU acceleration, plus a tape-based autograd system for building and training deep neural networks.
- **Good at:** It builds networks dynamically, so model behavior can change freely and code runs line by line with readable stack traces. It works naturally with NumPy, SciPy and Cython, supports CUDA, ROCm and Intel GPUs, and lets you write custom layers in Python or C++.
- **Weak at:** Building from source is heavy, needing a modern C++ compiler, lots of disk space and a long first build; prebuilt binaries are the easier route. Mobile and edge deployment goes through the separate ExecuTorch project, and there is no built-in high-level training loop.
- **What people say:** Users ask how to check whether PyTorch is using the GPU, how to save and load a trained model, why zero_grad() is needed, and how to print a model summary.
- **Links:** [Repo](https://github.com/pytorch/pytorch) · [Home](https://pytorch.org)
- **Discussion:** [1](https://stackoverflow.com/questions/48152674) · [2](https://stackoverflow.com/questions/42703500) · [3](https://stackoverflow.com/questions/48001598) · [4](https://stackoverflow.com/questions/42480111)
- **Popularity:** 105,942 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50753053) · [2](https://news.ycombinator.com/item?id=50755824)

### TensorFlow

**library** · by Google · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2015-11 · active

- **What it does:** TensorFlow is an open source, end-to-end machine learning platform originally developed by Google Brain, used for research on neural networks and for building and deploying ML applications. It provides stable Python and C++ APIs and installs via pip, with CUDA GPU support and a smaller CPU-only package.
- **Good at:** It offers a broad ecosystem of tools, libraries, tutorials and community resources covering both research and deployment. It runs on Linux, Windows and macOS, and targets Android through LiteRT.
- **Weak at:** APIs for languages other than Python and C++ do not guarantee backward compatibility. GPU support in the standard package is for CUDA cards on Ubuntu and Windows, with other devices needing plugins; many researchers now prefer PyTorch or JAX for experimentation.
- **What people say:** Users ask what the AVX/AVX2 CPU warning means, why pip cannot find TensorFlow, how to save and restore a trained model, and what logits means.
- **Links:** [Repo](https://github.com/tensorflow/tensorflow) · [Home](https://tensorflow.org)
- **Discussion:** [1](https://stackoverflow.com/questions/47068709) · [2](https://stackoverflow.com/questions/38896424) · [3](https://stackoverflow.com/questions/33759623) · [4](https://stackoverflow.com/questions/34240703)
- **Popularity:** 201,658 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50749536) · [2](https://news.ycombinator.com/item?id=50743081) · [3](https://news.ycombinator.com/item?id=50742758)

### tinygrad

**library** · by tinygrad · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2020-10 · active

- **What it does:** tinygrad is a minimal end-to-end deep learning stack with a tensor library with autograd, a compiler and IR that fuse and lower kernels, JIT and graph execution, and nn/optim/datasets modules for training. It aims to sit between PyTorch and micrograd, and runs on backends such as CPU, CUDA, Metal, OpenCL, AMD, NV, QCOM and WebGPU.
- **Good at:** Its compiler and IR are fully visible and hackable, and lazy evaluation fuses operations like a matmul into one kernel. It offers a PyTorch-like eager API and training loops, and supports many accelerators, where a new backend only needs about 25 low-level ops.
- **Weak at:** It is not yet at version 1.0 and has fewer functional transforms than JAX (no full vmap/pmap), and code outside its core folder is not well tested. For mature production workloads with broad ecosystem support, PyTorch or JAX is the safer choice.
- **What people say:** Commenters praise tinygrad as a small, hackable framework with no dependencies and far fewer lines of code than PyTorch. One who implemented a neural network verification algorithm on it found its small set of operations made the work easy, while noting the field is more research than practice.
- **Links:** [Repo](https://github.com/tinygrad/tinygrad)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49322279) · [2](https://news.ycombinator.com/item?id=46267208)
- **Popularity:** 34,123 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50698706) · [2](https://news.ycombinator.com/item?id=50658736) · [3](https://news.ycombinator.com/item?id=50712842)

### Apache MXNet

**library** · by Apache · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2015-04 · stale

- **What it does:** Apache MXNet is a deep learning framework that lets you mix symbolic and imperative programming, with a dynamic dependency scheduler that parallelizes operations automatically. It offers a NumPy-like interface with Gluon 2.0 and bindings for many languages including Python, Java, C++, R, Scala and Julia.
- **Good at:** Scales across multiple GPUs and machines through ps-lite, Horovod and BytePS, and is lightweight and portable to ARM and edge devices. Automatic hybridization gives imperative code the speed of symbolic graphs, and its backend can be extended for custom accelerators.
- **Weak at:** The Apache project has been retired to the Apache Attic, so it no longer gets active development or new releases. For new projects, PyTorch, TensorFlow or JAX have far larger communities and ecosystems.
- **What people say:** One commenter reports promising results from an AWS team's implementation on MXNet. Another notes that Keras support required installing a forked keras-mxnet package.
- **Links:** [Repo](https://github.com/apache/mxnet) · [Home](https://mxnet.apache.org)
- **Discussion:** [1](https://news.ycombinator.com/item?id=21740965) · [2](https://news.ycombinator.com/item?id=21001208)
- **Popularity:** 20,787 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=25775760)

### micrograd

**library** · by Andrej Karpathy · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2020-04 · stale

- **What it does:** A tiny scalar-valued autograd engine that implements reverse-mode backpropagation over a dynamically built graph, plus a small neural network library with a PyTorch-like API. It is about 100 lines for the engine and 50 for the nn library.
- **Good at:** Good for learning how backpropagation and neural nets work, since every neuron is broken into individual adds and multiplies. It is enough to train a small MLP binary classifier, and graphviz notebooks can visualize the computation graph.
- **Weak at:** Operating on single scalars with no tensor support makes it far too slow for real workloads, and it has no GPU support. For practical training, use PyTorch, JAX or a similar framework.
- **What people say:** Commenters use micrograd as a teaching tool: one says its roughly 100 lines show that backpropagation needs no matrix calculus, and another recommends Karpathy's video walkthrough for building intuition.
- **Links:** [Repo](https://github.com/karpathy/micrograd)
- **Discussion:** [1](https://news.ycombinator.com/item?id=26678475) · [2](https://news.ycombinator.com/item?id=37658898)
- **Popularity:** 19,251 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49810637) · [2](https://news.ycombinator.com/item?id=49302979) · [3](https://news.ycombinator.com/item?id=48612267) · [4](https://news.ycombinator.com/item?id=48570370)

## Where to watch

- github.com/pytorch/pytorch
- github.com/jax-ml/jax
- r/MachineLearning
