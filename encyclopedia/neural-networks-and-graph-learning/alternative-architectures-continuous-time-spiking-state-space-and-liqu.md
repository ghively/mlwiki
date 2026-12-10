# Alternative architectures: continuous-time, spiking, state-space and liquid networks

*Family: [Neural networks and graph learning](README.md) · 12 entries · maturity: early · researched 2026-12-10*

Neural network designs that depart from the usual stack of layers: ones built on differential equations, spikes, state-space recurrences or symmetry.

**Uses:** Irregularly sampled time series; Very long sequences at lower memory; Low-power event-based hardware; Small controllers for robotics

## State of play

Several have usable libraries, but they are used far less than the standard architectures. See also snnTorch, pykan and the neural PDE surrogates listed elsewhere.

## What's still missing

Tooling, pretrained weights and community experience are thinner than for mainstream designs.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Diffrax](#diffrax) | library | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [Falcon-H1R-7B](#falcon-h1r-7b) | neural-model | 18.2 GB | 32 GB class | nvidia, amd, apple, cpu | Falcon-LLM License (custom, see model card) | active |
| [Mamba (state-space models)](#mamba-state-space-models) | library | 4 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [Mamba-3 (state-space language models, 187M to 1.5B)](#mamba-3-state-space-language-models-187m-to-15b) | neural-model | 3.6 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [Norse](#norse) | library | 2 GB | ≤16 GB | cpu, nvidia | LGPL-3.0 | active |
| [RWKV](#rwkv) | library | 8 GB | ≤16 GB | cpu, nvidia, amd | Apache-2.0 | active |
| [torchdiffeq (neural ODEs)](#torchdiffeq-neural-odes) | library | 2 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [xLSTM](#xlstm) | library | 4 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [Hopfield layers](#hopfield-layers) | library | 2 GB | ≤16 GB | cpu, nvidia | see the repository | stale |
| [Lava](#lava) | library | 2 GB | ≤16 GB | cpu | BSD-3-Clause; LGPL-2.1+ for compiler and runtime | stale |
| [ncps (liquid and closed-form networks)](#ncps-liquid-and-closed-form-networks) | library | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |
| [Neural Tangents](#neural-tangents) | library | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |

## Entries

### Diffrax

**library** · by Patrick Kidger · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2021-07 · active

- **What it does:** Diffrax is a JAX library of numerical differential equation solvers for ODEs, SDEs and CDEs, installed with pip. It runs on GPU, is autodifferentiable, and supports neural differential equations.
- **Good at:** Offers many solvers (Tsit5, Dopri8, symplectic, implicit), dense solutions, PyTree states, multiple adjoint methods for backpropagation, and vmappable everything including the integration region. It solves all equation types in one unified, compact design.
- **Weak at:** It requires JAX and Python 3.10+, so it suits people working in the JAX ecosystem rather than PyTorch users. It is a solver toolkit, not a ready-made pretrained model, so you must build and train the neural differential equation models yourself.
- **What people say:** One thread reports a question about declaring abstract attributes through the constructor when subclassing a Diffrax wrapped-solver dataclass.
- **Links:** [Repo](https://github.com/patrick-kidger/diffrax)
- **Discussion:** [1](https://stackoverflow.com/questions/79894693)
- **Popularity:** 2,137 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42669775) · [2](https://news.ycombinator.com/item?id=41525716)

### Falcon-H1R-7B

**neural-model** · by Technology Innovation Institute (TII) · 7B params · needs about 18.2 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Falcon-LLM License (custom, see model card) · released 2025-10 · active

- **What it does:** A reasoning-tuned variant of Falcon-H1-7B, a hybrid decoder that combines Transformer attention layers with Mamba2 state-space blocks. It was trained with cold-start supervised fine-tuning on long reasoning traces followed by GRPO reinforcement learning.
- **Good at:** Long chain-of-thought reasoning in a model whose hybrid design keeps some sequence-length costs lower than an all-attention model of the same size.
- **Weak at:** The licence is custom rather than a standard open-source licence, so read its terms before commercial use. Running it needs transformers, vLLM or SGLang, or a GGUF conversion for llama.cpp-style runtimes.
- **What people say:** Users ask how to enable function calling and tool use in Open WebUI, and a reply points to the model and chat parameter settings. Requests for an FP8 build were met with a published FP8 version, and maintainers advise using a recent vLLM nightly for the FP8 path.
- **Links:** [Hugging Face](https://huggingface.co/tiiuae/Falcon-H1R-7B) · [Paper](https://arxiv.org/abs/2601.02346)
- **Discussion:** [1](https://huggingface.co/tiiuae/Falcon-H1R-7B/discussions/17) · [2](https://huggingface.co/tiiuae/Falcon-H1R-7B/discussions/19)

### Mamba (state-space models)

**library** · by state-spaces · needs about 4 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2023-12 · active

- **What it does:** Mamba is a selective state space model architecture for sequence modeling, with a PyTorch library covering Mamba, Mamba-2 and Mamba-3 blocks, a full language model example, and pretrained base models from 130M to 2.8B parameters trained on the Pile or SlimPajama.
- **Good at:** Linear-time sequence modeling with a hardware-aware design, aimed at information-dense data like language where earlier subquadratic models fell short of Transformers. It ships ready-made blocks, pretrained checkpoints, and scripts for generation benchmarking and zero-shot evaluation.
- **Weak at:** The pretrained checkpoints are base models only, without instruction tuning, and are not expected to match larger or fine-tuned models. Setup is demanding: it needs Linux, and the CUDA kernels need an NVIDIA GPU (or AMD with extra prerequisites), so it is a poor fit for CPU-only machines.
- **What people say:** One commenter says Mamba has not yet shown superior performance to open transformer models of 7B to 34B parameters, and notes that the name collides with the mamba package manager.
- **Links:** [Repo](https://github.com/state-spaces/mamba)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39483329)
- **Popularity:** 19,034 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/state-spaces/mamba/issues/55) · [2](https://github.com/state-spaces/mamba/issues/169)

### Mamba-3 (state-space language models, 187M to 1.5B)

**neural-model** · by state-spaces (Mamba authors) · 1.5B params · needs about 3.6 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2026-07 · active

- **What it does:** A pretrained causal language model family whose blocks use the Mamba-3 state-space mixer with a gated MLP and no attention layers. Checkpoints in several sizes are published under the state-spaces organisation on Hugging Face, in SISO and MIMO variants.
- **Good at:** Linear-time sequence processing without a growing attention cache, so memory use stays flat as the context grows.
- **Weak at:** Needs the mamba_ssm package with CUDA kernels for practical speed. The model card says the repository is currently private and that access needs a Hugging Face login. The published context length is 2,048 tokens.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/state-spaces/mamba3-siso-1.5b) · [Paper](https://arxiv.org/abs/2603.15569)

### Norse

**library** · by Norse developers · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: LGPL-3.0 · released 2019-11 · active

- **What it does:** Norse is a PyTorch library for deep learning with spiking neural networks. It adds neuron models, synapse dynamics, encoders and decoders, datasets and example tasks to PyTorch.
- **Good at:** It offers plug-and-play spiking components such as LIF cells and LSNN layers that fit into ordinary PyTorch models and work with PyTorch Lightning. It scales from a laptop to HPC clusters through PyTorch, and ships runnable example tasks for MNIST, CIFAR-10 and cartpole.
- **Weak at:** Its own benchmarks focus on small networks of up to about 5000 neurons per layer, so very large layers are less certain. It runs spiking dynamics on conventional hardware rather than on neuromorphic chips, so event-driven sparsity brings no hardware efficiency gain.
- **Links:** [Repo](https://github.com/norse/norse) · [Home](https://norse.github.io/norse/)
- **Popularity:** 828 GitHub stars · licence on record: LGPL-3.0
- **Discussions that name it:** [1](https://github.com/norse/norse/pull/133) · [2](https://github.com/norse/norse/pull/178) · [3](https://github.com/norse/norse/pull/106)

### RWKV

**library** · by BlinkDL · needs about 8 GB of memory (estimate) · runs on cpu, nvidia, amd · licence: Apache-2.0 · released 2021-08 · active

- **What it does:** RWKV is an attention-free RNN architecture for language models that can also be trained in parallel like a GPT transformer. The current version, RWKV-7 "Goose", comes with training code, inference runtimes, mobile and GUI apps, and released weights.
- **Good at:** It runs in linear time with constant memory (no kv-cache) and a small state size, which suits long contexts and large-batch inference. It can be run in either RNN or GPT-like mode and has a broad ecosystem of runtimes, fine-tuning tools and mobile inference libraries.
- **Weak at:** There is no simple drop-in RWKV-7 layer, because initialisation, weight decay and learning rate are set per parameter; adapting it to another task means changing the reference training code. The FLA implementation is not yet aligned with the reference and performs worse.
- **What people say:** Commenters report that RWKV handles very long inputs and generates quickly, though early versions were slow to tokenize input. One says a quantized 7B model runs reasonably on most laptops, and a contributor says tooling still lags behind transformers.
- **Links:** [Repo](https://github.com/BlinkDL/RWKV-LM)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41447757) · [2](https://news.ycombinator.com/item?id=36039572) · [3](https://news.ycombinator.com/item?id=37376014)
- **Popularity:** 14,797 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50660049) · [2](https://news.ycombinator.com/item?id=50334451) · [3](https://news.ycombinator.com/item?id=49270667)

### torchdiffeq (neural ODEs)

**library** · by Ricky Chen · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2018-11 · maintained

- **What it does:** A PyTorch library of differentiable ordinary differential equation solvers, with a main odeint interface for initial value problems and gradients for its main arguments. It runs on the GPU and can backpropagate either through the solver internals or via the adjoint method.
- **Good at:** The adjoint method (odeint_adjoint) backpropagates with O(1) memory, so solves can use as many steps as needed. It offers many adaptive and fixed-step solvers (default dopri5), SciPy solver wrappers, and differentiable event handling for terminating a solve.
- **Weak at:** The adjoint method needs the function to be an nn.Module, or its parameters passed explicitly, and backpropagating through solver internals is not numerically stable for all solvers. The released package offers mostly explicit solvers, so stiff problems may need the SciPy wrapper or the newer implicit solvers in the repository.
- **What people say:** Users ask how to switch on the adaptive solver, since the step size stayed fixed in one example. Another asks how to use a neural ODE to classify two concentric rings, where a tensor shape error appears.
- **Links:** [Repo](https://github.com/rtqichen/torchdiffeq)
- **Discussion:** [1](https://stackoverflow.com/questions/78152635) · [2](https://stackoverflow.com/questions/75973552)
- **Popularity:** 6,505 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=33835778) · [2](https://news.ycombinator.com/item?id=27928624) · [3](https://news.ycombinator.com/item?id=22232726)

### xLSTM

**library** · by NXAI · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-05 · active

- **What it does:** xLSTM is a recurrent neural network architecture that extends the original LSTM with exponential gating and a matrix memory (mLSTM) alongside a state-tracking variant (sLSTM). The repository provides PyTorch code for block stacks and language models, plus a 7B-parameter xLSTM Large model trained on 2.3T tokens.
- **Good at:** Combines sLSTM's state tracking, which solves tasks like parity, with mLSTM's matrix memory, which helps associative recall. It can serve as an alternative backbone to Transformer blocks, and the 7B variant is optimized for fast, efficient inference.
- **Weak at:** The fastest paths depend on custom Triton kernels and NVIDIA GPUs, with the sLSTM CUDA kernel needing compute capability 8.0 or higher. Other hardware such as Apple Metal falls back to slower native PyTorch code, so it is a poor fit for CPU-only or lightweight setups.
- **What people say:** Commenters note that xLSTM has so far been explored mainly at small scale, a few billion parameters, and one questions whether its comparisons against a short 2K-token transformer context are fair.
- **Links:** [Repo](https://github.com/NX-AI/xlstm) · [Home](https://www.nx-ai.com/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48970911) · [2](https://news.ycombinator.com/item?id=48635265)
- **Popularity:** 2,220 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/NX-AI/xlstm/issues/44) · [2](https://github.com/NX-AI/xlstm/issues/54) · [3](https://github.com/NX-AI/xlstm/issues/25)

### Hopfield layers

**library** · by JKU Linz · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: see the repository · released 2020-07 · stale

- **What it does:** A PyTorch library that adds a Hopfield layer, a modern continuous-state Hopfield network equivalent to transformer attention, as a memory component in deep learning models. It offers Hopfield, HopfieldPooling and HopfieldLayer modules that can act as attention, pooling, lookup or plug-in replacements for other layers.
- **Good at:** Easy to adopt, since one argument (the input size) is enough to get started. Works as a flexible drop-in for pooling, attention, permutation-equivariant layers and GRU/LSTM layers, and the paper reports strong results on immune repertoire classification, where it stores hundreds of thousands of patterns.
- **Weak at:** Tested only on older environments (PyTorch 1.6, Python 3.8), so it may need adjustments with current versions. The number of stored patterns must be traded off against convergence speed and retrieval error, and it is a research codebase rather than a general-purpose tool.
- **What people say:** One commenter found the image-storage demo uninformative but says the PyTorch implementation looks interesting and that these layer types promise strong results.
- **Links:** [Repo](https://github.com/ml-jku/hopfield-layers) · [Home](https://ml-jku.github.io/hopfield-layers/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=27009197)
- **Popularity:** 1,979 GitHub stars
- **Discussions that name it:** [1](https://github.com/ml-jku/hopfield-layers/issues/7) · [2](https://github.com/ml-jku/hopfield-layers/issues/14) · [3](https://github.com/ml-jku/hopfield-layers/issues/13) · [4](https://github.com/ml-jku/hopfield-layers/issues/22)

### Lava

**library** · by Intel · needs about 2 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause; LGPL-2.1+ for compiler and runtime · released 2021-09 · stale

- **What it does:** Lava is an open-source Python software framework from Intel for building event-driven, massively parallel neuromorphic applications. It runs on conventional CPUs and Intel's Loihi chips and includes libraries for deep learning and constrained optimization plus tools that map algorithms to hardware.
- **Good at:** It offers abstractions (processes connected by message passing) for writing distributed, event-based applications that can be deployed across CPUs and neuromorphic hardware. Its compiler and runtime are designed to be extended to other architectures.
- **Weak at:** The project is archived, so Intel no longer provides maintenance, fixes or updates. Running on Loihi hardware requires joining Intel's research community, since those systems are not commercially available, so for ordinary single-machine work you are effectively limited to CPU simulation.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/lava-nc/lava) · [Home](https://lava-nc.org)
- **Popularity:** 743 GitHub stars

### ncps (liquid and closed-form networks)

**library** · by Mathias Lechner · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2020-08 · stale

- **What it does:** A Python package with PyTorch and TensorFlow/Keras implementations of Neural Circuit Policies, liquid time-constant (LTC) and closed-form continuous-time (CfC) recurrent layers. Layers can be fully connected or use a sparse, structured wiring inspired by the C. elegans nervous system.
- **Good at:** Easy to drop in as an RNN layer (pip install, one-line construction) and to stack with other Keras layers such as CNNs for image sequences. Includes notebooks for irregularly sampled time series and examples for behavior cloning.
- **Weak at:** Recurrent, sequential cells are less parallelizable than Transformers or modern state-space models, so they are likely slower to train on long sequences. It is a focused research library, not a general-purpose model zoo.
- **Links:** [Repo](https://github.com/mlech26l/ncps) · [Home](https://www.nature.com/articles/s42256-020-00237-3)
- **Popularity:** 2,369 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/mlech26l/ncps/issues/38) · [2](https://github.com/mlech26l/ncps/issues/29) · [3](https://github.com/mlech26l/ncps/issues/21) · [4](https://github.com/mlech26l/ncps/issues/64)

### Neural Tangents

**library** · by Google · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2019-04 · stale

- **What it does:** A JAX-based Python library with a stax-like API for defining finite and infinite-width neural networks. It returns the network's init and apply functions plus the kernel function of the equivalent Gaussian process (NNGP and neural tangent kernels), and provides tools for inference with these infinite networks.
- **Good at:** Computes NNGP and NTK kernels in closed form for architectures built from convolutions, pooling, residual connections and nonlinearities, with optimized speed and memory use. It runs on CPU, GPU or TPU and can distribute kernel computation across multiple accelerators. It also offers Monte Carlo kernel estimates for any network and tools for studying wide but finite networks.
- **Weak at:** It is a research tool for studying infinite-width theory, not a general-purpose library for training and deploying practical models. Exact kernel inference involves kernel matrices over the training set, so it gets expensive for large datasets.
- **Links:** [Repo](https://github.com/google/neural-tangents) · [Home](https://iclr.cc/virtual_2020/poster_SklD9yrFPS.html)
- **Popularity:** 2,385 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/google/neural-tangents/issues/55) · [2](https://github.com/google/neural-tangents/issues/30)

## Where to watch

- github.com/state-spaces/mamba
- r/MachineLearning
