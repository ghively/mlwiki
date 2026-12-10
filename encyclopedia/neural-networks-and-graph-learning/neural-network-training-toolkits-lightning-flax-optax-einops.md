# Neural network training toolkits (Lightning, Flax, Optax, einops)

*Family: [Neural networks and graph learning](README.md) · 9 entries · maturity: mature · researched 2026-12-03*

Libraries that sit on top of a framework and handle layers, optimisers, training loops and multi-device setup.

**Uses:** Writing less training boilerplate; Layers and optimisers for JAX; Training across several devices; Using neural networks with scikit-learn style code

## State of play

Each framework has its own set of helpers. Most are optional: they save repeated code rather than add new abilities.

## What's still missing

Adds a layer of abstraction that can make debugging harder.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [einops](#einops) | library | 1 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | active |
| [Equinox](#equinox) | library | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [Flax](#flax) | library | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [Hugging Face Accelerate](#hugging-face-accelerate) | library | 2 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Optax](#optax) | library | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [PyTorch Ignite](#pytorch-ignite) | library | 2 GB | ≤16 GB | cpu, nvidia | BSD-3-Clause | active |
| [PyTorch Lightning](#pytorch-lightning) | library | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [skorch](#skorch) | library | 2 GB | ≤16 GB | cpu, nvidia | BSD-3-Clause | active |
| [Composer](#composer) | library | 4 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |

## Entries

### einops

**library** · by Alex Rogozhnikov · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2018-09 · active

- **What it does:** einops is a Python library that expresses tensor reshaping, transposition, repeat, reduction, packing/unpacking and einsum through readable Einstein-inspired string patterns. It works across numpy, PyTorch, JAX, TensorFlow, MLX and other array-API frameworks, and also provides layers such as Rearrange, Reduce and EinMix.
- **Good at:** Makes tensor code self-documenting and shape-checked, with one uniform notation for operations like pooling, depth-to-space and flatten that behave identically across frameworks. It drops into models as layers, supports torch.compile, and installs with a simple pip install.
- **Weak at:** It only handles tensor manipulation and is not a training framework, so it does not replace Lightning, Flax or Optax for training loops or optimizers. Learning the pattern notation takes some effort, and plain native reshape calls may be simpler for trivial cases.
- **Links:** [Repo](https://github.com/arogozhnikov/einops) · [Home](https://einops.rocks)
- **Popularity:** 9,643 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49707205) · [2](https://news.ycombinator.com/item?id=44000605) · [3](https://news.ycombinator.com/item?id=43999255)

### Equinox

**library** · by Patrick Kidger · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2021-07 · active

- **What it does:** Equinox is a JAX library for building neural networks and other models using PyTorch-like syntax, where models are plain PyTrees. It also provides filtered transformation APIs, PyTree manipulation routines and runtime errors.
- **Good at:** Models pass smoothly across JIT/grad/vmap boundaries because eqx.Module simply registers a class as a PyTree, so code stays compatible with the rest of the JAX ecosystem. It offers advanced features such as PyTree manipulation and runtime errors that Flax and Haiku lack.
- **Weak at:** It is not a full training framework, so optimisers (Optax), checkpointing (Orbax) and training loops must come from other libraries. It requires working in JAX, so it is a poor fit if you want a PyTorch-native workflow.
- **What people say:** One commenter doing differentiable programming in JAX says the library has rough edges but reports large speedups after jit, and uses Equinox for neural networks.
- **Links:** [Repo](https://github.com/patrick-kidger/equinox)
- **Discussion:** [1](https://news.ycombinator.com/item?id=30666093)
- **Popularity:** 3,005 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/patrick-kidger/equinox/pull/568) · [2](https://github.com/patrick-kidger/equinox/pull/1028)

### Flax

**library** · by Google · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2020-01 · active

- **What it does:** Flax is a neural network library and ecosystem for JAX. Its NNX API lets you define models as regular Python objects with reference sharing and mutability, and it includes layers, utilities and examples for research.
- **Good at:** It offers flexibility: you fork an example and modify the training loop rather than add features to a framework. It ships common layers (Linear, Conv, norms, attention, LSTM/GRU cells, Dropout) plus utilities for checkpointing, metrics and replicated training, and it runs on CPUs, GPUs and TPUs through JAX.
- **Weak at:** It requires JAX and a recent Python (3.12 or later), so it is not a drop-in choice for PyTorch-based workflows. It has two APIs, Linen and the newer NNX, so older tutorials and code may not match current guidance.
- **What people say:** Users ask how Flax differs from dm-haiku. Others report a 'module flax has no attribute nn' error after version changes, and a JAX GRU that runs much slower than the PyTorch equivalent.
- **Links:** [Repo](https://github.com/google/flax) · [Home](https://flax.readthedocs.io)
- **Discussion:** [1](https://stackoverflow.com/questions/67319350) · [2](https://stackoverflow.com/questions/73924768) · [3](https://stackoverflow.com/questions/69767707)
- **Popularity:** 7,373 GitHub stars · licence on record: Apache-2.0

### Hugging Face Accelerate

**library** · by Hugging Face · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2020-10 · active

- **What it does:** A thin PyTorch wrapper centered on one Accelerator class that lets an ordinary training loop run on CPU, single or multiple GPUs, and TPUs, with or without mixed precision. It also ships an optional CLI to configure and launch scripts, plus FSDP and DeepSpeed integration.
- **Good at:** Adds distributed and mixed-precision (fp8, fp16, bf16) support with only a few changed lines while you keep full control of your own training loop. The same code runs unchanged from a local debug machine to a distributed setup, and a notebook launcher covers Colab and Kaggle.
- **Weak at:** It is not a high-level framework and gives you no ready-made trainer, so you must write the training loop yourself. If you want that abstraction, use a higher-level library built on top of it, such as fastai or Catalyst.
- **What people say:** One commenter reports their team found Accelerate very good and easy to use, with simple code they can adapt as needed.
- **Links:** [Repo](https://github.com/huggingface/accelerate) · [Home](https://huggingface.co/docs/accelerate)
- **Discussion:** [1](https://news.ycombinator.com/item?id=35755211)
- **Popularity:** 9,964 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47090517) · [2](https://news.ycombinator.com/item?id=42131340)

### Optax

**library** · by Google DeepMind · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2020-06 · active

- **What it does:** Optax is a gradient processing and optimization library for JAX. It supplies optimizers, loss functions and small composable building blocks for turning gradients into parameter updates.
- **Good at:** Combining low-level pieces into custom optimizers or other gradient-processing steps, with simple, well-tested implementations that follow the standard equations. It includes many popular optimizers and loss functions that work with jax.grad.
- **Weak at:** It is not a full training framework: it has no model definitions or training loop, so you pair it with a JAX library such as Flax. It only works within JAX, so PyTorch users need other tools.
- **What people say:** Users ask how to jit a training step that uses an Optax optimizer defined outside it, and how to freeze part of a Flax nnx model while optimizing the rest. One thread asks how to compute a Hessian-vector product of a Flax network's output.
- **Links:** [Repo](https://github.com/google-deepmind/optax) · [Home](https://optax.readthedocs.io)
- **Discussion:** [1](https://stackoverflow.com/questions/73621269) · [2](https://stackoverflow.com/questions/79580101) · [3](https://stackoverflow.com/questions/72479294)
- **Popularity:** 2,377 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45248105)

### PyTorch Ignite

**library** · by PyTorch · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-3-Clause · released 2017-11 · active

- **What it does:** A high-level library for training and evaluating neural networks in PyTorch. It supplies an engine and event system that replaces hand-written epoch and iteration loops, plus built-in metrics and handlers.
- **Good at:** Cuts boilerplate compared with pure PyTorch while leaving the user in control, since it works as a library rather than inverting program control. Handlers can be any function and can be filtered, stacked or fired on custom events. It ships ready-made metrics (precision, recall, accuracy, confusion matrix, IoU, regression metrics) that can be composed arithmetically.
- **Weak at:** It only works with PyTorch, so it is no help for JAX or Flax projects. Users still write their own training step, so it is less turnkey than frameworks that automate the whole loop.
- **What people say:** Users ask how to train with optimizers such as torch.optim LBFGS inside Ignite's engine. Other questions cover reloading an Ignite checkpoint to run single images when the saved model fails on a batch-sized input shape, and how to use a scikit-learn F1 score as a custom metric.
- **Links:** [Repo](https://github.com/pytorch/ignite) · [Home](https://pytorch-ignite.ai)
- **Discussion:** [1](https://stackoverflow.com/questions/57806980) · [2](https://stackoverflow.com/questions/79925632) · [3](https://stackoverflow.com/questions/68159503)
- **Popularity:** 4,809 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=23820682) · [2](https://news.ycombinator.com/item?id=20621660) · [3](https://news.ycombinator.com/item?id=24241837) · [4](https://news.ycombinator.com/item?id=24538527)

### PyTorch Lightning

**library** · by Lightning AI · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2019-03 · active

- **What it does:** PyTorch Lightning is a deep learning framework that organizes PyTorch code to automate training infrastructure such as backpropagation, mixed precision, and multi-GPU or distributed training. You define a LightningModule and use a Trainer to pretrain or finetune models, scaling from CPU to multi-node GPUs.
- **Good at:** It removes repetitive engineering code while leaving model logic under your control, and the same code scales from one device to many GPUs. It covers many tasks, including image, text, audio, diffusion, recommendation and time-series work, and Lightning Fabric offers expert-level control.
- **Weak at:** It only works with PyTorch, so it is no use for JAX or Flax projects. Its Trainer abstractions can feel restrictive for highly custom training loops, where Fabric or plain PyTorch may suit better.
- **What people say:** One commenter reports that security researchers found malicious code hidden in PyTorch Lightning. Another says security issues on its repository were automatically commented on and closed by a bot, with only one handled properly.
- **Links:** [Repo](https://github.com/Lightning-AI/pytorch-lightning) · [Home](https://lightning.ai/pytorch-lightning/?utm_source=ptl_readme&utm_medium=referral&utm_campaign=ptl_readme)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48994963) · [2](https://news.ycombinator.com/item?id=47970986)
- **Popularity:** 31,490 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48059413)

### skorch

**library** · by skorch developers · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-3-Clause · released 2017-07 · active

- **What it does:** skorch is a scikit-learn compatible neural network library that wraps PyTorch, so PyTorch modules can be trained through familiar estimator classes such as NeuralNetClassifier with fit and predict_proba.
- **Good at:** It works inside scikit-learn Pipelines and GridSearchCV, and adds built-in callbacks for learning rate scheduling, early stopping, checkpointing, parameter freezing, custom scoring and progress bars. It also integrates with GPyTorch for Gaussian processes and with Hugging Face.
- **Weak at:** The project is in a low development stage, with feature development stopped and only occasional additions, so it is not the pick for the newest training features. It also needs a separately installed PyTorch, and for large-scale or distributed training a dedicated trainer such as Lightning is usually a better fit.
- **What people say:** Users ask how to pass a PyTorch TensorDataset to skorch with cross-validation, which raises a stratified CV error unless y is passed explicitly. Others report a TypeError from take() when passing numpy arrays, and ask how to pass the input dimension through fit.
- **Links:** [Repo](https://github.com/skorch-dev/skorch)
- **Discussion:** [1](https://stackoverflow.com/questions/56490278) · [2](https://stackoverflow.com/questions/57179394) · [3](https://stackoverflow.com/questions/60005715)
- **Popularity:** 6,186 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=30474281) · [2](https://news.ycombinator.com/item?id=30491568)

### Composer

**library** · by MosaicML · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2021-10 · stale

- **What it does:** Composer is an open-source PyTorch training library from MosaicML built around a Trainer abstraction that simplifies distributed, multi-node training of neural networks such as LLMs, diffusion models, transformers and CNNs.
- **Good at:** Scaling training from one GPU to large clusters with FSDP/DDP, elastic sharded checkpointing, data streaming, auto-resumption and automatic microbatch sizing to avoid CUDA OOM. It is also customizable through callbacks and a collection of algorithmic speedups, and integrates with cloud storage and experiment trackers.
- **Weak at:** Aimed at users comfortable with PyTorch and works best on CUDA GPUs; it can run on CPU but without the full benefits. It is overkill for small single-machine experiments or classic non-neural ML, and is not suited to JAX/Flax workflows.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/mosaicml/composer) · [Home](http://docs.mosaicml.com)
- **Popularity:** 5,505 GitHub stars · licence on record: Apache-2.0

## Where to watch

- github.com/Lightning-AI/pytorch-lightning
- github.com/google/flax
